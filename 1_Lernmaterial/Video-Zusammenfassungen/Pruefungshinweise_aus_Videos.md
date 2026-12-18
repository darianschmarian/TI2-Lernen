# TI2: Zusammenfassung der Vorlesungstranskripte nach Themen

Prüfung: Fachgespräch Fr 18.12.2026, 14:00 · ca. 15–20 Min · 70 % der Note

**Quellen:** Kurzvideos zu den Folien (WiSe 24/25, Stapel 00–26) als Grundlage, ergänzt um die Live-Vorlesungen WiSe 25/26 und WiSe 26/27. Wo Videos dasselbe Thema behandeln, ist alles zu **einer** Erklärung zusammengeführt. Die Prüfungsberichte der Kommilitonen (WhatsApp) sind eingearbeitet, siehe `TI2_Themen_und_Lernplan.md`.

**Aufbau pro Thema:** Kernidee → Erklärung mit dem *Warum* → was der Dozent betont → typische Prüferfrage mit Musterantwort (so formuliert, dass du sie laut sagen kannst).

---

## 0. Was der Dozent selbst über die Prüfung sagt

Ich habe alle Transkripte nach „Prüfung, Fachgespräch, Klausur, wichtig, gerne gefragt, merken Sie sich …“ durchsucht. Ergebnis: Der Dozent sagt in den Vorlesungen **nie** „das kommt in der Prüfung dran“. Die einzigen direkten Aussagen stehen im Orga-Video (Stapel 00) und im Ausblick (Stapel 26):

- **Grundlage des Fachgesprächs** sind „der Stoff der Übungszettel und natürlich auch die Frage-Listen in den Folien, wobei ich nicht genau diese Fragen stellen werde. Wer diese allerdings gut beantworten kann, ist auf jeden Fall gut vorbereitet.“ (Stapel 26)
- **Typische Aufgaben:** „ein bestimmtes Konzept erläutern oder auf ein einfaches Szenario anwenden“, vergleichbar mit den **kleinen Aufgaben am Ende jedes Folienteils** (Prozessbaum zeichnen, Scheduling-Tabelle füllen, Adresse umrechnen …).
- Die Verständnisfragen am Ende jedes Teils sind laut Stapel 01 „eine Hilfe bei der Vorbereitung auf das Fachgespräch“.
- Wiederholung (falls nicht bestanden): einzeln, ca. 15 Minuten, im Sommersemester.

**Was er in den Vorlesungen mit „ganz wichtig ist …“ hervorhebt** (das sind die Stellen, an denen er selbst Gewicht legt; sie sind unten im jeweiligen Thema eingebaut):
- Prozessumschaltung bedeutet **immer**, dass Betriebssystem-Code aktiviert wird (Kernel-Mode).
- Bei Paging: die **Nummer der Page steht nicht im Page-Table-Eintrag**, sie ist der Index.
- Das **Working Set** eines Prozesses soll immer im Hauptspeicher sein.
- Bei Locks: **was als kritisch gilt, muss vollständig zwischen lock und unlock stehen**; das Mutex-Objekt muss **global** (für alle Beteiligten dasselbe) sein; auch wenn eine Bedingung nicht erfüllt ist, muss der kritische Abschnitt **wieder verlassen** (unlock) werden.
- Wakeup muss auf **genau demselben** Ereignis/Objekt passieren, auf dem geschlafen wurde.
- Der Dateiname steht **nicht im Inode**, sondern im Verzeichnis.
- Zertifikate: immer prüfen, ob das Zertifikat **noch gültig** ist und ob man der CA vertraut.

---

## 1. Prozesse: Begriff, Eigenschaften, Zustände

### Kernidee
Ein **Prozess ist ein Programm in Ausführung**, das vom Betriebssystem verwaltet wird. Das Programm ist nur die Datei (der Code); der Prozess ist die laufende Instanz mit eigenem Zustand. Das Betriebssystem vermittelt **jeden** Zugriff des Prozesses auf Betriebsmittel (CPU, Speicher, Dateien, Geräte) über Systemaufrufe.

### Was gehört zu einem Prozess? (= „Eigenschaften“, danach wurde gefragt)
- **Eigener virtueller Adressraum**: Text- (Code), Daten- und Stacksegment. Jeder Prozess „glaubt“, den ganzen Adressraum für sich zu haben.
- **Verwaltungsdaten im Kern**: Eintrag in der **Prozesstabelle** (proc-Struktur: PID, Zustand, Priorität, Vaterprozess (PPID), Signale …) und die **User Area** (geöffnete Dateien, aktuelles Verzeichnis, gesicherter Kontext …).
- **Prozess-ID (PID)** und Platz in der **Prozesshierarchie** (jeder Prozess hat einen Vater; Urahn ist `init` mit PID 1).
- **Zustand** (siehe unten), **Priorität** (nice-Wert + CPU-Konto).
- Geöffnete Dateien, Umgebungsvariablen, Kommunikationsobjekte (Pipes).

### Prozesszustände (Unix-Modell, zusammengesetzt aus Stapel 5, 6, 7)
| Zustand | Bedeutung |
|---|---|
| **created** | gerade durch `fork` entstanden, geht sofort über nach ready to run |
| **ready to run** | lauffähig, wartet nur auf die CPU; steht in der **Run Queue** |
| **kernel running** | läuft gerade und führt Kern-Code aus (Systemaufruf, Trap, Interrupt) |
| **user running** | läuft gerade und führt eigenen Programmcode aus |
| **asleep** (sleep) | wartet auf ein Ereignis (Eingabe, Platte, Kindtermination); steht in der **Sleep Queue** |
| **stopped** | durch SIGSTOP (Ctrl-Z) angehalten, wird anders verwaltet als sleep; weiter mit SIGCONT |
| **zombie** | terminiert, nur noch proc-Struktur mit Exit-Status übrig, bis der Vater `wait` aufruft |

**Übergänge, die du erklären können musst:**
- *user running → kernel running*: durch **Systemaufruf/Trap** (der Prozess selbst löst ihn aus) oder **Interrupt** (von außen, z. B. Clock).
- *kernel running → asleep*: Prozess muss warten → ruft kernintern `sleep(Ereignis)` auf, gibt CPU per `switch` ab.
- *asleep → ready to run*: das Ereignis tritt ein (oft in einem Interrupt-Handler erkannt) → `wakeup` holt **alle** auf diesem Ereignis schlafenden Prozesse aus der Sleep Queue in die Run Queue.
- *kernel running → ready to run*: **Preemption**: Zeitscheibe abgelaufen oder ein höher priorisierter Prozess ist lauffähig geworden → `qswitch`, der Prozess bleibt in der Run Queue.
- *ready to run → kernel running → user running*: der **Scheduler** wählt ihn aus (höchste Priorität), Kontextumschaltung durch `resume`, dann Rücksprung in den User-Mode.
- *→ zombie*: `exit` oder nicht abgefangenes Signal.

**Warum gibt es überhaupt Zustände?** Weil es (vereinfacht) nur eine CPU gibt, aber viele Prozesse. Das BS muss wissen, wer die CPU *gebrauchen könnte* (ready), wer sie *gerade hat* (running) und wer sie *gar nicht nutzen kann*, weil er wartet (sleep). Ein wartender Prozess soll keine CPU verschwenden.

### Prüferfrage (kam bei beiden Kommilitonen dran!)
**„Wie kommt ein Prozess von ready to run nach running? Wer entscheidet das?“**
> Alle lauffähigen Prozesse stehen in der Run Queue. Der **Scheduler** entscheidet anhand der Priorität, wer als Nächstes die CPU bekommt. Jeder Prozess bekommt eine **Zeitscheibe** (einige Clock Ticks, Größenordnung 10–100 ms). Bei jedem **Clock-Interrupt** prüft der Kern, ob die Zeitscheibe abgelaufen ist; wenn ja, werden die Prioritäten neu berechnet. Hat jetzt ein anderer Prozess eine bessere Priorität, wird ein Flag (*runrun*) gesetzt. Kurz vor dem Rücksprung in den User-Mode prüft der Prozess dieses Flag und gibt die CPU ab (Preemption, `qswitch`): er bleibt ready to run, der ausgewählte Prozess wird per `resume` (Kontext sichern/wiederherstellen) fortgesetzt. Ein Prozess kann die CPU auch früher abgeben, wenn er auf etwas warten muss (`sleep`), dann geht er nach asleep statt nach ready.

---

## 2. Prozessumschaltung und Scheduling (Stapel 6)

### Gründe für eine Prozessumschaltung
1. Prozess ist **fertig** (`exit`) oder wird **abgebrochen** (Ctrl-C → SIGINT, Fehlertrap wie Division durch 0).
2. Prozess wird **gestoppt** (SIGSTOP / Ctrl-Z).
3. Prozess muss **warten** (`sleep`, z. B. Shell wartet auf Tastatureingabe). Die CPU soll nicht „mitwarten“.
4. **Preemption**: Prozess könnte weiterlaufen, aber andere warten schon lange → er gibt nach Ablauf der **Zeitscheibe** ab. Grund: **gutes Antwortzeitverhalten** für interaktive Programme, gerechte CPU-Verteilung.

### Drei Schichten des Prozesswechsels in Unix
- **unten `resume`**: die eigentliche **Kontextumschaltung**: Kontext (Register, Befehlszähler, Stackpointer) des alten Prozesses sichern, den des neuen laden und dort weitermachen, wo er zuletzt unterbrochen wurde. Hardwarenah, muss schnell sein.
- **Mitte `switch` / `qswitch`**: *wer* kommt dran? Der Prozess wird aus der Run Queue genommen (die Auswahl hat die Scheduling-Strategie schon vorher getroffen).
  - `switch`: abgebender Prozess ist **nicht mehr lauffähig** (exit, sleep).
  - `qswitch`: abgebender Prozess ist **noch lauffähig** (Preemption), bleibt in der Run Queue.
