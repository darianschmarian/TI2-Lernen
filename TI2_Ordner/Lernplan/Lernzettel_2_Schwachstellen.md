# Lernzettel 2: Prüfungsschwerpunkte und eure Schwachstellen
Paging/Verdrängung (Stapel 8–9, UEB06) · Platte vs. SSD (Stapel 12) · Locks (16–17, UEB08) · Semaphore (18, UEB09) · Petrinetze (20, UEB09)
Alles hier kam bei Kommilitonen dran oder war in eurem Tutor-Feedback schwach. **Priorität 1.**

---
## 1. Paging und Page Fault
**Begriffe exakt benutzen** (euer Tutor hat das in UEB06 bemängelt):
- **Page** = Seite: Block fester Größe im *virtuellen* Adressraum (z. B. 4 KiB).
- **Page Frame** = Seitenrahmen: gleich großer Block im *physischen* Hauptspeicher.
- **Page-Nummer** (virtuell) und **Page-Frame-Nummer** (physisch).
- **Page Table** (Seitentabelle, pro Prozess): Page-Nr. → Page-Frame-Nr. + Bits (Present/Valid, R = referenced, M = modified/dirty, Schutzbits).

**Paging vs. Segmentierung:** Paging teilt den Adressraum in gleich große, für den Programmierer unsichtbare Seiten → keine externe Fragmentierung, nur interne (in der letzten Seite). Segmentierung teilt in logische, unterschiedlich große Einheiten (Text, Daten, Stack), jeweils mit Basis + Länge → passt zur Programmstruktur, eigene Schutzrechte pro Segment, aber externe Fragmentierung. Kombination: segmentiertes Paging (jedes Segment wird gepaged).

**Adressumsetzung** (Antwort auf „Wie läuft die Adressverwaltung ab?“):
1. Virtuelle Adresse = (Page-Nummer | Offset). Bei 4 KiB Seiten sind die unteren 12 Bit der Offset.
2. MMU schaut zuerst im **TLB** (Assoziativspeicher, Cache für Seitentabelleneinträge) nach.
3. Sonst Eintrag in der Seitentabelle lesen. Present-Bit = 1 → Page-Frame-Nr.
4. Physische Adresse = (Page-Frame-Nr. | Offset). Der Offset bleibt unverändert.
5. Present-Bit = 0 → **Page Fault**.
Beispiel zum Üben: 4 KiB Seiten, virt. Adresse 0x3A7F → Page 3, Offset 0xA7F. Steht in der Tabelle Page 3 → Frame 7, ist die physische Adresse 0x7A7F.

**Page Fault, Ablauf:** Trap in den Kern → Kern prüft, ob Zugriff überhaupt gültig ist (sonst SIGSEGV) → freien Page Frame suchen, ggf. eine Seite **verdrängen** (wenn modifiziert: erst auf Platte zurückschreiben) → Seite von Platte (Swap/Datei) laden → Seitentabelle aktualisieren (Present = 1) → Prozess schläft während der I/O, danach wird der Befehl **wiederholt**.

**Warum nicht den Adressraum am Stück in den Speicher?** Externe Fragmentierung, Prozess muss komplett passen, große Teile des Adressraums werden gerade nicht gebraucht (Lokalität), Wachsen von Heap/Stack schwierig.

**Speicherhierarchie, Lokalitätsprinzip:** Programme greifen zeitlich (gleiche Adresse bald wieder) und räumlich (Nachbaradressen) lokal zu. Deshalb lohnt sich: Register → Cache → Hauptspeicher → SSD/Platte. Schnell und teuer und klein oben, langsam und billig und groß unten.

**Gemeinsame Nutzung (Shared Code):** Seitentabellen mehrerer Prozesse zeigen auf denselben Page Frame (z. B. Textsegment von libc, Shared Memory, Copy-on-Write nach fork).

**Swapping:** ganze Prozesse auf Platte auslagern. Auch Paging-Systeme tun das, wenn der Speicher so knapp ist, dass **Thrashing** droht (ständige Page Faults, weil die Working Sets aller Prozesse nicht in den Speicher passen).

