# Aufruf: python umbau.py <ordner>
import sys,os
d=sys.argv[1]
ps=[]
for i in (1,2,3):
    ps+= [p.strip() for p in open(os.path.join(d,f'teil{i}.txt'),encoding='utf-8').read().replace('\r\n','\n').split('\n\n') if p.strip()]
drop_pre=["Hallo.","Erst das Betriebssystem, dann","Mach es dir bequem.","Diese Folge ist zum Einschlafen","Wir gehen den Stoff","Lass uns anfangen.","Atme einmal ruhig durch.","Lass die Gedanken ruhig","Ganz ruhig weiteratmen.","Das ist alles. Du hast genug getan.","Atme ruhig ein.","Schlaf gut.","Das war der ganze Stoff.",
"Dazu passen noch die Signale.","Eine zweite Optimierung ist das Fast File System.","Der Controller bildet mit der FTL","Und wenn du hinter ein Kommando","Die Ziele eines Schedulers sind",
"Prozesse können sich übrigens Code teilen.","Bei zweiunddreißig Bit Adressen","Und zum Vergleich die Segmentierung.","Und wenn die Hardware gar kein R-Bit hat?","Es gibt Kriterien für gute Locking-Verfahren.","Wenn er eine Lösung nur mit Locks verlangt:",
"Zwei weitere Probleme haben schöne Namen.","Eine kleine Aufgabe dazu.","Man kann Stellen eine Maximalkapazität","Und die Arten der Authentisierung:","IPv4 hat zweiunddreißig Bit","Eine Inode ist der Verwaltungsblock","Ein Hard Link ist","Eine Pipe ist ein Kanal","Und der Puffer-Cache:"]
ps=[p for p in ps if not any(p.startswith(x) for x in drop_pre)]
kap=[];cur=None;tail=[]
for p in ps:
    if p.startswith('Kapitel '):
        cur=[p];kap.append(cur)
    elif p.startswith('Zum Schluss.'):
        cur=tail;tail.append(p)
    elif cur is not None: cur.append(p)
def key(k):
    h=k[0]
    return h.split('.',1)[1].strip() if '.' in h else h
byname={key(k):k for k in kap}
order=["Das Betriebssystem.","Was ist ein Prozess?","Die Prozesszustände.","Der Scheduler.","fork, exec und wait.","User-Mode, Kernel-Mode, Trap und Interrupt.","Paging.","Der Page Fault.","Verdrängung und die Clock-Hand.","Festplatte und SSD.","Nebenläufigkeit und der kritische Abschnitt.","Was ein Mutex wirklich tut.","Erzeuger und Verbraucher mit Mutex.","Semaphore.","Leser und Schreiber.","Die speisenden Philosophen.","Petrinetze.","Sichere E-Mail.","IP und das Internet.","Das World Wide Web."]
missing=[o for o in order if o not in byname]; assert not missing,(missing,list(byname))
zahl="eins zwei drei vier fünf sechs sieben acht neun zehn elf zwölf dreizehn vierzehn fünfzehn sechzehn siebzehn achtzehn neunzehn zwanzig".split()
out=[]
for n,o in enumerate(order):
    k=byname[o][:]; k[0]=f"Kapitel {zahl[n]}. {o}"; out.append(k)
intro=["Hallo. In dieser Folge gehen wir den ganzen Prüfungsstoff aus Technische Informatik 2 durch, so wie Olaf Bergmann ihn in der Vorlesung erklärt, und zwar in der Reihenfolge, in der die Fragen in der Prüfung typischerweise kommen.",
"Erst das Betriebssystem, dann der Prozess, seine Zustände, der Scheduler und fork, exec und wait, dazu Trap und Interrupt. Dann Paging, der Page Fault und die Clock-Hand, danach Festplatte und SSD. Dann die Nebenläufigkeit mit Mutex, Erzeuger und Verbraucher, Semaphoren, Lesern und Schreibern und den Philosophen. Dann Petrinetze, die sichere E-Mail, IP und das World Wide Web."]
end=tail+["Das war der ganze Stoff. Viel Erfolg in der Prüfung."]
end=[p.replace('Morgen im Gespräch','Im Gespräch') for p in end]
teile=[intro+sum(out[0:6],[]), sum(out[6:13],[]), sum(out[13:],[])+end]
for i,t in enumerate(teile,1):
    open(os.path.join(d,f'teil{i}.txt'),'w',encoding='utf-8').write('\n\n'.join(t)+'\n')
print('ok', [len(' '.join(t).split()) for t in teile])
