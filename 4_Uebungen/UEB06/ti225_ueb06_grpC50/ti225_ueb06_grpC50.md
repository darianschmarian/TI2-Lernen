---
title: Abgabe Übungsblatt 06
subtitle: Technische Informatik 2 Wintersemester 2025/26
author: Urs Beckmann, Darian Langer, Aaron Ofori-Antwi
group: C50
ctfteam: C50
tutor: Joel Köper
bibliography: bibueb06.yaml
header-includes:
  - \usepackage{float}
  - \floatplacement{figure}{H}
---

# Aufgabe 1

Das Vorgehen ist wie in der Tutoriumsfolie [@tutorium7] und wird am Beispiel des zweiten virtuellen Adressbereiches erklärt:

![tabelle_beginn](screenshots\tabelle_beginn.png)

![hauptspeicher_1](screenshots\hauptspeicher_1.png)

![hauptspeicher_2](screenshots\hauptspeicher_2.png)

Adressbereich: 0x0002d679 - 0x0002d67c

Info: Hexadezimal ist mit "zahl |16" markiert und Dezimal mit "zahl |10"

Da der virtuelle Adressbereich in Hexadezimal steht, musste die Adresse zerlegt werden und in Dezimalzahl übersetzt werden, um den Index der Pagetable herauszufinden. In diesem Fall kam nach Übersetzung die Dezimalzahl 11623 raus. Dieser Index ist in der Pagetable zu finden und beinhaltet den Dezimalwert: Pagetable[11623] = 13634586.

Mit diesem Wert und der virtuellen Adresse, konnte die jeweilige physische Adresse berechnet werden. Start- und Endadresse haben hier den selen Pagetable Eintrag.
Nun musste dieser Wert zurück in Hexadezimal übersetzt werden und mit 10 multipliziert werden, also:
 D00C1A * 10 = D00C1A0
 Und für die virtuellen Adressen war die letzte Ziffer von Bedeutung, welche mit einer Modulo-Rechnung erzielt werden kann: 
 2d679 % 10 = 9
 2d67c % 10 = c

 Pagewert und letzte Ziffer wurden nun addiert:
 D00C1A0 + 9 = D00C1A9
 D00C1A0 + c = D00C1Ac
 Daraus ergibt sich:
 0x0d00c1a9
 0x0d00c1ac
 Diese Adressen können nun im Hauptspeicher direkt oder indirekt gefunden werden.

Der Startwert 0x0d00c1a9 ist zwar nicht direkt im Hauptspeicher auffindbar, jedoch liegt der Wert in der Adresse 0x0d00c1a8, welche pa8c beinhaltet. 9 ist um 1 größer als 8, weshalb der Startpunkt der Flag hier also beim zweiten Buchstaben, dem a.

Der Endwert 0x0d00c1ac, war direkt im Speicher zu finden und beinhaltet 0pzx. Da es direkt zu finden war, ist hiermit das erste Zeichen gemeint.
Deshalb kann für den ersten Bereich aus den Zeichen pa8c - 0pzx, die Zeichen a8c0 gewählt werden.

---

1.1 Startadresse

Adresse: 0x0002d654

0002d654 / 10 = 2d65 |16 = 11621 |10
Pagetable[11621] = 13634636 |10 = D00C4C |16

D00C4C * 10 = D00C4C0
2D654 % 10 = 4

D00C4C0 + 4 = D00C4C4

=> 0x0d00c4c4: 9913   =>  9913  -> 9

1.2 Endadresse

Adresse: 0x0002d657

2d657 / 10 = 2d65 |16 = 11621 |10

Pagetable[11621] = 13634636 |10 = D00C4C |16

D00C4C * 10 = D00C4C0
2d657 %  10 = 7

D00C4C0 + 7 = D00C4C7
=> 0x0d00c4c7

=> da nicht direkt im Speicher:
=> 0x0d00c4c4 < 0x0d00c4c7 < 0x0d00c4c8

=> also innerhalb 0x0d00c4c4: 9913 => -> 3

flag:

=> Virtueller Speicher: 0x0002d654 - 0x0002d657

=> Hauptspeicher: 0x0d00c4c4 - 0x0d00c4c4

=> 9913 => 9913

=> also 9913

---

2.1 Startadresse

Adresse: 0x0002d679

2d679 / 10 = 2d67 |16 = 11623 |10

