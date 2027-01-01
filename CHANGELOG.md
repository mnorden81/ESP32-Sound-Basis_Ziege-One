# Versionsgeschichte ESP32-RC-Sound V7

Dieses Repository enthält nur die V7-Linie. Ältere Stände (V5, V6) sind getrennte Projekte und liegen nicht hier. Die Version wird bei jeder Änderung erhöht, weil sie als CRSF „Parameter Version Number“ an den Sender geht. Neueste Version oben, aufgeführt sind die wichtigen Schritte.

## v7.58 (RC_Common 1.15.2)
- **Fix: Lua-Menü über Funk lief mit der vorigen Version langsam (RC_Common 1.15.2).** Die neue Sendebremse ließ bei Stau auch Pakete mit Lua-Anfragen aus, der Sender musste dann nachfragen. Pakete mit Lua, Kommandos oder Telemetrie haben jetzt Vorrang (bis 16 statt 6 offene Pakete), nur reine Kanal-Frames werden bei Stau ausgelassen.
- **Funk sendet jetzt mit 6 Mbit/s statt 1 Mbit/s** (wie schon der WM-Modus). Eine Zentrale schickt jedes Paket einzeln an jeden Teilnehmer, bei 4 Teilnehmern 400 Pakete pro Sekunde. Mit 1 Mbit/s war die Luft so voll, dass am D1 Mini rund 40 % davon ausfielen (Verlust-Anzeige beim Teilnehmer). Alle Teile empfangen jede Rate, ältere Firmware bleibt kompatibel. Die Reichweite ist etwas geringer, im Modell spielt das keine Rolle.
- Noch nicht auf Hardware getestet.

## v7.57 (RC_Common 1.15.1)
- **Fix: Funk (ESP-NOW) brach nach 1–2 Minuten dauerhaft ab, alle Sensoren gingen verloren (RC_Common 1.15.1).** Aufgefallen am RC-Modellbauer-Soundmodul (D1 Mini) als Zentrale: Nach einem kurzen Stau im Funkteil startete die Selbstheilung ESP-NOW neu, danach war die Warteschlange sofort wieder voll, und das Modul startete den Funk bis zu 8-mal pro Sekunde neu. Es kam nichts mehr durch, die Teilnehmer gingen in den Failsafe und die WebUI war kaum noch erreichbar.
- Jetzt sind höchstens 6 Pakete gleichzeitig unterwegs. Ist das Funkteil voll, wird ein Paket ausgelassen (das nächste Kanal-Frame kommt wenige ms später), das gilt nicht mehr als Fehler. Neu gestartet wird nur noch, wenn 2 s lang gar keine Quittung kommt oder 50 echte Sendefehler hintereinander auftreten, und höchstens einmal je 10 s.
- Das serielle Protokoll nennt beim ersten Sendefehler und bei jedem Neustart den genauen Fehler, offene Pakete und freien Speicher; `/api/funk` hat dazu `lasterr` und `txbusy`.
- Gleicher Funk-Code in allen Modulen mit Funk, deshalb überall mit dieser Version.
- Noch nicht auf Hardware getestet.

## v7.56 (RC_Common 1.15.0)
- **Neustart neu: Taste und Lua-Feld.** Bisher ließ sich das Modul nur durch Strom aus neu starten, obwohl Port B/C, Hardware Config und Funk „wirkt nach Neustart“ sagen. Jetzt gibt es die Taste „Modul neu starten“ (über der Werkseinstellung), Links „Jetzt neu starten“ bei Port B/C, Hardware Config und Funk und das Lua-Feld „Neustart“ (Nein/Jetzt, ID 71, wie beim CRSF-Router). Vor dem Neustart speichert das Modul offene Einstellungen und blendet laufende Sounds weich aus (kein Knacken).
- **Firmware-Update speichert vorher.** Lua-Änderungen der letzten 0,5 s (nach einem Sound-Upload noch länger) gingen beim Neustart nach dem Update verloren. Jetzt speichert das Modul vor jedem Neustart (RC_Common 1.15.0).
- **WLAN bleibt nach einem Neustart an.** War das WLAN vor dem Neustart an (auch nur per GPIO13, BOOT-Taste, Lua oder Auto-WLAN), ist es danach sofort wieder an. Die Seite wartet, bis das Modul antwortet, und lädt dann neu. Nach Strom aus gilt wie bisher „Dauerhaft an“ bzw. GPIO13.
- **WLAN-Jumper GPIO 13 auch im Betrieb (alle Hardware-Versionen, wie bei Ziege-One).** Gesteckt (beim Start oder im Betrieb) = WLAN an. Im Betrieb abgezogen = die Einstellungen gelten wieder: bei „Dauerhaft an“ bleibt das WLAN an, sonst geht es aus und der Auto-Failsafe zählt neu. 0,5 s entprellt (RC_Common `WifiJumper`). Die BOOT-Taste bei V2/V3 bleibt unverändert.
- Noch nicht auf Hardware getestet.

## v7.55 (RC_Common 1.14.1)
- **Schwelle bei „Modul S8050“ ausgeblendet (RC_Common 1.14.1).** Beim roten Modul wirkt die Schwelle nicht (nass ab 0,1 V fest). Die Zeile „Schwelle“ ist dann in der Weboberfläche und im Lua-Menü ausgeblendet, bei den anderen Versorgungen bleibt sie wie bisher.
- Noch nicht auf Hardware getestet.

