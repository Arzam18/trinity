#!/usr/bin/env python3
"""How far does a build's score in endings run ahead of the games' results?
(Scout, 8 December 2026; used for scout/2026-12-08.md)

The same question as measurements/2026-12-08-endings ("too high"), asked in
a way that does not depend on the size of a build's numbers, so builds with
different networks can be put side by side:

- every position gets the build's own score from a small search
  (20,000 nodes by default, no tablebases);
- the build's own MIDDLEGAME positions (18 to 25 pieces) give its yardstick:
  for each size of score, how the side it favours really scored;
- for the ENDINGS (6 to 13 pieces) the yardstick turns the score into a
  promise, and the promise is compared with the real results.

"Too high" is promise minus result, in points of a hundred. A build whose
ending scores mean what its middlegame scores mean shows about 0.

Positions: tools/net/data/heldout-positions.txt (Trinity's own calibration
games, each with its game's result). A fixed random sample keeps a run
short: 20,000 endings and 12,000 middlegame positions take about three
minutes per build on four cores.

Usage (Linux, Python 3):

  python3 scout/ending-fault.py [--nodes 20000] [--sample 20000 12000 7] \
      [--kinds] name=<build> [name=<build> ...]

  --sample <endings> <middlegame> <seed>   which positions (default as above)
  --kinds   a second table per build: by kind of advantage (the side ahead
            has more pieces, level pieces, fewer pieces) and by its pawns

Results of the searches are kept in the folder given by the environment
variable ENDING_FAULT_CACHE (default: a folder "ending-fault-cache" in the
system's temporary folder), so a second run with other options is quick.

It is a measuring tool only: it changes nothing in the engine or the tests.
"""
import json, math, os, random, subprocess, sys, tempfile, threading

sys.dont_write_bytecode = True
HELD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "net", "data", "heldout-positions.txt")
CACHE = os.environ.get("ENDING_FAULT_CACHE", os.path.join(tempfile.gettempdir(), "ending-fault-cache"))
VALUE = {"q": 9, "r": 5, "b": 3, "n": 3}


def load():
    rows = []
    for line in open(HELD):
        fen, r = line.rsplit(";", 1)
        fen = fen.strip()
        board, stm = fen.split()[0], fen.split()[1]
        rows.append((fen, float(r) if stm == "w" else 1 - float(r), board, stm))
    return rows


