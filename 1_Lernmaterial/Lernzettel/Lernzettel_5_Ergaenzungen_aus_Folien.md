# Lernzettel 5: Ergänzungen aus dem Folien-Abgleich (14.12.)
Alles hier stand **in Bergmanns Folien oder im Tutor-Feedback**, fehlte aber in Lernzettel 1–4 oder war dort anders formuliert. Priorität: Abschnitte 1–3 gehören zu deinen Schwachstellen (Locks, Clock, Petrinetz) und sind **A-Stoff**.

---
## 1. Blockierende Locks: wie Bergmann sie baut (Stapel 17, Teil 3)
Das ist genau der Teil, den ein Kommilitone nicht erklären konnte („was tut das Ding eigentlich?“). Bergmann unterscheidet drei Namen:
- `lock()/unlock()` = Locking allgemein (Klasse Mutex)
- `spin_lock()/spin_unlock()` = **aktives Warten** (Spinlock)
- `block_lock()/block_unlock()` = **blockierendes Warten**

**Spinlock (so steht er auf der Folie):**
```
class Spin { std::atomic<bool> key = false;
  spin_lock()   { while (key.exchange(true)); }   // exchange: lesen + setzen in EINEM Schritt
  spin_unlock() { key = false; } };
```
Erklärung: `exchange(true)` schreibt true hinein und liefert den **alten** Wert. War der alte Wert false, war das Lock frei und gehört jetzt mir (Schleife endet). War er true, hat ein anderer es, also nochmal versuchen. Weil Lesen und Setzen unteilbar sind, können nie zwei gleichzeitig „false“ sehen.

**Blockierendes Lock, 1. Versuch:**
```
void block_lock()   { while (key.exchange(true)) sleep(&key); }
void block_unlock() { key = false; wakeup(&key); }
```
**Problem: Lost Wakeup.** `block_lock()` und `block_unlock()` sind selbst kritische Abschnitte (sie greifen auf `key` und auf die Sleep-Queue zu). Ablauf: A sieht key == true, wird **vor** dem `sleep()` unterbrochen. B macht `key = false; wakeup(&key)`. Es schläft noch niemand, also **verpufft** das wakeup (wakeup() ist verpuffend!). Dann legt A sich schlafen und wird nie geweckt, obwohl das Lock frei ist.

**Lösungen in Unix (diese Tabelle kennen!):**
| Situation | Schutz des kritischen Abschnitts in block_lock() |
|---|---|
| User-Mode | Spinlocks (blockierendes Warten macht der Kern für uns) |
| Einprozessor-Kern, ohne Interrupt-Handler | nichts nötig: **Nicht-Präemption im Kern** (ein Prozess im Kernel-Mode wird nicht zugunsten eines anderen Prozesses verdrängt) |
| Einprozessor-Kern, mit Interrupt-Handler | zusätzlich **Unterbrechungsausschluss** (disable_interrupts() um die Prüfschleife) |
| Mehrprozessor-Kern | **Spinlock + sleepl()** (Nicht-Präemption gilt nur pro CPU) |
| Mehrprozessor-Kern mit Interrupt-Handler | Spinlock + Interruptausschluss + sleepl() |

**Warum sleepl()?** Ein Prozess darf sich **nicht mit gehaltenem Spinlock schlafen legen**, sonst kommt nie jemand an den Spinlock, um wakeup() aufzurufen (Verklemmung). `sleepl(chan, spinlock)` reiht den Prozess in die Sleep-Queue ein und gibt **im selben Schritt** den Spinlock frei, beim Aufwachen holt er ihn wieder. So gibt es keine Lücke zwischen „Bedingung geprüft“ und „schlafe“.

**Interrupt-Handler und Locks:** Interrupt-Handler sind zeitkritisch und haben **keinen eigenen Prozesskontext**, sie können sich nicht schlafen legen. Darum für mehrseitige Synchronisation mit ihnen kein blockierendes Warten, sondern **Unterbrechungsausschluss**. Einseitige Synchronisation geht aber: Der Prozess wartet mit `block_lock()` (= wait), der Interrupt-Handler signalisiert mit `block_unlock()` (= signal). Dafür wird das Lock **BELEGT initialisiert** (`Block(true)`).

**Prüferfrage „Wie bildet man wait()/signal() auf lock()/unlock() ab?“**
Lock initial **belegt**. `wait()` = `lock()`: der Wartende blockiert, weil das Lock belegt ist. `signal()` = `unlock()`: der Erzeuger gibt frei, der Wartende kommt durch. Unterschied: Ein Lock „merkt“ sich ein unlock (Zustand frei), ein klassisches `signal()` ist **verpuffend**: Wartet gerade niemand, geht es verloren. Deshalb braucht eine Ereignisvariable immer eine Zustandsvariable (`while (!voll) c.wait(m);`).

