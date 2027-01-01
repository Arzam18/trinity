#!/usr/bin/env python3
"""Add up a pool test: two Trinity builds, each against the same opponents
on the same openings, played on several machines (.github/workflows/pool.yml).

    python3 measure/pool_sum.py <folder>

<folder> holds one folder per machine with machine-<n>-base.txt and
machine-<n>-cand.txt (results of scripts/calibrate.ps1 on fixed openings:
they have "By round" lines) and the match program's logs under logs-base
and logs-cand. A machine counts only if both of its files are there with
the same openings number.

Printed: for every opponent and in total, each build's wins, losses and
draws, the candidate's score minus the base's as Elo, and two margins
(95%): "apart" (each build's games as its own sample) and "paired" (from
the round-by-round differences on the same openings; the one to read).
Then the faults: games lost on time, illegal moves, crashes and stalls,
by engine. A reading tool only.
"""
import glob, math, os, re, sys

POINTS = {"W": 1.0, "D": 0.5, "L": 0.0}


def read(path):
    text = open(path, encoding="utf-8-sig", errors="replace").read()
    seed = re.search(r"^Openings: number (\d+)", text, re.M)
    bench = re.search(r"\(bench (\w+)\)", text)
    out, opp = {}, None
    for line in text.splitlines():
        m = re.match(r"vs ([^\s:]+)", line)
        if m:
            opp = m.group(1)
            continue
        m = re.match(r"\s+By round[^:]*:\s*(.*)$", line)
        if m and opp:
            out[opp] = m.group(1).split()
            opp = None
    return (seed.group(1) if seed else None), (bench.group(1) if bench else "?"), out


def elo(p):
    return -400 * math.log10(1 / p - 1)


def slope(p):
    return 400 / math.log(10) / (p * (1 - p))


def wld(letters):
    s = "".join(letters)
    return s.count("W"), s.count("L"), s.count("D")


def speed(folder):
    """The candidate's bench speed against the base's, machine by machine."""
    ratios = []
    for path in sorted(glob.glob(os.path.join(folder, "*", "speed-*.txt"))):
        m = re.search(r"SPEED base (\d+) cand (\d+)", open(path, encoding="utf-8", errors="replace").read())
        if m and int(m.group(1)) > 0:
            ratios.append(100 * int(m.group(2)) / int(m.group(1)))
    if len(ratios) < 2:
        print("Speed: not measured in this run")
        return
    mean = sum(ratios) / len(ratios)
    var = sum((x - mean) ** 2 for x in ratios) / (len(ratios) - 1)
    print(f"Speed (bench, middle of 9 a machine, {len(ratios)} machines): the candidate runs at {mean:.1f}% +/- {1.96 * math.sqrt(var / len(ratios)):.1f} of the base's speed")


def faults(folder):
    """Faults by build and engine name from the match program's logs."""
    kinds = (("lost on time", r"(White|Black) loses on time"),
             ("illegal move", r"(White|Black) makes an illegal move"),
             ("crash or stall", r"(White|Black)(?: disconnects|'s connection stalls)"))
    count, games = {}, 0
    for log in glob.glob(os.path.join(folder, "*", "logs-*", "*.log")):
        build = "candidate" if os.path.basename(os.path.dirname(log)) == "logs-cand" else "base"
        raw = open(log, "rb").read()
        # Windows PowerShell writes these logs as UTF-16.
        text = raw.decode("utf-16", errors="replace") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", errors="replace")
        for line in text.splitlines():
            m = re.match(r"Finished game \d+ \((.+?) vs (.+?)\): \S+ \{(.*)\}", line)
            if not m:
                continue
            games += 1
            for label, pattern in kinds:
                k = re.search(pattern, m.group(3))
                if k:
                    who = m.group(1) if k.group(1) == "White" else m.group(2)
                    who = f"{who} ({build}'s games)"
                    count[(who, label)] = count.get((who, label), 0) + 1
    return count, games


