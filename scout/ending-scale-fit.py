#!/usr/bin/env python3
"""First-guess numbers for "count a small plus for less when few pieces are left"
(Scout, 3 December 2026; candidate "ending-scale" in scout/2026-12-03.md).

scout/eval-worth-by-pieces.py showed that with few pieces a small plus is
worth much less than the same number in the middlegame, while a large plus
is worth as much. This tool turns that into numbers for one simple
correction and checks it on positions it was not fitted on.

The correction, for a position with few pieces (e = the evaluation in
centipawns as the search uses it):

    e' = e * ( k + (1 - k) * min(|e|, W) / W )

A small e is multiplied by about k; the factor rises in a straight line
and reaches 1 at |e| = W; from W up nothing changes. k and W are chosen
per group of piece counts (the network's own output groups: 2-5, 6-9,
10-13, 14-17 pieces).

How k and W are found: the positions with 18 to 25 pieces give the
reference: how the games ended for each size of plus. For a group with
fewer pieces, k and W are the pair that makes that same reference predict
its game results best (smallest squared error). Two answers are printed:
the best fit, and a careful version with k not below 0.25 (the engine
counts in whole centipawns, and a very small k would round small
differences between positions away). The tables use the careful version.

Data: tools/net/data/heldout-positions.txt (150,000 positions from
Trinity's calibration games, with the game's result).
- fitted on positions right after a capture or pawn move (halfmove clock
  0 or 1), so a long drawn ending does not count dozens of times;
- checked on other positions (halfmove clock 2 to 9), which the fit never
  saw.

Run it from anywhere (Linux, Python 3; about a minute):

    python3 scout/ending-scale-fit.py <engine> [--scale 120]

    --scale   the engine's EVAL_SCALE (src/tune.rs), default 120.

It is a measuring tool only: it changes nothing in the engine or the tests.
"""
import os, subprocess, sys

sys.dont_write_bytecode = True
HELDOUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "net", "data", "heldout-positions.txt")
GROUPS = [("2-5", 2, 5), ("6-9", 6, 9), ("10-13", 10, 13), ("14-17", 14, 17)]
REF = (18, 25)          # pieces of the reference positions
TOP = 600               # centipawns: larger evaluations are left out of the fit
STEP = 30               # width of the reference's bands
KMIN = 0.25             # smallest k of the careful version (the tables use it)
BANDS = [(24, 72), (72, 144), (144, 240), (240, 420)]


def mapped(e, k, w):
    return e * (k + (1 - k) * min(e, w) / w)


