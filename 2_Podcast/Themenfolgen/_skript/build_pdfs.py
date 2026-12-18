"""Begleit-PDFs zu den Podcast-Folgen: Markdown-Abschnitt -> HTML (+ Skizzen) -> PDF via Chrome headless."""
import re, subprocess, pathlib, markdown
from make_podcast import split_sections, slug, LERN, OUT  # noqa (make_podcast laeuft nur bei __main__)

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
TMP = OUT / "_skript" / "html"
CSS = """
body{font-family:Segoe UI,Arial,sans-serif;font-size:10.5pt;line-height:1.45;color:#222;margin:0}
h1{font-size:18pt;border-bottom:3px solid #2b6cb0;padding-bottom:4px;color:#1a365d}
h2{font-size:14pt;color:#2b6cb0;margin-top:18px} h3{font-size:12pt;color:#2c5282}
code{background:#f1f5f9;padding:1px 3px;border-radius:3px;font-size:9.5pt}
pre{background:#f8fafc;border:1px solid #cbd5e1;padding:8px;font-size:9pt;line-height:1.25;page-break-inside:avoid}
table{border-collapse:collapse;margin:8px 0;page-break-inside:avoid} td,th{border:1px solid #cbd5e1;padding:3px 6px;vertical-align:top}
th{background:#e2e8f0} blockquote{border-left:4px solid #38a169;background:#f0fff4;margin:8px 0;padding:4px 10px}
.fig{border:2px solid #2b6cb0;border-radius:6px;padding:8px;margin:12px 0;page-break-inside:avoid;text-align:center}
.fig b{display:block;color:#1a365d;margin-bottom:4px} svg text{font-family:Segoe UI,Arial;font-size:13px}
@page{size:A4;margin:16mm 15mm}
"""
A = '<defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8z" fill="#333"/></marker></defs>'


def box(x, y, w, h, t, fill="#ebf8ff"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="#2b6cb0"/>'
            f'<text x="{x+w/2}" y="{y+h/2+5}" text-anchor="middle">{t}</text>')


def arr(x1, y1, x2, y2, t="", dx=0, dy=-6):
    lab = f'<text x="{(x1+x2)/2+dx}" y="{(y1+y2)/2+dy}" text-anchor="middle" font-size="11" fill="#555">{t}</text>' if t else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#333" marker-end="url(#a)"/>' + lab


def fig(title, w, h, body):
    return f'<div class="fig"><b>Skizze: {title}</b><svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{A}{body}</svg></div>'


STATES = fig("Prozesszustände (Unix) und Übergänge", 680, 330,
    box(20, 20, 120, 40, "created", "#f7fafc") + box(260, 20, 150, 40, "ready to run") +
    box(520, 20, 140, 40, "user running", "#f0fff4") + box(260, 150, 150, 40, "kernel running", "#fffaf0") +
    box(20, 150, 120, 40, "asleep", "#fff5f5") + box(520, 150, 140, 40, "zombie", "#edf2f7") +
    box(260, 270, 150, 40, "stopped", "#edf2f7") +
    arr(140, 40, 258, 40, "fork") + arr(290, 60, 290, 148) + arr(315, 148, 315, 62) +
    arr(410, 160, 520, 50) + arr(560, 60, 420, 155) +
    arr(260, 175, 142, 175, "sleep (wartet)") + arr(80, 148, 270, 62, "wakeup", -30, 5) + arr(410, 180, 518, 175, "exit", 0, 15) +
    arr(320, 190, 320, 268, "SIGSTOP", -35, 0) + arr(360, 268, 360, 192, "SIGCONT", 38, 0) +
    "".join(f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="11" fill="#555">{t}</text>' for x, y, a, t in
            ((285, 105, "end", "Scheduler wählt"), (320, 80, "start", "Zeitscheibe weg"), (425, 140, "end", "Rückkehr in User-Code"),
             (565, 112, "start", "Trap / Interrupt"))))