## v7.54 (RC_Common 1.14.0)
- **Neue Versorgung „Modul S8050“** für den Leckagesensor an Port B: rotes Wassersensor-Modul (Anschlüsse S/+/−), S an RX (GPIO32), + an TX (GPIO33), − an GND. Trocken liegt S bei 0 V, nass ab 0,1 V meldet der Fühler Leck. Die Schwelle gilt in dieser Betriebsart nicht.
- RC_Common 1.14.0 wie in den anderen Modulen (dort zwei getrennte Leckagesensoren an Port B und C). Hier gibt es nur Port B, deshalb bleibt es bei einem Fühler.
- Noch nicht auf Hardware getestet.

## v7.53 (RC_Common 1.12.2)
- **Funk ließ sich nach dem WM-Master nicht mehr sauber zurückstellen.** Die Bindephrase für den WM-Master galt nach dem Zurückstellen auch im eigenen Funk (Zentrale/Teilnehmer). Dann zählte statt der Kennung die UID aus der Phrase, und das Modul fand Zentrale oder CRSF-Link ohne Phrase nicht mehr. Jetzt sind beide Phrasen getrennt: Die Phrase im Modus WM-Master gilt nur dort, die optionale Phrase für Zentrale/Teilnehmer wird extra gespeichert. Das Feld „ELRS-Bindephrase“ und „Bindungs-UID“ im WebUI zeigen jeweils die Phrase der gewählten Betriebsart. Eine bisher gespeicherte Phrase bleibt die WM-Phrase; wer im eigenen Funk eine Phrase nutzte, trägt sie dort neu ein.
- Noch nicht auf Hardware getestet.

## v7.52 (RC_Common 1.12.1)
- **SD-Karte fiel sporadisch aus („Sound-Speicher nicht verfügbar“, alle Sounds „fehlt“).** Im Funk-Modus WM-Teilnehmer (seit v7.48) startete der Funk mit 20 dBm vor dem Einbinden der SD-Karte. Die Stromspitzen ließen die Karte am D1 Mini manchmal nicht anlaufen („f_mount failed (3)“), und es gab nur einen Versuch. Jetzt wird die SD-Karte ganz am Anfang eingebunden, vor Funk und WLAN, mit bis zu 3 Versuchen.
- **Neustart-Schleife bei Port C = GPS behoben:** Die GPS-Baudratensuche holte bei jedem Wechsel rund 2,6 KB Speicher neu. War der Speicher knapp (offene Webseite, SD, Sound-Puffer), stürzte das Modul ab (abort in EspSoftwareSerial). Jetzt wird nur umgeschaltet, wenn genug Speicher frei ist.
- **WebUI hing bei RC-System „CRSF aus WM-Master“ ohne Bindephrase.** Der Funk (WLAN-Client + ESP-NOW) wurde trotzdem gestartet, belegte rund 47 KB und sperrte zusätzlich CRSF über das Kabel. Zusammen mit S.Port, GPS und SD reichte der Speicher nicht mehr für die Webseite. Jetzt startet ohne Bindephrase kein Funk, das Modul nimmt CRSF über das Kabel (Port A), Lua und WebUI bleiben erreichbar. Mit eingetragener Bindephrase arbeitet der WM-Modus wie bisher.
- **WM-Funk und WebUI gleichzeitig:** Solange das Modul den WM-Master suchte, wechselte es alle 0,25 s den Funkkanal, und der WLAN-Zugang sprang mit (Laptop/Handy verloren die Verbindung). Jetzt sucht es nur bei ausgeschaltetem WLAN. Ist das WLAN an, bleibt es auf dem Startkanal, der dann zum Master passen muss (Vorgabe Kanal 1). RC_Common 1.12.1.
- **Mehr freier Speicher am D1 Mini:** Die Sounds 1–24 teilen sich jetzt einen Puffer-Vorrat für 8 gleichzeitig spielende Sounds (16 KB in einem Block) statt je zwei eigener Puffer (48 KB, über den Speicher verstreut). Die Puffer werden vor Funk und WLAN angelegt. Das gibt rund 32 KB mehr Platz und größere zusammenhängende Blöcke für die Webseite. Spielen schon 8 Sounds, wird ein neunter ausgelassen; die Motorsounds haben weiter eigene Puffer.
- Im seriellen Log steht alle 10 s der Speicherstand („[Speicher] frei …, größter Block …, Minimum …“).
- Tipp: Ein Elko (z. B. 100 µF) direkt an der Versorgung des SD-Moduls stützt die Spannung zusätzlich.
- Noch nicht auf Hardware getestet.

## v7.51 (RC_Common 1.12.0)
- **Lua „Sound-Zuordnung“: Dateiliste wird gemerkt.** Bisher las das Modul für jedes Stück der Auswahlliste „Datei“ und beim Auswählen das SD-Verzeichnis neu. Scheiterte eines dieser Lesevorgänge (wenig Speicher bei WLAN, SD kurz belegt), war die Liste leer: am Sender erschien eine gemischte Liste, die Auswahl wurde ignoriert oder landete auf einer anderen Datei. Jetzt wird die Liste nur beim Öffnen des Menüs und beim Wechsel von „Platz“ gelesen, ein gescheitertes Lesen ersetzt die gemerkte Liste nie, und Anzeige und Schreiben rechnen mit derselben Liste. Weniger SD-Zugriffe und weniger Speicherbedarf, solange das Lua offen ist.
- Noch nicht auf Hardware getestet.

