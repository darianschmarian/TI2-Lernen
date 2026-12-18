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

## Lernpfad (ca. 3 Tage)

| Schritt | Was | Datei |
|---|---|---|
| 1 | Überblick: diese README (Prüfungsberichte oben) und der 3-Tage-Plan | [00_Bootcamp_Plan.pdf](1_Lernmaterial/Bootcamp/00_Bootcamp_Plan.pdf) |
| 2 | **Hauptskript** durcharbeiten (Tag 1: Prozesse, Scheduler, Platte/SSD · Tag 2: Paging, Clock, Mutex, Erzeuger/Verbraucher · Tag 3: Semaphore, Petrinetze, E-Mail, IP, WWW) | [05_Gesamtskript_Tag1-3.pdf](1_Lernmaterial/Gesamtskript/05_Gesamtskript_Tag1-3.pdf) |
| 3 | Skizzen üben (Zustandsdiagramm, Paging, Clock, Erzeuger/Verbraucher, Petrinetze) | [04_Zeichentutorials.pdf](1_Lernmaterial/Bootcamp/04_Zeichentutorials.pdf) |
| 4 | Podcast nebenbei hören (Kurzfolgen je 3–5 Min., Themenfolgen pro Folienstapel) | [2_Podcast/](2_Podcast/) |
| 5 | Antwort-Skript und Probegespräche lesen, dann mit Claude als Prüfer üben (Prompts unten) | [Lernzettel/](1_Lernmaterial/Lernzettel/) |
| 6 | Lücken in den Folien oder der Video-Zusammenfassung nachschlagen | [Video-Zusammenfassungen/](1_Lernmaterial/Video-Zusammenfassungen/) |

Nicht prüfungsrelevant: Geschichte der Betriebssysteme.

## Ordner

**1_Lernmaterial/**: alles, was ich zum Lernen erstellt habe. Hier anfangen.
- `Gesamtskript/`: das zentrale Lernskript (Markdown + PDF, Grafiken in `fig/`). Wenn du nur eine Datei liest, dann diese. `_Original.pdf` ist meine Fassung mit Hinweisen auf meine eigenen Übungsfehler.
- `Bootcamp/`: 3-Tage-Plan, Tag 1–3 als PDF, Zeichentutorials, Ergänzung aus einem Prüfungsbericht (BS, Paging mit Hex, IP, WWW). Quelltexte in `md/`.
- `Lernzettel/`: Themen und Lernplan, Lernzettel 1–5, Antwort-Skript, Probegespräche, Vertiefung, Fragenkatalog (offizielle „Weitere Fragen“ aus den Tutorien), Karteikarten (`.tsv`, importierbar in Anki). PDFs in `pdf/`. Wo „dein/euer Fehler in UEB…“ steht, ist mein Tutor-Feedback gemeint.
- `Video-Zusammenfassungen/`: alle Vorlesungsvideos nach Themen zusammengefasst (57 S.) und eine kürzere Fassung mit Stellen, wo der Dozent „kommt gern in der Prüfung“ sagt.

**2_Podcast/**: MP3s zum Hören, jeweils mit Text.
- `Bootcamp_Kurzfolgen/`: 17 kurze Folgen zu den Prüfungsthemen (3–5 Min.).
- `Themenfolgen/`: eine Folge pro Folienstapel plus Spezialfolgen (was der Dozent über die Prüfung sagt, Prüfungsantworten als Sprechskript), jeweils mit PDF.
- `Einschlafen/`: lange Folgen mit dem ganzen Stoff am Stück (`TI2_Podcast_Pruefungsstoff.mp3`, `Einschlaf_Podcast_TI2_Gesamt.mp3`).

**3_Vorlesung/**: Originalmaterial der Lehrveranstaltung.
- `Vorlesungsfolien/` und `Tutoriumsfolien/` (WiSe 25/26 und 26/27). Die Tutoriumsfolien enthalten die „Weiteren Fragen“ zur Prüfungsvorbereitung.
- `Videos_WiSe2425_Kurzvideos/`: die Kurzvideos zu den Folien. Die langen Live-Vorlesungen sind zu groß für GitHub, siehe `AUSGELASSEN.md`.
- `Transkripte/`: Whisper-Transkripte aller Videos und Live-Vorlesungen.

**4_Uebungen/**: Übungsblätter UEB01–UEB10.

**5_Pruefungsberichte_und_Tipps/**: Prüfungsberichte von Kommilitonen (Sprachnachrichten mit Transkript, Screenshot) und Zusammenfassungen von Studocu.

## Mit Claude lernen

Das Material ist so geschrieben, dass Claude damit gut arbeiten kann.

**Claude Code / Claude-Projekt:** Repo klonen bzw. die Markdown-Dateien ins Projekt laden. Die Datei [CLAUDE.md](CLAUDE.md) sagt Claude, wie es dich abfragen soll. Gute Prompts:

- „Sei Olaf Bergmann und führ mit mir ein 15-Minuten-Fachgespräch. Stell eine Frage nach der anderen, warte auf meine Antwort und hak nach wie ein Prüfer. Danach Feedback mit Note.“
- „Gib mir eine virtuelle Hex-Adresse, Seitengröße und Seitentabelle. Ich rechne den Page Frame und die physische Adresse aus, du korrigierst.“
- „Erklär mir Abschnitt 12 (Mutex) aus dem Gesamtskript so, dass ich es selbst erklären kann, und frag mich danach ab.“
- „Frag mich die Karteikarten aus `1_Lernmaterial/Lernzettel/Karteikarten_A_Themen.tsv` in zufälliger Reihenfolge ab.“

**Tipp:** Antworten laut aussprechen und auf Papier zeichnen, nicht nur lesen. In der Prüfung zählt, dass du erklären kannst, warum etwas so ist.