## 2. Verdrängungsalgorithmen
**Warum kein perfekter Algorithmus?** Optimal wäre: die Seite verdrängen, die am längsten nicht mehr gebraucht wird (Belady/OPT). Dafür müsste man die Zukunft kennen. Dient nur als Vergleichsmaßstab.
- **FIFO:** älteste geladene Seite raus. Einfach, aber wirft auch oft gebrauchte Seiten raus (Belady-Anomalie).
- **LFU:** am seltensten benutzte Seite raus (Zähler). Problem: Seiten, die früher oft gebraucht wurden, bleiben ewig.
- **LRU:** am längsten nicht benutzte Seite raus. Gute Annäherung an OPT, aber exakt teuer (bei jedem Zugriff Zeitstempel/Liste aktualisieren).
- **NRU (Bergmann):** R-Bit bei Zugriff setzen, periodisch zurücksetzen, verdrängt wird eine Seite mit R = 0, **zufällig** ausgewählt (das ist der Unterschied zum Clock-Hand). Lehrbuchvariante zusätzlich mit Klassen nach R- und M-Bit. → Annäherung an **LRU**.
- **Clock-Hand (einhändig):** Page Frames im Kreis, Zeiger läuft herum. R = 1 → R auf 0 setzen, weiter (zweite Chance). R = 0 → Frame wird **freigegeben**.
  ⚠ Euer Fehler in UEB06: Die Seite wird nicht sofort überschrieben. Der Frame kommt in die Freiliste, die **Daten bleiben erhalten**. Greift der Prozess vorher wieder darauf zu, kann die Seite ohne Plattenzugriff zurückgeholt werden (**Reclaim**). Außerdem läuft der Zeiger auch dann, wenn gerade nicht verdrängt werden muss, um eine Freispeicherreserve vorzuhalten (Page Daemon).
- **Umlaufzeit:** zu groß → fast alle Seiten haben bis zum nächsten Besuch R = 1, keine Unterscheidung mehr (wird zu FIFO). Zu klein → Seiten verlieren R, bevor sie wieder benutzt werden konnten, zu viel wird verdrängt.
- **Zweiter Zeiger:** Vorderer Zeiger löscht R-Bits, hinterer Zeiger folgt im festen Abstand und gibt Frames frei, deren R noch 0 ist. Der Abstand bestimmt die Zeit, die eine Seite hat, um sich als benutzt zu „melden“, unabhängig von der Speichergröße.

## 3. Platte vs. SSD (kam dran)
**Platte (HDD):** rotierende Scheiben, Spuren, Sektoren, Zylinder. Zugriffszeit = **Positionierzeit (Arm bewegen)** + **Rotationsverzögerung** + Übertragung. Positionieren dominiert → sequentieller Zugriff viel schneller als wahlfreier.
- Fast File System: zusammengehörige Daten nah beieinander (Zylindergruppen: Inode, Daten und Verzeichnis in derselben Gruppe), größere Blöcke.
- **Fahrstuhlalgorithmus (SCAN):** Arm fährt in einer Richtung und bedient alle Anfragen auf dem Weg, dann Richtungswechsel. Vermeidet Verhungern, das bei SSTF (kürzeste Suchzeit zuerst) droht. (→ UEB06 Armbewegungen: FCFS, SSTF, Clock/Fahrstuhl)
**SSD:** Flash-Speicher ohne mechanische Teile → keine Positionier-/Rotationszeit, wahlfreier Zugriff fast so schnell wie sequentieller. Aber: Schreiben nur in leere Pages, Löschen nur blockweise (große Erase-Blocks), begrenzte Anzahl Schreib-/Löschzyklen → **Wear Leveling** und Flash Translation Layer im Controller, TRIM. Plattenoptimierungen (FFS, Fahrstuhl) sind hier überflüssig.

