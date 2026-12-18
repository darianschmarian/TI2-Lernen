# Zwei Probegespräche (je ca. 15–20 Min)
So benutzen: Nur die **P:**-Zeilen lesen (oder vorlesen lassen), Antwort laut geben, dann mit **S:** vergleichen. Die Antworten sind so kurz, wie man sie im Gespräch sagen würde. Hinweise in [Klammern] sind, was Prüfer an der Stelle hören wollen.

---
## Gespräch 1: Prozesse → Paging → Erzeuger/Verbraucher

**P:** Fangen wir allgemein an. Was ist ein Prozess?
**S:** Ein Programm in Ausführung. Dazu gehören der Programmcode, ein eigener virtueller Adressraum mit Text, Daten, Heap und Stack, und Zustandsinformationen wie Register, Befehlszähler, PID und offene Dateien.

**P:** Und wie unterscheidet sich das von einem Programm?
**S:** Das Programm ist die passive Datei auf der Platte. Aus einem Programm können mehrere Prozesse gleichzeitig entstehen, z. B. zwei laufende Editoren.

**P:** Welche Zustände kann ein Prozess haben? Zeichnen Sie mal.
**S:** *[Diagramm zeichnen]* Neu, bereit, laufend, blockiert, beendet bzw. Zombie. In Unix heißen sie SIDL, SRUN, SSLEEP, SSTOP und SZOMB. Vom Laufen kommt man nach bereit, wenn die Zeitscheibe abläuft, nach blockiert, wenn man auf ein Ereignis wartet, etwa I/O. Von blockiert geht es durch wakeup zurück nach bereit, nicht direkt nach laufend.
[Übergänge mit Auslöser nennen!]

**P:** Was ist der Unterschied zwischen bereit und blockiert?
**S:** Ein bereiter Prozess könnte sofort rechnen und wartet nur auf die CPU. Ein blockierter wartet auf ein Ereignis. Selbst wenn er die CPU bekäme, könnte er nichts tun.

**P:** Wozu gibt es den Zombie-Zustand?
**S:** Wenn ein Prozess exit aufruft, werden seine Ressourcen freigegeben, aber der Exit-Status muss erhalten bleiben, bis der Vater ihn mit wait abholt. So lange bleibt der Eintrag als Zombie in der Prozesstabelle.

**P:** Und wenn der Vater nie wait aufruft oder vorher stirbt?
**S:** Stirbt der Vater, wird das Kind von init adoptiert, und init ruft wait auf. Lebt der Vater weiter und ruft nie wait auf, bleibt der Zombie bestehen und belegt einen Eintrag.

**P:** Wie entsteht in Unix ein neuer Prozess?
**S:** Mit fork. Das erzeugt eine Kopie des aufrufenden Prozesses. Im Kind liefert fork 0, im Vater die PID des Kindes. Will man ein anderes Programm ausführen, ruft das Kind danach exec auf, das ersetzt Code und Daten durch das neue Programm.

**P:** Ist das Kopieren nicht teuer?
**S:** Es wird Copy-on-Write verwendet: Vater und Kind teilen sich die Seiten zunächst nur lesend. Erst bei einem Schreibzugriff wird die betroffene Seite kopiert.

**P:** Sie haben ja selbst eine Shell geschrieben. Warum steht nach exec eine Fehlermeldung, ohne dass der Rückgabewert geprüft wird?
**S:** Weil exec bei Erfolg nie zurückkehrt. Das alte Programm existiert dann nicht mehr. Kommt man also hinter exec an, ist es auf jeden Fall schiefgegangen.
[Das hat euer Tutor in UEB04 angemerkt, gute Chance zu punkten.]

**P:** Gut. Sie sagten virtueller Adressraum. Wie wird der auf den Hauptspeicher abgebildet?
**S:** Meistens mit Paging. Der virtuelle Adressraum ist in gleich große Pages aufgeteilt, der physische Speicher in gleich große Page Frames. Eine Seitentabelle pro Prozess ordnet jeder Page einen Frame zu.

