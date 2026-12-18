# Antwort-Skript TI2: Lernen, Merken, Sagen

Prüfung 18.12.2026, 14:00 · Fachgespräch 15–20 Min · Reihenfolge = so, wie es bei Kommilitonen ablief

**So ist jede Frage aufgebaut**

- 🎤 **Sagen:** die Kernantwort in 1–2 Sätzen. Diese Sätze wörtlich auswendig lernen. Das ist dein Einstieg, danach redest du frei weiter.
- ➕ **Vertiefen:** 3–4 Punkte, die du anhängst, wenn der Prüfer nickt oder "Genauer?" sagt.
- 💡 **Verstehen:** warum es so ist. Nicht zum Aufsagen, sondern damit du jede Nachfrage selbst herleiten kannst.
- 🧠 **Merkhilfe:** Bild oder Eselsbrücke.
- ❓ **Nachfragen:** was der Prüfer typischerweise nachschiebt, mit kurzer Antwort.

**Lernmethode:** Sprechantwort laut sagen → Blatt umdrehen → nochmal sagen → Nachfragen abdecken und beantworten. Bei Skizzen-Fragen (E/V, Petrinetz, Zustände) einmal aus dem Kopf auf Papier zeichnen, denn im Gespräch wirst du zum Skizzieren aufgefordert.

---

## 0. Rettungssätze und Gesprächstaktik

- **Struktur ankündigen:** "Da gibt es zwei Seiten: erstens …, zweitens …" Wirkt souverän und gibt dir Zeit.
- **Zeit gewinnen:** "Darf ich das kurz skizzieren?" Dann zeichnen und dabei erklären. Prüfer mögen das.
- **Nicht wissen:** "Das weiß ich nicht genau, aber ich würde es so herleiten: …" Herleiten zählt mehr als Raten.
- **Brücke schlagen:** Am Ende einer Antwort ein Stichwort fallen lassen, das du gut kannst ("… und genau da braucht man dann einen Mutex"). Oft greift der Prüfer es auf.
- **Fachbegriffe exakt:** Page ≠ Page Frame, Mutex ≠ Semaphor, Trap ≠ Interrupt. Genau hier wurden Punkte abgezogen.

---

## 1. Was ist ein Prozess?

🎤 **Sagen:** "Ein Prozess ist ein Programm in Ausführung. Dazu gehört ein eigener virtueller Adressraum mit Code, Daten, Heap und Stack, und der Ausführungszustand, also Register und Befehlszähler, PID und die offenen Dateien."

➕ **Vertiefen:**
- Programm = passive Datei auf der Platte. Prozess = aktive Instanz davon. Ein Programm kann mehrfach als Prozess laufen (zwei Shells).
- Prozesse sind voneinander **isoliert**: Jeder hat seinen eigenen Adressraum, einer kann den Speicher des anderen nicht kaputtmachen.
- Der Kern verwaltet pro Prozess Zustandsinfos: **Proc-Struktur** (immer im RAM: PID, Zustand, Priorität, Wartekanal) und **User-Struktur** (auslagerbar: Deskriptortabelle, gesicherte Register, Signal-Handler).
- Ein BS hat zwei Hauptaufgaben: Betriebsmittel verwalten und eine abstrakte Maschine bereitstellen. Der Prozess ist genau diese Abstraktion: Jeder glaubt, er hätte die CPU und den Speicher für sich allein.

💡 **Verstehen:** Warum teilt man in Proc und User? Die Proc-Infos braucht der Kern auch, wenn der Prozess gar nicht läuft (z. B. zum Wecken oder Signal zustellen). Deshalb müssen sie immer im Speicher sein. Die User-Infos braucht man nur, wenn der Prozess selbst läuft, die können also mit ausgelagert werden.

🧠 **Merkhilfe:** Programm = **Kochrezept**, Prozess = **das Kochen** (mit Küche = Adressraum, und "wo bin ich gerade im Rezept" = Befehlszähler).

❓ **Nachfragen:**
- *Unterschied zum Thread?* Threads sind Ausführungsstränge **innerhalb** eines Prozesses. Sie teilen Adressraum und offene Dateien, haben aber jeder eigenen Stack, Register und Befehlszähler. Thread-Wechsel ist billiger, aber gemeinsame Daten brauchen Synchronisation.
- *Wie entsteht ein Prozess?* Siehe Frage 3 (fork/exec).

---

## 2. Welche Zustände kann ein Prozess haben?

🎤 **Sagen:** "Ein Prozess ist im Wesentlichen entweder **laufend**, **bereit** oder **blockiert**. Bereit heißt, er könnte rechnen, wartet aber auf die CPU. Blockiert heißt, er wartet auf ein Ereignis, z. B. auf Ein-/Ausgabe."

**Skizze (zeichnen können!):**

```
                 Scheduler wählt aus
   ┌────────┐  ─────────────────────►  ┌─────────┐
   │ bereit │                          │ laufend │ ──► beendet (Zombie)
   └────────┘  ◄─────────────────────  └─────────┘
       ▲         Zeitscheibe abgelaufen      │
       │                                     │ wartet auf E/A (sleep)
       │        Ereignis tritt ein (wakeup)  ▼
       └──────────────────────────────  ┌───────────┐
                                        │ blockiert │
                                        └───────────┘
```

➕ **Vertiefen:**
- **Unix-Namen:** SIDL (wird gerade erzeugt), SRUN (bereit oder laufend, steht in der Run-Queue), SSLEEP (schläft auf ein Ereignis), SSTOP (angehalten, z. B. Strg+Z oder Debugger), SZOMB (beendet, Exit-Status noch nicht abgeholt).
- **Blockiert → bereit, niemals direkt → laufend.** Wenn das Ereignis eintritt, wird der Prozess nur wieder in die Run-Queue gestellt. Wer läuft, entscheidet weiterhin der Scheduler.
- **Wer entscheidet bereit → laufend? Der Scheduler**, nach Priorität. Laufend → bereit passiert durch den **Timer-Interrupt**, wenn die Zeitscheibe abgelaufen ist (oder ein höher priorisierter Prozess bereit wird).
- Run-Queue und Sleep-Queue sind keine einzelne Liste: Run-Queue nach **Priorität** aufgeteilt (schnell den besten finden), Sleep-Queue als **Hashtabelle über den Wartekanal** (beim wakeup schnell alle finden, die auf genau dieses Ereignis warten).

