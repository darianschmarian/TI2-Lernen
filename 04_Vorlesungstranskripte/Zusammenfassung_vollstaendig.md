# TI2: Zusammenfassung der Vorlesungstranskripte nach Themen

Prüfung: Fachgespräch Fr 18.12.2026, 14:00 · ca. 15–20 Min · 70 % der Note

**Quellen:** **Alle 79 Kurzvideos** zu den Folien (Stapel 00–26) vollständig zusammengefasst, in der Reihenfolge der Themen. Die Live-Vorlesungen WiSe 25/26 und WiSe 26/27 behandeln dieselben Stapel. Sie wurden nach Prüfungshinweisen und Betonungen durchsucht (Abschnitt 0) und dort eingearbeitet, wo sie etwas ergänzen, aber nicht ein zweites Mal komplett nacherzählt. Wo Videos dasselbe Thema behandeln, ist alles zu **einer** Erklärung zusammengeführt. Die Prüfungsberichte der Kommilitonen (WhatsApp) sind eingearbeitet, siehe `TI2_Themen_und_Lernplan.md`.

**Aufbau pro Thema:** Kernidee → Erklärung mit dem *Warum* → was der Dozent betont → typische Prüferfrage mit Musterantwort (so formuliert, dass du sie laut sagen kannst).

---

## 0. Was der Dozent selbst über die Prüfung sagt

Ich habe alle Transkripte nach „Prüfung, Fachgespräch, Klausur, wichtig, gerne gefragt, merken Sie sich …“ durchsucht. Ergebnis: Der Dozent sagt in den Vorlesungen **nie** „das kommt in der Prüfung dran“. Die einzigen direkten Aussagen stehen im Orga-Video (Stapel 00) und im Ausblick (Stapel 26):

- **Grundlage des Fachgesprächs** sind „der Stoff der Übungszettel und natürlich auch die Frage-Listen in den Folien, wobei ich nicht genau diese Fragen stellen werde. Wer diese allerdings gut beantworten kann, ist auf jeden Fall gut vorbereitet.“ (Stapel 26)
- **Typische Aufgaben:** „ein bestimmtes Konzept erläutern oder auf ein einfaches Szenario anwenden“, vergleichbar mit den **kleinen Aufgaben am Ende jedes Folienteils** (Prozessbaum zeichnen, Scheduling-Tabelle füllen, Adresse umrechnen …).
- Die Verständnisfragen am Ende jedes Teils sind laut Stapel 01 „eine Hilfe bei der Vorbereitung auf das Fachgespräch“.
- Wiederholung (falls nicht bestanden): einzeln, ca. 15 Minuten, im Sommersemester.

**Was er in den Vorlesungen mit „ganz wichtig ist …“ hervorhebt** (das sind die Stellen, an denen er selbst Gewicht legt; sie sind unten im jeweiligen Thema eingebaut):
- Prozessumschaltung bedeutet **immer**, dass Betriebssystem-Code aktiviert wird (Kernel-Mode).
- Bei Paging: die **Nummer der Page steht nicht im Page-Table-Eintrag**, sie ist der Index.
- Das **Working Set** eines Prozesses soll immer im Hauptspeicher sein.
- Bei Locks: **was als kritisch gilt, muss vollständig zwischen lock und unlock stehen**; das Mutex-Objekt muss **global** (für alle Beteiligten dasselbe) sein; auch wenn eine Bedingung nicht erfüllt ist, muss der kritische Abschnitt **wieder verlassen** (unlock) werden.
- Wakeup muss auf **genau demselben** Ereignis/Objekt passieren, auf dem geschlafen wurde.
- Der Dateiname steht **nicht im Inode**, sondern im Verzeichnis.
- Zertifikate: immer prüfen, ob das Zertifikat **noch gültig** ist und ob man der CA vertraut.

---

## 1. Was ist ein Betriebssystem? Warum Unix? (Stapel 1)

### Aufgaben eines Betriebssystems
Anwendungsprogramme müssen auf Hardware (CPU, Hauptspeicher, Platten, Terminal, Drucker, Netz) zugreifen. Deren Schnittstellen sind **stark hardwareabhängig**. Würde jede Anwendung direkt darauf zugreifen, wäre sie kompliziert und an die konkrete Hardware gebunden. Das Betriebssystem ist **hardwarenahe Software** dazwischen:
1. **Abstraktion / virtuelle Maschine**: geräteunabhängige, vereinfachte Schnittstelle für die Anwendungen; der echte Gerätezugriff wird **gekapselt**. Gerätesteuerung und -überwachung macht das BS selbst.
2. **Langfristige Datenhaltung** (Dateisystem).
3. **Betriebsmittelverwaltung** im Mehrprogramm-/Mehrbenutzerbetrieb: Hardware den Programmen zuteilen, ohne dass sie sich in die Quere kommen; ggf. Abrechnung.
4. **Schutz**: Programme dürfen nur auf Ressourcen zugreifen, für die sie berechtigt sind.

Die Komplexität wird dadurch nicht kleiner, sondern **ins BS verlagert**. Vieles BS-nahe läuft nicht im Kern, sondern in **Dienstprogrammen** (Separation of Concerns). Anforderungen: zuverlässig, benutzerfreundlich, wartbar, flexibel, leistungsfähig, bezahlbar.

### Geschichte (kurz)
- ~1960: **Lochkartenstapel**, ein Job nach dem anderen, Programm hat die ganze Hardware exklusiv; kaum BS nötig.
- Ab 1960er: **Mehrfachstapelbetrieb (Batch)**: bessere Auslastung teurer Hardware, braucht Verwaltung der CPU-Zeit. Nachteil: keine Interaktion, riesige Antwortzeiten.
- Ab Mitte 60er: **Dialogbetrieb / Time-Sharing**: viele Nutzer an Terminals teilen sich einen Rechner → echter Mehrbenutzerbetrieb, Ressourcenverwaltung und Schutz nötig. Erste große BS (OS/360, Multics), zu komplex, fehlerhaft.
- Ab Anfang 70er: **Unix**, deutlich einfacher. 80er: PCs (anfangs ohne Mehrbenutzer).
- Spätere Ergänzungen: **Netzwerkbetriebssysteme** (Client/Server), **Mehrprozessor-/verteilte BS**, **Echtzeitbetriebssysteme** für eingebettete Systeme (Auto, Flugzeug).

### Warum Unix als Beispiel?
Urvater vieler heutiger BS (Linux/Android, macOS/iOS über BSD + Mach), universelles Time-Sharing- und Netzwerk-BS, herstellerunabhängig, früh in **C** geschrieben, Quellcode verfügbar, **übersichtliche Kernkonzepte**. Nachteile: real und nicht perfekt (Sicherheit, keine GUI/Echtzeit im Original, viele Versionen). Geschichte: Thompson & Ritchie (Bell Labs, ~1969, PDP-11), 1972/73 in C neu, Zweige **System V** (AT&T, kommerziell) und **BSD** (Berkeley: C-Shell, vi), SunOS, viele Herstellervarianten → Standardisierung der Systemaufrufe durch **POSIX**; freie BSDs; Linux (eigener Kern mit Unix-Konzepten).

### Drei Grundbegriffe
- **Prozess** = Programm in Ausführung, für den Kern eine verwaltete Einheit (Zustand, Daten, Kontrollfaden). Dasselbe Programm kann mehrfach laufen → verschiedene Prozesse.
- **Datei** = langlebiges Datenobjekt mit eindeutigem Namen, in **Verzeichnissen** hierarchisch organisiert.
- **Kommando-Interpreter (Shell)** = zeilenorientierte Nutzerschnittstelle: Prompt `$`, Kommando, Ausgabe, nächster Prompt.

**Prüferfrage: „Wozu braucht man ein Betriebssystem?“**
> Damit Anwendungen nicht selbst mit der hardwareabhängigen Ansteuerung jedes Geräts umgehen müssen: Das BS bietet eine einheitliche, abstrakte Schnittstelle (Systemaufrufe), verwaltet die Betriebsmittel zwischen mehreren Programmen und Nutzern, sodass sie sich nicht stören, schützt Ressourcen vor unberechtigtem Zugriff und speichert Daten dauerhaft in einem Dateisystem.

---

## 2. Dateisystem aus Nutzersicht (Stapel 2)

### Dateien und Namen
- Für Unix ist eine Datei **nur eine Folge von Bytes**; Struktur (C-Code, Text, Bild) interessiert Unix nicht. Zugriff: Startposition + Anzahl Bytes.
- Dateiname: beliebige Zeichen außer `/` und Nullbyte. Endungen wie `.c` sind nur Konvention für Anwendungen.
- Kommandos: `rm`, `mv`, `cp`, `cat`, `more/less`, Editor zum Erzeugen.

### Verzeichnisse
- Hierarchie ab der **Wurzel `/`**. Vollständiger Name = **absoluter Pfad** (`/home/ute/ti2/ueb1`). **Relativer Pfad** bezogen auf das **Arbeitsverzeichnis** (`pwd`, `cd`); `.` = aktuelles, `..` = übergeordnetes Verzeichnis; `~` bzw. `~egon` = Heimverzeichnis (Shell-Konvention).
- `ls` (Optionen: `-a` auch Punktdateien wie `.emacs`, `-l` lang, `-t` nach Datum), `mkdir`, `rmdir` (nur leere Verzeichnisse).

### Links
- **Hard Link** (`ln alt neu`): ein **zusätzlicher Name** für dieselbe Datei. Folgen: Das Dateisystem ist kein Baum, sondern ein **gerichteter Graph**; benannt sind eigentlich die **Kanten**, nicht die Knoten (daher steht der Name auch nicht im Inode). `rm` löscht nur einen **Namen**; die Datei verschwindet erst, wenn kein Name mehr existiert (Link-Zähler 0). Hard Links **nur auf Dateien, nicht auf Verzeichnisse** → keine Zyklen, einfachere Algorithmen.
- **Symbolic Link** (`ln -s`): eigene kleine **Link-Datei**, die den **Pfadnamen** des Ziels enthält; auch für Verzeichnisse möglich. Wird das Original gelöscht, zeigt der Link ins Leere (Unix prüft das nicht).

### Dateiarten (`ls -l`, erste Spalte)
`-` normale Datei (plain file) · `d` Verzeichnis (Datei mit Namen anderer Dateien; nur indirekt per mv/rm/mkdir änderbar) · `l` symbolischer Link · `b` Block-Gerätedatei · `c` Zeichen-Gerätedatei · `s` Socket · `p` Named Pipe.
- Geräte sind **Gerätedateien** (meist unter `/dev`) mit **Major Number** (Geräteklasse/Treiber) und **Minor Number** (konkretes Gerät). Vorteil: Geräte haben Dateinamen und nutzen dieselben Systemaufrufe `read/write`.
- Typische Verzeichnisse: `/home`, `/tmp`, `/usr/bin`, `/usr/lib`, `/usr/man`, `/dev`, `/etc`.

### Ein-/Ausgabeumlenkung
- Programme lesen von **stdin** (Deskriptor 0, Standard Tastatur), schreiben auf **stdout** (1, Bildschirm) und **stderr** (2, Bildschirm).
- `date > blar` (überschreiben), `date >> blar` (anhängen), `sort < huhu`, `2> error`.
- Umgesetzt über die **Deskriptortabelle** des Prozesses: Die Shell biegt Eintrag 0/1 auf Dateien um, das Programm schreibt weiter auf „1“ und merkt nichts. `open` liefert den nächsten freien Deskriptor (z. B. 3).
- Der Shell-Prozess selbst liest das Kommando per `read` vom Terminal (tty); die Ausführung macht ein **zweiter Prozess** (Kindprozess, Stapel 3).

### Zugriffsschutz
- Jede Datei hat einen **Besitzer (UID)** und eine **Gruppe**. Rechte für **user / group / others**, je **r w x** → 9 Bits, als Oktalziffern: `chmod 751 datei` = rwx r-x --x. Beispiele: 644 = rw-r--r--, 640 = rw-r-----, 755 = rwxr-xr-x.
- **umask** legt fest, welche Rechte neue Dateien **nicht** bekommen (typisch 022 → 755 bzw. 644).
- `chgrp`, `chown` (oft verboten), symbolische Syntax `chmod g+w datei`, `chmod o-rwx`, `u=rwx`.
- Nutzer: eine Primärgruppe + bis zu 16 Sekundärgruppen.
- **Bei Verzeichnissen**: r = Einträge lesen (`ls`), w = Einträge ändern (anlegen, `rm`, `mv`), **x = auf die Dateien darin zugreifen** (durchsuchen). Nur x ohne r: Zugriff nur, wenn man den Namen kennt. w am Verzeichnis erlaubt Löschen einer Datei, auch wenn man die Datei selbst nicht schreiben darf.
- Drei Zusatzbits (12 Bits insgesamt):
  - **Set-User-ID** bei ausführbaren Dateien: Programm läuft mit den Rechten des **Besitzers** der Programmdatei (Beispiel `lpr`: muss die Datei des Aufrufers lesen und sie in den Spool-Bereich des Besitzers „daemon“ schreiben).
  - **Set-Group-ID** bei Verzeichnissen: neue Dateien erben die Gruppe des Verzeichnisses.
  - **Sticky Bit** bei gemeinsamen Verzeichnissen wie `/tmp`: man darf nur **eigene** Dateien löschen.
  - In `ls -l` als `s` bzw. `t` an Stelle des x.
- `ls -l` zeigt: Typ+Rechte, **Link-Zähler**, Besitzer, Gruppe, Größe, Datum, Name.

**Prüferfrage: „Was bedeuten die Rechte 640, und was bedeutet das x-Recht bei einem Verzeichnis?“**
> 640 heißt: Besitzer lesen und schreiben (6 = 110), Gruppe nur lesen (4 = 100), alle anderen nichts. Bei Verzeichnissen ist x kein Ausführen, sondern das Recht, auf die Dateien darin zuzugreifen bzw. das Verzeichnis zu durchqueren; r erlaubt nur, die Namen aufzulisten.

---

## 3. Prozesse aus Nutzersicht und die Shell (Stapel 3)

### Kernidee
Ein Prozess ist ein Programm in Ausführung, das vom BS verwaltet wird. Auch die **Shell ist nur ein Prozess**: Sie liest ein Kommando, erzeugt dafür einen **Kindprozess** und wartet (oder nicht). So entsteht eine **Prozesshierarchie** (Baum: `init` → `login` → `bash` → Kinder …). Nur wenige Kommandos laufen in der Shell selbst, z. B. `cd`, weil es den Zustand *der Shell* (ihr Arbeitsverzeichnis) ändern muss. Ein Kindprozess könnte das nicht.

### Vordergrund und Hintergrund
- **Vordergrund** (`date`): Die Shell gibt die Kontrolle über die Tastatur an das Kind ab und wartet auf dessen Ende. Erst dann erscheint wieder der Prompt `$`. Es läuft immer nur ein Kommando, was z. B. bei einem langen Compilerlauf lästig ist.
- **Hintergrund** (`cc prog.c &`): Die Shell gibt sofort wieder einen Prompt aus. Die Shell hat dann mehrere Kinder gleichzeitig.
- Hintergrund passt nur für Programme, die **nicht von der Tastatur lesen** (ein `sort &` ohne Datei wird angehalten, weil es keine Tastatur bekommt) und möglichst **nicht auf den Bildschirm schreiben** (sonst mischen sich die Ausgaben). In Fenstersystemen bekommt jedes Programm ein eigenes Fenster, damit entschärft sich das Problem.

### Prozessverwaltung an der Shell
- **Ctrl-Z** schickt das Signal **SIGSTOP/SIGTSTP**: Der Vordergrundprozess wird *angehalten* (nicht beendet). **Ctrl-C** schickt **SIGINT** und bricht ihn typischerweise ab (was genau passiert, entscheidet der Prozess). Danach bekommt die Shell die Tastatur zurück. Das Kind meldet sich mit **SIGCHLD** beim Vater, der dadurch wieder aktiv wird.
- `fg` / `bg` setzen einen gestoppten Job im Vorder- bzw. Hintergrund fort (die Shell schickt **SIGCONT**). `wait` wartet, bis alle Hintergrundkinder fertig sind.
- **Zwei Nummernräume:** Die **Jobnummer** (`jobs`, `%2`) gehört der Shell. Die **PID** (`ps`) vergibt der Unix-Kern. `ps -e` zeigt alle Prozesse, `-f` zusätzlich Besitzer, Startzeit und **PPID** (daraus ergibt sich der Baum), `-l` zeigt Zustand, Priorität, Größe usw.
- `kill -STOP %1` bzw. `kill -KILL 4711` schickt einem Prozess ein **Signal**.

### Signale (erste Sicht)
Ein Signal ist die **Meldung einer Ausnahmesituation an einen Prozess**, also eine sehr einfache Form der Interprozesskommunikation. Der Empfänger bekommt eine Information und wird zu einer Reaktion veranlasst (abbrechen, anhalten, weitermachen). Normale Zeichen von der Tastatur gehen an den Vordergrundprozess. **Steuersequenzen fängt das BS ab und wandelt sie in Signale um.**

### Pipes
Ziel: Die Ausgabe von `date` soll die Eingabe von `lpr` werden. Schlechte Lösungen sind abtippen oder der Umweg über eine Datei (`date > blubb; lpr < blubb`). Die gute Lösung ist **`date | lpr`**: ein Kommunikationskanal im Kern. Der eine Prozess schreibt sequenziell hinein (`write`), der andere liest sequenziell heraus (`read`). **Lesen kann schon beginnen, bevor das Schreiben fertig ist.** Es lässt sich aber nur lesen, was schon drin ist. Pipes lassen sich mit Umlenkung kombinieren, z. B. `cat f1 f2 | sort > f3`.

