# Lernzettel 1: Betriebssystem, Prozesse, Kernel, Signale
Folienstapel 1, 3, 5, 6, 7 · eure Übungen: UEB02 (Signale, Umlenkung), UEB03 (Linker, Unterbrechungen), UEB04 (Scheduling, eigene Shell)
Tipp: Jede Antwort in 3–5 Sätzen laut sagen können. Zuerst Definition, dann Beispiel, dann „warum“.

## Stapel 1: Grundlagen
**Zwei Hauptaufgaben eines BS?**
1. *Abstraktion / erweiterte Maschine*: Hardware hinter einfachen Schnittstellen verbergen (Dateien statt Plattenblöcke, Prozesse statt CPU-Register).
2. *Betriebsmittelverwaltung*: CPU, Speicher, Geräte fair und geschützt auf mehrere Prozesse/Nutzer aufteilen.

**Was ist ein Prozess?** Ein Programm in Ausführung: Programmcode + eigener (virtueller) Adressraum (Text, Daten, Heap, Stack) + Zustandsinformationen (Register, Befehlszähler, PID, offene Dateien, Rechte). Programm = passiv (Datei), Prozess = aktiv.

**Aufgabe der Shell?** Kommando-Interpreter: liest Kommandos, zerlegt sie, startet Programme als Kindprozesse (fork + exec), richtet Umlenkung/Pipes ein, wartet (wait) oder lässt sie im Hintergrund laufen (`&`). Ist selbst nur ein normaler Nutzerprozess. (→ eure ti2sh aus UEB04!)

## Stapel 3: Shell und Prozesse
**`bla` vs. `bla &`?** Ohne `&`: Shell wartet mit wait() bis bla fertig ist (Vordergrund), bla hat das Terminal. Mit `&`: Shell wartet nicht, gibt sofort neuen Prompt (Hintergrund). Liest bla von stdin, konkurriert es mit der Shell ums Terminal (wird i. d. R. gestoppt, SIGTTIN). Ausgabe auf stdout landet trotzdem im Terminal, vermischt mit anderer Ausgabe.

**Welche Prozesse existieren?** `ps` (z. B. `ps aux`), `pstree`, `top`.

**Pipe?** Unidirektionaler, gepufferter Kanal im Kern zwischen zwei Prozessen: stdout von A wird stdin von B (`a | b`). Erzeuger/Verbraucher-Prinzip: Leser blockiert bei leerer Pipe, Schreiber bei voller.

**`a<b|c|d>e`**: 3 Prozesse a, c, d. a liest aus Datei b, a→c→d über Pipes, d schreibt in Datei e.

**Prozessbaum-Aufgabe** (`sleep 1000 &`, `emacs &`, `bash`, `date`): init→bash→{sleep, emacs, bash→date}. Die neue bash ist Kind der alten, date (Vordergrund) Kind der neuen bash und verschwindet nach Ende wieder.

## Stapel 5: Kernel, Traps, Interrupts, Signale
**Kernel-Mode vs. User-Mode, warum?** Im Kernel-Mode sind alle Befehle erlaubt (privilegierte Befehle, I/O, Speicherverwaltung, Interrupts ausschalten). Im User-Mode nicht; Zugriff nur auf eigenen Adressraum. Grund: **Schutz**. Ein fehlerhafter oder bösartiger Prozess darf weder andere Prozesse noch das BS beschädigen. Wechsel nur kontrolliert über Traps/Interrupts.

**Ablauf Systemaufruf** (Reihenfolge!):
1. Prozess ruft Bibliotheksfunktion auf (z. B. `read()` in libc).
2. Parameter in Register/Stack, Systemaufrufnummer in Register.
3. Trap-Befehl (z. B. `syscall`/`int`) → CPU wechselt in Kernel-Mode, springt an festen Einsprungpunkt.
4. Kern sichert Register, prüft Nummer und Parameter, ruft passende Kernfunktion über Tabelle auf.
5. Ergebnis/Fehlercode (errno) zurück in Register, Register wiederherstellen.
6. Rücksprung in User-Mode, Bibliotheksfunktion gibt Ergebnis zurück.