💡 **Verstehen:** Warum gibt es "blockiert" überhaupt? Damit ein Prozess, der auf die Platte wartet (Millisekunden = Millionen Befehle), die CPU nicht verschwendet. Er legt sich schlafen, ein anderer darf rechnen. Das ist der Grund, warum Mehrprogrammbetrieb sich lohnt.

🧠 **Merkhilfe:** **Arztpraxis.** Wartezimmer = bereit. Im Behandlungszimmer = laufend. Zum Röntgen geschickt und warten auf das Ergebnis = blockiert. Wenn das Röntgenbild da ist, geht man **zurück ins Wartezimmer**, nicht direkt zum Arzt. Die Sprechstundenhilfe (Scheduler) ruft auf.

❓ **Nachfragen:**
- *Wann wird umgeschaltet?* Zeitscheibe abgelaufen, Prozess blockiert (E/A, sleep), Prozess endet, höher priorisierter Prozess wird bereit, Systemaufruf wie yield.
- *Wie behandelt der Scheduler rechen- vs. E/A-intensive Prozesse?* E/A-intensive bekommen höhere Priorität: Sie rechnen nur kurz und blockieren dann wieder, so bleiben Geräte ausgelastet und interaktive Programme reagieren schnell. Rechenintensive verlieren mit verbrauchter CPU-Zeit Priorität.
- *Prioritäten mit Round Robin simulieren?* Wichtige Prozesse öfter in die Warteschlange stellen oder ihnen längere Zeitscheiben geben.

---

## 3. Wie entsteht ein Prozess in Unix? (fork/exec/wait)

🎤 **Sagen:** "Mit `fork()` kopiert sich der Prozess selbst, danach gibt es Vater und Kind. Das Kind ruft dann `exec()` auf und ersetzt sein Programm durch ein neues. Der Vater wartet mit `wait()` auf das Ende des Kindes."

➕ **Vertiefen:**
- `fork()` gibt **im Kind 0** und **im Vater die PID des Kindes** zurück, so wissen beide, wer sie sind. Kopiert wird per **Copy-on-Write**: Seiten werden erst bei einem Schreibzugriff wirklich kopiert.
- `exec()` kehrt **bei Erfolg nie zurück**, denn der aufrufende Code existiert danach nicht mehr. Kommt es zurück, ist ein Fehler passiert. (Das war dein Punkt in UEB04.)
- **Warum zwei Aufrufe statt einem?** Zwischen fork und exec kann das Kind seine Umgebung einrichten, z. B. Dateideskriptoren umbiegen. So funktionieren `ls > datei` und Pipes in der Shell.
- **Zombie (SZOMB):** Das Kind ist beendet, aber sein Exit-Status liegt noch in der Proc-Struktur, bis der Vater `wait()` aufruft. Stirbt der Vater vorher, wird das Kind zur **Waise** und von **init** adoptiert, das wait() aufruft. Der Vater erfährt vom Ende über das Signal **SIGCHLD**.

🧠 **Merkhilfe:** fork = **Klonen**, exec = **Gehirn austauschen**, wait = **auf das Kind warten**, Zombie = **Totenschein, der noch nicht abgeholt wurde**.

❓ **Nachfragen:**
- *Kann das Kind weiterlaufen, wenn der Vater stirbt?* Ja, init wird neuer Vater.
- *Warum ist pthread_create anders als fork?* Ein Thread bekommt keinen neuen Adressraum, sondern startet eine Funktion im selben Adressraum. Nichts wird kopiert.

---

## 4. Was ist Paging? (Page vs. Page Frame)

🎤 **Sagen:** "Beim Paging wird der virtuelle Adressraum in gleich große **Pages** geteilt und der physische Hauptspeicher in gleich große **Page Frames**. Die Seitentabelle bildet jede Page auf einen Page Frame ab, und so kann ein Prozess verstreut im Speicher liegen und nur teilweise geladen sein."

➕ **Vertiefen:**
- **Page** = virtuell (Sicht des Prozesses). **Page Frame** = physisch (echter RAM). Begriffe nie vertauschen! (UEB06-Abzug.)
- **Adressumsetzung:** Virtuelle Adresse = Page-Nummer | Offset. Die MMU schaut zuerst im **TLB** (Assoziativspeicher, Cache für Tabelleneinträge), sonst in der Seitentabelle. Physische Adresse = Frame-Nummer | **derselbe Offset**.
- Bei 4 KiB Seiten sind die unteren 12 Bit der Offset. Page-Nummer = Adresse **geteilt durch die Seitengröße** (nicht durch irgendwas anderes, das war dein UEB06-Fehler).
- **Vorteile:** keine externe Fragmentierung (jeder freie Frame passt), Prozess muss nicht komplett im RAM sein, Schutz pro Seite, gemeinsame Seiten möglich (libc-Code, Copy-on-Write).

💡 **Verstehen:** Warum nicht einfach den ganzen Adressraum am Stück in den RAM? Dann müsste man ein zusammenhängendes freies Stück finden (externe Fragmentierung), der Prozess müsste ganz reinpassen, und Heap/Stack könnten schlecht wachsen. Außerdem wird wegen der **Lokalität** sowieso nur ein kleiner Teil gleichzeitig gebraucht.

