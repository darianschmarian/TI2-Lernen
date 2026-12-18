# Bootcamp-Ergänzung: Was der neue Prüfungsbericht verlangt
Zwei weitere Kommilitonen berichten: **Fragen auswendig reicht nicht, man muss verstehen und anwenden.** Der Ablauf ist ein Einstieg mit einer kleinen Frage („Was ist ein Prozess?“). Dann folgt eine mittelschwere Frage, z. B. die Zustände *ausführlich mit Queues*. Danach wird auf Papier skizziert. Schwerpunkte waren **Betriebssystem und seine Funktionen, Paging mit Hex-Adressrechnung, Nebenläufigkeit (was, Probleme, Lösung mit Lock), IP und Internet, WWW-Bausteine**. Petrinetze kamen eher beim Prüfer Olaf, bei Stephanie nicht. Dieses Heft deckt genau die Lücken ab, die die Hefte 01 bis 03 noch hatten. Bearbeite es am Donnerstag in Block 3.

## 1. Was ist ein Betriebssystem, was sind seine Funktionen?
Ein Betriebssystem ist die Software, die zwischen Hardware und Anwendungen liegt. Es hat **zwei Hauptaufgaben**:
- **Betriebsmittel verwalten:** CPU, Hauptspeicher, Platten und Geräte werden auf viele Prozesse aufgeteilt, gerecht und geschützt.
- **Eine abstrakte (erweiterte) Maschine bereitstellen:** Statt Plattenblöcken sieht das Programm Dateien, statt einer CPU mit Interrupts sieht es Prozesse, die scheinbar allein laufen, und statt physischer Adressen einen eigenen virtuellen Adressraum.

**Die Funktionen einzeln, jeweils mit dem Begriff aus der Vorlesung:**

| Funktion | Was das BS tut | Stichwort für die Brücke |
|---|---|---|
| Prozessverwaltung | Prozesse erzeugen (fork/exec), beenden, Zustände führen, Scheduling | Zustände, Run-Queue, Zeitscheibe |
| Speicherverwaltung | virtueller Speicher, Paging, Page Fault, Verdrängung | Seitentabelle, Clock |
| Dateisystem | Dateien und Verzeichnisse auf Blöcke abbilden | Inode, Puffer-Cache |
| Ein-/Ausgabe | Gerätetreiber, Interrupts, Puffer | Platte vs. SSD, Interrupt |
| Synchronisation und Kommunikation | Locks, Semaphore, Pipes, Sockets | kritischer Abschnitt |
| Schutz | Kernel-Mode vs. User-Mode, getrennte Adressräume, Zugriffsrechte | Systemaufruf/Trap |

**Wie das zusammenhängt:** Anwendungen dürfen die Hardware nicht direkt anfassen, weil sie im **User-Mode** laufen. Sie bitten den Kern über einen **Systemaufruf** um einen Dienst. Ein Systemaufruf ist ein **Trap**, er schaltet in den **Kernel-Mode**. Der Kern selbst wird von außen über **Interrupts** angestoßen, z. B. vom Timer (Zeitscheibe vorbei) oder von der Platte (Daten sind da).

**F: Was ist ein Betriebssystem und wozu braucht man es?**
Es verwaltet die Betriebsmittel und stellt den Programmen eine bequeme, abstrakte Maschine bereit. Ohne BS müsste jedes Programm selbst die Platte ansteuern und könnte andere Programme stören. Mit BS bekommt jeder Prozess scheinbar eine eigene CPU und einen eigenen Speicher, und die Prozesse sind voneinander geschützt.

**F: Woran merkt man, dass das BS „schützt“?**
An drei Stellen. Erstens am Modus: Privilegierte Befehle gehen nur im Kernel-Mode. Zweitens am Speicher: Jeder Prozess hat eigene Seitentabellen und kommt nicht an fremde Page Frames. Drittens an den Zugriffsrechten im Dateisystem. Ein Prozess, der unerlaubt zugreift, löst einen Trap aus, und der Kern beendet ihn z. B. mit einem Segmentation Fault.

## 2. Paging mit Hex-Adressen rechnen ✏️
Hier wird **angewendet**: Er gibt dir eine virtuelle Adresse und eine Seitentabelle, du rechnest die physische Adresse aus und erklärst dabei jeden Schritt.