---
## 4. Nebenläufigkeit: Grundbegriffe
- **Nebenläufigkeit:** Aktivitäten sind voneinander unabhängig, keine feste Reihenfolge. Oberbegriff.
- **Quasi-Parallelität:** ein Prozessor, Aktivitäten wechseln sich ab (Zeitscheiben).
- **Parallelität:** wirklich gleichzeitig auf mehreren Prozessoren.
- **Nichtdeterminismus:** Gleiches Programm mit gleicher Eingabe kann unterschiedliche Abläufe/Ergebnisse haben, weil die Verschränkung nicht festgelegt ist.
- **Kritischer Abschnitt:** Codestück mit Zugriff auf gemeinsame Daten, in dem sich höchstens ein Prozess/Thread befinden darf.
- **Mehrseitige Synchronisation:** gegenseitiger Ausschluss, *entweder A oder B* (kritischer Abschnitt, Beispiel: Kontostand ändern).
- **Einseitige Synchronisation:** *erst A, dann B*, Reihenfolge (Erzeuger/Verbraucher: erst erzeugen, dann verbrauchen).
- **Klassische Probleme:** Kritischer Abschnitt; Leser/Schreiber (viele Leser gleichzeitig, Schreiber exklusiv); Erzeuger/Verbraucher (Puffer, nicht aus leerem Puffer lesen, nicht in vollen schreiben); Speisende Philosophen (Verklemmung beim Anfordern mehrerer Betriebsmittel).
- **Verklemmung (Deadlock) angehen:** ignorieren (Vogel-Strauß), erkennen und beheben (Prozess abbrechen), vermeiden zur Laufzeit (**Bankiersalgorithmus**: Betriebsmittel nur vergeben, wenn danach noch ein *sicherer Zustand* existiert, in dem alle Prozesse mit ihrem angekündigten Maximalbedarf nacheinander fertig werden können), verhindern durch Entwurf (eine der Bedingungen brechen: z. B. Betriebsmittel immer in fester Reihenfolge anfordern, oder alles auf einmal).

## 5. Locks (UEB08: genau hier lag euer Fehler)
**Was ist der kritische Abschnitt?** Alles vom **Lesen** einer gemeinsamen Variable bis zum letzten Schreiben bzw. bis zur letzten Nutzung des gelesenen Werts, *wenn* das Ergebnis davon abhängt. In zaehlen.cc war der Zähler eine **globale Variable, die alle Threads teilen** (auch das fehlte in eurer Doku).
Falsch (so in eurer Abgabe):
```
m.lock(); m.unlock();      // schützt nichts
if (zaehler < max) { zaehler++; print(zaehler); }
```
Richtig:
```
m.lock();
if (zaehler < max) { zaehler++; int lokal = zaehler; m.unlock(); print(lokal); }
else { m.unlock(); break; }
```
Prüfung und Änderung müssen zusammen geschützt sein, sonst prüfen beide `zaehler < max`, werden unterbrochen, und beide erhöhen (doppelte oder übersprungene Werte, Ausgabe über max). Der Wert wird lokal kopiert, damit die Ausgabe außerhalb des Locks den richtigen Wert hat (kritischer Abschnitt so kurz wie möglich). Genau das ist das Vorlesungsbeispiel mit `said` und `said_mutex` aus Stapel 16.

**Gegenseitigen Ausschluss gewährleisten:**
a) *Generell*: Interrupts ausschalten (bzw. auf Mehrprozessor andere CPUs stoppen). Nachteil: nur im Kernel-Mode erlaubt, wirkt nur auf einem Prozessor, Interrupts sind zeitkritisch, sperrt viel zu viel.
b) *Selektiv*: pro kritischem Abschnitt eine Schlossvariable, lock()/unlock().

**Kriterien für Locking-Algorithmen:** (1) gegenseitiger Ausschluss, (2) keine Verklemmung, (3) kein „After-you-after-you“ (beide lassen sich gegenseitig den Vortritt, keiner kommt rein, Livelock), (4) kein Verhungern / Fairness, (5) wer nicht in den kritischen Abschnitt will, darf andere nicht blockieren.
**Warum mit unteilbaren Operationen bewerten?** Eine Hochsprachenzeile wie `while(key); key = true;` besteht aus mehreren Maschinenbefehlen (LOAD, IF, STORE). Umgeschaltet werden kann zwischen jedem davon. Nur wenn man alle Verschränkungen auf dieser Ebene durchspielt, sieht man die Fehler.

