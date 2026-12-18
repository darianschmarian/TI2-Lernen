---
title: Abgabe Übungsblatt 03
subtitle: Technische Informatik 2 Wintersemester 2025/26
author: Urs Beckmann, Darian Langer, Aaron Ofori-Antwi
group: C50
ctfteam: C50
tutor: Joel Köper
bibliography: bibueb03.yaml
header-includes:
  - \usepackage{float}
  - \floatplacement{figure}{H}
---
# Aufgabe 1
## a)

Zuerst verschafften wir uns wie gewöhnlich Zugang zur Challenge per SSH. Vorgegeben war, dass es die drei Dateien mage.o, stat.o und defs.hh gibt. Da .o-Dateien den Quellcode enthalten, während .hh nur für Header-Dateien steht, die keine Funktionen beinhalten entschieden wir uns nur `nm mage.o`und `nm stat.o` auszuführen. Daraufhin erhielten wir Tabellen als Ausgabe mit Adressen, Symboltypen und Namen. Wir suchten nach dem Namen "main" und fanden unter der Ausgabe von `nm stat.o` einmal `0000000000000000 T main` und noch `0000000000000005 t. main.col`. Somit war bestätigt, dass sich die Main-Funktion in stat.o befindet.
 
**Screenshot Terminal-Ausgaben**

![Ausgabe 1](screenshots/terminal_ausgabe_1.png)


![Ausgabe 2](screenshots/terminal_ausgabe_2.png)

## b)

Wir haben `g++ mage.o stat.o` im Terminal eingegeben und erhielten wie erwartet folgende Fehlermeldungen als Ausgabe:
```
/usr/bin/ld: mage.o: in function `Sophie::Sophie()':
mage.cc:(.text+0x1): undefined reference to `setWerte(Init&)'
collect2: error: ld returned 1 exit status
```
**Screenshot Fehlerausgabe**
 
![Ausgabe 3](screenshots/terminal_ausgabe_3.png)

Relevant für die Aufgabe war der Teil: `mage.cc:(.text+0x1): undefined reference to 'setWerte(Init&)'` mit dem man darauf schließen konnte, dass der Fehler entsteht, weil eine Funktion setWerte(Init&) im Modul mage.o aufgerufen wird deren Definition jedoch nicht vorhanden ist bzw. gefunden werden kann in jeglichen Objektdateien. Konkret fehlt dem Linker also die Information, wo diese Funktion definiert ist. 

## c)

Um die fehlende Definierung von setWerte(Init&) zu ergänzen mussten wir erstmal herausfinden welche Werte zu initialisieren sind und wie die Funktion aussehen soll. Dazu nutzen wir `cat defs.hh`um uns den Inhalt der Datei ausgeben zu lassen. 

**Screenshot Ausgabe von defs.hh**
 
![Ausgabe 4](screenshots/terminal_ausgabe_4.png)

Durch die Ausgabe war zu sehen, welche Felder die Struktur Init enthält und wie sie aufgebaut waren. Des Weiteren konnte wir die vier definierten Konstanten "HP, MANA, ATTACK & DEFENSE"  mit ihren Werten bestimmen. Zuletzt war die Deklaration zu sehen aus der m,an schlussfolgern konnte, dass setWerte() die struktur Init mit den Konstanten initialisieren soll. 

Zusätzlich konnten wir den Namen, welcher Sophie lautet,  durch die vorige Ausgabe der Fehlermeldung herausfinden, da dort in der ersten Zeile `/usr/bin/ld: mage.o: in function Sophie::Sophie()':` stand. 

Da es noch keine Datei gab, erstellten wir selbst zuerst mit `cat > values.cc` eine neuen Quelltextdatei. Dies beschrieben wir mit dem folgendem Inhalt, welcher die vordefinierten Konstanten mit ihren Werten initialisiert. 
```
#include "defs.hh"

void setWerte(Init &i) {
    i.hp = HP;
    i.mana = MANA;
    i.attack = ATTACK;
    i.defense = DEFENSE;
    i.name = "Sophie";
}
```

Diesen Inhalt speicherten wir noch mit STRG+D bzw. CTRL+D und überprüften dann mit `cat values.cc` ob dies erfolgreich geklappt hat.

**Screenshot Erstellung von values.cc**
 
![Ausgabe 5](screenshots/terminal_ausgabe_5.png)

## d)

