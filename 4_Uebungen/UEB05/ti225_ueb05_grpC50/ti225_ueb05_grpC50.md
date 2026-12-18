---
title: Abgabe Übungsblatt 05
subtitle: Technische Informatik 2 Wintersemester 2025/26
author: Urs Beckmann, Darian Langer, Aaron Ofori-Antwi
group: C50
ctfteam: C50
tutor: Joel Köper
bibliography: bibueb05.yaml
header-includes:
  - \usepackage{float}
  - \floatplacement{figure}{H}
---

# Aufgabe 1

![Freispeicherverwaltung](screenshots\freispeicherverwaltung_aufgabe.png)

## 1. Algorithmus: First-Fit
**Prinzip:** Dieser Algorithmus beginnt die Suche nach einem freien Block immer am Anfang der Liste und wählt den ersten Block, der groß genug ist [@ti2_08, S.24].

### Dokumentation der ersten 8 Speicheranforderungen
1.  **A (alloc 5):** Landet in **Block I** (Größe 14). Es ist der erste Block, und 5 passt hinein (Rest: 9).
2.  **B (alloc 9):** Landet in **Block I** (Rest 9). Passt exakt in den verbleibenden Platz von Block I. Block I ist nun voll.
3.  **C (alloc 5):** Block I ist voll. Landet in **Block II** (Größe 8). Passt hinein (Rest: 3).
4.  **D (alloc 13):** Block I & II haben nicht mehr genug Platz. Block III ist zu klein. Landet in **Block IV** (Größe 16) (Rest: 3).
5.  **E (free b):** Gibt den Speicherplatz von B in Block I wieder frei. (Block I hat nun eine Lücke von 9 an Position 5).
6.  **F (alloc 8):** Suche beginnt von vorne. Block I hat eine Lücke von 9. 8 passt hinein. Landet in **Block I**.
7.  **G (alloc 9):** Block I hat nur noch 1 Platz. Block II, III, IV sind zu voll oder zu klein. Landet in **Block V** (Größe 14), dem nächsten freien Block.
8.  **H (free f):** Gibt den Speicherplatz von F in Block I frei.

### Fehlgeschlagene Anforderungen
* **M (alloc 8):** Nach Belegung durch L (in Block VI) sind die verbleibenden Lücken in allen Blöcken kleiner als 8. Es gibt keinen zusammenhängenden Bereich der Größe 8.
* **N (alloc 9):** Aus demselben Grund wie bei M. Es gibt keine Lücke, die groß genug ist für 9 Einheiten.

### Fragmentierung
Bei First-Fit entsteht früh eine Fragmentierung. Durch das Freigeben von `B` (Größe 9) und das anschließende Belegen durch `F` (Größe 8) entstand in Block I eine sehr kleine Lücke von 1, die faktisch unnutzbar ist. Ebenso hinterlassen die Belegungen in Block II und VI kleine Reste (3 bzw. 2 Einheiten), die für spätere Anforderungen wie M (8) oder N (9) nicht mehr nutzbar sind, obwohl in Summe genug Speicher frei wäre.

![FirstFit](screenshots\freispeicherverwaltung_firstfit.png)

![Lösung 1](screenshots\freispeicherverwaltung_loesung1.png)


## 2. Algorithmus: Next-Fit
**Prinzip:** Next-Fit setzt die Suche dort fort, wo die letzte Belegung stattgefunden hat und wählt dann den ersten Block, der groß genug ist [@ti2_08, S.25]

### Dokumentation der ersten 8 Speicheranforderungen
1.  **A (alloc 5):** Landet in **Block I**. Pointer steht nun hinter A.
2.  **B (alloc 9):** Landet in **Block I** (Rest von 9 reichte genau). Pointer steht am Ende von Block I.
3.  **C (alloc 5):** Suche weiter ab Block II. Landet in **Block II**. Pointer steht hinter C.
4.  **D (alloc 13):** Suche weiter ab Block II. Block III zu klein. Landet in **Block IV** (16). Pointer steht hinter D.
5.  **E (free b):** Gibt B in Block I frei.
6.  **F (alloc 8):** Suche weiter ab Block IV (Rest 3). Zu klein. Landet in **Block V** (14). Pointer steht hinter F.
7.  **G (alloc 9):** Suche weiter ab Block V (Rest 6). Zu klein. Block VI (8) zu klein. Landet in **Block VII** (17). Pointer steht hinter G.
8.  **H (free f):** Gibt F in Block V frei.