### Effizient mit der Shell arbeiten (Stapel 3.3)
- **History:** `history`, Pfeiltasten, `!!` (letztes Kommando), `!n`, `!-2`, `!r` (letztes Kommando, das mit r beginnt), `!!:2` (Token 2 des vorigen Kommandos; Token 0 ist der Kommandoname, `$` der letzte Parameter).
- **Wildcards:** `*` steht für eine beliebige Zeichenfolge (auch leer), `?` für genau ein Zeichen, `[abc]` und `[a-z]` für Alternativen, `~` für das Heimverzeichnis. Beispiel: `mv *.c C` verschiebt alle C-Dateien. Sonderzeichen und Leerzeichen in Dateinamen schützt man mit `"…"` oder `\`.
- **Umgebungsvariablen:** `h=rechner.uni-bremen.de`, später `ssh $h`. Man legt sie in `.bash_profile` ab, und sie werden an Kindprozesse **vererbt** (z. B. der Standarddrucker).
- **Shellskripte:** Eine Datei mit Kommandos wird mit `chmod +x` zu einem neuen Kommando. Parameter heißen `$1`, `$2`, es gibt `while` und `case`. Sogar `cc` ist ein Shellskript (Compiler → `as` → `ld` mit `crt0.o` und `-lc`).

### Prüferfrage
**„Was passiert, wenn ich in der Shell `date` eintippe?“**
Die Shell (selbst ein Prozess) liest die Zeile und erzeugt mit `fork` einen Kindprozess. Das Kind lädt mit `exec` das Programm `date`, und die Shell wartet mit `wait`. `date` schreibt per `write` auf das Terminal und terminiert mit `exit`. Die Shell wird wieder aktiv und gibt den Prompt aus. Mit `&` würde die Shell nicht warten.

---

## 4. Vom Quellcode zum Prozess: Adressraum, Linker, Symboltabelle (Stapel 4)

### Prozessadressraum
Ein übersetztes Programm braucht zur Ausführung Speicher. Die Menge der Adressen, die ein Prozess benutzt, ist sein **(virtueller) Adressraum**:
- **Textsegment (Code):** der Maschinencode, meist **read-only**.
- **Datensegment:** globale Daten (z. B. das Array `ndigit`), **read-write**. Es wächst bei `new`/`malloc` nach oben (Heap).
- **Stack:** Für jeden Prozeduraufruf entsteht ein **Activation Record / Stackframe** mit Rücksprungadresse, Parametern und lokalen Variablen. Der Stack liegt oben und **wächst nach unten**, der **Stackpointer** zeigt auf sein Ende.
- Dazwischen liegen **unbenutzte, also ungültige Adressen**. Das BS muss aufpassen, dass Heap und Stack nicht ineinander wachsen. Adresse 0 bleibt bewusst frei, damit Nullpointer-Zugriffe auffallen.
- Der **Program Counter (PC)** zeigt auf die nächste Instruktion.

Beim Übersetzen werden Sprungmarken (z. B. `.LL3`) durch Adressen ersetzt. Bei einer 32-Bit-Maschine belegt jede Instruktion 4 Byte.

### Warum „virtuell“?
Eine **1:1-Abbildung** auf den Hauptspeicher wäre einfach, aber zwei Prozesse könnten dann nicht gleichzeitig dieselben Adressen benutzen. Bei jedem Prozesswechsel müsste der ganze Adressraum ausgetauscht werden. Deshalb nutzt man heute **Paging**: Der Adressraum wird in **Seiten** zerlegt, der Hauptspeicher in gleich große **Kacheln**. Teile mehrerer Prozesse liegen gleichzeitig im Speicher, und die **MMU** bildet bei jedem Zugriff virtuelle auf reale Adressen ab (Details in Abschnitt 9).

### Bibliotheken
Funktionen wie `cin.get` und `cout <<` stammen aus der **C++-Bibliothek**, und `main` wird vom **Laufzeitsystem** (`crt0.o`) angesprungen. Auch `read` und `write` sind zunächst **Bibliotheksroutinen**, die intern den echten Systemaufruf auslösen. Alles muss im **selben Adressraum** liegen, damit Sprünge aufgelöst werden können.

### Linker (`ld`)
- **Getrennte Übersetzung:** `main.cc`, `count.cc` und `print.cc` werden einzeln zu **Objektdateien** (`.o`) übersetzt. Jede `.o`-Datei hat ihren eigenen kleinen Adressraum. Interne Sprünge sind darin aufgelöst, **Querbezüge** (z. B. main → count) noch nicht.
- Der **Linker** bindet alle `.o`-Dateien, die Bibliothek und `crt0.o` zu **einem Executable** zusammen. Er hängt alle Textsegmente und alle Datensegmente jeweils aneinander und trägt danach die fehlenden Adressen ein (z. B. `call 2000`).
- „ld“ kommt historisch von **Loader**: Der Lader hat früher das Programm an seine reale Adresse geladen und einen Offset auf alle Adressen addiert (**Relocation**).
- **Absolute Adressen** müssen beim Verschieben angepasst werden. Bei **Shared Libraries**, die in verschiedenen Prozessen an verschiedenen Stellen liegen, aber nur einmal im Speicher stehen, geht das nicht. Die Lösung sind **PC-relative Sprünge** (*Position Independent Code*, PIC): „Springe 116 Byte zurück.“ Das funktioniert unabhängig davon, wo der Code liegt.

### Symboltabelle und a.out-Format
- Der Compiler schreibt für den Linker eine **Symboltabelle** in jede `.o`-Datei. Sie enthält die **definierten Symbole** mit ihrer lokalen Adresse (z. B. `count`: Text, Adresse 0; `ndigit`: Daten) und die **undefinierten Symbole** (z. B. `get`).
- **Name Mangling:** In C++ gibt es überladene Funktionen, daher erweitert der Compiler den Namen um seinen Kontext: `count__Fv` (globale Funktion, void-Parameter), `get__7istreamRc` (Klasse istream mit 7 Zeichen, Parameter char&). Operatoren bekommen eigene Kürzel, z. B. `__pl` und `__ls`. Datenobjekte brauchen kein Mangling.
- **a.out (SunOS 4)** besteht aus:
  - **Header:** Magic-Nummer und die Längen von Text, Daten, **BSS**, Symboltabelle und Relocation-Tabellen, beim Executable zusätzlich die **Einsprungadresse**.
  - **Textsegment** und **Datensegment**.
  - **Text- und Data-Relocation-Table:** „an Byte 12 wird Symbol 1 benutzt, Typ PC-relativ“. Das ist der *Arbeitsauftrag* an den Linker. Rechenbeispiel: main liegt bei 2000, count bei 2100, der Call steht an Byte 12 von main, also wird ein Sprung um 2100 − 2000 − 12 = 88 eingetragen.
  - **Symboltabelle** mit Einträgen fester Länge. Die Namen stehen in einer eigenen **String-Tabelle** (Längenangabe, dann nullterminierte Namen), weil Namen unterschiedlich lang sind.
  - **BSS** ist der Teil des Datensegments, der beim Start nur Nullen enthält. In der Datei wird nur seine Länge gespeichert.

### Prüferfrage
**„Was macht der Linker, und wozu braucht er die Symboltabelle?“**
Getrennt übersetzte Teile haben jeweils eigene Adressräume, und Aufrufe zwischen ihnen sind noch offen. Der Linker legt alle Text- und Datensegmente zu einem gemeinsamen Adressraum zusammen. Aus den Symboltabellen weiß er, welches Symbol wo definiert ist. Aus den Relocation-Tabellen weiß er, an welchen Stellen welche Adresse eingetragen werden muss.

---

## 5. Den Kern betreten: User/Kernel-Mode, Traps, Interrupts, Signale (Stapel 5)

### User-Mode vs. Kernel-Mode
Auch der Kern hat einen eigenen Adressraum (Text, Daten, Stack). Ein **eigener Adressraum allein schützt aber nicht**, denn der Kerncode greift direkt auf Geräte und Dateien zu. Ein Anwendungsprogramm darf ihn deshalb nicht einfach anspringen. Die Lösung ist **Hardwareunterstützung mit zwei Modi**:
- Anwendungen laufen im **User-Mode**.
- Im **Kernel-Mode** sind der Kernadressraum und die **privilegierten Instruktionen** (z. B. Gerätezugriffe) verfügbar.
- Der Wechsel ist nur über eine **definierte Schnittstelle** möglich (Trap). Ein Systemaufruf ist deshalb *kein* normaler Prozeduraufruf.

### Traps: Kernbetreten aus prozessinternen Gründen
- **Gewollt:** Systemaufruf über eine Trap-Instruktion.
- **Ungewollt:** Division durch null oder illegale Adresse. Der Prozess wird dann meist abgebrochen.
- Sonderfall **Page Fault**: Die Seite wird nachgeladen, danach läuft das Programm normal weiter.

**Normaler Prozeduraufruf:** Parameter kommen auf den Stack (oder in Register), dann wird der PC (Rücksprungadresse) gesichert und gesprungen. Lokale Variablen kommen auf den Stack, der Rückgabewert in ein Register. Danach wird der Stack abgeräumt und der PC zurückgeladen.

**Ablauf eines Systemaufrufs am Beispiel `write(fd, buf, len)`** (gut zum Erklären):
1. `write` ist zuerst eine **Bibliotheksroutine**, also ein normaler Aufruf.
2. Die Bibliothek legt die drei Parameter und die **Systemaufrufnummer** (write = 4) auf den **User-Stack**.
3. **Trap 0** wird per Hardware ausgelöst: Umschalten in den **Kernel-Mode**, PC und **Programmstatuswort** kommen auf den **Kernel-Stack**.
4. Der Eintrag 0 der **Trap-Tabelle** führt zur allgemeinen Systemaufrufroutine.
5. Der User-Stackpointer und die Register werden auf dem Kernel-Stack gesichert. Die Parameter werden **vom User-Stack auf den Kernel-Stack kopiert**.
6. Anhand der Nummer wird die kerninterne `write`-Routine aufgerufen. Der Rückgabewert (Anzahl geschriebener Bytes) landet in einem Register.
7. Der Kernel-Stack wird aufgeräumt, es geht **zurück in den User-Mode** und in die Bibliothek, und der User-Stack wird abgeräumt.
8. **Vor dem Rücksprung** wird noch geprüft: Steht eine **Prozessumschaltung** an? Steht ein **Signal** an? Ein Signal kann den Prozess sogar terminieren.

### Interrupts: Kernbetreten aus prozessexternen Gründen
- Auslöser sind z. B. ein Tastendruck, eine Fertigmeldung der Platte oder ein **Clock-Tick**. Das hat oft *nichts mit dem laufenden Prozess zu tun*, braucht aber **schnell** die CPU: Sonst wird ein Zeichen überschrieben, die Uhr geht nach oder die Platte steht still. Die CPU wird deshalb vom laufenden Prozess „**ausgeliehen**“.
- Der Ablauf ist wie beim Trap: Zustand retten, in den Kern springen, über eine Tabelle den **Interrupt-Handler** (ISR) finden, danach zurückkehren.
- **Trap vs. Interrupt am Beispiel Tastatur:** Das Tippen von „A“ löst einen **Interrupt** aus. Der Handler holt das A aus dem Tastaturpuffer in einen Kernpuffer. Später macht der Vordergrundprozess `read`. Das ist ein **Trap**, der das A aus dem Kernpuffer abholt. Ist noch nichts da, **blockiert** der Prozess.
- **Nebenläufigkeitsproblem im Kern:** `read` und der Tastatur-Interrupt arbeiten am selben Pufferzähler. Die Lösung ist, den Interrupt **kurz auszumaskieren** (nur kurz, weil Interrupts zeitkritisch sind).
- **Edge-triggered** (ereignisorientiert) verpufft, wenn er nicht rechtzeitig behandelt wird (z. B. Clock-Tick). **Level-triggered** (zustandsorientiert) liegt an, bis er behandelt ist (z. B. „Puffer voll“).
- **Prioritäten:** Die Uhr ist wichtiger als die Tastatur, die Tastatur wichtiger als die Platte. Ein höher priorisierter Interrupt unterbricht die Behandlung eines niedrigeren, was eine Art Interrupt-Stack ergibt. Der Anwendungsprozess hat Priorität 0. Kommt derselbe Interrupt ein zweites Mal, bevor der erste behandelt ist, geht er ohne Zähler verloren.
- **Softwareinterrupts:** Damit die Behandlung kurz bleibt (sonst gehen z. B. Clock-Ticks verloren), erledigt der Handler nur das Zeitkritische. Den Rest lagert er in einen Softwareinterrupt der **niedrigsten** Interrupt-Priorität aus. Die moderne Alternative sind **Kernel-Threads**.
- *Übungsaufgabe:* ein Zeit-/Prioritätsdiagramm vervollständigen. Das sollte man zeichnen können.

### BS-Komponenten
Alle Kerneintritte werden ähnlich behandelt: Zustand retten, in den Kernel-Mode wechseln, Handler abarbeiten, zurückkehren. Kernaktivität findet **im Kernel-Mode eines Prozesses** (nach einem Trap) oder in einem **Interrupt-Handler** statt. Davon unabhängige Aufgaben laufen in **Systemprozessen** oder Kernel-Threads. Daraus ergeben sich die ersten zwei Zustände: *läuft im User-Mode* und *läuft im Kernel-Mode*.

Die Komponenten sind **Prozessverwaltung, Speicherverwaltung, Dateiverwaltung, Geräteverwaltung und IPC**. Sie sind miteinander verzahnt, und genau in dieser Reihenfolge ist die Vorlesung aufgebaut. Nach den Geräten geht es zurück zur Nebenläufigkeit.

### Signale im Detail
- **Drei Quellen:**
  1. Ein **Interrupt-Handler**, z. B. Tastatur: Ctrl-Z wird zu SIGSTOP, Ctrl-C zu SIGINT.
  2. **Ein anderer Prozess** über den Systemaufruf `kill(pid, sig)`, nur mit den entsprechenden Rechten.
  3. Ein **Trap-Handler** bei Fehlern: SIGFPE (Division durch 0), SIGILL (illegale Instruktion), SIGSEGV / SIGBUS (illegaler Speicherzugriff). *Warum ein Signal statt sofortigem Abbruch?* So kann das Programm eine **eigene Fehlerbehandlung** ausführen, z. B. eine sinnvolle Fehlermeldung.
- **Mögliche Reaktionen:** terminieren (der Default bei vielen Signalen), anhalten (SIGSTOP, wird im Kern behandelt), ein **eigener Handler im User-Mode** oder **ignorieren**. Der Prozess meldet seine Wahl mit dem Systemaufruf `signal(typ, handler | SIG_IGN)` an. **SIGKILL kann man weder abfangen noch ignorieren.**
- **Senden:** Die kerninterne Funktion `psignal(proc, sig)` vermerkt das Signal in der **proc-Struktur** des Empfängers, außer es wird ignoriert.
- **Ausliefern** geschieht erst später, und zwar **immer kurz bevor der Prozess wieder in den User-Mode zurückkehrt**:
  - Hat der Prozess gerade selbst die CPU (Trap oder ausgeliehener Interrupt), wird das Signal am Ende der Kernaktivität ausgeliefert.
  - Hatte ein anderer Prozess die CPU, bleibt das Signal liegen, bis der Empfänger wieder die CPU bekommt (Scheduling).
- **Neuer Zustand „gestoppt“:** SIGSTOP führt hinein, **SIGCONT** bringt den Prozess in den Zustand zurück, aus dem er gestoppt wurde.

### Prüferfragen
- **„Was ist der Unterschied zwischen Trap und Interrupt?“** Beide unterbrechen den Prozess und führen in den Kernel-Mode zu einem Handler, den man über eine Tabelle findet. Ein **Trap** hat seine Ursache *im laufenden Prozess* (Systemaufruf, Fehler, Page Fault) und ist synchron zum Programm. Ein **Interrupt** kommt *von außen* (Gerät, Uhr), meist für jemand anderen, und ist asynchron.
- **„Warum ist ein Systemaufruf kein normaler Prozeduraufruf?“** Er muss in den privilegierten Kernel-Mode wechseln. Das darf nur über einen kontrollierten Einsprung (Trap und Trap-Tabelle) gehen, sonst könnte jedes Programm beliebigen Kerncode anspringen und den Zugriffsschutz umgehen.
- **„Wann wird ein Signal zugestellt?“** Zuerst wird es nur in der proc-Struktur vermerkt. Zugestellt wird es, wenn der Empfänger das nächste Mal aus dem Kern in den User-Mode zurückkehrt.

---

## 6. Prozesse: Begriff, Eigenschaften, Zustände

### Kernidee
Ein **Prozess ist ein Programm in Ausführung**, das vom Betriebssystem verwaltet wird. Das Programm ist nur die Datei (der Code); der Prozess ist die laufende Instanz mit eigenem Zustand. Das Betriebssystem vermittelt **jeden** Zugriff des Prozesses auf Betriebsmittel (CPU, Speicher, Dateien, Geräte) über Systemaufrufe.

### Was gehört zu einem Prozess? (= „Eigenschaften“, danach wurde gefragt)
- **Eigener virtueller Adressraum**: Text- (Code), Daten- und Stacksegment. Jeder Prozess „glaubt“, den ganzen Adressraum für sich zu haben.
- **Verwaltungsdaten im Kern**: Eintrag in der **Prozesstabelle** (proc-Struktur: PID, Zustand, Priorität, Vaterprozess (PPID), Signale …) und die **User Area** (geöffnete Dateien, aktuelles Verzeichnis, gesicherter Kontext …).
- **Prozess-ID (PID)** und Platz in der **Prozesshierarchie** (jeder Prozess hat einen Vater; Urahn ist `init` mit PID 1).
- **Zustand** (siehe unten), **Priorität** (nice-Wert + CPU-Konto).
- Geöffnete Dateien, Umgebungsvariablen, Kommunikationsobjekte (Pipes).

### Prozesszustände (Unix-Modell, zusammengesetzt aus Stapel 5, 6, 7)
| Zustand | Bedeutung |
|---|---|
| **created** | gerade durch `fork` entstanden, geht sofort über nach ready to run |
| **ready to run** | lauffähig, wartet nur auf die CPU; steht in der **Run Queue** |
| **kernel running** | läuft gerade und führt Kern-Code aus (Systemaufruf, Trap, Interrupt) |
| **user running** | läuft gerade und führt eigenen Programmcode aus |
| **asleep** (sleep) | wartet auf ein Ereignis (Eingabe, Platte, Kindtermination); steht in der **Sleep Queue** |
| **stopped** | durch SIGSTOP (Ctrl-Z) angehalten, wird anders verwaltet als sleep; weiter mit SIGCONT |
| **zombie** | terminiert, nur noch proc-Struktur mit Exit-Status übrig, bis der Vater `wait` aufruft |

**Übergänge, die du erklären können musst:**
- *user running → kernel running*: durch **Systemaufruf/Trap** (der Prozess selbst löst ihn aus) oder **Interrupt** (von außen, z. B. Clock).
- *kernel running → asleep*: Prozess muss warten → ruft kernintern `sleep(Ereignis)` auf, gibt CPU per `switch` ab.
- *asleep → ready to run*: das Ereignis tritt ein (oft in einem Interrupt-Handler erkannt) → `wakeup` holt **alle** auf diesem Ereignis schlafenden Prozesse aus der Sleep Queue in die Run Queue.
- *kernel running → ready to run*: **Preemption**: Zeitscheibe abgelaufen oder ein höher priorisierter Prozess ist lauffähig geworden → `qswitch`, der Prozess bleibt in der Run Queue.
- *ready to run → kernel running → user running*: der **Scheduler** wählt ihn aus (höchste Priorität), Kontextumschaltung durch `resume`, dann Rücksprung in den User-Mode.
- *→ zombie*: `exit` oder nicht abgefangenes Signal.

**Warum gibt es überhaupt Zustände?** Weil es (vereinfacht) nur eine CPU gibt, aber viele Prozesse. Das BS muss wissen, wer die CPU *gebrauchen könnte* (ready), wer sie *gerade hat* (running) und wer sie *gar nicht nutzen kann*, weil er wartet (sleep). Ein wartender Prozess soll keine CPU verschwenden.

### Prüferfrage (kam bei beiden Kommilitonen dran!)
**„Wie kommt ein Prozess von ready to run nach running? Wer entscheidet das?“**
> Alle lauffähigen Prozesse stehen in der Run Queue. Der **Scheduler** entscheidet anhand der Priorität, wer als Nächstes die CPU bekommt. Jeder Prozess bekommt eine **Zeitscheibe** (einige Clock Ticks, Größenordnung 10–100 ms). Bei jedem **Clock-Interrupt** prüft der Kern, ob die Zeitscheibe abgelaufen ist; wenn ja, werden die Prioritäten neu berechnet. Hat jetzt ein anderer Prozess eine bessere Priorität, wird ein Flag (*runrun*) gesetzt. Kurz vor dem Rücksprung in den User-Mode prüft der Prozess dieses Flag und gibt die CPU ab (Preemption, `qswitch`): er bleibt ready to run, der ausgewählte Prozess wird per `resume` (Kontext sichern/wiederherstellen) fortgesetzt. Ein Prozess kann die CPU auch früher abgeben, wenn er auf etwas warten muss (`sleep`), dann geht er nach asleep statt nach ready.

---

## 7. Prozessumschaltung und Scheduling (Stapel 6)

### Gründe für eine Prozessumschaltung
1. Prozess ist **fertig** (`exit`) oder wird **abgebrochen** (Ctrl-C → SIGINT, Fehlertrap wie Division durch 0).
2. Prozess wird **gestoppt** (SIGSTOP / Ctrl-Z).
3. Prozess muss **warten** (`sleep`, z. B. Shell wartet auf Tastatureingabe). Die CPU soll nicht „mitwarten“.
4. **Preemption**: Prozess könnte weiterlaufen, aber andere warten schon lange → er gibt nach Ablauf der **Zeitscheibe** ab. Grund: **gutes Antwortzeitverhalten** für interaktive Programme, gerechte CPU-Verteilung.

### Drei Schichten des Prozesswechsels in Unix
- **unten `resume`**: die eigentliche **Kontextumschaltung**: Kontext (Register, Befehlszähler, Stackpointer) des alten Prozesses sichern, den des neuen laden und dort weitermachen, wo er zuletzt unterbrochen wurde. Hardwarenah, muss schnell sein.
- **Mitte `switch` / `qswitch`**: *wer* kommt dran? Der Prozess wird aus der Run Queue genommen (die Auswahl hat die Scheduling-Strategie schon vorher getroffen).
  - `switch`: abgebender Prozess ist **nicht mehr lauffähig** (exit, sleep).
  - `qswitch`: abgebender Prozess ist **noch lauffähig** (Preemption), bleibt in der Run Queue.
- **oben `sleep` / `wakeup`**: kontrolliertes Warten auf ein Ereignis.

**Dozent betont:** Umschaltung bedeutet **immer**, dass Betriebssystem-Code läuft, also Wechsel in den Kernel-Mode (durch Interrupt oder Trap).

### Scheduling-Verfahren
- **Auftragsorientiert** (eher für Batch-Systeme):
  - **FIFO**: wie Supermarktkasse; einfach, aber kurze Aufträge warten ewig hinter langen.
  - **Shortest Job Next**: kurze zuerst; mehr zufriedene „Kunden“, aber lange Jobs können **verhungern**.
- **Zeitscheibenorientiert** (für interaktive Systeme):
  - **Round Robin**: Prozesse „im Kreis“, jeder max. q Sekunden, dann hinten wieder anstellen. Run Queue A,B,C,D → nach A: B,C,D,A.
  - Größe von q: **zu klein** → zu viel Zeit für Umschaltungen (Overhead); **zu groß** → schlechte Antwortzeiten. Hängt von der Zahl lauffähiger Prozesse ab.
  - Problem: Behandelt alle gleich. E/A-intensive Prozesse nutzen ihre Zeitscheibe kaum und blockieren evtl. Geräte → sollten **höhere** Priorität haben; Backups/Statistik eher niedrigere.
- **Prioritäten**: statische Prioritäten allein → Verhungern. Deshalb **statisch + dynamisch** kombinieren.

### Unix-Scheduling (sollte man an einem Beispiel erklären können)
- **nice-Wert** = Basispriorität, Default 0. Positiv = schlechter, negativ = besser (negativ nur für Admin).
- **CPU-Konto**: verbrauchte CPU-Zeit wird aufgeschlagen und regelmäßig **halbiert** (Altern), damit langlebige Prozesse nicht dauerhaft benachteiligt sind.
- **Effektive Priorität = CPU-Konto + nice. Kleiner Wert = bessere Priorität.**
- Beispiel aus der Vorlesung: A nice 0, B nice 60, beide 100 % CPU-hungrig.
  - Nach Scheibe 1 (A lief): A = (0+100)/2 = 50 → 50; B = 0 + 60 = 60 → A läuft wieder.
  - Nach Scheibe 2: A = (50+100)/2 = 75; B = 60 → B läuft.
  - Nach Scheibe 3: A = 75/2 = 37,5; B = (0+100)/2 + 60 = 110 → A.
  - Nach Scheibe 4: A = (37,5+100)/2 = 68,75; B = 50/2 + 60 = 85 → A.
  - → A bekommt etwa doppelt so oft die CPU.
- Wer **schlafen** gegangen ist (z. B. auf ein Gerät wartet, das er belegt), kann beim `sleep` eine **bessere Aufweck-Priorität** angeben, damit er das Betriebsmittel schnell wieder freigibt.

### Sleep/Wakeup und Datenstrukturen
- `sleep(wchan, prio)`: wartet auf einen **Waiting Channel** (eine 32-Bit-Zahl, z. B. Geräteadresse), kommt in die **Sleep Queue**.
- `wakeup(wchan)`: weckt **alle** Prozesse auf diesem Channel → Run Queue.
- Sleep Queue als **Hash über den wchan**, Run Queue als **Array von Listen nach Prioritätsgruppen**, damit man nicht immer die ganze Liste durchsuchen muss (ein Array mit 2³² Einträgen ginge nicht).

### Prüferfrage
**„Was ist der Unterschied zwischen sleep und stopped?“**
> Sleep ist kontrolliertes Warten auf ein Ereignis: der Prozess selbst kann gerade nicht weiter, und sobald das Ereignis eintritt, wird er automatisch per wakeup wieder lauffähig. Stopped ist ein Zustand, in den der Prozess von außen durch ein Signal (SIGSTOP, Ctrl-Z) versetzt wird; er bleibt dort, bis jemand SIGCONT schickt (z. B. `fg`/`bg` in der Shell).

### Datenstrukturen der Prozessverwaltung: proc- und user-Struktur (Stapel 6.4)
Was Unix über einen Prozess wissen muss:
- PID, PPID, UID
- Zustand und Wartekanal (*wait channel*)
- Verweise auf Vater- und Geschwisterprozesse und die Verkettung in Run- und Sleep-Queue
- Kennzeichen für Zombie, freien Eintrag, Systemprozess und „muss im Speicher bleiben“
- die Scheduling-Werte nice, CPU-Konto und Priorität
- Signale: anstehende, ignorierte und wie sie behandelt werden
- Speicherverwaltungsinfo und Quotas
- Zugriffsrechte und umask, offene Dateien (Deskriptortabelle), aktuelles Verzeichnis
- Platz zum Retten des Prozesszustands

**Der Trick ist die Aufteilung nach „wer braucht es wann“:**
- **proc-Struktur:** Alles, was für **alle Prozesse immer** verfügbar sein muss, z. B. die Priorität für die Scheduling-Entscheidung, der Wartekanal für das Wakeup und anstehende Signale, damit jeder sie ablegen kann. Die proc-Strukturen stehen in der **proc-Tabelle**, die über die PID indiziert ist. Freie Einträge sind verkettet, damit `fork` schnell einen findet.
- **user-Struktur:** Was **nur für den gerade laufenden Prozess** gebraucht wird, z. B. Dateirechte, offene Dateien, aktuelles Verzeichnis und der gerettete Zustand. Sie liegt zusammen mit dem **Kernel-Stack** in der **u-Area** des Prozesses im Kernadressraum und verweist auf die proc-Struktur zurück.
- **Run-Queue und Sleep-Queue** sind Arrays von verketteten Listen von proc-Einträgen.
- Grenzfall Signale: Das *Vermerken* muss in die proc-Struktur, die *Behandlung* ist erst relevant, wenn der Prozess läuft.

**Prüferfrage:** *„Warum gibt es proc- und user-Struktur und nicht nur eine?“* Die proc-Informationen braucht der Kern jederzeit für alle Prozesse, also müssen sie immer im Speicher liegen. Die user-Informationen braucht er nur für den laufenden Prozess. So bleibt der ständig belegte Teil klein.

---

## 8. Prozesserzeugung und Termination (Stapel 7)

### fork
- Erzeugt einen **Kindprozess als logische Kopie** des Vaters: gleicher Adressraum-Inhalt (Text, Daten, Stack), gleiche offene Dateien, Umgebungsvariablen, Pipes. Beide laufen an **derselben Stelle** im selben Programm weiter.
- Einziger Unterschied: der **Rückgabewert**. Vater bekommt die **PID des Kindes** (praktisch, um mehrere Kinder zu unterscheiden), Kind bekommt **0**, Fehler **-1**.
- proc-Struktur und User Area werden kopiert, aber nicht komplett (anderer Vater, andere PID).
- Erster Prozess (proc 0) ist beim Booten „handgemacht“, nicht durch fork.

### exec
- **Ersetzt den Adressraum** des aufrufenden Prozesses durch ein neues Programm (eigentlicher Syscall `execve`; Bibliotheksvariante `execvp(name, argv)` sucht das Programm über die **PATH**-Variable).
- argv enthält auch den Programmnamen selbst (`argv[0]`), damit ein Programm für mehrere Kommandos geschrieben sein kann.
- **Zwischen fork und exec** (im Kindzweig) macht die Shell **Ein-/Ausgabeumlenkung**: `date > blar` → Kind lenkt stdout auf die Datei um, dann exec date. `date` merkt davon nichts.
- **Warum zwei getrennte Aufrufe?** Sonst müsste der Code aller Kommandos im Shell-Programm stecken; und die Trennung erlaubt es, zwischen fork und exec die Umgebung (Umlenkung, Pipes) vorzubereiten.
- Start des Programms über das Laufzeitsystem (crt0): baut `argc/argv` für `main` auf, ruft `main`, am Ende `exit(status)`.

### exit, wait, Zombie
- `exit(status)` oder nicht abgefangenes Signal → alle Betriebsmittel frei (Dateien, Adressraum). Übrig bleibt nur die **proc-Struktur mit dem Exit-Status** → Zustand **Zombie** („lebt nicht mehr richtig, ist aber noch nicht richtig tot“). Dann `switch`.
- **Warum Zombie?** Damit der Vater später noch erfahren kann, *wie* das Kind geendet hat (Exit-Status / Signal).
- Kind schickt beim exit **SIGCHLD** an den Vater.
- Vater ruft `wait` → liefert PID + Status eines terminierten Kindes, danach wird die proc-Struktur endgültig frei. Gibt es noch kein terminiertes Kind, schläft der Vater.
- **Drei Varianten:**
  - A) Kind im **Hintergrund** (`&`): Shell wartet nicht, erfährt per SIGCHLD vom Ende und kann dann `wait` aufrufen (oder ignorieren → Kind bleibt Zombie).
  - B) Kind im **Vordergrund**: Shell ruft sofort `wait` und schläft, SIGCHLD weckt sie auf. Bei Ctrl-Z bekommt der Vater ebenfalls SIGCHLD und übernimmt wieder die Tastatur.
  - C) **Vater stirbt zuerst**: Kinder (laufende und Zombies) werden an **init (PID 1)** vererbt, der nur noch auf Zombies wartet und sie „erlöst“. Bei einer Shell als kontrollierendem Prozess bekommen Vordergrund- und gestoppte Kinder **SIGHUP** (Hang-up) und terminieren meist.

### Shell-Bezug (Stapel 3)
- `&` = Hintergrund, Shell gibt sofort wieder einen Prompt aus. Nicht sinnvoll für Programme, die von der Tastatur lesen (würden angehalten) oder auf den Bildschirm schreiben (Durcheinander).
- Ctrl-Z → SIGSTOP (eigentlich pausieren), Ctrl-C → SIGINT (meist Abbruch). Kontrollsequenzen fängt das BS ab und wandelt sie in Signale um.
- `jobs` (Shell-interne Jobnummern), `ps` (BS-PIDs), `fg`/`bg` (SIGCONT), `kill -SIG %job | pid`.
- **Pipe** `a | b`: Kommunikationskanal im Kern; a schreibt per `write`, b liest per `read`; b kann schon lesen, während a noch schreibt.

### Prüferfrage
**„Was passiert in der Shell, wenn ich `ls > datei` eintippe?“**
> Die Shell liest die Zeile, ruft `fork` auf. Im Kind (Rückgabe 0) wird stdout auf `datei` umgelenkt (open, dup), dann `exec` mit `ls`: der Adressraum wird durch das ls-Programm ersetzt. Der Vater (Rückgabe = PID) ruft `wait` und schläft. Wenn ls fertig ist, ruft es `exit`, wird Zombie, schickt SIGCHLD; die Shell wacht auf, holt mit wait den Status ab (das Kind ist endgültig weg) und gibt den nächsten Prompt aus.

### Erster Blick auf Nebenläufigkeit (Stapel 7.3)
Nebenläufigkeitsprobleme entstehen, wenn Prozesse gleichzeitig oder verzahnt auf **gemeinsame Betriebsmittel** zugreifen. Beispiele:
- zwei Prozesse, die direkt auf den Drucker schreiben, was zu Durcheinander auf dem Papier führt
- eine **Pipe** als Warteschlange mit Füllstandszähler `count`: A schreibt (`while count==MAX warte; anhängen; count++`), B liest (`while count==0 warte; entnehmen; count--`)
- der Tastatur-Interrupt-Handler und `read` mit einem gemeinsamen Kernpuffer

`count++` sind auf Maschinenebene **drei Instruktionen** (load, add, store). Laden A und B beide 7, rechnet A 8 und B 6, und B speichert zuletzt, dann steht am Ende **6 statt 7**. Das passiert auch auf **einem** Prozessor: Endet die Zeitscheibe von A direkt nach dem `load`, macht A später mit der alten 7 weiter.

Solche nicht unterbrechbaren Instruktionsfolgen heißen **kritische Abschnitte**. Man schützt sie mit **lock/unlock** (gegenseitiger Ausschluss: „Tür hinter sich abschließen“). Anforderungen an ein Lock-Verfahren:
- `lock` selbst muss korrekt, also atomar sein (es ist selbst ein kritischer Abschnitt)
- **kein Verhungern**
- **keine Verklemmung** (Deadlock)
- **kein „After you, after you“**: Zwei Prozesse lassen sich gegenseitig ewig den Vortritt.

### Wo gibt es in Unix Nebenläufigkeit? (Stapel 7.4)
Auf einem Einprozessorsystem teilen sich drei Arten von Aktivität die CPU: Prozesse im User-Mode, Prozesse im Kernel-Mode und Interrupt-Handler. Interrupt-Handler sind *keine* Prozesse, sie haben keine PID und keinen eigenen Kontext.

| Situation | Problem? | Schutz |
|---|---|---|
| User-Mode-Prozess wird von Interrupt unterbrochen | nein, verschiedene Adressräume, kein Gerätezugriff im User-Mode | – |
| Kernel-Mode-Prozess (Systemaufruf) wird von Interrupt unterbrochen | **ja**, z. B. gemeinsamer Kernpuffer | **Interrupts kurz ausmaskieren** |
| Interrupt-Handler wird von höherem Interrupt unterbrochen | selten, verschiedene Betriebsmittel | ggf. Interrupt-Ausschluss |
| Zwei User-Mode-Prozesse (Zeitscheibenwechsel) | nein, getrennte Adressräume, **außer bei Shared Memory** | Locks |
| Prozess legt sich schlafen (`sleep`), ein anderer läuft | geplante Umschaltung, aber der Schläfer hält evtl. noch Betriebsmittel | Locks |
| Zwei Prozesse im Kernel-Mode | im Einprozessor-Unix **nein**, wegen **Nicht-Preemption des Kerns** | – |

**Nicht-Preemption:** Im Einprozessor-Unix läuft Kernaktivität **immer bis zum Ende**, erst danach wird umgeschaltet (Ausnahme: `sleep`). Ein Interrupt darf dazwischenkommen, danach geht der Systemaufruf normal weiter. Deshalb ist das `count++`/`count--` der Pipe im Kern **automatisch geschützt**, da braucht man gar keinen Lock.

**Auf dem Mehrprozessorsystem** gilt das nicht mehr: Mehrere Systemaufrufe laufen wirklich gleichzeitig, z. B. Schreiben und Lesen auf derselben Pipe. Interrupts auszuschließen reicht dann nicht, man braucht echte Locks (siehe Locks/Mutex).

**Prüferfrage:** *„Warum reicht es im Einprozessor-Unix, Interrupts auszuschalten, und im Mehrprozessor nicht?“* Auf einem Prozessor kann nur ein Interrupt-Handler den Kerncode unterbrechen, ein anderer Prozess wegen der Nicht-Preemption nicht. Ein ausgeschalteter Interrupt schließt also alle Störer aus. Auf mehreren CPUs läuft auf der anderen CPU echter Kerncode parallel, und das Interrupt-Ausschalten wirkt nur lokal.

---

## 9. Speicherhierarchie, Adressraum-Abbildung, Paging, Page Fault (Stapel 8)

### Warum überhaupt Abbildung?
Zwei Probleme der direkten 1:1-Nutzung von Hauptspeicheradressen:
1. Hauptspeicher ist **teuer und zu klein** für ganze Adressräume.
2. **Mehrprozessbetrieb**: mehrere Adressräume sollen gleichzeitig im Hauptspeicher liegen, damit das Umschalten schnell geht.

### Speicherhierarchie (Zahlen aus der Vorlesung)
| Stufe | Zugriffszeit | Preis (ca.) | typische Größe |
|---|---|---|---|
| Cache L1–L3 | noch schneller | in CPU | klein |
| Hauptspeicher | n × 10 ns | ~4 € / GiB | 8–64 GiB |
| SSD | < 1 ms | ~100 € / TB | |
| Festplatte | ~10 ms pro Block (512–4096 B) | ~20 € / TB | bis 12 TB |

- Ziel: >99,99 % der Zugriffe aus Cache/Hauptspeicher, < 0,01 % von der Platte.
- Cache ↔ Hauptspeicher macht die Hardware, interessiert im Kurs nicht.
- Einheiten: KiB = 2¹⁰, MiB = 2²⁰, GiB = 2³⁰ (Hauptspeicher); kB/MB/GB/TB = Zehnerpotenzen (Platten, Netz-Übertragungsraten).

### Lokalitätsprinzip und Working Set
Programme springen nicht wild herum, sondern arbeiten Code weitgehend sequentiell ab, hängen in Schleifen, nutzen in einem Zeitintervall nur einen kleinen Teil von Daten und Stack. Diese gerade benutzte Teilmenge heißt **Working Set**. **Dozent: „ganz wichtig ist, dass man versucht, das Working Set eines Prozesses immer im Hauptspeicher zu halten.“** Ändert sich das Working Set, sind Plattenzugriffe unvermeidbar.

### Entwicklung: Overlays → Relocation → Segmentierung → Paging
- **Overlays** (~1960): Programmierer legt fest, welche Programmteile dieselben Adressen teilen (manuelle Speicherverwaltung, Programme in Phasen).
- **Relocation** (~1970): ganzer Adressraum liegt am Stück im Hauptspeicher. **Basisregister** (wird auf jede Adresse addiert) + **Grenzregister** (Größe → Schutz vor Zugriff auf fremde Adressräume). Umschaltung = Basisregister austauschen. Problem: **externe Fragmentierung**.
- **Segmentierung**: jedes Segment (Text, Daten, Stack …) einzeln laden. Vorteile: kleinere Lücken nutzbar, Schutzrechte pro Segment (nur lesen?), **Sharing** (z. B. gemeinsamer Code), unbenutzte Segmente auslagern. Pro Segment Basis + Länge in einer **Segmenttabelle**. Nachteil: Segmente unterschiedlich lang → aufwendig, **weiter externe Fragmentierung**.
- **Paging** (heute): Abbildung in **gleich großen** Einheiten.

### Paging: Begriffe sauber verwenden (im Übungsfeedback angemerkt!)
- **Page (Seite)**: Stück des **virtuellen** Adressraums, Größe 2^p (z. B. 4 KiB, p = 12).
- **Page Frame (Kachel)**: gleich großes Stück des **physischen** Hauptspeichers.
- Eine Page passt immer genau in einen Page Frame → **keine externe Fragmentierung**, aber **interne Fragmentierung** (letzte Seite nicht voll).
- Nachteil: Seitengrenzen ignorieren die logische Segmentaufteilung (eine Page kann halb Text, halb Daten sein).

### Adressumsetzung
- Virtuelle Adresse (n Bit, z. B. 32) = **Seitennummer** (obere n−p Bit) + **Offset** (untere p Bit).
- Seitennummer = **Index** in die **prozesseigene Page Table** (2^(n−p) Einträge). **Dozent: die Nummer der Page steht nicht im Eintrag, sie ist der Index.**
- Page Table Entry (PTE): **Page-Frame-Nummer** (oder Verweis auf Hintergrundspeicher), **Present/Valid-Bit**, **Schutzbits** (r/w), **Modified-Bit (dirty)**, Referenced-Bit.
- Physische Adresse = **Page-Frame-Nummer ∥ Offset** (einfach zusammensetzen, weil die Größe eine Zweierpotenz ist). Beispiel aus der Vorlesung mit je 3 Bit: virtuell `100 011` → PTE 4 sagt Frame 1 → physisch `001 011`.
- Das macht die **MMU** in Hardware, weil es bei **jedem** Sprung und Datenzugriff passieren muss.
- Schutz: Ein Prozess kann nur über seine eigene Page Table zugreifen, also nur auf eigene Seiten. Sharing: PTEs verschiedener Prozesse zeigen auf denselben Frame.

### Page Fault (kam in der Prüfung dran!)
Ablauf, den du flüssig erzählen können solltest:
1. MMU schaut in den PTE: Seite **nicht im Hauptspeicher** (Present-Bit 0).
2. → **Page Fault = Trap**, das Betriebssystem (Trap-Handler im Kern) wird aktiviert.
3. Gibt es einen **freien Page Frame**? Ja → Lade-Auftrag an die Platte, Prozess **schläft** (`sleep`), bis die Seite da ist und der PTE aktualisiert ist.
4. Kein freier Frame → **Verdrängungsstrategie** wählt einen Frame aus (Stapel 9). Ist dessen Seite **modifiziert** (dirty), muss sie erst auf die Platte zurückgeschrieben werden (wieder schlafen). Danach Nachladen der gewünschten Seite.
5. Nach dem Aufwecken wird **erneut geprüft**, ob die Seite wirklich im Speicher ist (in der Zwischenzeit könnte ein anderer Prozess den Frame schon wieder belegt haben).
6. Die unterbrochene Instruktion wird wiederholt, jetzt klappt die Umsetzung.

**Zwei Ebenen:** Adressumrechnung = **Hardware (MMU)**, schnell, bei jedem Zugriff. Page-Fault-Behandlung = **Software (BS)**, langsam, sollte dank Lokalität selten sein.

### Prüferfrage
**„Was ist ein Page Fault, und ist das ein Fehler?“**
> Ein Page Fault ist ein Trap, den die MMU auslöst, wenn eine Seite, auf die zugegriffen wird, gerade nicht in einem Page Frame im Hauptspeicher liegt. Es ist **kein Programmfehler**, sondern normaler Betrieb beim virtuellen Speicher: Das Betriebssystem lädt die Seite von der Platte nach (ggf. nachdem es per Verdrängungsstrategie einen Frame frei gemacht und eine geänderte Seite zurückgeschrieben hat), der Prozess schläft solange, und danach wird der Zugriff wiederholt. Ein echter Fehler wäre nur ein Zugriff auf eine Adresse, die gar nicht zum Adressraum gehört (Segmentation Fault).

### Prozessinterne Speicherverwaltung (Stapel 8.2, kurz)
- Freispeicher im Heap: **First Fit** (erste passende Lücke), **Next Fit** (ab letzter Position weitersuchen), **Best Fit** (kleinste passende Lücke, hinterlässt winzige Reste), **Buddy** (Blöcke in Zweierpotenzen, beim Freigeben mit dem „Buddy“ verschmelzen; schnell, aber interne Fragmentierung).
- **Externe Fragmentierung**: genug freier Speicher insgesamt, aber in zu kleinen Lücken verteilt. **Interne**: zugeteilter Block größer als gebraucht.
- Reicht der Heap nicht, holt sich der Prozess per Systemaufruf `brk` mehr Adressraum vom BS.

### Grundlagen der Speicherverwaltung (Stapel 8.1)
- Im User-Mode sieht ein Prozess nur seinen Text, seine Daten und seinen Stack. Nach einem Trap sind zusätzlich der Kerncode, die Kerndaten und der Kernel-Stack zugreifbar.
- **Segmente nach Zweck:**
  - **Text** ist read-only (außer bei selbstmodifizierendem Code oder dynamischem Linken).
  - **Daten und Stack** sind read-write.
  - Lokale (Stack) und globale (Daten) Daten sind getrennt, ebenso User und Kern mit unterschiedlichen Rechten.
  - Feiner unterteilt gibt es Module, Bibliotheken, **Shared Memory** und in den Adressraum eingeblendete Dateien. Segmentierung ist also eine **logische Gliederung**.
- **Woher kennt das BS den Adressraum?**
  - Bei `fork` ist er eine Kopie des Vaters.
  - Bei `exec` legt die **a.out-Datei** die initial gültigen Adressen fest.
  - Der **Stack** wächst und schrumpft implizit und streng linear, die Grenze steht im Stackpointer. Das BS gibt eine Maximalgröße vor.
  - Das **Datensegment** wächst nur **explizit** über den Systemaufruf **`brk`** (*break*). Man übergibt die erste ungültige Adresse als neue Obergrenze: größer heißt vergrößern, kleiner heißt verkleinern. Der Rückgabewert sagt, ob genug Platz war. So fließen Daten und Stack nicht ineinander.

### Prozessinterne Freispeicherverwaltung: malloc/free (Stapel 8.2)
- Mit `brk` wächst das Datensegment linear. Freigegebene Objekte liegen aber mitten drin und werden **nicht in umgekehrter Reihenfolge frei** wie beim Stack. Man kann sie deshalb nicht ans BS zurückgeben.
- Stattdessen verwaltet eine **Bibliothek im User-Adressraum**, ganz ohne BS, eine **Freispeicherliste**: `malloc(größe)` sucht dort einen passenden Block und ruft nur wenn nötig `brk` auf. `free(adresse)` hängt den Block wieder in die Liste ein. Die Größe hat sich die Bibliothek gemerkt. In C++ werden `new`/`delete` darauf abgebildet.

**Vergabestrategien** (Beispiel: Freiblöcke A–G, Anforderung 4):

| Strategie | Vorgehen | Vorteil | Nachteil |
|---|---|---|---|
| **First Fit** | erster ausreichend großer Block von vorne, Rest bleibt frei | schnell für kleine Anforderungen | zerlegt evtl. zufällig den größten Block; kleine Reste sammeln sich vorne an, die Suche wird länger |
| **Next Fit** | zyklische Liste, weitersuchen, wo man zuletzt aufgehört hat | anfangs sehr schnell | zerhackt große Blöcke **noch schneller**, große Anforderungen scheitern bald |
| **Best Fit** | ganze Liste durchsuchen, Block mit dem **geringsten Verschnitt** | große Blöcke bleiben lange erhalten | lange Suche; winzige, unbrauchbare Restblöcke; Sortieren nach Größe verteuert `free` |

- **Externe Fragmentierung:** Freie Lücken liegen *zwischen* belegten Blöcken. Benachbarte freie Blöcke sollte man **verschmelzen**. Das erfordert Durchsuchen oder eine Sortierung nach Adresse, was einer Sortierung nach Größe widerspricht. Alternativ **kompaktiert** man durch Umkopieren, was teuer ist.
- **Buddy-Algorithmus:** Es gibt nur Blöcke der Größe **2^k**.
  - **Vergabe:** Ein zu großer Block wird halbiert. Jede Teilung erzeugt zwei **Buddies**, die halbiert werden, bis die passende Größe erreicht ist. Bei Anforderung 3 aus 16 entstehen 8 (frei), 4 (frei) und 4 (vergeben).
  - Dadurch entsteht **interne Fragmentierung**: Der Verschnitt liegt *im* Block, im Beispiel ist 1 von 4 ungenutzt.
  - Es gibt **eine Liste pro Blockgröße**. Man sucht in der passenden Liste, sonst in der nächstgrößeren, und teilt dann.
  - **Freigabe:** Liegt der Buddy in der Liste derselben Größe, werden beide verschmolzen. Das wiederholt sich eine Stufe höher, bis kein Buddy mehr frei ist. **Verschmelzen ist dadurch billig.**
- **Praxis:** Große Blöcke werden eher nach First/Next Fit vergeben, kleine in wenigen festen Größen. Meist wird nicht gesplittet oder verschmolzen, und im Zweifel ruft man `brk` auf.
- *Übungsaufgabe:* Buddy mit einem 64er-Block. Man muss Anfragen durchspielen, Blöcke freigeben und prüfen, ob eine Anfrage der Länge 18 noch erfüllbar ist. Das sollte man können.

**Prüferfrage:** *„Was ist der Unterschied zwischen interner und externer Fragmentierung?“* Extern liegt freier Speicher in Lücken zwischen belegten Blöcken, und keine Lücke ist groß genug, obwohl die Summe reichen würde (First/Best Fit). Intern wird mehr vergeben als angefordert, und der Rest im Block bleibt ungenutzt (Buddy, Paging mit der letzten Seite).

---

## 10. Seitenverdrängung: FIFO, LFU, LRU, NRU, Clock (Stapel 9)

### Problem
Page Fault, aber **kein freier Page Frame** → welche Seite fliegt raus?
- **Optimal** wäre: die Seite, die **am längsten in der Zukunft nicht gebraucht** wird. Geht nicht, „Betriebssysteme sind keine Hellseher“.
- **Zufall**: einfach, aber zu pessimistisch.
- Also: **aus der jüngeren Vergangenheit auf die Zukunft schließen** (Lokalitätsprinzip). Ziel: das **Working Set** der lauffähigen Prozesse im Speicher halten.
- **Warum Working Set?** Zu wenige Frames → hohe Page-Fault-Rate (Seiten des Working Sets fehlen). Zu viele → Page-Fault-Rate sinkt kaum noch, Platz verschwendet. Optimum liegt im **Knick der Kurve** (Page Faults über belegte Frames).
- **Harte Randbedingung:** Das Sammeln von Information darf **nicht bei jedem Speicherzugriff weitere Speicherzugriffe** kosten, sonst wird alles um ein Vielfaches langsamer.
- **Wann verdrängen?** A) erst beim Page Fault (spätestmöglich) oder B) vorausschauend, sobald eine **Freispeicherreserve** unterschritten wird → Page Faults sind dann schneller behandelbar (Unix macht B).

### Die drei Grundansätze (jeweils mit „Umkehrschluss“)
| Verfahren | Idee | Umsetzung | Qualität |
|---|---|---|---|
| **FIFO** | am **längsten im Speicher** → wohl überholt | einfach (Liste nach Ladezeit) | schlecht: oft gebrauchte Seiten (Daten, Stack, Dienstprogramme) fliegen raus |
| **LFU** (least frequently used) | am **seltensten benutzt** → unwichtig | Zähler bei *jedem* Zugriff → zu teuer, bräuchte Hardware + Alterung | schlecht: alte Vielnutzer bleiben, frisch geladene Seiten fliegen sofort |
| **LRU** (least recently used) | am **längsten nicht benutzt** → unwichtig | Zeitpunkt jedes Zugriffs merken → zu teuer | **gut**, erfasst Lokalität (Ausnahme: sehr lange Schleifen) |

→ Ziel: **LRU annähern**, aber billig.

**Beispiel aus der Vorlesung** (3 Frames, Zugriffe 1,2,2,2,2,1,3, dann 4): FIFO verdrängt 1 (am längsten drin), LFU verdrängt 3 (nur 1 Zugriff), LRU verdrängt 2 (letzter Zugriff am längsten her). Beim nächsten Zugriff auf 1 zeigt sich, dass FIFO falsch lag.

### NRU (not recently used)
- Bei Zugriff wird im PTE ein **Reference-Bit (R)** gesetzt (nur ein Bit, keine Rechnung).
- **Alterung**: R-Bits werden periodisch zurückgesetzt.
- Verdrängt wird eine Seite mit **R = 0** (seit dem letzten Zurücksetzen nicht benutzt).

### Clock-Algorithmus (Unix, Uhrzeiger)
- Page Frames im **Kreis** wie ein Ziffernblatt, ein **Zeiger** läuft zyklisch.
- Frame mit R = 1 → R auf 0 setzen, weiter. Frame mit R = 0 → **als frei markieren** (letzter Zugriff ist über einen ganzen Umlauf her).
- Läuft **unabhängig von Page Faults** im Hintergrund (**Page Daemon**) und baut eine **Freispeicherreserve** auf.
- **Zeigergeschwindigkeit** passt sich der Länge der Freiliste an: über *lotsfree* → Zeiger steht; zwischen *minfree* und *lotsfree* → zwischen *slowscan* und *fastscan* (z. B. 100–200 Frames/s); unter *minfree* → Paging reicht nicht mehr → **Swapping** (ganze Prozesse auslagern).
- Zu langsam → Reserve läuft leer; zu schnell → riesige, unnötige Reserve, viele falsch verdrängte Seiten.
- **Two-Handed Clock**: zwei Zeiger mit festem Abstand und gleicher Geschwindigkeit. Vorderer setzt R zurück, hinterer gibt frei, falls R immer noch 0. Vorteil: Das „kürzlich benutzt“-Fenster ist kürzer als ein ganzer Umlauf (bei vielen GiB Speicher würde ein Umlauf sonst ewig dauern).

### Reclaim (im Übungsfeedback angemerkt!)
Ein freigegebener Frame wird **nicht sofort gelöscht**, sondern kommt in eine **Freiliste** (FIFO-Reihenfolge). Die Daten bleiben drin, bis der Frame neu belegt wird. Greift der Prozess vorher wieder auf die Seite zu, holt man den Frame einfach aus der Freiliste zurück → **Reclaim**, **kein Plattenzugriff** nötig.

### Trick: Reference-Bit über das Valid-Bit simulieren
Unix-PTEs haben **kein R-Bit**, nur Valid-, Dirty- und Schutzbits (dazu die **Core Map**: ein Eintrag pro Frame, belegt/frei/gesperrt, wo die Daten auf der Platte liegen).
- Page Daemon setzt bei einem gültigen Eintrag einfach **Valid = 0**, lässt aber die Frame-Nummer stehen.
- Nächster Zugriff → MMU löst **Page Fault** aus → Handler sieht: Frame-Nummer steht noch da → setzt Valid wieder auf 1, fertig (kein Plattenzugriff). Damit ist „wurde benutzt“ vermerkt.
- Alle weiteren Zugriffe bis zur nächsten Runde kosten **nichts extra**. Weil Zugriffe sich auf das Working Set konzentrieren, ist das effizient.
- Fand der Daemon Valid = 0 vor (also seit der letzten Runde nicht benutzt) → Frame in die Freiliste, Frame-Nummer im PTE gelöscht. Späterer Zugriff → Handler sucht in der Freiliste → **Reclaim** oder, wenn schon überschrieben, echtes Nachladen.

### Prüferfrage
**„Wie funktioniert der Clock-Algorithmus, und warum nimmt man nicht einfach LRU?“**
> LRU würde gut funktionieren, weil es die Lokalität erfasst, aber man müsste bei jedem Speicherzugriff den Zeitpunkt speichern, das sind zusätzliche Speicherzugriffe und viel zu teuer. Clock nähert LRU mit nur einem Bit pro Seite an: Ein Zeiger läuft im Kreis über die Frames. Ist das Referenzbit gesetzt, wird es gelöscht (die Seite bekommt eine zweite Chance); ist es schon 0, wurde die Seite einen ganzen Umlauf lang nicht benutzt und der Frame wird freigegeben. Freigegebene Frames behalten ihren Inhalt in einer Freiliste, sodass ein erneuter Zugriff per Reclaim ohne Plattenzugriff möglich ist.

### Thrashing und Swapping (Stapel 9.3)
- **Thrashing (Seitenflattern):** Die Working Sets aller aktiven Prozesse passen nicht mehr in den Speicher. Seiten werden verdrängt und kurz darauf wieder gebraucht, es entstehen ständig Page Faults. Die Platte kommt nicht hinterher, und der **Durchsatz bricht ein**. Den Clock-Zeiger noch schneller laufen zu lassen hilft unterhalb von *minfree* nicht mehr.
- **Swapping:** Man **reduziert die Zahl der aktiven Prozesse**, lagert ganze Prozesse aus und gibt deren Kacheln frei. Strategie:
  1. Zuerst inaktive Prozesse, die trotzdem Speicher belegen.
  2. Sonst große Prozesse, damit die Mehrheit weiterläuft.
  3. Wegen der Antwortzeiten muss nach einer Weile **getauscht** werden.
- Dafür gibt es zwei neue Zustände: **asleep swapped** (schlafend ausgelagert) und **ready to run swapped**. Ein schlafend ausgelagerter Prozess wechselt beim Wakeup nach *ready to run swapped*.

### Weitere Paging-Fragen
- **Seitengröße:**
  - **Kleine Seiten** bringen wenig Information pro Nachladen, also viele Plattenzugriffe, und dazu **große Page-Tabellen**.
  - **Große Seiten** erzeugen **interne Fragmentierung**, und Seiten liegen evtl. nur teilweise im Working Set.
  - Klassisch sind 4 KiB, heute auch 16 KiB.
- **Wann nachladen?**
  - **On demand**, also beim Page Fault (spätester Zeitpunkt).
  - **Prefetching:** Wenn man wegen eines Page Faults ohnehin im Kern ist, lädt man gleich ein, zwei Folgeseiten mit. Das lohnt sich bei sequenzieller Abarbeitung.
  - **Prepaging:** Beim Zurückholen eines geswappten Prozesses lädt man sein altes Working Set mit. **Unix macht das nicht**, weil die Reaktivierung dadurch langsamer wird und unsicher ist, ob die Seiten noch gebraucht werden.
- **Nicht verdrängbare Seiten:** z. B. gerade zu füllende E/A-Puffer im Kern oder der Plattentreiber-Code.

### TLB (Translation Lookaside Buffer)
- Läge die Page-Tabelle nur im Hauptspeicher, bräuchte jeder Zugriff einen **zusätzlichen** Speicherzugriff.
- Die ganze Tabelle in einen schnellen Cache zu legen geht aber auch nicht: Bei 32 Bit und 4 KiB hat sie 2^20, also über eine Million Einträge. Das wäre zu teuer und müsste bei jedem Prozesswechsel ausgetauscht werden.
- **Lokalität** hilft: Man cacht nur die PTEs des aktuellen Working Sets.
  - **Treffer:** schnelle Umsetzung.
  - **Fehlschlag:** Der PTE wird aus der Tabelle im Speicher nachgeladen und verdrängt einen alten Eintrag, wieder nach einer **NRU-Variante**.
- Weil nicht mehr die ganze Tabelle im Cache steht, kann man nicht über die Seitennummer indizieren. Der TLB ist deshalb ein **Assoziativspeicher**: Jeder Eintrag enthält Seitennummer und PTE, und alle Einträge werden **parallel** mit der gesuchten Seitennummer verglichen.

### Mehrstufiges Paging / Regionen
**Problem:** Beim reinen Paging zerhacken feste Seiten die logischen Segmente. Eine Seite kann halb Text und halb Daten sein.

**Lösung:** Die Adresse wird **dreiteilig**, z. B. **10 Bit Region | 10 Bit Seite | 12 Bit Offset**. Regionen entsprechen den Segmenten (Text, Daten, Stack), also bleibt die **logische Gliederung** erhalten. Innerhalb jeder Region gibt es feste **Seiten** mit einer eigenen Page-Tabelle. So ist die feste Zuteilungsgröße erhalten.

Die Umsetzung läuft über die **Regionstabelle**. Deren Eintrag zeigt auf die Page-Tabelle der Region, deren Eintrag auf die Kachel, und dazu kommt der Offset.

### Paging und fork: Copy-on-Write und vfork
- **Copy-on-Write:** `fork` kopiert nicht die Seiten, sondern nur die **Page-Tabelle**. Vater und Kind teilen sich zunächst dieselben Kacheln. Erst beim **ersten Schreibzugriff** auf eine Seite löst ein Page Fault aus, und der Trap-Handler legt eine Kopie an.
- **vfork:** Oft macht das Kind sofort `exec`, dann lohnt nicht einmal das Kopieren der Page-Tabelle. Bei `vfork` **leiht sich das Kind den Adressraum des Vaters**, und der **Vater schläft**, bis das Kind `exec` oder `exit` macht. Weil der Vater schläft, gibt es keine Nebenläufigkeitsprobleme. Der Vater findet danach evtl. einen vom Kind veränderten Adressraum vor.

**Prüferfragen:**
- *„Was ist Thrashing, und was tut Unix dagegen?“* Thrashing heißt: Die Working Sets passen nicht mehr in den Speicher, und das System ist nur noch mit Nachladen beschäftigt. Unix reagiert mit Swapping, also weniger aktiven Prozessen.
- *„Wozu dient der TLB?“* Er ist ein assoziativer Cache für die Page-Table-Einträge des Working Sets. Er spart den zusätzlichen Speicherzugriff pro Adressumsetzung.

---

## 11. Dateisystem intern: Blockabbildung, Inodes, Systemaufrufe, Kerndatenstrukturen, Buffer Cache (Stapel 10, 11)

### Was ein Dateisystem leisten muss (10.1)
Aus Nutzersicht ist eine Datei eine Bytefolge mit Pfadnamen, Hard- und Symlinks, Rechten und Gerätedateien (siehe Dateisystem aus Nutzersicht). Intern muss das Dateisystem das auf die **Plattenblöcke gleicher Größe** abbilden. Dazu verwaltet es:
- **Dateiinhalt**, also welche Blöcke zu welcher Datei gehören
- **Verwaltungsinformation pro Datei**: Bezeichner, Besitzer, Rechte …
- die **Verzeichnisstruktur**
- **Verwaltungsinformation fürs ganze Dateisystem**, z. B. die freien Blöcke

Das ist wieder **Speicherverwaltung**, nur für den Hintergrundspeicher.

**Wie bildet man die Bytefolge auf Blöcke ab?**

| Verfahren | Idee | Vorteil | Nachteil |
|---|---|---|---|
| **Zusammenhängend** | Datei in aufeinanderfolgende freie Blöcke (z. B. First Fit) | Byte-Zugriff trivial (Startblock + abzählen) | interne **und externe** Fragmentierung; Wachsen erfordert **Umkopieren** der ganzen Datei; die Blockstruktur wird gar nicht ausgenutzt |
| **Blockweise, verkettete Liste** | jeder Block verweist auf den nächsten | Wachsen/Schrumpfen einfach, keine externe Fragmentierung | **wahlfreier Zugriff** (z. B. auf Byte 4711) erfordert Durchlaufen der Liste; nicht in Unix |
| **Blockweise mit Blockindex** | Tabelle: Dateiblocknummer → Plattenblock (wie eine Page-Tabelle) | wahlfreier Zugriff direkt | Tabelle ist **variabel lang**, weil Dateien sehr unterschiedlich groß sind. Die Lösung ist der Inode (s. u.) |

Klassisch hatten Plattenblöcke 512 Byte. Zwei davon wurden zu einem logischen Block von 1 KiB zusammengefasst. Die **Freispeicherverwaltung** braucht keinen wahlfreien Zugriff, also wäre eine Liste o. k. Beim Kopieren großer Dateien braucht man aber viele Blöcke auf einmal, deshalb gibt es Mischformen.

### Das Unix-V7-Dateisystem (10.2)
**Inode** (Index-Node), einer pro Datei. Die **Inode-Nummer** ist der eindeutige Bezeichner der Datei. Der Inode enthält:
- Anzahl der **Hardlinks**
- **Dateityp** (Plain File, Verzeichnis, Gerätedatei, Named Pipe, Symlink)
- **UID, GID, Rechte** (rwx, SUID, SGID, Sticky)
- **Länge** und **Zeitstempel**
- die **13 Blockverweise**

Wichtig: **Der Dateiname steht nicht im Inode!** Alles außer der Inode-Nummer und den Blockverweisen sieht man bei `ls -l`.

**Die 13 Blockverweise:**
- 10 **direkte** Verweise
- 1 **einfach indirekter**: Er zeigt auf einen Block voller Blocknummern.
- 1 **doppelt indirekter**
- 1 **dreifach indirekter**

Rechnung bei 1-KiB-Blöcken und 4-Byte-Blocknummern: Ein Indirektblock fasst 256 Verweise. Damit ergibt sich eine maximale Dateigröße von **10 + 256 + 256² + 256³ Blöcken ≈ 16 GiB**. Das ist erstaunlich für die 70er, als Platten etwa 20 MB groß waren.

**Warum ist das pfiffig?**
- Der Inode hat eine **feste Größe**.
- Kleine Dateien (bis 10 Blöcke) erreicht man **direkt**.
- Riesige Dateien sind trotzdem möglich.
- Man braucht **höchstens 4 Plattenzugriffe** bis zum Datenblock.
- Mit größeren Blöcken wird es skalierbar.

**Aufbau des Dateisystems:** **Bootblock** (Block 0 des Root-Dateisystems, wird beim Booten geladen) | **Superblock** (Größe, Liste freier Inodes, **verkettete Liste von Blöcken voller freier Blocknummern**, damit man schnell einen oder viele freie Blöcke bekommt) | **Inode-Bereich** (Tabelle) | **Datenblöcke**.

**Verzeichnisse** sind Dateien mit Inode und Datenblöcken. Ihr Inhalt ist eine Folge von Einträgen **(Namenskomponente, Inode-Nummer)**. **Namen werden also über die Verzeichnisse verwaltet**, nicht über die Inodes. Ein Hardlink ist einfach ein weiterer Eintrag mit derselben Inode-Nummer.

**Pfadauflösung** am Beispiel `open("/usr/local/blub")`:
1. Der Inode von `/` ist beim Booten bekannt (Nr. 1).
2. Datenblock von `/` lesen: `usr` hat Inode 6.
3. Inode 6 lesen, dann seinen Datenblock: `local` hat Inode 9.
4. Inode 9 lesen, dann seinen Datenblock: `blub` hat Inode 12.

Ohne Optimierung kostet das **zwei Plattenzugriffe pro Pfadkomponente** (Inode und Datenblock). Deshalb gibt es den Buffer Cache und In-core-Inodes.

*Übungsaufgabe:* Wie ändert sich eine `ls -l`-Ausgabe nach `ln`, `ln -s`, `rm` usw., und wo speichert Unix diese Infos (im Inode bzw. im Verzeichnis)?

### Systemaufrufe der Dateiverwaltung (10.3)
Ein naiver Leseauftrag bräuchte vier Angaben: Datei, Position, Anzahl und Zieladresse. Zwei Optimierungen machen ihn effizienter. Erstens hält der Kern einen **Zustand pro geöffneter Datei**, damit nicht bei jedem Zugriff der Pfad neu aufgelöst wird. Zweitens verwaltet der Kern die **aktuelle Position**, weil meist sequenziell gelesen wird.

- **`open(pfad, flags, mode)`** löst den Pfad auf, findet den Inode und liefert den **ersten freien Eintrag der Deskriptortabelle** (z. B. 3). Die flags bestimmen lesen, schreiben oder anhängen. mode enthält die Anfangsrechte einer neuen Datei.
- **`read(fd, buf, len)`** und **`write(fd, buf, len)`** arbeiten **ab der aktuellen Position** und schieben sie weiter. Der Rückgabewert ist die Anzahl tatsächlich gelesener oder geschriebener Bytes. Er kann kleiner als len sein, z. B. am Dateiende.
- **`lseek(fd, offset, whence)`** mit whence = SEEK_SET (vom Anfang), SEEK_CUR (von der aktuellen Position) oder SEEK_END (vom Ende). Über das Ende hinaus entstehen **Dateien mit Löchern**, z. B. für Hashtabellen. Der Rückgabewert ist die neue Position.
- **`close(fd)`** löscht den Zustand im Kern.
- **`stat(pfad, buf)`** liest die Inode-Info, **ohne** die Datei zu öffnen (der Pfad wird dafür aufgelöst). `ls -l` nutzt das.
- `mkdir` / `rmdir`, **`link` / `unlink`**: Beim letzten `unlink` ist die Datei weg.
- **`dup(fd)`** kopiert einen Deskriptor in den **ersten freien** Eintrag. Wozu? Für **E/A-Umlenkung** wie `blah 2> err`:
  - *Naiv:* `close(2); open("err")`. Schlägt `open` fehl, kann man den Fehler **nicht mehr melden**, weil stderr schon zu ist.
  - *Richtig:* `fd = open("err")` (ein Fehler ginge noch auf stderr), dann `close(2)`, dann `dup(fd)` (landet in 2), dann `close(fd)`.
- **`mount(gerätedatei, mountpoint, optionen)`** hängt das Dateisystem einer anderen Platte oder **Partition** an einem Verzeichnis ein. Die Pfadauflösung wechselt dort in das andere Dateisystem, und was vorher unter dem Mountpoint lag, ist **verdeckt**. **Hardlinks über Dateisystemgrenzen gehen nicht**, weil Inode-Nummern nur **lokal** pro Dateisystem eindeutig sind.

### Kerninterne Datenstrukturen (11.1)
Es gibt drei Ebenen:
1. **Deskriptortabelle** (pro Prozess, in der user-Struktur): Eintrag fd zeigt auf …
2. **File-Tabelle** (systemglobal, **ein Eintrag pro open**) mit einem **Referenzzähler** (wie viele Deskriptoren zeigen darauf, > 1 nach `dup` oder `fork`), der **aktuellen Schreib-/Leseposition** und einem Verweis auf …
3. **Inode-Tabelle** (systemglobal) mit **In-core-Inodes**: Kopien der Inodes aller geöffneten Dateien, dazu ein Zähler (wie viele File-Einträge zeigen darauf), Gerät und Inode-Nummer. Man kommt so direkt an die Blockverweise.

`open` legt einen neuen Deskriptor und File-Eintrag an und erzeugt einen Inode-Eintrag oder zählt dessen Zähler hoch. `close` baut ab bzw. zählt runter. `read`, `write` und `lseek` verschieben die Position im File-Eintrag.

**Klassische Aufgabe: `open` vor oder nach `fork`?**
- **open vor fork:** Vater und Kind **teilen sich einen File-Eintrag und damit die Position**. Sie lesen *abwechselnd verschiedene* Teile der Datei.
- **open nach fork:** Es gibt zwei getrennte File-Einträge (aber einen Inode). Beide lesen **dasselbe** von vorn.

Das ist eine schöne Prüfungsfrage!

### Buffer Cache (11.2)
Der Buffer Cache sitzt zwischen Inode-Tabelle und Platte, im Kernadressraum, und erfüllt zwei Aufgaben:
- **Buffer:** Die Platte arbeitet nur blockweise, der Prozess will beliebige Bytebereiche. Der Cache entkoppelt beides.
- **Cache:** Mehrfache Zugriffe auf denselben Block brauchen keinen erneuten Plattenzugriff.

Er gilt für **alle** Plattenblöcke: Datenblöcke, Inode-Blöcke und Indirektblöcke.

**Schnittstelle:**
- **`bread(dev, blk)`**: Puffer belegen **und** den alten Inhalt von der Platte lesen (falls nicht schon im Cache).
- **`getblk(dev, blk)`**: nur einen leeren Puffer für den Block belegen. Das reicht, wenn man den Block komplett überschreibt.
- **`brelse(bp)`**: freigeben, ohne zu schreiben (Inhalt unverändert, z. B. nach read).
- **`bwrite(bp)`**: sofort auf die Platte schreiben.
- **`bdwrite(bp)`** (*delayed write*): erst schreiben, wenn der Puffer neu belegt wird oder `sync` kommt. Das spart Plattenzugriffe bei mehreren Schreibvorgängen in denselben Block. **Risiko:** Bei einem Absturz sind die Daten weg, deshalb regelmäßig `sync`.

**Ablauf von `write`:**
1. Puffer belegen. Ein teilweise überschriebener Block braucht `bread`, weil der alte Inhalt gebraucht wird. Ein ganz überschriebener Block braucht nur `getblk`.
2. Daten vom User-Adressraum in den Puffer **kopieren**.
3. Puffer freigeben, typischerweise mit `bdwrite`.

Freigegebene Puffer behalten ihren Inhalt in der Freiliste und können **reclaimed** werden. Das ist die Cache-Funktion. Klassisch wird bei Neubelegung nach **LRU** verdrängt. Heute wird der Buffer Cache über das **normale Paging** verwaltet.

**Dateizugriff vs. Zugriff auf das Datensegment:**
- Beim Datensegment übersetzt die **MMU** direkt. Nur bei einem Page Fault geht es in den Kern (evtl. nur Valid-Bit setzen oder Reclaim, sonst von der Platte).
- Ein Dateizugriff braucht **immer einen Systemaufruf**, also einen Kontextwechsel, dazu evtl. einen Plattenzugriff und **immer eine Kopie** vom Buffer Cache in den User-Adressraum.

**`mmap(addr, len, prot, flags, fd, off)`** blendet einen Dateibereich **seitenweise** in den Adressraum ein. Offset und Adresse liegen an Seitengrenzen. Man wählt nur lesen oder auch schreiben, Kopie (privat) oder Original (geteilt). Danach greift man wie auf normalen Speicher über Paging zu, **ohne Systemaufruf und ohne Kopie**. Bibliotheks-`read` puffert außerdem blockweise im User-Adressraum vor.

### Prüferfragen
- **„Wie findet Unix die Datei /usr/local/blub?“** Ausgehend vom Root-Inode wird jede Komponente im Datenblock des Verzeichnisses gesucht. Das liefert eine Inode-Nummer, mit ihr liest man den Inode und davon den nächsten Datenblock, bis die Datei erreicht ist.
- **„Wo steht der Dateiname?“** Im Verzeichnis, nicht im Inode. Deshalb kann eine Datei mehrere Namen haben (Hardlinks), und der Inode zählt sie.
- **„Was passiert bei open, read, close in den Datenstrukturen?“** Siehe die drei Ebenen oben, dazu der Buffer Cache.
- **„Warum delayed write, und was ist das Risiko?“** Weniger Plattenzugriffe gegen Datenverlust bei einem Absturz. Dagegen helfen `sync` bzw. die Konsistenzprüfung (siehe Platte/SSD).

---

## 12. Platte, SSD, Plattenzugriff (Stapel 12)

### Block- vs. Zeichengeräte
- **Blockgeräte**: Zugriff in Blöcken fester Größe (klassisch 512 B, heute 4 KiB), **wahlfrei** über Blocknummer adressierbar (Platte, SSD).
- **Zeichengeräte (Character)**: Bytestrom, meist **sequentiell** (Tastatur, Monitor, Drucker).

### Aufbau einer Festplatte
- Mehrere rotierende Scheiben auf einer **Spindel**, je Oberfläche ein **Schreib-/Lesekopf** an einem gemeinsamen beweglichen **Arm**.
- Oberfläche → **Spuren** → **Sektoren** (außen mehr Sektoren als innen). Sektor = Kopf (Sektornummer, Prüfsumme) + Daten (512 B) + Prüfsumme, dazwischen **Gaps**. Ein Block ist nur als Ganzes les-/schreibbar.
- **Zylinder** = dieselbe Spur auf allen Oberflächen (ohne Armbewegung lesbar).
- Zugriff auf Block x (Oberfläche i, Spur j, Sektor k): Arm auf Spur j (**Positionierzeit**, im Mittel ~8,5 ms), warten bis Sektor k unter dem Kopf ist (**Rotationswartezeit**, bei 7200 U/min im Mittel eine halbe Umdrehung = 4,17 ms), dann Kopf i aktivieren.
- **Armbewegungen und Umdrehungen sind der Hauptgrund für die Langsamkeit** → Daten einer Datei möglichst nah beieinander ablegen, sequentiell lesen.
- Platten-Cache: beim Warten auf den richtigen Sektor die überflogenen Blöcke gleich mitlesen.
- **Unix Fast File System (FFS/UFS)**: größere Blöcke (4/8 KiB, letzter Block aus 512-B-Fragmenten), Platte in **Zylindergruppen** mit eigenen Inodes und Datenbereich; Datei und ihr Inode in derselben Zylindergruppe, Dateien eines Verzeichnisses ebenfalls; Unterverzeichnisse woanders (damit die ganze Platte genutzt wird).
- **Bad Blocks**: früher eine spezielle Datei mit allen defekten Blöcken; heute **plattenintern** auf Ersatzblöcke umgeleitet (Abbildungstabelle im Controller).

### Zugriffsstrategien (Stapel 12.2)
- FIFO: Aufträge in Eingangsreihenfolge → viele lange Armwege.
- Kürzester Weg zuerst (SSTF): minimiert Armweg, aber Aufträge am Rand können verhungern.
- **Fahrstuhlalgorithmus (SCAN)**: Arm fährt in einer Richtung, solange es dort Aufträge gibt, dann Richtungswechsel. Kurze Wege **und** kein Verhungern → wird häufig eingesetzt (heute im Plattencontroller, weil nur der die echten Positionen inkl. Ersatzblöcke kennt).

### SSD (Unterschied Platte vs. SSD kam in der Prüfung dran!)
- **Flash-Speicher**, keine beweglichen Teile → **keine Arm- oder Rotationswartezeiten**, Zugriffszeit < 1 ms, wahlfreier Zugriff (weiterhin blockweise). → **Fahrstuhlalgorithmus sinnlos**.
- **Teurer** pro TB (~100 € vs. ~20 €).
- Ein Block kann **nur überschrieben werden, wenn er vorher gelöscht wurde**, und gelöscht wird nur in **großen Einheiten** (Löschblöcke, z. B. 512 KiB, viele Blöcke auf einmal).
- Jeder Löschbereich hat nur eine **begrenzte Anzahl Löschzyklen** (Verschleiß).
- Folge: Beim Überschreiben wird der neue Inhalt in einen **freien Block** geschrieben, der alte als „löschbar“ markiert. Eine **Abbildungstabelle** zwischen logischen Blocknummern (aus dem Inode) und physischen Blöcken ist nötig.
- Wenn der freie Bereich voll ist: Bereich mit den meisten „Löchern“ wählen, noch gültige Blöcke umkopieren, Bereich löschen (**Garbage Collection**). Ziel: alle Bereiche gleich oft löschen (**Wear Leveling**).
- **TRIM**-Kommando: das Dateisystem teilt der SSD mit, welche Blöcke nicht mehr gebraucht werden.

### Prüferfrage
**„Was ist der Unterschied zwischen einer Festplatte und einer SSD, und was bedeutet das fürs Betriebssystem?“**
> Die Festplatte ist mechanisch: rotierende Scheiben, ein Arm mit Köpfen. Ein Zugriff kostet Positionierzeit für den Arm und Rotationswartezeit, zusammen etwa 10 ms. Deshalb lohnt es sich, Daten zusammenhängend abzulegen (Zylindergruppen im FFS) und Aufträge mit dem Fahrstuhlalgorithmus zu sortieren. Eine SSD ist Flash-Speicher ohne bewegliche Teile, Zugriff unter 1 ms und wahlfrei, also bringt der Fahrstuhlalgorithmus nichts. Dafür kann man einen Block nicht einfach überschreiben: Er muss erst gelöscht werden, und Löschen geht nur in großen Bereichen, die sich nur begrenzt oft löschen lassen. Deshalb schreibt die SSD Änderungen in freie Blöcke, führt eine Abbildungstabelle, räumt im Hintergrund auf und verteilt das Löschen gleichmäßig (Wear Leveling); mit TRIM hilft das Dateisystem dabei. SSDs sind schneller, aber pro Terabyte teurer.

### Zugriffsalgorithmen im Detail (Stapel 12.2)
Beispiel aus der Vorlesung: Die Platte hat 12 Spuren, der Kopf steht auf Spur 5, und es kommen nacheinander Aufträge für die Spuren 2, 12, 3, 10, 1. Vereinfachend nimmt man einen Schrittmotor an, also eine konstante Armgeschwindigkeit.

| Verfahren | Vorgehen | Bewertung |
|---|---|---|
| **FCFS** (first come first served, wie FIFO) | in Eingangsreihenfolge: 5→2→12→3→10→1 | viele lange Armbewegungen, schlechte Auslastung bei verstreuten Aufträgen |
| **SSF** (shortest seek first, wie Shortest Job Next) | immer den nächstgelegenen Auftrag: 5→2→3→1→10→12 | gute Auslastung, aber **Verhungern** möglich, wenn ständig Aufträge in der Nähe nachkommen |
| **Fahrstuhl** (elevator) | in eine Richtung fahren, solange es dort noch Aufträge gibt, dann umkehren: 5→2, Umkehr →3→10→12, Umkehr →1 | akzeptable Zeiten, **kein Verhungern**; deshalb häufig eingesetzt |

Variante: **Zwischenstopps** einlegen, wenn unterwegs ein Auftrag für eine überfahrene Spur hinzukommt. Das geht nur mit einem Schrittmotor, bei Impulspositionierung ist das Ziel schon beim Start festgelegt.

*Übungsaufgabe:* einen gegebenen Auftragsverlauf mit dem Fahrstuhlalgorithmus zeichnen. Das sollte man können.

### Exkurse (12.3)
- **Bad Blocks:**
  - *Früher* wurden sie in einer **eigenen Datei** gesammelt, damit sie belegt sind. Nachteil: Backup-Programme müssen das Dateisystem kennen, um diese Datei auszulassen.
  - *Heute* übernimmt der **Plattencontroller** die Ersatzblöcke auf reservierten Spuren und führt eine Abbildungstabelle. Der Fahrstuhl muss dann **im Controller** laufen, weil nur der die echten Positionen kennt.
- **4-KiB-Blöcke hinter einer 512-Byte-Schnittstelle:** Die Platte liest intern den ganzen 4-KiB-Block, puffert ihn und gibt nur den angefragten Teil zurück. Oft werden 8 Blocknummern auf einmal angefordert. Wichtig ist, die 4-KiB-Einheiten **ausgerichtet** abzulegen, sonst verteilt sich eine logische Einheit auf zwei physische Blöcke.
- **SSD:** Details siehe oben. Neu ist hier die Abbildungstabelle zwischen den logischen Blocknummern im Inode und den physischen Blöcken. Dadurch bleibt **das Dateisystem unverändert**. Beim Überschreiben wird ein neuer Block geschrieben und der alte als löschbar markiert. Garbage Collection wählt den Löschbereich mit den meisten Löchern, kopiert die gültigen Blöcke um und löscht ihn. Das Ziel ist **gleichmäßige Abnutzung** (*wear leveling*), unterstützt durch **TRIM**.

### Konsistenzprüfung (12.4)
Ein Absturz kann Änderungen im Buffer Cache verlieren (`bdwrite` ohne `sync`). Bei Datenblöcken ist das ärgerlich für den Nutzer. **Kritisch** wird es bei den **Verwaltungsblöcken**: Inodes, Verzeichnisse und Freiliste. Dann kann es Blöcke geben, die nirgends zugeordnet sind oder zu zwei Dateien gehören, falsche Linkzähler und Dateien, die in keinem Verzeichnis stehen.

**Die Reihenfolge der Schritte entscheidet, wie schlimm es wird:**
- **Block freigeben:**
  - *Erst in die Freiliste, dann aus dem Inode austragen.* Ein Absturz dazwischen hinterlässt einen Block in der Freiliste **und** in der Datei. Er wird später einer zweiten Datei zugeteilt, und jemand sieht fremde Daten. **Fatal.**
  - *Erst aus dem Inode, dann in die Freiliste.* Schlimmstenfalls ist der Block **verloren** und die Platte wird scheinbar kleiner. **Harmloser.**
- **Block anlegen:**
  - *Erst im Inode eintragen, dann füllen, dann aus der Freiliste nehmen.* Das kann maximales Chaos erzeugen: falscher Inhalt, der zwei Dateien gehört.
  - *Besser:* erst füllen, dann aus der Freiliste austragen, dann in den Inode eintragen. Schlimmstenfalls hängt ein Block in der Luft.
  - *Üblich*, weil es zu delayed write passt: austragen, in den Inode eintragen, zuletzt schreiben. Risiko: Es stehen noch alte Daten im Block. Abhilfe ist, ihn vorher zu löschen. Bei der SSD passiert das automatisch.

Mit klassischen Dateisystemen ist das grundsätzlich **nicht ganz vermeidbar**. Deshalb gibt es **`fsck`** beim Hochfahren:
- Es vergleicht für jeden Inode die Anzahl der Verzeichniseinträge mit dem **Linkzähler**.
- Es prüft, ob **jeder Datenblock genau einmal** referenziert ist (Inode, Indirektblock oder Freiliste).
- Manches repariert es selbst: verlorene Blöcke kommen in die Freiliste, der Zähler wird auf die tatsächliche Anzahl gesetzt. Das ist dann konsistent, aber nicht unbedingt der beabsichtigte Zustand.
- Ein Block, der zwei Dateien gehört, braucht den **Administrator**.

### Moderne Dateisysteme (12.5)
- **Journaling (log-based):** Zuerst wird ein **Log der geplanten Änderungen** auf die Platte geschrieben, dann werden die Änderungen ausgeführt. Nach einem Absturz zieht man die fehlenden Schritte aus dem Log nach. Restrisiko: ein Absturz während das Log selbst geschrieben wird.
- **RAID** (*redundant array of independent disks*): Viele billige Platten plus Redundanz statt einer teuren.
  - **RAID 4:** n Datenplatten und **eine Paritätsplatte** (bitweises XOR). Fällt eine Platte aus, ergibt das XOR der übrigen ihren Inhalt. Jede Änderung betrifft 2 Platten, und die Paritätsplatte wird zum **Flaschenhals**.
  - **RAID 5:** Die Parität ist **über alle Platten verteilt**, die Last damit gleichmäßig.
  - Neue Inkonsistenzquelle: ein Absturz zwischen dem Datenschreiben auf Platte i und dem Paritätsupdate auf Platte j.
- **ZFS** (bei Linux ähnlich: Btrfs):
  - **Copy-on-Write-Transaktionen:** Jede Änderung schreibt **neue Blöcke** und lässt die alten bestehen. Ein neuer Datenblock erfordert eine neue Inode-Kopie, dann einen neuen Verzeichnisblock, einen neuen Verzeichnis-Inode und so weiter **bis zur Wurzel**. Erst das **Umsetzen der Wurzel** macht die Änderung gültig. Man hat also **entweder den alten oder den neuen Zustand, nie etwas dazwischen**. Alte Versionen können als Schnappschüsse eine Weile erhalten bleiben.
  - **Prüfsummen in jedem Knoten** über die darunterliegende Struktur. Damit erkennt man bei gespiegelten Platten die richtige Kopie, auch wenn die Platte keinen Fehler meldet, und kann regelmäßig automatisch prüfen.
  - **128-Bit-Blocknummern** statt 32 Bit.

**Prüferfragen:**
- *„Warum ist der Fahrstuhlalgorithmus besser als SSF?“* SSF optimiert lokal und kann weit entfernte Aufträge verhungern lassen. Der Fahrstuhl garantiert, dass jede Spur spätestens bei der nächsten Fahrt in ihre Richtung bedient wird.
- *„Warum braucht man fsck, und wie vermeiden moderne Dateisysteme das?“* Ein Absturz mitten in einer mehrschrittigen Operation hinterlässt inkonsistente Verwaltungsdaten. Journaling protokolliert die Änderungen vorher, ZFS macht Änderungen per Copy-on-Write erst mit dem Umsetzen der Wurzel atomar gültig.
- *„Wie funktioniert RAID 4/5?“* Über die Datenplatten wird eine XOR-Parität gebildet. Fällt eine Platte aus, rekonstruiert man sie aus dem XOR der übrigen. RAID 5 verteilt die Parität und vermeidet so den Flaschenhals.

---

## 13. Geräteverwaltung: Terminals, Controller, Gerätetreiber, Booten (Stapel 13)

### Zeichengeräte, Terminals, Monitore (13.1)
- Unix unterscheidet **Blockgeräte** (Platte: Blöcke mit Nummer, wahlfreier Zugriff) und **Zeichengeräte** (Byteströme, **rein sequenziell**: Tastatur, Monitor, Drucker, Maus).
- **Geschichte:** Erst gab es **schreibende Terminals** (Teletypes, **TTY**), also Schreibmaschinen mit Rechneranschluss, die zeilenweise arbeiteten. Danach kamen **Glas-TTYs** mit 24×80 Zeichen plus Statuszeile, bei denen Scrollen die Papierrolle ersetzte. Beide nutzten eine serielle Schnittstelle (V.24) mit **ASCII** und Steuerzeichen wie CR (Wagenrücklauf) und LF (Zeilenvorschub). Daher kommt der Name `tty` bis heute.
- **Heutige Monitore** arbeiten mit einer **Pixelmatrix**, getrennt von der Tastatur. Die Videoschnittstelle hat drei Farbsignale **R, G, B**. Früher war sie analog (Elektronenstrahl in der Kathodenstrahlröhre), heute digital (LCD/TFT mit Hintergrundlicht und Farbfiltern). Das Bild wird zeilenweise z. B. 60-mal pro Sekunde aufgefrischt, und zwar aus dem **Bildspeicher** im Controller. Früher gab es einen Textmodus (25×80 Zeichen plus Attribute), heute einen Grafikmodus (Farbe und Intensität pro Pixel).
- **Gerätecontroller:**
  - Sie enthalten die **Ansteuerungslogik**, z. B. die Armimpulse bei der Platte oder die Pixelsignale beim Monitor.
  - Sie haben **Puffer**: Blockpuffer, Bildspeicher, oder bei der Tastatur einen **UART**. Das ist ein Seriell-parallel-Wandler: Das Zeichen kommt seriell herein und geht parallel über den Bus.
  - Sie haben einen **eigenen Prozessor**, der Aufträge unabhängig von der CPU abarbeitet, und **Geräteregister**.

### Systemaufrufe und Gerätetreiber (13.2)
- **Ziel ist Geräteunabhängigkeit.** Geräte werden als **Special Files** angesprochen, mit derselben Schnittstelle wie Dateien. Deshalb funktioniert E/A-Umlenkung auch auf Geräte. Es gibt `mknod` (Gerätedatei anlegen), `open` (anmelden, evtl. reservieren), `close`, `read` und `write` (nicht jedes Gerät kann beides) sowie **`ioctl`** für gerätespezifische Einstellungen.
- **`open` auf einer Gerätedatei** läuft wie bei einer normalen Datei: Pfad auflösen, Deskriptor, File-Tabelle, Inode-Tabelle. **Aber:** Der Inode enthält keine Blocknummern, sondern die **Major Number** (Gerätetyp) und die **Minor Number** (welches konkrete Gerät). Die Major Number indiziert die **Device Switch Table**, und die verweist auf die Funktionen des **Gerätetreibers**.
- **Treibertypen:**
  - **Blockgerätetreiber** bieten `open`, `close` und **`strategy`** (Lesen und Schreiben mit einem Richtungsparameter).
  - **Zeichengerätetreiber** bieten `open`, `close`, `read`, `write` (getrennt) und `ioctl`.
  - Es gibt **einen Treiber pro Gerätetyp**, parametrisiert mit der Minor Number.

**Aufbau eines Treibers in zwei Hälften:**
- **Obere Hälfte (Auftrag):** `read` kommt an. Ist das Gerät belegt, wird der Auftrag in die **Auftragswarteschlange** gestellt und der Prozess schlafen gelegt, weil `read` meist blockierend ist.
- **Untere Hälfte (Interrupt-Handler):** Das Gerät meldet „fertig“. Der Handler holt die Daten aus dem Controllerpuffer in einen Kernpuffer, **weckt den wartenden Prozess** und gibt den **nächsten Auftrag** ans Gerät.
- `write` funktioniert analog. Die Warteschlange enthält dann auch die Daten, und `write` kann blockierend sein oder nicht.
- **Flusskontrolle:** Ist die **High Watermark** erreicht, nimmt der Treiber keine Aufträge mehr an und der Prozess schläft. Bei der **Low Watermark** weckt der Interrupt-Handler ihn wieder. *Das ist im Kern ein Erzeuger/Verbraucher-Problem!*
- **Aufgaben eines Treibers zusammengefasst:**
  - Aufträge hardwareabhängig an den Controller geben
  - Fertigmeldungen (Interrupts) entgegennehmen, Puffer auslesen, Ergebnisse melden
  - Prozess und Gerät über **Warteschlangen entkoppeln**
  - nach einer Fertigmeldung automatisch den nächsten Auftrag abschicken (nach einer Strategie, nicht unbedingt FCFS)
  - Flusskontrolle
- **Programmed I/O vs. DMA:**
  - Bei **Programmed I/O** (typisch für die Tastatur) behält die CPU bzw. der Treiber die Kontrolle. Der Tastaturtreiber besteht fast nur aus der Interrupt-Hälfte, weil Tastendrücke asynchron kommen.
  - Bei **DMA** (*Direct Memory Access*, typisch für Platten) kopiert der **Controller die Daten selbst in den Hauptspeicher**. Er muss dafür die Zieladresse kennen, und der Speicher muss verfügbar sein. Erst danach meldet er sich.
  - Es gibt Mischformen.
- **Terminaltreiber** haben zwei Modi:
  - **Raw:** jedes Zeichen sofort und unverändert an den Prozess.
  - **Cooked:** **zeilenweise**, und der Treiber wertet Sondertasten aus: Backspace, Ctrl-U (Zeile löschen), Zeilenende CR/LF, Ctrl-S/Ctrl-Q (Ausgabe anhalten/fortsetzen), **Ctrl-C wird zu SIGINT**. Die Cooked-Logik ist geräteunabhängig.
  - Eingestellt wird das per `ioctl` bzw. in der Shell mit **`stty`** (`stty -a` zeigt alles an): Baudrate, **Echo** (bei Passwörtern aus), Zeilenendekodierung, Flusskontrolle, raw/cooked, Signaltasten.

### Booten und Herunterfahren (13.3)
**Booten** (beispielhaft, stark versions- und hardwareabhängig):
1. Beim Einschalten springt die CPU in den **Bootstrap-Code im EPROM** an fester Adresse.
2. Dieser fragt den Plattencontroller an. Antwortet keine Platte, wird übers Netz gebootet.
3. **Block 0** (Bootblock) wird geladen. Er enthält ein kleines Programm, das `/boot` und dann den Kern (`/vmunix`) lädt.
4. Der Kern initialisiert sich und baut **Prozess 0 „von Hand“**, also nicht per `fork`. Prozess 0 erzeugt per `fork` die Prozesse 1 und 2 und kümmert sich später ums **Swapping**. **Prozess 2** ist der **Page-Daemon** (Seitenverdrängung).
5. **Prozess 1 = `init`** führt `/etc/init` aus. Ein Kind arbeitet das Shellskript **`/etc/rc`** ab: Geräte initialisieren, **`fsck`**, Dateisysteme **mounten**, **Daemons** starten (z. B. `lpd`, `inetd`).
6. Daueraufgaben von init: **Zombies verwaister Prozesse einsammeln**, also ihre proc-Struktur freigeben, und bestimmte Prozesse bei Bedarf **neu starten** (*respawn*). Außerdem macht init einen `fork` pro Arbeitsplatz, der ein **Login** bereitstellt. Nach dem Login startet eine Shell, heute eher die grafische Oberfläche.

**Herunterfahren** mit `shutdown`: Ein Signal an init bewirkt, dass es **kein Respawn mehr** macht, **alle Prozesse beendet**, **`sync`** aufruft (Buffer Cache auf die Platte, siehe delayed write) und dann **`halt`** ausführt.

### Prüferfragen
- **„Wie kommt ein `read` auf einer Gerätedatei beim richtigen Treiber an?“** Über Deskriptor, File-Tabelle und Inode-Tabelle. Der Inode enthält Major und Minor Number. Die Major Number indiziert die Device Switch Table, dort steht die `read`-Funktion des Treibers, und die Minor Number wählt das konkrete Gerät.
- **„Was macht ein Gerätetreiber?“** Er nimmt Aufträge entgegen, gibt sie an den Controller und behandelt dessen Fertig-Interrupts. Er entkoppelt Prozess und Gerät über Warteschlangen (mit Flusskontrolle) und weckt wartende Prozesse.
- **„Was ist der Unterschied zwischen DMA und Programmed I/O?“** Bei Programmed I/O transportiert die CPU die Daten. Bei DMA schreibt der Controller selbst in den Speicher, und die CPU wird erst danach per Interrupt informiert.
- **„Was macht init?“** Es initialisiert das System über `/etc/rc`, startet die Logins, sammelt verwaiste Zombies ein und startet Dienste neu.

---

## 14. Nebenläufigkeit: Grundbegriffe, kritischer Abschnitt, Erzeuger/Verbraucher (Stapel 14)

### Warum entsteht das Problem?
- Ein Prozess allein läuft **deterministisch**: gleiche Eingabe → gleicher Ablauf, gleiches Ergebnis.
- Mehrere Prozesse teilen sich die CPU, der Scheduler schaltet zu **nicht vorhersehbaren** Zeitpunkten um → **verzahnte Ausführung**, der Gesamtablauf ist **nichtdeterministisch**. Das heißt **Nebenläufigkeit** (concurrency). Mit einer CPU nur **Quasi-Parallelität**.
- Solange sich Prozesse **nicht beeinflussen**, ist jeder Einzelablauf trotzdem deterministisch. Problematisch wird es bei **gemeinsamen Betriebsmitteln**.
- **Lesen** ist unkritisch, solange das Gelesene reproduzierbar ist (Plattenblock, Speicherzelle). Kritisch: gemeinsame Dateiposition (gleicher File-Table-Eintrag nach fork), Tastatur (ein gelesenes Zeichen ist „verbraucht“). **Schreiben** auf Gemeinsames → fast immer nichtdeterministisch.

### Das Standardbeispiel: count++ (genau so kam es in der Prüfung!)
`count++` ist **keine** unteilbare Operation, sondern drei Maschinenbefehle:
1. `load count → Register`
2. `Register + 1`
3. `store Register → count`

Wird ein Prozess zwischen 1 und 3 unterbrochen und ein anderer macht `count--`, arbeiten beide mit dem **alten Wert**. Beispiel aus der Vorlesung: count = 7, einer erhöht, einer verringert → am Ende steht 8 oder 6 statt 7. Das nennt man **Lost Update**: Das Ergebnis enthält nur die Änderung des Langsameren, weil er die des Schnelleren überschreibt.

### Begriffe
- **Race Condition**: Ergebnis hängt von der zufälligen Ausführungsreihenfolge ab.
- **Kritischer Abschnitt**: Codestück, das auf gemeinsame Daten zugreift und **nicht verzahnt** mit einem anderen kritischen Abschnitt auf denselben Daten ablaufen darf.
- **Gegenseitiger Ausschluss** (mutual exclusion) = **mehrseitige Synchronisation**: höchstens einer zur Zeit im kritischen Abschnitt, Reihenfolge egal.
- **Einseitige Synchronisation**: eine Reihenfolge wird erzwungen („erst erzeugen, dann verbrauchen“): der Verbraucher wartet auf den Erzeuger, nicht umgekehrt.
- **Verklemmung (Deadlock)**: Prozesse warten zyklisch aufeinander, keiner kommt weiter.
- **Verhungern (Starvation)**: ein Prozess kommt nie dran, obwohl das System insgesamt läuft.
- **After-you-after-you**: beide lassen sich ständig gegenseitig den Vortritt, keiner kommt rein (kein klassischer Deadlock, weil es sich jederzeit auflösen *könnte*).

### Was das BS schon schützt
Eigene Adressräume, Zugriffsrechte auf Dateien (nur gegenüber *anderen* Nutzern), kein direkter Gerätezugriff, Kern-Datenstrukturen nicht zugreifbar, Spooling für den Drucker, Pipes/Sockets sind vom BS geschützt. Im Einprozessor-Unix-Kern gibt es **keine Preemption** (ein Systemaufruf läuft bis zum Ende oder bis zum sleep); Nebenläufigkeit im Kern entsteht aber durch **Interrupt-Handler**. Bei **Shared Memory** und gemeinsamen Dateien muss der Programmierer selbst synchronisieren.

### Erzeuger/Verbraucher (Producer/Consumer)
- Erzeuger legt Elemente in einen **Puffer (Warteschlange)**, Verbraucher entnimmt sie.
- **Einseitige Synchronisation 1:** Verbraucher muss warten, wenn der Puffer **leer** ist.
- **Einseitige Synchronisation 2** (bei begrenztem Puffer): Erzeuger muss warten, wenn der Puffer **voll** ist.
- Das sind **zwei einseitige** Synchronisationen, keine mehrseitige. Aber die **Umsetzung** braucht zusätzlich eine **mehrseitige**: der Füllstandszähler `count++/count--` und das Ein-/Aushängen in die Liste sind kritische Abschnitte.

**Die Probleme der naiven Lösung (aus der Vorlesung, gut zum Erklären):**
1. `count++`/`count--` nicht atomar → Zähler stimmt nicht → Elemente in „leerer“ Schlange oder Platz in „voller“.
2. Einhängen/Aushängen in der verketteten Liste nicht atomar → bei mehreren Erzeugern hängen sich zwei an dasselbe Element, bei mehreren Verbrauchern entnehmen zwei dasselbe.
3. **Prüfen und Handeln getrennt**: Platz für noch 1 Element (count = max−1), Erzeuger 1 prüft „Platz da“, hängt an, wird vor count++ unterbrochen; Erzeuger 2 prüft auch „Platz da“ → am Ende count = max+1.
4. **Lost Wakeup**: Erzeuger sieht „voll“, will schlafen, wird vorher unterbrochen; Verbraucher entnimmt und ruft `wakeup` auf, aber noch schläft niemand → verpufft. Erzeuger schläft danach für immer (bei Puffergröße 1 schläft am Ende auch der Verbraucher → Deadlock).
5. **Alles in einen Lock packen ist falsch**: Wartet der Erzeuger bei vollem Puffer **innerhalb** des Locks, kann der Verbraucher den Lock nie bekommen und nie Platz schaffen → **Deadlock**.

→ „Selbst wenn man ein Nebenläufigkeitsproblem erkannt hat, kann ein falscher Einsatz von Schutzmechanismen zu noch größeren Problemen führen.“

**Richtige Lösung mit Semaphoren** (siehe Abschnitt 17): `platz` = N, `produkt` = 0, `mutex` = 1.
```
Erzeuger:                     Verbraucher:
  erzeuge(x)                    P(produkt)    // warten, falls leer
  P(platz)    // warten, falls voll       P(mutex)
  P(mutex)                      x = entnehme()
  einfuege(x); count++          count--
  V(mutex)                      V(mutex)
  V(produkt)  // Verbraucher wecken      V(platz)      // Erzeuger wecken
                                verbrauche(x)
