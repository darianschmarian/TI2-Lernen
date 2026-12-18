# TI2-Bootcamp: Mo 14.12. abends bis Fr 18.12. vormittags
**Prüfung: Freitag, 18.12.2026, 14:00 Uhr**, Fachgespräch bei Bergmann, ca. 15–20 Min. Ersetzt den alten Tagesplan in `TI2_Themen_und_Lernplan.md` (der ging von mehr Zeit aus).

## Worauf es ankommt
Beide Kommilitonen-Prüfungen liefen fast gleich: **Prozess → Zustände → Scheduler/Zeitscheibe → Page Fault → SSD vs. Platte → Erzeuger/Verbraucher mit Locks → Petrinetz kritischer Abschnitt → ggf. sichere E-Mail**. Wer bei Nebenläufigkeit nicht erklären konnte, *was* ein Lock tut, kam nicht weiter. Bergmann lässt **erklären und skizzieren**. Laut einem neuen Bericht zweier Kommilitonen gibt es aber auch eine **Anwendungsaufgabe: Paging-Adressrechnung in Hex**. Auswendig gelernte Antworten reichen nicht, er will **Zusammenhänge** hören. Schwerpunkte laut diesem Bericht: Betriebssystem und seine Funktionen, Paging, Nebenläufigkeit (was, Problem, Lösung mit Lock), IP und Internet, WWW-Bausteine. Petrinetze kommen eher bei Olaf. Das alles steht in **Heft 08**. Seine offiziellen Vorbereitungsfragen sind die „Weitere Fragen“ der Tutorien (`fragen_katalog.txt`).

**Alles liegt im Ordner `TI2\Bootcamp`.** Pro Lerntag gibt es ein Heft (01 bis 03) mit Infos, Skizzen, Fragen und Antworten. Dazu kommen das Zeichen-Heft (04) und das Ergänzungsheft 08 zum neuen Prüfungsbericht mit allen Skizzen Schritt für Schritt. Die Hefte sind die Hauptquelle, die Verweise unten auf Antwort-Skript und Lernzettel sind zum Vertiefen.

**Die eine Methode für jeden Block:**
1. Lesen (Antwort-Skript bzw. Lernzettel), dabei **das Warum** verstehen.
2. Buch zu, **laut erklären** (Handy-Aufnahme oder Wand), als säße Bergmann gegenüber. Skizze dabei auf Papier.
3. Was hakt, nachlesen, nochmal laut. Erst dann weiter.
4. Am Ende jedes Tages: Karteikarten (`Karteikarten_A_Themen.tsv`, z. B. in Anki importieren), nur die Fragen sehen.

Podcast-Folgen (in `Podcast/`) nur für Wege und Pausen, nicht statt Laut-Erklären.

## Priorität
| Stufe | Themen | Material |
|---|---|---|
| **A (sicher drankommen)** | Prozess, Zustände, Übergänge, Scheduler · Paging, Page vs. Page Frame, Adressumsetzung, Page Fault · Clock-Hand · SSD vs. Platte · kritischer Abschnitt, Race Condition, Erzeuger/Verbraucher mit Locks · **was ein Lock tut, spin_lock vs. block_lock** · Semaphore P/V · Petrinetz kritischer Abschnitt | Antwort-Skript §1–12, Lernzettel 2, **Lernzettel 5 §1–3**, Vertiefung |
| **B (gut möglich)** | sichere E-Mail, Signatur, Zertifikat · URL · fork/exec/wait, Zombie · Kernel/User-Mode, Systemaufruf, Trap vs. Interrupt · Leser/Schreiber, Philosophen, Verklemmung · Threads vs. Prozesse | Antwort-Skript §3, §13, §14, Lernzettel 1, 4, 5 §4 |
| **C (nur Überblick)** | Dateisystem/Inode/Links/Rechte, Buffer Cache, Freispeicher (First/Best/Next-Fit), Linker, Monitore, CSP, Netze/TCP | Lernzettel 3, 4 |

## Tagesplan (Dienstag fällt aus)
Weil der Dienstag wegfällt, sind die Tage dichter. C-Themen werden nur noch über Karteikarten gestreift.

### Mo 14.12., abends (ca. 3 h): Prozesse und SSD vs. Platte
- 19:00 Antwort-Skript §0 (Gesprächstaktik) und §1–3 lesen.
- Zustandsdiagramm **aus dem Kopf** zeichnen (Vertiefung Skizze 1): Zustände, jeder Übergang mit Auslöser. Kernsatz: „Den Übergang bereit → laufend entscheidet der **Scheduler**. Jeder Prozess bekommt eine **Zeitscheibe**, läuft sie ab, kommt der **Timer-Interrupt**, der Prozess wird verdrängt und wieder bereit.“
- Laut beantworten: Was ist ein Prozess? Eigenschaften? bereit vs. blockiert? Warum geht blockiert nicht direkt nach laufend? fork/exec/wait, Zombie.
- 21:00 Antwort-Skript §7 SSD vs. Platte (Positionierzeit, Rotationsverzögerung, Fahrstuhl; SSD: keine Mechanik, blockweises Löschen, Wear Leveling). Einmal laut.
- 21:45 Karteikarten Prozesse. Schluss.

### Di 15.12.: frei
Höchstens unterwegs Podcast-Folgen 06, 09, 10 (Prozesszustände, Paging, Verdrängung) hören. Kein Muss.