Zuletzt übersetzten wir das neue Modul values.cc mit dem Befehl `g++ -c values.cc -o values.o`in eine Objektdatei. Gefolgt von dem Zusammenbinden aller Module zu einem Programm mage mit `g++ mage.o stat.o values.o -o mage`. Abschließend führten wir mit `./mage`das Programm aus und erhielten folgende Ausgabe inklusive der Flag. 

**Screenshot Ausführung von mage & Flag**
 
![Ausgabe 6](screenshots/terminal_ausgabe_6.png)

# Aufgabe 2
## a)
| Zeit (t) | Eintreffender Interrupt | Bearbeitet (Priorität) | Kommentar |
|---------:|:------------------------:|:----------------------:|:--------- |
| 0  | -  | 0 | Normalprozess |
| 1  | -  | 0 | Normalprozess |
| 2  | 5  | 5 | Prio 5 trifft ein → Bearbeitungszeit 1: t=2 |
| 3  | -  | 0 | Normalprozess |
| 4  | 6  | 6 | Prio 6 trifft ein → Bearbeitungszeit 3: t=4,5,6 |
| 5  | 6  | 6 | Prio 6 trifft ein → **verloren**, da Prio 6 bereits aktiv → Weiter Bearbeitung des ersten Prio 6 |
| 6  | -  | 6 | Abschluss der Prio 6 |
| 7  | 4  | 4 | Prio 4 trifft ein → Bearbeitungszeit 1: t=7 |
| 8  | 4  | 4 | Prio 4 trifft ein → Bearbeitungszeit 1: t=8 |
| 9  | -  | 0 | Normalprozess |
| 10 | 4  | 4 | Prio 4 trifft ein → Bearbeitungszeit 1: t=10 |
| 11 | 3  | 3 | Prio 3 trifft ein → Bearbeitungszeit 2: t=11,12 |
| 12 | -  | 3 | Abschluss der Prio 3 |
| 13 | 2  | 2 | Prio 2 trifft ein → Bearbeitungszeit 2: t=13,14 |
| 14 | -  | 2 | Abschluss der Prio 2 |
| 15 | 1  | 1 | Prio 1 trifft ein → Bearbeitungszeit 4: t=15,16,17,18 |
| 16 | -  | 1 | Fortsetzung Prio 1 |
| 17 | -  | 1 | Fortsetzung Prio 1 |
| 18 | -  | 1 | Abschluss der Prio 1 |
| 19 | -  | 0 | Normalprozess |
| 20 | -  | 0 | Normalprozess |
| 21 | -  | 0 | Normalprozess |

**Screenshot Aufgabe**

![Aufgabe](screenshots/unterbrechungen_aufgabe.png)

**Screenshot Tabelle**

![Tabelle](screenshots/unterbrechungen_tabelle.png)

**Screenshot Flagge**

![Flagge](screenshots/unterbrechungen_flag.png)


## b)
### Beurteilung des Verhaltens

Der beobachtete Ablauf der Interruptverarbeitung entspricht grundsätzlich den gegebenen Systemregeln:

- **Höher priorisierte Interrupts** unterbrechen laufende Prozesse mit niedrigerer Priorität.  
- **Gleiche Interrupts** können nicht mehrfach gleichzeitig anliegen, wodurch ein zweiter Interrupt **derselben Priorität** verloren geht, falls der erste noch aktiv ist.  
- Das System kann sich **nur einen unterbrochenen Prozess gleichzeitig merken**. Das bedeutet es besitzt **keine echte Interrupt-Verschachtelung**.  

Im gegebenen Ablauf führte diese Architektur zu **einem einzigen Verlust**:
- **t = 5, Priorität 6** → Der Interrupt wurde **verworfen**, da bereits ein Interrupt derselben Priorität bearbeitet wurde.

Abgesehen von diesem Fall verlief die Verarbeitung korrekt und ohne Überschneidungen. Die CPU kehrt nach Abschluss jedes Interrupts stets zum **Normalprozess (Priorität 0)** zurück.

### Fazit

Der resultierende Ablauf ist formal korrekt und funktional ausreichend für eine einfache Simulation.  Allerdings ist das Verhalten nicht zufriedenstellend für reale Systeme, da durch das Fehlen eines Interrupt-Stacks oder einer Warteschlange wichtige Ereignisse verloren gehen können. In sicherheitskritischen oder echtzeitnahen Umgebungen wäre dieses Verhalten nicht ausreichend, da ein verpasster Interrupt zu Fehlfunktionen führen könnte. [@ti2-05]