**Rechenbeispiel (einmal selbst durchrechnen):** 4 KiB Seiten, virtuelle Adresse 0x3A7F. 4 KiB = 0x1000, also Page 3, Offset 0xA7F. Seitentabelle: Page 3 → Frame 7. Physisch: 0x7A7F.

🧠 **Merkhilfe:** **Buch und Regal.** Pages = Kapitel im Buch (logische Reihenfolge). Page Frames = Regalfächer (physischer Ort). Das Inhaltsverzeichnis (Seitentabelle) sagt, welches Kapitel in welchem Fach liegt. Die Seitenzahl im Kapitel (Offset) bleibt gleich.

❓ **Nachfragen:**
- *Paging vs. Segmentierung?* Segmentierung teilt in logische, unterschiedlich große Teile (Text, Daten, Stack) mit Basis+Länge: passt zur Programmstruktur, aber externe Fragmentierung. Kombination: jedes Segment wird gepaged.
- *Wofür Assoziativspeicher?* TLB: Er durchsucht alle Einträge gleichzeitig, so ist die Umsetzung ohne zusätzlichen Speicherzugriff möglich.
- *Wie teilen sich Prozesse Code?* Ihre Seitentabellen zeigen auf denselben Page Frame.

---

## 5. Was passiert bei einem Page Fault?

🎤 **Sagen:** "Ein Page Fault entsteht, wenn ein Prozess auf eine Page zugreift, die gerade nicht im Hauptspeicher liegt, also das Present-Bit 0 ist. Die MMU löst einen Trap aus, der Kern lädt die Seite von der Platte in einen freien Page Frame, trägt sie in die Seitentabelle ein und der Befehl wird wiederholt."

➕ **Vertiefen (Ablauf in 6 Schritten):**
1. MMU findet Present = 0 → **Trap** in den Kern (synchron, vom Befehl selbst ausgelöst).
2. Kern prüft: Ist der Zugriff überhaupt erlaubt? Nein → **SIGSEGV** (Segmentation Fault).
3. Freien Page Frame suchen. Keiner frei → eine Seite **verdrängen** (Verdrängungsalgorithmus, z. B. Clock). Ist ihr **M-Bit** (modified/dirty) gesetzt, wird sie erst auf die Platte zurückgeschrieben.
4. Seite von der Platte laden. Währenddessen **schläft** der Prozess (blockiert), ein anderer darf rechnen.
5. Seitentabelle aktualisieren: Frame-Nummer eintragen, Present = 1.
6. Prozess wird wieder bereit, der unterbrochene Befehl wird **wiederholt** und klappt jetzt.

💡 **Verstehen:** Der Page Fault ist kein Fehler im Sinne von "Programm kaputt", sondern ein ganz normaler Mechanismus. Er macht **Demand Paging** möglich: Seiten werden erst geladen, wenn sie gebraucht werden. Das ist auch die Brücke zu den Prozesszuständen: Während des Ladens ist der Prozess blockiert.

🧠 **Merkhilfe:** **Bibliothek.** Du willst ein Buch, es steht nicht im Lesesaal (Present = 0). Bibliothekar (Kern) holt es aus dem Magazin (Platte). Ist kein Platz im Regal, stellt er ein anderes zurück (verdrängen), mit Notizen drin (M-Bit) muss es erst abgeschrieben werden. Du wartest so lange (blockiert) und liest dann weiter.

❓ **Nachfragen:**
- *Wer setzt R- und M-Bit?* Die **Hardware** (MMU) bei jedem Zugriff bzw. Schreibzugriff. Das BS löscht R periodisch.
- *Was ist Thrashing?* Zu viele Prozesse für zu wenig RAM: Ständig Page Faults, die CPU wartet nur noch auf die Platte. Gegenmittel: **Swapping**, also ganze Prozesse auslagern, damit der Rest genug Frames hat.

---

## 6. Welche Seite wird verdrängt? (Clock-Hand)

🎤 **Sagen:** "Optimal wäre, die Seite zu verdrängen, die am längsten nicht mehr gebraucht wird, aber dafür müsste man die Zukunft kennen. In der Praxis nähert man **LRU** an, z. B. mit dem **Clock-Algorithmus**: Ein Zeiger läuft im Kreis über die Page Frames, bei R = 1 setzt er R auf 0 und geht weiter, bei R = 0 wird der Frame freigegeben."

➕ **Vertiefen:**
- **FIFO:** älteste Seite raus, einfach, wirft aber auch oft gebrauchte Seiten raus. **LFU:** seltenste raus, früher beliebte Seiten bleiben ewig. **LRU:** am längsten unbenutzte raus, gut, aber exakt zu teuer. **NRU:** Klassen nach R/M-Bit → Annäherung an LRU.
- **Clock-Detail, das du falsch hattest (UEB06):** Bei R = 0 wird der Frame nur in die **Freiliste** gehängt, die **Daten bleiben erhalten**. Greift der Prozess vorher wieder zu, wird die Seite ohne Plattenzugriff zurückgeholt (**Reclaim**).
- **Umlaufzeit:** zu groß → bis zum nächsten Besuch haben alle R = 1, keine Unterscheidung mehr (≈ FIFO). Zu klein → Seiten verlieren R, bevor sie wieder benutzt werden, zu viel wird verdrängt.
- **Zweiter Zeiger:** Der vordere löscht R, der hintere folgt im festen Abstand und gibt frei, wo R noch 0 ist. Der **Abstand** bestimmt die Zeit, die eine Seite hat, sich als benutzt zu melden, unabhängig von der Speichergröße.

🧠 **Merkhilfe:** **Zweite Chance.** Der Zeiger ist ein Hausmeister mit Kreide: "Benutzt? Ich wische dein Kreuz weg. Beim nächsten Mal ohne Kreuz fliegst du raus. Aber du darfst noch aus dem Flur zurückgeholt werden (Reclaim)."

