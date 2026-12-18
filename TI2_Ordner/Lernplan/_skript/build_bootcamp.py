"""Bootcamp-PDFs: Lernplan/Bootcamp_Tag*.md -> HTML mit SVG-Skizzen ({{FIG:NAME}}) -> PDF (Chrome headless).
Aufruf: python build_bootcamp.py   (baut alle Bootcamp_Tag*.md)"""
import sys, re, pathlib, subprocess
sys.path.insert(0, r"C:\Users\darian\Documents\InformatikBachelor\ws2627\TI2\Podcast\_skript")
import markdown
from build_pdfs import CSS, CHROME, fix_lists, box, arr, fig, STATES, PAGING, PETRI, URL

L = pathlib.Path(__file__).resolve().parent.parent
TMP = L / "_skript" / "html"
CSS2 = CSS + """
.q{background:#ebf8ff;border-left:4px solid #2b6cb0;padding:4px 10px;margin:10px 0 2px 0;font-weight:600;page-break-after:avoid}
h2{page-break-before:always} h2:first-of-type{page-break-before:avoid}
.pa{border:2px solid #38a169;background:#f0fff4;border-radius:6px;padding:6px 12px;margin:16px 0 4px 0;page-break-inside:avoid}
.pat{font-weight:700;color:#276749;margin-bottom:2px} .pa p{margin:2px 0;font-size:10.5pt;line-height:1.5}
"""


def T(x, y, t, a="middle", s=12, c="#222", w="normal"):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{s}" fill="{c}" font-weight="{w}">{t}</text>'


# --- Scheduler / Zeitscheiben ---
def sched():
    seq = [("A", 0, 100), ("B", 100, 200), ("C", 200, 260), ("A", 300, 400), ("B", 400, 500)]
    col = {"A": "#c6f6d5", "B": "#bee3f8", "C": "#fefcbf"}
    b = "".join(f'<rect x="{60+x0*1.2}" y="40" width="{(x1-x0)*1.2}" height="34" fill="{col[p]}" stroke="#2b6cb0"/>' + T(60+(x0+x1)*0.6, 62, p, s=14, w="bold") for p, x0, x1 in seq)
    b += '<rect x="372" y="40" width="48" height="34" fill="#fff5f5" stroke="#c53030" stroke-dasharray="3"/>' + T(396, 62, "Kern", s=10)
    b += "".join(arr(60+t*1.2, 100, 60+t*1.2, 78) + T(60+t*1.2, 114, "Timer-IRQ", s=10, c="#c53030") for t in (100, 200, 400))
    b += T(312, 130, "C ruft read() auf → blockiert (wartet auf I/O), Scheduler wählt sofort den nächsten", s=11, c="#555")
    b += arr(60, 88, 670, 88) + T(670, 100, "Zeit", "end", 11) + T(60, 30, "eine CPU, drei bereite Prozesse A, B, C, Zeitscheibe z. B. 100 ms", "start", 12)
    return fig("Zeitscheiben: der Scheduler verteilt die CPU", 690, 140, b)


SCHED = sched()

# --- Platte vs. SSD ---
HDD_SSD = fig("Festplatte vs. SSD", 710, 230,
    '<circle cx="140" cy="120" r="90" fill="#edf2f7" stroke="#2b6cb0"/><circle cx="140" cy="120" r="60" fill="none" stroke="#a0aec0" stroke-dasharray="4"/>'
    '<circle cx="140" cy="120" r="30" fill="none" stroke="#a0aec0" stroke-dasharray="4"/><circle cx="140" cy="120" r="6" fill="#333"/>'
    '<line x1="140" y1="120" x2="240" y2="70" stroke="#a0aec0"/><line x1="140" y1="120" x2="215" y2="185" stroke="#a0aec0"/>'
    '<rect x="250" y="150" width="14" height="60" fill="#718096"/><line x1="257" y1="155" x2="185" y2="95" stroke="#c05621" stroke-width="5"/>'
    + T(200, 88, "Sektor", s=10) + T(140, 22, "Platte: Spuren (Kreise), Sektoren", s=11)
    + T(300, 140, "Arm muss", "start", 11, "#c05621") + T(300, 154, "positionieren", "start", 11, "#c05621")
    + T(140, 226, "Zeit = Positionieren + Rotation + Übertragung", s=11, w="bold")
    + "".join(f'<rect x="{420+(i%4)*60}" y="{40+(i//4)*45}" width="54" height="38" rx="3" fill="{c}" stroke="#2b6cb0"/>'
              for i, c in enumerate(["#c6f6d5", "#c6f6d5", "#fff", "#fed7d7", "#c6f6d5", "#fff", "#fff", "#fff", "#fed7d7", "#c6f6d5", "#c6f6d5", "#fff"]))
    + T(540, 30, "SSD: Flash, Pages in Erase-Blöcken", s=11)
    + '<rect x="414" y="34" width="246" height="50" fill="none" stroke="#c05621" stroke-dasharray="5"/>' + T(668, 64, "Block", "start", 10, "#c05621")
    + T(540, 190, "grün = gültig · weiß = leer · rot = veraltet", s=10, c="#555")
    + T(540, 210, "keine Mechanik → wahlfreier Zugriff schnell", s=11, w="bold")
    + T(540, 226, "aber: nur leere Pages schreiben, nur blockweise löschen", s=11))

