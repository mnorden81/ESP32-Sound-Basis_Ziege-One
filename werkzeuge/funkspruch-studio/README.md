# Funkspruch-Studio

Eigene Funksprüche für RC-Schiffsmodelle erzeugen (Feuerlöschboot, Containerschiff, Schlepper, Seenotretter): Text eingeben, anhören, als WAV für Soundmodul oder EdgeTX-Sender exportieren.

> **Stand v2:** Oberfläche und Export sind mit Testtönen statt Sprachausgabe geprüft. Ein Durchlauf des Studios unter Windows mit Piper steht noch aus.

Alles läuft lokal auf dem eigenen Rechner. Internet wird nur für die Installation und den ersten Download der Stimmen gebraucht.

## Voraussetzungen

- Windows 10 oder 11
- etwa 500 MB freier Speicher

## 1. Einmalig installieren

PowerShell öffnen:

```powershell
winget install Python.Python.3.12
winget install Gyan.FFmpeg
```

Windows neu starten, dann:

```powershell
python -m pip install piper-tts
ffmpeg -version
```

Zeigt der letzte Befehl eine Versionsnummer, ist alles bereit.

## 2. Studio starten

1. Die Dateien `funk_studio.py`, `funk_studio.html` und `start_studio.bat` in einen Ordner legen.
2. `start_studio.bat` doppelklicken. Der Browser öffnet `http://127.0.0.1:8765/`.
3. Das Konsolenfenster offen lassen; Schließen beendet das Studio.

Beim ersten Anhören wird die gewählte Stimme heruntergeladen (rund 60 bis 110 MB), das dauert etwas.

## 3. Funksprüche erstellen

1. Bootstyp wählen, Schiffsnamen eintragen, **Vorlage laden**.
2. Texte, Dateinamen, Stimme und Effekt anpassen:
   - **Funk**: schmales Band, Verzerrung, Rauschen, Piepton
   - **Lautsprecher**: Megafonklang für Durchsagen
   - **Sauber**: ohne Effekt
3. **▶ Anhören**, Verzerrung und Rauschen nachstellen. Guter Ausgangswert: 4 und 0,06.
4. **Speichern** legt das Projekt unter `projekte\` ab.
5. **Alle exportieren**. Die Dateien liegen unter `EXPORT\<Projekt>\`.

| Ziel | Format | Dateinamen |
|---|---|---|
| Soundmodul | WAV, 16 Bit, mono, 44,1 kHz, Pegel halbiert | bis 40 Zeichen |
| Sender (EdgeTX) | WAV, 16 Bit, mono, 32 kHz | gekürzt auf 6 Zeichen |

Gleichnamige Dateien im Exportordner werden überschrieben.

### Stimmen

Jede Stimme wird beim ersten Benutzen automatisch nach `stimmen\` heruntergeladen.

| Auswahl | Piper-Name |
|---|---|
| Thorsten (Mann) | `de_DE-thorsten-high`, `de_DE-thorsten-medium` |
| Karlsson (Mann) | `de_DE-karlsson-low` |
| Pavoque (Mann, nur nicht-kommerziell) | `de_DE-pavoque-low` |
| Kerstin (Frau) | `de_DE-kerstin-low` |
| Ramona (Frau) | `de_DE-ramona-low` |
| Eva (Frau) | `de_DE-eva_k-x_low` |

Vor dem Weitergeben fertiger Sprüche die Lizenz in der MODEL_CARD der Stimme prüfen.

## 4. Auf das Modell übertragen

**Soundmodul:** Dateien über die Weboberfläche des Moduls hochladen oder auf die SD-Karte kopieren und im Tab „Speicher“ einem Platz zuordnen (Firmware mit freier Sound-Zuordnung). Ältere Firmware kennt nur feste Namen (`sound1.wav` bis `sound8.wav`).

**EdgeTX:** Dateien nach `/SOUNDS/de/` kopieren und per Special Function mit **Play Track** auf einen Schalter legen.

## Tipps für gute Sprüche

- Kurze Sätze, mit „Kommen“ oder „Ende“ abschließen.
- Abkürzungen ausschreiben oder buchstabieren: `F, L, B`.
- Zahlen so schreiben, wie sie gesprochen werden: `null eins`.
- Klingt ein Wort falsch, die Schreibweise ändern (z. B. `stopp` statt `stop`).

## Fehlerbehebung

| Meldung | Lösung |
|---|---|
| `ffmpeg wurde nicht gefunden` / `WinError 2` | ffmpeg installieren, Windows neu starten |
| `No module named piper` | `python -m pip install piper-tts` |
| `Missing phoneme from id map` | Nur eine Warnung; bei Bedarf Wort umschreiben oder Stimme wechseln |
| Port 8765 belegt | Läuft das Studio schon? Altes Fenster schließen |

## Verwendet

- [Piper](https://github.com/OHF-Voice/piper1-gpl) (GPL-3.0), wird separat installiert
- [FFmpeg](https://ffmpeg.org/)
- Deutsche Piper-Stimmen (siehe Tabelle); Lizenzangaben stehen in der jeweiligen MODEL_CARD bei [piper-voices](https://huggingface.co/rhasspy/piper-voices)

Die Stimmdateien nicht ins Repository laden. Dafür diese `.gitignore` verwenden:

```
stimmen/
projekte/
EXPORT/
__pycache__/
```
