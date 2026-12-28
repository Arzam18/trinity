import numpy as np,sys
C='depth r n quiet pv cut imp oppw unsure inch gives h0 h1 h2 change sbelow below thcap thmove prevcap red killer see danger piece ply raised ttd margin cost redhigh full'.split()
Xs=[np.loadtxt(f,dtype=np.int64) for f in sys.argv[1:]];g=lambda X,c:X[:,C.index(c)]
def tab(nm,col,E,flt):
    print('\n'+nm)
    for a,b in zip(E,E[1:]):
        q=[X[flt(X)&(g(X,col)>=a)&(g(X,col)<b)] for X in Xs];n=sum(map(len,q))
        if n<400 or min(map(len,q))<30:continue
        go=np.array([x[:,-1].mean() for x in q])*100;mi=np.array([((x[:,-1]==1)&(x[:,-2]==0)).mean() for x in q])*100
        print('  %6d..%-6d n %7d good %5.2f%% +/- %.2f missed %5.2f%% +/- %.2f shortened %.1f  nodes full %.0f'%(a,b,n,go.mean(),1.6*go.std(ddof=1),mi.mean(),1.6*mi.std(ddof=1),np.mean([g(x,'r').mean() for x in q]),np.mean([g(x,'cost').mean() for x in q])))
for lo,hi in((8,10),(10,12),(12,15),(15,99)):
    f=lambda X:(g(X,'depth')>=lo)&(g(X,'depth')<hi);print('\n#### depth',lo,hi-1,'n',sum(f(X).sum() for X in Xs))
    tab('near miss: result of the short search against the target (quiet and captures)','margin',[-3001,-300,-150,-80,-40,-20,-10,-5,-1,1,20,3001],lambda X:f(X)&(g(X,'redhigh')==0))
for nm,col,E in(('change','change',[-9000,-200,-100,-50,-20,0,20,9000]),('parent shortened','red',[0,1,2,3,4,10]),('opponent just captured','prevcap',[0,1,2]),('unsure','unsure',[0,1,2]),('sees','see',[0,1,2]),('cut','cut',[0,1,2]),('ply','ply',[0,3,6,10,15,25,60]),('hash depth','ttd',[-1,0,3,6,9,12,60])):
    tab(nm+' (quiet, depth 12+)',col,E,lambda X:(g(X,'depth')>=12)&(g(X,'quiet')==1))