**Prüferfrage „Warum kann man sleep()/wakeup() auf dem Mehrprozessor nicht einfach mit einem Spinlock umgeben?“**
Weil der Prozess sonst mit dem Spinlock schlafen ginge und niemand mehr wakeup() aufrufen könnte. Man nimmt stattdessen sleepl(), das den Spinlock atomar beim Einschlafen abgibt.

## 2. Clock-Hand so, wie Unix ihn macht (Stapel 9)
**NRU bei Bergmann** (einfacher als die Version mit vier R/M-Klassen): R-Bit bei Zugriff setzen, R-Bits periodisch zurücksetzen (Alterung), bei Verdrängung eine Seite mit R = 0 wählen, und zwar **zufällig**. Das zufällige Auswählen ist der wesentliche Unterschied zum Clock-Hand. Angelehnt an **LRU**.

**Clock-Hand (Unix):** Page Frames wie ein Ziffernblatt, Zeiger läuft zyklisch:
- R = 1 → auf 0 zurücksetzen, weiter.
- R = 0 → Page Frame **als frei vermerken** (in die Freispeicherliste). Der Inhalt bleibt drin!
- Verdrängung ist **nicht an den Page Fault gekoppelt**: Die Uhr läuft automatisch (Page-Dämon) und baut eine **Freispeicherreserve** auf. Dadurch sind Page Faults schneller behandelbar.

**Zwei Arten, wann verdrängt wird (Begriff aus deinem UEB06-Feedback!):**
a) **Verdrängung bei Bedarf** (Paging on Demand): erst beim Page Fault einen Frame frei machen.
b) **Freispeicherreserve**: verdrängen, sobald eine Minimalreserve unterschritten ist. So macht es Unix.

**Trick: Unix-Hardware hat oft kein R-Bit.** Es wird über das **Valid-Bit simuliert**: Der Page-Dämon setzt valid = 0. Greift der Prozess wieder zu, gibt es einen Page Fault (Trap). Der Page-Fault-Handler sieht: Die Page-Frame-Nummer steht noch im PTE und der Frame mit dem richtigen Inhalt liegt in der Freispeicherliste → **Reclaim**: aus der Freiliste nehmen, valid = 1, fertig, **kein Plattenzugriff**. Erst wenn der Frame schon neu vergeben wurde, muss von der Platte gelesen werden.
Datenstrukturen: pro Seite ein **PTE** (valid, Page-Frame-Nummer, dirty, Schutzbits), pro Page Frame ein Eintrag in der **Core-Map** (Zustand frei/belegt/gesperrt, was steht drin / wohin auslagern).

**Geschwindigkeit des Zeigers** (Antwort auf „Umlaufzeit zu groß/zu klein?“):
- **zu langsam** (Umlauf dauert zu lange): Freispeicherreserve läuft leer, bis der Zeiger wiederkommt, sind alle Frames wieder referenziert → **keine Auswahl möglich**.
- **zu schnell:** viele Frames gelten als unreferenziert, große Reserve, aber viele Inhalte werden doch noch gebraucht → **unnötige Verdrängung**. Abgemildert durch Reclaim, solange der Frame noch nicht neu vergeben ist (Neuvergabe nach FIFO).
- Unix passt die Geschwindigkeit an die Zahl freier Frames an: über **lotsfree** stoppt der Zeiger, zwischen lotsfree und minfree läuft er von **slowscan** bis **fastscan** (z. B. 100 bis 200 Frames/s), unter **minfree** würde schnelleres Scannen das System zu sehr belasten → **Swapping** (ganze Prozesse auslagern).
- **Two-Handed-Clock:** Bei großem Speicher dauert ein Umlauf zu lange (träge Reaktion). Zweiter Zeiger in festem Abstand: Der erste setzt R-Bits zurück, der zweite gibt Frames frei, die inzwischen nicht wieder referenziert wurden. Der Abstand bestimmt die „Bewährungszeit“, unabhängig von der Speichergröße.

**Dein UEB06-Fehler als Merksatz:** „R = 0 heißt nicht: neue Seite rein. R = 0 heißt: Frame frei vermerken, Daten bleiben, Reclaim möglich.“ Beim nächsten Laden einer Seite wird der zuerst frei markierte Frame genommen (FIFO).

