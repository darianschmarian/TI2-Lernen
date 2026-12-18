# Bootcamp Tag 1 (Mo 14.12. abends): Prozesse, Scheduler, Platte vs. SSD
So arbeitest du mit dem Heft: Jeden Abschnitt lesen, die **Skizze abzeichnen**, dann die **F:**-Fragen abdecken und laut beantworten. Am Ende steht ein Selbsttest ohne Antworten. Genau mit diesen Themen haben beide Kommilitonen-Prüfungen angefangen.

## 1. Was ist ein Prozess?
**Kernsatz:** Ein Prozess ist ein **Programm in Ausführung**. Dazu gehören ein eigener (virtueller) **Adressraum** mit Text (Code), Daten, Heap und Stack und der **Ausführungszustand**: Register, Befehlszähler, PID, offene Dateien.

**Warum diese Abstraktion?** Ein Betriebssystem hat zwei Hauptaufgaben: **Betriebsmittel verwalten** (CPU, Speicher, Geräte) und eine **abstrakte Maschine bereitstellen**, die leichter zu benutzen ist als die Hardware. Der Prozess ist genau diese Abstraktion: Jeder Prozess „glaubt“, er hätte die CPU und den Speicher für sich allein. In Wirklichkeit schaltet der Kern ständig um und bildet die virtuellen Adressen auf echten Speicher ab.

**Programm vs. Prozess:** Das Programm ist die passive Datei auf der Platte (Rezept). Der Prozess ist die aktive Ausführung (das Kochen). Aus einem Programm können mehrere Prozesse gleichzeitig entstehen (z. B. zwei Shells).

**Eigenschaften eines Prozesses** (darauf kam bei einem Kommilitonen direkt die Frage):
- eigener **Adressraum**, dadurch von anderen **isoliert** (Schutz)
- **Zustand** (bereit, laufend, blockiert, …)
- **PID** und Vaterprozess (PPID), Prozesse bilden einen **Baum**
- **Priorität** für den Scheduler
- Betriebsmittel: offene Dateien, aktuelles Verzeichnis, Signal-Handler
- Verwaltungsdaten im Kern: **Proc-Struktur** (immer im Speicher: PID, Zustand, Priorität, Wartekanal) und **User-Struktur** (auslagerbar: Deskriptortabelle, gesicherte Register, Kernel-Stack)

**F: Was ist ein Prozess?**
Ein Programm in Ausführung. Er hat einen eigenen virtuellen Adressraum mit Code, Daten, Heap und Stack und einen Ausführungszustand aus Registern und Befehlszähler. Der Kern verwaltet zu ihm PID, Zustand, Priorität und offene Dateien.

**F: Welche Eigenschaften haben Prozesse?**
Sie haben einen eigenen, geschützten Adressraum, einen Zustand, eine PID und einen Vater, eine Priorität und eigene Betriebsmittel wie offene Dateien. Sie laufen nebenläufig: Auf einer CPU wechseln sie sich ab, gesteuert vom Scheduler.

**F: Warum trennt Unix Proc- und User-Struktur?**
Die Proc-Struktur braucht der Kern auch, wenn der Prozess gar nicht läuft, z. B. um ihn zu wecken oder ihm ein Signal zuzustellen. Darum muss sie immer im Hauptspeicher liegen. Die User-Struktur wird nur gebraucht, wenn der Prozess selbst läuft, und darf mit ausgelagert werden. So spart man Hauptspeicher.

**F: Was ist der Unterschied zwischen Prozess und Thread?**
Threads sind Ausführungsstränge **innerhalb** eines Prozesses. Sie teilen sich Adressraum und offene Dateien, haben aber jeder eigene Register, Befehlszähler und Stack. Ein Thread-Wechsel ist billiger, aber weil sie Daten teilen, brauchen sie Synchronisation (Locks).

## 2. Prozesszustände und Übergänge
{{FIG:STATES}}

**Das einfache Modell** (damit anfangen, dann Unix-Namen nennen):
- **laufend:** hat gerade die CPU.
- **bereit** (ready to run): könnte sofort rechnen, wartet nur auf die CPU.
- **blockiert** (asleep): wartet auf ein **Ereignis**, z. B. dass Daten von der Platte da sind. Mit CPU könnte er nichts anfangen.
- dazu **neu** (wird gerade erzeugt) und **beendet** (Zombie).

