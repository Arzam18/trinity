"""What one of her points is worth on Leela's own positions (Session, 27 December 2026).

    python3 measure/turn0_search_k.py <folder of the program slist> <positions.data> <how many>

slist is the turn-zero engine (branch turn-zero-engine) with
measure/turn0_searchlist.patch applied: it thinks about 5,000 positions a
move on each line's position, scores of the network alone, as the generator
does (but without the game before it). K as in measure/turn0_x.py.
"""
import sys
exec(open('/home/user/trinity/measure/turn0_x.py').read().split('fens, saved, result = read(')[0])
S=sys.argv[1]; N=int(sys.argv[3]); random.seed(5)
f,s,r=read(sys.argv[2]); ix=random.sample(range(len(f)),min(N,len(f))); f=[f[i] for i in ix]; s=[s[i] for i in ix]; r=[r[i] for i in ix]
def go(p): return [int(x) for x in subprocess.run([S+'/slist','searchlist','5000'],input='\n'.join(p),capture_output=True,text=True).stdout.split()]
k=(len(f)+3)//4
with ThreadPoolExecutor(4) as ex: v=sum(ex.map(go,[f[i:i+k] for i in range(0,len(f),k)]),[])
assert len(v)==len(f)
e=evals(f); K=lambda a:fit(a,r)
b=[]
for _ in range(40):
    j=[random.randrange(len(f)) for _ in f]; b.append((fit([v[i] for i in j],[r[i] for i in j]),fit([s[i] for i in j],[r[i] for i in j])))
sd=lambda x:(sum((y-sum(x)/len(x))**2 for y in x)/(len(x)-1))**.5
print(sys.argv[2].split('/')[-1],len(f),'K of her 5000-node search %.0f +/- %.0f; network alone %.0f; saved score %.0f; saved/search %.1f%% +/- %.1f; mean size search %.0f'%(K(v),1.96*sd([x for x,_ in b]),K(e),K(s),100*K(s)/K(v),1.96*100*sd([y/x for x,y in b]),sum(map(abs,v))/len(v)))
