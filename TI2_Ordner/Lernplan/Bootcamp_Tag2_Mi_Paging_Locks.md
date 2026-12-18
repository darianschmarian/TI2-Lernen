# Bootcamp Tag 2 (Mi 16.12.): Paging, Page Fault, Clock, Locks, Erzeuger/Verbraucher
Der lange Tag. Vormittags Speicher (Teil A), nachmittags Nebenläufigkeit (Teil B). Bei jedem Abschnitt: lesen, Skizze abzeichnen, **F:**-Fragen abdecken und laut antworten. Deine Schwachstellen (Page vs. Page Frame, Clock, Locks) sind markiert mit ⚠.

## A1. Paging: Page, Page Frame, Seitentabelle ⚠
**Die vier Begriffe** (dein Tutor hat in UEB06 Punkte abgezogen, weil sie fehlten):
| Begriff | Bedeutung |
|---|---|
| **Page** (Seite) | Block fester Größe im **virtuellen** Adressraum des Prozesses, z. B. 4 KiB |
| **Page Frame** (Seitenrahmen) | gleich großer Block im **physischen** Hauptspeicher |
| **Page-Nummer** | Nummer der Seite = oberer Teil der virtuellen Adresse |
| **Page-Frame-Nummer** | Nummer des Rahmens = oberer Teil der physischen Adresse |

Merksatz: **Pages liegen im virtuellen Adressraum, Page Frames im echten Speicher. Die Seitentabelle sagt, welche Page gerade in welchem Page Frame liegt.**

**Seitentabelle (Page Table), eine pro Prozess:** Index ist die Page-Nummer. Eintrag (PTE): Page-Frame-Nummer + **Present/Valid-Bit** (liegt die Seite im Speicher?) + **R-Bit** (referenziert) + **M-/Dirty-Bit** (verändert) + Schutzbits (lesen/schreiben/ausführen).

{{FIG:PAGING}}

**Adressumsetzung Schritt für Schritt** (macht die **MMU** in Hardware bei jedem Speicherzugriff):
1. Virtuelle Adresse aufteilen in **Page-Nummer | Offset**. Der Offset hat so viele Bits, wie die Seitengröße verlangt (4 KiB = 2¹² → 12 Bit Offset).
2. Erst im **TLB** nachsehen (kleiner, schneller Assoziativspeicher, Cache für die letzten Seitentabelleneinträge).
3. Sonst Eintrag `PageTable[Page-Nummer]` lesen.
4. Present = 1 → **physische Adresse = Page-Frame-Nummer | Offset**. Der **Offset bleibt unverändert**, weil Page und Page Frame gleich groß sind.
5. Present = 0 → **Page Fault** (Abschnitt A2).

**Rechenbeispiel 1 (hex, 4 KiB Seiten):** virtuelle Adresse `0x3A7F`. 12 Bit Offset = die letzten 3 Hex-Ziffern → Page-Nummer **3**, Offset **0xA7F**. Seitentabelle: Page 3 → Page Frame 7. Physische Adresse = **0x7A7F**.

**Rechenbeispiel 2 (dezimal, Seitengröße 1024 Byte):** virtuelle Adresse 5000. Page-Nummer = 5000 div 1024 = **4**, Offset = 5000 mod 1024 = **904**. Page 4 liegt in Page Frame 2 → physisch = 2 · 1024 + 904 = **2952**.

**Warum überhaupt Paging?** Alternative wäre, den ganzen Adressraum am Stück in den Speicher zu legen. Das führt zu **externer Fragmentierung** (Lücken zwischen Prozessen), der Prozess muss komplett passen, und Heap/Stack können schlecht wachsen. Mit Paging kann jede Page in jedem beliebigen freien Page Frame liegen, nur die gerade benutzten Seiten müssen im Speicher sein (Lokalität), es gibt keine externe Fragmentierung, nur etwas **interne** (letzte Seite halb leer).

