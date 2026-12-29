import glob,numpy as np
R=[];C=[];H=[]
for f in sorted(glob.glob('p?.txt')):
    for l in open(f):
        a=l.split()
        try:v=list(map(int,a[1:]))
        except ValueError:continue
        if a[0]=='R' and len(v)==8:R.append(v)
        elif a[0]=='C' and len(v)==6:C.append(v)
        elif a[0]=='H' and len(v)==4:H.append(v)
R,C,H=map(np.array,(R,C,H));print('ended on a stored result: no move, capture, quiet; searched quiet cut-offs:',H.sum(0))
d,r,q,n,s0,s1,c,x=R.T
print('\nR: late moves, by worked-out shortening; "turns good" = not above the target now, above it with one more ply')
for lo,hi in((3,6),(7,9),(10,99)):
    D=(d>=lo)&(d<=hi)
    for qq in(1,0):
        for a,b in((-99,-3),(-2,-2),(-1,-1),(0,0),(1,1)):
            m=D&(q==qq)&(r>=a)&(r<=b)
            if m.sum()<200:continue
            t=m&(s0==0);g=(s1[t]==1);k=g.mean()
            print('depth %d-%d %s r %3d..%2d n %6d good now %5.1f%% turns good %5.2f%% +/- %.2f  turns bad %5.1f%%  extra positions %6.0f (now %5.0f)  extra per found %7.0f'%(lo,hi,'quiet  ' if qq else 'capture',a,b,m.sum(),100*s0[m].mean(),100*k,196*(k*(1-k)/t.sum())**.5,100*(s1[m&(s0==1)]==0).mean() if (m&(s0==1)).any() else 0,x[t].mean(),c[m].mean(),x[t].sum()/max(1,g.sum())))
d,g,n,pv,s,c=C.T
print('\nC: captures, non-main line, by (evaluation + piece won - target)')
for lo,hi in((1,2),(3,5),(6,9)):
    D=(d>=lo)&(d<=hi)&(pv==0)
    for a,b in((-9999,-600),(-600,-400),(-400,-300),(-300,-200),(-200,-100),(-100,0),(0,9999)):
        m=D&(g>=a)&(g<b)
        if m.sum()<100:continue
        k=s[m].mean();print('depth %d-%d gap %5d..%5d n %6d (%4.1f%%) good %5.2f%% +/- %.2f, work %4.1f%%, positions each %5.0f, per good %7.0f'%(lo,hi,a,b,m.sum(),100*m.sum()/D.sum(),100*k,196*(k*(1-k)/m.sum())**.5,100*c[m].sum()/c[D].sum(),c[m].mean(),c[m].sum()/max(1,s[m].sum())))