- **oben `sleep` / `wakeup`**: kontrolliertes Warten auf ein Ereignis.

**Dozent betont:** Umschaltung bedeutet **immer**, dass Betriebssystem-Code läuft, also Wechsel in den Kernel-Mode (durch Interrupt oder Trap).

### Scheduling-Verfahren
- **Auftragsorientiert** (eher für Batch-Systeme):
  - **FIFO**: wie Supermarktkasse; einfach, aber kurze Aufträge warten ewig hinter langen.
  - **Shortest Job Next**: kurze zuerst; mehr zufriedene „Kunden“, aber lange Jobs können **verhungern**.
- **Zeitscheibenorientiert** (für interaktive Systeme):
  - **Round Robin**: Prozesse „im Kreis“, jeder max. q Sekunden, dann hinten wieder anstellen. Run Queue A,B,C,D → nach A: B,C,D,A.
  - Größe von q: **zu klein** → zu viel Zeit für Umschaltungen (Overhead); **zu groß** → schlechte Antwortzeiten. Hängt von der Zahl lauffähiger Prozesse ab.
  - Problem: Behandelt alle gleich. E/A-intensive Prozesse nutzen ihre Zeitscheibe kaum und blockieren evtl. Geräte → sollten **höhere** Priorität haben; Backups/Statistik eher niedrigere.
- **Prioritäten**: statische Prioritäten allein → Verhungern. Deshalb **statisch + dynamisch** kombinieren.

### Unix-Scheduling (sollte man an einem Beispiel erklären können)
- **nice-Wert** = Basispriorität, Default 0. Positiv = schlechter, negativ = besser (negativ nur für Admin).
- **CPU-Konto**: verbrauchte CPU-Zeit wird aufgeschlagen und regelmäßig **halbiert** (Altern), damit langlebige Prozesse nicht dauerhaft benachteiligt sind.
- **Effektive Priorität = CPU-Konto + nice. Kleiner Wert = bessere Priorität.**
- Beispiel aus der Vorlesung: A nice 0, B nice 60, beide 100 % CPU-hungrig.
  - Nach Scheibe 1 (A lief): A = (0+100)/2 = 50 → 50; B = 0 + 60 = 60 → A läuft wieder.
  - Nach Scheibe 2: A = (50+100)/2 = 75; B = 60 → B läuft.
  - Nach Scheibe 3: A = 75/2 = 37,5; B = (0+100)/2 + 60 = 110 → A.
  - Nach Scheibe 4: A = (37,5+100)/2 = 68,75; B = 50/2 + 60 = 85 → A.
  - → A bekommt etwa doppelt so oft die CPU.
- Wer **schlafen** gegangen ist (z. B. auf ein Gerät wartet, das er belegt), kann beim `sleep` eine **bessere Aufweck-Priorität** angeben, damit er das Betriebsmittel schnell wieder freigibt.

### Sleep/Wakeup und Datenstrukturen
- `sleep(wchan, prio)`: wartet auf einen **Waiting Channel** (eine 32-Bit-Zahl, z. B. Geräteadresse), kommt in die **Sleep Queue**.
- `wakeup(wchan)`: weckt **alle** Prozesse auf diesem Channel → Run Queue.
- Sleep Queue als **Hash über den wchan**, Run Queue als **Array von Listen nach Prioritätsgruppen**, damit man nicht immer die ganze Liste durchsuchen muss (ein Array mit 2³² Einträgen ginge nicht).

### Prüferfrage
**„Was ist der Unterschied zwischen sleep und stopped?“**
> Sleep ist kontrolliertes Warten auf ein Ereignis: der Prozess selbst kann gerade nicht weiter, und sobald das Ereignis eintritt, wird er automatisch per wakeup wieder lauffähig. Stopped ist ein Zustand, in den der Prozess von außen durch ein Signal (SIGSTOP, Ctrl-Z) versetzt wird; er bleibt dort, bis jemand SIGCONT schickt (z. B. `fg`/`bg` in der Shell).

---

## 3. Prozesserzeugung und Termination (Stapel 7)

### fork
- Erzeugt einen **Kindprozess als logische Kopie** des Vaters: gleicher Adressraum-Inhalt (Text, Daten, Stack), gleiche offene Dateien, Umgebungsvariablen, Pipes. Beide laufen an **derselben Stelle** im selben Programm weiter.
- Einziger Unterschied: der **Rückgabewert**. Vater bekommt die **PID des Kindes** (praktisch, um mehrere Kinder zu unterscheiden), Kind bekommt **0**, Fehler **-1**.
- proc-Struktur und User Area werden kopiert, aber nicht komplett (anderer Vater, andere PID).
- Erster Prozess (proc 0) ist beim Booten „handgemacht“, nicht durch fork.

### exec
- **Ersetzt den Adressraum** des aufrufenden Prozesses durch ein neues Programm (eigentlicher Syscall `execve`; Bibliotheksvariante `execvp(name, argv)` sucht das Programm über die **PATH**-Variable).
- argv enthält auch den Programmnamen selbst (`argv[0]`), damit ein Programm für mehrere Kommandos geschrieben sein kann.
- **Zwischen fork und exec** (im Kindzweig) macht die Shell **Ein-/Ausgabeumlenkung**: `date > blar` → Kind lenkt stdout auf die Datei um, dann exec date. `date` merkt davon nichts.
- **Warum zwei getrennte Aufrufe?** Sonst müsste der Code aller Kommandos im Shell-Programm stecken; und die Trennung erlaubt es, zwischen fork und exec die Umgebung (Umlenkung, Pipes) vorzubereiten.
- Start des Programms über das Laufzeitsystem (crt0): baut `argc/argv` für `main` auf, ruft `main`, am Ende `exit(status)`.

### exit, wait, Zombie
- `exit(status)` oder nicht abgefangenes Signal → alle Betriebsmittel frei (Dateien, Adressraum). Übrig bleibt nur die **proc-Struktur mit dem Exit-Status** → Zustand **Zombie** („lebt nicht mehr richtig, ist aber noch nicht richtig tot“). Dann `switch`.
- **Warum Zombie?** Damit der Vater später noch erfahren kann, *wie* das Kind geendet hat (Exit-Status / Signal).
- Kind schickt beim exit **SIGCHLD** an den Vater.
- Vater ruft `wait` → liefert PID + Status eines terminierten Kindes, danach wird die proc-Struktur endgültig frei. Gibt es noch kein terminiertes Kind, schläft der Vater.
- **Drei Varianten:**
  - A) Kind im **Hintergrund** (`&`): Shell wartet nicht, erfährt per SIGCHLD vom Ende und kann dann `wait` aufrufen (oder ignorieren → Kind bleibt Zombie).
  - B) Kind im **Vordergrund**: Shell ruft sofort `wait` und schläft, SIGCHLD weckt sie auf. Bei Ctrl-Z bekommt der Vater ebenfalls SIGCHLD und übernimmt wieder die Tastatur.
  - C) **Vater stirbt zuerst**: Kinder (laufende und Zombies) werden an **init (PID 1)** vererbt, der nur noch auf Zombies wartet und sie „erlöst“. Bei einer Shell als kontrollierendem Prozess bekommen Vordergrund- und gestoppte Kinder **SIGHUP** (Hang-up) und terminieren meist.

### Shell-Bezug (Stapel 3)
- `&` = Hintergrund, Shell gibt sofort wieder einen Prompt aus. Nicht sinnvoll für Programme, die von der Tastatur lesen (würden angehalten) oder auf den Bildschirm schreiben (Durcheinander).
- Ctrl-Z → SIGSTOP (eigentlich pausieren), Ctrl-C → SIGINT (meist Abbruch). Kontrollsequenzen fängt das BS ab und wandelt sie in Signale um.
- `jobs` (Shell-interne Jobnummern), `ps` (BS-PIDs), `fg`/`bg` (SIGCONT), `kill -SIG %job | pid`.
- **Pipe** `a | b`: Kommunikationskanal im Kern; a schreibt per `write`, b liest per `read`; b kann schon lesen, während a noch schreibt.

### Prüferfrage
**„Was passiert in der Shell, wenn ich `ls > datei` eintippe?“**
> Die Shell liest die Zeile, ruft `fork` auf. Im Kind (Rückgabe 0) wird stdout auf `datei` umgelenkt (open, dup), dann `exec` mit `ls`: der Adressraum wird durch das ls-Programm ersetzt. Der Vater (Rückgabe = PID) ruft `wait` und schläft. Wenn ls fertig ist, ruft es `exit`, wird Zombie, schickt SIGCHLD; die Shell wacht auf, holt mit wait den Status ab (das Kind ist endgültig weg) und gibt den nächsten Prompt aus.

---

## 4. Speicherhierarchie, Adressraum-Abbildung, Paging, Page Fault (Stapel 8)

### Warum überhaupt Abbildung?
Zwei Probleme der direkten 1:1-Nutzung von Hauptspeicheradressen:
1. Hauptspeicher ist **teuer und zu klein** für ganze Adressräume.
2. **Mehrprozessbetrieb**: mehrere Adressräume sollen gleichzeitig im Hauptspeicher liegen, damit das Umschalten schnell geht.

