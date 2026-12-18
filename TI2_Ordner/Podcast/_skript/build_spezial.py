"""Spezialfolge: Audio + Begleit-PDF aus spezial.md"""
import asyncio, pathlib
import edge_tts
from make_podcast import md_to_speech, OUT, VOICE
from build_pdfs import render, STATES, PAGING, PETRI, URL

NAME = "00_1_Spezialfolge_Pruefungsthemen_im_Detail"
TITLE = "Spezialfolge: Die wichtigsten Prüfungsthemen im Detail"
md = (pathlib.Path(__file__).parent / "spezial.md").read_text(encoding="utf-8")

CODE = """

**Skizze zum Mitzeichnen: Erzeuger/Verbraucher mit Semaphoren**

```
Sema platz(N);  Sema produkt(0);  Sema mutex(1);

erzeuger:                         verbraucher:
  while (true) {                    while (true) {
    x = erzeuge();                    P(produkt);   // leer? -> warten
    P(platz);    // voll? -> warten   P(mutex);
    P(mutex);                         x = entnehme();
    lege_ab(x);                       V(mutex);
    V(mutex);                         V(platz);
    V(produkt);                       verbrauche(x);
  }                                 }
```

**Variante mit Mutex und Bedingungsvariablen**

```
erzeuger:                         verbraucher:
  m.lock();                         m.lock();
  while (count == N)                while (count == 0)
      nichtVoll.wait(m);                nichtLeer.wait(m);
  lege_ab(x); count++;              x = entnehme(); count--;
  nichtLeer.signal();               nichtVoll.signal();
  m.unlock();                       m.unlock();
```

**Mutex an der Tafel**

```
lock():   while (test_and_set(&belegt)) ;   // alter Wert true -> war belegt -> warten
unlock(): belegt = false;
```
"""

pdf_md = md.replace("## Thema 10:", CODE + "\n## Thema 10:")
render(NAME, TITLE, pdf_md, [("Thema 3", STATES), ("Thema 5", PAGING), ("Thema 11", PETRI), ("Thema 12", URL)])

text = "T I 2 Podcast, Spezialfolge: Die wichtigsten Prüfungsthemen im Detail.\n\n" + md_to_speech(md) + "\n\nEnde der Spezialfolge."
(OUT / "_skript" / "texte" / f"{NAME}.txt").write_text(text, encoding="utf-8")
asyncio.run(edge_tts.Communicate(text, VOICE, rate="+5%").save(str(OUT / f"{NAME}.mp3")))
print("fertig")
