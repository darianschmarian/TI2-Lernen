---
title: "TI2 Gesamtskript: Bootcamp Tag 1–3"
subtitle: "Mündliche Prüfung Fr 18.12.2026, 14:00 Uhr · Prüfer: Olaf Bergmann · ca. 15 Minuten"
---

::: {.box .info}
**So benutzt du dieses Skript.** Jedes Thema hat dieselben fünf Bausteine:

1. **Kernaussage**: der eine Satz, mit dem du anfängst.
2. **🎤 Sprechsätze**: genau so laut aufsagen. Das ist deine fertige Prüfungsantwort.
3. **✏️ Grafik + So zeichnest du sie**: Skizze abzeichnen, dann ohne Vorlage auf Papier, und bei jedem Strich den Satz daneben sagen.
4. **🔧 Anwenden**: Rechenbeispiel oder Aufgabe, so wie der Prüfer sie stellt.
5. **❓ Typische Nachfragen**: Frage abdecken, laut antworten, dann vergleichen.

**Abkürzungen** werden beim ersten Vorkommen erklärt. Ganz hinten steht zusätzlich ein Abkürzungsverzeichnis zum Nachschlagen.
:::

::: {.box .warn}
**Was die Prüfungsberichte sagen.** Verstehen und Anwenden zählt, nicht Auswendiglernen. Ablauf: kleine Einstiegsfrage („Was ist ein Prozess?“), dann eine mittlere Frage ausführlich (Zustände mit Queues), dann wird auf Papier skizziert. Schwerpunkte: Betriebssystem (BS) und seine Funktionen, Prozesszustände und Scheduler, Page Fault, Paging mit Hex-Adressen, Platte vs. SSD, Erzeuger/Verbraucher mit Mutex (erklären können, **was** der Mutex tut), Semaphore, **Petrinetz kritischer Abschnitt (bei Olaf wahrscheinlich)**, sichere E-Mail, IP/Internet, WWW-Bausteine.

**Taktik:** Erst die Kernaussage in einem Satz, dann das **Warum**, dann Skizze oder Beispiel. Stift sofort nehmen und beim Zeichnen sprechen. Wenn du hängst: laut vom Bekannten herleiten statt zu schweigen.
:::

# TEIL 1 (Tag 1): Betriebssystem, Prozesse, Scheduler, Platte vs. SSD

## 1. Was ist ein Betriebssystem, was sind seine Funktionen?

**Kernaussage:** Ein Betriebssystem (BS) hat zwei Hauptaufgaben: Es **verwaltet die Betriebsmittel** (CPU, Speicher, Geräte) und stellt den Programmen eine **abstrakte Maschine** bereit, die leichter zu benutzen ist als die nackte Hardware.

*CPU = Central Processing Unit, der Prozessor.*

::: {.box .say}
🎤 **Sprechsätze**

Ein Betriebssystem hat zwei Hauptaufgaben: Es verwaltet die Betriebsmittel wie CPU, Speicher und Geräte, und es stellt den Programmen eine abstrakte Maschine bereit, also Prozesse, virtuelle Adressräume und Dateien statt nackter Hardware. Seine Funktionen sind Prozessverwaltung mit Scheduling, Speicherverwaltung mit Paging, das Dateisystem, die Ein- und Ausgabe über Treiber und Interrupts, Synchronisation und Kommunikation sowie der Schutz. Geschützt wird über User-Mode und Kernel-Mode: Programme bitten per Systemaufruf, also per Trap, um Dienste, und jeder Prozess hat eigene Seitentabellen.
:::

| Funktion | Was das BS tut | Brücke zum nächsten Thema |
|---|---|---|
| Prozessverwaltung | Prozesse erzeugen (fork/exec), beenden, Zustände führen, Scheduling | Zustände, Run-Queue, Zeitscheibe |
| Speicherverwaltung | virtueller Speicher, Paging, Page Fault, Verdrängung | Seitentabelle, Clock |
| Dateisystem | Dateien und Verzeichnisse auf Plattenblöcke abbilden | Inode, Puffer-Cache |
| Ein-/Ausgabe (E/A) | Gerätetreiber, Interrupts, Puffer | Platte vs. SSD, Interrupt |
| Synchronisation und Kommunikation | Locks, Semaphore, Pipes, Sockets | kritischer Abschnitt |
| Schutz | Kernel-Mode vs. User-Mode, getrennte Adressräume, Zugriffsrechte | Systemaufruf/Trap |

**Wie das zusammenhängt:** Anwendungen laufen im User-Mode und dürfen die Hardware nicht direkt anfassen. Sie bitten den Kern per **Systemaufruf** um einen Dienst. Ein Systemaufruf ist ein **Trap** und schaltet in den Kernel-Mode. Von außen wird der Kern über **Interrupts** angestoßen, z. B. vom Timer (Zeitscheibe vorbei) oder von der Platte (Daten sind da).

**❓ Typische Nachfragen**

- **Wozu braucht man ein BS?** Ohne BS müsste jedes Programm selbst die Platte ansteuern und könnte andere Programme stören. Mit BS bekommt jeder Prozess scheinbar eine eigene CPU und einen eigenen Speicher, und die Prozesse sind voneinander geschützt.
- **Woran merkt man, dass das BS schützt?** An drei Stellen: (1) am Modus, privilegierte Befehle gehen nur im Kernel-Mode; (2) am Speicher, jeder Prozess hat eigene Seitentabellen und kommt nicht an fremde Page Frames; (3) an den Zugriffsrechten im Dateisystem. Unerlaubter Zugriff löst einen Trap aus, der Kern beendet den Prozess, z. B. mit SIGSEGV (*Signal Segmentation Violation*, „Segmentation Fault“).

## 2. Kernel, Systemaufruf, Trap, Interrupt

**Kernaussage:** Im **User-Mode** sind privilegierte Befehle verboten und nur der eigene Adressraum erreichbar, im **Kernel-Mode** darf der Kern alles. Ein **Trap** kommt synchron vom laufenden Befehl, ein **Interrupt** asynchron von der Hardware.

::: {.box .say}
🎤 **Sprechsätze**

Im User-Mode darf ein Programm keine privilegierten Befehle ausführen und nur auf seinen eigenen Adressraum zugreifen, im Kernel-Mode darf der Kern alles. Das schützt das System vor fehlerhaften Programmen. Ein Systemaufruf geht per Trap in den Kern: Parameter in Register, Trap-Befehl, der Kern prüft die Parameter, führt den Dienst aus und kehrt mit dem Ergebnis zurück. Ein Trap wird synchron vom laufenden Befehl ausgelöst, zum Beispiel ein Systemaufruf oder ein Page Fault. Ein Interrupt kommt asynchron von der Hardware, zum Beispiel vom Timer oder von der Platte.
:::

**Ablauf Systemaufruf (zum Aufzählen):** Programm ruft libc-Funktion (*C-Standardbibliothek*) → Nummer und Parameter in Register → Trap-Befehl → CPU schaltet in den Kernel-Mode, springt an feste Stelle → Kern schaut in der Systemaufruf-Tabelle nach, prüft Parameter, führt aus (kann dabei blockieren, z. B. bei `read()`) → Rückkehr in den User-Mode mit Ergebnis.

| | Trap | Interrupt |
|---|---|---|
| Auslöser | der gerade laufende Befehl | Hardware von außen |
| Zeitpunkt | synchron (vorhersagbar an diesem Befehl) | asynchron (jederzeit) |
| Beispiele | Systemaufruf, Division durch 0, Page Fault, ungültiger Zugriff | Timer, Platte fertig, Tastatur, Netzwerkkarte |

**Signal:** Benachrichtigung an einen Prozess, z. B. SIGINT (Strg+C), SIGSEGV, SIGCHLD (Kind beendet), SIGKILL. Der Prozess kann einen Handler installieren, ignorieren oder die Standardaktion (meist Abbruch) laufen lassen, außer bei SIGKILL und SIGSTOP.

**❓ Typische Nachfragen**

- **Warum gibt es zwei Modi?** Schutz: Ein fehlerhaftes Programm darf weder das System noch andere Prozesse kaputtmachen. Nur der Kern darf E/A machen, die MMU umstellen oder Interrupts sperren.
- **Ist ein Page Fault ein Trap oder ein Interrupt?** Ein Trap, weil ihn der laufende Befehl selbst auslöst.

## 3. Was ist ein Prozess?

**Kernaussage:** Ein Prozess ist ein **Programm in Ausführung**: eigener virtueller Adressraum (Code, Daten, Heap, Stack) plus Ausführungszustand (Register, Befehlszähler).

::: {.box .say}
🎤 **Sprechsätze**

Ein Prozess ist ein Programm in Ausführung. Er hat einen eigenen virtuellen Adressraum mit Code, Daten, Heap und Stack und einen Ausführungszustand aus Registern und Befehlszähler. Der Kern verwaltet zu jedem Prozess PID, Vaterprozess, Zustand, Priorität und offene Dateien. Durch den eigenen Adressraum sind Prozesse voneinander geschützt, und jeder Prozess glaubt, er hätte die Maschine für sich allein.
:::

*PID = Prozess-ID (Prozessnummer), PPID = Parent PID (Nummer des Vaterprozesses).*

**Programm vs. Prozess:** Das Programm ist die passive Datei auf der Platte (das Rezept), der Prozess die aktive Ausführung (das Kochen). Aus einem Programm können mehrere Prozesse entstehen, z. B. zwei Shells.

**Eigenschaften (darauf kam direkt eine Frage):**

- eigener Adressraum → von anderen isoliert (Schutz)
- Zustand (bereit, laufend, blockiert, …)
- PID und Vaterprozess (PPID), Prozesse bilden einen Baum
- Priorität für den Scheduler
- Betriebsmittel: offene Dateien, aktuelles Verzeichnis, Signal-Handler
- Verwaltungsdaten im Kern: **Proc-Struktur** (immer im Hauptspeicher: PID, Zustand, Priorität, Wartekanal) und **User-Struktur** (auslagerbar: Deskriptortabelle, gesicherte Register, Kernel-Stack)

**❓ Typische Nachfragen**

- **Warum trennt Unix Proc- und User-Struktur?** Die Proc-Struktur braucht der Kern auch, wenn der Prozess gar nicht läuft, z. B. um ihn zu wecken oder ihm ein Signal zuzustellen, also muss sie immer im Speicher liegen. Die User-Struktur braucht man nur, wenn der Prozess läuft, sie darf mit ausgelagert werden. Das spart Hauptspeicher.
- **Prozess vs. Thread?** Threads sind Ausführungsstränge innerhalb eines Prozesses. Sie teilen Adressraum und offene Dateien, haben aber eigene Register, Befehlszähler und Stack. Ein Thread-Wechsel ist billiger, aber weil sie Daten teilen, brauchen sie Synchronisation (Locks).

## 4. Prozesszustände und Übergänge ✏️

**Kernaussage:** Ein Prozess ist **laufend**, **bereit** oder **blockiert** (dazu neu und Zombie). Blockiert geht **nie direkt** nach laufend, sondern immer erst nach bereit.

::: {.box .say}
🎤 **Sprechsätze**

Ein Prozess ist laufend, bereit oder blockiert, dazu kommen neu und beendet bzw. Zombie. Bereit heißt, er könnte rechnen und wartet nur auf die CPU. Blockiert heißt, er wartet auf ein Ereignis, zum Beispiel auf Ein-/Ausgabe. Von bereit nach laufend kommt er, wenn der Scheduler ihn auswählt. Läuft seine Zeitscheibe ab, verdrängt ihn der Timer-Interrupt und er ist wieder bereit. Wartet er auf ein Ereignis, wird er blockiert. Tritt es ein, weckt ihn wakeup(), und er wird wieder bereit, nicht direkt laufend.
:::

![Prozesszustände mit Übergängen (aus Zeichentutorial 1)](fig/z1_zustaende.png){.fig}

::: {.box .draw}
✏️ **So zeichnest du es (unter 2 Minuten), mit Satz pro Schritt**

