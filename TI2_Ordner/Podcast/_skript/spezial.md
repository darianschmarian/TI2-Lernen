Diese Folge ist anders als die anderen. Hier geht es nur um die Themen, die laut Prüfungsberichten wirklich drankommen. Und zwar so, wie du sie im Fachgespräch sagen würdest: erst die Kernantwort, dann die Vertiefung, dann die typischen Nachfragen des Prüfers. Hör sie dir am besten mehrmals an und sprich die Antworten laut mit.

Ein Tipp vorweg: Kündige deine Antwort mit einer Struktur an, zum Beispiel: „Da gibt es zwei Seiten, erstens, zweitens.“ Das wirkt souverän und gibt dir Zeit. Frag ruhig: „Darf ich das kurz skizzieren?“ Und benutze die Begriffe exakt: Page ist nicht Page Frame, Mutex ist nicht Semaphor, Trap ist nicht Interrupt.

## Thema 1: Was ist ein Prozess?

Ein Prozess ist ein Programm in Ausführung, das vom Betriebssystem verwaltet wird. Das Programm ist nur die passive Datei auf der Platte, der Prozess ist die laufende Instanz davon. Dasselbe Programm kann deshalb mehrfach als Prozess laufen, zum Beispiel zwei Shells.

Zu einem Prozess gehören vier Dinge. Erstens ein eigener virtueller Adressraum mit Textsegment, also dem Code, mit Datensegment, Heap und Stack. Jeder Prozess glaubt, den ganzen Adressraum für sich allein zu haben. Zweitens der Ausführungszustand, also Register und Befehlszähler. Drittens die Verwaltungsdaten im Kern. Und viertens Betriebsmittel wie offene Dateien und Pipes.

Die Verwaltungsdaten sind in Unix zweigeteilt. Die Proc-Struktur, also der Eintrag in der Prozesstabelle, ist immer im Hauptspeicher. Darin stehen PID, Zustand, Priorität, der Vaterprozess und der Wartekanal. Die User Area kann mit ausgelagert werden. Darin stehen die Deskriptortabelle der offenen Dateien, das aktuelle Verzeichnis, die gesicherten Register und die Signal-Handler. Warum diese Teilung? Die Proc-Infos braucht der Kern auch dann, wenn der Prozess gar nicht läuft, zum Beispiel zum Aufwecken oder um ein Signal zuzustellen. Die User-Infos braucht man nur, wenn der Prozess selbst läuft.

Prozesse sind voneinander isoliert. Jeder hat seinen eigenen Adressraum, einer kann den Speicher des anderen nicht kaputtmachen. Und das Betriebssystem vermittelt jeden Zugriff auf Betriebsmittel über Systemaufrufe. Der Prozess ist also genau die Abstraktion, die das Betriebssystem bereitstellt: Jeder glaubt, er hätte CPU und Speicher für sich allein.

Typische Nachfrage: Was ist der Unterschied zum Thread? Threads sind Ausführungsstränge innerhalb eines Prozesses. Sie teilen sich Adressraum und offene Dateien, haben aber jeder einen eigenen Stack, eigene Register und einen eigenen Befehlszähler. Ein Thread-Wechsel ist billiger als ein Prozesswechsel, aber gemeinsame Daten brauchen Synchronisation.

## Thema 2: Prozesszustände und wer entscheidet

Ein Prozess ist im Wesentlichen entweder laufend, bereit oder blockiert. Bereit heißt, er könnte rechnen, wartet aber auf die CPU. Blockiert heißt, er wartet auf ein Ereignis, zum Beispiel auf Ein- und Ausgabe.

Im Unix-Modell der Vorlesung ist das feiner. Created: gerade durch fork entstanden. Ready to run: lauffähig, steht in der Run Queue. Kernel running: läuft und führt Kern-Code aus, also einen Systemaufruf, einen Trap oder einen Interrupt-Handler. User running: läuft und führt eigenen Programmcode aus. Asleep: wartet auf ein Ereignis und steht in der Sleep Queue. Stopped: angehalten durch das Signal SIGSTOP, zum Beispiel mit Steuerung Z, weiter mit SIGCONT. Und Zombie: beendet, aber der Exit-Status wurde vom Vater noch nicht abgeholt.