## v7.50 (RC_Common 1.12.0)
- **RC-System „Hott“ (SBUS) entfernt.** Bei Hott fehlte im Einkanal-Betrieb (Modi 1 bis 9) die Umrechnung des Kanalwerts, die Sounds schalteten dadurch falsch. Da niemand Hott nutzt und der genaue Hott-Wertebereich nicht bekannt ist, fällt die Auswahl weg. FrSky, FlySky und ELRS (SBUS) sowie ELRS (CRSF) bleiben.
- War Hott gespeichert, startet das Modul mit FrSky (SBUS). Die Nummern der anderen RC-Systeme bleiben gleich.
- Noch nicht auf Hardware getestet.

## v7.49 (RC_Common 1.12.0)
- **Eigener Funk optional mit Bindephrase (RC_Common 1.12.0):** Bei Zentrale und Teilnehmer kann jetzt statt der Fahrzeug-Kennung eine Bindephrase gelten (WebUI Funk, Feld „ELRS-Bindephrase“, „Löschen“ = wieder Kennung). Das Modul rechnet daraus die 6-Byte-UID (MD5 wie ELRS, dieselbe wie für den WM-Master) und sendet Paketkopf Version 2; es spricht dann nur mit Teilen mit derselben Phrase. Ohne Phrase bleibt alles wie bisher. Alle Teile eines Fahrzeugs gleich einstellen, auch den CRSF-Link (ab v0.6.0). Im Lua heißt die Kennung dann „Kennung (Phrase gilt)“. Host-Test `test_hdr_v2`.
- **WM-Master: auch Protokoll v6 (RC_Common 1.11.1):** Wilhelm Meier hat seinen ESP-NOW-Master am 25.12.2026 auf Protokoll v6 umgestellt (nicht kompatibel mit v5). Das Modul versteht jetzt v5 und v6 und antwortet in der Version des Masters, alte HR8E-Builds (v5) laufen weiter. Bei v6 hat der Master 3 Plätze für Module (0xD0 bis 0xD2), Platz 4 ist für seine PC-Bridge reserviert; Suchen „nur Steuer-Slaves“ und Abfragen an diesen Platz ignoriert das Modul. Host-Test `test_v6`, noch nicht mit einem v6-Master auf Hardware getestet.

## v7.48 (RC_Common 1.11.0)
- **Neu: Teilnehmer am ESP-NOW-Master von Wilhelm Meier (RC_Common 1.11.0, gleicher Stand wie RC-Multiswitch v5.19):** RC-System 7 „CRSF aus WM-Master“ (Lua: Funk, Betrieb „Funk (WM-Master)“). Ein ELRS-Empfänger mit Wilhelms ELRS-Fork (`-DWMESPNOW`, Protokoll v5) ist selbst der Master und schickt Kanäle, Lua und Schaltbefehle per ESP-NOW direkt an das Modul, ohne Kabel und ohne CRSF-Link. Bis zu 4 Module je Master.
  - Im WebUI die **ELRS-Bindephrase** wie beim Empfänger eintragen. Das Modul rechnet daraus die Bindungs-UID (MD5 wie ELRS) und speichert nur die UID.
  - Den WLAN-Kanal des Masters sucht das Modul selbst (Kanal 1 bis 13, Vorgabe beim Master Kanal 1). Solange jemand am WLAN des Moduls hängt, wird nicht gesucht.
  - Meldet der Master „ELRS-Link weg“ oder kommt 100 ms nichts, gibt das Modul keine Kanäle mehr aus (Failsafe). Funk sendet mit 6 Mbit/s wie Wilhelms Master.
  - Reiter Funk zeigt Master, Platz (Alias 0xD0 bis 0xD3), RSSI, ELRS-Link und UID. Lua „Verbindung“: „suche Master, K…“ bzw. „Platz 1 K1 ok“.
- Verlust beim WM-Master aus den Folgenummern der Abfragen gezählt (vorher 100 minus Abfragen pro Sekunde; Wilhelms Master fragt aber etwas seltener als 100-mal ab, die Anzeige war zu hoch). Hardware-Test: bei 20 cm Abstand stabil und ohne Verzögerung, bei 1,5 m nur −81 dBm (WLAN-Antenne des Empfängers).
- Unser eigener Funk (Zentrale/Teilnehmer) bleibt unverändert. **Pilot, noch nicht auf Hardware getestet.**

## v7.47 (RC_Common 1.10.2)
- Der WLAN-Fix aus v7.46 (DHCP ohne Router, Seite mit Zeitlimit) liegt jetzt in RC_Common (`wifi_ap.h`) und gilt damit für alle Module. Verhalten wie v7.46.

