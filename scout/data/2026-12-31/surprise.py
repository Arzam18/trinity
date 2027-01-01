import math
P=lambda s:1/(1+math.exp(-max(-3000,min(3000,s))/309));F={}
for w in('random','real'):
    for l in open(f'self-{w}.txt'):
        if l[0]!='G':
            s,f=l.split(' ',1);F[f.strip()]=int(s)
R=[]
for i in range(4):
    for l in open(f'err.{i}'):
        k,g,a,b,f=l.split(' ',4);f=f.strip()
        if k!='outside' and f in F:
            s=F[f]*(1 if f.split()[1]=='w' else -1);R.append((abs(P(s)-P(int(a))),P(s)-P(int(a)),P(int(b))-P(int(a)),k,int(a)))
R.sort(reverse=True);n=len(R);T=sum(r[2]**2 for r in R);L=sum((r[2]-r[1])**2 for r in R)
print(n,'positions; squared error of the first look',round(1e4*T/n,1),'; of the 5,000-position score',round(1e4*L/n,1))
for q in(.05,.1,.2,.4,1):
    s=R[:int(q*n)];print('top %3.0f%% by disagreement (%.1f points and more): holds %.0f%% of the squared error; still there at 300,000: %.0f%%; sign right %.0f%%; removed by learning it %.0f%% of its error'%(100*q,100*s[-1][0],100*sum(r[2]**2 for r in s)/T,100*sum(r[1]*r[2] for r in s)/sum(r[1]**2 for r in s),100*sum(r[1]*r[2]>0 for r in s)/len(s),100*(1-sum((r[2]-r[1])**2 for r in s)/sum(r[2]**2 for r in s))))
s=R[int(.5*n):];print('bottom half: holds %.0f%% of the squared error'%(100*sum(r[2]**2 for r in s)/T))
for th in(1.5,2,2.5,3,3.5,4):
    s=[r for r in R if 100*r[0]<th];print('below %.1f points: %.0f%% of positions, %.0f%% of the squared error; keeping one in three leaves %.0f%% of positions'%(th,100*len(s)/n,100*sum(r[2]**2 for r in s)/T,100-200*len(s)/n/3))