Die Übergänge solltest du erklären können. Von user running nach kernel running kommt man durch einen Systemaufruf oder Trap, den der Prozess selbst auslöst, oder durch einen Interrupt von außen, zum Beispiel vom Clock. Von kernel running nach asleep: Der Prozess muss warten und ruft kernintern sleep auf ein Ereignis auf. Von asleep nach ready to run: Das Ereignis tritt ein, oft in einem Interrupt-Handler erkannt, und wakeup holt alle Prozesse, die auf genau diesem Ereignis schlafen, in die Run Queue. Wichtig: Ein blockierter Prozess geht nie direkt nach running, sondern immer erst nach ready. Wer läuft, entscheidet weiterhin der Scheduler.

Die wichtigste Nachfrage kam bei beiden Kommilitonen dran: Wie kommt ein Prozess von ready to run nach running, und wer entscheidet das? Die Antwort: Alle lauffähigen Prozesse stehen in der Run Queue. Der Scheduler entscheidet anhand der Priorität, wer als Nächstes die CPU bekommt. Jeder Prozess bekommt eine Zeitscheibe von einigen Clock Ticks, Größenordnung zehn bis hundert Millisekunden. Bei jedem Clock-Interrupt prüft der Kern, ob die Zeitscheibe abgelaufen ist. Wenn ja, werden die Prioritäten neu berechnet. Hat jetzt ein anderer Prozess eine bessere Priorität, wird ein Flag gesetzt, runrun. Kurz vor dem Rücksprung in den User-Mode prüft der Prozess dieses Flag und gibt die CPU ab, das ist die Preemption, mit qswitch. Er bleibt ready to run, und der ausgewählte Prozess wird per resume fortgesetzt, also Kontext sichern und wiederherstellen. Ein Prozess kann die CPU auch früher abgeben, wenn er warten muss. Dann geht er mit sleep nach asleep statt nach ready.

Wichtig ist auch: Prozessumschaltung bedeutet immer, dass Betriebssystem-Code im Kernel-Mode aktiviert wird.

Typische Nachfrage: Warum gibt es überhaupt den Zustand blockiert? Damit ein Prozess, der auf die Platte wartet, die CPU nicht verschwendet. Ein Plattenzugriff dauert Millisekunden, das sind Millionen Befehle. Der Prozess legt sich schlafen, und ein anderer darf rechnen. Genau deshalb lohnt sich Mehrprogrammbetrieb.

Weitere Nachfrage: Wie behandelt der Scheduler rechenintensive und E-A-intensive Prozesse? E-A-intensive Prozesse bekommen höhere Priorität. Sie rechnen nur kurz und blockieren dann wieder. So bleiben die Geräte ausgelastet, und interaktive Programme reagieren schnell. Rechenintensive Prozesse verlieren mit verbrauchter CPU-Zeit an Priorität.

Und: Wie sind die Queues organisiert? Die Run Queue ist nach Priorität aufgeteilt, damit man schnell den besten Prozess findet. Die Sleep Queue ist eine Hashtabelle über den Wartekanal, damit wakeup schnell alle findet, die auf genau dieses Ereignis warten.

## Thema 3: Wie entsteht ein Prozess? fork, exec, wait

Mit fork kopiert sich der Prozess selbst, danach gibt es Vater und Kind. Das Kind ruft dann exec auf und ersetzt sein Programm durch ein neues. Der Vater wartet mit wait auf das Ende des Kindes.

Die Details: fork gibt im Kind null zurück und im Vater die PID des Kindes. So wissen beide, wer sie sind. Kopiert wird per Copy-on-Write: Die Seiten werden erst bei einem Schreibzugriff wirklich kopiert. exec kehrt bei Erfolg nie zurück, denn der aufrufende Code existiert danach nicht mehr. Kommt exec zurück, ist ein Fehler passiert.

Warum zwei Aufrufe statt einem? Zwischen fork und exec kann das Kind seine Umgebung einrichten, zum Beispiel Dateideskriptoren umbiegen. So funktionieren Umlenkungen in eine Datei und Pipes in der Shell.

Zum Ende eines Prozesses: Das Kind ruft exit auf und wird zum Zombie. Sein Exit-Status liegt noch in der Proc-Struktur, bis der Vater wait aufruft. Der Vater erfährt vom Ende über das Signal SIGCHLD. Stirbt der Vater vorher, wird das Kind zur Waise und von init mit der PID eins adoptiert, und init ruft wait auf.

