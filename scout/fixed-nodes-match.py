#!/usr/bin/env python3
"""Fixed-nodes match between two UCI engines (Scout, 29 November 2026).

Both engines search a fixed number of nodes per move, so speed is out of
the comparison: the result says how much better one plays PER NODE.
Used for scout/2026-11-29.md (the 2048 network against the 1024 one) and
named in NETWORK.md, section 4, as the gate for any future wider network.

Run it from anywhere (Linux, Python 3, no other tools needed):

    python3 scout/fixed-nodes-match.py <engineA> <nodesA> <engineB> <nodesB> <pairs> <seed> <out.jsonl>

    engineA, engineB  paths of two built Trinity binaries
    nodesA, nodesB    nodes per move for each (equal for a per-node test)
    pairs             number of openings; each is played twice, colours reversed
    seed              any number; picks the openings
    out.jsonl         results, one line per pair; an interrupted run that is
                      started again with the same line continues from it

The gate of NETWORK.md, section 4 (about 35 minutes on 4 cores):

    python3 scout/fixed-nodes-match.py <wide> 20000 <narrow> 20000 1200 11 gate.jsonl

    and, to see what a doubling is worth for the narrow engine (the ruler):

    python3 scout/fixed-nodes-match.py <narrow> 40000 <narrow> 20000 600 12 ruler.jsonl

It prints a line every 100 pairs and "FINAL ..." at the end: A's score,
Elo with its 95% margin (from the pairs), and the pentanomial counts.

What it does:
- Openings: Trinity's own held-out game positions at moves 9 and 10
  (tools/net/data/heldout-positions.txt).
- Four games at a time, Hash 16 MB, a new game for each engine every game.
- Rules: threefold repetition, 50 moves, bare kings or a lone minor piece,
  mate and stalemate (the engine to move has no move), and the adjudication
  of scripts/sprt.ps1 (draw: from move 40, both scores within 10 cp for 8
  moves each; resign: 3 moves in a row with one side at -600 or worse and
  the other at +600 or better).
- At a fixed number of nodes one thread plays the same game every time, so
  an engine against itself at equal nodes scores exactly 50% with every
  pair split 1-1. That is the check that the script and the builds work.

It is a measuring tool only: it changes nothing in the engine or the tests.
"""
import json, math, os, random, re, subprocess, sys, threading

HELDOUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "net", "data", "heldout-positions.txt")


