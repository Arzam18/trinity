"""X, the number that decides the size of her own scores (Session, 27 December 2026).

    python3 measure/turn0_x.py <leela-sample.data>

Asks main's network for its number on every position of the sample (Leela
positions in bulletformat, made by tools/net/kb16.ps1 -MeasureOnly) and fits
K to the games' results, as measure/turn0_scale.py did for her own positions
(526 the network, 609 the saved score). The referee's rule of 26 December,
written before X was seen: X from 385 to 470 and the factor is
309.8 x 526 / (609 x X); outside, no training until the reason is found.
Printed too: X for each quarter of the sample, its margin by resampling, and
K of the sample's own saved scores (the PC read 309 to 311 on 16 million).
"""
import math, random, struct, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
ENGINE = "/home/user/trinity/target/release/trinity"

def evals(fens):
    def one(part):
        text = "".join(f"position fen {x}\neval\n" for x in part) + "quit\n"
        out = subprocess.run([ENGINE], input=text, capture_output=True, text=True).stdout
        v = [int(l.split(":")[1].split()[0]) for l in out.splitlines() if l.startswith("static eval (NNUE")]
        assert len(v) == len(part), (len(v), len(part))
        return v
    k = (len(fens) + 3) // 4
    with ThreadPoolExecutor(4) as ex:
        return sum(ex.map(one, [fens[i:i + k] for i in range(0, len(fens), k)]), [])

def fit(xs, rs):
    pairs = [(x, r) for x, r in zip(xs, rs) if abs(x) <= 1500]
    a = 0.003
    for _ in range(12):
        g = h = 0.0
        for x, p in pairs:
            q = 1 / (1 + math.exp(-a * x)); g += (p - q) * x; h += q * (1 - q) * x * x
        a += g / h
    return math.log(10) / a

def read(path):
    data = open(path, "rb").read()
    fens, saved, result = [], [], []
    for i in range(0, len(data), 32):
        r = data[i:i + 32]
        occ = struct.unpack_from("<Q", r)[0]
        board, k = [""] * 64, 0
        for sq in range(64):
            if occ >> sq & 1:
                p = r[8 + k // 2] >> (4 * (k % 2)) & 15; k += 1
                c = "pnbrqk"[p & 7]; board[sq] = c if p >> 3 else c.upper()
        rows = []
        for rank in range(7, -1, -1):
            out, empty = "", 0
            for f in range(8):
                c = board[rank * 8 + f]
                if c: out += (str(empty) if empty else "") + c; empty = 0
                else: empty += 1
            rows.append(out + (str(empty) if empty else ""))
        fens.append("/".join(rows) + " w - - 0 1")
        saved.append(struct.unpack_from("<h", r, 24)[0]); result.append(r[26] / 2)
    return fens, saved, result

fens, saved, result = read(sys.argv[1])
own = evals(fens)
n = len(fens)
x = fit(own, result)
q = n // 4
random.seed(1)
draws = []
for _ in range(12):
    idx = [random.randrange(n) for _ in range(n)]
    draws.append(fit([own[i] for i in idx], [result[i] for i in idx]))
m = sum(draws) / len(draws)
print(f"{n} positions; drawn {100 * result.count(0.5) / n:.1f}%")
print(f"saved Leela scores: K {fit(saved, result):.1f}, mean size {sum(map(abs, saved)) / n:.1f}")
print(f"main's network's own number: X = {x:.1f} (margin about +/- {1.96 * math.sqrt(sum((d - m) ** 2 for d in draws) / (len(draws) - 1)):.1f}), mean size {sum(map(abs, own)) / n:.1f}")
print("X by quarter of the sample (big-1 to big-4): " + ", ".join(f"{fit(own[i * q:(i + 1) * q], result[i * q:(i + 1) * q]):.0f}" for i in range(4)))
print(f"factor 309.8 x 526 / (609 x X) = {100 * 309.8 * 526 / (609 * x):.1f}%" if 385 <= x <= 470 else "OUTSIDE 385 to 470: no training until the reason is found")
