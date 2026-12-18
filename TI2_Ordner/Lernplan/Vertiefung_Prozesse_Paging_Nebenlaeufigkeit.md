# Vertiefung: Prozesse, Paging, Nebenläufigkeit
Skizzen zum Nachzeichnen, typische Nachfragen der Prüfer und kleine Übungen mit Lösung.
Vorgehen: Skizze aus dem Kopf auf Papier zeichnen, dabei laut erklären, dann mit diesem Zettel vergleichen.

---
## A. Prozesse
### Skizze 1: Zustandsdiagramm
```
            fork()                    Scheduler wählt aus
  [neu/SIDL] ──────► [bereit (SRUN)] ─────────────────► [laufend]
                          ▲   ▲      ◄─────────────────    │  │  │
                          │   │   Zeitscheibe abgelaufen /  │  │  │ exit()
                          │   │   höhere Prio wird bereit   │  │  ▼
                          │   │                             │  │ [Zombie (SZOMB)] ── wait() des Vaters ──► weg
                          │   └──── wakeup() ── [blockiert (SSLEEP)] ◄── wartet auf I/O, sleep()
                          │                                 │
                          └──── SIGCONT ── [gestoppt (SSTOP)] ◄── SIGSTOP / Strg-Z
```
Beim Erklären immer sagen, **wodurch** jeder Übergang ausgelöst wird.

### Typische Nachfragen
- *Kann ein Prozess direkt von blockiert nach laufend?* Nein, nach wakeup() wird er erst **bereit** und muss vom Scheduler ausgewählt werden.
- *Kann ein bereiter Prozess blockieren?* Nein. Blockieren kann nur, wer läuft, denn man blockiert durch einen eigenen Aufruf (read, sleep).
- *Wer führt die Übergänge aus?* Der Kern: Scheduler (bereit↔laufend), Interrupt-Handler bzw. wakeup() (blockiert→bereit), der Prozess selbst per Systemaufruf (laufend→blockiert, exit).
- *Was wird beim Prozesswechsel gesichert?* Register, Befehlszähler, Stackpointer, Statusregister → in die User-Struktur/den Kernel-Stack. Dann neue Seitentabelle laden (Adressraum wechseln), TLB wird ungültig.
- *Warum ist ein Prozesswechsel teuer?* Kontext sichern und laden, Adressraumwechsel, TLB und Caches sind danach „kalt“.
- *Was passiert bei fork() genau?* Neuer Proc-Eintrag, neue PID, Kopie von Adressraum (per Copy-on-Write: Seiten werden erst bei Schreibzugriff kopiert), Deskriptortabelle kopiert (Dateien teilen sich den Offset!), Kind kommt in die Run-Queue.
- *Warum trennt Unix fork() und exec()?* Dazwischen kann das Kind seine Umgebung einrichten (Umlenkung mit dup2, Pipes, Verzeichnis wechseln, Signale), bevor das neue Programm startet. Genau so funktioniert eure ti2sh.
- *Was bleibt bei exec() erhalten?* PID, Vater, offene Dateien (außer close-on-exec), aktuelles Verzeichnis, ignorierte Signale. Ersetzt werden Code, Daten, Heap, Stack. Eigene Signal-Handler werden auf Standard zurückgesetzt (der Code ist ja weg).
- *Was liefert exec() zurück?* Bei Erfolg **nie**, weil das alte Programm weg ist. Deshalb darf direkt danach ohne Prüfung eine Fehlermeldung stehen (das wollte euer Tutor in UEB04 begründet haben!).

### Übung A1
Shell (PID 100) führt `ls | wc -l` aus. Welche Prozesse, welche Systemaufrufe?
**Lösung:** Shell ruft pipe() auf (2 Deskriptoren), fork() zweimal. Kind 1: dup2(Schreibende → 1), Pipe-Enden schließen, exec("ls"). Kind 2: dup2(Leseende → 0), schließen, exec("wc"). Shell schließt beide Enden (wichtig, sonst bekommt wc nie EOF) und ruft wait() zweimal auf. Baum: bash → {ls, wc}.