**Rezept (laut mitsprechen):**
1. **Seitengröße → Offset-Bits.** 4 KiB = 2^12 → 12 Bit Offset. 1 KiB = 2^10 → 10 Bit. 8 KiB = 2^13 → 13 Bit.
2. **Adresse teilen:** obere Bits = **Page-Nummer**, untere Bits = **Offset**. Eine Hex-Ziffer sind genau 4 Bit. Ist die Offset-Breite ein Vielfaches von 4 (12 Bit), sind es einfach die letzten 3 Hex-Ziffern. Sonst schreibst du die Adresse **binär** hin und schneidest dort.
3. **Seitentabelle nachsehen:** Ist das Valid-Bit 1, steht dort die Page-Frame-Nummer. Ist es 0, gibt es einen **Page Fault** (dann Ablauf aus Heft 02, A2).
4. **Zusammensetzen:** physische Adresse = Frame-Nummer · Seitengröße + Offset. Anders gesagt: Frame-Nummer vorne, Offset **unverändert** hinten dran.

**Merksatz:** Der Offset wird nie umgerechnet. Er ist die Position *innerhalb* der Seite, und Page und Page Frame sind gleich groß.

**Beispiel A (glatt, 4 KiB):** Die virtuelle Adresse ist `0x3A7F`. Der Offset ist `0xA7F` (letzte 3 Ziffern), die Page ist `3`. Die Tabelle sagt Page 3 → Frame 7. Die physische Adresse ist **`0x7A7F`**.

**Beispiel B (krumm, 1 KiB = 10 Bit Offset):** Die virtuelle Adresse ist `0x1F3C`.
```
0x1F3C = 0001 1111 0011 1100
         000111 | 11 0011 1100
         Page 7 | Offset 0x33C
```
Die Tabelle sagt Page 7 → Frame `0x12`. Physisch: `0x12 · 0x400 + 0x33C = 0x4800 + 0x33C =` **`0x4B3C`**.

**Beispiel C (8 KiB = 13 Bit):** `0x5ABC = 010 | 1 1010 1011 1100` → Page 2, Offset `0x1ABC`. Page 2 → Frame 5: `5 · 0x2000 + 0x1ABC = 0xA000 + 0x1ABC =` **`0xBABC`**.

**Typische Nachfragen:**
- *Wie viele Seiten hat der Adressraum?* Bei 32 Bit Adressen und 4 KiB Seiten bleiben 20 Bit Page-Nummer, also 2^20 ≈ 1 Mio. Einträge pro Seitentabelle. Deshalb gibt es mehrstufige Tabellen.
- *Wer rechnet das?* Die **MMU** in Hardware bei jedem Speicherzugriff. Damit das schnell geht, puffert der **TLB** die zuletzt benutzten Übersetzungen. Das BS füllt nur die Seitentabellen und behandelt Page Faults.
- *Was, wenn Valid = 0?* Dann löst die MMU einen Page Fault aus, also einen Trap. Der Kern holt die Seite von der Platte, trägt den Frame ein und wiederholt den Befehl.

**F: Rechne mir die Adresse aus und erkläre dabei.** (Antwortmuster)
„Die Seite ist 4 KiB groß, also 2 hoch 12, also sind die unteren 12 Bit der Offset. Das sind genau die letzten drei Hex-Ziffern. Der Rest ist die Page-Nummer, hier 3. In der Seitentabelle steht für Page 3 das Valid-Bit auf 1 und der Page Frame 7. Den Offset übernehme ich unverändert, also ist die physische Adresse 0x7A7F. Wäre das Valid-Bit 0 gewesen, hätte es einen Page Fault gegeben.“

## 3. IP und Internet
**Internet = Netz aus Netzen.** Viele unterschiedliche lokale Netze (Ethernet, WLAN, Mobilfunk) werden über **Router** verbunden. Damit das trotz verschiedener Technik funktioniert, gibt es **eine** gemeinsame Vermittlungsschicht: **IP**. Das ist die „Sanduhr“: Oben gibt es viele Anwendungen, unten viele Netztechniken, und in der Mitte nur IP.

**Was IP leistet:**
- **Weltweite Adressierung:** Jede Schnittstelle hat eine IP-Adresse, aufgeteilt in einen **Netzanteil und einen Hostanteil** (Präfix, z. B. /24). Router schauen nur auf den Netzanteil, so bleiben die Routing-Tabellen klein.
- **Routing:** Jedes Paket (**Datagramm**) wird einzeln, Router für Router, weitergereicht. Jeder Router entscheidet anhand seiner Tabelle nur den nächsten Schritt.
- **Verbindungslos, „best effort“:** Pakete können verloren gehen, sich überholen oder doppelt ankommen. IP garantiert nichts.
- **TTL:** Jeder Router zählt sie herunter. Bei 0 wird das Paket verworfen, damit es bei Routing-Schleifen nicht ewig kreist.
- **IPv4 vs. IPv6:** 32 vs. 128 Bit. IPv6 behebt die Adressknappheit, hat einen einfacheren Header, und Router fragmentieren nicht mehr.