**Die Versuche aus der Vorlesung (Stapel 16):**
1. Eine Variable `key`: `while(key); key=true;` → kein Ausschluss, weil Prüfen und Setzen getrennt sind (der Zugriff auf key ist selbst kritisch).
2. Eigene Absicht anmelden (`key1=true; while(key2);`) → Ausschluss ja, aber **Verklemmung**, wenn beide gleichzeitig Absicht erklären.
3. Absicht kurz zurücknehmen → **After-you-after-you**.
4. Mit fester Priorität → Prozess 1 bevorzugt, Prozess 2 kann **verhungern**.
5. Kombination aus Absichtserklärung und Favoritenregel (wer gerade Vortritt hat) → funktioniert.
**Einfacher Algorithmus mit Hardware:** `while (test_and_set(key)); … key = false;` bzw. `while (key.exchange(true));`. Lesen und Setzen passieren in **einem** unteilbaren Schritt. Das ist ein Spinlock (aktives Warten).

**Aktives vs. blockierendes Warten:** Aktiv (busy waiting, Spinlock): Schleife fragt ständig ab, verschwendet CPU, auf Einprozessor sinnlos (der andere kann gar nicht weiterkommen), sinnvoll nur bei sehr kurzen Abschnitten auf Mehrprozessoren. Blockierend: Prozess legt sich schlafen (sleep), wird bei unlock geweckt (wakeup) → kein CPU-Verbrauch, aber teurer Kontextwechsel.

**Leser/Schreiber mit einem Lock?** Geht nicht gut: Ein Lock lässt immer nur einen hinein, aber Leser sollen gleichzeitig lesen dürfen. Lösung: Lock `rw` für Schreiber gegen Leser, Zähler `count` der aktiven Leser. Der erste Leser holt `rw`, der letzte gibt es frei. `count` braucht ein **eigenes** Lock `s`. Nachteil: Leser werden bevorzugt, Schreiber können verhungern.

**Ereignisvariablen (Condition Variables) für einseitige Sync.:** `c.wait()` blockiert, bis ein anderer `c.signal()` aufruft. `signal()` ist **verpuffend** (Bergmann): Signal ohne Wartenden geht verloren → braucht Zustandsvariable + Lock (`while(!bedingung) c.wait(lock);`). Abbildung auf Locks: Lock initial belegt, wait() = lock(), signal() = unlock() (→ Lernzettel 5).
**sleep()/wakeup() auf Mehrprozessor:** Prüfen der Bedingung und Einschlafen müssen unteilbar sein, sonst kommt das wakeup zwischen Prüfung und sleep → **Lost Wakeup**, Prozess schläft für immer. Einfach einen Spinlock darum zu legen geht nicht, weil der Prozess mit gehaltenem Spinlock einschlafen würde und niemand mehr wakeup aufrufen kann (Verklemmung). Stattdessen: `sleepl(chan, lock)` gibt den Lock **atomar beim Einschlafen** frei und holt ihn beim Aufwachen wieder.

### Erzeuger/Verbraucher auf Papier mit Locks (kam so dran!)
Der Prüfer schreibt „Prozess 1: erzeuger()“ und „Prozess 2: verbraucher()“ hin. So aufbauen:
```
Puffer buf[N]; int count = 0; Mutex m; Condition nichtLeer, nichtVoll;

erzeuger() {                         verbraucher() {
  while (true) {                       while (true) {
    x = produziere();                    m.lock();
    m.lock();                            while (count == 0) nichtLeer.wait(m);
    while (count == N) nichtVoll.wait(m);  x = entnehme(); count--;
    lege_ab(x); count++;                 nichtVoll.signal();
    nichtLeer.signal();                  m.unlock();
    m.unlock();                          verbrauche(x);
  }                                    }
}                                    }
```
Erklären: `count++`/`count--` und der Pufferzugriff sind der **kritische Abschnitt** (mehrseitig, Lock m). „Nicht aus leerem Puffer lesen“ ist die **einseitige** Synchronisation (warten). Ohne Lock: count++ = LOAD/ADD/STORE, Umschaltung dazwischen → falscher Zählerstand. Ohne Warten: Verbraucher liest Müll bzw. Erzeuger überschreibt.