1. **Drei Kästen im Dreieck:** bereit links, laufend rechts, blockiert unten. *„Das sind die drei Kernzustände.“*
2. **Pfeil bereit → laufend**, beschriften „Scheduler wählt aus“. *„Der Scheduler wählt aus der Run-Queue den bereiten Prozess mit der höchsten Priorität.“*
3. **Pfeil laufend → bereit**, „Zeitscheibe abgelaufen“. *„Der Timer-Interrupt verdrängt ihn, oder ein höher priorisierter Prozess wird bereit.“*
4. **Pfeil laufend → blockiert**, „wartet auf E/A“. *„Er wartet auf ein Ereignis: Ein-/Ausgabe, sleep, oder ein Lock ist belegt.“*
5. **Pfeil blockiert → bereit**, „wakeup (Ereignis)“. *„Wenn das Ereignis eintritt, z. B. der Plattencontroller per Interrupt meldet, dass die Daten da sind, ruft der Interrupt-Handler wakeup() auf.“*
6. **Oben ergänzen:** neu → bereit (fork) und laufend → Zombie (exit). *„Zombie bleibt er, bis der Vater wait() macht. In Unix heißen die Zustände SIDL, SRUN, SSLEEP, SSTOP, SZOMB.“*
7. **Gestrichelter Pfeil blockiert → laufend mit ✗:** *„Diesen Übergang gibt es nicht. Wer rechnen darf, entscheidet immer der Scheduler.“* (Bergmann fragt genau danach.)
:::

**Die Queues dazusagen (laut neuem Prüfungsbericht wichtig):** Bereite Prozesse stehen in der **Run-Queue** (nach Priorität in mehrere Listen geteilt, damit man schnell den besten findet). Blockierte stehen in der **Sleep-Queue** (Hashtabelle über den **Wartekanal**, damit wakeup schnell genau die Prozesse findet, die auf dieses Ereignis warten). Der Scheduler wählt aus der Run-Queue, der Timer-Interrupt verdrängt, wakeup stellt aus der Sleep-Queue zurück in die Run-Queue.

**Unix-Namen:** SIDL (wird erzeugt), SRUN (bereit **oder** laufend, steht in der Run-Queue), SSLEEP (schläft auf ein Ereignis), SSTOP (angehalten, z. B. Strg+Z / SIGSTOP, weiter mit SIGCONT), SZOMB (beendet, Exit-Status noch nicht abgeholt). In der Unix-Darstellung wird „laufend“ noch in *user running* und *kernel running* geteilt: Ein Prozess, der einen Systemaufruf macht, läuft weiter, aber im Kernel-Mode.

| Übergang | Auslöser |
|---|---|
| bereit → laufend | Scheduler wählt den Prozess (höchste Priorität) |
| laufend → bereit | Zeitscheibe abgelaufen (Timer-Interrupt) oder höher priorisierter Prozess wird bereit |
| laufend → blockiert | wartet auf Ereignis (E/A, sleep(), Lock belegt) |
| blockiert → bereit | Ereignis tritt ein, wakeup() (z. B. vom Interrupt-Handler der Platte) |
| laufend → Zombie | exit(), Status wartet auf wait() des Vaters |

**Warum gibt es „blockiert“ überhaupt?** Ein Plattenzugriff dauert Millisekunden, das sind Millionen Befehle. Würde der Prozess so lange die CPU behalten, wäre sie verschwendet. Also legt er sich schlafen und ein anderer rechnet. Genau deshalb lohnt sich Mehrprogrammbetrieb.

**❓ Typische Nachfragen**

- **Wie kommt ein Prozess von ready nach running, wer entscheidet?** Der Scheduler. Er wählt aus der Run-Queue den bereiten Prozess mit der höchsten Priorität und teilt ihm die CPU für eine Zeitscheibe zu, z. B. 100 ms.
- **Kann ein blockierter Prozess direkt laufen?** Nein. wakeup() macht ihn bereit, laufen darf er erst, wenn der Scheduler ihn auswählt.
- **Wer weckt einen Prozess, der auf die Platte wartet?** Der Plattencontroller meldet per Interrupt, dass die Daten da sind. Der Interrupt-Handler ruft wakeup() auf den Wartekanal auf, alle darauf schlafenden Prozesse werden bereit.

## 5. Scheduler, Zeitscheibe, Kontextwechsel

**Kernaussage:** Der **Scheduler** entscheidet, welcher bereite Prozess die CPU bekommt, in Unix nach **Priorität**. Jeder darf höchstens eine **Zeitscheibe** lang rechnen.

::: {.box .say}
🎤 **Sprechsätze**

Der Scheduler entscheidet, welcher bereite Prozess die CPU bekommt, in Unix nach Priorität. Jeder Prozess darf höchstens eine Zeitscheibe lang rechnen, zum Beispiel 100 Millisekunden. Dann kommt der Timer-Interrupt und der nächste ist dran. Beim Umschalten sichert der Kern Register und Befehlszähler des alten Prozesses und lädt die des neuen. Wer viel rechnet, verliert Priorität. Dadurch werden Ein-/Ausgabe-intensive und interaktive Prozesse bevorzugt, und keiner verhungert.
:::

![Zeitscheiben: der Scheduler verteilt die CPU (IRQ = Interrupt Request, Unterbrechungsanforderung)](fig/b_scheduler.png){.fig}

::: {.box .draw}
✏️ **So zeichnest du es:** Zeitachse nach rechts. Blöcke A, B, C nacheinander. *„Eine CPU, drei bereite Prozesse.“* Unter jeder Grenze „Timer-IRQ“. *„Hier ist die Zeitscheibe abgelaufen, der Timer-Interrupt holt den Kern, der Scheduler wählt den nächsten.“* Bei C einen kurzen Block, danach „Kern“. *„C ruft read() auf und blockiert, dann wählt der Scheduler sofort den nächsten, C verschenkt den Rest seiner Zeitscheibe nicht.“*
:::

**Kontextwechsel:** Kern sichert Register und Befehlszähler des alten Prozesses (in dessen User-Struktur bzw. Kernel-Stack) → Scheduler wählt den neuen → Kern lädt dessen Register und schaltet den Adressraum um (Seitentabelle). Kostet Zeit, darum sind Zeitscheiben nicht beliebig klein.

**Gründe für eine Umschaltung:** Zeitscheibe abgelaufen · Prozess blockiert (E/A, sleep) · Prozess endet · höher priorisierter Prozess wird bereit · freiwillige Abgabe.

**Wie Unix auswählt:** Priorität = Basispriorität (nice) + CPU-Konto. Wer viel rechnet, bekommt ein höheres Konto, also eine schlechtere Priorität. Das Konto wird periodisch halbiert (Alterung). Ergebnis: E/A-intensive Prozesse (rechnen kurz, blockieren dann) werden bevorzugt, interaktive Programme reagieren schnell, und rechenintensive verhungern nicht.

**❓ Typische Nachfragen**

- **Wozu Zeitscheiben?** Ohne sie könnte ein Prozess mit einer Endlosschleife die CPU für immer behalten. So bekommen alle bereiten Prozesse abwechselnd die CPU (Quasi-Parallelität).
- **Ziele eines Schedulers?** Fairness, hohe CPU-Auslastung, kurze Antwortzeiten, hoher Durchsatz, kein Verhungern, wenig Verwaltungsaufwand. Die Ziele widersprechen sich teilweise, daher Kompromisse wie Prioritäten mit Alterung.
- **Warum E/A-intensive bevorzugen?** Sie brauchen die CPU nur kurz. Lässt man sie schnell dran, starten sie die nächste E/A früh, die Geräte bleiben ausgelastet und interaktive Programme reagieren sofort. Rechenintensive warten dadurch kaum länger.

## 6. Prozesserzeugung: fork, exec, wait

**Kernaussage:** `fork()` kopiert den Prozess, `exec()` ersetzt das Programm, `wait()` holt den Exit-Status des Kindes ab.

::: {.box .say}
🎤 **Sprechsätze**

Mit fork() kopiert sich ein Prozess. Das Kind bekommt 0 zurück, der Vater die PID des Kindes. Das Kind ruft dann exec() auf und ersetzt sein Programm durch ein neues. Dazwischen kann es zum Beispiel die Ausgabe umlenken. Der Vater wartet mit wait() auf das Ende des Kindes und holt dessen Exit-Status ab. Bis dahin ist das beendete Kind ein Zombie. Stirbt der Vater zuerst, übernimmt init das Kind.
:::

**🔧 Anwenden: Was passiert bei `ls > datei` in der Shell?**

1. Shell ruft `fork()` → Kind ist eine Kopie der Shell.
2. Kind lenkt stdout (*Standardausgabe*) auf `datei` um.
3. Kind ruft `exec("ls")` → jetzt läuft ls, PID und offene Dateien (also auch die Umlenkung) bleiben.
4. Vater ruft `wait()` und wartet aufs Ende.

**Details:** fork() liefert im Kind 0, im Vater die PID des Kindes, bei Fehler −1. Kopiert wird per **Copy-on-Write** (COW: Seiten werden erst beim Schreiben wirklich kopiert). exec() kehrt bei Erfolg **nie zurück**, weil das alte Programm nicht mehr existiert. wait() blockiert, bis ein Kind endet, zusätzlich bekommt der Vater SIGCHLD. **Zombie:** beendet, Speicher frei, aber Proc-Eintrag mit Exit-Status bleibt bis wait(). **Waise:** Vater stirbt zuerst → init adoptiert das Kind und ruft später wait() auf.

**❓ Typische Nachfragen**

- **Warum zwei Aufrufe statt einem?** Zwischen fork und exec kann das Kind seine Umgebung einrichten, z. B. Dateideskriptoren umbiegen. So funktionieren E/A-Umlenkung und Pipes.
- **Wozu ist ein Zombie gut?** Sonst ginge der Exit-Status verloren. Er belegt nur noch einen Eintrag in der Prozesstabelle.
- **`bla` vs. `bla &`?** Ohne & wartet die Shell mit wait() (Vordergrund), mit & läuft bla im Hintergrund und die Shell nimmt sofort neue Kommandos an.

## 7. Platte vs. SSD (kam in beiden Prüfungen dran) ✏️

**Kernaussage:** Die Festplatte hat **Mechanik** (Arm, rotierende Scheiben), deshalb ist wahlfreier Zugriff langsam. Die SSD (*Solid State Drive*, Flash-Speicher) hat keine Mechanik, aber Flash-Eigenheiten: nur leere Pages beschreiben, nur blockweise löschen, Zellen verschleißen.

::: {.box .say}
🎤 **Sprechsätze**

Eine Festplatte hat rotierende Scheiben und einen beweglichen Arm. Die Zugriffszeit besteht aus Positionierzeit, Rotationsverzögerung und Übertragung, deshalb ist wahlfreier Zugriff viel langsamer als sequentieller. Darum optimiert das Betriebssystem, zum Beispiel mit dem Fahrstuhlalgorithmus. Eine SSD ist Flash-Speicher ohne Mechanik, wahlfreier Zugriff ist fast so schnell wie sequentieller. Dafür kann sie nur leere Pages beschreiben und nur ganze Blöcke löschen, und die Zellen verschleißen. Deshalb verteilt der Controller die Schreibzugriffe mit Wear Leveling.
:::

![Festplatte vs. SSD](fig/b_platte_ssd.png){.fig}

::: {.box .draw}
✏️ **So zeichnest du es:** Links konzentrische Kreise (Spuren), ein Tortenstück markieren (Sektor), Arm von außen rein. *„Der Arm muss zur Spur fahren, dann muss der Sektor unter den Kopf drehen. Zugriffszeit = Positionieren + Rotation + Übertragung.“* Rechts ein Raster aus Kästchen, eine Zeile umrahmen (Erase-Block). *„Flash: Pages in Erase-Blöcken. Ich kann nur leere Pages beschreiben und nur ganze Blöcke löschen. Eine geänderte Page wird woanders hingeschrieben, die alte ist veraltet, der Controller räumt später blockweise auf.“*
:::

**Festplatte:** Spuren und Sektoren, übereinanderliegende Spuren bilden einen **Zylinder**. Positionierzeit und Rotationsverzögerung dominieren (Millisekunden). Das BS optimiert:

- **Fahrstuhlalgorithmus (SCAN):** Arm fährt in eine Richtung und bedient alle Anfragen auf dem Weg, dann dreht er um. Weniger Armbewegung als FCFS (*First Come First Served*, wer zuerst kommt) und kein Verhungern wie bei SSTF (*Shortest Seek Time First*, kürzeste Suchzeit zuerst).
- **Fast File System:** Zusammengehöriges nah beieinander (Zylindergruppen: Inode, Daten und Verzeichnis in derselben Gruppe), größere Blöcke.