**Paging vs. Segmentierung:** Segmente sind logische Einheiten unterschiedlicher Größe (Text, Daten, Stack), jeweils mit Basis + Länge und eigenen Rechten. Passt zur Programmstruktur, aber externe Fragmentierung. Kombination: jedes Segment wird gepaged.

**F: Was ist Paging, und warum macht man das?**
Der virtuelle Adressraum wird in gleich große Pages geteilt, der Hauptspeicher in gleich große Page Frames. Eine Seitentabelle pro Prozess bildet Pages auf Page Frames ab, die MMU rechnet bei jedem Zugriff um. Vorteile: keine externe Fragmentierung, Prozesse müssen nicht komplett im Speicher liegen, und jeder Prozess hat seinen eigenen geschützten Adressraum.

**F: Was ist der Unterschied zwischen Page und Page Frame?**
Die Page ist ein Block im virtuellen Adressraum des Prozesses, der Page Frame ein gleich großer Block im physischen Speicher. Eine Page kann in irgendeinem Page Frame liegen oder gerade gar nicht im Speicher sein.

**F: Aus welchen Teilen besteht eine virtuelle Adresse, und wie wird die physische berechnet?**
Aus Page-Nummer und Offset. Mit der Page-Nummer schaut man in der Seitentabelle die Page-Frame-Nummer nach und hängt den unveränderten Offset an.

**F: Wozu dient der TLB?**
Ohne TLB bräuchte jeder Speicherzugriff einen zusätzlichen Zugriff auf die Seitentabelle, also doppelt so lang. Der TLB speichert die zuletzt benutzten Übersetzungen. Wegen der Lokalität trifft man fast immer.

**F: Wie können mehrere Prozesse denselben Code nutzen?**
Ihre Seitentabellen zeigen auf denselben Page Frame, z. B. für den Programmcode der libc oder bei Copy-on-Write nach fork. Der Code liegt nur einmal im Speicher.

## A2. Page Fault
{{FIG:PFFLOW}}

**Ablauf in Worten:** Der Prozess greift auf eine Adresse zu, deren Page nicht im Speicher ist (Present = 0). Die MMU löst einen **Trap** aus, der Kern übernimmt:
1. Ist der Zugriff überhaupt gültig (Adresse im Adressraum, Rechte ok)? Nein → Signal **SIGSEGV**, Prozess wird abgebrochen.
2. Freien Page Frame suchen. Keiner frei → eine Seite **verdrängen** (Verdrängungsalgorithmus). Ist sie **dirty** (M = 1), muss sie erst auf die Platte zurückgeschrieben werden.
3. Die gesuchte Seite von der Platte (Swap-Bereich oder Programmdatei) laden. Währenddessen **schläft** der Prozess (blockiert), ein anderer darf rechnen.
4. Seitentabelle aktualisieren: Page-Frame-Nummer eintragen, Present = 1.
5. Prozess wird bereit, und der unterbrochene Befehl wird **wiederholt**, diesmal klappt der Zugriff.

**Page Fault ist kein Fehler**, sondern normaler Betrieb beim **Paging on Demand**: Seiten werden erst geladen, wenn sie gebraucht werden.

**F: Was ist ein Page Fault?**
Ein Trap, den die MMU auslöst, wenn ein Prozess auf eine Page zugreift, die gerade in keinem Page Frame liegt. Der Kern lädt die Seite von der Platte nach, verdrängt dafür eventuell eine andere, trägt sie in die Seitentabelle ein, und dann wird der Befehl wiederholt.

**F: Was passiert mit dem Prozess während des Page Faults?**
Er ist blockiert, weil der Plattenzugriff lange dauert. Der Scheduler lässt einen anderen Prozess laufen. Wenn die Seite da ist, weckt der Interrupt-Handler der Platte ihn, er wird bereit.

**F: Warum muss eine verdrängte Seite manchmal zurückgeschrieben werden?**
Wenn ihr Dirty-Bit gesetzt ist, wurde sie im Speicher verändert, und die Kopie auf der Platte ist veraltet. Unveränderte Seiten kann man einfach verwerfen.