❓ **Nachfragen:**
- *Warum ist der perfekte Algorithmus unmöglich?* Er bräuchte zukünftiges Zugriffsverhalten. Dient nur als Vergleichsmaßstab.
- *Läuft der Zeiger nur bei Page Faults?* Nein, der Page-Daemon läuft auch vorher, um immer eine Reserve freier Frames zu haben.

---

## 7. Was ist der Unterschied zwischen SSD und Festplatte?

🎤 **Sagen:** "Eine Festplatte hat rotierende Scheiben und einen beweglichen Arm. Die Zugriffszeit wird von der **Positionierzeit und der Rotationsverzögerung** dominiert, deshalb ist sequentieller Zugriff viel schneller als wahlfreier. Eine SSD ist Flash-Speicher ohne Mechanik, wahlfreier Zugriff ist fast so schnell wie sequentieller, aber man kann **nur blockweise löschen** und jede Zelle verträgt nur begrenzt viele Schreibzyklen."

➕ **Vertiefen:**
- **Platte:** Spuren, Sektoren, Zylinder. Optimierungen: **Fahrstuhlalgorithmus** (Arm fährt in eine Richtung und bedient alles auf dem Weg, dann zurück, kein Verhungern wie bei "kürzeste Suchzeit zuerst"), **Fast File System** (Zylindergruppen: Inode, Daten und Verzeichnis nah beieinander).
- **SSD:** Schreiben nur in leere Pages, Löschen nur in großen Erase-Blöcken. Deshalb schreibt der Controller Änderungen woanders hin und räumt später auf. **Flash Translation Layer** bildet logische auf physische Blöcke ab.
- **Wear Leveling:** Schreibzugriffe gleichmäßig auf alle Zellen verteilen, damit nicht einzelne früh kaputtgehen. **TRIM:** BS sagt der SSD, welche Blöcke frei sind.
- **Folge fürs BS:** Platten-Optimierungen (Fahrstuhl, FFS-Anordnung) bringen bei SSDs nichts mehr.

🧠 **Merkhilfe:** Platte = **Plattenspieler** (Nadel muss hinfahren, Platte muss sich drehen). SSD = **Notizblock mit Bleistift ohne Radiergummi**: Neu schreiben geht nur auf leeres Papier, radieren nur ganze Seiten auf einmal, und das Papier nutzt sich ab.

❓ **Nachfragen:**
- *Wie setzt sich die Zugriffszeit der Platte zusammen?* Positionieren + Rotationsverzögerung + Übertragung.
- *Was ist Programmed I/O vs. DMA?* PIO: CPU kopiert jedes Wort selbst. DMA: Controller kopiert direkt in den Speicher und meldet per Interrupt, wenn er fertig ist, CPU ist frei.

---

## 8. Was ist ein kritischer Abschnitt? (typisches Nebenläufigkeitsproblem)

🎤 **Sagen:** "Ein kritischer Abschnitt ist ein Codestück, das auf gemeinsame Daten zugreift und in dem sich höchstens ein Prozess oder Thread gleichzeitig befinden darf. Typisches Beispiel ist `count++` auf einer globalen Variable: Das sind drei Maschinenbefehle, Laden, Addieren, Speichern, und wenn dazwischen umgeschaltet wird, geht eine Erhöhung verloren."

➕ **Vertiefen:**
- **Ablauf zeigen:** Beide laden count = 5, beide rechnen 6, beide speichern 6. Erwartet 7. Das ist eine **Race Condition**, das Ergebnis hängt von der zufälligen Verschränkung ab (**Nichtdeterminismus**).
- **Kritisch ist Prüfen + Ändern zusammen**, also vom Lesen bis zum letzten Schreiben bzw. bis zur letzten Nutzung des gelesenen Werts. (Dein UEB08-Fehler: Lock gesetzt und sofort wieder geöffnet, die Prüfung `zaehler < max` lag außerhalb.)
- **Mehrseitige Synchronisation** = gegenseitiger Ausschluss, "entweder A oder B" (kritischer Abschnitt, Kontostand). **Einseitige** = Reihenfolge, "erst A, dann B" (erst erzeugen, dann verbrauchen).
- **Nebenläufig** = keine feste Reihenfolge (Oberbegriff). **Quasi-parallel** = ein Prozessor wechselt ab. **Parallel** = wirklich gleichzeitig auf mehreren Prozessoren.

🧠 **Merkhilfe:** **Zwei Leute, ein Bankkonto, zwei Geldautomaten.** Beide sehen 100 €, beide heben 80 € ab, Konto hat −60 €. Prüfen ("genug Geld?") und Abbuchen gehören zusammen.

❓ **Nachfragen:**
- *Wie schützt man den kritischen Abschnitt?* Generell: Interrupts aus (nur im Kern, nur ein Prozessor, sperrt zu viel). Selektiv: **Lock/Mutex** pro kritischem Abschnitt. → weiter mit Frage 9.
- *Nicht-Präemption im Einprozessor-Unix?* Im Kern wird ein Prozess nicht unterbrochen, außer er legt sich freiwillig schlafen. Kerndaten sind dadurch automatisch geschützt, kritisch bleiben nur Interrupt-Handler (Schutz mit spl, Interrupts sperren) und Stellen um sleep.

---

## 9. Was macht ein Mutex eigentlich? ⚠ (daran ist ein Kommilitone durchgefallen)

🎤 **Sagen:** "Ein Mutex ist eine Sperrvariable mit `lock()` und `unlock()`. Bei `lock()` wird **in einem einzigen unteilbaren Schritt geprüft, ob er frei ist, und er wird belegt**. Ist er schon belegt, muss der Thread warten, bis der Besitzer `unlock()` aufruft. Dadurch ist immer höchstens ein Thread zwischen lock und unlock."

