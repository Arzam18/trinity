#!/usr/bin/env python3
"""Does what the engine remembers between moves help or hurt? (Scout, 2 December 2026)

In a game Trinity keeps its hash table and its move statistics from one
move to the next. This tool measures what that memory is worth at an
equal search size, and how often it leads to a worse move than a search
that starts from nothing. Used for scout/2026-12-02.md (ESTIMATES.md,
second referee check, item (b)).

One build plays itself at a fixed number of nodes per move:
  "kept"   plays as in a real game (cleared only at the start of a game);
  "fresh"  is told `ucinewgame` before every move, which clears the hash
           and everything the search has learned (src/uci.rs).
So the match result is the worth of the memory, with speed and the clock
taken out.

Same-position comparison (for the first <shadow pairs> openings): at every
move of the kept side a third, fresh copy searches the same position with
the same nodes. Where its move differs from the kept side's, a fresh
search <judge factor> times as large scores the position after each of the
two moves. That gives how often the kept search plays the better move, how
often the worse one, and by how much on average.

Run it from anywhere (Linux, Python 3; it needs scout/fixed-nodes-match.py
next to it, whose board, engine and match rules it uses):

    python3 scout/kept-vs-fresh.py <engine> <nodes> <pairs> <seed> <out.jsonl> [shadow pairs] [judge factor]

    engine         path of a built Trinity binary
    nodes          nodes per move for both sides
    pairs          number of openings; each is played twice, colours reversed
    seed           any number; picks the openings
    out.jsonl      results, one line per pair; a run started again with the
                   same line continues from it
    shadow pairs   openings with the same-position comparison (default 0)
    judge factor   size of the scoring search, in multiples of nodes (default 20)

The runs of 2 December (4 cores):

    python3 scout/kept-vs-fresh.py <engine> 20000 600 21 a.jsonl 60 20
    python3 scout/kept-vs-fresh.py <engine> 200000 12 22 b.jsonl 12 20

Check that the tool works: add --both-fresh as the last word. Then both
sides are cleared before every move, play the same game twice, and every
pair must split 1-1 (exactly 50%).

Scores are the engine's own centipawns. A move counts as better or worse
when the scoring search separates the two by more than 20. The error bar
of the average treats each opening pair as one unit, since the positions
of one game are not independent.

It is a measuring tool only: it changes nothing in the engine or the tests.
"""
import importlib.util, json, math, os, re, sys, threading

sys.dont_write_bytecode = True   # no scout/__pycache__ left behind in the repository
_here =os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("fixed_nodes_match", os.path.join(_here, "fixed-nodes-match.py"))
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)

MOVE = re.compile(r"^[a-h][1-8][a-h][1-8][qrbn]?$")
CAP = 1000      # a score counts for at most this much in the average
MARGIN = 20     # centipawns: closer than this counts as equal


class Fresh(M.Eng):
    """An engine that forgets everything before every move."""

    def go(self, fen, moves):
        self.newgame()
        return super().go(fen, moves)


def value_after(judge, fen, moves, move, own_score):
    """What the position after `move` is worth to the side that played it."""
    reply, score = judge.go(fen, moves + [move])
    if not MOVE.match(reply):                      # no legal reply: mate or stalemate
        return 30000 if (own_score is not None and own_score >= 29000) else 0
    return -(score if score is not None else 0)


def play(white, black, fen, kept_side, shadow, judge, record):
    """One game by the rules of fixed-nodes-match.py. Returns White's result
    and how the game ended. If `shadow` is given, every move of `kept_side`
    is compared with a fresh search of the same position."""
    bd = M.Bd(fen)
    moves = []
    seen = {bd.key(): 1}
    hist = {"w": [], "b": []}
    eng = {"w": white, "b": black}
    for _ in range(600):
        side = bd.stm
        mv, sc = eng[side].go(fen, moves)
        if mv in ("0000", "(none)") or not MOVE.match(mv):
            other = "b" if side == "w" else "w"
            last = hist[other][-1] if hist[other] else 0
            if last >= 29000:
                return (1.0 if other == "w" else 0.0), "mate"
            return 0.5, "stalemate"
        if shadow is not None and side == kept_side:
            mf, sf = shadow.go(fen, moves)
            record["n"] += 1
            if MOVE.match(mf) and mf != mv:
                vk = value_after(judge, fen, moves, mv, sc)
                vf = value_after(judge, fen, moves, mf, sf)
                record["diff"].append([vk, vf])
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