**SSD:** keine Positionier- und Rotationszeit. Schreiben nur in leere Pages, Löschen nur in großen Erase-Blöcken. Zellen vertragen nur begrenzt viele Lösch-/Schreibzyklen → **Wear Leveling** (gleichmäßig verteilen). Der Controller bildet mit der FTL (*Flash Translation Layer*) logische auf physische Blöcke ab. Mit **TRIM** sagt das BS der SSD, welche Blöcke frei sind. Plattenoptimierungen wie der Fahrstuhl bringen nichts mehr.

**❓ Typische Nachfragen**

- **Woraus besteht die Zugriffszeit der Platte?** Positionierzeit (Arm zur Spur) + Rotationsverzögerung (Sektor unter den Kopf) + Übertragungszeit. Die Mechanik dominiert.
- **Warum braucht die SSD keinen Fahrstuhl?** Sie hat keinen Arm, also gibt es keine Armbewegung zu sparen.
- **Warum Wear Leveling?** Würde man immer dieselben Blöcke beschreiben (z. B. Verzeichnisblöcke), wären die schnell kaputt.
- **Warum gibt es eine Speicherhierarchie?** Schneller Speicher ist teuer und klein, billiger groß und langsam. Weil Programme **lokal** zugreifen (zeitlich: dieselbe Adresse bald wieder, räumlich: Nachbaradressen), reicht es, den gerade benutzten Teil im schnellen Speicher zu halten: Register → Cache → Hauptspeicher → SSD/Platte.

# TEIL 2 (Tag 2): Paging, Page Fault, Clock, kritischer Abschnitt, Mutex, Erzeuger/Verbraucher

## 8. Paging: Page, Page Frame, Seitentabelle ✏️

**Kernaussage:** Der virtuelle Adressraum wird in gleich große **Pages** geteilt, der Hauptspeicher in gleich große **Page Frames**. Die **Seitentabelle** (eine pro Prozess) sagt, welche Page in welchem Page Frame liegt.

::: {.box .say}
🎤 **Sprechsätze**

Beim Paging wird der virtuelle Adressraum in gleich große Pages geteilt und der Hauptspeicher in gleich große Page Frames. Eine Seitentabelle pro Prozess sagt, in welchem Page Frame welche Page liegt. Die virtuelle Adresse besteht aus Page-Nummer und Offset. Mit der Page-Nummer schlägt die MMU die Page-Frame-Nummer nach, der Offset wird unverändert angehängt. Der TLB beschleunigt das. Vorteil: keine externe Fragmentierung, und nur die gerade benutzten Seiten müssen im Speicher sein.
:::

*MMU = Memory Management Unit, die Hardware-Einheit, die bei jedem Speicherzugriff virtuelle in physische Adressen umrechnet. TLB = Translation Lookaside Buffer, kleiner schneller Assoziativspeicher, der die zuletzt benutzten Übersetzungen puffert.*

| Begriff ⚠ | Bedeutung |
|---|---|
| **Page** (Seite) | Block fester Größe im **virtuellen** Adressraum des Prozesses, z. B. 4 KiB |
| **Page Frame** (Seitenrahmen) | gleich großer Block im **physischen** Hauptspeicher |
| **Page-Nummer** | oberer Teil der virtuellen Adresse |
| **Page-Frame-Nummer** | oberer Teil der physischen Adresse |
| **Offset** | Position innerhalb der Seite (unterer Teil, wird nie umgerechnet) |

*KiB = Kibibyte = 1024 Byte (2^10). 4 KiB = 4096 Byte = 2^12.*

**Seitentabelleneintrag** (PTE, *Page Table Entry*): Page-Frame-Nummer + **Present/Valid-Bit** (liegt die Seite im Speicher?) + **R-Bit** (referenziert, kürzlich benutzt) + **M-Bit/Dirty-Bit** (verändert) + Schutzbits (lesen/schreiben/ausführen). R- und M-Bit setzt die Hardware.

![Paging-Adressumsetzung, Seitengröße 1024 (aus Zeichentutorial 2)](fig/z2_paging.png){.fig}

::: {.box .draw}
✏️ **So zeichnest du es, mit Satz pro Schritt**

1. **Virtuelle Adresse hinschreiben**, z. B. 5000.
2. **In zwei Kästchen teilen: Page | Offset.** *„Page-Nummer = Adresse div Seitengröße = 5000 div 1024 = 4. Offset = Adresse mod Seitengröße = 904. Binär sind die unteren Bits der Offset, bei 4 KiB die unteren 12.“*
3. **Seitentabelle als Spalte [0] … [5] zeichnen.** *„Der Index ist die Page-Nummer, der Inhalt die Page-Frame-Nummer, dazu Present-, R- und M-Bit.“*
4. **Pfeil von Page 4 auf Eintrag [4] → 2.** *„Vorher schaut die MMU im TLB nach. Eintrag 4 sagt: Page Frame 2.“*
5. **Physische Adresse: Kästchen Frame 2 | Off 904.** *„Physische Adresse = Page-Frame-Nummer und Offset.“*
6. **Bogen von Offset zu Offset: „Offset unverändert“.** *„Der Offset bleibt gleich, weil Page und Page Frame gleich groß sind. Physisch: 2 · 1024 + 904 = 2952.“*
7. **Bei einem Eintrag „–“ dazuschreiben „Present = 0 → Page Fault“.** *„Steht im Eintrag nichts, löst die MMU einen Page Fault aus.“*
:::

### 🔧 Anwenden: Adressen umrechnen (das wird gerechnet!)

::: {.box .recipe}
**Rezept (laut mitsprechen)**

1. **Seitengröße → Offset-Bits.** 1 KiB = 2^10 → 10 Bit · 4 KiB = 2^12 → 12 Bit · 8 KiB = 2^13 → 13 Bit.
2. **Adresse teilen:** obere Bits = Page-Nummer, untere Bits = Offset. **Eine Hex-Ziffer = genau 4 Bit.** Ist die Offset-Breite ein Vielfaches von 4 (12 Bit), sind es einfach die letzten 3 Hex-Ziffern. Sonst die Adresse binär hinschreiben und dort schneiden.
3. **Seitentabelle nachsehen:** Valid = 1 → dort steht der Page Frame. Valid = 0 → Page Fault.
4. **Zusammensetzen:** physisch = Frame-Nummer · Seitengröße + Offset. Anders gesagt: Frame-Nummer vorne, Offset unverändert hinten dran.

**Merksatz:** Der Offset wird nie umgerechnet. Er ist die Position innerhalb der Seite.
:::

*Hex = Hexadezimal (Basis 16, Ziffern 0–9, A=10 … F=15). „0x“ vor einer Zahl heißt: hexadezimal.*

**Beispiel A (glatt, 4 KiB = 12 Bit Offset):** virtuelle Adresse **0x3A7F**.
Offset = letzte 3 Hex-Ziffern = **0xA7F**, Page = **3**. Tabelle: Page 3 → Frame 7. Physisch = **0x7A7F**.

> *Sprechmuster:* „Die Seite ist 4 KiB groß, also 2 hoch 12, also sind die unteren 12 Bit der Offset. Das sind genau die letzten drei Hex-Ziffern. Der Rest ist die Page-Nummer, hier 3. In der Seitentabelle steht für Page 3 das Valid-Bit auf 1 und der Page Frame 7. Den Offset übernehme ich unverändert, also ist die physische Adresse 0x7A7F. Wäre das Valid-Bit 0 gewesen, hätte es einen Page Fault gegeben.“

**Beispiel B (krumm, 1 KiB = 10 Bit Offset):** virtuelle Adresse **0x1F3C**.

```
0x1F3C   = 0001 1111 0011 1100        (jede Hex-Ziffer → 4 Bit)
Schnitt nach 10 Bit von rechts:
           000111 | 11 0011 1100
           Page 7 | Offset 0x33C
```

Tabelle: Page 7 → Frame **0x12**. Physisch = 0x12 · 0x400 + 0x33C = 0x4800 + 0x33C = **0x4B3C**.
*(0x400 = 1024 = Seitengröße. Mal 0x400 heißt: 10 Bit nach links schieben.)*

**Beispiel C (8 KiB = 13 Bit Offset):** **0x5ABC** = 010 | 1 1010 1011 1100 → Page **2**, Offset **0x1ABC**. Page 2 → Frame 5: 5 · 0x2000 + 0x1ABC = 0xA000 + 0x1ABC = **0xBABC**.

**Beispiel D (dezimal, wie im Tutorial):** Seitengröße 1024, Adresse 5000 → Page 5000 div 1024 = 4, Offset 5000 mod 1024 = 904. Page 4 → Frame 2 → 2 · 1024 + 904 = **2952**.

**Selbst rechnen (Lösung in Klammern, erst abdecken):**

1. 4 KiB, Adresse 0x5123, Page 5 → Frame 2. *(0x2123)*
2. 4 KiB, Adresse 0x2C10, Page 2 → Frame 0xB. *(0xBC10)*
3. 1 KiB, Adresse 0x0D21: Page und Offset? *(0000 1101 0010 0001 → 000011 | 01 0010 0001 → Page 3, Offset 0x121)*
4. Seitengröße 1000 (dezimal), Adresse 3456, Page 3 → Frame 9. *(Page 3, Offset 456 → 9456)*

**Warum überhaupt Paging?** Läge der ganze Adressraum am Stück im Speicher, gäbe es **externe Fragmentierung** (Lücken zwischen Prozessen), der Prozess müsste komplett passen und Heap/Stack könnten schlecht wachsen. Mit Paging kann jede Page in jedem freien Page Frame liegen, nur die gerade benutzten Seiten müssen im Speicher sein (Lokalität). Keine externe Fragmentierung, nur etwas **interne** (letzte Seite halb leer).

**❓ Typische Nachfragen**

- **Page vs. Page Frame?** Page = Block im virtuellen Adressraum, Page Frame = gleich großer Block im physischen Speicher. Eine Page kann in irgendeinem Page Frame liegen oder gerade gar nicht im Speicher sein.
- **Wer rechnet das?** Die MMU in Hardware bei jedem Speicherzugriff. Das BS füllt nur die Seitentabellen und behandelt Page Faults.
- **Wozu der TLB?** Ohne ihn bräuchte jeder Speicherzugriff einen zusätzlichen Zugriff auf die Seitentabelle, also doppelt so lang. Wegen der Lokalität trifft man fast immer.
- **Wie viele Seiten hat der Adressraum?** 32-Bit-Adressen, 4 KiB Seiten → 20 Bit Page-Nummer → 2^20 ≈ 1 Mio. Einträge pro Tabelle. Deshalb gibt es mehrstufige Seitentabellen.
- **Wie teilen Prozesse Code?** Ihre Seitentabellen zeigen auf denselben Page Frame (z. B. libc, oder Copy-on-Write nach fork).
- **Paging vs. Segmentierung?** Segmente sind logische Einheiten unterschiedlicher Größe (Text, Daten, Stack) mit Basis + Länge und eigenen Rechten. Passt zur Programmstruktur, aber externe Fragmentierung. Kombination: jedes Segment wird gepaged.

## 9. Page Fault ✏️

**Kernaussage:** Ein Page Fault ist ein **Trap**, den die MMU auslöst, wenn auf eine Page zugegriffen wird, die in keinem Page Frame liegt (Present = 0). Er ist **kein Fehler**, sondern normaler Betrieb beim Paging on Demand.

::: {.box .say}
🎤 **Sprechsätze**

Ein Page Fault tritt auf, wenn ein Prozess auf eine Page zugreift, die gerade in keinem Page Frame liegt. Die MMU löst dann einen Trap aus. Der Kern prüft, ob der Zugriff gültig ist, sonst gibt es SIGSEGV. Dann sucht er einen freien Page Frame, verdrängt notfalls eine Seite und schreibt sie zurück, falls sie verändert wurde. Er lädt die Seite von der Platte, währenddessen schläft der Prozess. Danach wird die Seitentabelle aktualisiert und der Befehl wiederholt.
:::

![Ablauf eines Page Faults](fig/b_pagefault.png){.fig}

::: {.box .draw}
✏️ **So zeichnest du es:** Acht Kästchen als Kette, bei jedem Kästchen den Satz sagen:
1 Zugriff → 2 MMU: Present = 0 → 3 Trap in den Kern → 4 gültig? (nein → SIGSEGV) → 5 Frame frei? (nein → Seite verdrängen, wenn dirty erst zurückschreiben) → 6 Seite von der Platte laden (*„Prozess ist dabei blockiert, ein anderer rechnet“*) → 7 Seitentabelle: Frame eintragen, Present = 1 → 8 Befehl wiederholen.
:::