➕ **Vertiefen (die vier Sätze, die den Unterschied machen):**
1. **Warum unteilbar?** Mit einer normalen bool-Variable (`while(belegt); belegt = true;`) könnten beide prüfen, beide sehen "frei", beide gehen rein. Prüfen und Setzen müssen also ein Schritt sein.
2. **Wer sorgt dafür?** Die **Hardware**: ein atomarer Befehl wie `test_and_set` oder `exchange` (x86: `xchg`). Liest den alten Wert und schreibt "belegt" in einem Speicherzugriff.
3. **Wie wird gewartet?** Entweder **aktiv** (Spinlock: Schleife fragt ständig ab, verschwendet CPU, nur bei sehr kurzen Abschnitten auf Mehrprozessoren sinnvoll) oder **blockierend** (Thread schläft in einer Warteschlange, `unlock()` weckt einen auf).
4. **Was schützt er?** **Nichts automatisch!** Der Mutex weiß nicht, welche Variable er schützt. Es funktioniert nur, weil sich **alle Threads daran halten**, vor jedem Zugriff auf die gemeinsamen Daten lock() aufzurufen.

**Code für die Tafel:**
```
lock():   while (test_and_set(&belegt)) ;   // alter Wert true → war belegt → weiter warten
unlock(): belegt = false;
```

💡 **Verstehen:** Der eigentliche Trick ist, dass das Problem "zwei prüfen gleichzeitig" nicht in Software lösbar ist, solange Prüfen und Setzen getrennte Befehle sind (die Versuche aus Stapel 16 zeigen genau das: einfache Variable → kein Ausschluss, Absicht anmelden → Verklemmung, Absicht zurücknehmen → After-you-after-you, feste Priorität → Verhungern). Die Hardware liefert den einen atomaren Befehl, und darauf baut alles andere auf: Mutex, Semaphor, Monitor.

🧠 **Merkhilfe:** **Toilettenschlüssel an der Tankstelle.** Es gibt genau einen Schlüssel. Wer ihn nimmt, hat ihn sofort (Prüfen und Nehmen ist ein Griff). Wer keinen findet, wartet. Wer fertig ist, hängt ihn zurück. Die Tür ist nur sicher, weil alle den Schlüssel benutzen. Durchs Fenster klettern (Zugriff ohne lock) verhindert er nicht.

❓ **Nachfragen:**
- *Mutex vs. Semaphor?* Mutex: nur frei/belegt, und **nur der Besitzer** gibt frei. Semaphor: **Zähler**, jeder darf V() aufrufen, merkt sich Signale.
- *Kriterien für gute Lock-Algorithmen?* Gegenseitiger Ausschluss, keine Verklemmung, kein After-you-after-you, kein Verhungern, wer nicht rein will, blockiert niemanden.
- *Warum auf Ebene unteilbarer Operationen bewerten?* Weil zwischen jedem Maschinenbefehl umgeschaltet werden kann. Eine Hochsprachenzeile ist nicht atomar.

---

## 10. Skizzieren Sie Erzeuger/Verbraucher mit Locks ✏️ (kam so dran)

🎤 **Sagen:** "Erzeuger und Verbraucher teilen sich einen Puffer. Es gibt zwei Probleme: Der Zugriff auf Puffer und Zähler ist ein **kritischer Abschnitt**, den schütze ich mit einem Mutex. Und der Verbraucher darf nicht aus einem leeren Puffer lesen, der Erzeuger nicht in einen vollen schreiben, das ist **einseitige Synchronisation**, dafür warte ich mit einer Bedingungsvariable."

**Skizze (auswendig, auf Papier üben):**
```
Puffer buf[N]; int count = 0;  Mutex m;  Condition nichtLeer, nichtVoll;

erzeuger():                          verbraucher():
  while (true) {                       while (true) {
    x = produziere();                    m.lock();
    m.lock();                            while (count == 0)
    while (count == N)                       nichtLeer.wait(m);
        nichtVoll.wait(m);               x = entnehme(); count--;
    lege_ab(x); count++;                 nichtVoll.signal();
    nichtLeer.signal();                  m.unlock();
    m.unlock();                          verbrauche(x);
  }                                    }
```

➕ **Vertiefen (beim Zeichnen erklären):**
- **Kritischer Abschnitt:** `count++`/`count--` und der Pufferzugriff. Ohne Lock: count++ = LOAD/ADD/STORE → falscher Zählerstand.
- **Produzieren und Verbrauchen außerhalb** des Locks: Der kritische Abschnitt soll so kurz wie möglich sein.
- **`wait(m)` gibt den Mutex beim Einschlafen atomar frei** und holt ihn beim Aufwachen wieder. Sonst würde der Wartende den Mutex festhalten und der andere könnte nie etwas ändern (Verklemmung).
- **`while` statt `if`:** Nach dem Aufwachen die Bedingung nochmal prüfen, ein anderer könnte schneller gewesen sein.

💡 **Verstehen:** Warum reicht der Mutex allein nicht? Der Mutex sagt nur "einer zur Zeit", aber nicht "erst wenn etwas da ist". Ohne Warten müsste der Verbraucher in einer Schleife lock → nachschauen → unlock machen (aktives Warten). Das Problem von Lost Wakeup: Prüft der Verbraucher "leer", und bevor er schläft kommt das Signal, schläft er für immer. Deshalb müssen Prüfen und Einschlafen unteilbar sein (im Kern: `sleepl`, der Lock wird beim Einschlafen atomar freigegeben).

🧠 **Merkhilfe:** **Bäcker und Kunde mit einer Theke.** Theke = Puffer. Nur einer greift gleichzeitig hinter die Theke (Mutex). Ist die Theke leer, setzt sich der Kunde hin und wartet, bis der Bäcker klingelt (nichtLeer.signal). Ist sie voll, wartet der Bäcker.

