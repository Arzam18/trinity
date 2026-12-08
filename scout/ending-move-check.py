#!/usr/bin/env python3
"""Where two builds choose different moves, which move does the referee rate higher?
(Scout, 8 December 2026; used for scout/2026-12-08.md)

A check for a candidate that changes the evaluation of endings: its score
may come closer to the referee's and still not change, or not improve, the
moves it plays. Here every build searches the same positions; where a build
plays another move than main, the referee scores the two positions that
arise, and the difference is the gain or loss of that choice.

The referee is Stockfish as fetched by release/get_referee.sh (the program
only), used purely to score positions (CLAUDE.md, Originality rule, the
referee exception). Its score is turned into an expected result with the
curve that fits the table of measurements/2026-12-08-endings (+0.69 is
67%, +1.00 is 76%, +2.00 is 87%).

Three steps (Linux, Python 3):

  1. positions, one per line:
     python3 scout/ending-move-check.py held <n> <seed> <fewest pieces> <most pieces> > positions.txt
         a random sample of tools/net/data/heldout-positions.txt
     python3 scout/ending-move-check.py games <a Trinity build> <fewest> <most> <game.pgn> [...] > positions.txt
         every position of the games with Trinity to move and that many pieces

  2. the searches (four at a time; a stopped run continues where it was):
     REFEREE=<referee program> python3 scout/ending-move-check.py run positions.txt \
         <nodes> <referee nodes> out.jsonl main=<build> name=<build> [name=<build>@1.1 ...]
         The first build is the baseline. "@1.1" gives a build 1.1 times the
         nodes: main@1.1 under another name is the control, which shows how
         often a move changes for no reason.

  3. python3 scout/ending-move-check.py report out.jsonl

It is a measuring tool only: it changes nothing in the engine or the tests.
"""
import importlib.util, json, math, os, random, subprocess, sys, threading

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
HELD = os.path.join(HERE, "..", "tools", "net", "data", "heldout-positions.txt")


class Eng:
    def __init__(s, path, hash_mb=16):
        s.p = subprocess.Popen([path], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)
        s.p.stdin.write("uci\nsetoption name Hash value %d\nsetoption name Threads value 1\nisready\n" % hash_mb)
        s.p.stdin.flush()
        while s.p.stdout.readline().strip() != "readyok":
            pass

    def go(s, position, moves, nodes):
        spec = position if position.startswith("startpos") else "fen " + position
        if moves:
            spec += (" " if " moves " in spec else " moves ") + " ".join(moves)
        s.p.stdin.write("ucinewgame\nposition %s\ngo nodes %d\n" % (spec, nodes))
        s.p.stdin.flush()
        sc = None
        while True:
            l = s.p.stdout.readline()
            if not l:
                raise RuntimeError("an engine stopped")
            if l.startswith("info") and " score " in l:
                t = l.split()
                k = t.index("score")
                sc = int(t[k + 2]) if t[k + 1] == "cp" else (30000 - abs(int(t[k + 2]))) * (1 if int(t[k + 2]) > 0 else -1)
            elif l.startswith("bestmove"):
                return l.split()[1], sc

    def quit(s):
        try:
            s.p.stdin.write("quit\n")
            s.p.stdin.flush()
        except Exception:
            pass


