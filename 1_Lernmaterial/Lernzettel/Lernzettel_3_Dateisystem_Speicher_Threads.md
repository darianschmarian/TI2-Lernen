# Lernzettel 3: Dateisystem, Speicherverwaltung, Linker, Threads
Folienstapel 2, 4, 8, 10, 11, 15 · eure Übungen: UEB01 (Dateisystem), UEB03 (Linker), UEB05 (Freispeicher), UEB06 (Dateitabellen), UEB07 (nebenläufige Dateizugriffe), UEB08 (Threads)
Priorität B: sollte sitzen, aber nach Lernzettel 1 und 2.

## Stapel 2: Unix-Dateisystem aus Nutzersicht
**Struktur:** Hierarchischer Verzeichnisbaum ab der Wurzel `/`. Verzeichnisse sind selbst Dateien, die Einträge (Name → Inode-Nummer) enthalten. Weitere Dateisysteme werden per mount an Verzeichnisse angehängt.
**Eindeutig auffinden:** absoluter Pfad ab `/`, oder relativ zum aktuellen Verzeichnis (`.`, `..`). Intern eindeutig über (Gerät, Inode-Nummer).
**Hard Link:** zusätzlicher Verzeichniseintrag, der auf **dieselbe Inode** zeigt. Gleichberechtigt mit dem Original, der Link-Zähler in der Inode zählt mit, Datei wird erst bei Zähler 0 gelöscht. Nur innerhalb eines Dateisystems, nicht auf Verzeichnisse.
**Symbolic Link:** eigene kleine Datei, die einen **Pfadnamen** enthält. Geht über Dateisystemgrenzen und auf Verzeichnisse, kann aber ins Leere zeigen (dangling), wenn das Ziel gelöscht wird.
**Wirklich ein Baum?** Nein. Durch Hard Links hat eine Datei mehrere Eltern → gerichteter azyklischer Graph. Mit `..` und symbolischen Links entstehen sogar Zyklen. (Hard Links auf Verzeichnisse sind verboten, um echte Zyklen zu vermeiden.)
**Geräte als Dateien (/dev):** Eine einheitliche Schnittstelle (open, read, write, close) für alles. Programme müssen Geräte nicht kennen, Umlenkung funktioniert auch auf Geräte, Zugriffsschutz über normale Dateirechte.
**Ein-/Ausgabeumlenkung:** stdin (0), stdout (1), stderr (2) werden statt aufs Terminal auf eine Datei oder Pipe gelegt: `<`, `>`, `>>`, `2>`, `|`. Die Shell macht das im Kindprozess zwischen fork und exec (mit dup2).
**Zugriffsrechte:** r, w, x jeweils für Eigentümer (u), Gruppe (g), Andere (o). Bei Verzeichnissen: r = auflisten, w = Einträge anlegen/löschen, x = betreten/durchsuchen. Dazu Sonderbits setuid, setgid, sticky.
- `chmod 640 bla` = rw- r-- --- → Eigentümer lesen+schreiben, Gruppe lesen, Andere nichts.
- `chmod 511 blub` = r-x --x --x → Eigentümer lesen+ausführen, Gruppe und Andere nur ausführen. Bei einem Shell-Skript können Gruppe/Andere es trotzdem nicht ausführen, weil die Shell es dafür lesen muss. Ein Binärprogramm geht.
**Shell-Datei ausführbar machen:** `chmod +x datei` (bzw. `chmod u+x`).
**`mv *.pdf bla`:** Die Shell expandiert `*.pdf` zu allen PDF-Dateien. Ist bla ein Verzeichnis, werden alle hineinverschoben. Sonst Fehler bei mehr als einer Datei.