Pagetable[11623] = 13634586 |10 = D00C1A |16

D00C1A * 10 = D00C1A0

2d679 % 10 = 9

D00C1A0 + 9 = D00C1A9 => 0x0d00c1a9

=> da nicht direkt im Speicher:
=> 0x0d00c1a8 < 0x0d00c1a9 < 0x0d00c1ac

=> also innerhalb von 0x0d00c1a8: pa8c

=> pa8c  -> a

2.2 Endadresse

Adresse: 0x0002d67c

2d67c / 10 = 2d67 |16 = 11623 |10

Pagetable[11623] = 13634586 |10 = D00C1A |16

D00C1A * 10 = D00C1A0

2d67c % 10 = c

D00C1A0 + c = D00C1AC
=> 0x0d00c1ac: 0pzx => 0pzx -> 0

flag:

=> Virtueller Speicher: 0x0002d654 - 0x0002d67c

=> Hauptspeicher: 0x0d00c1a8 - 0x0d00c1ac

=> pa8c, 0pzx
=> also a8c0

---

3.1 Startadresse

Adresse: 0x0002d7a3

2d7a3 / 10 = 2d7a |16 = 11642 |10

Pagetable[11642] = 13634597 |10 = D00C25 |16

D00C25 * 10 = D00C250

2d7a3 % 10 = 3

D00C250 + 3 = D00C253
=> 0x0d00c253

=> da nicht direkt im Speicher:
=> 0x0d00c250 < 0x0d00c253 < 0x0d00c254

=> also innerhalb von 0x0d00c250: tw8-

=> tw8- -> -

3.2 Endadresse

Adresse: 0x0002d7a7

2d7a7 / 10 = 2d7a |16 = 11642 |10

Pagetable[11642] = 13634597 |10 = D00C25 |16

D00C25 * 10 = D00C250

2d7a7 % 10 = 7

D00C250 + 7 = D00C257
=> 0x0d00c257

=> da nicht direkt im Speicher:
=> 0x0d00c254 < 0x0d00c257 < 0x0d00c258

=> also innerhalb von 0x0d00c254: 4175

=> 4175 -> 5

flag:

=> Virtueller Speicher: 0x0002d7a3 - 0x0002d7a7

=> Hauptspeicher: 0x0d00c250 - 0x0d00c254

=> tw8-, 4175

=> also -4175

---

4.1 Startadresse

Adresse: 0x0002d932

2d932 / 10 = 2d93 |16 = 11667 |10

Pagetable[11667] = 13634635 |10 = D00C4B |16

D00C4B * 10 = D00C4B0
2d932 % 10 = 2

D00C4B0 + 2 = D00C4B2
=> 0x0d00c4b2

=> da nicht direkt im Speicher:
=> 0x0d00c4b0 < 0x0d00c4b2 < 0x0d00c4b4

=> also innerhalb von 0x0d00c4b0: og-4

=> og-4 -> -

4.2 Endadresse

Adresse: 0x0002d93c

2d93c / 10 = 2d93c |16 = 11667 |10

Pagetable[11667] = 13634635 |10 = D00C4B |16

D00C4B * 10 = D00C4B0
2d93c % 10 = c

D00C4B0 + c = D00C4BC

=> 0x0d00c4bc: -5ow => -5ow -> -

flag:

=> Virtueller Speicher: 0x0002d932 - 0x0002d93c

=> Hauptspeicher: 0x0d00c4b0 - 0x0d00c4bc

=> og-4, 2a6-, 8b63, -5ow

=> also -42a6-8b63-

---

5.1 Startadresse

Adresse: 0x0002d991

2d991 / 10 = 2d99 |16 = 11673 |10

Pagetable[11673] = 13634634 |10 = D00C4A |16

D00C4A * 10 = D00C4A0
2d991 % 10 = 1

D00C4A0 + 1 = D00C4A1
=> 0x0d00c4a1

=> da nicht direkt im Speicher
=> 0x0d00c4a0 < 0x0d00c4a1 < 0x0d00c4a4

=> also innerhalb von 0x0d00c4a0: 8193

=> 8193 -> 1

5.2 Endadresse

Adresse: 0x0002d99c

2d99c / 10 = 2d99 |16 = 11673 |10

Pagetable[11673] = 13634634 |10 = D00C4A |16

D00C4A * 10 = D00C4A0
2d99c % 10 = c

