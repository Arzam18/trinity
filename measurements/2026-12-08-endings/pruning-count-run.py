import json, subprocess, sys, threading
engine, src, lo, hi, every, depth = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
fens = []
for i, line in enumerate(open(src)):
    j = json.loads(line)
    if lo <= j["pieces"] <= hi:
        fens.append(j["fen"])
fens = fens[::every]
tot = [0] * 12
lock = threading.Lock()
def work(part):
    p = subprocess.Popen([engine], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)
    def send(x):
        p.stdin.write(x + "\n"); p.stdin.flush()
    send("uci")
    while "uciok" not in p.stdout.readline(): pass
    send("setoption name Hash value 16"); send("isready")
    while "readyok" not in p.stdout.readline(): pass
    for fen in part:
        send("ucinewgame"); send("position fen " + fen); send("go depth %d" % depth)
        while not p.stdout.readline().startswith("bestmove"): pass
    send("counts")
    while True:
        l = p.stdout.readline()
        if l.startswith("counts"):
            v = [int(x) for x in l.split()[1:]]
            break
    with lock:
        for k in range(12): tot[k] += v[k]
    send("quit"); p.wait()
ts = [threading.Thread(target=work, args=(fens[k::4],)) for k in range(4)]
[t.start() for t in ts]; [t.join() for t in ts]
print(len(fens), " ".join(map(str, tot)))