class Bd:
    def __init__(s, fen):
        p = fen.split()
        s.sq = {}
        for ri, row in enumerate(p[0].split("/")):
            f = 0
            for c in row:
                if c.isdigit():
                    f += int(c)
                else:
                    s.sq["abcdefgh"[f] + str(8 - ri)] = c
                    f += 1
        s.stm = p[1]
        s.cast = p[2].replace("-", "")
        s.ep = p[3]
        s.half = int(p[4])
        s.full = int(p[5])

    def key(s):
        return "".join(sorted(k + v for k, v in s.sq.items())) + s.stm + s.cast + s.ep

    def push(s, u):
        a, b, pr = u[:2], u[2:4], u[4:]
        p = s.sq.pop(a)
        cap = b in s.sq
        if p in "Pp" and a[0] != b[0] and not cap:
            s.sq.pop(b[0] + a[1])
            cap = True
        if p in "Kk" and abs(ord(a[0]) - ord(b[0])) == 2:
            if b[0] == "g":
                s.sq["f" + a[1]] = s.sq.pop("h" + a[1])
            else:
                s.sq["d" + a[1]] = s.sq.pop("a" + a[1])
        s.sq[b] = (pr.upper() if p == "P" else pr) if pr else p
        for k, sqs in (("K", ("e1", "h1")), ("Q", ("e1", "a1")), ("k", ("e8", "h8")), ("q", ("e8", "a8"))):
            if a in sqs or b in sqs:
                s.cast = s.cast.replace(k, "")
        s.ep = "-"
        if p in "Pp" and abs(int(a[1]) - int(b[1])) == 2:
            s.ep = a[0] + str((int(a[1]) + int(b[1])) // 2)
        s.half = 0 if (p in "Pp" or cap) else s.half + 1
        if s.stm == "b":
            s.full += 1
        s.stm = "b" if s.stm == "w" else "w"

    def insufficient(s):
        others = [v.lower() for v in s.sq.values() if v.lower() != "k"]
        return len(others) == 0 or (len(others) == 1 and others[0] in "nb")


class Eng:
    def __init__(s, path, nodes):
        s.nodes = nodes
        s.p = subprocess.Popen([path], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)
        s.send("uci")
        s.send("setoption name Hash value 16")
        s.send("isready")
        while s.p.stdout.readline().strip() != "readyok":
            pass

    def send(s, t):
        s.p.stdin.write(t + "\n")
        s.p.stdin.flush()

    def newgame(s):
        s.send("ucinewgame")
        s.send("isready")
        while s.p.stdout.readline().strip() != "readyok":
            pass

    def go(s, fen, moves):
        s.send("position fen " + fen + (" moves " + " ".join(moves) if moves else ""))
        s.send(f"go nodes {s.nodes}")
        score = None
        while True:
            l = s.p.stdout.readline()
            if not l:
                raise RuntimeError("engine died")
            if l.startswith("info") and " score " in l:
                t = l.split()
                k = t.index("score")
                score = int(t[k + 2]) if t[k + 1] == "cp" else (30000 if int(t[k + 2]) > 0 else -30000)
            elif l.startswith("bestmove"):
                return l.split()[1], score

    def quit(s):
        try:
            s.send("quit")
        except Exception:
            pass


def play(white, black, fen):
    """Returns the result for White (1, 0.5 or 0) and how the game ended."""
    bd = Bd(fen)
    moves = []
    seen = {bd.key(): 1}
    hist = {"w": [], "b": []}
    eng = {"w": white, "b": black}
    for _ in range(600):
        side = bd.stm
        mv, sc = eng[side].go(fen, moves)
        if mv in ("0000", "(none)") or not re.match(r"^[a-h][1-8][a-h][1-8][qrbn]?$", mv):
            other = "b" if side == "w" else "w"
            last = hist[other][-1] if hist[other] else 0
            if last >= 29000:  # the side that just moved had announced mate
                return (1.0 if other == "w" else 0.0), "mate"
            return 0.5, "stalemate"
        hist[side].append(sc if sc is not None else 0)
        bd.push(mv)
        moves.append(mv)
        k = bd.key()
        seen[k] = seen.get(k, 0) + 1
        if seen[k] >= 3:
            return 0.5, "repetition"
        if bd.half >= 100:
            return 0.5, "fifty"
        if bd.insufficient():
            return 0.5, "material"
        w, b = hist["w"], hist["b"]
        if len(w) >= 3 and len(b) >= 3:
            if all(x >= 600 for x in w[-3:]) and all(x <= -600 for x in b[-3:]):
                return 1.0, "resign"
            if all(x <= -600 for x in w[-3:]) and all(x >= 600 for x in b[-3:]):
                return 0.0, "resign"
        if bd.full >= 40 and len(w) >= 8 and len(b) >= 8:
            if all(abs(x) <= 10 for x in w[-8:]) and all(abs(x) <= 10 for x in b[-8:]):
                return 0.5, "draw-adj"
    return 0.5, "length"


def summary(rows):
    n = len(rows)
    if n == 0:
        return "no pairs yet"
    ps = [(r["a1"] + r["a2"]) / 2 for r in rows]  # A's score per pair
    mu = sum(ps) / n
    var = sum((x - mu) ** 2 for x in ps) / max(1, n - 1)
    se = math.sqrt(var / n)
    penta = [sum(1 for r in rows if r["a1"] + r["a2"] == v) for v in (0, 0.5, 1, 1.5, 2)]
    if 0 < mu < 1:
        elo = -400 * math.log10(1 / mu - 1)
        err = 1.96 * se * 400 / (math.log(10) * mu * (1 - mu))
        e = f"Elo {elo:+.1f} +/- {err:.1f}"
    else:
        e = "Elo n/a"
    games = [r["a1"] for r in rows] + [r["a2"] for r in rows]
    dr = sum(1 for g in games if g == 0.5) / len(games)
    return f"pairs {n} (games {2 * n}): A scores {100 * mu:.2f}% ; {e} ; pentanomial {penta} ; draws {100 * dr:.0f}%"


def main():
    if len(sys.argv) != 8:
        print(__doc__)
        sys.exit(1)
    pa, na, pb, nb, pairs, seed, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]
    fens = []
    with open(HELDOUT) as f:
        for line in f:
            fen = line.rsplit(";", 1)[0].strip()
            if int(fen.split()[5]) in (9, 10):
                fens.append(fen)
    random.Random(seed).shuffle(fens)
    done = {}
    if os.path.exists(out):
        for l in open(out):
            try:
                r = json.loads(l)
                done[r["i"]] = r
            except Exception:
                pass
    todo = [i for i in range(pairs) if i not in done]
    lock = threading.Lock()
    rows = list(done.values())
    print(f"A = {pa} at {na} nodes ; B = {pb} at {nb} nodes ; {pairs} pairs planned, {len(done)} already done", flush=True)

    def worker(idx):
        A, B = Eng(pa, na), Eng(pb, nb)
        while True:
            with lock:
                if not todo:
                    break
                i = todo.pop(0)
            fen = fens[i % len(fens)]
            A.newgame(); B.newgame()
            r1, why1 = play(A, B, fen)       # A is White
            A.newgame(); B.newgame()
            r2, why2 = play(B, A, fen)       # A is Black
            row = {"i": i, "a1": r1, "a2": 1 - r2, "why": [why1, why2]}
            with lock:
                rows.append(row)
                with open(out, "a") as f:
                    f.write(json.dumps(row) + "\n")
                if len(rows) % 100 == 0:
                    print(summary(rows), flush=True)
        A.quit(); B.quit()

    ts = [threading.Thread(target=worker, args=(k,)) for k in range(4)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    print("FINAL " + summary(rows), flush=True)
    why = {}
    for r in rows:
        for w in r["why"]:
            why[w] = why.get(w, 0) + 1
    print("endings:", why, flush=True)


if __name__ == "__main__":
    main()
