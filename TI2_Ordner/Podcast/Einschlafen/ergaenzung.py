import sys,os
d=sys.argv[1]
INS={
"Kopiert wird übrigens geschickt":[
"Schauen wir uns die Prozesserzeugung noch genauer an, Schritt für Schritt.",
"Was passiert im Kern bei fork? Der Kern legt einen neuen Eintrag in der Prozesstabelle an, also eine neue Proc-Struktur, und vergibt eine neue PID. Der neue Prozess ist zuerst im Zustand SIDL, er wird gerade erzeugt. Als Vaterprozess, also als PPID, wird der aufrufende Prozess eingetragen.",
"Dann bekommt das Kind eine Kopie des Adressraums: Code, Daten, Heap und Stack. Dank Copy-on-Write zeigen die Seitentabellen von Vater und Kind zuerst auf dieselben Page Frames, und diese werden schreibgeschützt markiert. Erst wenn einer von beiden schreibt, gibt es einen Trap, und der Kern kopiert genau diese eine Seite. So ist fork schnell, auch bei großen Prozessen.",
"Außerdem bekommt das Kind eine Kopie der Deskriptortabelle. Vater und Kind haben danach dieselben Dateien offen, und sie teilen sich sogar die Position in der Datei. Auch die Register werden kopiert, also auch der Befehlszähler. Deshalb machen beide Prozesse an genau derselben Stelle weiter: direkt nach dem fork.",
"Dann wird das Kind bereit, also SRUN, und kommt in die Run-Queue. Ab jetzt entscheidet der Scheduler, ob zuerst der Vater oder das Kind läuft.",
"Und deshalb kehrt fork zweimal zurück, einmal in jedem Prozess. Der einzige Unterschied ist der Rückgabewert. Im Programm fragt man ihn ab. Ist er null, bin ich das Kind. Ist er größer als null, bin ich der Vater, und der Wert ist die PID meines Kindes. Ist er minus eins, hat fork nicht geklappt, zum Beispiel weil die Prozesstabelle voll ist.",
"Was passiert bei exec? Der Kern öffnet die Programmdatei, wirft den alten Adressraum weg und baut einen neuen auf: Der Code und die Daten kommen aus der Programmdatei, dazu ein neuer Heap und ein neuer Stack, auf dem die Argumente und die Umgebungsvariablen liegen. Der Befehlszähler wird auf den Startpunkt des neuen Programms gesetzt.",
"Was bleibt bei exec gleich? Es ist derselbe Prozess. Die PID bleibt, der Vater bleibt, und die offenen Dateien bleiben. Genau deshalb funktioniert die Umlenkung, die das Kind vorher eingerichtet hat. Eigene Signal-Handler werden dagegen zurückgesetzt, denn der Code, auf den sie zeigten, existiert nicht mehr.",
"Und das Ende: Ruft ein Prozess exit auf, oder wird er durch ein Signal beendet, gibt der Kern fast alles frei: den Adressraum, die offenen Dateien, die User-Struktur. Übrig bleibt nur die Proc-Struktur mit dem Exit-Status. Der Prozess ist jetzt ein Zombie, im Zustand SZOMB, und der Vater bekommt SIGCHLD.",
"Ruft der Vater wait auf, gibt es zwei Fälle. Ist schon ein Kind beendet, bekommt er sofort dessen PID und Exit-Status, und der Kern entfernt den Zombie endgültig aus der Prozesstabelle. Läuft das Kind noch, blockiert der Vater, er schläft, bis ein Kind endet. Dann wird er geweckt.",
"Der ganze Lebenslauf eines Prozesses also noch einmal: fork, der Prozess wird erzeugt und ist bereit. exec, er bekommt ein neues Programm. Er läuft, ist mal bereit, mal blockiert. Dann exit, er wird zum Zombie. Und mit dem wait des Vaters verschwindet er ganz."],
"Dafür hat Flash eigene Eigenheiten.":[
"Schauen wir uns genauer an, wie eine SSD von innen funktioniert.",
"Eine Flash-Zelle ist ein Transistor mit einem zusätzlichen, rundum isolierten Gate, dem Floating Gate. Darin kann man elektrische Ladung einsperren. Ob dort Ladung sitzt oder nicht, bestimmt, ob die Zelle eine Null oder eine Eins speichert. Die Ladung bleibt auch ohne Strom erhalten. Deshalb ist Flash nichtflüchtig, genau wie eine Festplatte.",
"Viele Zellen zusammen bilden eine Page, typischerweise einige Kilobyte groß. Die Page ist die Einheit zum Lesen und zum Schreiben. Viele Pages zusammen, zum Beispiel einige hundert, bilden einen Erase-Block. Der Erase-Block ist die Einheit zum Löschen.",
"Und hier liegt die Eigenheit. Schreiben kann man nur in eine gelöschte, also leere Page. Eine Page, in der schon Daten stehen, kann man nicht einfach überschreiben. Man müsste erst löschen. Löschen geht aber nur für den ganzen Erase-Block auf einmal, und es ist langsam.",
"Was passiert also, wenn das Betriebssystem einen Block ändern will? Die SSD schreibt die neue Version in eine andere, leere Page. Die alte Page wird nur als ungültig markiert. Das nennt man Out-of-Place-Write, also Schreiben an einer anderen Stelle.",
"Damit das Betriebssystem davon nichts merkt, gibt es im Controller die FTL, die Flash Translation Layer. Sie führt eine Tabelle, die logische Blocknummern, also die, die das Betriebssystem sieht, auf physische Pages im Flash abbildet. Das ist ganz ähnlich wie eine Seitentabelle beim Paging. Bei jedem Schreiben wird nur der Eintrag in dieser Tabelle umgebogen.",
"Mit der Zeit sammeln sich ungültige Pages an. Dann räumt der Controller auf, das nennt man Garbage Collection. Er sucht sich einen Erase-Block mit vielen ungültigen Pages, kopiert die noch gültigen Pages in einen anderen Block, und löscht dann den ganzen alten Block. Danach ist er wieder leer und beschreibbar.",
"Dabei wird mehr geschrieben, als das Betriebssystem eigentlich verlangt hat, weil gültige Pages umkopiert werden. Das nennt man Schreibverstärkung. Damit die Garbage Collection immer genug Platz hat, hält die SSD intern Reserve-Blöcke vor, die man nicht sieht.",
"Und genau hier hilft TRIM. Löscht das Betriebssystem eine Datei, weiß die SSD davon normalerweise nichts. Für sie sind die Pages noch gültig, und sie würde sie beim Aufräumen sinnlos umkopieren. Mit dem Befehl TRIM sagt das Betriebssystem der SSD, welche Blöcke frei sind. Dann kann die SSD diese Pages als ungültig markieren.",
"Und schließlich der Verschleiß. Jedes Löschen strapaziert die Isolierschicht um das Floating Gate ein wenig. Nach einigen tausend Lösch-Zyklen wird eine Zelle unzuverlässig. Würde man immer dieselben Blöcke beschreiben, wären die schnell kaputt. Deshalb verteilt der Controller die Schreibzugriffe gleichmäßig über alle Blöcke. Das heißt Wear Leveling. Weil die FTL ohnehin frei entscheiden kann, wohin geschrieben wird, ist das leicht möglich.",
"Und warum ist eine SSD so schnell? Es gibt keine Mechanik, also keine Positionierzeit und keine Rotationsverzögerung. Ein Lesezugriff dauert nur Mikrosekunden statt Millisekunden. Und der Controller kann auf mehrere Flash-Chips parallel zugreifen. Deshalb ist wahlfreier Zugriff fast so schnell wie sequentieller."],
"Was hat ein Semaphor mehr als ein blockierendes Lock?":[
"Schauen wir genauer hinein, wie ein Semaphor funktioniert.",
"Ein Semaphor besteht aus zwei Teilen: einer Zählvariable und einer Warteschlange für blockierte Prozesse.",
"P läuft so ab. Ist der Zähler größer als null, wird er um eins erniedrigt, und der Prozess läuft einfach weiter. Ist der Zähler null, wird der Prozess in die Warteschlange gestellt und blockiert. Er schläft, bis ihn jemand weckt.",
"V läuft so ab. Wartet jemand in der Warteschlange, wird der erste Wartende geweckt und darf weiterlaufen. Wartet niemand, wird der Zähler um eins erhöht. Damit merkt sich der Semaphor das V für später.",
"Man kann sich den Zähler wie Eintrittskarten vorstellen. Der Startwert ist die Anzahl der Karten. P heißt: Nimm eine Karte. Gibt es keine mehr, stell dich in die Schlange. V heißt: Gib eine Karte zurück. Steht jemand in der Schlange, bekommt er sie direkt.",
"Wichtig ist: P und V selbst sind unteilbar. Prüfen des Zählers, Ändern und Einschlafen dürfen nicht unterbrochen werden. Sonst gäbe es dieselbe Race Condition wie bei count plus plus, oder ein Lost Wakeup. Deshalb implementiert der Kern P und V mit einem Spinlock und sleepl.",
"Und ein Unterschied zum Mutex: Beim Mutex gibt derjenige frei, der gesperrt hat. Beim Semaphor darf V auch ein anderer Prozess aufrufen als der, der P aufgerufen hat. Genau das braucht man für die einseitige Synchronisation. Der Erzeuger ruft V auf, der Verbraucher P."],
"Und die Reihenfolge ist wichtig. Erst leer punkt P":[
"Spielen wir das einmal ganz langsam durch, mit einem Puffer mit zwei Plätzen. Am Anfang ist voll null, leer zwei, mutex eins.",
"Der Verbraucher kommt zuerst. Er macht voll punkt P. voll ist null, also blockiert er. Richtig so, denn es gibt noch nichts zu entnehmen.",
"Jetzt kommt der Erzeuger. Er macht leer punkt P, leer wird eins. Dann mutex punkt P, mutex wird null. Er legt ein Element ab. Dann mutex punkt V, mutex wird wieder eins. Dann voll punkt V. Weil der Verbraucher in der Warteschlange von voll wartet, wird er geweckt, und voll bleibt null.",
"Der Verbraucher läuft weiter. mutex punkt P, er entnimmt das Element, mutex punkt V. Dann leer punkt V, leer wird wieder zwei. Ein Platz ist frei geworden.",
"Und wenn der Erzeuger schneller ist? Dann legt er zwei Elemente ab. leer ist danach null, voll ist zwei. Beim dritten Mal blockiert er bei leer punkt P. Erst wenn der Verbraucher etwas entnimmt und leer punkt V macht, darf er weiter.",
"Man sieht: voll plus leer ergibt immer N, wenn gerade niemand mittendrin ist. voll zählt die belegten Plätze, leer die freien. Und mutex sorgt dafür, dass immer nur einer am Puffer selbst arbeitet."],
}
done=0
for i in (1,2,3):
    f=os.path.join(d,f'teil{i}.txt')
    ps=open(f,encoding='utf-8').read().replace('\r\n','\n').split('\n\n')
    new=[]
    for p in ps:
        new.append(p)
        for a,add in INS.items():
            if p.strip().startswith(a) and add[0] not in ps:
                new+=add; done+=1
    open(f,'w',encoding='utf-8').write('\n\n'.join(new).rstrip('\n')+'\n')
print('eingefügt:',done,'von',len(INS))
