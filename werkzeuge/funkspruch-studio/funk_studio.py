"""Funkspruch-Studio v2: lokale Weboberflaeche fuer Piper + ffmpeg. Start: python funk_studio.py"""
import base64, json, re, shutil, subprocess, sys, tempfile, threading, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASIS = Path(__file__).resolve().parent
STIMMEN = BASIS / "stimmen"
PROJEKTE = BASIS / "projekte"
EXPORT = BASIS / "EXPORT"
SEITE = BASIS / "funk_studio.html"
PORT = 8765
ERLAUBT = {"de_DE-" + s for s in ("thorsten-high", "thorsten-medium", "karlsson-low",
           "pavoque-low", "kerstin-low", "ramona-low", "eva_k-x_low")}

def lauf(*cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, errors="replace")
    if r.returncode:
        raise RuntimeError(r.stderr.strip()[-600:] or f"{cmd[0]} fehlgeschlagen")

def ffmpeg(*args):
    lauf("ffmpeg", "-y", "-loglevel", "error", *args)

def sauber(name, laenge=40):
    for a, b in zip("äöüÄÖÜß", ("ae", "oe", "ue", "Ae", "Oe", "Ue", "ss")):
        name = name.replace(a, b)
    name = re.sub(r"[^A-Za-z0-9_\-]", "", re.sub(r"\s+", "_", name.strip()))
    return name[:laenge] or "spruch"

def zahl(wert, unten, oben, standard):
    try:
        return min(oben, max(unten, float(wert)))
    except (TypeError, ValueError):
        return standard

def filterkette(effekt, verzerrung, rauschen, piep):
    if effekt == "sauber":
        return "[0:a]aresample=32000,alimiter=limit=0.9:level=false"
    if effekt == "lautsprecher":
        return ("[0:a]aresample=32000,highpass=f=500,lowpass=f=4000,"
                "acompressor=threshold=0.05:ratio=8:makeup=4,volume=2,asoftclip=type=tanh,"
                "apad=pad_dur=0.4,aecho=0.8:0.7:90|180:0.3|0.15,alimiter=limit=0.9")
    k = ("[0:a]aresample=32000,highpass=f=400,highpass=f=400,lowpass=f=2800,lowpass=f=2800,"
         "acompressor=threshold=0.05:ratio=8:makeup=4,"
         f"volume={verzerrung},asoftclip=type=hard,acrusher=bits=8:mode=log:aa=0.5:mix=0.5,"
         "highpass=f=400,lowpass=f=2800,volume=0.7,adelay=250,apad=pad_dur=0.25[v];"
         f"anoisesrc=r=32000:a={rauschen}:seed=1,highpass=f=400,lowpass=f=2800[n];"
         "[v][n]amix=inputs=2:duration=first:normalize=0")
    if piep:
        k += "[m];sine=f=1000:r=32000:d=0.12,volume=2[p];[m][p]concat=n=2:v=0:a=1"
    return k + ",alimiter=limit=0.9:level=false"

def stimme_laden(stimme):
    if stimme not in ERLAUBT:
        raise RuntimeError("Unbekannte Stimme")
    STIMMEN.mkdir(exist_ok=True)
    if not (STIMMEN / f"{stimme}.onnx").exists():
        lauf(sys.executable, "-m", "piper.download_voices", stimme, "--data-dir", STIMMEN)

def sprechen(s, opt, ziel, tmp):
    """Ein Spruch -> WAV mit Effekt (32 kHz Zwischenformat)."""
    text = str(s.get("text", "")).strip()
    if not text:
        raise RuntimeError("Ein Spruch hat keinen Text")
    stimme = s.get("stimme")
    stimme_laden(stimme)
    roh = tmp / "roh.wav"
    lauf(sys.executable, "-m", "piper", "-m", stimme, "--data-dir", STIMMEN, "-f", roh, "--", text)
    kette = filterkette(s.get("effekt"), zahl(opt.get("verzerrung"), 1, 8, 4),
                        zahl(opt.get("rauschen"), 0, 0.2, 0.06), bool(opt.get("piep", True)))
    ffmpeg("-i", roh, "-filter_complex", kette, "-ar", "32000", "-ac", "1", "-c:a", "pcm_s16le", ziel)

def fertig(quelle, ziel, ziel_art):
    """Zielformat ohne Zusatzdaten im WAV-Kopf."""
    modul = ziel_art == "modul"
    ffmpeg("-i", quelle, "-af", "volume=0.5" if modul else "anull",
           "-ar", "44100" if modul else "32000", "-ac", "1", "-c:a", "pcm_s16le",
           "-map_metadata", "-1", "-fflags", "+bitexact", "-flags:a", "+bitexact", ziel)