## v7.46
- **Kein langer Hänger mehr, wenn ein Gerät aus dem WLAN fällt:** Die Hauptseite wird mit Zeitlimit (3 s) gesendet. Bisher wartete der Webserver bis zu 17 s auf ein verschwundenes Gerät (`errno 11` im Log), in der Zeit stand das ganze Modul.
- **WLAN bleibt am Windows-Laptop verbunden:** Das Modul meldet sich beim Verbinden nicht mehr als Router (DHCP ohne Gateway und DNS). Vorher trug Windows 10/11 das Modul als Weg ins Internet ein und trennte nach einigen Minuten, erst Neuverbinden half. Die Seite unter der Modul-IP geht weiter direkt.
- Gefunden mit einer Diagnose-Version (Speicher, Schleifendauer, WLAN-Clients alle 10 s). Speicher, S.Port und Funk waren unauffällig.
- **Auf Hardware getestet (22.12.2026):** WLAN am Windows-Laptop stabil, kein `errno 11` mehr.

## v7.45 (RC_Common 1.10.1)
- **Aufgeräumt (RC_Common 1.10.1), keine neue Funktion:** In der CRSF-Bibliothek rund 300 Zeilen ungenutzter Code und auskommentierte Debug-Ausgaben entfernt. Die S.Port-Datei heißt jetzt `sport_bus` statt `sport_lipo`, weil sie seit 1.9.0 den ganzen Bus abfragt.
- Hilfetext zu „LiPo Quelle“: gilt für Pack 1, weitere Packs zählen hoch.
- Noch nicht auf Hardware getestet.

## v7.44 (RC_Common 1.10.0)
- **Funk schneller und robuster (RC_Common 1.10.0, Ideen aus Wilhelm Meiers ESP-NOW-Protokoll v5):**
  - **Bündel:** Mehrere CRSF-Frames (Kanäle, Telemetrie, Lua) fahren in einem Funkpaket. Ein Kanal-Frame schickt sofort, sonst nach spätestens 3 ms. Ältere Gegenstellen (vor RC_Common 1.10.0 bzw. CRSF-Link vor v0.5.0) bekommen weiter ein Paket je Frame, alles bleibt kompatibel.
  - **ELRS-Link-Status:** Als Zentrale wertet das Modul die Link-Statistik des Empfängers aus und schickt mit, ob der ELRS-Link steht. Als Teilnehmer gibt es bei „ELRS-Link weg“ keine Kanäle mehr aus und geht sofort in seinen Failsafe. Ohne Link-Statistik (kein ELRS) bleibt alles wie bisher.
  - **Selbstheilung:** 200 ms ohne Sende-Quittung oder 50 Sendefehler hintereinander = ESP-NOW-Neustart.
  - `/api/funk` zeigt `elrs` (0 unbekannt, 1 steht, 2 weg), `restarts`, Bündel raus/rein und je Gegenstelle `bundle`.
- Ohne Funk-Rolle ändert sich nichts. Noch nicht auf Hardware getestet.

## v7.43 (RC_Common 1.9.3)
- RC_Common 1.9.3: S.Port komplett jetzt in allen Modulen. Die Zeilen „Telemetrie aus dem S.Port“ und „Bus-Scan“ der Debug-Seite kommen aus dem gemeinsamen `/rc_common.js`, Anzeige unverändert. Keine Funktionsänderung am Modul.
- v7.42 auf Hardware getestet (18.12.2026): GPS-Karte mit S.Port-GPS und S.Port-Diagnose mit zwei FLVSS + GPS. README: neuer Abschnitt „Mehrere S.Port-Sensoren an einer Leitung“ mit Screenshot.

## v7.42 (RC_Common 1.9.2)
- Debug-Seite: Die Karte „GPS“ zeigt jetzt auch ein S.Port-GPS (Quelle, Fix, Satelliten, Geschwindigkeit) statt „GPS ist aus“.
- S.Port-Diagnose: „Gültige Frames“ zählt alle Sensoren, nicht nur LiPo-Zellen.
- v7.40/v7.41 auf Hardware getestet: zwei FLVSS (ID 2/3) und GPS-Koordinator (ID 4) an einer S.Port-Leitung, alle Werte am Sender (TX16S) sichtbar.

## v7.41 (RC_Common 1.9.1)
- **S.Port-GPS: Satellitenzahl.** GPS-Sensoren wie der eigene GPS-Koordinator senden die Satellitenzahl als „Temp2“ (Data-ID 0x0410, Wert = Satelliten × 10 + Fix). Kommt dieser Wert von der GPS-ID (ab Werk ID 4 / 0x83), geht er jetzt als Satellitenzahl ins CRSF-GPS statt als Temperatur. Die Debug-Seite zeigt „GPS Satelliten“ auch schon vor dem ersten Fix.
- Noch nicht auf Hardware getestet.

## v7.40 (RC_Common 1.9.0)
- **S.Port wie bei FrSky (Schritt 3 von „S.Port komplett“):** Das Modul pollt jetzt jede ID laufend, die am Bus antwortet, nicht mehr nur die zwei LiPo-IDs. Mehrere Sensoren an einem S.Port-Bus funktionieren so wie an einem FrSky-Empfänger.
- **Beliebig viele LiPo-Sensoren (bis 6):** „LiPo Sensor 1/2“ bleiben Pack 1/2. Jeder weitere FLVSS mit eigener ID wird erkannt und bekommt einen eigenen Pack mit eigener Zellen-Quelle (Basis + Pack-Nummer).
- **S.Port-GPS** (Data-IDs 0x0800–0x0840: Position, Höhe, Geschwindigkeit, Kurs) geht als CRSF-GPS an den Sender. Liefert es eine Position, hat es Vorrang vor einem NMEA-GPS an Port B/C. Satellitenzahl sendet ein S.Port-GPS nicht, sie steht auf 0.
- Weitere Sensoren: Vario (Höhe, Steigen → CRSF Baro-Höhe), FAS (Spannung, Strom, Tank → CRSF Akku), Drehzahl, Temperatur T1/T2 (CRSF Temperatur, Quelle 10) und Fahrtmesser.
- Telemetrie reihum, höchstens 2 CRSF-Frames alle 100 ms, damit der Rückkanal nicht überläuft.
- Weboberfläche: Reiter LiPo zeigt alle erkannten Packs mit ID. Die Debug-Seite zeigt unter „S.Port Diagnose“ die erkannten Werte („Telemetrie aus dem S.Port“).
- Noch nicht auf Hardware getestet (Abgleich mit der Scan-Liste der echten Sensoren steht aus).