```
**Wichtig:** Das Warten (`P(platz)` / `P(produkt)`) steht **außerhalb** des Mutex. Sonst Deadlock wie in Punkt 5.

### Die anderen klassischen Probleme (Stapel 14.2/14.4, kurz)
- **Leser/Schreiber**: viele Leser gleichzeitig erlaubt, Schreiber exklusiv, während des Schreibens keine Leser (Lösung in Abschnitt 16).
- **Speisende Philosophen**: 5 Philosophen, 5 Stäbchen, jeder braucht beide Nachbarstäbchen. Jedes Stäbchen = eigener kritischer Abschnitt → **geschachtelte** kritische Abschnitte. Nehmen alle gleichzeitig das linke → **Deadlock**. Lösung z. B. nur **4 Stühle** (Semaphor mit 4), dann bekommt immer mindestens einer beide Stäbchen. Ganzen Tisch als einen kritischen Abschnitt → kein Deadlock, aber unnötig wenig Nebenläufigkeit.

### Kritischer Abschnitt und Race Condition genauer (Stapel 14.2)
- Ein **ungeschützter kritischer Abschnitt** erzeugt eine **Wettlaufbedingung (Race Condition)**: Das Ergebnis hängt von der zufälligen Verzahnung ab und kann *unsinnig* sein.
- Nicht jede Nichtdeterminiertheit ist ein Fehler. Schreiben drei Prozesse nacheinander 1, 2, 3 in eine Variable, gewinnt der letzte. Das ist nichtdeterministisch, aber **so programmiert**.
- Die Abhilfe ist **Unteilbarkeit (Atomarität)** gegenüber den anderen Prozessen, also **gegenseitiger Ausschluss (mutual exclusion)**. Das ist eine **mehrseitige Synchronisation**, weil alle Beteiligten gegenseitig voneinander abhängen. Bild: ein Gang, so schmal, dass nur einer hindurchpasst.
- Zuerst muss man erkennen, **was** geschützt werden muss: Änderungen gemeinsamer Daten durch mehrere Prozesse und exklusiv nutzbare Geräte.
- **Lock-Verfahren:** **Eintrittsprotokoll** `lock` (Tür zu) und **Austrittsprotokoll** `unlock` (Tür auf).

### Leser/Schreiber-Problem (14.2)
Ein Datenbestand wird von vielen gelesen und von einigen geschrieben. **Beliebig viele Leser gleichzeitig sind o. k.**, aber Schreiben schließt alle anderen aus, Leser wie Schreiber.

**Vorlesungsbeispiel:** Ein `Cursor` mit einem `Point` (x, y). `move(p)` setzt x und y, `position()` liest x und y.
- **Zwei Schreiber verzahnt:** A setzt x1, wird unterbrochen, B setzt x2 und y2, dann setzt A y1. Ergebnis **(x2, y1)**, das niemand wollte.
- **Leser und Schreiber verzahnt:** Der Leser liest x1, der Schreiber setzt P2, der Leser liest y2. Er glaubt **(x1, y2)**, also weder alt noch neu.
- Lösung mit einem Lock in `move` **und** in `position`: Das ist korrekt. Der Leser bekommt evtl. den alten Wert, das ist aber zulässig. **Allerdings schließen sich jetzt auch Leser gegenseitig aus**, das Leser/Schreiber-Problem ist also *nicht* gelöst. Die echte Lösung folgt später mit einem Leserzähler (siehe Locks bzw. Semaphore).

### Speisende Philosophen und Deadlocks (Stapel 14.4)
Fünf Philosophen, fünf Teller, **fünf Stäbchen**, und jeder braucht das linke **und** das rechte. Jedes Stäbchen ist ein kritischer Abschnitt, und wer beide nacheinander nimmt, erzeugt **geschachtelte kritische Abschnitte**. Greifen alle gleichzeitig zuerst links, hält jeder ein Stäbchen und wartet auf das des Nachbarn: **Verklemmung (Deadlock)**. Allgemein hat A schon X und wartet auf Y, B hat Y und wartet auf X.

**Die vier Bedingungen** (alle müssen zusammenkommen):
1. **Exklusive Belegung** von Betriebsmitteln.
2. **Halten und Warten:** Jeder Beteiligte hat schon etwas und wartet auf mehr.
3. **Keine Wegnahme:** keine freiwillige Abgabe, kein Zwangsentzug.
4. **Zyklisches Warten:** ein Zyklus von „fordert an / belegt durch“, also *unterschiedliche Schachtelung*.

Die ersten drei ergeben geschachtelte kritische Abschnitte, erst die vierte macht daraus einen Deadlock.

**Behandlung:**
- **Ignorieren** (häufig in der Praxis, nicht bei sicherheitskritischen Systemen wie einer Bremssteuerung). Der Nutzer merkt das Hängen und bricht ab.
- **Erkennen und Beheben:** Ein Dienstprogramm prüft den Betriebsmittelgraphen periodisch auf **Zyklen** und beendet einen Prozess zwangsweise. Das ist aufwendig. Bei den Philosophen wäre das ein **Diener**.
- **Verhindern**, indem man eine Bedingung ausschließt:
  1. *Exklusivität* lässt sich meist nicht aufheben. Ausnahme ist **Spooling**: Nur der **Druckerdaemon** greift auf den Drucker zu, alle anderen legen Aufträge in ein Verzeichnis. Bei den Philosophen würde der Diener füttern.
  2. *Halten und Warten:* **alles auf einmal anfordern**, also beide Stäbchen gleichzeitig nehmen. Allgemein ist das Verschwendung, und man weiß oft vorher nicht, was man braucht.
  3. *Keine Wegnahme:* **freiwillige Abgabe**, also das Stäbchen wieder hinlegen. Dann muss ggf. der alte Zustand wiederhergestellt werden (siehe STM).
  4. *Zyklus:* Betriebsmittel nach einer **festen Reihenfolge/Nummerierung** anfordern. Bei den Philosophen: **ein Linkshänder** nimmt zuerst rechts.
- **Vermeiden: Bankiersalgorithmus.** Die **Maximalanforderungen** sind vorher bekannt, und eine Belegung wird nur gewährt, wenn der Zustand **sicher** bleibt, also eine Reihenfolge existiert, in der alle fertig werden.
  - Beispiel: 10 Einheiten. A hat 2 von maximal 5, B hat 1 von maximal 3, C hat 5 von maximal 9, also sind 2 frei.
  - Der Zustand ist **sicher**: B braucht maximal 2 und wird fertig, dann sind 3 frei. A braucht 3 und wird fertig, dann sind 5 frei. C braucht 4.
  - Eine Anforderung von **B wird gewährt**. Eine von **C wird abgelehnt**, weil danach nur 1 frei wäre und jeder noch mehr verlangen könnte, also ein **unsicherer Zustand**.
  - Oft nicht realisierbar, weil der Bedarf unbekannt ist.
- **Übliche Philosophen-Lösung:** **nur vier Stühle**, also höchstens vier gleichzeitig am Tisch. Dann bricht der Zyklus. Umgesetzt wird das später mit einem Semaphor mit Initialwert 4.

### Ausblick: Mehrprozessor und verteilte Systeme
- Auf **Mehrprozessorsystemen** gibt es echte Parallelität, also mehr Konfliktpotenzial und komplexere Synchronisation.
- **Verteilte Systeme** haben getrennte Betriebsmittel und kommunizieren per **Nachrichtenaustausch**. Das kostet Zeit, kann verloren gehen und braucht ein Format (Protokoll). Die Partner können in **unterschiedlichen Zuständen** sein. Gemeinsame Betriebsmittel gibt es trotzdem, z. B. eine Datei auf einem Dateiserver, die zwei Clients ändern.
- **Begriffe:**
  - **Nebenläufigkeit** = Parallelität (mehrere CPUs) + Quasi-Parallelität (eine CPU).
  - Ursachen der Beeinflussung sind **Konkurrenz** (Betriebsmittel) und **Kooperation** (gewollte IPC).
  - Synchronisation ist **mehrseitig** (gegenseitiger Ausschluss) oder **einseitig** (A wartet auf B, z. B. der Verbraucher auf Daten).

**Prüferfragen:**
- *„Welche Bedingungen führen zum Deadlock, und wie verhindert man ihn bei den Philosophen?“* Nenne die vier Bedingungen, dann je eine Gegenmaßnahme: ein Linkshänder, beide Stäbchen gleichzeitig, das Stäbchen zurücklegen, vier Stühle.
- *„Was ist ein sicherer Zustand?“* Es gibt eine Abarbeitungsreihenfolge, in der alle Prozesse mit ihrem Maximalbedarf fertig werden.

---

## 15. Multithreading (Stapel 15)

### Wozu Threads?
**Beispiel:** ein Editor mit drei Teilaufgaben: Nutzereingaben (höchste Priorität), Seitenformatierung (mittlere) und Garbage Collection (niedrigste). Alle arbeiten auf gemeinsamen Daten.
- **Ein sequenzieller Prozess:** keine Nebenläufigkeit. Der Programmierer müsste vorher planen, wann was drankommt, aber das Nutzerverhalten ist unbekannt.
- **Mehrere Prozesse:** gut abgeschottet und vom Scheduling priorisierbar, aber **getrennte Adressräume**. Man braucht Shared Memory oder IPC.
- **Multithreading:** **mehrere Kontrollfäden in einer Prozesshülle**.
  - Jeder Thread hat **eigenen PC, eigene Register und eigenen Stack**, also eigene lokale Variablen.
  - Alle teilen sich **Adressraum, offene Dateien und Betriebsmittel**.
  - Ein Hauptfaden spaltet Threads ab und sammelt sie wieder ein.
- Die Abarbeitung ist **nichtdeterministisch**, man will aber meist **E/A-Determinismus** (gleiche Eingabe, gleiche Ausgabe). Deshalb braucht man **Synchronisation innerhalb des Prozesses**. Damit ist Multithreading die ideale Spielwiese für den Rest der Vorlesung und die Übungen. Auf Mehrprozessoren bringt es echte Parallelität und damit Geschwindigkeit.

### User-Threads vs. Kernel-Threads
- **User-Threads:** Der Kern weiß nichts davon und plant weiterhin ganze Prozesse ein. Scheduling und Umschaltung muss eine Bibliothek im User-Mode erledigen. Das ist **selten sinnvoll**: zusätzlicher Aufwand in der Anwendung, keine echte Parallelität, und blockiert ein Thread, blockiert der ganze Prozess.
- **Kernel-Threads / LWP** (*lightweight processes*): Die Threads sind **Grundlage des Kern-Schedulings**, und der Prozess wird zur **passiven Hülle**, die den Adressraum bereitstellt. Threads lassen sich auf mehrere CPUs verteilen. User-Threads werden auf LWPs abgebildet, naheliegend **1:1**. Das ist das Modell der Übungen. Der Kern kann so auch eigene Aufgaben als Threads laufen lassen (vgl. Kernel-Threads statt Softwareinterrupts).

### Notationen
- Frühe Sprachen hatten `cobegin … || … coend` (*concurrent*), z. B. erst `h = x`, dann parallel `v = h || w = h`.
- **Java:** eine Klasse mit `Runnable.run()`, ein `new Thread(obj).start()` führt `run` nebenläufig aus.
- **C++** hatte lange nichts Eigenes, seit **C++11** gibt es `std::thread t(run, args); t.join();`, intern über Pthreads.
- **Unix: POSIX-Threads (Pthreads)**, seit Mitte der 90er, standardisiert.

### Pthreads
- **`pthread_create(&t, attr(=0), prozedur, parameter)`** erzeugt einen Thread, der die Prozedur im **selben Adressraum** ausführt.
- **`pthread_join(t, &rueckgabe | 0)`** sammelt ihn ein und wartet, falls er noch läuft. Ein fertiger, nicht eingesammelter Thread ist eine Art **Zombie**.
- **`pthread_exit`** beendet vorzeitig.
- **Vergleich mit fork/exit/wait:** `fork` erzeugt eine **Kopie** des Adressraums, ein Thread läuft **im** Adressraum des Prozesses. Kindprozesse können den Vater überleben. **Threads sterben mit dem Prozess**: Was am Prozessende nicht eingesammelt ist, wird vernichtet.

**Beispielprogramm aus der Vorlesung:** Zwei Threads („Hello World“ und „Hallo Welt“) teilen sich den globalen Zähler `z`. Es sollen **insgesamt genau 10 Zeilen** ausgegeben werden, die Reihenfolge ist egal.
```
for(;;) { if (z < 10) { z++; cout << text; } else break; }
```
**Zwei Fehler:**
1. **Lost Update** bei `z++`: Beide lesen denselben Wert, also wird zu wenig gezählt und es entstehen zu viele Zeilen.
2. **Check-then-act:** Bei `z == 9` prüfen beide „< 10“ und zählen beide hoch. Es entstehen **11 Zeilen**.

**Lösung:** `pthread_mutex_t zMutex;` mit `pthread_mutex_lock` vor dem `if` und `unlock` im then-Teil. **Typischer Fehler:** das `unlock` im **else-Zweig vergessen**. Hier ist das harmlos, weil der Thread ohnehin endet, im Allgemeinen ist es ein Hänger. Merke: *Ein `lock` vor einer Verzweigung braucht ein `unlock` in jedem Zweig.*

In den Folien steckt das in einer C++-Hülle: Klasse `Mutex` mit `lock()` und `unlock()`.

*Übungsaufgabe:* Zwei Threads lesen aus derselben offenen Datei und addieren Ergebnisse auf einem Einprozessor. Gibt es Probleme? Ja: gemeinsame Dateiposition, gemeinsame Variablen. Man muss begründen können, wo.

### Prüferfragen
- **„Was ist der Unterschied zwischen Prozess und Thread?“** Ein Prozess ist die Hülle mit eigenem Adressraum und eigenen Betriebsmitteln. Ein Thread ist ein Ausführungsstrang darin mit eigenem PC, Registern und Stack. Threads eines Prozesses teilen sich Adressraum und Dateien. Das macht Kommunikation billig, aber Synchronisation nötig.
- **„Warum sind Kernel-Threads meist besser als User-Threads?“** Der Kern kann sie auf mehrere CPUs verteilen und einzeln blockieren lassen. Bei reinen User-Threads blockiert ein Systemaufruf den ganzen Prozess, und es gibt keine echte Parallelität.

---

## 16. Locks / Mutex: was sie tun und wie man sie baut (Stapel 16, 17)

### Was macht ein Mutex? (Daran ist ein Kommilitone gescheitert, unbedingt können!)
> Ein Mutex (mutual exclusion) ist ein Objekt mit einem Zustand **frei/belegt** (Schlossvariable `key`) und zwei Operationen. **`lock()`** ist das **Eintrittsprotokoll**: Ist der Mutex frei, wird er **in einem unteilbaren Schritt** auf belegt gesetzt und man darf in den kritischen Abschnitt. Ist er belegt, **wartet** man (aktiv in einer Schleife oder blockierend schlafend), bis er frei wird. **`unlock()`** ist das **Austrittsprotokoll**: setzt ihn wieder auf frei und weckt ggf. Wartende. So ist garantiert, dass sich **höchstens ein** Thread zwischen lock und unlock befindet. Alle beteiligten Threads müssen **dasselbe (globale) Mutex-Objekt** benutzen, und **alles**, was kritisch ist, muss zwischen lock und unlock stehen. Der Mutex selbst ist nur dann korrekt, wenn das Prüfen und Setzen von `key` **atomar** ist, z. B. per Test-and-Set bzw. atomarem Exchange.

### Warum ist es schwer, einen Lock zu bauen? (Die Fehlversuche aus Stapel 16)
| Versuch | Idee | Problem |
|---|---|---|
| Interrupts aus | kein Interrupt → kein Prozesswechsel | nur Einprozessor, nur im Kern, Interrupts sind zeitkritisch, sperrt viel zu viel |
| 1: gemeinsame Variable `key` | `while(key); key = true;` | Prüfen und Setzen getrennt → **beide** sehen false und gehen rein (kein gegenseitiger Ausschluss). Der Zugriff auf `key` ist selbst ein kritischer Abschnitt („man kann sich nicht am eigenen Schopf aus dem Sumpf ziehen“) |
| 2: eigene Variable = Absicht | `key1 = true; while(key2);` | beide erklären Absicht, beide warten ewig → **Deadlock** |
| 3: Absicht zurücknehmen | bei Konflikt key1 = false, zufällig warten, neu | **After-you-after-you** möglich |
| 4: feste Priorität | Prozess 1 gewinnt immer | unfair, Prozess 2 kann **verhungern** |
| 5: abwechselnd (`favorit`) | nur der Favorit darf, unlock gibt Rolle ab | funktioniert nur, wenn beide gleich oft wollen; sonst wird einer **blockiert**, obwohl frei |
| **3 + 5 kombiniert** (Peterson-artig) | Absicht + Favorit nur im Konfliktfall | **funktioniert** für 2 Prozesse, aber nur ohne Caches |

**Problem moderner Mehrkernrechner:** Jede CPU hat eigene **Caches**. Schreibt CPU 1 `key1 = true` nur in ihren Cache, liest CPU 2 aus dem Hauptspeicher noch `false` → beide gehen rein. Deshalb gibt es **spezielle atomare Maschinenbefehle**, die langsamer sind, den Cache sofort durchschreiben und Lesen + Ändern + Schreiben **in einem Schritt** erledigen. Während des Befehls ist das Speicherwort für andere CPUs gesperrt.

### Test-and-Set (bzw. atomares Exchange im aktuellen Semester)
```
lock(key):   while (TestAndSet(key)) ;   // liefert alten Wert, setzt key = true
unlock(key): key = false;
```
- Alter Wert false → war frei, ist jetzt **für mich** belegt, ich bin drin.
- Alter Wert true → war schon belegt; erneutes Setzen auf true schadet nicht → weiter warten.
- Im WiSe 26/27 zeigt der Dozent das mit `std::atomic<bool>` und `exchange(true)`: „Das Wichtige ist, dass diese Operation weder durch das Scheduling mittendrin unterbrochen werden kann, noch durch das Caching bei Mehrkernsystemen verfälscht wird.“ Dadurch gegenseitiger Ausschluss **und** Verklemmungsfreiheit.
- Alternative: **Load-Locked / Store-Conditional** (Store schlägt fehl, wenn jemand dazwischen zugegriffen hat).

### Aktives vs. blockierendes Warten
- **Aktives Warten (Spin-Lock, busy waiting)**: in der while-Schleife „im Kreis drehen“. Verschwendet CPU bis zum Ende der Zeitscheibe; auf **Einprozessor sinnlos** (der andere kann ja erst nach einem Wechsel freigeben). **Sinnvoll** bei **kurzen** kritischen Abschnitten auf **Mehrprozessorsystemen** (der andere läuft vielleicht gerade auf einer anderen CPU und ist gleich fertig).
- **Blockierendes Warten (Block-Lock)**: belegt → `sleep(key)`, CPU abgeben; `unlock` setzt key = false und ruft `wakeup(key)`. Standard in realen Implementierungen (pthreads).
- **Problem: Lost Wakeup.** A sieht „belegt“, wird **vor** dem sleep unterbrochen; B ruft unlock + wakeup auf → verpufft (Unix-wakeup hinterlässt keinen Zustand); A schläft danach für immer. Ursache: Block-Lock selbst ist wieder ein kritischer Abschnitt.
- **Lösungen je nach Umgebung:**
  - Einprozessor-Kern: Block-Lock als **Systemaufruf** (keine Preemption im Kern). Wenn auch Interrupt-Handler beteiligt sind (die als Erzeuger wakeup rufen): **Interrupts kurz ausschalten** im Block-Lock. (Schlafen mit ausgeschalteten Interrupts ist ok, weil jeder Prozess seinen **eigenen Interrupt-Kontext** hat.) Interrupt-Handler selbst dürfen **nie schlafen** (kein Prozesskontext, zeitkritisch).
  - Mehrprozessor / User-Mode: Block-Lock zusätzlich mit einem **Spin-Lock** schützen. Damit man nicht mit dem Spin-Lock schläft (→ Deadlock), gibt es **`sleepl(wchan, spin)`**: erst in die Sleep Queue einreihen, **dann** Spin freigeben, dann switch. Nach dem Aufwecken Spin wieder holen und Bedingung **erneut prüfen**.

### Leser/Schreiber mit Locks
```
Leser:                          Schreiber:
  lock(S)                         lock(RW)
  count++                         schreiben
  if (count == 1) lock(RW)        unlock(RW)
  unlock(S)
  lesen                // nicht geschützt, nebenläufig erlaubt
  lock(S)
  count--
  if (count == 0) unlock(RW)     // „der Letzte macht das Licht aus“
  unlock(S)