D00C4A0 + c = D00C4AC

=> 0x0d00c4ac: 30yb => 30yb -> 3

flag:

=> Virtueller Speicher: 0x0002d991 - 0x0002d99c

=> Hauptspeicher: 0x0d00c4a0 - 0x0d00c4ac

=> 8193, 4b7b, 9c41, 30yb

=> also 1934b7b9c413

---

Somit haben wir alle Einzelteile aus dem Hauptspeicher gelesen, womit die komplette flag zusammengesetzt werden kann. 

1. 9913
2. a8c0
3. -4175
4. -42a6-8b63-
5. 1934b7b9c413


flag{9913a8c0-4175-42a6-8b63-1934b7b9c413}


# Aufgabe 2

## Verdrängt 1 (FIFO)

Der Algorithmus FIFO (First-In, First-Out) verdrängt stets die Seite, die sich am längsten ununterbrochen im  Speicher befindet [@ti2_09, S.13-14].

### Dokumentation von Seitenzugriffen

1.  **Zugriff 1 (Seite 5):**
    * **Aktion:** Seite 5 wird in **Page Frame A** geladen (`5y`).
    * **Begründung:** Der Speicher ist leer. Frame A ist der erste freie Rahmen. Da die Seite nicht im RAM liegt, muss sie von der Festplatte geladen werden.
2.  **Zugriff 5 (Seite 6):**
    * **Aktion:** Seite 6 wird in **Page Frame D** geladen (`6y`).
    * **Begründung:** Die Frames A, B und C sind bereits belegt. Frame D ist der letzte freie Rahmen.
3.  **Zugriff 7 (Seite 4):**
    * **Aktion:** Seite 4 wird in **Page Frame A** geladen und verdrängt Seite 5 (`4y`).
    * **Begründung:** Der Speicher ist voll. Nach FIFO muss die älteste Seite weichen. Seite 5 (in Frame A) wurde zum Zeitpunkt 1 geladen und ist damit älter als alle anderen Seiten im Speicher	.
4.  **Zugriff 9 (Seite 3):**
    * **Aktion:** Seite 3 wird in **Page Frame B** geladen und verdrängt Seite 1 (`3y`).
    * **Begründung:** Frame A wurde als leztes aktualisiert (Zeitpunkt 7). Die nun älteste Seite im Speicher ist Seite 1 in Frame B (geladen zum Zeitpunkt 3).
5.  **Zugriff 16 (Seite 6):**
    * **Aktion:** Seite 6 wird in **Page Frame B** geladen und verdrängt Seite 3 (`6y`).
    * **Begründung:** Seite 3 (Frame B) ist in der FIFO-Reihenfolge als nächstes an der Reihe verdrängt zu werden (ältestes Einladedatum der aktuellen Menge).

### Anzahl der Festplattenzugriffe
11 Pages mussten von der Festplatte gelesen werden.

![Verdrängt 1](screenshots\verdrängt_1.png)

## Verdrängt 2 (LFU)

Der Algorithmus LFU (Least Frequently Used) führt einen Zähler über die Zugriffshäufigkeit jeder Seite. Bei Speichermangel wird die Seite mit dem niedrigsten Zählerstand verdrängt. Bei Gleichstand entscheidet das FIFO-Prinzip [@ti2_09, S.15-16].

### Dokumentation von Seitenzugriffen

1.  **Zugriff 3 (Seite 5):**
    * **Aktion:** Kein Laden erforderlich (Hit in Frame B).
    * **Begründung:** Seite 5 befindet sich bereits im Speicher. Der Häufigkeitszähler für Seite 5 wird erhöht.
2.  **Zugriff 9 (Seite 6):**
    * **Aktion:** Seite 6 wird in **Page Frame C** geladen und verdrängt Seite 4 (`6y`).
    * **Begründung:** Die Häufigkeiten sind: Seite 1 (2-mal), Seite 5 (3-mal), Seite 4 (1-mal), Seite 2 (2-mal). Seite 4 hat die geringste Nutzungshäufigkeit und wird verdrängt.
3.  **Zugriff 11 (Seite 3):**
    * **Aktion:** Seite 3 wird in **Page Frame C** geladen und verdrängt Seite 6 (`3y`).
    * **Begründung:** Speicher voll. Häufigkeiten der Kandidaten: 1 (3-mal), 5 (3-mal), 6 (1-mal), 2 (2-mal). Seite 6 wurde am wenigsten genutzt und wird verdrängt.
