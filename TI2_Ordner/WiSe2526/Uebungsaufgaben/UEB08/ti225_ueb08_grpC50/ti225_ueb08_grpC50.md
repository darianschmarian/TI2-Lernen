---
title: Abgabe Übungsblatt 08
subtitle: Technische Informatik 2 Wintersemester 2025/26
author: Urs Beckmann, Darian Langer, Aaron Ofori-Antwi
group: C50
ctfteam: C50
tutor: Joel Köper
bibliography: bibueb08.yaml
---

# Aufgabe 1

## a)

In dem Programm werden zuerst 5 Threads erstellt, die die Funktion zaehlen () gleichzeitig ausführen. Diese greifen dabei auf die variable zaehler zu. 
Jeder Thread führt dabei eine while-Schleife aus, die 20 durchlaufen wird. In jedem Durchlauf wird dabei erst der Wert der von zaehler in einer tmp Variable gespeichert und um 1 erhöht. Nach einer komplexen Berechnung wird dieser Wert dann vom zaehler übernommen und tmp und Zeilenumbruch werden im Terminal ausgegeben. Danach schläft der Thread für eine Sekunde, bis der nächste Durchlauf beginnt. 

Dabei können durchaus Nebenläufigkeitsproblemen entstehen, da der Zugriff auf die zaehler Variable nicht atomar ist und das Erhöhen des zaehler Werts (Lesen, Inkrementieren, Zurückschreiben) in mehreren einzelnen Operationen durchgeführt wird. So wird zum Beispiel die aufwendige Rechnung innerhalb der while-Schleife dazu führen, dass der Scheduler einen Thread nach dem auslesen und speichern des zaheler Werts in tmp, untebricht un der selbe zaehler Wert im neuen Thread gespeichert wird. 
Ebenso kann es dazu kommen, dass zwei Zahlen in der selben Zeile stehen, da die Ausgabe von tmp und der Zeilenumbruch einzeln ausgegeben werden.


## b)

Das Programm gibt Zahlen, von 1 - 100 aus, welche meistens einzeln in ihrer zeile stehen. Insgesamt und korrekt sollte das Programm aber die Zahlen 1 - 100 (da 5 threads und 5 * 20), alle in neuen Zeilen, hintereinander ausgeben.

## c)

Zuerst einmal ist zu erkennen, dass es aufgrund der Nebenläufigkeitsprobleme, kein Durchlauf geschafft hat alle Zahlen richtig auszugeben. Dies liegt an den folgenden Problemen:

rot: die vorherige Zahl ist größer als die in danach folgenden zeile. Somit ist die Reihenfolge falsch.
gelb: zwei aufeinanderfolgende Zeilen haben die gleiche Zahl. Somit kann die maximale Zahl (100) nicht mehr erreicht werden.  
grün: zwei Zahlen stehen in der selben Zeile. Somit ist die Anordnung falsch.
blau: Eine Zeile ist komplett leer. Somit ist die Struktur falsch, da deshalb zwei Zahlen in einer Zeile stehen müssten.


### screenshots

![bild_a](screenshots\a1_c1.png)
![bild_b](screenshots\a1_c2.png)
![bild_c](screenshots\a1_c3.png)


### zu Bild a:

gelb: die Zahl 14 kommt hintereinander in zwei hintereinander folgenden Zeilen vor.
grün: die Zahlen 16 und 17 kommen in der selben Zeile vor.
blau: die Zeile nach 16 und 17 ist leer.
rot: die Zahl 73 kommt vor der Zahl 72 vor.




### zu Bild b:

rot: die Zahl 5 kommt vor der Zahl 2 vor.
gelb: die Zahl 22 kommt hintereinander in zwei hintereinander folgenden Zeilen vor.
grün: die Zahlen 50 und 52 kommen in der selben Zeile vor.
blau: die Zeile nach 50 und 52 ist leer.




### zu Bild c:

rot: die Zahl 4 kommt vor der Zahl 3 vor. Und beide kommen vor der 1 vor.
grün: die Zahlen 6 und 7 und 8 kommen in der selben Zeile vor.
blau: die Zeile nach 678 ist leer.
gelb: die Zahl 40 kommt hintereinander in zwei hintereinander folgenden Zeilen vor.

## d)

### gelb: zwei mal die gleiche Zahlen hintereinander

Dieser Fehler kann entstehen, wenn tmp eines Threads erhöht wird und der Scheduler den Thread wechselt, bevor die Änderung auf die globale Variable zaehler aktualisiert wurde. Somit gefindet sich das Problem im Code in diesen Stellen:

```cpp
tmp++;
double one=2342244545634223423423423423423.899342342344345;
double two=0;
// in dieser for-Schleife findet eine aufwendige Berechnung statt,
for (volatile unsigned int i=0; i < 5000; i++) {
    one=one/2.4549545; 
    two=one*1.34932; 
    two=two+1;
}
zaehler=tmp;
```