Typische Nachfrage: Warum ist pthread create anders als fork? Ein Thread bekommt keinen neuen Adressraum, sondern startet eine Funktion im selben Adressraum. Es wird nichts kopiert.

## Thema 4: Paging und Adressberechnung

Beim Paging wird der virtuelle Adressraum in gleich große Pages, also Seiten, geteilt und der physische Hauptspeicher in gleich große Page Frames, also Kacheln. Die Page Table bildet jede Page auf einen Page Frame ab. So kann ein Prozess verstreut im Speicher liegen und muss nur teilweise geladen sein.

Achte auf die Begriffe, darauf wurde im Übungsfeedback hingewiesen: Page ist virtuell, die Sicht des Prozesses. Page Frame ist physisch, der echte Hauptspeicher.

Jetzt die Adressumsetzung. Die Seitengröße ist eine Zweierpotenz, zwei hoch p, zum Beispiel vier Kilobyte, also p gleich zwölf. Eine virtuelle Adresse besteht dann aus der Seitennummer in den oberen Bits und dem Offset in den unteren p Bits. Die Seitennummer ist der Index in die prozesseigene Page Table. Der Dozent betont: Die Nummer der Page steht nicht im Eintrag, sie ist der Index. Im Page Table Entry stehen die Page-Frame-Nummer, das Present-Bit, Schutzbits für Lesen und Schreiben, das Modified-Bit, auch Dirty-Bit genannt, und das Referenced-Bit. Die physische Adresse ist dann einfach die Page-Frame-Nummer, hinten angehängt der unveränderte Offset.

Ein Rechenbeispiel aus der Vorlesung mit je drei Bit: Die virtuelle Adresse ist eins null null, null eins eins. Die Seitennummer ist also eins null null, das ist vier. Der Eintrag vier der Page Table sagt: Frame eins. Die physische Adresse ist dann null null eins, null eins eins. Der Offset bleibt gleich.

Ein zweites Beispiel mit Hexadezimalzahlen: Seitengröße vier Kilobyte, das ist hexadezimal eins null null null. Die virtuelle Adresse ist hexadezimal drei A sieben F. Geteilt durch die Seitengröße ergibt das Page drei, der Rest ist der Offset A sieben F. Die Page Table sagt: Page drei liegt in Frame sieben. Die physische Adresse ist also sieben A sieben F. Wichtig: Die Seitennummer ist die Adresse geteilt durch die Seitengröße, nicht durch irgendetwas anderes.

Die Umsetzung macht die MMU in Hardware, weil sie bei jedem Sprung und jedem Datenzugriff passieren muss. Damit das schnell geht, gibt es den TLB, einen Assoziativspeicher, der die zuletzt benutzten Tabelleneinträge enthält und alle gleichzeitig durchsucht.

Die Vorteile von Paging: keine externe Fragmentierung, weil jeder freie Frame passt. Nur interne Fragmentierung, weil die letzte Seite nicht ganz voll ist. Der Prozess muss nicht komplett im Hauptspeicher sein. Schutz pro Seite ist möglich. Und Prozesse können Seiten teilen, indem ihre Page Tables auf denselben Frame zeigen, zum Beispiel für gemeinsamen Code.

Typische Nachfrage: Paging gegenüber Segmentierung? Segmentierung teilt den Adressraum in logische, unterschiedlich große Teile wie Text, Daten und Stack, jeweils mit Basis und Länge. Das passt zur Programmstruktur, führt aber zu externer Fragmentierung.

## Thema 5: Was passiert bei einem Page Fault?

Ein Page Fault entsteht, wenn ein Prozess auf eine Page zugreift, die gerade nicht im Hauptspeicher liegt, also das Present-Bit null ist. Den Ablauf solltest du flüssig in sechs Schritten erzählen können.

Erstens: Die MMU findet Present gleich null und löst einen Trap aus. Das Betriebssystem, genauer der Trap-Handler im Kern, wird aktiviert. Der Trap ist synchron, er wird vom Befehl selbst ausgelöst.

Zweitens: Der Kern prüft, ob der Zugriff überhaupt erlaubt ist. Gehört die Adresse gar nicht zum Adressraum, gibt es das Signal SIGSEGV, einen Segmentation Fault.