4.  **Zugriff 14 (Seite 6):**
    * **Aktion:** Seite 6 wird in **Page Frame D** geladen und verdrängt Seite 2 (`6y`).
    * **Begründung:** Kandidaten für Verdrängung sind Seite 3 (2-mal) und Seite 2 (2-mal), da 1 und 5 deutlich öfter genutzt wurden. Da beide die gleiche Häufigkeit haben, greift FIFO: Seite 2 ist älter als Seite 3 und wird verdrängt.
5.  **Zugriff 15 (Seite 4):**
    * **Aktion:** Seite 4 wird in **Page Frame D** geladen und verdrängt Seite 6 (`4y`).
    * **Begründung:** Seite 6 hat mit nur einem Zugriff die geringste Häufigkeit und wird dadurch sofort wieder verdrängt.

### Anzahl der Festplattenzugriffe
9 Pages mussten von der Festplatte gelesen werden.

![Verdrängt 2](screenshots\verdrängt_2.png)

## Verdrängt 3 (CH)

**Hinweis:** Diese Challenge konnten wir auf der CTF-Plattform nicht erfolgreich lösen. Vermutlich liegt ein Fehler in unserer Denkweise vor, jedoch haben wir trotzdem eine Lösung, welche zeigt, dass wir  den Clock-Algorithmus im groben Vorgehen verstanden haben.

Der Algorithmus nutzt einen Ringpuffer und ein Referenz-Bit pro Page Frame. Bei Zugriff auf eine Seite wird deren R-Bit auf 1 gesetzt. Muss verdrängt werden, prüft ein rotierender Zeiger die Frames [@ti2_09]:

* **R-Bit = 1:** Die Seite erhält eine "zweite Chance". Das R-Bit wird auf 0 gesetzt und der Zeiger wandert zum nächsten Frame.
* **R-Bit = 0:** Die Seite wird verdrängt. Die neue Seite wird geladen und der Zeiger rückt vor.

### Exemplarischer Ablauf (Theorie)

1.  **Initiale Füllung (Zugriffe 1-4):** Die ersten Seiten (`3`, `6`, `1`, `4`) füllen nacheinander die freien Frames A bis D. Da die Clock hier gleichzeitig mitläuft, wird das R-Bit direkt von 1 auf 0 gesetzt.
2.  **Hits (z.B. Seite 6 an Pos. 5):** Die Seite befindet sich bereits im Speicher. Kein Laden nötig. Das R-Bit des entsprechenden Frames wird auf 1 aktualisiert.
3.  **Verdrängung (z.B. Seite 2 an Pos. 7):** Der Speicher ist voll. Der Zeiger rotiert durch die Frames. Er setzt dabei R-Bits von 1 auf 0 ("Second Chance"), bis er auf einen Frame mit R=0 trifft. Dieser wird durch die neue Seite 2 ersetzt.

![Verdrängt 3](screenshots\verdrängt_3.png)


# Aufgabe 3

![Aufgabe 3](screenshots/armbewegungen_aufgabe.png)

**Gegebene Parameter:**
* **Warteschlange:** `131, 29, 214, 2, 247, 190`
* **Startposition:** `37`
* **Zeitberechnung:** $T(d) = 1.1\,\text{ms} + (0.2\,\text{ms} \times d)$, wobei $d$ die Distanz in Spuren ist.

---

## 1. FCFS (First-Come, First-Served)

Die Aufträge werden strikt in der Reihenfolge ihres Eintreffens abgearbeitet [@ti2_11, S.43-44].

**Rechenweg und Zugriffszeiten:**

1.  **$37 \to 131$** (Distanz: 94)
    * Zeit: $1.1 + (0.2 \cdot 94) = 19.9$ ms
    * Ankunftszeit: **19,9 ms**
2.  **$131 \to 29$** (Distanz: 102)
    * Zeit: $1.1 + (0.2 \cdot 102) = 21.5$ ms
    * Ankunftszeit: $19.9 + 21.5 =$ **41,4 ms**
3.  **$29 \to 214$** (Distanz: 185)
    * Zeit: $1.1 + (0.2 \cdot 185) = 38.1$ ms
    * Ankunftszeit: $41.4 + 38.1 =$ **79,5 ms**
