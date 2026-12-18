# Lernzettel 4: C-Themen im Überblick
Geräte (13), Monitore (19), Nachrichten/CSP (21), STM, IPC, Sockets (22), Netze (23–24b), Sicherheit (25). **Pro Frage ein bis zwei Sätze reichen.** Erst lernen, wenn A und B sitzen.

## Stapel 13: Geräte, Treiber, Booten
- **Geräte-Controller:** Elektronik am Gerät, übersetzt zwischen Gerät und Bus. Hat Register (Befehl, Status, Daten), puffert Daten, meldet Fertig per Interrupt.
- **Einheitliche Schnittstelle:** Programme nutzen open/read/write/close/ioctl für alle Geräte. Unix: Gerätedateien in /dev, Block- und Zeichengeräte, Major-Nummer = Treiber, Minor-Nummer = konkretes Gerät.
- **Gerätetreiber:** Kernmodul, das ein bestimmtes Gerät ansteuert: Controller programmieren, Interrupts behandeln, Fehler behandeln, Daten puffern. Verbirgt Gerätedetails vor dem Rest des Kerns.
- **Warteschlangen:** Gerät ist langsamer als CPU und nur einmal vorhanden. Aufträge werden eingereiht, Prozess kann schlafen, der Treiber kann umsortieren (Fahrstuhl).
- **DMA vs. Programmed I/O:** PIO: CPU kopiert jedes Wort selbst (blockiert die CPU). DMA: DMA-Controller überträgt direkt zwischen Gerät und Speicher, CPU bekommt am Ende nur einen Interrupt.
- **Terminal-Treiber parametrisiert:** Weil Terminals und Nutzungsarten verschieden sind. Parameter: Baudrate, Echo an/aus, kanonischer Modus (Zeilenpuffer, Backspace) vs. Raw-Modus, Sonderzeichen (Strg-C → SIGINT).
- **Booten:** Firmware (BIOS/UEFI) testet Hardware → Bootloader von Platte → Kern laden und starten → Geräte erkennen, Treiber initialisieren → Wurzeldateisystem einhängen → init (PID 1) starten → Dienste, Login.

## Stapel 19: Monitore
- **Monitor:** Sprachkonstrukt aus gemeinsamen Daten + Prozeduren, in dem sich **höchstens ein Prozess gleichzeitig** befindet. Der Ausschluss ist automatisch, man kann P/V nicht vergessen.
- **Betreten:** beim Aufruf einer Monitorprozedur, wenn er frei ist. **Verlassen:** beim Ende der Prozedur oder bei wait() auf einer Bedingungsvariable (gibt Monitor frei). signal() weckt einen Wartenden.
- **Modellierbar mit:** Semaphoren bzw. Locks (für den Ausschluss) und Ereignisvariablen (zum Warten).

## Stapel 21: Nachrichtenaustausch
- **Synchron:** Sender blockiert, bis der Empfänger die Nachricht annimmt (Rendezvous, kein Puffer). **Asynchron:** Sender gibt Nachricht in einen Puffer und läuft weiter. Abbildbar: asynchron = synchron + Pufferprozess dazwischen; synchron = asynchron + Bestätigungsnachricht, auf die man wartet.
- **Mit Semaphoren:** asynchron = Erzeuger/Verbraucher (Empfänger macht P, Sender V). Synchron = zusätzlich wartet der Sender mit P auf ein V des Empfängers.
- **Kanäle/Ports:** benannte Kommunikationsendpunkte, damit man nicht direkt an einen bestimmten Prozess senden muss. Entkoppeln Sender und Empfänger.
- **Guarded Command:** Anweisung mit Wächterbedingung (`Bedingung → Aktion`). Aus mehreren aktivierten wird nichtdeterministisch eine gewählt. Interessant, weil man auf **mehrere mögliche Nachrichten gleichzeitig** warten kann und die nimmt, die zuerst kommt.
- **CSP-Sieb des Eratosthenes:** Kette von Prozessen, je einer pro Primzahl filtert Vielfache. Nachteile: sehr viele Prozesse, jede Zahl wird durch viele Prozesse gereicht (viel Kommunikationsaufwand), sequentielle Kette als Flaschenhals.