def searched(engine, fens, nodes, idx):
    res, todo, lock = {}, list(idx), threading.Lock()

    def worker():
        p = subprocess.Popen([engine], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)
        p.stdin.write("uci\nsetoption name Hash value 8\nisready\n")
        p.stdin.flush()
        while p.stdout.readline().strip() != "readyok":
            pass
        while True:
            with lock:
                if not todo:
                    break
                i = todo.pop()
            p.stdin.write("ucinewgame\nposition fen %s\ngo nodes %d\n" % (fens[i], nodes))
            p.stdin.flush()
            sc = 0
            while True:
                l = p.stdout.readline()
                if l.startswith("info") and " score " in l:
                    t = l.split()
                    k = t.index("score")
                    sc = int(t[k + 2]) if t[k + 1] == "cp" else (30000 if int(t[k + 2]) > 0 else -30000)
                elif l.startswith("bestmove"):
                    break
            with lock:
                res[i] = sc
        p.stdin.write("quit\n")
        p.stdin.flush()

    ts = [threading.Thread(target=worker) for _ in range(4)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    return res


def yardstick(xs, ys, bins=120):
    """Score -> how that side scored, never falling as the score rises."""
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    n, pts = len(order), []
    for b in range(bins):
        seg = order[b * n // bins:(b + 1) * n // bins]
        if seg:
            pts.append([sum(ys[i] for i in seg), len(seg), sum(xs[i] for i in seg) / len(seg)])
    blocks = []
    for sy, k, x in pts:
        blocks.append([sy, k, x * k])
        while len(blocks) > 1 and blocks[-2][0] / blocks[-2][1] > blocks[-1][0] / blocks[-1][1]:
            b = blocks.pop()
            for j in range(3):
                blocks[-1][j] += b[j]
    px = [b[2] / b[1] for b in blocks]
    py = [b[0] / b[1] for b in blocks]

    def f(x):
        if x <= px[0]:
            return py[0]
        if x >= px[-1]:
            return py[-1]
        lo, hi = 0, len(px) - 1
        while hi - lo > 1:
            m = (lo + hi) // 2
            if px[m] <= x:
                lo = m
            else:
                hi = m
        return py[lo] + (x - px[lo]) / (px[hi] - px[lo]) * (py[hi] - py[lo])

    return f


def opposite_bishops_only(board):
    others = [c for c in board if c.isalpha() and c not in "KkPp"]
    if sorted(others) != ["B", "b"]:
        return False
    colour, rank, file = {}, 7, 0
    for ch in board:
        if ch == "/":
            rank, file = rank - 1, 0
        elif ch.isdigit():
            file += int(ch)
        else:
            if ch in "Bb":
                colour[ch] = (rank + file) % 2
            file += 1
    return colour["B"] != colour["b"]


def main():
    args = sys.argv[1:]
    nodes, ne, nm, seed, kinds = 20000, 20000, 12000, 7, False
    if "--nodes" in args:
        k = args.index("--nodes")
        nodes = int(args[k + 1])
        del args[k:k + 2]
    if "--sample" in args:
        k = args.index("--sample")
        ne, nm, seed = int(args[k + 1]), int(args[k + 2]), int(args[k + 3])
        del args[k:k + 4]
    if "--kinds" in args:
        kinds = True
        args.remove("--kinds")
    if not args:
        print(__doc__)
        sys.exit(1)
    os.makedirs(CACHE, exist_ok=True)
    rows = load()
    n = len(rows)
    pieces = [sum(1 for ch in r[2] if ch.isalpha()) for r in rows]
    ends = [i for i in range(n) if 6 <= pieces[i] <= 13]
    mids = [i for i in range(n) if 18 <= pieces[i] <= 25]
    rnd = random.Random(seed)
    rnd.shuffle(ends)
    rnd.shuffle(mids)
    ends, mids = ends[:ne], mids[:nm]
    use = sorted(ends + mids)
    print("%d endings (6 to 13 pieces), %d middlegame positions (18 to 25), %d nodes a position" % (len(ends), len(mids), nodes))
    print("points too high: the build's own middlegame promise minus the real result (promise > result, positions)\n")
    print("%-14s| %-6s| %-28s| %-28s| %-28s| promise 65-85%% by the pawns of the side ahead: 1 / 2 / 3+ / opposite bishops only" % (
        "build", "all", "promise 55 to 65%", "promise 65 to 85%", "promise 85 to 97%"))
    for spec in args:
        name, engine = spec.split("=")
        cf = os.path.join(CACHE, "%s-%d-%d-%d-%d.json" % (name, nodes, ne, nm, seed))
        if os.path.exists(cf):
            d = {int(k): v for k, v in json.load(open(cf)).items()}
        else:
            d = searched(engine, [r[0] for r in rows], nodes, use)
            json.dump(d, open(cf, "w"))
        size = {i: abs(d[i]) for i in use}
        res = {i: (rows[i][1] if d[i] >= 0 else 1 - rows[i][1]) for i in use}
        f = yardstick([size[i] for i in mids], [res[i] for i in mids])
        prom = {i: f(size[i]) for i in ends}

        def th(idx, least=150):
            if len(idx) < least:
                return None
            dd = [prom[i] - res[i] for i in idx]
            m = sum(dd) / len(dd)
            se = math.sqrt(sum((x - m) ** 2 for x in dd) / len(dd) / len(dd))
            return 100 * m, 196 * se, 100 * sum(prom[i] for i in idx) / len(idx), 100 * sum(res[i] for i in idx) / len(idx), len(idx)

        def cell(idx):
            t = th(idx)
            return "%-28s" % ("--" if t is None else "%+5.1f +/- %.1f (%.0f > %.0f, %d)" % t)

        def short(idx):
            t = th(idx)
            return "--" if t is None else "%+.0f" % t[0]

        everything = th([i for i in ends if 0.55 <= prom[i] < 0.97])
        by = {}
        for i in ends:
            if 0.65 <= prom[i] < 0.85:
                fav_white = (rows[i][3] == "w") == (d[i] >= 0)
                key = "ob" if opposite_bishops_only(rows[i][2]) else min(rows[i][2].count("P" if fav_white else "p"), 3)
                by.setdefault(key, []).append(i)
        print("%-14s| %+5.1f | " % (name, everything[0]) + "| ".join(cell([i for i in ends if a <= prom[i] < b]) for a, b in ((0.55, 0.65), (0.65, 0.85), (0.85, 0.97)))
              + "| " + " / ".join(short(by.get(k, [])) for k in (1, 2, 3, "ob")), flush=True)
        if kinds:
            cls = {}
            for i in ends:
                if not 0.60 <= prom[i] <= 0.97:
                    continue
                fav_white = (rows[i][3] == "w") == (d[i] >= 0)
                w = sum(VALUE.get(c.lower(), 0) for c in rows[i][2] if c.isupper())
                b = sum(VALUE.get(c, 0) for c in rows[i][2] if c.islower())
                diff = (w - b) if fav_white else (b - w)
                kind = "more pieces" if diff >= 1 else ("level pieces" if diff == 0 else "fewer pieces")
                p = min(rows[i][2].count("P" if fav_white else "p"), 4)
                for key in ((kind, p), ("all", p), (kind, "any"), ("all", "any")):
                    cls.setdefault(key, []).append(i)

            def c2(idx):
                t = th(idx, 100)
                return "%-22s" % ("--" if t is None else "%+5.1f +/- %.1f (%d)" % (t[0], t[1], t[4]))

            print("    where it promises 60% or more, by what the side ahead has:")
            print("    %-13s| %-22s| %-22s| %-22s| %-22s| %-22s| all" % ("", "no pawn", "1 pawn", "2 pawns", "3 pawns", "4 or more"))
            for kind in ("more pieces", "level pieces", "fewer pieces", "all"):
                print("    %-13s| " % kind + "| ".join(c2(cls.get((kind, p), [])) for p in range(5)) + "| " + c2(cls.get((kind, "any"), [])))
            print(flush=True)


if __name__ == "__main__":
    main()