❓ **Nachfragen:**
- *Was passiert ohne Mutex?* Verlorene Zähleränderungen, zwei schreiben in denselben Platz.
- *Was passiert, wenn signal kommt und keiner wartet?* Es **verpufft**, deshalb braucht man die Zustandsvariable count, die man unter dem Lock prüft.
- *Geht es auch mit Semaphoren?* Ja, siehe Frage 11, eleganter.

---

## 11. Was ist ein Semaphor?

🎤 **Sagen:** "Ein Semaphor ist ein **Zähler mit Warteschlange** und zwei Operationen. `P()` erniedrigt den Zähler und blockiert, wenn er schon 0 ist. `V()` erhöht ihn und weckt ggf. einen Wartenden. Der Startwert legt fest, wofür man es benutzt: 1 für einen kritischen Abschnitt, 0 für eine Reihenfolge, n für n gleiche Betriebsmittel."

➕ **Vertiefen:**
- **Mehr als ein Lock:** (1) Zähler: n gleichzeitig möglich, und ein V() wird **gemerkt**, es verpufft nicht wie signal(). (2) Klassisch fair durch FIFO-Warteschlange. (3) Jeder darf V() aufrufen, nicht nur der Besitzer.
- **Mehrseitig** (kritischer Abschnitt): `mutex(1)`, jeder macht `P(); … V();`. **Einseitig** (erst A, dann B): `s(0)`, B macht `P()` und wartet, A macht `V()`, wenn es fertig ist.
- **Erzeuger/Verbraucher mit Semaphoren (auswendig):**
  ```
  Sema voll(0);  Sema leer(N);  Sema mutex(1);
  erzeuger:     leer.P();  mutex.P();  lege_ab();   mutex.V();  voll.V();
  verbraucher:  voll.P();  mutex.P();  entnehme();  mutex.V();  leer.V();
  ```
  **Reihenfolge wichtig:** erst `leer.P()`, dann `mutex.P()`. Umgekehrt wartet der Erzeuger mit gehaltenem Mutex auf einen freien Platz, und der Verbraucher kommt nie an den Puffer → **Verklemmung**.
- **Probleme:** Zu einfache Implementierung (Zähler prüfen und Einschlafen nicht unteilbar) → Lost Wakeup. P/V können vergessen oder vertauscht werden, der Compiler merkt nichts. **Konvois** (strenge Fairness: wer gerade freigegeben hat, muss sich hinten anstellen → Gänsemarsch, viele Kontextwechsel). **Donnernde Herde** (alle werden geweckt, nur einer bekommt es, Rest schläft wieder ein).

🧠 **Merkhilfe:** **Parkhaus mit Anzeigetafel "Freie Plätze: 3".** Reinfahren = P() (Zahl runter, bei 0 vor der Schranke warten). Rausfahren = V() (Zahl hoch, Schranke für den Nächsten auf). Ein Parkhaus mit 1 Platz = Mutex. Ein Parkhaus mit 0 Plätzen, in das erst jemand einen Platz "spendet" = Reihenfolge.

❓ **Nachfragen:**
- *Philosophen mit Semaphoren?* `stick[5]` je mit 1. Nehmen alle gleichzeitig das linke → Verklemmung. Lösung: `chair(4)`, höchstens 4 dürfen gleichzeitig an den Tisch, dann kann immer mindestens einer beide Stäbchen bekommen (oder einer greift in umgekehrter Reihenfolge).
- *Monitor?* Modul, in dem höchstens ein Prozess gleichzeitig aktiv ist (impliziter Mutex), Warten über Bedingungsvariablen. Sicherer, weil der Compiler lock/unlock einfügt.
- *Verklemmung, Bedingungen?* Exklusive Betriebsmittel, Halten und Warten, keine Wegnahme, zyklisches Warten. Eine brechen = verhindern (z. B. feste Anforderungsreihenfolge). Vermeiden zur Laufzeit: **Bankiersalgorithmus** (nur vergeben, wenn danach noch ein sicherer Zustand existiert).

---

## 12. Modellieren Sie einen kritischen Abschnitt mit einem Petrinetz ✏️ (kam dran)

🎤 **Sagen:** "Ein Petrinetz besteht aus **Stellen** (Kreise, Zustände), **Transitionen** (Balken, Ereignisse), Kanten dazwischen und **Marken**. Für den kritischen Abschnitt zeichne ich zwei Prozesszyklen und in der Mitte eine gemeinsame Stelle **'frei' mit genau einer Marke**, die beide zum Eintreten brauchen. Weil es nur eine Marke gibt, kann immer nur einer im kritischen Abschnitt sein."

**Skizze (auswendig, auf Papier üben):**
```
   Prozess 1                                   Prozess 2

  ( unkrit1 ● )                               ( unkrit2 ● )
        │                                           │
        ▼                                           ▼
    ══ lock1 ══ ◄───────  ( frei ● )  ───────► ══ lock2 ══
        │                  ▲     ▲                  │
        ▼                  │     │                  ▼
   ( krit1 )               │     │             ( krit2 )
        │                  │     │                  │
        ▼                  │     │                  ▼
   ══ unlock1 ══ ──────────┘     └────────── ══ unlock2 ══
        │                                           │
        └──► zurück zu unkrit1      zurück zu unkrit2 ◄─┘
```

➕ **Vertiefen:**
- **Schaltregel:** Eine Transition ist aktiviert, wenn **jede Eingangsstelle mindestens eine Marke** hat. Beim Schalten nimmt sie aus jeder Eingangsstelle eine und legt in jede Ausgangsstelle eine. Welche aktivierte schaltet, ist **nichtdeterministisch**.
- **Warum funktioniert es?** Schaltet lock1, ist "frei" leer, lock2 ist nicht mehr aktiviert, bis unlock1 die Marke zurücklegt. **Invariante:** Marken in krit1 + krit2 + frei = 1.
- **Verbindung zum Semaphor:** Die Stelle "frei" **ist** das Semaphor mutex(1). Kante Stelle→Transition = P(), Transition→Stelle = V().
- **Erzeuger/Verbraucher im Petrinetz:** Stelle "belegt" (0 Marken) zwischen erzeugen und verbrauchen, Stelle "frei" mit N Marken für den beschränkten Puffer. Genau voll(0)/leer(N).

