import numpy as np,sys,io
import pandas as pd
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,sys.argv[0].rsplit('/',1)[0])
from read import C,B,R
K=12
def table(job):
    """per chunk, band, act: all moves (count,cost,missed) and the same for each rule's group. Costs capped at the band's 99.9th centile."""
    f=job
    X=pd.read_csv(f,sep=' ',header=None,names=C,dtype=np.int32,on_bad_lines='skip').values
    return X
def main(fs,rules):
    with ProcessPoolExecutor(4) as e:Xs=list(e.map(table,fs))
    i=C.index;cap=[]
    A=np.concatenate([x[:,[i('depth'),i('cost')]] for x in Xs])
    for lo,hi,w in B:
        m=(A[:,0]>=lo)&(A[:,0]<=hi);cap.append(np.quantile(A[m,1],.999) if m.any() else 1)
    print(len(A),'moves')
    names=list(rules);G=[(n,f,s) for n in names for f,s in rules[n]]
    T=np.zeros((len(Xs)*K,3,3,1+len(G),3))
    for a,X in enumerate(Xs):
        ch=np.arange(len(X))*K//len(X);d=X[:,i('depth')];band=np.select([(d>=lo)&(d<=hi) for lo,hi,w in B],[0,1,2,3],9)
        use=X[:,i('r')]+1<=d-2
        capv=np.array(cap+[1]*6)[band];c=np.minimum(X[:,i('cost')],capv);mi=(X[:,i('full')]==1)&(X[:,i('high')]==0)
        for g in range(1+len(G)):
            m=use if g==0 else use&G[g-1][1](X)
            for b in range(4):
                k=m&(band==b);key=ch[k]*3+X[k,i('act')]+1
                if b==0 and T.shape[1]==3:pass
                for q,v in enumerate((np.ones(k.sum()),c[k],mi[k])):
                    TT[a*K:(a+1)*K,b,:,g,q]+=np.bincount(key,v,minlength=3*K).reshape(K,3)
    return G,names
def worth(S,G,nm):
    tot=net=0;det=[]
    for b,(lo,hi,w) in enumerate(B):
        z,m,p=S[b,1,0],S[b,0,0],S[b,2,0]
        if min(z[0],m[0],p[0])<500:continue
        price=(m[1]/m[0]-p[1]/p[0])/max(p[2]/p[0]-m[2]/m[0],1e-9);tot+=w*z[1]
        for g,(n,f,s) in enumerate(G):
            if n!=nm:continue
            a,c=S[b,1,g+1],S[b,1+s,g+1]
            if a[0]<50 or c[0]<50:continue
            dc=c[1]/c[0]-a[1]/a[0];de=c[2]/c[0]-a[2]/a[0];v=(-price*de-dc)*w*a[0];net+=v;det.append((lo,s,round(a[0]/z[0],3),round(dc,2),round(100*de,3),round(price),v))
    return 100*net/tot,[d[:-1]+(round(100*d[-1]/tot,2),) for d in det]
if __name__=='__main__':
    fs=sys.argv[1:];g=sum(len(v) for v in R.values());TT=np.zeros((len(fs)*K,4,3,1+g,3))
    G,names=main(fs,R);S=TT.sum(0);rng=np.random.default_rng(5)
    for b,(lo,hi,w) in enumerate(B):print('depth %d-%d:'%(lo,hi),' | '.join('%+d: %d, cost %.1f, missed %.3f%%'%(a-1,S[b,a,0,0],S[b,a,0,1]/max(1,S[b,a,0,0]),100*S[b,a,0,2]/max(1,S[b,a,0,0])) for a in range(3)))
    for n in names:
        v,d=worth(S,G,n);bs=[worth(TT[rng.integers(0,len(TT),len(TT))].sum(0),G,n)[0] for _ in range(300)]
        print('%-42s net worth %+6.2f%% of late-move cost (+/- %.2f)'%(n,v,1.96*np.std(bs)))
        for q in d:print('    depth from %d, step %+d, share %.3f, extra cost %+.2f, missed %+.3f%%, price %d -> %+.2f%%'%q)
