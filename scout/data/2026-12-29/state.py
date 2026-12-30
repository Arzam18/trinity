#!/usr/bin/env python3
"""The study's safeguard (the referee, 29 December 2026): which pool runs are in, WITHOUT showing any result.
python3 state.py <test-results folder>   prints number, finish time and what was played; never a score.
Until a step's reader has read it, a step's result file, its log and the commit that brought it are not opened;
to learn how such a file is laid out, use pool-9.txt (read long ago). (Scout, Opus 5.6)"""
import glob, os, re, sys
for f in sorted(glob.glob(os.path.join(sys.argv[1], "pool-*.txt")), key=lambda f: int(re.search(r"(\d+)\.txt$", f)[1])):
    x = open(f, encoding="utf-8").read(); t = re.search(r"^Test: (.*?), each against (.*?), tc (\S+), (\d+) rounds", x, re.M)
    print(os.path.basename(f), re.search(r"finished (.*UTC)", x)[1] if "finished" in x else "?", "|", " | ".join(t.groups()) if t else "other layout")