## v7.39 (RC_Common 1.8.5)
- **Fix Neustart-Schleife beim Laden des Lua-Menüs** („Stack smashing protect failure“, Lua blieb bei 37 % hängen). Der Ordner „Einstellungen (ELRS CRSF)“ hat 29 Einträge (Einstellungen, LiPo, Leck). Name und Liste passten nicht mehr in das 64-Byte-CRSF-Paket, die Firmware schrieb 2 Byte darüber hinaus und zerstörte den Stack. Ordner werden jetzt wie lange Auswahlfelder in mehreren Teilen (Chunks) gesendet (CRSF_ESP32 1.2.3).
- Kein Zusammenhang mit dem S.Port-Bus-Scan. Host-Test für große Ordner ergänzt. Noch nicht auf Hardware getestet.

## v7.38 (RC_Common 1.8.4)
- **Alte Bedienung per Adresszeile entfernt.** Die Firmware nahm noch Befehle der früheren Original-Webseite an (`/next`, `/back`, `/Sound/on`, `/setPWM`, `?menu=`, `?VolumenSound=`, `?SoundON=`, `?HardwareConfig=`, `?WiFi_SSID=` usw.). Die heutige Weboberfläche benutzt keinen davon, sie arbeitet über `/api/*`. Die Knöpfe „Voreinstellungen“ SBUS/PWM/PIN (`/setsbus`, `/setpwm`, `/setpin`) und `/save` bleiben und antworten jetzt mit `{"ok":true}` statt mit der ganzen Seite.
- Unbenutzte „Ebenen“-Einstellungen entfernt (`Source_Ebenen_Um_Kanal`, `Source_Ebenen_Kanal`, NVS `ebum`/`ebk`): ein nie fertiger Entwurf, der nur gespeichert, aber nirgends ausgewertet wurde.
- S.Port-Diagnose verweist auf den Reiter LiPo statt auf „Seite 12“.
- PWM-, Pin- und Hardware-Config V1–V3 bleiben unverändert (die braucht diese Platine). Noch nicht auf Hardware getestet.

## v7.37 (RC_Common 1.8.4)
- **S.Port Bus-Scan (Diagnose, Schritt 1 von „S.Port komplett“):** Jeder dritte Poll fragt reihum alle 28 Physical IDs ab, so wie ein FrSky-Empfänger. Die Debug-Seite zeigt unter „S.Port Diagnose“ jede ID, die antwortet, mit ihren Data-IDs, Anzahl und letztem Rohwert. So ist sichtbar, was z. B. ein S.Port-GPS sendet.
- Telemetrie unverändert: Ausgewertet werden weiter die Zellen der zwei LiPo-IDs. Jeder LiPo-Sensor wird jetzt etwa alle 90 ms statt 60 ms abgefragt.
- Noch nicht auf Hardware getestet.

## v7.36 (RC_Common 1.8.3)
- **Soundausgabe auf den neuen I2S-Treiber umgestellt** (`driver/i2s_std.h` statt `driver/i2s.h`). Espressif hat den alten Treiber mit ESP-IDF 5.0 abgekündigt und entfernt ihn in ESP-IDF 6.0 ganz, der kommende Arduino-Core 4.0 könnte die Firmware sonst nicht mehr bauen. Einstellungen unverändert: Philips-I2S, 16 Bit Stereo, 44,1 kHz, DMA 8 × 256, Stille bei Leerlauf. Nur `XT_I2S_Audio` geändert; Mischer, Ausblenden, Schleifen und SD-Nachladen sind gleich geblieben.
- Kein MCLK-Ausgang mehr, auch nicht versehentlich auf GPIO0. MAX98357A und PCM5102A (SCK auf GND) brauchen keinen.
- Lecksensor misst wieder mit `analogReadMilliVolts()` wie in allen anderen Modulen (RC_Common 1.8.3). Der Umweg über den alten ADC-Treiber aus v7.35 ist nicht mehr nötig, weil der alte I2S-Treiber den Konflikt verursacht hat. Der alte ADC-Treiber fällt in ESP-IDF 6.0 ebenfalls weg.
- Noch nicht auf Hardware getestet (Hörtest nötig).

## v7.35 (RC_Common 1.8.2)
- **Fix Bootschleife nach dem Flashen (v7.32 bis v7.34):** Das Modul startete sofort endlos neu, im Log „ADC: CONFLICT! driver_ng is not allowed to be used with the legacy driver“. Ursache: Der Leckagesensor (seit v7.32) misst mit `analogReadMilliVolts()` (neuer ADC-Treiber), die Soundausgabe nutzt den alten I2S-Treiber, der auf dem ESP32 den alten ADC-Treiber mitbringt. Beide zusammen lässt ESP-IDF nicht zu. Der Leckagesensor misst jetzt auf dem ESP32 über den alten ADC-Treiber, Soundausgabe unverändert.
- Noch nicht auf Hardware getestet.

