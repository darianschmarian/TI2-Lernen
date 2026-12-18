# Bootcamp Tag 3 (Do 17.12.): Semaphore, Petrinetz, sichere E-Mail, URL, Kernel
Vormittags die zwei Nebenläufigkeitsthemen, die noch fehlen (beide waren in deiner UEB09 schwach), nachmittags B-Themen und am Ende die Generalprobe. Wie immer: lesen, Skizze abzeichnen, **F:** abdecken und laut antworten.

## 1. Semaphore ⚠
**Idee (Dijkstra):** Ein Semaphor ist eine **Verfeinerung des blockierenden Wartens**: ein **Zähler ≥ 0** plus eine **Warteschlange** blockierter Prozesse.
- `P()` (passeeren, auch down/acquire): Zähler um 1 **erniedrigen**. Ist er schon 0, **blockieren**.
- `V()` (vrijgeven, auch up/release): Zähler um 1 **erhöhen** und ggf. einen Wartenden **wecken**.

**Zwei Erweiterungen gegenüber einem Lock:**
1. **Zähler (Counting Semaphore):** n Prozesse dürfen gleichzeitig hinein. Und ein V() wird **gemerkt**, es verpufft nicht wie ein signal().
2. **Fair (klassisch):** Wartende kommen in eine **FIFO-Queue** und werden in Ankunftsreihenfolge bedient.

**Der Initialwert entscheidet, wofür man es benutzt:**
| Initialwert | Zweck | Beispiel |
|---|---|---|
| n = 1 | kritischer Abschnitt (mehrseitig) | `s.P(); count++; s.V();` |
| n = 0 | einseitige Synchronisation | A: `erzeugen(); s.V();`  B: `s.P(); verbrauchen();` |
| n > 1 | n gleichartige Betriebsmittel | 3 Drucker: `drucker(3)` |

**Erzeuger/Verbraucher mit Semaphoren (auswendig können):**
```
Sema voll(0);    // zählt belegte Plätze
Sema leer(N);    // zählt freie Plätze
Sema mutex(1);   // schützt den Puffer

erzeuger:    x = produziere(); leer.P(); mutex.P(); lege_ab(x); mutex.V(); voll.V();
verbraucher: voll.P(); mutex.P(); x = entnehme(); mutex.V(); leer.V(); verbrauche(x);
```
- `voll` allein würde reichen, wenn der Puffer unendlich wäre: der Zähler simuliert den Füllstand, P() wartet bei 0, also wird nie mehr verbraucht als erzeugt. Aber ein Semaphor hat **keine Obergrenze**, beliebig viele V() gehen. Deshalb zählt ein **zweites Semaphor** `leer` den freien Platz.
- **Reihenfolge wichtig:** erst `leer.P()`, dann `mutex.P()`. Umgekehrt: Der Erzeuger hält den mutex und wartet auf einen freien Platz, der Verbraucher kommt nie an den mutex, um Platz zu machen → **Verklemmung**.

**Leser/Schreiber mit Semaphoren:** `Sema rw(1)` für Schreiber gegen Leser, Zähler `count` der Leser, geschützt durch `Sema s(1)`. Der erste Leser macht `rw.P()`, der letzte `rw.V()`. Schreiber nur `rw.P() … rw.V()`. Achtung: Leser werden bevorzugt, Schreiber können verhungern.

**Speisende Philosophen:** 5 Philosophen, 5 Stäbchen, zum Essen braucht man zwei. Jedes Stäbchen ist ein Semaphor(1). Nehmen alle gleichzeitig das linke, wartet jeder ewig aufs rechte → Verklemmung. Lösung: einen Philosophen vom Wettbewerb ausschließen, z. B. `Sema stuhl(4)`, nur vier dürfen gleichzeitig zugreifen.

**Probleme von Semaphoren:**
- Die Implementierung ist selbst ein kritischer Abschnitt (Zähler prüfen und einschlafen) → wie beim block_lock: Spinlock + sleepl bzw. Interruptausschluss, sonst Lost Wakeup.
- Keine Bindung an eine Blockstruktur: P() oder V() vergessen oder vertauscht, kein Compiler merkt es. (Darum gibt es Monitore.)
- **Konvois:** Wegen der strengen FIFO-Fairness bekommt der Geweckte das Semaphor zugeteilt, muss aber erst noch laufen. Wer gerade freigegeben hat und sofort wieder will, muss sich hinten anstellen. Alle laufen im Gänsemarsch, ständige Kontextwechsel, schlechter Durchsatz.
- **Donnernde Herde:** Bei der Freigabe werden alle Wartenden geweckt, nur einer bekommt das Betriebsmittel, die anderen legen sich gleich wieder schlafen.

