import math,random,collections as C
P=lambda s:1/(1+math.exp(-max(-3000,min(3000,s))/309));R=[]
for i in range(4):
    for l in open(f'err.{i}'):
        k,g,a,b,f=l.split(' ',4);a,b=int(a),int(b);bd,stm,cr=f.split()[:3];R.append((k,g,abs(P(a)-P(b)),sum(c.isalpha() for c in bd),abs(b),sum(c in'pP' for c in bd),cr!='-',P(a)-P(b)))
def boot(rows,fn):
    d=C.defaultdict(list)
    for r in rows:d[r[1]].append(r)
    ks=list(d);v=[]
    random.seed(2)
    for _ in range(300):
        s=[r for k in random.choices(ks,k=len(ks)) for r in d[k]];v.append(fn(s))
    v.sort();return v[7],v[292]
e=lambda s:100*sum(r[2] for r in s)/max(1,len(s))
m=lambda s,i:sum(r[i] for r in s)/len(s)
for k in('random','real','outside'):
    s=[r for r in R if r[0]==k];lo,hi=boot(s,e)
    print('%-8s n %d, mistake %.2f points (%.2f to %.2f); pieces %.1f pawns %.1f castling still possible %.0f%% level within 0.50: %.0f%%, beyond 3.00: %.0f%%'%(k,len(s),e(s),lo,hi,m(s,3),m(s,5),100*m(s,6),100*sum(r[4]<=50 for r in s)/len(s),100*sum(r[4]>300 for r in s)/len(s)))
B=[(p,q) for p in((2,10),(11,18),(19,26),(27,32)) for q in((0,50),(51,150),(151,400),(401,9999))]
def matched(k):
    w=C.Counter();out=0;tot=0
    for b in B:
        t=lambda r:b[0][0]<=r[3]<=b[0][1] and b[1][0]<=r[4]<=b[1][1]
        x=[r for r in R if r[0]==k and t(r)];y=[r for r in R if r[0]=='random' and t(r)];z=[r for r in R if r[0]=='outside' and t(r)]
        if len(x)>=8 and len(y)>=8:n=len(z);out+=n*(e(x)-e(y));tot+=n
    return out/max(1,tot)
for k in('real','outside'):print('same pieces and size of score:',k,'minus random %+.2f points'%matched(k))
for b in((0,50),(51,150),(151,400),(401,9999)):
    print(b,{k:'%.2f (n %d)'%(e(s),len(s)) for k in('random','real','outside') for s in[[r for r in R if r[0]==k and b[0]<=r[4]<=b[1]]]})
for b in((2,10),(11,18),(19,26),(27,32)):
    print('pieces',b,{k:'%.2f (n %d)'%(e(s),len(s)) for k in('random','real','outside') for s in[[r for r in R if r[0]==k and b[0]<=r[3]<=b[1]]]})