```
- RW schließt Schreiber gegen Schreiber und gegen Leser aus. Der **erste** Leser schließt RW, der **letzte** öffnet ihn.
- S schützt `count`, denn ohne S: Lost Update beim Zählen, oder zwei Leser erhöhen fast gleichzeitig und keiner sieht count == 1, oder ein Schreiber schnappt sich RW zwischen Prüfung und lock.
- **Nachteil:** Leser werden bevorzugt; tröpfeln ständig neue Leser nach, **verhungert** der Schreiber.

### Ereignisvariablen (Condition Variables) (Stapel 17.2)
- Für **einseitige** Synchronisation: `signal()` nach dem Erzeugen, `wait()` vor dem Verbrauchen.
- Fall 1: Verbraucher zuerst → `wait` blockiert, `signal` weckt ihn. Fall 2: Erzeuger zuerst → `signal` muss **Zustand hinterlassen** (nicht verpuffen), damit `wait` später sofort durchläuft. (Es gibt auch verpuffende Varianten, dann braucht man eine zusätzliche Zustandsvariable.)
- Kann **nicht mitzählen**, wie viele Elemente erzeugt wurden.
- Ähnlichkeit: wait ≈ lock, signal ≈ unlock. Ein Lock, der **initial belegt** ist und asymmetrisch benutzt wird (Erzeuger nur unlock, Verbraucher nur lock), simuliert eine Ereignisvariable.

### Prüferfrage
**„Warum reicht es nicht, vor dem kritischen Abschnitt `while (belegt); belegt = true;` zu schreiben?“**
> Weil Prüfen und Setzen zwei getrennte Schritte sind. Zwei Threads können beide `belegt == false` lesen, bevor einer von ihnen `true` schreibt, und gehen dann beide hinein. Der Zugriff auf die Schlossvariable ist selbst ein kritischer Abschnitt. Lösung: eine atomare Maschineninstruktion wie Test-and-Set oder Exchange, die den alten Wert liefert und gleichzeitig `true` schreibt, ohne dass jemand dazwischenkommen kann, auch nicht über Caches einer anderen CPU.

---

## 17. Semaphore (Stapel 18, Übungsschwachstelle UEB09!)

### Kernidee
Von **Dijkstra (1965)**, Verfeinerung des blockierenden Wartens. Name aus der Bahntechnik (Signal vor einem Gleisabschnitt). Statt einer booleschen Schlossvariable ein **Zähler ≥ 0**: er gibt an, **wie viele noch eintreten dürfen**.

- **P (passeren, down, wait, acquire)**: Ist der Zähler > 0 → **dekrementieren** und weiter. Ist er 0 → **blockieren** (in die Warteschlange).
- **V (vrijgeven, up, signal/post, release)**: **inkrementieren** bzw. einen Wartenden aufwecken.
- P ≈ lock, V ≈ unlock, aber mit Zähler.

### Was man mit dem Initialwert ausdrückt (das ist der Kern, den man erklären muss)
| Initialwert | Bedeutung | Beispiel |
|---|---|---|
| **1** | kritischer Abschnitt (binärer Semaphor, wie Mutex) | `P(s); krit. Abschnitt; V(s)` |
| **0** | einseitige Synchronisation: Abschnitt ist **anfangs geschlossen** | Erzeuger `V(s)` nach dem Erzeugen, Verbraucher `P(s)` vor dem Verbrauchen |
| **N > 1** | Verwaltung von **N gleichartigen Betriebsmitteln** | N Pufferplätze, 4 Stühle bei den Philosophen |

- **V verpufft nie**, weil es den Zähler erhöht. Deshalb kann ein Semaphor im Gegensatz zur Ereignisvariable **mitzählen**: Zähler = Anzahl erzeugter, noch nicht verbrauchter Elemente (Füllstand).
- Ein Semaphor kann aber **keine Obergrenze** ausdrücken → bei begrenztem Puffer ein **zweiter Semaphor** für die freien Plätze (stoppt den Erzeuger).
- Erzeuger/Verbraucher vollständig: siehe Abschnitt 14 (`platz = N`, `produkt = 0`, `mutex = 1`). In C++20: `std::counting_semaphore platz(10), produkt(0)` mit `acquire()`/`release()`; pthreads: `sem_init`, `sem_wait`, `sem_post`.
- Philosophen: `stick[i]` je mit 1, `chair` mit 4. Ablauf: P(chair); P(stick[i]); P(stick[(i+1)%5]); essen; V(stick[i]); V(stick[(i+1)%5]); V(chair).

### Fair vs. unfair
- Dijkstras Semaphore sind **fair**: FIFO-Warteschlange, wer zuerst kommt, darf zuerst.
- Problem: **Konvois**. Zwei Threads mit einer Schleife, in der ein kurzer kritischer Abschnitt liegt: Durch die strikte Reihenfolge schafft jeder nur **einen** Durchlauf pro Zeitscheibe und blockiert dann wieder, statt viele Durchläufe am Stück zu machen → stark ausgebremst.
- **Unix nimmt deshalb unfaire Semaphore** auf Basis von sleep/wakeup: V erhöht immer den Zähler und weckt **alle** Wartenden; im P muss man in einer **while-Schleife erneut prüfen**. Nachteil: **Thundering Herd** („donnernde Herde“: alle werden geweckt, nur einer kommt rein).

### Probleme von Semaphoren
- Wie Locks: P/V kann man **vergessen** oder **falsch platzieren** (z. B. P vor einem if, aber V nur in einem Zweig), sie sind nicht an Blockstruktur gebunden. Geschachtelte Abschnitte → Deadlock-Gefahr.
- Manchmal **zu mächtig**: P kombiniert „prüfen ob verfügbar“ + „blockieren“ + „reservieren“. Beim Buffer-Cache-Beispiel kann sich während des Wartens die Lage ändern (der gewünschte Block ist inzwischen woanders), das kann P nicht ausdrücken → umständliche Zusatzabfragen.
- Deshalb später **Monitore** (Stapel 19): Sprachkonstrukt, das den gegenseitigen Ausschluss automatisch macht.

### Prüferfrage
**„Löse Erzeuger/Verbraucher mit begrenztem Puffer mit Semaphoren und erkläre jeden Semaphor.“**
> Ich brauche drei: `mutex` mit 1 schützt den eigentlichen Pufferzugriff samt Zähler, das ist der kritische Abschnitt. `platz` mit N zählt die freien Plätze: Der Erzeuger macht vorher `P(platz)` und blockiert, wenn der Puffer voll ist. `produkt` mit 0 zählt die vorhandenen Elemente: Der Verbraucher macht vorher `P(produkt)` und blockiert, wenn der Puffer leer ist. Nach dem Einfügen ruft der Erzeuger `V(produkt)`, nach dem Entnehmen der Verbraucher `V(platz)`. Wichtig ist die Reihenfolge: erst auf Platz bzw. Produkt warten und **dann** den Mutex nehmen. Wer den Mutex hält und dann wartet, blockiert den anderen, der ihn befreien müsste → Deadlock.

### Implementierung von Semaphoren (Stapel 18.2)
```
class Sema { int count; Queue q; ... }
P(): if (count == 0) q.enqueue(self);   // blockieren
     else count--;