**Unix-Namen:** SIDL (wird erzeugt), SRUN (bereit oder laufend, steht in der Run-Queue), SSLEEP (schläft auf ein Ereignis), SSTOP (angehalten, z. B. Strg+Z/SIGSTOP), SZOMB (beendet, Exit-Status noch nicht abgeholt). In der Skizze ist „laufend“ zusätzlich in **user running** und **kernel running** geteilt: Ein Prozess, der einen Systemaufruf macht, läuft weiter, aber im Kernel-Mode.

**Die Übergänge mit Auslöser (genau das wird gefragt):**
| Übergang | Auslöser |
|---|---|
| bereit → laufend | **Scheduler** wählt den Prozess aus (höchste Priorität) |
| laufend → bereit | **Zeitscheibe abgelaufen** (Timer-Interrupt) oder ein höher priorisierter Prozess wird bereit |
| laufend → blockiert | Prozess wartet auf ein Ereignis (I/O, `sleep()`, Lock belegt) |
| blockiert → bereit | Ereignis tritt ein, **wakeup()** (z. B. vom Interrupt-Handler der Platte) |
| laufend → Zombie | `exit()`, Status wartet auf `wait()` des Vaters |

**Wichtig:** blockiert geht **nie direkt** nach laufend, sondern nach **bereit**. Wenn das Ereignis eintritt, wird der Prozess nur wieder in die Run-Queue gestellt. Wer rechnen darf, entscheidet weiterhin der Scheduler.

**Warum gibt es „blockiert“ überhaupt?** Ein Plattenzugriff dauert Millisekunden, das sind Millionen Befehle. Würde der Prozess so lange die CPU behalten, wäre sie verschwendet. Also legt er sich schlafen, ein anderer darf rechnen. Genau deshalb lohnt sich Mehrprogrammbetrieb.

**F: Welche Zustände kann ein Prozess haben, und was ist der Unterschied?**
Laufend, bereit und blockiert, dazu neu und beendet/Zombie. Bereit heißt: er könnte rechnen und wartet nur auf die CPU. Blockiert heißt: er wartet auf ein Ereignis, z. B. auf Ein-/Ausgabe, und würde mit der CPU nichts anfangen. In Unix heißen sie SRUN, SSLEEP, SSTOP, SZOMB und SIDL.

**F: Wie kommt ein Prozess von ready to run nach running? Wer entscheidet das?**
Der **Scheduler** entscheidet. Er wählt aus den bereiten Prozessen in der Run-Queue den mit der höchsten Priorität aus und teilt ihm die CPU für eine **Zeitscheibe** zu, z. B. 100 ms. Läuft die Zeitscheibe ab, löst der Timer einen Interrupt aus, der Kern verdrängt den Prozess, er wird wieder bereit, und der Scheduler wählt den nächsten.

**F: Kann ein blockierter Prozess direkt wieder laufen?**
Nein. Wenn sein Ereignis eintritt, weckt ihn wakeup() und er wird **bereit**. Laufen darf er erst, wenn der Scheduler ihn auswählt.

**F: Wer weckt einen Prozess, der auf die Platte wartet?**
Der Plattencontroller meldet per **Interrupt**, dass die Daten da sind. Der Interrupt-Handler im Kern ruft `wakeup()` auf den Wartekanal auf. Alle Prozesse, die darauf schlafen, werden bereit.

## 3. Scheduler, Zeitscheibe, Umschaltung
{{FIG:SCHED}}

**Was passiert bei der Umschaltung (Kontextwechsel)?** Der Kern sichert Register und Befehlszähler des alten Prozesses (in dessen User-Struktur/Kernel-Stack), der Scheduler wählt den neuen, der Kern lädt dessen Register und schaltet den Adressraum um (Seitentabelle). Das kostet Zeit, darum sind Zeitscheiben nicht beliebig klein.

**Gründe für eine Umschaltung:** Zeitscheibe abgelaufen · Prozess blockiert (I/O, sleep) · Prozess endet · höher priorisierter Prozess wird bereit · freiwillige Abgabe.

**Wie wählt Unix aus?** Priorität = Basispriorität (**nice**) + **CPU-Konto**. Wer viel rechnet, bekommt ein höheres Konto und damit eine schlechtere Priorität. Das Konto wird periodisch halbiert (Alterung). Ergebnis: **I/O-intensive** Prozesse (rechnen kurz, blockieren dann) werden bevorzugt, interaktive Programme reagieren schnell, und auch rechenintensive Prozesse verhungern nicht.

