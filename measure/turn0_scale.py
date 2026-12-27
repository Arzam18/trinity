"""Why her saved scores are twice the Leela data's (Session, 26 December 2026).

Asks main's network for its number on 20,000 of her own positions (own.bin,
bulletformat, made here with turn zero's settings) and on 20,000 held-out
positions of calibration games, and fits K (see tools/net/mix.rs, measure)
to the games' results. Run from the folder that holds own.bin.
"""
import struct,random,subprocess,math,sys
from concurrent.futures import ThreadPoolExecutor
E='/home/user/trinity/target/release/trinity'
def evals(f):
    def one(p):
        o=subprocess.run([E],input=''.join(f'position fen {x}\neval\n' for x in p)+'quit\n',capture_output=True,text=True).stdout
        v=[int(l.split(':')[1].split()[0]) for l in o.splitlines() if l.startswith('static eval (NNUE')]; assert len(v)==len(p),(len(v),len(p)); return v
    k=(len(f)+3)//4
    with ThreadPoolExecutor(4) as ex: return sum(ex.map(one,[f[i:i+k] for i in range(0,len(f),k)]),[])
def fit(xs,rs):
    a=.003
    for _ in range(60):
        g=h=0
        for x,p in zip(xs,rs):
            if abs(x)>1500: continue
            q=1/(1+math.exp(-a*x)); g+=(p-q)*x; h+=q*(1-q)*x*x
        a+=g/h
    return math.log(10)/a
d=open('own.bin','rb').read(); n=len(d)//32; random.seed(3); idx=random.sample(range(n),20000)
F=[];S=[];R=[]
for i in idx:
    r=d[32*i:32*i+32]; occ=struct.unpack_from('<Q',r)[0]; s=struct.unpack_from('<h',r,24)[0]
    b=['']*64;k=0
    for sq in range(64):
        if occ>>sq&1:
            p=r[8+k//2]>>(4*(k%2))&15; k+=1; c='pnbrqk'[p&7]; b[sq]=c if p>>3 else c.upper()
    rows=[]
    for rk in range(7,-1,-1):
        o='';e=0
        for f in range(8):
            c=b[rk*8+f]
            if c: o+=(str(e) if e else '')+c;e=0
            else: e+=1
        rows.append(o+(str(e) if e else ''))
    F.append('/'.join(rows)+' w - - 0 1');S.append(s);R.append(r[26]/2)
v=evals(F)
print(open('own.bin') and 'HER OWN POSITIONS',len(F)); print(' network number itself: K %.0f, mean size %.0f'%(fit(v,R),sum(map(abs,v))/len(v)))
print(' saved score (search, x1.2): K %.0f, mean size %.0f; saved/network %.2f (small ones %.2f)'%(fit(S,R),sum(map(abs,S))/len(S),sum(a*b for a,b in zip(S,v))/sum(b*b for b in v),(lambda p:sum(a*b for a,b in p)/sum(b*b for a,b in p))([(a,b) for a,b in zip(S,v) if abs(b)<200])))
L=[l.strip().split(' ; ') for l in open('/home/user/trinity/tools/net/data/heldout-positions.txt')]; L=L[::7][:20000]
v=evals([x[0] for x in L]); r=[float(x[1]) for x in L]
rs=[x if ' w ' in f[0] else 1-x for x,f in zip(r,L)]
print('CALIBRATION GAMES 10+0.1',len(L),' network number: K if result is for White %.0f, if for the side to move %.0f; mean size %.0f'%(fit(v,rs),fit(v,r),sum(map(abs,v))/len(v)))
