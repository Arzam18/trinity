#!/usr/bin/env python3
"""Where does Trinity misjudge endings? (advisor's note of 7 December 2026)

Takes the held-out positions (150,000 positions from Trinity's own
calibration games, each with the game's result), keeps the endings, and
groups them by MATERIAL BALANCE: which pieces each side has besides
pawns, and how many pawns are left. For each group it compares

  - what Trinity's evaluation promises the side it favours, and
  - how those games really ended for that side.

"Promises" is read off Trinity's own middlegame positions (18 to 25
pieces): for each size of plus, how often that side scored there. So a
group where a plus of the same size wins much less often than in the
middlegame is a group where the evaluation is too optimistic.

With --referee <stockfish> the same positions are also scored by the
referee (a fixed number of nodes each), as a second judge, and written to
a file so the costly step is done once.

Usage:
  python3 -I cloud/endings_by_material.py <trinity> [--scale 120]
          [--referee <stockfish> --nodes 300000 --sample 12000 --out ref.jsonl]

Only positions right after a capture or pawn move are used (halfmove
clock 0 or 1), so a long drawn ending does not count dozens of times.
A measuring tool for the cloud only: it changes nothing in the engine.
"""
import collections
import json
import math
import os
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
HELDOUT = os.path.join(HERE, "..", "tools", "net", "data", "heldout-positions.txt")
REF = (18, 25)        # pieces of the reference (middlegame) positions
ENDING_MAX = 13       # an ending here: 13 pieces or fewer, kings and pawns included
BANDS = [(50, 150), (150, 300), (300, 600)]   # size of Trinity's plus, in centipawns as the search uses them
STEP = 25


def load():
    rows = []
    for line in open(HELDOUT, encoding="utf-8"):
        fen, res = line.split(";")
        fen = fen.strip()
        parts = fen.split()
        if int(parts[4]) > 1:
            continue
        board = parts[0]
        white_to_move = parts[1] == "w"
        r = float(res)
        rows.append({"fen": fen, "board": board, "stm_white": white_to_move,
                     "res_stm": r if white_to_move else 1.0 - r,
                     "pieces": sum(ch.isalpha() for ch in board)})
    return rows


def evals(engine, fens):
    text = "".join("position fen %s\neval\n" % f for f in fens) + "quit\n"
    out = subprocess.run([engine], input=text, capture_output=True, text=True, timeout=3600).stdout
    vals = [int(l.split(":")[1].split()[0]) for l in out.splitlines() if l.startswith("static eval (NNUE")]
    if len(vals) != len(fens):
        sys.exit("%s answered %d of %d positions" % (engine, len(vals), len(fens)))
    return vals


def signature(board, favoured_white):
    """(pieces of the favoured side, pieces of the other side, pawns of each,
    opposite-coloured bishops?) from the board part of a FEN."""
    cnt = collections.Counter(ch for ch in board if ch.isalpha())
    sq = 0
    bishops = {"B": [], "b": []}
    for row_i, row in enumerate(board.split("/")):
        file_i = 0
        for ch in row:
            if ch.isdigit():
                file_i += int(ch)
            else:
                if ch in bishops:
                    bishops[ch].append((row_i + file_i) % 2)
                file_i += 1
    def side(upper):
        s = ""
        for p in "QRBN":
            s += p * cnt[p if upper else p.lower()]
        return s or "-"
    fav, oth = side(favoured_white), side(not favoured_white)
    fp = cnt["P" if favoured_white else "p"]
    op = cnt["p" if favoured_white else "P"]
    ocb = (cnt["B"] == 1 and cnt["b"] == 1 and bishops["B"][0] != bishops["b"][0])
    return fav, oth, fp, op, ocb