### Fehlgeschlagene Anforderungen
* **J (alloc 16):** Zum Zeitpunkt der Anfrage für J steht der Pointer in Block VII (Rest 8). 
    * Block VIII (5) -> zu klein.
    * Block I (9) -> zu klein.
    * Block V (8) -> zu klein.
    * Kein Block hat 16 freie Einheiten (Block IV ist durch D belegt).
* **N (alloc 9):** Es gibt auch hier keinen Block mit einer zusammenhängenden Lücke von 9. Deswegen kann aus dem selben Grund wie in J auch hier N nicht gespeichert werden.

### Fragmentierung
G (9) belegt den Anfang von VII (17), wodurch der Rest (8) für die spätere große Anforderung J (16) nicht mehr ausreicht. Da Next-Fit nicht von vorne beginnt, werden Lücken am Anfang (wie durch `free(b)` in Block I) erst genutzt, wenn der Zeiger einmal komplett herumgelaufen ist, was hier aber aufgrund der Blockgrößenverteilung nicht effizient funktioniert.

![NextFit](screenshots\freispeicherverwaltung_nextfit.png)

![Lösung 2](screenshots\freispeicherverwaltung_loesung2.png)


## 3. Algorithmus: Best-Fit
**Prinzip:** Best-Fit sucht die gesamte Liste nach dem kleinsten freien Bereich ab, der groß genug ist. Dies schont große Lücken, erzeugt aber winzige Reste [@ti2_08, S.26].

### Dokumentation der ersten 8 Speicheranforderungen
1.  **A (alloc 5):** Sucht perfektes "Fitting". Block VIII hat Größe 5. Landet in **Block VIII**.
2.  **B (alloc 9):** Sucht kleinsten Block >= 9. Block I (14), V (14) sind die besten Kandidaten (Rest 5). Block I wird gewählt. Landet in **Block I**.
3.  **C (alloc 5):** Block I hat noch 5 frei. Das ist ein perfekter Fit. Landet in **Block I**.
4.  **D (alloc 13):** Sucht kleinsten Block >= 13. Block V (14) passt am besten (Rest 1). Landet in **Block V**.
5.  **E (free b):** Gibt B in Block I frei.
6.  **F (alloc 8):** Sucht kleinsten Block >= 8. Block II und Block VI haben Größe 8. **Block II** wird gewählt.
7.  **G (alloc 9):** Sucht kleinsten Block >= 9. Durch `free(b)` ist in Block I vorne eine Lücke von 9 entstanden. Das ist ein perfekter Fit. Landet in **Block I**.
8.  **H (free f):** Gibt F in Block II wieder frei.

### Fehlgeschlagene Anforderungen
* **O (alloc 5):** Am Ende sind alle Blöcke stark belegt:
    * I ist voll (G+C).
    * II ist belegt durch I(6), Rest 2.
    * III ist belegt durch K(3).
    * IV ist belegt durch J(16).
    * V ist belegt durch D(13), Rest 1.
    * VI ist belegt durch L(6), Rest 2.
    * VII ist belegt durch M(8)+N(9)=17. Voll.
    * VIII ist belegt durch A(5).
    * Es gibt keine Lücke der Größe 5 mehr.

### Fragmentierung
Best-Fit füllt Block I (durch B und C) und Block V (durch D) sehr effizient auf, hinterlässt aber in Block V einen Rest von 1. Da Best-Fit gezielt passende Lücken sucht (z.B. G in die Lücke von B), wird der Speicher sehr dicht gepackt. Fragmentierung entsteht hier eher in Form von sehr kleinen Restlöchern (z.B. 1 in Block V, 2 in Block II), die für fast keine Anforderung mehr nutzbar sind.

![BestFit](screenshots\freispeicherverwaltung_bestfit.png)

![Lösung 3](screenshots\freispeicherverwaltung_loesung3.png)

---

# Aufgabe 2

Wir haben zur Bearbeitung der Aufgabe die in der Aufgabenstellung gegebenen Tipps und Hinweise berücksichtigt und uns zusätzlich an der offiziellen GDB-Dokumentation orientiert. Dabei haben wir insbesondere die Abschnitte zu den verwendeten Befehlen (info, disassemble, break) genutzt. [@gdb-info] [@gdb-disassemble] [@gdb-break]

## Methode 1: Umgehung des Passwortchecks

Um die Passwortabfrage des gegebenen Programms zu umgehen, analysierten wir das Verhalten der Binärdatei mit dem GNU Debugger (GDB). Unser Ziel war es, den Kontrollfluss so zu beeinflussen, dass der Programmteil ausgeführt wird, der ausschließlich bei korrektem Passwort erreicht wird.

