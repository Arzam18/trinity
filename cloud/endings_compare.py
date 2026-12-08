#!/usr/bin/env python3
"""Tournament endings: the score Trinity printed in the game beside the
scores of several engines on the same positions (the check of a candidate
against the endings fault, 8 December 2026).

  python3 -I cloud/endings_compare.py <positions.jsonl> <name>=<scores.jsonl> [...]

positions.jsonl comes from cloud/endings_from_games.py (Trinity to move,
"trinity_cp" = the score she printed, "res_trinity" = the game's result
for her). Each scores file comes from cloud/score_positions.py (score for
the side to move, which is Trinity). Positions are grouped by the size of
the score she printed, whichever side it favoured, as in
cloud/endings_report.py; every column is a mean in pawns from the side
her printed score favoured, and "scored" is that side's result. A second
table groups by the pieces left, for a printed score of 1.5 or more.
"""
import json
import sys

sys.dont_write_bytecode = True
BANDS = [("+0.5 to +1.5", 50, 150), ("+1.5 to +3.0", 150, 300), ("+3.0 to +6.0", 300, 600), ("+6.0 or more", 600, 10 ** 9)]
CAP = 1500  # a mate or a huge score counts as +15.00 in a mean


def clip(x):
    return max(-CAP, min(CAP, x))


def table(title, groups, names):
    print(title)
    print("%-16s %5s %8s %9s" % ("", "n", "scored", "printed") + "".join(" %12s" % n[:12] for n in names))
    for label, rows in groups:
        if not rows:
            continue
        n = len(rows)
        line = "%-16s %5d %7.0f%% %+9.2f" % (label, n, 100 * sum(r["res"] for r in rows) / n, sum(clip(r["printed"]) for r in rows) / n / 100)
        for k in names:
            line += " %+12.2f" % (sum(clip(r[k]) for r in rows) / n / 100)
        print(line)
    print()


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        print(__doc__)
        return 1
    scores = {}
    for spec in a[1:]:
        name, path = spec.split("=", 1)
        scores[name] = {}
        for line in open(path):
            j = json.loads(line)
            scores[name][j["fen"]] = j["cp"]
    names = list(scores)
    rows = []
    for line in open(a[0]):
        j = json.loads(line)
        if any(j["fen"] not in scores[k] for k in names):
            continue
        sign = 1 if j["trinity_cp"] >= 0 else -1
        r = {"printed": abs(j["trinity_cp"]), "res": j["res_trinity"] if sign > 0 else 1.0 - j["res_trinity"],
             "pieces": sum(ch.isalpha() for ch in j["fen"].split()[0])}
        for k in names:
            r[k] = sign * scores[k][j["fen"]]
        rows.append(r)
    print("positions with every score: %d" % len(rows))
    print()
    table("By the size of the score Trinity printed in the game (means, in pawns, from the side it favoured)",
          [(label, [r for r in rows if lo <= r["printed"] < hi]) for label, lo, hi in BANDS], names)
    big = [r for r in rows if r["printed"] >= 150]
    table("Where she printed 1.5 or more for either side, by pieces left",
          [("%d to %d pieces" % (lo, hi), [r for r in big if lo <= r["pieces"] <= hi]) for lo, hi in ((2, 5), (6, 9), (10, 13))], names)
    return 0


if __name__ == "__main__":
    sys.exit(main())
