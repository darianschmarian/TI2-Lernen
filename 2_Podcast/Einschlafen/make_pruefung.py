import asyncio, subprocess, edge_tts
async def one(i):
    t = open(f"teil{i}.txt", encoding="utf-8").read()
    await edge_tts.Communicate(t, voice="de-DE-SeraphinaMultilingualNeural", rate="+0%", pitch="+0Hz").save(f"p_teil{i}.mp3")
async def main(): await asyncio.gather(*(one(i) for i in (1,2,3)))
asyncio.run(main())
open("liste_p.txt","w").write("file 'p_teil1.mp3'\nfile 'stille.mp3'\nfile 'p_teil2.mp3'\nfile 'stille.mp3'\nfile 'p_teil3.mp3'\n")
out="TI2_Podcast_Pruefungsstoff.mp3"
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i","liste_p.txt","-ar","24000","-ac","1","-c:a","libmp3lame","-b:a","48k",out],check=True)
d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",out],capture_output=True,text=True).stdout)
print("Dauer: %d:%02d" % (d//60, d%60))