**F: Was ist Thrashing, und was hilft?**
Wenn die gerade benötigten Seiten (Working Sets) aller Prozesse nicht in den Speicher passen, verdrängt jeder dem anderen ständig Seiten, das System macht fast nur noch Page Faults. Abhilfe: **Swapping**, also ganze Prozesse auslagern, bis wieder genug Platz ist.

## A3. Verdrängung und Clock-Hand ⚠
**Optimal** wäre: die Seite verdrängen, die am längsten **nicht mehr gebraucht wird**. Dafür müsste man die Zukunft kennen, also nur Vergleichsmaßstab.
- **FIFO:** älteste geladene Seite raus. Einfach, wirft aber auch dauernd benutzte Seiten raus.
- **LFU:** am seltensten benutzte raus (Zähler). Früher oft benutzte Seiten bleiben ewig.
- **LRU:** am längsten nicht benutzte raus. Gute Näherung ans Optimum, aber exakt zu teuer (bei jedem Zugriff Zeitstempel).
- **NRU (Bergmann):** R-Bit bei Zugriff setzen, periodisch zurücksetzen, eine Seite mit R = 0 **zufällig** wählen. Annäherung an **LRU**.
- **Clock-Hand:** wie NRU, aber nicht zufällig, sondern der Reihe nach mit einem umlaufenden Zeiger.

{{FIG:CLOCK}}

**Clock-Hand genau (so wie Unix):**
- Page Frames wie ein Ziffernblatt im Kreis, ein Zeiger läuft herum.
- **R = 1:** R auf 0 setzen, weitergehen. Die Seite bekommt eine **zweite Chance**: Wird sie bis zur nächsten Runde benutzt, ist R wieder 1.
- **R = 0:** Der Page Frame wird **als frei vermerkt** (kommt in die Freispeicherliste). **Der Inhalt bleibt erhalten!** Greift der Prozess wieder darauf zu, bevor der Frame neu vergeben wurde, wird die Seite ohne Plattenzugriff zurückgeholt: **Reclaim**.
- Die Uhr läuft **unabhängig vom Page Fault** (Page-Dämon) und hält eine **Freispeicherreserve** vor. Dann muss beim Page Fault nicht erst gesucht werden.
- Viele Rechner haben kein R-Bit in Hardware. Unix **simuliert es über das Valid-Bit**: Der Dämon setzt valid = 0, ein Zugriff löst einen Page Fault aus, der Handler sieht, dass der Inhalt noch im Frame liegt → Reclaim, valid = 1.

**Zeigergeschwindigkeit:**
- **zu langsam** (Umlauf dauert zu lange): Die Reserve läuft leer, und bis der Zeiger wiederkommt, sind alle Seiten wieder referenziert → keine Auswahl möglich.
- **zu schnell:** Viele Seiten gelten als unbenutzt, werden unnötig verdrängt. Reclaim mildert das.
- Unix passt die Geschwindigkeit an die Zahl freier Frames an (slowscan bis fastscan, über lotsfree stoppt der Zeiger, unter minfree wird geswappt).
- **Two-Handed-Clock:** Bei großem Speicher dauert ein Umlauf zu lange. Zweiter Zeiger in festem Abstand: vorderer löscht R-Bits, hinterer gibt frei, wenn R noch 0 ist. Der Abstand bestimmt, wie lange eine Seite Zeit hat, sich als benutzt zu melden.

**Übung (auf Papier):** 4 Frames, Zeiger auf Frame 0, Inhalte A(R1) B(R0) C(R1) D(R1). Neue Seite E wird gebraucht, keine Reserve. → Frame 0: A hat R1 → R0, weiter. Frame 1: B hat R0 → frei, **E kommt in Frame 1**, Zeiger auf Frame 2. Wird kurz danach B gebraucht, ist der Frame schon neu vergeben, also kein Reclaim, B muss von der Platte.

