"""Erzeugt aus Zusammenfassung_Transkripte.md + Antwort_Skript_Pruefung.md
sprechgerechte Texte und MP3s (edge-tts). Aufruf: python make_podcast.py [--only-text]"""
import re, sys, asyncio, pathlib
import edge_tts

BASE = pathlib.Path(__file__).resolve().parents[2]
LERN = BASE / "Lernplan"
OUT = BASE / "Podcast"
TXT = OUT / "_skript" / "texte"
VOICE = "de-DE-ConradNeural"

REPL = [
    (r"\bz\. ?B\.", "zum Beispiel"), (r"\bd\. ?h\.", "das heißt"), (r"\bu\. ?a\.", "unter anderem"),
    (r"\bggf\.", "gegebenenfalls"), (r"\bbzw\.", "beziehungsweise"), (r"\busw\.", "und so weiter"),
    (r"\bvs\.", "versus"), (r"\bca\.", "circa"), (r"\bevtl\.", "eventuell"), (r"\bi\. ?d\. ?R\.", "in der Regel"),
    (r"\bBS\b", "Betriebssystem"), (r"\bBSe\b", "Betriebssysteme"), (r"\bPCB\b", "P C B"),
    (r"⇒|=>", ", also "), (r"→|->", ", also "), (r"←|<-", " kommt von "), (r"↔|<->", " entspricht "),
    (r"≈", " ungefähr "), (r"≥|>=", " größer gleich "), (r"≤|<=", " kleiner gleich "), (r"≠|!=", " ungleich "),
    (r"×", " mal "), (r"²", " hoch 2"), (r"\^", " hoch "), (r"·", ", "), (r"…", "..."),
    (r"(?<=\d)\s*%", " Prozent"), (r"~(?=\d)", "circa "), (r"\s=\s", " gleich "), (r"\s\+\s", " plus "), (r"\s>\s", " größer "), (r"\s<\s", " kleiner "), (r"\bkrit\.", "kritischer"), (r"\)%(?=\d)", ") modulo "),
    (r"[⚠✏️✓✗❌✅📌🔥]+", ""),
]


def speak_code(s):
    s = s.replace("/", " Slash ").replace("_", " ").replace("()", "").replace("&&", " und ")
    return s


def clean_inline(s):
    s = re.sub(r"`([^`]*)`", lambda m: speak_code(m.group(1)), s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = s.replace("**", "").replace("__", "")
    s = re.sub(r"(?<!\w)\*(?!\s)|(?<!\s)\*(?!\w)", "", s)
    for a, b in REPL:
        s = re.sub(a, b, s)
    s = re.sub(r"(?<=[A-Za-zäöüÄÖÜß])/(?=[A-Za-zäöüÄÖÜß])", " oder ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def md_to_speech(md):
    lines, out, in_code, table = md.splitlines(), [], False, []

    def flush_table():
        if not table:
            return
        head = [c.strip() for c in table[0].strip("|").split("|")]
        for row in table[1:]:
            cells = [c.strip() for c in row.strip("|").split("|")]
            if all(re.fullmatch(r":?-+:?", c) or not c for c in cells):
                continue
            parts = [f"{h}: {c}" if h else c for h, c in zip(head, cells) if c]
            out.append(clean_inline("; ".join(parts)) + ".")
        table.clear()

    for ln in lines:
        if ln.strip().startswith("```"):
            if not in_code:
                out.append("Im Skript steht an dieser Stelle ein Code- oder Skizzenbeispiel; schau es dir dort nochmal an.")
            in_code = not in_code
            continue
        if in_code:
            continue
        if ln.strip().startswith("|"):
            table.append(ln.strip())
            continue
        flush_table()
        t = ln.strip()
        if not t or re.fullmatch(r"-{3,}|\*{3,}", t):
            continue
        if t.startswith("#"):
            out.append("\n" + clean_inline(t.lstrip("#").strip()).rstrip(".:") + ".\n")
            continue
        t = re.sub(r"^>\s*", "", t)
        t = re.sub(r"^[-*+]\s+", "", t)
        t = clean_inline(t)
        if t and t[-1] not in ".!?:;":
            t += "."
        out.append(t)
    flush_table()
    return "\n".join(out)


def split_sections(path, skip_titles=()):
    md = path.read_text(encoding="utf-8")
    parts = re.split(r"(?m)^## ", md)
    res = []
    for p in parts[1:]:
        title, _, body = p.partition("\n")
        if any(s in title for s in skip_titles):
            continue
        res.append((title.strip(), body))
    return res


def slug(s):
    s = re.sub(r"\(.*?\)", "", s)
    s = re.sub(r"[^\wäöüÄÖÜß]+", "_", s).strip("_")
    return s[:60]


def build():
    eps = []
    for title, body in split_sections(LERN / "Zusammenfassung_Transkripte.md", ("Wie du diese",)):
        m = re.match(r"(\d+)\.\s*(.*)", title)
        num, name = (int(m.group(1)), m.group(2)) if m else (99, title)
        eps.append((f"{num:02d}_{slug(name)}", f"T I 2 Podcast, Folge {num}: {clean_inline(name)}.", body))
    ant = split_sections(LERN / "Antwort_Skript_Pruefung.md")
    body = "\n".join(f"### {t}\n{b}" for t, b in ant)
    eps.append(("24_Pruefungsantworten_Sprechskript", "T I 2 Podcast, Folge 24: Das Antwort-Skript für die mündliche Prüfung. Hier hörst du die Antworten so, wie du sie sagen könntest.", body))
    TXT.mkdir(parents=True, exist_ok=True)
    for name, intro, body in eps:
        text = intro + "\n\n" + md_to_speech(body) + "\n\nEnde der Folge."
        (TXT / f"{name}.txt").write_text(text, encoding="utf-8")
    return eps


async def synth(name, sem):
    mp3 = OUT / f"{name}.mp3"
    if mp3.exists() and mp3.stat().st_size > 10000:
        return
    async with sem:
        text = (TXT / f"{name}.txt").read_text(encoding="utf-8")
        for attempt in range(4):
            try:
                tmp = mp3.with_suffix(".part")
                await edge_tts.Communicate(text, VOICE, rate="+5%").save(str(tmp))
                tmp.replace(mp3)
                print("fertig", name, flush=True)
                return
            except Exception as e:
                print("Fehler", name, attempt, e, flush=True)
                await asyncio.sleep(5 * (attempt + 1))


async def main():
    eps = build()
    if "--only-text" in sys.argv:
        return
    sem = asyncio.Semaphore(3)
    await asyncio.gather(*(synth(n, sem) for n, _, _ in eps))


if __name__ == "__main__":
    asyncio.run(main())
