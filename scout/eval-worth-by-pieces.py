#!/usr/bin/env python3
"""What is a plus worth, by number of pieces on the board? (Scout, 1 December 2026)

For one or more Trinity builds: takes the engine's own evaluation (the
`eval` command, no search) of the held-out positions from Trinity's
calibration games (tools/net/data/heldout-positions.txt, 150,000 positions
with the game's result) and shows how the games ended, for the side the
engine prefers, by number of pieces and by size of the plus.

If a number meant the same everywhere, every column would hold the same
percentage from top to bottom. Used for scout/2026-12-01.md.

Run it from anywhere (Linux, Python 3; about a minute per engine):

    python3 scout/eval-worth-by-pieces.py <engine> [<engine> ...] [--scale 120]

    --scale   the engine's EVAL_SCALE (src/tune.rs), default 120: the plus is
              shown as the search uses it (network output times scale / 100).

Two tables per engine:
- positions right after a capture or pawn move (halfmove clock 0 or 1).
  This is the one to read: a long drawn ending otherwise counts dozens of
  times, once for every move it lasts;
- all positions, for comparison.

Cells with fewer than 120 positions are left out. With many pieces the last
column is unreliable (mostly positions in the middle of an exchange: the
evaluation has no search here).

It is a measuring tool only: it changes nothing in the engine or the tests.
"""
import math, os, subprocess, sys

HELDOUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "net", "data", "heldout-positions.txt")
GROUPS = [("2-5", 2, 5), ("6-9", 6, 9), ("10-13", 10, 13), ("14-17", 14, 17), ("18-21", 18, 21), ("22-25", 22, 25), ("26-32", 26, 32)]
BANDS = [(24, 72), (72, 144), (144, 240), (240, 420)]   # centipawns as the search uses them


def main():
    args = sys.argv[1:]
    scale = 120
    if "--scale" in args:
        k = args.index("--scale")
        scale = int(args[k + 1])
        del args[k:k + 2]
    if not args:
        print(__doc__)
        sys.exit(1)
    rows = []
    with open(HELDOUT) as f:
        for line in f:
            fen, result = line.rsplit(";", 1)
            rows.append((fen.strip(), float(result)))
    n = len(rows)
    # result for the side to move; pieces on the board; halfmove clock
    res = [(r if fen.split()[1] == "w" else 1 - r) for fen, r in rows]
    pieces = [sum(1 for c in fen.split()[0] if c.isalpha()) for fen, _ in rows]
    clock = [int(fen.split()[4]) for fen, _ in rows]
    cmds = "uci\n" + "".join(f"position fen {fen}\neval\n" for fen, _ in rows) + "quit\n"
    for engine in args:
        out = subprocess.run([engine], input=cmds, capture_output=True, text=True).stdout
        raw = [int(l.split(":")[1].split()[0]) for l in out.splitlines() if l.startswith("static eval (NNUE")]
        if len(raw) != n:
            print(f"{engine}: {len(raw)} evaluations for {n} positions; is this a Trinity build with a network?")
            continue
        ev = [x * scale / 100 for x in raw]
        print(f"\n{engine} (EVAL_SCALE {scale}); {n} positions")
        for label, keep in (("right after a capture or pawn move", lambda i: clock[i] <= 1), ("all positions", lambda i: True)):
            used = sum(1 for i in range(n) if keep(i))
            print(f"  {label} ({used} positions): score of the side the engine prefers")
            print("  pieces  " + "".join(f"| +{a / 100:.2f} to +{b / 100:.2f}        " for a, b in BANDS))
            for name, lo, hi in GROUPS:
                line = f"  {name:7s} "
                for a, b in BANDS:
                    idx = [i for i in range(n) if lo <= pieces[i] <= hi and a <= abs(ev[i]) < b and keep(i)]
                    if len(idx) < 120:
                        line += f"| {'--':24s}"
                        continue
                    got = [(res[i] if ev[i] > 0 else 1 - res[i]) for i in idx]
                    mean = sum(got) / len(got)
                    se = math.sqrt(sum((g - mean) ** 2 for g in got) / len(got) / len(got))
                    cell = f"{100 * mean:.1f}% +/- {196 * se:.1f} (n={len(idx)})"
                    line += f"| {cell:24s}"
                print(line)


if __name__ == "__main__":
    main()
