#!/usr/bin/env python3
"""Fit and check the NARROW ending table (advisor's note of 8 December
2026, 3:15 pm, approach 1): only the kinds of ending the measurement
shows clearly drawish are scaled; every other ending is left alone.

The three kinds, read from the position and from the side the score
favours:
  ocb      bishops of opposite colour and nothing else but pawns
  nopawn   the favoured side has no pawn
  onepawn  the favoured side has one pawn and is ahead by one to three
           points of pieces (Q 9, R 5, B 3, N 3): a minor piece up, the
           exchange up, two minors for a rook
The rule is the one of cloud/endings_table.py:
    new score = score x factor / 100
    factor    = LOW + (HIGH - LOW) x min(|score|, 400) / 400

  python3 -I cloud/endings_narrow.py fit   <positions> <scores> [<positions> <scores> ...]
  python3 -I cloud/endings_narrow.py check <table.json> <positions> <scores> [...]

Scout's correction (scout/2026-12-08.md, finding 3): the fit uses only
positions whose fifty-move counter is 9 or less, the fresh positions a
search meets right after a trade. "fit" takes every second such position
and prints the error on the others; "check" does the same for a given
table. "too high" is what the score promises by the middlegame's results
minus what the endings scored, in points of a hundred.
"""
import json
import math
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from endings_fit import klass, signature  # noqa: E402
from endings_table import W, scaled, yardstick  # noqa: E402

GROUPS = [("6-9", 6, 9), ("10-13", 10, 13), ("14-20", 14, 20)]
KINDS = ["ocb", "nopawn", "onepawn"]
VALUE = {"Q": 9, "R": 5, "B": 3, "N": 3}


def load(pairs):
    rows = []
    for pos_path, score_path in pairs:
        score = {}
        for line in open(score_path):
            j = json.loads(line)
            score[j["fen"]] = j["cp"]
        for line in open(pos_path):
            j = json.loads(line)
            fen = j["fen"]
            if fen not in score:
                continue
            parts = fen.split()
            stm_white = parts[1] == "w"
            t = score[fen]
            res = j["res_white"] if stm_white else 1.0 - j["res_white"]
            fav_stm = t >= 0
            fav, oth, fp, _, ocb = signature(parts[0], stm_white == fav_stm)
            lead = sum(VALUE.get(c, 0) for c in fav) - sum(VALUE.get(c, 0) for c in oth)
            if klass(fav, oth, ocb) == "bishops of opposite colour":
                kind = "ocb"
            elif fp == 0:
                kind = "nopawn"
            elif fp == 1 and 1 <= lead <= 3:
                kind = "onepawn"
            else:
                kind = None
            rows.append({"pieces": sum(ch.isalpha() for ch in parts[0]), "t": abs(t), "res": res if fav_stm else 1.0 - res,
                         "kind": kind, "counter": int(parts[4])})
    return rows


def gap(rs, promised, low, high):
    d = [promised(scaled(r["t"], low, high)) - r["res"] for r in rs]
    if len(d) < 2:
        return 0.0, 0.0
    m = sum(d) / len(d)
    return 100 * m, 100 * math.sqrt(sum((x - m) ** 2 for x in d) / (len(d) - 1) / len(d))


def main():
    mode, args = sys.argv[1], sys.argv[2:]
    table = None
    if mode == "check":
        table = json.load(open(args[0]))
        args = args[1:]
    rows = load([(args[i], args[i + 1]) for i in range(0, len(args), 2)])
    promised, n_mid = yardstick(rows)
    print("yardstick: %d middlegame positions; W = %d" % (n_mid, W))
    print("%-7s %-8s %6s %6s  %-11s  %-34s %s" % ("pieces", "kind", "n", "fresh", "LOW / HIGH", "fresh, unseen half: before -> after", "all counters, unseen half: before -> after"))
    out = {}
    for gname, lo, hi in GROUPS:
        for kind in KINDS:
            sel = [(i, r) for i, r in enumerate(rows) if r["kind"] == kind and lo <= r["pieces"] <= hi and 30 <= r["t"] < 900]
            fresh = [(i, r) for i, r in sel if r["counter"] <= 9]
            train = [r for i, r in fresh if i % 2 == 0]
            if len(train) < 60:
                continue
            if table is None:
                best = None
                for low in range(10, 101, 5):
                    for high in range(low, 101, 5):
                        err = sum((promised(scaled(r["t"], low, high)) - r["res"]) ** 2 for r in train)
                        if best is None or err < best[0]:
                            best = (err, low, high)
                _, low, high = best
            else:
                if kind not in table.get(gname, {}):
                    continue
                low, high = table[gname][kind]
            out.setdefault(gname, {})[kind] = [low, high]
            cf = [r for i, r in fresh if i % 2 == 1]
            ca = [r for i, r in sel if i % 2 == 1]
            b1, _ = gap(cf, promised, 100, 100)
            a1, e1 = gap(cf, promised, low, high)
            b2, _ = gap(ca, promised, 100, 100)
            a2, e2 = gap(ca, promised, low, high)
            print("%-7s %-8s %6d %6d  %3d / %3d    %+5.1f -> %+5.1f +/- %-14.1f %+5.1f -> %+5.1f +/- %.1f" % (gname, kind, len(sel), len(fresh), low, high, b1, a1, e1, b2, a2, e2))
    untouched = [r for i, r in enumerate(rows) if r["kind"] is None and 6 <= r["pieces"] <= 13 and 30 <= r["t"] < 900]
    g, e = gap(untouched, promised, 100, 100)
    print("left alone (every other ending of 6 to 13 pieces): n = %d, too high %+.1f +/- %.1f" % (len(untouched), g, e))
    if table is None:
        print(json.dumps(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