**Verbindung zu den Prozesszuständen (gut zum Ausbauen!):** Während des Ladens ist der Prozess **blockiert**. Wenn die Platte fertig ist, meldet sie das per **Interrupt**, der Handler ruft **wakeup()**, der Prozess wird **bereit**, und erst wenn der Scheduler ihn wählt, wird der Befehl wiederholt.

**❓ Typische Nachfragen**

- **Warum muss eine verdrängte Seite manchmal zurückgeschrieben werden?** Wenn ihr Dirty-Bit gesetzt ist, wurde sie verändert, und die Kopie auf der Platte ist veraltet. Unveränderte Seiten kann man einfach verwerfen.
- **Woher kommt die Seite?** Aus dem Swap-Bereich oder aus der Programmdatei.
- **Was ist Thrashing?** Die Working Sets (gerade benötigte Seiten) aller Prozesse passen nicht in den Speicher. Jeder verdrängt dem anderen ständig Seiten, das System macht fast nur noch Page Faults. Abhilfe: **Swapping**, ganze Prozesse auslagern.

## 10. Verdrängung und Clock-Hand ✏️ ⚠

**Kernaussage:** Clock-Hand ist eine Annäherung an LRU: Ein Zeiger läuft im Kreis über die Page Frames. R = 1 → R := 0, weiter (zweite Chance). R = 0 → Frame als frei vermerken, **Inhalt bleibt** (Reclaim möglich).

::: {.box .say}
🎤 **Sprechsätze**

Beim Clock-Hand-Algorithmus sind die Page Frames im Kreis angeordnet, und ein Zeiger läuft herum. Ist das R-Bit 1, wird es auf 0 gesetzt, und die Seite bekommt eine zweite Chance. Ist es 0, wird der Page Frame als frei vermerkt. Der Inhalt bleibt dabei erhalten. Wird die Seite wieder gebraucht, bevor der Frame neu vergeben ist, holt man sie per Reclaim ohne Plattenzugriff zurück. Der Zeiger läuft auch ohne Page Fault und hält eine Freispeicherreserve vor. Bei großem Speicher nimmt man einen zweiten Zeiger im festen Abstand.
:::

**Verdrängungsstrategien (der Reihe nach nennen):**

- **Optimal** (OPT): die Seite, die am längsten nicht mehr gebraucht wird. Braucht Zukunftswissen → nur Vergleichsmaßstab.
- **FIFO** (*First In First Out*): älteste geladene Seite raus. Wirft auch dauernd benutzte Seiten raus.
- **LFU** (*Least Frequently Used*): am seltensten benutzte raus. Früher oft benutzte bleiben ewig.
- **LRU** (*Least Recently Used*): am längsten nicht benutzte raus. Gute Näherung ans Optimum, exakt aber zu teuer (Zeitstempel bei jedem Zugriff).
- **NRU** (*Not Recently Used*): R-Bit bei Zugriff setzen, periodisch löschen, eine Seite mit R = 0 zufällig wählen. Annäherung an LRU.
- **Clock-Hand:** wie NRU, aber der Reihe nach mit umlaufendem Zeiger.

![Clock-Hand durchgespielt (aus Zeichentutorial 3)](fig/z3_clock.png){.fig}

::: {.box .draw}
✏️ **So zeichnest du es, mit Satz pro Schritt**

1. **Page Frames als Ziffernblatt** (Frame 0 bis 5), in jeden die Seite und ihr R-Bit. *„R = 1 heißt kürzlich benutzt, das setzt die Hardware.“*
2. **Zeiger auf Frame 0.**
3. **Regel daneben:** R = 1 → R := 0, weiter. R = 0 → Frame frei vermerken.
4. **Frame 0 (A, R = 1):** *„R auf 0 setzen, zweite Chance, Zeiger geht weiter.“*
5. **Frame 1 (B, R = 0):** *„Frame wird als frei vermerkt, kommt in die Freiliste. B bleibt aber drin! Zeiger weiter.“*
6. *„Wird B wieder gebraucht, bevor Frame 1 neu vergeben ist → **Reclaim**, kein Plattenzugriff. Die Uhr läuft auch ohne Page Fault, der Page-Dämon hält eine Freispeicherreserve.“*
7. **Zweiter Zeiger** im festen Abstand: *„Vorderer löscht R, hinterer gibt frei, wenn R noch 0 ist.“*
:::

**🔧 Anwenden (auf Papier durchspielen):** 4 Frames, Zeiger auf Frame 0, Inhalte A(R=1) B(R=0) C(R=1) D(R=1). Neue Seite E wird gebraucht, keine Reserve.
→ Frame 0: A hat R=1 → R:=0, weiter. → Frame 1: B hat R=0 → frei, **E kommt in Frame 1**, Zeiger auf Frame 2. Wird kurz danach B gebraucht, ist Frame 1 schon neu vergeben → **kein Reclaim**, B muss von der Platte.

**Zeigergeschwindigkeit:** zu langsam → Reserve läuft leer, und bis der Zeiger wiederkommt, sind alle Seiten wieder referenziert → keine Auswahl möglich. Zu schnell → viele Seiten gelten als unbenutzt und werden unnötig verdrängt (Reclaim mildert das). Unix passt die Geschwindigkeit an die Zahl freier Frames an.

**Kein R-Bit in Hardware?** Unix simuliert es über das Valid-Bit: Der Dämon setzt valid = 0, ein Zugriff löst einen Page Fault aus, der Handler sieht, dass der Inhalt noch im Frame liegt → Reclaim, valid = 1.

**❓ Typische Nachfragen**

- **Was passiert bei R = 0 genau?** Der Frame kommt in die Freiliste, der Inhalt bleibt aber erhalten. Erst wenn der Frame neu vergeben wird, ist die alte Seite weg.
- **Was ist ein Reclaim?** Eine Seite, deren Frame schon als frei vermerkt war, wird wieder benutzt, bevor der Frame neu vergeben wurde. Sie wird aus der Freiliste zurückgeholt, ohne Plattenzugriff.
- **An welchen Algorithmus ist NRU angelehnt?** An LRU. Statt exakter Zeitstempel nur das R-Bit.
- **Wozu der zweite Zeiger?** Bei großem Speicher dauert ein Umlauf zu lange. Der Abstand der Zeiger bestimmt, wie lange eine Seite Zeit hat, sich als benutzt zu melden, unabhängig von der Speichergröße.
- **Warum gibt es keinen perfekten Algorithmus?** Dafür müsste man die zukünftigen Zugriffe kennen.

## 11. Nebenläufigkeit, Race Condition, kritischer Abschnitt ✏️

**Kernaussage (roter Faden Was → Problem → Lösung):** Mehrere Prozesse greifen verzahnt auf gemeinsame Daten zu → **Race Condition** → der betroffene Code ist der **kritische Abschnitt** (k.A.) → Lösung: wechselseitiger Ausschluss mit einem **Lock**.

::: {.box .say}
🎤 **Sprechsätze (als eine zusammenhängende Antwort üben!)**

Nebenläufig heißt, dass mehrere Prozesse oder Threads verzahnt laufen und auf gemeinsame Daten zugreifen. Das Problem ist die Race Condition: count++ besteht aus LOAD, ADD und STORE, und wird dazwischen umgeschaltet, geht ein Update verloren. Der Code, der die gemeinsamen Daten anfasst, ist der kritische Abschnitt, darin darf höchstens einer gleichzeitig sein. Die Lösung ist ein Lock mit atomarem Test-and-Set, das aktiv oder schlafend wartet. Die Lösung bringt neue Gefahren wie Verklemmung und Lost Wakeup, und fürs bedingte Warten braucht man Ereignisvariablen oder Semaphore.
:::

**Begriffe (Bergmann):**

- **Nebenläufig:** Aktivitäten sind voneinander unabhängig, Reihenfolge nicht festgelegt (Oberbegriff). **Quasi-parallel:** eine CPU, abwechselnd. **Parallel:** wirklich gleichzeitig auf mehreren CPUs.
- **Race Condition** (Wettlaufsituation): Ergebnis hängt von der Reihenfolge der Verschränkung ab.
- **Kritischer Abschnitt:** Code, der auf gemeinsame Daten zugreift, höchstens einer gleichzeitig.
- **Mehrseitige Synchronisation:** „entweder A oder B“ = gegenseitiger Ausschluss.
- **Einseitige Synchronisation:** „erst A, dann B“ = Reihenfolge (erst erzeugen, dann verbrauchen).

![Race Condition: count++ = LOAD, ADD, STORE](fig/b_race.png){.fig}

::: {.box .draw}
✏️ **So zeichnest du es:** Drei Spalten: Thread A, Thread B, count. *„count ist 5. A lädt 5 ins Register und addiert, hat also 6. Jetzt kommt der Timer-Interrupt, umgeschaltet. B lädt auch 5, addiert, schreibt 6. Zurück zu A: A schreibt seine 6. Zweimal count++ ausgeführt, aber count ist nur 6 statt 7. Ein Update ist verloren.“*
:::

**Wie groß ist der kritische Abschnitt?** Vom Lesen der gemeinsamen Variable bis zum letzten Schreiben, **inklusive der Prüfung, die davon abhängt**, z. B. `if (zaehler < max) zaehler++;`. ⚠ Typischer Fehler: Lock geöffnet und sofort wieder geschlossen, Prüfung und Erhöhen standen ungeschützt dahinter.

**❓ Typische Nachfragen**

- **Warum ist count++ ein Problem?** Weil es aus LOAD, ADD, STORE besteht. Wird nach dem LOAD umgeschaltet und der andere erhöht ebenfalls, schreiben beide denselben Wert zurück.
- **Ein- vs. mehrseitige Synchronisation?** Mehrseitig: entweder A oder B im k.A., Reihenfolge egal. Einseitig: B darf erst, wenn A etwas getan hat.

## 12. Was ein Mutex / Lock wirklich tut ✏️ ⚠

**Kernaussage:** Ein Mutex (*Mutual Exclusion*, wechselseitiger Ausschluss) ist eine Sperrvariable. `lock()` **prüft und belegt in einem unteilbaren Schritt**, sonst wartet der Thread. `unlock()` gibt frei und weckt einen Wartenden. (Daran ist ein Kommilitone gescheitert!)

::: {.box .say}
🎤 **Sprechsätze**

Ein Mutex ist eine Sperrvariable mit lock() und unlock(). lock() prüft, ob der Mutex frei ist, und belegt ihn im selben unteilbaren Schritt. Dafür gibt es einen Hardware-Befehl wie exchange oder test-and-set. Ist er belegt, wartet der Thread. unlock() gibt ihn frei und weckt einen Wartenden. So ist immer höchstens einer im kritischen Abschnitt. Der Mutex schützt aber nichts automatisch, es funktioniert nur, weil sich alle Threads daran halten, vorher lock() aufzurufen. Warten kann aktiv sein, als Spinlock, oder blockierend mit sleep und wakeup.
:::

![Was ein Mutex tut](fig/b_mutex.png){.fig}

::: {.box .draw}
✏️ **So zeichnest du es:** Links Thread A mit Pfeil „lock()“ in einen Kasten „kritischer Abschnitt: count++, Puffer ändern“. Rechts Kasten „Mutex: BELEGT“, darunter Warteschlange B, C. *„A hat lock() bekommen, der Mutex ist belegt. B und C wollen auch und schlafen in der Warteschlange. Bei unlock() wird der Mutex frei, einer wird geweckt und bekommt ihn. Entscheidend: lock() prüft und belegt in einem unteilbaren Schritt.“*
:::

**In 6 Punkten (frei sprechen können):**

1. Sperrvariable mit zwei Operationen, lock() und unlock().
2. lock(): frei → in einem unteilbaren Schritt belegen, Thread läuft in den k.A. Belegt → warten, **blockierend** (schläft in Warteschlange) oder **aktiv** (Spinlock).
3. unlock(): wieder frei, ein Wartender wird geweckt und bekommt ihn.
4. **Warum klappt das?** Prüfen und Belegen sind **atomar**. Das liefert die Hardware (test-and-set bzw. exchange, x86: `xchg`). Mit einer normalen bool-Variable ginge es nicht: zwischen „ist frei?“ und „jetzt belegt“ könnte umgeschaltet werden, beide kämen rein.
5. Er schützt nichts automatisch. Der Mutex weiß nicht, welche Daten er schützt.
6. Ergebnis: höchstens ein Thread zwischen lock() und unlock(), count++ läuft effektiv unteilbar.