Drittens: Der Kern sucht einen freien Page Frame. Ist keiner frei, wählt die Verdrängungsstrategie einen Frame aus. Ist dessen Seite modifiziert, also das Dirty-Bit gesetzt, muss sie erst auf die Platte zurückgeschrieben werden.

Viertens: Die Seite wird von der Platte geladen. Währenddessen schläft der Prozess, er ist blockiert, und ein anderer darf rechnen.

Fünftens: Die Page Table wird aktualisiert, Frame-Nummer eintragen, Present gleich eins. Nach dem Aufwecken wird erneut geprüft, ob die Seite wirklich da ist, denn in der Zwischenzeit könnte ein anderer Prozess den Frame schon wieder belegt haben.

Sechstens: Der unterbrochene Befehl wird wiederholt, und jetzt klappt die Umsetzung.

Merke dir die zwei Ebenen: Die Adressumrechnung macht die Hardware, also die MMU, schnell und bei jedem Zugriff. Die Page-Fault-Behandlung macht die Software, also das Betriebssystem. Sie ist langsam und soll dank Lokalität selten sein.

Typische Nachfrage: Ist ein Page Fault ein Fehler? Nein. Er ist kein Programmfehler, sondern der normale Mechanismus beim virtuellen Speicher, das sogenannte Demand Paging. Seiten werden erst geladen, wenn sie gebraucht werden. Ein echter Fehler ist nur ein Zugriff auf eine Adresse, die gar nicht zum Adressraum gehört.

Weitere Nachfrage: Wer setzt R- und M-Bit? Die Hardware, also die MMU, bei jedem Zugriff beziehungsweise bei jedem Schreibzugriff. Das Betriebssystem löscht das R-Bit periodisch.

Und: Was ist Thrashing? Zu viele Prozesse für zu wenig Hauptspeicher. Ständig gibt es Page Faults, und die CPU wartet nur noch auf die Platte. Das Gegenmittel ist Swapping, also ganze Prozesse auszulagern, damit der Rest genug Frames hat. Dazu passt der Satz des Dozenten: Das Working Set eines Prozesses soll immer im Hauptspeicher sein.

## Thema 6: Seitenverdrängung mit dem Clock-Algorithmus

Optimal wäre es, die Seite zu verdrängen, die am längsten nicht mehr gebraucht wird. Dafür müsste man aber die Zukunft kennen, deshalb dient das nur als Vergleichsmaßstab. In der Praxis nähert man LRU an, also Least Recently Used.

Kurz die Verfahren: FIFO wirft die älteste Seite raus. Das ist einfach, trifft aber auch oft gebrauchte Seiten. LFU wirft die am seltensten benutzte raus, dabei bleiben früher beliebte Seiten ewig drin. LRU wirft die am längsten unbenutzte raus. Das ist gut, aber exakt zu teuer. NRU teilt die Seiten nach R- und M-Bit in Klassen ein.

Der Clock-Algorithmus funktioniert so: Ein Zeiger läuft im Kreis über die Page Frames. Steht beim Frame das R-Bit auf eins, setzt er es auf null und geht weiter, die Seite bekommt also eine zweite Chance. Steht es auf null, wurde die Seite seit dem letzten Besuch nicht benutzt, und der Frame wird freigegeben. Wichtig, das wurde in der Übung angemerkt: Der Frame kommt nur in die Freiliste, die Daten bleiben erhalten. Greift der Prozess vorher wieder darauf zu, wird die Seite ohne Plattenzugriff zurückgeholt, das heißt Reclaim.

Zur Umlaufzeit: Ist sie zu groß, haben bis zum nächsten Besuch alle Seiten R gleich eins, und man kann nicht mehr unterscheiden. Das ist dann ungefähr FIFO. Ist sie zu klein, verlieren Seiten ihr R-Bit, bevor sie wieder benutzt werden, und es wird zu viel verdrängt. Deshalb gibt es die Variante mit zwei Zeigern: Der vordere löscht R, der hintere folgt in festem Abstand und gibt frei, wo R noch null ist. Der Abstand bestimmt, wie viel Zeit eine Seite hat, sich als benutzt zu melden, unabhängig von der Speichergröße.