---
## B. Paging
### Skizze 2: Adressumsetzung
```
 virtuelle Adresse
 ┌──────────────┬────────────┐
 │  Page-Nr. p  │ Offset d   │
 └──────┬───────┴─────┬──────┘
        │             │
        ▼             │       TLB-Treffer? ── ja ──► Frame f direkt
  ┌───────────┐       │
  │Seitentab. │ Zeile p: [Present | R | M | Schutz | Frame f]
  └─────┬─────┘       │
        │ Present=0 → PAGE FAULT (Trap)
        ▼             ▼
 ┌──────────────┬────────────┐
 │  Frame-Nr. f │ Offset d   │   physische Adresse
 └──────────────┴────────────┘
```
### Skizze 3: Clock-Hand mit zwei Zeigern
```
        Frame 0 [R=1]
   Frame 7         Frame 1 [R=0]  ◄── hinterer Zeiger: R noch 0 → Frame freigeben (Daten bleiben, Reclaim möglich)
   Frame 6         Frame 2
        Frame 4 [R=1] ◄── vorderer Zeiger: setzt R auf 0
```
### Typische Nachfragen
- *Wer setzt das R-Bit, wer das M-Bit?* Die **Hardware (MMU)** bei jedem Zugriff (R) bzw. Schreibzugriff (M). Gelöscht wird R vom BS (Clock-Zeiger).
- *Wozu das M-Bit (dirty)?* Nur modifizierte Seiten müssen vor dem Verdrängen auf die Platte zurückgeschrieben werden. Unveränderte (z. B. Code) kann man einfach verwerfen.
- *Wo liegt die Seitentabelle?* Im Hauptspeicher, pro Prozess. Ein Register der MMU zeigt auf die aktuelle Tabelle. Beim Prozesswechsel wird es umgeschaltet.
- *Warum ein TLB?* Ohne ihn bräuchte jeder Speicherzugriff einen zusätzlichen (bei mehrstufigen Tabellen mehrere) Speicherzugriff auf die Tabelle. Der TLB ist ein kleiner **Assoziativspeicher**, der alle Einträge gleichzeitig vergleicht.
- *Warum mehrstufige Seitentabellen?* Bei 32 Bit und 4 KiB Seiten hätte eine Tabelle 2^20 Einträge (4 MiB pro Prozess), die meist leer sind. Mehrstufig legt man nur Tabellen für tatsächlich benutzte Bereiche an.
- *Unterschied Page Fault vs. Segmentation Fault?* Page Fault: gültige Adresse, Seite nur gerade nicht im Speicher → BS lädt sie, Prozess merkt nichts. Segfault: Adresse ungültig oder Zugriff verboten → SIGSEGV.
- *Wie groß wählt man Seiten?* Große Seiten: kleinere Tabellen, weniger TLB-Misses, aber mehr interne Fragmentierung. Kleine Seiten: umgekehrt.
- *Was ist Thrashing, was tun?* Zu viele Prozesse für den Speicher, ständige Page Faults, CPU wartet nur noch auf die Platte. Abhilfe: Prozesse komplett auslagern (Swapping), damit der Rest sein Working Set im Speicher hat.
- *Was ist ein Reclaim?* Seite wurde vom Clock freigegeben, liegt aber noch unverändert im Frame. Greift der Prozess wieder zu, wird sie ohne Plattenzugriff wieder eingetragen.

### Übung B1: Adressumsetzung
Seitengröße 1 KiB (Offset = 10 Bit). Seitentabelle: Page 0 → Frame 5, Page 1 → nicht präsent, Page 2 → Frame 3.
a) virt. 2100 → ? b) virt. 1500 → ?
**Lösung:** a) 2100 / 1024 = Page 2, Offset 2100 − 2048 = 52 → Frame 3 → 3·1024 + 52 = **3124**. b) Page 1, Offset 476 → nicht präsent → **Page Fault**.
⚠ Euer Fehler in UEB06: dort habt ihr durch 16 geteilt. Geteilt wird immer durch die **Seitengröße**.

### Übung B2: Verdrängung
3 Frames, Zugriffsfolge 1 2 3 1 4 2. Wie viele Page Faults bei FIFO und LRU?
**FIFO:** 1F 2F 3F 1(Treffer) 4F (verdrängt 1) 2(Treffer) → **4**.
**LRU:** 1F 2F 3F 1 4F (verdrängt 2, am längsten unbenutzt) 2F (verdrängt 3) → **5**.
(Kurze Folgen können für FIFO günstiger ausfallen. Im Mittel ist LRU besser, weil es die Lokalität ausnutzt.)