So kann es dazu kommen, dass in Thread1 zaehler = 8 ist und mit tmp++, tmp = 9 gesetzt wird. Dann entscheidet der Scheduler, sei es wegen der langen Berechnung oder timer, dass der nächste Thread, Thread2 an der Reihe ist. Da Thread1 zaehler noch nicht aktualisiert hat, bekommt Thread2 mit zaheler = 8 und tmp++, auch tmp = 9.

### grün: zwei Zahlen in einer Zeile

Dieser Fehler entsteht an den cout Operationen und befindet sich in diesen Zeilen des Programms:

```cpp
cout << tmp ; // Ausgabe von tmp
cout << endl; // Ausgabe Zeilenumbruch
```

Hier kann es dazu kommen, dass die CPU beispielsweise momentan Thread1 behandelt und ihren tmp ausgibt. Nach dem Befehl entscheidet sich der Scheduler jedoch, dass die Zeit von Thread1 abgelaufen ist und es wird zu Thread2 geschaltet. Dies sorgt dafür, dass sozusagen diese Befehlskette für die Endausgabe ensteht:

```cpp
cout << tmp1; 
cout << tmp2; 
cout << endl; 
```

### blau: leere Zeile

```cpp
cout << tmp ; // Ausgabe von tmp
cout << endl; // Ausgabe Zeilenumbruch
```

Aus grün folgend, entsteht dann der Fehler, dass eine Zeile komplett leer ist. Denn im Beispiel von grün ist der für Thread1 nächst abzuarbeitene Befehl cout << endl. Da der Thread danach für eine Sekunde schläft, kann es hier wieder dazu kommen, dass der Scheduler auf den nächsten Thread wechselt, weshalb es zu diese Befehlskette als Ausgabe kommen kann:

```cpp
cout << endl; 
cout << tmp1; 
cout << endl; 
```

### rot: falsche Reihenfolge zweier Zahlen

Dieser Fehler entsteht, wenn ein Thread den globalen Zähler (zaehler) bereits gelesen und erhöht hat, aber noch nicht ausgegeben hat. 

```cpp
zaehler=tmp;
cout << tmp ; // Ausgabe von tmp
```

So kann es sein, dass nach der aufwendigen Rechnung von Thread1 mit zaehler = 7 noch die nächste Zeile (zaehler = tmp) aufgerufen wird und der Scheduler danach entscheidet, dass der nächste Thread, Thread2 mit zaehler = 8 an der Reihe ist. Die Iteration dieses Threads wird dann beendet und die Ausgabe von Thread2, also 8 ist vor Thread1 mit 7.

## e)

Folgende Abschnitte wurden geschützt:

```cpp
unique_lock<mutex> lock(m); // Diesen Aufruf an den Beginn des

	tmp=zaehler;
    tmp++;
    zaehler=tmp;

    cout << tmp;  // Ausgabe von tmp
    cout << endl; // Ausgabe Zeilenumbruch

    lock.unlock(); // Diesen Aufruf ans Ende des kritischen Abschnitts
		   // schreiben.
```

### grün: zwei Zahlen in einer Zeile und blau: leere Zeile

Dadurch, dass die cout-Operationen jetzt geschützt sind und somit immer direkt hintereinander aufgerufen werden, kann es nicht mehr dazu kommen, dass es vor einem Absatz zu einem Thread-wechsel kommt. Somit wird immer nach dem Ausgeben einer Zahl direkt ein Zeilenumbruch ausgegeben. Damit werden auch direkt leere Zeilen vermieden.

### falsche Reihenfolge zweier Zahlen

Die cout-Operationen werden nun direkt nach der zaehler-Umstellung ausgeführt, ohne dass die Thread wechseln kann. Dadurch wird versichert, dass jede Zahl in der Reihenfolge ausgegeben wird.

### gelb: zwei mal die gleiche Zahlen hintereinander

Dadurch, dass die ganze zaehler-Umstellung in einem Ablauf ist, kann es nicht mehr dazu kommen, dass ein anderer Thread auf den zaehler zugreift, ohne dass er an den tmp-Wert des vorherigen Threads angepasst wurde.

## Test:



![TestFunktionalität](screenshots\a1_e_funktioniert.png)

![TestDuplikate](screenshots\test_keineduplikate.png)

![Test_AnzahlAnZeilen](screenshots\test_genau100Zeichen.png)

![TestLeereZeichen](screenshots\test_keineleerenzeilen.png)

![TestAufsteigendeReihenfolge](screenshots\test_reihenfolge.png)


### Funkionalität:

Mittels: g++ -pthread -std=c++20 aufgabe1.cc -o aufgabe1 kompilieren lassen und dann: ./aufgabe1

### Duplikate:

Mittels: ./aufgabe 1 | sort -n | uniq -c | awk '$1 != 1 {print}'
Erwartet wird keine Ausgabe.

### Anzahl an Zahlen

Mittels: ./aufgabe 1 | wc -l
Erwartet wird 100.

### keine leeren Zeilen

Mittels: ./aufgabe 1 | grep '^$'
Erwartet wird keine Ausgabe.

### aufsteigende Reihenfolge

Mittels: ./aufgabe 1 | awk 'NR=1{p=$1;next}{if($1<=p){print "Error"}p=$1}'
Erwartet wird keine Ausgabe.