## v7.34
- **Kein Knacken mehr beim Stoppen:** Ein Sound im Tippbetrieb (Taster losgelassen) und der Motor-Loop beim Abstellen werden jetzt in etwa 6 ms (256 Samples) ausgeblendet statt mitten in der Welle abgeschnitten. Neu `StopFade()` in `XT_I2S_Audio`; `Stop()` bleibt für Umbelegen/Neuladen hart. Idee aus Ziege-One ESP32-RC-Sound V0.42.
- **Nahtlose Schleife:** Am Dateiende einer Schleife (Loop-Sound, Motor-Loop, Wiederholungen) kam bisher ein Null-Sample in den Mix, und an der Schleifenstelle fehlten zwei Samples. Bei lauten Loops war das als leises Ticken bei jedem Durchlauf hörbar. Jetzt spult `NextSample()` sofort zurück und schließt das erste Sample direkt an das letzte an, auch bei 22,05 kHz und Motor-Drehzahl (Interpolation läuft durch). Idee aus Ziege-One V0.42.
- Das normale Ende einer Datei zählt nicht mehr als SD-Unterlauf auf der Debug-Seite.
- Host-Test (Mischer mit Testdateien): Schleife ohne Sprung bei 44,1 und 22,05 kHz, Ausblenden 256 Samples, Wiederholungen zählen richtig. Gleich in allen Soundmodulen. Noch nicht auf Hardware getestet.

## v7.33 (RC_Common 1.8.1)
- **Fix Lua-Menü (RC_Common 1.8.1):** Die Auswahlfelder „LiPo Sensor 1/2“ (28 Physical IDs) ergeben eine 320 Byte lange Antwort, der Puffer in CRSF_ESP32 hatte nur 256 Byte. Bei jedem Laden des Lua-Menüs schrieb die Firmware über das Pufferende und zerstörte Speicher, auch wenn die Felder ausgeblendet waren (seit RC_Common 1.6.0). Folgen z. B. beim CRSF-Router: „WLAN jetzt“ zeigte „ID 2 (A1)“ statt Ein/Aus, WLAN ging nicht an. Puffer jetzt 512 Byte mit Längenprüfung, INFO-Felder auf 64 Byte begrenzt, Host-Test mit den echten LiPo-Optionen.
- Auf Hardware getestet (13.12.2026).

## v7.32 (RC_Common 1.8.0)
- **Neu: Port-Rolle „Leck“ (Leckagesensor)** an Port B (GPIO32 RX / GPIO33 TX, nur V3), gleich in allen Modulen (RC_Common `leak_sensor`). Fühler (z. B. Seeed Grove Water Sensor) an RX und GND, wahlweise TX als Versorgung. Einstellungen: Versorgung „Ohne VCC“ (interner Pull-up) oder „TX als VCC“ (empfindlicher), „Alarm nach“ 1–30 s, Schwelle 1,0–3,0 V oder Digital (GPIO32 ist ein ADC-Pin), Telemetrie-ID (Werkseinstellung 5) und ein 10-s-Test-Alarm. Telemetrie als CRSF-Temperatur: 100 = Alarm, 0 = trocken.
- Lua: Ordner „Einstellungen“, Felder 65–70, nur sichtbar, wenn Port B die Rolle Leck hat. Web-UI: Zeilen unter Port B mit Live-Status (1 s), wirken sofort. NVS `lkmode`, `lksec`, `lktid`, `lkthr`, auch im Export/Import. Rollenwechsel wirkt nach Neustart.
- **OTA-Update wie beim Multiswitch-Sound:** Während des Hochladens sperrt ein Fenster die Seite, danach „Update erfolgreich“ und Neuladen nach 15 s. Merged-.bin oder zu große Dateien werden vorher abgelehnt.
- Platz im Flash: Die Weboberfläche liegt jetzt gzip-gepackt im Programm (97 KB → 27 KB, `tools/webpage_gz.py`, Quelle `src/ESP32-RC-Sound/webpage.h`, CI prüft). Mit Core 3.0.7 war das Programm sonst 7 KB zu groß.
- Auf Hardware getestet (13.12.2026).

## v7.31
- **Absturz-Schutz für die Sound-Ausgabe** (gleicher Fix wie Multiswitch-Sound v1.21, dort auf Hardware getestet: keine Neustarts und WLAN-Abbrüche mehr). Die drei Sound-Tasks (I2SConsumer, I2SProducer, SDReader) haben jetzt 8 KB statt 4 KB Stack. Beim Multiswitch-Sound lief der Stack des Mischers über, das Modul startete in einer Schleife neu (TG1WDT) und das WLAN brach ab.
- Der Mischpuffer (512 Byte) liegt jetzt fest im RAM statt auf dem Task-Stack.
- Fehlermeldungen „i2s_write failed“ und „FillBuffer: no free slot“ erscheinen nur noch einmal pro Fehlerserie (vorher eine Zeile je Block, Dauerlauf im Log); danach meldet das Modul, wann es wieder läuft.
- RAM: kostet 12 KB Heap. Noch nicht auf Hardware getestet.

