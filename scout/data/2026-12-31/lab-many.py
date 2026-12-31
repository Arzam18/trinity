import subprocess,sys,re,os,collections as C,statistics as st
D='scout/data/2026-12-31/';H=C.defaultdict(list)
src=open(D+'lab-trial.py').read()
def one(a):
    p,i=a;d=f'{S}/m{p}_{i}'
    exec(compile(src.replace("random.Random(int(plant)+9)",f"random.Random({i}*7+{p})"),'t','exec'),{'__name__':'x'}) if 0 else subprocess.run([sys.executable,'-c',src.replace("random.Random(int(plant)+9)",f"random.Random({i}*7+{p})"),d,str(p)],check=True)
    o=subprocess.run([sys.executable,D+'lab-read.py',d,'2+0.02=1,2','10+0.1=3,4'],capture_output=True,text=True).stdout
    return p,'READING: behind when there is little' in o,'READING: behind when there is more' in o,re.findall(r'(\S+) over main: 2\+0.02 less 10\+0.1: ([-+]\d+) \+/- (\d+)',o)
S=sys.argv[1]
from concurrent.futures import ProcessPoolExecutor
with ProcessPoolExecutor(4) as e:R=list(e.map(one,[(p,i) for p in(0,20,30,40) for i in range(60)]))
for p in(0,20,30,40):
    V=C.defaultdict(list);both=0;n=0
    for q,lit,mor,x in R:
        if q!=p:continue
        d={a:(int(b),int(c)) for a,b,c in x};n+=1
        for a,v in d.items():V[a].append(v)
        both+=lit;more=globals().get('more',0)+mor
    print('planted',p,'read as little time: %d of %d'%(both,n))
    for a,v in V.items():print('   %-20s mean %+.1f, scatter (95%%) %.0f, printed margin %.0f'%(a,st.mean(x[0] for x in v),1.96*st.pstdev(x[0] for x in v),st.mean(x[1] for x in v)))
