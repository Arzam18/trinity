#!/usr/bin/env python3
"""What factor would make Trinity's ending scores mean what her middlegame
scores mean? (step 2 of the advisor's note of 7 December 2026)

For each group of endings (by pieces left, by the pawns of the side she
favours, bishops of opposite colour) it finds the one factor m such that
"m times the score" predicts the games' results as well as possible,
using her own middlegame positions as the yardstick (what a plus of each
size scored there). m = 1 means the scores are right as they are; m = 0.5
means a plus is worth half of what it says.

The factor is fitted on every second position and checked on the others.

  python3 -I cloud/endings_fit.py <positions.jsonl> <trinity.jsonl> [more positions.jsonl more trinity.jsonl ...]

A measuring tool: it changes nothing in the engine.
"""
import collections
import json
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from endings_by_material import signature, klass  # noqa: E402

LO, HI = 50, 800     # sizes of plus used for the fit, centipawns


def load(pairs):
    rows = []
    for pos_path, tri_path in pairs:
        tri = {}
        for line in open(tri_path):
            j = json.loads(line)
            tri[j["fen"]] = j["cp"]
        for line in open(pos_path):
            j = json.loads(line)
            fen = j["fen"]
            if fen not in tri:
                continue
            parts = fen.split()
            stm_white = parts[1] == "w"
            t = tri[fen]
            res = j["res_white"] if stm_white else 1.0 - j["res_white"]
            fav_stm = t >= 0
            fav, oth, fp, op, ocb = signature(parts[0], stm_white == fav_stm)
            val = lambda s: 9 * s.count("Q") + 5 * s.count("R") + 3 * s.count("B") + 3 * s.count("N")
            rows.append({"pieces": sum(ch.isalpha() for ch in parts[0]), "t": abs(t), "res": res if fav_stm else 1.0 - res,
                         "fp": fp, "op": op, "ocb": ocb, "klass": klass(fav, oth, ocb), "lead": val(fav) - val(oth),
                         "fav": fav, "oth": oth})
    return rows


def main():
    a = sys.argv[1:]
    if len(a) < 2 or len(a) % 2:
        print(__doc__)
        return 1
    rows = load([(a[i], a[i + 1]) for i in range(0, len(a), 2)])
    mid = [r for r in rows if 18 <= r["pieces"] <= 25]
    bins = collections.defaultdict(lambda: [0, 0.0])
    for r in mid:
        b = bins[min(r["t"], 1199) // 50]
        b[0] += 1
        b[1] += r["res"]
    centre = {k: v[1] / v[0] for k, v in bins.items() if v[0] >= 25}
    top = max(centre)

    def promised(x):
        """What a plus of x scored in the middlegame (straight lines between the bands' middles)."""
        if x <= 25:
            return 0.5 + (centre[0] - 0.5) * x / 25.0
        pos = (x - 25) / 50.0
        k = int(pos)
        if k >= top:
            return centre[top]
        lo, hi = centre.get(k, centre[top]), centre.get(k + 1, centre[top])
        return lo + (hi - lo) * (pos - k)

    print("middlegame yardstick (%d positions of 18 to 25 pieces): " % len(mid) + ", ".join(
        "+%.1f %.0f%%" % (c / 100, 100 * promised(c)) for c in (50, 100, 150, 200, 300, 400, 600, 800)))
    grid = [x / 100 for x in range(10, 131, 5)]

    def fit(sel):
        best = None
        for m in grid:
            err = sum((promised(m * r["t"]) - r["res"]) ** 2 for r in sel)
            if best is None or err < best[1]:
                best = (m, err)
        return best[0]

    def gap(sel, m):
        return 100 * sum(promised(m * r["t"]) - r["res"] for r in sel) / len(sel)

    def show(title, sel):
        sel = [r for r in sel if LO <= r["t"] < HI]
        train, check = sel[0::2], sel[1::2]
        if len(train) < 60:
            return
        m = fit(train)
        print("  %-50s n %5d   factor %.2f   too high before %+5.1f, after (on the unseen half) %+5.1f" % (title, len(sel), m, gap(check, 1.0), gap(check, m)))

    pawn_groups = (("no pawn", lambda r: r["fp"] == 0), ("1 pawn", lambda r: r["fp"] == 1), ("2 pawns", lambda r: r["fp"] == 2),
                   ("3 pawns", lambda r: r["fp"] == 3), ("4 pawns", lambda r: r["fp"] == 4), ("5 or more pawns", lambda r: r["fp"] >= 5))
    for name, lo, hi in (("2 to 5 pieces (tablebase size)", 2, 5), ("6 to 9 pieces", 6, 9), ("10 to 13 pieces", 10, 13), ("14 to 17 pieces", 14, 17), ("18 to 25 pieces (the yardstick itself)", 18, 25)):
        grp = [r for r in rows if lo <= r["pieces"] <= hi]
        if len(grp) < 200:
            continue
        print("%s:" % name)
        show("all", grp)
        pure_ocb = [r for r in grp if r["klass"] == "bishops of opposite colour"]
        rest = [r for r in grp if r["klass"] != "bishops of opposite colour"]
        for label, test in pawn_groups:
            show("favoured side has " + label, [r for r in rest if test(r)])
        show("bishops of opposite colour and pawns only", pure_ocb)
        show("opposite bishops with other pieces", [r for r in rest if r["ocb"]])
    print("6 to 13 pieces, favoured side has no pawn, by its lead in pieces (Q9 R5 B3 N3):")
    grp = [r for r in rows if 6 <= r["pieces"] <= 13 and r["fp"] == 0]
    for label, test in (("level or behind", lambda r: r["lead"] <= 0), ("ahead by 1 to 3", lambda r: 1 <= r["lead"] <= 3), ("ahead by 4 or 5", lambda r: 4 <= r["lead"] <= 5), ("ahead by 6 or more", lambda r: r["lead"] >= 6)):
        show(label, [r for r in grp if test(r)])
    print("6 to 13 pieces, favoured side has exactly 1 pawn, by its lead in pieces:")
    grp = [r for r in rows if 6 <= r["pieces"] <= 13 and r["fp"] == 1]
    for label, test in (("level or behind", lambda r: r["lead"] <= 0), ("ahead by 1 to 3", lambda r: 1 <= r["lead"] <= 3), ("ahead by 4 or more", lambda r: r["lead"] >= 4)):
        show(label, [r for r in grp if test(r)])
    print("6 to 13 pieces, by size of the plus (is one factor enough, or do small pluses need more?):")
    grp = [r for r in rows if 6 <= r["pieces"] <= 13 and r["klass"] != "bishops of opposite colour"]
    for label, test in pawn_groups[:4]:
        for lo, hi in ((50, 150), (150, 300), (300, 800)):
            sel = [r for r in grp if test(r) and lo <= r["t"] < hi]
            if len(sel) >= 120:
                m = fit(sel[0::2])
                print("  %-22s plus +%.1f to +%.1f   n %5d   factor %.2f" % (label, lo / 100, hi / 100, len(sel), m))
    return 0


if __name__ == "__main__":
    sys.exit(main())