## v7.30 (RC_Common 1.7.0)
- **Neu: Werkseinstellung mit Rückhol-Kopie** (gleich in allen Modulen, RC_Common `factory_reset`). Löscht den NVS-Bereich `rcsound` und startet neu. **Die Hardware-Variante bleibt jetzt erhalten** (bisher setzte „Werkseinstellung“ sie auf V1 zurück), ebenso Sound-Dateien und Backups auf der SD-Karte. Bisher startete das Modul danach nicht neu.
- Nur mit Haken „Auch alle Sound-Dateien löschen“ (Web) bzw. Lua „Sounds mitloeschen“ werden alle WAV-Dateien auf der SD-Karte gelöscht.
- Vorher legt das Modul eine Rückhol-Kopie der Einstellungen an (zweiter NVS-Bereich). „Letzten Reset rückgängig“ / Lua „Reset rueckgaengig“ spielt sie zurück.
- Auslöser: Web-Tab „Einstellungen“, Karte „Werkseinstellung“ (ersetzt den alten Knopf unter „Voreinstellungen“); Lua-Ordner „Werkseinstellung“ (Felder 61–64, „Sicher?“ und innerhalb von 10 s „JA, jetzt“); BOOT-Taste (GPIO0) im Betrieb, nur Platine V2/V3: 2–5 s = WLAN an/aus, 10–15 s = Werkseinstellung, über 15 s = Abbruch.
- Noch nicht auf Hardware getestet.

## v7.29 (RC_Common 1.6.0)
- LiPo-Sensoren (FrSky FLVSS/MLVSS an einem Port mit Rolle S.Port) einstellbar: „LiPo Sensor 1“ und „LiPo Sensor 2“ wählen die Physical ID (ID 1–28, Werkseinstellung ID 2 = A1 und ID 3 = 22), „LiPo Quelle“ die Nummer der Zellspannungen im Sender (1+2 bis 15+16, Werkseinstellung 1+2). Haben mehrere Module LiPo-Sensoren, bekommt jedes Modul eine eigene Quelle, sonst überschreiben sich die Werte im Sender. Gleich in allen Modulen (RC_Common 1.6.0).
- Lua: Ordner „Einstellungen“, Felder 58–60, nur sichtbar, wenn Port B S.Port ist. Web-UI Reiter „LiPo“: die IDs sind jetzt eine Auswahl statt Hex-Eingabe, dazu „LiPo Quelle“. Wirkt sofort. NVS `spsrc` neu, auch im Export/Import.
- Noch nicht auf Hardware getestet.

## v7.28
- **Neu: WAV-Prüfung beim Hochladen.** Die Weboberfläche liest den Dateianfang schon im Browser und lehnt Dateien ab, die das Modul nicht abspielen kann: MP3 mit .wav-Endung, keine WAV-Datei, komprimiert (z. B. ADPCM), 24/32 Bit, mehr als 2 Kanäle, über 48 kHz, zu groß für den freien Speicher. Die Meldung nennt den Grund und verweist auf den Sound-Aufbereiter. Hinweise (Datei wird trotzdem gespeichert) bei Stereo, über 22,05 kHz, 8 Bit oder abgeschnittener Datei. Das Modul prüft beim Empfang noch einmal (`wav_check.h`); eine vorhandene Datei gleichen Namens wird erst gelöscht, wenn der neue WAV-Kopf in Ordnung ist. Idee aus der Ziege-One-Firmware V0.42.
- **Neu: Löschschutz.** Im Tab „Speicher“ zeigt eine Datei, die noch auf einem Platz liegt, „Belegt“ statt „Löschen“. Ein Klick nennt die Plätze („Wird noch verwendet von: …“); gelöscht wird nur über „Plätze leeren und löschen“. Auch `/api/sounddelete` lehnt eine belegte Datei ohne `force=1` ab (Fehler `in_use`).
- Zeigt ein Platz auf eine fehlende Datei, steht oben unter „Zuordnung“ ein roter Hinweis, die Auswahl ist rot umrandet.
- Gleich in allen Soundmodulen. Keine neuen Lua-Felder.
- Noch nicht auf Hardware getestet.

## v7.27
- Fix: Lua-Ordner „Sound-Zuordnung“: Die Auswahl „Datei“ übernimmt die gewählte Datei jetzt sichtbar. Bisher stand die aktuelle Datei vorne in der Liste; nach der Auswahl hat das Modul neu sortiert, das ELRS-Lua behält aber seine alte Liste und zeigte darum wieder den alten Namen (die Zuordnung wirkte „nicht übernommen“, ein zweiter Versuch konnte eine falsche Datei treffen). Jetzt bleibt die Liste immer alphabetisch und jede Datei auf ihrer Position. Fehlt die aktuelle Datei oder passt sie nicht mehr in die Liste (max. 20 Dateien / 200 Zeichen), steht sie ganz hinten. Gleich in allen Soundmodulen.
- Noch nicht auf Hardware getestet.

