# ESP32-RC-Sound V7

Soundmodul-Firmware für RC-Modelle auf ESP32-Basis. Spielt WAV-Dateien von einer SD-Karte über I2S ab, gesteuert über den RC-Bus (SBUS oder CRSF/ELRS), und lässt sich vollständig über eine eingebaute Weboberfläche oder direkt am Sender im CRSF-/Lua-Parametermenü konfigurieren.

Für Fahrzeuge, Baumaschinen, Panzer, Boote — überall dort, wo ein Modell klingen soll wie das Original.

Projektbeschreibung als Word-Dokument: [`docs/Projektbeschreibung.docx`](docs/Projektbeschreibung.docx)

---

## Projektvideo

[![Projektvideo: CRSF-Ökosystem für RC-Modelle (zum Abspielen anklicken)](https://github.com/mnorden81/RC-CRSF-Router-ESP32-S3/raw/main/docs/video/projektvideo-vorschau.jpg)](https://github.com/mnorden81/RC-CRSF-Router-ESP32-S3/blob/main/docs/video/CRSF-Oekosystem_Projektvorstellung.mp4)

Rund zwei Minuten Überblick über das ganze CRSF-Ökosystem: CRSF-Router, Multiswitch, Soundmodule, der ESP-NOW-CRSF-Link mit Funk in den Modulen und die Prüfstände für WebUI und Lua-Menü. Bild anklicken, dann startet das Video auf GitHub. Das Video liegt im Repo [RC-CRSF-Router-ESP32-S3](https://github.com/mnorden81/RC-CRSF-Router-ESP32-S3/tree/main/docs/video), weil es alle Module gemeinsam zeigt.

## Firmware-Video

[![Firmware-Video Teil 2: Soundmodule (zum Abspielen anklicken)](https://github.com/mnorden81/RC-CRSF-Router-ESP32-S3/raw/main/docs/video/firmware/vorschau-teil2.jpg)](https://github.com/mnorden81/RC-CRSF-Router-ESP32-S3/blob/main/docs/video/firmware/PiperPilot_Firmware_Teil2_Soundmodule.mp4)

Teil 2 zeigt Sound Mini und Sound-Basis mit Sprecher (ca. 3 Minuten): Motorsound, Zusatzsounds, Sound-Zuordnung, Ports und Lua. Alle sechs Teile der Reihe „PiperPilot Firmware im Überblick“ liegen im Repo [RC-CRSF-Router-ESP32-S3](https://github.com/mnorden81/RC-CRSF-Router-ESP32-S3/tree/main/docs/video/firmware).

## Testaufbau

[![Testaufbau: ELRS-Empfänger mit CRSF-Link, dazu vier Module drahtlos per ESP-NOW, alle im ELRS-Lua des Senders sichtbar](https://github.com/mnorden81/ESP32_ESP-NOW_CRSF-Link/raw/main/docs/testaufbau-funk.jpg)](https://github.com/mnorden81/ESP32_ESP-NOW_CRSF-Link#testaufbau)

Das ganze System auf dem Tisch: Am ELRS-Empfänger hängt ein [ESP32_ESP-NOW_CRSF-Link](https://github.com/mnorden81/ESP32_ESP-NOW_CRSF-Link) per Kabel. Zwei Multiswitch, ein Sound Mini und ein Multiswitch-Sound S3 empfangen per ESP-NOW-Funk, und alle fünf Geräte erscheinen im ELRS-Lua des Senders. Getestet am 01.12.2026.

## Funk mit Wilhelm Meiers ESP-NOW-Master (ab v7.48, Pilot)

Statt eines eigenen CRSF-Links kann das Modul direkt am **ESP-NOW-Master im ELRS-Empfänger** von Wilhelm Meier (wimalopaan) hängen. Der Empfänger läuft dann mit Wilhelms ELRS-Fork ([github.com/wimalopaan/ExpressLRS](https://github.com/wimalopaan/ExpressLRS), Zweig `wmextensions`, Build-Schalter `-DWMESPNOW`, Protokoll v5 oder v6) und schickt Kanäle, Lua-Menü und Schaltbefehle per ESP-NOW an bis zu 4 Module (v6: 3). Ab v7.49 versteht das Modul auch Protokoll v6 (Wilhelms Stand ab 25.12.2026) und antwortet in der Version des Masters; ein v6-Master hat 3 Plätze für Empfänger-Slaves (0xD0 bis 0xD2), der vierte ist für Wilhelms PC-Bridge reserviert. Kein Kabel zum Empfänger, kein zusätzlicher Link.

```
Sender (ELRS 4) ~~ ELRS ~~> Empfänger mit WM-Master ~~ ESP-NOW ~~> dieses Modul (Platz 1-4)
```

So einstellen:
1. RC-System „CRSF aus WM-Master (ESP-NOW v5/v6)“ wählen (WebUI Einstellungen, oder Lua: Funk → Betrieb „Funk (WM-Master)“). Gerade mit der Platine vom RC-Modellbauer bekommt man so Lua-Menü und TBS Agent ohne Kabel.
2. Im WebUI die **ELRS-Bindephrase** eintragen, dieselbe wie bei Sender und Empfänger, und „Übernehmen“ drücken. Das Modul rechnet daraus die Bindungs-UID (wie ELRS) und speichert nur die UID.
3. Neu starten. Den WLAN-Kanal des Masters sucht das Modul selbst (Vorgabe beim Master: Kanal 1). Solange ein Handy oder PC am WLAN des Moduls hängt, wird nicht gesucht.

Der Reiter „Funk“ zeigt Platz (Alias 0xD0 bis 0xD3), Abfragen pro Sekunde, Verlust, RSSI und ob der Master einen ELRS-Link hat. Im Lua steht unter Funk → Verbindung zum Beispiel „Platz 1 K1 ok“. Meldet der Master „ELRS-Link weg“ oder kommt 100 ms nichts, geht das Modul in seinen Failsafe.

Hinweise aus dem Test am 24.12.2026 (HelloRadio HR8E als Master, Multiswitch S3): bei 20 cm Abstand stabil und ohne Verzögerung (RSSI −49 dBm, längste Lücke 24 ms). Bei 1,5 m nur −81 dBm, weil die WLAN-Antenne kleiner Empfänger schwach ist: Modul nah an den Empfänger legen oder die ESP-NOW-Leistung im ELRS-Lua erhöhen. Für das Menü „ESP-NOW“ im ELRS-Lua das `elrs.lua` aus Wilhelms Fork verwenden.

Auch der eigene Funk (Zentrale/Teilnehmer mit CRSF-Link) kann ab v7.49 statt der Fahrzeug-Kennung eine **Bindephrase** nutzen, zum Beispiel dieselbe wie bei ELRS. Dann bei allen Teilen dieselbe Phrase eintragen; „Löschen“ schaltet zurück auf die Kennung.

## Funktionen

- **Motorsound** mit Start-/Loop-/Stopp-Zyklus, Gasrampe und einstellbarer Standgas-Verzögerung; die Loop-Tonhöhe folgt dem Gaskanal
- **24 frei zuweisbare Zusatzsounds** (Hupe, Blinker, Licht, Sirene, Ladeklappe …), je Slot mit eigener Quelle, Lautstärke und Wiedergabemodus (Normal / Loop / Tippbetrieb)
- **RC-Systeme:** FrSky, FlySky, ELRS (SBUS), ELRS (CRSF)
- **Klangqualität (ab v7.26):** Mischer repariert. Ein Kanal wurde bei jedem negativen Sample zerstört, der eingebaute „Kompressor“ hat alles über ca. −9 dB verzerrt (jetzt ein sauberer Begrenzer, der nur bei Übersteuerung eingreift), Volumen über 100 % kippt nicht mehr über, andere Abtastraten und die Motor-Drehzahl werden weich umgerechnet (lineare Interpolation, kein Phasensprung an der Puffergrenze), 8-Bit-WAV wird richtig gelesen. Nicht auf Hardware getestet.
- **Funk (ab v7.25):** Module ohne Kabel per ESP-NOW verbinden, gleich wie Multiswitch und CRSF-Router. RC-System „CRSF + Funk senden (Zentrale)“ am Empfänger oder „CRSF aus Funk (Teilnehmer)“, dann bleibt Port A frei. Web-Tab „Funk“ mit Verbindungsanzeige
- **Mehrfachadress-Erweiterung („MKan")** — 16 zusätzliche Einzelkanäle über zwei Gruppen, wahlweise per CRSF-Gruppenadresse oder per SBUS-Gruppenkanal
- **Telemetrie:** S.Port-Master wie ein FrSky-Empfänger (ab v7.40): bis zu 6 LiPo-Sensoren FLVSS/MLVSS mit eigener ID (1–6S automatisch erkannt), S.Port-GPS, Vario, FAS (Strom/Spannung/Tank), Drehzahl, Temperatur und Fahrtmesser gehen als CRSF-Telemetrie an den Sender. Dazu NMEA-GPS an Port B/C (ein S.Port-GPS hat Vorrang).
- **Weboberfläche** über eigenen Access Point: Konfiguration, Sound-Upload/-Löschen, Konfigurations-Backup als JSON oder auf SD-Karte
- **CRSF-/Lua-Parametermenü** — vollständige Bedienung am Sender ohne Handy oder PC (ab v7.25 ein Ordner „Sounds“ mit Auswahl „Sound Nr“ für alle 24 Sounds, dazu Ordner „Funk“)
- **OTA-Update** per WLAN, ohne Ausbau des Moduls
- **WLAN-Failsafe:** schaltet den AP automatisch ein, wenn längere Zeit kein gültiges RC-Signal anliegt

---

## Hardware

Getestet auf gängigen ESP32-DevKit-Boards (PlatformIO-Board `esp32dev`), mit SD-Kartenmodul und I2S-Verstärker (z. B. MAX98357A).

### Pin-Belegung

| Funktion | GPIO |
|---|---|
| WLAN-Aktivierung (LOW beim Booten = AP-Modus) | 13 |
| CRSF RX / SBUS RX | 16 |
| CRSF TX | 17 |
| SD: CS / CLK / MISO / MOSI | 5 / 18 / 19 / 23 |
| I2S: DOUT / LRC / BCLK | 21 / 25 / 26 |
| Port B — RX / TX (nur V3) | 32 / 33 |
| Port C — GPS (SoftwareSerial) | 27 / 14 |

### Hardware-Varianten

| Variante | Eingänge |
|---|---|
| **V1** | BUS + PWM-Eingang + GPIO-Pin + Einkanal (GPIO 22, 0, 2, 4) |
| **V2** | wie V1, andere Pins (GPIO 14, 27, 32, 33) |
| **V3** | nur BUS-Kanal + Einkanal, dafür Port B und Port C |

### Port-Modell (V3)

- **Port A** — RC-Eingang, fest belegt (CRSF oder SBUS-Familie)
- **Port B** — zweiter Hardware-UART, Rolle frei wählbar: Aus, S.Port-Master, CRSF (zweite Instanz), GPS (ab v7.20), Raw-UART oder Leck (Leckagesensor, ab v7.32; ab v7.54 auch rotes Modul S8050, siehe [RC-Leckagesensor](https://github.com/mnorden81/RC-Leckagesensor)), je mit eigener Baudrate
- **Port C** — GPS für CRSF-Telemetrie, unabhängig zuschaltbar. Nur GPS möglich: Port C läuft per SoftwareSerial, weil der ESP32 keinen dritten freien Hardware-UART hat. Steht Port B auf GPS, bleibt Port C aus.

> **Achtung:** Port C (GPS) und die SBUS-Familie belegen beide GPIO 27. Bei gleichzeitiger Aktivierung bleibt GPS deaktiviert und die Firmware meldet einen GPIO27-Konflikt. Für GPS das RC-System auf ELRS (CRSF) stellen.

S.Port-Verdrahtung an Port B: `GPIO33 →|1N4148|→ S.Port-Signal ← GPIO32`, dazu **notwendig** ein Widerstand 10 kΩ von S.Port-Signal nach GND. Der Ring der Diode zeigt zum S.Port-Stecker (weg vom ESP32).

**Anleitung S.Port-Kabel (LiPo-Sensor FLVSS):** Pinbild, Kabel mit Diode 1N4148 und 10 kΩ nach GND, Einstellung in Lua und WebUI: [Anleitung öffnen](https://raw.githack.com/mnorden81/ESP32-Sound-Basis_Ziege-One/main/docs/sport-kabel.html) (Datei [`docs/sport-kabel.html`](docs/sport-kabel.html)).

### Anschlüsse auf der Platine „ESP32 RC-Sound“ (Der RC-Modellbauer)

Die Stiftleiste unten auf der Platine hat je Spalte −, + und Signal. Beschriftet ist sie mit **1, 1, 2, 3, 4, 5, 6, Setup**. So hängen die Spalten an den GPIOs (Firmware-Einstellung „Hardware“ = **V3**): Gilt für die abgebildete Platine; bei einer anderen Platinenversion des Herstellers vorher Beschriftung und Durchgang prüfen.

![Anschlüsse der Platine ESP32 RC-Sound mit GPIO und Port](docs/bilder/platine-anschluesse.png)

| Spalte | GPIO | bei V3 (diese Firmware) | bei V1/V2 (Eingänge) |
|---|---|---|---|
| 1 (links) | 16 | Bus: SBUS oder CRSF RX (Empfänger) | Eingang 1 |
| 1 (zweite) | 16 | wie links, derselbe Pin (siehe unten) | Eingang 1 / PWM 1 |
| 2 | 17 | CRSF TX zum Empfänger | Eingang 2 |
| 3 | 14 | **Port C TX** → GPS-RX | Eingang 3 |
| 4 | 27 | **Port C RX** ← GPS-TX | Eingang 4 |
| 5 | 32 | **Port B RX** (S.Port: direkt an die Signalleitung) | Eingang 5 |
| 6 | 33 | **Port B TX** (S.Port: über 1N4148 an die Signalleitung) | Eingang 6 |
| Setup | 13 | WLAN beim Start (LOW = Access Point) | gleich |

Hinweise:
- **Die beiden „1“:** Laut Firmware ist Eingang 1 derselbe Pin wie der Bus (GPIO16). Die zweite „1“ ist zum Anstecken eines PWM-Signals gedacht. **SBUS/CRSF und PWM 1 gehen nicht gleichzeitig**, weil beide GPIO16 belegen. Deshalb setzt auch die Originalfirmware für Eingang 1 keinen Pull-up. Vor dem Anlöten mit dem Durchgangsprüfer zwischen den beiden „1“-Pins prüfen.
- **S.Port an Port B:** Spalte 6 (GPIO33) über die Diode 1N4148 an die S.Port-Signalleitung, der Ring zeigt zum S.Port. Spalte 5 (GPIO32) geht direkt an die Signalleitung. Von der Signalleitung zusätzlich 10 kΩ nach −, und − mit dem Sensor-GND verbinden. In der Weboberfläche: Hardware V3, Port B „S.Port“, Baudrate 57600 oder Auto, speichern und neu starten.
- **GPS an Port C:** Spalte 4 an GPS-TX, Spalte 3 an GPS-RX, GPS-Versorgung an + und −. Port C geht nur mit CRSF, weil die SBUS-Bibliothek GPIO27 mit belegt (siehe Achtung oben).
- **Unterschied zur Originalfirmware:** Ziege-One V0.42 nutzt für CRSF TX GPIO22 (im Code als „testen“ markiert), diese Firmware nutzt GPIO17 = Spalte 2. Die Eingänge 1–6 sind in beiden Firmwares gleich belegt. Der Kommentarkopf in V0.42 vertauscht GPIO32/33 (Eingang 5/6), der Code selbst belegt Eingang 5 = GPIO32 und Eingang 6 = GPIO33.

Quellen: Platine und Originalfirmware von Der RC-Modellbauer ([derrcmodellbauer.de](https://derrcmodellbauer.de/), [github.com/Ziege-One/ESP32-RC-Sound](https://github.com/Ziege-One/ESP32-RC-Sound), V0.42, `src/main.cpp`: Pin-Liste `Input_Pin` für V2, `sbus_rx(&Serial2, 16, 27)`, `init_crsf(&Serial1, 16, 22)`). Belegung dieser Firmware: `src/ESP32-RC-Sound/ESP32-RC-Sound.ino` (Input_Pin V2, `init_crsf(&Serial2, 16, 17)`, Port B GPIO32/33, Port C GPIO27/14). Foto der Platine: PiperPilot (Stand 18.12.2026).

### Mehrere S.Port-Sensoren an einer Leitung (ab v7.40, auf Hardware getestet)

Wie an einem FrSky-Empfänger hängen alle S.Port-Sensoren an **einer** Signalleitung. Jeder Sensor braucht eine eigene Physical ID. Getestet am 18.12.2026 mit v7.42 an Port B: zwei LiPo-Sensoren FLVSS (ID 2 und ID 3, je 3S) und ein eigener GPS-Sensor (ID 4) gleichzeitig. Alle Werte kommen am Sender (TX16S, EdgeTX) an.

![S.Port-Diagnose mit zwei FLVSS und GPS an einer Leitung](docs/bilder/sport-diagnose.png)

So liest man die Debug-Seite:
- **GPS (Port B oder C):** „Quelle S.Port-GPS“ heißt, das GPS kommt über den S.Port. Es hat Vorrang vor einem NMEA-GPS an Port B/C, weil CRSF nur ein GPS kennt.
- **S.Port Diagnose:** „Gültige Frames“ zählt die Antworten aller Sensoren. „Keine/ungültige Antwort“ ist normal, weil das Modul auch IDs abfragt, an denen kein Sensor hängt.
- **Telemetrie aus dem S.Port:** Das sind die Werte, die als CRSF-Telemetrie an den Sender gehen (hier GPS-Position, Höhe, Geschwindigkeit, Kurs und Satelliten). LiPo-Zellen stehen im Reiter LiPo, jeder FLVSS als eigener Pack mit seiner ID.
- **Bus-Scan:** Alle 28 IDs werden reihum abgefragt. Die Liste zeigt, welche ID antwortet und mit welchen Data-IDs: 0x0300 = LiPo-Zellen, 0x0800–0x0840 = GPS (Position, Höhe, Geschwindigkeit, Kurs), 0x0410 = Satellitenzahl, 0x0850 = GPS-Uhrzeit/Datum (für CRSF nicht nötig).

Erkannt werden außerdem Vario, FAS (Strom, Spannung, Tank), Drehzahl, Temperatur T1/T2 und Fahrtmesser. Bis zu 6 LiPo-Sensoren: „LiPo Sensor 1/2“ im Reiter LiPo sind Pack 1 und 2, jeder weitere FLVSS bekommt automatisch Pack 3–6 mit eigener Zellen-Quelle. Quelle Screenshot: PiperPilot (18.12.2026).

---

## Sounds auf der SD-Karte

Dateien liegen im Wurzelverzeichnis der Karte. **Seit v7.24 behalten Sounds ihren Namen**, und du legst fest, welcher Sound auf welchem Platz spielt (Loop, Standgas, Start, Sound 1–24):

- **Web-UI, Tab „Speicher“:** alle WAV-Dateien der Karte mit Größe und Platz, pro Platz eine Auswahlliste. Ein Sound darf auf mehreren Plätzen liegen. Dort auch Hochladen (mehrere auf einmal) und Löschen.
- **Web-UI, Tabs „Motor“ und „Sounds“:** „Hochladen“ speichert die Datei mit ihrem Namen und legt sie gleich auf diesen Platz.
- **Lua-Menü, Ordner „Sound-Zuordnung“:** erst „Platz“ wählen, dann bei „Datei“ den Sound. Namen sind dort auf 12 Zeichen gekürzt, die Liste zeigt bis zu 20 Dateien.

Beim Hochladen werden Umlaute ersetzt (ä → ae), Leerzeichen werden zu `_`, Namen bis 40 Zeichen plus `.wav`. Per Kartenleser kopierte Dateien erscheinen im Tab „Speicher“ und müssen dort einem Platz zugeordnet werden. Ausnahme: Ohne eigene Zuordnung gelten wie bisher die festen Namen:

```
loop.wav  shut.wav  start.wav          Motorsound
sound1.wav … sound24.wav               Zusatzsounds 1–24
```

**Format:** 16-Bit-PCM-WAV, mono oder stereo, maximal 44.100 Hz. Am besten klingt **44.100 Hz Mono**: Das Modul gibt fest mit 44.100 Hz aus, solche Dateien laufen 1:1 ohne Umrechnung durch.

**WAV-Prüfung und Löschschutz (ab v7.28):** Die Weboberfläche prüft beim Hochladen den Dateianfang und lehnt Dateien ab, die das Modul nicht abspielen kann (MP3 mit .wav-Endung, komprimiert, 24/32 Bit, mehr als 2 Kanäle, über 48 kHz, zu groß für den freien Speicher). Eine Datei, die noch auf einem Platz liegt, zeigt im Tab „Speicher“ „Belegt“ statt „Löschen“ und lässt sich nur über „Plätze leeren und löschen“ entfernen. Passende Dateien erzeugt die [Sound-Aufbereitung](#sound-aufbereitung-im-browser).

Dateien lassen sich per Kartenleser kopieren oder direkt über die Weboberfläche hochladen und löschen — eine hochgeladene Datei wirkt sofort, ohne Neustart.

---

## Firmware flashen

Ein neues Modul wird einmal per USB geflasht, am einfachsten mit dem Web-Flasher (Weg 1), sonst mit der Arduino IDE (Weg 2). Danach geht jedes Update bequem per WLAN (Weg 3). Die Sounds liegen ohnehin auf der SD-Karte.

### Weg 1: PiperPilot Web-Flasher (am einfachsten)

1. ESP32-Board mit einem USB-**Datenkabel** an den PC stecken. Windows braucht evtl. einen Treiber für den USB-Seriell-Chip auf dem Board (CP210x von Silicon Labs oder CH340).
2. In **Chrome** oder **Edge** den [PiperPilot Web-Flasher](https://mnorden81.github.io/PiperPilot-Web-Flasher/) öffnen (Firefox geht nicht).
3. Bei **Sound-Basis** das Board **ESP32** wählen, **Installieren** klicken und den COM-Port des Moduls wählen.
4. Fragt der Flasher, ob das Modul gelöscht werden soll („Erase device“), **nicht löschen** wählen: die Einstellungen bleiben erhalten. Löschen setzt alles auf Werkseinstellung (bei einem neuen Modul egal).
5. Warten, bis die Installation fertig gemeldet wird. Fertig.

Der Web-Flasher bietet immer das [neueste freigegebene Release](https://github.com/mnorden81/ESP32-Sound-Basis_Ziege-One/releases/latest) an, der Knopf **Vorschau** zeigt Weboberfläche und Lua-Menü dieser Version. Findet er das Modul nicht: die Taste **BOOT** (manchmal „IO0“) gedrückt halten, sobald er verbindet.

### Weg 2: Arduino IDE (USB)

**Einmalig einrichten**

1. Arduino IDE 2.x installieren (https://www.arduino.cc/en/software).
2. **Datei → Einstellungen → Zusätzliche Boardverwalter-URLs**: `https://espressif.github.io/arduino-esp32/package_esp32_index.json` eintragen.
3. **Werkzeuge → Board → Boardverwalter**: „esp32“ suchen, **esp32 von Espressif Systems** in Version **3.0.7** installieren (neuere 3.x gehen auch).
4. **Werkzeuge → Bibliotheken verwalten**: **Bolder Flight Systems SBUS 8.1.4**, **EspSoftwareSerial 8.2.0** und **TinyGPSPlus 1.0.3** suchen und installieren.
   Alles andere (z. B. `src/RC_Common/`) liegt schon im Sketch-Ordner.

**Flashen**

1. Repo herunterladen: oben auf GitHub **Code → Download ZIP**, entpacken (oder den vorhandenen Ordner nehmen).
2. In der Arduino IDE **Datei → Öffnen** und `src/ESP32-RC-Sound/ESP32-RC-Sound.ino` wählen. Die Ordner `lib/` und `test/` **nicht** in den Sketch-Ordner kopieren (sonst „multiple definition of …“).
3. Unter **Werkzeuge** einstellen:

   | Einstellung | Wert |
   |---|---|
   | Board | **ESP32 Dev Module** |
   | Flash Size | 4MB (32Mb) |
   | Partition Scheme | **Default 4MB with spiffs (1.2MB APP/1.5MB SPIFFS)** (OTA-fähig, wie GitHub) |
   | Erase All Flash Before Sketch Upload | **Disabled** (sonst sind die Einstellungen weg) |

4. ESP32-Board mit einem USB-**Datenkabel** an den PC stecken. Windows braucht evtl. einen Treiber für den USB-Seriell-Chip auf dem Board (CP210x von Silicon Labs oder CH340). Dann unter **Werkzeuge → Port** den neuen COM-Port wählen.
5. Auf den Pfeil **Hochladen** klicken. Am Ende steht „Hard resetting via RTS pin…“, das Modul startet neu.

**Wenn das Hochladen nicht klappt** („Failed to connect“): Sobald unten „Connecting…“ erscheint, die Taste **BOOT** (manchmal „IO0“) auf dem ESP32-Board gedrückt halten, bis die Prozentzahlen laufen. Dann noch einmal **Hochladen**.

### Weg 3: Update per WLAN (OTA)

1. Die Datei `.bin` besorgen:
   - aus dem [neuesten Release](https://github.com/mnorden81/ESP32-Sound-Basis_Ziege-One/releases/latest): Datei `esp32-app.bin`,
   - aus GitHub Actions: angemeldet oben auf **Actions** klicken, links den Workflow **CI** wählen, den obersten Lauf mit grünem Haken öffnen, unten unter **Artifacts** **ESP32-RC-Sound-firmware** herunterladen und entpacken. Darin liegt `firmware.bin`. Fehlt der Download (Artefakte werden nach 90 Tagen gelöscht): rechts oben **Run workflow** → **Run workflow**, nach ca. 3 Minuten ist ein neuer Lauf fertig.
   - oder in der Arduino IDE mit **Sketch → Kompilierte Binärdatei exportieren** (liegt dann im Sketch-Ordner unter `build/`, Datei `ESP32-RC-Sound.ino.bin`; die Dateien `…bootloader.bin` und `…partitions.bin` werden nicht gebraucht).
2. WLAN des Moduls einschalten (ab Werk „WLAN dauerhaft an“, sonst siehe [WLAN aktivieren](#wlan-aktivieren)). Name **ESP32-RC-Sound**, Passwort `123456789` (falls nicht geändert).
3. Mit Handy oder PC in dieses WLAN gehen und im Browser http://192.168.1.1 öffnen.
4. Tab **Einstellungen**, Karte **Firmware-Update (OTA)**: die `.bin`-Datei auswählen und hochladen. Das Modul startet danach neu.

Schlägt das Update fehl oder wird es abgebrochen, bleibt die bisherige Firmware aktiv und startfähig.

> **Praxistipp:** OTA möglichst mit über ESC/Akku bestromtem Modul durchführen. Manche USB-Anschlüsse liefern beim Flash-Schreiben nicht genug Strom; ein Brownout-Reset bricht den Upload ab.

GitHub baut für dieses Modul kein Komplett-Image zum Selbstflashen. Ein ganz neues Modul geht über den Web-Flasher (Weg 1) oder die Arduino IDE (Weg 2).

### PlatformIO (für Entwickler)

```bash
pio run -e esp32dev              # Firmware bauen
pio run -e esp32dev -t upload    # bauen und flashen
pio test -e native               # Host-Tests, ohne ESP32-Hardware
```

Bibliotheksversionen sind in `platformio.ini` fest gepinnt. Die Partitionstabelle steht auf `default.csv` (Standard des Arduino-ESP32-Cores) — zwei App-Partitionen à 1,25 MB, damit OTA funktioniert.

---

## Konfiguration

### WLAN aktivieren

Vier Wege zum Access Point:

1. **Jumper GPIO 13 auf GND** — beim Einschalten und ab v7.56 auch im Betrieb, funktioniert immer, auch ganz ohne Sender. Wird der Jumper im Betrieb abgezogen, gelten wieder die Einstellungen: bei „Dauerhaft an“ bleibt das WLAN an, sonst geht es aus (der Auto-Failsafe zählt dann neu). 0,5 s entprellt.
2. **Schalter im Web-Tab „WiFi"** bzw. Lua „WLAN jetzt“ — wirkt sofort, ohne Neustart
3. **BOOT-Taste des ESP32-Boards im Betrieb** (ab v7.30, nur Platine V2/V3): 2–5 s halten und loslassen schaltet das WLAN an oder aus. Bei V1 ist GPIO0 ein Eingang, dort ist die Taste aus.
4. **Auto-Failsafe** — schaltet selbsttätig ein, wenn 5–240 s (Standard 60 s) kein gültiges RC-Signal anliegt

Der Failsafe schaltet **nur ein, nie automatisch wieder aus**. Das ist Absicht: sonst bräche eine laufende Konfiguration oder ein laufendes OTA-Update ab, sobald kurz wieder ein Signal hereinkommt.

### Werkseinstellung (ab v7.30)

Setzt alle Einstellungen zurück: 24 Sounds (Quelle, Modus, Lautstärke, Zuordnung), Motor, RC-System, Adresse, Gruppen, Port B/C, LiPo-Sensoren, WLAN-Name und Passwort, Gerätename und Funk-Kopplung. Die **Hardware-Variante (V1/V2/V3) bleibt**, ebenso die Sound-Dateien und Backups auf der SD-Karte, außer man setzt den Haken „Auch alle Sound-Dateien löschen“. Danach startet das Modul neu, WLAN wieder „ESP32-RC-Sound“, Passwort `123456789`, http://192.168.1.1.

- **Weboberfläche:** Tab „Einstellungen“ → Karte „Werkseinstellung“ → „Zurücksetzen …“, dann „Ja, zurücksetzen“.
- **Lua-Menü:** Ordner „Werkseinstellung“ → „Zuruecksetzen“ erst auf „Sicher?“, dann innerhalb von 10 s auf „JA, jetzt“.
- **BOOT-Taste** (nur V2/V3): 10–15 s halten und loslassen, länger als 15 s = abgebrochen. Das Modul hat keine LED, also mitzählen.

Vorher legt das Modul eine **Rückhol-Kopie** der Einstellungen an. „Letzten Reset rückgängig“ (Web) bzw. „Reset rueckgaengig“ (Lua) holt sie zurück, gelöschte Sound-Dateien aber nicht.

### Am Sender

Bei RC-System ELRS (CRSF) ist das Modul vollständig über das native Parametermenü des Senders bedienbar, etwa als Lua-Script in EdgeTX. Jedes Modul bezieht seine CRSF-Busadresse (`0xC0` + WM-Adresse) und seinen Telemetrie-Zeitslot aus der WM-Adresse nach dem Wilhelm-Meier-Schema — mehrere Module am selben Bus stören sich dadurch nicht.

Ab v7.25 gibt es für die Zusatzsounds nur noch **einen Ordner „Sounds“**: oben „Sound Nr“ wählen (1–24), darunter erscheinen Name (zugeordnete Datei), Quelle, Kanal Nr, Volumen, Wiedergabe Mode und Test Sound dieses Sounds. Das ist in allen Soundmodulen gleich.

### Funk (ab v7.25)

- **Zentrale:** RC-System „CRSF + Funk senden (Zentrale)“. Das Modul hängt am Empfänger (Port A) und funkt die Kanäle an die Teilnehmer weiter. Pro Fahrzeug genau eine Zentrale.
- **Teilnehmer:** RC-System „CRSF aus Funk (Teilnehmer)“. Kanäle kommen nur aus dem Funk, Port A bleibt frei.
- Kennung (Fahrzeug) und Funkkanal müssen bei allen Modulen eines Fahrzeugs gleich sein. Einstellbar in der Web-UI (Einstellungen, Karte „Funk“) oder im Lua-Ordner „Funk“, wirkt nach einem Neustart.
- Bei Funkverlust schaltet der Teilnehmer nach 2 s auf Failsafe (Motor und Sounds aus).
- Der Access Point läuft mit Funk auf dem Funkkanal. WLAN bleibt technisch an (ESP-NOW braucht es), das kostet etwas RAM: nach dem ersten Test bitte „RAM frei“ in der Web-UI ansehen.

---

## Fehlerbehebung

| Symptom | Ursache | Lösung |
|---|---|---|
| Sound-Upload meldet `sd_locked`, Löschen geht auch nicht | Die WAV-Datei auf der Karte trägt das FAT-Attribut *schreibgeschützt*. Windows übernimmt es beim Kopieren oft unbemerkt — und nur für einzelne Dateien | Am PC prüfen mit `attrib X:\*.wav`, aufheben mit `attrib -r X:\*.wav` |
| Upload meldet `sd_write` | Karte voll, schreibgeschützt oder defekt | Serial-Log ansehen: die Firmware gibt bei jedem Fehlschlag freien Kartenspeicher, freigegebene Datei-Handles und freien Heap aus |
| Firmware startet, aber kein AP sichtbar | GPIO 13 nicht auf LOW | Jumper/Brücke GPIO 13 gegen GND stecken (auch im Betrieb), oder Failsafe abwarten |
| GPS meldet „GPIO27-Konflikt" | Port C und SBUS gleichzeitig aktiv | RC-System auf ELRS (CRSF) stellen, GPS auf Port B legen oder GPS deaktivieren |
| Port B steht auf CRSF, aber nichts passiert | Die Modulkette (CRSF-Router) läuft nur, wenn Port A CRSF ist | RC-System auf ELRS (CRSF) stellen |
| „multiple definition of …" beim Kompilieren | `lib/` und `test/` wurden in den Sketch-Ordner kopiert | Nur den Inhalt von `src/` verwenden |

### Hinweis für Mitentwickler: `max_files` in `SD.begin()`

Der Standardwert (5 gleichzeitig offene Dateien) sieht knapp aus und lädt zum Anheben ein. **Nicht tun.** Ein höherer Wert belegt beim Mounten dauerhaft einen deutlich größeren Block im internen DRAM, und der verhindert, dass der WLAN-Treiber seine *zusammenhängenden* Puffer bekommt:

```
E wifi: Expected to init 4 rx buffer, actual is 3
E wifi: rc_enable_trc fail, no mem
```

Das tritt auf, obwohl über 100 KB Heap frei sind — es ist ein Fragmentierungs-, kein Platzproblem. Der Engpass an Datei-Handles wird stattdessen gelöst, indem während eines Uploads nicht benötigte Handles freigegeben und danach neu geladen werden (`releaseIdleSoundHandles()` in `WebServerManager.cpp`).

---

## Projektstruktur

```
src/ESP32-RC-Sound/
  ESP32-RC-Sound.ino     Hauptprogramm, Sound-Logik, CRSF-Parametermenü
  config.cpp/.h          Persistente Konfiguration (NVS), Migration
  WebServerManager.cpp   Weboberfläche, REST-API, OTA
  XT_I2S_Audio.cpp/.h    WAV-Wiedergabe über I2S, SD-Zugriff
  src/RC_Common/         Gemeinsame Basis aller ESP32-Module (identische Kopie,
                         CRSF mit Router, UART-Rollen, S.Port, GPS, Lua-Menü,
                         Einstellungen, WLAN-Failsafe, OTA; eigene Host-Tests)
lib/sound_slots/         Altes Artefakt, nur noch für test/test_sound_slots
test/                    Unity-Tests, laufen ohne ESP32
docs/                    Projektbeschreibung (Word)
```

`src/RC_Common/` darf in diesem Repo nicht einzeln geändert werden: die CI prüft die Kopie gegen `MANIFEST.sha256` und führt ihre Host-Tests aus (`tests/run_tests.sh`). Danach baut sie die Firmware und führt `pio test -e native` aus.

---

## Versionsstand

Aktuell: **v7.31**. Jede neue Version oben in der CHANGELOG.md wird beim Merge automatisch als Release für den Web-Flasher freigegeben. Alle Versionen mit Änderungen: [CHANGELOG.md](CHANGELOG.md).

Dieses Repository enthält nur die V7-Linie. Ältere Stände (V5, V6) sind getrennte Projekte und liegen nicht hier.

---

## Herkunft und Dank

Die Hardware dieses Soundmoduls stammt von **Der RC-Modellbauer** (Frank Verfürth, auf GitHub **Ziege-One**).

- Webseite und Shop: [derrcmodellbauer.de](https://derrcmodellbauer.de/)
- Platinen: [ESP32 RC-Sound Platine V2](https://derrcmodellbauer.de/produkt/esp32-rc-sound-platine/), [ESP32 RC-Sound Platine V3](https://derrcmodellbauer.de/produkt/esp32-rc-sound-platine-v3/), [ESP32 RC-Sound Bausatz](https://derrcmodellbauer.de/produkt/esp32-rc-sound-bausatz/)
- GitHub: [github.com/Ziege-One](https://github.com/Ziege-One), Vorlagen [ESP32-RC-Sound](https://github.com/Ziege-One/ESP32-RC-Sound), [ESP32-SBus-Switch](https://github.com/Ziege-One/ESP32-SBus-Switch) und [CRSF_ESP32](https://github.com/Ziege-One/CRSF_ESP32)
- YouTube: [Der RC-Modellbauer](https://www.youtube.com/@DerRCModellbauer)

Technische Basis der Firmware ist sein Projekt *ESP32-SBUS-Switch* (2022) — von dort stammen der grundlegende Ansatz für SBUS-/CRSF-/S.Port-Protokoll, die WLAN-Weboberfläche und die I2S-Audioausgabe. Das Soundmodul ist daraus als eigenständiges, neu entworfenes Projekt hervorgegangen.

Die Audio-Engine (`XT_I2S_Audio`) stammt von **XTronical** und steht unter GNU GPL 3.0.

Das Adressierungsschema für mehrere Module am selben CRSF-Bus folgt dem Schema von **Wilhelm Meier**.

---

## Lizenz

Das Projekt steht unter der **GNU General Public License, Version 3 oder später** (GPL-3.0-or-later), siehe [LICENSE](LICENSE).

Grund: Die enthaltene Audio-Engine von XTronical (`XT_I2S_Audio`) steht unter GPL 3.0 oder später, die Vorlagen von Ziege-One (*ESP32-SBUS-Switch* und *CRSF_ESP32*) stehen unter GPL 3.0. Eine Firmware, die diesen Code enthält und weitergegeben wird, muss als Ganzes unter einer GPL-3.0-kompatiblen Lizenz stehen. Die eingebundenen Bibliotheken (Bolder Flight SBUS: MIT, EspSoftwareSerial und TinyGPSPlus: LGPL-2.1) sind damit vereinbar.

## Sound-Aufbereitung (im Browser)

[Sound-Aufbereitung öffnen](https://raw.githack.com/mnorden81/ESP32-Sound-Basis_Ziege-One/main/werkzeuge/sound-aufbereitung.html#pcm) – prüft Audiodateien (WAV, MP3, M4A …) und wandelt sie passend für dieses Modul um: Sound-Basis (SD-Karte). Ohne Installation, auch am Handy; nichts wird hochgeladen, alles läuft im Browser. Die Dateien behalten ihren Namen (Umlaute und Leerzeichen werden wie im Modul ersetzt), die Zuordnung zum Sound-Platz geschieht im Modul im Tab „Speicher“. Oben lässt sich das Modul umstellen. Selbst erzeugte, rechtefreie Testsounds (Hupe, Blinker, Rückfahrwarner, Martinshorn, Motor-Leerlauf als Schleife, Sweep 40 Hz–16 kHz) gibt es per Knopf „Testsounds einfügen“ oder direkt in [`werkzeuge/testsounds/`](werkzeuge/testsounds/). Ganze SD-Karte: Mit „SD-Karte öffnen“ (Chrome oder Edge) prüft die Seite alle Sounds im Hauptordner der Karte auf einmal und schreibt die korrigierten Dateien unter demselben Namen zurück; die Originale landen vorher im Ordner `Original-Sicherung` auf der Karte (das Modul liest nur den Hauptordner). In anderen Browsern gibt es die korrigierten Dateien als ZIP.

## Funkspruch-Studio (eigene Sprüche erzeugen)

[Anleitung Funkspruch-Studio](werkzeuge/funkspruch-studio/README.md) – eigene Funksprüche und Durchsagen für Schiffsmodelle per Texteingabe erzeugen (lokal mit Piper und FFmpeg, Windows) und als passende WAV-Dateien für dieses Modul oder den EdgeTX-Sender exportieren.

## Prüfstand (WebUI und Lua im Browser)

In [`pruefstand/`](pruefstand/) liegt eine Seite, die die echte Weboberfläche und das Lua-Menü dieser Firmware im Browser zeigt (alle Varianten, Modul simuliert): [Prüfstand öffnen](https://raw.githack.com/mnorden81/ESP32-Sound-Basis_Ziege-One/main/pruefstand/pruefstand.html). Sie wird bei jeder Firmware-Änderung neu gebaut, die GitHub-Prüfung „Prüfstand" achtet darauf.