**P:** Wie läuft die Umsetzung einer Adresse konkret ab?
**S:** Die virtuelle Adresse wird in Page-Nummer und Offset zerlegt. Die MMU schaut im TLB oder in der Seitentabelle nach dem Frame zur Page-Nummer. Die physische Adresse ist dann Frame-Nummer mal Seitengröße plus Offset. Der Offset bleibt gleich.

**P:** Was ist ein TLB und warum braucht man ihn?
**S:** Ein kleiner Assoziativspeicher in der MMU, der die zuletzt benutzten Seitentabelleneinträge enthält. Ohne ihn bräuchte jeder Speicherzugriff zusätzliche Zugriffe auf die Tabelle im Hauptspeicher.

**P:** Was passiert, wenn die Seite nicht im Speicher ist?
**S:** Dann ist das Present-Bit 0 und es gibt einen Page Fault, also einen Trap in den Kern. Der Kern prüft, ob der Zugriff gültig ist, sucht einen freien Frame, verdrängt notfalls eine andere Seite, lädt die Seite von der Platte, trägt sie ein und lässt den Befehl wiederholen. Der Prozess schläft während des Ladens.

**P:** Und wenn die Adresse gar nicht gültig ist?
**S:** Dann bekommt der Prozess das Signal SIGSEGV, also einen Segmentation Fault.

**P:** Welche Seite wird verdrängt?
**S:** Optimal wäre die, die am längsten nicht mehr gebraucht wird, aber das würde Wissen über die Zukunft voraussetzen. Praktisch nähert man LRU an, z. B. mit dem Clock-Algorithmus: Ein Zeiger läuft über die Frames. Ist das R-Bit gesetzt, wird es gelöscht und weitergegangen. Ist es 0, wird der Frame freigegeben.

**P:** Freigegeben heißt, die Daten sind weg?
**S:** Nein. Der Frame kommt in die Freiliste, die Daten bleiben erst einmal erhalten. Greift der Prozess wieder darauf zu, bevor der Frame neu belegt wird, kann er die Seite ohne Plattenzugriff zurückbekommen. Das nennt man Reclaim.
[Genau das war in UEB06 falsch, unbedingt so sagen.]

**P:** Wer setzt das R-Bit?
**S:** Die Hardware, also die MMU, bei jedem Zugriff. Das Betriebssystem löscht es.

**P:** Wechseln wir zur Nebenläufigkeit. *[Schreibt hin: Prozess 1: erzeuger(), Prozess 2: verbraucher()]* Welches Problem gibt es hier, und wie lösen Sie es?
**S:** Der Erzeuger legt Elemente in einen gemeinsamen Puffer, der Verbraucher entnimmt sie. Zwei Probleme: Erstens ist der Zugriff auf den Puffer und den Zähler ein kritischer Abschnitt, z. B. count++ und count-- gleichzeitig. Zweitens darf der Verbraucher nicht aus einem leeren und der Erzeuger nicht in einen vollen Puffer.
*[Code mit Mutex m und zwei Bedingungen hinschreiben, siehe Lernzettel 2]*

**P:** Warum ist count++ überhaupt ein Problem? Das ist doch nur eine Zeile.
**S:** Auf Maschinenebene sind das drei Befehle: LOAD, ADD, STORE. Wird nach dem LOAD umgeschaltet und der andere ändert count, rechnet der erste mit dem alten Wert weiter und überschreibt das Ergebnis. Ein Update geht verloren.

**P:** Passiert das auch auf einem Rechner mit nur einem Kern?
**S:** Ja, denn der Timer-Interrupt kann zwischen den Befehlen zu einem Prozesswechsel führen. Jeder hat seine eigenen gesicherten Register.

**P:** Warum `while` und nicht `if` vor dem wait?
**S:** Nach dem Aufwachen kann die Bedingung wieder falsch sein, z. B. weil ein anderer Verbraucher schneller war. Deshalb prüft man erneut.

**P:** Wie sähe das mit Semaphoren aus?
**S:** Drei Semaphore: leer mit N, voll mit 0, mutex mit 1. Der Erzeuger macht leer.P, mutex.P, ablegen, mutex.V, voll.V. Der Verbraucher genau spiegelbildlich.