**Run-Queue und Sleep-Queue:** Die Run-Queue ist nach Priorität in mehrere Listen geteilt (schnell den besten finden). Die Sleep-Queue ist eine Hashtabelle über den Wartekanal (beim wakeup schnell genau die Prozesse finden, die auf dieses Ereignis warten).

**F: Was ist eine Zeitscheibe, und warum gibt es sie?**
Die maximale Zeit, die ein Prozess am Stück rechnen darf, bevor der Timer-Interrupt ihn verdrängt. Ohne Zeitscheiben könnte ein Prozess mit einer Endlosschleife die CPU für immer behalten. So bekommen alle bereiten Prozesse abwechselnd die CPU (Quasi-Parallelität).

**F: Was passiert bei einem Kontextwechsel?**
Register und Befehlszähler des alten Prozesses werden gesichert, der Scheduler wählt den nächsten, dessen Zustand wird geladen und sein Adressraum eingeschaltet. Dann läuft er genau dort weiter, wo er unterbrochen wurde.

**F: Welche Ziele hat ein Scheduler?**
Fairness, hohe CPU-Auslastung, kurze Antwortzeiten für interaktive Prozesse, hoher Durchsatz, kein Verhungern, wenig Verwaltungsaufwand. Die Ziele widersprechen sich teilweise, deshalb Kompromisse wie Prioritäten mit Alterung.

**F: Warum werden I/O-intensive Prozesse bevorzugt?**
Sie brauchen die CPU nur kurz und blockieren dann wieder. Lässt man sie schnell dran, starten sie die nächste I/O früh, die Geräte bleiben ausgelastet und interaktive Programme reagieren sofort. Rechenintensive Prozesse warten dadurch kaum länger.

## 4. Prozesserzeugung: fork, exec, wait
**Ablauf in der Shell bei `ls > datei`:** Shell ruft `fork()` → Kind ist eine Kopie der Shell → Kind lenkt stdout auf `datei` um → Kind ruft `exec("ls")` → Vater ruft `wait()` und wartet auf das Ende.

- `fork()` liefert **im Kind 0**, **im Vater die PID des Kindes**, bei Fehler -1. Kopiert wird per **Copy-on-Write** (Seiten erst beim Schreiben wirklich kopieren).
- `exec()` ersetzt das Programm im aktuellen Prozess, PID und offene Dateien bleiben. Bei Erfolg **kehrt es nie zurück**.
- `wait()` blockiert, bis ein Kind endet, und holt dessen Exit-Status ab. Zusätzlich bekommt der Vater das Signal **SIGCHLD**.
- **Zombie:** Kind ist beendet, Speicher ist frei, aber der Proc-Eintrag mit Exit-Status bleibt, bis der Vater wait() aufruft. **Waise:** Vater stirbt zuerst → **init** adoptiert das Kind und ruft später wait() auf.

**F: Warum zwei Aufrufe (fork und exec) statt einem?**
Zwischen fork und exec kann das Kind seine Umgebung einrichten, z. B. Dateideskriptoren umbiegen. Genau so funktionieren Ein-/Ausgabeumlenkung und Pipes in der Shell.

**F: Was ist ein Zombie, und wozu ist er gut?**
Ein beendeter Prozess, dessen Exit-Status der Vater noch nicht mit wait() abgeholt hat. Ohne diesen Zustand ginge der Status verloren. Zombies belegen nur noch einen Eintrag in der Prozesstabelle.

**F: Was ist der Unterschied zwischen `bla` und `bla &` in der Shell?**
Ohne & wartet die Shell mit wait(), bis bla fertig ist (Vordergrund). Mit & läuft bla im Hintergrund und die Shell nimmt sofort neue Kommandos an. Liest ein Hintergrundprozess vom Terminal, wird er angehalten. Schreiben darf er, die Ausgabe mischt sich dann mit der Shell.

## 5. Platte vs. SSD (kam in beiden Prüfungen dran)
{{FIG:HDD_SSD}}

**Festplatte (Massenspeicher mit Mechanik):** rotierende Scheiben mit **Spuren** und **Sektoren**, übereinanderliegende Spuren bilden einen **Zylinder**. Ein Arm mit Schreib-/Lesekopf muss zur Spur fahren.
**Zugriffszeit = Positionierzeit (Arm) + Rotationsverzögerung (warten, bis der Sektor vorbeikommt) + Übertragungszeit.** Die ersten beiden dominieren (Millisekunden). Folge: **sequentieller Zugriff ist viel schneller als wahlfreier.**

