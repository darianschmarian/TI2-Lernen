"""Erklär-Podcast fürs Bootcamp: _texte/tag*.txt (Abschnitte '=== dateiname | Titel') -> MP3 (edge-tts).
Vorhandene MP3s werden übersprungen; zum Neuerzeugen die MP3 löschen."""
import asyncio, pathlib, re
import edge_tts

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent
VOICE = "de-DE-ConradNeural"


def episodes():
    for f in sorted(HERE.glob("tag*.txt")):
        for block in re.split(r"^=== ", f.read_text(encoding="utf-8"), flags=re.M)[1:]:
            head, body = block.split("\n", 1)
            name, title = [x.strip() for x in head.split("|", 1)]
            yield name, title + ".\n\n" + body.strip()


async def synth(name, text, sem):
    mp3 = OUT / f"{name}.mp3"
    if mp3.exists():
        return
    async with sem:
        tmp = mp3.with_suffix(".part")
        await edge_tts.Communicate(text, VOICE, rate="+5%").save(str(tmp))
        tmp.replace(mp3)
        print("MP3", name, flush=True)


async def main():
    sem = asyncio.Semaphore(3)
    await asyncio.gather(*(synth(n, t, sem) for n, t in episodes()))


if __name__ == "__main__":
    asyncio.run(main())