def verbinden(dateien, ziel):
    ein = [x for f in dateien for x in ("-i", f)]
    n = len(dateien)
    kette = "".join(f"[{i}:a]apad=pad_dur=0.6[a{i}];" for i in range(n))
    kette += "".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1"
    ffmpeg(*ein, "-filter_complex", kette, "-c:a", "pcm_s16le", ziel)

def vorschau(d):
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        teile = []
        for i, s in enumerate(d["sprueche"]):
            f = t / f"t{i}.wav"
            sprechen(s, d, f, t)
            teile.append(f)
        aus = teile[0]
        if len(teile) > 1:
            aus = t / "dialog.wav"
            verbinden(teile, aus)
        return {"wav": base64.b64encode(aus.read_bytes()).decode()}

def export(d):
    art = "sender" if d.get("ziel") == "sender" else "modul"
    laenge = 6 if art == "sender" else 40
    ordner = EXPORT / sauber(str(d.get("projekt", "projekt"))) / art
    ordner.mkdir(parents=True, exist_ok=True)
    benutzt, namen = set(), []

    def frei(wunsch):
        basis = sauber(wunsch)
        teile_name = [w for w in re.split(r"[_\-]", basis) if w]
        if len(basis) > laenge and len(teile_name) > 1:   # Wasser_marsch -> Wasmar
            basis = teile_name[0][:3] + teile_name[-1][:3]
        basis = basis[:laenge]
        name, k = basis, 2
        while name.lower() in benutzt:
            name = basis[:laenge - len(str(k))] + str(k)
            k += 1
        benutzt.add(name.lower())
        namen.append(name + ".wav")
        return ordner / f"{name}.wav"

    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        teile = []
        for i, s in enumerate(d["sprueche"]):
            f = t / f"t{i}.wav"
            sprechen(s, d, f, t)
            teile.append(f)
            fertig(f, frei(str(s.get("name", ""))), art)
        if d.get("dialog") and len(teile) > 1:
            verbinden(teile, t / "dialog.wav")
            fertig(t / "dialog.wav", frei("funk" if art == "sender" else "Funkverkehr"), art)
    return {"ordner": str(ordner), "dateien": namen}

def speichern(d):
    PROJEKTE.mkdir(exist_ok=True)
    name = sauber(str(d.get("projekt", "projekt")))
    (PROJEKTE / f"{name}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"name": name}

def laden(d):
    f = PROJEKTE / f"{sauber(str(d.get('name', '')))}.json"
    return json.loads(f.read_text(encoding="utf-8"))

def liste(d):
    return {"projekte": sorted(f.stem for f in PROJEKTE.glob("*.json"))}

AKTIONEN = {"vorschau": vorschau, "export": export, "speichern": speichern, "laden": laden, "liste": liste}

class Anfrage(BaseHTTPRequestHandler):
    def senden(self, code, art, daten):
        self.send_response(code)
        self.send_header("Content-Type", art)
        self.send_header("Content-Length", str(len(daten)))
        self.end_headers()
        self.wfile.write(daten)

    def lokal(self):   # nur Aufrufe von diesem Rechner und von der eigenen Seite
        host = self.headers.get("Host", "")
        return host in (f"127.0.0.1:{PORT}", f"localhost:{PORT}")

    def do_GET(self):
        if not self.lokal() or self.path != "/":
            return self.senden(404, "text/plain", b"nicht gefunden")
        self.senden(200, "text/html; charset=utf-8", SEITE.read_bytes())

    def do_POST(self):
        if not self.lokal() or self.headers.get("X-Studio") != "1":
            return self.senden(403, "text/plain", b"verboten")
        try:
            d = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            antwort, code = AKTIONEN[self.path.strip("/")](d), 200
        except Exception as e:
            antwort, code = {"fehler": str(e)}, 500
        self.senden(code, "application/json", json.dumps(antwort).encode())

    def log_message(self, *a):
        pass

def main():
    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg wurde nicht gefunden.")
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Anfrage)
    url = f"http://127.0.0.1:{PORT}/"
    print(f"Funkspruch-Studio laeuft: {url}\nZum Beenden dieses Fenster schliessen.")
    threading.Timer(0.5, webbrowser.open, [url]).start()
    server.serve_forever()

if __name__ == "__main__":
    main()
