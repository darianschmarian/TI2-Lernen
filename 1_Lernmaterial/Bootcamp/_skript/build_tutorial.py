"""Zeichen-Tutorials: jede Skizze Schritt für Schritt aufgebaut -> Lernplan/pdf/Bootcamp_Zeichentutorials.pdf"""
import math, subprocess
from build_bootcamp import CHROME, CSS2, box, arr, T, L, TMP

NEW = "#c05621"  # Farbe für das, was in diesem Schritt neu dazukommt


def svg(w, h, body, x0=0):
    return (f'<svg width="100%" viewBox="{x0} 0 {w} {h}"><defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">'
            f'<path d="M0,0 L8,4 L0,8z" fill="#333"/></marker></defs>{body}</svg>')


def place(x, y, marks=0, lab="", lx=0, ly=0, hl=False, r=18):
    c = NEW if hl else "#2b6cb0"
    s = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{c}" stroke-width="{3 if hl else 1.5}"/>'
    if marks == 1:
        s += f'<circle cx="{x}" cy="{y}" r="5" fill="#222"/>'
    elif marks:
        s += T(x, y + 5, str(marks), s=14, w="bold")
    if lab:
        s += T(x + lx, y + ly, lab, "middle", 12, c)
    return s


def trans(x, y, lab="", side=1, hl=False, act=None):
    fill = NEW if hl else ("#38a169" if act is True else "#c53030" if act is False else "#333")
    s = f'<rect x="{x-35}" y="{y-5}" width="70" height="10" fill="{fill}"/>'
    if lab:
        s += T(x + side * 42, y + 5, lab, "start" if side > 0 else "end", 12, fill)
    return s


