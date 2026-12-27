"""Paper check of the measuring plan's lines (no games): what can each line show?
Margins are 95%. Input: the results known on 27 December before pool #12 (60+0.6) was read."""
import math
Phi=lambda z:.5*(1+math.erf(z/math.sqrt(2)))
def fit(P,x0):
    w=[(1.96/m)**2 for _,_,m in P];S=sum(w);mx=sum(a*p[0] for a,p in zip(w,P))/S;my=sum(a*p[1] for a,p in zip(w,P))/S
    sxx=sum(a*(p[0]-mx)**2 for a,p in zip(w,P));b=sum(a*(p[0]-mx)*(p[1]-my) for a,p in zip(w,P))/sxx
    return b,1.96/math.sqrt(sxx),my+b*(x0-mx),1.96*math.sqrt(1/S+(x0-mx)**2/sxx),sum(a*(p[1]-my-b*(p[0]-mx))**2 for a,p in zip(w,P))
L=lambda a,b:math.log2(a/b)
t=lambda base,inc,n=80:base/n+inc
s=t(10,.1)
print('seconds a move, 80 moves: 10+0.1 %.3f, 60+0.6 %.2f, 300+3 %.2f, 40/60 1.5, 40/300 7.5'%(s,t(60,.6),t(300,3)))
print('doublings over 10+0.1: 60+0.6 %.2f, 300+3 %.2f, 40/60 %.2f, 40/300 %.2f'%(L(t(60,.6),s),L(t(300,3),s),L(1.5,s),L(7.5,s)))
pc=[(0,111,4),(L(1.5,s),63,20),(L(7.5,s),54,16)];xc=L(7.5,s)+L(2.6,1)
b,bm,y,ym,c=fit(pc,xc);print('PC, straight line in doublings: %.1f +/- %.1f a doubling; at CCRL (%.1f doublings) %+.0f +/- %.0f; chi2 %.1f on 1'%(b,bm,xc,y,ym,c))
P=[(x,math.log(g),m/g) for x,g,m in pc];b,bm,y,ym,c=fit(P,xc);print('PC, same share lost each doubling: %.1f%%; at CCRL %+.0f (%+.0f to %+.0f); chi2 %.1f on 1'%(100*(math.exp(b)-1),math.exp(y),math.exp(y-ym),math.exp(y+ym),c))
print('--- step 1 on GitHub, if the margins are 4.6, 12, 12')
for sp in(1.0,1.46):
    x=L(t(300,3),s)+L(2.6*7.5/(t(300,3)*sp),1);b,bm,y,ym,c=fit([(0,107,4.6),(L(t(60,.6),s),80,12),(L(t(300,3),s),50,12)],x)
    print('  GitHub speed %.2f of the PC under load: CCRL %.1f doublings beyond 300+3; projection at the forecasts %+.0f +/- %.0f'%(sp,x-L(t(300,3),s),y,ym))
print('--- chance that a line fires, by the true drop')
def fire(true,line,m):return 1-Phi((max(line,m)-true)/(m/1.96))
m=math.hypot(4.6,12);print('  thinking time (drop from 10+0.1 to 300+3, margin %.0f):'%m,{d:round(fire(d,25,m),2) for d in(15,25,35,45,57)})
m=math.hypot(12,12);print('  clock type (margin %.0f):'%m,{d:round(1-2*Phi(-0)+fire(d,20,m),2) for d in(0,10,20,30)})
def pair(n,d,p=.52):v=p*(1-p)-d/4;return 1.96*math.sqrt(2*v/n)*400/math.log(10)/(p*(1-p))
a=pair(800,.76);print('step 2: one pair at 800 games a version, 76%% draws: +/- %.0f; mean of three +/- %.0f; with CCRL +/- 7: +/- %.0f'%(a,a/3**.5,math.hypot(a/3**.5,7)))
for n,rows in{'pool #9':[(117.1,11.4),(119.8,11.4),(114.4,10.6),(111.7,10.1),(102.8,10.9)],'pool #11':[(32.2,10.9),(18.2,11.8),(24.7,9.4),(28.6,9.1),(6.1,8.6)]}.items():
    w=[(1.96/m)**2 for _,m in rows];mu=sum(a*g for a,(g,_) in zip(w,rows))/sum(w);c=sum(a*(g-mu)**2 for a,(g,_) in zip(w,rows))
    k=sum(w)-sum(a*a for a in w)/sum(w);tau=math.sqrt(max(0,(c-4)/k));print('  %s: gap differs by opponent, chi2 %.1f on 4, spread beyond chance %.1f -> %.1f on a five-opponent mean (95%%: +/- %.0f)'%(n,c,tau,tau/5**.5,1.96*tau/5**.5))
m=math.hypot(math.hypot(a/3**.5,7),0)
print('  "our measuring is at fault" (mean excess >=20, clear of +/- %.0f), by the true excess:'%m,{d:round(fire(d,20,m),2) for d in(0,10,15,20,25,30,40)})
o=54*(1-(54/111)**(1.38/5.06)) ;print('  excess expected from CCRL\'s longer think alone, for a step like ours: %.0f to %.0f'%(o,1.38*11.4))
print('  the same for the three outside pairs (+62, +97, +100, mean +86): %.0f (straight line) or %.0f (same share)'%(1.38*12.2,86*(1/(1-.144)**1.38-1)))
for nm,g in(('straight line',107-12.2*L(t(60,.6),s)),('same share',107*(1-.144)**L(t(60,.6),s))):print('  60+0.6 expected from the clocks already played, %s: %+.0f'%(nm,g))
print('--- the end question: is what remains at CCRL more than chance?')
for g,gm in((54,16),(37,17),(37,14)):
    for cm in(33,46):d=g+5;q=math.hypot(gm,cm);print('  ours %+d +/- %d against -5 +/- %d: %d +/- %.0f, z %.1f'%(g,gm,cm,d,q,d/q*1.96))
# CCRL's printed margins: 19 for 1.0.0 (kept), 42 for 1.2.0 (shrinks with games)
for N in(105,200,300,500):
    cm=math.hypot(19,42*math.sqrt(105/N));print('  1.2.0 with %d CCRL games: gap margin about %.0f; projection of 37 +/- 14 would differ from -5 by z %.1f'%(N,cm,42/math.hypot(cm,14)*1.96))