PAGING = fig("Adressumsetzung beim Paging (Vorlesungsbeispiel, je 3 Bit)", 680, 260,
    box(20, 30, 90, 40, "100", "#fefcbf") + box(110, 30, 90, 40, "011", "#c6f6d5") +
    '<text x="110" y="20" text-anchor="middle">virtuelle Adresse</text>'
    '<text x="65" y="90" text-anchor="middle" font-size="11">Seitennr. = 4</text><text x="155" y="90" text-anchor="middle" font-size="11">Offset</text>'
    + "".join(box(280, 20 + i * 26, 120, 26, f"[{i}] Frame {f}", "#fefcbf" if i == 4 else "#fff")
              for i, f in enumerate(["5", "–", "2", "7", "1", "–", "0", "3"])) +
    '<text x="340" y="242" text-anchor="middle" font-size="11">Page Table: Seitennr. ist der Index!</text>' +
    arr(65, 72, 278, 135, "Index", 0, 20) + box(500, 30, 80, 40, "001", "#fefcbf") + box(580, 30, 80, 40, "011", "#c6f6d5") +
    '<text x="580" y="20" text-anchor="middle">physische Adresse</text>' + arr(400, 135, 540, 72, "Frame 1", 20, 10) +
    '<path d="M155,30 C155,0 620,0 620,28" fill="none" stroke="#38a169" stroke-dasharray="4" marker-end="url(#a)"/>'
    '<text x="390" y="12" fill="#38a169" font-size="11" text-anchor="middle">Offset wird unverändert übernommen</text>')

PETRI = fig("Petrinetz: kritischer Abschnitt (Kreis = Stelle, Balken = Transition, • = Marke)", 520, 330,
    "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="#fff" stroke="#2b6cb0"/>' for x in (100, 420) for y in (30, 150, 290)) +
    '<circle cx="260" cy="150" r="18" fill="#fefcbf" stroke="#b7791f"/><text x="260" y="155" text-anchor="middle" font-size="20">•</text>'
    '<text x="100" y="35" text-anchor="middle" font-size="20">•</text><text x="420" y="35" text-anchor="middle" font-size="20">•</text>'
    '<text x="260" y="190" text-anchor="middle" font-size="11">„frei“ (1 Marke)</text>'
    + "".join(f'<rect x="{x-35}" y="{y}" width="70" height="10" fill="#333"/>' for x in (100, 420) for y in (85, 215)) +
    '<text x="30" y="93" font-size="11">lock1</text><text x="20" y="223" font-size="11">unlock1</text>'
    '<text x="460" y="93" font-size="11">lock2</text><text x="460" y="223" font-size="11">unlock2</text>'
    '<text x="125" y="155" font-size="11">im k.A.</text><text x="350" y="155" font-size="11">im k.A.</text>' +
    "".join(arr(x, a, x, b) for x in (100, 420) for a, b in ((46, 84), (96, 133), (166, 214), (226, 273))) +
    arr(245, 140, 136, 92) + arr(275, 140, 384, 92) + arr(136, 222, 245, 162) + arr(384, 222, 275, 162))

URL = fig("Aufbau einer URL", 680, 120,
    '<text x="340" y="40" text-anchor="middle" font-size="18" font-family="Consolas">https :// www.uni-bremen.de :443 /studium/ti2.html ?q=1</text>'
    + arr(150, 55, 150, 80) + arr(260, 55, 260, 80) + arr(362, 55, 362, 80) + arr(460, 55, 460, 80) + arr(565, 55, 565, 80) +
    '<text x="150" y="100" text-anchor="middle" font-size="11">Schema/Protokoll</text><text x="260" y="100" text-anchor="middle" font-size="11">Rechner (DNS→IP)</text>'
    '<text x="362" y="100" text-anchor="middle" font-size="11">Port (optional)</text><text x="460" y="100" text-anchor="middle" font-size="11">lokaler Bezeichner</text>'
    '<text x="565" y="100" text-anchor="middle" font-size="11">Parameter</text>')