**F: Was ist ein Semaphor?**
Ein Zähler mit einer Warteschlange und zwei Operationen. P() erniedrigt den Zähler und blockiert, wenn er schon 0 ist. V() erhöht ihn und weckt ggf. einen Wartenden. Mit Initialwert 1 schützt man einen kritischen Abschnitt, mit 0 macht man einseitige Synchronisation, mit n verwaltet man n gleichartige Betriebsmittel.

**F: Was haben Semaphore mehr als blockierende Locks?**
Einen Zähler, also können n gleichzeitig hinein, und ein V() geht nicht verloren, auch wenn niemand wartet. Klassische Semaphore sind außerdem fair, weil sie eine FIFO-Warteschlange haben.

**F: Lösen Sie Erzeuger/Verbraucher mit Semaphoren.**
Drei Semaphore: voll mit 0, leer mit N und mutex mit 1. Der Erzeuger macht leer.P(), mutex.P(), legt ab, mutex.V(), voll.V(). Der Verbraucher spiegelbildlich voll.P(), mutex.P(), entnimmt, mutex.V(), leer.V(). voll und leer sind die einseitige Synchronisation in beide Richtungen, mutex die mehrseitige.

**F: Was passiert, wenn man leer.P() und mutex.P() vertauscht?**
Bei vollem Puffer hält der Erzeuger den mutex und blockiert auf leer. Der Verbraucher blockiert auf mutex und kann nie Platz schaffen. Verklemmung.

**F: Was sind Konvois und donnernde Herden?**
Konvoi: Wegen der FIFO-Fairness müssen sich auch Prozesse, die das Semaphor sofort wieder wollen, hinten anstellen, alle laufen hintereinander her, viele Kontextwechsel. Donnernde Herde: Bei einer Freigabe werden alle Wartenden geweckt, aber nur einer kommt zum Zug, die anderen schlafen sofort wieder ein.

**F: (Kleine Aufgabe) A: s1.P() … s2.V(), B: s2.P() … s1.V(), s1 = 1, s2 = 0. Ist der Ausschluss gewährleistet?**
Ja, aber A und B müssen sich streng abwechseln, und A muss anfangen. Will einer zweimal hintereinander, blockiert er, obwohl der Abschnitt frei ist. Das ist unbefriedigend.

## 2. Petrinetze ✏️ (kam dran: der Prüfer zeichnet das Netz und lässt erklären)
**Komponenten:**
- **Stellen** (Kreise): Zustände, Bedingungen, Puffer.
- **Transitionen** (Balken): Ereignisse, Aktionen.
- **Kanten** (Pfeile): nur Stelle → Transition oder Transition → Stelle, nie Stelle → Stelle.
- **Marken** (Punkte in Stellen): der aktuelle Zustand (Markierung), z. B. wo ein Prozess gerade ist oder wie viele Betriebsmittel frei sind.

**Schaltregel:** Eine Transition ist **aktiviert**, wenn **jede Eingangsstelle** mindestens eine Marke hat. Beim **Schalten** nimmt sie aus jeder Eingangsstelle eine Marke und legt in jede Ausgangsstelle eine. Sind mehrere aktiviert, ist **nicht festgelegt**, welche schaltet (Nichtdeterminismus, genau wie beim Scheduler).

**Erweiterungen:** Stellen mit **Maximalkapazität**, Kanten mit **Gewicht** (nimmt bzw. legt mehrere Marken).

**Eigenschaften (Bergmanns Definition):** **lebendig** = es gibt immer eine Transition, die schalten kann. **todesgefährdet** = es kann eine Markierung erreicht werden, in der keine Transition mehr schalten kann (Verklemmung).

**Muster:** Sequenz (t1 → Stelle → t2), Nebenläufigkeit (eine Transition mit zwei Ausgangsstellen startet zwei Zweige, eine mit zwei Eingangsstellen führt sie zusammen = Synchronisation), Alternative (eine Stelle, zwei Ausgangstransitionen = Konflikt), beschränkte Nebenläufigkeit (gemeinsame Stelle mit n Marken).

{{FIG:PETRI}}

