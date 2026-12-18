
---
title: Abgabe Übungsblatt 01
subtitle: Technische Informatik 2 Wintersemester 2025/26
author: Aaron Ofori-Antwi, Darian Langer, Urs Beckmann
group: C50
ctfteam: C 50
tutor: Joel Körper
bibliography: bibueb01.yaml
---

# Aufgabe 1

## a)
In einem Markdown-Dokument kann laut John Gruber eine Grafik mittels folgender Eingabe eingefügt werden:

```markdown
![Alt text](/path/to/img.jpg)
```

**Quelle:**  
Gruber, J. & Swartz, A. (2004): *Markdown: Syntax*.  
Online verfügbar unter: https://daringfireball.net/projects/markdown/syntax (letzter Zugriff am 22.10.2025)

**Begründung:**  
John Gruber und Aaron Swartz sind die ursprünglichen Entwickler von Markdown. Die angegebene Internetseite ist eine offizielle Dokumentation von Markdown, da sie auf John Grubers offiziellem Webblog veröffentlicht wurde. Dementsprechend kommen die Informationen direkt vom Entwickler, weshalb die Quelle sich hervorragend — sowohl in Form von Qualität als auch Seriösität — für die Beantwortung der Frage eignet.

## b)
In Unix gibt es verschiedene Arten von Umleitungen für Standardeingabe (stdin), Standardausgabe (stdout) und Standardfehlerausgabe (stderr). Diese sind:

- **Umlenkung der Eingabe**
  - mit `<` zum Auslesen aus einer Datei  
    *(normalerweise wird die Tastatur für die Eingabe benutzt)*

- **Umlenkung der Ausgabe**
  - mit `>` zum Überschreiben des Inhalts einer Datei
  - mit `>>` zum Anhängen an den Inhalt einer Datei  
    *(normalerweise wird das Terminal als Ausgabefenster genutzt)*

- **Umlenkung der Fehlerausgabe**
  - mit `2>` zum Umleiten in eine Datei

**Quellen:**  
Bergmann, O. & Borman, U. (2025): "Das Unix-Dateisystem aus Nutzersicht".  
Vorlesung Technische Informatik 2, Datei `ti2-02.pdf`, verfügbar auf Stud.IP unter:  
https://elearning.uni-bremen.de/sendfile.php?force_download=1&type=0&file_id=e9fa9e7e4bb1c2d0404529666a78a291&file_name=ti2-02.pdf (letzter Zugriff am 28.10.2025)

**Begründung:**  
Wir halten diese Quelle für geeignet, da sie direkt zum Lehren in der Universität Bremen genutzt wird und somit eine akademische Qualität vorweist.

## c)
Laut der Analyse von StatCounter nimmt Android mit circa 43,32 % den größten Anteil der weltweit verwendeten Betriebssysteme ein. Auch wenn Android technisch gesehen auf dem Linux-Kernel basiert, werden Linux und Android auf StatCounter dennoch als unterschiedliche Betriebssysteme aufgeschlüsselt.

**Quellen:**  
StatCounter (2025): *Operating System Market Share Worldwide*.  
Online verfügbar unter: https://gs.statcounter.com/os-market-share#monthly-202507-202507-bar (letzter Zugriff am 24.10.2025)

StatCounter (2025): *About StatCounter*.  
Online verfügbar unter: https://gs.statcounter.com/about (letzter Zugriff am 24.10.2025)

**Begründung:**  
StatCounter ist eine weitverbreitete Internetseite, die verschiedenste Arten von Onlinestatistiken bereitstellt. Die Daten werden laut StatCounter mit folgender Methodik gesammelt:

> "Stats are based on aggregate data collected by Statcounter on a sample exceeding 5 billion pageviews per month collected from across the Statcounter network of more than 1.5 million websites." (StatCounter, 2025)

Zusätzlich gibt es nach 45 Tagen eine Qualitätserhaltungskontrolle (StatCounter, 2025), weshalb wir diese Quelle als seriös und brauchbar eingeschätzt und genutzt haben.


# Aufgabe 3

**Intro**  
Diese Challenge war ziemlich simpel und selbsterklärend. Das Einzige, was man für diese Challenge machen musste, war die Aufgabe zu starten und danach als Webpage zu öffnen. Danach wurde einem die Flagge automatisch angezeigt.

![](Screenshots/Intro-Flagge.png)

**SSH**  
Für diese Challenge musste man als Erstes das Terminal öffnen. Danach musste man den Befehl

```bash
ssh -p <Port> <Login-Name>@<Host-IP-Adresse>
```

eingeben. Den Port und die Host-IP-Adresse konnte man in *Instance Info* finden; Login-Name und Passwort wurden ebenfalls in der Aufgabe vorgegeben. Danach musste man nur noch die Flagge in der Datei `flag.txt` auslesen. Dies konnte man mit folgendem Befehl tun:

```bash
cat flag.txt
```

![](Screenshots/SSH-Flag.png)

# Aufgabe 4

**Flagge Zeigen 1**  
![](Screenshots/Flagge-Zeigen-01.png)

**Flagge Zeigen 2**  
![](Screenshots/Flagge-Zeigen-02.png)

**Flagge Zeigen 3**  
![](Screenshots/Flagge-Zeigen-03.png)

**Flagge Zeigen 4**  
![](Screenshots/Flagge-Zeigen-04.png)

**Flagge Zeigen 5**  
![](Screenshots/Flagge-Zeigen-05.png)

**Flagge Finden 1**  
![](Screenshots/Flagge-Finden-01.png)

**Flagge Finden 2**  
![](Screenshots/Flagge-Finden-02.png)

**Kopieren**  
![](Screenshots/Kopieren.png)

# Aufgabe 5

**Vorgehensweise**  
Wir haben zur Lösung der Aufgabe damit begonnen, den vorgegebenen Dateibaum zu analysieren und ihn Schritt für Schritt durch die Angabe aller Dateipfade nachzubilden. Anschließend überprüften wir, ob beide Strukturen vollständig identisch sind. Danach haben wir die vorgegebenen Operationen, die ausgeführt wurden, sowie ihre Wirkung auf das Dateisystem schrittweise nachvollzogen und überlegt, inwiefern sie den Dateibaum beeinflussen. Wenn dies der Fall war, haben wir das entsprechende Kommando ergänzt. Dieses Vorgehen wiederholten wir, bis alle Operationen abgearbeitet waren. Daraufhin wurde uns die Flag ohne weitere Komplikationen angezeigt.

**Quelle**  
Bergmann, O. & Borman, U. (2025): "Das Unix-Dateisystem aus Nutzersicht".  
Vorlesung Technische Informatik 2, Datei `ti2-02.pdf`, verfügbar auf Stud.IP unter:  
https://elearning.uni-bremen.de/sendfile.php?force_download=1&type=0&file_id=e9fa9e7e4bb1c2d0404529666a78a291&file_name=ti2-02.pdf (letzter Zugriff am 28.10.2025)

**Screenshot des Dateibaumes**  
![](Screenshots/Loesung-Dateibaum.png)

**Screenshot der durchgeführten Kommandos**  
![](Screenshots/Loesung-Kommandos.png)

**Screenshot der Flag**  
![](Screenshots/Dateisystem-Flagge.png)
