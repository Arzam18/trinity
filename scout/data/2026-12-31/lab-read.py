#!/usr/bin/env python3
"""The lab (docs/the-lab.md): strength of every engine at one clock, from pool-test files.

    python3 lab-read.py <test-results folder> <clock>=<pool>,<pool>... [<clock>=...]

At each clock all games are fitted together (one strength an engine; expected
score 1/(1+10^(-gap/400))). A straight line of strength against CCRL's
one-core rating is laid through the engines that are neither strong nor
Trinity. EXCESS of a strong engine X over Trinity build T = (their gap at this
clock) - slope x (their CCRL gap): how much further ahead X is here than its
rating explains. Margins 95%, from 400 redraws of the games and the ratings.
The ratings' part is the same at every clock, so CHANGES of the excess between
clocks (printed last) are the reading. No single file's score is printed."""
import re,sys,math,random
R={'akimbo':(3473,9),'Patricia':(3487,16),'Bread':(3519,15),'Prune':(3543,13),'Hobbes':(3610,12),
 'rofChade-3.1':(3525,7),'RubiChess-20240112':(3561,7),'Alexandria-9.1.0':(3606,12),'Seer-2.6':(3487,7),
 'rofChade-3.0':(3463,6),'Alexandria-5.0':(3509,9),'RubiChess-20220223':(3461,9)}
STRONG=('Hobbes','Alexandria-9.1.0')
# Trinity's own ratings: CCRL, 29 December 2026. Today's main is not on the list: 3524 plus
# about 34, where the pools #30 to #35 put it on the line through its equals at 40/300.
RT={'1.0.0':(3515,19),'1.2.0':(3524,37),'main':(3558,25)}
SAME={'release-1.0.0':'1.0.0','freeze-1.2':'1.2.0','base-1222':'1.2.0','base-1222-shared':'1.2.0','base-1226b':'main','main':'main'}
def load(folder,pools):
    G={}
    for n in pools:
        t=open(f'{folder}/pool-{n}.txt').read();c,b=re.search(r"Test: '([^']+)' against '([^']+)'",t).groups()
        for m in re.finditer(r'^vs (\S+?): base W (\d+) / L (\d+) / D (\d+); candidate W (\d+) / L (\d+) / D (\d+)',t,re.M):
            v=list(map(int,m.groups()[1:]));o=next((k for k in R if m[1].startswith(k)),m[1])
            for s,w in((b,v[:3]),(c,v[3:])):
                k=(SAME.get(s,s.replace('engine:','')),o);G[k]=[x+y for x,y in zip(G.get(k,[0]*3),w)]
    return G
def fit(G):
    P=sorted({x for k in G for x in k});s={p:0. for p in P}
    for _ in range(200):
        mx=0
        for p in P:
            f=h=0
            for (a,b),(w,l,d) in G.items():
                if p not in(a,b):continue
                n=w+l+d;sc=(w+d/2)/n;e=1/(1+10**((s[b]-s[a])/400));z=1 if p==a else -1
                f+=z*n*(sc-e);h+=n*e*(1-e)
            if h>0:st=f/h*400/math.log(10);s[p]+=st;mx=max(mx,abs(st))
        q=sum(s.values())/len(s);s={p:v-q for p,v in s.items()}
        if mx<.01:break
    return s
def redraw(v,rng):
    """New wins, losses and draws as chance would deal them (normal approximation)."""
    n=sum(v);w,l=v[0]/n,v[1]/n
    W=min(n,max(0,rng.gauss(n*w,math.sqrt(n*w*(1-w)))));q=l/max(1e-9,1-w)
    L=min(n-W,max(0,rng.gauss((n-W)*q,math.sqrt(max(0,(n-W)*q*(1-q))))));return [W,L,n-W-L]
def line(s,rt,out=()):
    X=[(rt[p],s[p]) for p in s if p in rt and p not in STRONG and p not in out];n=len(X);mx=sum(a for a,b in X)/n;my=sum(b for a,b in X)/n
    return sum((a-mx)*(b-my) for a,b in X)/sum((a-mx)**2 for a,b in X)
