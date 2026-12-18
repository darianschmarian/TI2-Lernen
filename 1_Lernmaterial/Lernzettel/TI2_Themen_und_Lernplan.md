# TI2 Fachgespräch: Themenübersicht und Lernplan
Prüfung: Fr 18.12.2026, 14:00 · Dauer 15–20 Min · zählt 70 % der Note (Übungsbetrieb 2,0 bereits bestanden)

## Was die Prüfung ist
Laut Orga-Folien (ti2-00, WiSe 26/27) ist die Prüfung ein **Fachgespräch zur Individualisierung des Übungsbetriebs**. Die offiziellen Vorbereitungsfragen sind die Folien **„Weitere Fragen“** in den Tutoriumsfolien („dienen zur … Vorbereitung auf das Fachgespräch“). Vollständige, entdoppelte Liste: `fragen_katalog.txt` (gleicher Ordner).

## Was bei Kommilitonen tatsächlich dran kam (WhatsApp-Screenshot)
1. Prozess und Prozesszustände: welche gibt es, Unterschiede
2. Paging, Page Fault
3. Speicher: Unterschied SSD vs. Massenspeicher (Platte)
4. Nebenläufigkeit: Erzeuger/Verbraucher auf Papier skizzieren und mit Locks lösen (count++ als kritischer Abschnitt)
5. Petrinetz zum kritischen Abschnitt: Stellen, Transitionen, Marken erklären; warum nur 1 Prozess im kritischen Abschnitt ist

→ Es wird **erklärt und skizziert**, nicht gerechnet. Rechnen nur zum Verstehen üben.

## Prüfungsberichte aus den WhatsApp-Audios (zwei Kommilitonen, Dez. 2026)
Ablauf war bei beiden fast gleich, ca. 20 Min:
1. **„Was ist ein Prozess?“ → Eigenschaften → Zustände.** Nachfrage: *Wie kommt ein Prozess von ready-to-run nach running? Wer entscheidet das?* Antwort: **der Scheduler** wählt aus den bereiten Prozessen aus. Jeder bekommt eine **Zeitscheibe** (z. B. 100 ms), danach wird er verdrängt (Timer-Interrupt) und wieder bereit, der Scheduler wählt den nächsten.
2. **Page Fault** erklären.
3. **Unterschied Massenspeicher (Platte) und SSD.**
4. **Erzeuger/Verbraucher** auf Papier mit Locks/Mutex lösen. Person 1 hat das Lock richtig gesetzt, konnte aber **nicht erklären, was das Lock/der Mutex eigentlich tut** → das reichte nicht. Unbedingt können: siehe „Was macht ein Mutex?“ in Lernzettel 2.
5. Je nachdem: **Petrinetz zum kritischen Abschnitt** (der Prüfer zeichnet das Netz aus der Vorlesung auf und lässt es erklären) und/oder **sichere E-Mail**: Wie stellt man sicher, dass eine Mail unterwegs nicht mitgelesen wird? (öffentlicher/privater Schlüssel, hybride Verschlüsselung, S/MIME, Signatur → Lernzettel 4, Stapel 25)
Netze kamen bei beiden nicht dran.