def main(folder):
    per_opp, played = {}, {"base": {}, "cand": {}}
    benches, machines, left_out = {"base": set(), "cand": set()}, 0, []
    for base_file in sorted(glob.glob(os.path.join(folder, "*", "machine-*-base.txt"))):
        cand_file = base_file[:-len("base.txt")] + "cand.txt"
        name = os.path.basename(base_file)[:-len("-base.txt")]
        if not os.path.exists(cand_file):
            left_out.append(f"{name}: no result for the candidate")
            continue
        sb, bb, base = read(base_file)
        sc, bc, cand = read(cand_file)
        if not base or not cand or sb is None or sb != sc:
            left_out.append(f"{name}: the two results are not on the same openings")
            continue
        machines += 1
        benches["base"].add(bb)
        benches["cand"].add(bc)
        for opp in base:
            if opp not in cand:
                continue
            played["base"].setdefault(opp, []).extend(base[opp])
            played["cand"].setdefault(opp, []).extend(cand[opp])
            for rb, rc in zip(base[opp], cand[opp]):
                if len(rb) == 2 and len(rc) == 2 and "-" not in rb + rc:
                    per_opp.setdefault(opp, []).append((sum(POINTS[x] for x in rb), sum(POINTS[x] for x in rc)))
    print(f"Machines counted: {machines}" + (f" (left out: {'; '.join(left_out)})" if left_out else ""))
    if machines == 0:
        print("POOL RESULT: nothing to read (no machine finished both builds)")
        return
    print(f"Bench: base {', '.join(sorted(benches['base']))}; candidate {', '.join(sorted(benches['cand']))}")
    rows = list(per_opp.items()) + [("ALL", [x for v in per_opp.values() for x in v])]
    total_line = ""
    for opp, rounds in rows:
        n = len(rounds)
        if opp == "ALL":
            wb = [sum(wld(v)[i] for v in played["base"].values()) for i in range(3)]
            wc = [sum(wld(v)[i] for v in played["cand"].values()) for i in range(3)]
        else:
            wb, wc = wld(played["base"][opp]), wld(played["cand"][opp])
        head = f"{'ALL OPPONENTS' if opp == 'ALL' else 'vs ' + opp}: base W {wb[0]} / L {wb[1]} / D {wb[2]}; candidate W {wc[0]} / L {wc[1]} / D {wc[2]}"
        if n < 2:
            print(head + "; too few rounds to read")
            continue
        pb = sum(b for b, _ in rounds) / (2 * n)
        pc = sum(c for _, c in rounds) / (2 * n)
        if not (0 < pb < 1 and 0 < pc < 1):
            print(head + f"; {100 * pb:.1f}% and {100 * pc:.1f}% (one side scored everything or nothing)")
            continue
        vb = sum((b / 2 - pb) ** 2 for b, _ in rounds) / (n - 1)
        vc = sum((c / 2 - pc) ** 2 for _, c in rounds) / (n - 1)
        d = [c / 2 - b / 2 for b, c in rounds]
        md = sum(d) / n
        vd = sum((x - md) ** 2 for x in d) / (n - 1)
        s = slope((pb + pc) / 2)
        diff = elo(pc) - elo(pb)
        apart = 1.96 * s * math.sqrt(vb / n + vc / n)
        paired = 1.96 * s * math.sqrt(vd / n)
        line = (head + f"; {n} rounds ({2 * n} games a build); {100 * pb:.2f}% and {100 * pc:.2f}%;"
                f" candidate minus base {diff:+.1f}, margin {paired:.1f} paired ({apart:.1f} apart)")
        print(line)
        if opp == "ALL":
            total_line = f"POOL RESULT: candidate minus base {diff:+.1f} +/- {paired:.1f} (paired; {apart:.1f} apart) over {2 * n} games a build"
    speed(folder)
    count, games = faults(folder)
    if games:
        names = sorted({who for who, _ in count})
        if names:
            for who in names:
                bits = [f"{label}: {count[(who, label)]}" for label in ("lost on time", "illegal move", "crash or stall") if (who, label) in count]
                print(f"Faults, {who}: {', '.join(bits)}")
        else:
            print("Faults: none (no game lost on time, no illegal move, no crash or stall)")
        print(f"Games in the match program's logs: {games}")
    else:
        print("Faults: the match program's logs were not found, so they were not counted")
    if total_line:
        print(total_line)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