V(): if (!q.empty()) q.dequeue();      // ersten Wartenden wecken, count bleibt 0
     else count++;
```
**Unterschiede zum blockierenden Lock:**
1. Der Semaphor hat einen **Integer-Zähler** statt einer booleschen Schlossvariable. Für den Zähler gibt es kein Test-and-Set. Prüfen und Herunterzählen sind getrennte Schritte, deshalb sind **P und V selbst kritische Abschnitte**.
2. Der klassische Dijkstra-Semaphor ist **fair** (FIFO-Warteschlange). Das Block-Lock aus der Vorlesung baut auf `sleep`/`wakeup` und ist unfair.
3. Daraus folgt: Beim fairen Semaphor reicht im P ein **`if`**. Wer im V geweckt wird, *darf* sicher hinein, und der Zähler bleibt 0, damit niemand überholt. Beim Block-Lock weckt `wakeup` **alle**, also muss jeder neu prüfen, daher die **`while`-Schleife**.

**Lost Wakeup auch hier:** P stellt `count == 0` fest, wird vor dem Einschlafen unterbrochen, ein anderer macht V, und der erste schläft danach ewig. Die Absicherung hängt vom Ort ab:
- **Einprozessor-Unix-Kern ohne Interrupt-Handler:** nichts nötig, wegen der Nicht-Preemption.
- **Mit Interrupt-Handlern:** zusätzlich Interrupts ausschalten.
- **Mehrprozessor-Kern:** P und V mit einem **Spinlock** umschließen und mit **`sleepl`** blockieren, das den Spinlock vor der Prozessorabgabe freigibt. Ggf. zusätzlich Interrupts ausschalten.
- **User-Mode (Bibliothek):** wie im Mehrprozessor-Fall, also Spinlock und eine sleepl-Variante.

Die fertige Implementierung bekommt dafür ein Feld `spin`, ein `enqueue`, das sich an sleepl anlehnt, und den Rahmen `disable/enable interrupts` plus `spin_lock/spin_unlock`.

---

## 18. Monitore (Stapel 19)

### Einordnung: Rückblick auf alle Synchronisationsmittel
| Szenario | Art | Mittel |
|---|---|---|
| kritischer Abschnitt, Leser/Schreiber | **mehrseitig** | implizit über Nicht-Preemption (Einprozessor-Kern), **Spinlocks** (Interrupt-Ausschluss, Test-and-Set, Peterson-artige Algorithmen ohne Spezialbefehl), **blockierende Locks** (fair mit FIFO oder unfair mit sleep/wakeup, intern Spinlock + sleepl) |
| Erzeuger/Verbraucher | **einseitig** | **Ereignisvariablen** (wait/signal): Initialzustand *geschlossen*, **asymmetrisch** benutzt (Erzeuger nur signal, Verbraucher nur wait) |
| Betriebsmittelverwaltung | N Exemplare | **Semaphore**: Zähler mit Initialwert 1 (mehrseitig), 0 (einseitig) oder N (Verwaltung) |

Zusammenhänge: Mehrseitige Synchronisation ist Ressourcenverwaltung mit *einer* Ressource. Einseitige Synchronisation lässt sich mit den Mitteln der mehrseitigen nachbilden, wenn der Anfangszustand „geschlossen“ ist.

### Idee der Monitore
**Problem:** `lock`/`unlock` bzw. P/V stehen **verstreut im ganzen Programm** und werden leicht **vergessen**.

**Lösungsschritte:**
1. Objektorientierung: Gemeinsame Daten werden in einer **Klasse** gekapselt (damals „abstrakter Datentyp“). Der Zugriff geht nur über Methoden, und die Locks stecken in den Methoden.
2. **Monitore** (Brinch Hansen und Hoare, Mitte der 70er) gehen weiter: **Alle Methoden eines Monitors sind implizit gegenseitig ausgeschlossen.** Nie laufen zwei Methoden desselben Monitors gleichzeitig. Man schreibt **gar keine Locks** mehr. Einen Monitor zu deklarieren reicht, den Rest erledigt der Compiler.

Für **einseitige** Synchronisation haben Monitore **Ereignisvariablen** (*condition variables*) mit `wait` und `signal`. Wichtig: **`signal` verpufft**, wenn niemand wartet (anders als V). Deshalb braucht man eine **zusätzliche Abfrage** (z. B. `bool voll`).

**Beispiele (Freistil-Syntax „monitor“ in C++):**
- **Zähler-Monitor:** `inc` macht `z++`, `dec` macht `z--`, `wert` macht `return z`. Ohne jeden expliziten Schutz ist das korrekt, weil die Methoden implizit ausgeschlossen sind. Als C++-Simulation muss man in jede Methode lock/unlock einfügen. Bei `wert` geht `return` innerhalb des Locks nicht, also: `lock; i = z; unlock; return i;`.
- **Integer-Mailbox (ohne Überlaufschutz):**
  ```
  rein(w): wert = w; voll = true; gefuellt.signal();
  raus():  if (!voll) gefuellt.wait(); voll = false; return wert;
  ```
  Der implizite Lock verhindert hier den **Lost Wakeup**. Wird der Verbraucher nach „leer“ unterbrochen, hängt der Erzeuger am Monitoreingang. Dafür muss **`wait` den Monitor verlassen** (wie **sleepl**), sonst entsteht ein Deadlock.
  - Zum Vergleich mit Semaphor: Initialwert 0. V verpufft nicht, also braucht man **keine Zusatzabfrage**, und es können sogar mehrere Werte gepuffert werden.

### Faire (originale) vs. unfaire Monitore
**Original (total fair):**
- `wait` verlässt den Monitor. Man wartet immer nur auf *ein* Ereignis. Signale werden nicht gespeichert.
- Weckt `signal` einen Wartenden, **blockiert der Signalisierer selbst** und lässt den Geweckten vor, weil der „schon länger da“ war. Daraus ergeben sich zusätzliche Ein- und Ausgänge und faire Warteschlangen. Der Signalisierer kommt vor Neuankömmlingen wieder dran.
- **Leser/Schreiber mit Monitor:** Das Lesen selbst darf nicht im Monitor stattfinden, sonst gäbe es keine parallelen Leser. Deshalb gibt es drei Operationen: `lesen_ein` (`leser++`), `lesen_aus` (`leser--`, bei 0 `schreibbar.signal()`) und `schreiben` (`if (leser > 0) schreibbar.wait(); …schreiben…; schreibbar.signal()`).
  - Leser haben weiter Vorrang, die Lösung ist also nicht fair gegenüber Schreibern.
  - Mit total fairen Monitoren entsteht eine **absurde Kette**: Der letzte Leser bleibt in `lesen_aus` hängen, weil er Schreiber 3 vorlässt, der lässt Schreiber 2 vor, und so weiter. Erst am Ende verlassen alle nacheinander den Monitor. **Deshalb sind heutige Monitore unfair.**
- **Unfaire Monitore:** nur zwei Eingänge und zwei Ausgänge. Ein Geweckter betritt den Monitor wieder, sobald der Signalisierer ihn verlassen hat. Es gibt keine FIFO-Warteschlangen, Warten wird direkt auf **sleepl/wakeup** abgebildet. Konsequenz: **Aus `if (…) wait` wird `while (…) wait`**, weil ein anderer schneller gewesen sein kann.

*Übungsaufgabe:* Philosophen mit dem Monitor `essenswunsch(i)` / `essen_fertig(i)`, die beide Stäbchen setzen bzw. freigeben. Funktioniert das? Man muss begründen können, ob gewartet wird, wenn ein Stäbchen belegt ist, und ob das Verhungern oder Deadlocks erzeugt.

### Monitore implementieren bzw. simulieren (19.2)
- **Im Compiler**, wenn die Sprache Monitore kennt.
- **Mit Semaphoren:** ein gemeinsamer Semaphor mit **Initialwert 1** um *jede* Monitoroperation (P am Anfang, V am Ende), dazu **pro Ereignisvariable ein Semaphor mit Initialwert 0** (wait wird P, signal wird V).
  - Unterschiede zur echten Monitor-Semantik:
    1. Ein signal ohne Wartenden muss **verpuffen**.
    2. Beim fairen Monitor blockiert signal, wenn jemand wartet.
    3. Die Signal-Warteschlange hat Vorrang vor Neueintritten.
  - Punkte 2 und 3 lässt man bei unfairen Monitoren weg. Für Punkt 1 braucht man eine **Zusatzabfrage**: V nur, wenn jemand wartet, P nur, wenn nichts da ist.
- **Mit Pthreads:** `pthread_mutex_t` sowie **`pthread_cond_t` mit `pthread_cond_wait(&cond, &mutex)`** und `pthread_cond_signal`. **Wait bekommt den Mutex als Parameter**, um ihn beim Schlafen freizugeben (das sleepl-Prinzip). In der C++-Hülle heißt das `Condition::wait(Mutex&)`.
  - **Mailbox als Simulation:** explizit `schutz.lock()`/`unlock()`, **`while (!voll) gefuellt.wait(schutz)`** (weil wakeup alle weckt), und **den Wert noch innerhalb des Locks in eine lokale Variable** lesen und erst danach zurückgeben. Sonst könnte nach dem unlock ein anderer den Wert schon geändert oder verbraucht haben.
- **Java:**
  - `synchronized(obj) { … }` ist ein kritischer Abschnitt mit `obj` als Schlossvariable. Er schützt nur gegen andere Abschnitte, die über *dasselbe* Objekt synchronisieren.
  - Innerhalb davon gibt es `obj.wait()` (gibt das Schloss ab, wie sleepl), `notify()` (weckt *einen* beliebigen Thread) und `notifyAll()` (weckt alle, wie wakeup).
  - **`synchronized` an Methoden** macht die Klasse zum **Monitor**.
- **C++11:** `std::mutex`, `std::unique_lock<std::mutex> lck(m)` am Methodenanfang (wie ein Monitor) und `std::condition_variable` mit `wait(lck)` und `notify_one`. Intern steckt Pthreads dahinter.

### Prüferfragen
- **„Was ist ein Monitor, und welchen Vorteil hat er gegenüber Semaphoren?“** Ein Monitor ist eine Klasse, deren Methoden implizit gegenseitig ausgeschlossen sind, ergänzt um Ereignisvariablen für einseitige Synchronisation. Man kann das Sperren nicht vergessen oder falsch paaren, weil es der Compiler erledigt.
- **„Warum steht bei Condition Variables `while` statt `if`?“** Weil unfaire Monitore bzw. Pthreads alle Wartenden wecken und ein anderer Thread zwischen dem signal und dem Wiedereintritt schneller sein kann. Die Bedingung muss deshalb neu geprüft werden.
- **„Was ist der Unterschied zwischen signal und V?“** signal verpufft, wenn niemand wartet. V merkt sich das Ereignis im Zähler.

---

## 19. Petrinetze (Stapel 20, kam in der Prüfung dran: Netz zum kritischen Abschnitt erklären!)

### Wozu?
Locks, Semaphore usw. beantworten, **wie** man ein Problem löst. Petrinetze beschreiben, **was** erlaubt und was verboten sein soll, also die **Synchronisationsbedingungen** selbst, grafisch. (Carl Adam Petri, ab 1962. Im Kurs nur pragmatisch, keine Theorie.)

### Bestandteile (die Begriffe musst du sicher benutzen)
- **Stelle** (Kreis) = Zustand bzw. Bedingung („vor A“, „im kritischen Abschnitt“, „Puffer hat ein Element“).
- **Transition** (Rechteck/Balken) = Zustandsübergang, Aktion (Funktion A, lock, unlock).
- **Kanten** (Pfeile): immer Stelle → Transition oder Transition → Stelle (Stellen und Transitionen wechseln sich ab, **gerichteter Graph**). Eingangsstellen / Ausgangsstellen einer Transition.
- **Marken (Token)** (schwarze Punkte) = aktueller Zustand (**Markierung**). Mehrere Marken in einer Stelle = z. B. mehrere Prozesse im selben Zustand.
- **Schalten/Feuern**: Eine Transition ist **aktiviert**, wenn **alle** Eingangsstellen mindestens eine Marke haben. Beim Schalten wird aus **jeder Eingangsstelle eine Marke abgezogen** und in **jede Ausgangsstelle eine Marke gelegt** (Schalten dauert „null Zeit“). Die Markenzahl muss dabei **nicht** gleich bleiben.
- **Kantengewichte**: so viele Marken werden abgezogen bzw. hinzugefügt.
- **Kapazität** einer Stelle: maximal so viele Marken → zusätzliche, implizite Schaltbedingung (Transition kann nicht schalten, wenn die Ausgangsstelle überlaufen würde).
- **Lebendig**: Es gibt immer mindestens eine Transition, die schalten kann. **Todesgefährdet (verklemmungsgefährdet)**: Man kann in eine Markierung geraten, in der **keine** Transition mehr schalten kann (= Deadlock).

### Die drei Synchronisationsbausteine
1. **Sequenz / einseitige Synchronisation**: Stelle zwischen A (Thread 1) und B (Thread 2), anfangs **ohne Marke**. Erst wenn A geschaltet hat, liegt dort eine Marke und B kann schalten. → **Semaphor mit 0**: V nach A, P vor B.
2. **Alternative / gegenseitiger Ausschluss**: gemeinsame Eingangsstelle für A und B mit **genau einer Marke** → entweder A oder B. → **Semaphor mit 1**.
3. **Beschränkte Nebenläufigkeit**: gemeinsame Stelle mit **n Marken** → höchstens n gleichzeitig. → **Semaphor mit n**.

### Das Netz zum kritischen Abschnitt (so zeichnet es der Prüfer)
```
 Prozess 1                         Prozess 2
   ( • )  vor lock                    ( • )  vor lock
     |                                  |
  [lock1] <------- ( • ) ------->   [lock2]          ( • ) = Synchronisationsstelle "frei",
     |              ^  ^                |                     anfangs genau 1 Marke
   (   )  im k.A.   |  |              (   )  im k.A.
     |              |  |                |
  [krit.Abschn.1]   |  |           [krit.Abschn.2]
     |              |  |                |
   (   )            |  |              (   )
     |              |  |                |
  [unlock1] --------+  +---------- [unlock2]
     |                                  |
   (   ) danach                       (   ) danach
