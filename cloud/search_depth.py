#!/usr/bin/env python3
"""How deep does an engine search the same positions? (Why a change that
only rescales the evaluation can still cost strength: the pruning margins
keep their size, so the search may prune less. 8 December 2026.)

  python3 -I cloud/search_depth.py <engine> nodes <n> <in.jsonl> <out.jsonl> [workers] [every]
  python3 -I cloud/search_depth.py <engine> depth <d> <in.jsonl> <out.jsonl> [workers] [every]
  python3 -I cloud/search_depth.py compare <a.jsonl> <b.jsonl> [<positions.jsonl>]

"nodes": search each position with a fixed number of nodes and record the
last completed depth. "depth": search to a fixed depth and record the
nodes used. "every" takes each k-th position of the file (default 1).
"compare" prints the mean depth and the node ratio (b against a), and with
the positions file also by number of pieces.
"""
import json
import math
import subprocess
import sys
import threading

sys.dont_write_bytecode = True


def worker(engine, mode, n, fens, out, lock):
    p = subprocess.Popen([engine], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)

    def send(s):
        p.stdin.write(s + "\n")
        p.stdin.flush()
    send("uci")
    while "uciok" not in p.stdout.readline():
        pass
    send("setoption name Hash value 16")
    send("setoption name Threads value 1")
    send("isready")
    while "readyok" not in p.stdout.readline():
        pass
    for fen in fens:
        send("ucinewgame")
        send("position fen " + fen)
        send("go %s %d" % (mode, n))
        depth, nodes = 0, 0
        while True:
            line = p.stdout.readline()
            if not line or line.startswith("bestmove"):
                break
            w = line.split()
            if w[:1] == ["info"] and "depth" in w and "nodes" in w and "pv" in w:
                depth = int(w[w.index("depth") + 1])
                nodes = int(w[w.index("nodes") + 1])
        with lock:
            out.write(json.dumps({"fen": fen, "depth": depth, "nodes": nodes}) + "\n")
            out.flush()
    send("quit")
    p.wait()


def compare(a_path, b_path, pos_path):
    load = lambda path: {j["fen"]: j for j in map(json.loads, open(path))}
    a, b = load(a_path), load(b_path)
    pieces = lambda fen: sum(ch.isalpha() for ch in fen.split()[0])
    groups = [("all", 0, 99)]
    if pos_path:
        groups += [("6 to 9 pieces", 6, 9), ("10 to 13 pieces", 10, 13), ("14 to 17 pieces", 14, 17), ("18 or more", 18, 99)]
    print("%-18s %6s %10s %10s %14s" % ("", "n", "depth a", "depth b", "nodes b / a"))
    for label, lo, hi in groups:
        fens = [f for f in a if f in b and lo <= pieces(f) <= hi and a[f]["nodes"] > 0 and b[f]["nodes"] > 0]
        if len(fens) < 20:
            continue
        ratio = math.exp(sum(math.log(b[f]["nodes"] / a[f]["nodes"]) for f in fens) / len(fens))
        print("%-18s %6d %10.2f %10.2f %14.3f" % (label, len(fens), sum(a[f]["depth"] for f in fens) / len(fens),
                                                 sum(b[f]["depth"] for f in fens) / len(fens), ratio))
    return 0


def main():
    a = sys.argv[1:]
    if len(a) >= 3 and a[0] == "compare":
        return compare(a[1], a[2], a[3] if len(a) > 3 else None)
    if len(a) < 5 or a[1] not in ("nodes", "depth"):
        print(__doc__)
        return 1
    engine, mode, n, src, dst = a[0], a[1], int(a[2]), a[3], a[4]
    workers = int(a[5]) if len(a) > 5 else 4
    every = int(a[6]) if len(a) > 6 else 1
    fens = [json.loads(line)["fen"] for i, line in enumerate(open(src)) if i % every == 0]
    lock = threading.Lock()
    with open(dst, "w") as out:
        threads = [threading.Thread(target=worker, args=(engine, mode, n, fens[k::workers], out, lock)) for k in range(workers)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
    return 0


if __name__ == "__main__":
    sys.exit(main())