**P:** Darf man im Erzeuger mutex.P und leer.P vertauschen?
**S:** Nein. Dann wartet der Erzeuger bei vollem Puffer, während er mutex hält. Der Verbraucher kommt nicht an mutex vorbei, um etwas zu entnehmen. Das ist eine Verklemmung.

**P:** Danke, das reicht.

---
## Gespräch 2: Systemaufruf → Scheduling → Locks → Petrinetz → Speicher

**P:** Was unterscheidet Kernel-Mode und User-Mode?
**S:** Im Kernel-Mode sind alle Befehle erlaubt, auch privilegierte wie I/O oder das Umschalten der Speicherverwaltung. Im User-Mode nicht, und man kann nur auf den eigenen Adressraum zugreifen. Das dient dem Schutz: Ein fehlerhaftes Programm darf weder das System noch andere Prozesse beschädigen.

**P:** Wie kommt ein Programm dann an Kern-Funktionen, z. B. um eine Datei zu lesen?
**S:** Über einen Systemaufruf. Die Bibliotheksfunktion legt Parameter und Systemaufrufnummer in Register und führt einen Trap-Befehl aus. Die CPU wechselt in den Kernel-Mode an eine feste Adresse. Der Kern prüft die Parameter, ruft über eine Tabelle die passende Funktion auf, legt das Ergebnis ab und kehrt in den User-Mode zurück.

**P:** Was ist der Unterschied zwischen einem Trap und einem Interrupt?
**S:** Ein Trap ist synchron und wird vom laufenden Prozess ausgelöst, z. B. Systemaufruf, Division durch null, Page Fault. Ein Interrupt kommt asynchron von der Hardware, z. B. Timer, Platte, Netzwerkkarte, und hat mit dem laufenden Prozess meist nichts zu tun.

**P:** Warum haben Interrupts Prioritäten?
**S:** Manche sind zeitkritisch, etwa der Timer oder die Netzwerkkarte, deren Daten sonst verloren gehen. Andere wie die Tastatur können kurz warten. Ein höher priorisierter Interrupt darf einen niedrigeren unterbrechen.

**P:** Und was ist ein Signal?
**S:** Eine asynchrone Benachrichtigung an einen Prozess, quasi ein Software-Interrupt. Es kommt vom Kern (SIGSEGV, SIGCHLD), vom Terminal (Strg-C ist SIGINT) oder von anderen Prozessen mit kill. Der Prozess kann die Standardaktion ausführen lassen, das Signal ignorieren oder einen eigenen Handler installieren. SIGKILL und SIGSTOP lassen sich nicht abfangen.

**P:** Wann schaltet das System zwischen Prozessen um?
**S:** Wenn die Zeitscheibe abläuft, wenn der Prozess blockiert oder endet, oder wenn ein Prozess mit höherer Priorität bereit wird.

**P:** Wie behandelt ein guter Scheduler rechenintensive und I/O-intensive Prozesse?
**S:** I/O-intensive Prozesse werden bevorzugt. Sie rechnen nur kurz und blockieren dann wieder, so bleiben Antwortzeiten kurz und die Geräte ausgelastet. Rechenintensive bekommen niedrigere Priorität. In Unix passiert das automatisch: Die Priorität verschlechtert sich mit verbrauchter CPU-Zeit, und dieses Konto wird regelmäßig abgebaut.

**P:** Sie haben mehrere Threads einen Zähler erhöhen lassen. Was war da das Problem?
**S:** Der Zähler war eine globale Variable, die alle Threads teilen. Prüfen und Erhöhen sind nicht unteilbar, deshalb kamen doppelte oder fehlende Werte heraus.

**P:** Und wie schützt man das richtig?
**S:** Lock vor der Prüfung, also vor dem Lesen des Zählers, und unlock erst, nachdem er erhöht ist. Den Wert kopiert man in eine lokale Variable, damit die Ausgabe außerhalb des Locks stattfinden kann. Ein lock direkt gefolgt von unlock schützt gar nichts.
[UEB08-Fehler, eigenen Fehler offen ansprechen wirkt gut.]