**F: Wie arbeitet der Clock-Hand-Algorithmus?**
Die Page Frames sind im Kreis angeordnet, ein Zeiger läuft herum. Hat die Seite R = 1, wird R auf 0 gesetzt und der Zeiger geht weiter, sie bekommt eine zweite Chance. Hat sie R = 0, wird der Frame als frei vermerkt. Die Daten bleiben aber drin, sodass die Seite per Reclaim zurückgeholt werden kann, solange der Frame nicht neu vergeben ist. Der Zeiger läuft auch ohne Page Fault, damit immer eine Freispeicherreserve da ist.

**F: An welchen Algorithmus ist NRU angelehnt?**
An LRU. Statt exakter Zeitstempel merkt man sich nur mit dem R-Bit, ob die Seite kürzlich benutzt wurde.

**F: Was passiert, wenn die Umlaufzeit zu groß oder zu klein ist? Wie hilft ein zweiter Zeiger?**
Zu groß: bis der Zeiger wiederkommt, sind alle Seiten wieder benutzt, man kann nicht unterscheiden. Zu klein: Seiten verlieren ihr R-Bit, bevor sie wieder benutzt werden konnten, es wird unnötig verdrängt. Der zweite Zeiger folgt dem ersten im festen Abstand, damit ist die Bewährungszeit unabhängig von der Speichergröße einstellbar.

**F: Warum gibt es keinen perfekten Verdrängungsalgorithmus?**
Optimal wäre, die Seite zu verdrängen, die am längsten nicht mehr gebraucht wird. Das setzt voraus, die zukünftigen Zugriffe zu kennen.

**F: Was ist ein Reclaim?**
Eine Seite, deren Frame schon als frei vermerkt war, wird wieder benutzt, bevor der Frame neu vergeben wurde. Dann wird sie einfach aus der Freiliste zurückgeholt, ohne Plattenzugriff.

## B1. Nebenläufigkeit, Race Condition, kritischer Abschnitt
**Begriffe:**
- **Nebenläufig:** Aktivitäten sind voneinander unabhängig, ihre Reihenfolge ist nicht festgelegt (Oberbegriff). **Quasi-parallel:** eine CPU, abwechselnd. **Parallel:** wirklich gleichzeitig auf mehreren CPUs.
- **Race Condition (Wettlaufsituation):** Das Ergebnis hängt davon ab, in welcher Reihenfolge die Befehle zweier Threads verschränkt werden.
- **Kritischer Abschnitt:** Codestück, das auf gemeinsame Daten zugreift und in dem sich **höchstens einer** gleichzeitig befinden darf.
- **Mehrseitige Synchronisation:** „entweder A oder B“, gegenseitiger Ausschluss (kritischer Abschnitt).
- **Einseitige Synchronisation:** „erst A, dann B“, Reihenfolge (erst erzeugen, dann verbrauchen).

{{FIG:RACE}}

**Warum geht count++ schief?** In C ist es eine Zeile, auf Maschinenebene sind es drei Befehle: **LOAD** (Wert ins Register), **ADD** (Register + 1), **STORE** (zurückschreiben). Der Timer-Interrupt kann zwischen jedem davon kommen. Dann arbeiten beide mit demselben alten Wert, und ein Inkrement geht verloren.

**Wie groß ist der kritische Abschnitt?** Vom **Lesen** der gemeinsamen Variable bis zum letzten Schreiben, und auch die **Prüfung**, die von ihr abhängt (z. B. `if (zaehler < max) zaehler++;`). Das war dein UEB08-Fehler: Lock geöffnet und sofort wieder geschlossen, die Prüfung und das Erhöhen standen ungeschützt dahinter.

**F: Was ist ein kritischer Abschnitt?**
Ein Codeabschnitt, in dem auf gemeinsame Daten zugegriffen wird und in dem sich höchstens ein Prozess oder Thread gleichzeitig aufhalten darf, weil sonst eine Race Condition entsteht.

