import numpy as np,glob
from raw2 import COL,load
D=load(sorted(glob.glob('a?.txt')));C=COL['C'];g=lambda X,c:X[:,C.index(c)]
def show(nm,f):
    a=[X[f(X)] for X in D['C']];n=sum(map(len,a));tot=sum(map(len,D['C']))
    mi=np.array([((x[:,-1]==1)&(x[:,-2]==0)).mean() for x in a])*100;go=np.array([x[:,-1].mean() for x in a])*100
    print('%-46s share %4.1f%%  good %.2f%%  missed %.2f%%±%.2f  shortened %.2f'%(nm,100*n/tot,go.mean(),mi.mean(),1.6*mi.std(ddof=1),np.mean([g(x,'r').mean() for x in a])))
for lo,hi in((3,99),(6,99)):
    d=lambda X:(g(X,'depth')>=lo)
    print('depth',lo,'+')
    show('loses material',lambda X:d(X)&(g(X,'see0')==0));show('does not',lambda X:d(X)&(g(X,'see0')==1))
    ch=lambda X:g(X,'change');ok=lambda X:ch(X)!=9999
    show('loses, evaluation after it down 1.00+',lambda X:d(X)&(g(X,'see0')==0)&(ch(X)<=-100))
    show('loses, down less or up',lambda X:d(X)&(g(X,'see0')==0)&(ch(X)>-100)&ok(X))
    show('does not lose, down 1.00+',lambda X:d(X)&(g(X,'see0')==1)&(ch(X)<=-100))
    show('does not lose, down less or up 0..1.00',lambda X:d(X)&(g(X,'see0')==1)&(ch(X)>-100)&(ch(X)<100))
    show('does not lose, up 1.00+',lambda X:d(X)&(g(X,'see0')==1)&(ch(X)>=100)&ok(X))
    for e in((-9999,0),(0,100),(100,9000)):
        aft=lambda X:np.where(ok(X)&(g(X,'sbelow')!=9999),ch(X)+g(X,'sbelow'),-99999)
        show('evaluation after it against target %d..%d'%e,lambda X:d(X)&(aft(X)>=e[0])&(aft(X)<e[1])&(aft(X)!=-99999))
# RFP near the margin
C2=COL['R'];h=lambda X,c:X[:,C2.index(c)]
for nm,f in(('cut expected',lambda X:h(X,'cut')==1),('cut not expected',lambda X:h(X,'cut')==0)):
    for lo,hi in((0,50),(50,100),(100,200),(200,900)):
        a=[X[f(X)&(h(X,'sur')>=lo)&(h(X,'sur')<hi),-1] for X in D['R']];print('R',nm,'ahead %d..%d'%(lo,hi),'n',sum(map(len,a)),'wrong %.1f%%'%(100*np.mean([x.mean() for x in a])))
for nm,f in(('only theirs attacked',lambda X:(h(X,'own')==0)&(h(X,'their')>0)),('both',lambda X:(h(X,'own')>0)&(h(X,'their')>0)),('none',lambda X:(h(X,'own')==0)&(h(X,'their')==0)),('only ours attacked',lambda X:(h(X,'own')>0)&(h(X,'their')==0))):
    print('R',nm,end=': ')
    for lo,hi in((0,50),(50,100),(100,200)):
        a=[X[f(X)&(h(X,'cut')==1)&(h(X,'sur')>=lo)&(h(X,'sur')<hi),-1] for X in D['R']];print('ahead %d..%d'%(lo,hi),sum(map(len,a)),'%.1f%%'%(100*np.mean([x.mean() for x in a])),end=' | ')
    print()