**P:** Wie könnte man so ein Lock implementieren?
**S:** Naiv mit einer Variablen key: while(key); key = true. Das funktioniert nicht, weil zwischen Prüfen und Setzen umgeschaltet werden kann. Man braucht eine unteilbare Operation wie test_and_set oder exchange, die Lesen und Setzen in einem Schritt erledigt.

**P:** Nach welchen Kriterien bewertet man Locking-Algorithmen?
**S:** Gegenseitiger Ausschluss, keine Verklemmung, kein After-you-after-you, kein Verhungern, und wer nicht in den Abschnitt will, darf andere nicht behindern.

**P:** Was ist der Nachteil von so einem Spinlock?
**S:** Aktives Warten verbraucht CPU-Zeit. Auf einem Einprozessor ist es sinnlos, weil der Lock-Besitzer währenddessen nicht laufen kann. Alternativ blockierendes Warten mit sleep und wakeup.

**P:** *[Zeigt Petrinetz mit zwei Prozesszyklen und einer Stelle in der Mitte]* Was sehen Sie hier?
**S:** Ein Petrinetz. Kreise sind Stellen, also Zustände oder Bedingungen, Balken sind Transitionen, also Ereignisse, und die Punkte sind Marken. Eine Transition kann schalten, wenn alle Eingangsstellen eine Marke haben. Dann nimmt sie aus jeder Eingangsstelle eine und legt in jede Ausgangsstelle eine. Hier sind zwei Prozesse modelliert, die jeweils einen kritischen Abschnitt betreten wollen.

**P:** Wie ist gewährleistet, dass nur einer drin ist?
**S:** Die mittlere Stelle hat genau eine Marke, und beide lock-Transitionen brauchen sie. Schaltet lock 1, ist die Marke weg, lock 2 ist nicht mehr aktiviert, bis unlock 1 die Marke zurücklegt. Die Summe der Marken in „frei“, „krit 1“ und „krit 2“ ist immer 1.

**P:** Was heißt es, wenn ein Petrinetz todesgefährdet ist?
**S:** Dass eine Markierung erreichbar ist, in der keine Transition mehr schalten kann, also eine Verklemmung. Lebendig heißt, jede Transition kann von jeder erreichbaren Markierung aus irgendwann wieder schalten.

**P:** Zum Schluss: Was ist der Unterschied zwischen einer SSD und einer Festplatte?
**S:** Die Festplatte hat rotierende Scheiben und einen Schreib-/Lesearm. Die Zugriffszeit wird von Positionierzeit und Rotationsverzögerung dominiert, deshalb ist sequentieller Zugriff viel schneller als wahlfreier. Das Betriebssystem optimiert darauf, z. B. mit dem Fahrstuhlalgorithmus oder dem Fast File System. Die SSD hat keine Mechanik, wahlfreier Zugriff ist fast so schnell wie sequentieller. Dafür kann Flash nur blockweise gelöscht werden und hat begrenzte Schreibzyklen, deshalb macht der Controller Wear Leveling.

**P:** Und wozu überhaupt eine Speicherhierarchie?
**S:** Wegen der Lokalität: Programme greifen zeitlich und räumlich gehäuft auf dieselben Bereiche zu. Daher reicht es, einen kleinen Teil in schnellem, teurem Speicher zu halten: Register, Cache, Hauptspeicher, und darunter SSD bzw. Platte.

**P:** Danke, das war's.

---
## Tipps fürs echte Gespräch
- Bei Unsicherheit laut denken und am eigenen Beispiel argumentieren (eure Shell, zaehlen.cc, sigserver). Prüfer bewerten das Verständnis, nicht auswendig gelernte Sätze.
- Nach Skizzen fragen ist normal: Zustandsdiagramm, Adressumsetzung, E/V-Code, Petrinetz sollten in 1 Minute auf dem Papier stehen.
- Eigene Fehler aus den Übungen offen ansprechen und die richtige Lösung nennen.