**F: Warum ist count++ ein Problem?**
Weil es aus LOAD, ADD und STORE besteht. Wird nach dem LOAD umgeschaltet und der andere Thread erhöht ebenfalls, schreiben beide den gleichen Wert zurück, ein Inkrement geht verloren.

**F: Was ist der Unterschied zwischen ein- und mehrseitiger Synchronisation?**
Mehrseitig heißt gegenseitiger Ausschluss: entweder A oder B im kritischen Abschnitt, die Reihenfolge ist egal. Einseitig heißt Reihenfolge: B darf erst, wenn A etwas getan hat, z. B. erst erzeugen, dann verbrauchen.

## B2. Was ein Mutex/Lock wirklich tut ⚠
{{FIG:MUTEX}}

**Das musst du in eigenen Worten sagen können** (daran ist ein Kommilitone gescheitert):
1. Ein Mutex ist eine **Sperrvariable** mit zwei Operationen, `lock()` und `unlock()`.
2. `lock()`: Ist der Mutex frei, wird er **in einem unteilbaren Schritt** als belegt markiert, und der Thread läuft in den kritischen Abschnitt. Ist er belegt, **wartet** der Thread: blockierend (schläft in einer Warteschlange) oder aktiv (Spinlock).
3. `unlock()`: Der Mutex wird wieder frei, ein wartender Thread wird geweckt und bekommt ihn.
4. **Warum klappt das?** Weil Prüfen und Belegen **atomar** sind. Das liefert die Hardware mit einem Befehl wie test-and-set bzw. `exchange` (x86: xchg). Mit einer normalen bool-Variable ginge es nicht: Zwischen „ist frei?“ und „jetzt belegt“ könnte umgeschaltet werden, und beide kämen rein.
5. **Er schützt nichts automatisch.** Der Mutex weiß nicht, welche Daten er schützt. Es funktioniert nur, weil **alle** Threads sich daran halten, vor dem Zugriff lock() aufzurufen.
6. Ergebnis: Höchstens ein Thread ist zwischen lock() und unlock(). count++ läuft dadurch effektiv unteilbar.

**Kriterien für Locking-Verfahren (Stapel 16):** (1) gegenseitiger Ausschluss, (2) keine Verklemmung, (3) kein „After-you-after-you“ (beide lassen sich ewig den Vortritt), (4) kein Verhungern, (5) wer nicht in den kritischen Abschnitt will, darf andere nicht aufhalten.

**Die Versuche ohne Hardwarehilfe (warum es so schwer ist):** Eine Variable `while(key); key=true;` → kein Ausschluss, weil Prüfen und Setzen getrennt sind. Absicht anmelden → Verklemmung, wenn beide gleichzeitig. Absicht kurz zurücknehmen → After-you-after-you. Feste Priorität → einer verhungert. Erst Absicht plus Vortrittsregel funktioniert. Mit Hardware ist es einfach: `while (key.exchange(true));`.

**Aktives vs. blockierendes Warten:**
| | aktiv (Spinlock) | blockierend |
|---|---|---|
| Wie | Schleife fragt ständig ab | Thread legt sich schlafen, wird bei unlock geweckt |
| Kosten | verbrennt CPU-Zeit | Kontextwechsel (teuer) |
| Sinnvoll | sehr kurze Abschnitte auf **Mehrprozessor** | sonst, und immer auf Einprozessor (dort kann der andere gar nicht weitermachen, solange ich spinne) |