### Speicherhierarchie (Zahlen aus der Vorlesung)
| Stufe | Zugriffszeit | Preis (ca.) | typische Größe |
|---|---|---|---|
| Cache L1–L3 | noch schneller | in CPU | klein |
| Hauptspeicher | n × 10 ns | ~4 € / GiB | 8–64 GiB |
| SSD | < 1 ms | ~100 € / TB | |
| Festplatte | ~10 ms pro Block (512–4096 B) | ~20 € / TB | bis 12 TB |

- Ziel: >99,99 % der Zugriffe aus Cache/Hauptspeicher, < 0,01 % von der Platte.
- Cache ↔ Hauptspeicher macht die Hardware, interessiert im Kurs nicht.
- Einheiten: KiB = 2¹⁰, MiB = 2²⁰, GiB = 2³⁰ (Hauptspeicher); kB/MB/GB/TB = Zehnerpotenzen (Platten, Netz-Übertragungsraten).

### Lokalitätsprinzip und Working Set
Programme springen nicht wild herum, sondern arbeiten Code weitgehend sequentiell ab, hängen in Schleifen, nutzen in einem Zeitintervall nur einen kleinen Teil von Daten und Stack. Diese gerade benutzte Teilmenge heißt **Working Set**. **Dozent: „ganz wichtig ist, dass man versucht, das Working Set eines Prozesses immer im Hauptspeicher zu halten.“** Ändert sich das Working Set, sind Plattenzugriffe unvermeidbar.

### Entwicklung: Overlays → Relocation → Segmentierung → Paging
- **Overlays** (~1960): Programmierer legt fest, welche Programmteile dieselben Adressen teilen (manuelle Speicherverwaltung, Programme in Phasen).
- **Relocation** (~1970): ganzer Adressraum liegt am Stück im Hauptspeicher. **Basisregister** (wird auf jede Adresse addiert) + **Grenzregister** (Größe → Schutz vor Zugriff auf fremde Adressräume). Umschaltung = Basisregister austauschen. Problem: **externe Fragmentierung**.
- **Segmentierung**: jedes Segment (Text, Daten, Stack …) einzeln laden. Vorteile: kleinere Lücken nutzbar, Schutzrechte pro Segment (nur lesen?), **Sharing** (z. B. gemeinsamer Code), unbenutzte Segmente auslagern. Pro Segment Basis + Länge in einer **Segmenttabelle**. Nachteil: Segmente unterschiedlich lang → aufwendig, **weiter externe Fragmentierung**.
- **Paging** (heute): Abbildung in **gleich großen** Einheiten.

### Paging: Begriffe sauber verwenden (im Übungsfeedback angemerkt!)
- **Page (Seite)**: Stück des **virtuellen** Adressraums, Größe 2^p (z. B. 4 KiB, p = 12).
- **Page Frame (Kachel)**: gleich großes Stück des **physischen** Hauptspeichers.
- Eine Page passt immer genau in einen Page Frame → **keine externe Fragmentierung**, aber **interne Fragmentierung** (letzte Seite nicht voll).
- Nachteil: Seitengrenzen ignorieren die logische Segmentaufteilung (eine Page kann halb Text, halb Daten sein).

### Adressumsetzung
- Virtuelle Adresse (n Bit, z. B. 32) = **Seitennummer** (obere n−p Bit) + **Offset** (untere p Bit).
- Seitennummer = **Index** in die **prozesseigene Page Table** (2^(n−p) Einträge). **Dozent: die Nummer der Page steht nicht im Eintrag, sie ist der Index.**
- Page Table Entry (PTE): **Page-Frame-Nummer** (oder Verweis auf Hintergrundspeicher), **Present/Valid-Bit**, **Schutzbits** (r/w), **Modified-Bit (dirty)**, Referenced-Bit.
- Physische Adresse = **Page-Frame-Nummer ∥ Offset** (einfach zusammensetzen, weil die Größe eine Zweierpotenz ist). Beispiel aus der Vorlesung mit je 3 Bit: virtuell `100 011` → PTE 4 sagt Frame 1 → physisch `001 011`.
- Das macht die **MMU** in Hardware, weil es bei **jedem** Sprung und Datenzugriff passieren muss.
- Schutz: Ein Prozess kann nur über seine eigene Page Table zugreifen, also nur auf eigene Seiten. Sharing: PTEs verschiedener Prozesse zeigen auf denselben Frame.

### Page Fault (kam in der Prüfung dran!)
Ablauf, den du flüssig erzählen können solltest:
1. MMU schaut in den PTE: Seite **nicht im Hauptspeicher** (Present-Bit 0).
2. → **Page Fault = Trap**, das Betriebssystem (Trap-Handler im Kern) wird aktiviert.
3. Gibt es einen **freien Page Frame**? Ja → Lade-Auftrag an die Platte, Prozess **schläft** (`sleep`), bis die Seite da ist und der PTE aktualisiert ist.
4. Kein freier Frame → **Verdrängungsstrategie** wählt einen Frame aus (Stapel 9). Ist dessen Seite **modifiziert** (dirty), muss sie erst auf die Platte zurückgeschrieben werden (wieder schlafen). Danach Nachladen der gewünschten Seite.
5. Nach dem Aufwecken wird **erneut geprüft**, ob die Seite wirklich im Speicher ist (in der Zwischenzeit könnte ein anderer Prozess den Frame schon wieder belegt haben).
6. Die unterbrochene Instruktion wird wiederholt, jetzt klappt die Umsetzung.

**Zwei Ebenen:** Adressumrechnung = **Hardware (MMU)**, schnell, bei jedem Zugriff. Page-Fault-Behandlung = **Software (BS)**, langsam, sollte dank Lokalität selten sein.

### Prüferfrage
**„Was ist ein Page Fault, und ist das ein Fehler?“**
> Ein Page Fault ist ein Trap, den die MMU auslöst, wenn eine Seite, auf die zugegriffen wird, gerade nicht in einem Page Frame im Hauptspeicher liegt. Es ist **kein Programmfehler**, sondern normaler Betrieb beim virtuellen Speicher: Das Betriebssystem lädt die Seite von der Platte nach (ggf. nachdem es per Verdrängungsstrategie einen Frame frei gemacht und eine geänderte Seite zurückgeschrieben hat), der Prozess schläft solange, und danach wird der Zugriff wiederholt. Ein echter Fehler wäre nur ein Zugriff auf eine Adresse, die gar nicht zum Adressraum gehört (Segmentation Fault).

### Prozessinterne Speicherverwaltung (Stapel 8.2, kurz)
- Freispeicher im Heap: **First Fit** (erste passende Lücke), **Next Fit** (ab letzter Position weitersuchen), **Best Fit** (kleinste passende Lücke, hinterlässt winzige Reste), **Buddy** (Blöcke in Zweierpotenzen, beim Freigeben mit dem „Buddy“ verschmelzen; schnell, aber interne Fragmentierung).
- **Externe Fragmentierung**: genug freier Speicher insgesamt, aber in zu kleinen Lücken verteilt. **Interne**: zugeteilter Block größer als gebraucht.
- Reicht der Heap nicht, holt sich der Prozess per Systemaufruf `brk` mehr Adressraum vom BS.

---

## 5. Seitenverdrängung: FIFO, LFU, LRU, NRU, Clock (Stapel 9)

### Problem
Page Fault, aber **kein freier Page Frame** → welche Seite fliegt raus?
- **Optimal** wäre: die Seite, die **am längsten in der Zukunft nicht gebraucht** wird. Geht nicht, „Betriebssysteme sind keine Hellseher“.
- **Zufall**: einfach, aber zu pessimistisch.
- Also: **aus der jüngeren Vergangenheit auf die Zukunft schließen** (Lokalitätsprinzip). Ziel: das **Working Set** der lauffähigen Prozesse im Speicher halten.
- **Warum Working Set?** Zu wenige Frames → hohe Page-Fault-Rate (Seiten des Working Sets fehlen). Zu viele → Page-Fault-Rate sinkt kaum noch, Platz verschwendet. Optimum liegt im **Knick der Kurve** (Page Faults über belegte Frames).
- **Harte Randbedingung:** Das Sammeln von Information darf **nicht bei jedem Speicherzugriff weitere Speicherzugriffe** kosten, sonst wird alles um ein Vielfaches langsamer.
- **Wann verdrängen?** A) erst beim Page Fault (spätestmöglich) oder B) vorausschauend, sobald eine **Freispeicherreserve** unterschritten wird → Page Faults sind dann schneller behandelbar (Unix macht B).

### Die drei Grundansätze (jeweils mit „Umkehrschluss“)
| Verfahren | Idee | Umsetzung | Qualität |
|---|---|---|---|
| **FIFO** | am **längsten im Speicher** → wohl überholt | einfach (Liste nach Ladezeit) | schlecht: oft gebrauchte Seiten (Daten, Stack, Dienstprogramme) fliegen raus |
| **LFU** (least frequently used) | am **seltensten benutzt** → unwichtig | Zähler bei *jedem* Zugriff → zu teuer, bräuchte Hardware + Alterung | schlecht: alte Vielnutzer bleiben, frisch geladene Seiten fliegen sofort |
| **LRU** (least recently used) | am **längsten nicht benutzt** → unwichtig | Zeitpunkt jedes Zugriffs merken → zu teuer | **gut**, erfasst Lokalität (Ausnahme: sehr lange Schleifen) |

→ Ziel: **LRU annähern**, aber billig.

**Beispiel aus der Vorlesung** (3 Frames, Zugriffe 1,2,2,2,2,1,3, dann 4): FIFO verdrängt 1 (am längsten drin), LFU verdrängt 3 (nur 1 Zugriff), LRU verdrängt 2 (letzter Zugriff am längsten her). Beim nächsten Zugriff auf 1 zeigt sich, dass FIFO falsch lag.

