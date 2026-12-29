import numpy as np,glob
X=np.vstack([np.loadtxt(f,dtype=int) for f in sorted(glob.glob('c?.txt'))])
k,d,s,v,e,n,cap=X.T;v=np.clip(v,-1500,1500)
print(len(X))
for kind,nm in((1,'beat the target'),(0,'fell short')):
    for lo,hi in((1,5),(6,8),(9,99)):
        m=(k==kind)&(d>=lo)&(d<=hi)
        print('\n%s, depth %d-%d, n %d'%(nm,lo,hi,m.sum()))
        a=abs(s[m]);w=a<600
        # robust share: slope through medians/means by band
        for b0,b1 in((0,1),(1,10),(10,25),(25,50),(50,100),(100,200),(200,400),(400,900)):
            q=m&(abs(s)>=b0)&(abs(s)<b1)
            if q.sum()<60:continue
            sg=1 if kind else -1
            x=sg*s[q];y=sg*v[q];se=y.std()/q.sum()**.5
            ev=sg*e[q];g=ev<5000;print('  short result beyond by %4d..%4d (mean %5.0f) n %5d: deeper result beyond by mean %6.1f +/- %.1f, median %5.0f; static eval beyond by median %5.0f; deeper on the other side %.0f%%'%(b0,b1,x.mean(),q.sum(),y.mean(),1.96*se,np.median(y),np.median(ev[g]),100*(y<0).mean()))