OVERVIEW = fig("Das Modul auf einen Blick", 680, 200,
    box(10, 20, 210, 40, "1. Betriebssysteme (Unix)") + box(235, 20, 210, 40, "2. Nebenläufigkeit", "#f0fff4") +
    box(460, 20, 210, 40, "3. Netze &amp; Sicherheit", "#fffaf0") +
    "".join(f'<text x="{x}" y="{85+i*20}" font-size="12">{t}</text>' for x, col in ((20, ["Prozess, Zustände ★", "fork / exec / wait", "Paging + Adressrechnung ★", "Page Fault, Verdrängung", "Dateisystem, SSD vs. Platte ★"]),
        (245, ["kritischer Abschnitt ★", "Mutex / Locks ★", "Semaphore, Erzeuger/Verbr. ★", "Monitore, Threads, CSP", "Petrinetz ★"]),
        (470, ["Schichtenmodell, IP, TCP", "DNS, Web, HTTP", "URL-Aufbau ★", "Verschlüsselung, Signatur", "sichere E-Mail ★"])) for i, t in enumerate(col)) +
    '<text x="340" y="195" text-anchor="middle" font-size="11" fill="#b7791f">★ = laut Prüfungsberichten wichtig</text>')

FIGS = {6: [("Prozesszustände", STATES)], 9: [("Page Fault", PAGING)], 19: [("Das Netz zum", PETRI)],
        22: [(None, URL)]}


def fix_lists(md):
    out, prev = [], ""
    for l in md.splitlines():
        if re.match(r"\s*([-*+]|\d+\.)\s", l) and prev.strip() and not re.match(r"\s*([-*+]|\d+\.)\s", prev):
            out.append("")
        out.append(l); prev = l
    return "\n".join(out)


def render(name, title, md, figs=()):
    md = fix_lists(md)
    html = markdown.markdown(md, extensions=["tables", "fenced_code"])
    for anchor, svg in figs:
        m = re.search(r"<h[23]>" + re.escape(anchor), html) if anchor else None
        html = html[:m.start()] + svg + html[m.start():] if m else svg + html
    TMP.mkdir(parents=True, exist_ok=True)
    f = TMP / f"{name}.html"
    f.write_text(f'<!DOCTYPE html><html lang="de"><meta charset="utf-8"><style>{CSS}</style><h1>{title}</h1>{html}</html>', encoding="utf-8")
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={OUT / (name + '.pdf')}", f.as_uri()], check=True, capture_output=True)
    print("PDF", name, flush=True)


def main():
    intro = (OUT / "_skript" / "texte" / "00_0_Einleitung_Ueberblick.txt").read_text(encoding="utf-8").splitlines()
    md = "\n\n".join(("## " + l.rstrip(".")) if l.endswith(".") and len(l) < 60 and l[0].isupper() and l.count(" ") < 7 else l
                     for l in intro[1:] if l.strip())
    render("00_0_Einleitung_Ueberblick", "Folge 0.0: Einleitung und Überblick", md, [(None, OVERVIEW)])
    for title, body in split_sections(LERN / "Zusammenfassung_Transkripte.md", ("Wie du diese",)):
        m = re.match(r"(\d+)\.\s*(.*)", title)
        num, nm = int(m.group(1)), m.group(2)
        figs = FIGS.get(num, [])
        render(f"{num:02d}_{slug(nm)}", f"Folge {num}: {nm}", body, figs)
    ant = split_sections(LERN / "Antwort_Skript_Pruefung.md")
    body = "\n".join(f"## {t}\n{b}" for t, b in ant)
    render("24_Pruefungsantworten_Sprechskript", "Folge 24: Antwort-Skript für die Prüfung", body, [(None, OVERVIEW)])


if __name__ == "__main__":
    main()