## Stapel 4: Adressraum, Linker
**Segmente des Adressraums:**
- *Text*: Programmcode, nur lesbar, zwischen Prozessen teilbar, feste Größe.
- *Data*: initialisierte globale/statische Variablen. *BSS*: uninitialisierte, mit 0 gefüllt.
- *Heap*: dynamischer Speicher (new/malloc), wächst nach oben (brk/mmap).
- *Stack*: wächst nach unten, für Funktionsaufrufe.
**Wachstum beim Ablauf:** Text, Data, BSS bleiben gleich. Heap wächst bei Allokation (schrumpft selten). Stack wächst und schrumpft mit der Aufruftiefe.
**Wozu der Stack?** Rücksprungadressen, lokale Variablen, Parameter, gesicherte Register. Ein Stack-Frame pro Funktionsaufruf, ermöglicht Rekursion.
**Bibliotheken:** wiederverwendbare, vorübersetzte Funktionen (libc). Statisch: in das Programm kopiert. Dynamisch (Shared Libraries): erst beim Laden eingebunden, nur einmal im Speicher, Updates ohne Neuübersetzen.
**Linker:** fügt Objektdateien (.o) und Bibliotheken zu einem ausführbaren Programm zusammen, **löst Symbole auf** (Aufruf von `printf` → Adresse) und **reloziert** (passt Adressen an die endgültige Lage an). ⚠ Euer Tutor-Hinweis UEB03: .o-Dateien enthalten **keinen Quellcode**, sondern Maschinencode + Symboltabelle + Relokationsinformationen.
**Position Independent Code:** Code verwendet nur relative Adressen → kann an beliebiger Adresse liegen, ohne angepasst zu werden. Deshalb kann **dieselbe physische Kopie** einer Shared Library in verschiedenen Prozessen an verschiedenen virtuellen Adressen eingeblendet werden.
**Symboltabelle beim Assemblieren:** ordnet symbolischen Namen (Labels, Variablen, Funktionen) Adressen zu. Nötig für Vorwärtsreferenzen (Sprung zu einem Label, das erst später kommt → zwei Durchläufe) und damit der Linker externe Symbole auflösen kann.

## Stapel 8: Freispeicherverwaltung (UEB05)
- **First Fit:** erste ausreichend große Lücke. Schnell, aber am Anfang sammeln sich kleine Reste.
- **Next Fit:** wie First Fit, sucht aber ab der letzten Fundstelle weiter. Verteilt besser, nicht unbedingt weniger Verschnitt.
- **Best Fit:** kleinste passende Lücke. Muss die ganze Liste durchsuchen (langsam) und hinterlässt viele winzige, unbrauchbare Reste.
- (Worst Fit: größte Lücke, damit der Rest noch nutzbar bleibt.)
- **Buddy-Algorithmus:** Speicher in Blöcken von Zweierpotenzen. Anfrage wird auf die nächste Zweierpotenz aufgerundet. Ein großer Block wird so lange halbiert (zwei „Buddies“), bis er passt. Bei Freigabe wird geprüft, ob der Buddy auch frei ist, dann werden beide wieder verschmolzen. Schnelles Verschmelzen, aber **interne** Fragmentierung durch das Aufrunden.
- **Interne Fragmentierung:** verschwendeter Platz *innerhalb* eines zugeteilten Blocks (Buddy-Aufrundung, letzte Seite beim Paging, Dateisystemblöcke).
- **Externe Fragmentierung:** genug freier Speicher insgesamt, aber in vielen kleinen, nicht zusammenhängenden Lücken (variable Zuteilung, Segmentierung). Abhilfe: Kompaktifizieren oder Paging.

## Stapel 10: Dateisystem intern
**Komponenten:** Superblock (Verwaltungsdaten: Größe, Anzahl Inodes, Freispeicher), Inodes (Metadaten pro Datei), Datenblöcke, Verzeichnisse (Name → Inode), Freispeicherverwaltung.
**Unix-V7 auf der Platte:** Bootblock | Superblock | Inode-Liste | Datenblöcke.
**Freispeicherliste über Indirektblöcke:** Der Superblock enthält nur eine kleine Liste freier Blöcke. Deren erster Eintrag zeigt auf einen freien Block, der selbst wieder eine Liste freier Blöcke enthält, usw. So braucht die Verwaltung keinen extra Platz (sie steckt in den freien Blöcken selbst), und es ist immer nur ein kleiner Teil im Speicher.
**Inode enthält:** Dateityp und Rechte, Eigentümer (UID) und Gruppe (GID), Größe, Zeitstempel (Zugriff, Änderung, Inode-Änderung), Link-Zähler, **Blockadressen** (in V7: 10 direkte, 1 einfach, 1 zweifach, 1 dreifach indirekter Block). **Nicht** den Dateinamen.
**Verzeichnisdatei enthält:** Einträge aus (Inode-Nummer, Dateiname). In V7 je 16 Byte: 2 Byte Inode-Nr. + 14 Zeichen Name.
**Zugriffsoperationen:**
- `open(pfad, modus)`: Pfad Komponente für Komponente auflösen, Rechte prüfen, Inode in den Speicher laden, Eintrag in File-Tabelle, liefert **Filedeskriptor** (kleinste freie Zahl in der Deskriptortabelle).
- `read(fd, buf, n)` / `write(fd, buf, n)`: ab aktuellem Offset lesen/schreiben, Offset wird weitergeschoben.
- `lseek(fd, offset, whence)`: Offset versetzen, ohne zu lesen.
- `close(fd)`: Deskriptor freigeben, Referenzzähler senken.
Der Filedeskriptor ist der **Index in die Deskriptortabelle** des Prozesses, alle weiteren Aufrufe nutzen ihn statt des Pfads.
**`mount()`:** hängt das Dateisystem eines Geräts an ein Verzeichnis (Mount-Point) im bestehenden Baum. Der Kern merkt sich das in der Mount-Tabelle. Beim Auflösen eines Pfads wird an der Stelle in die Wurzel des eingehängten Dateisystems gewechselt, der alte Inhalt des Verzeichnisses ist so lange verdeckt.

