#!/usr/bin/env python3
"""What does a full hash table cost, and what would a better one win back?
(Scout, 7 December 2026; used for scout/2026-12-07-2.md)

Trinity's hash table keeps one position per slot and overwrites it whenever
another position needs the slot. In a long search much of the table is
overwritten, and work that was already done is done again. This tool counts
how much, on real games, without changing what the engine plays.

It needs a COUNTING BUILD: main's source with scout/tt-shadow.patch applied
in a scratch copy (never in the repository's engine). That build searches
exactly as main does (same bench) and, when the environment variable
TT_SHADOW_MB is set, keeps two extra tables that are only counted, never
used:
- a "shadow" table of TT_SHADOW_MB megabytes, large enough never to fill:
  what a table without pressure would still know;
- a table of the SAME size as the real one with four positions per slot,
  where a new position always goes in and the least useful one goes out
  (an empty place first, then one from an earlier search, the shallowest
  first; then the shallowest of this search).
At every look-up it counts whether the real table can end the node's search
at once ("cut"), whether the shadow could, and whether the four-per-slot
table could; and it adds up the nodes searched below every cut the real
table has lost.

Two steps (Linux, Python 3, no other tools):

  1. replay: Trinity's own moves of real games, the table carried from move
     to move as in a game, a fixed number of nodes per search:

     TT_SHADOW_MB=2048 python3 scout/table-pressure.py replay <counting build> \
         <nodes> <hash MB> <out.jsonl> <last move> <game.pgn> [<game.pgn> ...]

     Trinity's side is found from the PGN's White tag; book moves (comment
     "(Book)") are skipped. An interrupted run continues where it stopped.
     Memory: about TT_SHADOW_MB + 2 x hash per game, and WORKERS games run
     at a time (environment variable WORKERS, default 2).

  2. report:  python3 scout/table-pressure.py report <out.jsonl>

A third use needs no counting build: the SPEED of a build with another
table against main, on the same replayed games (the bench's small searches
hardly use the table). The two builds take turns game by game and only the
searches are timed:

     python3 scout/table-pressure.py speed <main build> <other build> \
         <nodes> <hash MB> <last move> <game.pgn> [<game.pgn> ...]

  It prints the other build's speed as a share of main's, with a 95% margin
  from the games. Run it on an otherwise idle machine.

The conditions measured on 7 December (eight CCRL games, moves up to 40):
    fast test          250,000 nodes, Hash 16    (8+0.08)
    calibration        600,000 nodes, Hash 16    (10+0.1)
    CCRL               20,000,000 nodes, Hash 256 (12 minutes + 8 seconds a
                       move: Trinity thinks 17.5 s a move at about 1.2
                       million nodes a second there)
    CCRL's pressure in a small search: 100,000 nodes, Hash 1

It is a measuring tool only: it changes nothing in the engine or the tests.
"""
import json, os, re, subprocess, sys, threading

sys.dont_write_bytecode = True
START = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"


class Board:
    """Just enough of a board to turn the PGN's moves into the engine's notation."""

    def __init__(s):
        s.sq = {}
        for ri, row in enumerate(START.split()[0].split("/")):
            f = 0
            for c in row:
                if c.isdigit():
                    f += int(c)
                else:
                    s.sq["abcdefgh"[f] + str(8 - ri)] = c
                    f += 1
        s.white = True

    def push(s, u):
        a, b, pr = u[:2], u[2:4], u[4:]
        p = s.sq.pop(a)
        if p in "Pp" and a[0] != b[0] and b not in s.sq:
            s.sq.pop(b[0] + a[1])
        if p in "Kk" and abs(ord(a[0]) - ord(b[0])) == 2:
            if b[0] == "g":
                s.sq["f" + a[1]] = s.sq.pop("h" + a[1])
            else:
                s.sq["d" + a[1]] = s.sq.pop("a" + a[1])
        s.sq[b] = (pr.upper() if p == "P" else pr) if pr else p
        s.white = not s.white


class Engine:
    def __init__(s, path):
        s.p = subprocess.Popen([path], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)

    def send(s, t):
        s.p.stdin.write(t + "\n")
        s.p.stdin.flush()

    def ready(s):
        s.send("isready")
        while s.p.stdout.readline().strip() != "readyok":
            pass

    def legal(s, moves):
        s.send("position startpos" + (" moves " + " ".join(moves) if moves else ""))
        s.send("go perft 1")
        out = []
        while True:
            l = s.p.stdout.readline().strip()
            if l.startswith("Nodes searched"):
                return out
            m = re.match(r"^([a-h][1-8][a-h][1-8][qrbn]?):", l)
            if m:
                out.append(m.group(1))

    def search(s, prefix, nodes):
        s.send("position startpos" + (" moves " + " ".join(prefix) if prefix else ""))
        s.send("go nodes %d" % nodes)
        hashfull, counts = 0, None
        while True:
            l = s.p.stdout.readline()
            if not l:
                raise RuntimeError("engine stopped (out of memory?)")
            if l.startswith("info depth"):
                t = l.split()
                hashfull = int(t[t.index("hashfull") + 1])
            elif l.startswith("info string shadow"):
                w = l.split()
                k = w.index("nodes")
                counts = [int(x) for x in w[3:k]] + [int(w[k + 1])]
            elif l.startswith("bestmove"):
                return hashfull, counts


