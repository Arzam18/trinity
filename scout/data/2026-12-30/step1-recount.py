#!/usr/bin/env python3
"""How we measure, step 1 finished: a second count of the slow games, independent of read-300.py and
read-40-300.py (Scout, Opus 5.6, 30 December 2026). Report only: every reading is the two readers'.
python3 step1-recount.py <test-results>"""
import math, os, re, sys
elo = lambda p: -400 * math.log10(1 / p - 1)
RUNS = {"300+3": (15, 17, 18, 19, 20, 21), "40/300": (22, 23, 24, 27, 28, 29)}
FAST = (107.4, 4.6); CCRL = (-5.0, 46.0)
def comb(v):
    w = [1 / m ** 2 for _, m in v]; g = sum(a * x for a, (x, _) in zip(w, v)) / sum(w)
    return g, 1 / math.sqrt(sum(w)), sum(((x - g) / (m / 1.96)) ** 2 for x, m in v)
tot, opp = {}, {}
for tc, ns in RUNS.items():
    B, C, runs = [0] * 3, [0] * 3, []
    for n in ns:
        t = open(os.path.join(sys.argv[1], "pool-%d.txt" % n), encoding="utf-8").read()
        assert "'freeze-1.2' against 'release-1.0.0'" in t and "tc %s," % tc in t
        for l in re.findall(r"^vs .*$", t, re.M):
            q = [int(x) for x in re.findall(r"[WLD] (\d+)", l)][:6]
            B = [a + b for a, b in zip(B, q[:3])]; C = [a + b for a, b in zip(C, q[3:])]
            o = opp.setdefault(l[3:].split(":")[0], [0] * 6)
            for i in range(6): o[i] += q[i]
            m = re.search(r"minus base ([+-][\d.]+), margin ([\d.]+)", l)
            opp.setdefault("m " + l[3:].split(":")[0], []).append(float(m[2]))
        r = re.search(r"POOL RESULT: candidate minus base ([+-][\d.]+) \+/- ([\d.]+)", t); runs.append((float(r[1]), float(r[2])))
    s = lambda v: (v[0] + v[2] / 2) / sum(v)
    g, m, chi = elo(s(C)) - elo(s(B)), *comb(runs)[1:]
    tot[tc] = (g, m)
    print("%s, added up opponent by opponent: 1.0.0 W%d L%d D%d, 1.2.0 W%d L%d D%d, %+.1f +/- %.1f; the six runs agree: chance figure %.1f, 95%% limit 11.1" % (tc, *B, *C, g, m, chi))
print("both slow clocks, 12 runs (beside, enters no line): %+.1f +/- %.1f" % comb(list(tot.values()))[:2])
v = []
for k in [k for k in opp if not k.startswith("m ")]:
    o = opp[k]; g = elo((o[3] + o[5] / 2) / sum(o[3:])) - elo((o[0] + o[2] / 2) / sum(o[:3])); m = 1 / math.sqrt(sum(1 / x ** 2 for x in opp["m " + k])); v.append((g, m))
    print("  %-14s both slow clocks %+.0f +/- %.0f (1.0.0 %.1f%%, 1.2.0 %.1f%%, %d games each)" % (k, g, m, 100 * (o[0] + o[2] / 2) / sum(o[:3]), 100 * (o[3] + o[5] / 2) / sum(o[3:]), sum(o[:3])))
print("  the five agree: chance figure %.1f, 95%% limit 9.5" % comb(v)[2])
g, m = tot["40/300"]
sh = g / FAST[0]; print("rule E, her side: share of the 10+0.1 gap left at 40/300 %.2f +/- %.2f" % (sh, sh * math.hypot(m / g, FAST[1] / FAST[0])))
print("her excess over CCRL at 40/300, clock not taken off: %.0f +/- %.0f" % (g - CCRL[0], math.hypot(m, CCRL[1])))