### 1. Start des Debuggers und Setzen eines Breakpoints

Zuerst haben wir die ausführbare Datei direkt in GDB gestartet mit `gdb ./programm`und dann da die Datei ohne Debug-Symbole kompilliert wurde, setzten wir den ersten Breakpoint auf den Eintrittspunkt main gesetzt mit Hilfe von `break main`. Dann führten wir das Programm mit `run`aus und GDB stoppte beim Eintritt in main. 

![Schritt 1](screenshots\m1_schritt1.png)

### 2. Dateianalyse und Suche nach der Passwortprüfung

Um die internen Adressen des Programms zu finden, führten wir folgenden Befehl aus zur Analyse: `info file`. In der Ausgabe fanden wir dann `Entry point: 0x404e2b`. 

![Schritt 2](screenshots\m1_schritt2.png)

Dies nutzten wir für `disassemble 0x404e2b` um den genaueren Inhalt des Assembler-Codes für die Funktion `_start` zu bestimmen. Wir arbeiteten uns weiter mit Hilfe der letzten Zeile der Ausgabe und führten dann `disassemble Øx404e41` aus um zu `_start_c`zu kommen. 

![Schritt 3](screenshots\m1_schritt3.png)

Daraufhin fand man wieder die Adresse von `<libc_start_main>` und wir konnten `disassemble 0x4054ad`ausführen um zu `main`zu gelangen. Durch die Länge der Ausgabe mussten wir mit Enter die nächsten Seiten durchblättern und fanden dann auf der dritten Seite die Adressen für `<read_password(...)>`, `<checkPassword(...)>`, `<main+457>`, `<flag>` und am wichtigsten für die Passwortüberprüfung bei `0x40555dc`.

![Schritt 4](screenshots\m1_schritt4.png)
![Schritt 5](screenshots\m1_schritt5.png)
![Schritt 6](screenshots\m1_schritt6.png)

### 3. Setzen des Breakpoints auf die Passwortprüfung

Um den Sprung in den Fehlerzweig zu stoppen und nicht die Überprüfung des Passwortes setzten wir einen Breakpoint auf die Sprunginstruktion mit `break *0x4055de`, führten dann das Programm neu mit `run` aus und gaben nach dem ersten Breakpoint `continue`zum fortsezten ein. Dann konnten wir beliebiges bei der Passwortprüfung eingeben und dann mit `jump *0x4055e4`zum ersten Befehl des korrekten Zweigs springen. Diese Info hatten wir auch aus dem Assemble-Code der main-Funktion. Zuletzt erhielten wir dann automatisch die Flag. flag{2df86a47-02e8-4db7-9551-43ae4750f7f9}

![Schritt 7](screenshots\m1_schritt7.png)

## Methode 2: Manipulation des Rückgabewerts von checkPassword()

### 1. Setzen des Breakpoints 

Wir starteten die ausführbare Datei wie zuvor wieder in GDB mit `gdb ./programm`. Da wir schon durch das vorherige Disassemblieren wissen wo wichtige Programmabschnitte sind können wir direkt aus der vorherigen Ausgabe wissen wo das Ergebnis von`checkPassword()` überprüft wird. Dies geschieht nämlich im Register AL an der Adresse`0x4055dc`, deshalb setzten wir einen Breakpoint mit Hilfe von `break *0x4055dc`.

![Schritt 1](screenshots\m2_schritt1.png)

### 2. Manipulation des Registers AL

Wir führten danach das Programm mit `run`aus bis zur Passwortabfrage und gaben wieder beliebiges ein. Nach der Eingabe stoppte das Programm wegen des Breakpoints bei der Instruktion `test %al, %al`. Der Rückgabewert von `checkPassword()` befindet sich schon in AL und 0 steht für ein falsch eingegebenes Passwort, während 1 für ein richtiges steht.Ùm das Programm glauben zu lassen, dass die Passwortüberprüfung erfolgreich war über schreiben wir das register mit `set $al = 1`. 

![Schritt 2](screenshots\m2_schritt2.png)

### 3. Fortsetzen der Programmausführung

Durch die vorherige Manipulation von AL wird der Vergleich immer als erfolgreich gewertet egal was wir eingegeben haben. Mit `continue`lassen wir das Programm weiter laufen und erhalten direkt die Flag. 

![Schritt 3](screenshots\m2_schritt3.png)