Darum optimiert das BS für Platten:
- **Fahrstuhlalgorithmus (SCAN):** Der Arm fährt in eine Richtung und bedient alle Anfragen auf dem Weg, dann dreht er um. Weniger Armbewegung als „wer zuerst kommt“ (FCFS) und kein Verhungern wie bei „kürzeste Suchzeit zuerst“ (SSTF).
- **Fast File System:** Zusammengehöriges nah beieinander (Zylindergruppen: Inode, Daten und Verzeichnis in derselben Gruppe), größere Blöcke.

**SSD (Flash-Speicher):** keine beweglichen Teile → **keine Positionier- und Rotationszeit**, wahlfreier Zugriff fast so schnell wie sequentieller. Aber Flash hat Eigenheiten:
- Schreiben nur in **leere Pages**, Löschen nur in großen **Erase-Blöcken**. Änderungen werden deshalb woanders hingeschrieben, die alte Page gilt als veraltet, später räumt der Controller blockweise auf.
- Jede Zelle verträgt nur **begrenzt viele Schreib-/Löschzyklen** → **Wear Leveling** (Schreiben gleichmäßig verteilen).
- Der Controller bildet mit der **Flash Translation Layer** logische auf physische Blöcke ab. Mit **TRIM** sagt das BS der SSD, welche Blöcke frei sind.
- Plattenoptimierungen wie der Fahrstuhl bringen bei SSDs nichts mehr.

**F: Was ist der Unterschied zwischen einer Festplatte und einer SSD?**
Die Festplatte hat rotierende Scheiben und einen beweglichen Arm. Ihre Zugriffszeit wird von der Positionierzeit und der Rotationsverzögerung bestimmt, deshalb ist sequentieller Zugriff viel schneller als wahlfreier. Die SSD ist Flash-Speicher ohne Mechanik, wahlfreier Zugriff ist dort fast so schnell wie sequentieller. Dafür kann sie nur leere Pages beschreiben, nur blockweise löschen, und die Zellen nutzen sich ab, deshalb Wear Leveling.

**F: Wie setzt sich die Zugriffszeit einer Platte zusammen?**
Positionierzeit (Arm zur Spur) plus Rotationsverzögerung (Sektor muss unter den Kopf drehen) plus Übertragungszeit. Die Übertragung ist klein, die Mechanik dominiert.

**F: Was macht der Fahrstuhlalgorithmus, und warum braucht man ihn bei der SSD nicht?**
Er sortiert die Plattenaufträge nach Spur und fährt den Arm in einer Richtung durch, dann zurück. Das spart Armbewegung und verhindert Verhungern. Eine SSD hat keinen Arm, also gibt es nichts zu sparen.

**F: Warum ist Wear Leveling nötig?**
Flash-Zellen überstehen nur begrenzt viele Löschzyklen. Würde man immer dieselben Blöcke beschreiben (z. B. Verzeichnisblöcke), wären die schnell kaputt. Der Controller verteilt die Schreibzugriffe deshalb auf alle Blöcke.

**F: Warum gibt es überhaupt eine Speicherhierarchie?**
Schneller Speicher ist teuer und klein, billiger Speicher groß und langsam. Weil Programme **lokal** zugreifen (zeitlich: dieselbe Adresse bald wieder, räumlich: Nachbaradressen), reicht es, den gerade benutzten Teil im schnellen Speicher zu halten: Register → Cache → Hauptspeicher → SSD/Platte.

## Selbsttest (abdecken, laut antworten, Skizze dazu)
1. Was ist ein Prozess? Was unterscheidet ihn von einem Programm?
2. Nenne fünf Eigenschaften eines Prozesses.
3. Zeichne das Zustandsdiagramm und nenne zu jedem Übergang den Auslöser.
4. Wer entscheidet bereit → laufend, und was beendet das Laufen?
5. Warum geht blockiert nicht direkt nach laufend?
6. Was passiert beim Kontextwechsel?
7. Wie bevorzugt Unix I/O-intensive Prozesse?
8. Erkläre fork/exec/wait am Beispiel `ls > datei`.
9. Was ist ein Zombie, was eine Waise?
10. Platte vs. SSD in drei Sätzen. Woraus besteht die Zugriffszeit der Platte?
11. Was ist Wear Leveling, was ein Erase-Block?