**Trap?** Synchrone Unterbrechung, ausgelöst durch den laufenden Prozess selbst. Beispiele: Systemaufruf (gewollt), Division durch 0, Page Fault, ungültiger Speicherzugriff, unerlaubter Befehl.

**Interrupt?** Asynchrones Signal von der Hardware an die CPU, unabhängig vom laufenden Prozess. Quellen: Timer/Uhr, Platte fertig, Netzwerkkarte, Tastatur, Maus. **Priorisierung**, weil manche Ereignisse zeitkritisch sind (Uhr, Netz: Daten gehen sonst verloren) und andere warten können (Tastatur). Höher priorisierte Interrupts dürfen niedrigere unterbrechen. **Behandlung**: aktuellen Befehl beenden → Kontext sichern → Kernel-Mode → Interrupt-Vektor → Handler (Interrupt Service Routine) → Kontext wiederherstellen → weiter (evtl. anderer Prozess, falls Scheduling nötig).

**Trap vs. Interrupt:** Trap synchron, vom Prozess verursacht, läuft im Kontext dieses Prozesses. Interrupt asynchron, von Hardware, hat i. d. R. nichts mit dem laufenden Prozess zu tun (Systemkontext).

**Kontexte der BS-Aktivitäten:** *Prozesskontext* (Systemaufruf/Trap für einen bestimmten Prozess, darf blockieren/schlafen) und *Systemkontext/Interruptkontext* (Interruptbehandlung, gehört keinem Prozess, darf nicht schlafen).

**Komponenten eines BS:** Prozessverwaltung (inkl. Scheduler), Speicherverwaltung, Dateisystem, Gerätetreiber/I/O, Interprozesskommunikation/Netzwerk, Systemaufrufschnittstelle.

**Signal?** Software-„Interrupt“ für einen Prozess, asynchrone Benachrichtigung über ein Ereignis. Quellen: Kern (SIGSEGV bei Speicherfehler, SIGFPE, SIGCHLD wenn Kind endet, SIGPIPE), Terminal (Strg-C = SIGINT, Strg-Z = SIGTSTP), andere Prozesse (`kill`, z. B. SIGTERM, SIGKILL). Reaktion: (1) Standardaktion (meist terminieren, evtl. Core Dump), (2) ignorieren, (3) eigenen Handler ausführen (`signal()`/`sigaction()`). SIGKILL und SIGSTOP kann man weder abfangen noch ignorieren. (→ euer sigserver in UEB02!)

## Stapel 6: Prozessumschaltung, Scheduling, Zustände
**Gründe für Prozessumschaltung:** Zeitscheibe abgelaufen (Timer-Interrupt), Prozess blockiert (wartet auf I/O, sleep), Prozess terminiert, ein höher priorisierter Prozess wird bereit (z. B. nach Interrupt), freiwillige Abgabe.

**Randbedingungen beim Scheduler-Entwurf:** Fairness, hohe CPU-Auslastung, kurze Antwortzeiten für interaktive Prozesse, hoher Durchsatz, kein Verhungern, geringer Verwaltungsaufwand. *I/O-intensive* Prozesse bevorzugen (rechnen kurz, blockieren dann schnell wieder → gute Antwortzeit, Geräte bleiben ausgelastet). *Rechenintensive* Prozesse bekommen niedrigere Priorität, aber längere Zeitscheiben.

**Prioritäten mit Round Robin simulieren:** Mehrere RR-Warteschlangen pro Prioritätsstufe, oder wichtige Prozesse mehrfach in die Warteschlange eintragen bzw. ihnen längere Zeitscheiben geben.

**Unix-Scheduling (Kleine Aufgabe):** Priorität = Basispriorität (nice) + CPU-Konto. CPU-Verbrauch erhöht das Konto, periodisch wird es halbiert (Decay). Niedriger Wert = höhere Priorität. Wer viel gerechnet hat, verliert Priorität; so kommt auch der „schlechtere“ nice-Prozess regelmäßig dran.