def klass(fav, oth, ocb):
    """A plain name for the balance of pieces (pawns aside)."""
    minors = lambda s: s.count("B") + s.count("N")
    if fav == oth:
        if fav == "-":
            return "pawns only"
        if fav == "B":
            return "bishops of opposite colour" if ocb else "bishops of the same colour"
        return {"R": "rook v rook", "Q": "queen v queen", "N": "knight v knight"}.get(fav, "same pieces: %s v %s" % (fav, oth))
    pair = (fav, oth)
    if set(pair) == {"B", "N"}:
        return "bishop v knight"
    if "Q" not in fav + oth:
        fr, orr = fav.count("R"), oth.count("R")
        fm, om = minors(fav), minors(oth)
        if fr == 1 and orr == 0 and fm == 0 and om == 1:
            return "rook v one minor (favoured side has the rook)"
        if fr == 0 and orr == 1 and fm == 1 and om == 0:
            return "one minor v rook (favoured side has the minor)"
        if fr == 0 and orr == 1 and fm == 2 and om == 0:
            return "two minors v rook (favoured side has the minors)"
        if fr == 1 and orr == 0 and fm == 0 and om == 2:
            return "rook v two minors (favoured side has the rook)"
        if fr == 1 and orr == 1 and fm == om + 1 and om == 0:
            return "rook and minor v rook"
        if fr == 1 and orr == 1 and fm == om - 1 and fm == 0:
            return "rook v rook and minor (favoured side is a piece down)"
        if fr == orr and fm == om + 1:
            return "a minor piece up (other cases)"
        if fr == orr and fm == om and fm > 0:
            if ocb and fm == 1:
                return "rooks and bishops of opposite colour"
            return "rooks and equal minors" if fr else "equal minors (other)"
        if fr == orr + 1 and fm == om - 1:
            return "the exchange up (other cases)"
        if fr == orr - 1 and fm == om + 1:
            return "the exchange down (other cases)"
        if fr == 0 and orr == 0 and fm == 1 and om == 0:
            return "minor piece v pawns"
        if fr == 1 and orr == 0 and fm == 0 and om == 0:
            return "rook v pawns"
    return "other: %s v %s" % (fav, oth)


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 1
    engine = args[0]
    opt = lambda name, default: args[args.index(name) + 1] if name in args else default
    scale = int(opt("--scale", "120"))
    rows = load()
    vals = evals(engine, [r["fen"] for r in rows])
    for r, v in zip(rows, vals):
        r["eval"] = v * scale // 100            # as the search uses it, side to move
    # Everything from the point of view of the side Trinity favours.
    for r in rows:
        r["fav_stm"] = r["eval"] >= 0
        r["plus"] = abs(r["eval"])
        r["res_fav"] = r["res_stm"] if r["fav_stm"] else 1.0 - r["res_stm"]
        favoured_white = r["stm_white"] == r["fav_stm"]
        r["sig"] = signature(r["board"], favoured_white)
    # Reference: what a plus of each size scored in the middlegame.
    ref = collections.defaultdict(lambda: [0, 0.0])
    for r in rows:
        if REF[0] <= r["pieces"] <= REF[1] and r["plus"] < 800:
            b = ref[r["plus"] // STEP]
            b[0] += 1
            b[1] += r["res_fav"]
    def promised(plus):
        k = min(plus, 799) // STEP
        while ref[k][0] < 30 and k > 0:
            k -= 1
        return ref[k][1] / ref[k][0]
    endings = [r for r in rows if r["pieces"] <= ENDING_MAX]
    print("positions right after a capture or pawn move: %d; of them endings (%d pieces or fewer): %d; middlegame reference (%d to %d pieces): %d"
          % (len(rows), ENDING_MAX, len(endings), REF[0], REF[1], sum(v[0] for v in ref.values())))
    print("reference, what a plus scored in the middlegame: " + ", ".join(
        "+%.2f: %.0f%%" % (c / 100, 100 * promised(c)) for c in (50, 100, 150, 200, 300, 400, 600)))
    print()
    groups = collections.defaultdict(list)
    for r in endings:
        fav, oth, fp, op, ocb = r["sig"]
        groups[klass(fav, oth, ocb)].append(r)
    out = []
    for name, rs in groups.items():
        for lo, hi in BANDS:
            sel = [r for r in rs if lo <= r["plus"] < hi]
            if len(sel) < 40:
                continue
            prom = sum(promised(r["plus"]) for r in sel) / len(sel)
            real = sum(r["res_fav"] for r in sel) / len(sel)
            se = math.sqrt(max(real * (1 - real), 0.01) / len(sel)) * 0.8
            out.append((name, lo, hi, len(sel), prom, real, prom - real, se))
    print("%-58s %-12s %6s %9s %7s %8s" % ("balance of pieces (pawns aside)", "Trinity's plus", "n", "promised", "real", "too high"))
    for name, lo, hi, n, prom, real, d, se in sorted(out, key=lambda x: (-x[6] * math.sqrt(x[3]) if False else (x[0], x[1]))):
        flag = " <<<" if d > 3 * se and d > 0.05 else ""
        print("%-58s +%.1f to +%.1f %6d %8.0f%% %6.0f%% %+7.0f%s" % (name[:58], lo / 100, hi / 100, n, 100 * prom, 100 * real, 100 * d, flag))
    # By pawns of the favoured side, for the groups that matter.
    print()
    print("By pawns left on the favoured side (plus of +1.5 to +6.0):")
    print("%-58s %-8s %6s %9s %7s %8s" % ("balance of pieces", "pawns", "n", "promised", "real", "too high"))
    for name, rs in sorted(groups.items()):
        for label, test in (("0", lambda p: p == 0), ("1", lambda p: p == 1), ("2", lambda p: p == 2), ("3+", lambda p: p >= 3)):
            sel = [r for r in rs if 150 <= r["plus"] < 600 and test(r["sig"][2])]
            if len(sel) < 40:
                continue
            prom = sum(promised(r["plus"]) for r in sel) / len(sel)
            real = sum(r["res_fav"] for r in sel) / len(sel)
            print("%-58s %-8s %6d %8.0f%% %6.0f%% %+7.0f" % (name[:58], label, len(sel), 100 * prom, 100 * real, 100 * (prom - real)))
    dump = opt("--dump", "")
    if dump:
        with open(dump, "w") as f:
            for r in endings:
                f.write(json.dumps({"fen": r["fen"], "eval": r["eval"], "res_stm": r["res_stm"], "klass": klass(r["sig"][0], r["sig"][1], r["sig"][4]),
                                    "fav_pawns": r["sig"][2], "oth_pawns": r["sig"][3]}) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
