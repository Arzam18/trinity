#!/usr/bin/env python3
"""How large are one network's evaluations next to another's?

Scout, 6 December 2026: a student trained on re-scored positions may print
larger numbers than main's network, and main's search multiplies the
network's number by a factor fitted to main's network (EVAL_SCALE). This
tool measures the ratio, so a candidate network can be tested with the
factor that matches it.

It asks two built Trinity programs for their raw network evaluation of
the same positions (the UCI command `eval`, the line "static eval (NNUE,
side to move)") and prints the mean size of each, their ratio, and how
alike they are.

Usage:  python3 -I cloud/eval_scale.py <engine A> <engine B> [positions] [count]

  positions  a file with one FEN per line (text after " ; " is ignored);
             default tools/net/data/heldout-positions.txt
  count      how many positions to use (default 20000, spread over the file)

A measuring tool for the cloud only: it changes nothing in the engine.
"""
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT = os.path.join(HERE, "..", "tools", "net", "data", "heldout-positions.txt")


def evals(engine, fens):
    text = "".join("position fen %s\neval\n" % f for f in fens) + "quit\n"
    out = subprocess.run([engine], input=text, capture_output=True, text=True, timeout=1800).stdout
    vals = [int(l.split(":")[1].split()[0]) for l in out.splitlines() if l.startswith("static eval (NNUE")]
    if len(vals) != len(fens):
        sys.exit("%s answered %d of %d positions" % (engine, len(vals), len(fens)))
    return vals


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 1
    a, b = sys.argv[1], sys.argv[2]
    path = sys.argv[3] if len(sys.argv) > 3 else DEFAULT
    count = int(sys.argv[4]) if len(sys.argv) > 4 else 20000
    fens = [l.split(";")[0].strip() for l in open(path, encoding="utf-8") if l.strip()]
    step = max(1, len(fens) // count)
    fens = fens[::step][:count]
    va, vb = evals(a, fens), evals(b, fens)
    n = len(fens)
    ma = sum(abs(x) for x in va) / n
    mb = sum(abs(x) for x in vb) / n
    sa, sb = sum(va) / n, sum(vb) / n
    cov = sum((x - sa) * (y - sb) for x, y in zip(va, vb)) / n
    da = math.sqrt(sum((x - sa) ** 2 for x in va) / n)
    db = math.sqrt(sum((y - sb) ** 2 for y in vb) / n)
    # Only positions both call undecided-ish: big numbers would dominate.
    small = [(x, y) for x, y in zip(va, vb) if abs(x) <= 300 and abs(y) <= 300]
    ra = sum(abs(x) for x, _ in small) / len(small)
    rb = sum(abs(y) for _, y in small) / len(small)
    print("positions %d" % n)
    print("mean size: A %.1f, B %.1f; ratio A/B %.3f" % (ma, mb, ma / mb))
    print("where both are within 300 (%d positions): A %.1f, B %.1f; ratio A/B %.3f" % (len(small), ra, rb, ra / rb))
    print("correlation %.4f; spread A %.1f, B %.1f; ratio of spreads %.3f" % (cov / (da * db), da, db, da / db))
    return 0


if __name__ == "__main__":
    sys.exit(main())