---
## C. Nebenläufigkeit
### Skizze 4: Race Condition bei count++ (ein Kern)
```
 Thread A                  Thread B              count im Speicher
 LOAD  count → R (=5)                             5
   --- Timer-Interrupt, Umschaltung ---
                           LOAD count → R (=5)    5
                           ADD 1      (R=6)
                           STORE R → count        6
   --- Umschaltung zurück ---
 ADD 1 (R=6)
 STORE R → count                                  6   ← ein Inkrement verloren (richtig wäre 7)
```
Warum geht das auf einem Kern? Jeder Thread hat seine **eigenen Register**, die beim Umschalten gesichert werden. A rechnet mit dem veralteten Wert 5 weiter.

### Skizze 5: Petrinetz kritischer Abschnitt
```
   (P1 außen ●)                      (P2 außen ●)
        │                                 │
     [lock1] ◄──────── ( frei ● ) ───────► [lock2]
        │                ▲     ▲          │
   (P1 krit.)            │     │     (P2 krit.)
        │                │     │          │
    [unlock1] ───────────┘     └───── [unlock2]
        │                                 │
   zurück nach "P1 außen"            zurück nach "P2 außen"
```
Kreise = Stellen, eckige Klammern = Transitionen, ● = Marke. Nur **eine** Marke in „frei“ → nur eine lock-Transition kann schalten.

### Typische Nachfragen
- *Was ist ein kritischer Abschnitt, an Ihrem Code gezeigt?* Vom Lesen der gemeinsamen Variable bis zum letzten Schreiben bzw. zur letzten Verwendung des Werts. Prüfung (`if`) und Änderung gehören zusammen.
- *Warum nicht einfach den ganzen Thread in lock/unlock packen?* Dann läuft nichts mehr nebenläufig, die Threads sind sinnlos. Kritische Abschnitte so kurz wie möglich (z. B. Ausgabe außerhalb, mit lokaler Kopie).
- *Was passiert, wenn ein Thread unlock vergisst?* Alle anderen warten für immer. Deshalb in C++ `std::lock_guard`/`unique_lock`: unlock automatisch im Destruktor, auch bei Exceptions (RAII).
- *Warum reicht `volatile` bzw. ein bool-Flag nicht?* Prüfen und Setzen sind zwei Schritte, dazwischen kann umgeschaltet werden. Man braucht eine **unteilbare** Operation (test_and_set, exchange) oder Unterstützung des Kerns.
- *Spinlock auf Einprozessor sinnvoll?* Nein. Der Lock-Halter kann nicht weiterlaufen, solange der Wartende die CPU verbrennt. Erst nach Ablauf der Zeitscheibe geht es weiter.
- *Lock vs. Semaphor vs. Condition Variable?* Lock: gegenseitiger Ausschluss, nur der Besitzer gibt frei. Semaphor: Zähler, jeder darf V() aufrufen, V() wird gemerkt, auch für Reihenfolge nutzbar. Condition Variable: Warten auf eine Bedingung, signal() verpufft ohne Wartenden, immer mit Lock benutzt.
- *Warum `while` statt `if` vor wait()?* Nach dem Aufwachen kann die Bedingung schon wieder falsch sein (ein anderer war schneller, spurious wakeups). Also neu prüfen.
- *Vier Bedingungen für Deadlock (Coffman):* gegenseitiger Ausschluss, Halten und Warten, keine Verdrängung (kein Wegnehmen), zyklisches Warten. Eine brechen genügt, um Deadlocks zu verhindern. Bei den Philosophen: feste Reihenfolge der Stäbchen bricht das zyklische Warten, Stuhl-Semaphor(4) ebenfalls.
- *Verhungern vs. Verklemmung?* Verklemmung: keiner kommt mehr weiter. Verhungern: das System läuft, aber ein bestimmter Prozess kommt nie dran (z. B. Schreiber bei Leser-Bevorzugung).

### Übung C1
Zwei Threads führen je 1000-mal `count++` aus (Start 0, ungeschützt). Welche Endwerte sind möglich?
**Lösung:** Jeder Wert von **2** bis 2000. Normalfall knapp unter 2000. Der Extremfall 2 entsteht, wenn sich die Lese- und Schreibzugriffe besonders ungünstig verschränken. Wichtig für die Prüfung: Das Ergebnis ist **nichtdeterministisch**.

### Übung C2
Was ist falsch?
```
Sema mutex(1), voll(0), leer(N);
erzeuger:    mutex.P(); leer.P(); lege_ab(); voll.V(); mutex.V();
```
**Lösung:** Falsche Reihenfolge. Ist der Puffer voll, blockiert der Erzeuger in leer.P() **mit gehaltenem mutex**. Der Verbraucher kommt nicht an mutex vorbei, um Platz zu schaffen → **Verklemmung**. Erst leer.P(), dann mutex.P().
