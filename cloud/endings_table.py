#!/usr/bin/env python3
"""Fit a small table for scaling Trinity's ending scores (step 2 of the
advisor's note of 7 December 2026), and check a given table.

The rule being fitted, for a position with few pieces:
    new score = score x factor / 100
    factor    = LOW + (HIGH - LOW) x min(|score|, W) / W        (W = 400)
with LOW and HIGH read from a table by the number of pieces left and by
the pawns of the side the score favours; bishops of opposite colour with
nothing but pawns have their own pair. LOW is the factor for a tiny plus,
HIGH for a plus of +4.00 or more.

  python3 -I cloud/endings_table.py fit   <positions> <trinity> [<positions> <trinity> ...]
  python3 -I cloud/endings_table.py check <table.json> <positions> <trinity> [...]

"fit" uses every second position and prints, for each cell, the best
pair and how far off the results are on the other positions before and
after. "check" does the same for a table written by hand (the one that
goes into the engine).
"""
import collections
import json
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from endings_fit import load  # noqa: E402

W = 400
GROUPS = [("6-9", 6, 9), ("10-13", 10, 13), ("14-17", 14, 17)]


def yardstick(rows):
    mid = [r for r in rows if 18 <= r["pieces"] <= 25]
    bins = collections.defaultdict(lambda: [0, 0.0])
    for r in mid:
        b = bins[min(r["t"], 1199) // 50]
        b[0] += 1
        b[1] += r["res"]
    centre = {k: v[1] / v[0] for k, v in bins.items() if v[0] >= 25}
    top = max(centre)

    def promised(x):
        if x <= 25:
            return 0.5 + (centre[0] - 0.5) * x / 25.0
        pos = (x - 25) / 50.0
        k = int(pos)
        if k >= top:
            return centre[top]
        lo, hi = centre.get(k, centre[top]), centre.get(k + 1, centre[top])
        return lo + (hi - lo) * (pos - k)
    return promised, len(mid)


def scaled(t, low, high):
    return t * (low + (high - low) * min(t, W) / W) / 100.0


def cell_of(r):
    for name, lo, hi in GROUPS:
        if lo <= r["pieces"] <= hi:
            if r["klass"] == "bishops of opposite colour":
                return name, "ocb"
            return name, str(min(r["fp"], 4))
    return None


def main():
    mode = sys.argv[1]
    args = sys.argv[2:]
    table = None
    if mode == "check":
        table = json.load(open(args[0]))
        args = args[1:]
    rows = load([(args[i], args[i + 1]) for i in range(0, len(args), 2)])
    promised, n_mid = yardstick(rows)
    print("yardstick: %d middlegame positions" % n_mid)
    cells = collections.defaultdict(list)
    for i, r in enumerate(rows):
        c = cell_of(r)
        if c and 30 <= r["t"] < 900:
            cells[c].append((i, r))
    out = {}
    print("%-7s %-6s %6s  %-12s  %s" % ("pieces", "pawns", "n", "LOW / HIGH", "too high on the unseen half: before -> after   (by size of plus: small / middle / large, after)"))
    for gname, _, _ in GROUPS:
        for p in ("0", "1", "2", "3", "4", "ocb"):
            sel = cells.get((gname, p), [])
            train = [r for i, r in sel if i % 2 == 0]
            check = [r for i, r in sel if i % 2 == 1]
            if len(train) < 100:
                continue
            if table is None:
                best = None
                for low in range(10, 101, 5):
                    for high in range(low, 106, 5):
                        err = sum((promised(scaled(r["t"], low, high)) - r["res"]) ** 2 for r in train)
                        if best is None or err < best[0]:
                            best = (err, low, high)
                _, low, high = best
            else:
                low, high = table[gname][p]
            out.setdefault(gname, {})[p] = [low, high]
            gap = lambda rs, lo_, hi_: 100 * sum(promised(scaled(r["t"], lo_, hi_)) - r["res"] for r in rs) / max(1, len(rs))
            bands = []
            for a, b in ((30, 150), (150, 300), (300, 900)):
                rs = [r for r in check if a <= r["t"] < b]
                bands.append("%+.0f" % gap(rs, low, high) if len(rs) >= 40 else "  .")
            print("%-7s %-6s %6d  %3d / %3d     %+5.1f -> %+5.1f    (%s)" % (gname, p if p != "4" else "4+", len(sel), low, high, gap(check, 100, 100), gap(check, low, high), " / ".join(bands)))
    if table is None:
        print(json.dumps(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