def to_uci(san, bd, legal):
    t = san.rstrip("+#!?")
    if t in ("O-O", "0-0"):
        return "e1g1" if bd.white else "e8g8"
    if t in ("O-O-O", "0-0-0"):
        return "e1c1" if bd.white else "e8c8"
    promo = ""
    if "=" in t:
        t, promo = t.split("=")
        promo = promo[0].lower()
    piece = t[0] if t[0] in "KQRBN" else "P"
    core = (t[1:] if piece != "P" else t).replace("x", "")
    target, hint = core[-2:], core[:-2]
    want = piece if bd.white else piece.lower()
    c = [u for u in legal if u[2:4] == target and bd.sq.get(u[:2]) == want and u[4:] == promo and all(ch in u[:2] for ch in hint)]
    if len(c) != 1:
        raise ValueError("cannot read the move %s" % san)
    return c[0]


def read_game(path, helper):
    text = open(path, encoding="utf-8", errors="replace").read()
    tri_white = re.search(r'\[White "([^"]+)"', text).group(1).lower().startswith("trinity")
    body = text.split("\n\n", 1)[1]
    bd, moves, book = Board(), [], []
    for tok in re.findall(r"\{[^}]*\}|[^\s{}]+", body):
        if tok.startswith("{"):
            if moves and len(book) == len(moves) - 1:
                book.append("(Book)" in tok)
            continue
        tok = re.sub(r"^\d+\.+", "", tok)
        if not tok or tok in ("1-0", "0-1", "1/2-1/2", "*"):
            continue
        if len(book) < len(moves):
            book.append(False)
        u = to_uci(tok, bd, helper.legal(moves))
        bd.push(u)
        moves.append(u)
    while len(book) < len(moves):
        book.append(False)
    return tri_white, moves, book


def speed(args):
    import time
    a, b, nodes, mb, last = args[0], args[1], int(args[2]), int(args[3]), int(args[4])
    helper = Engine(a)
    helper.send("uci")
    helper.ready()
    games = [read_game(p, helper) for p in args[5:]]
    helper.send("quit")

    def run(path, game):
        tri_white, moves, book = game
        e = Engine(path)
        e.send("uci")
        e.send("setoption name Hash value %d" % mb)
        e.ready()
        e.send("ucinewgame")
        e.ready()
        spent = 0.0
        for ply in range(len(moves)):
            if (ply % 2 == 0) != tri_white or book[ply] or ply // 2 + 1 > last:
                continue
            e.send("position startpos moves " + " ".join(moves[:ply]))
            t0 = time.perf_counter()
            e.send("go nodes %d" % nodes)
            while not e.p.stdout.readline().startswith("bestmove"):
                pass
            spent += time.perf_counter() - t0
        e.send("quit")
        e.p.wait()
        return spent

    ta = tb = 0.0
    ratios = []
    for rnd in range(2):
        for i, g in enumerate(games):
            r = {}
            for path in ((a, b) if (i + rnd) % 2 == 0 else (b, a)):
                r[path] = run(path, g)
            ta += r[a]
            tb += r[b]
            ratios.append(r[a] / r[b])
    m = sum(ratios) / len(ratios)
    sd = (sum((x - m) ** 2 for x in ratios) / max(1, len(ratios) - 1)) ** 0.5
    print("Hash %d, %d nodes a search, %d replays each: main %.1f s, the other build %.1f s" % (mb, nodes, len(ratios), ta, tb))
    print("speed of the other build against main: %.3f +/- %.3f (95%%, from the games)" % (m, 1.96 * sd / len(ratios) ** 0.5))


