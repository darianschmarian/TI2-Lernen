---
title: Abgabe Übungsblatt 10
subtitle: Technische Informatik 2 Wintersemester 2025/26
author: Urs Beckmann, Darian Langer, Aaron Ofori-Antwi
group: C50
ctfteam: C50
tutor: Joel Köper
bibliography: bibueb10.yaml
header-includes:
  - \usepackage{float}
  - \floatplacement{figure}{H}
---

# Aufgabe 1

![Aufgabe](screenshots\uebertragungsdauer_aufgabe.png)

## Umrechnung der Dateigröße

1.  **Umrechnung in Bytes:**
    $$800{,}057 \text{ GiB} = 800{,}057 \times 1024^3 \text{ Bytes}$$
    $$800{,}057 \times 1.073.741.824 \text{ Bytes} = 859.054.662.483{,}968 \text{ Bytes}$$

2.  **Aufrunden:**
    $$\text{Dateigröße}_{\text{Bytes}} = 859.054.662.484 \text{ Bytes}$$

3.  **Umrechnung in Bits:**
    $$\text{Dateigröße}_{\text{Bits}} = 859.054.662.484 \times 8 = 6.872.437.299.872 \text{ Bits}$$

---

## Berechnung der Übertragungsdauern

Die allgemeine Formel lautet:
$$t = \left\lceil \frac{\text{Größe in Bits}}{\text{Datenrate in bit/s}} \right\rceil$$

### a)
**Rechnung:**
    $$t = \frac{6.872.437.299.872 \text{ Bits}}{209.900 \text{ bit/s}} \approx 32.741.483{,}086... \text{ s}$$

**Ergebnis:**
    32.741.484 Sekunden

### b)
**Umrechnung Rate:**
    $$0{,}2 \text{ Gbit/s} = 0{,}2 \times 10^9 \text{ bit/s} = 200.000.000 \text{ bit/s}$$

**Rechnung:**
    $$t = \frac{6.872.437.299.872 \text{ Bits}}{200.000.000 \text{ bit/s}} \approx 34.362{,}186... \text{ s}$$

**Ergebnis:**
    34.363 Sekunden

### c)
**Umrechnung Rate:**
    $$2.103.977{,}2 \text{ kbit/s} = 2.103.977{,}2 \times 1.000 \text{ bit/s} = 2.103.977.200 \text{ bit/s}$$

**Rechnung:**
    $$t = \frac{6.872.437.299.872 \text{ Bits}}{2.103.977.200 \text{ bit/s}} \approx 3.266{,}399... \text{ s}$$

**Ergebnis:**
    3.267 Sekunden

## Flagge

![Flag](screenshots\uebertragungsdauer_flag.png)

## Aufgabe 2

### Vorgehensweise

Um das Passwort der geschützten Datei `flag.pdf` zu ermitteln, wurde zunächst der Hash-Wert des Passworts extrahiert. Dies ist notwendig, da *John the Ripper* nicht direkt auf der PDF-Datei, sondern auf dem Hash arbeitet. Hierfür wurde das Tool `pdf2john` verwendet und die Ausgabe in eine Textdatei umgeleitet:

`pdf2john flag.pdf > hash.txt`

Anschließend wurden die im Verzeichnis `/usr/share/wordlists` verfügbaren Wortlisten gesichtet. Es standen drei Listen zur Verfügung: `pw1.lst`, `pw2.lst` und `pw3.lst`.

Der Cracking-Vorgang wurde schrittweise durchgeführt:

1.  **Versuch 1:** Ein Angriff unter Verwendung der Liste `pw1.lst` lieferte kein Ergebnis.

2.  **Versuch 2:** Auch die Verwendung der Liste `pw2.lst` blieb erfolglos.

3.  **Versuch 3:** Beim Einsatz der Liste `pw3.lst` konnte das Passwort erfolgreich ermittelt werden.

Der Befehl für den erfolgreichen Versuch lautete:

`john --wordlist=/usr/share/wordlists/pw3.lst hash.txt`

Das ermittelte Passwort ist: **ti2-packer**

Um die Korrektheit des Passworts zu verifizieren und die Flag auszulesen, wurde das Tool `pdftotext` mit dem Parameter `-upw` verwendet. Das Ergebnis wurde direkt auf die Standardausgabe (`-`) geleitet:

`pdftotext -upw ti2-packer flag.pdf -`

![Konsolenverlauf](screenshots\pdf_cracking.png)

### Theoretische Hintergründe

**Art des Angriffs**

Der durchgeführte Angriff *John the Ripper* wird als **"Wordlist mode"** bezeichnet. Dieser Modus wird verwendet, wenn ein Wörterbuch oder eine andere Datei mit einer Liste von Wörtern vorliegt, die man ausprobieren möchte [@openwall_doc].

**Vorgehensweise des Tools**

1.  **Einlesen:** Das Tool liest Wörter aus der angegebenen Datei (der Wortliste) ein.
2.  **Prüfung:** Diese Wörter werden als Passwort-Kandidaten verwendet. Das Tool probiert sie als Passwörter aus. Technisch bedeutet dies, dass der Hash des Kandidaten berechnet und mit dem Hash der Ziel-Datei verglichen wird.
3.  **Regeln (Optional):** Falls aktiviert, können zusätzlich "Wordlist rules" angewendet werden, um die eingelesenen Wörter zu modifizieren (z. B. Groß-/Kleinschreibung ändern), bevor sie geprüft werden. In diesem Versuch wurden jedoch keine speziellen Regeln explizit aktiviert, sondern die Liste direkt verwendet.