## Stapel 22: STM, IPC, Sockets
- **STM:** Speicherzugriffe werden wie Datenbank-Transaktionen ausgeführt: optimistisch ohne Locks, am Ende geprüft, ob es Konflikte gab. Bei Konflikt verwerfen und wiederholen. Keine Deadlocks, aber Overhead.
- **Pipes:** unidirektional, nur zwischen verwandten Prozessen (über fork geerbt), kein Name. **Named Pipes (FIFO):** wie Pipe, aber mit Namen im Dateisystem → auch unverwandte Prozesse auf demselben Rechner. **Sockets:** bidirektional, auch über das Netzwerk, verschiedene Protokolle (TCP, UDP).
- **Sockets und Dateischnittstelle:** socket() liefert einen Filedeskriptor, dann geht read/write/close wie bei Dateien. Spezielle Aufrufe nur zum Aufbau: bind, listen, accept, connect.
- **Adressierung:** IP-Adresse + Portnummer (Internet-Sockets), oder Pfad im Dateisystem (Unix-Domain-Sockets).
- **Korridor-Algorithmus / select:** Prozess übergibt eine Menge von Deskriptoren und wartet blockierend, bis auf mindestens einem etwas anliegt. Dann bedient er die bereiten. So überwacht ein Prozess viele Eingabequellen ohne aktives Warten und ohne einen Thread pro Quelle.

## Stapel 23–24b: Netze
- **Kommunikationsprobleme und Lösungen:** Verlust → Bestätigung + Wiederholung. Verfälschung → Prüfsummen. Reihenfolge vertauscht → Sequenznummern. Duplikate → Sequenznummern. Überlast → Fluss- und Staukontrolle. Heterogenität → einheitliche Formate/Protokolle.
- **Topologien:** Bus (einfach, ein Medium, Kollisionen), Stern (zentraler Knoten, einfach, Single Point of Failure), Ring (Weitergabe, Ausfall eines Knotens kritisch), Masche (redundant, teuer), Baum.
- **Bedeutung von IP:** einheitliche Vermittlungsschicht über allen Netztechniken („Sanduhr“), weltweite Adressierung und Routing zwischen Netzen.
- **RPC:** Aufruf einer Prozedur auf einem anderen Rechner, sieht aus wie ein lokaler Aufruf. Übergeben: Zielrechner/Dienst, Prozedurkennung, Parameter (marshalled, also in ein Netzformat verpackt), Rückgabe kommt als Antwortnachricht. Stubs übernehmen das Verpacken.
- **Protokoll:** Regeln für Format, Bedeutung und Reihenfolge von Nachrichten zwischen Kommunikationspartnern.
- **Protokollhierarchie:** Jede Schicht fügt beim Senden ihren Header hinzu (Kapselung) und nutzt die Dienste der darunterliegenden: Anwendung → TCP → IP → Ethernet. Beim Empfänger wird Schicht für Schicht ausgepackt.
- **IP-Adresse:** Netzanteil + Hostanteil (Präfix/Netzmaske, z. B. /24).
- **IPv4 vs. IPv6:** 32 vs. 128 Bit Adressen, IPv6 hat vereinfachten Header, kein NAT nötig, Autokonfiguration, keine Fragmentierung durch Router.
- **TTL:** wird von jedem Router heruntergezählt, bei 0 Paket verwerfen. Verhindert, dass Pakete bei Routing-Schleifen ewig kreisen.
- **TCP:** zuverlässiger, geordneter Bytestrom: Verbindungsaufbau (3-Wege-Handshake), Bestätigungen und Wiederholung, Sequenznummern, Flusskontrolle (Empfangsfenster), Staukontrolle, Ports für Anwendungen.
- **TCP-Bestätigung:** kumulative ACKs mit der nächsten erwarteten Bytenummer. Bleibt ein ACK aus (Timeout) oder kommen doppelte ACKs, wird neu gesendet. Schiebefenster: mehrere Segmente unbestätigt unterwegs.
- **Staukontrolle:** schützt das Netz vor Überlast. Staufenster: Slow Start (exponentiell wachsen), dann linear erhöhen; bei Verlust stark verkleinern (AIMD).
- **DNS:** übersetzt Namen in IP-Adressen (und umgekehrt), außerdem Mailserver (MX) u. a. Hierarchisch und verteilt.
- **URL:** eindeutige Adresse einer Ressource: Schema://Host:Port/Pfad?Query.
- **HTTP:** textbasiertes Anfrage-Antwort-Protokoll über TCP. Anfrage: Methode (GET, POST), Pfad, Version, Header, Leerzeile, ggf. Body. Antwort: Statuszeile (200, 404), Header, Body. Zustandslos.

