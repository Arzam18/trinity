#!/usr/bin/env python3
"""How we measure, step 1: the reading of the 40/300 games (kind of clock), fixed BEFORE any
300+3 or 40/300 result was opened (Scout, Opus 5.6, 28 December 2026). It carries out lines
already on file: the referee's line of 27 December (300+3 and 40/300 differ by at least 20, clear
of the margin) and her "cannot tell" for rule B. No new line.

  python3 read-40-300.py --table                what the line can say
  python3 read-40-300.py <test-results>         the reading; refuses unless six runs of EACH clock are in

Fixed here because the line left it open:
- both clocks are added up as in read-300.py (wins, losses, draws; margin from the runs' own);
- the difference is 300+3 minus 40/300, counted in either direction; its margin is the two
  margins combined (different openings and machines, so the two are independent);
- nothing is taken off for 40/300's slightly longer think (0.15 doublings, about 2 Elo);
- the PC's own 40/300 (+54 +/- 16) is printed beside it and does not enter.
"""
import glob, math, os, re, subprocess, sys
elo = lambda p: -400 * math.log10(1 / p - 1)
Phi = lambda z: .5 * (1 + math.erf(z / math.sqrt(2)))

def kind(g3, m3, g4, m4):
    d, dm = g3 - g4, math.hypot(m3, m4)
    return d, dm, abs(d) >= 20 and abs(d) > dm

def total(folder, tc):
    B, C, w, fa, games, n = [0] * 3, [0] * 3, 0, 0, 0, 0
    for f in sorted(glob.glob(os.path.join(folder, "pool-*.txt"))):
        t = open(f, encoding="utf-8").read()
        if not ("Test: 'freeze-1.2' against 'release-1.0.0'" in t and ", tc %s," % tc in t): continue
        n += 1
        q = [int(x) for x in re.search(r"ALL OPPONENTS: base W (\d+) / L (\d+) / D (\d+); candidate W (\d+) / L (\d+) / D (\d+)", t).groups()]
        B = [a + b for a, b in zip(B, q[:3])]; C = [a + b for a, b in zip(C, q[3:])]
        w += 1 / float(re.search(r"POOL RESULT: candidate minus base [+-][\d.]+ \+/- ([\d.]+)", t)[1]) ** 2
        for l in re.findall(r"^Faults, .*$", t, re.M): fa += sum(int(x) for x in re.findall(r": (\d+)", l))
        games += int(re.search(r"logs: (\d+)", t)[1])
    return n, B, C, w, fa, games

def main(folder):
    T = {tc: total(folder, tc) for tc in ("300+3", "40/300")}
    if any(T[tc][0] != 6 for tc in T):
        sys.exit("; ".join("%d of six %s runs are in" % (T[tc][0], tc) for tc in T) + ": not read.")
    s = lambda v: (v[0] + v[2] / 2) / sum(v); r = {}
    for tc, (n, B, C, w, fa, games) in T.items():
        r[tc] = (elo(s(C)) - elo(s(B)), 1 / math.sqrt(w))
        print("%s: 1.0.0 W%d L%d D%d; 1.2.0 W%d L%d D%d; gap %+.1f +/- %.1f; faults %d in %d games%s" % (tc, *B, *C, *r[tc], fa, games, "" if fa * 1000 < games else " (1 in 1,000 or more: NOT READ)"))
    if any(T[tc][4] * 1000 >= T[tc][5] for tc in T): sys.exit("too many faults: find the cause first.")
    d, dm, yes = kind(*r["300+3"], *r["40/300"])
    print("kind of clock: 300+3 minus 40/300 %+.0f +/- %.0f: %s" % (d, dm, "A CAUSE; rule B reads 'cannot tell'" if yes else "not shown (never 'cleared'); rule B's reading (read-300.py) becomes final"))
    print("beside it, not used: the PC's own 40/300 gap +54 +/- 16")

def table():
    m = math.hypot(11.5, 11.5); se = m / 1.96
    print("margin of the difference if each clock has +/- 11.5: %.0f" % m)
    for t in (0, 5, 10, 15, 20, 25, 30, 40):
        L = max(20, m); print("  true difference %2d: called a cause %2.0f%%" % (t, 100 * (Phi((t - L) / se) + Phi((-t - L) / se))))

table() if sys.argv[1] == "--table" else main(sys.argv[1])
