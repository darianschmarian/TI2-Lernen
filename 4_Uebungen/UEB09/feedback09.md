Feedback:
Aufgabe 1: 0,5/3
a)
Das abgegebene Programm terminiert bei mir, nachdem Raj sechs Zutaten gekauft hat und dann drei Gerichte fertiggestellt werden (jedenfalls wird das so auf der Konsole ausgegeben). Das erfüllt die Aufgabenstellung nicht.

Die Semaphore `deliveryS`, von der ihr in eurer Dokumentation sprecht, existiert im Programmcode nicht. Stattdessen gibt es im Programmcode drei Semaphoren, die in eurer Dokumentation nicht erwähnt werden. -0,5

Was tun die ganzen Hilfsfunktionen, die fast komplett undokumentiert sind? Ich verstehe das auf Anhieb nicht.
In eurem Programmcode sind mehrere Stellen merkwürdig eingerückt. Das macht den Programmcode schlechter lesbar.

Ich verstehe den Zusammenhang zwischen der Aufgabenstellung und eurer Implementierung nicht. In eurer Implementierung kauft Raj so lange passende Zutaten ein, bis alle Gerichte genau einmal gekocht wurden und dann terminiert das Programm. Im in der Aufgabenstellung beschriebenen Szenario sollen aber immer wieder Gerichte hergestellt werden, bis ein Zielgewinn erreicht ist. Dafür müssen 500 Gerichte zubereitet werden. -1

Der Schutz des Zugriffs auf das Lager funktioniert richtig.
Die einseitige Synchronisation, bei der Raj zum Markt fährt, sobald ein Gericht fertiggestellt ist, existiert in der Form nicht, die Lösung mit der Signalisierung des leeren Lagers durch `emptyS` funktioniert aber analog.

Neben dem Lager schützt `mutexS` noch diverse andere Dinge. Wieso?

b) -1
"Außerdem sorgt emptyS
dafür, dass niemals „halb geliefert“ wird: Entweder ist das Lager leer oder es
liegt genau eine Lieferung mit zwei Zutaten drin."
-> Ich verstehe nicht, was ihr mir damit sagen wollt. Eine Lieferung enthält gemäß Aufgabenstellung genau eine Zutat. In a) erklärt ihr einen anderen, sinnvolleren Zweck.

Ihr sprecht wieder von `deliveryS`, das in eurer Implementierung nicht zu finden ist.
Das Fairness-Problem kann in der abgegebenen Implementierung nicht auftreten, weil Köche direkt angesprochen werden. Ihr beschreibt hier übrigens auch aktives Warten, nennt das aber nicht.

Die unter "Abhängigkeit von zufälligen Lieferungen" genannten Probleme können weder im in der Aufgabenstellung beschriebenen Szenario, noch in der abgegebenen Implementierung auftreten.


Aufgabe 2: 1,5/4
Ihr habt keine aus dem verwendeten Petri-Netz-Editor exportierte Datei mit abgegeben. -0,5

Im Ausgangszustand hat bei euch jede Stelle eine Marke. Das ist nicht sinnvoll. -0,5

Dass ihr mehrere Stellen je Zutat habt, ist nicht sinnvoll. Werden bspw. Papayas und Goji-Beeren gekauft und dann Goji-Glück hergestellt, verbleiben Marken in den Papaya und Goji-Stellen, die mit den anderen Gerichten assoziiert sind. So kommt es irgendwann dazu, dass Gerichte erzeugt werden können, für die die Zutaten nie eingekauft wurden. -0,5
Auf ähnliche Weise sammeln sich Marken in den "vorher keine XYZ gekauft"-Stellen an. -0,5
Wenn ein Gericht verkauft wurde, erzeugt ihr drei neue Tokens. Da nur zwei der Tokens benötigt werden, um ein neues Gericht herzustellen, sammeln sich auch hier zusätzliche Marken an, die im in der Aufgabenstellung beschriebenen Szenario nicht vorgesehen sind. -0,5


Insgesamt 2/7


geändert 17.02.2026 22:41 von Max Daubmann
