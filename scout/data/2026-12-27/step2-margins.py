"""Study "how we measure": what the referee asked for before any game of step 2 (no games; pools #12, #14, #15 not opened).
The three outside pairs' expected gaps, rule E's real margin, rule C's expected margin. Margins are 95%.
New against record-and-rule-c.py: every pair at its own ratings, against each of the usual five at the level our own
games give them at that clock, and the reading taken as the pool test takes it (Elo of the combined score)."""
import math, random
Q = lambda v: math.sqrt(sum(x*x for x in v)); K = 400/math.log(10)
el = lambda p: 400*math.log10(p/(1-p)); sc = lambda d: 1/(1+10**(-d/400))
D, KS = 5.06, (1, 1.5)                       # doublings 10+0.1 to 40/300; and on to CCRL's think
# scores of 1.0.0 and 1.2.0 (PC, in points of 100) against akimbo, Patricia, Bread, Prune, Hobbes; W L D of 1.2.0
S = {'fast': ((46.9,45.7,46.1,37.1,20.9),(64.9,61.7,62.6,53.2,33.1)), 'slow': ((53.6,50.0,52.1,46.4,31.8),(62.7,61.4,58.5,51.2,38.6))}
W = {'fast': (5869,3312,15819), 'slow': (520,234,2446)}
A = {'fast': (3564-111, 3564), 'slow': (3510, 3564)}   # Trinity's level on the CCRL scale: 1.2.0 the same at both clocks
opp = {c: [sum(A[c][i]-el(S[c][i][k]/100) for i in (0,1))/2 for k in range(5)] for c in S}
def share(c):                                # variance of a game as a share of p(1-p), from the draws
    w, l, d = W[c]; n = w+l+d; p = (w+d/2)/n; return (p*(1-p)-d/n/4)/(p*(1-p))
V = {c: share(c) for c in S}
def side(R, c, n):
    ps = [sc(R-o) for o in opp[c]]; P = sum(ps)/5; v = sum(V[c]*p*(1-p) for p in ps)/5/n
    return el(P), math.sqrt(v)*K/(P*(1-P)), P
PAIRS = [('rofChade 3.0 to 3.1',3462,3524,Q((6,7))),('Alexandria 5.0 to 9.1.0',3509,3606,Q((9,12))),('RubiChess 2022 to 2024',3461,3561,Q((9,7)))]
CC = Q([p[3] for p in PAIRS])/3; T0 = sum(p[2]-p[1] for p in PAIRS)/3
def table(l, n3=800, n1=2000, bias=0, show=False):
    r = []
    for nm, a, b, cm in PAIRS:
        t = b-a; g3 = t/(1-l)**1.25; g1 = g3/(1-l)**D+bias; g3 += bias   # true gaps; a fault of the method adds the same at both clocks
        x3 = [side(b-g3,'slow',n3), side(b,'slow',n3)]; x1 = [side(b-g1,'fast',n1), side(b,'fast',n1)]
        G3, G1 = x3[1][0]-x3[0][0], x1[1][0]-x1[0][0]; m3, m1 = 1.96*Q((x3[0][1],x3[1][1])), 1.96*Q((x1[0][1],x1[1][1]))
        r.append((t,G1,m1,G3,m3))
        if show: print('   %-24s CCRL %+d +/- %.0f | 10+0.1 %+.0f +/- %.0f (scores %.0f%% and %.0f%%) | 40/300 %+.0f +/- %.0f (%.0f%% and %.0f%%)' % (nm,t,cm,G1,m1,100*x1[0][2],100*x1[1][2],G3,m3,100*x3[0][2],100*x3[1][2]))
    return sum(x[1] for x in r)/3, Q([x[2] for x in r])/3, sum(x[3] for x in r)/3, Q([x[4] for x in r])/3
def corr(g3, g1):
    v = [g3-(g1-g3)/D*k for k in KS]+[g3*(g3/g1)**(k/D) if min(g3,g1) > 0 else g3 for k in KS]
    return (max(v)+min(v))/2, (max(v)-min(v))/2