💡 **Verstehen:** **Lebendig** heißt, jede Transition kann von jeder erreichbaren Markierung aus irgendwann wieder schalten. **Todesgefährdet** heißt, es gibt eine erreichbare Markierung, in der nichts mehr schalten kann (Verklemmung). Das Netz oben ist lebendig, weil die Marke immer zurückkommt.

🧠 **Merkhilfe:** **Staffelstab.** Die Marke in "frei" ist der eine Staffelstab. Nur wer ihn hat, darf laufen (krit). Wer fertig ist, gibt ihn ab.

❓ **Nachfragen:**
- *Weitere Muster?* Sequenz (t1 → Stelle → t2), Nebenläufigkeit (eine Transition mit zwei Ausgangsstellen), beschränkte Nebenläufigkeit (gemeinsame Stelle mit n Marken), Alternative (eine Stelle, zwei Ausgangstransitionen, Konflikt).
- *Was kann man damit beschreiben?* Nebenläufige Systeme und ihre Synchronisation, und man kann Eigenschaften wie Verklemmungsfreiheit nachweisen.

---

## 13. Wie verschickt man eine sichere E-Mail?

🎤 **Sagen:** "Man nutzt ein **hybrides Verfahren**: Die Mail wird mit einem zufälligen symmetrischen Sitzungsschlüssel verschlüsselt, und dieser Schlüssel wird mit dem **öffentlichen Schlüssel des Empfängers** verschlüsselt. Für die Echtheit **signiert** der Absender einen Hash der Mail mit seinem **privaten Schlüssel**. In der Praxis macht das S/MIME mit Zertifikaten."

➕ **Vertiefen:**
- **Sicherheitsziele:** **Vertraulichkeit** (nur der Empfänger kann lesen), **Integrität** (nicht verändert), **Authentizität** (wirklich vom Absender), dazu Verbindlichkeit (Absender kann es nicht abstreiten).
- **Symmetrisch** (z. B. AES): ein gemeinsamer Schlüssel, schnell, aber wie tauscht man ihn sicher aus? **Asymmetrisch** (z. B. RSA): Schlüsselpaar, öffentlicher zum Verschlüsseln, privater zum Entschlüsseln. Kein geheimer Austausch nötig, aber langsam. **Hybrid** = das Beste aus beiden: asymmetrisch nur für den kurzen Schlüssel, symmetrisch für die lange Nachricht.
- **Digitale Signatur:** Hash der Mail bilden, mit dem **eigenen privaten** Schlüssel signieren. Empfänger prüft mit dem **öffentlichen Schlüssel des Absenders** und vergleicht mit seinem eigenen Hash. Stimmt es, ist die Mail unverändert und vom Besitzer des privaten Schlüssels.
- **Zertifikat:** Woher weiß ich, dass ein öffentlicher Schlüssel wirklich zu Alice gehört? Eine **Zertifizierungsstelle (CA)** bestätigt es mit ihrer Signatur. Inhalt mindestens: Name des Inhabers, sein öffentlicher Schlüssel, Gültigkeitszeitraum, Aussteller, Signatur der CA. Funktioniert nur, wenn ich der CA vertraue (ihr Wurzelzertifikat ist im System).

💡 **Verstehen:** Die Richtung der Schlüssel verwechselt man leicht. Faustregel: **Verschlüsseln für jemanden → dessen öffentlicher Schlüssel** (jeder darf in seinen Briefkasten werfen, nur er hat den Schlüssel zum Öffnen). **Signieren → eigener privater Schlüssel** (nur ich kann so unterschreiben, jeder kann es prüfen).

🧠 **Merkhilfe:** **Briefkasten und Siegel.** Öffentlicher Schlüssel = Briefkastenschlitz (jeder kann einwerfen). Privater Schlüssel = Briefkastenschlüssel (nur der Besitzer öffnet) und gleichzeitig Siegelring (nur der Besitzer siegelt, jeder erkennt das Siegel). Zertifikat = Personalausweis für den Schlüssel, ausgestellt vom Amt (CA).

❓ **Nachfragen:**
- *Was ist Diffie-Hellman?* Verfahren, mit dem zwei Parteien über einen unsicheren Kanal einen gemeinsamen geheimen Schlüssel ausrechnen, ohne ihn je zu übertragen (Grundlage: diskreter Logarithmus ist schwer). Schützt nicht gegen Man-in-the-Middle ohne Authentisierung.
- *Warum reichen Passwörter nicht?* Raten, Wörterbuchangriffe, Phishing, Mitlesen, Wiederverwendung. **Zwei-Faktor:** zwei verschiedene Kategorien (Wissen, Besitz, Merkmal), ein Angreifer muss beide erbeuten.
- *Zugriffskontrollmatrix?* Zeilen Subjekte (Nutzer), Spalten Objekte (Dateien), Einträge Rechte. Unix speichert pro Datei eine stark verkürzte Spalte: Rechte für Besitzer, Gruppe, Rest.

---

## 14. Kurzantworten, falls er woanders hinspringt