**Bergmanns Implementierungen:**
```
spin_lock()    { while (key.exchange(true)); }          // aktiv
spin_unlock()  { key = false; }
block_lock()   { while (key.exchange(true)) sleep(&key); }   // blockierend
block_unlock() { key = false; wakeup(&key); }
```
**Lost Wakeup:** block_lock ist selbst ein kritischer Abschnitt. A sieht „belegt“ und wird **vor** dem sleep() unterbrochen. B gibt frei und ruft wakeup(), aber es schläft noch niemand, das wakeup **verpufft**. Dann schläft A ein und wird nie geweckt.
**Lösung je nach Umgebung:** Einprozessor-Kern: **Nicht-Präemption** reicht (im Kernel-Mode wird nicht auf einen anderen Prozess umgeschaltet), mit Interrupt-Handlern zusätzlich **Unterbrechungsausschluss**. Mehrprozessor: **Spinlock + sleepl()**. sleepl() legt den Prozess schlafen und gibt **im selben Schritt** den Spinlock frei. Mit gehaltenem Spinlock schlafen ginge nicht, dann käme niemand mehr an ihn heran, um zu wecken.

**F: Was macht ein Mutex eigentlich?**
Er ist eine Sperrvariable. lock() prüft, ob sie frei ist, und belegt sie im selben unteilbaren Schritt. Ist sie belegt, wartet der Thread, bis sie frei wird. unlock() gibt sie frei und weckt einen Wartenden. Dadurch ist immer höchstens ein Thread im kritischen Abschnitt. Das funktioniert nur, weil alle Threads vor dem Zugriff lock() aufrufen und weil die Hardware das Prüfen und Setzen atomar macht.

**F: Warum reicht keine einfache bool-Variable als Lock?**
Weil `while(key); key = true;` aus mehreren Maschinenbefehlen besteht. Wird nach dem Prüfen und vor dem Setzen umgeschaltet, sehen beide Threads „frei“ und gehen beide hinein.

**F: Grenze aktives und blockierendes Warten ab.**
Beim aktiven Warten prüft der Thread in einer Schleife, verbraucht also CPU-Zeit. Das lohnt sich nur bei sehr kurzen kritischen Abschnitten auf Mehrprozessoren. Beim blockierenden Warten legt er sich schlafen und wird bei unlock geweckt. Das spart CPU, kostet aber einen Kontextwechsel.

**F: Warum kann man sleep()/wakeup() auf dem Mehrprozessor nicht einfach mit einem Spinlock umgeben?**
Weil der Prozess sonst mit gehaltenem Spinlock einschlafen würde. Niemand könnte dann den Spinlock bekommen, um wakeup() aufzurufen. Deshalb nimmt man sleepl(), das den Spinlock beim Einschlafen atomar freigibt.

**F: Warum kann man Leser/Schreiber nicht mit einem einzigen Lock lösen?**
Ein Lock lässt immer nur einen hinein, Leser sollen aber gleichzeitig lesen dürfen. Lösung: ein Lock rw für Schreiber gegen Leser und ein Zähler der aktiven Lesenden, geschützt durch ein zweites Lock. Der erste Leser holt rw, der letzte gibt es frei.

## B3. Erzeuger/Verbraucher mit Locks (kam so dran) ✏️
{{FIG:EV}}

**Prüfer-Situation:** Auf dem Zettel steht „Prozess 1: erzeuger()“ und „Prozess 2: verbraucher()“. Du sollst das Problem lösen und erklären.
```
Puffer buf[N]; int count = 0;
Mutex m; Condition nichtLeer, nichtVoll;

erzeuger() {                           verbraucher() {
  while (true) {                         while (true) {
    x = produziere();                      m.lock();
    m.lock();                              while (count == 0)
    while (count == N)                         nichtLeer.wait(m);
        nichtVoll.wait(m);                 x = entnehme(); count--;
    lege_ab(x); count++;                   nichtVoll.signal();
    nichtLeer.signal();                    m.unlock();
    m.unlock();                            verbrauche(x);
  }                                      }
}                                      }
```
**Zeile für Zeile erklären:**
- `m.lock()/m.unlock()`: **mehrseitige** Synchronisation. count++, count-- und der Pufferzugriff sind der kritische Abschnitt. Ohne Lock: count++ = LOAD/ADD/STORE → falscher Zählerstand.
- `while (count == 0) nichtLeer.wait(m)`: **einseitige** Synchronisation. Der Verbraucher darf nicht aus dem leeren Puffer lesen. `wait(m)` gibt den Mutex beim Warten frei (sonst könnte der Erzeuger nie etwas ablegen) und holt ihn beim Aufwachen zurück.
- **while statt if:** Nach dem Aufwachen wird die Bedingung neu geprüft, weil inzwischen ein anderer schneller gewesen sein kann.
- `signal()`: **verpuffend**. Wartet niemand, geht es verloren. Das ist ok, weil die Zustandsvariable count den Zustand festhält.
- `produziere()` und `verbrauche()` stehen **außerhalb** des Locks: kritischer Abschnitt so kurz wie möglich.