**Bergmanns Implementierungen:**

```c
spin_lock()    { while (key.exchange(true)); }               // aktiv
spin_unlock()  { key = false; }
block_lock()   { while (key.exchange(true)) sleep(&key); }   // blockierend
block_unlock() { key = false; wakeup(&key); }
```

**Kriterien für Locking-Verfahren:** (1) gegenseitiger Ausschluss, (2) keine Verklemmung, (3) kein „After-you-after-you“ (beide lassen sich ewig den Vortritt), (4) kein Verhungern, (5) wer nicht in den k.A. will, darf andere nicht aufhalten.

| | aktiv (Spinlock) | blockierend |
|---|---|---|
| Wie | Schleife fragt ständig ab | Thread schläft, wird bei unlock geweckt |
| Kosten | verbrennt CPU-Zeit | Kontextwechsel (teuer) |
| Sinnvoll | sehr kurze k.A. auf Mehrprozessor | sonst, und immer auf Einprozessor |

**Lost Wakeup:** block_lock ist selbst ein kritischer Abschnitt. A sieht „belegt“ und wird **vor** dem sleep() unterbrochen. B gibt frei und ruft wakeup(), es schläft aber noch niemand, das wakeup verpufft. Dann schläft A ein und wird nie geweckt. **Lösung:** Einprozessor-Kern: Nicht-Präemption (im Kernel-Mode wird nicht umgeschaltet), mit Interrupt-Handlern zusätzlich Unterbrechungsausschluss. Mehrprozessor: Spinlock + **sleepl()**, das den Prozess schlafen legt und **im selben Schritt** den Spinlock freigibt.

**❓ Typische Nachfragen**

- **Warum reicht keine bool-Variable?** `while(key); key = true;` sind mehrere Maschinenbefehle. Wird zwischen Prüfen und Setzen umgeschaltet, sehen beide „frei“.
- **Warum nicht einfach mit gehaltenem Spinlock schlafen?** Dann käme niemand mehr an den Spinlock, um wakeup() aufzurufen. Deshalb sleepl().
- **Leser/Schreiber mit einem Lock?** Geht nicht, Leser sollen gleichzeitig lesen. Lösung: Lock rw für Schreiber gegen Leser plus Zähler der Leser, geschützt durch ein zweites Lock. Erster Leser holt rw, letzter gibt es frei.
- **Verklemmung durch Locks?** Wenn zwei Prozesse zwei Locks in umgekehrter Reihenfolge holen. Abhilfe: Locks immer in fester Reihenfolge anfordern.

## 13. Erzeuger/Verbraucher mit Mutex (kam so dran) ✏️

**Prüfer-Situation:** Auf dem Zettel steht „Prozess 1: erzeuger()“ und „Prozess 2: verbraucher()“. Du sollst das Problem lösen und erklären.

**Kernaussage:** Puffer und Zähler = kritischer Abschnitt → **Mutex** (mehrseitig). Zusätzlich **Warten bei leer/voll** (einseitig) → Ereignisvariablen nichtLeer/nichtVoll.

::: {.box .say}
🎤 **Sprechsätze**

Puffer und Zähler sind der kritische Abschnitt, den schütze ich mit einem Mutex. Das ist die mehrseitige Synchronisation. Zusätzlich braucht es eine einseitige Synchronisation: Der Verbraucher wartet, solange der Puffer leer ist, der Erzeuger, solange er voll ist. Dafür nehme ich Ereignisvariablen: Gewartet wird in einer while-Schleife mit wait(), das den Mutex dabei freigibt. Nach dem Ablegen bzw. Entnehmen ruft der andere signal() auf. Erzeugen und Verbrauchen selbst stehen außerhalb des Locks, damit der kritische Abschnitt kurz bleibt.
:::

![Erzeuger/Verbraucher mit Mutex (aus Zeichentutorial 4)](fig/z4_ev.png){.fig}

::: {.box .draw}
✏️ **So zeichnest du es, mit Satz pro Schritt**

1. **Erzeuger links, Verbraucher rechts.**
2. **Puffer mit N Plätzen dazwischen.** *„Erzeuger legt ab, Verbraucher entnimmt.“*
3. **`int count` darunter.** *„Gemeinsamer Zähler. count++ ist LOAD/ADD/STORE, also gefährlich.“*
4. **Gestrichelter Rahmen um Puffer + count: „Mutex m“.** *„Das ist der kritische Abschnitt, mehrseitige Synchronisation, nur einer gleichzeitig drin.“*
5. **Wartebedingungen an die Seiten:** Erzeuger „wartet, wenn count == N“, Verbraucher „wartet, wenn count == 0“. *„Das ist die einseitige Synchronisation.“*
6. **Bögen oben/unten:** nichtLeer.signal() (Erzeuger → Verbraucher), nichtVoll.signal() (Verbraucher → Erzeuger). *„Wer wen weckt.“* Dann den Code dazuschreiben.
:::

```c
Puffer buf[N]; int count = 0;
Mutex m; Condition nichtLeer, nichtVoll;

erzeuger() {                         verbraucher() {
  while (true) {                       while (true) {
    x = produziere();                    m.lock();
    m.lock();                            while (count == 0)
    while (count == N)                     nichtLeer.wait(m);
      nichtVoll.wait(m);                 x = entnehme(); count--;
    lege_ab(x); count++;                 nichtVoll.signal();
    nichtLeer.signal();                  m.unlock();
    m.unlock();                          verbrauche(x);
  }                                    }
}                                    }
```

**Zeile für Zeile begründen:**

- `m.lock()/m.unlock()`: mehrseitige Synchronisation. Pufferzugriff und count++/count-- sind der k.A. Ohne Lock: falscher Zählerstand.
- `while (count == 0) nichtLeer.wait(m)`: einseitige Synchronisation. **wait(m) gibt den Mutex beim Warten frei** (sonst könnte der Erzeuger nie ablegen) und holt ihn beim Aufwachen zurück.
- **while statt if:** Nach dem Aufwachen neu prüfen, weil inzwischen ein anderer schneller gewesen sein kann.
- `signal()` ist **verpuffend**: wartet niemand, geht es verloren. Das ist ok, weil count den Zustand festhält.
- produziere() und verbrauche() stehen **außerhalb** des Locks: k.A. so kurz wie möglich.

**Variante „nur mit Locks“** (falls er das verlangt): count++/count-- jeweils zwischen m.lock() und m.unlock(). Bei leerem bzw. vollem Puffer Lock wieder freigeben und erneut versuchen. Dazusagen: *„Das ist aktives Warten, mit Ereignisvariablen oder Semaphoren geht es besser.“*

**❓ Typische Nachfragen**

- **Was passiert ohne Lock?** Beide verändern count gleichzeitig, ein Update geht verloren. Der Zähler stimmt nicht mehr mit dem Puffer überein: Der Verbraucher liest einen leeren Platz oder der Erzeuger überschreibt ein Element.
- **Was macht der Mutex hier genau?** Er sorgt dafür, dass Prüfen von count und Ändern von Puffer + count zusammen unteilbar sind: lock() prüft und belegt atomar, sonst wartet der Thread.
- **Wie bildet man wait()/signal() auf lock()/unlock() ab?** Mit einem Lock, das am Anfang belegt ist: wait() = lock() (der Wartende blockiert), signal() = unlock() (der andere kommt durch).
- **Was heißt verpuffend?** Ein signal() oder wakeup(), bei dem niemand wartet, hat keine Wirkung und wird nicht gespeichert.

# TEIL 3 (Tag 3): Semaphore, Petrinetze, sichere E-Mail, IP, WWW

## 14. Semaphore ⚠

**Kernaussage:** Ein Semaphor (Dijkstra) ist ein **Zähler ≥ 0 plus Warteschlange**. **P()** erniedrigt, blockiert bei 0. **V()** erhöht und weckt ggf. einen Wartenden. Der Initialwert bestimmt den Zweck.

::: {.box .say}
🎤 **Sprechsätze**

Ein Semaphor ist ein Zähler mit einer Warteschlange. P() erniedrigt den Zähler und blockiert, wenn er schon 0 ist. V() erhöht ihn und weckt einen Wartenden. Mit Startwert 1 schützt man einen kritischen Abschnitt, mit 0 macht man einseitige Synchronisation, mit n verwaltet man n gleiche Betriebsmittel. Erzeuger/Verbraucher löst man mit drei Semaphoren: voll mit 0, leer mit N und mutex mit 1. Dabei muss man erst leer.P() und dann mutex.P() machen, sonst droht eine Verklemmung.
:::

*P = passeeren (passieren, auch down/acquire), V = vrijgeven (freigeben, auch up/release). Niederländisch, weil Dijkstra Niederländer war.*

**Zwei Erweiterungen gegenüber einem Lock:** (1) **Zähler:** n dürfen gleichzeitig hinein, und ein V() wird **gemerkt** (verpufft nicht wie signal()). (2) **Fair** (klassisch): FIFO-Warteschlange, Bedienung in Ankunftsreihenfolge.

| Initialwert | Zweck | Beispiel |
|---|---|---|
| 1 | kritischer Abschnitt (mehrseitig) | `s.P(); count++; s.V();` |
| 0 | einseitige Synchronisation | A: `erzeugen(); s.V();` · B: `s.P(); verbrauchen();` |
| n > 1 | n gleichartige Betriebsmittel | 3 Drucker: `drucker(3)` |

### 🔧 Anwenden: Erzeuger/Verbraucher mit Semaphoren (auswendig!)

```c
Sema voll(0);    // zählt belegte Plätze  (einseitig: Verbraucher wartet bei leer)
Sema leer(N);    // zählt freie Plätze    (einseitig: Erzeuger wartet bei voll)
Sema mutex(1);   // schützt den Puffer    (mehrseitig)

erzeuger:    x = produziere(); leer.P(); mutex.P(); lege_ab(x);   mutex.V(); voll.V();
verbraucher: voll.P(); mutex.P(); x = entnehme(); mutex.V(); leer.V(); verbrauche(x);
```

- **Warum reicht voll allein nicht?** Nur bei unendlichem Puffer. Ein Semaphor hat keine Obergrenze, also zählt ein zweites (leer) den freien Platz.
- **Reihenfolge wichtig:** erst leer.P(), dann mutex.P(). Umgekehrt: Bei vollem Puffer hält der Erzeuger den mutex und wartet auf leer, der Verbraucher kommt nie an den mutex, um Platz zu machen → **Verklemmung**.

**Weitere klassische Probleme mit Semaphoren:** Leser/Schreiber → §14a, speisende Philosophen mit `chair(4)` → §14b.

**Probleme von Semaphoren:** Implementierung ist selbst ein k.A. (→ Spinlock + sleepl, sonst Lost Wakeup). Keine Bindung an die Blockstruktur: P() oder V() vergessen/vertauscht merkt kein Compiler (darum **Monitore**). **Konvois:** wegen FIFO-Fairness laufen alle im Gänsemarsch, viele Kontextwechsel. **Donnernde Herde:** bei Freigabe werden alle geweckt, nur einer bekommt es, die anderen schlafen sofort wieder ein.

**❓ Typische Nachfragen**

- **Was haben Semaphore mehr als blockierende Locks?** Einen Zähler (n gleichzeitig, V() geht nicht verloren) und klassisch eine faire FIFO-Warteschlange.
- **Kleine Aufgabe:** A: `s1.P() … s2.V()`, B: `s2.P() … s1.V()`, s1 = 1, s2 = 0. Ausschluss gewährleistet? *Ja, aber A und B müssen sich streng abwechseln, A fängt an. Will einer zweimal hintereinander, blockiert er, obwohl der Abschnitt frei ist. Unbefriedigend.*
- **Was ist ein Monitor?** Modul, in dem höchstens ein Prozess gleichzeitig aktiv ist (Ausschluss automatisch durch den Compiler), dazu Ereignisvariablen für einseitige Synchronisation. Behebt das Vergessen von P()/V().

## 14a. Leser/Schreiber-Problem ✏️

**Kernaussage:** Viele **Leser** dürfen **nebenläufig** auf einen Datenbestand zugreifen, ein **Schreiber** muss **exklusiv** zugreifen, und während des Schreibens darf auch keiner lesen. Lösung: Mutex `rw` plus Leserzähler `count`, der selbst durch einen zweiten Mutex `s` geschützt ist. **Der erste Leser sperrt rw, der letzte gibt es frei.**

