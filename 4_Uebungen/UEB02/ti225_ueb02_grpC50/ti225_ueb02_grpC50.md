---
title: Abgabe Übungsblatt 02
subtitle: Technische Informatik 2 Wintersemester 2025/26
author: Aaron Ofori-Antwi, Darian Langer, Urs Beckmann
group: C50
ctfteam: C 50
tutor: Joel Köper
bibliography: bibueb02.yaml
---

# Aufgabe 1

## a)
Die Anforderung ist, die Standardausgabe des Kommandos mcat in einen anderen Prozess, nämlich mkpic -c, umzuleiten. Der Operator | ist hierfür korrekt, da er den STDOUT-Kanal des linken Programms direkt mit dem STDIN-Kanal des rechten Programms verbindet. [@archlinux]

![](screenshots/umleitung_a.png)

## b)
Bei diesem Kommando soll die Fehlerausgabe in die Datei widen_distant umgeleitet werden, wobei die Datei überschrieben werden soll. Der Operator 2> wählt den Kanal STDERR aus und das einzelne > sorgt für das Überschreiben der Zieldatei. [@archlinux]

![](screenshots/umleitung_b.png)

## c)
Hier soll der Inhalt der Datei ambiguous_strict in die Standardeingabe des btrfs-Kommandos umgeleitet werden. Das Programm liest seine Eingabe also nicht von der Tastatur, sondern aus der Datei. Der Operator < bewirkt genau dies. [@archlinux]

![](screenshots/umleitung_c.png)

## d)
Die Standardausgabe des Kommandos pamdeinterlace soll in die Datei capital umgeleitet und diese Datei überschrieben werden. Der Operator > leitet die Ausgabe um und überschreibt die Datei. [@archlinux]

![](screenshots/umleitung_d.png)

## e)
Der Operator >> wird für das Anhängen der Standardausgabe an die Datei strikebreaker_push benutzt. Der Operator | wird für die Umleitung der Standardausgabe in den Prozess ntfsls --verbose verwendet. [@archlinux]

![](screenshots/umleitung_e.png)

## f)
Der Operator 2> leitet die Fehlerausgabe in die Datei distant-linger und überschreibt sie, da nur ein > verwendet wird. Der Operator 2>> wird für die zweite Anforderung, das Anhängen desselben Fehlerkanals an die Datei general-wear verwendet. [@archlinux]

![](screenshots/umleitung_f.png)

## Screenshot der Flagge
![](screenshots/umleitung_flag.png)


# Aufgabe 2

Um die Challenge "Prozessbaum" zu lösen, mussten wir einen Prozessbaum anhand von gegebenen Kommandos erstellen. Um an die Flag zu kommen, sollte also angegeben werden, welche Prozesse nach dem letzten Kommando noch ausgeführt werden, was der Elternprozess ist und ob das Kommando ein Hintergrundprozess ist. Anhand dieser Kommandos, welche links im Screenshot zu sehen sind, sollte der Prozessbaum erstellt werden. Der entgültige Prozessbaum ist rechts im Screenshot zu sehen und die entgültige Prozessübersicht im Screenshot darunter.

![](screenshots/nr2_kommandos_und_prozessbaum.png)
![](screenshots/nr2_korrekte_prozesse.png)

Um dieses Ergebnis zu erreichen, haben wir uns zuerst über die gegebenen Kommandos und ihrer Funktionen informiert. [@man7-linux-manpages], [@archlinux]
Danach sind wir Schritt für Schritt die einzelnen Kommandos durchgegangen und haben geschaut, was sich Schritt für Schritt verändert.

Der erste Prozess 'bash' war bereits gegeben.

Die Befehle: 'ls &', 'fg %1', 'ctrl-z', 'touch deleteme.md&'', 'jobs', 'ls-1', 'kill %1', 'fg' und 'ctrl-c' mussten definitiv nicht in die Tabelle eingetragen werden, da sie keine länger anhaltenden, sondern meistens,  für andere Prozesse zustandsveränderne Befehle waren.

So waren die "wichtigen" Prozesse 'ping4...', 'zsh...', 'dash', 'nc...', 'dd...', und 'yes...':

- 'ping4...': wird innerhalb der bash shell aufgerufen und befindet sich vorerst im Hintergrund, da es am Ende mit einem "&" betitelt wurde. Durch den Befehl 'fg %1' wird es einmal in den Vordergrund gerückt, doch danach direkt wieder durch 'ctrl-z' pausiert.

- 'zsh &': wird innerhalb der shell aufgerufen, weshalb dies auch ihr Elternprozess ist. Aufgrund des "&"-Zeichens wird diese alternative shell jedoch im Hintergrund aufgerufen und ist für weiteren "input" nicht relevant.

- 'dash': wird auch aus der shell als Elternprozess aufgerufen. Diesmal jedoch im Vordergrund. Somit wird eine weitere shell erzeugt

- 'nc...': wird nun im Hintergrund (durch "&") in der 'dash'-shell ausgeführt. Da es der erste Hintergrundprozess in dieser shell ist, ist dieser von 'kill %1' betroffen und wird jedoch beendet, weshalb er nicht mehr in die Tabelle kommt.