### NRU (not recently used)
- Bei Zugriff wird im PTE ein **Reference-Bit (R)** gesetzt (nur ein Bit, keine Rechnung).
- **Alterung**: R-Bits werden periodisch zurückgesetzt.
- Verdrängt wird eine Seite mit **R = 0** (seit dem letzten Zurücksetzen nicht benutzt).

### Clock-Algorithmus (Unix, Uhrzeiger)
- Page Frames im **Kreis** wie ein Ziffernblatt, ein **Zeiger** läuft zyklisch.
- Frame mit R = 1 → R auf 0 setzen, weiter. Frame mit R = 0 → **als frei markieren** (letzter Zugriff ist über einen ganzen Umlauf her).
- Läuft **unabhängig von Page Faults** im Hintergrund (**Page Daemon**) und baut eine **Freispeicherreserve** auf.
- **Zeigergeschwindigkeit** passt sich der Länge der Freiliste an: über *lotsfree* → Zeiger steht; zwischen *minfree* und *lotsfree* → zwischen *slowscan* und *fastscan* (z. B. 100–200 Frames/s); unter *minfree* → Paging reicht nicht mehr → **Swapping** (ganze Prozesse auslagern).
- Zu langsam → Reserve läuft leer; zu schnell → riesige, unnötige Reserve, viele falsch verdrängte Seiten.
- **Two-Handed Clock**: zwei Zeiger mit festem Abstand und gleicher Geschwindigkeit. Vorderer setzt R zurück, hinterer gibt frei, falls R immer noch 0. Vorteil: Das „kürzlich benutzt“-Fenster ist kürzer als ein ganzer Umlauf (bei vielen GiB Speicher würde ein Umlauf sonst ewig dauern).

### Reclaim (im Übungsfeedback angemerkt!)
Ein freigegebener Frame wird **nicht sofort gelöscht**, sondern kommt in eine **Freiliste** (FIFO-Reihenfolge). Die Daten bleiben drin, bis der Frame neu belegt wird. Greift der Prozess vorher wieder auf die Seite zu, holt man den Frame einfach aus der Freiliste zurück → **Reclaim**, **kein Plattenzugriff** nötig.

### Trick: Reference-Bit über das Valid-Bit simulieren
Unix-PTEs haben **kein R-Bit**, nur Valid-, Dirty- und Schutzbits (dazu die **Core Map**: ein Eintrag pro Frame, belegt/frei/gesperrt, wo die Daten auf der Platte liegen).
- Page Daemon setzt bei einem gültigen Eintrag einfach **Valid = 0**, lässt aber die Frame-Nummer stehen.
- Nächster Zugriff → MMU löst **Page Fault** aus → Handler sieht: Frame-Nummer steht noch da → setzt Valid wieder auf 1, fertig (kein Plattenzugriff). Damit ist „wurde benutzt“ vermerkt.
- Alle weiteren Zugriffe bis zur nächsten Runde kosten **nichts extra**. Weil Zugriffe sich auf das Working Set konzentrieren, ist das effizient.
- Fand der Daemon Valid = 0 vor (also seit der letzten Runde nicht benutzt) → Frame in die Freiliste, Frame-Nummer im PTE gelöscht. Späterer Zugriff → Handler sucht in der Freiliste → **Reclaim** oder, wenn schon überschrieben, echtes Nachladen.

### Prüferfrage
**„Wie funktioniert der Clock-Algorithmus, und warum nimmt man nicht einfach LRU?“**
> LRU würde gut funktionieren, weil es die Lokalität erfasst, aber man müsste bei jedem Speicherzugriff den Zeitpunkt speichern, das sind zusätzliche Speicherzugriffe und viel zu teuer. Clock nähert LRU mit nur einem Bit pro Seite an: Ein Zeiger läuft im Kreis über die Frames. Ist das Referenzbit gesetzt, wird es gelöscht (die Seite bekommt eine zweite Chance); ist es schon 0, wurde die Seite einen ganzen Umlauf lang nicht benutzt und der Frame wird freigegeben. Freigegebene Frames behalten ihren Inhalt in einer Freiliste, sodass ein erneuter Zugriff per Reclaim ohne Plattenzugriff möglich ist.

---

## 6. Platte, SSD, Plattenzugriff (Stapel 12)

### Block- vs. Zeichengeräte
- **Blockgeräte**: Zugriff in Blöcken fester Größe (klassisch 512 B, heute 4 KiB), **wahlfrei** über Blocknummer adressierbar (Platte, SSD).
- **Zeichengeräte (Character)**: Bytestrom, meist **sequentiell** (Tastatur, Monitor, Drucker).

### Aufbau einer Festplatte
- Mehrere rotierende Scheiben auf einer **Spindel**, je Oberfläche ein **Schreib-/Lesekopf** an einem gemeinsamen beweglichen **Arm**.
- Oberfläche → **Spuren** → **Sektoren** (außen mehr Sektoren als innen). Sektor = Kopf (Sektornummer, Prüfsumme) + Daten (512 B) + Prüfsumme, dazwischen **Gaps**. Ein Block ist nur als Ganzes les-/schreibbar.
- **Zylinder** = dieselbe Spur auf allen Oberflächen (ohne Armbewegung lesbar).
- Zugriff auf Block x (Oberfläche i, Spur j, Sektor k): Arm auf Spur j (**Positionierzeit**, im Mittel ~8,5 ms), warten bis Sektor k unter dem Kopf ist (**Rotationswartezeit**, bei 7200 U/min im Mittel eine halbe Umdrehung = 4,17 ms), dann Kopf i aktivieren.
- **Armbewegungen und Umdrehungen sind der Hauptgrund für die Langsamkeit** → Daten einer Datei möglichst nah beieinander ablegen, sequentiell lesen.
- Platten-Cache: beim Warten auf den richtigen Sektor die überflogenen Blöcke gleich mitlesen.
- **Unix Fast File System (FFS/UFS)**: größere Blöcke (4/8 KiB, letzter Block aus 512-B-Fragmenten), Platte in **Zylindergruppen** mit eigenen Inodes und Datenbereich; Datei und ihr Inode in derselben Zylindergruppe, Dateien eines Verzeichnisses ebenfalls; Unterverzeichnisse woanders (damit die ganze Platte genutzt wird).
- **Bad Blocks**: früher eine spezielle Datei mit allen defekten Blöcken; heute **plattenintern** auf Ersatzblöcke umgeleitet (Abbildungstabelle im Controller).

### Zugriffsstrategien (Stapel 12.2)
- FIFO: Aufträge in Eingangsreihenfolge → viele lange Armwege.
- Kürzester Weg zuerst (SSTF): minimiert Armweg, aber Aufträge am Rand können verhungern.
- **Fahrstuhlalgorithmus (SCAN)**: Arm fährt in einer Richtung, solange es dort Aufträge gibt, dann Richtungswechsel. Kurze Wege **und** kein Verhungern → wird häufig eingesetzt (heute im Plattencontroller, weil nur der die echten Positionen inkl. Ersatzblöcke kennt).

### SSD (Unterschied Platte vs. SSD kam in der Prüfung dran!)
- **Flash-Speicher**, keine beweglichen Teile → **keine Arm- oder Rotationswartezeiten**, Zugriffszeit < 1 ms, wahlfreier Zugriff (weiterhin blockweise). → **Fahrstuhlalgorithmus sinnlos**.
- **Teurer** pro TB (~100 € vs. ~20 €).
- Ein Block kann **nur überschrieben werden, wenn er vorher gelöscht wurde**, und gelöscht wird nur in **großen Einheiten** (Löschblöcke, z. B. 512 KiB, viele Blöcke auf einmal).
- Jeder Löschbereich hat nur eine **begrenzte Anzahl Löschzyklen** (Verschleiß).
- Folge: Beim Überschreiben wird der neue Inhalt in einen **freien Block** geschrieben, der alte als „löschbar“ markiert. Eine **Abbildungstabelle** zwischen logischen Blocknummern (aus dem Inode) und physischen Blöcken ist nötig.
- Wenn der freie Bereich voll ist: Bereich mit den meisten „Löchern“ wählen, noch gültige Blöcke umkopieren, Bereich löschen (**Garbage Collection**). Ziel: alle Bereiche gleich oft löschen (**Wear Leveling**).
- **TRIM**-Kommando: das Dateisystem teilt der SSD mit, welche Blöcke nicht mehr gebraucht werden.

### Prüferfrage
**„Was ist der Unterschied zwischen einer Festplatte und einer SSD, und was bedeutet das fürs Betriebssystem?“**
> Die Festplatte ist mechanisch: rotierende Scheiben, ein Arm mit Köpfen. Ein Zugriff kostet Positionierzeit für den Arm und Rotationswartezeit, zusammen etwa 10 ms. Deshalb lohnt es sich, Daten zusammenhängend abzulegen (Zylindergruppen im FFS) und Aufträge mit dem Fahrstuhlalgorithmus zu sortieren. Eine SSD ist Flash-Speicher ohne bewegliche Teile, Zugriff unter 1 ms und wahlfrei, also bringt der Fahrstuhlalgorithmus nichts. Dafür kann man einen Block nicht einfach überschreiben: Er muss erst gelöscht werden, und Löschen geht nur in großen Bereichen, die sich nur begrenzt oft löschen lassen. Deshalb schreibt die SSD Änderungen in freie Blöcke, führt eine Abbildungstabelle, räumt im Hintergrund auf und verteilt das Löschen gleichmäßig (Wear Leveling); mit TRIM hilft das Dateisystem dabei. SSDs sind schneller, aber pro Terabyte teurer.