## Themen nach Priorität
**A: Muss sitzen (kam dran, plus eure Schwachstellen im Feedback)**
| Thema | Folienstapel | Eure Übung | Hinweis aus Feedback |
|---|---|---|---|
| Prozesse: fork/exec/wait, Zustände, Zombie, Prozessbaum | 3, 6, 7 | UEB02, UEB04 (Shell) | — |
| Kernel/User-Mode, Systemaufruf, Trap vs. Interrupt, Signale | 5 | UEB02, UEB03 | — |
| Speicherverwaltung: Segmente, First/Best/Next-Fit, Buddy, Fragmentierung | 4, 8 | UEB05 | — |
| Paging: virtuelle Adresse → Page-Nr. + Offset, Page Fault, TLB | 8, 9 | UEB06 | Begriffe **Page / Page Frame / Nummer** sauber nutzen |
| Verdrängung: FIFO, LFU, LRU, NRU, Clock-Hand (2 Zeiger) | 9 | UEB06 | Clock: Frame wird freigegeben, Daten bleiben → **Reclaim** |
| Nebenläufigkeit: kritischer Abschnitt, Race Condition, Erzeuger/Verbraucher, Leser/Schreiber, Philosophen, Deadlock | 14 | UEB07, UEB08 | UEB08: kritischer Abschnitt war falsch geschützt → genau üben |
| Locks, aktives vs. blockierendes Warten, Semaphore (P/V), ein-/mehrseitige Sync. | 16, 17, 18 | UEB08, UEB09 | UEB09 nur 0,5/3 → Semaphoren gründlich |
| Petrinetze: Komponenten, lebendig/todesgefährdet, kritischer Abschnitt, Erzeuger/Verbraucher | 20 | UEB09 A2 | kam dran |

**B: Sollte sitzen**
- Dateisystem: Struktur, Inode, Hard/Symbolic Link, Zugriffsrechte (chmod 640/511), Unix-V7-Layout, Deskriptor-/File-/Inode-Tabelle, Buffer Cache, mount (Stapel 2, 10, 11; UEB01, UEB06)
- Platte vs. SSD, Fahrstuhlalgorithmus, FFS, Konsistenz, ZFS (Stapel 12; UEB06 Armbewegungen)
- Threads vs. Prozesse, pthread_create vs. fork (Stapel 15; UEB08)
- Scheduling: Gründe für Umschaltung, Unix-Prioritäten/nice, Round Robin, Run-/Sleep-Queue (Stapel 6; UEB04)
- Shell: Pipe, Umlenkung `a<b|c|d>e`, `&` (Stapel 3; UEB02)

**C: Überblick reicht**
- Linker, Symboltabelle, Libraries, PIC (Stapel 4; UEB03)
- Geräte, Treiber, DMA, Booten (Stapel 13)
- Monitore, Nachrichtenaustausch/CSP, STM, Sockets/select (19, 21, 22)
- Netze (23, 24; UEB10), Monitore, CSP, Sockets: Überblick reicht
- ⚠ Ausnahme: **Sicherheit / sichere E-Mail (25)** kam dran → zu B hochgestuft

## Tagesplan (ca. 3–5 h pro Tag)
Methode jeden Tag: Folienstapel überfliegen (Video nur bei Unklarheit, 1,5×) → die „Weitere Fragen“ dazu **laut** beantworten → eigene Übungsabgabe dazu lesen.

| Tag | Inhalt |
|---|---|
| Do 10.12. | Stapel 1–3, 5: BS-Aufgaben, Prozess, Shell, Kernel/User, Syscall, Trap/Interrupt, Signale. UEB02/03 lesen |
| Fr 11.12. | Stapel 6–7: Scheduling, Zustände, fork/exec/wait, Zombie. UEB04 lesen. Prozesszustandsdiagramm aus dem Kopf zeichnen |
| Sa 12.12. | Stapel 4, 8–9: Adressraum, Freispeicher, Paging, Page Fault, Verdrängung, Clock. UEB05/06 + Feedback |
| So 13.12. | Stapel 14 + 16: kritischer Abschnitt, klassische Probleme, Locks. **Erzeuger/Verbraucher mit Locks auf Papier.** UEB07/08 |
| Mo 14.12. | Stapel 17–18, 20: blockierendes Warten, Semaphore, Petrinetze. UEB09 (Schwachstelle) neu durchdenken |
| Di 15.12. | Stapel 2, 10–12, 15: Dateisystem, Inode, Links, Rechte, Platte/SSD, Threads |
| Mi 16.12. | C-Themen im Überblick (13, 19, 21–25) + erstes simuliertes Prüfungsgespräch |
| Do 17.12. | Lücken schließen, 2. Probegespräch nur zu A-Themen, Skizzen wiederholen |
| Fr 18.12. | Vormittag: nur Lernzettel überfliegen, keine neuen Themen |
