import sys,re,numpy as np
from raw2 import COL,load
src=open('../fit.py').read();i=src.index('def fit(M,y):');j=src.index('R=[]');exec(src[i:j])
def dum(v,edges,nm):return {('%s %d..%d'%(nm,a,b)):((v>=a)&(v<b))*1. for a,b in zip(edges,edges[1:])}
def feats(k,X):
    g=lambda c:X[:,COL[k].index(c)].astype(float);F={}
    if k in'RN':
        F.update(dum(g('depth'),[2,3,4,5,6,8,11,99],'depth'))
        s=g('sur');F['log surplus']=np.log(np.maximum(s,0)+10);F['surplus/100']=np.clip(s,0,600)/100
        F['surplus from the hash score/100']=np.clip(s-g('ssur'),-300,300)/100
        for c in('cut','imp','oppw','unsure','prevcap'):F[c]=g(c)
        x=g('since');F['their last move changed /100']=np.where(x!=9999,np.clip(x,-300,300)/100,0)
        F['node was shortened, per ply']=np.minimum(g('parred'),4);F['hash move quiet']=(g('tt')==1)*1.;F['hash move capture']=(g('tt')==2)*1.
        F['own pieces attacked 1']=(g('own')==1)*1.;F['own pieces attacked 2+']=(g('own')>=2)*1.
        F['their pieces attacked 1']=(g('their')==1)*1.;F['their pieces attacked 2+']=(g('their')>=2)*1.;F['pieces/8']=g('count')/8
    else:
        F.update(dum(g('depth'),[2,3,4,5,6,8,11,99],'depth'));F['log move no.']=np.log(g('n')+1)
        if k=='C':F.update(dum(g('r'),[2,3,4,9],'r'))
        if k in'SB':F['lmr depth/size']=g('lmrd')
        for c in('pv','cut','imp','oppw','unsure','see0','recap','gives'):F[c]=g(c)
        if k!='C':F['prevcap']=g('prevcap')
        F['node was shortened, per ply']=np.minimum(g('parred'),4)
        b=g('below');ok=b!=9999;F['eval below target /100']=ok*np.clip(b,-600,300)/100;F['below 200+']=ok*(b<-200)*1.
        x=g('change');F['after-look /100']=np.where(x!=9999,np.clip(x,-400,300)/100,0);F['no after-look']=(x==9999)*1.
        if k in'QS':
            for c in('h0','h1','h2'):F[c+' /7860']=g(c)/7860
            F['leaves attacked']=(g('danger')>=2)*1.;F['goes to attacked']=(g('danger')%2==1)*1.
        else:F['capture history /7860']=g('ch')/7860
        if k=='Q':F['by move count, not evaluation']=g('lmp')
    return np.column_stack([np.ones(len(X))]+list(F.values())),['const']+list(F)
D=load(sys.argv[2:])
for k in sys.argv[1]:
    W=[];sh=0;tot=0
    for X in D[k]:
        if len(X)>250000:X=X[:250000]
        M,nm=feats(k,X)
        if k=='C':
            pass
        W.append(fit(M,X[:,-1].astype(float)));sh=sh+M.sum(0);tot+=len(X)
    W=np.array(W);m=W.mean(0);se=W.std(0,ddof=1)/2
    print('\n==',k,tot)
    for i,n in enumerate(nm):
        if i and not n.startswith('depth'):print('  %-34s %+.2f +/- %.2f  (share %.0f%%)'%(n,m[i],3.18*se[i],100*sh[i]/tot))