## 3. Petrinetze: Bergmanns Definitionen (Stapel 20)
- **Lebendig** (Bergmanns Folie): Es gibt **immer** eine Transition, die schalten kann. **Todesgefährdet:** Es kann eine Markierung erreicht werden, in der **keine** Transition mehr schalten kann. (Die strengere Lehrbuchdefinition „jede Transition kann immer wieder schalten“ kannst du ergänzen, aber nenne zuerst Bergmanns.)
- **Erweiterungen:** Stellen können eine **Maximalkapazität** haben (beschränkte Anzahl Marken). Kanten können ein **Gewicht** haben (ziehen mehrere Marken ab bzw. legen mehrere hinzu).
- **Leser/Schreiber im Petrinetz:** „beliebig viele Leser oder ein Schreiber“ lässt sich mit fester Markenzahl nicht direkt beschreiben, deshalb **N Marken** in einer gemeinsamen Stelle (N = maximale Prozesszahl, Systemparameter). Ein Leser nimmt **1** Marke, ein Schreiber nimmt mit Kantengewicht **N** alle Marken. Also: viele Leser gleichzeitig, aber ein Schreiber nur, wenn kein Leser drin ist, und dann exklusiv.
- **Kritischer Abschnitt:** Die Stelle „im kritischen Abschnitt“ kann später beliebig verfeinert werden (eigenes Teilnetz).
- **Abläufe lesen können:** Der Prüfer kann fragen, welche Schaltfolgen möglich sind und welche nicht (z. B. „b vor a geht nicht, weil b eine Marke braucht, die erst a legt“).

**Deine UEB09-A2-Fehler (Tutor), daraus die Modellierungsregeln:**
1. **Anfangsmarkierung bewusst wählen:** Nicht in jede Stelle eine Marke legen. Marken stehen nur dort, wo der Zustand am Anfang wirklich gilt (z. B. „Mutex frei“ = 1, „Puffer belegt“ = 0, „Puffer frei“ = N).
2. **Eine Stelle pro Sache:** Nicht mehrere Stellen für dieselbe Zutat.
3. **Markenbilanz prüfen:** Marken dürfen sich nicht unbeabsichtigt ansammeln. Jede Transition legt nur so viele Marken ab, wie später wieder gebraucht werden (bei dir: drei neue Tokens, aber nur zwei werden verbraucht → Ansammlung).

## 4. Kleinere Lücken (B/C-Stoff, je 1 Minute)
- **Watermarks (UEB07 A1):** Puffer im Gerätecontroller entkoppeln Gerät und CPU. **High Watermark:** Puffer fast voll → Erzeuger bremsen bzw. CPU muss leeren (Interrupt). **Low Watermark:** Puffer fast leer → wieder nachfüllen. Abstand zwischen den Marken = wie viele Bytes in der Reaktionszeit (Interrupt-Latenz × Datenrate) noch ankommen dürfen, ohne dass etwas verloren geht.
- **Schreibreihenfolge (UEB07 A2):** Zwei Prozesse schreiben in dieselbe Datei. Ergebnis nicht deterministisch, weil der **Scheduler** entscheidet, wann umgeschaltet wird, und jeder Prozess seinen eigenen Dateizeiger (Offset) hat → Teile werden vom anderen Prozess überschrieben. Das ist eine Race Condition ohne Synchronisation.
- **Objektdateien (UEB03 Feedback):** `.o`-Dateien enthalten **keinen Quellcode**, sondern übersetzten Maschinencode plus Symboltabelle und Relokationsinformationen. Der Linker setzt sie zusammen.
- **Interrupt-Prioritäten (UEB03):** Höher priorisierte Interrupts unterbrechen niedrigere. Folge: Der Nutzerprozess (Priorität 0) bekommt bei vielen Interrupts kaum Prozessorzeit.
- **Begriff Authentisierung:** Bergmanns Folien sagen **Authentisierung** (Wissen, Besitz, Sein; Mehrfaktor). **Zugriffskontrolle:** **Subjekt** (wer handelt: Benutzer, Gruppe, Prozess) greift auf **Objekt** (Datei, Konto, Prozess) zu, Rechte stehen in der Zugriffskontrollmatrix, spaltenweise gespeichert = Zugriffskontrollliste (ACL, Unix: user/group/other).
- **URL (Stapel 24b), kam bei Kommilitonen vor:** Eine URL ist eine **eindeutige Bezeichnung** eines Web-Objekts, die auch den **Ort** enthält (Locator). Aufbau am Beispiel `http://www.uni-bremen.de/fb3/raeume?x=305#plan`: **Zugangsprotokoll** (`http`) · **Ort** (Rechnername, über DNS in eine IP-Adresse aufgelöst) · **lokaler Bezeichner** des Objekts auf dem Rechner (`/fb3/raeume`) · **Anfrage** (`?x=305`, Parameter für ein Programm auf dem Server) · **Anker** (`#plan`, Position im Objekt). **URI** ist der Oberbegriff (Identifier), eine URL ist ein URI mit Ortsangabe. Wozu? Damit man jedes Objekt im Netz eindeutig benennen **und** finden kann: Der Browser weiß aus der URL, welches Protokoll er nehmen, welchen Rechner er fragen und was er dort anfordern soll.