4.  **$214 \to 2$** (Distanz: 212)
    * Zeit: $1.1 + (0.2 \cdot 212) = 43.5$ ms
    * Ankunftszeit: $79.5 + 43.5 =$ **123,0 ms**
5.  **$2 \to 247$** (Distanz: 245)
    * Zeit: $1.1 + (0.2 \cdot 245) = 50.1$ ms
    * Ankunftszeit: $123.0 + 50.1 =$ **173,1 ms**
6.  **$247 \to 190$** (Distanz: 57)
    * Zeit: $1.1 + (0.2 \cdot 57) = 12.5$ ms
    * Ankunftszeit: $173.1 + 12.5 =$ **185,6 ms**

**Ergebnis:**
* **Reihenfolge:** `131-29-214-2-247-190`
* **Mittlere Zugriffszeit:** $\frac{19.9 + 41.4 + 79.5 + 123.0 + 173.1 + 185.6}{6} = \mathbf{103,75\,\text{ms}}$

![FCFS](screenshots/armbewegungen_fcfs.png)

## 2. SSTF (Shortest Seek Time First)

Es wird stets der Auftrag gewählt, der die geringste Distanz zur aktuellen Position hat [@ti2_11, S.45-46].

**Rechenweg und Zugriffszeiten:**

1.  **$37 \to 29$** (Distanz: 8)
    * Zeit: $1.1 + (0.2 \cdot 8) = 2.7$ ms
    * Ankunftszeit: **2,7 ms**
2.  **$29 \to 2$** (Distanz: 27)
    * Zeit: $1.1 + (0.2 \cdot 27) = 6.5$ ms
    * Ankunftszeit: $2.7 + 6.5 =$ **9,2 ms**
3.  **$2 \to 131$** (Distanz: 129)
    * Zeit: $1.1 + (0.2 \cdot 129) = 26.9$ ms
    * Ankunftszeit: $9.2 + 26.9 =$ **36,1 ms**
4.  **$131 \to 190$** (Distanz: 59)
    * Zeit: $1.1 + (0.2 \cdot 59) = 12.9$ ms
    * Ankunftszeit: $36.1 + 12.9 =$ **49,0 ms**
5.  **$190 \to 214$** (Distanz: 24)
    * Zeit: $1.1 + (0.2 \cdot 24) = 5.9$ ms
    * Ankunftszeit: $49.0 + 5.9 =$ **54,9 ms**
6.  **$214 \to 247$** (Distanz: 33)
    * Zeit: $1.1 + (0.2 \cdot 33) = 7.7$ ms
    * Ankunftszeit: $54.9 + 7.7 =$ **62,6 ms**

**Ergebnis:**
* **Reihenfolge:** `29-2-131-190-214-247`
* **Mittlere Zugriffszeit:** $\frac{2.7 + 9.2 + 36.1 + 49.0 + 54.9 + 62.6}{6} = \mathbf{35,75\,\text{ms}}$

![SSTF](screenshots/armbewegungen_sstf.png)

## 3. C-LOOK (Circular LOOK)

Der Kopf bewegt sich in eine Richtung (aufwärts), arbeitet Aufträge ab, springt vom höchsten direkt zum niedrigsten Auftrag zurück und arbeitet weiter aufwärts [@ti2_11, S.47-49].

**Rechenweg und Zugriffszeiten:**

1.  **$37 \to 131$** (Distanz: 94) – *Richtung Aufwärts*
    * Zeit: $1.1 + (0.2 \cdot 94) = 19.9$ ms
    * Ankunftszeit: **19,9 ms**
2.  **$131 \to 190$** (Distanz: 59) – *Richtung Aufwärts*
    * Zeit: $1.1 + (0.2 \cdot 59) = 12.9$ ms
    * Ankunftszeit: $19.9 + 12.9 =$ **32,8 ms**
3.  **$190 \to 214$** (Distanz: 24) – *Richtung Aufwärts*
    * Zeit: $1.1 + (0.2 \cdot 24) = 5.9$ ms
    * Ankunftszeit: $32.8 + 5.9 =$ **38,7 ms**
4.  **$214 \to 247$** (Distanz: 33) – *Richtung Aufwärts*
    * Zeit: $1.1 + (0.2 \cdot 33) = 7.7$ ms
    * Ankunftszeit: $38.7 + 7.7 =$ **46,4 ms**