def clamp(x):
    return max(-CAP, min(CAP, x))


def shadow_summary(rows):
    rows = [r for r in rows if r.get("sh")]
    n = sum(r["sh"]["n"] for r in rows)
    if n == 0:
        return "same-position comparison: none"
    per_pair = [[clamp(vk) - clamp(vf) for vk, vf in r["sh"]["diff"]] for r in rows]
    d = [x for p in per_pair for x in p]
    k = len(d)
    if k == 0:
        return f"same-position comparison: {n} positions, the two moves never differed"
    better = sum(1 for x in d if x > MARGIN)
    worse = sum(1 for x in d if x < -MARGIN)
    mean = sum(d) / k
    se = math.sqrt(sum(sum(x - mean for x in p) ** 2 for p in per_pair)) / k   # opening pairs as units
    med = sorted(d)[k // 2]
    return (f"same-position comparison: {n} positions of the kept side in {len(rows)} pairs; the fresh search plays another move in "
            f"{k} ({100 * k / n:.1f}%). There the kept move is better in {better} ({100 * better / k:.1f}%), worse in {worse} "
            f"({100 * worse / k:.1f}%), within {MARGIN} in {k - better - worse} ({100 * (k - better - worse) / k:.1f}%); "
            f"average kept minus fresh {mean:+.1f} +/- {1.96 * se:.1f} centipawns (median {med:+d}); "
            f"over all {n} positions {mean * k / n:+.1f} +/- {1.96 * se * k / n:.1f}")


def main():
    args = sys.argv[1:]
    both_fresh = "--both-fresh" in args
    args = [a for a in args if a != "--both-fresh"]
    if len(args) < 5:
        print(__doc__)
        sys.exit(1)
    path, nodes, pairs, seed, out = args[0], int(args[1]), int(args[2]), int(args[3]), args[4]
    shadow_pairs = int(args[5]) if len(args) > 5 else 0
    factor = int(args[6]) if len(args) > 6 else 20
    fens = []
    with open(M.HELDOUT) as f:
        for line in f:
            fen = line.rsplit(";", 1)[0].strip()
            if int(fen.split()[5]) in (9, 10):
                fens.append(fen)
    import random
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
    step = 100 if pairs >= 400 else max(1, pairs // 6)
    print(f"A = kept{' (cleared too: --both-fresh)' if both_fresh else ''}, B = fresh; {path} at {nodes} nodes; {pairs} pairs planned, "
          f"{len(done)} already done; same-position comparison on the first {shadow_pairs} pairs, scored at {nodes * factor} nodes", flush=True)

    def worker(idx):
        A = Fresh(path, nodes) if both_fresh else M.Eng(path, nodes)
        B = Fresh(path, nodes)
        S = J = None
        while True:
            with lock:
                if not todo:
                    break
                i = todo.pop(0)
            fen = fens[i % len(fens)]
            rec = None
            if i < shadow_pairs:
                if S is None:
                    S, J = Fresh(path, nodes), Fresh(path, nodes * factor)
                rec = {"n": 0, "diff": []}
            sh = S if rec is not None else None
            A.newgame(); B.newgame()
            r1, why1 = play(A, B, fen, "w", sh, J, rec)      # A (kept) is White
            A.newgame(); B.newgame()
            r2, why2 = play(B, A, fen, "b", sh, J, rec)      # A (kept) is Black
            row = {"i": i, "a1": r1, "a2": 1 - r2, "why": [why1, why2]}
            if rec is not None:
                row["sh"] = rec
            with lock:
                rows.append(row)
                with open(out, "a") as f:
                    f.write(json.dumps(row) + "\n")
                if len(rows) % step == 0:
                    print(M.summary(rows), flush=True)
                    if any(r.get("sh") for r in rows):
                        print("  " + shadow_summary(rows), flush=True)
        for e in (A, B, S, J):
            if e is not None:
                e.quit()

    ts = [threading.Thread(target=worker, args=(k,)) for k in range(4)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    print("FINAL " + M.summary(rows), flush=True)
    print("FINAL " + shadow_summary(rows), flush=True)
    why = {}
    for r in rows:
        for w in r["why"]:
            why[w] = why.get(w, 0) + 1
    print("endings:", why, flush=True)


if __name__ == "__main__":
    main()