---

## 7. Nebenläufigkeit: Grundbegriffe, kritischer Abschnitt, Erzeuger/Verbraucher (Stapel 14)

### Warum entsteht das Problem?
- Ein Prozess allein läuft **deterministisch**: gleiche Eingabe → gleicher Ablauf, gleiches Ergebnis.
- Mehrere Prozesse teilen sich die CPU, der Scheduler schaltet zu **nicht vorhersehbaren** Zeitpunkten um → **verzahnte Ausführung**, der Gesamtablauf ist **nichtdeterministisch**. Das heißt **Nebenläufigkeit** (concurrency). Mit einer CPU nur **Quasi-Parallelität**.
- Solange sich Prozesse **nicht beeinflussen**, ist jeder Einzelablauf trotzdem deterministisch. Problematisch wird es bei **gemeinsamen Betriebsmitteln**.
- **Lesen** ist unkritisch, solange das Gelesene reproduzierbar ist (Plattenblock, Speicherzelle). Kritisch: gemeinsame Dateiposition (gleicher File-Table-Eintrag nach fork), Tastatur (ein gelesenes Zeichen ist „verbraucht“). **Schreiben** auf Gemeinsames → fast immer nichtdeterministisch.

### Das Standardbeispiel: count++ (genau so kam es in der Prüfung!)
`count++` ist **keine** unteilbare Operation, sondern drei Maschinenbefehle:
1. `load count → Register`
2. `Register + 1`
3. `store Register → count`

Wird ein Prozess zwischen 1 und 3 unterbrochen und ein anderer macht `count--`, arbeiten beide mit dem **alten Wert**. Beispiel aus der Vorlesung: count = 7, einer erhöht, einer verringert → am Ende steht 8 oder 6 statt 7. Das nennt man **Lost Update**: Das Ergebnis enthält nur die Änderung des Langsameren, weil er die des Schnelleren überschreibt.

### Begriffe
- **Race Condition**: Ergebnis hängt von der zufälligen Ausführungsreihenfolge ab.
- **Kritischer Abschnitt**: Codestück, das auf gemeinsame Daten zugreift und **nicht verzahnt** mit einem anderen kritischen Abschnitt auf denselben Daten ablaufen darf.
- **Gegenseitiger Ausschluss** (mutual exclusion) = **mehrseitige Synchronisation**: höchstens einer zur Zeit im kritischen Abschnitt, Reihenfolge egal.
- **Einseitige Synchronisation**: eine Reihenfolge wird erzwungen („erst erzeugen, dann verbrauchen“): der Verbraucher wartet auf den Erzeuger, nicht umgekehrt.
- **Verklemmung (Deadlock)**: Prozesse warten zyklisch aufeinander, keiner kommt weiter.
- **Verhungern (Starvation)**: ein Prozess kommt nie dran, obwohl das System insgesamt läuft.
- **After-you-after-you**: beide lassen sich ständig gegenseitig den Vortritt, keiner kommt rein (kein klassischer Deadlock, weil es sich jederzeit auflösen *könnte*).

### Was das BS schon schützt
Eigene Adressräume, Zugriffsrechte auf Dateien (nur gegenüber *anderen* Nutzern), kein direkter Gerätezugriff, Kern-Datenstrukturen nicht zugreifbar, Spooling für den Drucker, Pipes/Sockets sind vom BS geschützt. Im Einprozessor-Unix-Kern gibt es **keine Preemption** (ein Systemaufruf läuft bis zum Ende oder bis zum sleep); Nebenläufigkeit im Kern entsteht aber durch **Interrupt-Handler**. Bei **Shared Memory** und gemeinsamen Dateien muss der Programmierer selbst synchronisieren.

### Erzeuger/Verbraucher (Producer/Consumer)
- Erzeuger legt Elemente in einen **Puffer (Warteschlange)**, Verbraucher entnimmt sie.
- **Einseitige Synchronisation 1:** Verbraucher muss warten, wenn der Puffer **leer** ist.
- **Einseitige Synchronisation 2** (bei begrenztem Puffer): Erzeuger muss warten, wenn der Puffer **voll** ist.
- Das sind **zwei einseitige** Synchronisationen, keine mehrseitige. Aber die **Umsetzung** braucht zusätzlich eine **mehrseitige**: der Füllstandszähler `count++/count--` und das Ein-/Aushängen in die Liste sind kritische Abschnitte.

**Die Probleme der naiven Lösung (aus der Vorlesung, gut zum Erklären):**
1. `count++`/`count--` nicht atomar → Zähler stimmt nicht → Elemente in „leerer“ Schlange oder Platz in „voller“.
2. Einhängen/Aushängen in der verketteten Liste nicht atomar → bei mehreren Erzeugern hängen sich zwei an dasselbe Element, bei mehreren Verbrauchern entnehmen zwei dasselbe.
3. **Prüfen und Handeln getrennt**: Platz für noch 1 Element (count = max−1), Erzeuger 1 prüft „Platz da“, hängt an, wird vor count++ unterbrochen; Erzeuger 2 prüft auch „Platz da“ → am Ende count = max+1.
4. **Lost Wakeup**: Erzeuger sieht „voll“, will schlafen, wird vorher unterbrochen; Verbraucher entnimmt und ruft `wakeup` auf, aber noch schläft niemand → verpufft. Erzeuger schläft danach für immer (bei Puffergröße 1 schläft am Ende auch der Verbraucher → Deadlock).
5. **Alles in einen Lock packen ist falsch**: Wartet der Erzeuger bei vollem Puffer **innerhalb** des Locks, kann der Verbraucher den Lock nie bekommen und nie Platz schaffen → **Deadlock**.

→ „Selbst wenn man ein Nebenläufigkeitsproblem erkannt hat, kann ein falscher Einsatz von Schutzmechanismen zu noch größeren Problemen führen.“

**Richtige Lösung mit Semaphoren** (siehe Abschnitt 9): `platz` = N, `produkt` = 0, `mutex` = 1.
```
Erzeuger:                     Verbraucher:
  erzeuge(x)                    P(produkt)    // warten, falls leer
  P(platz)    // warten, falls voll       P(mutex)
  P(mutex)                      x = entnehme()
  einfuege(x); count++          count--
  V(mutex)                      V(mutex)
  V(produkt)  // Verbraucher wecken      V(platz)      // Erzeuger wecken
                                verbrauche(x)
```
**Wichtig:** Das Warten (`P(platz)` / `P(produkt)`) steht **außerhalb** des Mutex. Sonst Deadlock wie in Punkt 5.

### Die anderen klassischen Probleme (Stapel 14.2/14.4, kurz)
- **Leser/Schreiber**: viele Leser gleichzeitig erlaubt, Schreiber exklusiv, während des Schreibens keine Leser (Lösung in Abschnitt 8).
- **Speisende Philosophen**: 5 Philosophen, 5 Stäbchen, jeder braucht beide Nachbarstäbchen. Jedes Stäbchen = eigener kritischer Abschnitt → **geschachtelte** kritische Abschnitte. Nehmen alle gleichzeitig das linke → **Deadlock**. Lösung z. B. nur **4 Stühle** (Semaphor mit 4), dann bekommt immer mindestens einer beide Stäbchen. Ganzen Tisch als einen kritischen Abschnitt → kein Deadlock, aber unnötig wenig Nebenläufigkeit.

---

## 8. Locks / Mutex: was sie tun und wie man sie baut (Stapel 16, 17)

### Was macht ein Mutex? (Daran ist ein Kommilitone gescheitert, unbedingt können!)
> Ein Mutex (mutual exclusion) ist ein Objekt mit einem Zustand **frei/belegt** (Schlossvariable `key`) und zwei Operationen. **`lock()`** ist das **Eintrittsprotokoll**: Ist der Mutex frei, wird er **in einem unteilbaren Schritt** auf belegt gesetzt und man darf in den kritischen Abschnitt. Ist er belegt, **wartet** man (aktiv in einer Schleife oder blockierend schlafend), bis er frei wird. **`unlock()`** ist das **Austrittsprotokoll**: setzt ihn wieder auf frei und weckt ggf. Wartende. So ist garantiert, dass sich **höchstens ein** Thread zwischen lock und unlock befindet. Alle beteiligten Threads müssen **dasselbe (globale) Mutex-Objekt** benutzen, und **alles**, was kritisch ist, muss zwischen lock und unlock stehen. Der Mutex selbst ist nur dann korrekt, wenn das Prüfen und Setzen von `key` **atomar** ist, z. B. per Test-and-Set bzw. atomarem Exchange.

### Warum ist es schwer, einen Lock zu bauen? (Die Fehlversuche aus Stapel 16)
| Versuch | Idee | Problem |
|---|---|---|
| Interrupts aus | kein Interrupt → kein Prozesswechsel | nur Einprozessor, nur im Kern, Interrupts sind zeitkritisch, sperrt viel zu viel |
| 1: gemeinsame Variable `key` | `while(key); key = true;` | Prüfen und Setzen getrennt → **beide** sehen false und gehen rein (kein gegenseitiger Ausschluss). Der Zugriff auf `key` ist selbst ein kritischer Abschnitt („man kann sich nicht am eigenen Schopf aus dem Sumpf ziehen“) |
| 2: eigene Variable = Absicht | `key1 = true; while(key2);` | beide erklären Absicht, beide warten ewig → **Deadlock** |
| 3: Absicht zurücknehmen | bei Konflikt key1 = false, zufällig warten, neu | **After-you-after-you** möglich |
| 4: feste Priorität | Prozess 1 gewinnt immer | unfair, Prozess 2 kann **verhungern** |
| 5: abwechselnd (`favorit`) | nur der Favorit darf, unlock gibt Rolle ab | funktioniert nur, wenn beide gleich oft wollen; sonst wird einer **blockiert**, obwohl frei |
| **3 + 5 kombiniert** (Peterson-artig) | Absicht + Favorit nur im Konfliktfall | **funktioniert** für 2 Prozesse, aber nur ohne Caches |

