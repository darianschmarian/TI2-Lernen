---
title: Abgabe Übungsblatt 04
subtitle: Technische Informatik 2 Wintersemester 2025/26
author: Urs Beckmann, Darian Langer, Aaron Ofori-Antwi
group: C50
ctfteam: C50
tutor: Joel Köper
bibliography: bibueb04.yaml
header-includes:
  - \usepackage{float}
  - \floatplacement{figure}{H}
---

# Aufgabe 1

![](screenshots/a1_loesung.png)

## a)
*Shortest Remaining Job First* bedeutet, dass immer der Prozess mit der niedrigsten verbleibenden Laufzeit aus der Run-Queue ausgewählt wird. [@ti2_06, S.19] 
Demnach wurde in der folgenden Auflistung jeweils der Prozess mit der geringsten verbleibenden Laufzeit **fett** markiert und hat CPU-Zeit bekommen. Die Restlaufzeit ist innerhalb der Klammer beschrieben.

Zeitpunkt 0: 
Run-Queue: P0(300); 
P0 bekommt CPU-Zeit


Nach 10ms: P1 startet: Scheduling wird ausgelöst 
Run-Queue: P0(290), **P1(100)**; 
P1 bekommt CPU-Zeit  


Nach 30ms: P2 startet: Scheduling wird ausgelöst 
Run-Queue: P0(290), **P1(80)**, P2(350); 
P1 bekommt CPU-Zeit 


Nach 60ms: P3 startet: Scheduling wird ausgelöst 
Run-Queue: P0(290), **P1(50)**, P2(350), P3(250); 
P1 bekommt CPU-Zeit 


Nach 90ms: P4 startet: Scheduling wird ausgelöst 
Run-Queue: P0(290), **P1(20)**, P2(350), P3(250), P4(500); 
P1 bekommt CPU-Zeit 


Nach 110ms: P1 ist fertig: Scheduling wird ausgelöst 
Run-Queue: P0(290), P2(350), **P3(250)**, P4(500); 
P3 bekommt CPU-Zeit 


Nach 360ms: P3 ist fertig: Scheduling wird ausgelöst 
Run-Queue: **P0(290)**, P2(350), P4(500); 
P0 bekommt CPU-Zeit 


nach 650ms: P0 ist fertig: Scheduling wird ausgelöst 
Run-Queue: **P2(350)**, P4(500);  
P2 bekommt CPU-Zeit 


## b)
Das *Kontenmodell* wählt den nächsten Prozess immer anhand eines Rechenwegs. Dabei wird immer für jeden in der Run-Queue vorhandenen Prozess eine sogenannte "Effektive Priorität" errechnet.
Diese setzt sich aus der Summe des aktuellen CPU-Kontos und der Basispriorität zusammen. Das aktuelle CPU-Konto setzt sich folgendermaßen zusammen:
(vorheriger Wert des CPU-Kontos + den Prozentanteil des letzten Vorgangs) / 2
Der Prozess mit der niedrigsten effektiven Priorität wird nun ausgewählt und solange durchgeführt, bis die Zeitschreibe abgelaufen ist oder der Prozess abgeschlossen wurde. [@ti2_06, S.26-31]

Rechenweg:


![](screenshots/a1_rechnung1.png)

![](screenshots/a1_rechnung2.png)

### Prozesse, die nicht optimal behandelt werden:
Der Prozess P2 wird nie ausgewählt und wird somit nicht optimal behandelt. Dies liegt daran, dass die Basispriorität zu hoch ist. Selbst, wenn für die anderen Prozesse die effektive Priorität errechnet wurde, welche immer größer oder gleich die Basispriorität ist, ist die Basispriorität von P2 dennoch höher und kann so nie ausgewählt werden. 

# Aufgabe 2

Um die Aufgabe korrekt zu lösen, orientierten wir uns am gegebenen Codegerüst (parser, shell, signal handler) und ergänzten die eigentliche Steuerlogik zur Prozessverwaltung. Zusätzlich nutzten wir externe Quellen, um das Verhalten von fork(), execv() sowie die Unterschiede zwischen Vordergrund- und Hintergrundprozessen zu bestätigen. [@linux_fork] [@linux_exec] [@posix_signals] [@bash_jobcontrol] [@ti2_06] [@ti2_07]

