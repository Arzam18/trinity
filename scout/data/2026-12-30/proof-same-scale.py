#!/usr/bin/env python3
"""How we measure: the proof of the fix (read-step3.py) with CCRL's gap raw (+86.3, as on file) or as the pool test would read it
(10+0.1 and 40/300, M.table(0)). A proposal worked out on paper before any game of step 2; it changes no reader.
Scout, Opus 5.6, 30 December 2026. python3 proof-same-scale.py"""
import importlib.util, os, random
h = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("s3", os.path.join(h, "..", "2026-12-29", "read-step3.py")); P = importlib.util.module_from_spec(sp); sp.loader.exec_module(P)
M, Q = P.M, P.Q; z0 = M.table(0); A, B = z0[0], z0[2]; N = 20000
def words(g1, m1, g3, m3, a, b):
    ok = lambda d, m: abs(d) <= m
    if ok(g1 - a, Q((m1, M.CC))): return "old passes too"
    if ok(g3 - b, Q((m3, M.CC))): return "proven"
    return "not proven"
print("CCRL's mean gap raw %+.1f; as the pool test reads it: 10+0.1 %+.1f, 40/300 %+.1f" % (M.T0, A, B))
print("share kept | fault | proven, raw | proven, same scale | old way passes, raw | same scale")
random.seed(1231)
for sh in (1, .9, .75, .62, .5):
    for fault in (0, 20):
        G = M.table(1 - sh ** (1 / M.D), bias=fault); n = [0] * 4
        for _ in range(N):
            c = random.gauss(0, M.CC / 1.96); g1 = random.gauss(G[0], G[1] / 1.96) + c; g3 = random.gauss(G[2], G[3] / 1.96) + c
            r, s = words(g1, G[1], g3, G[3], M.T0, M.T0), words(g1, G[1], g3, G[3], A, B)
            n[0] += r == "proven"; n[1] += s == "proven"; n[2] += r[0] == "o"; n[3] += s[0] == "o"
        print("  %.2f | %2d | %.0f%% | %.0f%% | %.0f%% | %.0f%%" % (sh, fault, *(100 * v / N for v in n)))
