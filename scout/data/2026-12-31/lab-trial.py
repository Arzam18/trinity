"""Made-up pool files with known strengths, to try lab-read.py. Usage: lab-trial.py <new empty folder> <planted points>"""
import sys,random,os
out,plant=sys.argv[1],float(sys.argv[2]);os.makedirs(out,exist_ok=True);rng=random.Random(int(plant)+9)
CC={'akimbo':3473,'Patricia':3487,'Bread':3519,'Prune':3543,'Hobbes':3610,'rofChade-3.1':3525,'RubiChess-20240112':3561,'Alexandria-9.1.0':3606,'base-1226b':3550}
OPP=[('akimbo','akimbo-1.0.0'),('Patricia','Patricia-5.1'),('Bread','Bread-4.0.0'),('Prune','Prune-4.0.1'),('Hobbes','Hobbes-4.0')]
def side(a,b,n,k,short):
    s=lambda x:k*(CC[x]-3520)+(plant if short and x in('Hobbes','Alexandria-9.1.0') else 0)+J[x]
    e=1/(1+10**((s(b)-s(a))/400));d=.55*4*e*(1-e);w=e-d/2;c=[0,0,0]
    for _ in range(n):
        u=rng.random();c[0 if u<w else 2 if u<w+d else 1]+=1
    return c
J={x:rng.gauss(0,8) for x in CC};no=1
for short,k,n in((True,1.5,1800),(False,1.2,420)):
    for b,c in(('base-1226b','Alexandria-9.1.0'),('rofChade-3.1','RubiChess-20240112')):
        N=2700 if not short and b=='base-1226b' else n
        f=lambda x:x if x.startswith('base') else 'engine:'+x
        t=f"Test: '{f(c)}' against '{f(b)}', made up\n"
        for o,l in OPP:t+='vs %s: base W %d / L %d / D %d; candidate W %d / L %d / D %d; made up\n'%((l,)+tuple(side(b,o,N,k,short))+tuple(side(c,o,n,k,short)))
        open(f'{out}/pool-{no}.txt','w').write(t);no+=1