## Stapel 25: Sicherheit
- **Angriffe:** absichtlich (Schadsoftware, Abhören, Passwortraten, DoS, Manipulation), unabsichtlich (Hardwaredefekt, Stromausfall, Bedienfehler, Softwarefehler).
- **Schutzziele:** Vertraulichkeit, Integrität, Verfügbarkeit, dazu Authentizität und Verbindlichkeit (Nichtabstreitbarkeit).
- **Sicherheitspolitik:** Regeln, wer was mit welchen Objekten darf und welche Schutzziele gelten.
- **Authentifizierung:** Wissen (Passwort, PIN), Besitz (Karte, Token, Handy), Sein (Biometrie).
- **Zugriffskontrollmatrix:** Zeilen = Subjekte (Nutzer/Prozesse), Spalten = Objekte (Dateien), Einträge = Rechte. Unix speichert spaltenweise als ACL in stark vereinfachter Form: nur Eigentümer, Gruppe, Andere, je rwx.
- **Passwörter nicht genug:** Raten, Wörterbuchangriffe, Brute Force, Abhören, Phishing, Wiederverwendung, Leaks. (→ euer PDF-Cracking in UEB10)
- **Zwei-Faktor:** zwei verschiedene Kategorien kombinieren (z. B. Passwort + Handy). Sicherer, weil ein Angreifer beide unabhängig erbeuten müsste.
- **Symmetrisch:** derselbe geheime Schlüssel zum Ver- und Entschlüsseln (AES). Schnell. Problem: Schlüssel muss sicher ausgetauscht werden, n Teilnehmer brauchen n(n−1)/2 Schlüssel.
- **Diffie-Hellman:** Verfahren, mit dem zwei Partner über einen unsicheren Kanal einen gemeinsamen geheimen Schlüssel vereinbaren, ohne ihn zu übertragen (diskreter Logarithmus). Allein ohne Authentisierung anfällig für Man-in-the-Middle.
- **Asymmetrisch:** Schlüsselpaar aus öffentlichem und privatem Schlüssel (RSA). Vertraulichkeit: mit dem öffentlichen Schlüssel des Empfängers verschlüsseln, nur er kann mit dem privaten entschlüsseln. Langsam.
- **Mischformen (hybrid):** Asymmetrisch nur zum Austausch eines zufälligen Sitzungsschlüssels, Daten dann schnell symmetrisch (TLS, S/MIME).
- **Zertifikat:** von einer vertrauenswürdigen Zertifizierungsstelle (CA) signierte Bestätigung, dass ein öffentlicher Schlüssel zu einer Identität gehört. Mindestens: Name des Inhabers, öffentlicher Schlüssel, Aussteller, Gültigkeitszeitraum, Signatur der CA. Brauchbar, wenn man der CA vertraut (Wurzelzertifikat), es gültig und nicht widerrufen ist und der Name passt.
- **S/MIME:** Standard zum Verschlüsseln und Signieren von E-Mails mit Zertifikaten.
- **Digitale Unterschrift:** Hashwert der Nachricht bilden und mit dem **privaten** Schlüssel des Absenders verschlüsseln. Prüfen: mit dem öffentlichen Schlüssel entschlüsseln und mit dem selbst berechneten Hash vergleichen. Liefert Integrität und Authentizität.

### Kam so dran: „Wie stellt man sicher, dass eine Mail unterwegs nicht mitgelesen oder verändert wird?“
**Antwort in einem Zug:** Jeder Teilnehmer hat ein Schlüsselpaar, einen **öffentlichen** und einen **privaten** Schlüssel. Damit der Absender weiß, dass der öffentliche Schlüssel wirklich dem Empfänger gehört, gibt es ein **Zertifikat** einer CA. *Vertraulichkeit:* Der Absender erzeugt einen zufälligen symmetrischen Sitzungsschlüssel, verschlüsselt die Mail damit (schnell) und verschlüsselt den Sitzungsschlüssel mit dem **öffentlichen Schlüssel des Empfängers** (hybrides Verfahren). Nur der Empfänger kann ihn mit seinem privaten Schlüssel entschlüsseln. *Integrität/Authentizität:* Der Absender bildet einen Hash der Mail und verschlüsselt ihn mit **seinem privaten Schlüssel** (Signatur). Der Empfänger prüft sie mit dem öffentlichen Schlüssel des Absenders. Standard dafür: **S/MIME** (oder PGP).