::: {.box .say}
🎤 **Sprechsätze**

Beim Leser/Schreiber-Problem greifen mehrere Prozesse auf einen Datenbestand zu, manche lesend, manche schreibend. Lesende Zugriffe stören sich nicht, also sollen beliebig viele Leser nebenläufig zugelassen werden. Schreiben ist ein kritischer Abschnitt und muss exklusiv sein, und während geschrieben wird, darf auch keiner lesen, weil die Datenstruktur zeitweise inkonsistent sein kann. Ein einfaches Lock um Lesen und Schreiben wäre zwar korrekt, schützt aber zu viel, weil sich dann auch die Leser gegenseitig ausschließen. Deshalb nimmt man einen Mutex rw für Schreiber gegen alle und einen Zähler der aktiven Leser. Der erste Leser holt rw, der letzte gibt ihn frei. Den Zähler schützt ein zweiter Mutex s. Nachteil: Leser werden bevorzugt, ein Schreiber kann verhungern.
:::

![Leser/Schreiber: viele Leser gleichzeitig, Schreiber allein](fig/leser_schreiber.svg){.fig}

**Warum überhaupt? (Vorlesungsbeispiel Cursor):** Ein Point hat x und y. `move()` schreibt beide, `position()` liest beide.
Zwei Schreiber verzahnt: A setzt x1, B setzt x2 und y2, A setzt y1 → Ergebnis (x2, y1), das keiner wollte.
Leser und Schreiber verzahnt: Leser liest x1, Schreiber schreibt P2, Leser liest y2 → er glaubt (x1, y2), weder alt noch neu.
Ein lock()/unlock() in **beiden** Methoden ist korrekt, aber *„damit allerdings zu viel geschützt“*: kein nebenläufiges Lesen mehr, also noch keine Lösung des Leser/Schreiber-Problems.

### 🔧 Anwenden: Lösung in 3 Schritten herleiten (genau so wie auf Bergmanns Folien)

::: {.box .draw}
✏️ **So schreibst du es auf, Schritt für Schritt mit Satz:**

1. **Leser und Schreiber alternativ:** `Mutex rw;` Schreiber `rw.lock(); Schreiben; rw.unlock();`, Leser genauso. *„Jetzt ist Schreiben exklusiv, aber auch nur ein Leser gleichzeitig.“*
2. **Mehr als einen Leser zulassen:** `int count = 0;` Leser: `count++; if (count==1) rw.lock();` … Lesen … `count--; if (count==0) rw.unlock();` *„Nur der erste Leser sperrt rw gegen Schreiber, alle weiteren Leser kommen direkt durch. Der letzte macht das Licht aus.“*
3. **Zähler schützen:** `Mutex s;` um beide Zählerstellen. *„count++ ist selbst LOAD/ADD/STORE, ein gemeinsamer Zähler, also ein kritischer Abschnitt.“*
:::

```c
Mutex rw;          // Schreiber gegen Schreiber und gegen Leser
int count = 0;     // Anzahl aktiver Leser
Mutex s;           // schützt count

reader() {                          writer() {
  s.lock();                           rw.lock();
  count++;                            // Schreiben
  if (count == 1) rw.lock();          rw.unlock();
  s.unlock();                       }
  // Lesen   (nicht geschützt: nebenläufig erlaubt)
  s.lock();
  count--;
  if (count == 0) rw.unlock();
  s.unlock();
}
```

**Mit Semaphoren identisch:** `Sema rw(1); int count = 0; Sema s(1);` und überall `lock()` → `P()`, `unlock()` → `V()` („Lösung analog zu Lock-Verfahren“).

**Beispielablauf durchspielen (so fragt er gern):** Leser 1 kommt: count = 1, er holt rw. Leser 2 und 3 kommen: count = 2, 3, sie lesen sofort mit, ohne rw. Schreiber 1 kommt: rw.lock() blockiert, weil rw vom ersten Leser gehalten wird. Erst wenn der **letzte** Leser count auf 0 bringt, gibt er rw frei, dann darf Schreiber 1 schreiben. Kommen in der Zwischenzeit immer neue Leser nach, wird count nie 0 → **Schreiber verhungert**.

**❓ Typische Nachfragen**

- **Warum reicht ein einziges Lock nicht?** Es lässt nur einen gleichzeitig hinein, Leser sollen aber parallel lesen dürfen. Ein Lock um alles schützt zu viel.
- **Wozu der Mutex s?** count ist eine gemeinsame Variable. Ohne s: Lost Update beim Zählen, oder zwei Leser erhöhen fast gleichzeitig und keiner sieht count == 1 (keiner sperrt rw), oder ein Schreiber schnappt sich rw zwischen Prüfung und lock.
- **Wer wird bevorzugt?** Die Leser. Solange Leser nachkommen, bleibt rw belegt, der Schreiber kann verhungern.
- **Ist das ein- oder mehrseitig?** Mehrseitige Synchronisation (Schreiber gegen alle), mit der Lockerung, dass Leser untereinander nicht ausgeschlossen werden.
- **Im Petrinetz?** Gemeinsame Stelle mit N Marken: ein Leser nimmt 1, ein Schreiber mit Kantengewicht N alle.

## 14b. Speisende Philosophen und Verklemmungen ✏️

**Kernaussage:** 5 Philosophen, 5 Stäbchen, zum Essen braucht jeder **zwei**. Jedes Stäbchen ist ein **kritischer Abschnitt**, zwei nacheinander greifen ist ein **geschachtelter kritischer Abschnitt**. Greifen alle zuerst links → **Verklemmung (Deadlock)**. Lösung: **`Sema chair(4)`**, nur 4 dürfen gleichzeitig an den Tisch.

::: {.box .say}
🎤 **Sprechsätze**

Fünf Philosophen sitzen am Tisch, abwechselnd denken und essen sie. Zwischen je zwei Tellern liegt ein Stäbchen, zum Essen braucht man aber zwei, also können höchstens zwei gleichzeitig essen. Jedes Stäbchen ist ein kritischer Abschnitt, das ist mehrseitige Synchronisation, z. B. mit je einem Semaphor mit 1. Weil man die zwei Stäbchen nacheinander greift, entstehen geschachtelte kritische Abschnitte. Nehmen alle gleichzeitig ihr linkes Stäbchen, hält jeder eins und wartet auf das rechte, das der Nachbar hält: eine Verklemmung. Lösung: einen Philosophen vom Wettbewerb ausschließen, mit einem Semaphor chair mit 4, also nur vier Stühle. Dann bekommt immer mindestens einer beide Stäbchen und der Zyklus kann nicht entstehen.
:::

![Speisende Philosophen: Zyklus und chair(4)-Lösung](fig/philosophen.svg){.fig}

::: {.box .draw}
✏️ **So zeichnest du es:** Kreis als Tisch, fünf kleine Kreise P0–P4 drumherum, zwischen je zwei Philosophen einen Strich (Stäbchen). *„Jeder braucht das linke und das rechte.“* Dann bei jedem Philosophen einen Pfeil zum Nachbarn: *„Alle haben ihr linkes genommen und warten auf das rechte. Das ist ein Zyklus von fordert-an / belegt-durch, also eine Verklemmung.“* Dann einen Stuhl durchstreichen: *„Mit chair(4) sitzen höchstens vier am Tisch, dann bleibt immer ein Stäbchen übrig und einer kann essen.“*
:::

### 🔧 Anwenden: Semaphor-Lösung (Bergmanns Folie, 2 Schritte)

```c
Sema stick[5];          // Array von 5 Semaphoren, je mit 1 initialisiert
Sema chair(4);          // 2. Schritt: nur 4 Stühle

philosoph(int i) {
  while (1) {
    ... denken ...
    chair.P();                    // 2. Schritt
    stick[i].P();                 // linkes Stäbchen
    stick[(i+1)%5].P();           // rechtes Stäbchen
    ... speisen ...
    stick[i].V();
    stick[(i+1)%5].V();
    chair.V();                    // 2. Schritt
  }
}
```

**Schritt 1** (nur stick[]) ist korrekt, was den Ausschluss angeht, aber **verklemmungsgefährdet**. **Schritt 2** mit chair(4) verhindert den Zyklus: Von 4 Philosophen mit 5 Stäbchen bekommt nach dem Schubfachprinzip mindestens einer beide.

### Verklemmungen allgemein (Bergmanns 4 Randbedingungen)

**Verklemmung:** Zwei (oder mehr) Prozesse warten auf Betriebsmittel, die nur der/die andere(n) Wartende(n) freigeben kann/können. Sie entsteht nur, wenn **alle vier** zusammenkommen:

1. **Exklusive Belegung:** Betriebsmittel, die ein Prozess exklusiv für sich belegt hat.
2. **Halten und Warten:** Jeder Beteiligte hat schon Belegungen und wartet auf weitere.
3. **Keine Abgabe:** Belegtes bleibt belegt (keine freiwillige Abgabe, kein Zwangsentzug).
   *(1–3 zusammen = geschachtelte kritische Abschnitte)*
4. **Zyklus** von „fordert an / belegt durch“ (= unterschiedliche Schachtelung).

*(Das sind die sogenannten Coffman-Bedingungen.)*

| Behandlung | Idee | bei den Philosophen |
|---|---|---|
| a) **Ignorieren** | selten und nicht sicherheitskritisch → Nutzer bricht ab | – |
| b) **Entdecken und Beheben** | Betriebsmittelgraph periodisch auf Zyklen prüfen, einen Prozess zwangsentfernen | ein „Diener“ merkt es und reagiert |
| c) **Verhindern** (eine Bedingung ausschließen) | 1. Exklusivität vermeiden (Spezialfall **Spooling**: Drucker-Dämon) | Diener füttert die Philosophen |
| | 2. Alles auf einmal anfordern (oft Verschwendung) | beide Stäbchen gleichzeitig nehmen |
| | 3. Freiwillige Abgabe (ggf. alten Zustand wiederherstellen) vs. Zwangsentzug (i. d. R. Chaos) | erstes Stäbchen wieder hinlegen |
| | 4. Zyklus verhindern: Betriebsmittel nach aufsteigender Nummer anfordern | ein Philosoph ist **„Linkshänder“** |
| d) **Vermeiden** | **Bankiersalgorithmus:** Maximalbedarf vorher bekannt, nur Belegungen gewähren, die in einem **sicheren Zustand** bleiben | 5. Stäbchen nicht an den 5. Philosophen geben (analog zur Stühle-Lösung) |

**🔧 Bankiers-Beispiel (Folie):** 10 gleichartige Betriebsmittel. A: max 5, belegt 2 · B: max 3, belegt 1 · C: max 9, belegt 5 → 2 frei.
**Sicher**, weil es eine Reihenfolge gibt: erst B (braucht noch max. 2) → danach 3 frei → A (braucht noch 3) → danach 5 frei → C (braucht noch 4). Will C jetzt ein weiteres, wird **abgelehnt**: danach wäre nur 1 frei, und A, B, C brauchen u. U. alle mehr → **unsicherer Zustand**, Verklemmung möglich.

**❓ Typische Nachfragen**

- **Wie setzt man Semaphore bei den Philosophen ein?** (offizielle Fragefolie!) Jedes Stäbchen ein Semaphor mit 1, zusätzlich chair(4), siehe Code.
- **Welche Bedingungen führen zur Verklemmung?** Die vier oben, erst die vierte (Zyklus) macht aus geschachtelten k.A. eine Verklemmung.
- **Wie verhindert man sie bei den Philosophen?** Je eine Bedingung brechen: Diener füttert, beide Stäbchen gleichzeitig, Stäbchen wieder hinlegen, ein Linkshänder. Oder vermeiden: vier Stühle bzw. 5. Stäbchen nicht an den 5. geben.
- **Was ist ein sicherer Zustand?** Es gibt eine Reihenfolge, in der alle Prozesse mit ihrem Maximalbedarf fertig werden.
- **Warum nicht einfach den ganzen Tisch als einen k.A.?** Keine Verklemmung, aber dann isst immer nur einer, obwohl zwei gleichzeitig könnten: unnötig wenig Nebenläufigkeit.
- **Wie sieht es im Petrinetz aus?** Transition „beide Stäbchen nehmen“ hat beide Stäbchen-Stellen als Eingang und schaltet atomar, damit entfällt „halten und warten“.

## 15. Petrinetze ✏️ (bei Olaf wahrscheinlich: er zeichnet, du erklärst)

