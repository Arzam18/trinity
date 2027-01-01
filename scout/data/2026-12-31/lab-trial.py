"""Made-up results with known strengths and the exact game counts of the plan, read by lab-read.py.
    lab-trial.py <new empty folder> [runs a row]"""
import sys,random,os,re,subprocess,collections as C
from concurrent.futures import ProcessPoolExecutor
D=os.path.dirname(os.path.abspath(__file__))
CC={'akimbo':3473,'Patricia':3487,'Bread':3519,'Prune':3543,'Hobbes':3610,'rofChade-3.1':3525,'RubiChess-20240112':3561,'Alexandria-9.1.0':3606,'base-1226b':3550,'net-turn0':3552,'rofChade-3.0':3463,'Alexandria-5.0':3509,'RubiChess-20220223':3461}
OPP=['akimbo','Patricia','Bread','Prune','Hobbes'];STRONG=('Hobbes','Alexandria-9.1.0')
M,AL,RO,RU='base-1226b','Alexandria-9.1.0','rofChade-3.1','RubiChess-20240112';R10=int(os.environ.get('R10','14'))
# clock: points for one point of rating, share of draws, runs (base, candidate, games against each opponent)
STEP2=[('Alexandria-5.0',AL,420),('rofChade-3.0',RO,420),('RubiChess-20220223',RU,420)]
FAST=[(M,RO,30*R10)]+STEP2
PLAN={'1a':(('2+0.02',1.5,.50,[(M,AL,1800),(RO,RU,1800)]),('10+0.1',1.3,.62,FAST)),
      '1b':(('10+0.1',1.3,.62,FAST),('40/300',1.2,.76,[(M,'net-turn0',324)])),
      '1c':(('10+0.1',1.3,.62,FAST),('40/300',1.2,.76,[(M,'net-turn0',324)]+[(a,b,162) for a,b,_ in STEP2]))}
def one(a):
    plan,who,size,step,i,out=a;rng=random.Random(f'{plan}{who}{size}{i}');d=f'{out}/{plan}{who}{size}_{i}';os.makedirs(d,exist_ok=True);J={x:rng.gauss(0,8) for x in CC};no=1;arg=[]
    for s,(clock,k,dr,runs) in enumerate(PLAN[plan]):
        st={x:k*(CC[x]-3520)+J[x]+(size if s==step and ((who=='strong' and x in STRONG) or (who=='Trinity' and x in(M,'net-turn0'))) else 0) for x in CC};ids=[]
        for b,c,n in runs:
            f=lambda x:x if x in(M,'net-turn0') else 'engine:'+x;t=f"Test: '{f(c)}' against '{f(b)}', made up\n"
            for o in OPP:
                z=[]
                for p in(b,c):
                    e=1/(1+10**((st[o]-st[p])/400));q=dr*4*e*(1-e);w=e-q/2;u=[rng.random() for _ in range(n)];W=sum(v<w for v in u);Q=sum(w<=v<w+q for v in u);z+=[W,n-W-Q,Q]
                t+='vs %s: base W %d / L %d / D %d; candidate W %d / L %d / D %d; made up\n'%((o,)+tuple(z))
            open(f'{d}/pool-{no}.txt','w').write(t);ids.append(str(no));no+=1
        arg.append(clock+'='+','.join(ids))
    o=subprocess.run([sys.executable,f'{D}/lab-read.py',d]+arg,capture_output=True,text=True).stdout
    m=re.search(r'A\. Trinity against her equals: change ([-+]\d+) \+/- (\d+)',o)
    return a[:3],'than her equals when there is LESS' in o,'than her equals when there is MORE' in o,'B: MET: the strong engines gain when there is LESS' in o,'B: MET: the strong engines gain when there is MORE' in o,int(m[1]),int(m[2])
if __name__=='__main__':
    out=sys.argv[1];N=int(sys.argv[2]) if len(sys.argv)>2 else 60
    rows=[('1a','nobody',0,0),('1a','Trinity',-20,0),('1a','Trinity',-30,0),('1a','Trinity',-40,0),('1a','strong',30,0),('1a','strong',40,0),('1b','nobody',0,0),('1b','Trinity',-20,1),('1b','Trinity',-30,1),('1b','Trinity',-40,1),
          ('1c','nobody',0,0),('1c','Trinity',-20,1),('1c','Trinity',-30,1),('1c','strong',30,1),('1c','strong',40,1),('1c','strong',50,1)]
    if len(sys.argv)>3:rows=[r for r in rows if r[0]==sys.argv[3]]
    T=C.OrderedDict()
    with ProcessPoolExecutor(4) as e:
        for r in e.map(one,[r+(i,out) for r in rows for i in range(N)]):T.setdefault(r[0],[]).append(r[1:])
    print('reading, planted in, points | A less time | A more time | B less | B more | mean change A | printed margin')
    for k,v in T.items():print(*k,'|',' | '.join(f'{sum(x[j] for x in v)} of {len(v)}' for j in range(4)),'|','%+.0f | %.0f'%(sum(x[4] for x in v)/len(v),sum(x[5] for x in v)/len(v)))