def replay(args):
    engine, nodes, mb, out, last = args[0], int(args[1]), int(args[2]), args[3], int(args[4])
    if not os.environ.get("TT_SHADOW_MB"):
        sys.exit("set TT_SHADOW_MB (the size of the shadow table); see the top of this file")
    helper = Engine(engine)
    helper.send("uci")
    helper.ready()
    games = []
    for path in args[5:]:
        try:
            games.append((os.path.basename(path),) + read_game(path, helper))
        except Exception as ex:
            print("left out %s: %s" % (path, ex), flush=True)
    helper.send("quit")
    done = set()
    if os.path.exists(out):
        done = {json.loads(l)["game"] for l in open(out)}
    todo = [g for g in games if g[0] not in done]
    print("%d games read, %d to replay" % (len(games), len(todo)), flush=True)
    lock = threading.Lock()

    def worker():
        while True:
            with lock:
                if not todo:
                    return
                name, tri_white, moves, book = todo.pop(0)
            e = Engine(engine)
            e.send("uci")
            e.send("setoption name Hash value %d" % mb)
            e.ready()
            e.send("ucinewgame")
            e.ready()
            rows = []
            for ply in range(len(moves)):
                if (ply % 2 == 0) != tri_white or book[ply] or ply // 2 + 1 > last:
                    continue
                hashfull, counts = e.search(moves[:ply], nodes)
                if counts is None:
                    sys.exit("this build prints no counts: it is not the counting build, or TT_SHADOW_MB is not set")
                rows.append({"ply": ply, "hashfull": hashfull, "sh": counts})
            e.send("quit")
            with lock:
                with open(out, "a") as f:
                    f.write(json.dumps({"game": name, "hash": mb, "nodes": nodes, "searches": rows}) + "\n")
                print("done %s: %d searches" % (name, len(rows)), flush=True)

    ts = [threading.Thread(target=worker) for _ in range(int(os.environ.get("WORKERS", "2")))]
    for t in ts:
        t.start()
    for t in ts:
        t.join()


def report(path):
    rows = [json.loads(l) for l in open(path)]
    tot, n, hf, per = [0] * 65, 0, [], []
    for r in rows:
        for s in r["searches"]:
            c = s["sh"]
            for i, v in enumerate(c):
                tot[i] += v
            n += 1
            hf.append(s["hashfull"])
            per.append((c[16] + c[26]) / max(1, c[-1]))
    N = tot[64]
    pc = lambda a, b: 100.0 * a / max(1, b)
    print("%s: %d searches in %d games, %d nodes a search, Hash %d MB, %.1f million nodes" % (path, n, len(rows), rows[0]["nodes"], rows[0]["hash"], N / 1e6))
    print("  share of the table written by one search (at its last full depth): mean %.1f%%" % (sum(hf) / max(1, n) / 10))
    print("  look-ups in the main search: %d; the real table knows the position in %.1f%%, the shadow in %.1f%%" % (tot[0], pc(tot[1], tot[0]), pc(tot[2], tot[0])))
    print("  cuts: real table %.2f%% of look-ups, shadow %.2f%%, four per slot %.2f%%" % (pc(tot[3], tot[0]), pc(tot[4], tot[0]), pc(tot[42], tot[0])))
    print("  cuts the real table has lost: %.1f%% of the shadow's (cuts the shadow lacks: %d)" % (pc(tot[5], tot[4]), tot[7]))
    print("    by depth left to search, 1-3 / 4-7 / 8-11 / 12-15 / 16 and more: " + " / ".join("%.1f%%" % pc(tot[8 + i], tot[5]) for i in range(5)))
    print("    lost entry stored in this search %.0f%%, in the search before %.0f%%, earlier %.0f%%" % tuple(pc(tot[13 + i], tot[5]) for i in range(3)))
    print("  NODES searched below lost cuts: %.2f%% of all nodes (main search %.2f%%, quiescence %.2f%%)" % (pc(tot[16] + tot[26], N), pc(tot[16], N), pc(tot[26], N)))
    print("    by depth left, 1-3 / 4-7 / 8-11 / 12-15 / 16 and more: " + " / ".join("%.2f%%" % pc(tot[30 + i], N) for i in range(5)))
    print("    per search: median %.2f%%, nine in ten under %.2f%%" % (100 * sorted(per)[len(per) // 2], 100 * sorted(per)[int(len(per) * 0.9)]))
    print("  no stored move where the shadow has one: %.2f%% of the nodes that are not cut" % pc(tot[17], tot[18]))
    price = [tot[30 + i] / max(1, tot[8 + i]) for i in range(5)]
    back = sum(tot[50 + i] * price[i] for i in range(5))
    print("  FOUR PER SLOT, same memory:")
    print("    it cuts where the real table does not: %d; the real table cuts where it does not: %d; net %.0f%% of the lost cuts" % (tot[43], tot[44], pc(tot[43] - tot[44], tot[5])))
    print("    nodes below lost cuts that it would have cut: %.2f%% of all nodes" % pc(tot[58], N))
    print("    nodes it would lose where the real table cuts (priced at the mean per depth class): about %.2f%%" % pc(back, N))
    print("    NET: about %.2f%% of all nodes" % (pc(tot[58], N) - pc(back, N)))
    print("    a stored move where the real table has none: %.2f%% of nodes not cut; the other way round %.2f%%" % (pc(tot[55], tot[18]), pc(tot[56], tot[18])))


if __name__ == "__main__":
    if len(sys.argv) >= 8 and sys.argv[1] == "replay":
        replay(sys.argv[2:])
    elif len(sys.argv) == 3 and sys.argv[1] == "report":
        report(sys.argv[2])
    elif len(sys.argv) >= 8 and sys.argv[1] == "speed":
        speed(sys.argv[2:])
    else:
        print(__doc__)
        sys.exit(1)