## v7.25 (RC_Common 1.5.2)
- Neu: Funk (ESP-NOW) wie Multiswitch v5.04 und CRSF-Router. RC-System 5 = „CRSF + Funk senden (Zentrale)“, 6 = „CRSF aus Funk (Teilnehmer)“, Port A bleibt dann frei. Web-UI: Karte „Funk“ in den Einstellungen und Tab „Funk“ mit Verbindungsanzeige. Lua: Ordner „Funk“.
- Lua: statt 24 Ordnern „Sound 1“ … „Sound 24“ ein Ordner „Sounds“ mit Auswahl „Sound Nr“ (gleich in allen Soundmodulen). Feld-IDs neu durchnummeriert, 57 statt 185 Felder.
- Noch nicht auf Hardware getestet. Flash 97,1 % (default.csv).

## v7.24
- Sound-Zuordnung: Sounds behalten beim Hochladen ihren Namen (`sound_map.h`). Neuer Web-Tab „Speicher“ mit allen Sounds der SD-Karte, Auswahlliste je Platz, Hochladen und Löschen. Neuer Lua-Ordner „Sound-Zuordnung“ (Felder 182–185).
- Vorhandene `loop.wav` … `sound24.wav` bleiben auf ihren Plätzen, die Zuordnung steht im Export/Backup.
- Noch nicht auf Hardware getestet.

## v7.23 (RC_Common 1.3.0)
- Fix: lange Lua-Auswahlfelder (Port-B-Baudrate) kommen vollständig an (Chunk-Fix).
- Ordner zeigen ihren Wert, z. B. „Motor (L 3)“. Felder ohne Wirkung werden ausgeblendet, Feldnummern unverändert.
- RC-System im Lua nur noch Anzeige (Umstellen in der Web-UI), sonst schaltete man sich per Lua das Lua selbst ab.

## v7.22
- Lua: Kanal-Felder (Motor, Sounds, Speed) bleiben bei Quelle „Aus“, „Dauer“ oder ohne Pin gesperrte Zahlenfelder statt Info „Deaktiviert“ (sonst erst nach Verlassen des Menüs änderbar).

## v7.21 (RC_Common 1.1.0)
- Gemeinsame Basis RC_Common (gleich in Multiswitch und Soundmodul Mini). Arduino-ESP32-Core 3.0.7 (PlatformIO über pioarduino) statt 2.0.17.
- CRSF-Bibliothek 1.1.0 mit Router: Port B mit Rolle CRSF reicht Frames zwischen Port A und Port B weiter (Modulkette).
- Port-B-Rollen mit gemeinsamen Nummern: Aus, CRSF, S.Port, GPS, Raw (Hott entfällt). Alter Wert wird umgerechnet. Lua-Feld 171 heißt jetzt „Port B Rolle“.
- Gemeinsame NVS-Schlüssel, Lua-Menü als Tabelle (`buildLuaMenu()`), Feld-IDs unverändert.
- Neu: SBUS-Zeitlimit 2 s (vorher nur Failsafe-Bit).
- Neu: GPS-Baudrate „Auto“ (sucht die Rate, stellt das GPS auf 115200 Baud / 10 Hz). Port C (SoftwareSerial) höchstens 38400.
- Web-API: `portb_role` statt `portb_mode` (alte Sicherungen werden umgerechnet).
- Entfernt: `port_function.*`, `lib/port_registry`, `test/test_native`, `test/test_crsf` (Tests jetzt in RC_Common).

## v7.20
- Port B kann zusätzlich die Rolle GPS übernehmen (Hardware-UART GPIO32/33). Steht Port B auf GPS, bleibt Port C aus.

## v7.19
- CRSF-Code als gemeinsame Bibliothek `src/CRSF_ESP32/` (v1.0.0, auch im Multiswitch).
- Fixes laut CRSF-Spezifikation: Empfangs-Parser verliert keine Frames mehr, Link-Statistik korrekt, Command-CRC (0xBA) korrigiert, FOLDER-Eintrag ohne überzähliges Byte.

## v7.18
- Fix: CRSF „Parameter Version Number“ im DEVICE_INFO war fest 0. Jetzt die Firmware-Version, damit TBS Agent geänderte Lua-Felder neu einliest.

## v7.17
- Fix: Lautstärkeänderung während einer laufenden Web-Testwiedergabe wirkt sofort.

## v7.16
- SD-Aktivitäts-Cooldown vor NVS-Schreibvorgängen (Brownout-Reset-Loop bei Modul ohne Stützkondensator). Alle Speicherpfade über den verzögerten Schreibvorgang in `loop()`.

## v7.15
- Kein sofortiger `enableAP()`-Aufruf mehr aus Web-/CRSF-Handlern.

## v7.14
- Neu: „WLAN dauerhaft an“ (`config.WifiAlwaysOn`, Vorgabe an, Lua-Feld 181).

## v7.11 – v7.13
- Rücknahme von v7.07–v7.10. Datei-Handles werden beim Upload freigegeben statt reserviert, Upload-Diagnose, Klartext-Fehlermeldungen.

## v7.07 – v7.10 (zurückgezogen)
- Anhebung von `max_files` zerstörte den WLAN-Start (siehe README, „Hinweis für Mitentwickler“).

## v7.06
- Sound-Upload abgesichert: Datei wird vor dem Ersetzen geschlossen und danach neu geladen.

## v7.04 / v7.05
- MKan auch bei SBUS-Betrieb, über zwei SBUS-Gruppenkanäle.

## v7.00
- Eigenständiges Projekt (Fork von v6.12). WLAN manuell schaltbar und Auto-Failsafe.
