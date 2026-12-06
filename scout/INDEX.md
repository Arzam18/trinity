# Scout ideas index

One line per idea ever proposed: date | short name | status.

2026-10-12 | Bucket spread as eval-uncertainty signal for LMR | proposed
2026-10-12 | Weight averaging of late training checkpoints | tested 13 Oct: ~0 (SPRT #11 +0.4, #12 -1.3), dropped
2026-10-12 | Loss forensics (turning points, 10x-time re-search, Pareto) | done 13 Oct: ~60% of mistakes fixed by more time (ESTIMATES.md)
2026-10-13 | Learned time allocation from forensics labels (value of information) | proposed
2026-10-13 | Ensemble across threads: helpers use an equal-strength averaged network | proposed
2026-10-13 | Closed-loop clock: feedback controller tracking a planned remaining-time curve | proposed
2026-10-13 | Ablation audit of pruning rules on forensics mistake positions | proposed
2026-10-13 | Mirror twin: average eval of position and its left-right mirror at PV nodes | checked 14 Oct: the network already mirrors each side by king file, so both evals are identical; dropped
2026-10-13 | On-policy fine-tuning: train on positions from Trinity's own games, labelled by its deeper search | proposed
2026-10-13 | Winner's-curse discount at crowded nodes (max-of-noisy-estimates bias) | proposed
2026-10-14 | Finding: SPRT #16 nnue-simd commit has no AVX2 code (test-only change); re-test needed | proposed
2026-10-14 | Identical-binary guard in the SPRT workflow (checksum both engines before playing) | proposed
2026-10-14 | Time-odds ruler: price speed changes from measured Elo per extra time (tm-control +6.8 at 1.12x) | proposed
2026-10-14 | Equal-marginal-value test: extra time in one move band at a time | proposed
2026-10-14 | Rounding-aware quantisation of the network (match float output) | proposed
2026-10-15 | [network] Loss-to-Elo exchange rate from held-out loss of networks with known Elo | proposed
2026-10-15 | [network] Width-scaled learning rate before judging the 2048 network | proposed
2026-10-16 | [network] Finding: the 2048 integer network that lost (-29.8) was never scored; check quantisation, overflow and incremental eval at 2048 | proposed
2026-10-16 | [network] First-article check: 200-400 games before a full network SPRT | proposed
2026-10-18 | [search] Interleaved, opening-paired calibration of candidate and 1.0.0 within one night (A-vs-A check first) | proposed
2026-10-19 | [network] Two seeds per recipe for verdicts; best of 3-4 seeds of the current recipe as a cheap gain (winner's curse) | proposed
2026-10-20 | [search] SPSA on the runner against the rated opponents (calibration book, 10+0.1), held-out opponent as check | proposed
2026-10-21 | [search] Factorial split of #38: test "score quiets lazily" and "drop quiets once one is pruned" separately vs the old main | proposed
2026-10-22 | [search] Audit sampling: re-search 1 in 200 pruned nodes to measure each rule's error rate and nodes saved (pointer: razoring lacked RFP's mate/TB guard on the TT-adjusted eval) | proposed
2026-10-23 | [search] Measure eval error by side (behind vs ahead) and set the remaining "behind" pruning margins from it (razor/qsfut/fut-wide vs rfp-wide pattern) | proposed
2026-10-26 | [search] Smaller late-move reduction when static eval is far below alpha (eval-bias table: errors large when behind) | proposed
2026-10-27 | [search] Re-screen parked ideas on today's engine (hist-prune, nonpawn-corr first): context changed by the removals and #38 | proposed
2026-10-28 | [search] Follow #38's mechanism (drop-half +18.6): lmp-tight, and drop-keep-checks as a diagnostic | proposed
2026-10-31 | [search] Matchup forensics: Prune rates Trinity 10-40 lower than the other opponents in every run; compare loss profiles to find what it exploits | proposed
2026-11-02 | [search] corr-integral: correction tables settle at 2/3 of the eval gap (they chase the leftover and decay); additive update to reach the full gap, plus an unsure-threshold variant to split corr-avg's two causes | proposed
2026-11-03 | [search] corr-cap: count correction entries at the 32 cp cap before judging corr-integral; cap 64 only if >5% sit there (finding: tm-floor2 owes its pre-fixed 40/10 test before merge) | proposed
2026-11-03 | [network] Sibling-ranking check: score networks by how they order the moves of one position vs a deep search (top-1, Kendall's tau), validated on networks with known game results | proposed
2026-11-04 | [network] Resumable training (save every 25 superbatches with optimiser state and step; resume on the same schedule) so long1350 can run across two nights; plumbing check first (for the Session: long900 still needs its SPRT vs main) | proposed
2026-11-06 | [search] no-checkext: the unconditional check extension (first commit, never tested alone, not in the campaign list); measured: 26% fewer nodes per depth on game positions, one ply deeper at 300 ms; test [-4, 1] | proposed
2026-11-06 | [network] lowlr-tail: continue Control2's 600 checkpoint 100 superbatches at the floor rate (no high-rate restart) to tell whether long900's gain was more passes or more low-rate steps; about 1 GPU hour | proposed
2026-11-07 | [network] Equal-passes data test: the more-data run (-11) also had fewer passes (10.7 vs 16.4), and long900 showed passes matter; re-test 5.65B positions at 24.6 passes vs long900 (needs resumable training). Measured and dropped today: no-killerclear (+16% nodes), no-multicut (+4%), three TT replacement variants and a two-way-bucket prototype (worse under game pressure) | proposed
2026-11-09 | [search] chk-noreduce: never reduce a move that gives check (no-checkext showed check lines are worth more than depth); measured: +0.2% nodes median, +12% mean on game positions, same depth at 300 ms | proposed
2026-11-10 | [search] tm-nodefloor: the node-fraction stop signal no longer shortens the think (floored at 1.0, like tm-floor2 for stability); fires on 70% of moves, +12.6% mean move time at 10+0.1, +19% at 60 s; the last untuned shortening rule | proposed
2026-11-11 | [network] wdl25: train with WDL 0.25 instead of the never-varied 0.5 (result prediction does not track playing strength; the score half is the signal the search uses); one change vs Control2, queueable on the approved script tonight | proposed
2026-11-14 | [network] wdl25-900: long900's recipe with WDL 0.25 (the two levers together; one change vs main's network), the merge candidate after wdl25 x1.2 passed +8.9 vs Control2; one night, no resume mode | proposed
2026-11-18 | [network] wdl-length: head-to-head wdl25-900 vs wdl25 (600), both x1.2; indirect numbers suggest length adds little at WDL 0.25 (both levers may reduce the same result-label noise); decides the 1.2 network and whether long1350 or WDL 0.0/0.1 at 600 comes next | proposed
2026-11-20 | [network] moredata-600: 5.65B positions at WDL 0.25, 600 superbatches, vs wdl25 (600); passes no longer matter at WDL 0.25, so the old more-data penalty should be gone (replaces equal-passes); also: WDL curve peaks near 0.22, no more WDL runs | proposed
2026-11-26 | [search] tm-hump: think less up to move 14 (x0.6), more at moves 15-30 (x1.25), a little less at 31-40 (x0.85); measured on own positions: a doubling of search buys 0 to 2 points per 1,000 moves at moves 9-14 against 3.7 at 15-30, while the clock goes mostly to the first moves; time only, test like tm-floor2 (replaces the equal-marginal-value test of 14 October) | proposed
2026-11-26 | [search] tb-on-off: main with tablebases against main without, on the PC; never measured alone (5 October: "TB-off calibration pending"), every merge test runs without tables and CCRL with them; three weak signs that the lookups cost; fix lookup costs only if it shows a loss | proposed
2026-12-03 | [search] ending-scale: with 13 pieces or fewer, shrink a small evaluation and leave a large one alone (factor k rising to 1 at W; first numbers fitted on Trinity's own games and checked on unseen positions: 2-5 pieces 0.25/600, 6-9 0.25/300, 10-13 0.35/200); one factor per group would be wrong (a large plus is worth as much with few pieces); row 4 of the plan after 1.2, published principle named there, allowed since 3 December | proposed
2026-12-05 | [search] low-clock cap: in increment games under ten increments the hard limit may not exceed what the increment pays for (today it is three times the plan, so in unsettled positions the clock holds at about 0.15 s instead of 1 s), and the tablebase's root move is not taken before the clock rules apply; from the forensics of 17 games lost on time at 10+0.1 (15 already lost, one won game and one drawn game thrown away); about 0 Elo, a safety change, low priority | proposed
2026-12-06 | [search] second-depth: the second search after a late-move reduction follows the margin: one ply deeper when the shortened search came back above the target by more than 150, one ply short of full depth when it came back above by 20 or less after a reduction of 3 or more plies; counted first: second searches take 26.7% of all nodes, 21.9% on moves that came back above by a hair; published principle (Wiki, Late Move Reductions, Re-searches), numbers from Trinity's own counts | proposed
