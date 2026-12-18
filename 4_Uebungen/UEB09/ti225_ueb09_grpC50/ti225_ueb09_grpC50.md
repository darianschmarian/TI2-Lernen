---
title: Abgabe Übungsblatt 09
subtitle: Technische Informatik 2 Wintersemester 2025/26
author: Urs Beckmann, Darian Langer, Aaron Ofori-Antwi
group: C50
ctfteam: C50
tutor: Joel Köper
bibliography: bibueb09.yaml
---

# Aufgabe 1

## a) Synchronisationsidee mit Semaphoren (Lager / Köche / Raj)

### Ziel & Grundprinzip
Es soll verhindert werden, dass mehrere Threads gleichzeitig am Lager (`storage`) arbeiten und dabei widersprüchliche Zustände entstehen. Dafür wird ein Semaphor als Mutex genutzt. Alle Zugriffe auf `storage` passieren nur im kritischen Abschnitt. Zusätzlich wird der Ablauf so gesteuert, dass Raj nur liefert, wenn das Lager leer ist, und dass Köche nur prüfen, wenn eine Lieferung bereitliegt.

### Semaphoren & Bedeutung
`mutexS(1)` schützt `storage` exklusiv. `emptyS(1)` bedeutet, dass das Lager leer ist und Raj liefern darf. `deliveryS(0)` bedeutet, dass eine vollständige Lieferung bereit liegt und ein Koch prüfen darf. Dadurch ist klar geregelt, wann geliefert werden darf und wann geprüft/entnommen wird.

### Ablauf Raj
Raj wartet zuerst mit `emptyS.P()`, bis das Lager leer ist. Dann erzeugt er zwei unterschiedliche Zutaten, betritt mit `mutexS.P()` das Lager, legt beide Zutaten ab und verlässt den kritischen Abschnitt. Am Ende signalisiert er mit `deliveryS.V()`, dass eine Lieferung bereitliegt.

### Ablauf Koch
Ein Koch wartet zunächst mit `deliveryS.P()` auf eine Lieferung. Danach betritt er mit `mutexS.P()` den kritischen Abschnitt und prüft, ob beide benötigten Zutaten vorhanden sind. Wenn ja, entnimmt er beide Zutaten, verlässt das Lager und signalisiert mit `emptyS.V()`, dass Raj wieder liefern darf. Wenn nein, wird nichts verändert, der Mutex wird freigegeben und `deliveryS.V()` wird wieder gesetzt, damit der nächste Koch prüfen kann.

## b) Bewertung (Korrektheit & Grenzen)

### Korrektheit (Race-Freiheit)
Durch `mutexS` kann immer nur ein Thread gleichzeitig `storage` lesen oder verändern. Dadurch entstehen keine Datenrennen. Außerdem sorgt `emptyS` dafür, dass niemals „halb geliefert“ wird: Entweder ist das Lager leer oder es liegt genau eine Lieferung mit zwei Zutaten drin.

### Ablaufsteuerung (Lieferung prüfen)
Mit `deliveryS` wird verhindert, dass alle Köche gleichzeitig die gleiche Lieferung prüfen. Es prüft immer nur ein Koch. Passt die Lieferung nicht, wird sie unverändert gelassen und ein anderer Koch darf als nächstes prüfen.

### Einschränkung (Fairness)
Es existiert folgendes Fairness-Problem. Es kann passieren, dass derselbe falsche Koch mehrfach direkt hintereinander prüft, weil der Scheduler ihn bevorzugt. Dann wartet der passende Koch länger. 

### Abhängigkeit von zufälligen Lieferungen 
Der Ablauf hängt davon ab, dass Raj irgendwann eine Zutatenkombination liefert, die zu einem der Gerichte passt. Wenn vermehrt „ungünstige“ Kombinationen geliefert werden, wird die Lieferung immer wieder von Köchen geprüft, aber nie entnommen. In diesem Fall bleibt das Lager belegt, `emptyS` wird nicht freigegeben und Raj kann nicht neu liefern. Dadurch kann das Programm sehr lange hängen oder im Extremfall gar nicht weiterkommen, obwohl keine Datenrennen auftreten.



# Aufgabe 2

### Herstellungsprozesse

Für die Herstellung der Speisen, werden jeweils zwingend 2 Komponente benötigt, weshalb diese mit einer Marke versehen wurden. Das jeweilie Produkt führt dann zu der jeweiligen Transition, die für das Herstellen verantwortlich ist, und daraufhin führen alle Produkte zur allgemeinen Stelle "fertige Speise".

### Verkauf

Die Stelle "fertige Speise" führt mit einer Maximalkapazität von 1 zur Transition des Verkaufes, da immer nur eine Speise zugleich verkauft werden kann. Die Transition führt dann zur Stelle "genug Geld", was eine Teil-Vorraussetzung zum Kauf der Kisten ist.

### Kauf von Kisten

Der Kauf einer Kiste ist möglich, wenn genug Geld da ist und, wenn diese Kiste nicht vorher gekauft wurde. Die erste Bedingung wird dann erfüllt, wenn eine Speise verkauft wurde und die andere Bedingung ergibt sich aus dem letzten Kauf. Denn, wenn zum Beispiel die Transition zum Kauf einer Kiste Papaya durchlaufen wird, wird dadurch die erreichte Stelle vorher keine Goji-Beeren gekauft und vorher keine Chia gekauft erreicht.


### Petri-Netz:

Das Petri-Netz wurde mittels Onlinesimulator und weiteren Zeichnungen erstellt [@petrinet_editor]:

![bild_petri_netz](screenshots\aufgabe_2_petrinetz.png)