**Problem moderner Mehrkernrechner:** Jede CPU hat eigene **Caches**. Schreibt CPU 1 `key1 = true` nur in ihren Cache, liest CPU 2 aus dem Hauptspeicher noch `false` → beide gehen rein. Deshalb gibt es **spezielle atomare Maschinenbefehle**, die langsamer sind, den Cache sofort durchschreiben und Lesen + Ändern + Schreiben **in einem Schritt** erledigen. Während des Befehls ist das Speicherwort für andere CPUs gesperrt.

### Test-and-Set (bzw. atomares Exchange im aktuellen Semester)
```
lock(key):   while (TestAndSet(key)) ;   // liefert alten Wert, setzt key = true
unlock(key): key = false;
```
- Alter Wert false → war frei, ist jetzt **für mich** belegt, ich bin drin.
- Alter Wert true → war schon belegt; erneutes Setzen auf true schadet nicht → weiter warten.
- Im WiSe 26/27 zeigt der Dozent das mit `std::atomic<bool>` und `exchange(true)`: „Das Wichtige ist, dass diese Operation weder durch das Scheduling mittendrin unterbrochen werden kann, noch durch das Caching bei Mehrkernsystemen verfälscht wird.“ Dadurch gegenseitiger Ausschluss **und** Verklemmungsfreiheit.
- Alternative: **Load-Locked / Store-Conditional** (Store schlägt fehl, wenn jemand dazwischen zugegriffen hat).

### Aktives vs. blockierendes Warten
- **Aktives Warten (Spin-Lock, busy waiting)**: in der while-Schleife „im Kreis drehen“. Verschwendet CPU bis zum Ende der Zeitscheibe; auf **Einprozessor sinnlos** (der andere kann ja erst nach einem Wechsel freigeben). **Sinnvoll** bei **kurzen** kritischen Abschnitten auf **Mehrprozessorsystemen** (der andere läuft vielleicht gerade auf einer anderen CPU und ist gleich fertig).
- **Blockierendes Warten (Block-Lock)**: belegt → `sleep(key)`, CPU abgeben; `unlock` setzt key = false und ruft `wakeup(key)`. Standard in realen Implementierungen (pthreads).
- **Problem: Lost Wakeup.** A sieht „belegt“, wird **vor** dem sleep unterbrochen; B ruft unlock + wakeup auf → verpufft (Unix-wakeup hinterlässt keinen Zustand); A schläft danach für immer. Ursache: Block-Lock selbst ist wieder ein kritischer Abschnitt.
- **Lösungen je nach Umgebung:**
  - Einprozessor-Kern: Block-Lock als **Systemaufruf** (keine Preemption im Kern). Wenn auch Interrupt-Handler beteiligt sind (die als Erzeuger wakeup rufen): **Interrupts kurz ausschalten** im Block-Lock. (Schlafen mit ausgeschalteten Interrupts ist ok, weil jeder Prozess seinen **eigenen Interrupt-Kontext** hat.) Interrupt-Handler selbst dürfen **nie schlafen** (kein Prozesskontext, zeitkritisch).
  - Mehrprozessor / User-Mode: Block-Lock zusätzlich mit einem **Spin-Lock** schützen. Damit man nicht mit dem Spin-Lock schläft (→ Deadlock), gibt es **`sleepl(wchan, spin)`**: erst in die Sleep Queue einreihen, **dann** Spin freigeben, dann switch. Nach dem Aufwecken Spin wieder holen und Bedingung **erneut prüfen**.

### Leser/Schreiber mit Locks
```
Leser:                          Schreiber:
  lock(S)                         lock(RW)
  count++                         schreiben
  if (count == 1) lock(RW)        unlock(RW)
  unlock(S)
  lesen                // nicht geschützt, nebenläufig erlaubt
  lock(S)
  count--
  if (count == 0) unlock(RW)     // „der Letzte macht das Licht aus“
  unlock(S)
```
- RW schließt Schreiber gegen Schreiber und gegen Leser aus. Der **erste** Leser schließt RW, der **letzte** öffnet ihn.
- S schützt `count`, denn ohne S: Lost Update beim Zählen, oder zwei Leser erhöhen fast gleichzeitig und keiner sieht count == 1, oder ein Schreiber schnappt sich RW zwischen Prüfung und lock.
- **Nachteil:** Leser werden bevorzugt; tröpfeln ständig neue Leser nach, **verhungert** der Schreiber.

### Ereignisvariablen (Condition Variables) (Stapel 17.2)
- Für **einseitige** Synchronisation: `signal()` nach dem Erzeugen, `wait()` vor dem Verbrauchen.
- Fall 1: Verbraucher zuerst → `wait` blockiert, `signal` weckt ihn. Fall 2: Erzeuger zuerst → `signal` muss **Zustand hinterlassen** (nicht verpuffen), damit `wait` später sofort durchläuft. (Es gibt auch verpuffende Varianten, dann braucht man eine zusätzliche Zustandsvariable.)
- Kann **nicht mitzählen**, wie viele Elemente erzeugt wurden.
- Ähnlichkeit: wait ≈ lock, signal ≈ unlock. Ein Lock, der **initial belegt** ist und asymmetrisch benutzt wird (Erzeuger nur unlock, Verbraucher nur lock), simuliert eine Ereignisvariable.

### Prüferfrage
**„Warum reicht es nicht, vor dem kritischen Abschnitt `while (belegt); belegt = true;` zu schreiben?“**
> Weil Prüfen und Setzen zwei getrennte Schritte sind. Zwei Threads können beide `belegt == false` lesen, bevor einer von ihnen `true` schreibt, und gehen dann beide hinein. Der Zugriff auf die Schlossvariable ist selbst ein kritischer Abschnitt. Lösung: eine atomare Maschineninstruktion wie Test-and-Set oder Exchange, die den alten Wert liefert und gleichzeitig `true` schreibt, ohne dass jemand dazwischenkommen kann, auch nicht über Caches einer anderen CPU.

---

## 9. Semaphore (Stapel 18, Übungsschwachstelle UEB09!)

### Kernidee
Von **Dijkstra (1965)**, Verfeinerung des blockierenden Wartens. Name aus der Bahntechnik (Signal vor einem Gleisabschnitt). Statt einer booleschen Schlossvariable ein **Zähler ≥ 0**: er gibt an, **wie viele noch eintreten dürfen**.

- **P (passeren, down, wait, acquire)**: Ist der Zähler > 0 → **dekrementieren** und weiter. Ist er 0 → **blockieren** (in die Warteschlange).
- **V (vrijgeven, up, signal/post, release)**: **inkrementieren** bzw. einen Wartenden aufwecken.
- P ≈ lock, V ≈ unlock, aber mit Zähler.

### Was man mit dem Initialwert ausdrückt (das ist der Kern, den man erklären muss)
| Initialwert | Bedeutung | Beispiel |
|---|---|---|
| **1** | kritischer Abschnitt (binärer Semaphor, wie Mutex) | `P(s); krit. Abschnitt; V(s)` |
| **0** | einseitige Synchronisation: Abschnitt ist **anfangs geschlossen** | Erzeuger `V(s)` nach dem Erzeugen, Verbraucher `P(s)` vor dem Verbrauchen |
| **N > 1** | Verwaltung von **N gleichartigen Betriebsmitteln** | N Pufferplätze, 4 Stühle bei den Philosophen |

- **V verpufft nie**, weil es den Zähler erhöht. Deshalb kann ein Semaphor im Gegensatz zur Ereignisvariable **mitzählen**: Zähler = Anzahl erzeugter, noch nicht verbrauchter Elemente (Füllstand).
- Ein Semaphor kann aber **keine Obergrenze** ausdrücken → bei begrenztem Puffer ein **zweiter Semaphor** für die freien Plätze (stoppt den Erzeuger).
- Erzeuger/Verbraucher vollständig: siehe Abschnitt 7 (`platz = N`, `produkt = 0`, `mutex = 1`). In C++20: `std::counting_semaphore platz(10), produkt(0)` mit `acquire()`/`release()`; pthreads: `sem_init`, `sem_wait`, `sem_post`.
- Philosophen: `stick[i]` je mit 1, `chair` mit 4. Ablauf: P(chair); P(stick[i]); P(stick[(i+1)%5]); essen; V(stick[i]); V(stick[(i+1)%5]); V(chair).

### Fair vs. unfair
- Dijkstras Semaphore sind **fair**: FIFO-Warteschlange, wer zuerst kommt, darf zuerst.
- Problem: **Konvois**. Zwei Threads mit einer Schleife, in der ein kurzer kritischer Abschnitt liegt: Durch die strikte Reihenfolge schafft jeder nur **einen** Durchlauf pro Zeitscheibe und blockiert dann wieder, statt viele Durchläufe am Stück zu machen → stark ausgebremst.
- **Unix nimmt deshalb unfaire Semaphore** auf Basis von sleep/wakeup: V erhöht immer den Zähler und weckt **alle** Wartenden; im P muss man in einer **while-Schleife erneut prüfen**. Nachteil: **Thundering Herd** („donnernde Herde“: alle werden geweckt, nur einer kommt rein).