- 'dd...': wird ähnlich beendet, da es im Hintergrund in der 'dash'-shell ausgeführt wird, jedoch direkt durch 'fg' in den Vordergrund gezogen wird und durch 'ctrl-c' (beendet den aktuellen Prozess im Vordergrund) beendet wird.

- 'yes...': wird zuletzt im Hintergrund (durch "&") in der 'dash'-shell aufgerufen.

Mit diesen Prozessen eingetragen, konnten wir nach dem Absenden die Flagge sehen.

![](screenshots/nr2_flag.png)




# Aufgabe 3

Um die Aufgabe wie vorgegeben zu lösen nutzen wir mehrere Quellen zur Unterstützung, die uns den typischen Aufbau eines Signal-Handlers, sowie seine Bestandteile mit Hilfe von konkreten Beispielen erläuterten. [@posixsig], [@gnulibc], [@ti2-05]

## Vorgehensweise & Funktionsweise

### Signal-Handler

Wir entschieden uns die Funktion `signal_handle(int sig, siginfo_t* info, void* context)` separat zu implementieren, um die Steuerlogik und die Reaktion auf das Signal getrennt zu halten. Dies führte auch zu übersichtlicheren und modularen Code. Die Funktion besitzt die folgenden drei Parameter. Zuerst `int sig`, welches die später ausgegebene Signalnummer beinhaltet. `siginfo_t* info`. Zuletzt `void* context`, welches als Zeiger auf den aktuellen Kontext dient, jedoch wird dieser Parameter hier nicht benötigt. Die Funktion wird automatisch aufgerufen, wenn ein signal empfangen wird und durch die Verwendung der `SA_SIGINFO` Flag werdem Handler zusätzliche Informationen bereitgestellt. `infor->si_pid` gibt Prozess-ID des sendenden Prozesses an, während `info->si_uid` die User-ID des sendenden Prozesses angibt. Die beiden Werte zusammen mit der Signalnummer werden zuletzt über `std::cout` auf die Standardausgabe geschrieben. 

### Hauptfunktion (main) 

In dieser Funktion befindet sich die Steuerlogik in welcher die Signalbehandlung konfiguriert und aktiviert wird. Zuerst wird mit struct sigaction sa{} initialisiert und jedes Feld auf Null gesetzt, um unerwartetes Verhalten zu verhindern. Daraufhin wird der separat definierte Handler zugewiesen und die erweiterten Informationen für ihn aktiviert. Mit `sigaction(SIGCONT, &sa, nullptr)` wird `SIGCONT` dem Handler als Signal zugeordnet. Wenn ein dabei Auftritt wird er über `perror("sigaction")` ausgegeben und man erhält mit Ende des Programms 1 als Rückgabewert. Als nächstes gibt das Programm mit `getpid()` seine aktuelle Prozess-ID aus, damit es über ein zweiten Prozess oder Terminal gezielt ansprechbar ist. Zuletzt geht das Programm über in eine Endlosschleife in welche mit `pause()` auf weitere Signale gewartet wird, die eingehen könnten. Bei jedem neuen Signal wird der Handler ausgeführt und danach der Prozess wieder in einen "pausierten" Zustand gebracht durch die Schleife in dem er weiter wartet. 

## Tests & Verifikation 

### Test 1 - Empfang eines SIGCONT-Signals

Zuerst starten wird das Programm im Terminal mit `./sigserver` und kriegen die erwartete Ausgabe `sigserver läuft (PID: 22561) – wartet auf SIGCONT...`. Daraufhin öffnen wir ein zweites Terminal-Fenster und sprechen den Prozess über seine PID an mit `kill -SIGCONT 22561`. Als Ausgabe erwarten wird dann im ersten Terminal-Fenster `Signal empfangen: 19 \n Gesendet von PID: 22566 (UID: 501)`. Beim befolgen dieser Schritte wird genau dies ausgegeben, das heißt der handler gibt korrekt die Signalnummer, PID und UID aus und das Programm bleibt aktiv un wartet auf weitere Signale. 

### Test 2 - Mehrfaches Senden von SIGCONT

Wir starteten wieder wie zuvor das Programm im Terminal und geben im zweiten Terminal-Fenster  mehrere Male `kill -SIGCONT 22561` ein und erwarten, dass genau so oft `Signal empfangen: 19 \n Gesendet von PID: 22566 (UID: 501)` im ersten Terminal-Fenster ausgegeben wird. Da dieser Test erfolgreich ausgeführt wird verarbeitet das Programm jedes Signal ohne Fehler und muss wartet auch auf weitere ohne neugestartet zu werden.

### Test 3 – Andere Signale (Negativtest)

Wir senden diesmal ein beliebiges anderes Signal an das Programm, welches nicht `SIGCONT` ist und erwarten, dass das Programm sich beendet. Bei `kill -SIGINT 22561` wird das Programm wie erwatet beendet, da kein Handler für `SIGINT` existiert. Somit wird wie vorgegeben nur `SIGCONT` behandelt.



# Quellenverzeichnis