def cm(g1, m1, g3, m3):
    m0, h = corr(g3,g1); d3 = corr(g3+1,g1)[0]-m0; d1 = corr(g3,g1+1)[0]-m0; return m0, Q((d3*m3, d1*m1, CC))+h
def em(g1, m1, g3, m3): s = g3/g1; return s, s*Q((m3/g3, m1/g1))
HERS = em(107.4,4.6,54,12)
if __name__ == '__main__':
    print('level of the five on our PC, CCRL scale: ' + '; '.join('%s %s' % (c, ' '.join('%.0f' % o for o in opp[c])) for c in S), '| variance share', {c: round(v,2) for c, v in V.items()})
    print('CCRL margin on the mean of the three %.1f; Trinity\'s share after step 1 %.2f +/- %.2f' % ((CC,)+HERS))
    lc = 1-.62**(1/D); print('CENTRE OF THE FORECAST: theirs 0.62, %.1f%% lost a doubling' % (100*lc))
    t = table(lc, show=True); m0, m = cm(*t); s, e = em(*t)
    print('   mean: 10+0.1 %+.0f +/- %.1f, 40/300 %+.0f +/- %.1f' % t)
    print('   RULE E: theirs %.2f +/- %.2f, margin of the difference %.2f (limit 0.20)' % (s, e, Q((e,HERS[1]))))
    print('   RULE C: corrected gap %+.0f, margin %.1f (limit 20)' % (m0, m))
    print('OTHER SHARES (share kept: E margin of the difference, C margin)')
    for sh in (1,.9,.8,.7,.62,.58,.55,.5,.45,.4):
        t = table(1-sh**(1/D)); s, e = em(*t); print('   %.2f: gaps %+.0f and %+.0f, E %.2f, C %.1f' % (sh,t[0],t[2],Q((e,HERS[1])),cm(*t)[1]))
    print('OTHER SIZES at 0.62 (40/300, 10+0.1 games a version: E, C)')
    for n3, n1 in ((800,2000),(800,4000),(1100,2000),(1350,2000),(1600,4000)):
        t = table(lc,n3,n1); print('   %d, %d: E %.2f, C %.1f' % (n3,n1,Q((em(*t)[1],HERS[1])),cm(*t)[1]))
    print('WHAT THE READER GETS, 4,000 plays of step 2 by the numbers above')
    random.seed(1227)
    for name, draw in (('theirs exactly 0.62', lambda: .62), ('theirs 0.45 to 0.80 (forecast)', lambda: min(1,max(.3,random.gauss(.62,.09))))):
        for bias, n3 in ((0,800),(20,800),(30,800),(20,1350),(30,1350)):
            n = {'line not met':0,'cannot tell':0,'clock':0,'method':0}; ct = 0; E = {'faster':0,'not shown':0,'slower':0}; N = 4000
            for _ in range(N):
                g1,m1,g3,m3 = table(1-draw()**(1/D), n3, bias=bias); g3 = random.gauss(g3,m3/1.96); g1 = random.gauss(g1,m1/1.96); cc = random.gauss(T0,CC/1.96)
                m0, m = cm(g1,m1,g3,m3); x = g3-cc; ct += m > 20
                n['line not met' if x < max(20,Q((m3,CC))) else 'cannot tell' if m > 20 else 'method' if m0-cc > m else 'clock'] += 1
                s, e = em(g1,m1,g3,m3); h = random.gauss(HERS[0],HERS[1]/1.96); w = Q((e,HERS[1])); E['faster' if s-h > w else 'slower' if h-s > w else 'not shown'] += 1
            print('   %s, %d games at 40/300, fault of the method %2d: ' % (name,n3,bias) + ', '.join('%s %.0f%%' % (k,100*v/N) for k, v in n.items()) + ' | C margin above 20: %.0f%% | E: ' % (100*ct/N) + ', '.join('%s %.0f%%' % (k,100*v/N) for k, v in E.items()))
