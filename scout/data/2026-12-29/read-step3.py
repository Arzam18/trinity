#!/usr/bin/env python3
"""How we measure, step 3 (the second set of five opponents) and the plan's last line, the proof that the fix works:
both readings fixed BEFORE any game of step 2 or 3 (Scout, Opus 5.6, 29 December 2026).

  python3 read-step3.py --table            what the lines can say
  python3 read-step3.py <results>          step 3; refuses until six usual and six new 40/300 runs are in
  python3 read-step3.py --fix <results>    the proof of the fix; needs step 2's games only

STEP 3 carries out the referee's line of 27 December and rule D: the usual five are a cause if their gap (1.2.0 less
1.0.0, 40/300) is at least 20 larger than the new five's, clear of the margin; that margin holds both runs' own and
12 for the choice of any five opponents. Left open by the plan, fixed here: six runs of 9 rounds, spread, as in step 1;
one direction only (a larger gap with the new five is printed, and is not a cause of our reading too high).

THE PROOF. The plan: "the new method must give the step 2 engines' CCRL gaps within its margin, on at least one engine
pair not used to choose the fix". No pair was used to choose it, so all three count. The fix is "the 40/300 pool result
is the gain". ACCEPTED BY THE REFEREE: the mean of the three pairs decides, not the best single pair, and
the old way (10+0.1) must fail the same test, else the test cannot tell a good method from a bad one:
  old way outside its margin, 40/300 inside       -> THE FIX IS PROVEN AS WORDED
  anything else                                   -> NOT PROVEN, and the reading says which row and why
The referee, 29 December, 6:27 pm: accepted, with one change, made the same evening before any game of step 2: the row
"old way outside, 40/300 outside, inside only with the clock taken off (rule C)" was called a kind of proof; it is
"not proven: a fault of 20 is not ruled out". A real fault of 20 lands there more often (59%) than no fault (26%).
"""
import importlib.util, math, os, random, re, glob, sys
here = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("s2", os.path.join(here, "read-step2.py"))
S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
M, Q = S.M, S.Q; CHOICE = 12.0; HER = S.HER

def total_new(folder):
    """S.total reads only the usual five; the same sums for files whose title names the second set"""
    import shutil, tempfile
    with tempfile.TemporaryDirectory() as t:
        for f in glob.glob(os.path.join(folder, "pool-*.txt")):
            x = open(f, encoding="utf-8").read()
            if "each against the second set of five rated engines" in x:
                open(os.path.join(t, os.path.basename(f)), "w", encoding="utf-8").write(x.replace("the second set of five rated engines", "the five rated engines"))
        return S.total(t, *HER, "40/300")

def step3(gu, mu, gn, mn):
    d, dm = gu - gn, Q((mu, mn, CHOICE))
    return d, dm, "THE OPPONENTS ARE A CAUSE" if d >= 20 and d > dm else "not shown that the opponents are a cause (never 'cleared')"

def read3(folder):
    U, N = S.total(folder, *HER, "40/300"), total_new(folder)
    if U["n"] != 6 or N["n"] != 6: sys.exit("not read: %d of 6 usual runs, %d of 6 new runs at 40/300" % (U["n"], N["n"]))
    for w, r in (("usual", U), ("new", N)): S.clean([r], w); S.show(w + " five", r)
    print("usual less new %+.0f +/- %.0f (needs 20, clear of the margin). READING: %s" % step3(U["g"], U["m"], N["g"], N["m"]))

def proof(g1, m1, g3, m3):
    T, C = M.T0, M.CC; old = g1 - T, Q((m1, C)); new = g3 - T, Q((m3, C)); c0, cm = M.cm(g1, m1, g3, m3); car = c0 - T, cm
    ok = lambda v: abs(v[0]) <= v[1]
    if ok(old): w = "NOT PROVEN (the old way passes too: the test cannot tell them apart)"
    elif ok(new): w = "THE FIX IS PROVEN AS WORDED"
    elif ok(car) and cm <= 20: w = "NOT PROVEN: A FAULT OF 20 IS NOT RULED OUT (40/300 is outside its margin; it fits only with the clock taken off)"
    else: w = "NOT PROVEN (40/300 is outside its margin" + (", and with the clock taken off too)" if not ok(car) else "; with the clock taken off it fits, but only because that margin is over 20)")
    return old, new, car, w

def readfix(folder):
    R1, b1 = S.theirs(folder, "10+0.1", 1, 1900); R3, b3 = S.theirs(folder, "40/300", 3, 760)
    if b1 + b3: sys.exit("not read: " + "; ".join(b1 + b3))
    S.clean(R1, "10+0.1"); S.clean(R3, "40/300"); o = proof(*S.mean(R1), *S.mean(R3))
    for n, v in zip(("the old way, 10+0.1", "the fix, 40/300", "40/300 with the clock taken off"), o): print("  %-32s less CCRL %+.0f +/- %.0f" % (n, *v))
    print("READING: " + o[3])

def table():
    random.seed(1230); N = 4000; z = random.gauss
    print("STEP 3. Margin of the difference with +/- 11 on each side and 12 for the choice: %.0f; without the 12: %.0f" % (Q((11, 11, 12)), Q((11, 11))))
    for t in (0, 10, 20, 30, 40): print("  usual five truly %2d higher: called a cause %2.0f%%" % (t, 100 * sum(step3(49 + t + z(0, Q((11, 12)) / 1.96), 11, 49 + z(0, 11 / 1.96), 11)[2].startswith("THE") for _ in range(N)) / N))
    print("THE PROOF. share kept at 40/300 | fault of the method, both clocks | proven as worded | not proven: a fault of 20 not ruled out | not proven, other rows | the plan's words (any one pair inside its own margin): fix, old way")
    for sh in (.9, .75, .62, .5):
        for fault in (0, 20, 40):
            l = 1 - sh ** (1 / M.D); G = M.table(l, bias=fault); n = [0] * 5; P = []
            for nm, a, b, cm in M.PAIRS:
                g3 = (b - a) / (1 - l) ** 1.25; P.append((b - a, cm, g3 / (1 - l) ** M.D + fault, 13, g3 + fault, 16))
            for _ in range(N):
                Z = [(z(0, p[1] / 1.96), z(0, p[3] / 1.96), z(0, p[5] / 1.96)) for p in P]
                e = sum(q[0] for q in Z) / 3
                w = proof(G[0] + sum(q[1] for q in Z) / 3 - e, G[1], G[2] + sum(q[2] for q in Z) / 3 - e, G[3])[3]
                n[0 if w.startswith("THE FIX") else 1 if "FAULT OF 20" in w else 2] += 1
                n[3] += any(abs(p[4] + q[2] - p[0] - q[0]) <= Q((p[1], p[5])) for p, q in zip(P, Z)); n[4] += any(abs(p[2] + q[1] - p[0] - q[0]) <= Q((p[1], p[3])) for p, q in zip(P, Z))
            print("  %.2f | %2d | %3.0f%% | %3.0f%% | %3.0f%% | %3.0f%%, %3.0f%%" % (sh, fault, *(100 * v / N for v in n)))

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    table() if a[0] == "--table" else readfix(a[1]) if a[0] == "--fix" else read3(a[0])
