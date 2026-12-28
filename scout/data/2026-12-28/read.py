import numpy as np,sys
C='depth r delta act n quiet pv cut imp oppw unsure inch gives hist change sbelow prevcap red killer see danger tt first cost high full'.split()
B=[(3,5,512),(6,8,128),(9,11,48),(12,99,48)]
def load(fs):
    out=[]
    for f in fs:
        X=np.array([l.split() for l in open(f) if len(l.split())==26],dtype=np.int64);h=len(X)//2;out+=[X[:h],X[h:]]
    return out
g=lambda X,c:X[:,C.index(c)]
def means(X):
    """for each band: rows usable, act -> (cost, missed)"""
    return X
def stats(X,cap,mask):
    r={}
    for b,(lo,hi,w) in enumerate(B):
        base=(g(X,'depth')>=lo)&(g(X,'depth')<=hi)&(g(X,'r')+1<=g(X,'depth')-2)
        for a in(-1,0,1):
            m=base&(g(X,'act')==a);k=m&mask
            c=np.minimum(X[k][:,C.index('cost')],cap[b]);mi=(X[k][:,-1]==1)&(X[k][:,-2]==0)
            r[b,a]=(k.sum(),m.sum(),c.sum(),mi.sum())
    return r
def worth(parts,rules,cap,which=None):
    """rules: list of (mask function, step). Net worth in % of all late-move cost, by the break-even price of all moves together."""
    U=[stats(X,cap,np.ones(len(X),bool)) for X in parts];out=[]
    tot=0;net=0;detail=[]
    for b,(lo,hi,w) in enumerate(B):
        s=lambda st,a:[sum(q[b,a][i] for q in st) for i in range(4)]
        z,m,p=s(U,0),s(U,-1),s(U,1)
        if min(z[0],m[0],p[0])<500:continue
        c0,cm,cp=[x[2]/x[0] for x in(z,m,p)];e0,em,ep=[x[3]/x[0] for x in(z,m,p)]
        price=(cm-cp)/max(ep-em,1e-9)        # positions per missed good move, over two plies
        tot+=w*c0*z[0]
        for f,step in rules:
            G=[stats(X,cap,f(X)) for X in parts];gz,gs=s(G,0),s(G,step)
            if gz[0]<50 or gs[0]<50:continue
            dc=gs[2]/gs[0]-gz[2]/gz[0];de=gs[3]/gs[0]-gz[3]/gz[0];share=gz[0]/z[0]
            v=share*(-price*de-dc)*w*z[0];net+=v;detail.append((lo,step,share,dc,100*de,price,v))
    return 100*net/tot,[(d[0],d[1],round(d[2],3),round(d[3],1),round(d[4],3),round(d[5]),round(100*d[6]/tot,2)) for d in detail]
def report(fs,which):
    P=load(fs);A=np.vstack(P);cap=[np.quantile(g(A,'cost')[(g(A,'depth')>=lo)&(g(A,'depth')<=hi)],.999) if ((g(A,'depth')>=lo)&(g(A,'depth')<=hi)).sum()>100 else 1e9 for lo,hi,w in B]
    print(len(A),'moves')
    for b,(lo,hi,w) in enumerate(B):
        U=[stats(X,cap,np.ones(len(X),bool)) for X in P];x=[[sum(q[b,a][i] for q in U) for i in range(4)] for a in(-1,0,1)]
        print('depth %d-%d:'%(lo,hi),' | '.join('%+d ply: %d moves, cost %.1f, missed %.2f%%'%(a,y[0],y[2]/max(1,y[0]),100*y[3]/max(1,y[0])) for a,y in zip((-1,0,1),x)))
    rng=np.random.default_rng(5)
    for nm,rules in which.items():
        v,d=worth(P,rules,cap);bs=[worth([P[i] for i in rng.integers(0,len(P),len(P))],rules,cap)[0] for _ in range(60)]
        print('%-44s net worth %+6.2f%% of the late-move cost (+/- %.2f)'%(nm,v,1.96*np.std(bs)));
        for q in d:print('        ',q)
ok=lambda X:(g(X,'change')!=9999)&(g(X,'quiet')==1);Q=lambda X:g(X,'quiet')==1;N=lambda X:g(X,'quiet')==0
R={'after-look (known +7.8)':[(lambda X:ok(X)&(g(X,'change')<=-100),1),(lambda X:ok(X)&(g(X,'change')>-20),-1)],
 'exchange-reductions (known -1.9)':[(lambda X:N(X)&(g(X,'see')==0),1),(lambda X:N(X)&(g(X,'see')==1),-1)],
 'not improving: one less (known -5.5)':[(lambda X:(g(X,'imp')==0),-1)],
 'unsure: one more (known -10.8)':[(lambda X:(g(X,'unsure')==1),1)],
 'BLIND quiet-after-capture: one more':[(lambda X:Q(X)&(g(X,'prevcap')==1),1)],
 'BLIND no-double-discount: one less':[(lambda X:Q(X)&(g(X,'red')>0),-1)]}
if __name__=='__main__':report(sys.argv[1:],R)