Typische Nachfrage: Läuft der Zeiger nur bei Page Faults? Nein, der Page-Daemon läuft auch vorher, damit immer eine Reserve an freien Frames da ist.

## Thema 7: SSD gegenüber Festplatte

Eine Festplatte hat rotierende Scheiben und einen beweglichen Arm mit dem Schreib-Lese-Kopf. Die Zugriffszeit setzt sich zusammen aus Positionierzeit, Rotationsverzögerung und Übertragungszeit, und sie wird von den ersten beiden dominiert. Größenordnung: etwa zehn Millisekunden pro Block. Deshalb ist sequentieller Zugriff viel schneller als wahlfreier. Die Platte ist in Spuren, Sektoren und Zylinder eingeteilt.

Das Betriebssystem optimiert deshalb für die Platte. Der Fahrstuhlalgorithmus lässt den Arm in eine Richtung fahren und alle Aufträge auf dem Weg bedienen, dann zurück. Anders als bei „kürzeste Suchzeit zuerst“ verhungert so kein Auftrag. Und das Fast File System legt mit Zylindergruppen Inode, Daten und Verzeichnis nah beieinander.

Eine SSD ist Flash-Speicher ohne Mechanik. Wahlfreier Zugriff ist fast so schnell wie sequentieller, unter einer Millisekunde. Aber es gibt drei Besonderheiten. Erstens: Man kann nur in leere Pages schreiben und nur in großen Erase-Blöcken löschen. Deshalb schreibt der Controller Änderungen woanders hin und räumt später auf. Der Flash Translation Layer bildet logische auf physische Blöcke ab. Zweitens: Jede Zelle verträgt nur begrenzt viele Schreibzyklen. Mit Wear Leveling werden die Schreibzugriffe gleichmäßig auf alle Zellen verteilt. Drittens: Mit TRIM sagt das Betriebssystem der SSD, welche Blöcke frei sind.

Die Folge fürs Betriebssystem: Die Platten-Optimierungen wie Fahrstuhl und FFS-Anordnung bringen bei der SSD nichts mehr.

Typische Nachfrage: Programmed I/O gegenüber DMA? Bei Programmed I/O kopiert die CPU jedes Wort selbst. Bei DMA kopiert der Controller direkt in den Speicher und meldet sich per Interrupt, wenn er fertig ist. Die CPU ist in der Zwischenzeit frei.

## Thema 8: Kritischer Abschnitt und was ein Mutex genau tut

Ein kritischer Abschnitt ist ein Codestück, das auf gemeinsame Daten zugreift und in dem sich höchstens ein Prozess oder Thread gleichzeitig befinden darf. Das typische Beispiel ist count plus plus auf einer globalen Variable. Das sind drei Maschinenbefehle: Laden, Addieren, Speichern. Wird dazwischen umgeschaltet, laden beide den Wert fünf, beide rechnen sechs, beide speichern sechs. Erwartet war sieben. Das ist eine Race Condition, das Ergebnis hängt von der zufälligen Verschränkung ab.

Wichtig: Kritisch ist das Prüfen und Ändern zusammen, also alles vom Lesen bis zur letzten Nutzung des gelesenen Werts. Was als kritisch gilt, muss vollständig zwischen lock und unlock stehen.

Jetzt der Mutex, daran ist laut Bericht ein Kommilitone durchgefallen. Also genau zuhören. Ein Mutex ist eine Sperrvariable mit den Operationen lock und unlock. Bei lock wird in einem einzigen unteilbaren Schritt geprüft, ob er frei ist, und er wird belegt. Ist er schon belegt, muss der Thread warten, bis der Besitzer unlock aufruft. Dadurch ist immer höchstens ein Thread zwischen lock und unlock.

Dazu vier Sätze, die den Unterschied machen. Erstens: Warum unteilbar? Mit einer normalen booleschen Variable könnten beide prüfen, beide sehen „frei“, und beide gehen rein. Prüfen und Setzen müssen ein Schritt sein. Zweitens: Wer sorgt dafür? Die Hardware, mit einem atomaren Befehl wie test and set oder exchange. Er liest den alten Wert und schreibt „belegt“ in einem einzigen Speicherzugriff. Drittens: Wie wird gewartet? Entweder aktiv, als Spinlock, der in einer Schleife ständig abfragt. Das verschwendet CPU und lohnt sich nur bei sehr kurzen Abschnitten auf Mehrprozessoren. Oder blockierend: Der Thread schläft in einer Warteschlange, und unlock weckt ihn auf. Viertens: Was schützt der Mutex? Nichts automatisch. Der Mutex weiß nicht, welche Variable er schützt. Es funktioniert nur, weil sich alle Threads daran halten, vor jedem Zugriff lock aufzurufen.

