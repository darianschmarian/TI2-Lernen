# TI2 Prüfungsvorbereitung (Uni Bremen, Fachgespräch bei Olaf Bergmann)

Lernmaterial für das mündliche Fachgespräch in **Technische Informatik 2** (ca. 15–20 Min., Prüfer Olaf Bergmann oder Stephanie). Prüfung am 18.12.2026 bei Olaf mit **2,0 bestanden**, und zwar ohne viel Vorwissen: Ich hatte das Modul ein Jahr vorher belegt und kaum noch etwas im Kopf. **Das meiste habe ich in 3 Tagen gelernt**, mit genau diesem Material und Claude als Lernpartner (3-Tage-Bootcamp: Tag 1 Prozesse und Speichermedien, Tag 2 Paging und Locks, Tag 3 Semaphore, Petrinetze, Sicherheit und Netze). Es ist also machbar, wenn man konsequent erklärt, zeichnet und sich abfragen lässt statt nur zu lesen.

> Privates Repo, nur für den Freundeskreis. Die Zusammenfassungen beruhen auf Vorlesungsvideos und Folien. Bitte nicht öffentlich weitergeben.

## Was in der Prüfung drankam

**Bei mir (18.12.2026, Olaf):**
1. **Was ist ein Prozess?** (Eigenschaften, Zustände)
2. **Paging:** zu einer Hex-Adresse den Page Frame suchen, auf Papier aufzeichnen (Page-Nr. + Offset, Seitentabelle)
3. **Erzeuger/Verbraucher:** Locks an die richtigen Stellen setzen und erklären, was ein Lock/Mutex tut
4. **Shell-Befehl `a < b | c | d > e` erklären** (Umlenkung von Ein-/Ausgabe, Pipes, welcher Prozess liest/schreibt was)

**Bei Kommilitonen (Dez. 2026):**
- Prozess → Zustände → „Wer bringt einen Prozess von ready nach running?“ (Scheduler, Zeitscheibe, Timer-Interrupt)
- Page Fault erklären
- Platte vs. SSD
- Erzeuger/Verbraucher mit Locks. Lock richtig setzen reicht nicht, man muss erklären können, **was** der Mutex macht
- Petrinetz zum kritischen Abschnitt (Prüfer zeichnet, du erklärst; eher bei Olaf)
- Sichere E-Mail (öffentlicher/privater Schlüssel, hybride Verschlüsselung, Signatur)
- Semaphore (P/V bzw. E/V), URL „was ist das?“ (Protokoll, Host, Pfad reichte)

**Stil:** Verstehen und Anwenden statt Auswendiglernen. Vieles wird auf Papier skizziert. Begriffe aus der Vorlesung benutzen (Page, Page Frame, kritischer Abschnitt …). Eigene Übungsabgaben werden nicht besprochen.

## Lernpfad (ca. 3–4 Tage)

| Schritt | Was | Datei |
|---|---|---|
| 1 | Überblick: diese README (Prüfungsberichte oben) und der 3-Tage-Plan | [03_Bootcamp_Tage/00_Bootcamp_Plan.pdf](03_Bootcamp_Tage/00_Bootcamp_Plan.pdf) |
| 2 | **Hauptskript** durcharbeiten (Tag 1: Prozesse, Scheduler, Platte/SSD · Tag 2: Paging, Clock, Mutex, Erzeuger/Verbraucher · Tag 3: Semaphore, Petrinetze, E-Mail, IP, WWW) | [01_Gesamtskript/05_Gesamtskript_Tag1-3.pdf](01_Gesamtskript/05_Gesamtskript_Tag1-3.pdf) |
| 3 | Skizzen üben (Zustandsdiagramm, Paging, Clock, Erzeuger/Verbraucher, Petrinetze) | [03_Bootcamp_Tage/04_Zeichentutorials.pdf](03_Bootcamp_Tage/04_Zeichentutorials.pdf) |
| 4 | Podcast nebenbei hören (je 3–5 Min. pro Thema) | [05_Podcast/](05_Podcast/) |
| 5 | Prüfungsgespräch mit Claude als Prüfer simulieren (Prompts unten) und die offiziellen Vorbereitungsfragen durchgehen | [02_Lernzettel/fragen_katalog.txt](02_Lernzettel/fragen_katalog.txt) |
| 6 | Lücken nachschlagen in der Video-Zusammenfassung | [04_Vorlesungstranskripte/](04_Vorlesungstranskripte/) |

Nicht prüfungsrelevant: Geschichte der Betriebssysteme.

## Ordner

- **01_Gesamtskript/**: das zentrale Lernskript (Markdown + PDF, Grafiken in `fig/`). Wenn du nur eine Datei liest, dann diese.
- **02_Lernzettel/**: Lernzettel zu Prozessen/Kernel, Dateisystem/Speicher/Threads und C-Themen, Fragenkatalog (offizielle „Weitere Fragen“ aus den Tutorien), Karteikarten (`.tsv`, importierbar in Anki).
- **03_Bootcamp_Tage/**: 3-Tage-Plan, Tag 1 als PDF (Tag 2 und 3 stecken komplett im Gesamtskript), Zeichentutorials, Ergänzung aus einem Prüfungsbericht (BS, Paging mit Hex, IP, WWW).
- **04_Vorlesungstranskripte/**: alle Vorlesungsvideos nach Themen zusammengefasst (57 S.) und eine kürzere Fassung mit Stellen, wo der Dozent „kommt gern in der Prüfung“ sagt.
- **Darian/**: meine persönlichen Lernzettel (Lernplan, Antwort-Skript, Probegespräche, Bootcamp Tag 2/3 …). Enthalten Hinweise auf mein Übungsfeedback, der Stoff ist aber für alle nützlich, vor allem die Probegespräche.
- **05_Podcast/**: 17 kurze MP3-Folgen zu den Prüfungsthemen, dazu das Skript der langen Einschlaf-Folge.
- **TI2_Ordner/**: Darians kompletter TI2-Ordner vom PC (Vorlesungsfolien, Transkripte, Übungen, Podcast inkl. langer Einschlaf-Folgen). Videos über 100 MB fehlen, siehe AUSGELASSEN.md.

## Mit Claude lernen

Das Material ist so geschrieben, dass Claude damit gut arbeiten kann.

**Claude Code / Claude-Projekt:** Repo klonen bzw. die Markdown-Dateien ins Projekt laden. Die Datei [CLAUDE.md](CLAUDE.md) sagt Claude, wie es dich abfragen soll. Gute Prompts:

- „Sei Olaf Bergmann und führ mit mir ein 15-Minuten-Fachgespräch. Stell eine Frage nach der anderen, warte auf meine Antwort und hak nach wie ein Prüfer. Danach Feedback mit Note.“
- „Gib mir eine virtuelle Hex-Adresse, Seitengröße und Seitentabelle. Ich rechne den Page Frame und die physische Adresse aus, du korrigierst.“
- „Erklär mir Abschnitt 12 (Mutex) aus dem Gesamtskript so, dass ich es selbst erklären kann, und frag mich danach ab.“
- „Frag mich die Karteikarten aus `02_Lernzettel/Karteikarten_A_Themen.tsv` in zufälliger Reihenfolge ab.“

**Tipp:** Antworten laut aussprechen und auf Papier zeichnen, nicht nur lesen. In der Prüfung zählt, dass du erklären kannst, warum etwas so ist.