**Schichten und Kapselung:** Beim Senden gibt jede Schicht ihren Header dazu: Anwendung (HTTP) → **TCP** (Ports, Zuverlässigkeit) → **IP** (Adressen, Routing) → Ethernet (nächster Knoten). Beim Empfänger wird in umgekehrter Reihenfolge ausgepackt.
```
[Eth-Header [IP-Header [TCP-Header [HTTP: GET /index.html]]]]
```
**TCP macht aus IP etwas Zuverlässiges:** Es gibt einen Verbindungsaufbau mit 3-Wege-Handshake, Sequenznummern, Bestätigungen (ACK) mit Wiederholung bei Timeout, Flusskontrolle und Staukontrolle. **UDP** ist dagegen nur IP plus Ports, ohne Garantien, z. B. für DNS oder Streaming.

**F: Was ist die Aufgabe von IP?**
IP verbindet unterschiedliche Netze zu einem Internet. Es gibt jedem Rechner eine weltweit eindeutige Adresse und leitet Datagramme über Router zum Ziel. Das passiert verbindungslos und ohne Garantie. Zuverlässigkeit liefert erst TCP darüber.

**F: Wie findet ein Paket seinen Weg?**
Der Absender schaut, ob das Ziel im eigenen Netz liegt, also ob der Netzanteil gleich ist. Wenn ja, schickt er es direkt, sonst an den Default-Router. Jeder Router sucht in seiner Routing-Tabelle den passenden Netzanteil, zählt die TTL herunter und gibt das Paket an den nächsten Router weiter, bis es im Zielnetz ist.

## 4. Die drei Bausteine des WWW
Das Web ist ein **Dienst auf dem Internet**, kein eigenes Netz. Es folgt dem **Client-Server-Modell**: Der Browser ist der Client, der Webserver hält die Ressourcen. Die Idee besteht aus **drei Bausteinen**:

1. **URL/URI, die eindeutige Bezeichnung:** Jedes Web-Objekt hat einen Namen, der auch den Ort enthält. Er besteht aus **Zugangsprotokoll** (http/https), **DNS-Name des Servers** und **lokalem Bezeichner** auf dem Server, optional mit Port, Anfrage nach `?` und Anker nach `#`. URI ist der Oberbegriff.
2. **HTML, das Dokumentformat:** Text mit **Auszeichnungen (Tags)** in spitzen Klammern, mit Start- und End-Tag, z. B. `<h1>…</h1>`, `<p>`, `<ul><li>`. Es gibt einen Kopf (`<head>`, Titel) und einen Rumpf (`<body>`). Die Tags ergeben eine **hierarchische logische Struktur**. Bilder sind **ausgelagert** und per URL eingebunden. **Links** (`<a href="URL">`) verweisen auf andere Dokumente, das ist der *Hypertext*.
3. **HTTP, das Übertragungsprotokoll:** Es ist ein textbasiertes **Anfrage-Antwort-Protokoll über TCP** (Port 80, bei https 443 mit TLS). Die Kommandos sind **GET** (holen), **PUT** (ablegen), **POST** (Formular schicken) und **DELETE**. Die Antwort hat einen **dreistelligen Code**, dessen erste Ziffer die Art angibt: 1 in Arbeit, **2 OK**, 3 Umleitung, **4 Clientfehler (404 Not Found)**, 5 Serverfehler. Dazu kommen **Kopfzeilen** mit Metainformation (Typ, Sprache, Länge) und dann der Inhalt.

**Ablauf beim Aufruf von `https://www.uni-bremen.de/studium/index.html`, alles zusammen:**
```
Browser ──DNS──► "www.uni-bremen.de" → IP-Adresse
Browser ──TCP-Verbindung (Port 443, + TLS)──► Server
Browser ── GET /studium/index.html ──► Server
Browser ◄── 200 OK, Content-Type: text/html, <html>… ── Server
Browser liest HTML, findet <img src=…> → weitere GETs für die Bilder
```
**Schwäche des frühen HTTP (das ist Verständnis, gut zum Ausbauen):** Pro TCP-Verbindung wurde nur ein Objekt geholt. Eine Seite mit drei Bildern brauchte also vier Verbindungen, die jeweils mit Slow Start beginnen. Außerdem gab es keine Metadaten und nur einen Webserver pro IP-Adresse. Spätere Versionen halten die Verbindung offen und senden den Rechnernamen im `Host`-Header mit.