# --- Page-Fault-Ablauf ---
def pf():
    steps = ["1. Zugriff", "2. MMU: Present=0", "3. Trap in Kern", "4. gültig?", "5. Frame frei?", "6. Seite laden", "7. Present=1", "8. Befehl neu"]
    b = ""
    for i, s in enumerate(steps):
        x, y = 10 + (i % 4) * 170, 20 + (i // 4) * 110
        b += box(x, y, 150, 40, s, "#fffaf0" if i in (2, 3, 4, 5) else "#ebf8ff")
        if i % 4 != 3:
            b += arr(x + 150, y + 20, x + 168, y + 20)
    b += '<path d="M595,62 L595,92 L85,92 L85,128" fill="none" stroke="#333" marker-end="url(#a)"/>' + T(580, 84, "ja", "end", 11)
    b += T(680, 78, "nein → SIGSEGV", "end", 11, "#c53030")
    b += T(90, 182, "nein → Seite verdrängen (dirty? erst zurückschreiben)", "start", 11, "#c05621")
    b += T(90, 198, "während des Ladens schläft der Prozess (blockiert)", "start", 11, "#555")
    return fig("Ablauf eines Page Faults", 690, 205, b)


PFFLOW = pf()

# --- Clock-Hand ---
def clock():
    import math
    frames = [("P3", 1), ("P7", 0), ("P1", 1), ("P5", 1), ("P2", 0), ("P9", 1), ("P4", 0), ("P6", 1)]
    b, cx, cy, r = "", 170, 140, 100
    for i, (p, rb) in enumerate(frames):
        a = -math.pi / 2 + i * 2 * math.pi / 8
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        b += f'<rect x="{x-34}" y="{y-18}" width="68" height="36" rx="6" fill="{"#c6f6d5" if rb else "#fed7d7"}" stroke="#2b6cb0"/>'
        b += T(x, y - 2, f"Frame {i}", s=10) + T(x, y + 12, f"{p} R={rb}", s=11, w="bold")
    b += f'<line x1="{cx}" y1="{cy}" x2="{cx+48}" y2="{cy-48}" stroke="#c05621" stroke-width="4"/><circle cx="{cx+48}" cy="{cy-48}" r="6" fill="#c05621"/><circle cx="{cx}" cy="{cy}" r="5"/>'
    b += T(cx, cy + 22, "Zeiger", s=11, c="#c05621")
    tx = 330
    for j, t in enumerate(["Zeiger steht auf Frame 1 (P7, R=0):",
                           "• R=1 → R auf 0 setzen, weitergehen (zweite Chance)",
                           "• R=0 → Page Frame als FREI vermerken (Freiliste).",
                           "   Inhalt bleibt drin! Wird P7 wieder benutzt, bevor der",
                           "   Frame neu vergeben ist → Reclaim, kein Plattenzugriff",
                           "• Uhr läuft auch ohne Page Fault (Page-Dämon)",
                           "   → Freispeicherreserve, Page Faults schneller",
                           "• 2. Zeiger (Two-Handed): vorderer löscht R,",
                           "   hinterer (fester Abstand) gibt frei, wenn R noch 0"]):
        b += T(tx + (14 if t.startswith("   ") else 0), 40 + j * 22, t.strip(), "start", 12, "#222", "bold" if j == 0 else "normal")
    return fig("Clock-Hand: Page Frames im Kreis", 690, 270, b)


CLOCK = clock()

# --- Race Condition count++ ---
def race():
    rows = [("A", "LOAD count → Reg (5)", "5"), ("A", "ADD Reg+1 (6)", "5"), ("", "– Timer-IRQ: Umschaltung –", "5"),
            ("B", "LOAD count → Reg (5)", "5"), ("B", "ADD Reg+1 (6)", "5"), ("B", "STORE Reg → count", "6"),
            ("", "– Umschaltung –", "6"), ("A", "STORE Reg → count", "6 ✗")]
    b = T(150, 20, "Thread A", s=13, w="bold") + T(430, 20, "Thread B", s=13, w="bold") + T(620, 20, "count", s=13, w="bold")
    for i, (t, s, v) in enumerate(rows):
        y = 44 + i * 24
        if t == "A":
            b += box(40, y - 16, 220, 22, s, "#c6f6d5")
        elif t == "B":
            b += box(320, y - 16, 220, 22, s, "#bee3f8")
        else:
            b += T(290, y, s, s=11, c="#c53030")
        b += T(620, y, v, s=12, c="#c53030" if "✗" in v else "#222", w="bold" if "✗" in v else "normal")
    b += T(340, 250, "Zweimal count++ ausgeführt, aber nur +1: B's Ergebnis wird überschrieben (lost update).", s=12, c="#c53030")
    return fig("Race Condition: count++ = LOAD, ADD, STORE", 690, 262, b)


RACE = race()

# --- Mutex ---
MUTEX = fig("Was ein Mutex tut", 690, 215,
    box(20, 30, 150, 44, "Thread A", "#c6f6d5") + T(95, 92, "hat lock() bekommen", s=11)
    + box(260, 20, 170, 120, "", "#fffaf0") + T(345, 42, "kritischer Abschnitt", s=12, w="bold") + T(345, 66, "count++", s=12)
    + T(345, 88, "Puffer ändern", s=12) + T(345, 125, "höchstens EINER drin", s=11, c="#c05621")
    + arr(170, 52, 258, 52, "lock()") + box(500, 30, 170, 40, "Mutex: BELEGT", "#fed7d7")
    + box(500, 100, 80, 34, "B", "#bee3f8") + box(590, 100, 80, 34, "C", "#bee3f8") + T(585, 155, "Warteschlange: B und C", s=11)
    + T(585, 170, "schlafen (blockierend)", s=11) + arr(540, 98, 540, 72)
    + T(345, 188, "unlock(): Mutex wird frei → ein Wartender wird geweckt und bekommt ihn.", s=11) + T(345, 204, "lock(): Prüfen und Belegen in EINEM unteilbaren Schritt (exchange).", s=11, w="bold"))

# --- Erzeuger/Verbraucher ---
def ev():
    b = box(10, 60, 120, 44, "Erzeuger", "#c6f6d5") + box(560, 60, 120, 44, "Verbraucher", "#bee3f8")
    for i in range(6):
        b += f'<rect x="{200+i*50}" y="60" width="50" height="44" fill="{"#fefcbf" if i < 4 else "#fff"}" stroke="#2b6cb0"/>'
        if i < 4:
            b += T(225 + i * 50, 87, "x", s=13)
    b += arr(130, 82, 198, 82, "lege_ab") + arr(502, 82, 558, 82, "entnehme")
    b += T(350, 50, "Puffer, N = 6 Plätze, count = 4", s=12, w="bold")
    b += T(350, 130, "mehrseitig: Puffer + count nur einer gleichzeitig → Mutex", s=12)
    b += T(350, 150, "einseitig: Verbraucher wartet bei count == 0, Erzeuger bei count == N", s=12)
    b += T(350, 170, "→ Ereignisvariablen nichtLeer / nichtVoll  oder  Semaphore voll(0) / leer(N)", s=12, c="#2b6cb0")
    return fig("Erzeuger/Verbraucher mit beschränktem Puffer", 690, 185, b)


EV = ev()

# --- Petri Erzeuger/Verbraucher ---
def petri_ev():
    c = lambda x, y, t="": f'<circle cx="{x}" cy="{y}" r="16" fill="#fff" stroke="#2b6cb0"/>' + (T(x, y + 6, t, s=16) if t else "")
    tr = lambda x, y: f'<rect x="{x-35}" y="{y}" width="70" height="10" fill="#333"/>'
    b = c(100, 40, "•") + tr(100, 95) + c(100, 160) + tr(100, 215)
    b += c(580, 40, "•") + tr(580, 95) + c(580, 160) + tr(580, 215)
    b += f'<circle cx="340" cy="90" r="18" fill="#fefcbf" stroke="#b7791f"/>' + T(340, 96, "0", s=13)
    b += f'<circle cx="340" cy="190" r="18" fill="#fefcbf" stroke="#b7791f"/>' + T(340, 196, "N", s=13)
    b += T(340, 64, "Puffer belegt (0 Marken)", s=11) + T(340, 228, "Puffer frei (N Marken)", s=11)
    b += T(60, 92, "erzeugen", "end", 11) + T(60, 240, "ablegen", "end", 11)
    b += T(620, 92, "entnehmen", "start", 11) + T(620, 240, "verbrauchen", "start", 11)
    b += "".join(arr(x, a, x, bb) for x in (100, 580) for a, bb in ((56, 94), (106, 143), (176, 214)))
    b += '<path d="M65,220 C20,180 30,60 84,44" fill="none" stroke="#333" marker-end="url(#a)"/>'
    b += '<path d="M615,220 C660,180 650,60 596,44" fill="none" stroke="#333" marker-end="url(#a)"/>'
    b += arr(136, 220, 322, 96) + arr(358, 94, 544, 100) + arr(358, 190, 136, 212) + arr(544, 222, 358, 194)
    return fig("Petrinetz Erzeuger/Verbraucher (beschränkter Puffer)", 720, 250, b)


PETRI_EV = petri_ev()

# --- Sichere E-Mail ---
MAIL = fig("Sichere E-Mail (hybrid, wie S/MIME)", 690, 250,
    box(10, 20, 120, 40, "Alice", "#c6f6d5") + box(560, 20, 120, 40, "Bob", "#bee3f8")
    + box(170, 20, 170, 40, "Nachricht m", "#fff") + arr(130, 40, 168, 40)
    + box(170, 90, 170, 40, "zufälliger Schlüssel K", "#fefcbf") + box(380, 20, 160, 40, "AES_K(m)", "#fefcbf")
    + arr(340, 40, 378, 40, "symm.") + box(380, 90, 160, 40, "RSA_Bob-öff(K)", "#fed7d7") + arr(340, 110, 378, 110, "asymm.")
    + arr(540, 40, 558, 40) + arr(540, 110, 600, 62) + arr(300, 90, 400, 62) + arr(540, 175, 650, 62) + T(615, 140, "mitgeschickt", "start", 10, "#555")
    + box(170, 160, 370, 40, "Signatur = Hash(m) mit Alices PRIVATEM Schlüssel", "#e9d8fd")
    + T(345, 222, "Bob: K mit seinem privaten Schlüssel holen → m entschlüsseln (Vertraulichkeit)", s=11)
    + T(345, 240, "Hash selbst bilden, Signatur mit Alices öffentlichem Schlüssel prüfen (Integrität, Authentizität)", s=11))

FIGS = dict(STATES=STATES, PAGING=PAGING, PETRI=PETRI, URL=URL, SCHED=SCHED, HDD_SSD=HDD_SSD, PFFLOW=PFFLOW,
            CLOCK=CLOCK, RACE=RACE, MUTEX=MUTEX, EV=EV, PETRI_EV=PETRI_EV, MAIL=MAIL)


def build(md_path):
    md = md_path.read_text(encoding="utf-8")
    md = re.sub(r"^\*\*F: (.*)\*\*$", r'<div class="q">F: \1</div>', md, flags=re.M)
    html = markdown.markdown(fix_lists(md), extensions=["tables", "fenced_code", "md_in_html"])
    html = re.sub(r"(?:<p>)?\{\{FIG:(\w+)\}\}(?:</p>)?", lambda m: FIGS[m.group(1)], html)
    from pruefungsantworten import PA, box_html
    pre = md_path.stem.split("_")[0] + "_" + md_path.stem.split("_")[1]
    parts = html.split("<h2>")
    for i in range(1, len(parts)):
        key = (pre, parts[i].split(" ", 1)[0])
        if key in PA:
            parts[i] += box_html(PA[key])
    html = "<h2>".join(parts)
    TMP.mkdir(exist_ok=True)
    f = TMP / (md_path.stem + ".html")
    f.write_text(f'<!DOCTYPE html><html lang="de"><meta charset="utf-8"><style>{CSS2}</style>{html}</html>', encoding="utf-8")
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={L / 'pdf' / (md_path.stem + '.pdf')}", f.as_uri()], check=True, capture_output=True)
    print("PDF", md_path.stem)


if __name__ == "__main__":
    for p in sorted(L.glob("Bootcamp_Tag*.md")):
        build(p)
