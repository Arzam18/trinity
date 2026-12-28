"""Study "how we measure", paper work on finished results (no games; pool #12 not opened).
1. What the changes between 1.0.0 and 1.2.0 read when they were merged, all at 8+0.08.
2. Step 0.4 of the plan: the ratio slow/fast with its margin.
3. What reading rule C can decide in step 2 at the planned size. Margins are 95%."""
import math, random
Q = lambda v: math.sqrt(sum(x*x for x in v))
def ratio(slow, fast):
    """Fieller interval of sum(slow)/sum(fast)."""
    s, a = sum(x for x,_ in slow), Q([m for _,m in slow]); f, b = sum(x for x,_ in fast), Q([m for _,m in fast])
    A, B, C = f*f-b*b, -2*s*f, s*s-a*a; d = math.sqrt(B*B-4*A*C)
    return s, a, f, b, s/f, (-B-d)/(2*A), (-B+d)/(2*A)
P = lambda n, r: print('%s: slow %+.1f +/- %.1f, fast %+.1f +/- %.1f, ratio %.2f (%.2f to %.2f)' % ((n,)+r))
M = [('combo #19',5.64,3.74),('tm-reserve #27',-.85,3.71),('speed-picker #38',21.45,3.83),('no-razor #49',58.33,6.91),
     ('speed-pick2 #60',5.27,4.46),('no-qsfut #61',59.76,6.76),('fut-wide #66',5.75,3.75),('nonpawn-corr2 #75',3.55,2.62),
     ('quiet-skip #87',1.72,2.55),('tm-floor2 #94',4.11,2.59),('long900 #103',7.03,3.90),('wdl25-900 #132',5.54,3.80)]
S, SM = sum(x for _,x,_ in M), Q([m for *_,m in M]); T = [m for m in M if m[0].startswith('no-')]
print('1. %d merged changes, self-play 8+0.08, added up: %+.0f +/- %.0f; the two removals %+.0f, the other ten %+.0f' % (len(M), S, SM, sum(x for _,x,_ in T), S-sum(x for _,x,_ in T)))
for n, g, m in (('10+0.1 PC',111,4),('40/60 PC',63,20),('40/300 PC',54,16),('CCRL',-5,46)): P('   against rated engines, '+n, ratio([(g,m)],[(S,SM)]))
F = {'attack-history':((11.10,5.55),(15.76,3.74)),'opponent-worse':((1.16,5.52),(4.14,2.15)),'after-look':((2.32,5.67),(7.80,3.74))}
G = {'first tune (30+0.3)':((8.69,6.28),(11.20,3.93)),'combo (40/20)':((4.05,9.29),(5.64,3.74))}
print('2. self-play, slow against fast')
P('   60+0.6, three changes', ratio(*zip(*F.values()))); P('   with the first tune and combo, five', ratio(*zip(*{**F,**G}.values())))
for sd in (4, 8):  # fast readings pulled in for having been picked, if true gains have mean 0 and this spread
    sh = [(x*sd**2/(sd**2+(m/1.96)**2), m) for x,m in [v[1] for v in F.values()]]
    P('   60+0.6, fast readings pulled in (spread %d)' % sd, ratio([v[0] for v in F.values()], sh))
print('3. rule C, 800 games a version at 40/300 and 2,000 at 10+0.1, three pairs')
def pm(n, d, p=.52): v = p*(1-p)-d/4; return 1.96*math.sqrt(2*v/n)*400/math.log(10)/(p*(1-p))
D = 5.06; a, b, c = pm(800,.76)/3**.5, pm(2000,.60)/3**.5, 7
def corr(g3, g1):
    v = [g3-(g1-g3)/D*k for k in (1,1.5)]+[g3*(g3/g1)**(k/D) if min(g3,g1)>0 else g3 for k in (1,1.5)]
    return (max(v)+min(v))/2, (max(v)-min(v))/2
def margin(g3, g1):
    m0, h = corr(g3,g1); d3 = corr(g3+1,g1)[0]-m0; d1 = corr(g3,g1+1)[0]-m0
    return m0, Q([d3*a, d1*b, c])+h
g = 86/(1-.144)**1.38
print('   margins on the mean of three: 40/300 %.1f, 10+0.1 %.1f, CCRL %d; corrected margin at the expected gaps %.1f' % (a,b,c,margin(g, g/(1-.144)**D)[1]))
random.seed(1227)
for bias in (0,10,20,30,40):
    n = {'line not met':0,'clock':0,'method':0,'cannot tell':0}
    for _ in range(20000):
        g3 = random.gauss(g+bias, a/1.96); g1 = random.gauss(g/(1-.144)**D+bias, b/1.96); cc = random.gauss(86, c/1.96)
        m0, m = margin(g3, g1); e = g3-cc
        k = 'line not met' if e < max(20, Q([a,c])) else 'cannot tell' if m > 20 else 'method' if m0-cc > m else 'clock'
        n[k] += 1
    print('   true fault of the method %2d (on top of the clock): ' % bias + ', '.join('%s %.0f%%' % (k, v/200) for k, v in n.items()))
print('   where the corrected margin comes from, by how fast the outside engines\' gaps shrink (share lost each doubling):')
def parts(l, N3=800, N1=2000):
    global a, b
    a, b = pm(N3,.76)/3**.5, pm(N1,.60)/3**.5; g3 = 86/(1-l)**1.25; g1 = g3/(1-l)**D; m0, h = corr(g3,g1)
    return g1, g3, m0, h, margin(g3,g1)[1]
for l in (0, .05, .10, .144): print('     %4.1f%%: gaps %.0f and %.0f, corrected %.0f, half the spread of the four %.1f, whole margin %.1f' % ((100*l,)+parts(l)))
print('   whole margin with more games at 40/300 a version (loss 10% / 14.4% a doubling): ' + ', '.join('%d: %.0f / %.0f' % (n, parts(.10,n)[4], parts(.144,n)[4]) for n in (800,1200,1600,2400)))

a, b = pm(800,.76)/3**.5, pm(2000,.60)/3**.5
l = .10; g = 86/(1-l)**1.25; print('   the same chances if the outside engines lose 10% a doubling:')
for bias in (0,20,30,40):
    n = {'line not met':0,'clock':0,'method':0,'cannot tell':0}
    for _ in range(20000):
        g3 = random.gauss(g+bias, a/1.96); g1 = random.gauss(g/(1-l)**D+bias, b/1.96); cc = random.gauss(86, c/1.96)
        m0, m = margin(g3, g1); e = g3-cc
        n['line not met' if e < max(20, Q([a,c])) else 'cannot tell' if m > 20 else 'method' if m0-cc > m else 'clock'] += 1
    print('     true fault %2d: ' % bias + ', '.join('%s %.0f%%' % (k, v/200) for k, v in n.items()))
print('4. proposed rule E, share of the 10+0.1 gap kept at 40/300')
r = lambda x, xm, y, ym: (x/y, x/y*Q([xm/x, ym/y]))
t0, t1 = r(54,16,111,4), r(54,12,107,4.6)
print('   Trinity today %.2f +/- %.2f; with step 1\'s 1,600 games a version about +/- %.2f' % (t0+t1[1:]))
for l in (.05,.10,.144):
    g1, g3 = parts(l)[:2]; o = r(g3, pm(800,.76)/3**.5, g1, pm(2000,.60)/3**.5)
    print('   three outside pairs losing %.1f%% a doubling keep %.2f +/- %.2f; difference from Trinity %.2f +/- %.2f' % (100*l, *o, o[0]-t1[0], Q([o[1], t1[1]])))