```
**So erklärst du es:**
- Jeder Prozess ist eine Kette aus Stellen und Transitionen (lock → kritischer Abschnitt → unlock). Die Marke in seiner Kette zeigt, wo er gerade ist.
- In der Mitte liegt die **gemeinsame Stelle „kritischer Abschnitt frei“** mit **genau einer Marke**. Sie ist Eingangsstelle von **beiden** lock-Transitionen und Ausgangsstelle von **beiden** unlock-Transitionen.
- `lock1` kann nur schalten, wenn Prozess 1 „vor lock“ ist **und** die Mittelmarke da ist. Beim Schalten wird die Mittelmarke **verbraucht**.
- **Warum nur einer im kritischen Abschnitt?** Es gibt nur **eine** Mittelmarke. Hat lock1 sie genommen, fehlt `lock2` eine Eingangsmarke, `lock2` ist **nicht aktiviert**, Prozess 2 muss warten. Erst `unlock1` legt die Marke zurück, danach kann `lock2` schalten. Die Summe aus „Mittelmarke“ + „Prozesse im kritischen Abschnitt“ ist immer genau 1 (Invariante).
- Wollen beide gleichzeitig, ist **nicht festgelegt**, welche Transition schaltet (Nichtdeterminismus = der Scheduler).
- Läuft das Ganze in einer Schleife, geht die Marke in jedem Prozess im Kreis zurück nach „vor lock“. Das Netz ist **lebendig**, keine Verklemmung.
- Umsetzung in Code: Semaphor mit 1 (bzw. Mutex), P = lock, V = unlock.

### Weitere Netze aus der Vorlesung
- **Leser/Schreiber**: gemeinsame Stelle mit **N Marken** (N = max. Leserzahl). Ein **Leser** zieht **1** Marke ab und legt sie beim Austritt zurück; ein **Schreiber** braucht **alle N** (Kantengewicht N) → solange auch nur ein Leser liest, kann kein Schreiber schalten; schreibt einer, bleibt keine Marke für Leser. Leser werden bevorzugt (Schreiber kann verhungern).
- **Erzeuger/Verbraucher** (3 Prozesse: einlesen → verbuchen → drucken): zwischen benachbarten Prozessen je eine **Pufferstelle**, anfangs leer. „Ablegen“ legt eine Marke hinein, „Abnehmen“ braucht eine. **Begrenzter Puffer** = Kapazität an der Pufferstelle (z. B. 4).
- **Philosophen**: Stellen „Stäbchen i liegt auf dem Tisch“; Transition „beide Stäbchen nehmen“ hat **beide** Stäbchen-Stellen als Eingang und schaltet **atomar** → kein Deadlock (die Bedingung „ich habe schon eins und warte aufs zweite“ entfällt). Das modelliert das **Wunschverhalten**; mit Semaphoren lässt sich „zwei auf einmal nehmen“ nicht direkt umsetzen (dafür die 4-Stühle-Lösung).
- **Grenzen**: Netze werden bei realen Systemen groß und unübersichtlich, keine Zeitaussagen in der Grundform.
- Exkurs **Pfadausdrücke** (textuell): `;` = Sequenz (`erzeuge; verbrauche`), `n:` = höchstens n nebenläufig (`5:(erzeuge; verbrauche)` = 5 Pufferplätze), `+` = entweder/oder. Leser/Schreiber: beliebig viele Leser alternativ zu einem Schreiber.

### Prüferfrage
**„Was passiert, wenn die mittlere Stelle zwei Marken hätte?“**
> Dann könnten beide lock-Transitionen schalten und beide Prozesse wären gleichzeitig im kritischen Abschnitt. Der gegenseitige Ausschluss wäre weg. Mit zwei Marken beschreibt das Netz beschränkte Nebenläufigkeit (höchstens zwei gleichzeitig), das entspräche einem Semaphor mit 2. Mit **null** Marken könnte nie jemand eintreten, das Netz wäre sofort tot.

---

## 20. Nachrichtenaustausch und CSP (Stapel 21)

### Grundidee (21.1)
Alle bisherigen Verfahren setzen **gemeinsame Variablen**, also einen gemeinsamen Adressraum, voraus. Unix-Prozesse haben aber getrennte Adressräume (außer bei Shared Memory), und in verteilten Systemen gibt es gar keinen gemeinsamen Speicher. Deshalb abstrahiert man auf einen **Kommunikationskanal**: `send(ziel, nachricht)` und `receive(quelle, puffer)`.
- In jedem Nachrichtenaustausch steckt eine **implizite einseitige Synchronisation**: Empfangen geht erst nach dem Senden. Es ist also ein implizites **Erzeuger/Verbraucher-Problem**.
- Der Kanal ist eine gemeinsame Ressource und muss intern geschützt sein (ein impliziter kritischer Abschnitt). Lokal kann er ein gemeinsamer Puffer sein, geschützt mit Lock, Semaphor oder Monitor. Über das Netz braucht man Verbindungsaufbau und Formatabsprachen.

**Synchron vs. asynchron:**

| | synchron | asynchron |
|---|---|---|
| send | **blockierend** | **nicht blockierend** (nur bei vollem Puffer) |
| receive | blockierend | meist blockierend |
| Prinzip | **Rendezvous**: beide warten aufeinander, dann Übertragung | Sender legt in einen **Puffer**, Empfänger holt später ab |
| Kopplung | **eng**: Der Sender muss wissen, wann der Empfänger bereit ist | **lose** |
| Einsatz | nur, wenn beide gleichzeitig aktiv sein können (**Mehrprozessor**), nicht rein im Netz | auch auf **Einprozessor** und im Netz |
| Gefahr | **Verklemmungen**, weil beide warten | Pufferüberlauf |

Alternativ kann eine Operation bei leerem oder vollem Puffer mit einer Fehlermeldung zurückkehren statt zu blockieren. Das ist nur eine Implementierungsfrage.

**Gegenseitige Simulation:**
- **Synchron mit asynchronen Mitteln:** Senden, dann auf eine **Bestätigungsnachricht** warten. Die Bestätigung kann schon die Antwort enthalten. *Alles „Synchrone“ in Rechnernetzen ist in Wahrheit so simuliert.*
- **Asynchron mit synchronen Mitteln:** über einen **Pufferprozess** als Dritten, mit zwei Rendezvous (Sender–Puffer, Puffer–Empfänger).
- **Mit Semaphoren** (send und receive selbst unteilbar angenommen):
  - asynchron: ein Semaphor mit Initialwert 0. Der Sender macht nach `send` ein **V**, der Empfänger vor `receive` ein **P**, genau wie bei Erzeuger/Verbraucher.
  - synchron: **zwei** Semaphore mit Initialwert 0. Zusätzlich macht der Sender danach `P(S2)` und der Empfänger nach dem Empfang `V(S2)`, also eine simulierte Bestätigung.

*Übungsaufgabe:* Ist das Umsteigen zwischen Straßenbahnen synchron oder asynchron? Synchron, wenn die Bahnen aufeinander warten (Rendezvous). Asynchron, wenn man an der Haltestelle wartet; die Haltestelle ist dann der Puffer.

**Begriffe:**
- **Unicast** (1:1), **Multicast** (1:k), **Broadcast** (1:alle). Außerdem gibt es n:1 und n:m.
- **Benennung:**
  - **Prozessbezeichner**: Quelle und Ziel sind Prozesse.
  - **Kanalbezeichner**: Die Partner bleiben anonym und hängen sich an benannte Kanäle.
  - **Ports**: Kommunikationsendpunkte, dynamischer, meist ein Sender und ein Empfänger pro Kanal.
- **Wo liegt der Puffer?**
  - **im Kanal**, z. B. die **Unix-Pipe** im Kern
  - **beim Empfänger** als **Mailbox** (typisch)
  - **beim Sender** als „Ausgangskorb“, aus dem sich die Empfänger bedienen

### CSP: Communicating Sequential Processes (Hoare 1978) (21.2)
CSP ist eine Notation mit **echt synchronem Nachrichtenaustausch** als Sprachkonstrukt. Nachfolger sind **Occam** und, mit asynchronem Austausch, **Erlang**.
- **Ausgabeanweisung** `B ! x`: Sende x an Prozess B. **Eingabeanweisung** `A ? y`: Empfange von A nach y. Benannt werden **Prozesse**, nicht Kanäle.
  - Beispiel: A macht `x:=1; B!x; B?x`, B macht `A?y; A!(5*y)`. Das sind **zwei unabhängige Rendezvous**, nicht Nachricht und Bestätigung.
- Nachrichten können **strukturiert** sein. Eine **komponentenlose** Nachricht wie `B!signal()` / `A?signal()` ist ein reines Ereignis, also einseitige Synchronisation wie eine Ereignisvariable. Wegen des Rendezvous kann sie **nicht verpuffen**.
- **Alternativanweisung / Guarded Commands** (Dijkstra 1975): `[ B1 → S1 ▯ B2 → S2 ▯ B3 → S3 ]`.
  - Ein Guard kann eine Bedingung und/oder eine Eingabe sein, z. B. `P1?v1 → S1 ▯ P2?v2 → S2`. So lässt sich **auf mehrere mögliche Sender gleichzeitig warten** (n:1).
  - Treffen mehrere Guards zu, ist die Auswahl **nichtdeterministisch**. Das Ergebnis kann trotzdem deterministisch sein, z. B. beim Maximum mit `a≥b → m:=a ▯ b≥a → m:=b`.
  - Indizierte Kurzform `(i:1..n) G_i → S_i`. **Schleife** `*[ … ]`: Sie wiederholt sich, solange ein Guard noch erfüllbar ist. `*[P1?x → P2!x]` leitet weiter, bis P1 terminiert.
- **Nebenläufige Prozesse:** `[ P1 :: … || P2 :: … ]`, mit Indizes `phil(i:0..4) :: …`. Ein Prozess **terminiert**, wenn er fertig ist oder ein Kommunikationspartner schon beendet ist.

**Philosophen in CSP:** Statt Semaphoren gibt es **Synchronisationsprozesse**: **5 Stäbchenprozesse** und einen **Tischprozess**.
- Philosoph: `*[ denken; tisch!setzen(); stab[i]!auf(); stab[(i+1)%5]!auf(); essen; stab[i]!ab(); stab[(i+1)%5]!ab(); tisch!aufstehen() ]`.
- Stäbchen i: `*[ phil(i)?auf() → phil(i)?ab() ▯ phil(i-1)?auf() → phil(i-1)?ab() ]`. Wollen beide, wird nichtdeterministisch gewählt, aber **nie beide** bedient.
- Tisch: `gaeste:=0; *[ (i) gaeste<4; phil(i)?setzen() → gaeste++ ▯ (i) phil(i)?aufstehen() → gaeste-- ]`. Beim fünften wartet der Philosoph im Rendezvous. Höchstens 4 sitzen, also **kein Deadlock**.

### Sieb des Eratosthenes in CSP (21.3)
- **Sequenziell in C++:**
  1. Bool-Array `sieb[MAX]` initialisieren mit `i & 1` (gerade ergibt false, ungerade true), dazu `sieb[2] = true`.
  2. Für ungerade p bis √MAX: Ist `sieb[p]`, dann ab **p²** die ungeraden Vielfachen streichen, weil kleinere Vielfache schon gestrichen sind.
  3. Ausgeben.
- **Nebenläufig:** **eine Siebkette**, ein Prozess pro Primzahl.
  - Sieb0 schickt 2 an den Drucker und dann alle ungeraden Zahlen an Sieb1.
  - Jedes Sieb nimmt die **erste empfangene Zahl als seine Primzahl p** (an den Drucker) und setzt die Referenz mp = p².
  - Dann gilt für jede folgende Zahl m: Ist m > mp, wird mp auf das nächste ungerade Vielfache gesetzt. Ist **m == mp**, wird m **ausgesiebt**. Ist **m < mp**, geht m ans nächste Sieb.
  - Was hinten ankommt, ist prim, und der Drucker gibt es aufsteigend aus.
- **Kritik:** Die Rechenschritte sind trivial, fast die ganze Zeit geht in **Rendezvous**. Sinnvoll ist das nur auf einem Mehrprozessor, besser mit asynchronem Austausch und Puffern, und lohnend erst, wenn **viel gerechnet und wenig kommuniziert** wird.
- **Erlang** (z. B. WhatsApp): Senden wie in CSP, aber **asynchron**. `receive` mit **Message Patterns** als Alternativen (Absender, Inhaltsbedingungen) **und einem Timeout-Zweig**. Das Unix-Gegenstück ist `select` (Stapel 22).

### Prüferfragen
- **„Was ist der Unterschied zwischen synchroner und asynchroner Kommunikation?“** Synchron: Sender und Empfänger blockieren bis zum gemeinsamen Rendezvous, also enge Kopplung, nur bei echter Gleichzeitigkeit, deadlockgefährdet. Asynchron: Der Sender legt in einen Puffer und läuft weiter, also lose Kopplung, funktioniert auch im Netz. Beide lassen sich gegenseitig simulieren.
- **„Wie verhindert die CSP-Lösung den Deadlock der Philosophen?“** Der Tischprozess lässt per Guard `gaeste<4` höchstens vier gleichzeitig sitzen. Der Zyklus ist damit unmöglich.

---

## 21. STM und Interprozesskommunikation in Unix: Lock-Files, Pipes, FIFOs, Sockets, select (Stapel 22)

### Exkurs: Software Transactional Memory (22.1)
**Probleme mit Locks und Semaphoren:**
1. Man muss die kritischen Abschnitte **erkennen**. Das ist unvermeidbar.
2. Man muss lock/unlock bzw. P/V **richtig platzieren**. Abstraktere Konzepte entschärfen das: Monitore, Petrinetze zur Analyse, Nachrichtenaustausch.
3. Trotzdem drohen **Deadlocks** durch ungleiche Schachtelung.

**Idee von STM:** die **erste Deadlock-Bedingung (Exklusivität) aufheben**. Kritische Abschnitte dürfen zunächst **nebenläufig** laufen, in der Annahme, dass das selten kollidiert (*optimistisch*). Wird nachträglich ein **Konflikt erkannt**, wird die Transaktion **zurückgerollt** und **wiederholt**. Das ist das **Transaktionskonzept** aus Datenbanken: entweder ganz oder gar nicht.

**Bausteine:**
- **Maschineninstruktionen**, die nebenläufige Schreibzugriffe erkennen, ähnlich wie **Load-Linked/Store-Conditional** beim Locking. Dort schlägt `store_conditional` fehl, wenn seit `load_linked` jemand anderes zugegriffen hat.
- ein **Log der Änderungen**, um zurückrollen zu können. **E/A** (z. B. der Drucker) ist meist **nicht rückgängig zu machen**.
- **Syntax:** `atomic { … }`, ähnlich wie `synchronized`. Einseitige Synchronisation ist auch möglich: Ist eine Bedingung nicht erfüllt, wird abgebrochen und neu aufgesetzt.

**Vorteile:** Man markiert nur noch die atomic-Blöcke, und **Schachtelung ist ohne Deadlock-Gefahr möglich**. Es bleibt allerdings das „After you, after you“-Problem (*Livelock*).

**Nachteile:** Man braucht Sprach- bzw. Compilerunterstützung, passende Hardware und ein Log. Die Umsetzung ist aufwendig, und STM ist nur sinnvoll bei **wenig Konkurrenz** und wo Zurückrollen möglich ist. Es ist ein **Minderheitenprogramm**, weil man auf Mehrprozessoren ohnehin oft per Nachrichten kommuniziert.

### Nebenläufigkeitsunterstützung in Unix (22.2)
Synchronisationsmittel gibt es in **Sprachen** (CSP: Nachrichten, Java: Locks und Monitore), in **Bibliotheken** (Pthreads: Locks, Bedingungsvariablen, Semaphore) und im **Betriebssystem**.

Im **Unix-Kern** selbst: Nicht-Preemption (Einprozessor), Interrupt-Ausschluss und Spinlocks (Mehrprozessor). Damit sind konkurrierende Kernzugriffe abgedeckt.

**Für Prozesse, die kommunizieren wollen:**
1. **Gemeinsamer Adressraum (Shared Memory):** Das klassische Unix bot keine Hilfsmittel. **System V** brachte **Semaphore**, dazu kommt Pthreads.
2. **Gemeinsame Dateien:** **Lock-Files**. Bevor man auf die Datei zugreift, legt man eine Hilfsdatei an. Das Anlegen ist **unteilbar** und klappt nur, wenn sie noch nicht existiert. Danach wird sie gelöscht.
   - Alle Beteiligten müssen sich auf den **Namen einigen**.
   - **Problem:** Nach einem **Absturz** bleibt das Lock-File liegen, und die Datei scheint für immer gesperrt.
   - **BSD: `flock`** sperrt bzw. entsperrt explizit (blockierend oder mit Fehlermeldung). Es ist nur **advisory**: `read`/`write` bleiben unberührt, wer nicht sperrt, kommt trotzdem dran.
   - **System V: `lockf`** kann zusätzlich **Teile einer Datei** sperren (sofern sich die Länge nicht ändert) und kann **erzwungenes (mandatory) Locking** bei `read`/`write`.
3. **Nachrichtenkanäle**, *immer asynchron*: Signale (Sonderfall), Pipes, FIFOs und Sockets. Die Synchronisation steckt implizit in der Implementierung der Kanäle. Das ist **die Hauptunterstützung von Unix**.

**Pipes:**
- Ein **sequenzieller Bytestrom**, **unidirektional**. Der Puffer liegt **im Kern**, der Zugriff läuft über `write` (senden) und `read` (empfangen). Für zwei Richtungen braucht man zwei unabhängige, nicht synchronisierte Pipes.
- **Nur zwischen verwandten Prozessen.** Ablauf am Beispiel `date | lpr`:
  1. Die Shell ruft `pipe(fd)` auf und bekommt **fd[0] zum Lesen** und **fd[1] zum Schreiben**.
  2. Danach zweimal `fork`. Die Kinder **erben** die Deskriptoren.
  3. Das date-Kind schließt fd[0], das lpr-Kind schließt fd[1].
  4. Umlenkung: date leitet fd[1] auf stdout um, lpr leitet fd[0] auf stdin um, z. B. mit `close` und `dup`.
  5. Dann `exec`. Die Programme wissen **nichts** von der Pipe.
- **Named Pipes (FIFOs):** wie Pipes, aber mit einem **Pfadnamen im Dateisystem** als Kanalbezeichner (Dateityp FIFO, angelegt mit `mkfifo(pfad)`). Damit sind sie **nicht mehr auf Verwandtschaft angewiesen**, man muss nur den Namen kennen.

### Sockets (22.3)
Pipes und FIFOs sind unidirektional, transportieren nur Byteströme und funktionieren nur lokal. **Sockets** können **bidirektional** (mit synchronisierten Richtungen), auch in anderen Kommunikationsformen und **über Systemgrenzen** hinweg kommunizieren.

| | **Stream Socket** | **Datagram Socket** |
|---|---|---|
| Form | bidirektionale Pipe, **Bytestrom**, sequenziell | **Pakete** mit Anfang und Ende, beliebige Reihenfolge |
| Zuverlässigkeit | **zuverlässig** (vollständig, korrekt) | **unzuverlässig** (Verlust, Duplikat, Beschädigung möglich) |
| Verbindung | **verbindungsorientiert** (erst aufbauen) | **verbindungslos** |
| Analogie | **Telefonat** | **Briefpost** |
| Protokoll | **TCP** | **UDP** |

- Ein Socket ist ein **Kommunikationsendpunkt**. Benannt werden die Endpunkte, nicht der Kanal.
- **Adressfamilien:**
  - **AF_UNIX:** ein Dateiname, nur lokal, z. B. `/dev/printer`.
  - **AF_INET:** **IP-Adresse und Portnummer**, auch systemübergreifend.
    - **IPv4** hat **32 Bit**, geschrieben als vier Dezimalzahlen mit Punkten, unterteilt in Netz- und Hostteil. Weil die Adressen knapp sind, gibt es **IPv6** mit **128 Bit**.
    - Der **Port** hat **16 Bit** und benennt den Endpunkt bzw. Dienst. Bekannte Ports: **80/443** für Web (unverschlüsselt/verschlüsselt), **25** für Mail (SMTP), **22** für SSH.
- *Übungsaufgabe:* Wie unterscheidet sich die Adressierung bei Stream und Datagram? Bei Stream adressiert man **einmal beim Verbindungsaufbau** (wie Wählen beim Telefonat). Bei Datagram muss **jedes Paket die Zieladresse tragen** (wie jeder Brief).
- **Im Kern:** Der Socket-Deskriptor zeigt wie bei Dateien auf die **Deskriptortabelle**, dann auf die **File-Tabelle**, aber von dort direkt auf die **Socket-Datenstruktur** (ohne Inode). Jeder Partner hat seinen eigenen Socket mit **Empfangswarteschlange**.
  - **Lokal** gibt `write` die Daten über das **Loopback-Interface** direkt in die Empfangswarteschlange des anderen Sockets. `read` holt sie dort ab.
  - **Entfernt** wird der Auftrag an den **Netzwerkcontroller** (Ethernet, WLAN) gegeben. Der Controller des Zielrechners trägt die Nachricht in den Ziel-Socket ein.

**Systemaufrufe (Stream) mit der Telefon-Analogie:**

| Server B (passiv) | Client A (aktiv) | Analogie |
|---|---|---|
| `s = socket(AF_INET, SOCK_STREAM, 0)` | `s = socket(…)` | Telefon kaufen |
| `bind(s, adresse)`: IP + Port zuordnen | – | Vertrag, Telefonnummer |
| `listen(s, n)`: n Verbindungswünsche puffern | – | Callcenter-Warteschleife |
| `ns = accept(s, &absender)`: blockiert | `connect(s, adresse, len)`: blockiert bis Antwort | Telefon einstöpseln / anrufen |
| accept liefert einen **neuen Socket `ns`** für diese Verbindung; `s` bleibt für neue Anfragen offen | – | Weitergabe an einen Sachbearbeiter |
| `read(ns,…)` / `write(ns,…)` | `write(s,…)` / `read(s,…)` | reden |
| `close(ns)` nach Verbindungsabbau | `close(s)` (auch automatisch am Programmende) | auflegen |

- `connect` **fühlt sich synchron an**, besteht aber aus **zwei asynchronen Nachrichten** (Aufbau und Antwort).
- Die Schnittstelle ist **kompatibel** zu Dateien, Geräten und Pipes (`read`/`write`/`close` auf Deskriptoren). Dem Programm ist es egal, wohin es schreibt.

### select (22.4)
**Problem:** Ein Prozess bedient **mehrere Kanäle**, z. B. Tastatur, einen lokalen und einen entfernten Socket.
- **Reihum `read`** blockiert beim ersten Kanal. Eine nicht blockierende Variante ergibt **Busy Polling** und verschwendet CPU-Zeit.
- **Lösung 1:** ein **Thread pro Deskriptor**, der dann ruhig im `read` blockieren darf.
- **Lösung 2:** ein **Sammelwartepunkt** wie die Guarded Commands in CSP oder `receive` mit Timeout in Erlang. In Unix heißt das **`select`**.

**`select(maxfd, &readset, &writeset, &exceptset, timeout)`:**
- Drei **Bitmasken** über die Deskriptoren 0 bis maxfd−1. Ein gesetztes Bit heißt „dieser Deskriptor interessiert mich“ zum Lesen, Schreiben bzw. für Ausnahmen. Beispiel: Lesen auf 0 (stdin), 4 und 5 (Sockets).
- Ist schon etwas da, kehrt `select` sofort zurück. Sonst **schläft** der Prozess, bis ein Ereignis eintritt oder der **Timeout** abläuft.
- **Rückgabe:** die Anzahl der Ereignisse und **überschriebene Bitmasken**. Gesetzt bleibt nur, wo wirklich etwas passiert ist, z. B. stdin und 5, aber nicht 4.

**Implementierung: der Korridor-Algorithmus**
- Bild: Ein **Bote** läuft durch einen Korridor mit sechs Büros (den Deskriptoren) und schaut, ob Aufträge da sind. Sind keine da, will er sich im Warteraum **schlafen legen**, und ein **Wecker** (den die Sachbearbeiter auslösen, also `wakeup`) soll ihn wecken.
- **Problem: Lost Wakeup.** Der Wecker klingelt, während der Bote zwischen Korridorende und Warteraum unterwegs ist.
- **Lösung:** eine zusätzliche **Lampe** am Korridorende, die die Sachbearbeiter einschalten. Der Bote prüft in der Tür **unteilbar** noch einmal die Lampe. Brennt sie, macht er eine weitere Runde. Brennt sie nicht, legt er sich hin, und ab dann hört er den Wecker.

### Prüferfragen
- **„Welche IPC-Mechanismen bietet Unix?“**
  - Signale (Ausnahmen)
  - Pipes (unidirektional, nur verwandte Prozesse, Puffer im Kern)
  - FIFOs (wie Pipes, aber über einen Dateinamen, also auch für Fremde)
  - Sockets (bidirektional, Stream/TCP oder Datagram/UDP, lokal oder übers Netz)
  - Shared Memory mit Semaphoren
  - Dateien mit Locks (`flock`/`lockf`)
- **„Wie richtet die Shell `date | lpr` ein?“** Erst `pipe`, dann zweimal `fork`. Jedes Kind schließt das ungenutzte Ende und lenkt sein Ende auf stdout bzw. stdin um, dann `exec`.
- **„Erkläre den Ablauf einer TCP-Socket-Verbindung.“** Server: socket, bind, listen, accept (neuer Socket pro Verbindung). Client: socket, connect. Danach read/write, am Ende close.
- **„Wozu dient select?“** Es wartet auf mehrere Deskriptoren gleichzeitig, ohne Busy Waiting und ohne einen Thread pro Kanal.

---

## 22. Rechnernetze: Probleme, Topologien, Protokollschichten, IP, TCP, DNS, Web (Stapel 23, 24)

### Kommunikationsprobleme (23.1)
Systemübergreifende Kommunikation ist **immer asynchron**. Ein echtes Rendezvous ist unmöglich, weil Senden immer vor dem Empfangen passiert und der Sender nicht weiß, was aus der Nachricht wurde. Eine Bestätigung hilft, aber dann weiß der Empfänger nicht, ob *seine* Bestätigung ankam. Folgende Probleme muss man lösen:
1. **Signalisierung / Kodierung:**
   - Medien: Kupfer (Spannung), Glasfaser (Licht), Funk (elektromagnetische Wellen).
   - Kodierung: z. B. High = 1 / Low = 0, oder die Flanke Low→High = 1 und High→Low = 0.
   - Man braucht einen **Bittakt**, damit der Empfänger jedes Bit genau einmal abgreift.
2. **Übertragungsfehler (Bitkipper):** Erkennen durch **Redundanz** (Prüfsumme), dann ablehnen oder wiederholen.
3. **Überlast des Empfängers:** **Flusskontrolle**, z. B. „Stop“ und „Weiter“.
4. **Adressierung** des Zielsystems (und später des Prozesses darin) und **Wegewahl (Routing)**.

**Topologien:**

| Topologie | Eigenschaften |
|---|---|
| **Vollvermascht** | direkte Leitung je Paar, eigentlich keine Adresse nötig, aber viel zu viele Leitungen |
| **Stern** | Zentrale leitet weiter, wenige Leitungen, **Zentrale ist ein Flaschenhals bzw. Single Point of Failure**, genau ein Weg |
| **Baum** | Verallgemeinerung des Sterns, genau ein Weg, ein Ausfall **zerlegt** das Netz |
| **Ring** | jeder ist Zwischenknoten, **Broadcast einfach**, der Sender bekommt seine Nachricht zurück (Kontrolle), **sehr störanfällig** (darum Zusatzleitungen) |
| **Bus** | gemeinsames Medium, Broadcast einfach, weniger störanfällig als der Ring |
| **Funkzelle** | broadcastfähig, nicht alle erreichen sich, oft als **virtueller Stern** mit Basisstation bzw. Access Point betrieben |
| **Satellit** | Bodenstation sendet hoch, der Satellit spiegelt es im **Footprint** auf einem anderen Frequenzband zurück |
| **Gerichteter azyklischer Graph** | IoT/Sensornetze, alles fließt zum Wurzelknoten |
| **Allgemeines Netz** | mehrere Wege mit verschiedener Güte (Verzögerung, Kosten), braucht **Routing**, Alternativwege bei Ausfall |

**Verbindungsorientiert vs. verbindungslos:**
- **Verbindungsorientiert** (wie ein Telefonat): Verbindungsaufbau, Weg durchschalten, Bit- oder Nachrichtenströme, Abbau.
- **Verbindungslos** (wie die Paketpost): jede Nachricht einzeln mit **Zieladresse**, eventuell auf verschiedenen Wegen und **nicht reihenfolgetreu**.

**Heterogene Netzkopplung:**
- **Router** verbinden unterschiedliche Netze, z. B. LAN mit 48-Bit-MAC-Adressen, verbindungslos, mit 100 Mbit/s oder 1 Gbit/s, und ein WAN mit Telefonnummern, verbindungsorientiert.
- Router gleichen die Unterschiede aus: Verbindungsauf- und -abbau, Zwischenpuffern bei unterschiedlicher Rate, notfalls Pakete **verwerfen**.
- Kernproblem ist die **Adressierung über Netzgrenzen**. Die Lösung sind **IP-Adressen** aus Netzteil und Hostteil.
- Weil IPv4-Adressen knapp sind, gibt es **NAT** (Network Address Translator). Er verdeckt ein Netz hinter **einer globalen Adresse**, dahinter liegen **private Adressen**, die mehrfach verwendet werden.

### Anwendungen und Protokollhierarchien (23.2)
**Informationsrepräsentation:** Beide Seiten müssen sich einig sein.
- **Bit-Order:** In der Praxis ist es fast immer LSB-first, das Problem gilt als gelöst.
- **Byte-Order:** Big- vs. Little-Endian. Wird ein 32-Bit-Wort ohne Absprache übertragen, sortiert der Empfänger die Bytes falsch ein.
- Außerdem: Zeichensätze, Integerlängen, Gleitkommaformate.

**Client-Server-Modell:** Der Client schickt einen Auftrag, der Server wartet auf Aufträge, führt sie aus und antwortet. Das sind **zwei asynchrone Nachrichten**, die sich **wie synchrone Kommunikation anfühlen**.

**RPC (Remote Procedure Call):**
- Das Ganze fühlt sich an wie ein lokaler Prozeduraufruf. Der Client ruft einen **Client-Stub** auf, der den Auftrag in eine Nachricht verpackt (*Marshalling*). Der **Server-Stub** packt aus und ruft die Prozedur lokal auf. Die Antwort läuft umgekehrt zurück.
- Es gibt synchrone und asynchrone RPCs. Die Kommunikation darunter ist immer asynchron.
- **Inhalt der Anfrage:** Programm (und Version), Prozedur, Parameter, Authentisierung, **Aufrufnummer** (um Antworten zuzuordnen). **Inhalt der Antwort:** Rückgabewert oder Fehler, Aufrufnummer.

**Beispiele für Client-Server-Anwendungen:**
- **NFS:** RPC-basiert, Server ist `nfsd` auf **Port 2049**. Ein Teilbaum des Servers (z. B. `/export/…`) wird per mount in den Baum des Clients eingeblendet. Greift man auf eine Datei darin zu, schickt der Kern einen RPC statt die Platte anzusprechen.
- **SSH:** `ssh B` geht über den lokalen ssh-Client an den `sshd` auf B (**Port 22**). Nach der Authentisierung startet sshd eine **Shell** an einem **Pseudo-TTY** (virtuelles Terminal). Die Shell merkt nicht, dass es ein Fernzugriff ist. Alle Ein- und Ausgaben laufen über die Socket-Verbindung.

**Protokolle:**
- Protokolle sind standardisierte Absprachen über Ablauf und Nachrichtenformate: Repräsentation, Fehlersicherung, Flusskontrolle, Adressierung, Netzkopplung.
- Das ist zu viel für eines, deshalb gibt es eine **Hierarchie**.
- **OSI-Modell (ISO) mit 7 Schichten:**

| Nr. | Schicht | Aufgabe |
|---|---|---|
| 1 | **Bitübertragung** (Physical) | Bitströme, Takt |
| 2 | **Sicherung** (Data Link) | Rahmen bilden, Fehlererkennung (eventuell -behebung), Flusskontrolle, **MAC** (wer darf wann senden) |
| 3 | **Vermittlung** (Network) | Endsystem über mehrere Knoten und Netze erreichen |
| 4 | **Transport** | ergänzt, was die Anwendung braucht und das Netz nicht liefert |
| 5 | Kommunikationssteuerung (Session) | hat sich nicht durchgesetzt |
| 6 | Darstellung (Presentation) | Repräsentation, heute meist in der Anwendung |
| 7 | **Anwendung** | Web, E-Mail, Conferencing |

- **Internet-Modell** (vereinfacht, die Netzkopplung steht im Mittelpunkt):
  - unten die Subnetze (Ethernet, WLAN …)
  - darüber **IP**
  - darüber Transport mit **TCP/UDP**
  - darüber die Anwendung (Session und Presentation sind entfallen bzw. in die Anwendung gewandert)

### Beispielszenario: HTTP-PUT vom Browser zum Webserver (24.1)
- **IP ist die Taille der „Eieruhr“:** Darunter liegen viele Netztechnologien, darüber viele Anwendungen. IP abstrahiert von den Netzen (netzübergreifende Adressierung, Paketströme). Dazu kommt „Klebstoff“ darunter (Anpassung an das Subnetz) und darüber (Transportschicht).
- **Protokollstapel im Szenario:**
  - **HTTP** (Anwendung), **DNS** (Name → IP-Adresse)
  - **TCP** (Transport), **IP**
  - **ARP/ND** (IP- → MAC-Adresse, nicht weiter behandelt)
  - **Ethernet**
- Die **Router** packen bis zur IP-Ebene aus, analysieren und verpacken für das nächste Netz neu. **TCP ist Ende-zu-Ende**: Router schauen nicht hinein.
- **Verkapselung wie ineinandergesteckte Briefumschläge:**
  - Innen das HTML-Dokument `bla.html`, dann HTTP-Header, TCP-Header, IP-Header, außen Ethernet-Header und **Ethernet-Trailer**.
  - Beim Empfänger nimmt jede Schicht ihren Umschlag ab, wertet die Steuerinformationen aus und gibt den Inhalt nach oben.
- **Ethernet (Schichten 1 und 2, MAC):**
  - früher ein Bus, heute ein Stern oder Baum, verbindungslos
  - Rahmenaufbau: **Präambel** (zur Taktsynchronisation), Start-Delimiter, **48-Bit-Ziel- und Quelladresse**, **16-Bit-Typfeld** (was oben drin steckt), **bis 1500 Byte Daten**, **32-Bit-CRC**, End-Delimiter
  - Adressen: Das erste Bit unterscheidet Einzel- und Gruppenadresse, alles Einsen ist **Broadcast**
  - Bei falscher CRC wird **verworfen**, es gibt **keine Fehlerbehebung**

### IP (24.2)
- **Verbindungslos, Best Effort:**
  - Ein Datagramm geht in ein Paket.
  - **Keine Garantien** für Verzögerung, Durchsatz, Zuverlässigkeit oder Reihenfolge: Verfälschung, Verlust und Duplikate sind möglich.
  - Der eigentliche Dienst ist die **netzübergreifende Adressierung**.
- **IPv4-Header:** meist **20 Byte** (mehr mit Optionen), dazu **32-Bit-Quell- und -Zieladresse**, also knapp 4 Milliarden Adressen, durch Verschnitt weniger nutzbar.
- **Netzteil + Hostteil:** Router müssen nur das Zielnetz kennen, nicht jeden Host. Sonst bräuchte die Routingtabelle einen Eintrag pro Host.
- Genau genommen benennt eine IP-Adresse ein **Netz-Interface**. Ein Host an zwei Netzen hat zwei Adressen, wie ein Eckhaus mit zwei Eingängen.
- Die **Grenze ist variabel**: Ein großes Netz hat einen kurzen Präfix und viele Hosts. Früher gab es starre **Klassen A/B/C**, heute ist es flexibel.
- **Sonderadressen:** Hostteil nur Nullen ist die **Netzadresse**, nur Einsen ist der **Broadcast** im Netz.
- **Schreibweise:** Dotted Decimal, z. B. **134.102.218.42** (Uni Bremen). 134.102 ist das Klasse-B-Netz, das dritte Byte das Subnetz auf dem Campus, das vierte der Host.
- **Präfixnotation** `a.b.c.d/12`: die ersten 12 Bit sind das Netz.
- **Private Adressen hinter NAT:** Hier weicht man von der Idee „jeder Host global eindeutig“ ab.
- **Liegt der Empfänger in einem fremden Netz**, schickt man das Paket über das Subnetz-Protokoll an den **Router** im eigenen Netz.
- **Routingtabelle:** Präfix → Ausgangsport, gepflegt per Routing-Protokoll. Es gewinnt der **längste passende Präfix (longest prefix match)**, sonst gilt **default**.
- **TTL (Time to Live):** maximale Anzahl Netze bzw. Hops, danach wird verworfen. Das verhindert endloses Kreisen bei Routingfehlern.
- **IPv6** (Mitte der 90er), lange Übergangsphase:
  - Der Header hat 10 × 32-Bit-Wörter, im Wesentlichen die **128-Bit-Adressen** und das **Hop Limit** (entspricht der TTL).
  - Optionen liegen in **Extension Headers**, die verkettet werden („als Nächstes kommt der Fragment-Header, dann TCP“). Nicht gebrauchte entfallen.
  - **Schreibweise:** 8 Gruppen à 4 Hexziffern mit `:`. Führende Nullen dürfen weg, `::` kürzt Nullfolgen ab. **Loopback** ist `::1`.
  - **Global Unicast** (Präfix 001):
    - Netzteil hierarchisch: Top-Level-ISP (regional), ISP, Kunde (zusammen ca. 48 Bit), plus 16 Bit Subnetz des Kunden, also **64 Bit Netzteil**.
    - Dazu **64 Bit Interface-ID**. Dort könnte die MAC-Adresse stehen, das wird aber wegen **Privacy** (Nutzerprofile) meist nicht gemacht.
    - Beispiel Uni Bremen: `2001:638:708:30da::…` steht für TLA 2001, DFN 0638, Uni Bremen 0708, Fachbereich 3, Netztyp 0, Subnetz 218 = 0xDA.
  - **Link-Local Unicast:** nur im eigenen Subnetz gültig.
- *Übungsaufgabe:* Gegeben ist eine IP-Adresse mit Subnetzmaske. Gesucht sind Netzadresse und Hostteil binär. Im Paket steht immer die **volle 32-Bit-Adresse**, die Maske wird nicht übertragen.

### TCP und DNS (24.3)
**TCP:** ein Transportprotokoll über IP, **verbindungsorientiert** und **Ende-zu-Ende**, mit **16-Bit-Ports**, damit mehrere Ströme unterscheidbar sind. Es macht aus dem unzuverlässigen IP einen zuverlässigen Bytestrom:
- **Prüfsumme** zur Fehlererkennung
- **Wiederholung** verlorener oder kaputter Pakete
- **Flusskontrolle**, um den Empfänger zu schützen
- **Staukontrolle**, um die Router zu schützen
- **Reihenfolge wiederherstellen**

**Header** (meist 20 Byte):
- Quell- und Zielport
- **Sequenznummer** (für die Reihenfolge) und **Bestätigungsnummer** (Ack, die nächste erwartete Nummer)
- **Window** (wie viele Bytes der Empfänger noch aufnehmen kann)
- **Checksum**

**Ablauf:**
- Verbindungsaufbau mit Bestätigung und **zufälliger Start-Sequenznummer**.
- **Flusskontrolle:** Ist der Empfänger überlastet, schrumpft das Window um die noch nicht verarbeiteten Bytes.

**Staukontrolle (Congestion Control, Slow Start):**
1. Der Sender kennt die Netzkapazität nicht und beginnt mit **einem** Paket.
2. Pro Bestätigung darf er zwei schicken, die Rate wächst also **exponentiell**.
3. Bei **Paketverlust** (ein Router verwirft) wird **wiederholt und die Rate halbiert**, danach steigt sie **linear**.
4. Geht eine ganze Paketfolge verloren (dicker Stau), beginnt er **wieder mit Slow Start**.

**DNS (Domain Name System):** bildet **Namen auf IP-Adressen** ab.
- Es nutzt **UDP**. Clients heißen **Resolver**, Server **Nameserver**.
- Es ist eine **hierarchische, verteilte Datenbank**. Fragt man den falschen Server, gibt es **Chaining** (er leitet selbst weiter) oder **Referral** (er verweist auf den richtigen Server).
- Die **Top-Level-Domains** verwaltet die **ICANN**: Ländercodes mit zwei Buchstaben plus .com, .net usw. Darunter strukturiert die jeweilige Organisation selbst.
- **Nachrichtenformat:**
  - Steuerinfo: Anfrage oder Antwort, Erfolg oder Fehler
  - Fragen: Domainname und **Query Type**, die wichtigsten sind **A** (IPv4) und **AAAA** (IPv6)
  - Antworten wiederholen die Frage, dazu **TTL** (wie lange die Antwort im Cache gültig ist), Länge und Daten, zuständige Server und Zusatzinfo

### Web (24.4)
- **Vorgeschichte:** Vorher gab es FTP und PostScript-Dokumente (Forschungspapiere). Damit konnte man nichts bearbeiten und keine Verweise setzen. **Tim Berners-Lee** schlug 1989 am **CERN** drei Bausteine vor:
  1. **URL/URI** zur eindeutigen Identifikation
  2. **HTML** als Dokumentformat
  3. **HTTP** als einfaches Übertragungsprotokoll
- Es ist ein Client-Server-Modell (Browser und Webserver) und war **abwärtskompatibel** zu FTP und News.
- **URL** = Protokoll (http/https) + **DNS-Name** des Servers + **lokaler Bezeichner** (sieht aus wie ein Pfad, muss aber keiner sein). Optional kommen dazu:
  - `#anker` für eine Position im Dokument
  - `?parameter` für Programm- bzw. Prozeduraufrufe auf dem Server, z. B. eine Raumsuche im Grundriss oder eine Bibliotheksanfrage „Tanenbaum“