**Warum mehrere Run-/Sleep-Queues?** Eine einzige Liste müsste bei jedem Scheduling bzw. wakeup() komplett durchsucht werden. Deshalb: Run-Queue = mehrere Listen, je eine pro Prioritätsbereich (höchste nichtleere nehmen). Sleep-Queue = Hashtabelle über die Wartebedingung (Kanal/Adresse), wakeup(chan) durchsucht nur einen Bucket.

**Prozesszustände (Unix):** SIDL (wird gerade erzeugt), SRUN (lauffähig bzw. laufend, in Run-Queue), SSLEEP (blockiert, wartet auf Ereignis), SSTOP (angehalten, z. B. durch SIGSTOP/Strg-Z), SZOMB (terminiert, Exit-Status noch nicht abgeholt).
Allgemeines Modell: *bereit ↔ laufend → blockiert → bereit*, plus neu und beendet. Unterschied **bereit vs. blockiert**: bereit wartet nur auf die CPU, blockiert wartet auf ein Ereignis und würde mit CPU nichts tun.
→ **Kam in einer Prüfung dran: Diagramm mit Übergängen aus dem Kopf zeichnen können!**

**Proc- vs. User-Struktur:** Die *Proc-Struktur* liegt immer im Hauptspeicher, weil der Kern sie auch braucht, wenn der Prozess nicht läuft oder ausgelagert ist: PID, Zustand, Priorität/Scheduling-Infos, Wartekanal, Signalmasken/anstehende Signale, Verweis auf User-Struktur. Die *User-Struktur* wird nur gebraucht, wenn der Prozess läuft, und kann mit ausgelagert werden: Deskriptor-Tabelle (offene Dateien), aktuelles Verzeichnis, gesicherte Register, Signal-Handler, Kernel-Stack, Rechenzeitstatistik.

## Stapel 7: Erzeugung, Termination
**fork/exec:** `fork()` erzeugt eine fast identische Kopie des aufrufenden Prozesses (Adressraum, offene Dateien). Rückgabe: 0 im Kind, PID des Kindes im Vater, -1 bei Fehler. `exec()` ersetzt das Programm im aktuellen Prozess durch ein neues (PID bleibt, offene Dateien bleiben). Shell: fork → im Kind evtl. Umlenkung → exec → Vater wait(). Kopieren ist billig durch Copy-on-Write.

**Wie erfährt der Vater vom Ende des Kindes?** Über `wait()`/`waitpid()`: blockiert bis ein Kind terminiert und liefert dessen Exit-Status. Zusätzlich sendet der Kern **SIGCHLD** an den Vater.

**Kind läuft weiter, wenn Vater tot?** Ja. Es wird zum Waisen und von init (PID 1) adoptiert, das später seinen Exit-Status abholt.

**Wozu SZOMB?** Nach exit() werden Speicher und Ressourcen freigegeben, aber der Proc-Eintrag mit Exit-Status bleibt, bis der Vater wait() aufruft. Sonst ginge der Status verloren. Zombies, die nie abgeholt werden, belegen Proc-Tabellen-Einträge.

**Typisches Nebenläufigkeitsproblem:** Zwei Prozesse erhöhen dieselbe Variable: `count++` ist eigentlich LOAD, ADD, STORE. Wird dazwischen umgeschaltet, geht ein Inkrement verloren (Race Condition / Wettlaufbedingung). (→ euer zaehlen.cc in UEB08)

**Nicht-Präemption im Einprozessor-Unix:** Ein Prozess im Kernel-Mode wird nicht zugunsten eines anderen Prozesses verdrängt. Er gibt die CPU erst ab, wenn er freiwillig schläft oder in den User-Mode zurückkehrt. Folge: Kern-Datenstrukturen sind gegen andere Prozesse automatisch geschützt. Problematisch bleiben nur (1) Interrupts (→ kurz mit spl() ausschalten) und (2) Stellen, an denen der Prozess selbst schläft (Zustand danach neu prüfen). Auf Mehrprozessoren gilt der Schutz nicht mehr → Locks nötig.