### Was macht ein Mutex/Lock eigentlich? (daran ist ein Kommilitone gescheitert!)
- Ein Mutex ist eine Sperrvariable mit zwei Operationen. `lock()`: Ist der Mutex frei, wird er **in einem unteilbaren Schritt** als belegt markiert und der Thread läuft weiter. Ist er belegt, **wartet** der Thread (blockierend: er schläft in einer Warteschlange; oder aktiv: Spinlock). `unlock()`: Mutex wird wieder frei, ein wartender Thread wird geweckt und darf ihn nehmen.
- **Warum funktioniert das?** Weil Prüfen und Belegen atomar sind. Dafür sorgt die Hardware (test_and_set/exchange, auf x86 `xchg`) bzw. der Kern. Eine normale bool-Variable würde nicht reichen, da zwischen Prüfen und Setzen umgeschaltet werden kann.
- **Was schützt er?** Nichts automatisch! Er schützt nur, weil sich **alle** Threads daran halten, vor dem Zugriff auf die gemeinsamen Daten lock() aufzurufen. Der Mutex weiß nicht, welche Variable er schützt.
- **Folge:** Höchstens ein Thread befindet sich zwischen lock() und unlock(), also im kritischen Abschnitt. Die anderen warten, bis er fertig ist. count++ läuft dadurch effektiv unteilbar.
- **Mutex vs. Semaphor:** Mutex = Besitzer gibt frei, nur 0/1. Semaphor = Zähler, jeder darf V() aufrufen.

## 6. Semaphore (UEB09: 0,5/3 → gründlich!)
**Semaphor (Dijkstra):** Zähler ≥ 0 + Warteschlange.
- `P()` (down/acquire): Zähler erniedrigen; wenn er 0 ist, blockieren.
- `V()` (up/release): Zähler erhöhen und ggf. einen Wartenden wecken.
**Mehr als blockierende Locks:** (1) *Zähler*, also n Prozesse gleichzeitig möglich, und V() wird **gemerkt** (verpufft nicht wie signal()); (2) klassisch *fair*: FIFO-Warteschlange.
**Initialwert entscheidet:** n = 1 → kritischer Abschnitt (mehrseitig). n = 0 → einseitige Synchronisation (B macht P(), A macht V() nach dem Erzeugen). n > 1 → n gleichartige Betriebsmittel.

**Erzeuger/Verbraucher mit Semaphoren (Standardlösung, auswendig):**
```
Sema voll(0);  Sema leer(N);  Sema mutex(1);
erzeuger:  leer.P(); mutex.P(); lege_ab(); mutex.V(); voll.V();
verbraucher: voll.P(); mutex.P(); entnehme(); mutex.V(); leer.V();
```
`voll` zählt gefüllte Plätze, `leer` freie Plätze, ein Semaphor allein hat keine Obergrenze. **Reihenfolge wichtig:** erst `leer.P()`, dann `mutex.P()`. Umgekehrt kann der Erzeuger mit gehaltenem mutex auf einen freien Platz warten → Verklemmung.

**Philosophen mit Semaphoren:** `Sema stick[5]` (je 1). Jeder nimmt `stick[i].P(); stick[(i+1)%5].P();`. Verklemmung, wenn alle gleichzeitig das linke nehmen. Lösung: `Sema chair(4)`, höchstens 4 dürfen gleichzeitig zugreifen (oder einer nimmt in umgekehrter Reihenfolge).

**Kleine Aufgabe** (A: s1.P() … s2.V(); B: s2.P() … s1.V(); s1=1, s2=0): Ja, der Ausschluss ist gewährleistet, aber A und B müssen sich **streng abwechseln**, und A muss anfangen. Will einer zweimal hintereinander, blockiert er, obwohl der Abschnitt frei ist. Unbefriedigend.

**Probleme:**
- Zu einfache Implementierung: Zählerprüfung und Einschlafen nicht unteilbar → **Lost Wakeup** bzw. inkonsistenter Zähler. Muss selbst durch Spinlock + sleepl bzw. Interruptsperre geschützt sein.
- Keine Bindung an Blockstruktur: P()/V() vergessen oder vertauscht, keine Prüfung durch den Compiler.
- **Konvois:** Wegen strenger FIFO-Fairness bekommt ein geweckter Prozess das Semaphor zugeteilt, muss aber erst noch laufen. Ein Prozess, der es gerade freigegeben hat und sofort wieder will, muss sich hinten anstellen → alle laufen im Gänsemarsch hintereinander her, ständige Kontextwechsel, schlechter Durchsatz.
- **Donnernde Herde (Thundering Herd):** Bei Freigabe werden *alle* Wartenden geweckt, nur einer bekommt das Betriebsmittel, die anderen legen sich gleich wieder schlafen → verschwendete Kontextwechsel.