**Variante nur mit einem Lock (wenn er „nur mit Locks“ will):** count++/count-- jeweils zwischen m.lock() und m.unlock(). Bei leerem bzw. vollem Puffer Lock wieder freigeben und erneut versuchen. Dann sagen, dass das **aktives Warten** ist und man es mit Ereignisvariablen oder Semaphoren besser macht.

**F: Lösen Sie Erzeuger/Verbraucher.**
Den Puffer und den Zähler schütze ich mit einem Mutex, weil beide Prozesse darauf zugreifen, das ist die mehrseitige Synchronisation. Zusätzlich braucht es eine einseitige Synchronisation: Der Verbraucher muss warten, wenn der Puffer leer ist, der Erzeuger, wenn er voll ist. Dafür nehme ich Ereignisvariablen: Der Verbraucher wartet in einer while-Schleife auf nichtLeer und gibt dabei den Mutex frei, der Erzeuger signalisiert nach dem Ablegen. *[dabei den Code von oben aufschreiben]*

**F: Warum while und nicht if vor dem wait()?**
Weil zwischen dem signal() und dem Moment, in dem der Geweckte wirklich läuft, ein anderer Thread das Element schon genommen haben kann. Also muss die Bedingung nach dem Aufwachen neu geprüft werden.

**F: Was passiert, wenn man das Lock weglässt?**
Beide könnten gleichzeitig count verändern, mit LOAD/ADD/STORE geht ein Update verloren. Der Zähler stimmt dann nicht mehr mit dem Puffer überein: Der Verbraucher liest einen leeren Platz oder der Erzeuger überschreibt ein Element.

**F: Wie bildet man wait()/signal() auf lock()/unlock() ab?**
Mit einem Lock, das am Anfang **belegt** ist. wait() ist dann lock(): der Wartende blockiert. signal() ist unlock(): der Erzeuger gibt frei, der Wartende kommt durch.

**F: Was heißt verpuffend?**
Ein signal() oder wakeup(), bei dem gerade niemand wartet, hat keine Wirkung und wird nicht gespeichert. Deshalb braucht man eine Zustandsvariable (count) und prüft sie vor dem Warten.

## Selbsttest (abdecken, laut antworten, Skizze dazu)
1. Page, Page Frame, Page-Nummer, Page-Frame-Nummer: erkläre jeden Begriff.
2. Rechne: Seitengröße 4 KiB, virtuelle Adresse 0x5123, Page 5 liegt in Frame 2. Physische Adresse? *(0x2123)*
3. Rechne: Seitengröße 1000, Adresse 3456, Page 3 in Frame 9. *(9456)*
4. Was ist ein TLB?
5. Erzähle den Ablauf eines Page Faults in 6 Schritten.
6. Wie arbeitet Clock-Hand? Was passiert bei R = 0 genau? Was ist ein Reclaim?
7. Umlaufzeit zu groß / zu klein? Wozu der zweite Zeiger?
8. Zeichne die count++-Race-Condition.
9. Was macht ein Mutex eigentlich? (60 Sekunden, frei gesprochen)
10. Aktives vs. blockierendes Warten. Was ist Lost Wakeup, und wie verhindert Unix es?
11. Erzeuger/Verbraucher auf leeres Papier, dann jede Zeile begründen.
12. Warum while statt if? Was heißt verpuffend?