| Frage | 🎤 Sprechantwort |
|---|---|
| Hauptaufgaben eines BS? | Betriebsmittel (CPU, Speicher, Geräte) verwalten und gerecht verteilen, und eine bequeme abstrakte Maschine bereitstellen (Prozesse, Dateien statt Hardware-Details). |
| Kernel- vs. User-Mode? | Im Kernel-Mode sind alle Befehle und Speicherbereiche erlaubt, im User-Mode nicht. Schutz: Ein fehlerhaftes Programm kann nicht das System oder andere Prozesse beschädigen. |
| Ablauf Systemaufruf? | Bibliotheksfunktion legt Nummer und Parameter ab → Trap-Befehl → Umschalten in Kernel-Mode → Kern springt über die Systemaufruftabelle in die Funktion → Ergebnis zurück, zurück in User-Mode. |
| Trap vs. Interrupt? | Trap ist **synchron**, vom laufenden Befehl ausgelöst (Systemaufruf, Division durch 0, Page Fault). Interrupt ist **asynchron**, von Hardware (Timer, Platte, Tastatur), unabhängig vom aktuellen Befehl. Interrupts priorisiert, weil manche Geräte schneller bedient werden müssen (Daten gehen sonst verloren). |
| Signal? | Software-Benachrichtigung an einen Prozess (Strg+C = SIGINT, kill, SIGSEGV, SIGCHLD). Reaktion: Standardaktion (meist beenden), ignorieren oder eigenen Handler ausführen. |
| Shell? | Kommando-Interpreter: liest Befehle, startet Programme per fork/exec, macht Umlenkung und Pipes. `bla &` läuft im Hintergrund, Shell wartet nicht. |
| Pipe? | Unidirektionaler Kanal zwischen zwei Prozessen, Ausgabe des einen = Eingabe des anderen (`ls | wc`), mit Puffer im Kern, Leser blockiert bei leer, Schreiber bei voll. |
| Adressraum-Segmente? | Text (Code, nur lesbar, teilbar), Daten (initialisiert + BSS), Heap (wächst nach oben, malloc), Stack (wächst nach unten, lokale Variablen, Rücksprungadressen). |
| Speicherhierarchie? | Register → Cache → RAM → SSD/Platte: oben schnell, teuer, klein. Lohnt sich wegen **Lokalität**: zeitlich (gleiche Adresse bald wieder) und räumlich (Nachbaradressen). |
| Interne vs. externe Fragmentierung? | Intern: verschwendeter Platz **innerhalb** eines vergebenen Blocks (letzte Seite halb leer). Extern: genug Platz insgesamt, aber in zu kleinen **Lücken zwischen** Blöcken. |
| Inode? | Verwaltungsblock einer Datei: Typ, Rechte, Besitzer, Größe, Zeiten, Linkzähler, Blockadressen. **Kein Name!** Der Name steht im Verzeichnis (Name → Inode-Nr.). |
| Hard Link vs. Symlink? | Hard Link: zweiter Verzeichniseintrag auf **dieselbe Inode**, nur im selben Dateisystem. Symlink: eigene Datei, die den **Pfad** enthält, kann ins Leere zeigen. Wegen Hard Links ist das Dateisystem kein echter Baum. |
| chmod 640? | Besitzer rw-, Gruppe r--, andere nichts. (4 = r, 2 = w, 1 = x.) 511 = r-x, --x, --x. |
| Thread vs. Prozess? | Threads teilen Adressraum und Dateien, eigener Stack und Register. Billiger, aber gemeinsame Daten → Synchronisation nötig. Beispiel: Webserver, ein Thread pro Anfrage. |
| Lost Wakeup / sleepl? | Prüfen der Bedingung und Einschlafen nicht unteilbar → wakeup kommt dazwischen, Prozess schläft ewig. Spinlock drum geht nicht (mit Lock einschlafen = Verklemmung). Lösung: sleepl gibt den Lock **atomar beim Einschlafen** frei. |
| Leser/Schreiber mit einem Lock? | Geht nicht, weil ein Lock nur einen reinlässt, Leser aber gleichzeitig dürfen. Lösung: Leserzähler (mit eigenem Lock), erster Leser holt das Schreib-Lock, letzter gibt es frei. Nachteil: Schreiber können verhungern. |

---

## 15. Spickzettel zum letzten Durchgehen (nur die Sprechantworten)

1. **Prozess:** Programm in Ausführung, eigener Adressraum + Zustand (Register, PID, offene Dateien).
2. **Zustände:** laufend, bereit, blockiert. Blockiert → bereit, nie direkt laufend. Scheduler wählt, Timer-Interrupt nimmt weg.
3. **fork/exec/wait:** klonen (0 im Kind), Programm ersetzen (kehrt nie zurück), warten. Zombie = Status nicht abgeholt.
4. **Paging:** Page (virtuell) → Page Frame (physisch) über Seitentabelle, Offset bleibt, TLB als Cache.
5. **Page Fault:** Present = 0 → Trap → prüfen → Frame suchen/verdrängen (M-Bit → zurückschreiben) → laden (Prozess schläft) → eintragen → Befehl wiederholen.
6. **Clock:** R = 1 → 0 und weiter, R = 0 → Frame frei, Daten bleiben (Reclaim). Zweiter Zeiger = fester Abstand.
7. **Platte vs. SSD:** Mechanik (Positionieren + Rotation) vs. Flash (nur blockweise löschen, Verschleiß, Wear Leveling).
8. **Kritischer Abschnitt:** count++ = LOAD/ADD/STORE, Prüfen + Ändern gehören zusammen.
9. **Mutex:** prüfen und belegen in **einem unteilbaren Schritt** (test_and_set), sonst warten. Schützt nur, weil alle sich dran halten.
10. **E/V mit Locks:** Mutex für den Puffer (mehrseitig), wait/signal für leer/voll (einseitig), wait gibt Mutex frei, while statt if.
11. **Semaphor:** Zähler + Warteschlange, P runter/warten, V hoch/wecken. 1 / 0 / n. E/V: leer(N), voll(0), mutex(1), leer.P vor mutex.P.
12. **Petrinetz:** gemeinsame Stelle "frei" mit **einer** Marke zwischen zwei Zyklen.
13. **Sichere Mail:** hybrid (Sitzungsschlüssel symmetrisch, dieser mit Public Key des Empfängers), Signatur mit eigenem Private Key über Hash, Zertifikat von CA, S/MIME.