**Kernaussage:** Petrinetz = **Stellen** (Kreise), **Transitionen** (Balken), **Kanten** (nur Stelle → Transition → Stelle) und **Marken** (Punkte). Eine Transition schaltet, wenn **jede Eingangsstelle mindestens eine Marke** hat.

::: {.box .say}
🎤 **Sprechsätze**

Ein Petrinetz besteht aus Stellen, Transitionen, Kanten und Marken. Eine Transition kann schalten, wenn jede Eingangsstelle eine Marke hat. Dann nimmt sie aus jeder Eingangsstelle eine Marke und legt in jede Ausgangsstelle eine. Beim kritischen Abschnitt hat jeder Prozess einen Kreislauf aus lock, kritischem Abschnitt und unlock. In der Mitte liegt die Stelle frei mit genau einer Marke, die beide lock-Transitionen brauchen. Wer zuerst schaltet, nimmt sie weg, der andere kann nicht schalten, bis unlock sie zurücklegt. Deshalb ist immer höchstens einer im kritischen Abschnitt.
:::

**Grundlagen:**

- **Stellen:** Zustände, Bedingungen, Puffer. **Transitionen:** Ereignisse, Aktionen. **Marken:** aktueller Zustand (Markierung), z. B. wo ein Prozess gerade ist oder wie viele Betriebsmittel frei sind.
- **Schaltregel:** aktiviert, wenn jede Eingangsstelle ≥ 1 Marke hat. Beim Schalten: aus jeder Eingangsstelle eine Marke weg, in jede Ausgangsstelle eine dazu. Sind mehrere aktiviert, ist nicht festgelegt, welche schaltet (**Nichtdeterminismus**, wie beim Scheduler).
- **Erweiterungen:** Stellen mit Maximalkapazität, Kanten mit Gewicht.
- **Lebendig:** es gibt immer eine Transition, die schalten kann. **Todesgefährdet:** es kann eine Markierung erreicht werden, in der keine mehr schalten kann (Verklemmung).
- **Muster:** Sequenz · Nebenläufigkeit (Transition mit zwei Ausgangsstellen startet zwei Zweige, mit zwei Eingangsstellen führt sie zusammen = Synchronisation) · Alternative (eine Stelle, zwei Ausgangstransitionen = Konflikt) · beschränkte Nebenläufigkeit (gemeinsame Stelle mit n Marken).

### 15a. Petrinetz kritischer Abschnitt (kam in der Prüfung dran)

![Petrinetz kritischer Abschnitt, Zustand nachdem lock1 geschaltet hat (aus Zeichentutorial 5)](fig/z5_petri_ka.png){.fig}

::: {.box .draw}
✏️ **So zeichnest du es, mit Satz pro Schritt**

1. **Prozess 1 links:** Stelle „außerhalb des k.A.“ mit einer Marke. *„Die Marke zeigt, wo der Prozess gerade ist.“*
2. **Darunter Transition lock1 (Balken) und Stelle „im k.A.“.** *„Kanten immer nur Stelle → Transition → Stelle.“*
3. **Transition unlock1 und Rückkante nach oben.** *„Der Prozess läuft im Kreis, immer wieder rein und raus.“*
4. **Prozess 2 rechts spiegelbildlich.** *„Noch können beide gleichzeitig hinein, nichts verbindet sie.“*
5. **In die Mitte Stelle „frei“ mit genau einer Marke.** *„Sie ist das Lock, bzw. ein Semaphor mit 1.“*
6. **Kanten frei → lock1 und frei → lock2.** *„Jedes lock braucht jetzt zwei Marken: die vom eigenen Prozess und die aus frei.“*
7. **Kanten unlock1 → frei und unlock2 → frei.** *„Wer rausgeht, legt die Marke zurück.“*
8. **Durch Schalten erklären:** *„lock1 hat geschaltet, die Marke aus frei ist weg. lock2 ist nicht aktiviert, weil frei leer ist. Erst unlock1 legt sie zurück. Invariante: k.A.1 + k.A.2 + frei = 1, also nie beide drin.“*
:::

**Erklär-Reihenfolge, wenn er das Netz hinzeichnet:**

1. „Links ist Prozess 1, rechts Prozess 2. Jeder läuft im Kreis: unkritischer Teil → lock → im kritischen Abschnitt → unlock → zurück.“
2. „Die Marke oben zeigt, wo der Prozess gerade ist.“
3. „In der Mitte ist die Stelle frei mit genau einer Marke. Sie ist Eingang beider lock- und Ausgang beider unlock-Transitionen.“
4. „Warum ist nur einer drin? lock1 kann nur schalten, wenn oben links eine Marke liegt **und** frei eine Marke hat. Schaltet lock1, ist frei leer, lock2 ist nicht mehr aktiviert.“
5. „Invariante: Marken in k.A.1 + k.A.2 + frei = 1.“
6. „Wer zuerst darf, wenn beide wollen, ist nicht festgelegt. Das Netz ist lebendig.“ (Die Stelle „im k.A.“ kann man beliebig verfeinern.)

### 15b. Petrinetz Erzeuger/Verbraucher (beschränkter Puffer)

![Petrinetz Erzeuger/Verbraucher (aus Zeichentutorial 6)](fig/z6_petri_ev.png){.fig}

::: {.box .draw}
✏️ **So zeichnest du es:**

1. **Erzeuger links als Kreislauf:** erzeugen → ablegen → zurück. Eine Marke = der Erzeuger.
2. **Verbraucher rechts genauso:** entnehmen → verbrauchen → zurück.
3. **Stelle „belegt“ mit 0 Marken in die Mitte:** ablegen legt eine hinein, entnehmen braucht eine. *„Leerer Puffer → entnehmen nicht aktiviert = Verbraucher wartet, wie Semaphor voll(0).“*
4. **Stelle „frei“ mit N Marken:** ablegen braucht eine, entnehmen legt eine zurück. *„Voller Puffer → frei leer → Erzeuger wartet, wie leer(N).“*

**Merksatz:** Stelle = Semaphor, Eingangskante = P(), Ausgangskante = V().
:::

**Leser/Schreiber im Petrinetz:** Stelle mit N Marken. Ein Leser nimmt 1, ein Schreiber mit Kantengewicht N alle. Also viele Leser oder ein Schreiber allein.

⚠ **Typische Fehler, nicht machen:** nicht in jede Stelle eine Marke legen (Anfangsmarkierung bewusst wählen), eine Stelle pro Sache, Markenbilanz prüfen (keine Marken, die sich ansammeln).

**❓ Typische Nachfragen**

- **Was kann man mit Petrinetzen beschreiben?** Nebenläufige Systeme: was gleichzeitig passieren kann, was nacheinander passieren muss und wo synchronisiert wird.
- **Was heißt lebendig, was todesgefährdet?** Siehe oben. Beispiel todesgefährdet: Philosophen, die alle das linke Stäbchen nehmen.
- **Wie modelliert man einen beschränkten Puffer?** Zwei Stellen: belegt (0) und frei (N), siehe 15b.

## 16. Sichere E-Mail ✏️

**Kernaussage:** **Hybrid**: Mail symmetrisch mit zufälligem Sitzungsschlüssel verschlüsseln, den Sitzungsschlüssel asymmetrisch mit Bobs öffentlichem Schlüssel. **Signatur**: Hash der Mail mit Alices privatem Schlüssel. So macht es S/MIME.

*S/MIME = Secure/Multipurpose Internet Mail Extensions, Standard für verschlüsselte und signierte E-Mail. AES = Advanced Encryption Standard (symmetrisch). RSA = Rivest–Shamir–Adleman (asymmetrisch, nach den Erfindern). CA = Certification Authority, Zertifizierungsstelle.*

::: {.box .say}
🎤 **Sprechsätze**

Jeder Teilnehmer hat ein Schlüsselpaar aus öffentlichem und privatem Schlüssel. Zertifikate bestätigen, welcher öffentliche Schlüssel wem gehört. Gegen Mitlesen verschlüsselt Alice die Mail symmetrisch mit einem zufälligen Sitzungsschlüssel und diesen Schlüssel mit Bobs öffentlichem Schlüssel. Nur Bob kann ihn mit seinem privaten Schlüssel entschlüsseln. Gegen Verändern signiert Alice: Sie verschlüsselt einen Hash der Mail mit ihrem privaten Schlüssel, Bob prüft das mit Alices öffentlichem Schlüssel. So macht es zum Beispiel S/MIME.
:::

![Sichere E-Mail, hybrid wie S/MIME](fig/b_email.png){.fig}

::: {.box .draw}
✏️ **So zeichnest du es:** Alice links, Bob rechts. Nachricht m → Kasten „AES_K(m)“ → Bob. *„Die Mail wird symmetrisch mit einem zufälligen Schlüssel K verschlüsselt, das ist schnell.“* Darunter K → „RSA mit Bobs öffentlichem Schlüssel“ → mitgeschickt. *„Nur K wird asymmetrisch verschlüsselt. Nur Bob kann K mit seinem privaten Schlüssel auspacken.“* Ganz unten: „Signatur = Hash(m) mit Alices privatem Schlüssel“. *„Bob bildet den Hash selbst und prüft die Signatur mit Alices öffentlichem Schlüssel. Gleich → unverändert und wirklich von Alice.“*
:::

**Grundbegriffe:**

- **Schutzziele:** Vertraulichkeit (keiner liest mit), Integrität (keiner ändert unbemerkt), Authentizität (Absender ist echt), Verfügbarkeit, Verbindlichkeit (Absender kann es nicht abstreiten).
- **Symmetrisch** (z. B. AES): ein gemeinsamer geheimer Schlüssel. Schnell, aber Schlüsselaustausch-Problem, und n Teilnehmer brauchen n(n−1)/2 Schlüssel.
- **Asymmetrisch** (z. B. RSA): Schlüsselpaar. Mit dem öffentlichen verschlüsselt, kann nur der private entschlüsseln. Langsam.
- **Hybrid:** das Beste aus beiden: schnell und kein Schlüsselaustausch-Problem.
- **Digitale Signatur:** Hash mit privatem Schlüssel des Absenders, Prüfung mit dessen öffentlichem Schlüssel.
- **Zertifikat:** Eine CA bestätigt mit ihrer Signatur, dass ein öffentlicher Schlüssel zu einer Person gehört (Name, öffentlicher Schlüssel, Aussteller, Gültigkeit, Signatur der CA).

**❓ Typische Nachfragen**

- **Warum nicht alles asymmetrisch?** Viel zu langsam. Deshalb nur den kurzen Sitzungsschlüssel.
- **Wozu Zertifikate?** Sonst könnte ein Angreifer in der Mitte seinen eigenen Schlüssel als Bobs ausgeben, die Mail lesen und weiterverschlüsselt an Bob schicken.
- **Mit welchem Schlüssel wird signiert, mit welchem verschlüsselt?** Signieren: eigener **privater**. Verschlüsseln: **öffentlicher** des Empfängers.
- **Arten der Authentisierung?** Wissen (Passwort, PIN), Besitz (Karte, Handy, Token), Sein (Fingerabdruck). Zwei-Faktor kombiniert zwei verschiedene Arten.

*PIN = Persönliche Identifikationsnummer.*

## 17. IP und Internet

**Kernaussage:** Das Internet ist ein **Netz aus Netzen**, verbunden über **Router**. IP (*Internet Protocol*) ist die gemeinsame Vermittlungsschicht: weltweite Adressen und Weiterleitung von Datagrammen, **verbindungslos und ohne Garantie**.

::: {.box .say}
🎤 **Sprechsätze**

Das Internet ist ein Netz aus Netzen, verbunden über Router. IP ist die gemeinsame Vermittlungsschicht über allen Netztechniken. IP gibt jeder Schnittstelle eine Adresse aus Netz- und Hostanteil und leitet Datagramme einzeln von Router zu Router weiter, verbindungslos und ohne Garantie. Die TTL verhindert endloses Kreisen. Zuverlässigkeit liefert erst TCP darüber, mit Verbindungsaufbau, Sequenznummern, Bestätigungen und Wiederholung.
:::

*TTL = Time To Live, Lebensdauerzähler im Paket. TCP = Transmission Control Protocol (zuverlässige Verbindung). UDP = User Datagram Protocol (ohne Garantien). ACK = Acknowledgement, Bestätigung. WLAN = Wireless Local Area Network.*

**Was IP leistet:**