- **HTML:** eine Auszeichnungssprache, eine SGML-Dokumenttypdefinition (heute HTML5).
  - Start- und End-Tags `<…>` und `</…>`
  - `head`/`title`, `body`, `h1`, `p`, `img` (ausgelagert per URL), `ul`/`li`, Links
  - Es ergibt sich ein **logischer Baum**.
- **Ur-HTTP:**
  - Ablauf: DNS auflösen, TCP-Verbindung zu **Port 80** aufbauen, `GET /bla.html`, als Antwort kommt nur der Inhalt (auch Bilder wie GIF). Daneben gab es PUT und POST (Formulare).
  - **Probleme:**
    - nur **ein Webserver pro IP-Adresse**
    - nur **ein Objekt pro TCP-Verbindung** (keine Kapselung)
    - Bei einer Seite mit 3 Bildern braucht man **4 Verbindungen**, nacheinander und jeweils mit Slow Start. Mehrere parallele Verbindungen überlasten das Netz.
    - **keine Metainformationen** (Format, Kodierung)
- **Weiterentwicklung:**
  - Die Nachrichten sind ASCII-Zeilen. Kommandos: **GET, PUT, POST, DELETE**. Dazu Header-Zeilen mit Typ, Sprache usw., danach der Inhalt (bei GET in der Antwort, bei PUT in der Anfrage).
  - **Antwortcodes** mit drei Ziffern:
    - **1xx** in Arbeit
    - **2xx** OK
    - **3xx** sinnvoll, aber nicht beantwortet (z. B. Umleitung)
    - **4xx** Client-Fehler (z. B. **404 Not Found**)
    - **5xx** Server-Fehler