5.  **$247 \to 2$** (Distanz: 245) – *Rücksprung*
    * Zeit: $1.1 + (0.2 \cdot 245) = 50.1$ ms
    * Ankunftszeit: $46.4 + 50.1 =$ **96,5 ms**
6.  **$2 \to 29$** (Distanz: 27) – *Richtung Aufwärts*
    * Zeit: $1.1 + (0.2 \cdot 27) = 6.5$ ms
    * Ankunftszeit: $96.5 + 6.5 =$ **103,0 ms**

**Ergebnis:**
* **Reihenfolge:** `131-190-214-247-2-29`
* **Mittlere Zugriffszeit:** $\frac{19.9 + 32.8 + 38.7 + 46.4 + 96.5 + 103.0}{6} = \mathbf{56,22\,\text{ms}}$

![C-LOOK](screenshots/armbewegungen_clock.png)

## Flagge

![Flag](screenshots/armbewegungen_flag.png)

# Aufgabe 4

Wir haben folgende Quellen genutzt, um uns die Auswirkungen der Operationen vermitteln zu lassen: [@linux-man2-read] [@linux-man2-write] [@linux-man2-close] [@linux-man2-lseek] [@linux-man2-chmod] [@linux-man2-dup]

## a) `lseek(6, 187, SEEK_CUR)` – Prozess B

Die Operation beeinflusst nur den Dateitabelleneintrag, auf den Deskriptor 6 von Prozess B verweist. Die bisherige Dateiposition wird um 187 Byte erhöht und beträgt anschließend 331 Byte. Alle anderen Einträge bleiben gleich.

## b) `read(6, buf, 510)` – Prozess B

Der Lesezugriff wirkt auch auf den Dateitabelleneintrag, auf den Deskriptor 6 von Prozess B verweist. Die Dateiposition wird um die gelesenen 510 Byte erhöht und bewegt sich somit von 331 auf 841. Da es sich um einen Lesezugriff handelt bleibt alles andere gleich.

## c) `fchmod(3, S_IRUSR | S_IRGRP | S_IWGRP | S_IROTH)` – Prozess B

Die Berechtigungsänderung betrifft nur den Inode, auf den der Dateitabelleneintrag zeigt, der von Deskriptor 3 referenziert wird. Die neue Berechtigung ergibt mit dem Oktalsystem 464. Nur der Eintrag „Permissions“ des zugehörigen Inodes muss geändert werden.

## d) `dup(3)` – Prozess A

Die Operation erzeugt einen neuen Dateideskriptor, der auf denselben Dateitabelleneintrag verweist wie Deskriptor 3. Der niedrigste freie Deskriptor in Prozess A ist 0, deshalb wird dieser neu gesetzt. Der Referenzzähler des betroffenen Dateitabelleneintrags erhöht sich um 1. Da kein neuer Dateitabelleneintrag entsteht, bleibt die Inode-Tabelle unverändert.

## e) `write(2, writeBuffer, 20)` – Prozess A

Das Schreiben über Deskriptor 2 verändert nur die Dateiposition im zugehörigen Dateitabelleneintrag. Die neue Position steigt von 469 auf 489. Da diese Position kleiner als die bisherige Dateigröße ist, kommt es zu keiner Änderung der Inode-Größe.

## f) `write(1, data, 1500)` – Prozess A

Der Schreibzugriff über Deskriptor 1 führt zu einer Erweiterung der Datei. Die Dateiposition erhöht sich von 730 um 1500 Byte auf 2230. Da dieser Wert über der bisherigen Dateigröße von 1244 liegt, muss auch die Größe des Inodes in der Inode-Tabelle auf 2230 gesetzt werden. 

## g) `close(0)` – Prozess B

Beim Schließen von Deskriptor 0 wird der zugehörige Eintrag in Prozess B gelöscht, und der Referenzzähler des verknüpften Dateitabelleneintrags wird verringert. Da dieser daraufhin 0 wird, wird der gesamte Dateitabelleneintrag entfernt. Der Inode-Zähler wird auch angepasst, bleibt aber weiterhin 1, da andere Dateitabelleneinträge auf denselben Inode verweisen.

## Screenshots & Flag

![Lösung](screenshots/dateitabellen_loesung.png)
![Flag](screenshots/dateitabellen_flag.png)