Dazu drei Regeln des Dozenten: Alles Kritische muss vollständig zwischen lock und unlock stehen. Das Mutex-Objekt muss global sein, also für alle Beteiligten dasselbe. Und auch wenn eine Bedingung nicht erfüllt ist, muss der kritische Abschnitt wieder verlassen werden, also unlock aufgerufen werden.

Typische Nachfrage: Warum geht es nicht rein in Software? Solange Prüfen und Setzen getrennte Befehle sind, scheitern die einfachen Versuche aus der Vorlesung. Eine einfache Variable bringt keinen Ausschluss. Die Absicht anmelden führt zur Verklemmung. Die Absicht zurücknehmen führt zum After-you-after-you. Eine feste Priorität führt zum Verhungern. Die Hardware liefert den einen atomaren Befehl, und darauf baut alles andere auf: Mutex, Semaphor und Monitor.

Weitere Nachfrage: Mutex gegenüber Semaphor? Ein Mutex kennt nur frei und belegt, und nur der Besitzer gibt ihn frei. Ein Semaphor ist ein Zähler, jeder darf V aufrufen, und er merkt sich Signale.

## Thema 9: Semaphore und Erzeuger-Verbraucher

Ein Semaphor ist ein Zähler mit Warteschlange und zwei Operationen. P, von passeren, erniedrigt den Zähler und blockiert, wenn er schon null ist. V, von vrijgeven, erhöht ihn und weckt gegebenenfalls einen Wartenden auf. Der Startwert legt fest, wofür man ihn benutzt. Mit eins schützt man einen kritischen Abschnitt, das ist der binäre Semaphor wie ein Mutex. Mit null drückt man eine Reihenfolge aus, also einseitige Synchronisation: Der Abschnitt ist anfangs geschlossen. Mit N verwaltet man N gleichartige Betriebsmittel, zum Beispiel N Pufferplätze.

Ein V verpufft nie, weil es den Zähler erhöht. Deshalb kann ein Semaphor mitzählen, anders als ein Signal auf einer Bedingungsvariable.

Jetzt Erzeuger und Verbraucher mit begrenztem Puffer, das solltest du skizzieren können. Ich brauche drei Semaphore. Mutex mit Startwert eins schützt den eigentlichen Pufferzugriff samt Zähler, das ist der kritische Abschnitt. Platz mit Startwert N zählt die freien Plätze. Produkt mit Startwert null zählt die vorhandenen Elemente.

Der Erzeuger macht: P auf Platz, P auf Mutex, Element ablegen, V auf Mutex, V auf Produkt. Er blockiert also beim P auf Platz, wenn der Puffer voll ist.

Der Verbraucher macht: P auf Produkt, P auf Mutex, Element entnehmen, V auf Mutex, V auf Platz. Er blockiert beim P auf Produkt, wenn der Puffer leer ist.

Die Reihenfolge ist entscheidend: Erst auf Platz beziehungsweise Produkt warten, dann den Mutex nehmen. Umgekehrt würde der Erzeuger mit gehaltenem Mutex auf einen freien Platz warten. Der Verbraucher käme dann nie an den Puffer, um einen Platz frei zu machen, und es gibt eine Verklemmung.

Das Erzeugen und das Verbrauchen selbst liegen außerhalb des Mutex, damit der kritische Abschnitt so kurz wie möglich ist.

Die Variante mit Mutex und Bedingungsvariablen solltest du auch kennen. Der Verbraucher nimmt den Mutex, prüft in einer while-Schleife, ob count gleich null ist, und ruft dann wait auf der Bedingung „nicht leer“ auf. Zwei Dinge sind dabei wichtig. Erstens gibt wait den Mutex beim Einschlafen atomar frei und holt ihn beim Aufwachen wieder. Sonst würde der Wartende den Mutex festhalten, und der andere könnte nie etwas ändern. Zweitens benutzt man while statt if, weil man nach dem Aufwachen die Bedingung erneut prüfen muss. Ein anderer könnte schneller gewesen sein.