### UEB09 nachbereiten (Superfood-Stand = Variante des Raucherproblems)
Euer Feedback: Programm endete zu früh, dokumentierte Semaphore existierten im Code nicht, Hilfsfunktionen undokumentiert. Im Gespräch erwartbar: „Wie hätten Sie es richtig gemacht?“ Saubere Idee in Worten:
- `Sema lager_mutex(1)` schützt den Lagerbestand (Prüfen *und* Entnehmen in einem kritischen Abschnitt).
- `Sema neue_kiste(0)`: Raj macht nach jedem Abstellen V(), die drei Köche warten mit P(), prüfen dann einzeln die Kisten im Lager. Passt nichts, wieder freigeben.
- `Sema fertig(0)` zählt fertige Gerichte, Raj macht `P()` nur, wenn er eins mitnehmen will (oder prüft geschützt einen Zähler).
- `Sema kasse(1)` schützt das Kapital.
- Schwäche benennen können: Wenn Köche nach erfolgloser Prüfung sofort wieder schauen, ist das **aktives Warten**.

## 7. Petrinetze (kam dran, plus UEB09 A2)
**Komponenten:** **Stellen** (Kreise, Bedingungen/Zustände/Puffer), **Transitionen** (Rechtecke/Balken, Ereignisse/Aktionen), **gerichtete Kanten** (nur Stelle→Transition oder Transition→Stelle), **Marken/Tokens** (Punkte in Stellen, aktueller Zustand bzw. Anzahl der Betriebsmittel). Beschreibt nebenläufige Systeme und ihre Synchronisation.
**Schaltregel:** Eine Transition ist *aktiviert*, wenn jede Eingangsstelle mindestens eine Marke hat. Beim Schalten nimmt sie je eine Marke aus jeder Eingangsstelle und legt je eine in jede Ausgangsstelle. Welche aktivierte Transition schaltet, ist **nichtdeterministisch**.
**Lebendig (Bergmanns Folie):** Es gibt immer eine Transition, die schalten kann. **Todesgefährdet:** Es ist eine Markierung erreichbar, in der keine Transition mehr schalten kann → Verklemmung möglich. (Kapazitäten, Kantengewichte, Leser/Schreiber mit N Marken → Lernzettel 5.)
**Muster:**
- *Sequenz:* t1 → Stelle → t2 (t2 erst nach t1).
- *Nebenläufigkeit / Unabhängigkeit:* eine Transition mit zwei Ausgangsstellen startet zwei unabhängige Zweige, eine Transition mit zwei Eingangsstellen führt sie wieder zusammen (Synchronisation).
- *Beschränkte Nebenläufigkeit:* gemeinsame Stelle mit n Marken, die jeder Zweig zum Starten braucht und am Ende zurücklegt (höchstens n gleichzeitig).
- *Alternative:* eine Stelle mit einer Marke und zwei Ausgangstransitionen, nur eine von beiden kann schalten (Konflikt).
**Kritischer Abschnitt im Petrinetz (so erklären!):** Zwei Prozesszyklen (Prozess 1 links, Prozess 2 rechts) mit Stellen „unkritisch“ → Transition *lock* → Stelle „im kritischen Abschnitt“ → Transition *unlock* → zurück. In der Mitte eine gemeinsame Stelle **„frei/Mutex“ mit genau einer Marke**. Beide *lock*-Transitionen brauchen diese Marke als Eingang, beide *unlock*-Transitionen legen sie zurück. Warum nur einer drin: Es gibt nur eine Marke. Schaltet lock1, ist die Stelle leer, lock2 ist nicht mehr aktiviert, bis unlock1 die Marke zurücklegt. Invariante: Marken in „krit1“ + „krit2“ + „frei“ = 1.
**Erzeuger/Verbraucher im Petrinetz:** Stelle „Puffer belegt“ (Startmarken 0) zwischen *erzeugen* und *verbrauchen*; für beschränkten Puffer zusätzlich Stelle „Puffer frei“ mit N Marken, die *erzeugen* verbraucht und *verbrauchen* zurücklegt. Entspricht genau den Semaphoren voll(0)/leer(N): Ein Semaphor ist eine Stelle, P() ist eine Eingangskante, V() eine Ausgangskante.
