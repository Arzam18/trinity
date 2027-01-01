#!/usr/bin/env python3
"""How we measure, step 2 (three outside pairs with known CCRL gaps): the reading, fixed BEFORE any game of
step 2 was played (Scout, Opus 5.6, 29 December 2026). It carries out lines already on file: the referee's
line of 27 December (their 40/300 gaps at least 20 above CCRL's, clear of the margin), rule C with its two
"cannot tell" conditions, rule E with its limit of 0.20. The sums of C and E are those of step2-margins.py.

  python3 read-step2.py --table            what the "it is Trinity" line can say
  python3 read-step2.py --fast <results>   only the 10+0.1 games: is their mean gap above +185? (order of play only)
  python3 read-step2.py <results>          the reading; refuses until step 1 and all of step 2 are in

Fixed here because the plan left it open:
1. what is counted: for each pair one run at 10+0.1 (14 rounds) and three at 40/300 (9 rounds, spread), at least
   1,900 and 760 games a version; fewer or more runs: no reading;
2. runs of a pair are added up by wins, losses, draws, margin from the runs' own; the three pairs weigh the same;
3. CCRL's gaps are those of 24 December, fixed; Trinity's own CCRL gap is the newest on the day (--ccrl GAP MARGIN);
4. 1 fault in 1,000 games or more at either clock: no reading;
5. "theirs agree with CCRL and hers does not" (the plan's words for "it is Trinity") needs a margin of its own: her
   40/300 gap less her CCRL gap must be above THEIR mean excess, clear of the margin of that difference, and the
   first line must not be met. Both sides carry the same clock effect if they fade alike, so nothing is corrected.
"""
import glob, importlib.util, math, os, random, re, sys
here = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("s2m", os.path.join(here, "..", "2026-12-27", "step2-margins.py"))
M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
Q = M.Q; elo = lambda p: -400 * math.log10(1 / p - 1)
PAIRS = [("rofChade", "engine:rofChade-3.1", "engine:rofChade-3.0"), ("Alexandria", "engine:Alexandria-9.1.0", "engine:Alexandria-5"),
         ("RubiChess", "engine:RubiChess-20240112", "engine:RubiChess-2022")]
HER = ("freeze-1.2", "release-1.0.0"); FAST = (107.4, 4.6)          # pool #9, base-1222
CCRL = (-5.0, 46.0)                                                 # 24 December

def total(folder, cand, base, tc):
    B, C, w, fa, games, n = [0] * 3, [0] * 3, 0, 0, 0, 0
    for f in sorted(glob.glob(os.path.join(folder, "pool-*.txt"))):
        t = open(f, encoding="utf-8").read(); h = re.search(r"Test: '([^']*)' against '([^']*)', each against the five rated engines, tc ([^,]+),", t)
        if not h or h[1] != cand or not h[2].startswith(base) or h[3] != tc: continue
        a = re.search(r"ALL OPPONENTS: base W (\d+) / L (\d+) / D (\d+); candidate W (\d+) / L (\d+) / D (\d+)", t)
        r = re.search(r"POOL RESULT: candidate minus base [+-][\d.]+ \+/- ([\d.]+)", t)
        if not a or not r: sys.exit(os.path.basename(f) + " holds no result: replay it first.")
        q = [int(x) for x in a.groups()]; n += 1
        B = [x + y for x, y in zip(B, q[:3])]; C = [x + y for x, y in zip(C, q[3:])]; w += 1 / float(r[1]) ** 2
        g = re.search(r"logs: (\d+)", t)
        if not g: sys.exit(os.path.basename(f) + ": faults were not counted.")
        games += int(g[1])
        for l in re.findall(r"^Faults, .*$", t, re.M): fa += sum(int(x) for x in re.findall(r": (\d+)", l))
    s = lambda v: (v[0] + v[2] / 2) / sum(v)
    return dict(n=n, B=B, C=C, g=elo(s(C)) - elo(s(B)) if n else 0, m=1 / math.sqrt(w) if n else 0, fa=fa, games=games)

def decide(g1, m1, g3, m3, h3, hm3, h300, hm300, ccrl):
    """theirs at 10+0.1 and 40/300 (means), hers at 40/300 and 300+3, her CCRL gap -> the words"""
    kd, km = h300 - h3, Q((hm300, hm3)); kind = abs(kd) >= 20 and abs(kd) > km
    x, xm = g3 - M.T0, Q((m3, M.CC)); met = x >= 20 and x > xm
    c0, cm = M.cm(g1, m1, g3, m3); cx = c0 - M.T0
    if not met: c = "line NOT met: a fault of our measuring is not shown (never 'cleared')"
    elif kind: c = "line met, but the kind of clock is a cause: CANNOT TELL clock from method"
    elif cm > 20: c = "line met, but the corrected margin is above 20: CANNOT TELL clock from method"
    elif cx > cm: c = "OUR MEASURING IS AT FAULT, beyond the clock"
    else: c = "the clock is enough; a fault of the method is not shown"
    y, ym = (h3 - ccrl[0]) - x, Q((hm3, ccrl[1], xm))
    if met: t = "not asked (the first line is met)"
    elif kind: t = "CANNOT TELL (the kind of clock is a cause, and CCRL mixes both kinds)"
    elif y > ym: t = "IT IS TRINITY, not the measuring"
    else: t = "not shown that it is Trinity"
    s, e = M.em(g1, m1, g3, m3); hs, he = M.em(*FAST, h3, hm3); d, dm = s - hs, Q((e, he))
    r = "CANNOT TELL (margin above 0.20)" if dm > .20 else "her gains fade faster than theirs" if d > dm else "she fades less than they do" if -d > dm else "not shown that she fades faster"
    if met and dm <= .20 and d > dm: r += " (WARNING: the first line is met, so this blames Trinity too easily)"
    return dict(kind=(kd, km, kind), line=(x, xm, met), c=(cx, cm, c), t=(y, ym, t), e=(s, e, hs, he, d, dm, r))

