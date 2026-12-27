# How fast was the machine? Nodes the same release needs to reach the depth she printed, over the seconds she took.
import re,sys,random,json,subprocess,importlib.util,tempfile,os
from concurrent.futures import ThreadPoolExecutor
R='scout/';spec=importlib.util.spec_from_file_location('cg',R+'ccrl-games.py');cg=importlib.util.module_from_spec(spec);spec.loader.exec_module(cg)
C=re.compile(r'([+-]?\d+\.\d+)/(\d+)\s+(\d+)s?\s*$')
def games(pgn,helper,rounds,maxg,seed):
    t=open(pgn,encoding='utf-8',errors='replace').read();G=re.split(r'\n(?=\[Event )',t);random.seed(seed);random.shuffle(G);out=[]
    for g in G:
        rd=re.search(r'\[Round "(\d+)',g).group(1)
        if rounds and rd not in rounds:continue
        with tempfile.NamedTemporaryFile('w',suffix='.pgn',delete=False) as f:f.write(g)
        try:x=cg.read(f.name,helper);x['round']=rd;out.append(x)
        except Exception as e:print('left out',repr(e)[:80],file=sys.stderr)
        os.unlink(f.name)
        if len(out)>=maxg:break
    return out
def main():
    pgn,exe,out,rounds,maxg,per=sys.argv[1],sys.argv[2],sys.argv[3],[r for r in sys.argv[4].split(',') if r!='all'],int(sys.argv[5]),int(sys.argv[6])
    h=cg.tp.Engine('trinity');h.send('uci');h.ready();G=games(pgn,h,rounds,maxg,7);J=[]
    for g in G:
        c=[]
        for i in range(24,len(g['moves'])):
            if (i%2==0)!=g['tri_white']:continue
            m=C.search(g['coms'][i].replace('\n',' ').rstrip('}').strip())
            if m and 6<=int(m.group(3))<=30 and 16<=int(m.group(2))<=27 and abs(float(m.group(1)))<3:c.append((i,int(m.group(2)),int(m.group(3))))
        for i,d,s in random.sample(c,min(per,len(c))):J.append(dict(round=g['round'],moves=g['moves'][:i],d=d,s=s))
    print(len(G),'games',len(J),'positions',flush=True);random.shuffle(J)
    def work(k):
        p=subprocess.Popen([exe],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1);w=lambda x:p.stdin.write(x+'\n');w('setoption name Hash value 256')
        for j in J[k::4]:
            w('ucinewgame');w('position startpos moves '+' '.join(j['moves']));w('go depth %d nodes 80000000'%j['d']);n=0
            while True:
                l=p.stdout.readline()
                if l.startswith('bestmove'):break
                t=l.split()
                if 'depth' in t and 'nodes' in t and 'score' in t:n=int(t[t.index('nodes')+1]);r=int(t[t.index('depth')+1])
            j['nodes'],j['reached']=n,r;del j['moves']
        w('quit')
    with ThreadPoolExecutor(4) as x:list(x.map(work,range(4)))
    json.dump(J,open(out,'w'));print('done',flush=True)
main()
