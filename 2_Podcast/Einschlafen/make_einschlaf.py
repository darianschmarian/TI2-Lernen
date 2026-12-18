import asyncio, subprocess, os, sys
import edge_tts

os.chdir(os.path.dirname(os.path.abspath(__file__)))
VOICES = ["de-DE-SeraphinaMultilingualNeural", "de-DE-FlorianMultilingualNeural", "de-DE-KatjaNeural"]

async def tts(text, out):
    for v in VOICES:
        try:
            await edge_tts.Communicate(text, voice=v, rate="-15%", pitch="-2Hz").save(out)
            if os.path.getsize(out) > 1000:
                return v
        except Exception as e:
            print("Fehler mit", v, e, file=sys.stderr)
    raise RuntimeError("keine Stimme ging")

used = []
for i in (1, 2, 3):
    if os.path.exists(f"teil{i}.mp3") and os.path.getsize(f"teil{i}.mp3") > 1000:
        used.append("(vorhanden)"); continue
    text = open(f"teil{i}.txt", encoding="utf-8").read()
    used.append(asyncio.run(tts(text, f"teil{i}.mp3")))
    print(f"teil{i}: {used[-1]}")

out = "Einschlaf_Podcast_TI2_Gesamt.mp3"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "3",
                "-c:a", "libmp3lame", "-b:a", "48k", "stille.mp3"], check=True)
with open("liste.txt", "w", encoding="utf-8") as f:
    f.write("file 'teil1.mp3'\nfile 'stille.mp3'\nfile 'teil2.mp3'\nfile 'stille.mp3'\nfile 'teil3.mp3'\n")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "liste.txt",
                "-ar", "24000", "-ac", "1", "-c:a", "libmp3lame", "-b:a", "48k", out], check=True)
d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out],
                         capture_output=True, text=True).stdout)
print("Stimmen:", used, "Dauer: %d:%02d min" % (d // 60, d % 60))
