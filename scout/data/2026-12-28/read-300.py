#!/usr/bin/env python3
"""How we measure, step 1: the reading of the 300+3 games, fixed BEFORE any 300+3 result
was opened (Scout, Opus 5.6, 28 December 2026). It carries out lines already on file:
the referee's line of 27 December (thinking time) and rule B (scout/2026-12-27-3.md, 4).

  python3 read-300.py --table          what rule B can say, for every possible reading
  python3 read-300.py <test-results>   the reading; refuses unless six runs are there

Fixed here because the rules left it open:
- the six runs are added up by wins, losses and draws; the margin is 1/sqrt(sum 1/m^2)
  of the runs' own paired margins;
- "doublings" as in lines-power.py (games of 80 moves);
- "the margin of the fit" is the mean of the four fits' margins; for the same-share shape
  half the width of its range;
- "the middle of the four numbers" is the mean of the two middle ones;
- half the spread of the four is added straight on, not in squares.
"""
import glob, math, os, re, sys
L10 = math.log(10)
elo = lambda p: -400 * math.log10(1 / p - 1)
hyp = lambda *a: math.sqrt(sum(x * x for x in a))
sec = lambda base, inc, n=80: base / n + inc
S0 = sec(10, .1)
X = {"60": math.log2(sec(60, .6) / S0), "300": math.log2(sec(300, 3) / S0)}
FAST, MID = (107.4, 4.6), (68.2, 11.1)          # pools #9 and #12, already read
CCRL = (-5.0, 46.0)                             # 24 December; the day's own when it is newer

def line(P, x0):
    w = [(1.96 / m) ** 2 for _, _, m in P]; S = sum(w)
    mx = sum(a * p[0] for a, p in zip(w, P)) / S; my = sum(a * p[1] for a, p in zip(w, P)) / S
    sxx = sum(a * (p[0] - mx) ** 2 for a, p in zip(w, P))
    b = sum(a * (p[0] - mx) * (p[1] - my) for a, p in zip(w, P)) / sxx
    return my + b * (x0 - mx), 1.96 * math.sqrt(1 / S + (x0 - mx) ** 2 / sxx)

def rule_b(g, m, ccrl=CCRL):
    P = [(0, *FAST), (X["60"], *MID), (X["300"], g, m)]
    vals, ms = [], []
    for more in (1.0, 1.5):
        y, e = line(P, X["300"] + more); vals.append(y); ms.append(e)
        if g > 0:
            y, e = line([(x, math.log(a), b / a) for x, a, b in P], X["300"] + more)
            vals.append(math.exp(y)); ms.append((math.exp(y + e) - math.exp(y - e)) / 2)
    v = sorted(vals); mid = (v[(len(v) - 1) // 2] + v[len(v) // 2]) / 2
    marg = sum(ms) / len(ms) + (v[-1] - v[0]) / 2
    d, dm = mid - ccrl[0], hyp(marg, ccrl[1])
    return mid, marg, d, dm, "something besides the clock" if d > dm else "not shown"

def thinking(g, m):
    d = FAST[0] - g; dm = hyp(m, FAST[1])
    return d, dm, d >= 25 and d > dm

def table():
    a, b = FAST[0], MID[0]
    st = a + (b - a) * X["300"] / X["60"]; sh = a * (b / a) ** (X["300"] / X["60"])
    print("doublings over 10+0.1: 60+0.6 %.2f, 300+3 %.2f" % (X["60"], X["300"]))
    print("300+3 expected from the two clocks already read: straight line %+.0f, same share %+.0f" % (st, sh))
    for cm, note in ((46, "105 CCRL games, as now"), (36, "about 200"), (31, "about 300"), (27, "about 500")):
        print("\nCCRL -5 +/- %d (%s)" % (cm, note))
        for g in (0.01, 10, 20, 30, 40, 50, 60, 70, 80):
            mid, marg, d, dm, w = rule_b(g, 11.5, (-5, cm))
            print("  300+3 %+3.0f: left at CCRL %+4.0f +/- %2.0f; difference %3.0f +/- %2.0f: %-28s thinking time a cause: %s" % (g, mid, marg, d, dm, w, "yes" if thinking(g, 11.5)[2] else "no"))

def read(folder):
    runs = []
    for f in glob.glob(os.path.join(folder, "pool-*.txt")):
        t = open(f, encoding="utf-8").read()
        if "Test: 'freeze-1.2' against 'release-1.0.0'" in t and ", tc 300+3," in t: runs.append((f, t))
    if len(runs) != 6:
        sys.exit("%d of six 300+3 runs are in: not read." % len(runs))
    B, C, w, fa, games = [0] * 3, [0] * 3, 0, 0, 0
    for f, t in sorted(runs):
        m = re.search(r"ALL OPPONENTS: base W (\d+) / L (\d+) / D (\d+); candidate W (\d+) / L (\d+) / D (\d+)", t)
        q = [int(x) for x in m.groups()]; r = re.search(r"POOL RESULT: candidate minus base ([+-][\d.]+) \+/- ([\d.]+)", t)
        B = [a + b for a, b in zip(B, q[:3])]; C = [a + b for a, b in zip(C, q[3:])]; w += 1 / float(r[2]) ** 2
        for l in re.findall(r"^Faults, .*$", t, re.M): fa += sum(int(x) for x in re.findall(r": (\d+)", l))
        games += int(re.search(r"logs: (\d+)", t)[1])
        print(os.path.basename(f), re.search(r"Machines counted: .*", t)[0], re.search(r"Bench: .*", t)[0], r[0])
    s = lambda v: (v[0] + v[2] / 2) / sum(v)
    g, m = elo(s(C)) - elo(s(B)), 1 / math.sqrt(w)
    print("1.0.0 W%d L%d D%d; 1.2.0 W%d L%d D%d; gap %+.1f +/- %.1f; faults %d in %d games" % (*B, *C, g, m, fa, games))
    print("thinking time: drop %.0f +/- %.0f, a cause: %s" % thinking(g, m))
    print("rule B: left at CCRL %+.0f +/- %.0f; difference %.0f +/- %.0f: %s (final only when 40/300 shows no effect of the kind of clock)" % rule_b(g, m))

table() if sys.argv[1] == "--table" else read(sys.argv[1])