def excess(s,rt,T):
    """The strong engines, and for comparison every other one with the line laid without it."""
    f=lambda x,k:s[x]-s[T]-k*(rt[x]-rt['T '+T])
    return line(s,rt),{x:f(x,line(s,rt,(x,))) for x in s if x in rt}
if __name__=='__main__':
    F=sys.argv[1];C={a.split('=')[0]:load(F,a.split('=')[1].split(',')) for a in sys.argv[2:]};rng=random.Random(6);ALL={**R,**{'T '+k:v for k,v in RT.items()}};full={c:v[0] for c,v in ALL.items()}
    names=None
    for c,G in C.items():
        t={a for a,b in G if a not in R};names=t if names is None else names&t
    T=sorted(names)
    base={c:fit(G) for c,G in C.items()};BS=[]
    for _ in range(400):
        rt={p:rng.gauss(a,m/1.96) for p,(a,m) in ALL.items()};BS.append((rt,{c:fit({k:redraw(v,rng) for k,v in G.items()}) for c,G in C.items()}))
    sp=lambda v:1.96*math.sqrt(sum((x-sum(v)/len(v))**2 for x in v)/len(v))
    for c,G in C.items():
        s=base[c];k,_=excess(s,full,T[0]);ks=[line(b[c],rt) for rt,b in BS]
        print(f'\n{c}: {round(sum(map(sum,G.values())))} games; slope {k:.2f} +/- {sp(ks):.2f} (points here for one point of CCRL rating)')
        for t in T:
            _,e=excess(s,full,t)
            for x,v in e.items():print(f'  {x} over {t}: gap {s[x]-s[t]:+.0f}, excess {v:+.0f} +/- {sp([excess(b[c],rt,t)[1][x] for rt,b in BS]):.0f}')
    L=list(C)
    print('\nCHANGE of the excess between clocks (the reading)')
    for i in range(len(L)):
        for j in range(i+1,len(L)):
            for t in T:
                a=excess(base[L[i]],full,t)[1];b=excess(base[L[j]],full,t)[1]
                for x in a:
                    if x in b:print(f'  {x} over {t}: {L[i]} less {L[j]}: {a[x]-b[x]:+.0f} +/- {sp([excess(q[L[i]],rt,t)[1][x]-excess(q[L[j]],rt,t)[1][x] for rt,q in BS]):.0f}')
    # The line of docs/the-lab.md: first clock less second clock, for today's main.
    if len(L)==2 and 'main' in T and 'rofChade-3.1' in base[L[0]] and 'rofChade-3.1' in base[L[1]]:
        ch=lambda p,q,rt,x:excess(p,rt,'main')[1][x]-excess(q,rt,'main')[1][x]
        ok={1:[],-1:[]};print(f'\nTHE LINE, {L[0]} less {L[1]}, today\'s main')
        for x in STRONG:
            f=lambda p,q,rt:ch(p,q,rt,x);g=lambda p,q,rt:f(p,q,rt)-ch(p,q,rt,'rofChade-3.1')
            v,m=f(base[L[0]],base[L[1]],full),sp([f(q[L[0]],q[L[1]],rt) for rt,q in BS])
            w,n=g(base[L[0]],base[L[1]],full),sp([g(q[L[0]],q[L[1]],rt) for rt,q in BS])
            print(f'  {x}: change {v:+.0f} +/- {m:.0f}; beyond the control {w:+.0f} +/- {n:.0f}')
            for s in ok:ok[s].append(s*v>=20 and s*v>m and s*w>n)
        print('  READING:','behind when there is little time (to be confirmed on new openings)' if all(ok[1]) else 'behind when there is more time (to be confirmed on new openings)' if all(ok[-1]) else 'no weak step shown (one of the two strong engines meets it: ask for a third)' if any(ok[1]) or any(ok[-1]) else 'no weak step shown')