### Probleme von Semaphoren
- Wie Locks: P/V kann man **vergessen** oder **falsch platzieren** (z. B. P vor einem if, aber V nur in einem Zweig), sie sind nicht an Blockstruktur gebunden. Geschachtelte Abschnitte → Deadlock-Gefahr.
- Manchmal **zu mächtig**: P kombiniert „prüfen ob verfügbar“ + „blockieren“ + „reservieren“. Beim Buffer-Cache-Beispiel kann sich während des Wartens die Lage ändern (der gewünschte Block ist inzwischen woanders), das kann P nicht ausdrücken → umständliche Zusatzabfragen.
- Deshalb später **Monitore** (Stapel 19): Sprachkonstrukt, das den gegenseitigen Ausschluss automatisch macht.

### Prüferfrage
**„Löse Erzeuger/Verbraucher mit begrenztem Puffer mit Semaphoren und erkläre jeden Semaphor.“**
> Ich brauche drei: `mutex` mit 1 schützt den eigentlichen Pufferzugriff samt Zähler, das ist der kritische Abschnitt. `platz` mit N zählt die freien Plätze: Der Erzeuger macht vorher `P(platz)` und blockiert, wenn der Puffer voll ist. `produkt` mit 0 zählt die vorhandenen Elemente: Der Verbraucher macht vorher `P(produkt)` und blockiert, wenn der Puffer leer ist. Nach dem Einfügen ruft der Erzeuger `V(produkt)`, nach dem Entnehmen der Verbraucher `V(platz)`. Wichtig ist die Reihenfolge: erst auf Platz bzw. Produkt warten und **dann** den Mutex nehmen. Wer den Mutex hält und dann wartet, blockiert den anderen, der ihn befreien müsste → Deadlock.

---

## 10. Petrinetze (Stapel 20, kam in der Prüfung dran: Netz zum kritischen Abschnitt erklären!)

### Wozu?
Locks, Semaphore usw. beantworten, **wie** man ein Problem löst. Petrinetze beschreiben, **was** erlaubt und was verboten sein soll, also die **Synchronisationsbedingungen** selbst, grafisch. (Carl Adam Petri, ab 1962. Im Kurs nur pragmatisch, keine Theorie.)

### Bestandteile (die Begriffe musst du sicher benutzen)
- **Stelle** (Kreis) = Zustand bzw. Bedingung („vor A“, „im kritischen Abschnitt“, „Puffer hat ein Element“).
- **Transition** (Rechteck/Balken) = Zustandsübergang, Aktion (Funktion A, lock, unlock).
- **Kanten** (Pfeile): immer Stelle → Transition oder Transition → Stelle (Stellen und Transitionen wechseln sich ab, **gerichteter Graph**). Eingangsstellen / Ausgangsstellen einer Transition.
- **Marken (Token)** (schwarze Punkte) = aktueller Zustand (**Markierung**). Mehrere Marken in einer Stelle = z. B. mehrere Prozesse im selben Zustand.
- **Schalten/Feuern**: Eine Transition ist **aktiviert**, wenn **alle** Eingangsstellen mindestens eine Marke haben. Beim Schalten wird aus **jeder Eingangsstelle eine Marke abgezogen** und in **jede Ausgangsstelle eine Marke gelegt** (Schalten dauert „null Zeit“). Die Markenzahl muss dabei **nicht** gleich bleiben.
- **Kantengewichte**: so viele Marken werden abgezogen bzw. hinzugefügt.
- **Kapazität** einer Stelle: maximal so viele Marken → zusätzliche, implizite Schaltbedingung (Transition kann nicht schalten, wenn die Ausgangsstelle überlaufen würde).
- **Lebendig**: Es gibt immer mindestens eine Transition, die schalten kann. **Todesgefährdet (verklemmungsgefährdet)**: Man kann in eine Markierung geraten, in der **keine** Transition mehr schalten kann (= Deadlock).

### Die drei Synchronisationsbausteine
1. **Sequenz / einseitige Synchronisation**: Stelle zwischen A (Thread 1) und B (Thread 2), anfangs **ohne Marke**. Erst wenn A geschaltet hat, liegt dort eine Marke und B kann schalten. → **Semaphor mit 0**: V nach A, P vor B.
2. **Alternative / gegenseitiger Ausschluss**: gemeinsame Eingangsstelle für A und B mit **genau einer Marke** → entweder A oder B. → **Semaphor mit 1**.
3. **Beschränkte Nebenläufigkeit**: gemeinsame Stelle mit **n Marken** → höchstens n gleichzeitig. → **Semaphor mit n**.

### Das Netz zum kritischen Abschnitt (so zeichnet es der Prüfer)
```
 Prozess 1                         Prozess 2
   ( • )  vor lock                    ( • )  vor lock
     |                                  |
  [lock1] <------- ( • ) ------->   [lock2]          ( • ) = Synchronisationsstelle "frei",
     |              ^  ^                |                     anfangs genau 1 Marke
   (   )  im k.A.   |  |              (   )  im k.A.
     |              |  |                |
  [krit.Abschn.1]   |  |           [krit.Abschn.2]
     |              |  |                |
   (   )            |  |              (   )
     |              |  |                |
  [unlock1] --------+  +---------- [unlock2]
     |                                  |
   (   ) danach                       (   ) danach
```
**So erklärst du es:**
- Jeder Prozess ist eine Kette aus Stellen und Transitionen (lock → kritischer Abschnitt → unlock). Die Marke in seiner Kette zeigt, wo er gerade ist.
- In der Mitte liegt die **gemeinsame Stelle „kritischer Abschnitt frei“** mit **genau einer Marke**. Sie ist Eingangsstelle von **beiden** lock-Transitionen und Ausgangsstelle von **beiden** unlock-Transitionen.
- `lock1` kann nur schalten, wenn Prozess 1 „vor lock“ ist **und** die Mittelmarke da ist. Beim Schalten wird die Mittelmarke **verbraucht**.
- **Warum nur einer im kritischen Abschnitt?** Es gibt nur **eine** Mittelmarke. Hat lock1 sie genommen, fehlt `lock2` eine Eingangsmarke, `lock2` ist **nicht aktiviert**, Prozess 2 muss warten. Erst `unlock1` legt die Marke zurück, danach kann `lock2` schalten. Die Summe aus „Mittelmarke“ + „Prozesse im kritischen Abschnitt“ ist immer genau 1 (Invariante).
- Wollen beide gleichzeitig, ist **nicht festgelegt**, welche Transition schaltet (Nichtdeterminismus = der Scheduler).
- Läuft das Ganze in einer Schleife, geht die Marke in jedem Prozess im Kreis zurück nach „vor lock“. Das Netz ist **lebendig**, keine Verklemmung.
- Umsetzung in Code: Semaphor mit 1 (bzw. Mutex), P = lock, V = unlock.

### Weitere Netze aus der Vorlesung
- **Leser/Schreiber**: gemeinsame Stelle mit **N Marken** (N = max. Leserzahl). Ein **Leser** zieht **1** Marke ab und legt sie beim Austritt zurück; ein **Schreiber** braucht **alle N** (Kantengewicht N) → solange auch nur ein Leser liest, kann kein Schreiber schalten; schreibt einer, bleibt keine Marke für Leser. Leser werden bevorzugt (Schreiber kann verhungern).
- **Erzeuger/Verbraucher** (3 Prozesse: einlesen → verbuchen → drucken): zwischen benachbarten Prozessen je eine **Pufferstelle**, anfangs leer. „Ablegen“ legt eine Marke hinein, „Abnehmen“ braucht eine. **Begrenzter Puffer** = Kapazität an der Pufferstelle (z. B. 4).
- **Philosophen**: Stellen „Stäbchen i liegt auf dem Tisch“; Transition „beide Stäbchen nehmen“ hat **beide** Stäbchen-Stellen als Eingang und schaltet **atomar** → kein Deadlock (die Bedingung „ich habe schon eins und warte aufs zweite“ entfällt). Das modelliert das **Wunschverhalten**; mit Semaphoren lässt sich „zwei auf einmal nehmen“ nicht direkt umsetzen (dafür die 4-Stühle-Lösung).
- **Grenzen**: Netze werden bei realen Systemen groß und unübersichtlich, keine Zeitaussagen in der Grundform.
- Exkurs **Pfadausdrücke** (textuell): `;` = Sequenz (`erzeuge; verbrauche`), `n:` = höchstens n nebenläufig (`5:(erzeuge; verbrauche)` = 5 Pufferplätze), `+` = entweder/oder. Leser/Schreiber: beliebig viele Leser alternativ zu einem Schreiber.

### Prüferfrage
**„Was passiert, wenn die mittlere Stelle zwei Marken hätte?“**
> Dann könnten beide lock-Transitionen schalten und beide Prozesse wären gleichzeitig im kritischen Abschnitt. Der gegenseitige Ausschluss wäre weg. Mit zwei Marken beschreibt das Netz beschränkte Nebenläufigkeit (höchstens zwei gleichzeitig), das entspräche einem Semaphor mit 2. Mit **null** Marken könnte nie jemand eintreten, das Netz wäre sofort tot.

---

## 11. Sicherheit: Verschlüsselung, Signatur, sichere E-Mail (Stapel 25, kam in der Prüfung dran!)

### Schutzziele
**Geheimhaltung (Vertraulichkeit)**, **Integrität** (unverfälscht), **Authentizität** (vom richtigen Absender), (Verfügbarkeit). Angreifer können mitlesen, verändern, sich als jemand anders ausgeben (Maskerade), alte Nachrichten wieder einspielen (Replay).