- **Sanduhr:** oben viele Anwendungen, unten viele Netztechniken (Ethernet, WLAN, Mobilfunk), in der Mitte nur IP.
- **Adressierung:** Jede Schnittstelle hat eine IP-Adresse aus **Netzanteil + Hostanteil** (Präfix, z. B. /24). Router schauen nur auf den Netzanteil → kleine Routing-Tabellen.
- **Routing:** Jedes Datagramm wird einzeln Router für Router weitergereicht, jeder entscheidet nur den nächsten Schritt.
- **Best effort:** Pakete können verloren gehen, sich überholen, doppelt ankommen.
- **TTL:** jeder Router zählt herunter, bei 0 verworfen (keine ewig kreisenden Pakete).
- **IPv4 vs. IPv6:** 32 vs. 128 Bit. IPv6 behebt Adressknappheit, einfacherer Header, Router fragmentieren nicht mehr.

::: {.box .draw}
✏️ **Skizze Kapselung (so hinschreiben):** Beim Senden gibt jede Schicht ihren Header dazu, beim Empfänger wird umgekehrt ausgepackt.

```
[ Ethernet-Header [ IP-Header [ TCP-Header [ HTTP: GET /index.html ] ] ] ]
   nächster Knoten   Adressen,    Ports,          Anwendung
                     Routing      Zuverlässigkeit
```
:::

**TCP** macht aus IP etwas Zuverlässiges: Verbindungsaufbau mit 3-Wege-Handshake, Sequenznummern, ACK mit Wiederholung bei Timeout, Flusskontrolle, Staukontrolle. **UDP** = IP + Ports, ohne Garantien (z. B. DNS, Streaming).

**❓ Typische Nachfragen**

- **Wie findet ein Paket seinen Weg?** Absender prüft, ob das Ziel im eigenen Netz liegt (Netzanteil gleich). Wenn ja direkt, sonst an den Default-Router. Jeder Router sucht in seiner Routing-Tabelle den passenden Netzanteil, zählt die TTL herunter und gibt weiter, bis das Paket im Zielnetz ist.
- **Warum TCP, wenn es IP gibt?** IP garantiert nichts. TCP sorgt für Reihenfolge, Vollständigkeit und Wiederholung.

## 18. WWW: URL, HTML, HTTP ✏️

**Kernaussage:** Das WWW (*World Wide Web*) ist ein **Dienst auf dem Internet**, kein eigenes Netz, Client-Server-Modell. Drei Bausteine: **URL** (Name + Ort), **HTML** (Dokumentformat), **HTTP** (Übertragungsprotokoll).

*URL = Uniform Resource Locator. URI = Uniform Resource Identifier (Oberbegriff, eine URL ist ein URI mit Ortsangabe). HTML = Hypertext Markup Language. HTTP = Hypertext Transfer Protocol (https = mit TLS, Transport Layer Security, verschlüsselt). DNS = Domain Name System, löst Rechnernamen in IP-Adressen auf.*

::: {.box .say}
🎤 **Sprechsätze**

Das WWW besteht aus drei Bausteinen: URLs als eindeutige Namen mit Ortsangabe, HTML als Dokumentformat mit Tags und Links, und HTTP als Anfrage-Antwort-Protokoll über TCP. Der Browser löst den Rechnernamen per DNS auf, baut eine TCP-Verbindung auf, schickt GET mit dem lokalen Bezeichner und bekommt einen Statuscode wie 200 oder 404, Kopfzeilen und den Inhalt. Das Web ist ein Dienst auf dem Internet und nicht das Internet selbst.
:::

### URL (im Prüfungsbericht: „was ist das?“ – Protokoll, Host, Pfad reichte)

![Aufbau einer URL](fig/b_url.png){.fig}

::: {.box .say}
🎤 Eine URL bezeichnet ein Objekt im Web eindeutig und sagt zugleich, wo es liegt. Sie besteht aus dem Protokoll, dem Rechnernamen, optional dem Port, und dem Pfad zum Objekt auf diesem Rechner, dazu optional einer Anfrage nach dem Fragezeichen und einem Anker nach dem #. Der Rechnername wird über DNS in eine IP-Adresse aufgelöst, dann holt der Browser das Objekt per HTTP.
:::

::: {.box .draw}
✏️ **So zeichnest du es:** Die URL hinschreiben und darunter Klammern mit Beschriftung:
`https` = Schema/Protokoll · `www.uni-bremen.de` = Rechner (DNS → IP) · `:443` = Port (optional) · `/studium/ti2.html` = lokaler Bezeichner (Pfad) · `?q=1` = Parameter/Anfrage.
:::

### HTML und HTTP

- **HTML:** Text mit Auszeichnungen (Tags) in spitzen Klammern, Start- und End-Tag, z. B. `<h1>…</h1>`, `<p>`, `<ul><li>`. Kopf (`<head>`, Titel) und Rumpf (`<body>`), hierarchische logische Struktur. Bilder ausgelagert und per URL eingebunden. Links `<a href="URL">` = Hypertext.
- **HTTP:** textbasiertes Anfrage-Antwort-Protokoll über TCP (Port 80, https 443 mit TLS). Kommandos GET (holen), PUT (ablegen), POST (Formular schicken), DELETE. Antwort mit dreistelligem Statuscode: 1xx in Arbeit, **2xx OK** (200), 3xx Umleitung, **4xx Clientfehler** (404 Not Found), 5xx Serverfehler. Dann Kopfzeilen (Typ, Sprache, Länge) und Inhalt.

**🔧 Anwenden: Was passiert bei `https://www.uni-bremen.de/studium/index.html`?**

```
Browser ──DNS──────────────────────►  "www.uni-bremen.de" → IP-Adresse
Browser ──TCP-Verbindung (Port 443, + TLS)──►  Server
Browser ──GET /studium/index.html──►  Server
Browser ◄──200 OK, Content-Type: text/html, <html>…──  Server
Browser liest HTML, findet <img src=…> → weitere GETs für die Bilder
```

**❓ Typische Nachfragen**

- **Internet vs. WWW?** Internet = Infrastruktur (über IP verbundene Netze). WWW = ein Dienst darauf, wie E-Mail. Das Web nutzt das Internet über TCP und DNS.
- **Schwäche des frühen HTTP?** Pro TCP-Verbindung nur ein Objekt: Seite mit drei Bildern = vier Verbindungen, jede beginnt mit Slow Start. Keine Metadaten, nur ein Webserver pro IP-Adresse. Spätere Versionen halten die Verbindung offen und senden den Rechnernamen im Host-Header mit.

## 19. Kurzantworten, falls er woanders hinspringt

- **Inode:** Verwaltungsblock einer Datei: Typ, Rechte, Eigentümer, Größe, Zeiten, Anzahl Links, Blockadressen. **Kein Name**, der steht im Verzeichnis (Name → Inode-Nummer).
- **Hard Link:** zweiter Verzeichniseintrag auf denselben Inode. **Symbolic Link:** eigene kleine Datei mit einem Pfad, kann ins Leere zeigen und über Dateisystemgrenzen gehen.
- **chmod 640:** Eigentümer lesen+schreiben, Gruppe lesen, andere nichts. (r = 4, w = 2, x = 1)
- **Verklemmung angehen:** ignorieren · erkennen und beheben · zur Laufzeit vermeiden (Bankiersalgorithmus, nur sichere Zustände) · durch Entwurf verhindern (Betriebsmittel immer in fester Reihenfolge anfordern).
- **Pipe:** unidirektionaler Kanal, stdout des einen wird stdin (*Standardeingabe*) des anderen (`ls | wc`).
- **Buffer Cache (Puffer-Cache):** Kern hält kürzlich benutzte Plattenblöcke im Hauptspeicher, Schreiben verzögert → weniger Plattenzugriffe.
- **First-Fit / Best-Fit:** erste passende Lücke (schnell) vs. kleinste passende (wenig Verschnitt, aber viele winzige Reste).

# Generalprobe: so läuft das Gespräch wahrscheinlich

Nur die Fragen lesen, laut mit Skizze antworten, 15 Minuten Uhr stellen.

1. Was ist ein Betriebssystem? Was ist ein Prozess, welche Eigenschaften hat er? → §1, §3
2. Welche Zustände gibt es? Zeichnen Sie. Wie kommt ein Prozess von bereit nach laufend, wer entscheidet? (Queues nennen!) → §4
3. Was passiert, wenn die Zeitscheibe abläuft? → §5
4. Was ist Paging? Page vs. Page Frame? Rechnen Sie diese Hex-Adresse um. → §8
5. Was ist ein Page Fault, was passiert dabei? → §9
6. Welche Seite wird verdrängt? Wie arbeitet Clock-Hand? → §10
7. Was ist der Unterschied zwischen SSD und Festplatte? → §7
8. (Zettel: Prozess 1 erzeuger(), Prozess 2 verbraucher()) Lösen Sie das Problem. → §13
9. Was macht das Lock eigentlich? Warum funktioniert es? → §12
10. Wie würden Sie das mit Semaphoren machen? → §14
11. Wie löst man Leser/Schreiber? Wie können Semaphore bei den speisenden Philosophen eingesetzt werden? Welche Bedingungen führen zur Verklemmung? → §14a, §14b
12. (Er zeichnet das Petrinetz) Erklären Sie. Warum ist nur einer im kritischen Abschnitt? → §15a
13. Wie verschickt man eine E-Mail so, dass sie keiner mitlesen kann? → §16
14. Was ist IP? Was sind die Bausteine des WWW? Was ist eine URL? → §17, §18

# Abkürzungsverzeichnis

| Abkürzung | Bedeutung |
|---|---|
| ACK | Acknowledgement, Bestätigung (TCP) |
| AES | Advanced Encryption Standard, symmetrisches Verfahren |
| BS | Betriebssystem |
| CA | Certification Authority, Zertifizierungsstelle |
| COW | Copy-on-Write, Kopieren erst beim Schreiben |
| CPU | Central Processing Unit, Prozessor |
| DNS | Domain Name System, Rechnername → IP-Adresse |
| E/A (I/O) | Ein-/Ausgabe (Input/Output) |
| E/V | Erzeuger/Verbraucher |
| Deadlock | Verklemmung (englischer Begriff) |
| FCFS | First Come First Served, wer zuerst kommt |
| FIFO | First In First Out, älteste zuerst |
| FTL | Flash Translation Layer (SSD-Controller) |
| HTML | Hypertext Markup Language |
| HTTP(S) | Hypertext Transfer Protocol (Secure, mit TLS) |
| IP | Internet Protocol |
| IRQ | Interrupt Request, Unterbrechungsanforderung |
| k.A. | kritischer Abschnitt |
| KiB | Kibibyte = 1024 Byte |
| LFU | Least Frequently Used, am seltensten benutzt |
| LRU | Least Recently Used, am längsten nicht benutzt |
| MMU | Memory Management Unit, rechnet virtuelle in physische Adressen um |
| Mutex | Mutual Exclusion, wechselseitiger Ausschluss |
| NRU | Not Recently Used, nicht kürzlich benutzt |
| OPT | optimaler Verdrängungsalgorithmus (nur theoretisch) |
| P() / V() | passeeren / vrijgeven (Semaphor-Operationen) |
| PID / PPID | Prozess-ID / Parent-PID (Vaterprozess) |
| PTE | Page Table Entry, Seitentabelleneintrag |
| R-Bit / M-Bit | Referenced-Bit / Modified-(Dirty-)Bit |
| RSA | Rivest–Shamir–Adleman, asymmetrisches Verfahren |
| SCAN | Fahrstuhlalgorithmus der Platte |
| SIGSEGV | Signal Segmentation Violation, unerlaubter Speicherzugriff |
| SIGCHLD | Signal „Kind beendet“ |
| SIDL, SRUN, SSLEEP, SSTOP, SZOMB | Unix-Prozesszustände: wird erzeugt, bereit/laufend, schläft, angehalten, Zombie |
| S/MIME | Secure/Multipurpose Internet Mail Extensions |
| SSD | Solid State Drive, Flash-Speicher |
| SSTF | Shortest Seek Time First, kürzeste Suchzeit zuerst |
| TCP | Transmission Control Protocol |
| TLB | Translation Lookaside Buffer, Cache für Adressübersetzungen |
| TLS | Transport Layer Security, Verschlüsselung für https |
| TTL | Time To Live, Lebensdauer eines IP-Pakets |
| UDP | User Datagram Protocol |
| URL / URI | Uniform Resource Locator / Identifier |
| WWW | World Wide Web |
