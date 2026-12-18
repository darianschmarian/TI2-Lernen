---
title: Abgabe Übungsblatt 07
subtitle: Technische Informatik 2 Wintersemester 2025/26
author: Urs Beckmann, Darian Langer, Aaron Ofori-Antwi
group: C50
ctfteam: C50
tutor: Joel Köper
bibliography: bibueb07.yaml
header-includes:
  - \usepackage{float}
  - \floatplacement{figure}{H}
---

# Aufgabe 1

![Aufgabe](screenshots\watermarks_aufgabe.png)

### Gegebene Werte
* **Datenrate:** $137.200 \text{ Bit/s}$
* **Nachfüllzeit :** $290\,\mu s = 0{,}000290 \text{ s}$

### a) Puffer: 3 Byte, LWM: 0 Byte

1.  **Phase 1 (bis LWM):**
    * Menge: $3 - 0 = 3 \text{ Byte} = 24 \text{ Bit}$
    * Zeit $t_1$: $\frac{24}{137.200} \approx 0{,}00017493 \text{ s}$
2.  **Phase 2 (Vergleich):**
    * Senden LWM ($0$ Byte): $0 \text{ s}$
    * Refill: $0{,}000290 \text{ s}$
    * $\rightarrow$ Max: $0{,}000290 \text{ s}$
3.  **Gesamtzeit:** $0{,}00017493 + 0{,}000290 = 0{,}00046493 \text{ s}$
4.  **Rate:** $\frac{24}{0{,}00046493} \approx$ **51.621 Bit/s**

---

### b) Puffer: 60 Byte, LWM: 0 Byte

1.  **Phase 1 (bis LWM):**
    * Menge: $60 - 0 = 60 \text{ Byte} = 480 \text{ Bit}$
    * Zeit $t_1$: $\frac{480}{137.200} \approx 0{,}00349854 \text{ s}$
2.  **Phase 2 (Vergleich):**
    * Senden LWM ($0$ Byte): $0 \text{ s}$
    * Refill: $0{,}000290 \text{ s}$
    * $\rightarrow$ Max: $0{,}000290 \text{ s}$
3.  **Gesamtzeit:** $0{,}00349854 + 0{,}000290 = 0{,}00378854 \text{ s}$
4.  **Rate:** $\frac{480}{0{,}00378854} \approx$ **126.698 Bit/s**

---

### c) Puffer: 760 Byte, LWM: 2 Byte

1.  **Phase 1 (bis LWM):**
    * Menge: $760 - 2 = 758 \text{ Byte} = 6.064 \text{ Bit}$
    * Zeit $t_1$: $\frac{6.064}{137.200} \approx 0{,}04419825 \text{ s}$
2.  **Phase 2 (Vergleich):**
    * Senden LWM ($2 \cdot 8 = 16 \text{ Bit}$): $\frac{16}{137.200} \approx 0{,}0001166 \text{ s}$
    * Refill: $0{,}000290 \text{ s}$
    * $\rightarrow$ Max: $0{,}000290 \text{ s}$
3.  **Gesamtzeit:** $0{,}04419825 + 0{,}000290 = 0{,}04448825 \text{ s}$
4.  **Rate:** $\frac{6.080}{0{,}04448825} \approx$ **136.665 Bit/s**

---

### d) Puffer: 270 Byte, LWM: 19 Byte

1.  **Phase 1 (bis LWM):**
    * Menge: $270 - 19 = 251 \text{ Byte} = 2.008 \text{ Bit}$
    * Zeit $t_1$: $\frac{2.008}{137.200} \approx 0{,}01463557 \text{ s}$
2.  **Phase 2 (Vergleich):**
    * Senden LWM ($19 \cdot 8 = 152 \text{ Bit}$): $\frac{152}{137.200} \approx 0{,}00110787 \text{ s}$
    * Refill: $0{,}000290 \text{ s}$
    * $\rightarrow$ Max: $0{,}00110787 \text{ s}$
3.  **Gesamtzeit:** $0{,}01463557 + 0{,}00110787 = 0{,}01574344 \text{ s}$
4.  **Rate:** $\frac{2.160}{0{,}01574344} \approx$ **137.200 Bit/s**

---

### e) Minimale Größe der Low-Watermark

Damit die volle Datenrate erreicht wird, darf der Puffer während der Nachfüllzeit ($290\,\mu s$) nicht leerlaufen. Die Low-Watermark muss also groß genug sein, um diese Zeit zu überbrücken [@tutorium9].

**Bedingung:**
$$\text{Sendedauer LWM} \ge \text{Nachfüllzeit}$$

**Berechnung:**
$$\text{LWM}_{Bit} \ge 0{,}000290 \text{ s} \cdot 137.200 \text{ Bit/s} = 39{,}788 \text{ Bit}$$

**Umrechnung in Byte:**
$$\text{LWM}_{Byte} \ge \frac{39{,}788}{8} \approx 4{,}97 \text{ Byte}$$

Da Speicher nur in ganzen Bytes adressiert werden kann, muss auf das nächste ganze Byte aufgerundet werden.

**Ergebnis:** `5 Byte`

### Flagge

![Flagge](screenshots\watermarks_flag.png)


# Aufgabe 2

![Aufgabe + Flagge](screenshots\aufgabe2_loesung.png)

### Wieso ist das Ergebnis der Ausführungen nicht deterministisch?

Dadurch, dass zwei Prozesse gleichzeitig von der CPU bearbeitet werden müssen, entsteht eine verschachtelte Ausführung. Dies sorgt dafür, dass die Umschaltungen nicht mehr vorhersehbar sind, was zu einem nicht deterministischem Gesamtablauf führt. ([@ti2_14] Seite 7)

### Wie kommen die Unterschiede zustande?

Beide Prozesse greifen schreibend auf dieselbe Datei zu. Dies kann problematisch sein und zu nicht deterministischen Ergebnissen führen. ([@ti2_14] Seite 8-9)
Dazu können sich zwar die Zeitpunkte der Umschaltungen ändern, aber die grunsätzlichen Programabläufe nicht, sodass es letztenendes zu unterschiedlichen Abläufen kommt. ([@ti2_14] Seite 7) 
Welcher Inhalt am Ende sichtbar ist, hängt letztlich von der Verschachtelung (Race Condition) ab ([@ti2_14] Seite 19)

### Woran sieht man das in der Abgabe?

Man sieht den nicht-Determinismus daran, dass mehrere Endzustände möglich sind, obwohl die Prozesse sich nicht verändern. Dies liegt daran, dass sich die Prozesse überschneiden. So überschneidet zum Beispiel A1 -> B1 und A2 -> B1 und B2.