### Symmetrische Verschlüsselung (Stapel 25.2, kurz)
- A und B haben **denselben geheimen Schlüssel**. Verfahren: DES (veraltet), **AES** (Ersetzungen + Umstellungen kombiniert). **Schnell**, auch für Datenströme geeignet.
- Problem: **Schlüsselverteilung**. Wie bekommen beide den Schlüssel, ohne dass ein Angreifer mitliest?
- **Diffie-Hellman**: beide vereinbaren über einen unsicheren Kanal einen gemeinsamen Schlüssel, ohne ihn je zu übertragen. Aber: **keine Authentisierung**, man weiß nicht, mit wem man den Schlüssel vereinbart hat (Man-in-the-Middle).

### Asymmetrische Verschlüsselung
- Jeder hat ein **Schlüsselpaar**: **öffentlicher Schlüssel** (darf jeder kennen) und **geheimer/privater Schlüssel** (nur der Besitzer, z. B. auf Chipkarte).
- Grundeigenschaft: Was mit dem einen Schlüssel verschlüsselt wurde, kann **nur mit dem anderen** entschlüsselt werden.
- **Zwei Anwendungen:**
  1. **Geheimhaltung**: A verschlüsselt mit dem **öffentlichen Schlüssel von B** → nur B kann mit seinem **geheimen Schlüssel** entschlüsseln.
  2. **Integrität + Authentisierung**: A verschlüsselt mit **seinem eigenen geheimen Schlüssel** → jeder kann mit A's öffentlichem Schlüssel entschlüsseln (keine Geheimhaltung!), aber **nur A** konnte das erzeugt haben.
- **RSA** (Rivest, Shamir, Adleman): beruht darauf, dass die **Primfaktorzerlegung großer Zahlen** praktisch nicht machbar ist. p, q groß und prim; n = p·q; z = (p−1)(q−1); d teilerfremd zu z; e mit e·d mod z = 1. Verschlüsseln c = m^e mod n, entschlüsseln m = c^d mod n. Öffentlich (n, e), geheim d. Beispiel aus der Vorlesung: p = 3, q = 11 → n = 33, z = 20, d = 7, e = 3. **Langsam** und aufwendig. Alternative: elliptische Kurven.
- Kein Problem bei der Verteilung des geheimen Schlüssels (der wird nie verteilt). **Neues Problem**: Ist der öffentliche Schlüssel, den ich bekommen habe, **wirklich** der von B? Angreifer C könnte B's Schlüssel abfangen und **seinen eigenen** als „B's Schlüssel“ an A schicken → A verschlüsselt für C.

### Digitale Signatur
1. A bildet einen **Hashwert** über den Klartext, hängt **Name und Datum** an.
2. Das verschlüsselt A mit **seinem geheimen Schlüssel** → Signatur. Klartext + Signatur gehen an B.
3. B berechnet selbst den Hash des Klartexts und entschlüsselt die Signatur mit **A's öffentlichem Schlüssel**. Stimmen die Hashes überein und passen Name/Datum → echt und unverändert.
- Das Datum verhindert **Replay**. Fälschen geht nicht, weil niemand außer A einen passenden verschlüsselten Hash erzeugen kann.
- Signatur allein gibt **keine Geheimhaltung** (jeder kann mitlesen). Für beides: Klartext + Signatur zusätzlich mit **B's öffentlichem Schlüssel** verschlüsseln.

### Zertifikate
- Eine vertrauenswürdige **Zertifizierungsstelle (CA)** bestätigt mit **ihrer digitalen Signatur**: „Dieser öffentliche Schlüssel gehört B.“
- Die Signatur der CA prüft man mit dem öffentlichen Schlüssel der CA. Woher den? → Er muss **extrem öffentlich** sein: Die **Root-Zertifikate** der obersten CAs werden mit Software (Browser, Betriebssystem) mitgeliefert.
- **Zertifikatsketten**: Z3 (Root) zertifiziert Z2, Z2 zertifiziert Z1, Z1 zertifiziert B. Ein einziges **korrumpiertes Glied** macht die ganze Prüfung wertlos. Immer prüfen, ob das Zertifikat **noch gültig** ist.

### Hybride Verfahren (so läuft es in der Praxis, z. B. HTTPS)
Symmetrisch ist schnell, hat aber das Verteil- und Authentisierungsproblem; asymmetrisch löst das, ist aber langsam. Also kombinieren:
1. **Sitzungsschlüssel** vereinbaren (Diffie-Hellman, oder zufällig erzeugen und mit dem öffentlichen Schlüssel des Partners verschlüsselt schicken).
2. **Authentisierung** asymmetrisch (Zertifikat/RSA), damit man weiß, mit wem man redet.
3. Die eigentlichen Daten **symmetrisch** (AES) mit dem Sitzungsschlüssel verschlüsseln.

### Prüferfrage (so wurde sie gestellt)
**„Wie stellt man sicher, dass eine E-Mail unterwegs nicht mitgelesen und nicht verändert wird?“**
> Gegen Mitlesen braucht man Verschlüsselung. Weil asymmetrische Verfahren langsam sind, macht man es hybrid: Ich erzeuge einen zufälligen symmetrischen Sitzungsschlüssel, verschlüssele damit die Mail mit AES und verschlüssele den Sitzungsschlüssel mit dem **öffentlichen Schlüssel des Empfängers**. Nur der Empfänger kann mit seinem **geheimen Schlüssel** den Sitzungsschlüssel und damit die Mail entschlüsseln. Gegen Verändern und für die Echtheit unterschreibe ich digital: Hash über die Mail bilden und mit **meinem geheimen Schlüssel** verschlüsseln; der Empfänger prüft mit meinem öffentlichen Schlüssel. Damit niemand einen falschen öffentlichen Schlüssel unterschiebt (Man-in-the-Middle), werden die öffentlichen Schlüssel durch **Zertifikate** einer vertrauenswürdigen Zertifizierungsstelle bestätigt. In der Praxis heißt das S/MIME (mit Zertifikaten) oder PGP.

---

## 12. Was in den übrigen Stapeln steht (Überblick, Details in den Lernzetteln)

Diese Themen habe ich nicht Video für Video ausgearbeitet, weil sie in den Prüfungsberichten nicht vorkamen und in deinen Lernzetteln schon stehen. Die wichtigsten Punkte zum Mitnehmen:
- **Stapel 1/5: Kernel- vs. User-Mode, Systemaufruf, Trap vs. Interrupt.** Trap = **synchron**, vom laufenden Programm ausgelöst (Systemaufruf, Division durch 0, Page Fault). Interrupt = **asynchron**, von außen (Gerät, Clock). Beide schalten in den Kernel-Mode. Signale = Meldung einer Ausnahmesituation an einen Prozess, ausgeliefert vor dem Rücksprung in den User-Mode; Signal-Handler oder Default (meist Abbruch).
- **Stapel 2/10/11: Dateisystem.** Inode = Verwaltungsinfo einer Datei (Typ, Rechte, Besitzer, Größe, Zeiten, Link-Zähler, Blockadressen direkt/indirekt), **ohne Namen** (der steht im Verzeichnis). Hard Link = weiterer Verzeichniseintrag auf denselben Inode; Symbolic Link = eigene Datei, die einen Pfad enthält. Rechte rwx für user/group/other (640 = rw-r-----). Unix-V7-Layout: Bootblock, Superblock, Inode-Liste, Datenblöcke. Tabellen: Deskriptortabelle (pro Prozess) → File-Tabelle (Position, Modus; nach fork geteilt) → Inode-Tabelle. Buffer Cache puffert Plattenblöcke im Hauptspeicher.
- **Stapel 12.4/12.5:** Konsistenzprüfung (fsck) nach Absturz; Log-strukturierte Dateisysteme; **ZFS** mit Copy-on-Write (Änderung → neuer Block, bis zur Wurzel neu verkettet; alte Version bleibt als Snapshot), Prüfsummen, 128-Bit-Blocknummern; RAID verteilt Daten + Redundanz über mehrere Platten.
- **Stapel 4: Linker/Adressraum.** Text-, Daten-, BSS-, Stack-Segment; Linker löst Referenzen über **Symboltabelle** und **Relocation Table** auf (vorher nur Platzhalter); Bibliotheken; positionsunabhängiger Code.
- **Stapel 13:** Gerätetreiber (oberer Teil im Prozesskontext, unterer im Interrupt), Terminals, Booten.
- **Stapel 15: Threads.** Teilen sich den Adressraum eines Prozesses (Code, Daten, offene Dateien), eigener Stack + Register. Erzeugung billiger als fork, Kommunikation über gemeinsame Variablen, aber dadurch **mehr** Synchronisationsbedarf. pthread_create/join.
- **Stapel 19/21/22:** Monitore (gegenseitiger Ausschluss automatisch, Bedingungsvariablen für Warten), Nachrichtenaustausch/CSP (synchrones Senden/Empfangen, Prozesse direkt adressiert), STM, Sockets, select.
- **Stapel 23/24:** Netze, Schichten, IP (Sanduhrmodell: IP ist die schmale Mitte), TCP, DNS, Web. Kam laut Berichten nicht dran.

---

## Wie du diese Zusammenfassung nutzt
1. Pro Abschnitt erst die **Prüferfrage** laut beantworten, *dann* nachlesen.
2. Diese Skizzen aus dem Kopf zeichnen können: **Prozesszustandsdiagramm**, **Page-Fault-Ablauf**, **Erzeuger/Verbraucher mit Semaphoren**, **Petrinetz kritischer Abschnitt**, **Signatur/hybride Verschlüsselung**.
3. Bei jeder Lösung den Satz „**Was macht dieses Ding genau?**“ beantworten können (Mutex, Semaphor, Marke), daran ist ein Kommilitone gescheitert.
