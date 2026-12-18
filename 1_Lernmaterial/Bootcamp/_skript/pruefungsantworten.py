"""Kurze Musterantworten in ganzen Sätzen: so viel reicht im Fachgespräch.
Schlüssel: (Dateipräfix, Abschnittsnummer vor dem ersten Leerzeichen der ##-Überschrift) bzw. ("TUT", Nummer)."""

PA = {
    # ---------- Tag 1 ----------
    ("Bootcamp_Tag1", "1."): [
        "Ein Prozess ist ein Programm in Ausführung.",
        "Er hat einen eigenen virtuellen Adressraum mit Code, Daten, Heap und Stack und einen Ausführungszustand aus Registern und Befehlszähler.",
        "Der Kern verwaltet zu jedem Prozess PID, Vaterprozess, Zustand, Priorität und offene Dateien.",
        "Durch den eigenen Adressraum sind Prozesse voneinander geschützt, und jeder Prozess glaubt, er hätte die Maschine für sich allein.",
    ],
    ("Bootcamp_Tag1", "2."): [
        "Ein Prozess ist laufend, bereit oder blockiert, dazu kommen neu und beendet bzw. Zombie.",
        "Bereit heißt, er könnte rechnen und wartet nur auf die CPU. Blockiert heißt, er wartet auf ein Ereignis, zum Beispiel auf Ein-/Ausgabe.",
        "Von bereit nach laufend kommt er, wenn der Scheduler ihn auswählt. Läuft seine Zeitscheibe ab, verdrängt ihn der Timer-Interrupt und er ist wieder bereit.",
        "Wartet er auf ein Ereignis, wird er blockiert. Tritt es ein, weckt ihn wakeup(), und er wird wieder bereit, nicht direkt laufend.",
    ],
    ("Bootcamp_Tag1", "3."): [
        "Der Scheduler entscheidet, welcher bereite Prozess die CPU bekommt, in Unix nach Priorität.",
        "Jeder Prozess darf höchstens eine Zeitscheibe lang rechnen, zum Beispiel 100 Millisekunden. Dann kommt der Timer-Interrupt und der nächste ist dran.",
        "Beim Umschalten sichert der Kern Register und Befehlszähler des alten Prozesses und lädt die des neuen.",
        "Wer viel rechnet, verliert Priorität. Dadurch werden Ein-/Ausgabe-intensive und interaktive Prozesse bevorzugt, und keiner verhungert.",
    ],
    ("Bootcamp_Tag1", "4."): [
        "Mit fork() kopiert sich ein Prozess. Das Kind bekommt 0 zurück, der Vater die PID des Kindes.",
        "Das Kind ruft dann exec() auf und ersetzt sein Programm durch ein neues. Dazwischen kann es zum Beispiel die Ausgabe umlenken.",
        "Der Vater wartet mit wait() auf das Ende des Kindes und holt dessen Exit-Status ab.",
        "Bis dahin ist das beendete Kind ein Zombie. Stirbt der Vater zuerst, übernimmt init das Kind.",
    ],
    ("Bootcamp_Tag1", "5."): [
        "Eine Festplatte hat rotierende Scheiben und einen beweglichen Arm. Die Zugriffszeit besteht aus Positionierzeit, Rotationsverzögerung und Übertragung, deshalb ist wahlfreier Zugriff viel langsamer als sequentieller.",
        "Darum optimiert das Betriebssystem, zum Beispiel mit dem Fahrstuhlalgorithmus.",
        "Eine SSD ist Flash-Speicher ohne Mechanik, wahlfreier Zugriff ist fast so schnell wie sequentieller.",
        "Dafür kann sie nur leere Pages beschreiben und nur ganze Blöcke löschen, und die Zellen verschleißen. Deshalb verteilt der Controller die Schreibzugriffe mit Wear Leveling.",
    ],
    # ---------- Tag 2 ----------
    ("Bootcamp_Tag2", "A1."): [
        "Beim Paging wird der virtuelle Adressraum in gleich große Pages geteilt und der Hauptspeicher in gleich große Page Frames.",
        "Eine Seitentabelle pro Prozess sagt, in welchem Page Frame welche Page liegt.",
        "Die virtuelle Adresse besteht aus Page-Nummer und Offset. Mit der Page-Nummer schlägt die MMU die Page-Frame-Nummer nach, der Offset wird unverändert angehängt. Der TLB beschleunigt das.",
        "Vorteil: keine externe Fragmentierung, und nur die gerade benutzten Seiten müssen im Speicher liegen.",
    ],
    ("Bootcamp_Tag2", "A2."): [
        "Ein Page Fault tritt auf, wenn ein Prozess auf eine Page zugreift, die gerade in keinem Page Frame liegt. Die MMU löst dann einen Trap aus.",
        "Der Kern prüft, ob der Zugriff gültig ist, sonst gibt es SIGSEGV.",
        "Dann sucht er einen freien Page Frame, verdrängt notfalls eine Seite und schreibt sie zurück, falls sie verändert wurde.",
        "Er lädt die Seite von der Platte, währenddessen schläft der Prozess. Danach wird die Seitentabelle aktualisiert und der Befehl wiederholt.",
    ],
    ("Bootcamp_Tag2", "A3."): [
        "Beim Clock-Hand-Algorithmus sind die Page Frames im Kreis angeordnet, und ein Zeiger läuft herum.",
        "Ist das R-Bit 1, wird es auf 0 gesetzt, und die Seite bekommt eine zweite Chance. Ist es 0, wird der Page Frame als frei vermerkt.",
        "Der Inhalt bleibt dabei erhalten. Wird die Seite wieder gebraucht, bevor der Frame neu vergeben ist, holt man sie per Reclaim ohne Plattenzugriff zurück.",
        "Der Zeiger läuft auch ohne Page Fault und hält eine Freispeicherreserve vor. Bei großem Speicher nimmt man einen zweiten Zeiger im festen Abstand.",
    ],
    ("Bootcamp_Tag2", "B1."): [
        "Ein kritischer Abschnitt ist ein Stück Code, das auf gemeinsame Daten zugreift und in dem höchstens einer gleichzeitig sein darf.",
        "Sonst entsteht eine Race Condition: count++ besteht aus LOAD, ADD und STORE, und wird dazwischen umgeschaltet, geht ein Inkrement verloren.",
        "Mehrseitige Synchronisation heißt gegenseitiger Ausschluss, entweder A oder B. Einseitige Synchronisation heißt Reihenfolge, erst A, dann B.",
    ],
    ("Bootcamp_Tag2", "B2."): [
        "Ein Mutex ist eine Sperrvariable mit lock() und unlock().",
        "lock() prüft, ob der Mutex frei ist, und belegt ihn im selben unteilbaren Schritt. Dafür gibt es einen Hardware-Befehl wie exchange. Ist er belegt, wartet der Thread.",
        "unlock() gibt ihn frei und weckt einen Wartenden. So ist immer höchstens einer im kritischen Abschnitt.",
        "Der Mutex schützt aber nichts automatisch, es funktioniert nur, weil sich alle Threads daran halten, vorher lock() aufzurufen.",
        "Warten kann aktiv sein, als Spinlock, oder blockierend mit sleep und wakeup.",
    ],
    ("Bootcamp_Tag2", "B3."): [
        "Puffer und Zähler sind der kritische Abschnitt, den schütze ich mit einem Mutex. Das ist die mehrseitige Synchronisation.",
        "Zusätzlich braucht es eine einseitige Synchronisation: Der Verbraucher wartet, solange der Puffer leer ist, der Erzeuger, solange er voll ist.",
        "Dafür nehme ich Ereignisvariablen: Gewartet wird in einer while-Schleife mit wait(), das den Mutex dabei freigibt. Nach dem Ablegen bzw. Entnehmen ruft der andere signal() auf.",
        "Erzeugen und Verbrauchen selbst stehen außerhalb des Locks, damit der kritische Abschnitt kurz bleibt.",
    ],
    # ---------- Tag 3 ----------
    ("Bootcamp_Tag3", "1."): [
        "Ein Semaphor ist ein Zähler mit einer Warteschlange.",
        "P() erniedrigt den Zähler und blockiert, wenn er schon 0 ist. V() erhöht ihn und weckt einen Wartenden.",
        "Mit Startwert 1 schützt man einen kritischen Abschnitt, mit 0 macht man einseitige Synchronisation, mit n verwaltet man n gleiche Betriebsmittel.",
        "Erzeuger/Verbraucher löst man mit drei Semaphoren: voll mit 0, leer mit N und mutex mit 1. Dabei muss man erst leer.P() und dann mutex.P() machen, sonst droht eine Verklemmung.",
    ],
    ("Bootcamp_Tag3", "2."): [
        "Ein Petrinetz besteht aus Stellen, Transitionen, Kanten und Marken. Eine Transition kann schalten, wenn jede Eingangsstelle eine Marke hat. Dann nimmt sie aus jeder Eingangsstelle eine Marke und legt in jede Ausgangsstelle eine.",
        "Beim kritischen Abschnitt hat jeder Prozess einen Kreislauf aus lock, kritischem Abschnitt und unlock.",
        "In der Mitte liegt die Stelle frei mit genau einer Marke, die beide lock-Transitionen brauchen. Wer zuerst schaltet, nimmt sie weg, der andere kann nicht schalten, bis unlock sie zurücklegt.",
        "Deshalb ist immer höchstens einer im kritischen Abschnitt.",
    ],
    ("Bootcamp_Tag3", "3."): [
        "Jeder Teilnehmer hat ein Schlüsselpaar aus öffentlichem und privatem Schlüssel. Zertifikate bestätigen, welcher öffentliche Schlüssel wem gehört.",
        "Gegen Mitlesen verschlüsselt Alice die Mail symmetrisch mit einem zufälligen Sitzungsschlüssel und diesen Schlüssel mit Bobs öffentlichem Schlüssel. Nur Bob kann ihn mit seinem privaten Schlüssel entschlüsseln.",
        "Gegen Verändern signiert Alice: Sie verschlüsselt einen Hash der Mail mit ihrem privaten Schlüssel, Bob prüft das mit Alices öffentlichem Schlüssel.",
        "So macht es zum Beispiel S/MIME.",
    ],
    ("Bootcamp_Tag3", "4."): [
        "Eine URL bezeichnet ein Objekt im Web eindeutig und sagt zugleich, wo es liegt.",
        "Sie besteht aus dem Protokoll, dem Rechnernamen, optional dem Port, und dem Pfad zum Objekt auf diesem Rechner, dazu optional einer Anfrage und einem Anker.",
        "Der Rechnername wird über DNS in eine IP-Adresse aufgelöst, dann holt der Browser das Objekt per HTTP.",
    ],
    ("Bootcamp_Tag3", "5."): [
        "Im User-Mode darf ein Programm keine privilegierten Befehle ausführen und nur auf seinen eigenen Adressraum zugreifen, im Kernel-Mode darf der Kern alles. Das schützt das System vor fehlerhaften Programmen.",
        "Ein Systemaufruf geht per Trap in den Kern: Parameter in Register, Trap-Befehl, der Kern führt den Dienst aus und kehrt zurück.",
        "Ein Trap wird synchron vom laufenden Befehl ausgelöst, zum Beispiel Systemaufruf oder Page Fault. Ein Interrupt kommt asynchron von der Hardware, zum Beispiel vom Timer oder von der Platte.",
    ],
    ("Bootcamp_Tag3", "6."): [
        "Wenn er woanders hinspringt: erst den Kernsatz aus der Liste oben sagen, dann ein Beispiel.",
        "Ein Inode enthält alles über eine Datei außer dem Namen. Der Name steht im Verzeichnis.",
        "Threads teilen sich Adressraum und Dateien, Prozesse nicht.",
        "Verklemmungen kann man ignorieren, erkennen und beheben, vermeiden oder durch Entwurf verhindern, zum Beispiel indem man Betriebsmittel immer in fester Reihenfolge anfordert.",
    ],
    # ---------- Zeichen-Tutorials ----------
    ("TUT", 1): [
        "Ein Prozess ist laufend, bereit oder blockiert.",
        "Der Scheduler bringt ihn von bereit nach laufend. Ist die Zeitscheibe abgelaufen, wird er wieder bereit.",
        "Wartet er auf ein Ereignis, wird er blockiert, und wenn es eintritt, wird er bereit, nicht direkt laufend.",
    ],
    ("TUT", 2): [
        "Die virtuelle Adresse teile ich in Page-Nummer und Offset.",
        "Mit der Page-Nummer schaue ich in der Seitentabelle die Page-Frame-Nummer nach und hänge den unveränderten Offset an.",
        "Ist die Page nicht im Speicher, gibt es einen Page Fault.",
    ],
    ("TUT", 3): [
        "Der Zeiger läuft im Kreis über die Page Frames. Bei R gleich 1 setzt er R auf 0 und geht weiter, bei R gleich 0 vermerkt er den Frame als frei.",
        "Der Inhalt bleibt drin, deshalb ist ein Reclaim ohne Plattenzugriff möglich, solange der Frame noch nicht neu vergeben ist.",
    ],
    ("TUT", 4): [
        "Puffer und Zähler schütze ich mit einem Mutex, das ist die mehrseitige Synchronisation.",
        "Der Verbraucher wartet, wenn der Puffer leer ist, der Erzeuger, wenn er voll ist. Geweckt wird mit signal(), das ist die einseitige Synchronisation.",
    ],
    ("TUT", 5): [
        "Beide lock-Transitionen brauchen die einzige Marke aus der Stelle frei.",
        "Schaltet lock1, ist die Marke weg und lock2 kann nicht mehr schalten, bis unlock1 sie zurücklegt.",
        "Deshalb ist immer höchstens ein Prozess im kritischen Abschnitt.",
    ],
    ("TUT", 6): [
        "Die Stelle belegt beginnt mit 0 Marken, die Stelle frei mit N.",
        "Ablegen nimmt eine Marke aus frei und legt eine nach belegt, entnehmen umgekehrt.",
        "Ist der Puffer leer, kann nicht entnommen werden, ist er voll, kann nicht abgelegt werden. Jede Stelle entspricht einem Semaphor.",
    ],
    ("Bootcamp_Tag4", "1."): [
        "Ein Betriebssystem hat zwei Hauptaufgaben: Es verwaltet die Betriebsmittel wie CPU, Speicher und Geräte, und es stellt den Programmen eine abstrakte Maschine bereit, also Prozesse, virtuelle Adressräume und Dateien statt nackter Hardware.",
        "Seine Funktionen sind Prozessverwaltung mit Scheduling, Speicherverwaltung mit Paging, das Dateisystem, die Ein- und Ausgabe über Treiber und Interrupts, Synchronisation und Kommunikation sowie der Schutz.",
        "Geschützt wird über den User- und Kernel-Mode: Programme bitten per Systemaufruf, also per Trap, um Dienste, und jeder Prozess hat eigene Seitentabellen.",
    ],
    ("Bootcamp_Tag4", "2."): [
        "Aus der Seitengröße bestimme ich die Offset-Bits, bei 4 KiB sind das 12 Bit, also die letzten drei Hex-Ziffern.",
        "Der Rest der Adresse ist die Page-Nummer. Mit ihr schaue ich in die Seitentabelle: Bei gesetztem Valid-Bit steht dort der Page Frame, sonst gibt es einen Page Fault.",
        "Die physische Adresse ist Frame-Nummer mal Seitengröße plus Offset. Der Offset bleibt unverändert, weil Page und Page Frame gleich groß sind. Das rechnet die MMU, beschleunigt durch den TLB.",
    ],
    ("Bootcamp_Tag4", "3."): [
        "Das Internet ist ein Netz aus Netzen, verbunden über Router. IP ist die gemeinsame Vermittlungsschicht über allen Netztechniken.",
        "IP gibt jeder Schnittstelle eine Adresse aus Netz- und Hostanteil und leitet Datagramme einzeln von Router zu Router weiter, verbindungslos und ohne Garantie. Die TTL verhindert endloses Kreisen.",
        "Zuverlässigkeit liefert erst TCP darüber, mit Verbindungsaufbau, Sequenznummern, Bestätigungen und Wiederholung.",
    ],
    ("Bootcamp_Tag4", "4."): [
        "Das WWW besteht aus drei Bausteinen: URLs als eindeutige Namen mit Ortsangabe, HTML als Dokumentformat mit Tags und Links, und HTTP als Anfrage-Antwort-Protokoll über TCP.",
        "Der Browser löst den Rechnernamen per DNS auf, baut eine TCP-Verbindung auf, schickt GET mit dem lokalen Bezeichner und bekommt einen Statuscode wie 200 oder 404, Kopfzeilen und den Inhalt.",
        "Das Web ist ein Dienst auf dem Internet und nicht das Internet selbst.",
    ],
    ("Bootcamp_Tag4", "5."): [
        "Nebenläufig heißt, dass mehrere Prozesse verzahnt laufen und auf gemeinsame Daten zugreifen.",
        "Das Problem ist die Race Condition: Wird mitten in Lesen, Ändern, Schreiben umgeschaltet, gehen Updates verloren. Der betroffene Code ist der kritische Abschnitt und braucht wechselseitigen Ausschluss.",
        "Die Lösung ist ein Lock mit atomarem Test-and-Set, das aktiv oder schlafend wartet. Die Lösung bringt neue Gefahren wie Verklemmung und Lost Wakeup, und fürs bedingte Warten braucht man Ereignisvariablen oder Semaphore.",
    ],

}


def box_html(sentences):
    return ('<div class="pa"><div class="pat">🎤 So reicht es in der Prüfung</div><p>'
            + " ".join(sentences) + "</p></div>")