Typische Nachfrage: Warum reicht der Mutex allein nicht? Der Mutex sagt nur „einer zur Zeit“, aber nicht „erst wenn etwas da ist“. Ohne Warten müsste der Verbraucher ständig lock, nachschauen, unlock machen, also aktiv warten. Und dabei droht das Lost Wakeup: Prüft der Verbraucher „leer“ und kommt das Signal, bevor er schläft, dann schläft er für immer. Deshalb müssen Prüfen und Einschlafen unteilbar sein.

Weitere Nachfrage: Welche Probleme haben Semaphore? P und V kann man vergessen oder falsch platzieren, und der Compiler merkt nichts. Dijkstras Semaphore sind fair mit einer FIFO-Warteschlange. Das führt aber zu Konvois: Wer gerade freigegeben hat, muss sich hinten anstellen. Unix nimmt deshalb unfaire Semaphore auf Basis von sleep und wakeup. Dort droht die donnernde Herde: Alle werden geweckt, und nur einer kommt rein. Deshalb gibt es später Monitore, bei denen der gegenseitige Ausschluss automatisch passiert.

Und zu den Philosophen: Jedes Stäbchen ist ein Semaphor mit eins. Nehmen alle gleichzeitig ihr linkes Stäbchen, gibt es eine Verklemmung. Die Lösung ist ein Semaphor Stuhl mit Startwert vier: Höchstens vier dürfen gleichzeitig an den Tisch, dann kann immer mindestens einer beide Stäbchen bekommen.

## Thema 10: Petrinetz für den kritischen Abschnitt

Diese Aufgabe kam in der Prüfung dran, also üb sie auch auf Papier. Ein Petrinetz besteht aus Stellen, das sind Kreise für Zustände oder Bedingungen. Aus Transitionen, das sind Balken für Ereignisse oder Aktionen. Aus Kanten, die immer von einer Stelle zu einer Transition oder umgekehrt führen. Und aus Marken, das sind Punkte in den Stellen, die den aktuellen Zustand zeigen.

Die Schaltregel: Eine Transition ist aktiviert, wenn jede Eingangsstelle mindestens eine Marke hat. Beim Schalten nimmt sie aus jeder Eingangsstelle eine Marke und legt in jede Ausgangsstelle eine. Welche aktivierte Transition schaltet, ist nicht festgelegt, das ist Nichtdeterminismus.

Für den kritischen Abschnitt zeichne ich zwei Prozesse, jeder als Kette aus Stellen und Transitionen: vor lock, Transition lock, Stelle „im kritischen Abschnitt“, Transition unlock, und danach wieder zurück nach vor lock. Die Marke in der Kette zeigt, wo der Prozess gerade ist. In der Mitte liegt die gemeinsame Stelle „frei“ mit genau einer Marke. Sie ist Eingangsstelle von beiden lock-Transitionen und Ausgangsstelle von beiden unlock-Transitionen.

Warum funktioniert das? Schaltet lock eins, nimmt es die Marke aus „frei“. Dann hat lock zwei keine Eingangsmarke mehr, ist nicht aktiviert, und Prozess zwei muss warten. Erst unlock eins legt die Marke zurück, danach kann lock zwei schalten. Die Invariante lautet: Die Marken in „frei“ plus die Prozesse im kritischen Abschnitt ergeben immer genau eins. Das Netz ist lebendig, weil die Marke immer zurückkommt, es gibt also keine Verklemmung.

Die Verbindung zum Semaphor: Die Stelle „frei“ ist der Semaphor mit Startwert eins. Die Kante von der Stelle zur Transition entspricht P, die Kante von der Transition zur Stelle entspricht V.

Typische Nachfrage: Was passiert, wenn die mittlere Stelle zwei Marken hätte? Dann könnten beide lock-Transitionen schalten, und beide Prozesse wären gleichzeitig im kritischen Abschnitt. Der gegenseitige Ausschluss wäre weg. Mit zwei Marken beschreibt das Netz beschränkte Nebenläufigkeit, also höchstens zwei gleichzeitig, wie ein Semaphor mit zwei. Mit null Marken könnte nie jemand eintreten, und das Netz wäre sofort tot.