def show(name, r): print("  %-18s older W%d L%d D%d; newer W%d L%d D%d; gap %+.1f +/- %.1f; faults %d in %d games; runs %d" % (name, *r["B"], *r["C"], r["g"], r["m"], r["fa"], r["games"], r["n"]))
def theirs(folder, tc, runs, least):
    R = [total(folder, c, b, tc) for _, c, b in PAIRS]
    bad = ["%s %s: %d of %d runs, %d games a version" % (p[0], tc, r["n"], runs, sum(r["B"])) for p, r in zip(PAIRS, R) if r["n"] != runs or min(sum(r["B"]), sum(r["C"])) < least]
    return R, bad
def clean(R, what):
    fa, g = sum(r["fa"] for r in R), sum(r["games"] for r in R)
    if fa * 1000 >= g: sys.exit("%s: %d faults in %d games, 1 in 1,000 or more: NOT READ, find the cause first." % (what, fa, g))
mean = lambda R: (sum(r["g"] for r in R) / 3, Q([r["m"] for r in R]) / 3)

def fast(folder):
    R, bad = theirs(folder, "10+0.1", 1, 1900)
    if bad: sys.exit("not read: " + "; ".join(bad))
    clean(R, "10+0.1")
    for p, r in zip(PAIRS, R): show(p[0], r)
    g, m = mean(R); print("their mean gap at 10+0.1 %+.0f +/- %.0f (forecast +149): %s" % (g, m, "ABOVE +185: rule C is headed for 'cannot tell'; the advisor decides before any 40/300 game" if g > 185 else "185 or less: go on as planned"))

def read(folder, ccrl):
    R1, b1 = theirs(folder, "10+0.1", 1, 1900); R3, b3 = theirs(folder, "40/300", 3, 760)
    H = {tc: total(folder, *HER, tc) for tc in ("300+3", "40/300")}
    bad = b1 + b3 + ["step 1, %s: %d of 6 runs" % (tc, H[tc]["n"]) for tc in H if H[tc]["n"] != 6]
    if bad: sys.exit("not read: " + "; ".join(bad))
    clean(R1, "10+0.1"); clean(R3, "40/300"); [clean([H[tc]], "step 1 " + tc) for tc in H]
    for tc, R in (("10+0.1", R1), ("40/300", R3)):
        print(tc); [show(p[0], r) for p, r in zip(PAIRS, R)]
    print("Trinity"); [show(tc, H[tc]) for tc in H]
    say(decide(*mean(R1), *mean(R3), H["40/300"]["g"], H["40/300"]["m"], H["300+3"]["g"], H["300+3"]["m"], ccrl), ccrl)

def say(o, ccrl):
    print("1. THE LINE: their 40/300 gaps less CCRL's %+.0f +/- %.0f (needs 20, clear of the margin)" % o["line"][:2])
    print("   with the clock taken off (rule C) %+.0f +/- %.0f. READING: %s" % o["c"])
    print("2. TRINITY OR THE MEASURING: her excess less theirs %+.0f +/- %.0f (CCRL %+.0f +/- %.0f). READING: %s" % (*o["t"][:2], *ccrl, o["t"][2]))
    print("3. RULE E: share left at 40/300, theirs %.2f +/- %.2f, hers %.2f +/- %.2f, difference %+.2f +/- %.2f. READING: %s" % o["e"])

def table():
    """what line 2 can say. Her true gaps: 107 at 10+0.1, 49 at 300+3 and 40/300; CCRL's truth is +36 (the clock alone, rule B) or -5 (what it shows)."""
    random.seed(1229); N = 4000; G = M.table(1 - .62 ** (1 / M.D)); m1, m3 = G[1], G[3]
    print("their excess at 40/300 expected from the clock alone: %+.0f +/- %.0f" % (G[2] - M.T0, Q((m3, M.CC))))
    print("true CCRL gap of 1.2.0 | CCRL games of 1.2.0 | margin of line 2 | 'it is Trinity' | first line met | rule E 'fades faster'")
    for truth in (36, 15, -5, -25):
        for games, cm in ((105, 46), (200, 36), (300, 31), (500, 27)):
            n = [0, 0, 0]; ym = 0
            for _ in range(N):
                z = random.gauss; c = z(M.T0, M.CC / 1.96) - M.T0
                o = decide(z(G[0], m1 / 1.96), m1, z(G[2], m3 / 1.96) - c, m3, z(49, 11 / 1.96), 11, 49, 0.1, (z(truth, cm / 1.96), cm))
                n[0] += o["t"][2].startswith("IT IS"); n[1] += o["line"][2]; n[2] += o["e"][6].startswith("her"); ym += o["t"][1] / N
            print("  %+4d | %3d | %2.0f | %2.0f%% | %2.0f%% | %2.0f%%" % (truth, games, ym, *(100 * v / N for v in n)))

if __name__ == "__main__":
    a = sys.argv[1:]; cc = CCRL
    if "--ccrl" in a: i = a.index("--ccrl"); cc = (float(a[i + 1]), float(a[i + 2])); del a[i:i + 3]
    if not a: sys.exit(__doc__)
    table() if a[0] == "--table" else fast(a[1]) if a[0] == "--fast" else read(a[0], cc)