### Mi 16.12. (ca. 7–8 h): Speicher und Locks
- **Block 1 (1,5 h):** Zuerst **Heft 08 §2: Hex-Adressen rechnen** (Beispiele A–C selbst nachrechnen). Dann Antwort-Skript §4–5, Lernzettel 2 §1. Page / Page Frame / Page-Nummer / Page-Frame-Nummer **immer exakt** benutzen. Adressumsetzung zeichnen (Vertiefung Skizze 2), Übung B1. Page Fault als Ablauf erzählen (Trap → gültig? → Frame frei? → ggf. zurückschreiben → laden, sleep → PTE → Befehl wiederholen).
- **Block 2 (1,5 h): Clock (Schwachstelle).** Lernzettel 2 §2, dann **Lernzettel 5 §2**. Uhr mit 8 Frames zeichnen und durchspielen. Muss sitzen: R = 0 heißt **Frame frei vermerken, Daten bleiben, Reclaim**; Uhr läuft unabhängig vom Page Fault (Freispeicherreserve); R-Bit per Valid-Bit simuliert; Zeiger zu schnell/zu langsam; zweiter Zeiger.
- *Pause, Essen*
- **Block 3 (1 h):** Antwort-Skript §8–9, Lernzettel 2 §4. Race Condition bei count++ als LOAD/ADD/STORE zeichnen (Vertiefung Skizze 4). Mehrseitige vs. einseitige Synchronisation.
- **Block 4 (1,5 h): Locks (Schwachstelle).** „Was macht ein Mutex?“ in **eigenen Worten** in 60 Sekunden aufnehmen, anhören, verbessern. Dann **Lernzettel 5 §1**: spin_lock mit exchange, block_lock mit sleep/wakeup, Lost Wakeup, die Tabelle (User-Mode / Einprozessor / Mehrprozessor), sleepl().
- **Block 5 (1,5 h):** Erzeuger/Verbraucher **auf leeres Papier**, 3-mal (Antwort-Skript §10) und zu jeder Zeile sagen, welches Problem sie löst. Prüfer-Situation nachstellen: „Prozess 1: erzeuger(), Prozess 2: verbraucher(), lösen Sie das.“ Abends Karteikarten.

### Do 17.12. (ca. 7–8 h): Semaphore, Petrinetz, B-Themen, Generalprobe
- **Block 1 (1,5 h): Semaphore (Schwachstelle).** Antwort-Skript §11, Lernzettel 2 §6. Initialwert 1 / 0 / n erklären. Erzeuger/Verbraucher mit voll(0), leer(N), mutex(1) aus dem Kopf, Reihenfolge-Verklemmung begründen. Konvoi, donnernde Herde kurz.
- **Block 2 (1,5 h): Petrinetz.** Antwort-Skript §12, Lernzettel 2 §7, **Lernzettel 5 §3**. Kritischer-Abschnitt-Netz aus dem Kopf zeichnen und erklären, warum nur einer drin ist (eine Marke, Invariante). Erzeuger/Verbraucher-Netz. Lebendig / todesgefährdet mit Bergmanns Definition.
- *Pause, Essen*
- **Block 3 (1,5 h): B-Themen + Heft 08** (BS-Funktionen, Hex-Paging-Rechnen, IP/Internet, WWW-Bausteine, roter Faden Nebenläufigkeit). Zuerst Heft 08, dann: Antwort-Skript §13 sichere E-Mail (öffentlicher/privater Schlüssel, hybrid mit Sitzungsschlüssel, Signatur, Zertifikat, S/MIME), URL-Aufbau (Lernzettel 5 §4), Kernel/User-Mode, Trap vs. Interrupt (Lernzettel 1 Stapel 5), Antwort-Skript §14 Kurzantworten.
- **Block 4 (1,5 h): Generalprobe.** Probegespräch 1 und 2 komplett laut, mit Skizzen, auf Zeit (je 20 Min). Danach **nur** die Stellen nacharbeiten, an denen du gestockt hast.
- Abends: alle Karteikarten einmal (C-Themen nur hier). Früh schlafen.

### Fr 18.12., vormittags (max. 2,5 h), keine neuen Themen
- Antwort-Skript §15 (Spickzettel) laut durchgehen.
- Drei Skizzen einmal aus dem Kopf: Zustandsdiagramm, Erzeuger/Verbraucher mit Lock, Petrinetz kritischer Abschnitt. Dazu einmal die Clock-Uhr.
- Ab 12:00 nichts Neues mehr, essen, rechtzeitig hin.

## Wenn die Zeit knapp wird
Kürzen in dieser Reihenfolge: C-Themen ganz weglassen → Probegespräch 2 weglassen → Semaphore auf „Initialwerte + E/V mit drei Semaphoren“ reduzieren → B-Themen nur über Karteikarten. **Nie kürzen:** Prozesszustände, Page Fault, Clock, SSD vs. Platte, Erzeuger/Verbraucher mit Lock, was ein Lock tut, Petrinetz kritischer Abschnitt.

## Im Gespräch
- Erst die Kernaussage in einem Satz, dann das Warum, dann ein Beispiel oder eine Skizze.
- Bergmanns Begriffe: Page / Page Frame, Page-Frame-Nummer, Reclaim, Freispeicherreserve, mehrseitige/einseitige Synchronisation, aktives/blockierendes Warten, spin_lock/block_lock, verpuffend, Lost Wakeup, Nicht-Präemption, Unterbrechungsausschluss, lebendig/todesgefährdet, Authentisierung.
- Wenn du etwas nicht weißt: laut überlegen, vom Bekannten herleiten (Antwort-Skript §0).