**Das Netz zum kritischen Abschnitt erklären (so vorgehen):**
1. „Links ist Prozess 1, rechts Prozess 2. Jeder läuft im Kreis: unkritischer Teil → lock → im kritischen Abschnitt → unlock → zurück.“
2. „Die Marke oben zeigt, wo der Prozess gerade ist.“
3. „In der Mitte ist die Stelle **frei** mit **genau einer Marke**. Sie ist Eingang beider lock-Transitionen und Ausgang beider unlock-Transitionen.“
4. „**Warum ist nur einer drin?** lock1 kann nur schalten, wenn oben links eine Marke liegt **und** frei eine Marke hat. Schaltet lock1, ist frei leer. lock2 ist dann nicht mehr aktiviert, Prozess 2 muss warten, bis unlock1 die Marke zurücklegt.“
5. „Es gilt die Invariante: Marken in krit1 + krit2 + frei = 1. Also nie beide gleichzeitig drin.“
6. „Welcher zuerst darf, wenn beide wollen, ist nicht festgelegt. Das Netz ist lebendig: es kann immer eine Transition schalten.“
Die Stelle „im k.A.“ kann man beliebig verfeinern (ein eigenes Teilnetz für die Arbeit darin).

{{FIG:PETRI_EV}}

**Erzeuger/Verbraucher:** Stelle **Puffer belegt** (Anfang 0 Marken) zwischen ablegen und entnehmen, Stelle **Puffer frei** (Anfang N Marken), die ablegen verbraucht und entnehmen zurücklegt. Das entspricht genau den Semaphoren voll(0) und leer(N): **Eine Stelle ist ein Semaphor, eine Eingangskante ein P(), eine Ausgangskante ein V().**
**Leser/Schreiber:** Stelle mit **N Marken**. Ein Leser nimmt 1, ein Schreiber mit Kantengewicht **N** alle. Also viele Leser oder ein Schreiber allein.

**Deine UEB09-Fehler (nicht wiederholen):** nicht in jede Stelle eine Marke legen (Anfangsmarkierung bewusst wählen), eine Stelle pro Sache, Markenbilanz prüfen (keine Marken, die sich ansammeln).

**F: Aus welchen Komponenten besteht ein Petrinetz, und was kann man damit beschreiben?**
Aus Stellen, Transitionen, gerichteten Kanten zwischen ihnen und Marken in den Stellen. Damit beschreibt man nebenläufige Systeme: was gleichzeitig passieren kann, was nacheinander passieren muss und wo synchronisiert wird.

**F: Wann kann eine Transition schalten, und was passiert dann?**
Wenn jede ihrer Eingangsstellen mindestens eine Marke hat. Dann nimmt sie aus jeder Eingangsstelle eine Marke und legt in jede Ausgangsstelle eine.

**F: Erklären Sie dieses Netz. Warum ist immer nur ein Prozess im kritischen Abschnitt?**
*[Punkte 1–6 von oben]* Kurz: Beide lock-Transitionen brauchen die einzige Marke aus der Stelle frei. Wer zuerst schaltet, nimmt sie weg, der andere ist nicht mehr aktiviert, bis unlock die Marke zurücklegt.

**F: Was heißt lebendig, was todesgefährdet?**
Lebendig: Es gibt immer eine Transition, die schalten kann. Todesgefährdet: Es kann eine Markierung erreicht werden, in der keine Transition mehr schalten kann, also eine Verklemmung.

**F: Wie modelliert man einen beschränkten Puffer?**
Mit zwei Stellen: belegt (Anfang 0) und frei (Anfang N). Ablegen nimmt eine Marke aus frei und legt eine in belegt, entnehmen umgekehrt. Ist frei leer, kann nicht abgelegt werden, ist belegt leer, kann nicht entnommen werden.

## 3. Sichere E-Mail (kam bei einem Kommilitonen dran)
{{FIG:MAIL}}

**Grundbegriffe:** Schutzziele **Vertraulichkeit** (keiner liest mit), **Integrität** (keiner ändert unbemerkt), **Authentizität** (Absender ist echt), **Verfügbarkeit**, **Verbindlichkeit** (Absender kann es nicht abstreiten).
- **Symmetrisch** (z. B. AES): ein gemeinsamer geheimer Schlüssel. Schnell, aber wie tauscht man den Schlüssel sicher aus? Und n Teilnehmer brauchen n(n−1)/2 Schlüssel.
- **Asymmetrisch** (z. B. RSA): Schlüsselpaar. Der **öffentliche** Schlüssel darf jeder kennen, der **private** bleibt geheim. Mit dem öffentlichen verschlüsselt, kann nur der private entschlüsseln. Langsam.
- **Hybrid:** Daten symmetrisch mit einem zufälligen **Sitzungsschlüssel** verschlüsseln, nur diesen Schlüssel asymmetrisch mit dem öffentlichen Schlüssel des Empfängers. Schnell und kein Schlüsselaustausch-Problem.
- **Digitale Signatur:** Hashwert der Nachricht mit dem **privaten** Schlüssel des Absenders verschlüsseln. Der Empfänger entschlüsselt mit dem öffentlichen Schlüssel des Absenders und vergleicht mit dem selbst gebildeten Hash. Gleich → unverändert und wirklich von ihm.
- **Zertifikat:** Eine vertrauenswürdige Zertifizierungsstelle (CA) bestätigt mit ihrer Signatur, dass ein öffentlicher Schlüssel zu einer Person gehört (Name, öffentlicher Schlüssel, Aussteller, Gültigkeit, Signatur der CA). Sonst könnte ein Angreifer seinen eigenen Schlüssel als den von Bob ausgeben.
- **S/MIME:** Standard, der genau das für E-Mail umsetzt (hybride Verschlüsselung + Signatur + Zertifikate).

