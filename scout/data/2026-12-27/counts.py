import numpy as np,sys
COL=dict(
 R='depth cut imp oppw unsure sur ssur since prevcap parred tt own their count y'.split(),
 N='depth cut imp oppw unsure sur ssur since prevcap parred tt own their count r y'.split(),
 Q='depth n lmp pv cut imp oppw unsure below sbelow prevcap parred left h0 h1 h2 ch see0 recap gives change danger piece y'.split(),
 S='depth n lmrd pv cut imp oppw unsure below sbelow prevcap parred zero h0 h1 h2 ch see0 recap gives change danger piece y'.split(),
 C='depth r n pv cut imp oppw unsure below sbelow parred ch see0 recap gives change piece victim red y'.split())
COL['B']=COL['S']
def load(files):
    D={k:[] for k in COL}
    for f in files:
        T={k:[] for k in COL}
        for l in open(f):T[l[0]].append(l[2:].split())
        for k in COL:D[k].append(np.array(T[k],dtype=np.int32))
    return D
def bins(col,X):
    v=X[:,col]
    return v
if __name__=='__main__':
    D=load(sys.argv[2:]);k=sys.argv[1];C=COL[k];Xs=D[k]
    tot=sum(map(len,Xs));print(k,tot,'checked, wrong %.2f%%'%(100*np.mean([X[:,-1].mean() for X in Xs])))
    edges=dict(sur=[0,20,50,100,150,200,300,500],ssur=[-9000,0,20,50,100,200,400],since=[-9000,-100,-30,0,30,100,300,9000],below=[-9000,-400,-200,-100,-50,0,100,9000],sbelow=[-9000,-400,-200,-100,-50,0,100,9000],change=[-9000,-200,-100,-50,-20,0,20,9000],
        h0=[-20000,-8000,-4000,-1000,0,2000],h1=[-20000,-4000,-1000,0,500,2000],h2=[-20000,-4000,-1000,0,500,2000],ch=[-20000,-8000,-3000,-500,500,3000],count=[0,8,14,20,26,33],n=[0,2,4,7,11,16,25,99],left=[0,3,8,15,25,99],depth=[1,2,3,4,5,6,8,11,99])
    for c in C[:-1]:
        i=C.index(c);v=np.concatenate([X[:,i] for X in Xs]);u=np.unique(v)
        if c in edges:
            e=edges[c];G=[(a,b,'%d..%d'%(a,b)) for a,b in zip(e,e[1:])]
        else:G=[(a,a+1,str(a)) for a in u[:9]]
        out=[]
        for a,b,l in G:
            q=[X[(X[:,i]>=a)&(X[:,i]<b),-1] for X in Xs];n=sum(map(len,q))
            if n<tot*.003 or min(map(len,q))<50:continue
            m=np.array([x.mean() for x in q])*100;out.append('%s: %.0f%% %.2f±%.2f'%(l,100*n/tot,m.mean(),1.6*m.std(ddof=1)))
        if len(out)>1:print('  %-8s'%c,' | '.join(out))