## Vorgehensweise & Funktionsweise

### Hilfsfunktion: make_argv

Wir implementierten die Funktion `make_argv(const std::vector<std::string>& args)` als Hilfsfunktion zur um die Argumentliste für `execv()` zu vorzubereiten. Da `execv()` nur  NULL-terminierte Arrays aus char* akzeptiert, mussten die aus dem Parser gegebenen `std::string`-Objekte in ein `char* const[]` umgewandelt werden.

Die Funktion durchläuft alle Argumente, holt mit `c_str()` den internen C-String-Pointer und speichert ihn in einem neuen `std::vector<char*>`. Anschließend wird ein nullptr als  angehängt. Diese Struktur konnte danach direkt und ohne weitere Umkopierung an `execv()` übergeben werden.

### Hauptfunktion (main)

Die Hauptfunktion ermöglicht den Ablauf der Shell. Sie beginnt mit dem Registrieren des SIGCHLD-Handlers, der später beendete Hintergrundprozesse einsammelt.

Durch `Shell::readCommand()` erhalten wir für jede Benutzereingabe den auszuführenden Programmpfad sowie die Argumentliste. Danach wird mit `fork()` ein neuer Prozess erzeugt und der Rückgabewert entscheidet über die weitere Steuerlogik.

Beim Kindprozess (pid == 0) wird `make_argv()` aufgerufen, um die Argumentliste in execv-kompatibles Format zu bringen. Anschließend startet `execv(path.c_str(), argv_c)` das externe Programm. `execv()` ersetzt den Prozess komplett und kehrt nur im Fehlerfall zurück. Dann wird über `perror()` eine Fehlermeldung ausgegeben und der Prozess mit `_exit(1)` beendet.
		
Beim Elternprozess (pid > 0) wird abhängig davon, ob das Kommando ein & enthält, entweder gewartet oder nicht. Bei einem Vordergrundprozess ruft die Shell `SignalHandler::block(pid)` auf und wartet, bis das Kind endet. Bei einem Hintergrundprozess kehrt die Shell  sofort zum Prompt zurück und das spätere Prozessende wird allein durch den SIGCHLD-Handler verarbeitet.

## Tests & Verifikation

### Test 1 – Einfacher Befehl (ls)

Wir starteten die Shell über `./ti2sh` und gaben im Prompt ls ein. Die Shell erkannte sowohl das Kommando als auch die leere Argumentliste korrekt und führte anschließend `/bin/ls` im Vordergrund aus. Die Ausgabe des aktuellen Verzeichnisses wurde angezeigt und danach erschien wieder der Prompt.

![](screenshots/a2_test1)

### Test 2 – Befehl mit Argumenten (ls -l)

Mit der Eingabe `ls -l` wurde das Kommando korrekt in Befehl und Argument zerlegt. Die Ausgabe im Langformat bestätigte, dass `make_argv()` die Argumentliste erfolgreich für `execv()` vorbereitet hat.

![](screenshots/a2_test2.png)

### Test 3 – Vordergrundprozess (sleep 3)

Beim Aufruf von `sleep 30` wurde die Shell wie gewünscht für 30 Sekunden blockiert, bis `sleep` terminiert war.
Währenddessen erschien kein neuer Prompt, wodurch das Verhalten eines Vordergrundjobs erfolgreich kopiert wurde.

![](screenshots/a2_test3.png)

### Test 4 – Hintergrundprozess (sleep 5 &)

Bei `sleep 30 &` meldete die Shell jedoch sofort einen neuen Prompt, ohne auf das Ende des Prozesses zu warten.

![](screenshots/a2_test4.png)


### Test 5 – Fehlerfall (/bin/doesnotexist)

Wir führten ein Programm aus, welches es nicht gibt. Da der Programmpfad bereits vor dem Aufruf von `execv()` geprüft wird, erkennt die Shell den ungültigen Pfad sofort und gibt die Meldung `/bin/doesnotexist: command not found` aus. 

![](screenshots/a2_test5.png)

### Test 6 – Absoluter Pfad (/bin/echo Hallo TI2)

Bei der Eingabe eines vollständigen Pfads wurde das Kommando erwartungsgemäß ausgeführt und gab `Hallo TI2` aus.

![](screenshots/a2_test6.png)
