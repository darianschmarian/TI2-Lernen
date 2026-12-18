Feedback:
Aufgabe 0: Danke für's Teilnehmen an der Umfrage!


Aufgabe 1: 3,25/4
Wieso teilt ihr die virtuellen Adressen durch 16? -0,25
Eure Dokumentation wäre deutlich besser nachvollziehbar, wenn ihr die Begriffe "Page", "Page Nummer", "Page Frame" und "Page Frame Nummer" verwenden würdet. -0,5


Aufgabe 2: 3,5/5
FIFO, LFU: Gut

CH:
"Bei Zugriff auf eine Seite wird deren R-Bit auf 1 gesetzt. Muss verdrängt werden,
prüft ein rotierender Zeiger die Frames (Ute Bormann, Olaf Bergmann 2025a):"
-> Der Zeiger rotiert auch, wenn gerade nicht verdrängt werden muss, um eine Freispeicherreserve vorzuhalten. Das habt ihr aber auch richtig gemacht.

"R-Bit = 0: Die Seite wird verdrängt. Die neue Seite wird geladen und
der Zeiger rückt vor."
-> Das stimmt nicht. Der Page Frame wird freigegeben, die Daten sind aber noch vorhanden. Dadurch werden Reclaims ermöglicht, bei denen nicht auf den Speicher zugegriffen werden muss. Freigegeben bedeutet nur, dass die Seite ersetzt werden könnte, wenn eine neue geladen werden müsste.

"Verdrängung (z.B. Seite 2 an Pos. 7): Der Speicher ist voll. Der
Zeiger rotiert durch die Frames. Er setzt dabei R-Bits von 1 auf 0 (“Second
Chance”), bis er auf einen Frame mit R=0 trifft. Dieser wird durch die
neue Seite 2 ersetzt."
-> Ihr beschreibt Paging on Demand. Das solltet ihr dann auch explizit nennen, s. Aufgabenstellung. Das kam häufiger vor. -0,75

Ihr habt die beiden angegebenen Reclaims nicht dokumentiert. -0,5

Beim zweiten Laden von Page 1 sollte der frei markierte Page Frame A verwendet werden. Dann ist auch kein Paging on Demand notwendig.

Ihr habt nicht angegeben, wie häufig eine Page von der Festplatte gelesen werden musste. -0,25

Eure Dokumentation zum Clock-Hand-Algorithmus ist insgesamt etwas durcheinander.


Aufgabe 3: 6/6
Eure Bullet-Point-Liste wird auf dem PDF nicht richtig angezeigt. Pandoc verhält sich dabei etwas anders als HedgeDoc und benötigt manchmal zusätzliche Leerzeilen.


Aufgabe 4: 2,75/4
Ihr habt nur Screenshots von den Tabellen eingefügt, die bereits ausgefüllt sind (wieso eigentlich einzeln und nicht als ein Screenshot?). Es fehlt deshalb die Aufgabenstellung, insb. die ausgeführten Anweisungen. Außerdem kann die Eingabe, die in den Screenshots gezeigt wird, eigentlich nicht zur Flag führen. Bei der Größe bei Index 2 der Dateitabelle steht "2230fi", hier können aber offensichtlich nur Zahlen richtig sein.

a)
Welcher Dateitabelleneintrag ist das? (Index) -0,25
Deskriptor 6 von Prozess B verweist auf den Dateitabelleneintrag bei Index 1. Der ist in eurer Lösung aber unverändert. Hier passt etwas nicht zusammen. -0,25

b) Wie in a) passt euer Screenshot nicht zu den angegebenen Veränderungen. -0,25

c)
Welcher Inode ist das? -0,25
Wie kommt ihr zu dem Wert im Oktalsystem? -0,25

d), e), f), g) Gut


Insgesamt 15,5/19


geändert 05.01.2026 12:04 von Max Daubmann