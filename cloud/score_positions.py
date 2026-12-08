#!/usr/bin/env python3
"""Score many positions with a UCI engine at a fixed number of nodes.

  python3 -I cloud/score_positions.py <engine> <nodes> <in.jsonl> <out.jsonl> [workers]

in.jsonl: one JSON object per line with a "fen". out.jsonl gets
{"fen": ..., "cp": <score for the side to move, in the engine's own
centipawns; a mate is +/-3000>}. A run that is started again with the same
out.jsonl continues where it stopped. Used for the endings measurement of
8 December 2026 (Trinity's own search and the referee as a second judge).
"""
import json
import subprocess
import sys
import threading

sys.dont_write_bytecode = True


def worker(engine, nodes, fens, out, lock):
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
        send("go nodes %d" % nodes)
        cp = None
        while True:
            line = p.stdout.readline()
            if not line:
                break
            if line.startswith("bestmove"):
                break
            if " score " in line and " pv " in line or (" score " in line and cp is None):
                t = line.split()
                i = t.index("score")
                if t[i + 1] == "cp":
                    cp = int(t[i + 2])
                elif t[i + 1] == "mate":
                    cp = 3000 if int(t[i + 2]) > 0 else -3000
        if cp is None:
            continue
        with lock:
            out.write(json.dumps({"fen": fen, "cp": max(-3000, min(3000, cp))}) + "\n")
            out.flush()
    send("quit")
    p.wait()


def main():
    engine, nodes, src, dst = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
    workers = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    done = set()
    try:
        for line in open(dst):
            done.add(json.loads(line)["fen"])
    except FileNotFoundError:
        pass
    fens = []
    seen = set()
    for line in open(src):
        fen = json.loads(line)["fen"]
        if fen not in done and fen not in seen:
            seen.add(fen)
            fens.append(fen)
    print("to score: %d (already done: %d)" % (len(fens), len(done)), flush=True)
    lock = threading.Lock()
    with open(dst, "a") as out:
        ts = [threading.Thread(target=worker, args=(engine, nodes, fens[i::workers], out, lock)) for i in range(workers)]
        for t in ts:
            t.start()
        for t in ts:
            t.join()
    print("done", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