def run(args):
    path, nodes, rnodes, out = args[0], int(args[1]), int(args[2]), args[3]
    referee = os.environ.get("REFEREE")
    if not referee:
        sys.exit("set REFEREE to the referee program (bash release/get_referee.sh <empty folder>)")
    engines, mult = [], {}
    for a in args[4:]:
        name, p = a.split("=")
        if "@" in p:
            p, m = p.rsplit("@", 1)
            mult[name] = float(m)
        engines.append((name, p))
    positions = [l.split(";")[0].strip() for l in open(path) if l.strip()]
    done = set()
    if os.path.exists(out):
        done = {json.loads(l)["i"] for l in open(out)}
    todo = [i for i in range(len(positions)) if i not in done]
    lock = threading.Lock()

    def worker():
        es = [Eng(p) for _, p in engines]
        ref = Eng(referee, 64)
        while True:
            with lock:
                if not todo:
                    break
                i = todo.pop(0)
            row = {"i": i, "fen": positions[i], "mv": {}, "sc": {}, "ref": {}}
            for (name, _), e in zip(engines, es):
                row["mv"][name], row["sc"][name] = e.go(positions[i], [], int(nodes * mult.get(name, 1.0)))
            distinct = set(row["mv"].values())
            if len(distinct) > 1:
                for m in distinct:
                    if m in ("(none)", "0000"):
                        continue
                    sc = ref.go(positions[i], [m], rnodes)[1]
                    row["ref"][m] = None if sc is None else -sc     # for the side that moved
            with lock:
                with open(out, "a") as f:
                    f.write(json.dumps(row) + "\n")
        for e in es + [ref]:
            e.quit()

    ts = [threading.Thread(target=worker) for _ in range(4)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()


def expected(cp):
    return 1 / (1 + math.exp(-1.05 * max(-3000, min(3000, cp)) / 100))


def report(path):
    rows = [json.loads(l) for l in open(path)]
    names = list(rows[0]["mv"])
    base, others = names[0], names[1:]
    print("%s: %d positions; baseline %s" % (path, len(rows), base))
    print("per other move: the referee's expected result after the build's move minus after the baseline's, in hundredths of a game point")
    print("better / worse: by more than 2 hundredths\n")

    def line(label, sel, name):
        diff = [r for r in sel if r["mv"][name] != r["mv"][base] and r["ref"].get(r["mv"][name]) is not None and r["ref"].get(r["mv"][base]) is not None]
        if len(sel) < 30 or len(diff) < 2:
            return
        d = [expected(r["ref"][r["mv"][name]]) - expected(r["ref"][r["mv"][base]]) for r in diff]
        m = sum(d) / len(d)
        se = math.sqrt(sum((x - m) ** 2 for x in d) / (len(d) - 1) / len(d))
        share = len(diff) / len(sel)
        print("  %-38s %-8s positions %5d | other move in %4.1f%% | referee: better %4d, worse %4d | per other move %+.2f +/- %.2f | game points per 100 positions %+.3f +/- %.3f" % (
            label, name, len(sel), 100 * share, sum(1 for x in d if x > 0.02), sum(1 for x in d if x < -0.02), 100 * m, 196 * se, 100 * share * m, 100 * share * 1.96 * se))

    for name in others:
        line("all", rows, name)
    print()
    for label, f in (("baseline sees itself 1.0 or more ahead", lambda s: s >= 100), ("baseline within 1.0", lambda s: -100 < s < 100), ("baseline 1.0 or more behind", lambda s: s <= -100)):
        for name in others:
            line(label, [r for r in rows if r["sc"][base] is not None and f(r["sc"][base])], name)


def held(args):
    n, seed, lo, hi = int(args[0]), int(args[1]), int(args[2]), int(args[3])
    rows = [l.split(";")[0].strip() for l in open(HELD)]
    rows = [f for f in rows if lo <= sum(1 for c in f.split()[0] if c.isalpha()) <= hi]
    random.Random(seed).shuffle(rows)
    print("\n".join(rows[:n]))


def games(args):
    spec = importlib.util.spec_from_file_location("tp", os.path.join(HERE, "table-pressure.py"))
    tp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tp)
    engine, lo, hi = args[0], int(args[1]), int(args[2])
    helper = tp.Engine(engine)
    helper.send("uci")
    helper.ready()
    for path in args[3:]:
        try:
            tri_white, moves, book = tp.read_game(path, helper)
        except Exception as ex:
            print("left out %s: %s" % (path, ex), file=sys.stderr)
            continue
        bd = tp.Board()
        for ply in range(len(moves)):
            if (ply % 2 == 0) == tri_white and lo <= len(bd.sq) <= hi:
                print("startpos moves " + " ".join(moves[:ply]))
            bd.push(moves[ply])
    helper.send("quit")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 6 and a[0] == "run":
        run(a[1:])
    elif len(a) == 2 and a[0] == "report":
        report(a[1])
    elif len(a) == 5 and a[0] == "held":
        held(a[1:])
    elif len(a) >= 5 and a[0] == "games":
        games(a[1:])
    else:
        print(__doc__)
        sys.exit(1)
