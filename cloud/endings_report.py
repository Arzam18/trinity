#!/usr/bin/env python3
"""Report: where Trinity's score in endings is far from the referee's
and from the games' results, by balance of pieces and by pawns left
(advisor's note of 7 December 2026).

  python3 -I cloud/endings_report.py <positions.jsonl> <trinity.jsonl> <referee.jsonl> [--min-pieces 6]

positions.jsonl: fen, and either "res_white" (the game's result for White)
or "res_trinity" with Trinity to move; trinity.jsonl and referee.jsonl:
fen and "cp" for the side to move (cloud/score_positions.py). If a
position already carries "trinity_cp" (the score printed in the game),
pass "-" for trinity.jsonl.

Everything is shown from the point of view of the side Trinity favours.
"""
import collections
import json
import math
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from endings_by_material import signature, klass  # noqa: E402

BANDS = [(50, 150), (150, 300), (300, 600), (600, 3001)]


def load_scores(path):
    d = {}
    for line in open(path):
        j = json.loads(line)
        d[j["fen"]] = j["cp"]
    return d


def main():
    pos_path, tri_path, ref_path = sys.argv[1:4]
    tri = load_scores(tri_path) if tri_path != "-" else None
    ref = load_scores(ref_path)
    rows = []
    for line in open(pos_path):
        j = json.loads(line)
        fen = j["fen"]
        if fen not in ref:
            continue
        if tri is not None:
            if fen not in tri:
                continue
            t = tri[fen]
        else:
            t = j["trinity_cp"]
        parts = fen.split()
        stm_white = parts[1] == "w"
        if "res_white" in j:
            res_stm = j["res_white"] if stm_white else 1.0 - j["res_white"]
        else:
            res_stm = j["res_trinity"]
        fav_stm = t >= 0
        favoured_white = stm_white == fav_stm
        fav, oth, fp, op, ocb = signature(parts[0], favoured_white)
        rows.append({"fen": fen, "pieces": sum(ch.isalpha() for ch in parts[0]), "t": abs(t), "r": ref[fen] if fav_stm else -ref[fen],
                     "res": res_stm if fav_stm else 1.0 - res_stm, "klass": klass(fav, oth, ocb), "fp": fp, "op": op,
                     "sig": "%s v %s" % (fav, oth), "half": int(parts[4])})
    # --min-pieces N leaves out the smallest endings: with 5 pieces or fewer
    # the tablebases give Trinity the exact answer in real games.
    min_pieces = int(sys.argv[sys.argv.index("--min-pieces") + 1]) if "--min-pieces" in sys.argv else 2
    mid = [r for r in rows if 18 <= r["pieces"] <= 25]
    end = [r for r in rows if min_pieces <= r["pieces"] <= 13]
    print("positions with both scores: %d (endings of %d to 13 pieces: %d, middlegame reference %d)" % (len(rows), min_pieces, len(end), len(mid)))

    # What a plus of each size scored in the middlegame: Trinity's "promise".
    refbins = collections.defaultdict(lambda: [0, 0.0])
    for r in mid:
        b = refbins[min(r["t"], 1199) // 50]
        b[0] += 1
        b[1] += r["res"]

    def promised(plus):
        k = min(plus, 1199) // 50
        while k > 0 and refbins[k][0] < 25:
            k -= 1
        return refbins[k][1] / refbins[k][0] if refbins[k][0] else float("nan")

    def line(sel):
        n = len(sel)
        mt = sum(min(r["t"], 1500) for r in sel) / n
        mr = sum(max(-1500, min(r["r"], 1500)) for r in sel) / n
        real = sum(r["res"] for r in sel) / n
        phantom = sum(1 for r in sel if r["r"] <= 50) / n
        return n, mt / 100, mr / 100, 100 * real, 100 * phantom

    def gap(sel):
        """Promised minus real score, in points of a hundred (needs the reference)."""
        if not mid:
            return float("nan")
        return 100 * (sum(promised(r["t"]) for r in sel) - sum(r["res"] for r in sel)) / len(sel)

    if mid:
        print()
        print("Middlegame reference (18 to 25 pieces): what the two engines say about the same positions")
        print("%-16s %6s %10s %10s %7s %22s" % ("Trinity's plus", "n", "Trinity", "referee", "scored", "referee says +0.5 or less"))
        for lo, hi in BANDS:
            sel = [r for r in mid if lo <= r["t"] < hi]
            if len(sel) >= 30:
                print("+%.1f to +%-7s %6d %+10.2f %+10.2f %6.0f%% %21.0f%%" % ((lo / 100, "%.1f" % (hi / 100) if hi < 3000 else "more") + line(sel)))
    print()
    print("Endings (13 pieces or fewer), all balances together")
    print("%-16s %6s %10s %10s %7s %22s" % ("Trinity's plus", "n", "Trinity", "referee", "scored", "referee says +0.5 or less"))
    for lo, hi in BANDS:
        sel = [r for r in end if lo <= r["t"] < hi]
        if len(sel) >= 30:
            print("+%.1f to +%-7s %6d %+10.2f %+10.2f %6.0f%% %21.0f%%" % ((lo / 100, "%.1f" % (hi / 100) if hi < 3000 else "more") + line(sel)))

    print()
    print("By balance of pieces, where Trinity shows +1.5 or more (sorted by the share the referee calls +0.5 or less)")
    print("%-52s %6s %9s %9s %7s %12s %9s" % ("balance of pieces (pawns aside)", "n", "Trinity", "referee", "scored", "referee<=0.5", "too high"))
    groups = collections.defaultdict(list)
    for r in end:
        if r["t"] >= 150:
            groups[r["klass"]].append(r)
    table = []
    for name, sel in groups.items():
        if len(sel) >= 25:
            table.append((name,) + line(sel) + (gap(sel),))
    for name, n, mt, mr, real, ph, g in sorted(table, key=lambda x: -x[5]):
        print("%-52s %6d %+9.2f %+9.2f %6.0f%% %11.0f%% %+8.0f" % (name[:52], n, mt, mr, real, ph, g))
    print("('too high': what a plus of that size scored in the middlegame, minus what it scored here, in points of a hundred)")

    print()
    print("The same by pawns left on the favoured side (Trinity +1.5 or more)")
    print("%-52s %-6s %6s %9s %9s %7s %12s %9s" % ("balance of pieces", "pawns", "n", "Trinity", "referee", "scored", "referee<=0.5", "too high"))
    for name in sorted(groups):
        for label, test in (("0", lambda p: p == 0), ("1", lambda p: p == 1), ("2", lambda p: p == 2), ("3+", lambda p: p >= 3)):
            sel = [r for r in groups[name] if test(r["fp"])]
            if len(sel) >= 25:
                n, mt, mr, real, ph = line(sel)
                print("%-52s %-6s %6d %+9.2f %+9.2f %6.0f%% %11.0f%% %+8.0f" % (name[:52], label, n, mt, mr, real, ph, gap(sel)))

    print()
    print("Exact piece sets with the largest share of 'Trinity +3.0 or more, referee +0.5 or less' (at least 15 such positions)")
    exact = collections.defaultdict(lambda: [0, 0, 0.0])
    for r in end:
        if r["t"] >= 300:
            key = "%s, pawns %d v %d" % (r["sig"], min(r["fp"], 3), min(r["op"], 3))
            e = exact[key]
            e[0] += 1
            if r["r"] <= 50:
                e[1] += 1
            e[2] += r["res"]
    print("%-34s %8s %14s %8s" % ("pieces (favoured v other), pawns", "n", "referee<=0.5", "scored"))
    for key, (n, bad, res) in sorted(exact.items(), key=lambda kv: -kv[1][1])[:25]:
        if bad >= 15:
            print("%-34s %8d %8d (%2.0f%%) %7.0f%%" % (key, n, bad, 100 * bad / n, 100 * res / n))
    return 0


if __name__ == "__main__":
    sys.exit(main())