- **REST statt RPC:** Statt eines anwendungsspezifischen RPC (NFS: `write(filehandle, offset, data)`) würde man die Operation auf **HTTP-Methoden** abbilden: `PUT` auf die URL der Datei mit dem Offset als Parameter, die Daten als Inhalt.
- **HTTPS** = HTTP über **TLS** über TCP. TLS sorgt für **gegenseitige Authentisierung** (der Server immer, meist auch der Client) und **Verschlüsselung**, also Schutz vor Maskerade, Mitlesen und Verfälschen (siehe Sicherheit).

### Prüferfragen
- **„Was passiert, wenn du im Browser eine URL aufrufst?“**
  1. DNS (über UDP) löst den Namen in eine IP-Adresse auf.
  2. TCP-Verbindung zu Port 80/443, bei HTTPS zusätzlich ein TLS-Handshake.
  3. HTTP-GET.
  4. Die Nachricht wird verkapselt: HTTP in TCP in IP in Ethernet. Router leiten anhand der IP-Zieladresse weiter (longest prefix match) und verpacken je Netz neu.
  5. Der Server antwortet mit Statuscode und Inhalt.
- **„Was ist der Unterschied zwischen IP und TCP?“** IP ist verbindungslos und Best Effort, adressiert Hosts netzübergreifend und wird von jedem Router ausgewertet. TCP ist verbindungsorientiert, zuverlässig und Ende-zu-Ende, adressiert Anwendungen über Ports und bringt Fluss- und Staukontrolle sowie Reihenfolge mit.
- **„Was ist der Unterschied zwischen Flusskontrolle und Staukontrolle?“** Flusskontrolle schützt den **Empfänger** (Window). Staukontrolle schützt das **Netz bzw. die Router** (Slow Start, Halbieren bei Verlust).
- **„Warum teilt man IP-Adressen in Netz- und Hostteil?“** Damit Router nur Netze in ihren Tabellen führen müssen, nicht jeden einzelnen Host.

---

## 23. Sicherheit: Verschlüsselung, Signatur, sichere E-Mail (Stapel 25, kam in der Prüfung dran!)

### Schutzziele
**Geheimhaltung (Vertraulichkeit)**, **Integrität** (unverfälscht), **Authentizität** (vom richtigen Absender), (Verfügbarkeit). Angreifer können mitlesen, verändern, sich als jemand anders ausgeben (Maskerade), alte Nachrichten wieder einspielen (Replay).

### Symmetrische Verschlüsselung (Stapel 25.2, kurz)
- A und B haben **denselben geheimen Schlüssel**. Verfahren: DES (veraltet), **AES** (Ersetzungen + Umstellungen kombiniert). **Schnell**, auch für Datenströme geeignet.
- Problem: **Schlüsselverteilung**. Wie bekommen beide den Schlüssel, ohne dass ein Angreifer mitliest?
- **Diffie-Hellman**: beide vereinbaren über einen unsicheren Kanal einen gemeinsamen Schlüssel, ohne ihn je zu übertragen. Aber: **keine Authentisierung**, man weiß nicht, mit wem man den Schlüssel vereinbart hat (Man-in-the-Middle).

### Asymmetrische Verschlüsselung
- Jeder hat ein **Schlüsselpaar**: **öffentlicher Schlüssel** (darf jeder kennen) und **geheimer/privater Schlüssel** (nur der Besitzer, z. B. auf Chipkarte).
- Grundeigenschaft: Was mit dem einen Schlüssel verschlüsselt wurde, kann **nur mit dem anderen** entschlüsselt werden.
- **Zwei Anwendungen:**
  1. **Geheimhaltung**: A verschlüsselt mit dem **öffentlichen Schlüssel von B** → nur B kann mit seinem **geheimen Schlüssel** entschlüsseln.
  2. **Integrität + Authentisierung**: A verschlüsselt mit **seinem eigenen geheimen Schlüssel** → jeder kann mit A's öffentlichem Schlüssel entschlüsseln (keine Geheimhaltung!), aber **nur A** konnte das erzeugt haben.
- **RSA** (Rivest, Shamir, Adleman): beruht darauf, dass die **Primfaktorzerlegung großer Zahlen** praktisch nicht machbar ist. p, q groß und prim; n = p·q; z = (p−1)(q−1); d teilerfremd zu z; e mit e·d mod z = 1. Verschlüsseln c = m^e mod n, entschlüsseln m = c^d mod n. Öffentlich (n, e), geheim d. Beispiel aus der Vorlesung: p = 3, q = 11 → n = 33, z = 20, d = 7, e = 3. **Langsam** und aufwendig. Alternative: elliptische Kurven.
- Kein Problem bei der Verteilung des geheimen Schlüssels (der wird nie verteilt). **Neues Problem**: Ist der öffentliche Schlüssel, den ich bekommen habe, **wirklich** der von B? Angreifer C könnte B's Schlüssel abfangen und **seinen eigenen** als „B's Schlüssel“ an A schicken → A verschlüsselt für C.

### Digitale Signatur
1. A bildet einen **Hashwert** über den Klartext, hängt **Name und Datum** an.
2. Das verschlüsselt A mit **seinem geheimen Schlüssel** → Signatur. Klartext + Signatur gehen an B.
3. B berechnet selbst den Hash des Klartexts und entschlüsselt die Signatur mit **A's öffentlichem Schlüssel**. Stimmen die Hashes überein und passen Name/Datum → echt und unverändert.
- Das Datum verhindert **Replay**. Fälschen geht nicht, weil niemand außer A einen passenden verschlüsselten Hash erzeugen kann.
- Signatur allein gibt **keine Geheimhaltung** (jeder kann mitlesen). Für beides: Klartext + Signatur zusätzlich mit **B's öffentlichem Schlüssel** verschlüsseln.

### Zertifikate
- Eine vertrauenswürdige **Zertifizierungsstelle (CA)** bestätigt mit **ihrer digitalen Signatur**: „Dieser öffentliche Schlüssel gehört B.“
- Die Signatur der CA prüft man mit dem öffentlichen Schlüssel der CA. Woher den? → Er muss **extrem öffentlich** sein: Die **Root-Zertifikate** der obersten CAs werden mit Software (Browser, Betriebssystem) mitgeliefert.
- **Zertifikatsketten**: Z3 (Root) zertifiziert Z2, Z2 zertifiziert Z1, Z1 zertifiziert B. Ein einziges **korrumpiertes Glied** macht die ganze Prüfung wertlos. Immer prüfen, ob das Zertifikat **noch gültig** ist.

### Hybride Verfahren (so läuft es in der Praxis, z. B. HTTPS)
Symmetrisch ist schnell, hat aber das Verteil- und Authentisierungsproblem; asymmetrisch löst das, ist aber langsam. Also kombinieren:
1. **Sitzungsschlüssel** vereinbaren (Diffie-Hellman, oder zufällig erzeugen und mit dem öffentlichen Schlüssel des Partners verschlüsselt schicken).
2. **Authentisierung** asymmetrisch (Zertifikat/RSA), damit man weiß, mit wem man redet.
3. Die eigentlichen Daten **symmetrisch** (AES) mit dem Sitzungsschlüssel verschlüsseln.

### Prüferfrage (so wurde sie gestellt)
**„Wie stellt man sicher, dass eine E-Mail unterwegs nicht mitgelesen und nicht verändert wird?“**
> Gegen Mitlesen braucht man Verschlüsselung. Weil asymmetrische Verfahren langsam sind, macht man es hybrid: Ich erzeuge einen zufälligen symmetrischen Sitzungsschlüssel, verschlüssele damit die Mail mit AES und verschlüssele den Sitzungsschlüssel mit dem **öffentlichen Schlüssel des Empfängers**. Nur der Empfänger kann mit seinem **geheimen Schlüssel** den Sitzungsschlüssel und damit die Mail entschlüsseln. Gegen Verändern und für die Echtheit unterschreibe ich digital: Hash über die Mail bilden und mit **meinem geheimen Schlüssel** verschlüsseln; der Empfänger prüft mit meinem öffentlichen Schlüssel. Damit niemand einen falschen öffentlichen Schlüssel unterschiebt (Man-in-the-Middle), werden die öffentlichen Schlüssel durch **Zertifikate** einer vertrauenswürdigen Zertifizierungsstelle bestätigt. In der Praxis heißt das S/MIME (mit Zertifikaten) oder PGP.

### Ergänzung 25.1: Angriffe, Schadprogramme, Sicherheitsziele, lokale Zugangspolitik
- **Security vs. Safety:** **Security** ist der Schutz vor Angriffen auf Hard- und Software. **Safety** ist der Schutz von Leib und Leben.
- **Angriffe nach Art:**

|  | versehentlich | absichtlich |
|---|---|---|
| **Hardware** | Cola über die Tastatur, Wasserschaden, Mäuse am Kabel | Hammer, Geldautomat sprengen, Kabel ziehen, Diebstahl |
| **Software/Daten** | Programmier- und Bedienfehler | **Löschen, Fälschen, unbefugtes Kopieren** (darum geht es im Folgenden) |

- **Schadprogramme:** Die Begriffe sagen, *wie* sie sich verbreiten, nicht wie gefährlich sie sind.
  - **Trojanisches Pferd:** zeigt eine bekannte Funktion und tut **heimlich noch etwas anderes**.
  - **Virus:** verbreitet sich beim **Austausch von Datenträgern** (früher Disketten, heute USB-Sticks).
  - **Wurm:** verbreitet sich **aktiv durch Rechnernetze**.
- **Sicherheitsziele und passende Angriffe:**
  - **Geheimhaltung** (Confidentiality): Nur Autorisierte erfahren die Information. Angriff: **Interception**, also Leitung anzapfen, Drucker oder Tastatur manipulieren, nach dem Passwort fragen.
  - **Integrität:** Nur Autorisierte ändern oder erzeugen etwas. Angriff: **Modifikation/Fabrikation**, also Daten oder Programme fälschen, Transaktionen einspielen (Replay, z. B. eine Buchung doppelt).
  - **Verfügbarkeit:** Autorisierte kommen immer heran. Angriff: **Unterbrechung**, also Geräte zerstören, Daten löschen, mit Unsinnsanfragen fluten (DoS).
  - **Authentisierung** ist die Voraussetzung für alle drei. Angriff: **Maskerade**.
- **Strategie:** Angriffe **vermeiden**, sonst **entdecken und verfolgen**, und den **Schaden begrenzen** (Backups).
  - Eine **Sicherheitspolitik** legt fest, welches Ziel wie stark gilt. Eine Uni ist anders zu bewerten als ein Atomkraftwerk.
  - Man muss das **Normalverhalten** kennen, um Anomalien zu erkennen.
- **Isoliertes System:**
  1. **Physischer Zugang** (abgeschlossener Raum).
  2. **Login**, also Authentisierung.
  3. **Autorisierung**: Wer darf welche Ressource nutzen?
- **Authentisierung über drei Faktoren:**
  1. **Wissen** (Passwort):
     - Zu kurze Passwörter lassen sich durchprobieren, darum gibt es eine Versuchsbegrenzung. Die Sperre trifft dann aber den echten Nutzer, ist also selbst ein Angriff auf die Verfügbarkeit.
     - Weitere Gefahren: erraten, erfragen (Social Engineering), aufgeschrieben, unverschlüsselt gespeichert, Tastatur manipuliert.
  2. **Besitz** (Chipkarte): Sie kann verloren gehen oder gestohlen werden, deshalb zusätzlich eine PIN.
  3. **Biometrie** (Fingerabdruck, Augenhintergrund, Stimme): Stimme lässt sich aufzeichnen, ein verletzter Finger funktioniert nicht, Abdrücke lassen sich kopieren.
- **Autorisierung:**
  - Unix unterscheidet grob **Superuser** und normale Nutzer. Das ist zu grob.
  - Am mächtigsten ist die **Zugriffskontrollmatrix** (Subjekt × Objekt × Operation, also wer darf worauf was), z. B. Hugo darf Übung 1 lesen, Anna darf Übung 2 lesen und schreiben.
  - **Unix** setzt nur eine vereinfachte Form um: **rwx** für **Eigentümer, Gruppe und Rest der Welt**.
  - Feiner geht es mit **Access Control Lists** (bei den **Objekten** gespeichert) oder **Capabilities** (Ausweise, die die **Subjekte** besitzen).

### Ergänzung 25.2: Netzbedrohungen, Diffie-Hellman im Detail, klassische Chiffren, DES/AES
- **Im Netz** gibt es zusätzlich einen **Eindringling (Intruder) C** auf dem Medium: anzapfen, stören (Kabel durchtrennen, Funk überlagern). Außerdem vertrauen sich A und B oft nicht (z. B. eine Bestellung).
  - Neues Ziel: **Nichtabstreitbarkeit**. A kann die Bestellung nicht leugnen, B nicht den Empfang. In komplexen Fällen hilft ein vertrauenswürdiger Dritter (Notar).
  - Passwörter im Klartext durchs Netz zu schicken (das war früher üblich!) reicht nicht, weil C sie abfängt.
- **Kryptografie:**
  - Klartext → E (Encryption) → Chiffretext → D (Decryption) → Klartext.
  - C darf E kennen, solange sich daraus D nicht ableiten lässt.
  - Die Verfahren sind öffentlich, das Geheimnis ist ein **ausreichend langer Schlüssel**.
- **Diffie-Hellman in Zahlen:**
  - Öffentlich bekannt sind g (klein, z. B. 2 oder 3) und n (groß).
  - A wählt geheim x und schickt X = gˣ mod n. B wählt geheim y und schickt Y = gʸ mod n.
  - A rechnet Yˣ mod n, B rechnet Xʸ mod n. Beide erhalten **g^(xy) mod n = k**, weil die Multiplikation im Exponenten **kommutativ** ist. Das mod n verschleiert x und y.
  - **Beispiel mit g = 3, n = 7, x = 5, y = 7:**
    1. X = 3⁵ mod 7 = 243 mod 7 = **5**.
    2. Y = 3⁷ mod 7 = 2187 mod 7 = **3**.
    3. A rechnet 3⁵ mod 7 = **5**. B rechnet 5⁷ mod 7 = 78125 mod 7 = **5**.
    4. Ergebnis: **k = 5**.
  - Mit so kleinen Zahlen kann man alles durchprobieren. Mit sehr großen Zahlen geht das nicht mehr. Wichtig: DH **authentisiert nicht** (Man-in-the-Middle).
- **Substitutions- bzw. Ersetzungschiffre:**
  - **Caesar:** jeder Buchstabe +3, z. B. HELLO → **KHOOR**.
  - Knacken per **Häufigkeitsanalyse**: Im Deutschen ist E am häufigsten, dann N, I, S, R, A, D, T, H, U.
  - Weitere Hilfen: kurze Wörter (der/die/das/und), typische Kombinationen (sch, -heit, -ion), erratbare Textteile (Anrede, Grußformel).
- **Transpositions- bzw. Umstellungschiffre:** Die Zeichen bleiben, werden aber umsortiert (HELLO → LHOEL). Auch das ist einfach zu knacken.
- **DES** (1976):
  - Wandelt **64 Bit Klartext in 64 Bit Chiffretext** mit einem **56-Bit-Schlüssel**.
  - Ablauf: Anfangspermutation, **16 Runden** (links ← das alte Rechts, rechts ← altes Links XOR f(altes Rechts, Teilschlüssel)), 32-Bit-Swap, inverse Permutation. Der Schlüssel geht nur in die Runden ein.
  - DES ist schnell, also auch für Audio und Video geeignet. Der Schlüssel war aber **von Anfang an zu kurz** (Verdacht: knackbar für Geheimdienste).
- **AES** (seit Oktober 2000): **128-Bit-Blöcke**, Schlüssel mit **128, 192 oder 256 Bit**, eine andere Kombination aus Ersetzung und Umstellung.
- **Betriebsmodi:**
  - **Blockmodus** (ECB): Jeder Block wird isoliert verschlüsselt, deshalb sind **wiederholte Muster erkennbar**. Davon wird abgeraten.
  - **Strommodus** (Rückkopplung): Die Ausgabe wird per XOR in die Eingabe bzw. das Schieberegister zurückgekoppelt. Damit hängt jedes Ausgabebyte von der **gesamten Vorgeschichte** ab, und es sind keine Muster erkennbar. Man startet mit einem **Initialisierungsvektor**, den der Empfänger zusätzlich kennen muss.

---

## Wie du diese Zusammenfassung nutzt
1. Pro Abschnitt erst die **Prüferfrage** laut beantworten, *dann* nachlesen.
2. Diese Skizzen aus dem Kopf zeichnen können: **Prozesszustandsdiagramm**, **Page-Fault-Ablauf**, **Erzeuger/Verbraucher mit Semaphoren**, **Petrinetz kritischer Abschnitt**, **Signatur/hybride Verschlüsselung**.
3. Bei jeder Lösung den Satz „**Was macht dieses Ding genau?**“ beantworten können (Mutex, Semaphor, Marke), daran ist ein Kommilitone gescheitert.