**F: Wie stellt man sicher, dass eine Mail unterwegs nicht mitgelesen oder verändert wird?**
Jeder hat ein Schlüsselpaar aus öffentlichem und privatem Schlüssel, und Zertifikate bestätigen, welcher öffentliche Schlüssel wem gehört. Gegen Mitlesen: Alice erzeugt einen zufälligen Sitzungsschlüssel, verschlüsselt damit die Mail symmetrisch und den Sitzungsschlüssel mit Bobs öffentlichem Schlüssel. Nur Bob kann ihn mit seinem privaten Schlüssel auspacken. Gegen Verändern: Alice signiert, also bildet einen Hash der Mail und verschlüsselt ihn mit ihrem privaten Schlüssel. Bob prüft mit Alices öffentlichem Schlüssel. So macht es S/MIME.

**F: Warum nicht alles asymmetrisch verschlüsseln?**
Asymmetrische Verfahren sind sehr viel langsamer. Darum nur den kurzen Sitzungsschlüssel asymmetrisch, die eigentlichen Daten symmetrisch.

**F: Wozu braucht man Zertifikate?**
Damit man weiß, dass ein öffentlicher Schlüssel wirklich Bob gehört. Ohne sie könnte ein Angreifer in der Mitte seinen eigenen Schlüssel unterschieben, die Mail lesen und weiterverschlüsselt an Bob schicken.

**F: Welche Arten der Authentisierung gibt es?**
Über Wissen (Passwort, PIN), Besitz (Karte, Handy, Token) oder Sein (Fingerabdruck). Zwei-Faktor kombiniert zwei verschiedene Arten, ein Angreifer müsste dann beide erbeuten.

## 4. URL
{{FIG:URL}}

**F: Wozu braucht man URLs, und wie sind sie aufgebaut?**
Eine URL bezeichnet ein Objekt im Web eindeutig und sagt zugleich, wo es liegt. Sie besteht aus dem Zugangsprotokoll (z. B. http oder https), dem Ort, also dem Rechnernamen, den DNS in eine IP-Adresse auflöst, optional dem Port, dem lokalen Bezeichner des Objekts auf diesem Rechner (Pfad), optional einer Anfrage nach dem Fragezeichen und einem Anker nach dem #. URI ist der Oberbegriff, eine URL ist ein URI mit Ortsangabe.

**F: Was passiert, wenn man eine URL im Browser eingibt?**
Der Browser fragt per DNS die IP-Adresse des Rechners ab, baut eine TCP-Verbindung zum Port auf (bei https zusätzlich TLS), schickt eine HTTP-Anfrage `GET /pfad` und bekommt eine Antwort mit Statuscode (200, 404), Kopfzeilen und dem Inhalt.

## 5. Kernel, Systemaufruf, Trap, Interrupt
- **User-Mode vs. Kernel-Mode:** Im User-Mode sind privilegierte Befehle (I/O, MMU umstellen, Interrupts sperren) verboten, und nur der eigene Adressraum ist erreichbar. Im Kernel-Mode darf der Kern alles. Grund: **Schutz**, ein fehlerhaftes Programm darf nicht das System oder andere Prozesse kaputtmachen.
- **Systemaufruf:** Programm legt Nummer und Parameter in Register → spezieller Befehl (**Trap**) → CPU wechselt in den Kernel-Mode und springt an eine feste Stelle → Kern prüft Parameter, führt den Dienst aus → Rückkehr in den User-Mode mit Ergebnis.
- **Trap:** **synchron**, vom laufenden Befehl selbst ausgelöst (Systemaufruf, Division durch 0, Page Fault, ungültiger Speicherzugriff).
- **Interrupt:** **asynchron**, von außen durch Hardware (Timer, Platte fertig, Tastatur, Netzwerkkarte), hat mit dem laufenden Prozess meist nichts zu tun.
- **Signal:** Benachrichtigung an einen **Prozess** (SIGINT bei Strg+C, SIGSEGV, SIGCHLD, SIGKILL). Quellen: Kern, andere Prozesse (kill), Terminal. Der Prozess kann einen Handler installieren, ignorieren oder die Standardaktion (meist Abbruch) laufen lassen, außer bei SIGKILL/SIGSTOP.