**F: Was sind die Bausteine des WWW?**
Das sind drei. URLs geben jedem Objekt einen eindeutigen Namen samt Ort. HTML ist das Dokumentformat mit Tags und Links zwischen Dokumenten. HTTP ist das Protokoll, mit dem der Browser die Objekte per GET vom Webserver holt. Das Ganze läuft als Client-Server-Anwendung über TCP/IP.

**F: Was ist der Unterschied zwischen Internet und WWW?**
Das Internet ist die Infrastruktur, also die über IP verbundenen Netze. Das WWW ist ein Dienst, der darauf läuft, genauso wie E-Mail. Das Web nutzt das Internet über TCP und DNS.

## 5. Nebenläufigkeit als roter Faden (Was → Problem → Lösung)
Der Bericht sagt, er will genau diese **Kette** hören, nicht einzelne Definitionen. Übe sie als *eine* zusammenhängende Antwort (Details in Heft 02, B1–B3):

1. **Was:** Mehrere Prozesse oder Threads laufen *gleichzeitig* oder verzahnt (Zeitscheiben, mehrere Kerne, Interrupts) und greifen auf **gemeinsame Daten** zu.
2. **Problem:** Eine **Race Condition**. `zaehler++` ist eigentlich Lesen, Erhöhen, Schreiben. Wird zwischen diesen Schritten umgeschaltet, geht ein Update verloren. Das Ergebnis hängt dann von der zufälligen Reihenfolge ab.
3. **Begriff:** Der Codeteil, der die gemeinsamen Daten anfasst, ist der **kritische Abschnitt**. Er muss unter **wechselseitigem Ausschluss** laufen.
4. **Lösung:** Ein **Lock (Mutex)**. `lock()` vor dem Abschnitt, `unlock()` danach. Ist das Lock belegt, wartet der Prozess. Beim **spin_lock** wartet er aktiv, beim **block_lock** schläft er per `sleepl()`. Das Prüfen und Setzen muss **atomar** sein, z. B. Test-and-Set, sonst entsteht wieder eine Race Condition.
5. **Neue Probleme durch die Lösung:** **Verklemmung**, wenn zwei Prozesse zwei Locks in umgekehrter Reihenfolge holen. **Lost Wakeup**, wenn das Wecken passiert, bevor der andere schläft. **Bedingtes Warten** (Puffer leer oder voll) braucht zusätzlich Ereignisvariablen oder **Semaphore**.
6. **Anwendung:** Erzeuger/Verbraucher mit Lock, als Skizze aus Heft 04, Tutorial 4.

**Ablauf-Strategie für die Prüfung (aus dem Bericht):**
- **Einstieg kurz und sicher:** „Ein Prozess ist ein Programm in Ausführung, mit eigenem Adressraum, Registern, Befehlszähler und Verwaltungsdaten im Prozesskontrollblock.“
- **Mittlere Frage ausführlich:** Bei den Zuständen **immer die Queues nennen**. Bereite Prozesse stehen in der **Run-Queue** (nach Priorität), blockierte in der **Sleep-Queue** (nach Wartekanal). Erkläre, *wer* was auslöst: Der Scheduler wählt aus der Run-Queue, der Timer-Interrupt verdrängt, `wakeup` stellt aus der Sleep-Queue zurück in die Run-Queue.
- **Skizze:** Stift sofort nehmen und beim Zeichnen sprechen. Das zeigt Verständnis.
- **Prüferabhängig:** Bei Olaf mit Petrinetzen rechnen. Die letzten Themen (Netze, Web) kommen eher, wenn es auf eine gute Note zugeht. Sie stehen hier trotzdem, weil die zweite Liste IP und WWW ausdrücklich nennt.

## Selbsttest (abdecken, laut antworten)
1. Zwei Hauptaufgaben eines BS und vier Funktionen mit je einem Beispiel?
2. 4 KiB Seiten, Adresse `0x2C10`, Page 2 → Frame `0xB`. Physisch? *(0xBC10)*
3. 1 KiB Seiten, Adresse `0x0D21`. Page und Offset? *(0000 1101 0010 0001 → Page 3, Offset 0x121)*
4. Warum braucht man TCP, wenn es doch IP gibt?
5. Was passiert vom Eintippen einer URL bis zur fertigen Seite, in fünf Sätzen?
6. Nebenläufigkeit: Kette Was → Problem → Lösung → neue Probleme in zwei Minuten am Stück.