def main():
    args = sys.argv[1:]
    scale = 120
    if "--scale" in args:
        i = args.index("--scale")
        scale = int(args[i + 1])
        del args[i:i + 2]
    if len(args) != 1:
        print(__doc__)
        sys.exit(1)
    rows = []
    with open(HELDOUT) as f:
        for line in f:
            fen, result = line.rsplit(";", 1)
            rows.append((fen.strip(), float(result)))
    cmds = "uci\n" + "".join(f"position fen {fen}\neval\n" for fen, _ in rows) + "quit\n"
    out = subprocess.run([args[0]], input=cmds, capture_output=True, text=True).stdout
    raw = [int(l.split(":")[1].split()[0]) for l in out.splitlines() if l.startswith("static eval (NNUE")]
    if len(raw) != len(rows):
        print(f"{len(raw)} evaluations for {len(rows)} positions; is this a Trinity build with a network?")
        sys.exit(1)
    # per position: size of the plus (for the side the engine prefers), that side's result, pieces, halfmove clock
    pos = []
    for (fen, r), x in zip(rows, raw):
        p = fen.split()
        res = r if p[1] == "w" else 1 - r
        e = x * scale / 100
        if e < 0:
            e, res = -e, 1 - res
        pos.append((e, res, sum(1 for c in p[0] if c.isalpha()), int(p[4])))

    # the reference: mean result by size of plus, 18-25 pieces, right after a capture or pawn move
    pts = [(0.0, 0.5)]
    for a in range(0, TOP + 300, STEP):
        sel = [(e, s) for e, s, n, h in pos if REF[0] <= n <= REF[1] and h <= 1 and a <= e < a + STEP]
        if len(sel) >= 150:
            pts.append((sum(e for e, _ in sel) / len(sel), sum(s for _, s in sel) / len(sel)))
    for i in range(1, len(pts)):          # keep it rising
        if pts[i][1] < pts[i - 1][1]:
            pts[i] = (pts[i][0], pts[i - 1][1])

    def ref(e):
        if e >= pts[-1][0]:
            return pts[-1][1]
        for i in range(1, len(pts)):
            if e <= pts[i][0]:
                (x0, y0), (x1, y1) = pts[i - 1], pts[i]
                return y0 + (y1 - y0) * (e - x0) / (x1 - x0) if x1 > x0 else y1
        return pts[-1][1]

    def err(sel, k, w):
        return sum((s - ref(mapped(e, k, w))) ** 2 for e, s in sel) / len(sel)

    print(f"{args[0]} (EVAL_SCALE {scale}); reference: {REF[0]}-{REF[1]} pieces")
    print("reference, plus -> result: " + ", ".join(f"{x:.0f}: {100 * y:.1f}%" for x, y in pts[1:12]))
    fitted = {}
    for name, lo, hi in GROUPS:
        fit = [(e, s) for e, s, n, h in pos if lo <= n <= hi and h <= 1 and e <= TOP]
        chk = [(e, s) for e, s, n, h in pos if lo <= n <= hi and 2 <= h <= 9 and e <= TOP]
        grid = [(err(fit, k / 100, w), k / 100, w) for k in range(5, 101, 5) for w in range(50, 601, 25)]
        _, k0, w0 = min(grid, key=lambda t: t[0])
        # The careful version: k not below KMIN, because the engine counts in whole
        # centipawns and a very small k would round small differences away.
        _, k, w = min((g for g in grid if g[1] >= KMIN), key=lambda t: t[0])
        fitted[name] = (k, w)
        print(f"pieces {name:6s}: best fit k = {k0:.2f}, W = {w0} ; with k at least {KMIN}: k = {k:.2f}, W = {w} cp ; "
              f"squared error x1000, as it is -> best fit -> careful: "
              f"fitted positions ({len(fit)}) {1000 * err(fit, 1, 100):.2f} -> {1000 * err(fit, k0, w0):.2f} -> {1000 * err(fit, k, w):.2f} ; "
              f"positions not used for the fit ({len(chk)}) {1000 * err(chk, 1, 100):.2f} -> {1000 * err(chk, k0, w0):.2f} -> {1000 * err(chk, k, w):.2f}")

    def table(title, keep, use_fit):
        print(title)
        print("  pieces  " + "".join(f"| +{a / 100:.2f} to +{b / 100:.2f}     " for a, b in BANDS))
        for name, lo, hi in GROUPS + [("18-25", 18, 25)]:
            k, w = fitted.get(name, (1, 100)) if use_fit else (1, 100)
            line = f"  {name:7s} "
            for a, b in BANDS:
                sel = [s for e, s, n, h in pos if lo <= n <= hi and keep(h) and a <= mapped(e, k, w) < b]
                cell = f"{100 * sum(sel) / len(sel):.1f}% (n={len(sel)})" if len(sel) >= 120 else "--"
                line += f"| {cell:21s}"
            print(line)

    table("as it is, positions not used for the fit (halfmove clock 2-9):", lambda h: 2 <= h <= 9, False)
    table("corrected, the same positions:", lambda h: 2 <= h <= 9, True)
    table("corrected, the fitted positions (halfmove clock 0-1):", lambda h: h <= 1, True)


if __name__ == "__main__":
    main()