**F: Worin unterscheiden sich Trap und Interrupt?**
Ein Trap wird synchron durch den gerade ausgeführten Befehl ausgelöst, z. B. ein Systemaufruf oder ein Page Fault. Ein Interrupt kommt asynchron von der Hardware, z. B. vom Timer oder von der Platte, unabhängig davon, was gerade läuft. Beide bringen die CPU in den Kernel-Mode.

**F: Was passiert bei einem Systemaufruf?**
Das Programm legt die Nummer des Aufrufs und die Parameter in Register und führt einen Trap-Befehl aus. Die CPU schaltet in den Kernel-Mode und springt in den Kern. Der prüft die Parameter, führt den Dienst aus, legt das Ergebnis ab und kehrt in den User-Mode zurück. Dabei kann der Prozess auch blockieren, z. B. bei read().

## 6. Kurzantworten, falls er woanders hinspringt
- **Inode:** Verwaltungsblock einer Datei: Typ, Rechte, Eigentümer, Größe, Zeiten, Anzahl Links, Blockadressen. **Kein Name**, der steht im Verzeichnis (Name → Inode-Nummer).
- **Hard Link:** zweiter Verzeichniseintrag auf denselben Inode. **Symbolic Link:** eigene kleine Datei, die einen Pfad enthält, kann ins Leere zeigen und über Dateisystemgrenzen gehen.
- **chmod 640:** Eigentümer lesen+schreiben, Gruppe lesen, andere nichts. **511:** Eigentümer lesen+ausführen, Gruppe und andere nur ausführen.
- **Thread vs. Prozess:** Threads teilen Adressraum und Dateien, eigener Stack/Register. Billiger, aber Synchronisation nötig.
- **Verklemmung angehen:** ignorieren, erkennen und beheben, zur Laufzeit vermeiden (Bankiersalgorithmus, nur in sichere Zustände), durch Entwurf verhindern (z. B. Betriebsmittel immer in fester Reihenfolge anfordern).
- **Monitor:** Modul, in dem höchstens ein Prozess gleichzeitig aktiv ist (Ausschluss automatisch durch den Compiler), dazu Ereignisvariablen für einseitige Synchronisation. Behebt das Vergessen von P()/V().
- **Pipe:** unidirektionaler Kanal, stdout des einen Prozesses wird stdin des anderen (`ls | wc`).
- **Buffer Cache:** Kern hält kürzlich benutzte Plattenblöcke im Hauptspeicher, Schreiben verzögert. Weniger Plattenzugriffe.
- **First-/Best-Fit:** First-Fit nimmt die erste passende Lücke (schnell), Best-Fit die kleinste passende (wenig Verschnitt, aber viele winzige Reste).

## 7. Generalprobe: so läuft das Gespräch wahrscheinlich
Lies nur die Fragen, antworte laut mit Skizze, 20 Minuten Uhr stellen.
1. Was ist ein Prozess? Welche Eigenschaften hat er?
2. Welche Zustände gibt es? Zeichnen Sie. Wie kommt ein Prozess von bereit nach laufend? Wer entscheidet?
3. Was passiert, wenn die Zeitscheibe abläuft?
4. Was ist Paging? Was ist der Unterschied zwischen Page und Page Frame? Rechnen Sie diese Adresse um.
5. Was ist ein Page Fault, was passiert dabei?
6. Welche Seite wird verdrängt? Wie arbeitet Clock-Hand?
7. Was ist der Unterschied zwischen SSD und Festplatte?
8. *(Zettel: Prozess 1 erzeuger(), Prozess 2 verbraucher())* Lösen Sie das Problem.
9. Was macht das Lock eigentlich? Warum funktioniert es?
10. Wie würden Sie das mit Semaphoren machen?
11. *(Er zeichnet das Petrinetz)* Erklären Sie. Warum ist nur einer im kritischen Abschnitt?
12. Wie verschickt man eine E-Mail so, dass sie keiner mitlesen kann?
13. Wozu braucht man URLs?

**Taktik:** Erst ein Satz Kernaussage, dann das Warum, dann Skizze oder Beispiel. Bergmanns Begriffe benutzen. Wenn du hängst, laut vom Bekannten herleiten statt zu schweigen.
