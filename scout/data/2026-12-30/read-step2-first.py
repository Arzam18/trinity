#!/usr/bin/env python3
"""How we measure, step 2's first part (three outside pairs at 10+0.1): which row of the table of
scout/2026-12-30-2.md, section 4, applies. Written BEFORE any of these games (Scout, Opus 5.6, 30 December 2026).
  python3 read-step2-first.py --table       what each row's chance is, on paper
  python3 read-step2-first.py --try         made-up results, also just beside every edge
  python3 read-step2-first.py <results>     the reading; refuses unless each pair has its one run
No line is moved. The table said "about +76 to +96"; the edge used here is the proof's own test (read-step3.py, "the old
way passes": gap less CCRL's inside the combined margin). +185 is the line on file. New: the row BELOW, which the table
lacked. Beside the row, report only: CCRL's gap as a share of the fast gap; it enters no line.
THE BAND'S CENTRE (30 December, 10:47 pm, before any of these games; the referee's fix of the same evening): CCRL's +86.3 as the
pool test itself would read it at 10+0.1, +82.1, not the raw +86.3; the real margin on each side. The pool test reads gaps 4% to 5%
small because its five opponents differ in strength, and that does apply at 10+0.1 (pool #9: +107.4 together, +113.2 as the mean
of the five opponents' own gaps). +185 was worked out on the pool test's scale already and stays. The report-only share uses
the same centre. The proof in read-step3.py still compares with the raw +86.3: the reading warns where the two part."""
import importlib.util, math, os, random, sys
here = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("s2", os.path.join(here, "..", "2026-12-29", "read-step2.py"))
S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S); M, Q = S.M, S.Q
C0 = M.table(0)[0]                 # what the pool test reads at 10+0.1 if their gaps there equal CCRL's
ROWS = {"above": "ABOVE +185: rule C is headed for 'cannot tell'; the advisor decides before any 40/300 game",
        "go": "ABOVE CCRL'S GAPS, up to +185: going on as planned is worth asking the advisor",
        "fits": "THE FAST WAY FITS CCRL for these three: the proof of the fix can no longer pass; the 41 hours could only look for a fault",
        "below": "BELOW CCRL'S GAPS: not foreseen; no 40/300 game before the cause is looked for; the advisor decides"}
def row(g, m):
    d = g - C0; w = Q((m, M.CC))
    return "above" if g > 185 else "fits" if abs(d) <= w else "go" if d > 0 else "below"
def say(g, m):
    print("their mean gap at 10+0.1 %+.1f +/- %.1f; CCRL %+.1f on the pool test's scale (raw %+.1f) +/- %.1f; difference %+.1f +/- %.1f" % (g, m, C0, M.T0, M.CC, g - C0, Q((m, M.CC))))
    print("ROW: " + ROWS[row(g, m)])
    if (abs(g - C0) <= Q((m, M.CC))) != (abs(g - M.T0) <= Q((m, M.CC))): print("NOTE: the proof in read-step3.py, on the raw CCRL gap, says otherwise here; settle that before any 40/300 game")
    if g > 0: print("report only: CCRL shows %.2f +/- %.2f of their fast gap" % (C0 / g, C0 / g * Q((M.CC / M.T0, m / g))))
def main(a):
    if a == "--try":
        m = 9.4; w = Q((m, M.CC))
        for g in (60, C0 - w - .5, C0 - w + .5, C0 + w - .5, C0 + w + .5, M.T0 + w + .5, 149, 184.5, 185.5): say(g, m)
    elif a == "--table":
        random.seed(1230); N = 20000
        print("share kept from 10+0.1 to 40/300 | mean fast gap, margin | below | fits | go | above +185")
        for sh in (1.1, 1, .9, .75, .62, .5, .4):
            t = M.table(1 - sh ** (1 / M.D)); n = dict.fromkeys(("below", "fits", "go", "above"), 0)
            for _ in range(N): n[row(random.gauss(t[0], Q((t[1], M.CC)) / 1.96), t[1])] += 1
            print("  %.2f | %+.0f +/- %.1f | " % (sh, t[0], t[1]) + " | ".join("%.0f%%" % (100 * v / N) for v in n.values()))
    else:
        R, bad = S.theirs(a, "10+0.1", 1, 1900)
        if bad: sys.exit("not read: " + "; ".join(bad))
        S.clean(R, "10+0.1")
        for p, r in zip(S.PAIRS, R): S.show(p[0], r)
        say(*S.mean(R))
if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    main(sys.argv[1])