def a(x1, y1, x2, y2, hl=False):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{NEW if hl else "#333"}" stroke-width="{2.5 if hl else 1.3}" marker-end="url(#a)"/>'


def curve(d, hl=False):
    return f'<path d="{d}" fill="none" stroke="{NEW if hl else "#333"}" stroke-width="{2.5 if hl else 1.3}" marker-end="url(#a)"/>'


# ---------- Tutorial 1: Petrinetz kritischer Abschnitt ----------
def petri_ka(step):
    m = dict(a1=1, k1=0, a2=1, k2=0, f=1)
    if step == 8:
        m.update(a1=0, k1=1, f=0)
    b = ""
    b += place(90, 40, m["a1"], "außerhalb", 0, -26, step == 1)
    if step >= 2:
        b += trans(90, 100, "lock1", -1, step == 2) + a(90, 58, 90, 94, step == 2)
        b += place(90, 160, m["k1"], "im k.A.", 50, 5, step == 2) + a(90, 106, 90, 140, step == 2)
    if step >= 3:
        b += trans(90, 230, "unlock1", -1, step == 3) + a(90, 178, 90, 224, step == 3)
        b += curve("M55,232 C-45,232 -45,40 70,40", step == 3)
    if step >= 4:
        h = step == 4
        b += place(410, 40, m["a2"], "außerhalb", 0, -26, h) + trans(410, 100, "lock2", 1, h, False if step == 8 else None)
        b += place(410, 160, m["k2"], "im k.A.", -50, 5, h) + trans(410, 230, "unlock2", 1, h)
        b += a(410, 58, 410, 94, h) + a(410, 106, 410, 140, h) + a(410, 178, 410, 224, h)
        b += curve("M445,232 C545,232 545,40 430,40", h)
    if step >= 5:
        b += place(250, 130, m["f"], "frei", 0, 40, step == 5, 20)
    if step >= 6:
        b += a(232, 122, 126, 102, step == 6) + a(268, 122, 374, 102, step == 6)
    if step >= 7:
        b += a(126, 228, 236, 146, step == 7) + a(374, 228, 264, 146, step == 7)
    return svg(640, 270, b, -70)


T1 = ("Petrinetz: kritischer Abschnitt (kam in der Prüfung dran)", petri_ka, [
    "Prozess 1 links: eine **Stelle** (Kreis) „außerhalb des kritischen Abschnitts“ mit **einer Marke** (Punkt). Die Marke zeigt: hier ist der Prozess gerade.",
    "Darunter die **Transition** lock1 (Balken) und die Stelle „im k.A.“. Kanten immer nur Stelle → Transition → Stelle.",
    "Transition unlock1 und eine **Rückkante** nach oben: Der Prozess läuft im Kreis, immer wieder rein und raus.",
    "Prozess 2 rechts genauso, spiegelbildlich. Noch können beide gleichzeitig hinein, nichts verbindet sie.",
    "In die Mitte die Stelle **frei** mit **genau einer Marke**. Sie ist das Lock (bzw. ein Semaphor mit 1).",
    "Kanten frei → lock1 und frei → lock2: Jedes lock braucht jetzt **zwei** Marken, eine vom eigenen Prozess und die aus frei.",
    "Kanten unlock1 → frei und unlock2 → frei: Wer rausgeht, legt die Marke zurück. Fertig ist das Netz.",
    "**Erklären durch Schalten:** lock1 hat geschaltet, die Marke aus frei ist weg. lock2 (rot) ist **nicht aktiviert**, weil frei leer ist. Erst unlock1 legt sie zurück. Invariante: k.A.1 + k.A.2 + frei = 1, also nie beide drin.",
])


# ---------- Tutorial 2: Petrinetz Erzeuger/Verbraucher ----------
def petri_ev(step):
    b = place(90, 40, 1, "bereit zu erzeugen", 0, -26, step == 1) + trans(90, 100, "erzeugen", -1, step == 1) + a(90, 58, 90, 94, step == 1)
    b += place(90, 160, 0, "", 0, 0, step == 1) + a(90, 106, 90, 140, step == 1) + trans(90, 230, "ablegen", -1, step == 1)
    b += a(90, 178, 90, 224, step == 1) + curve("M55,232 C-45,232 -45,40 70,40", step == 1)
    if step >= 2:
        h = step == 2
        b += place(410, 40, 1, "bereit zu entnehmen", 0, -26, h) + trans(410, 100, "entnehmen", 1, h) + a(410, 58, 410, 94, h)
        b += place(410, 160, 0, "", 0, 0, h) + a(410, 106, 410, 140, h) + trans(410, 230, "verbrauchen", 1, h)
        b += a(410, 178, 410, 224, h) + curve("M445,232 C545,232 545,40 430,40", h)
    if step >= 3:
        b += place(250, 100, 0, "belegt (0)", 0, -28, step == 3, 20) + a(126, 228, 232, 110, step == 3) + a(268, 98, 374, 98, step == 3)
    if step >= 4:
        b += place(250, 200, "N", "frei (N)", 0, 40, step == 4, 20) + a(232, 206, 126, 230, step == 4) + a(374, 106, 266, 192, step == 4)
    return svg(640, 270, b, -70)


T2 = ("Petrinetz: Erzeuger/Verbraucher mit beschränktem Puffer", petri_ev, [
    "Erzeuger links als Kreislauf: erzeugen → ablegen → zurück. Eine Marke = der Erzeuger.",
    "Verbraucher rechts genauso: entnehmen → verbrauchen → zurück.",
    "Stelle **belegt** mit **0 Marken** in die Mitte: ablegen legt eine Marke hinein, entnehmen braucht eine. Leerer Puffer → entnehmen nicht aktiviert = **Verbraucher wartet** (wie Semaphor voll(0)).",
    "Stelle **frei** mit **N Marken**: ablegen braucht eine, entnehmen legt eine zurück. Voller Puffer → frei leer → **Erzeuger wartet** (wie leer(N)). Merksatz: Stelle = Semaphor, Eingangskante = P(), Ausgangskante = V().",
])


# ---------- Tutorial 3: Prozesszustände ----------
def states(step):
    b = box(30, 120, 120, 40, "bereit", "#ebf8ff") + box(330, 120, 120, 40, "laufend", "#c6f6d5") + box(180, 250, 120, 40, "blockiert", "#fed7d7")
    if step == 1:
        b = b.replace('stroke="#2b6cb0"', f'stroke="{NEW}" stroke-width="3"')
    if step >= 2:
        b += curve("M150,125 C220,95 260,95 328,125", step == 2) + T(240, 92, "Scheduler wählt aus", s=11, c=NEW if step == 2 else "#222")
    if step >= 3:
        b += curve("M330,155 C260,185 220,185 152,155", step == 3) + T(240, 192, "Zeitscheibe abgelaufen", s=11, c=NEW if step == 3 else "#222")
    if step >= 4:
        b += a(390, 162, 302, 255, step == 4) + T(400, 220, "wartet auf E/A", "start", 11, NEW if step == 4 else "#222")
    if step >= 5:
        b += a(178, 262, 90, 163, step == 5) + T(138, 232, "wakeup (Ereignis)", "end", 11, NEW if step == 5 else "#222")
    if step >= 6:
        h = step == 6
        b += box(30, 20, 120, 34, "neu", "#f7fafc") + a(90, 55, 90, 118, h) + T(98, 92, "fork", "start", 11)
        b += box(330, 20, 120, 34, "Zombie", "#edf2f7") + a(390, 118, 390, 56, h) + T(398, 92, "exit", "start", 11)
    if step >= 7:
        b += '<line x1="300" y1="250" x2="360" y2="165" stroke="#c53030" stroke-dasharray="5"/>' + T(345, 255, "✗ nie direkt!", "start", 12, "#c53030", "bold")
    return svg(480, 300, b)


T3 = ("Prozesszustände mit Übergängen", states, [
    "Drei Kästen im Dreieck: **bereit** links, **laufend** rechts, **blockiert** unten. Das sind die drei Kernzustände.",
    "Pfeil bereit → laufend, beschriften: **Scheduler wählt aus** (höchste Priorität).",
    "Pfeil laufend → bereit: **Zeitscheibe abgelaufen** (Timer-Interrupt) oder höher priorisierter Prozess wird bereit.",
    "Pfeil laufend → blockiert: Prozess **wartet auf ein Ereignis** (E/A, sleep, Lock belegt).",
    "Pfeil blockiert → **bereit** (!): Ereignis tritt ein, **wakeup()**.",
    "Oben ergänzen: **neu** → bereit (fork) und laufend → **Zombie** (exit, bis der Vater wait() macht). Unix-Namen dazusagen: SIDL, SRUN, SSLEEP, SSTOP, SZOMB.",
    "Kontrolle: Es gibt **keinen** Pfeil blockiert → laufend. Das sagen, wenn du zeichnest, Bergmann fragt genau danach.",
])


# ---------- Tutorial 4: Paging-Adressumsetzung ----------
def paging(step):
    b = ""
    if step >= 1:
        if step == 1:
            b += box(20, 30, 180, 40, "5000", "#fff")
        else:
            b += box(20, 30, 90, 40, "Page 4", "#fefcbf") + box(110, 30, 90, 40, "Off 904", "#c6f6d5")
        b += T(110, 20, "virtuelle Adresse", s=12)
        if step == 2:
            b += T(20, 92, "5000 div 1024 = 4", "start", 12, NEW) + T(20, 110, "5000 mod 1024 = 904", "start", 12, NEW)
    if step >= 3:
        rows = ["7", "–", "5", "0", "2", "–"]
        b += "".join(box(250, 20 + i * 28, 120, 28, f"[{i}] → {f}", "#fefcbf" if i == 4 and step >= 4 else "#fff") for i, f in enumerate(rows))
        b += T(310, 200, "Seitentabelle (Index = Page-Nr.)", s=11, c=NEW if step == 3 else "#222")
    if step >= 4:
        b += a(65, 72, 248, 132, step == 4) + T(130, 125, "Index 4", s=11, c=NEW if step == 4 else "#222")
    if step >= 5:
        b += box(420, 110, 70, 40, "Frame 2", "#fefcbf") + box(490, 110, 80, 40, "Off 904", "#c6f6d5") + a(370, 132, 418, 130, step == 5)
        b += T(495, 100, "physische Adresse", s=12)
    if step >= 6:
        b += curve("M155,30 C155,0 530,0 530,108", step == 6) + T(345, 12, "Offset unverändert", s=11, c=NEW if step == 6 else "#38a169")
        b += T(495, 175, "= 2·1024 + 904 = 2952", s=12, c=NEW if step == 6 else "#222", w="bold")
    if step >= 7:
        b += T(310, 225, "Eintrag „–“ (Present = 0) → Page Fault!", s=12, c="#c53030", w="bold")
    return svg(590, 235, b)


T4 = ("Paging: Adressumsetzung (Seitengröße 1024)", paging, [
    "Virtuelle Adresse hinschreiben, hier 5000.",
    "Teilen in **Page-Nummer** und **Offset**: Page-Nr. = Adresse div Seitengröße, Offset = Adresse mod Seitengröße. (Binär: die unteren Bits sind der Offset, bei 4 KiB die unteren 12.)",
    "Seitentabelle des Prozesses zeichnen. **Der Index ist die Page-Nummer**, der Inhalt die **Page-Frame-Nummer** (dazu Present-, R-, M-Bit).",
    "Mit der Page-Nummer in die Tabelle: Eintrag 4 → Page Frame 2. (Vorher würde die MMU im **TLB** nachsehen.)",
    "Physische Adresse = **Page-Frame-Nummer | Offset**.",
    "Der **Offset bleibt unverändert**, weil Page und Page Frame gleich groß sind. Physisch: 2 · 1024 + 904 = 2952.",
    "Bonus fürs Gespräch: Steht im Eintrag nichts (Present = 0), löst die MMU einen **Page Fault** aus.",
])


# ---------- Tutorial 5: Clock-Hand ----------
def clock(step):
    names = ["A", "B", "C", "D", "E", "F"]
    R = [1, 0, 1, 1, 0, 1]
    free = set()
    hand = 0
    if step >= 4:
        R[0] = 0; hand = 1
    if step >= 5:
        free = {1}; hand = 2
    b, cx, cy, r = "", 150, 140, 95
    for i in range(6):
        ang = -math.pi / 2 + i * 2 * math.pi / 6
        x, y = cx + r * math.cos(ang), cy + r * math.sin(ang)
        hl = (step == 4 and i == 0) or (step == 5 and i == 1)
        fill = "#edf2f7" if i in free else ("#c6f6d5" if R[i] else "#fed7d7")
        b += f'<rect x="{x-34}" y="{y-20}" width="68" height="40" rx="6" fill="{fill}" stroke="{NEW if hl else "#2b6cb0"}" stroke-width="{3 if hl else 1}"/>'
        b += T(x, y - 3, f"Frame {i}", s=10) + T(x, y + 12, f"{names[i]} R={R[i]}" + (" frei" if i in free else ""), s=11, w="bold")
    if step >= 2:
        ang = -math.pi / 2 + hand * 2 * math.pi / 6
        hx, hy = cx + 55 * math.cos(ang), cy + 55 * math.sin(ang)
        b += f'<line x1="{cx}" y1="{cy}" x2="{hx}" y2="{hy}" stroke="{NEW}" stroke-width="4"/><circle cx="{hx}" cy="{hy}" r="6" fill="{NEW}"/><circle cx="{cx}" cy="{cy}" r="4"/>'
    if step >= 3:
        b += T(300, 210, "R=1 → R:=0, weiter", "start", 12, NEW if step == 3 else "#222", "bold") + T(300, 228, "R=0 → Frame frei vermerken", "start", 12, NEW if step == 3 else "#222", "bold")
    if step >= 6:
        b += T(300, 60, "B wird wieder benutzt, Frame 1", "start", 12, NEW) + T(300, 78, "noch nicht neu vergeben", "start", 12, NEW)
        b += T(300, 96, "→ RECLAIM, kein Plattenzugriff", "start", 12, NEW, "bold")
    if step >= 7:
        ang = -math.pi / 2 + (hand - 2) * 2 * math.pi / 6
        hx, hy = cx + 55 * math.cos(ang), cy + 55 * math.sin(ang)
        b += f'<line x1="{cx}" y1="{cy}" x2="{hx}" y2="{hy}" stroke="#2b6cb0" stroke-width="4" stroke-dasharray="6"/>'
        b += T(300, 170, "2. Zeiger: vorderer löscht R,", "start", 12, NEW) + T(300, 188, "hinterer gibt frei, wenn R noch 0", "start", 12, NEW)
    return svg(520, 265, b)


T5 = ("Clock-Hand-Algorithmus durchspielen", clock, [
    "Page Frames als **Kreis** (Ziffernblatt), in jeden die Seite und ihr **R-Bit** (1 = kürzlich benutzt).",
    "Einen **Zeiger** einzeichnen, er steht auf Frame 0.",
    "Regel daneben schreiben: **R = 1 → R := 0, weiter. R = 0 → Frame als frei vermerken.**",
    "Frame 0 (A) hat R = 1 → **R auf 0 setzen** (zweite Chance), Zeiger geht weiter.",
    "Frame 1 (B) hat R = 0 → Frame wird **als frei vermerkt** (Freiliste). **B bleibt drin!** Zeiger weiter.",
    "Wird B jetzt wieder gebraucht, bevor Frame 1 neu vergeben ist → **Reclaim**. Dazusagen: die Uhr läuft auch ohne Page Fault (Page-Dämon) → Freispeicherreserve.",
    "Für großen Speicher: **zweiter Zeiger** im festen Abstand. Vorderer löscht R, hinterer gibt frei, wenn R noch 0. Umlauf zu langsam → keine Auswahl, zu schnell → unnötig verdrängt.",
])


# ---------- Tutorial 6: Erzeuger/Verbraucher auf dem Zettel ----------
def ev(step):
    b = box(10, 70, 110, 40, "Erzeuger", "#c6f6d5") + box(470, 70, 110, 40, "Verbraucher", "#bee3f8")
    if step >= 2:
        for i in range(5):
            b += f'<rect x="{170+i*50}" y="70" width="50" height="40" fill="{"#fefcbf" if i < 2 else "#fff"}" stroke="{NEW if step == 2 else "#2b6cb0"}"/>'
        b += a(120, 90, 168, 90, step == 2) + a(420, 90, 468, 90, step == 2) + T(295, 60, "Puffer, N Plätze", s=12)
    if step >= 3:
        b += T(295, 135, "int count = 2", s=13, c=NEW if step == 3 else "#222", w="bold")
    if step >= 4:
        b += f'<rect x="155" y="40" width="280" height="110" rx="8" fill="none" stroke="{NEW if step == 4 else "#805ad5"}" stroke-width="2" stroke-dasharray="6"/>'
        b += T(295, 168, "Mutex m: Puffer + count = kritischer Abschnitt", s=12, c=NEW if step == 4 else "#805ad5")
    if step >= 5:
        b += T(525, 140, "wartet, wenn", s=11, c=NEW if step == 5 else "#222") + T(525, 154, "count == 0", s=11, c=NEW if step == 5 else "#222", w="bold")
        b += T(65, 140, "wartet, wenn", s=11, c=NEW if step == 5 else "#222") + T(65, 154, "count == N", s=11, c=NEW if step == 5 else "#222", w="bold")
    if step >= 6:
        b += curve("M80,68 C120,10 470,10 515,68", step == 6) + T(295, 22, "nichtLeer.signal()", s=11, c=NEW if step == 6 else "#222")
        b += curve("M575,112 C575,235 15,235 15,114", step == 6) + T(295, 218, "nichtVoll.signal()", s=11, c=NEW if step == 6 else "#222")
    return svg(590, 240, b)


T6 = ("Erzeuger/Verbraucher auf dem Zettel lösen", ev, [
    "Der Prüfer schreibt zwei Prozesse hin: **Erzeuger** links, **Verbraucher** rechts.",
    "Dazwischen den **Puffer** mit N Plätzen. Erzeuger legt ab, Verbraucher entnimmt.",
    "Den gemeinsamen **Zähler count** hinschreiben. Sagen: count++ ist LOAD/ADD/STORE, also gefährlich.",
    "**Mutex** um Puffer und count zeichnen: mehrseitige Synchronisation, nur einer gleichzeitig im kritischen Abschnitt.",
    "Die zwei Wartebedingungen: Verbraucher wartet bei **count == 0**, Erzeuger bei **count == N**. Das ist die einseitige Synchronisation.",
    "Wer wen weckt: Erzeuger macht nach dem Ablegen **nichtLeer.signal()**, Verbraucher nach dem Entnehmen **nichtVoll.signal()**. Jetzt den Code aus Heft 2, B3 dazuschreiben (while statt if, wait(m) gibt den Mutex frei).",
])

TUTS = [T3, T4, T5, T6, T1, T2]


def build():
    html = ['<h1>Bootcamp: Zeichen-Tutorials</h1><p>Jede Skizze Schritt für Schritt. <b style="color:#c05621">Orange</b> ist immer das, was im Schritt neu dazukommt. '
            'Erst mitzeichnen, dann das Ganze <b>ohne Vorlage</b> und dabei laut erklären, als säße Bergmann gegenüber. Ziel: jede Skizze in unter 2 Minuten.</p>']
    for n, (title, f, steps) in enumerate(TUTS, 1):
        html.append(f'<h2>{n}. {title}</h2><div class="grid">')
        for k, txt in enumerate(steps, 1):
            import markdown
            html.append(f'<div class="step"><div class="sn">Schritt {k}</div>{f(k)}<div class="st">{markdown.markdown(txt)}</div></div>')
        html.append("</div>")
        from pruefungsantworten import PA, box_html
        if ("TUT", n) in PA:
            html.append(box_html(PA[("TUT", n)]))
    css = CSS2 + """.grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.step{border:1px solid #cbd5e1;border-radius:6px;padding:6px;page-break-inside:avoid;break-inside:avoid}
.sn{font-weight:700;color:#c05621}.st p{margin:4px 0;font-size:9.5pt} svg text{font-family:Segoe UI,Arial}"""
    f = TMP / "Bootcamp_Zeichentutorials.html"
    f.write_text(f'<!DOCTYPE html><html lang="de"><meta charset="utf-8"><style>{css}</style>{"".join(html)}</html>', encoding="utf-8")
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={L / 'pdf' / 'Bootcamp_Zeichentutorials.pdf'}", f.as_uri()], check=True, capture_output=True)
    print("PDF Zeichentutorials")


if __name__ == "__main__":
    build()