## Stapel 11: Kern-Datenstrukturen (UEB06 Dateitabellen)
- **Deskriptor-Tabelle** (pro Prozess, in der User-Struktur): fd → Eintrag in File-Tabelle. Wird bei fork kopiert.
- **File-Tabelle** (systemweit): ein Eintrag pro `open()`. Enthält **Offset**, Zugriffsmodus, Referenzzähler, Zeiger auf Inode-Tabelle.
- **Inode-Tabelle** (systemweit): eine Kopie jeder geöffneten Inode im Speicher, auch wenn sie mehrfach geöffnet ist.
**Kleine Aufgabe aus den Tutorien (fork vor/nach open):** Öffnen beide Prozesse nach fork jeweils selbst → zwei File-Tabellen-Einträge, getrennte Offsets → beide lesen die **ersten** 100 Bytes. Wird vor fork geöffnet → gemeinsamer File-Tabellen-Eintrag, **gemeinsamer Offset** → der eine liest Byte 0–99, der andere 100–199. (→ Hängt mit UEB07 zusammen: dort überschrieben sich zwei Prozesse gegenseitig Teile einer Datei.)
**Buffer Cache:** hält Plattenblöcke im Hauptspeicher. Wiederholte Zugriffe ohne Plattenzugriff, Schreiben verzögert und gesammelt (delayed write), Read-ahead bei sequentiellem Lesen, gemeinsame Kopie für alle Prozesse. Risiko: Datenverlust bei Absturz (deshalb `sync`).
**mmap():** Datei in den virtuellen Adressraum einblenden. Zugriff wie auf Speicher (keine read/write-Aufrufe, kein Kopieren zwischen Kern und Nutzerpuffer), Laden nur der benutzten Seiten per Page Fault, mehrere Prozesse können dieselbe Datei als Shared Memory nutzen.

## Stapel 12 (Rest): Konsistenz, ZFS
**Inkonsistenzen:** Block gleichzeitig frei und belegt, Block in zwei Dateien, Link-Zähler stimmt nicht mit Anzahl der Verzeichniseinträge überein, Inode belegt aber in keinem Verzeichnis. **Entstehen** durch Absturz/Stromausfall mitten in einer Operation, die mehrere Blöcke ändert (Buffer Cache noch nicht geschrieben). **Erkennen/Beheben:** `fsck` beim Booten (alle Inodes und Blöcke durchzählen und abgleichen), besser Journaling (Änderungen erst ins Log) oder Copy-on-Write.
**ZFS:** Copy-on-Write (nie überschreiben, immer neu schreiben → immer konsistent, billige Snapshots), Prüfsummen für alle Daten und Metadaten (erkennt stille Datenfehler, Selbstheilung bei Redundanz), Speicherpools statt fester Partitionen, integriertes RAID, sehr große Kapazitäten.

## Stapel 15: Threads (UEB08)
**Thread:** eigener Ausführungsstrang innerhalb eines Prozesses. Eigener Befehlszähler, eigene Register, **eigener Stack**. Teilt mit den anderen Threads des Prozesses den Adressraum (Code, globale Daten, Heap) und die offenen Dateien.
**Anwendungsbeispiel:** Webserver: ein Thread nimmt Verbindungen an, je ein Worker-Thread bearbeitet eine Anfrage. Wenn einer auf die Platte wartet, laufen die anderen weiter. Oder Editor: Eingabe, Rechtschreibprüfung und automatisches Speichern parallel.
**Thread vs. Prozess:** Prozess = eigener Adressraum + Betriebsmittel (Einheit des Schutzes). Thread = Einheit der CPU-Zuteilung innerhalb eines Prozesses. Threads: billiger zu erzeugen und umzuschalten, kommunizieren direkt über gemeinsame Variablen, aber **kein Schutz** voreinander → kritische Abschnitte nötig (genau euer zaehlen.cc).
**pthread_create vs. fork:** fork *kopiert* den ganzen Prozess, das Kind läuft an derselben Stelle weiter (Rückgabe 0). pthread_create (bzw. `std::thread`-Konstruktor) erzeugt einen neuen Thread im **selben** Adressraum, der eine **übergebene Funktion** startet. Es gibt nichts zu kopieren, weil alles geteilt wird. Entsprechungen: `pthread_join()`/`t.join()` ≈ `wait()`, `pthread_exit()`/Ende der Funktion ≈ `exit()`.