Weitere Nachfrage: Was heißt lebendig und todesgefährdet? Lebendig heißt, es gibt immer mindestens eine Transition, die schalten kann. Todesgefährdet heißt, man kann in eine Markierung geraten, in der keine Transition mehr schalten kann, das ist eine Verklemmung.

Und Erzeuger-Verbraucher als Petrinetz: Eine Stelle „belegt“ mit null Marken zwischen Erzeugen und Verbrauchen, und eine Stelle „frei“ mit N Marken für den beschränkten Puffer. Das entspricht genau den Semaphoren Produkt mit null und Platz mit N.

## Thema 11: Aufbau einer URL und was beim Aufruf passiert

Eine URL besteht aus dem Protokoll, also http oder https, dann dem DNS-Namen des Servers und dann dem lokalen Bezeichner. Der lokale Bezeichner sieht aus wie ein Pfad, muss aber keiner sein, der Server entscheidet, was er damit macht. Optional kommen dazu: ein Port nach einem Doppelpunkt, ein Anker mit einem Rautezeichen für eine Position im Dokument, und Parameter nach einem Fragezeichen für Programm- beziehungsweise Prozeduraufrufe auf dem Server, zum Beispiel eine Bibliotheksanfrage nach „Tanenbaum“.

Die URL ist einer von drei Bausteinen des Webs: URL zur eindeutigen Identifikation, HTML als Auszeichnungssprache für die Dokumente, und HTTP als einfaches Übertragungsprotokoll im Client-Server-Modell zwischen Browser und Webserver.

Die typische Nachfrage: Was passiert, wenn du im Browser eine URL aufrufst? Erstens löst DNS, über UDP, den Namen in eine IP-Adresse auf. Zweitens baut der Browser eine TCP-Verbindung zum Port achtzig auf, bei https zum Port vierhundertdreiundvierzig, und dann kommt zusätzlich ein TLS-Handshake. Drittens schickt er eine HTTP-GET-Anfrage mit dem lokalen Bezeichner. Viertens wird die Nachricht verkapselt: HTTP in TCP, TCP in IP, IP in Ethernet. Router leiten anhand der IP-Zieladresse weiter, mit Longest Prefix Match, und verpacken die Daten für jedes Netz neu. Der Server antwortet mit einem Statuscode und dem Dokument, meist HTML, und der Browser stellt es dar.

## Thema 12: Kurz zur sicheren E-Mail

Man nutzt ein hybrides Verfahren. Die Mail wird mit einem zufälligen symmetrischen Sitzungsschlüssel verschlüsselt, und dieser Schlüssel wird mit dem öffentlichen Schlüssel des Empfängers verschlüsselt. Symmetrisch ist schnell, asymmetrisch löst das Problem des Schlüsselaustauschs.

Für die Echtheit bildet der Absender einen Hash der Mail und signiert ihn mit seinem eigenen privaten Schlüssel. Der Empfänger prüft die Signatur mit dem öffentlichen Schlüssel des Absenders und vergleicht mit seinem eigenen Hash. Stimmt es, ist die Mail unverändert und stammt vom Besitzer des privaten Schlüssels. So erreicht man Vertraulichkeit, Integrität und Authentizität.

Die Faustregel: Verschlüsseln für jemanden geht mit dessen öffentlichem Schlüssel. Signieren geht mit dem eigenen privaten Schlüssel.

Bleibt die Frage: Woher weiß ich, dass ein öffentlicher Schlüssel wirklich zum Empfänger gehört? Dafür gibt es Zertifikate. Eine Zertifizierungsstelle bestätigt mit ihrer Signatur, dass Name und öffentlicher Schlüssel zusammengehören. Der Dozent betont: Immer prüfen, ob das Zertifikat noch gültig ist und ob man der Zertifizierungsstelle vertraut. In der Praxis macht das S/MIME.

## Zum Schluss

Das waren die zwölf Themen, die am häufigsten drankommen. Wenn du die Kernantworten flüssig sagen kannst und bei Prozesszuständen, Paging, Erzeuger-Verbraucher und Petrinetz die Skizze zeichnen kannst, bist du gut vorbereitet. Schau dir die Skizzen im Begleit-PDF an und zeichne sie einmal selbst. Viel Erfolg in der Prüfung!
