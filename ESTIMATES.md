# Predictions vs results

Self-play = SPRT against the previous `main` (8+0.08, UHO book).
CCRL = calibration estimate (10+0.1, balanced book, 1 thread, rated
opponents); real uncertainty about +/- 50-100.

## Where things stand (11 October 2026)

- Strength of release 1.0.0: about 3466 at 10+0.1 (1 CPU, calibration of
  12 October, same script and opponents as before). The previous build
  (bench 626889) measured about 3449 at 10+0.1 and about 3480 at
  repeating 40/20. CCRL 40/15 list of 9 October 2026: #100 is 3455.
  Compare 3466 with CCRL's own rating of 1.0.0 when it appears: a gap
  above 50-100 means the calibration method needs fixing.
- Scout (daily idea task, from 13 October 2026): review on 27 October. If
  at least one Scout idea has passed SPRT by then, keep it daily; if none
  has, cut it to weekly. REVIEWED 27 October (Ayman): KEEP DAILY. Passed:
  no-qsfut (+60, Scout's removal campaign) and no-razor (+58, from Scout's
  ablation-audit idea, tested directly by the Session after the audit
  proved too noisy). Cut it to every 2-3 days earlier if it starts
  repeating itself or reporting "No new idea".
- Goal line: the CCRL 40/15 list as published ("best versions only"), where
  a 4-CPU entry counts. The 1-CPU estimate is always reported next to it.
- Release 1.0.0: PUBLISHED 13 October 2026 (github.com/ayman803/trinity/releases/tag/v1.0.0, bench 780879). Before publishing it waited for
  the SPRT of `spsa-1024` (goes in if it passes) and the threads test
  (4 threads vs 1 on the PC: passed, +99.6, no errors, plus a 200-game
  check of the 1.0.0 build: no errors). The laptop (mixed fast and slow
  cores) also passed a 200-game check of the 1.0.0 build: no errors.
- `unsure-1024` passed (+10.8, SPRT #8) and the SPSA re-tune passed on top of it (+10.8, SPRT #10); both merged, bench 780879. This is the 1.0.0 build. The SPSA part is not counted toward the +50 or the stop rule (tuned at 8+0.08).
- Next attempt (+50 branch, separate from 1.0.0): ideas 8-11 below.
  Fable 5.1 at maximum effort designs each change; Opus does the routine
  steps. Paid from the plan's included allowance first. Cap on extra
  credit bought beyond the plan (any model): $200. Fable has its own weekly
  limit, separate from the regular one; one Fable design turn used about
  9% of it (13 October). Pause Fable at 80% of the Fable limit (both coders together, from 15 October). Trinity's
  share of the regular weekly limit stays capped at 50% (13 October:
  about 12-18%). The owner checks usage; the Session cannot see it. Gate: if
  the first two Fable-designed changes don't beat `main`, stop paying.
  Stop rule: less than +10 on calibration over 4 weeks of steady testing
  means park the project.

## Changes

WHICH MODEL WROTE A ROW (Ayman's model switch, 24 December 2026;
CLAUDE.md rule 8): rows from 24 December on name it. Rows without a
name dated 23 November to 24 December, 10 am, are the Session's and
Scout's on Fable 5.2, by their commits; for older rows the commits say.

| Date | Change | Predicted | Self-play result | CCRL-scale result | Notes |
|---|---|---|---|---|---|
| 2026-10-02 | time management | not recorded | +4.8 (passed) | not measured | |
| 2026-10-02 | pawn correction history | not recorded | +4.0 (passed) | not measured | |
| 2026-10-03 | network #4 (512 hidden, 8 output buckets, same 120M positions) | CCRL +15 to +20 (from self-play) | +25.9 +/- 10.1 | +4 (3238 -> 3242) | self-play overstated ~6x; too little data for the bigger net |
| 2026-10-03 | hist-prune (history pruning) | a few Elo | +0.3 +/- 4.1 after 11k games (stopped) | - | not merged |
| 2026-10-04 | nonpawn-corr (non-pawn correction history) | more than hist-prune | +1.0 +/- 2.7 after 21k games (stopped) | - | not merged |
| 2026-10-03 | network #5 (+40 superbatches on 1B Lc0-derived positions) | "a big jump" (no number) | +217.8 +/- 28.4 | +169 (3242 -> 3411) | self-play overstated ~1.3x |
| 2026-10-04 | network #6 (Leela stage 120 instead of 40 superbatches) | self-play +10 to +30; CCRL +5 to +20 | +29.1 +/- 10.3 | about +3 (akimbo 34.4% -> 35.1%; same opponent, same settings) | self-play overstated ~10x |
| 2026-10-04 | drill network (owner's idea: main's net + 5 superbatches on its biggest quiet disagreements with Leela, 50/50 with ordinary positions) | -5 to +15 | -92 +/- 41 after 124 games (stopped; clearly worse) | - | not merged. Differences from net #6's Leela stage: position mix, LR 0.0001 (vs 0.0005), 5 superbatches. WDL was 0.5, the same as the Leela stage (0.4 is only used for stage 1 on our own data). Retry later with ONE change: drill positions ~5% of a normal Leela mix, everything else as net #6's stage |
| 2026-10-05 | fresh Leela data (main's net + 40 superbatches on 1B never-seen Leela positions, LR 0.0002) | self-play +5 to +20 | +6.0 +/- 4.1 after 8930 games (passed, merged; bench 735643) | -13 together with tablebases (3390 -> 3377; akimbo, which has no tablebase support: -0.85% = about -6 +/- 10) | no CCRL gain; self-play overstated again. TB-off calibration pending to separate the two |
| 2026-10-05 | corr-unsure (owner's "unsure" idea, cheap form: reduce LMR by 1 where the correction shifts eval >= 12 cp) | self-play -3 to +5 | +2.9 +/- 2.4 after 29344 games (passed, laptop, against the older main) | - | inside the prediction. Re-tested on the 1024 network as branch unsure-1024 |
| 2026-10-06 | king buckets (8 buckets, mirrored; starts from main's network, 80 superbatches on 1B unseen Leela positions, LR 0.0005) | self-play +10 to +40; CCRL +5 to +20 (about 6% slower search) | +19.1 +/- 8.5 after 2622 games (passed, merged; bench 550859) | +17 (3379 -> 3396; all four opponents up) | self-play held up almost fully (~1.1x), the best ratio so far |
| 2026-10-07 | king buckets, longer (main's KB network + 160 superbatches on the next 1B unseen Leela positions, LR 0.0005) | self-play +3 to +15; CCRL +2 to +12 | -13.8 +/- 7.9 after 2888 games (FAILED, not merged) | - | wrong. Suspected cause: restarting at LR 0.0005 undid the tuned network (refinement on fresh data at 0.0002 gave +6). Being tested: same data, LR 0.0002 sliding to near zero |
| 2026-10-07 | king buckets, gentle refinement (same 160 superbatches and the same positions as the failed run, LR 0.0002 sliding to 0.000002) | self-play -3 to +8 | -3.8 +/- 4.6 after 8016 games (FAILED, not merged) | - | the gentle rate hurt much less (-3.8 vs -13.8), so the rate explained most of the loss, but more Leela data still gives nothing on this network |
| 2026-10-07 | SPSA tune of 20 search settings (never tuned before; 5 chains x ~3 GitHub runs, 5+0.05) | self-play +10 to +30; CCRL +5 to +20 | +11.2 +/- 3.9 at 8+0.08 (9000 games, passed) and +8.7 +/- 6.3 at 30+0.3 (3000 games, LLR 1.83); merged, bench 637984 | about +3 (3396 -> 3399; within noise) | self-play overstated ~4x; most of the gain did not carry over |
| 2026-10-09 | big network: 1024 neurons, king buckets, from scratch, 600 superbatches on up to 4B Leela positions, LR 0.001 cosine, WDL 0.5 (about 28% slower search) | self-play +10 to +40; CCRL +5 to +25. Kill test: no pass by 20 October = network path used up | +80.0 +/- 4.3 at 8+0.08 (9000 games, 3380 W / 1343 L, 0 time losses; merged, bench 626889). +82.0 +/- 6.7 at 30+0.3 (3000 games, passed). Trained on 3.65B positions (whole file) | +50 (3399 -> 3449; all four opponents up 5-9 points) | far above the prediction: the earlier networks were starved of capacity and training time |
| 2026-10-11 | SPSA re-tune for the 1024 network (2 runs, 35280 games; all moves small, branch spsa-1024, bench 627481) | self-play 0 to +5; CCRL 0 to +3 | +5.9 +/- 2.7 after 18000 games (SPRT #7 + #9, passed against the main before unsure-1024) | - | the settings tuned on the 512 network mostly still fit |
| 2026-10-11 | corr-unsure on the 1024 network (branch unsure-1024, bench 805153) | self-play 0 to +4; CCRL 0 to +1 | +10.8 +/- 3.8 after 9000 games (SPRT #8, passed; merged, bench 805153) | - | far above the prediction and the laptop's +2.9 on the older main: the 1024 network's corrections may be more informative. Expect it to shrink against other engines |
| 2026-10-12 | threads: 4 threads vs 1 thread, same clock (PC, 1000 games, 10+0.1; release check) | +60 to +100 if threading works | +99.6 +/- 10.2; 0 time losses, 0 illegal moves, 0 crashes (test-results/threads-pc.txt) | not measured (only matters on the 4-CPU list) | threading works. Self-play overstates; against other engines expect perhaps +60 to +90 on 4 CPUs |
| 2026-10-13 | weight averaging (Scout idea 2): mean of checkpoints 550+600 of the 1024 run (branch net-avg-550-600-20261012-2235, bench 830311) | self-play 0 to +8 (Scout); CCRL about 70% of that | +0.4 +/- 3.9 after 9000 games (SPRT #11, LLR -0.64; stopped, not merged) | - | no gain: the late checkpoints of a run that ends at a tiny learning rate are already at the centre |
| 2026-10-13 | weight averaging, bolder: mean of checkpoints 450, 500, 550, 600 (branch net-avg-450-600-20261012-2235, bench 859329) | self-play -5 to +8 | -1.3 +/- 4.3 after 7200 games (SPRT #12, one GitHub job lost; stopped, not merged) | - | no gain |
| 2026-10-13 | tm-unsure: think up to 30% longer when the root's eval correction is large (Fable design B; bench unchanged) | self-play -2 to +6; CCRL 0 to +3 | +3.9 +/- 3.8 after 9000 games (SPRT #13, LLR 1.83; stopped, not merged) | - | no sign that the unsure signal helps beyond the extra time (+3.9 and +5.3 are statistically the same; both spent the same extra time on average, mean multiplier 1.12). Dropped; does not count for the Fable gate |
| 2026-10-13 | tm-control: 12% more soft time on every move (control for tm-unsure: its measured mean multiplier is 1.12) | self-play -2 to +4 | +5.3 +/- 3.7 after 9000 games (SPRT #14, LLR 2.82); PASSED +6.76 +/- 2.65 after 18000 games (SPRT #15, continues #14; 0 time losses) | - | simply thinking 12% longer on every move gains about +5: confirms the unspent-time leak. Passed. Time-odds ruler (Scout, 14 October): 12% more time = about +6.8 here, so a speed-up of x% is worth about 0.57x Elo in self-play. 40/20 time-loss check done 14 October (40 local games vs main: 0 time losses, 19.5/40). Merge after testing it together with nnue-simd (owner) |
| 2026-10-15 | wide network: 2048 neurons, same recipe as the 1024 run (3.65B Leela positions, 600 superbatches; Coder 2) | self-play +15 to +45, CCRL +5 to +25, 70% to pass | -29.76 +/- 4.16 at 8+0.08 (9000 games, SPRT #23); -19.71 +/- 6.61 at 30+0.3 (3000 games, SPRT #24); both FAILED | - | held-out loss only 1.3% lower than the 1024's; 33% fewer nodes per second. At this amount of data, width does not pay for its speed. Path closed |
| 2026-10-13 | tm-plan (part A, Fable gate change 1): the soft limit is scaled by plan/spend so far in the game (closed loop, prior 0.6, clamp 1-2.5x), and the whole increment is spent; hard limit at least 1.6x soft. Bench unchanged | 8+0.08 vs main: +4 to +10; gate test vs main of that moment (40/10 since 13 October, decided before any result; same prediction): +2 to +6, about a 50% chance to pass the capped test; CCRL-scale (40/20 calibration): +1 to +6 | pending | gate test at 40/10 vs main with tm-control: +0.71 +/- 3.40 after 10800 games, undecided at the cap: gate loss, not merged | Prediction +2 to +6 missed. On top of tm-control's 12%, the closed loop adds nothing measurable: once the 12% is in, most of the leak's value is taken. Safety check SPRT #18 vs main at 8+0.08: +4.29 +/- 3.77 after 9000 games (LLR 2.11, undecided, 0 time losses): no sign of harm; not continued (the 40/10 gate test decides). Below tm-control's +6.8 vs the same main at this clock. Validation (16 games at 10+0.1): first version overshot in sudden death, clock down to 0.09 s and 158 of 812 moves started under 1 s (main: 2); fixed by capping the loop at 1.25x and keeping 3/4 of the increment in sudden death (repeating controls keep 2.5x). PC data: Trinity spends 0.67 (10+0.1) and 0.48 (40/20) of its own plan; its rated opponents 0.84 and 0.63. Fixed-ratio alternative rejected: the ratio differs by clock, so the loop measures it |
| 2026-10-13 | nnue-simd: the network's output layer written with AVX2 instructions (same arithmetic, bench node count unchanged 780879); about 10% more nodes per second measured here (1.06M vs 0.97M) | self-play +3 to +6 (measured on 60 positions from real games at 300 ms: +7.3% nodes per second, less than the 10% on bench); CCRL +2 to +4 | SPRT #16 (+0.15 +/- 3.71, 9000 games) INVALID: the branch's only commit held the speed probe, not the AVX2 code, so both sides were the same engine (found by Scout, 14 October). Code committed 14 October (961b44b; median of 10 paired bench runs +7.7% nodes per second, ruler: about +4.4); re-test: PASSED +13.25 +/- 3.80 after 9000 games (SPRT #17, LLR 8.39, 0 time losses). Gate change 2 = gate WIN. #16 does not count for the gate. Side result: 9000 games of identical engines gave +0.15, so the GitHub setup favours neither side. The workflow now stops when both branches build the same engine file | - | v2 build (no AVX2) checked: falls back to the old code, bench 780879, no AVX2 instructions. Fable gate change 2 (owner: counts whether it passes or fails) |
| 2026-10-20 | speed-picker (speed lane): quiet moves scored only when the first is reached; quiets removed from the list once pruning skips them (bench 828267; the order changes a little because the history is fresher) | 11% fewer instructions per node; +5.6% nodes per second (median of 15 paired bench runs). Ruler: about +3. Self-play +1 to +5, about 45% to pass [0, 5]; CCRL about 60% of that | PASSED +21.45 +/- 3.83 after 9000 games (SPRT #38, LLR 14.1, 0 time losses); merged 20 October, bench 828267 | runner, 20-21 October night, 10+0.1, 4000 games each: main 3499, 1.0.0 3473 the same night: gap +26 +/- 9; the main before it had +14 +/- 8.5 (reference from 18 October), so about +12 +/- 12 from this change, inside the advisor's +5 to +15; 40/60 night queued | far above the prediction (+1 to +5). The speed part is worth about +3 by the ruler, so about +18 comes from the changed order: quiet moves are now ordered by history that already includes what the searches of the hash move, captures and killers at this node just learned. Fresher ordering information was undervalued. Expect shrinkage against other engines (the calibration decides). Advisor's prediction for the rated engines (before the calibration): +5 to +15 (self-play has shrunk 1.3-6x before). It changed the search order, not only the speed, so it also gets a 40/60 night |
| 2026-10-20 | unsure-spread (Scout 12 October, bucket spread): a node is also "unsure" (LMR one ply less) when a neighbouring output bucket's eval differs by >= 61 cp (the 80th percentile, fixed before the test). Offline gate passed: rank correlation with the eval's error 0.23-0.30 among positions within 150 cp, beyond what eval size explains (2908 positions). Costs 1.7% nodes per second. Bench 786552 | self-play -2 to +5, about 30% to pass (corr-unsure gave +10.8 on the same mechanism; this signal overlaps with it and pays 1.7% speed); CCRL about half | FAILED -4.44 +/- 3.92 after 9000 games (SPRT #39, LLR -3.96, 0 time losses); not merged | - | below the predicted range (-2 to +5). The offline correlation was real, but reducing less on 20% more nodes costs more depth than the better-placed effort earns, plus 1.7% speed. Lesson: an offline signal check is necessary, not sufficient. First Scout idea to reach a strength test |
| 2026-10-20 | lazy-noisy (lesson of speed-picker): with a hash move, every other move (captures, killers, counter) is scored only after the hash move's search; fresher capture history, and nodes that cut off on the hash move skip SEE and scoring. Instructions per node -0.8%, timing +2.3%. Bench 879832 | self-play -2 to +4, about 30% to pass (capture order is mostly decided by SEE and the victim, which do not change; the history part is small) | UNDECIDED +1.89 +/- 3.80 after 9000 games (SPRT #40, LLR 0.40, 0 time losses); stopped, not merged (a continuation to 18000 would most likely end undecided; the GitHub slot goes to new candidates) | - | inside the prediction (-2 to +4); parked: may be retried combined with a later ordering change |
| 2026-10-20 | rescore-quiets (lesson of speed-picker): at depth >= 5, the quiet moves still waiting are re-scored after the 2nd, 4th, 8th... quiet searched. Bench 804532 (2.9% fewer nodes, 0.2% fewer instructions in total) | self-play 0 to +6, about 40% to pass (the freshness effect was large once; a second dose should be smaller). Advisor, before any result: 0 to +3, since it overlaps with speed-picker's re-sorting; both kept, scored separately | FAILED -6.37 +/- 3.87 after 9000 games (SPRT #41, LLR -5.34, 0 time losses); not merged | - | below both predictions (Session 0 to +6, advisor 0 to +3). More re-sorting by fresher history hurts, so "fresher is better" does not explain speed-picker's +18 on its own; the cause of that gain is not understood yet |
| 2026-10-21 | speed-pick2 (speed lane, from the new profile): the move picker keeps the best score in hand while scanning; moves generated straight into the sorted list (no copy). Same search, bench 828267 unchanged; 4.8% fewer instructions, +4.6% nodes per second (median of 15 paired runs) | no-regression test [-4, 1] (advisor's rule for identical-bench speed-ups): about 85% to pass; true value by the ruler about +2.6 (self-play +1 to +4) | PASSED [-4, 1]: +5.91 +/- 3.68 after 9000 games (SPRT #43 + #50 + #52, LLR 4.85, 0 time losses), against the main before no-razor. Re-check on the new main PASSED: +5.27 +/- 4.46 after 6000 games (#56 + #60, LLR 2.95). Merged 22 October | - | predicted before any game |
| 2026-10-21 | tm-stable-floor (forensics: search mistakes were played with 0.75x the game's average move time): a best move that stays the same no longer shortens the think below plan (stability scale 0.9/0.8 -> 1.0/1.0). Bench unchanged (time only) | self-play -2 to +4, about 30% to pass; spends more time on "easy" moves, so later moves get less in sudden death; 40/15 may gain more than 8+0.08. Advisor (21 October, before any result): also test at 40/10 (repeating, as CCRL), as for tm-plan; the 0.75x clue may be confident-and-wrong positions that more time does not fix. Decision rule, fixed now: merge only if the 40/10 test passes ([0, 5], cap 12000 games) and the 8+0.08 test does not fail. 40/10 prediction: -3 to +4 (the old main's +14 at 10+0.1 shrank to +4 +/- 13 at 40/60, so time gains have not carried to repeating controls) | 8+0.08: +2.20 +/- 3.76 after 9000 games (SPRT #44, LLR 0.64), undecided, not failing; 40/10: +5.06 +/- 4.25 after 7000 games (#45 + #51, LLR 2.09; it fell back from 2.93); FINAL at the 12000 cap: +3.13 +/- 3.23 (#57, LLR 1.75), undecided. Not merged (rule fixed before: the 40/10 test had to pass). The 0.75x clue did not turn into a clear gain | - | predicted before any game |
| 2026-10-22 | no-razor (ablation audit, 21 October): razoring removed. Audit net +42 at equal nodes, but only about +21 +/- 28 above the no-change baseline. Bench 892727 | self-play -4 to +4 (weak evidence; razoring was never tested on its own in Trinity). Advisor (21 October, before any game): test it as a simplification, no-regression bounds [-4, 1]; keep razoring removed if not worse (one rule fewer to tune). About 65% to pass that test | PASSED, far beyond any expectation: +58.33 +/- 6.91 after 3000 games (SPRT #49, [-4, 1], LLR 13.48; pairs 9 / 192 / 642 / 605 / 52; 0 time losses) | runner, 21 October by day (idle PC), 10+0.1, 4000 games: no-razor 3538 (akimbo 59%, Patricia 56%, Bread 56%, Prune 47%). Vs main of the night before (3499): +39 +/- 9 (above the advisor's +15 to +35). Gap over 1.0.0: +65 +/- 9, reference from 21 October (the same-day 1.0.0 run was disturbed at 5:02 pm and reruns). Same-night rerun (check-in 22 Oct): no-razor 3542 (2026-10-21-03, 10:43 pm, idle) next to 1.0.0 3473 (2026-10-21-02, 8:21 pm, idle): gap +69 +/- 9. 40/60 (main = speed-picker + no-razor, 22 Oct 1-5 am): +46 +/- 22 over 1.0.0, so the gain shrinks at the slower clock but stays large | prediction badly wrong (-4 to +4). Likely mechanism: with eval 500-1050 cp below alpha at depth 1-3, razoring gave up unless a capture saved the position, so Trinity could not see quiet attacking moves after a sacrifice (or defences against one), the tactics that decide self-play games. The audit hinted (net +42) but its noise hid the size. Lesson: never-tested inherited rules are worth testing one by one. Merged 21 October 12:35 pm (e0da35a, bench 892727; the running GitHub tests had all built the earlier main at 12:12). Advisor's prediction for the rated engines: +15 to +35 | - | predicted before any game; started 21 October, counted as 22 October's first |
| 2026-10-22 | no-iir (Scout's removal campaign: each rule from the first commit, never tested alone, removed one at a time): no internal iterative reduction. Audit net +11 (noise level +20). Bench 1001780 | self-play -6 to +4; no-regression test [-4, 1]: about 40% to pass (keep removed if not worse) | -2.72 +/- 4.57 after 6000 games (SPRT #54 + #58, LLR -0.93), undecided and leaning negative; stopped 22 October: IIR stays (a removal that looks slightly harmful is not worth more games) | - | predicted before any game; on main with no-razor |
| 2026-10-22 | no-fut (removal campaign): no futility pruning of quiet moves. Audit net -6 (noise). Bench 1159611 (+30% nodes) | self-play -10 to +3; [-4, 1]: about 25% to pass | FAILED -7.07 +/- 4.60 after 6000 games (SPRT #55 + #59, LLR -2.98): futility pruning stays | - | predicted before any game; on main with no-razor |
| 2026-10-22 | no-qsfut (removal campaign): no futility pruning in quiescence. Audit net -7 (noise). Bench 916512 | self-play -6 to +3; [-4, 1]: about 35% to pass | PASSED, far beyond the prediction: +59.76 +/- 6.76 after 3000 games (SPRT #61, LLR 14.13; W 981, L 470; 0 time losses). Merged 22 October (bench 916512, with speed-pick2). Second +60 removal: razoring and QS futility both gave up when the static eval was far below alpha, cutting tactics the eval cannot see (quiet futility, the same shape at depth, held: -7 when removed). Checked for a shared fault (piece values, en passant, eval scale): none found. Clear gain, so a 40/60 night (advisor's guard); calibration queued tonight | - | predicted before any game |
| 2026-10-22 | no-negext (removal campaign): singular extension keeps its +1 and multi-cut but no longer searches the hash move a ply shallower when another move also beats the singular bound. Bench 869069 | self-play -5 to +4; [-4, 1]: about 45% to pass | 3000 games: +0.93 +/- 6.47 (SPRT #62, LLR 0.41) on the earlier main; on the main with no-qsfut -3.24 +/- 6.29 after 3000 (SPRT #63, LLR -0.61). Stopped 23 October, leaning negative: the negative extension stays | - | predicted before any game |
| 2026-10-23 | rfp-wide (advisor's eval-margin idea, 22 October): reverse futility margin doubled, 85 -> 170 (prunes less, not removed; the audit put RFP off at -61). Bench 1408587 (+54% nodes) | self-play -6 to +12, about 35% to pass [0, 5]; both SPSA tunes moved this margin up (75 -> 81 -> 85) | FAILED -10.16 +/- 3.75 after 9000 games (SPRT #65, LLR -8.19): RFP's margin was about right; the "ahead, stop" cutoff is not over-pruning | - | predicted before any game; started 22 October as 23 October's pair; not merged before the 1.1 freeze |
| 2026-10-23 | fut-wide (same idea): main-search futility margins doubled, 90 + 104 x depth -> 180 + 208 x depth (removing it lost -7). Bench 1012002 | self-play -5 to +8, about 30% to pass (SPSA barely moved these: 90 -> 91 -> 90, 100 -> 102 -> 104) | PASSED +5.75 +/- 3.75 after 9000 games (SPRT #66, LLR 3.18). Left for 1.2 (owner); merged into main after the freeze | - | predicted before any game; same pairing |
| 2026-10-23 | lmp-wide (for 1.2; pattern: early give-up cutoffs over-prune): late-move pruning base doubled, 359 -> 718 (about 3.6 more quiet moves at every depth). Bench 1129860 | self-play -6 to +8, about 30% to pass [0, 5]; SPSA moved it up 300 -> 349 -> 359, and the audit found LMP off clearly harmful (-36) | FAILED -5.37 +/- 3.74 after 9000 games (SPRT #67, LLR -4.77): the late-move pruning count is about right | - | predicted before any game |
| 2026-10-23 | fut-wide2 (for 1.2): futility margins doubled again, 360 + 416 x depth (the first doubling gave +5.8). Bench 987234 | self-play -4 to +5, about 25% to pass (a second doubling should give less than the first) | -2.12 +/- 3.71 after 9000 games (SPRT #68, LLR -2.47), undecided and leaning negative; stopped 24 October: futility stays at the first doubling | - | predicted before any game |
| 2026-10-26 | lmr-behind (Scout, 26 October): late moves reduced one ply less when the static eval is 300+ below alpha (Scout's offline check: 200 touched 28% of reduced moves, over its 20% limit; 300 touches 19.7%). Bench 1056549 | Scout: self-play +2 to +8, about 40%. Session: -3 to +6, about 35% (overlaps with the removals, which already search "behind" nodes more) | FAILED -3.98 +/- 3.61 after 9000 games (SPRT #69, LLR -3.88): below both ranges; the "behind" blind spot paid off through the two removals, not through reductions | - | predicted before any game; if it passes, also 40/10 |
| 2026-10-26 | rfp-tight (eval-bias table, the "ahead" side): reverse futility margin 85 -> 65, prunes more when ahead (widening it lost -10). Bench 924219 | self-play -4 to +5, about 30% to pass | FAILED -4.01 +/- 3.68 after 9000 games (SPRT #70, LLR -3.85): RFP's margin of 85 is right on both sides (wider -10, tighter -4) | - | predicted before any game |
| 2026-10-27 | hist-prune2 (Scout, 27 October: re-test old near-zero ideas on today's engine): history pruning as on 3 October (depth <= 4, history below -2500 x depth). Then +0.3 +/- 4.1 on a far more pruned engine. Bench 1001215 | self-play -3 to +5, about 25% to pass; the engine now searches 30% more nodes per depth, so a cheap prune has more to save, but this week every "prune more" change lost (rfp-tight -4) | -1.00 +/- 3.69 after 9000 games (SPRT #72, LLR -1.66), undecided, leaning negative; stopped: still about zero on the current engine | - | predicted before any game |
| 2026-10-27 | split38-drop (research, the other half of the #38 split): speed-picker with lazy quiet scoring switched off (only dropping pruned quiets), vs the main before #38. Lazy-only half: +3.62 +/- 4.28 after 7200 games (#46 + #71). Bench 775818 | +2 to +18: the pure speed part predicts about +2; if the two halves add up, +21.5 - 3.6 = +18. A result near +2 would mean #38's +21.5 was partly luck or the halves interact | PASSED +18.59 +/- 3.88 after 9000 games (SPRT #73): dropping carries nearly all of #38. Mechanism checked 28 October: the search is the same (bench nodes 780879 vs 775818, tie order only), but on 60 positions from real games at 300 ms this build is 18% faster (median), while the bench showed only 5.6% for all of #38. It is speed, not extra pruning (Scout read it as pruning more). LESSON: measure speed on game positions, not the bench; the move loop costs far more in real games | - | predicted before any game; research, not a candidate |
| 2026-10-27 | nonpawn-corr2 (Scout, 27 October re-test): correction history also keyed by each side's non-pawn pieces (4 October: +1.0 +/- 2.7 after 21k games on the old engine). Bench 982007 | self-play -2 to +5, about 25% to pass; corr-unsure later showed the correction signal is worth a lot (+10.8), and a second key adds detail, but it also makes more nodes "unsure" (less reduction), whose cost is unknown | PASSED +3.55 +/- 2.62 after 18000 games (SPRT #74 + #75, LLR 3.26, 0 time losses); merged 28 October, bench 982007 | - | predicted before any game; the day's second candidate (the #38 split is research); inside the prediction (-2 to +5). The 4 October test on the old engine (+1.0) was not the last word: re-testing near-zero ideas on today's engine found one |
| 2026-10-28 | lmp-early (Scout, 28 October): late move pruning starts sooner, LMP_BASE 359 -> 260 (about one quiet move fewer before pruning when improving, half a move when not); the opposite of lmp-wide (-5.4). Bench 895637 (-11.5% nodes) | self-play -5 to +4, about 12% to pass [0, 5] (Scout: -2 to +6). Against it: SPSA left LMP_BASE where it is (chains C/D 355 and 368), and this week every "prune more" change lost (rfp-tight -4); for it: fewer nodes is speed, and #38 showed speed is worth more than the bench says | FAILED -23.35 +/- 3.74 after 9000 games (SPRT #77, LLR -17.7, 0 time losses) | - | predicted before any game; ranges widened 1.5x and pass chance scaled by 0.6 (forecast lesson of 27 October); far below the range: fewer quiet moves before pruning costs a lot, wider (lmp-wide) cost -5.4, so LMP_BASE 359 sits near a sharp optimum, steeper on the narrow side. The 11.5% fewer nodes did not help: pruning that loses good moves is not speed |
| 2026-10-28 | quiet-skip (speed lane, from the game-position profile): late move and futility pruning are checked before the quiet moves are scored; neither rule depends on which quiet move comes next, so when one applies at the first quiet move, all of them are skipped unscored. Same search, bench 1012002 unchanged. On 17 game positions: 1.1% fewer instructions (quiet scoring -18%); wall clock on 60 game positions +0.3% median, +0.6% mean | self-play -1 to +2; [-4, 1]: about 75% to pass (a same-search change passes about 95% of the time if it is not slower; scaled down for my record) | PASSED +1.72 +/- 2.55 after 18000 games (SPRT #78 to #87, LLR 3.66, [-4, 1]), 0 time losses, illegal moves or crashes; merged 2 November (bench 982007 unchanged) | - | predicted before any game; pure speed, so the short no-regression test (advisor, 20 October) |
| 2026-10-28 | lmp-notimp (from lmp-early's -23.4): late move pruning at nodes that are not improving allows 4/7 of the improving count instead of 1/2 (the ratio was never tuned; one quiet move fewer cost 23, so the narrowest counts may be too narrow). Base: main with nonpawn-corr2 (pinned as base-lmp-notimp). Bench 1212334 | self-play -6 to +6, about 15% to pass [0, 5]. Against it: lmp-wide (-5.4) widened everywhere and lost, and SPSA left the base where it is | PC farm night 1 (check-in 29 October; 5 chunks, 2026-10-28-02..06, one chunk DISTURBED twice and re-run idle 4:25-5:22 am): +3.72 +/- 3.55 after 10000 games (LLR 1.92, [0, 5]; pentanomial 29 / 1180 / 2482 / 1273 / 36), undecided, leaning towards a pass; 0 time losses, illegal moves or crashes; combined with scripts/sprt_combine.py. Above the -6 to +6 centre, and the 15% pass chance looks low so far. Continued on GitHub (29 October, same base, 8+0.08). Parts logged separately: PC +3.72 +/- 3.55 (10000 games); GitHub -3.24 +/- 6.45 (3000, SPRT #84). Difference 7.0 against a combined margin of 7.4: they agree (just), so pooled: +2.11 +/- 3.11 after 13000 (LLR 0.84). GitHub part after 9000 (SPRT #84 + #90): -1.00 +/- 3.75 (LLR -1.65). PC +3.72 +/- 3.55 vs GitHub -1.00 +/- 3.75: difference 4.7 against a combined margin of 5.2, inside the rule but close; on Scout's advice (2 November) not pooled: the test continues on GitHub only and the PC part is reported beside it. Probably about 0. Continued 2 November. Earlier note: continued on GitHub 1 November. GitHub part (check-in 3 November): FAILED -1.24 +/- 2.63 after 18000 games (SPRT #84, #90, #97, LLR -3.64, [0, 5]), 0 time losses. Logged separately per the pooling rule: the PC part (+3.72 +/- 3.55) and the GitHub part disagree by about 5 +/- 4.4, within noise; the GitHub test, the larger, decides. Not merged; inside the -6 to +6 prediction | - | predicted before any game |
| 2026-10-29 | lmr-imp-off (same theme as lmp-notimp: are non-improving nodes cut too hard?): the extra late-move reduction at nodes that are not improving removed. Inherited, never tested alone (not in the ablation audit). Bench 1437370 | self-play -8 to +6; [-4, 1] as a simplification: about 25% to pass. Against it: lmr-behind (-4.0) reduced less in bad positions and lost; for it: lmp-notimp's lean, and untested inherited rules have a fat upper tail (no-razor, no-qsfut) | FAILED -5.48 +/- 3.72 after 9000 games (SPRT #85, #88, #95, LLR -3.39, [-4, 1]): the extra reduction at non-improving nodes is worth keeping | - | predicted before any game |
| 2026-10-29 | imp-check (first principles): a node whose side was in check two plies ago had no static eval to compare, so it always counted as improving (less pruning and reduction); now it compares with four plies ago. Bench 1055823 | self-play -3 to +4, about 12% to pass [0, 5]; it touches only nodes after a check, and lmp-notimp suggests "improving" errs the other way, so making fewer nodes improving may cost | +1.85 +/- 2.61 after 18000 games (SPRT #86, #89, #96, LLR 0.83), undecided at the cap; stopped 2 November, not merged (inside the -3 to +4 prediction) | - | predicted before any game |
| 2026-11-01 | tm-floor2 (re-screen, as for nonpawn-corr2): a stable best move no longer shortens the think below plan (stability scale 0.9/0.8 -> 1.0/1.0). On the old engine (tm-stable-floor, 21 October): +2.20 +/- 3.76 after 9000 games, undecided. Bench 982007 unchanged (time only). Base base-1101 | self-play -3 to +5, about 15% to pass [0, 5]. It spends more time on stable moves, so it also takes time from later moves; time losses are on watch (2 then 1 in 4000) | +3.51 +/- 3.66 after 9000 games (SPRT #91, LLR 1.63), undecided, leaning towards a pass; 0 time losses; continued 2 November. PASSED (check-in 3 November): +4.11 +/- 2.59 after 18000 games (SPRT #91 + #94, LLR 4.14, [0, 5]), 0 time losses: above the -3 to +5 range's centre, inside it; the pace routine may merge it (time candidate). 40/10 check (check-in 4 November): +4.52 +/- 4.43 after 6000 games (SPRT #99, LLR 1.61), undecided, 0 time losses; the merge waits for this test (rule of 21 October). 40/10 after 12000 (check-in 5 November): +3.82 +/- 3.14 (SPRT #99 + #104, LLR 2.51), undecided, 0 time losses; extended to 18000 (Ayman, 4 November). 40/10 at 18000 (check-in 6 November): +3.24 +/- 2.56 (SPRT #99 + #104 + #106, LLR 2.94, a hair under the pass line 2.94), undecided at the cap, 0 time losses. The 40/10 merge condition is not formally met; the 8+0.08 pass stands | - 8+0.08 FINAL: PASSED +4.1 after 18000 games (check-in 3 November). NOT merged yet: the rule fixed on 21 October for this change (tm-stable-floor) still applies: merge only if the 40/10 test passes ([0, 5], cap 12000 games) and the 8+0.08 test does not fail (Scout, 3 November). 40/10 test started 3 November 6:50 am Pacific, base base-1101; 40/10 prediction as on 21 October: -3 to +4 40/10 after 12000 (SPRT #99 + #104): +3.82 +/- 3.14 (LLR 2.51), undecided at the planned cap. Extended to 18000 games by Ayman's decision of 4 November, taken AFTER seeing this result (logged honestly: a post-hoc extension raises the chance of a lucky pass); merge only if it passes there. 40/10 FINAL at 18000 (SPRT #99, #104, #106): +3.24 +/- 2.56 (LLR 2.94, a hair under the 2.944 pass line), undecided at the cap, 0 time losses. NOT merged: the rule was "merge only if it passes there", and the 12000 -> 18000 extension was already decided after seeing a result. Put to Ayman as a yes/no decision (Decisions needed, 6 November). MERGED 6 November by Ayman's decision ("yes, merge"), bench 982007 unchanged; the rule fixed in advance would not have merged it, logged as a ONE-OFF EXCEPTION to the rule fixed on 21 October, not as a pass. | predicted before any game |
| 2026-11-01 | corr-avg (first principles, from nonpawn-corr2's +3.6): the pawn correction and the mean of the two non-pawn corrections are averaged instead of added. Each table learns the whole gap between the network and the search, so adding counts an agreed correction about twice. Also fewer "unsure" nodes (gap >= 12). Bench 1065894. Base base-1101. On the PC farm (5 chunks, night of 1 November) | self-play -6 to +5, about 12% to pass [0, 5]. If nonpawn-corr2's gain came from the extra detail, this keeps it and removes the double count; if it came from the larger correction (or the extra unsure nodes, corr-unsure was +10.8), this loses it | FAILED on the PC farm (check-in 2 November; 5 chunks 2026-11-01-01..05, the first DISTURBED once and re-run idle): -6.64 +/- 3.59 after 10000 games (LLR -6.26, [0, 5]; pentanomial 48 / 1304 / 2475 / 1137 / 36), 0 time losses, illegal moves or crashes. Just below the -6 to +5 range. Two causes cannot be told apart (Scout, 2 November): the larger, added correction, or the extra "unsure" nodes it makes (corr-unsure was worth +10.8). A test that adds the tables but keeps the old unsure count would separate them | - | predicted before any game |
| 2026-11-02 | corr-integral (Scout, 2 November): correction entries add a share of what the corrected eval still missed (a running sum, as in integral control) instead of averaging toward it; averaging settles short of the true gap (about 2/3 with three tables). Mean correction on the bench 14.6 -> 16.9 cp (1.16x, not Scout's 1.5x: short bench, entries capped at 32 cp). Bench 1098712. Base base-1102 (main with quiet-skip). GitHub | self-play -5 to +7, about 20% to pass [0, 5] (Scout: -3 to +8, 35%; scaled per the forecast record) | +0.62 +/- 3.66 after 9000 games (SPRT #98, LLR -0.48), undecided, 0 time losses (check-in 3 November). Undecided at the 18000 cap (check-in 4 November): +0.29 +/- 2.58 (SPRT #98 + #101, LLR -1.44), 0 time losses; inside the -5 to +7 prediction, near zero | +0.29 +/- 2.58 after 18000 games (SPRT #98 + #101, LLR -1.44), undecided at the 18000 cap; stopped 4 November, not merged. Inside the prediction; with -u14 (+0.75 at its cap) the integral correction is neutral | predicted before any game |
| 2026-11-02 | corr-integral-u14 (Scout's second variant): corr-integral plus the unsure threshold 12 -> 14, so about the same share of nodes stays unsure (14 from the measured 1.16x, not Scout's 18). If corr-integral passes and this does not, the extra unsure nodes matter; if both pass, the size of the correction. Bench 1100066. Base base-1102. PC farm, night of 2 November | self-play -5 to +6, about 15% to pass [0, 5] | PC farm (check-in 3 November; 5 chunks 2026-11-02-01..05, 8:24 am-1:08 pm, idle): +1.25 +/- 3.51 after 10000 games (LLR -0.03, [0, 5]; pentanomial 30 / 1190 / 2527 / 1220 / 33), undecided; 0 time losses, illegal moves or crashes. With night 2 (4 chunks 2026-11-03-01..04, one DISTURBED start): +0.75 +/- 2.64 after 18000 games (LLR -0.78; pentanomial 55 / 2174 / 4524 / 2171 / 76), undecided at the 18000 cap; 0 time losses, illegal moves or crashes; inside the prediction, near zero. Together with corr-integral: the integral correction is neutral | - | predicted before any game |
| 2026-11-03 | corr-cap64 (Scout's corr-cap check, 3 November): correction table entries may reach 64 cp instead of 32. The count came first, no games: on the bench about 20% of pawn-table updates in main end at the 32 cp cap (25% with corr-integral), so the cap binds. Bench 1056316. Base base-1103 (today's main) | self-play -4 to +6, about 18% to pass [0, 5]. For it: a cap that binds a fifth of the time clips real corrections. Against it: big corrections come from shallow, noisy searches, and more nodes become unsure | +1.89 +/- 3.73 after 9000 games (SPRT #102, LLR 0.43), undecided, 0 time losses (check-in 4 November). Undecided at the 18000 cap (check-in 5 November): +2.24 +/- 2.61 (SPRT #102 + #105, LLR 1.38), 0 time losses; inside the -4 to +6 prediction | +2.24 +/- 2.61 after 18000 games (SPRT #102 + #105, LLR 1.38), undecided at the 18000 cap; stopped 5 November, not merged. Inside the prediction. With corr-integral and -u14 also flat, the correction lever looks spent (Scout, 4 November) | predicted before any game |
| 2026-11-05 | tm-lowclock (Scout's time-loss check, 5 November): with the clock under 10 increments (sudden death), the hard limit is at most a quarter of the clock. All 20 calibration time losses of 30 October to 4 November (5 by main or long900, 15 by 1.0.0) came after move 55 with 0.1-0.3 s left, and the last move overran the hard limit by 60-200 ms: a slowly drained clock plus delays on a busy machine, not one long think. Median clock at move 40 in lost games: 3.1 s (lowest 5%: 1.6 s). Bench 982007 unchanged (time only). Base base-1105 | [-4, 1] (robustness): self-play -1 to +2, about 75% to pass; the real measure is time losses in the next calibrations (expect 0-1 in 4000 instead of 1-2). Not a CCRL 40/15 risk (the clock resets every 40 moves) | GitHub (check-in 6 November): +1.27 +/- 6.49 after 3000 games (SPRT #107, [-4, 1], LLR 0.49), undecided, 0 time losses. PC farm, reported separately (4 chunks 2026-11-05-01..04, 7:53-11:39 am, idle; the chunks were set to [0, 5], judged here at [-4, 1]): +0.30 +/- 3.90 after 8000 games (LLR 0.69 at [-4, 1]; pentanomial 33 / 914 / 2097 / 925 / 31), 0 time losses, illegal moves or crashes. Both inside -1 to +2; the real measure (time losses in calibrations) is still to come. GitHub after 6000 (check-in 7 November): +1.33 +/- 4.52 (SPRT #107 + #108, LLR 1.02, [-4, 1]), undecided, 0 time losses. Check-in 8 November: GitHub +0.31 +/- 3.65 after 9000 (SPRT #107 + #108 + #110, LLR 0.79, [-4, 1]), undecided; PC farm night 2 (4 more chunks 2026-11-07-01..04, 5:15-9:00 pm, idle), PC total +0.11 +/- 2.75 after 16000 (LLR 1.14 at [-4, 1]; pentanomial 65 / 1819 / 4227 / 1824 / 65), undecided. Both parts agree (about 0); 0 time losses, illegal moves or crashes in 25000 games. GitHub after 12000 (check-in 9 November): +0.03 +/- 3.15 (SPRT #113, LLR 0.77), undecided, 0 time losses. GitHub after 15000 (check-in 10 November): -0.35 +/- 2.79 (SPRT #116, LLR 0.50), undecided, 0 time losses. GitHub at 18000 (check-in 11 November): -0.77 +/- 2.55 (SPRT #120, LLR -0.03), undecided at the cap, 0 time losses; inside -1 to +2 | STOPPED at the 18000 cap, undecided, NOT merged (pace routine 11 November): it did not pass its bounds, so the routine may not merge it, and no extension is proposed: its purpose was 1-2 time losses in 4000 calibration games (about 0.1 Elo), which no SPRT can see, and 0 time losses in 34000 self-play games here (GitHub 18000, PC 16000) say little because the base also loses almost none in self-play. Dropped; the time-loss watch in calibrations stays | predicted before any game |
| 2026-11-06 | no-checkext (Scout, Fable, 6 November): the check extension removed (the last first-commit rule never tested alone; not in the removal campaign or the ablation audit). Scout measured before predicting: 36% fewer nodes to depth 10 on the bench (633234 vs 982007), about one ply deeper at 300 ms on 60 game positions (median 15 vs 14), best moves differ in 15 of 60. Bench 633234. Base base-1106. GitHub only | self-play -12 to +10, about 30% to pass [-4, 1] (Scout: -12 to +12, 35%). Removals so far: +58, +60, -7, -3, -3. For it: a quarter more depth per move; against it: mating attacks and perpetual checks are what the extension sees | -3.24 +/- 6.56 after 3000 games (SPRT #109, [-4, 1], LLR -0.58), undecided, 0 time losses (check-in 7 November). After 6000 (check-in 8 November): -5.04 +/- 4.60 (SPRT #109 + #111, LLR -2.02, [-4, 1]), undecided, leaning towards a fail; 0 time losses. After 9000 (check-in 9 November): -4.21 +/- 3.76 (SPRT #114, LLR -2.43), undecided, close to a fail; 0 time losses. After 12000 (check-in 10 November): -3.65 +/- 3.25 (SPRT #117, LLR -2.72), undecided, at the edge of a fail. FAILED (check-in 11 November): -4.38 +/- 2.92 after 15000 (SPRT #121, LLR -4.25, [-4, 1]), 0 time losses: the check extension stays | - | predicted before any game |
| 2026-11-09 | chk-noreduce (Scout, Fable, 9 November): a move that gives check is never reduced (today: one ply less reduction). Scout measured before predicting: bench +17.8% nodes (1156846); on 60 held-out positions at depth 10 the median node ratio is 1.00 (mean 1.12, check-rich positions up to 2.8x); depth at 300 ms unchanged (median 14); best move differs in 14 of 60. Base base-1109 (main with tm-floor2). GitHub | self-play -4 to +5, about 20% to pass [0, 5] (Scout's numbers, already scaled 0.6x). A pass gets a 40/60 night before merging (Scout: the value of following checks may grow with depth) | FAILED -5.10 +/- 3.70 after 9000 games (SPRT #118, LLR -4.61, [0, 5]), 0 time losses (check-in 10 November). Just below the -4 to +5 range: reducing checking moves is worth keeping | FAILED -5.10 +/- 3.70 after 9000 games (SPRT #118, LLR -4.61), 0 time losses. Below the -4 to +5 range: never reducing checking moves costs more than it finds; with no-checkext leaning negative, checks are already searched about right (Scout, 10 November: "the check extension is at its optimum") | predicted before any game |
| 2026-11-10 | tm-nodefloor (Scout, Fable, 10 November): the time rule that shortens the think when the best move takes most of the nodes (node_scale below 1.0 above 76%) is floored at 1.0, as tm-floor2 did for stability. Scout measured: it shortens 70% of moves; flooring adds 12.6% mean move time at 10+0.1 (median +6.4%). Bench 982007 unchanged (time only). Base base-1110 (main with tm-floor2) | self-play +2 to +7, about 35% to pass [0, 5] (Scout's, already scaled; tm-control +6.8 and tm-floor2 +4.1 came from the same unspent-time leak). Merge conditions: 0 time losses, and a 40/10 test as for tm-floor2 | FAILED -2.82 +/- 3.61 after 9000 games (SPRT #122, LLR -3.02, [0, 5]), 0 time losses (check-in 11 November). Below the +2 to +7 range: this leak is closed | - | predicted before any game |
| 2026-11-26 | tb-on-off (Scout, 26 November; a measurement, not a candidate): main with its 3-4-5-piece tablebases on against main without, self-play on the PC. Never measured alone (the 5 October row ends "TB-off calibration pending"); every merge test runs without tables and CCRL plays with them. Branch tb-on-test (9878d98, never merged): main plus tables on by default from the scripts' syzygy folder; it refuses to play if it cannot load them; bench 948275 unchanged. Base main (82ef3d8 engine). PC chunks with the approved sprt.ps1: 4 x 2000 games at 10+0.1 (TestId tb-on-10s), then 40/60 in chunks of 240 (TestId tb-on-4060), 1000 to 2000 games | Scout's, before any game: tables on against off at 10+0.1 -6 to +4, middle -1; at 40/60 -3 to +5; about 35% that they cost 2 or more at the fast clock. Session's own: 10+0.1 -2 to +4, middle +1 (lookups happen only with 5 or fewer pieces in reach, a small share of all nodes); 40/60 0 to +5 | queued 26 November (2026-11-26-01 to -08). RESULTS (check-in 27 November; PC idle, 8 chunks 2026-11-26-01..08, 9:04 pm-6:03 am, 0 time losses, illegal moves or crashes): 10+0.1: tables on vs off -0.09 +/- 3.81 after 8000 games (pentanomial 24 / 909 / 2131 / 917 / 19), inside both predictions (Scout -6 to +4, Session -2 to +4): no cost and no gain at the fast clock. 40/60: -11.22 +/- 11.07 after 960 games (pentanomial 1 / 133 / 244 / 100 / 2), below Scout's -3 to +5 but only about 2 sigmas from 0 on 960 games: not a result yet; more 40/60 games would settle whether tables cost something at slower clocks. STOP RULE, fixed before more games (Scout, 27 November; pace routine): continue 40/60 to about 4,000 games in all (960 + 13 chunks of 240 = 4,080, about +/- 5.4), then stop whatever it shows. "Tables cost at slow clocks" only if the whole range is then below zero; anything else is logged as no measurable cost, release-check item 4 measured, topic closed. Queued 27 November: 2026-11-27-03 to -15, after the Friday calibration pair. How to read it (Scout, from the code; the Session agrees): with 5 or fewer pieces Trinity with tables plays the table's move at once, and in a table draw that is the first quiet drawing move, so as the stronger side it never tries to win; against an opponent without tables it gives up chances that the other side keeps. At CCRL the opponents have tables too and 5-piece positions are adjudicated, so this test can only under-read what the tables are worth there. 40/60 so far (check-in 28 November; 5 more chunks, two with a DISTURBED restart): -6.60 +/- 7.01 after 2160 of the planned 4,080 games (pentanomial 1 / 261 / 600 / 214 / 4), 0 time losses; still undecided, 8 chunks to go under the fixed stop rule. FINAL at 40/60 (check-in 29 November; all 13 chunks done, one chunk DISTURBED twice and re-run idle): -2.38 +/- 5.04 after 4080 games (pentanomial 2 / 457 / 1155 / 419 / 7), 0 time losses, illegal moves or crashes. By the stop rule fixed before the games: the range reaches above zero, so no measurable cost; release-check item 4 measured (10+0.1 -0.1 +/- 3.8, 40/60 -2.4 +/- 5.0); topic closed. Inside Scout's -3 to +5 | - | not the checklist's "measure with calibration" (CLAUDE.md, release checklist 4): a calibration pair resolves about +/- 13 and this question is about +/- 4, so the head-to-head comes first; self-play, so labelled as such (rule 3). If it shows a loss of 2 or more: look at the fixed cost of one lookup in Trinity's own code (the lock, the board copy); doing lookups only with enough depth left carries the originality flag and is Ayman's to allow (Scout) |
| 2026-11-26 | tm-hump (Scout, 26 November): one multiplier on the planned think by move number: x0.6 up to move 14, x1.25 at moves 15 to 30, x0.85 at 31 to 40, unchanged after; same total over a 40-move period. Scout measured on Trinity's own positions what a doubling of search buys per 1,000 moves: 0.0 +/- 0.4 at moves 9-14 against 3.7 +/- 1.0 at 15-30 (from 800,000 nodes), while today's rule gives the first moves after the book the most time (10+0.1: 0.43 s at moves 1-10, 0.26 s at 21-30) or the same (40/60). Time only, bench unchanged | Scout's, before any game: self-play +1 to +5 at 8+0.08, 0 to +4 at 40/10; about 20% to pass [0, 5]. Merge conditions as for tm-floor2: both clocks, 0 time losses | STARTED 26 November, about 10:40 am Pacific, after Ayman's "yes test it" (10:24 am): branch tm-hump (91b5889, bench 948275 unchanged), base base-1126 (= main 0a5cf65). Two tests at once (the network lane is idle and the freeze is 1 December): 8+0.08 [0, 5], 9000 games, cap 18000; 40/10 [0, 5], 6000 games, cap 12000 (as for tm-floor2; one extension at most). Local check before any test game (48 self-play games here, clocks kept by a script): seconds per move against main, by move number: 8+0.08: x0.70 up to move 14, x1.27 at 15-30, x0.90 at 31-40, x1.01 after; 40/10: x0.67, x1.22, x0.86, x0.97 to x1.08 after; same total time, no game lost on time. Runs: SPRT #141 = 8+0.08 (run id 45877221323), SPRT #142 = 40/10 (run id 45877225384), both started 10:36 am Pacific. Check-in 27 November: 8+0.08 FAILED -3.71 +/- 3.71 after 9000 (SPRT #141, LLR -3.60, [0, 5]); 40/10 -4.40 +/- 4.55 after 6000 (SPRT #142, LLR -2.73), heading for a fail; 0 time losses. Below the +1 to +5 prediction: moving think time from the first moves to moves 15-30 does not pay. STOPPED AND DROPPED (pace routine 27 November): the 40/10 test is not continued; its merge condition was a pass at both clocks and the 8+0.08 test has failed, so more 40/10 games cannot change the outcome (and at LLR -2.73 it was a few hundred games from failing). Both clocks together: about -4.0 +/- 2.9. The reverse (more time on the early moves) is not proposed: it is what the opponents do, and near the best split a change is worth little either way (Scout, 27 November) | - | originality flag raised by the Session: giving different stages of the game different shares of the clock by a curve over the move number is a device the Session recognises from older engines' time managers (known to exist, nothing read); the shape and numbers here come only from Trinity's own positions and run opposite to what its opponents do. Precedent the other way: the 13 October time design already reads a table by move number fitted to Trinity's games. Ayman's rule, so Ayman's call |
| 2026-12-03 | lazy-acc (plan after 1.2, row 1; speed): work out the network's first layer only when a position is evaluated, not at every move made. SOURCE (rule of 3 December): Chess Programming Wiki, NNUE, sections "Lazy Updates" and "Accumulator Refresh Table", https://www.chessprogramming.org/NNUE , read as prose with the code removed (sources/README.md); written from that description | 3% to 8% faster at an unchanged search; self-play +2 to +9; 40% to pass [-4, 1] | NO GAMES: dropped by measurement, 3 December. Branch lazy-acc (890b5f3), bench 948275 = main's, so the search is identical (checked: same move and node count in all 12 + 120 comparison searches; new unit test, lazy accumulators equal fresh ones). Speed against main, AVX2 builds on one cloud machine, engines taking turns at equal node counts: 12 game positions at 1.5 million nodes each: -7% with Hash 256 MB (two more runs: -10%), -7% with Hash 16, -3% with Hash 1; four tournament games replayed with the hash kept, 120 searches of 400,000 nodes: -9%. SLOWER everywhere, against a predicted +3% to +8%. A first version was 11% slower because it rebuilt the accumulator after a king move 2.4 times as often as main (318,815 against 130,883 on the bench); that was fixed and is not the cause. Counted on the bench: 81% of the positions reached are evaluated anyway, so at most 29% of the update passes can be saved, and updates are 13% to 18% of the instructions (profiles of 20 and 28 October): a ceiling of about +4%. Why it comes out negative, as far as the measurements show: in main the update is done right after the hash-table entry is asked for, while the processor waits for memory, so it costs little time; done later, it comes after that wait. The gap shrinks as the table gets small enough to sit in the processor's own memory (-3% at 1 MB), which fits that reading | - | Prediction miss, logged: the idea is sound in general and wrong for this engine's layout. A slower build with an identical search cannot pass, so no test was started (an offline check can rule an idea out). Row 1 of the plan is closed |
| 2026-12-03 | se-double (plan after 1.2, row 2; search): when the hash move beats every alternative by a WIDE margin in the singular test (450 beyond the singular margin), search it two plies deeper instead of one; at most 3 such double extensions on one line, never at PV nodes. SOURCE (rule of 3 December): the idea is named, without a mechanism, in the Chess Programming Wiki's list of search features ("Double/triple/negative extensions", https://www.chessprogramming.org/Search_Progression ; the singular test itself: https://www.chessprogramming.org/Singular_Extensions ), read as prose with the code removed (sources/README.md). Margin and limits are Trinity's own. Counted first, on main at depth 16: at non-PV nodes the hash move is singular in 54% of the tests, and by more than 300 in 45% of those, by more than 600 in 25%; so a small margin would double nearly every extension (margin 150 with 6 on a line: 42% more nodes at depth 16). Chosen for a moderate dose: 450 and 3 (6% more nodes at depth 16, 2% fewer at depth 13) | Before any game: self-play -2 to +6, middle +1.5; 20% to pass [0, 5] (the plan said +1 to +7 and 25%; lowered a little because the source gives no mechanism and the two numbers are a first choice). Skeptic: tree size says what it costs, not what it is worth; if it ends undecided near +2 one more setting may be tried, otherwise it is dropped | STARTED 3 December: branch se-double (c234318, bench 930248; unit tests and the 18 UCI checks pass), base base-1203 (= main, the 1.2.0 engine, bench 948275). GitHub, 8+0.08, [0, 5], 9000 games, cap 18000: SPRT #143 (run id 47205613292), started 1:20 pm Pacific. A search change: the routine may merge it if it passes with 0 crashes and 0 illegal moves (rule 5) After 9000 games (#143, finished 4 December 1:24 am UTC): -2.24 +/- 3.71, LLR -2.55 (fail line -2.94), UNDECIDED, close to failing; inside the prediction (-2 to +6) only at its bottom edge; 0 crashes, 0 illegal moves, 0 time losses. STOPPED AND DROPPED (pace routine 4 December) by this row's own rule: it did not end near +2, so no second setting is tried, and more games could only complete the fail. A deeper look at forced moves, at this dose, costs more than it brings | - | Row 2 of the plan is closed |
| 2026-12-03 | cont-corr (plan after 1.2, row 3; search): a third correction table for the static evaluation, looked up by the last two moves played (the opponent's move and our own before it: piece and target square of each), updated like the two tables Trinity has and added at half weight. SOURCE (rule of 3 December): Chess Programming Wiki, Static Evaluation Correction History, the table of types ("Continuation Correction History: move on the previous ply and the ply before it"), https://www.chessprogramming.org/Static_Evaluation_Correction_History , read as prose with the code removed (sources/README.md); written from that description. The half weight and the update rule are Trinity's own (its tables learn what is left after the correction, so they add) | Before any game: self-play 0 to +6, middle +2.5; 25% to pass [0, 5] (as in the plan). For it: both tables Trinity has passed (+4.0, +3.55) and this one uses information they do not have. Against it: three later changes to the correction (averaging, another update rule, a wider cap) gave nothing, and the page says the gain grows with longer searches, so a fast test may understate it | STARTED 3 December: branch cont-corr (4168be2, bench 902245; unit tests and the 18 UCI checks pass), base base-1203 (= main, the 1.2.0 engine). GitHub, 8+0.08, [0, 5], 9000 games, cap 18000: SPRT #144 (run id 47206042915), started 1:23 pm Pacific. A search change: the routine may merge it if it passes with 0 crashes and 0 illegal moves (rule 5) After 9000 games (#144, finished 4 December 1:26 am UTC): 0.00 +/- 3.70, LLR -0.93, UNDECIDED; inside the prediction (0 to +6), at its bottom; 0 crashes, 0 illegal moves, 0 time losses. No gain shown at the fast clock. The 8+0.08 test is STOPPED here, undecided (pace routine 4 December): at this score a second 9000 games would very likely end undecided too (LLR about -1.9 at the cap), and a pass would need the second half to score about +7. ONE more test, fixed before any of its games, for the reason this row gave before the first game: the source says the gain grows with longer searches, and CCRL's clock is far longer. cont-corr at 40/10 (GitHub, [0, 5], 6000 games, cap 12000): SPRT #146 (run id 47362607227), started 4 December, 7:14 am Pacific. Prediction: -1 to +6, middle +2; 15% to pass. Merge rule, set now: it is merged only if the 40/10 test passes with 0 crashes and 0 illegal moves (the fast result, 0.00, counts as "not worse"); if it does not pass, the idea is dropped, with no third test. Skeptic: this is a second look at a candidate whose first look showed nothing, so a pass here carries about twice the usual chance of being luck (two tries at a 5% false alarm); the Friday calibration after a merge is the check. RESULT at 40/10 (#146, finished 4 December 10:51 am Pacific): +1.22 +/- 4.59 after 6000 games, LLR -0.04, UNDECIDED; inside the prediction (-1 to +6), below its middle; 0 crashes, 0 illegal moves, 0 time losses. Not continued to its cap of 12000: a pass there would need the second 6000 games to score about +7.6 (under 2% likely), so it would very likely end undecided. It did not pass, so by the rule set before its first game: DROPPED, no third test (Session, 4 December, 4 pm). Both looks together, roughly: +0.5 +/- 2.9 | - | DROPPED. The same page lists more types Trinity lacks (material, minor pieces, major pieces, threats, last move): further candidates of the same kind if this one passes; none is started |
| 2026-12-04 | ending-scale (plan after 1.2, row 4; Scout's candidate of 3 December; evaluation code, no training): with 13 pieces or fewer a SMALL evaluation is shrunk and a large one left alone, e' = e * (k + (1 - k) * min(|e|, W) / W): 2 to 5 pieces k 0.25 and W 600; 6 to 9 pieces k 0.25 and W 300; 10 to 13 pieces k 0.35 and W 200; 14 and more unchanged (the groups are the network's own output groups). Applied to the evaluation as the search uses it, before the fifty-move drift; the eval command now also prints that number. SOURCE (rule of 3 December): the shape and every number are from Trinity's own games (scout/2026-12-03.md, scout/ending-scale-fit.py, scout/eval-worth-by-pieces.py): with 6 to 9 pieces a plus of +0.7 to +1.4 wins 3.9 points over 50% against 8.8 in the middlegame, while a plus of +2.4 to +4.2 wins as much as there. The published principle it belongs to, an evaluation weighted by how much material is left: Chess Programming Wiki, Tapered Eval, https://www.chessprogramming.org/Tapered_Eval (read as prose, code removed; that page describes blending two scores by game phase, not this shape). Dropped twice under the old rule (23 November, 1 December) | Before any game: self-play 0 to +6, middle +2.5; 25% to pass [0, 5] (the plan's figure; Scout's own forecast is +1 to +6 and one chance in three). Against rated engines the gain should be kept, since the numbers come from games against rated engines. Skeptic (Scout's list and mine): the fit is on positions that occurred in games, the search also judges positions that never occur; the margins of reverse futility, futility and null move were tuned on the old numbers and will cut a little differently in endings; smaller printed numbers end some drawn test games sooner by adjudication; GitHub tests run without tablebases, so the 2-to-5 group counts there and hardly at CCRL | STARTED 4 December: branch ending-scale (d4b584a, bench 963182; unit tests and the 18 UCI checks pass), base base-1203 (= the 1.2.0 engine). GitHub, 8+0.08, [0, 5], 9000 games, cap 18000: SPRT #145 (run id 47362601989), started 7:14 am Pacific. RESULT after 9000 games (#145, finished 4 December 11:15 am Pacific): +1.70 +/- 3.65, LLR +0.31, UNDECIDED; inside the prediction (0 to +6), a little under its middle; 0 crashes, 0 illegal moves, 0 time losses. STOPPED at 9000 (Session, 4 December, 4 pm): a pass at the cap of 18000 would need the second 9000 games to score about +4.9 (5% to 10% likely), so a continuation would very likely end undecided. The 40/10 test of the extra merge condition was to start only on a pass or a close end, and LLR 0.31 of 2.94 is neither: not started. NOT MERGED. Plainly: this is what a real gain of +1 to +2 would look like, and these bounds cannot show a gain that small; nothing says it hurts. EXTRA MERGE CONDITION (plan row 4): a pass at 40/10 too, started only if the fast test passes or ends close; then a re-tune of the three k values and of the margins | - | |
| 2026-12-04 | cont4 (plan after 1.2, row 5; search): a quiet move's history score also looks up what our own move two moves ago was (four plies back): a second table of the same kind as the one Trinity has for one and two plies back, updated with the same bonus, added at half weight (CONT4_WEIGHT 32 of 64). Used where the history score is used: ordering quiet moves and the history term of late move reductions. A separate table because the two-ply entries are also "our piece, then our piece", so one table would mix the two. SOURCE (rule of 3 December): Chess Programming Wiki, History Heuristic, section Continuation History ("an n-ply continuation history is the history score indexed by the move played n plies ago and the current move"; it names 3 to 6 plies as in use), https://www.chessprogramming.org/History_Heuristic , read as prose with the code removed (sources/README.md); written from that description. The separate table and the half weight are Trinity's own. Counted first: with weight 0 the bench is main's 948275 exactly (the table then changes nothing); weight 16: 932070, 32: 915446, 64: 924740 (bench node counts resolve 3% to 5% at best, so this only says the dose is not harmful to the tree) | Before any game: self-play -1 to +5, middle +2; 20% to pass [0, 5] (the plan said 0 to +5 and 25%; lowered because none of the plan's first four rows passed). Skeptic: the two-ply table already carries most of "what goes with our last move"; the four-ply link is weaker and noisier; the reduction's history divisor was tuned for a sum of three terms and now sees three and a half | STARTED 4 December: branch cont4 (f13d485, bench 915446; unit tests and the 18 UCI checks pass; builds with the tuner's feature), base base-1203 (= main's engine, the 1.2.0 engine, bench 948275). GitHub, 8+0.08, [0, 5], 9000 games, cap 18000: SPRT #147 (run id 47452711184), started 4:12 pm Pacific. RESULT after 9000 games (#147, finished 4 December 8:14 pm Pacific): -0.58 +/- 3.70, LLR -1.35, UNDECIDED; inside the prediction (-1 to +5), at its bottom; 0 crashes, 0 illegal moves, 0 time losses. STOPPED AND DROPPED (pace routine, 5 December): a pass at the cap would need the second 9000 games to score about +7, which is out of reach; more games could only complete the fail or end undecided. No gain from the four-ply link at this dose. A search change: the routine may merge it if it passes with 0 crashes and 0 illegal moves (rule 5) After 9000 games (#147, finished 5 December 4:14 am UTC): -0.58 +/- 3.70, LLR -1.35, UNDECIDED; inside the prediction (-1 to +5), near its bottom; 0 crashes, 0 illegal moves, 0 time losses. | - | DROPPED. Row 5 of the plan is closed |
| 2026-12-04 | probcut (plan after 1.2, row 6; search): at a node outside the main line, not in check, with depth 5 or more, after null-move pruning: if a capture still beats the target (beta) by 150 when searched four plies less deep, the node is cut at once. Only captures that win the missing material by exchange are tried; each must first hold in the quiescence search, then in the shallower search. The hash table gets the result as that of a search three plies less deep. SOURCE (rule of 3 December): M. Buro's ProbCut (1994) as described on the Chess Programming Wiki, page ProbCut, sections The Idea, Pseudo Code and ProbCut in Chess ("the result of a shallow search is a rough estimate of the result of a deeper search"; cut when the shallow result clears the bound by a margin set from the spread between the two), https://www.chessprogramming.org/ProbCut , read as prose with the code removed (sources/README.md); written from that description. Trying captures only, the exchange filter, the quiescence check first and the numbers are Trinity's own: a line that beats the target by a wide margin nearly always does so by winning material. MEASURED FIRST, on main's bench positions with the cut only recorded and the node then searched in full: of about 25,000 nodes where it may be tried, it would have cut 2419 with margin 100, 2197 with 150, 1589 with 200, 1000 with 300, and the full search agreed (a fail high) in 99.3%, 99.5%, 99.7% and 99.8% of them. Switched on, the tree at depth 16 is 11.6%, 6.4%, 10.2% and 2.7% smaller than main's 30.86 million nodes (node counts resolve 3% to 5% at best). Chosen: 150 | Before any game: self-play -1 to +7, middle +3; 25% to pass [0, 5] (the plan said -1 to +6 and 20%; raised a little by the measurement). Skeptic: a smaller tree at equal depth flatters every pruning rule, the wrong 0.5% of cuts are not counted in it; the agreement was measured on the 44 bench positions at depth 10 only; null-move pruning and the reductions already catch much of the same ground, which is why this idea was long thought not to pay in chess (the page says so) | STARTED 4 December: branch probcut (7e1ba8e, bench 862450; unit tests and the 18 UCI checks pass; builds with the tuner's feature), base base-1203 (= main's engine, the 1.2.0 engine, bench 948275). GitHub, 8+0.08, [0, 5], 9000 games, cap 18000: SPRT #148 (run id 47453721243), started 4:21 pm Pacific. RESULT after 9000 games (#148, finished 4 December 8:24 pm Pacific): +2.08 +/- 3.74, LLR +0.56, UNDECIDED; inside the prediction (-1 to +7), a little under its middle; 0 crashes, 0 illegal moves, 0 time losses. STOPPED at 9000 (pace routine, 5 December): a pass at the cap of 18000 would need the second half to score about +4.6 (about 10% likely), so a continuation would very likely end undecided. Not merged alone; it goes into combo-1205 (next row) with ending-scale. A search change: the routine may merge it if it passes with 0 crashes and 0 illegal moves (rule 5) After 9000 games (#148, finished 5 December 4:24 am UTC): +2.08 +/- 3.74, LLR 0.56, UNDECIDED; inside the prediction (-1 to +7), a little under its middle; 0 crashes, 0 illegal moves, 0 time losses. | - | If it passes: its margin joins the next SPSA re-tune |
| 2026-12-05 | combo-1205 (search; plan rows 4 and 6 together): ending-scale and probcut in one candidate, each exactly as tested (d4b584a and 7e1ba8e on the 1.2.0 engine), nothing else. WHY: each ended its 9000 games with a small plus (+1.70 +/- 3.65 and +2.08 +/- 3.74) that these bounds cannot decide: with [0, 5] and a cap of 18000 games a real gain of +2 passes about one time in twenty, and a decision on it would take 50,000 games or more. Two such changes together, if both are real, are a gain the test CAN see. They touch different things (how an ending's score is scaled; an early cut in the search), so their effects should roughly add. SOURCES: as in the two rows (Tapered Eval and Scout's own measurement; ProbCut) | Before any game: self-play 0 to +5, middle +2.5; 30% to pass [0, 5] within the cap of 36000 games. The plain sum of the two results is +3.8, but both were picked BECAUSE they came out positive, which flatters them: of the five candidates of this plan played to an end the average is +0.2, so each of these is more likely worth about +1 than +2. If together they are worth the +3.8 they showed, the test passes nineteen times in twenty; at +2.5, two times in three; at +1.5, one time in ten; at nothing, one time in twenty (the test's own error rate, which a longer run does not raise). Skeptic: this is a second look at both (a first look that showed too little), so a pass carries about twice the usual risk of luck; that is what the 40/10 condition below is for | STARTED 5 December: branch combo-1205 (1b2a069, bench 860685; unit tests and the 18 UCI checks pass), base base-1203 (= main's engine, bench 948275). GitHub, 8+0.08, [0, 5], 9000 games a run, CAP 36000 (four runs; set before any game, and longer than the usual 18000 because the usual cap cannot decide a gain of this size: the test is continued run after run until it passes, fails or reaches the cap, whatever the running score): SPRT #149 (run id 47535243015), started 5 December 7:16 am Pacific. First run (#149, finished 5 December 11:19 am Pacific): +1.93 +/- 3.74 after 9000 games, LLR +0.45, undecided; inside the prediction (0 to +5), a little under its middle; 0 crashes, 0 illegal moves, 0 time losses. CONTINUED as planned: SPRT #151 (run id 47585395554, continuing from 47535243015), started 5 December 4:00 pm Pacific. GitHub after 18000 games (#149 + #151, finished 5 December 8:02 pm Pacific): +0.25 +/- 2.64, LLR -1.50, undecided (the second 9000 games took back the first run's plus). PC chunks (eight of 2000 games at the same clock, 5 December 6:15 pm to 6 December 2:01 am, each with 0 time losses, 0 illegal moves, 0 crashes): +2.35 +/- 2.84 after 16000, LLR +1.29. The two parts differ by 2.1, inside their combined margin of 3.9, so they are POOLED (pooling rule): 34000 games, +1.24 +/- 1.93, LLR -0.19, undecided. The ninth chunk (running at 2:50 am, 6 December) brings it to the cap of 36000; the tenth is taken out of the queue. No 2000 games can move LLR -0.19 to a bound, so the verdict at the cap is known: UNDECIDED, NOT MERGED, and by the rule set before the first game both changes are dropped (the routine of 6 December writes the final figure). FINAL AT THE CAP (pace routine, 6 December 7:15 am): the ninth chunk gave -2.4 +/- 8.2; PC, nine chunks: +1.81 +/- 2.69 after 18000 (0 time losses, 0 illegal moves, 0 crashes); GitHub: +0.25 +/- 2.64 after 18000; they differ by 1.6, inside their combined margin of 3.8, so pooled: 36000 games, +1.03 +/- 1.88, LLR -0.79, UNDECIDED at the cap. NOT MERGED; ending-scale and probcut are DROPPED by the rule set before the first game. The prediction (0 to +5, middle +2.5; 30% to pass) held as a range and was too high in its middle. Plainly: the two together are worth about +1 in self-play, give or take 2; the +3.8 of their two first looks was mostly luck, as the prediction warned. PC chunks at the same clock (2000 games each, queued 5 December, test id combo-1205, base base-1203) count toward the same cap of 36000 under the pooling rule: each part is logged separately, and they are pooled only if they agree within their error bars; the decision is read from the pooled games at each morning's routine. MERGE CONDITIONS, set before any game: a pass at 8+0.08 AND a pass at 40/10 ([0, 5], 6000 games a run, cap 24000; ending-scale's own extra condition from plan row 4), each with 0 crashes and 0 illegal moves; the 40/10 test starts only if the fast test passes. Then the routine may merge it (rule 5), followed by a re-tune (the three ending factors, the ProbCut margin, the pruning margins). If the fast test does not pass, both changes are dropped | - | NOT MERGED (undecided at its cap); rows 4 and 6 of the plan are closed |
| 2026-12-05 | lmr-ttcap (plan after 1.2, row 9; search): when the stored best move (the hash move) is a capture, the moves tried after it are searched differently: later QUIET moves one ply less deep (one more ply of late move reduction), later CAPTURES one ply deeper (one ply less reduction). SOURCE (rule of 3 December): Chess Programming Wiki, Late Move Reductions, section Heuristic Reductions ("reduce more when hash move is a capture"), https://www.chessprogramming.org/Late_Move_Reductions , read as prose (the page shows no code blocks; its Base Reduction section quotes other engines' reduction formulas in the running text, which were not used); written from that one sentence. The capture half is Trinity's own, from the count: COUNTED FIRST on main (bench positions, depth 13, nodes outside the main line that have a stored best move): after a stored quiet move, a late quiet move beats the best so far in 2.64% of its searches (327,332 searches) and a late capture in 2.92% (16,491); after a stored CAPTURE, a late quiet move in 1.97% (103,107) and a late capture in 9.31% (11,218). So after a stored capture the quiet moves matter a quarter less often and the other captures three times as often. Tree at depth 16: 7.9% smaller than main's (node counts resolve 3% to 5% at best) | Before any game: self-play -1 to +5, middle +1.5; 20% to pass [0, 5] (the plan said -2 to +4 and 15% for the quiet half alone; the count supports both halves). Skeptic: "beats the best so far" was counted on 44 positions at one depth; a full ply for a quarter's difference may be too much (22% of all late-move searches get it); the reduction table and its history term were tuned without this | STARTED 5 December: branch lmr-ttcap (97c9f52, bench 917993; unit tests and the 18 UCI checks pass), base base-1203 (= main's engine, bench 948275). GitHub, 8+0.08, [0, 5], 9000 games: SPRT #150 (run id 47535805946), started 7:22 am Pacific. RESULT after 9000 games (#150, finished 5 December 11:25 am Pacific): -0.19 +/- 3.73, LLR -1.07, undecided; inside the prediction (-1 to +5), near its bottom; 0 crashes, 0 illegal moves, 0 time losses. About zero: DROPPED by the method this first look was run under (Session, 5 December, 4 pm). The count was right about how often such moves matter and still a whole ply either way gains nothing. It was a FIRST LOOK under the method of 5 December (Plan after 1.2, "What the six tests taught"): passes if it passes; about zero or below, dropped; a clear plus that is undecided waits to be tested together with another such row. A search change: the routine may merge it if it passes with 0 crashes and 0 illegal moves (rule 5) | - | DROPPED. Row 9 of the plan is closed |
| 2026-12-06 | second-depth (Scout's candidate of 6 December, scout/2026-12-06-2.md; search): when the shortened search of a late move comes back above the target, the second search no longer always runs at full depth: one ply DEEPER when it came back above by more than 150 (hundredths of a pawn), one ply SHORT of full depth when it came back above by 20 or less after a reduction of three plies or more, full depth otherwise. SOURCE (rule of 3 December): Chess Programming Wiki, Late Move Reductions, section Re-searches (adjusting the re-search depth by the result of the reduced search), https://www.chessprogramming.org/Late_Move_Reductions , read as prose (sources/README.md); the page gives no mechanism, the two rules and their numbers are from Scout's counts on Trinity itself: COUNTED FIRST (Scout; main with counters only, 2,326 searches at 200,000 nodes a move): second searches take 26.7% of all nodes; 7.2% go to moves that came back above by 20 or less after a reduction of three or more, which the full search then overturns six times in ten; a search one ply shorter costs under half (3.3%) and agrees with the full one in 87% of those cases; moves that came back above by more than 150 cost 0.4% and are confirmed 94% of the time | Before any game: Scout: self-play -1 to +4, middle +1.5, one chance in five to pass alone. Session: 0 to +5, middle +2; 25% to pass [0, 5] within the cap (the shorter second search frees about 4% of the nodes; about 1% goes into the deeper one). Skeptic: nine candidates in a row gained less than their tree counts suggested; the wrong calls of the shorter search are few but not free (a fifth of its yeses the full search would refuse); the reduction table was tuned with today's second search | STARTED 6 December: branch second-depth (73df7b4, bench 918768; unit tests and the 18 UCI checks pass; builds with the tuner's feature), base base-1203 (= main's engine, bench 948275). GitHub, 8+0.08, [0, 5], 9000 games a run, cap 36000, set before any game; the test continues itself to the cap (workflow field "cap"), so the routine does not continue it by hand: SPRT #154 (run id 47671900529), started 6 December 8:15 am Pacific; its later runs take the next numbers. A search change: the routine may merge it if it passes with 0 crashes and 0 illegal moves (rule 5); undecided at the cap or failed: dropped RESULT at the cap (#154 to #157, the test continued itself; last run finished 7 December 8:30 am UTC): 36000 games, +1.37 +/- 1.86, LLR 0.21, UNDECIDED at the cap: DROPPED by its rule set before any game; inside both predictions (Scout -1 to +4, Session 0 to +5), a little under their middles; 0 crashes, 0 illegal moves, 0 time losses (check-in, 7 December). | - | If it passes: its two margins join the next SPSA re-tune |
| 2026-12-08 | ending-pawns (the endings fault, advisor's priority note of 7 December, step 2; evaluation code, no training): with 13 pieces or fewer the evaluation, as the search uses it, is multiplied by a factor read from a small table: by the pieces left (9 or fewer; 10 to 13), by the PAWNS OF THE SIDE THE SCORE FAVOURS (none, 1, 2, 3, 4 or more) and by the size of the plus (the factor rises from LOW for a tiny plus to HIGH at +4.00). Bishops of opposite colour with nothing but pawns have their own pair at any number of pieces. The table (LOW/HIGH in hundredths; measurements/2026-12-08-endings/table-a.json): 9 or fewer pieces: 15/50, 20/65, 25/75, 30/90, 35/95 for 0, 1, 2, 3, 4+ pawns; 10 to 13 pieces: 40/70, 50/80, 55/85, 55/90, 45/100; opposite bishops alone 10/55 (9 or fewer), 10/60 (10 to 13), 25/60 (more). SOURCES (rule of 3 December), all read as prose and logged in sources/README.md: Chess Programming Wiki, Material ("penalty for having no pawns, as it makes it more difficult to win the endgame"; "if one side has no pawns left, it needs the equivalent of +4 pawns more material to win"), https://www.chessprogramming.org/Material ; Draw Evaluation ("divide a score by a large constant ... when the side nominally ahead has the wrong piece combination"), https://www.chessprogramming.org/Draw_Evaluation ; Bishops of Opposite Colors ("scale down the material value when the pure bishop of opposite colors ending is encountered"), https://www.chessprogramming.org/Bishops_of_Opposite_Colors . Every number is from Trinity's own games: MEASURED FIRST (measurements/2026-12-08-endings): in 45,026 endings of 6 to 13 pieces from her calibration games a plus of +1.5 to +3.0 scored 67% against 76% for the same plus in the middlegame, 19 points too high with no pawn on the favoured side, 13 with one, 10 with two, 8 with three, 7 with more; opposite bishops alone 20. The table was fitted on every second position and checked on the others: the error falls from +4 to +10 points to between -0.4 and +1.9 in every group. It differs from Scout's ending-scale (dropped, about +1 in self-play) in using the stronger side's pawns and the opposite bishops, and in shrinking large pluses too when pawns are few | Before any code. (1) Positions: re-scored with the candidate's own search, the held-out endings should come out within about 3 points of their real results in every group of 400 positions or more (today 4 to 10 too high), and in the tournament games her mean score where she printed +3 to +6 should fall from +4.2 to about +2 (the referee, doubled as in the middlegame, says +1.8). (2) Self-play: -1 to +5, middle +2; 20% to pass [0, 5] within 36000 games. (3) Against the rated engines (one same-night calibration pair with main at 10+0.1): gap over main -3 to +8, middle +2, with about +/- 8 of noise, so only a large effect would show. Skeptic: ending-scale said this shape is worth about +1 in self-play, and ten candidates in a row have stayed under +2.5; a scaling only changes which endings she steers into, which decides a few games in a hundred; the factors were fitted on the scores of an unscaled search and applied here at the search's leaves; GitHub's games have no tablebases while CCRL's have, so the smallest endings count in the test and hardly at CCRL. PREDICTION (1) CHECKED BEFORE ANY GAME (8 December, 6:05 am; measurements/2026-12-08-endings, "Step 2" and candidate-check.txt): held-out endings, unseen half, the candidate's own search at 20,000 nodes: all 6 to 13 pieces +0.1 too high (main +6.0); a plus of +1.5 to +3.0 now scores 76.7% against a promise of 76.5% (main: 66.5% against 76%). By group (400 or more): within 1.8 in six of eight; no pawns +3.1 +/- 1.0 (at the line; main +9.6); opposite bishops alone with 9 or fewer +4.7 +/- 1.2 (MISSED; main +10.5). Tournament endings at 300,000 nodes, where she printed 3 to 6: main +3.75, candidate +2.29, referee +0.88 (held: about +2). So (1) holds in the main and misses in one small group; the table stays as logged (no re-fit after seeing the unseen half) | branch ending-pawns (59be74d), bench 957252 (main 948275), 24 tests and 18 of 18 UCI checks. #161 at 8+0.08, [0, 5], against base-1203: FAILED after 9000 games, -5.64 +/- 3.67 (LLR -5.04; 0 crashes, 0 illegal moves, 0 lost on time). Prediction (2) (-1 to +5, middle +2) was WRONG: below its range. 40/10 (#162, #163): -0.49 +/- 3.14 after 12000 (LLR -1.73), running to its cap of 24000 as a reading only (#164). The six PC chunks were taken out of the queue unplayed. NOT MERGED 40/10 at the cap (#166, finished 9 December 5:01 am UTC): 24000 games, -0.78 +/- 2.23, LLR -4.02: FAILED there too; 0 crashes, 0 illegal moves (check-in, 9 December). | Same-day pair at 10+0.1 on the PC, idle throughout (Trinity Away; 7:33 am to 1:29 pm, 8 December): ending-pawns about 3559, main about 3561; against the five opponents 54.86% and 55.18% of 5000 games each; by opponent -6, -1, -3, 0, -3: gap -3 +/- 8. Prediction (3) (-3 to +8, middle +2): at the bottom edge; no gain shows. 1.0.0 (rule 13) running since 1:30 pm | RESULT (8 December, 2:45 pm): the table makes her numbers honest (prediction (1)) and does not make her play better: fast self-play -5.6, slower self-play about 0, rated engines about -3 +/- 8, and Scout's referee check of her ending moves (scout/2026-12-08.md, finding 2: a third of the moves change, +0.02 +/- 0.11 game points per 100 positions) agrees. Why the fast test lost, measured (measurements/2026-12-08-endings/depth-check.txt): NOT from lost depth; with the table she reaches depth 14 with 20% fewer nodes at 6 to 9 pieces and 7% fewer at 10 to 13, because the shrunk scores are coarser (root scores within +/-0.10: 34% against 17% at 6 to 9 pieces; exactly 0: 5.3% against 0.6%) and coarse scores cut off more. The likely cost is that resolution: a small plus is multiplied by 0.15 to 0.55, so differences of a few hundredths of a pawn, which is how an ending is nursed forward, vanish (likely, not proven). Scout's correction for any second version: fit on positions with a fifty-move counter of 9 or less (the table shrinks fresh positions 12 to 16% too much). MERGE RULE, set before any game: the routine may merge it on a pass at 8+0.08 with 0 crashes and 0 illegal moves AND prediction (1) holding. Undecided at the cap with a plus and (1) holding: put to Ayman as a decision with all the numbers, because the purpose is the fault he named, not self-play points. A second test at 40/10 runs beside it as a second reading for that decision; it does not make a merge by itself. APPLIED TO THE CHECK (8 December, before any game): because (1) missed in one group, a pass is NOT merged by the routine; it goes to Ayman as a decision with the numbers |
| 2026-12-08 | ending-draws (the endings fault, advisor's note of 8 December, 3:15 pm, Ayman's yes; approach 1, NARROW scaling, which is also approach 2, the decision: a lower score for a drawish ending is what makes the search reluctant to trade into it; evaluation code, no training). Only three kinds of ending are scaled, every other ending is left exactly as it is: (a) bishops of opposite colour with nothing else but pawns; (b) the side the score favours has NO pawn; (c) that side has ONE pawn and is ahead by one to three points of pieces (a minor piece up, the exchange up, two minors for a rook). Same rule as ending-pawns (factor rises from LOW at a tiny plus to HIGH at +4.00), new numbers, fitted on FRESH positions only (fifty-move counter 9 or less: Scout's correction, scout/2026-12-08.md, finding 3), on every second one, checked on the others (measurements/2026-12-08-endings/table-narrow.json, narrow-fit.txt, table-narrow-check.txt; cloud/endings_narrow.py): 9 pieces or fewer: opposite bishops 10/75, no pawn 10/60, one pawn 20/75; 10 to 13 pieces: opposite bishops 10/80, one pawn 55/85 (no pawn with 10 to 13 pieces and opposite bishops above 13: too few positions, left alone). SOURCES (rule of 3 December; read as prose, logged in sources/README.md): Chess Programming Wiki, Draw Evaluation, Simple, Complex and One-sided Heuristics (pawnless minor-piece sets that cannot be won; "divide a score by a large constant ... when the side nominally ahead has the wrong piece combination"; "be consistent": the same when the weaker side has a pawn; stronger side with a pawn and a bishop against a minor piece "almost certainly drawn" in the named case), https://www.chessprogramming.org/Draw_Evaluation ; Material ("if one side has no pawns left, it needs the equivalent of +4 pawns more material to win"), https://www.chessprogramming.org/Material ; Bishops of Opposite Colors ("scale down ... when the pure bishop of opposite colors ending is encountered"), https://www.chessprogramming.org/Bishops_of_Opposite_Colors . Which kinds, and every number, are from Trinity's own games. MEASURED FIRST: where she shows +1.5 to +3.0 the middlegame scores 76%; these three kinds score 55%, 56% and 62% (opposite bishops, no pawn, one pawn with a piece lead), every other ending 66 to 69%; at +3.0 to +6.0: 78%, 72%, 81% against a promise of 91% (other endings 86 to 89%). They are 5,200 of the 28,000 ending positions with a visible plus. CHECKED FIRST, as the note asks, whether ending-pawns lost through the search's pruning margins: it did not (measurements/2026-12-08-endings/pruning-counts.txt: every score-keyed rule fires at nearly the same rate; she even needs 16% fewer nodes for the same depth at 6 to 9 pieces); what changed is the judgement itself | Before any code. (1) Positions, the candidate's own search at 20,000 nodes, unseen half: the three kinds come out within about 3 points of their results on fresh positions (main: +5 to +8) and within about 4 on all positions; every other ending stays where main has it (+5.3). (2) Game 69 (Mythos, the game that started this), at CCRL's search size (20 million nodes): she no longer plays 65...f4 (the last pawn for the bishop); for 62...Bc5 no forecast better than a coin. (3) Self-play: -1.5 to +1.5, middle 0; a pass of [0, 5] within 36000 games: about 1 in 30. The kinds are a fifth of the endings, and the whole table changed a third of her ending moves without the referee seeing them better or worse (Scout, finding 2), so no test of ours can show this candidate's gain; what a test can show is that it does no harm. Skeptic: ending-pawns, which holds these three kinds too, came out at -5.6 +/- 3.7 and -0.5 +/- 3.1 (together about -2.6 +/- 2.4) and -3 +/- 8 against the rated engines; if its loss came from these kinds (the strongest shrinking, so the most detail lost), this candidate inherits it; a table that says "drawish" also makes her avoid trades that win; Scout's count of how often she trades a won position into a drawn ending (due 9 December) may show the whole matter is too rare to matter. CHECKED BEFORE ANY GAME (8 December, 4:02 pm; measurements/2026-12-08-endings/draws-check.txt): (1) unseen half, the candidate's own search, fresh positions: opposite bishops with 9 or fewer +3.3 +/- 2.1 (main +8.3), no pawn +1.8 +/- 1.5 (+7.7), one pawn with a piece lead -0.1 +/- 0.9 (+6.7), opposite bishops with 10 to 13 -0.6 +/- 2.4 (+7.7), one pawn with 10 to 13 -0.9 +/- 2.5 (+5.0): HELD (one at the line). On all positions: +7.4, +4.7, +2.6, +3.1, +0.3: MISSED for opposite bishops with 9 or fewer (and a little over for no pawn): the long shuffles with a high fifty-move counter, which the table does not reach (Scout's finding 3). Every other ending: +4.9 (main +5.3), left alone as meant. (2) Game 69 at 20 million nodes: main plays 62...Bc5 and 65...f4 as in the game (+4.97, +4.59); the candidate plays 62...Bc5 and then 65...Ke4, not 65...f4 (+2.91, +2.80): HELD | branch ending-draws (1e010fa), bench 927032 (main 948275), 24 tests and 18 of 18 UCI checks; 8+0.08, [0, 5], against base-1203, cap 36000: #165, started 8 December, 4:03 pm; eight PC chunks queued (TestId enddraws), pooled with GitHub's games only under the pooling rule RESULT (check-in, 9 December): GitHub #165 FAILED after 9000 games, -5.02 +/- 3.69 (LLR -4.57; 0 crashes, 0 illegal moves, 0 lost on time). PC chunks 2026-12-08-10 to -17 (8 x 2000 games, all DONE, the first once stopped by PC use and played again): 16000 games, -1.93 +/- 2.74 (LLR -4.17, failed on their own). The two agree within their error bars, so pooled under the pooling rule: 25000 games, about -3.0 +/- 2.2. Prediction (3) (-1.5 to +1.5, middle 0) was WRONG: below its range; the no-harm reading it was meant to give is not met. NOT MERGED. DROPPED by its rule (pace routine, 9 December): it failed outright at 8+0.08. With ending-pawns (-5.64 +/- 3.67 at 8+0.08, -0.78 +/- 2.23 after 24000 at 40/10, FAILED at its cap, #166) both tables cost about 2 to 3 points in self-play; the three drawish kinds are in both, so the loss sits at least partly in them. A lower score for a drawish ending, inside the search, does not make her play better | - | RULE, set before any game: no merge by the routine. Dropped if the test at 8+0.08 fails outright or stands below -1.0 at its cap of 36000. If it stands at -1.0 or better at the cap with 0 crashes and 0 illegal moves, and (1) holds: put to Ayman as a decision with all the numbers ((2) and Scout's count beside them), and a same-night calibration pair with main is run before any merge as a safety reading. No calibration before that: its +/- 8 cannot show an effect this small |
| 2026-12-08 | print-endings (planned 8 December, BUILT 9 December once ending-draws (#165) was decided, as the advisor's note of 8 December, 5:16 pm, set; Ayman's yes of 5:16 pm to the Decision of 2:45 pm; ending-draws is not merged, so the printed table is ending-pawns' table A). The ending table is applied ONLY to the score Trinity prints (the `score cp` of her `info` lines, at every depth); the search, the hash table, the time use and every move stay exactly main's. Mate and tablebase scores are printed as they are. ONE TABLE, not two stacked: if ending-draws is merged, its three kinds are already honest inside the search and the printed table covers only the other endings (fitted then, on all positions, since a printed number is read at every counter); if ending-draws is not merged, the printed table is ending-pawns' table A (measurements/2026-12-08-endings/table-a.json). THE RAW SCORE STAYS AVAILABLE (the advisor's first term; my choice): a UCI option `RawScore`, off by default, so that CCRL's testers and any viewer see the honest number without setting anything; switched on, she prints the score she plays by, exactly as today. Our own test and calibration scripts will switch it on for Trinity, so our game files keep the number the ending fault was found with and our adjudication stays as it has been; that script change needs one Approve-Scripts from Ayman, and until then our game files carry the honest number. SOURCES: as for ending-pawns (Chess Programming Wiki: Material, Draw Evaluation, Bishops of Opposite Colors; links in that row); numbers from Trinity's own games | Before any code (restated before the code if ending-draws is merged, because the table then changes). (1) Moves: bench equal to main's (948275), and with RawScore on her whole output on 200 positions at a fixed depth is identical to main's, line for line. (2) Printed numbers: on the unseen half of the held-out endings the printed score is within about 2 points of the results in every group of 400 or more (as table-a-check.txt: -0.4 to +1.9; main +4 to +10.5); in the tournament endings where she printed 3 to 6 she would have shown about +2.9 instead of +4.2 (referee +0.9). (3) RESULTS (the advisor's second term): at 8+0.08 against base-1203 with our usual stopping rules (draw: both within 0.10 for 8 moves after move 40; win: both beyond 6.00 for 3 moves), bounds [-4, 1] ("no worse"): between -1 and +1; passes within 20000 games, 9 in 10. Counted beside it from the game logs: how many games ended by each stopping rule, for her and for base; forecast: fewer early wins by the 6.00 rule (she shows less than 6.00 longer, so she must play those wins out), a few more early draws, no change in points. Skeptic: every difference this test can show comes from when games are stopped, not from her play; CCRL's own stopping rules are not ours and are not known to us (to be read from CCRL's published testing conditions before a merge; nobody but Ayman contacts CCRL); a drawish position she would still have won can be stopped as a draw sooner when the opponent also shows about zero; not included: fading the printed number with the fifty-move counter (Scout, finding 3: game 69 showed +4.5 for 80 moves), which would be a second step with its own check. CHECKED BEFORE ANY GAME (9 December, 7:34 am; measurements/2026-12-08-endings/print-check.txt): (1) HELD: bench 948275, main's; with RawScore on, her whole output equals main's on 200 of 200 positions at depth 14 (clock fields apart); with it off, the same best move on 200 of 200 and nothing differs but the number after `score cp` (in 98 of the 100 endings, in none of the 100 middlegames). (2) HELD but for one group: her printed score on the unseen half is within 1.2 points of the results in every group of 400 or more except the stronger side without pawns at 9 pieces or fewer: +2.5 (main +9.6); tournament endings at 300,000 nodes where she printed 3 to 6: +2.38 (main +3.75, referee +0.88); with the table on the number printed in the game, +4.19 becomes +2.86. CCRL's stopping rules as far as we have them (ccrl/2026-11-21-tournament.md, the organiser's tournament conditions): no draw is declared before move 60 except by repetition or 5-piece tablebase, after that when both engines show under 0.20; a win when both agree. So with the honest number a drawish ending can be declared drawn there where today it is played to move 100 and beyond (one game ran 142 moves), which is what our own rule (both within 0.10 after move 40) tests more strictly. The rating-list testers' own settings are not known to us | branch print-endings (09fdcc6), bench 948275 (= main), 25 tests and 18 of 18 UCI checks; 8+0.08, [-4, 1], against base-1203, cap 36000: #167, started 9 December, 7:21 am; each result file now also says how the games ended (stopped early or played out; workflow change of 9 December); eight PC chunks queued (TestId printend; the PC's chunks give points only). SO FAR (9 December, 1:40 pm): #167 after 9000 games +1.35 +/- 3.61, LLR +1.56 of the 2.94 a pass needs, 0 lost on time, 0 crashes, 0 illegal moves; it continues by itself (#168). How its games ended: every one of the 4045 decisive games was stopped early on the scores, for her (2040) as for base (2005), none played out to mate; draws 2788 stopped early, 2167 played out. So the lower printed number has not kept her wins from being declared (my forecast of wins she would have to play out was wrong), and nothing in the points has moved. PC, six chunks done: 12000 games, -0.75 +/- 3.20. The two agree within their error bars; pooled 21000 games, +0.15 +/- 2.40. At 4:10 pm: GitHub (#167, #168) 18000 games, +1.16 +/- 2.56, LLR +2.83 of 2.94, still 0 lost on time, 0 crashes, 0 illegal moves; second run's games: she won 2081 stopped early and 1 played out, base 2056 and 1, draws 2674 and 2187; it continues (#170). PC, all eight chunks done: 16000 games, -1.43 +/- 2.76 (W 3678 / L 3744 / D 8578). Pooled 34000 games, -0.06 +/- 1.88. The Visiting Referee's verdict on #167 (ayman803/referee, verdicts/2026-12-09-trinity-honest-score.md): "sound with one issue": the evidence fits no harm and the merge can rest on it; the test measures how games are stopped early, not her play, so it says nothing about CCRL beyond those stopping rules AT THE CAP (check-in, 10 December): #170 and #172 continued it by itself; #172 (finished 10 December 7:35 am UTC) at the cap of 36000: +0.22 +/- 1.82, LLR 2.89 of the 2.94 a pass of [-4, 1] needs: UNDECIDED at the cap, 0.05 short; 0 lost on time, 0 crashes, 0 illegal moves. Prediction (3): points between -1 and +1: RIGHT (+0.22); a pass within 20000 games 9 in 10: WRONG (no pass by 36000). Pooled with the PC's 16000 (-1.43 +/- 2.76; the two agree within their error bars): 52000 games, -0.29 +/- 1.52 (counted by game pairs). What follows from an undecided end of a no-harm test is the routine's call, under the row's own rule. THE ROUTINE'S CALL (Session, 10 December, 7:05 am): NOT merged by the routine: the rule says a pass, and 2.89 is not 2.94; the cap is not raised after the fact. Put to Ayman (Decisions needed, 10 December). Checked for that decision, on the Visiting Referee's question whether CCRL's draw rule could turn her wins into draws when she prints less (verdicts/2026-12-09-trinity-ccrl-adjudication.md): her 82 saved CCRL games replayed under the recorded rule (no draw before move 60, then a draw when both show under 0.20) with her score replaced by the corrected one (cloud/ccrl_draw_rule.py; measurements/2026-12-08-endings/ccrl-draw-rule.txt): at every rule length tried (2 to 20 half-moves) 0 results change (no win and no loss becomes a draw) and 5 games end sooner as the draws they were (133 to 161 moves saved). Limit: with the scores as printed the recorded rule would have stopped 15 to 42 real games before they really ended, so the real rule is looser than our record of it. Filed for the referee: inbox/2026-12-10-trinity-honest-score-2.md. MERGED ON AYMAN'S DECISION, 10 December, 7:07 am ("yes to both" to "Shall I merge print-endings into Trinity?"; commit d3603df): no harm, -0.29 +/- 1.52 over 52,000 games; not a formal pass. Bench after the merge 948275. The referee's verdict on the final numbers, read after the merge: "sound". Our own matches now ask for RawScore (workflow at once; the six scripts with Ayman's next approval) | - | RULE, set before any code: merged by the routine on a pass of [-4, 1] with 0 crashes, 0 illegal moves and (1) holding; that merge is covered by Ayman's yes of 8 December (the Decision said "merged only on a pass"). A fail, or (1) not holding: not merged, reported. After a merge: the script change that switches RawScore on in our own tests and calibrations, as "Decision needed: one approval" |
| 2026-12-09 | tm-front (Scout's candidate of 9 December, scout/2026-12-09.md, section 1; advisor's note of 9 December, 9:57 am; Ayman: "add it"; time use, search untouched): in games without moves-to-go she plans each move as one twenty-fifth of her clock plus three quarters of the increment; the 25 becomes 20, one number in `setup_time` (and the same number in the time-use analysis tool, src/timeuse.rs, which mirrors the rule). She uses her clock sooner and adds none later. SOURCE (rule of 3 December): Chess Programming Wiki, Time Management, https://www.chessprogramming.org/Time_Management (read by Scout as prose, logged in sources/README.md): a twentieth of the clock plus half the increment as a basic rule that is "very competitive with advanced time management schemes"; programs in sudden death "estimate the game will last further 25..40 moves". The evidence is from her own games (Scout): in her 79 CCRL games she carries 40 to 100 seconds more than her opponents from move 16 to move 80 and leaves 12% of her time unused at the end (her opponents 8%); in 40 clocked games at 9+0.1 the scratch build spent 12%, 6%, 2% and 2% more on moves 1-15, 16-25, 26-35 and 36-45 and 8%, 10% and 4% less after, with no move started under 0.3 s | Scout's forecast, logged before any game: self-play -1 to +4, middle +2; about one chance in four to pass [0, 5]. The same against rated engines, too small for a calibration to show. Bench must equal main's (948275). No 40/10 test: with moves-to-go the changed line is not used. Skeptic (Scout's own): two merged changes already went this way (tm-control +6.76, tm-floor2 +4.11) and what was to be had may be taken (October's tm-plan added +0.71 +/- 3.40 on top); tm-nodefloor spent more and failed (-2.82); it takes about 9% from the moves after 45; her opponents' line is what engines of her strength do, not proof of what is best for her. The Session's addition: the line is also used in games with no increment at all (a twentieth of the clock a move there too); our tests do not cover that case | branch tm-front (6f8fc89), bench 948275 (= main), 19 tests and 18 of 18 UCI checks; tried by hand: with 8 s and 0.08 s a move she now thinks about 0.4 s where main thinks about 0.2 s, with a low clock and with moves-to-go as before; 8+0.08, [0, 5], against base-1203, cap 36000: #169, started 9 December, 1:40 pm; eight PC chunks queued behind print-endings' (TestId tmfront) AT THE CAP (check-in, 10 December): #171, #173 and #174 continued it by itself; #174 (finished 10 December 2:07 pm UTC) at the cap of 36000: +1.48 +/- 1.82, LLR 0.62: UNDECIDED at the cap; 0 lost on time, 0 crashes, 0 illegal moves. PC chunks 2026-12-09-09 to -16 (8 x 2000, all DONE; -11 stopped once by PC use at 5:20 pm and played again at 11:02 pm): 16000 games, +2.82 +/- 2.78. The two agree within their error bars; pooled 52000 games, +1.89 +/- 1.52 (counted by game pairs). Inside the prediction (-1 to +4, middle +2), almost at its middle; did not pass [0, 5]. THE ROUTINE'S CALL (Session, 10 December, 7:05 am): NOT merged by the routine (no pass), and not closed (no fail): the row's rule has no line for this end. All 52000 games together: W 12162 / L 11879 / D 27959, +1.89 +/- 1.52, LLR +2.61 of 2.94 for [0, 5] and +11.23 for [-4, 1]; 0 games lost on time on either machine. It is the case "Deciding small gains" described on 6 December: a real gain of about +2 cannot pass [0, 5] within a cap. Put to Ayman (Decisions needed, 10 December), with the Session's advice to merge. Filed for the referee: inbox/2026-12-10-trinity-tm-front.md. MERGED ON AYMAN'S DECISION, 10 December, 7:06 am ("yes to both" to "Shall I merge tm-front into Trinity?"; commit 85a6f3a): counted as about +2, UNCONFIRMED, and for INCREMENT GAMES ONLY (advisor's note of 7:15 am; the referee's verdict, read after the merge: "sound with one issue": it does nothing with a moves-to-go counter, which is how CCRL 40/15's own conditions describe its games; Graham's tournaments at 12 minutes + 8 seconds also reach that list; the mix is not known). Not a formal pass; the divisor 18 is not tried | - | RULE (advisor's note; rule 5): a time candidate: the routine may merge it on a pass of [0, 5] at 8+0.08 with 0 games lost on time, 0 crashes and 0 illegal moves. If it passes, 18 is a separate candidate later; if it fails, the divisor is closed. Cap 36000 games, continuing by itself |
| 2026-12-09 | tm-pieces (planned 9 December; BUILT 10 December on main with tm-front merged, in TWO FORMS, the second by the advisor's note of 10 December, 7:15 am; first held back by the advisor's note of 9 December, 4:10 pm, until tm-front was decided and the Visiting Referee's verdict on Scout's phase measurement was read; Scout's candidate, scout/2026-12-09-2.md, section 4; time use, search untouched): in games without moves-to-go the clock divisor follows the pieces on the board at the start of the search: 25 at 32 pieces, falling in a straight line to 12 at 14 pieces (`12 + 13 * (pieces - 14) / 18`); with 13 pieces or fewer, 25 as today. If tm-front is merged first the line starts at 20 instead of 25 (`12 + 8 * (pieces - 14) / 18`). SOURCE (rule of 3 December): Chess Programming Wiki, Time Management, https://www.chessprogramming.org/Time_Management (programs estimate how many moves the game will still last and divide the clock by it); the shape and the numbers are from her own games. MEASURED FIRST (Scout, fixed 40,000 nodes a move, one side given twice the nodes in one phase only, 500 pairs each): opening phase (26 pieces or more) +47.2 +/- 12.4, 4.1 a move; middle game (14 to 25) +78.8 +/- 10.7, 3.6 a move; endings (13 or fewer) +24.0 +/- 5.5, 1.2 a move; while an ending move gets more than half an early move's time. In 40 clocked games at 9+0.1 the rule spends x1.03, x1.15 and x0.87 of main's time in the three phases; lowest clock 0.28 s (main 0.6 to 0.85 s). BUILT (10 December): FORM A, games with an increment and no moves-to-go: as above on top of tm-front, the divisor 20 with all 32 pieces, down to 12 with 14, and 25 with 13 or fewer. FORM B, games with a moves-to-go counter (new; CCRL 40/15's own conditions say "repeating time control", and a clock change in one branch does nothing in the other): with 14 pieces or more the period's clock is divided over the moves expected before the ending, 20 + 4 x (pieces - 14) / 3 (20 with 14 pieces, 44 with 32: the means of her 82 CCRL games), when that is fewer than the moves to the next control; with 13 or fewer nothing changes, and the first 40-move period is untouched by construction. Measured first (measurements/2026-12-10-clock): the ending begins at a middle value of move 43; at move 41, where the second period's time arrives, 16 pieces are on (middle value) and that time is then spread evenly over 40 moves, most of them ending moves. In 40 clocked games at 40/10 against main: own moves 41 to 50 x1.18 of main's time, 61 to 80 x0.91, the first 40 unchanged; lowest clock 0.12 s (main 0.08 s); one game lost on time by the candidate at the end of the first period, where its rule is main's (11 pieces, 2 moves to the control, 0.36 s left, a 0.13 s overrun on a busy cloud machine). Further source for form B: the same Wiki page, Cyclic Time Controls ("some time should be saved in order to have a buffer in case later moves warrant longer thinking times") | Scout's forecast, logged before any code: self-play +1 to +9, middle +4; about 40% to pass [0, 5]. Scout's own check, kept by the advisor: if #169 ends near 0, this forecast is halved before the test. (10 December: #169 ended at +1.48, with the PC +1.89, on Scout's middle for tm-front, so Scout keeps this forecast: scout/2026-12-10.md. The referee's three verdicts on the phase measurement are read; the last, on the checks it asked for: "sound", nothing needed before this test, any game lost on time is a stop. Which form is built depends on Ayman's answer about tm-front: on top of it the line runs from 20 to 12, without it from 25 to 12.) Bench must equal main's. Skeptic (Scout's): the worths are from 40,000 nodes a move, not the test clock; tm-hump also gave the middle game more and failed (-3.71); the lowest clock falls from about 0.6 s to about 0.3 s, which is where games are lost on time on busy machines (if the test shows even one, the cure is 14 or 16 instead of 12 at 14 pieces); each clock table is 40 games. The advisor's: two clock changes passed separately against the same base were never tested together, hence one at a time FORM B, the Session's forecast, logged before any game: at 40/10 -1 to +3, middle +1 (by Scout's sum, scaled as tm-front's result scaled it: about 18% more time on ten moves of which fewer than half are still middle-game moves, paid by 9% less on ending moves). That is below what [0, 5] can show, so form B is tested as "no worse", bounds [-4, 1]: its job is that the clock rule holds in both kinds of game; its gain, if any, rests on form A's test and on Scout's phase measurement. In our 40/10 games the first control comes at about move 47, not 40 (the match program counts 40 moves from the book position), so the form reaches fewer games there than at CCRL. Skeptic: the line for the moves before the ending is from 82 games and uses means where the middle values are lower; a form this mild may do nothing measurable either way; if form A fails, the principle is not shown and form B has no case | branch tm-pieces (fd23bd3 form A, ee7fd35 form B), bench 948275 (= main), 27 tests and 18 of 18 UCI checks; against base-1210 (main's engine with tm-front and print-endings): TEST A at 8+0.08, [0, 5], cap 36000: #175, started 10 December, 7:34 am; TEST B at 40/10, [-4, 1], cap 24000: #176, started 7:34 am; both stop for a look when a game is lost on time; eight PC chunks at 8+0.08 (TestId tmpieces) RESULT (check-in, 11 December; both tests continued themselves): TEST A, 8+0.08 [0, 5]: #182 (finished 11 December 8:21 am UTC) FAILED at its cap, 36000 games, +0.21 +/- 1.84, LLR -3.11. PC chunks 2026-12-10-01 to -17 (16 x 2000, all DONE, none disturbed; -01 to -08 under approved commit c39f035aff, -10 to -17 under 6f25f3e9d5): 32000 games, -0.72 +/- 1.95 (LLR -5.16). The two agree; pooled 68000 games, -0.22 +/- 1.34 (by game pairs). Scout's forecast (+1 to +9, middle +4, 40% to pass): WRONG, below its range. TEST B, 40/10 [-4, 1]: #181 (finished 6:31 am UTC) PASSED at 24000 games, +0.83 +/- 2.21, LLR 3.12: inside the Session's forecast (-1 to +3, middle +1). 0 games lost on time, 0 crashes, 0 illegal moves in all of them. By the row's own skeptic, form B has no case once form A fails; what follows is the routine's call. NOT MERGED. CLOSED, BOTH FORMS (Session, 11 December, 7:01 am), by the rule set before any game ("A fails: closed, both forms"). All of form A's games: W 15647 / L 15691 / D 36662, 68000, -0.22 +/- 1.34. What it says: moving time from the ending to the middle game by the pieces on the board gains nothing at this clock, although a doubling of search is worth three times as much per move there at fixed nodes (Scout's phase measurement, which stands as a measurement); the 12 to 15% it moved is too little, or her own time rule already spends where it counts (it gives unstable positions up to three times the plan). Form B's pass shows no harm at 40/10 and no gain that could be seen. Filed for the referee: inbox/2026-12-11-trinity-tm-pieces-closed.md; fact sheet updated. The divisor is closed with it: 18 (after tm-front's 20) is not tried | - | RULE, set before any game (10 December): a time candidate (rule 5). The routine merges it on a pass of TEST A ([0, 5] at 8+0.08) together with a pass of TEST B ([-4, 1] at 40/10), with 0 games lost on time, 0 crashes and 0 illegal moves in both. A passes and B fails: form A alone is merged (commit fd23bd3; in increment games it is the engine that was tested). A fails: closed, both forms. A undecided at its cap: put to Ayman with the numbers, as tm-front was. Any game lost on time stops the test for a look before anything else (Scout, the referee) |
| 2026-12-11 | rep-history (Scout's candidate of 11 December, scout/2026-12-11.md, section 2, from the advisor's question about CCRL game 178; search, a correction): today she scores a position as a draw as soon as it has been on the board once before, also when that was earlier in the game and not in the line she is searching. So a move that steps back into a seen position gets 0.00 at once, with no search behind it, although the opponent is free to play something else. The change, in `is_repetition`: a position met again inside the line being searched is a draw at once, as today; a position that was on the board before the search began counts only when it has been there twice already (the next time is the real threefold). SOURCE (rule of 3 December): Chess Programming Wiki, Repetitions, section "Assigning Draw Score", https://www.chessprogramming.org/Repetitions (read by Scout as prose, logged in sources/README.md): most programs score the first repetition as a draw wherever the first occurrence was; others treat a cycle inside the search as a draw but allow one repetition when the first occurrence is in the game before the root. MEASURED FIRST (Scout, her 86 saved CCRL games, the referee at 1 million nodes): she stepped back into a seen position 98 times and printed 0.00 or 0.01 every time, 13 times (in 5 games, 7 of them in game 178) while the referee had her worse by 0.50 or more; her opponents never. She spends 29.4 seconds on such a move against 17.4 on her move before: near 1% of all her time. Her moves lose nothing by it as far as the referee sees. Scout's scratch build against main at 40,000 nodes a move, 600 pairs: W 244 / L 241 / D 715, +0.9 +/- 9.0 | Scout's forecast, logged before any game: self-play -1 to +2, middle +0.5; about 70% to pass [-4, 1]; it would not pass [0, 5]. The same against rated engines. Bench must equal main's (948275: the bench has no game history). What it buys is small and certain: no more false draw scores of this kind, about 1% of her clock back, and a real line when the opponent does not repeat. The Session's check before any game: game 178's six moves at 3 million nodes with the game's moves as history: main shows +0.01 on a one-move line, the corrected build should show about -1.0 to -1.6 (Scout's table). Skeptic (Scout's): the Wiki calls the present rule the common one; real repetitions are seen two plies later, which is more work in long shuffles; the referee sees no cost in her moves, so a gain can only come from the clock. CHECKED BEFORE ANY GAME (11 December, 7:13 am; measurements/2026-12-11-rep-history/game-178.txt): the six moves of game 178 at 3 million nodes, Hash 256, the game's moves as history: main shows +0.01 (once -0.01) on a one-move line at "depth" 34 to 43; the candidate shows -0.98, -1.04, -1.58, -1.32, -1.65 and -1.18 on lines of 19 to 33 moves at depth 17 to 19, and plays the same six moves: HELD, as in Scout's table | branch rep-history (325c9d4), bench 948275 (= main), one unit test, 26 tests and 18 of 18 UCI checks; 8+0.08, [-4, 1], against base-1210, cap 36000: #183, started 11 December, 7:14 am; eight PC chunks queued behind today's two calibrations (TestId rephistory). RESULT: PASSED. #183 and #184 together: W 4207 / L 4121 / D 9672, 18000 games, +1.66 +/- 2.60, LLR +3.53 (a pass needs 2.94); 0 lost on time, 0 crashes, 0 illegal moves. Scout's forecast (-1 to +2, middle +0.5; 70% to pass): RIGHT, at the top of its range. MERGED by its rule (Session, 11 December, 4:40 pm; commit 40865c5, "Merge rep-history (SPRT #184 passed, ...)"); bench 948275 after the merge, 26 tests, 18 of 18 UCI checks; main's engine is pinned as base-1211. The referee's verdict on Scout's measurement behind it, read before the merge: "sound with one issue"; "if it passes, the fix costs nothing and corrects a misleading printed score, so it's reasonable to merge". The PC's chunks were taken out of the queue unplayed (the first was stopped after 23 minutes by PC use). Filed: inbox/2026-12-11-trinity-rep-history.md | - | RULE, set before any game: a search candidate tested as "no worse": merged by the routine on a pass of [-4, 1] at 8+0.08 with 0 crashes, 0 illegal moves and 0 games lost on time (rule 5; these are its planned bounds). Undecided at its cap of 36000: put to Ayman with the numbers. A fail: closed |
| 2026-12-15 | net-wide-main (network; Ayman, 15 December: "Test wide network", on Scout's positive check of scout/2026-12-15.md): today's engine (base-1211) with the 2048-neuron network trained on 4 December as the teacher (trinity-results nets/net-teacher2048-20261204-1819.nnue), in place of main's 1024 network. One engine change besides the network file: the size is chosen from the file at build time. No training. SOURCE of the idea that a larger network may lose at short test clocks and gain at long ones: Chess Programming Wiki, NNUE, "Multiple Layers" (https://www.chessprogramming.org/NNUE; read by Scout as prose). Evidence so far, self-play at fixed nodes with the wide network at 70% of the nodes, October's search in both (Scout): -48.4, -30.2, -4.8, -2.6 and +10.4 +/- 11.0 at 20,000 to 5,000,000 nodes a move | Logged before any game. THE GATE (head to head against main at 40/300 on the PC, 200 pairs): Session +6, between -10 and +22: about 55% to reach the +5 the gate needs (40% to reach +10; the row was first written with +10, Scout's figure, see the rule); Scout +15, between 0 and +30. Why the Session is lower than Scout: the two largest sizes Scout played average +3.9 +/- 8.8, the +13 to +24 comes from a line drawn beyond them; with 14 games at once on the PC the wide network may run below 70% of main's speed (twice the weights in memory), and a tenth less speed costs about 8 at this clock; and today's search is not October's. Speed on the PC, one engine at a time: 62% to 72% of main's. Bench must be 910983 on the PC as here. AGAINST THE RATED ENGINES (only if the gate passes): about half the gate's figure; the Session gives it 1 chance in 5 of clearing the review's line (+10, margin clear of zero; review on 11 January or when this round of tests ends), Scout first 1 in 3, then 1 in 5 after the referee's verdict STEP 2 FORECAST (Session, 17 December, 7:20 am, logged before the first pair; the gate's number is known): true gain against the five rated engines at 40/300 about +3, between -6 and +12 (the gate and the forecast together put the head-to-head gain at about +6, between -5 and +17; against other engines about half of it). Measured after eight pairs: +3, between -11 and +17. About 1 chance in 9 of clearing the review's line (Scout: 1 in 7); about 1 chance in 3 that the look after four pairs ends it. Each run of the wide build about 3540 to 3595, each run of main 3540 to 3590 (her nine runs so far: 3557 to 3575); 0 crashes, 0 illegal moves, 0 games lost on time by either build | branch net-wide-main (e089c11): bench 910983 (with main's own network in the same code 948275, unchanged), 26 tests, 18 of 18 UCI checks, runs on 4 threads with 1024 MB. GATE: ten chunks of 40 games on the PC (2026-12-15-31 to -40, sprt.ps1 chunk mode, -TC 40/300 -Hash 256, TestId wide300), queued 15 December GATE SO FAR (check-in, 16 December, 6 of 10 chunks, 2026-12-15-31 to -36, 10:59 pm to 6:05 am, PC idle, 58 to 81 minutes each): 240 games (120 pairs), W 58 / L 50 / D 132, +11.6 +/- 21.9 by pairs (pairs [0, 26, 60, 34, 0]); 0 lost on time, 0 crashes, 0 illegal moves. Not a result yet: four chunks (160 games) remain; read at 400 games against the gate of +5. UPDATE (check-in, 17 December): chunks -37, -39 and -40 DONE (16 December, 5:13 to 10:07 pm, Trinity Away then 9 pm). Chunk -38 (6:18 to 7:31 pm) played all 40 games (W 13 / L 10 / D 17, pairs [0, 2, 13, 5, 0], +26.1 +/- 44.1 in its own log) but its result file was never published: the runner's pull of trinity-results failed ('Connection was reset'), so the job is logged FAILED and the chunk is missing from sprt/wide300/. Published so far, 9 chunks: 360 games, W 87 / L 81 / D 192, +5.8 +/- 17.7 (pairs [0, 41, 92, 47, 0]); 0 lost on time, 0 crashes, 0 illegal moves. With chunk -38's games from its log: 400 games, about +7.8 +/- 16.6. Whether -38 counts from its log or is played again is the Session's call (the check-in does not re-queue a FAILED job unless its cause is fixed in the approved scripts; this one was a network reset, not a script fault). GATE RESULT (Session, 17 December, 7:20 am; read once, at 400 games, as the rule says): W 100 / L 91 / D 209 for the wide build, 400 games (200 pairs), 51.12%, +7.8; margin 16.6 either way by pairs (pairs [0, 43, 105, 52, 0]), 23.6 by games; 0 games lost on time, 0 illegal moves, 0 crashes in the nine published chunks (each file says so), and none among the 35 game endings the lost chunk's saved output shows (all ended by adjudication). THE GATE IS PASSED BY ITS RULE (+5 or better), narrowly, and the margin still covers zero: a pass means 'worth the next test', not 'stronger'. Forecasts: Session +6 (-10 to +22), and +4.6 once the speed was known: right; Scout +15 (0 to +30): inside its range, low in it. CHUNK 2026-12-15-38 IS COUNTED (the Session's call; Scout advises the same): it was played in full under the same job line and approved commit as the other nine, and the match program's own final summary is in the runner's saved output (runner/output/2026-12-15-38.txt: 'Games: 40, Wins: 13, Losses: 10, Draws: 17', pairs [0, 2, 13, 5, 0], 'Finished match'); only the upload failed. What that saved output does NOT hold, said plainly: it is the last 81 lines, so 35 of the 40 game lines and not the two bench lines printed at the start (Scout's condition asked for all 40 and both benches). The same branch heads built 910983 and 948275 in the chunk before it (5:13 pm) and the chunk after it (7:32 pm). Not replayed: a replay ordered after its result is known would be choosing games. Without it the nine published chunks give W 87 / L 81 / D 192, 360 games, +5.8, margin 17.7 by pairs (pairs [0, 41, 92, 47, 0]), 24.6 by games: the gate passes on either count STEP 2, PAIR 1 (check-in, 18 December; same evening and night, PC idle, approved commit 9498fa2e6e; 40/300, 1 thread, 256 MB, 160 games each against the five rated engines): wide build (2026-12-17-02, 4:52 to 8:27 pm, after a 3:45 pm stop by PC use) about 3560 +/- 21, W 29 / L 12 / D 119 (akimbo 11/2/19, Patricia 10/1/21, Bread 4/1/27, Prune 4/2/26, Hobbes 0/6/26); main (2026-12-17-04, 8:28 pm to 0:58 am) about 3531 +/- 18, W 19 / L 12 / D 129 (9/0/23, 3/3/26, 6/0/26, 1/2/29, 0/7/25). Pair 1 gap: +29, about +/- 28 for one pair. 0 games lost on time in either. One pair of eight; not read before four (closed if below 0 then), judged after eight against +10 with the margin clear of zero. Forecast for the eight (+3): one pair says nothing yet; main's 3531 is its lowest of eleven runs at this clock (3556 to 3575 before), so much of this pair's gap is main's side. PAIR 2 (check-in, 19 December; PC idle, approved commit 4bedb6afc8 for both): main (2026-12-18-01, restarted 4:55 pm after a 3:23 pm stop by PC use, DONE 9:11 pm) about 3558 +/- 16, W 25 / L 10 / D 125 (akimbo 7/2/23, Patricia 7/1/24, Bread 9/0/23, Prune 2/1/29, Hobbes 0/6/26); wide build (2026-12-17-03, 9:12 pm to 1:52 am) about 3573 +/- 24, W 32 / L 8 / D 120 (10/0/22, 13/1/18, 5/2/25, 4/1/27, 0/4/28). Pair 2 gap +15. Two pairs: +29 and +15, mean +22; wide build 64.4% (206 of 320), main 58.4% (187 of 320) over the two nights. 0 games lost on time. Not read before four pairs. PAIR 3 (check-in, 20 December; PC idle, approved commit 72b0a47d6d): wide build (2026-12-19-01, 4:06 to 7:55 pm) about 3560 +/- 15, W 27 / L 8 / D 125 (akimbo 13/0/19, Patricia 8/1/23, Bread 5/0/27, Prune 1/0/31, Hobbes 0/7/25); main (2026-12-19-02, 7:55 pm to 0:27 am) about 3568 +/- 22, W 29 / L 10 / D 121 (9/0/23, 9/0/23, 6/1/25, 5/2/25, 0/7/25). Pair 3 gap -8. Three pairs: +29, +15, -8, mean +12; over the three nights wide W 88 / L 28 / D 364 of 480, main W 73 / L 32 / D 375 of 480. 0 games lost on time. The look after four pairs comes after pair 4. PAIR 4 (check-in, 21 December; PC idle, Trinity Away, approved commit 72b0a47d6d): main (2026-12-20-01, 5:27 to 9:59 pm) about 3552 +/- 21, W 27 / L 12 / D 121 (akimbo 9/0/23, Patricia 8/1/23, Bread 9/0/23, Prune 1/2/29, Hobbes 0/9/23); wide build (2026-12-20-02, 9:59 pm to 2:46 am) about 3546 +/- 18, W 19 / L 12 / D 129 (7/0/25, 7/2/23, 4/0/28, 1/1/30, 0/9/23). Pair 4 gap -6. FOUR PAIRS: +29, +15, -8, -6, mean +7.5; four nights together, 640 games each: wide W 107 / L 40 / D 493 (55.2%), main W 100 / L 44 / D 496 (54.4%). 0 games lost on time. The look after four pairs (closed if below 0) is due now; the check-in records the numbers and leaves the reading to the Session. PAIR 5 (check-in, 22 December; PC idle, Trinity Away, approved commit 72b0a47d6d): wide build (2026-12-21-03, restarted 7:29 pm after a 5:20 pm stop by PC use, DONE 0:06 am) about 3560 +/- 20, W 28 / L 12 / D 120 (akimbo 11/2/19, Patricia 11/0/21, Bread 5/0/27, Prune 1/2/29, Hobbes 0/8/24); main (2026-12-21-02, 0:07 to 4:15 am) about 3544 +/- 21, W 24 / L 16 / D 120 (11/0/21, 9/2/21, 2/2/28, 2/3/27, 0/9/23). Pair 5 gap +16. Five pairs: +29, +15, -8, -6, +16, mean +9.2; five nights together, 800 games each: wide W 135 / L 52 / D 613 (55.2%), main W 124 / L 60 / D 616 (54.0%). 0 games lost on time. (The wide build's unpaired morning run of 21 December, about 3568, is not counted, as decided at 8:42 am.) PAIR 6 (check-in, 23 December; PC idle, Trinity Away, approved commit 72b0a47d6d; main first, marked with-next): main (2026-12-22-01, 6:13 to 10:08 pm) about 3556 +/- 16, W 27 / L 11 / D 122 (akimbo 10/0/22, Patricia 10/0/22, Bread 5/1/26, Prune 2/1/29, Hobbes 0/9/23); wide build (2026-12-22-02, 10:08 pm to 2:24 am) about 3562 +/- 19, W 32 / L 14 / D 114 (10/0/22, 15/2/15, 5/1/26, 1/1/30, 1/10/21). Pair 6 gap +6. Six pairs: +29, +15, -8, -6, +16, +6, mean +8.7; six nights together, 960 games each: wide W 167 / L 66 / D 727 (55.3%), main W 151 / L 71 / D 738 (54.2%). 0 games lost on time. PAIR 7 (check-in, 24 December; PC idle, approved commit a5d697a4df; the second half against base-1222, the pinned main of before the bundle's merge, bench 948275): wide build (2026-12-23-01, 5:27 to 9:46 pm) about 3563 +/- 16, W 27 / L 6 / D 127 (akimbo 11/0/21, Patricia 5/1/26, Bread 10/0/22, Prune 1/0/31, Hobbes 0/5/27); base-1222 (2026-12-23-02, 9:47 pm to 2:07 am) about 3553 +/- 26, W 28 / L 16 / D 116 (10/0/22, 8/1/23, 7/2/23, 3/3/26, 0/10/22). Pair 7 gap +10. Seven pairs: +29, +15, -8, -6, +16, +6, +10, mean +8.9; seven nights together, 1120 games each: wide W 194 / L 72 / D 854 (55.4%), main (old main) W 179 / L 87 / D 854 (54.1%). 0 games lost on time. PAIR 8 (check-in, 25 December; PC idle, approved commit 054691bac2): base-1222 (2026-12-24-04, 3:56 to 8:22 pm) about 3559 +/- 19, W 24 / L 13 / D 123 (akimbo 7/1/24, Patricia 7/1/24, Bread 4/0/28, Prune 4/1/27, Hobbes 2/10/20); wide build (2026-12-24-05, 8:23 pm to 0:38 am) about 3547 +/- 22, W 29 / L 15 / D 116 (13/1/18, 10/0/22, 3/1/28, 2/2/28, 1/11/20). Pair 8 gap -12. Eight pairs: +29, +15, -8, -6, +16, +6, +10, -12, mean +6.3; eight nights together, 1280 games each: wide W 223 / L 87 / D 970 (54.8%), base-1222 W 203 / L 100 / D 977 (54.4%). 0 games lost on time. PAIR 9 (check-in, 26 December; PC idle, Trinity Away, approved commit 054691bac2; wide first, marked with-next): wide build (2026-12-25-03, 6:21 to 10:19 pm) about 3555 +/- 18, W 25 / L 8 / D 127 (akimbo 11/0/21, Patricia 10/1/21, Bread 2/0/30, Prune 2/2/28, Hobbes 0/5/27); base-1222 (2026-12-25-04, 10:19 pm to 2:50 am) about 3539 +/- 19, W 22 / L 17 / D 121 (10/0/22, 6/1/25, 3/1/28, 3/4/25, 0/11/21). Pair 9 gap +16. Nine pairs: +29, +15, -8, -6, +16, +6, +10, -12, +16, mean +7.3; nine nights together, 1440 games each: wide W 248 / L 95 / D 1097 (55.3%), base-1222 W 225 / L 117 / D 1098 (54.4%). 0 games lost on time. One pair left. PAIR 10, THE LAST (check-in, 27 December; PC idle, approved commit c8fa585451; base-1222 first, marked with-next): base-1222 (2026-12-26-01, 4:56 to 9:03 pm) about 3550 +/- 25, W 27 / L 21 / D 112 (akimbo 9/2/21, Patricia 9/1/22, Bread 7/1/24, Prune 2/5/25, Hobbes 0/12/20); wide build (2026-12-26-02, 9:04 pm to 1:30 am) about 3558 +/- 20, W 24 / L 13 / D 123 (6/1/25, 10/1/21, 6/1/25, 2/0/30, 0/10/22). Pair 10 gap +8 (plain average of the five opponents: +24.0 against +12.4, gap +11.6). No game lost on time reported. FINAL READING, TEN PAIRS (check-in's count; unofficial in the referee's sense until the Session or the referee confirms it): by the script's estimates +29, +15, -8, -6, +16, +6, +10, -12, +16, +8, MEAN +7.4 (scatter 12.8 a pair). Game by game on the total scores, the deciding margin of 21 December: ten nights together, 1600 games each: wide W 272 / L 108 / D 1220 (55.13%), base W 252 / L 138 / D 1210 (53.56%): +10.9 +/- 11.7 (forecast for this margin on 21 December: about 11.3). AGAINST THE LINE (+10 or more with the margin clear of zero, by the script's mean and the plain mean alike): NOT MET. The script's mean (+7.4) is under +10, and the game-by-game reading's low end (-0.8) is not clear of zero. By the rule of 17 December this closes the wide network as a playing network; the record of the close and the referee's item are the Session's. FORECAST of 17 December (+3, between -6 and +12; about 1 chance in 9 of clearing the line): RIGHT, inside its range and above its middle; each run inside its forecast range (wide 3558 in 3540 to 3595, base-1222 3550 in 3540 to 3590). As a skeptic: +7 to +11 is a real lean upward, not nothing; it is simply not clear of zero at this size. | step 2 started 17 December (same-night pairs against the five rated engines at 40/300). PAIR 1 (17 December, one sitting, PC idle, Trinity Away; approved commit 9498fa2e6e for both): wide build 4:52 to 8:27 pm, about 3560 +/- 21 (W 29 / L 12 / D 119 of 160); main 8:28 pm to 0:58 am, about 3531 +/- 18 (W 19 / L 12 / D 129 of 160); difference +29, margin 28; no game lost on time, by either build. NOT READ: one pair of eight, and this one flatters the wide build: main's run is her lowest of eleven at this clock (the others 3556 to 3575) and below the Session's forecast for a run of main (3540 to 3590: wrong by 9); the wide build's run is inside its forecast (3540 to 3595). The same morning's run of main (2026-12-17-01, about 3556) is not part of a pair (Runner check-ins, 17 December, 4:44 pm) PAIR 2 (18 December, one sitting, PC idle, Trinity Away; approved commit 4bedb6afc8 for both): main 4:55 to 9:11 pm, about 3558 +/- 16 (W 25 / L 10 / D 125 of 160); wide build 9:12 pm to 1:52 am, about 3573 +/- 24 (W 32 / L 8 / D 120 of 160); difference +15, margin 29; no game lost on time. Both runs inside their forecasts. TWO PAIRS, NOT READ: +29 and +15, mean +22, margin 20 (from the printed margins). HOW THE NUMBER IS MADE (answer to the referee's verdict of 18 December on pair 1, which recomputed +22 for that pair, not +29): each result file's estimate is the script's own, as for every calibration since October: opponent's rating plus the Elo difference against it, averaged over the five opponents with each one weighted by its margin (one over the margin squared). On 17 December main's draw-heavy 16 of 32 against Patricia had the smallest margin (30) and so the largest weight, which pulled that run to 3531; the plain average of the same five figures is 3543 for main and 3566 for the wide build, +22, the referee's figure. By the plain average pair 2 is 3561 and 3582, +21. So far the two ways agree on the mean: +22 weighted, +22 plain PAIR 3 (19 December, one sitting, PC idle, Trinity Away; approved commit 72b0a47d6d for both): wide build 4:06 to 7:55 pm, about 3560 +/- 15 (W 27 / L 8 / D 125 of 160); main 7:55 pm to 0:27 am, about 3568 +/- 22 (W 29 / L 10 / D 121 of 160); difference -8, margin 27; by the plain average 3571 and 3570, +1; no game lost on time. Both runs inside their forecasts. The wide build's result file was not published (the upload met 'Connection was reset', as one gate chunk did on 16 December); its whole result block, bench line included, is in the runner's saved output (trinity-results runner/output/2026-12-19-01.txt) and is taken from there. THREE PAIRS, NOT READ: +29, +15, -8, mean +12, margin 16; by the plain average +22, +21, +1, mean +15. All games so far: wide build W 88 / L 28 / D 364 of 480 (56.3%), main W 73 / L 32 / D 375 of 480 (54.3%). By opponent (96 games each; wide build then main): akimbo 66.7% and 62.0%, Patricia 64.6% and 57.8%, Bread 55.7% and 60.4%, Prune 53.1% and 51.6%, Hobbes 41.1% and 39.6% (the referee's note of 19 December: most of the difference is against the two lowest-rated) PAIR 4 (20 December, one sitting, PC idle, Trinity Away; approved commit 72b0a47d6d for both): main 5:27 to 9:59 pm, about 3552 +/- 21 (W 27 / L 12 / D 121 of 160); wide build 9:59 pm to 2:46 am, about 3546 +/- 18 (W 19 / L 12 / D 129 of 160); difference -6; by the plain average 3561 and 3543, -18; no game lost on time. Both runs inside their forecasts. THE LOOK AFTER FOUR PAIRS (Session, 21 December, 7:14 am; the one look the rule allows): +29, +15, -8, -6, mean +7.5; by the plain average +22, +21, +1, -18, mean +6.6. Neither is below 0, so by the rule written before any game THE TEST CARRIES ON; that is all the look says, no success is declared. Said plainly: the first two pairs went to the wide build and the last two to main; on all games so far the wide build has W 107 / L 40 / D 493 of 640 (55.2%) and main W 100 / L 44 / D 496 of 640 (54.4%), +6.0 with 17.9 either way counted game by game. By opponent (128 games each; wide build then main): akimbo 65.2% and 62.5%, Patricia 62.9% and 58.6%, Bread 55.9% and 61.3%, Prune 52.3% and 50.8%, Hobbes 39.8% and 38.7%. FORECAST BROUGHT UP TO DATE before pair 5: true gain about +4 (between -4 and +12); about 1 chance in 9 of clearing the review's line under the margin fixed today (Scout: 1 in 8) PAIR 5 (21 to 22 December, one sitting, PC idle, Trinity Away from about 7:22 pm; approved commit 72b0a47d6d for both): wide build 7:29 pm to 0:06 am, about 3560 +/- 20 (W 28 / L 12 / D 120 of 160); main 0:07 to 4:15 am, about 3544 +/- 21 (W 24 / L 16 / D 120 of 160); difference +16; by the plain average 3564 and 3546, +18; no game lost on time. Both runs inside their forecasts. FIVE PAIRS, NOT READ: +29, +15, -8, -6, +16, mean +9.2; by the plain average +22, +21, +1, -18, +18, mean +8.8. All games: wide build W 135 / L 52 / D 613 of 800 (55.19%), main W 124 / L 60 / D 616 of 800 (54.00%), +8.3 with 16.2 either way game by game. Five pairs remain. A pass needs all ten at about +11.5 or more, that is about +14 on average from pairs 6 to 10; as it stands it would not pass. Not counted, as recorded on the day: the wide build's two runs of 21 December by day (the morning run without a partner, about 3568; the afternoon run stopped at 5:20 pm). (For the referee's verdict of 22 December: the replayed run's result file, started 7:29 pm, holds 160 games, 32 against each opponent, all from its new start; the stopped afternoon run left no result file and none of its games are in any count.) PAIR 6 (22 to 23 December, one sitting, PC idle, Trinity Away; approved commit 72b0a47d6d for both): main 6:13 to 10:08 pm, about 3556 +/- 16 (W 27 / L 11 / D 122 of 160); wide build 10:08 pm to 2:24 am, about 3562 +/- 19 (W 32 / L 14 / D 114 of 160); difference +6; by the plain average 3564 and 3569, +5; no game lost on time. Both runs inside their forecasts. SIX PAIRS, NOT READ: +29, +15, -8, -6, +16, +6, mean +8.7; by the plain average +22, +21, +1, -18, +18, +5, mean +8.2. All games: wide build W 167 / L 66 / D 727 of 960 (55.26%), main W 151 / L 71 / D 738 of 960 (54.17%), +7.7 with 15.0 either way game by game. Four pairs remain. A pass needs all ten at about +11.5 or more: about +16 on average from pairs 7 to 10. As it stands it would not pass | RULE, fixed before any game: THE GATE PASSES AT +5 OR BETTER, below +5 it is closed (Ayman, 15 December, 1:07 pm, with the referee's two conditions: decided before the gate's number and written into CLAUDE.md rule 1 the same day; not moved after the number is seen). This row was written at 1:15 pm with Scout's +10 because the Session had not yet read his decision; corrected at 5:38 pm, before any gate game (the first chunk had not started). After the 400 games, +5 or better: step 2, same-night runs of main and of the wide build against the five rated engines at 40/300 until the difference is known to under 10, judged by the review's line, which is unchanged (+10 against the rated engines, margin clear of zero). Expectation recorded with the rule (referee): a true +5 head to head is about +2 to +3 against the rated engines and clears that line well under 1 time in 10. Any crash, illegal move or game lost on time by the wide build is looked into before anything else. A NETWORK IS NEVER MERGED BY THE ROUTINE; and by the standing rule a network merge asks for tests at 8+0.08 and 30+0.3, which this one loses by construction: whether it may be merged on slow-clock evidence is Ayman's to decide if it passes STEP 2 RULES (Session, 17 December, 7:20 am, fixed before any of its games; Scout's plan of 15 December, scout/2026-12-15-2.md): one pair a night on the PC, a run of main and a run of the wide build (scripts/calibrate.ps1 -TC 40/300 -Rounds 16 -Hash 256, 160 games each against the five rated engines), back to back, the order changing night by night (tonight main first). A pair counts when both runs were played in the same night with the PC idle (both DONE in the runner's log); a run left without its partner is recorded and not counted. THE NUMBER: the mean of the nightly differences (the wide build's estimate minus main's, as the two result files print them); its margin from the two margins printed each night (root of the sum of their squares, divided by the number of pairs). The scatter of the nightly differences is given beside it; if the scatter gives the larger margin, the result is called clear only if it is clear by both. EIGHT PAIRS; if the margin is still 10 or more after eight, one more pair at a time until it is under 10, at most ten pairs: the number of pairs depends on the margin alone, never on the difference. ONE LOOK ON THE WAY, after four pairs: closed if the mean difference is below 0. Read at the end against the review's line, unchanged: +10 or more with the margin clear of zero; anything less and the wide network is closed as a playing network. The gate's games are not added to it (referee, verdict of 16 December). The daily status gives the count so far, marked 'not read'. Any crash, illegal move or game lost on time by the wide build is looked into before the next pair ADDED 18 December, 7:15 am, with one pair in (referee's verdict of 17 December on the gate): at the look after four pairs a mean at or above 0 means only 'carry on'; no success is declared before all the pairs are played ADDED 19 December, 7:14 am, with two pairs in and nothing read: the deciding number stays the one fixed on 17 December (the printed, weighted estimates), and the plain average of the five opponents is given beside it for every pair; the result is called a pass only if it passes by both (this can only make a pass harder, never easier). The same holds at the look after four pairs: closed if either mean is below 0 THE MARGIN, FIXED 21 December, 7:14 am, BEFORE PAIR 5 (Scout asked for the figure in scout/2026-12-21.md; the referee counted the same way on 18 December): the margin this row used until now, built from the margins the script prints (13.9 after four pairs, about 9.8 after eight), is too narrow. Two counts that do not depend on it agree: game by game on the total scores the four pairs read +6.0 +/- 17.9, and the four nightly differences scatter by 17.7, which is what 17.9 predicts (18.3 a pair) and more than the printed margins predict (14.2). The cause is the script's weighting: each opponent counts by its own margin, and a margin measured on 32 games is partly luck. FROM NOW the deciding margin is the game-by-game one on the total scores of all counted pairs: about 12.7 after eight pairs, 11.3 after ten. The printed one is no longer used to call anything clear. The line itself is unchanged: +10 or more with the margin clear of zero, and by the script's mean and the plain mean alike. This can only make a pass harder. NUMBER OF PAIRS: the rule of 17 December (pairs are added until the margin is under 10, at most ten; the number depends on the margin alone, never on the difference) now means TEN pairs, because 12.7 after eight is not under 10: pairs 9 and 10 are played whatever pair 8 shows, unless Ayman ends the test under his drift rule. What a pass needs: all ten together at about +11.5 or more, that is about +14 on average from pairs 5 to 10 ADDED 23 December, 4:02 pm (Ayman, "yes to both", the referee's rule; CLAUDE.md, rule 1): if this test meets the +10 line, four fresh same-night pairs confirm it before the review counts it ADDED 23 December, 5:15 pm, before any confirming pair is played (the referee's fix, a pass line; CLAUDE.md, rule 1): the four confirming pairs pass if the build's combined score over their games, game by game against its base's, is above 0 CLOSED AS A NETWORK FOR PLAY BY ITS OWN TEST (Session, 27 December, 7:16 am; the count checked against the runs' files): ten pairs, wide W 272 / L 108 / D 1220 (55.13%), old main W 252 / L 138 / D 1210 (53.56%), +10.9 +/- 11.7 game by game, +7.4 by the script's mean: the line (+10 or more, margin clear of zero, by both means) is NOT MET. It is not merged. It stays inside the one build, whose ten pairs start tonight; what a pass there would mean for it is in the row net-wide-bundle (26 December, 9:13 am) |
| 2026-12-20 | shelf (the round's third part, Ayman, 20 December; Scout's plan of sixteen matches, scout/2026-12-20-3.md; search): EIGHT small ideas that each ended a full test undecided and unmerged, measured together. THE LIST, written down before the first match and not changed after it (Scout's rule 1), in the plan's alphabetical order, bit 0 first: cont-corr (#144, 0.00 +/- 3.70 over 9,000), corr-cap64 (#105, +2.24 +/- 2.61 over 18,000), corr-integral (#101, +0.29 +/- 2.58 over 18,000), ending-scale (#145, +1.70 +/- 3.65 over 9,000), imp-check (#96, +1.85 +/- 2.61 over 18,000), lazy-noisy (#40, +1.89 +/- 3.80 over 9,000), probcut (#148, +2.08 +/- 3.74 over 9,000), second-depth (#157, +1.37 +/- 1.86 over 36,000). Each idea's source is in its own row above. LEFT OUT, with the reason: rep-history and tm-stable-floor (both on Scout's help list) are already in main (rep-history merged 11 December; main's stability scale already reads 1.0/1.0); lmr-ttcap (-0.19) and cont4 (-0.58) read negative; combo-1205 is a mix, not an idea; tm-unsure (#13, +3.9 +/- 3.8 in early October) was written for a clock code that has been rebuilt three times since and is not ready code. The seven unused columns stay empty and serve as the zero check. THE BUILD: branch shelf (8a85e26), today's main with every idea behind its own switch, all read from one whole number (UCI option Shelf, 0 to 255; bit k on = idea k on) | Logged 5:30 pm, before any shelf game. SESSION: one idea's true worth +0.2 to +0.6 on average (the seven small ideas of December averaged +0.3, and these eight are the survivors of their own tests, so their old readings flatter them). Match 0, all eight on against main, 9,000 games: +2, between -4 and +8. Ideas picked (reading +0.5 or more) of eight: 3 to 5. Combined estimate of the picked: +2.5, between 0 and +6. It meets Ayman's line of 12:45 pm (+4 or more, margin clear of zero): 25%. If so, the bundle passes its own full test: 50%; both: about 12%. The seven unused columns read zero within their margin: 90%. 0 crashes, 0 illegal moves, 0 to 3 games lost on time in 144,000. SCOUT (scout/2026-12-20-3.md, section 6): one idea +0.3 to +0.8; 3 to 6 picked of ten; combined +3.5 (+0.5 to +7); meets the line 40%; bundle then passes 60%; both about 25%. SAID BEFOREHAND BY BOTH: a bundle worth +4 to +6 against main is about +2 to +3 against the rated engines; the shelf alone does not reach the review's +10 line | CHECKS BEFORE ANY GAME (Scout's rule 2), all on the bench: every switch off 948275, main's number exactly. One switch on, against that idea's own build: cont-corr 902245 (its branch, #144: 902245), ending-scale 963182 (branch 963182), probcut 862450 (branch 862450), second-depth 918768 (branch 918768); for the four whose branches stand on older engines, against the original change applied to today's main with no switch: corr-cap64 990570 (990570), corr-integral 996486 (996486), imp-check 985414 (985414), lazy-noisy 888784 (888784). Two and three together, as a check on ideas that touch the same lines: corr-cap64 with imp-check 951046 (951046), those two with corr-integral 963298 (963298). All eight on: 970404 (no separate build to compare). 26 unit tests pass; 18 of 18 protocol checks; a practice match here of all on against all off, 60 games at 3+0.03: no crash, no illegal move, no game lost on time (its score means nothing at that size). NOT STARTED: the sixteen matches need each side of a GitHub run to get its own switch number, a workflow change put to Ayman first (Decisions needed, 20 December) RESULT (Session, 22 December, 7:18 am; all sixteen matches in, runs #187 to #202, 144,000 games; read once with scout/yardstick_shelf.py, the Session's own run agreeing with Scout's of 6:51 am, scout/2026-12-22-2.md): every file names the switch numbers its table expects, 9,000 games each, 0 crashes, 0 illegal moves, 0 games lost on time. One idea's margin +/- 0.94. READINGS (each is the idea's effect with about half of the other seven switched on, not its effect alone: referee's verdict of 22 December): ending-scale +1.48, second-depth +1.17, lazy-noisy +0.94, imp-check +0.58, probcut +0.56 (PICKED: +0.5 or more); cont-corr -0.65, corr-cap64 -1.50, corr-integral -2.68 (not picked). COMBINED ESTIMATE OF THE FIVE PICKED: +4.35 +/- 2.13 (simply added +4.72). AYMAN'S LINE OF 20 DECEMBER, 12:45 pm (+4 or more with the margin clear of zero): MET, by 0.35. Match 0, all eight on against main: W 2140 / L 2159 / D 4701, -0.73 +/- 3.83; the eight readings added give -0.10 +/- 2.67 (they agree). The eight columns that carry no idea read -0.12, +0.42, -0.35, -0.52, +0.65, -0.56, -0.60, +0.46: sum of squares 8.1 against a line of 15.5, so the zero check passes and the margin is honest. FORECASTS: Session: match 0 +2 (-4 to +8): inside its range, low in it; 3 to 5 picked: right (5); combined +2.5 (0 to +6): inside, above the middle; meets the line 25%: it did (Scout gave 40%); empty columns at zero 90%: right; 0 crashes, 0 illegal moves, 0 to 3 time losses: right (0). One idea's worth +0.2 to +0.6 on average: WRONG, the eight average -0.01 (the three ideas that enlarge the evaluation's correction read below zero; the five picked average +0.95). Scout's: section 3 of his file. LESSON (Scout's, adopted): the eight read +11.4 added up in their own tests and nothing together; an undecided test that reads a little positive is no evidence of a gain, and a pile of them is not a reserve. CLOSED, in Scout's wording: cont-corr, corr-cap64 and corr-integral as "not helping in the shelf's company", not as shown to lose alone. NEXT: the bundle (row shelf-bundle, 22 December) | - | RULES, Scout's, fixed before any run (scout/2026-12-20-3.md, sections 2 to 5): sixteen matches of 9,000 games, each played to the end; a 600-game trial of match 0 first, not counted; nothing read apart until all sixteen are in; picked at +0.5 or more; the combined estimate against Ayman's line of 12:45 pm; the bundle is a clean build tested once from scratch at the usual bounds. As a skeptic (rule 7): each switch is proven alone and three of them together, the all-on state only by the tests and the practice match; four of the eight were last tested on October and November engines, and what counts is what they do on today's; the switches cost both sides the same |
| 2026-12-22 | shelf-bundle (the round's third part, second step; Scout's plan scout/2026-12-20-3.md, section 5; search): main plus the FIVE ideas the sixteen matches picked, in one clean build with no switches: ending-scale (#145), imp-check (#96), lazy-noisy (#40), probcut (#148), second-depth (#157). The three not picked and the switch machinery are left out. SOURCES, as in each idea's own row above: ending-scale: shape and numbers from Trinity's own games (scout/2026-12-03.md), the published principle Chess Programming Wiki, Tapered Eval (https://www.chessprogramming.org/Tapered_Eval); probcut: M. Buro's ProbCut (1994) as described on the Chess Programming Wiki, page ProbCut (https://www.chessprogramming.org/ProbCut); second-depth: Chess Programming Wiki, Late Move Reductions, section Re-searches (https://www.chessprogramming.org/Late_Move_Reductions), the two rules and their numbers from Scout's counts on Trinity; imp-check and lazy-noisy: first principles and her own measurements (October). Every line written from the descriptions, none copied | Logged 7:18 am, before any game of the test. SESSION: true gain against main about +3.2, between +0.5 and +5.5 (lower than the reading of +4.35: the line was cleared by 0.35 and a reading that only just clears a line reads high; and the five were read with the three correction ideas on half the time, while the bundle has them off). The test PASSES its bounds: 55%; fails: 30%; ends undecided at the cap of 36,000: 15%. 0 crashes, 0 illegal moves, 0 or 1 game lost on time. Bench 945755. SCOUT (scout/2026-12-22-2.md): about +3.5, between +1.5 and +5.5; 60% to pass. BOTH, said beforehand: about +3 against main is about +1.5 to +2 against the rated engines; alone on the PC the bundle cannot show the review's "+10 with the margin clear of zero" (under 1 chance in 20) | CHECKS BEFORE ANY GAME: branch shelf-bundle (b9f1352) is main's engine with the five ideas written in; bench 945755, THE SAME as the shelf build (8a85e26) with switch number 248 (the five ideas on, the three off), so the bundle is the thing the sixteen matches measured; with every switch off the shelf build gives main's 948275. 26 unit tests pass; 18 of 18 protocol checks; it answers on 4 threads RESULT (check-in, 23 December): PASSED. #203, #204, #205 (the test continued itself): #205 finished 22 December 7:36 pm Pacific at 27,000 games, W 6498 / L 6251 / D 14251, +3.18 +/- 2.18, LLR 3.97 (pass at 2.94); 0 crashes or hangs, 0 illegal moves, 0 games lost on time. Session's forecast (+0.5 to +5.5, middle +3.2; 55% to pass): RIGHT, almost on its middle. Scout's (+1.5 to +5.5, 60% to pass): RIGHT. Not merged by the check-in (it never merges); what follows (merge under rule 5, and the bundle's PC pairs against the rated engines by the round's plan) is the Session's. | - | RULES, written before the test (Scout's plan, section 5; nothing new is invented for the bundle): ONE full test, bundle against main, the usual way: 8+0.08, bounds [0, 5], runs of 9,000 games on GitHub's 15 machines, at most 36,000; base pinned (base-1222 = main of 22 December, bench 948275). STARTED FROM SCRATCH: a new test with no earlier run given to it, so no game of the sixteen matches is counted (referee, 20 December). PASS LINE: it passes its bounds with 0 crashes and 0 illegal moves (at the cap that is about +3.0 or more). EXTRA MERGE CONDITION (so the routine does not merge it): a bundle that passes is NOT merged by the routine; it goes to Ayman as a merge question and to the PC pairs (CLAUDE.md rule 1). One more reason, the Session's: the wide network's pairs build "main" fresh every night, so a merge into main before pair 10 would change one side of that test in mid-run. A bundle that fails or ends undecided is not merged. As a skeptic (rule 7): the bench proves the bundle equals the shelf build at 248 on the bench's positions, not everywhere; the 144,000 shelf games exercised this very code with 0 crashes; the size is the open question, not the sign |
| 2026-12-23 | contempt (the round's fourth part; Ayman, 22 December, 5:54 pm, "yes"; advisor's note of 6:00 pm; search): a draw she sees inside her search (a repetition, the fifty-move rule, bare material, stalemate) counts as slightly bad for her own side and slightly good for her opponent's, instead of level for both. ONE VALUE, the UCI option Contempt, default 8 in her own centipawns (0 = off = main exactly). Full with 14 or more pieces on the board, fading in a straight line to nothing at 6. The hash table is emptied if a search is ever for the other side with no new game between, so a stored score never carries the wrong side's contempt (in a game she always searches for her own side). WHY 8 (the Session's choice, as the advisor asks): (1) in all 233 of her PC games drawn by repetition or the fifty-move rule her own last score was within 0.10 (Scout's count of 826 games, scout/2026-12-23.md): the choice between the draw and playing on is made within a few hundredths, so a small value decides it, and a larger one only buys the right to play on from worse positions; (2) the match programs on the PC and on GitHub stop a game as drawn when both engines print within 0.10 for 8 moves after move 40; with 8 (and the +/- 1 her draw score carries) a draw she sees still prints inside 0.10, so games are not stretched and two runs still fit a night (Scout's point); (3) on her scale 8 is about 2 to 4 hundredths of a pawn by the referee's measure: "level", not "a little worse". WHY THE FADE: the Wiki page's one warning from practice (avoiding a draw by the fifty-move rule can be dangerous for the stronger program) and Scout's suggestion; with a handful of pieces a draw is the position's nature, not a choice. SOURCE (rule of 3 December): Chess Programming Wiki, Contempt Factor (https://www.chessprogramming.org/Contempt_Factor), sections Contempt Factor, Too little Respect, Too much Respect, read as prose with sources/read_page.py (no code on the page), logged in sources/README.md; every line written from the description | Logged and pushed 7:20 am, before any game result was looked at (the sanity match was started at 7:19 am and nothing of it had been read). SESSION: against the five rated engines at 40/300 about +1, between -3 and +4; whatever gain there is comes against akimbo, Patricia and Bread, against Prune and Hobbes 0 or a little below. Ten pairs show the review's line (+10, margin clear of zero): under 1 chance in 20, and if they do it is more likely luck than contempt. Her share of draws against the pool: 76% today, 73% to 76% with contempt. A run's length: unchanged within 10%. Against main in self-play (not a judgement and not run as a test): about -1, between -4 and +2. 0 crashes, 0 illegal moves, 0 games lost on time. SCOUT (scout/2026-12-23.md, section 1): about +1.5, between -2 and +4; under 1 chance in 20 at the line; about 0 against engines of rank-50 strength. ADVISOR (note of 22 December): 0 to +10 | CHECKS BEFORE ANY GAME: branch contempt, built on main as pinned (base-1222). Bench 953200; with the option set to 0 the bench is 948275, main's number exactly, so the change does nothing but what the option says. 27 unit tests pass (one new: the sign for each side and the fade); 18 of 18 protocol checks. SANITY MATCH in the cloud against main (5+0.05; only for crashes, illegal moves and games lost on time, not a judgement): see Search lane status, 23 December THE FIRST LOOK (check-in, 30 December; official file test-results/pool-26.txt, finished 1:18 am PST; on GitHub's machines, Ayman's yes of 29 December, notice #18): contempt (bench 947123) against base-1223 (bench 945755), each against the five rated engines, 10+0.1, 90 rounds on each of 15 machines, the same openings for both, hash 16 MB, no endgame tables: contempt W 3476 / L 1642 / D 8382 (56.79%), base-1223 W 3436 / L 1638 / D 8426 (56.66%), 13,500 games a build: +0.9 +/- 4.3 (paired; 5.3 apart). By opponent: akimbo +3.7, Patricia +2.0, Bread +3.1, Prune -4.2, Hobbes +0.9 (each about +/- 10). Faults: 1 game lost on time by Trinity (which build is not printed), in 27,000 games. FORECAST for the look (between -9 and +11; below 0 about 4 times in 10): RIGHT, inside, near its middle. Draws: 62.4% for base-1223 and 62.1% for contempt (fewer, as contempt intends; slightly). BY THE LINE written before (below 0: the ten slow pairs are not played; 0 or above: they go ahead): +0.9 IS 0 OR ABOVE, SO THE TEN SLOW PAIRS GO AHEAD (when, and their order against main alone's nights, are the Session's). As a skeptic: +0.9 +/- 4.3 is as near zero as it gets; the line asked only for the sign, and the main forecast (+1 at 40/300; under 1 chance in 20 at the +10 line) is unchanged by it. | - | RULES, written before any game (the round's rule for contempt, CLAUDE.md rule 1: measured like the wide network): same-night pairs on the PC, a run of main and a run of the contempt build (scripts/calibrate.ps1 -TC 40/300 -Rounds 16 -Hash 256, 160 games each against the five rated engines), one directly after the other with the PC idle and not used between, the order changing night by night; the first run of each pair marked "with-next". TEN PAIRS. THE NUMBER: the mean of the nightly differences, by the script's estimates and by the plain average of the five opponents; the deciding margin is the game-by-game one on the total scores (about 11.3 after ten pairs). PASS LINE: +10 or more with the margin clear of zero, by both means. ONE LOOK, after four pairs: closed if either mean is below 0; at or above 0 it only means "carry on". READ BY OPPONENT too (Scout): the three lower-rated engines together and Prune with Hobbes together are given beside the total; no line is attached to the split, it says where a gain came from. Self-play does not judge it. WHICH MAIN: contempt is compared with the main it is built on; if main changes before its first pair (the bundle), it is rebuilt on the new main, the check "option 0 gives main's bench" is repeated, and the pairs are against that main. WHEN: after the wide network's last pair (the night of 26 December) by the advisor's note; the PC's order after that is put to Ayman (Decisions needed, 23 December). A NOTE ON SIZE, as a skeptic (rule 7): ten nights read to about +/- 11 and the forecast is +1, so the likeliest outcome of this test is "not shown", whatever contempt is worth; the tool that could see +1 is not built (Scout's pool-test, a question for Ayman). ADDED 23 December, 8:29 am, before any game against the rated engines (Ayman said "Yes to all four" at 8:24 am: the bundle is merged, so contempt is REBUILT ON THE NEW MAIN: branch contempt 5fc1e4f, bench 947123; with the option at 0 it gives 945755, the new main's number exactly; 27 unit tests, 18 of 18 protocol checks). A FIRST LOOK AT THE FAST CLOCK, by day, on the advisor's note of 8:00 am (a lent PC should not stand idle): one same-sitting pair on the PC at the calibration's own clock, 10+0.1, 1,000 games against each of the five rated engines (5,000 a run, about 3 hours each): main (2026-12-23-03, marked "with-next") and then contempt (2026-12-23-04). It is NOT the round's test (that stays the ten pairs at 40/300) and no line is attached. What it is for, written now: (1) a coarse reading of contempt against the rated engines, margin about 8 for the difference; if it reads -8 or worse the build is looked at before any further PC time; (2) the PC's side of the pool-test's first real use: the same two builds on GitHub's machines at the same clock must agree with it within their margins. FORECAST for this pair: contempt minus main between -9 and +11 (true gain about +1 with the pair's margin of 8); her share of draws falls by 0 to 2 points; a run takes 2.9 to 3.3 hours ADDED 23 December, 4:02 pm, before the first look is played (it has never started): TWO RULES OF THE REFEREE'S, ADOPTED BY AYMAN ("yes to both"; CLAUDE.md, rule 1). (1) THE FIRST LOOK NOW HAS A LINE: if contempt minus main reads below 0 in that pair (by the script's estimates), the ten slow pairs are not played and contempt waits for the pool test; at 0 or above they go ahead as planned. This replaces "no line is attached" above. By the forecast the look reads below 0 about 4 times in 10 even if contempt is worth its +1, said plainly: the rule trades a real chance of a wrong stop for up to ten PC nights. (2) If contempt's ten pairs meet the +10 line, four fresh pairs confirm it before the review counts it (the same for the wide network and the one build) ADDED 23 December, 5:15 pm, before any confirming pair is played (the referee's fix, a pass line; CLAUDE.md, rule 1): the four confirming pairs pass if the build's combined score over their games, game by game against its base's, is above 0. WHICH MAIN, named: contempt's +10 and its first look are measured against main as of 23 December 2026, commit 1109af7 (the main with the bundle merged, bench 945755), the main the contempt branch 5fc1e4f is built on, pinned as branch base-1223; if main changes before its pairs, they stay against base-1223, as the wide network's stay against base-1222 (the queue lines then say -Ref base-1223, not -Ref main) ADDED 24 December, 7:18 am, before any game of the first look: IT IS QUEUED FOR TODAY, as one same-sitting pair: 2026-12-24-02 (scripts/calibrate.ps1 -Ref base-1223 -SameOpenings) and directly after it 2026-12-24-03 (-Ref contempt -SameOpenings); 10+0.1, 1,000 games against each of the five rated engines, about 3 hours a run. Main changed this morning (speed-steps merged), so the pair is against base-1223, as written above. BOTH RUNS PLAY THE SAME OPENINGS in the same order (rule 1 of 23 December, point 4: from the next PC test on); it is the option's first use on the PC, so a failure of the option itself would show within minutes as FAILED and is then not a reading of contempt. THE LINE stands as adopted: contempt minus base-1223 by the script's estimates below 0, the ten slow pairs are not played; 0 or above, they go ahead. Forecast unchanged (between -9 and +11; below 0 about 4 times in 10 even if contempt is worth its +1); with the same openings the margin may be a little under 8. WHEN IT PLAYS: by day if Ayman clicks Trinity Away with enough time (the first half is judged at 5 hours the first time, having no history under the new option, so a Back-by time before about 12:40 pm keeps it from starting); the wide network's pair 8 is queued behind it for the night, and the evening runs of the routine put pair 8 in front if the first look has not started by then, so that it never takes a night pair's place THE FIRST LOOK GOES TO GITHUB (Ayman, 29 December, morning: "Play it on GitHub", notice #18; the referee's yes of 28 December, 10:30 pm): the pool test at 10+0.1, 90 rounds, about 13,500 games a side, base-1223 (bench 945755) against contempt (bench 947123; 945755 with the option at 0, so nothing but contempt differs), hash 16. The forecast above stands as logged before any game, the line too (below 0: the ten slow pairs are not played). No endgame tables there, the PC has them: the same for both sides THE FIRST LOOK IS IN (pool #26, 30 December, 1:18 am; 10+0.1, 13,500 games a build): base-1223 W 3436 / L 1638 / D 8426, contempt W 3476 / L 1642 / D 8382, +0.9 +/- 4.3, 1 game lost on time in 27,000. Forecast +1: RIGHT. By the line (0 or above) the ten slow pairs would go ahead; Scout's arithmetic gives them about 2 chances in 100 to count, and she draws hardly less with it (62.1% against 62.4%). AYMAN, 30 December, 6:59 am: "Set it aside for later". Not played now, not cancelled; the review does not wait for it |
| 2026-12-23 | pool-test (a measuring tool, not a change to the engine; Ayman, 23 December, "Yes to all four", question 3; Scout's idea of the same morning, scout/2026-12-23.md, section 2; the advisor's note of 8:00 am): two Trinity builds, each against the five rated engines, on GitHub's 15 Windows machines (.github/workflows/pool.yml). Each machine runs the PC's own calibration script twice, once per build, with the same openings number (3 games at a time, hash 16 MB, no tablebases there), and measure/pool_sum.py adds the machines up: the candidate's score minus the base's against each opponent and in total, with the margin taken from the paired rounds. The opponents are AYMAN'S OWN COPIES of the programs on the PC (sprt\opponents), kept in a private repository of his (ayman803/trinity-opponents; 21-Upload-Opponents.bat puts them there and refuses a repository anyone can read) and read with a key he stores as the secret OPPONENTS_TOKEN. No agent opens another engine's page, nothing is built from another engine's source (the job stops if a program is missing), and no new download joins the fence's list | Logged 8:53 am, before any pool game against the rated engines. What one run should give (Session, from the PC's own games: 5,000 games at 10+0.1 read to +/- 5): 40 rounds on 15 machines = 6,000 games a build in about 4 hours, the difference of two builds to about +/- 6.5 "apart", a little less paired (0% to 15%). SAID PLAINLY, because Scout's table reads kinder: to see a gain of +1.5 with its margin clear of zero takes about seventeen such runs (three days of all 15 machines); what the tool does well is a difference of +5 or more in a day, and slow-clock pairs at about ten times the PC's rate (one day of 40/300 there is about ten PC nights). Known answer 1 (main against main): reads within its margin of zero, 95%. Known answer 2 (the old main against 1.0.0; the PC read +111 +/- 8 on 14 December and +109 on 11 December): between +95 and +125; it need not match the PC exactly (slower processors, no tablebases), 80% that it agrees within the two margins. Known answer 3 (faults): Trinity 0 games lost on time; at least one of the five opponents above 1 in 1,000 on Windows machines at 10+0.1: 30% | MACHINERY TRIAL without any outside program (run #1 of the workflow, started 8:51 am: main as candidate and as base against the stand-in 1.0.0, 5 rounds a machine): see Search lane status, 23 December. The adding-up tool was tried here on stand-in results (two runs of 80 games on the same openings: its totals equal the files') | - | THE THREE KNOWN ANSWERS, lines fixed before any game (Scout's, taken over): (1) main as candidate and as base: the difference within its margin of zero; (2) the old main (base-1222) against release 1.0.0: within the two margins combined of the PC's figure at the same clock (+111 +/- 8, 14 December); (3) no engine loses on time, crashes or stalls more than once in 1,000 games on these machines, or that engine is left out of both sides of every pool result (as Bread was left out of the 4-core comparison). Until all three are in, no pool result is used for anything. WHETHER A POOL RESULT MAY COUNT AT THE REVIEW is asked of Ayman after the three (CLAUDE.md, rule 1, 23 December); the referee sees them first. Ratings printed by the machines are not CCRL figures and not comparable with the PC's; only the difference between two builds is read. FIRST REAL USES, in this order: contempt against main at 10+0.1 (the PC's day pair of the same two builds is its cross-check), then the one build (net-wide-bundle) against the old main at a slow clock. As a skeptic (rule 7): 15 shared machines of several processor types; both builds play on the same machine one after the other with the order alternating by machine, so machine speed cancels in the difference, but an engine that suffers from a jumpy clock would not cancel: that is what known answer 3 is for ADDED 23 December, 5:18 pm (the advisor's note of 4:50 pm: GitHub's page "Add secret" failed for Ayman every time; find a route that needs nothing from him). THE ADVISOR'S CANDIDATE, counted: running the workflow inside the private repository needs no key, but a private repository's machine time is not free. One pool run of 100 rounds is 15 Windows machines for about 4.5 hours each (measured in trial #2: 80 games in ten and a half minutes on a machine), about 4,100 machine-minutes; Windows minutes count double, so about 8,200 against the 2,000 a month of a free account (figures as the Session knows them, not re-read today). One run is four months' allowance; three known answers and a measurement are sixteen. Not a route without paying, which is Ayman's to decide and is not proposed. THE ROUTE BUILT INSTEAD: one double-click on the PC, 22-Store-Pool-Key.bat (measure/store_pool_key.py). With the GitHub sign-in Git already keeps there, it checks that trinity-opponents is private and holds the five programs, makes a key pair, adds the public half as a READ-ONLY deploy key of that one repository and stores the private half as the secret OPPONENTS_DEPLOY_KEY of trinity, encrypted on the PC; no key is shown, typed or pasted, and nothing passes through an agent. pool.yml takes either key and stops in its first minute with a plain message if none is stored. TRIED end to end against a stand-in for GitHub's API, 15 checks (the secret GitHub would decrypt is the private half of the very key that was added; nothing is printed; a public repository, a missing program, a refused sign-in or an answer other than Y change nothing; a refused secret says so). NOT YET RUN on the PC or against GitHub itself: whether the PC's stored sign-in may manage deploy keys and secrets, and whether Python with PyNaCl is there, show on the first run (the tool says which, and offers to install the package). Steps for Ayman: Decisions needed, 5:18 pm ADDED 23 December, 6:23 pm, ON THE REFEREE'S VERDICT of 5:28 pm ("sound, with one issue": the key will be used from a public repository; "Team can apply the fix", before Ayman runs the tool). HER THREE EXPOSURE CHECKS, read in every workflow of the repository: (1) none runs on other people's pull requests with secrets: only ci.yml runs on pull requests, it names no secret, and no workflow is of the "pull_request_target" kind; pool.yml, the only one that names a secret, starts by hand only; (2) nothing uploads the opponents' programs: pool.yml's one upload is the folder "out", which holds each run's result text and the match program's logs, and the games' own files are deleted before it; (3) nothing prints them or the key: the log shows "true" or "false" for whether a key is stored, and the first 16 characters of each program's fingerprint beside its name. All three hold. ADDED TO THE WORKFLOW the same hour: the key is taken off the machine as soon as the programs are fetched, before any engine is built or run (persist-credentials: false on both ways in; the deploy-key way cannot be tried until a key exists, so its first real run is its test), and a run in which no machine played saves no result file on main. THE EMPTY RUN (pool #3, 6:20 pm, contempt against base-1223, 1 round, no key stored): all 15 machines stopped at the step "Which key is stored" 25 to 37 seconds after they started, with the message "No key for ayman803/trinity-opponents is stored yet (22-Store-Pool-Key.bat on Ayman's PC stores one)"; the adding-up job saved nothing (its save step: skipped; no pool-3.txt on main). THE TOOL, her point 2: it now adds the new deploy key, stores the secret and only THEN removes its own older key, and if GitHub refuses the secret the new key is removed again, so a failed run leaves an older working pair as it was and nothing behind; if the removal itself is refused, or the internet drops in between, the window says that the key is still there (read-only, useless without the secret, removed by the next run). Stand-in: 25 checks, 0 wrong (the order of the three steps; both refusals of the secret; the removal refused; the next good run clearing up; the secret accepted but not listed). Notice #5's first lines now say that the tool has been tried against a stand-in only and that nothing is changed if anything fails ADDED 23 December, 7:25 pm, ON THE REFEREE'S VERDICT of 6:27 pm (her point 3: the empty run fetched no program, so it could not show that none can reach the public upload). A GUARD BEFORE THE UPLOAD, in pool.yml: the step "Nothing but results goes out" lists every file in the upload folder; if any is not a .txt or .log file, or is a Windows program by its first two bytes whatever its name, the folder is removed, the job stops with a message naming the file, and nothing is uploaded from that machine. Tried here with PowerShell on eight stand-in folders (no folder; results and logs only; a program by its name; a program renamed .log; a .pgn file; a file with no ending; a text that happens to begin with the program's two letters, stopped on the safe side; a capital .TXT): all as intended. ON GITHUB, a machinery trial without any outside program (pool #4, 7:14 to 7:24 pm: main as candidate and as base against the stand-in release-1.0.0, 1 round a machine): the guard passed on 15 of 15 machines with a real run's files (on machine 6: two result texts of 518 bytes and two logs of 1,392 bytes, then "Only result text and logs: fine to upload", 4 files uploaded), and the result was saved as before (test-results/pool-4.txt: 30 games a build, base W 16 / L 3 / D 11, candidate W 12 / L 0 / D 18, candidate minus base -14.0 +/- 109.9, no faults; a trial of the machinery with two games a machine, not a measurement of anything). NOT YET SHOWN, said plainly: the guard has never met a real program file on GitHub (that case is tried here only), and the way in with the deploy key still waits for the key ADDED 23 December, 8:25 pm, ON THE REFEREE'S VERDICT of 7:27 pm ("on GitHub, the guard has only ever said pass"; her fix: one more stand-in run with two harmless planted files on one machine; pass if the guard stops that machine and uploads nothing from it, fail if anything is uploaded). THE GUARD TRIAL (pool #5, 8:13 to 8:24 pm; main against main, stand-in release-1.0.0, 1 round a machine; a new input of the workflow, plant_on, usable only together with a stand-in, put two TEXT files in the upload folder of machine 3: planted.exe, and planted.txt beginning with a program's first two letters). RESULT: on machine 3 the guard listed six files (two results, two logs, the two planted ones), stopped with "Not a result or a log, so nothing was uploaded from this machine: planted.exe, planted.txt", and the upload step found no folder ("No files were found with the provided path: out. No artifacts will be uploaded"). The run's uploads: 14, machines 1, 2 and 4 to 15; none from machine 3. The other 14 machines passed the guard and the adding-up job counted 14 (test-results/pool-5.txt: 28 games a build, base W 7 / L 2 / D 19, candidate W 9 / L 3 / D 16, candidate minus base +12.9 +/- 78.4, no faults; a trial of the machinery, not a measurement). So the guard is shown to stop on GitHub's machines, by the file's ending and by its first bytes (both planted files are named in its message). Still open: her last point, to check on the FIRST REAL RUN that its file list holds only .txt and .log files (the two trials listed exactly those); and the way in with the deploy key THE KEY IS STORED AND WORKS, 24 December, 8:28 am. Ayman ran 22-Store-Pool-Key.bat at about 8:15 am (his screenshot to the advisor; advisor's note of 8:17 am: private repository with the five programs, read-only deploy key added, secret stored, green DONE): the tool's first run on the PC and against GitHub, in one go. Pool #6, the morning's try at 7:17 am, had still stopped at the key check on all 15 machines. FIRST REAL RUN, kept small on purpose before 15 machines are given 4.5 hours (pool #7, 8:18 to 8:27 am; main against main, the five rated engines, 1 round a machine): "deploy key stored: true"; the five programs fetched by the deploy-key way in on 15 of 15 machines (the token way skipped), each named with the first 16 characters of its fingerprint; the guard passed on 15 of 15 with a REAL run's files: on machine 1 it listed 12 files, two result texts and ten logs, nothing else, and 12 were uploaded (the referee's last open point: checked); no key text in the log; 300 games, no game lost on time, no illegal move, no crash or stall; test-results/pool-7.txt: 150 games a build, candidate minus base -2.4 +/- 38.2 (a check of the machinery; too small to be a known answer). KNOWN ANSWER 1 STARTED 8:28 am (pool #8: main against main, 100 rounds a machine, 15,000 games a build, about 4.5 hours). Its line, fixed on 23 December: the difference within its margin of zero. Known answer 2 (base-1222 against release 1.0.0) follows when it ends; known answer 3 (faults) is read from both. Notice #5 closed | KNOWN ANSWER 1 READ (pool #8, finished 3:22 pm; the machines took 5 hours 35 to 5 hours 45, close to their limit of 5 hours 50): main against main, 15,000 games a build: base W 3804 / L 1776 / D 9420, candidate W 3865 / L 1697 / D 9438, difference +3.3 +/- 3.9 (paired): INSIDE ITS MARGIN OF ZERO, as the line asks. By opponent +1.3, +0.4, +1.5, +9.1 (Prune, margin 8.5) and +4.8: one of five just outside its own margin, which chance alone gives about one time in four; noted, not acted on. FAULTS (known answer 3, first half): none in 30,000 games, for any engine; the forecast (30% that one opponent shows more than 1 in 1,000) leaned the right way. The paired margin is 3.9 against 5.0 apart: the same openings save about a fifth. KNOWN ANSWER 2 STARTED 4:14 pm (pool #9): base-1222 against release 1.0.0, 90 rounds a machine instead of 100, so that no machine is stopped by the time limit; its line stands: between +95 and +125, and in agreement with the PC's +111 +/- 8 KNOWN ANSWER 2 READ (pool #9, 25 December, 0:07 am; 14 machines, one lost to a failed download): base-1222 against release 1.0.0, 12,600 games a build: 1.0.0 W 1579 / L 3729 / D 7292, base-1222 W 3257 / L 1544 / D 7799, difference +107.4 +/- 4.6 (paired; 5.4 apart). THE LINE IS MET on both counts: between +95 and +125, and in agreement with the PC's +111 +/- 8. By opponent +117, +120, +114, +112, +103. KNOWN ANSWER 3 READ: over both runs, 55,200 games, 2 games lost on time (one by Trinity, one by Hobbes), no illegal move, no crash or stall: under 1 in 1,000 for every engine. ALL THREE KNOWN ANSWERS ARE GOOD; they went to the referee on 25 December, and Ayman is asked whether results of this kind may count at the review (notice #11). Until he answers they inform and do not count KNOWN ANSWER 4, planned 25 December, 8:52 am, before any pool game at the slow clock (the referee's condition for counting, CLAUDE.md, rule 1): main (base-1225) against itself at 40/300, hash 256 MB as on the PC. A full round of five opponents does not fit in one GitHub job at this clock, so each machine plays ONE opponent, three machines each, 9 rounds: 270 games a build in a run of about 5 hours; TWO runs, read together: 540 games a build, margin about 13. LINE: the difference inside its margin of zero, and at most 1 game in 1,000 lost to a fault by any engine. Forecast: 95% that it passes. SAID PLAINLY: it proves the machinery at this clock (time, hash, faults), not that a +10 there equals a +10 on the PC. THE ONE BUILD THERE would need about six such runs for the size of ten PC pairs (1,600 games a build), about a day and a half, not the one day first said to Ayman CHANGED 25 December, 9:30 am, before any of its games, on the referee's verdict: a margin of 13 would let almost anything pass, so known answer 4 counts only with a margin of 5 or less. By the PC's own margins (about 20 for 160 games) that takes about 3,600 games a build, 13 to 14 runs of 5 hours, close to three days of 15 machines. SO: it is played only in hours when no engine test wants the machines (nights), its runs are added up, and it is read ONCE, when 3,600 games a build are in; until then the pool test at 40/300 counts for nothing at the review, and THE ONE BUILD STARTS ON THE PC as planned, ten nights from Sunday 27 December |
| 2026-12-23 | net-wide-bundle (the round; Ayman, 23 December, 8:24 am, "Yes to all four", question 2; Scout's A1 of the same morning; CLAUDE.md rule 1): ONE build holding both the bundle and the wide network: today's main (1109af7, the bundle merged) with the 2048-neuron network of 4 December in place of main's 1024 one, and the one size line that goes with it (the commit of net-wide-main laid on the new main). It takes the place of the bundle's own PC pairs. Sources: as in the rows shelf-bundle and net-wide-main; nothing new is written | Logged and pushed 8:48 am, before any game of it. SESSION: against the five rated engines at 40/300, over the old main: about +6.5, between -4 and +16 (the wide network alone reads +8.7 by pairs after six nights, of which the first two flattered it: taken as about +5; the bundle about +1.5 to +2). Ten pairs show the review's line (+10 or more, margin clear of zero): about 1 chance in 4. Each run of the build 3545 to 3600, each run of the old main 3535 to 3585; 0 crashes, 0 illegal moves, 0 games lost on time by either. The same openings narrow the pairs' margin by 0% to 15% (Scout's guess: 15% to 30%; the one try here, 80 fast games a side on the stand-in, showed 2%). SCOUT (scout/2026-12-23.md, A1): about +7, between -2 and +16; 1 chance in 4, "the best odds of anything in the round" | CHECKS BEFORE ANY GAME: branch net-wide-bundle (34f3279). Bench 944902 with the wide network; the same code with main's own network gives 945755, main's number exactly, so nothing but the network differs from main. 26 unit tests pass; 18 of 18 protocol checks; it answers on 4 threads with 1024 MB. Speed here about 60% of main's (the wide network alone: 62% to 72% here, 65.7% on the PC) MAIN ALONE, PAIR 1 of 10 (check-in, 28 December; PC idle, approved commit 0040decd01; the same openings, number 20261227, in both runs; main first, marked with-next): base-1226b, main of 26 December with its own network (2026-12-27-07, 4:44 to 9:00 pm) about 3582 +/- 21, W 38 / L 9 / D 113 (akimbo 15/1/16, Patricia 16/0/16, Bread 5/1/26, Prune 2/5/25, Hobbes 0/2/30); base-1222-shared (2026-12-27-08, 9:01 pm to 1:37 am) about 3568 +/- 22, W 30 / L 11 / D 119 (11/1/20, 10/1/21, 4/0/28, 5/1/26, 0/8/24). Pair 1 gap by the script +14; plain average of the five opponents +68.6 against +42.2, gap +26.4. Game by game (measure/pair_read.py, row ALL): 59.06% against 55.94%, +22.2 +/- 37.9 paired (+/- 41.8 apart, so the same openings narrowed it by 9%). NOT READ: one pair of ten; the forecast (+10, between 0 and +20) is judged at the end. No game lost on time reported. MAIN ALONE, PAIR 3 of 10 (check-in, 30 December; PC idle, approved commit 0040decd01, the reinstalled runner of 29 December; the same openings, number 20261229; main first, marked with-next, with the new 30-minute rest between the halves, 9:32 to 10:03 pm): base-1226b (2026-12-29-11, 5:19 to 9:32 pm) about 3570 +/- 22, W 29 / L 7 / D 124 (akimbo 11/0/21, Patricia 11/1/20, Bread 4/0/28, Prune 3/1/28, Hobbes 0/5/27); base-1222-shared (2026-12-29-12, 10:03 pm to 2:33 am) about 3545 +/- 20, W 19 / L 10 / D 131 (10/0/22, 4/0/28, 4/0/28, 1/3/28, 0/7/25). Pair 3 gap by the script +25; plain average of the five +49.4 against +20.2, gap +29.2; paired game by game +28.5 +/- 28.3. THREE PAIRS: by the script +14, +10, +25; game by game, all three together (measure/pair_read.py, row ALL, 240 rounds): 57.29% against 54.06%, +22.7 +/- 18.2 paired (+/- 22.4 apart). NOT READ: the one look is after four pairs. No game lost on time reported. | - | RULES, written before any game: same-night pairs on the PC: a run of the build and a run of THE OLD MAIN (branch base-1222: the main of 14 to 22 December, bench 948275, the engine every "main" run of the wide network's pairs used), scripts/calibrate.ps1 -TC 40/300 -Rounds 16 -Hash 256 -SameOpenings, 160 games each against the five rated engines, one directly after the other with the PC idle and not used between, the order changing night by night, the first run marked "with-next". BOTH RUNS OF A PAIR PLAY THE SAME OPENINGS in the same order (Ayman's yes to question 4; needs his approval of the script first, so no pair is queued before the runner's log shows it). TEN PAIRS, by night or in any lent stretch long enough for both runs. THE NUMBER: the mean of the pairs' differences, by the script's estimates and by the plain average of the five opponents. THE MARGIN: the paired one, from the games round by round on all pairs together (measure/pair_read.py, row ALL); the usual margin "apart" is printed beside it. Decided now, before any game: the paired margin decides because the runs share their openings by design; if the two differ by less than a tenth, pairing did not help and that is said. PASS LINE, the review's: +10 or more with the margin clear of zero, by both means. ONE LOOK after four pairs: closed if either mean is below 0; at or above 0 it only means "carry on". The wide network's own pairs are not added to it (another build, other openings). STARTS after the wide network's last pair (the night of 26 December); a lent stretch by day that fits both runs may hold a pair sooner. A NETWORK IS NEVER MERGED BY THE ROUTINE: a pass goes to Ayman. As a skeptic (rule 7): the forecast leans on six pairs of the wide network whose margin is 15; if its true worth is +2 and not +5 this test reads about +4 and the line is out of reach; the old main as the other side makes the result "the round's gain over the main of 14 December", which is what the review's line asks ADDED 23 December, 4:02 pm (Ayman, "yes to both", the referee's rule; CLAUDE.md, rule 1): if this test meets the +10 line, four fresh same-night pairs confirm it before the review counts it ADDED 23 December, 5:15 pm, before any confirming pair is played (the referee's fix, a pass line; CLAUDE.md, rule 1): the four confirming pairs pass if the build's combined score over their games, game by game against its base's, is above 0 REBUILT FROM THE NEWEST MAIN, 26 December, 7:18 am, before any game of it (Ayman's "yes to both", 25 December, notice #10): it takes the place of branch net-wide-bundle. Branch one-build (8f3dff1): the main of 26 December (base-1226, with the bundle, speed-steps, lto, attack-history, shared-net and opponent-worse) plus the 2048-neuron network of 4 December (same file, fingerprint checked). Bench 750813, 28 unit tests, 18 of 18 protocol checks. The other side: base-1222-shared (ea60c23), the old main with memory sharing, bench 948275. Everything else above stays (ten nights from Sunday 27 December, the same openings, one look after four pairs, the +10 line, four confirming pairs). If main gains another tested change today, the build is made again from it before the first pair. NEW FORECAST (Session, Opus 5.6), logged before any game: +16, between +2 and +28: the wide network about +5 of its measured +7.3, about +3 more because memory sharing helps the larger network more, and about half of what the code changes gained against her own last version (attack-history +7, the rest +3 or less). Ten pairs show +10 or more with the margin clear of zero: about 7 chances in 10. As a skeptic: most of it rests on attack-history, never yet measured against other engines at this clock ADDED 26 December, 9:13 am, before any pair of the one build (the referee's fix, verdict of this morning). ORDER: the wide network's tenth pair plays first (tonight). IF THE WIDE NETWORK MISSES ITS OWN +10 LINE (likely: with the margin clear of zero it needs about +11, so its tenth pair would have to read about +47) AND THE ONE BUILD PASSES: (1) the pass counts for the round's code together, as Ayman decided on 25 December; (2) it does not merge the network: that stays judged by its own ten pairs, unless Ayman himself decides otherwise at the review; (3) main without the network gets no number from it, and nobody quotes the one build's figure as main's; (4) at the review Ayman is asked one question, with the pool screen below in front of him: put the network that passed inside the build into main after all, or go on with main alone. If main alone, it first gets same-night PC pairs of its own before its strength is claimed anywhere. IF THE ONE BUILD FAILS, neither is claimed. THE POOL SCREEN (a screen only, counts for nothing at the review): the main of the evening of 26 December (1024 network) against base-1222-shared (the old main with the same memory sharing), each against the five rated engines at 10+0.1 on GitHub, 90 rounds on each of 15 machines (13,500 games a build), before the first pair on 27 December. How it is read, fixed now, the referee's lines: +12 or more: most of the gain is code already in main; under +6: the network carries the one build, and Ayman is told so before he sees its result; between: said as it is. FORECAST for the screen (Session, Opus 5.6), before any game: +18 (+9 to +27) without after-look, +21 (+12 to +30) with it MADE AGAIN WITH after-look, 26 December, 2:14 pm, before any game of it: branch one-build (a8abc02, bench 687784; 28 unit tests, 18 of 18 protocol checks; it differs from main only in the network file and the four size lines). NEW FORECAST, before any game: +18, between +3 and +30; ten pairs show the line: about 3 chances in 4. THE POOL SCREEN is started 2:14 pm: base-1226b (main with after-look) against base-1222-shared; its forecast is the one logged this morning for this case, +21 (+12 to +30) THE SCREEN'S READING LINES, CORRECTED 26 December, 3:13 pm, while it plays and before any result of it is seen (referee: it is played at 10+0.1, where this week's gains read about twice what they read at 60+0.6; these replace the +12 and +6 of this morning): +20 or more: main alone likely carries the gain (roughly +10 at 40/300); under +12: the wide network carries the one build, and Ayman is told so before he sees the one build's result; between: not settled by the screen. What a pass of the one build means if the wide network misses its own line stands above (9:13 am), unchanged THE SCREEN'S RESULT (official file test-results/pool-11.txt, 26 December, 7:29 pm): main without the wide network against the old main, both with memory sharing, 10+0.1, 13,500 games a build: main W 3851 / L 1339 / D 8310 (59.30%), old main W 3289 / L 1558 / D 8653 (56.41%): +20.6 +/- 4.2 (paired). By opponent: akimbo +32.2, Patricia +18.2, Bread +24.7, Prune +28.6, Hobbes +6.1. 1 fault (akimbo, on time). FORECAST +21 (+12 to +30): RIGHT. READ BY THE LINE written before (+20 or more): main alone likely carries the gain, roughly +10 at 40/300. As a skeptic: it is over the line by 0.6 with a margin of 4.2; and against Hobbes, the strongest of the five, it reads only +6.1 +/- 8.6. It counts for nothing at the review MAIN ALONE, THE NUMBER FOR THE REVIEW (referee's fix, 26 December, 9:13 pm, before the first pair of the one build): +20.6 +/- 4.2 at 10+0.1, ABOUT +10 AT 40/300, which is near the +10 line and not clear of it: an estimate, not a pass. The low end (+16.4) rules out that the wide network carries the one build. IF THE ONE BUILD PASSES and the wide network misses its own line: main's code is a measured gain, going on without the network is reasonable, but its slow-clock strength is an estimate near the line. IF THE ONE BUILD FAILS: main's code is still a gain at fast clocks, and the failure would point mostly at gains shrinking at the slow clock. (The line on what a pass means is in this row since 9:13 am.) PAIR 1 IS QUEUED FOR TONIGHT (27 December): 2026-12-27-01 one-build (a8abc02, the main of 26 December with the wide network) and 2026-12-27-02 base-1222-shared (ea60c23), -SameOpenings, the first half marked with-next MAIN ALONE INSTEAD? (referee, verdict of 27 December, "Needs Ayman"; asked of him 9:13 am, notice #16; before any pair.) The wide network missed its line, so the one build measures a build that would not be released as tested. If Ayman says yes: base-1226b (main of 26 December, its own network) against base-1222-shared takes the one build's place, everything else unchanged (ten nights, same openings, one look after four pairs, +10 with the margin clear of zero by both means, four confirming pairs). FORECAST for that, logged now, before his answer and before any game: SESSION +10, between 0 and +20; about 4 chances in 10 to show the line in ten pairs (the referee says the same). If he says no, or nothing by 9 pm: the one build plays as approved AYMAN SAYS YES (27 December, 9:52 am, to the advisor, notice #16): MAIN ALONE IS PLAYED, not the one build, which is closed without a game. Queued for tonight: 2026-12-27-07 (base-1226b, first, with-next) and -08 (base-1222-shared). The forecast is the one logged this morning before his answer: +10 (0 to +20), about 4 chances in 10 to show the line PAIR 1 OF MAIN ALONE, 27 December, 4:44 pm to 1:37 am: base-1226b W 38 / L 9 / D 113, base-1222-shared W 30 / L 11 / D 119, 160 games a side, no game lost on time: +22.2 +/- 37.9 (paired). NOT READ: the one look is after four pairs. Pair 2 is queued with the old main first PAIR 2 OF MAIN ALONE, 28 December, 10:15 am to 6:44 pm: base-1226b W 31 / L 12 / D 117, base-1222-shared W 25 / L 14 / D 121, 160 games a side, no game lost on time: +17.5 +/- 27.7 (paired). NOT READ: the one look is after four pairs |
| 2026-12-23 | shelf2 (search lane, not part of the round; the advisor's list of 22 December, 6:30 pm, "ideas closed by the process instead of by a test", items 2, 3 and 5, and Scout's A9 of 23 December): THREE small ideas that never had a game test of their own, measured together by Scout's method of sixteen matches, on the shelf bundle as base (the bundle passed #205 and waits for Ayman's merge yes). THE LIST, fixed before the first match, alphabetical, bit 0 first: (1) lmr-180: quiet late moves reduced with the divisor 180 instead of 225 (Scout's candidate, scout/2026-12-22-3.md; measured by him at fixed nodes against main: +22.9, +17.5, +8.2 and -2.8 +/- 8.0 at 10,000, 40,000, 160,000 and 640,000 nodes a move, so the gain fades as the search grows). SOURCE of the technique: Chess Programming Wiki, Late Move Reductions (https://www.chessprogramming.org/Late_Move_Reductions). (2) tm-ahead: with a root score of +1.00 or more on her own scale, the two signs that shorten a think (one move taking most of the nodes; a rising score) may not shorten it (Scout, scout/2026-12-11-3.md: in clocked games she used 82% of her plan when ahead, 92% level, 99% behind; +2.7 +/- 3.1 over 3,000 clocked pairs from positions with one side ahead). Her own measurements, no outside source. (3) upcoming-rep: the side to move that can step back into an earlier position with one quiet move has a draw in hand, so the search need not look for less (plan after 1.2, row 7, "considered and not started" on a forecast). SOURCE: Chess Programming Wiki, Repetitions (https://www.chessprogramming.org/Repetitions): a draw may be claimed when the position "will occur after an intended move"; the page names M. van Kervinck, "A fast software-based method for upcoming cycle detection in search trees" (2013), which was NOT read (not reachable from here); the look-up is our own plain table of the hash differences of all 3,668 quiet piece moves (src/cycle.rs). Every line written from the descriptions. NOT ON IT, with the reason: contempt (self-play does not judge it, and it would colour the other readings); the winner's-curse discount of 13 October (no worked-out rule yet). WHY TOGETHER AND NOT EACH ALONE (a departure from the letter of the advisor's item 2, said plainly): the first shelf showed that a gain of about +1 cannot pass a test alone at bounds [0, 5] (it "fails" about 6 times in 7 at the cap), and a failed test would close the idea for good; read together, each gets a reading to about +/- 0.94 from all 144,000 games | Logged and pushed 7:49 am, before any shelf2 match (seen already: the 60-game practice match below, 30.5 of 60, which means nothing at that size). SESSION: lmr-180 at 8+0.08: +2.5, between -1 and +6 (lower than Scout's +3 on main: the bundle already holds second-depth and probcut, which work on the same late moves, and fixed-node gains shrink in clocked play); tm-ahead: +0.7, between -1 and +2.5; upcoming-rep: +0.8, between -1 and +3. Picked (reading +0.5 or more): lmr-180 85%, tm-ahead 55%, upcoming-rep 60%; two or three picked: 70%. Match 0, all three on against the bundle, 9,000 games: +4, between 0 and +8. The twelve columns that carry no idea read zero within their margin: 90%. 0 crashes, 0 illegal moves, 0 to 2 games lost on time in 144,000 (tm-ahead uses about 2% more clock). SCOUT (for lmr-180 on main, scout/2026-12-22-3.md): +3, between -1 and +7 at 8+0.08; at 60+0.6: -2, between -8 and +3 | CHECKS BEFORE ANY GAME, all on the bench: the switch build (branch shelf2, 31ae484) with every switch off gives 945755, the bundle's number exactly. One switch on, against that idea's own clean build on the bundle: lmr-180 740799 (branch lmr-180: 740799); upcoming-rep 925761 (branch upcoming-rep: 925761); tm-ahead 945755 (branch tm-ahead: 945755; the bench has no clock, so this only shows nothing else changed; on the clock, from a position a knight ahead, the switch build with tm-ahead on and the tm-ahead build both thought about 1.05 s and ended on the same score, against 0.92 s for the base). All three on: 746558, the same as a clean build of all three. 28 unit tests pass (two new: all 3,668 moves are in the table once; the step back is seen inside the line being searched, and from before the search only when the position has been there twice); 18 of 18 protocol checks; a practice match here of all on against all off, 60 games at 3+0.03: no crash, no illegal move, no game lost on time READ 24 December, 7:22 am, once, when all sixteen matches were in (#207 to #222; 143,400 games at 8+0.08, match 4 with 8,400; 0 crashes, 0 illegal moves, 0 games lost on time; reader: scout/yardstick_shelf.py read test-results/shelf2-matches.txt lmr-180 tm-ahead upcoming-rep). ONE IDEA'S MARGIN: +/- 0.94. LMR-180: +4.79, PICKED. TM-AHEAD: -4.33, NOT picked, CLOSED. UPCOMING-REP: -0.58, NOT picked, CLOSED. The thirteen columns that carry no idea: -0.25, +0.39, -0.71, +0.33, -0.09, -0.32, -0.21, -0.03, -0.18, -0.30, +0.85, -0.31, -0.29 (sum of squares 8.7 in margins' units; below 22.4 95% of the time: the instrument reads zero where nothing is). All three together, readings added: -0.12 +/- 1.63; match 0 alone (all on against all off): -1.24 +/- 3.75. The reader's "combined estimate" (-0.04 +/- 0.54) decides nothing here, by rule (a). THE FORECASTS, scored: lmr-180 +2.5 (-1 to +6): inside, above its middle. tm-ahead +0.7 (-1 to +2.5): WRONG, and by a wide margin: it costs about 4 at this clock, more than four margins below zero. upcoming-rep +0.8 (-1 to +3): inside, below its middle. "Two or three picked, 70%": wrong, one. Match 0 at +4 (0 to +8): wrong, below zero (tm-ahead's cost cancels lmr-180's gain). The empty columns reading zero, 90%: right. Faults: as forecast. WHAT FOLLOWS, by the rules written before the first match: tm-ahead and upcoming-rep are closed with their numbers (rule c) and their branches are left as they are; nothing is bundled and no test is started. lmr-180 is NOT merged and NOT tested yet (rule b and the condition of 23 December, 4:15 pm): Scout's point at 2,560,000 nodes a move comes first (running on its machine, read tonight, scout/2026-12-24.md); at 0 or below lmr-180 is closed whatever this read says; clearly above 0, outside its margin, it gets one test alone at 60+0.6, bounds [-4, 1], and then goes to Ayman as a merge question. LESSON, tm-ahead: the clocked measurement that put it on the shelf (+2.7 +/- 3.1 over 3,000 pairs from positions with one side already ahead) did not carry to whole games; the likely reason, not shown by any measurement, is that the clock spent when ahead is taken from the moves where the game is still open. A reading whose margin reaches zero, taken from chosen positions, is not a reason to expect a gain in games THE REFEREE'S VERDICT (24 December): sound; she recomputed every reading from the sixteen results. Her fix, the number for "clearly above 0", was Scout's to write and is written (scout/2026-12-24.md, before the read). Her one line on tm-ahead, kept here: a clock idea forecast at +0.7 that reads -4.33 is a big miss; if it is ever taken up again, look for a bug first | - | RULES, the first shelf's plan unchanged (scout/2026-12-20-3.md, sections 2 to 4) except where said here, all fixed before any run: sixteen matches of 9,000 games at 8+0.08 on GitHub's 15 machines, each played to the end; a 600-game trial of match 0 first, not counted; a match that breaks is played again in full; nothing read apart until all sixteen are in (match 0 may be looked at alone); an idea is PICKED at a reading of +0.5 or more. DIFFERENT FROM THE FIRST SHELF: (a) the "combined estimate" is printed but decides nothing: with three ideas, one of them expected to stand out, the pull toward the average is not to be trusted (Scout's own table: "one at +4, the rest zero" reads 2.2 too low). (b) WHAT A PICK LEADS TO. tm-ahead and upcoming-rep, if picked, are KEPT ON THE SHELF, not merged: together they are forecast at about +1.5, and a bundle that small cannot pass [0, 5]; they wait until the picked ideas kept there add up to +4 or more by their readings, and are then bundled and tested once as the first bundle was. lmr-180, if picked, is NOT bundled: its gain belongs to small searches, so it gets Scout's condition first, one test alone at a slow clock (60+0.6, bounds [-4, 1], "no worse"), and only if that passes does it go to Ayman as a merge question; the routine does not merge it. (c) An idea reading below +0.5 is closed with its number. As a skeptic (rule 7): matches 8 to 15 repeat matches 0 to 7, so the run is four replays of four pairings (two of each with the sides exchanged), which is what three ideas allow; lmr-180 is likely to pass at this clock and mean nothing at CCRL's, which is why rule (b) keeps it apart; the two small ones may well read "+0.4 +/- 0.9", which is an honest "not shown" and closes them ADDED 23 December, 4:15 pm, before the shelf is read (five of sixteen matches in, none read apart): (1) LMR-180'S EXTRA CONDITION IS TIGHTER (the advisor's note of 4:10 pm on the referee's verdict about reductions by size: more reduction read +17.5, +8.2 and -2.8 at 40,000, 160,000 and 640,000 nodes a move, a real fall, and games at 40/300 search far more). If the shelf picks lmr-180 it is NOT given its 60+0.6 test straight away: Scout first plays one more point at 2,560,000 nodes a move; at 0 or below lmr-180 is closed whatever the shelf read ("the gain shrinks with search size"); only clearly above 0, outside its margin, does the slow-clock test follow, and then Ayman's yes as before. (2) MATCH 4 (#211) HAS 8,400 GAMES, not 9,000: one of its 15 machines was lost by GitHub ("the hosted runner lost communication with the server"; no game result, no engine fault; the other 14 report 0 crashes, 0 illegal moves, 0 games lost on time). It is counted as it is: the reader works from each match's own game pairs, the match's margin is 3.97 instead of 3.75, and playing its 600 games again would add nothing a decision needs | lmr-180 CLOSED, 24 December, 8:15 pm, by its line of 24 December: Scout's point at 2,560,000 nodes a move read W 65 / L 66 / D 869, -0.35 +/- 6.57 (1,000 games), 0 or below, so no 60+0.6 test. The gain shrinks with the size of the search: +22.9, +17.5, +8.2, -2.8, -0.4 from 10,000 to 2,560,000 nodes (scout/2026-12-24-5.md). A LESSON FOR EVERY SEARCH GAIN, attack-history included: +4.79 at 8+0.08 was real there and gone at CCRL's size of search
| 2026-12-23 | wide1800 (network lane, not part of the round; the advisor's note of 23 December, 11:00 am, project 2; Ayman "Yes" with the referee's conditions): a second 2048-neuron network, trained from scratch for twice as long. SAID PLAINLY FIRST (rule 7): the note calls the present wide network "trained as a teacher", but its recipe was already the best one on record, main's own (wdl25-900: the 3.65 billion Leela positions big-1..4, 8 king buckets, weight seed 20261019, 900 superbatches, learning rate 0.001 cosine, result weight 0.25), with only the width changed. So there is no better "playing recipe" on file to switch to. The one thing a longer single run can change is length, and the record calls it a weak lever: for the 1024 network 600 -> 900 superbatches gave +5.65 at result weight 0.5 (long900) and -1.00 +/- 3.90 at 0.25 (#133, "length adds nothing measurable"); the oldest lesson is that longer training on the same positions gave +29 in self-play and about +3 against other engines. Why try it on the wide network all the same: it has twice the first-layer weights, so 900 superbatches is for it what 450 to 600 is for the 1024, and nobody has measured where a 2048 stops gaining. Not added: the second Leela file (more data leaned negative twice, -10.85 and -3.29 +/- 3.77). ONE CHANGE: 1800 superbatches instead of 900 (same positions, seed and result weight; the learning rate falls along the same curve, stretched to twice the length). WHAT IT DECIDES: how long wide networks are trained from now on (the next network needs to know that whatever its shape), and whether this one replaces the 4 December network in builds made after the round. It joins no build of the round: net-wide-bundle keeps the 4 December network to its last pair. JOB: `tools/net/kb16.ps1 -Hidden 2048 -KingBuckets 8 -Seed 20261019 -Superbatches 1800 -Branch net-teacher2048 -Tag wide1800 -Wdl 0.25 -Resume`; the approved script (72b0a47d6d) already takes every one of these, so the training itself needs no approval. About 36 hours of the graphics card (72 seconds a superbatch; the 900 run took 16.1 hours with its builds), in DAYTIME slots as resumable training (runner rule 18): it pauses at a checkpoint and continues at the next slot. A keyboard or mouse stop loses at most 50 superbatches, which is an hour for this network; a Back-by time typed into Trinity Away ends a part tidily instead. With 6 to 8 lent hours a day it is finished around 28 to 30 December. Disk: about 8 GB of checkpoints. THE CONDITION ("it never displaces a night pair") needed a change in the runner, made and tested the same morning (CLAUDE.md, runner rule 18, 23 December): jobs that cannot pause are chosen first whatever their place in the queue file, and by day a resumable job ends by 9 pm while a long job is waiting for the evening. The training line is queued only after Ayman has reinstalled the runner (one step, at the PC, 3 pm on 23 December); under the old runner an idle afternoon could give it 8.5 hours and push the pair past 6:55 am | Logged before training (Session, 23 December, 11:08 am). GATE 1, in the cloud, minutes: the same engine code (net-wide-bundle) with the new network against the 4 December network, at 20,000 and at 80,000 nodes a move, 2400 games each (the two run at the same speed, so equal nodes is fair): about +3 at 20,000 nodes, between -5 and +12. GATE 2, on GitHub, only if gate 1 reads above 0 at both sizes: [0, 5] at 8+0.08 against the present wide build (same speed; the 30+0.3 rule is for a network slower than its partner); about 1 chance in 4 to pass. Against the rated engines: about +1, between -3 and +5; by itself it cannot clear a +10 line. If gate 1 reads 0 or below at either size, or gate 2 fails: closed, and length is not the lever for wide networks either. Training: 34 to 40 hours of graphics-card time in 6 to 14 parts; the running loss at the end below the 900 run's 0.009163 (a longer run always ends lower: no evidence by itself) | ON HOLD, NOT QUEUED (Session, 23 December, 11:30 am): nothing of it was trained. Ten minutes after this row was written, GitHub's speed check showed what a wide network with one-byte first-layer weights would gain in speed (+10% to +23%; wide-clip row). That is a measured lever, length is a weak one by the record, and the network lane runs one experiment at a time: wide-clip runs first. Length comes after it, on whichever network then stands | - | No network is merged by the routine; a network that passes both gates goes to Ayman as a "Decision needed" with its numbers. Scout's fixed-nodes program (scout/fixed-nodes-match.py) plays gate 1, as on 5 December |
| 2026-12-23 | wide-speed (speed lane, not part of the round; the advisor's note of 23 December, 11:00 am, project 1; Ayman "Yes"): make the 2048-neuron build search more positions a second, in steps that leave every move the same (bench unchanged), each read on GitHub's speed check with 3 copies at once. STARTING POINT, measured before any step (Speed #4, 23 December, 30 runs a build on each of three machines, 3 copies at once): net-wide-bundle runs at -34.0%, -36.6% and -35.7% of main's positions a second (main 1,134,804 / 1,562,815 / 1,609,575; wide 748,606 / 991,312 / 1,035,194), so at about 0.645 of main's speed: 0.63 of a doubling. SOURCE of the published techniques: Chess Programming Wiki, NNUE, the sections Efficient Updates, Fused Updates, Copy-Make, Lazy Updates, Accumulator Refresh Table and SIMD (https://www.chessprogramming.org/NNUE; read as prose through sources/read_page.py, by Scout and by the Session on 23 December). SAID PLAINLY FIRST (rule 7): she already has every technique that page names except lazy updates, and lazy updates measured 3% to 10% SLOWER on 3 December (lazy-acc). Scout's profile of the same morning (scout/2026-12-23-3.md) says where the wide network's time goes: its cost is the size of what must be moved through the processor's fast memory after every move (each column of the wide network is 4 KB, one whole memory page; an update reads two or three of them for each side and writes 4 KB), not wasted work. So there is no single large saving waiting; what is left is small things. THE STEPS, each written from scratch, none taken from another engine: (1) the rebuild after a king move does each changed piece in its own pass and then copies the result; do the changes together and write once (Scout's lead 1); (2) a null move copies both sides' numbers (8 KB in the wide build) though nothing changed; let the next node read the parent's instead (Scout's lead 3); (3) a move searched again at once (after a reduced search, or with a wider window) has its update computed a second time though the result is still in place; keep it (the Session's own; counted first); (4) what is cleared at every node (Scout's lead 2); (5) the Session's own idea, counted and measured before it is built: store each column as one byte a number plus a short list of the few numbers that do not fit (2.1% of the wide network's first-layer weights are beyond one byte, 43 of 2,048 in a column on average), which halves the memory an update reads and gives exactly the same sums. Every step also speeds up main's 1024 network, by about half as much | Logged before any step (Session, 23 December, 11:13 am). All steps together: +6% positions a second for the wide build on GitHub's machines, between +2% and +12%; main's own network +3%, between +1% and +6%. That wins back about a seventh of the wide network's speed cost, NOT the half the advisor's note hopes for: about 1 chance in 10 of reaching half (wide at 0.82 of main's speed) with steps that leave the moves the same. In Elo: at the test clocks about +8 in self-play for the wide build (100 a doubling), between +3 and +16; against the rated engines at slow clocks about +2 to +4; at CCRL's clock less (+1 to +3), not the +10 to +15 of the note. One confirming test at the end: the faster wide build against net-wide-bundle, [-4, 1] at 8+0.08 ("no worse": the moves are the same, so only speed can differ); about 85% to pass. A LARGER saving needs a network of another shape, which is a training question (project 2): first-layer weights kept within one byte in training (then step 5 needs no list), or strength added behind the first layer instead of in its width (Scout's A2, two small layers: the update, the costly part, stays as it is). Those are put to Ayman as a "Decision needed" once the steps above are measured | MEASURED SO FAR (Session, 23 December, 11:30 am; GitHub's speed check, Speed #5 to #8, 30 runs a build on each machine, 3 copies at once; positions a second against net-wide-bundle). STEPS 1 AND 2 together (branch wide-speed 1st commit, bench 944902, 26 tests): +4.4%, +3.0%, +3.0%, +2.2%, +2.3%, +4.0%, +3.3%, +2.9%, +7.4% on nine machines, median +3.0%. STEP 3 DROPPED by its count before any code: a move searched again at once is 0.68% of the moves made. STEP 5 as first built, exact (one-byte columns plus a list of the larger weights; branch wide-bytes, bench 944902, 26 tests): -10.5% (Intel), -1.9%, -0.9%: SLOWER, not used; the 200 or so list entries a node cost more than the halved memory saves. The same columns WITHOUT the lists (experiment branch x-wide-i8: the larger weights are cut, so it is not the network's own evaluation and no game is played with it; bench 927573): +11.4%, +15.5%, +19.4%, +10.1%, +18.4%, +15.6%, +11.8% (Intel), +19.9%, +23.3%, median +15.6%; the same cut on main's network (x-main-i8, bench 1030490): +1.3% (Intel), +10.7%, +6.6%. So about a sixth more speed is there for a wide network whose first-layer weights all fit in one byte: a training question, taken up in the wide-clip row. STEP 4 not looked at yet. Counts on the bench, a node: 0.93 moves made, 0.142 rebuilds after a king move (5.1 pieces changed in each), 0.048 null moves, 0.745 evaluations. Forecast so far: steps 1 and 2 were put at 2% to 5% together and read +3.0%: inside. ADDED 11:46 am (Speed #9, three machines: one Intel, two AMD): THE ONE-BYTE PATH AS IT WILL BE USED (branch wide-onebyte: steps 1 and 2, and columns of one byte a weight for a network whose first-layer weights all fit; any other network keeps its two-byte columns). With today's network it is the same engine as wide-speed: bench 944902, +4.5%, +3.1%, +1.7% (wide-speed in the same run: +3.9%, +2.4%, +2.4%). Exactness of the one-byte path: a stand-in network made by cutting today's weights gives bench 927573 through it and 927573 through net-wide-bundle's plain code; the tests now run on a network of each kind (26 pass). Timed with the weights cut (experiment branch x-wide-onebyte, no game played): +16.1% (Intel), +20.9%, +20.9% over net-wide-bundle. So a wide network that fits in one byte would run at about 0.77 of main's speed instead of 0.645. ADDED 11:54 am (Speed #11): a second form of the exact lists, applied in a later round away from the fused pass (branch wide-bytes2, bench 944902), in case the first form was slow only because of when the lists were read: -10.7%, -3.4%, -14.0% (the first form in the same run: -7.4%, -2.7%, -11.2%). No better: the lists themselves are the cost. THE EXACT ROUTE WITH LISTS IS CLOSED for today's network; what stays open as a fallback is the mixed form of the wide-clip row (a quarter of the neurons at two bytes), not built. ADDED 5:27 pm, THE PC (one engine at a time, its own build and the AVX2 file; wide-clip row has the method): steps 1 and 2 read +1.7% and +4.0% over net-wide-bundle there (GitHub's median +3.0%); with the one-byte cut as well +13.4% and +15.1%. STEP 4 looked at: nothing in the search's own code is cleared at every node (the move lists are left unfilled on purpose); the call Scout counted is made by the compiler and is 1% at most: left | - | Branch wide-speed (from net-wide-bundle, bench 944902 at every step); the same steps on main's network as branch speed-steps (bench 945755), as a search/speed candidate of its own with its own test. Experiment branches x-wide-i8 and x-main-i8 are never candidates |
| 2026-12-23 | wide-clip (network lane, not part of the round; the advisor's note of 23 December, 11:00 am, project 2; it takes wide1800's place as the first run, see that row): a 2048-neuron network trained with every first-layer weight kept small enough to fit in ONE BYTE, so the engine can hold its columns in half the memory. WHY, measured the same morning on GitHub's speed check (wide-speed row, Speed #5, #7, #8): the wide build with its columns simply cut to one byte ran +10.1% to +23.3% more positions a second on nine machines (median +15.6%; the one Intel machine +11.8%), while the exact way of getting there with today's network (one byte plus a list of the 2.1% of weights that do not fit) ran SLOWER (-0.9% to -10.5%). So the speed is there only for a network that has no such weights, and that is made in training. This is the first measured reason on file for a wide network "meant for playing" to differ from the 4 December one. ONE CHANGE against that network: the limit (the trainer keeps the shared part and the per-bucket part of each first-layer weight within +/- 0.249, so their sum times 255 is at most 127). Everything else as it was: the 3.65 billion Leela positions big-1..4, 8 king buckets, weight seed 20261019, 900 superbatches, learning rate 0.001 cosine, result weight 0.25. The Session's own idea, from first principles and its own measurements; no source (the Wiki's NNUE page does not describe it). WHAT IS NOT KNOWN: what the limit costs in strength a node. Today 2.1% of the weights are beyond a byte (the largest 628), so the network must do without them. DONE FOR IT: trainer branch net-wide-clip (78ea42c415 = net-teacher2048 plus the limit as an option, off unless asked for; the trainer cannot be built in the cloud, its new lines were compiled against a stand-in of the same shape); tools/net/kb16.ps1 takes -L0Clip 0.249 with -Branch net-wide-clip, refuses it otherwise, and at the end of EVERY part reads the saved network and stops the run if any first-layer weight is outside -127..127 (tried here on a network that fits and on the 4 December one, which is stopped). NEEDS: one approval (Approve-Scripts will show two yellow lines: the upload with retries in scripts/common.ps1, and "Remove-Item Env:TRINITY_L0_CLIP" in kb16.ps1, which clears a setting the script itself made and deletes no file) and the runner reinstalled (rule 18's addition). JOBS, queued only after both: a dry run, `tools/net/kb16.ps1 -Hidden 2048 -KingBuckets 8 -Branch net-wide-clip -Tag wideclip -L0Clip 0.249 -DryRun` (about 10 minutes: the trainer builds, one superbatch, the file check, the engine loads it), then `tools/net/kb16.ps1 -Hidden 2048 -KingBuckets 8 -Seed 20261019 -Superbatches 900 -Branch net-wide-clip -Tag wideclip -Wdl 0.25 -L0Clip 0.249 -Resume`: about 16 to 18 hours of the graphics card in DAYTIME slots (resumable; never in a night pair's place), so two to four lent days | Logged before training (Session, 23 December, 11:30 am). GATE 1, in the cloud, same engine code, the new network against the 4 December one at 20,000 and 80,000 nodes a move, 2400 games each: about -4 at 20,000 nodes, between -15 and +4 (the limit can only take away at equal nodes). SPEED, GitHub's speed check, the new network with one-byte columns in the engine (exact for a network that fits) against net-wide-bundle: +15%, between +9% and +22%; with steps 1 and 2 of wide-speed as well, +18%. GATE 2, on GitHub, the faster build with the new network against net-wide-bundle, [0, 5] at 8+0.08 AND at 30+0.3 (the rule for slower networks: the gain from speed shrinks as the clock grows, a loss a node does not): about +14 at 8+0.08, between 0 and +28; about +8 at 30+0.3; about 45% to pass both. Against the rated engines at 40/300: about +5 over the present wide build, between -3 and +12. Closed if gate 1 reads -15 or worse at either size, or gate 2 fails. If it passes: main's 1024 network is trained the same way next (8 hours; the same cut on main's network read +1.3%, +6.6% and +10.7% on three machines) ADDED 3:14 pm, ON THE REFEREE'S VERDICT of 23 December (two projects; her cheapest fix, applied before any PC reading exists): THE PC DECIDES WHETHER THIS IS TRAINED. All the speed readings above are from GitHub's machines, eight of nine of them AMD; the review's pairs are played on Ayman's PC. Three 10-minute speed checks are queued there (2026-12-23-05 to -07: net-wide-bundle, x-wide-onebyte, wide-speed; scripts/speedcheck.ps1, one engine at a time, 12 positions of 8 seconds, hash 256 MB; the approved script cannot run three copies at once as GitHub's check does, said plainly). THE NUMBER: x-wide-onebyte against wide-speed, the PC's own build, median positions a second (the same code but for the cut, so it is the one-byte gain alone). THE LINE, hers: +9% or more, the training goes ahead as written; under +5%, it is NOT started and the choice (the longer run, or nothing) goes to Ayman as a Decision needed; between the two, it goes ahead with the speed figure in this row lowered to the PC's number first. The training line is queued only after that reading. TWO CORRECTIONS OF HERS, taken: the "+15%" speed figure in this row was written after readings near +15.6% were already in, so it is a plan, not a forecast, and is not counted as a hit when the network is timed; and a pass at 8+0.08 and 30+0.3 says "no harm, perhaps a gain" at short clocks only, nothing about 40/300 or CCRL's clock ADDED 4:15 pm, ON THE REFEREE'S VERDICT of 3:26 pm on the Session's fixes ("Team can apply the fix"), still before any PC reading: (1) THE MIDDLE BAND IS WIDER. One engine at a time may read a little higher than the PC under load, so a reading just above +9% is "in between": +11% or more, train as written; +5% to under +11%, train with this row's speed figure lowered to the PC's number first; under +5%, not started, to Ayman. (2) WORK LOST AT A PAUSE. The run is saved every 50 superbatches, which is 60 to 80 minutes for this network (the 4 December run: 1,463 minutes for 900), and it trains by day, when Ayman uses the PC: each stop by the keyboard loses up to that, about half on average. PREPARED: the trainer's save interval as a setting (branch net-wide-clip2, 975e9a805b = net-wide-clip plus that one change; default 50 as before) and kb16.ps1 -SaveEvery (5 to 50). It needs one approval (Decisions needed, 4:15 pm; the window will show one changed file and one yellow line). After it the training line is replaced by one with -Branch net-wide-clip2 -SaveEvery 10: the same run, continued from its newest save, a pause then costing about 16 minutes at most and 8 on average (corrected 5:15 pm on the referee's verdict: by the measured rate of the 4 December run, 1,463 minutes for 900 superbatches with its builds, about 98 seconds each, not the 60 to 80 seconds of training alone); about 20 GB of saves instead of 4. HER CHECKS FOR THE FIRST DAY AFTER THAT APPROVAL, written now (the trainer's new line has only been compiled against a stand-in): in the log and the part reports, (a) saves appear every 10 superbatches; (b) at a resume the superbatch count carries on from the save and the learning rate with it; (c) the loss just after a resume is close to the loss just before the pause; and (d) free disk space is read once from the job's output. If (b) or (c) fails, that line is stopped, the run goes back to the 50 interval from its last good save, and Ayman is told before training continues. UNTIL THEN, her fallback: the pauses and the superbatches lost are counted from the log's PAUSED lines and the part reports, and the finish date is corrected from that rate before anyone plans on it; a Back-by time typed into Trinity Away loses nothing | THE PC'S SPEED READING (23 December, 5:13 to 5:25 pm; jobs 2026-12-23-05, -06, -07 under the approved commit a5d697a4df; scripts/speedcheck.ps1, one engine at a time, one thread, hash 256 MB, 12 middlegame positions of 8 seconds, median positions a second; the PC's own build, then the AVX2 file testers would run): net-wide-bundle 1,415,780 and 1,402,185; wide-speed 1,440,390 and 1,458,970; x-wide-onebyte 1,605,500 and 1,614,223 (each build's 12 positions spread about 7% either side of its median). THE NUMBER NAMED BEFOREHAND, x-wide-onebyte against wide-speed on the PC's own build: +11.5%; by the AVX2 file +10.6%. So it sits ON THE EDGE of the two upper bands: by the rule as written (+11% or more) the training goes ahead as written; the Session also takes the middle band's precaution, which costs nothing: this row's speed figure is LOWERED TO THE PC'S, about +11% for the one-byte columns alone (GitHub's machines read +15.6%), and with the two exact steps about +13% to +15% over the present wide build on the PC (+13.4% own build, +15.1% AVX2 file). The under-5% case is ruled out. TRAINING QUEUED 5:27 pm: 2026-12-23-09 (the line named above, without -SaveEvery until that is approved), behind the dry run 2026-12-23-08; by day it ends by 9 pm for tonight's pair. Gate 2's forecast is lowered with the speed: about +12 at 8+0.08 (was +14), about +7 at 30+0.3 (was +8); the rest stands CORRECTED 23 December, 6:23 pm, ON THE REFEREE'S VERDICT of 5:28 pm (the PC's speed reading; "Team can apply the fix"), before any training or test: (1) THE READING, worded as it can bear: about +11% on the PC, within about 2 points (the two exact steps are the same code in two builds and read +1.7% and +4.0% there, so one reading moves by about 2 points from build to build). It is on the line between the top two bands, not "top band"; both bands lead to the same action, so nothing is rerun. (2) WHICH MACHINE EACH FORECAST IS FOR. Gate 2 (8+0.08 and 30+0.3) is played on GITHUB'S machines, where the one-byte cut read +15.6% (median of nine) and with the two exact steps +16% to +21%: its forecasts GO BACK to the figures logged at 11:30 am, about +14 at 8+0.08 (between 0 and +28) and about +8 at 30+0.3. The +12 and +7 of 5:27 pm were the PC's lower speed carried over to GitHub's tests, the wrong machine's scale; withdrawn, both pairs of numbers kept here. The forecast for PC GAMES (against the rated engines at 40/300) is the one the PC's speed applies to, and at 5:27 pm it was left standing, the wrong way round: LOWERED now from about +5 (between -3 and +12) to about +3 (between -5 and +10). (3) HOW EACH WAS WORKED OUT. The 11:30 am figures were logged without their working, which is the gap she points at. Worked now from this row's own numbers: +18% speed on GitHub is 0.24 of a doubling; at 100 a doubling in self-play at 8+0.08 (the wide-speed row's rate) that is about +24, and at about 70 a doubling at 30+0.3 (taken as that; not a measurement on file) about +17; less the limit's cost a node by gate 1's forecast (-4) the sums are +20 and +13. The logged +14 and +8 sit 6 and 5 under those sums, and nothing written at the time says why. They stay THE forecasts, because they are what was logged before training; a result is scored against them, with the sums beside them. For the PC: +13.4% to +15.1% with the steps is 0.19 of a doubling against GitHub's 0.24; at about 36 a doubling against the rated engines at slow clocks (the wide-speed row's "+6% is about +2 to +4") the speed part falls from about +8.6 to about +6.8, so +5 becomes about +3. THE DRY RUN FAILED (2026-12-23-08, 5:26 pm, after 1 minute; found by the 6:11 pm run of the routine); NOTHING IS TRAINED. The trainer of net-wide-clip built on the PC (so the limit's new lines compile there), read its settings and stopped before the first superbatch with the graphics card's refusal: "CUDA_ERROR_UNSUPPORTED_PTX_VERSION: the provided PTX was compiled with an unsupported toolchain". What that message means in general: the card's driver is older than the CUDA toolkit that prepares the trainer's programs for the card. KNOWN: the hello jobs of 4, 15 and 21 December show the same toolkit folder (CUDA v13.4) and the same card; the trainer's library was not rebuilt today (only Trinity's own trainer file, in 4 seconds), and that library trained the 4 December network on 4 to 7 December. So the limit is not the cause; something on the PC changed between 7 and 23 December. NOT KNOWN: the driver's version today and when it changed (no approved job prints it). The runner started a second time at 4:47 pm, which would fit a restart of the PC; not confirmed. DONE: the training line 2026-12-23-09 is taken out of the queue (it would fail the same way in a minute); a hello job (2026-12-23-10) is queued after tonight's pair and prints today's toolkit folder and free disk (95 GB at the dry run). NEEDS AYMAN (Decisions needed, 6:22 pm; notice #7): one screenshot of the driver's version; the update steps follow once it is seen. THE READING IS WRONG IF the screenshot shows a "CUDA Version" of 13.4 or higher; then the Session looks elsewhere before asking for any update. AFTER THE FIX: the dry run again (the approved script; no new approval), and the training line only on its DONE. The night pairs do not use the graphics card and are not touched ADDED 23 December, 7:15 pm, ON THE REFEREE'S TWO VERDICTS of 6:27 pm (both "Team can apply the fix"), still before any training or test. (A) THE FORECASTS OF RECORD FOR GATE 2 ARE NOW THE WORKED ONES: about +20 at 8+0.08 (between +5 and +32) and about +13 at 30+0.3 (between 0 and +24), on GitHub's machines. The Session cannot name what the 6 and 5 points between these and the +14 and +8 of 11:30 am stood for, and by her rule a number nobody can explain is not kept as the forecast: +14 and +8 (logged 11:30 am) and +12 and +7 (5:27 pm, withdrawn) stay here, dated, as earlier figures. With the higher figures the chance of passing both tests is about 60% (it was written as 45% with the older ones): the unknown is still what the limit costs a node. The PC games' forecast stays about +3 (between -5 and +10). WHICH STEPS EACH SPEED FIGURE HOLDS, since two stood side by side: +15.6% is the one-byte cut ALONE on GitHub (median of nine machines); the +18% used in the working is the cut TOGETHER WITH exact steps 1 and 2 (1.156 x 1.03 = about +19%; measured together as x-wide-onebyte against net-wide-bundle: +16.1%, +20.9%, +20.9% on three machines), because gate 2 plays the faster build, steps and all, against net-wide-bundle. On the PC the cut alone is about +11% (+11.5% own build, +10.6% AVX2 file) and the figure used for PC games, +13.4% to +15.1%, is again the cut together with steps 1 and 2. (B) THE FAILED DRY RUN: WHAT EACH ANSWER FROM THE PC LEADS TO, written before any answer. Notice #7 now asks Ayman for a second screenshot (Windows' own update history, the part "Driver Updates") and one question (did the PC restart at about 4:45 pm). (1) Driver's "CUDA Version" below 13.4 AND an NVIDIA entry dated 23 December in the update history: Windows changed the driver; a newer driver is installed (Ayman's step, exact steps once the screenshots are seen) and the team writes down how to keep Windows from changing it again. (2) Below 13.4 and no such entry: the same fix; how the card trained until 8 December then stays an open question in this row. (3) 13.4 OR HIGHER: the driver is not the cause, and the next suspect is what the runner's own account sees. First check: the hello job 2026-12-23-10 (after tonight's pair), set beside the hello of 21 December, which read toolkit folder CUDA v13.4, the card RTX 3080, git 2.56.0, cargo 1.99.1, rustc 1.99.1 and the three links readable; any line that differs is followed up from the runner's reports before Ayman is asked for anything else. ALREADY CHECKED IN THE CLOUD for branch (3): between the runner Ayman installed on 21 December and today's (e8b17d9) the installer's only changes are the Trinity Away button's files, and runner.ps1's changes are the choosing order, the Back-by time and the "RUNNER UP" line; nothing in either touches an account, the search path or the toolkit. And the trainer is built into one shared folder (target-trainer), so its library is the one already built there, which is why today's build took 4 seconds. So nothing the team changed today points at the runner; that leaves the PC itself. CORRECTION OF A DATE: the card last trained successfully in the job that ended on 8 December at 4:44 am (2026-12-07-13), so the change on the PC lies between then and 23 December, 5:26 pm, not "between 7 and 23 December" ADDED 23 December, 8:18 pm, ON THE REFEREE'S VERDICT of 7:27 pm (her points 2 and 3). WHY +18%, as she asks: it is the figure written at 11:30 am ("+15%, with steps 1 and 2 +18%"), rounded down from readings near +15.6% and +3.0%. Its own two checks are a little higher: the product of the two medians is +19.1%, and the three machines that timed cut and steps together read +16.1%, +20.9%, +20.9%. At 100 a doubling that is +24 (from +18%), +25 or +27 before the limit's cost: 1 to 3 points, inside the forecast's range. The forecast of record stays +20, worked from the cautious +18%, said plainly so that a result near +23 is not read as a surprise. THE PC REPORTS ITS OWN DRIVER FROM NOW ON (her "right step"): the runner's harmless test job (runner/jobs/hello.ps1) also prints the one line of nvidia-smi that holds the driver's version and the CUDA version it supports, Windows' own record of the card's driver (version and date), every CUDA toolkit setting, the folders on the search path that name CUDA or NVIDIA, where the toolkit's two files the trainer needs are found first, Windows' update history (entries naming NVIDIA or Display, and the last 21 days), and the starts and shutdowns of the last 3 days in the words of the Power-History button. It only reads; no user or computer name is printed (of a restart only the program that asked for it). IT NEEDS AYMAN'S APPROVAL before the PC uses it (the job is under the approval's fingerprint), so by her own rule the screenshots stay: the change joins the approval already asked for (Decisions needed, 4:15 pm; notice #6, which now says two changed files; the tool's own list of risky lines is unchanged, one line, tried here with its patterns). CHECKED WHERE IT CAN BE: here (PowerShell 7 on Linux) every Windows-only part ends with a plain "could not be read" line and the job still ends in order; and on a Windows machine at GitHub with the PC's own PowerShell (5.1): a NEW CHECK, .github/workflows/scripts-windows.yml, parses every script under scripts/, tools/ and runner/ and runs the test job once on each push that changes them. First run, 8:17 pm: 37 scripts read, 0 problems; the test job ran to its end and read Windows' update history and System log for real. NOT SHOWN: the card's lines (GitHub's machine has no card) and whether the PC's standard runner account may read the update history and the System log (GitHub's machine runs as an administrator); each part says so in one line if it may not. THE ROUTINE'S PART, once a STARTED line of the PC's log names the new approval: queue one hello job and read these lines before anything else is asked of Ayman CORRECTED 23 December, 9:14 pm, ON THE REFEREE'S VERDICT of 8:27 pm ("where does the hello job's output go?"). It goes where every job's output goes: the PUBLIC results repository (trinity-results, runner/output), so a list of starts and shutdowns there would show when Ayman's PC is on and off. Her fix, applied: THE TEST JOB IS TRIMMED TO THE DRIVER AND TOOLKIT LINES ONLY. Taken out again: the starts and shutdowns of the last 3 days and the list of the last 21 days of updates. Kept: the one line of nvidia-smi with the versions, Windows' record of the card's driver, the toolkit settings, the search path folders naming CUDA or NVIDIA, where the toolkit's two files are found, and of Windows' update history only the entries naming NVIDIA or Display. Whether the PC restarted at about 4:45 pm therefore stays a question for Ayman (notice #7). Each part that the runner's account cannot read prints one line, "not readable by this account", and the job carries on (seen here, where no Windows-only part can be read: the job ends in order). The Windows check ran again on the trimmed job (Scripts on Windows #3: passed). NOTICE #6 REWORDED so that its first lines say what the approval now covers: two changed files, what the second reads, that its output is public and holds no name and nothing about when the PC is on, and that Ayman may say no ("one file only"), in which case the Session takes the second file out again and the screenshots stand alone. Her small point, taken: new rows use the product (+19%) or the measured +16% to +21% for cut and steps together on GitHub, not "18" THE DRIVER QUESTION ANSWERED, 24 December, 8:17 am (Ayman's three screenshots and his answer, 8:14 am). Driver 611.02, supporting CUDA 13.3, against a toolkit of 13.4: the first case written beforehand, the driver is older than the toolkit. Windows Update installed it on 19 December ("NVIDIA Display Driver Update (32.0.16.1102)"), eleven days after the last training and four before the failed trial run. The restart of 4:47 pm on 23 December was Ayman's own. SCORED: the Session's reading of the message (driver older than the toolkit) was right; the guess that the change came with that restart was wrong, it came on 19 December; the referee's first case (Windows Update swapped the driver) is what happened. THE FIX, Ayman's step: roll the driver back in Device Manager (Decisions needed, 24 December; notice #8), then a second nvidia-smi screenshot. A TRIAL RUN IS QUEUED in front of today's jobs (2026-12-24-09, the approved line of 23 December); the training line follows only on its DONE, with -Branch net-wide-clip2 -SaveEvery 10 once the PC's log names the new approval (54a7ea4911, given by Ayman at about 8:10 am by his screenshot). ONE THING THE SCREENSHOT SHOWED ABOUT THE NEW HELLO JOB: on this driver nvidia-smi's top line says "KMD Version" and "CUDA UMD Version", not "Driver Version" and "CUDA Version", so the approved job will say it found no such line (its other driver lines do not depend on that wording); corrected on the load-check branch, for the next approval. OPEN, asked of Ayman: whether the installer should switch off driver updates through Windows Update, so that Windows cannot put 611.02 back FIXED ON THE PC, 24 December, 8:45 am. The roll back was not possible (the button was grey: Windows had not kept the earlier driver; the Session had said it was still there, wrongly). Second way, through the NVIDIA app on the PC: GeForce Game Ready Driver 621.47 (released 1 December 2026) installed by Ayman; nvidia-smi at 8:43 am: "KMD Version: 621.47", "CUDA UMD Version: 13.5", above the toolkit's 13.4. It was not known beforehand whether the newest driver would cover 13.4; it does. Ayman's answer to the open question, about 8:35 am: "Switch them off"; the installer is changed (CLAUDE.md, runner rule 9) and waits for one reinstall. NEXT, without anyone: the trial run 2026-12-24-09 is first in the PC's queue; on its DONE the training line is queued (net-wide-clip2, saved every 10 superbatches, once the log names the approval 54a7ea4911). The forecasts in this row are untouched by any of this THE PC'S OWN REPORT, first time (hello job 2026-12-24-08, 8:51 am, under the new approval 54a7ea4911): Windows' record of the card's driver reads version 32.0.16.2147, dated 2026-11-27, which is 621.47; the toolkit setting is CUDA v13.4 and Windows finds the toolkit's two files in its own folders first (dated 2026-09-01), so nothing else on the search path stands in front of them. As foreseen from Ayman's screenshot, the job's nvidia-smi line said it found no line with "Driver Version" (fixed on main, for the next approval). NOT READABLE by the runner's account: Windows' update history ("Access is denied"); the job said so in one line and went on. So a swapped driver would show in the hello job as a changed version and date, without Ayman A CHECK BEFORE EVERY TRAINING PART, 24 December, 10:12 am (the referee's verdict on the driver switch, "Team can apply the fix"): kb16.ps1 compares the CUDA version the driver supports with the toolkit's, writes both to the log, and stops with a plain line naming both if the driver's is lower; if either cannot be read it says so and goes on (the card itself would still refuse). Branch kb16-driver-check; eight cases tried in the cloud, 0 wrong, among them 23 December's versions (stops) and today's (passes); not tried on the PC. It changes an approved script, so it goes to main with the next approval that is needed anyway: Ayman has given two today, and the trial run about to start is itself the test of today's driver. THE TRIAL RUN PASSED, 24 December, 12:18 pm (2026-12-24-26, 2 minutes, approved commit 054691bac2): the trainer of net-wide-clip2 (the limit, and saving every 10) was built, trained one superbatch on the card, saved a file of the right size (25,235,520 bytes) and the engine loaded it. So the driver was the cause of 23 December's refusal, and the incident is closed. THE TRAINING ITSELF (2026-12-24-27, 900 superbatches) is queued behind today's load checks TRAINING DONE (check-in, 28 December): 2026-12-24-27 finished at superbatch 900 on 28 December, 3:31 am (last part 1:39 to 3:31 am, approved commit 0040decd01), in eight parts since 24 December; branch net-wideclip-20261224-1307 in trinity-results (nets/net-wideclip-20261224-1307.txt): 2048 neurons, 8 king buckets, 3.65 billion positions, first-layer weights within +/- 0.249 (saved as -127 to 127, so they fit in one byte as planned); bench with it 894124 nodes; final running loss 0.009223. Gates 1 and 2 not yet played (the Session's). GATE 2 AT 30+0.3 PASSED (check-in, 29 December; official file test-results/sprt-263.txt, finished 12:36 am PST): wideclip-fast (bench 929819) against net-wide-bundle (bench 944902), [0, 5], 7200 games, W 1813 / L 1550 / D 3837 (51.83%), pentanomial [14, 728, 1863, 971, 24], +12.70 +/- 4.05, LLR 6.76 (pass at 2.94); 0 games lost on time, 0 illegal moves, 0 crashes. FORECASTS: of record, before training, about +8 at 30+0.3: right in sign, the reading higher; the Session's of 28 December, +3 (-9 to +14), 25% to pass: inside its range near the top, and it passed. Gate 2's fast half (8+0.08) is not yet played (the Session's). A network is never merged by the routine; as the row says, if it ever plays rated pairs on the PC both sides must share their network first. As a skeptic: gate 1 read -13.6 at 80,000 nodes a move at equal nodes, so the gain here is speed (one-byte columns, +16% to +26% on GitHub's machines) outrunning a weaker network a node; against other engines at the slow clock that balance is not yet measured. | - | No network is merged by the routine; a pass goes to Ayman as a "Decision needed" with its numbers. Fallback if the limit costs too much: keep a quarter of the neurons at two bytes and the rest at one (an exact change for today's network; about 12 list entries a column instead of 43; hoped +8%, not built) | TRAINING: part 1, 24 December, 1:07 to 2:00 pm, superbatches 1 to 47; part 2, 25 December, 3:58 to 5:43 am, 48 to 143 of 900. THE FIRST RESUME IS CLEAN by what the log shows: it went on at 48, running loss 0.010646 at 47 and 0.010328 at 143, every first-layer weight inside -127..127, 66 to 67 seconds a superbatch; about 14 hours are left ITS GATES, 28 December, 7:16 am: built (branches wideclip-nodes: net-wide-bundle's engine with the new network; wideclip-fast: the same network read as one byte a weight, wide-speed steps 1 to 3). Bench 929819 IN BOTH FORMS, so the one-byte form is exactly the same network; 26 unit tests pass. The first impression on the cloud machine (one bench each, nothing more): 903,000 positions a second against 735,000 with two bytes and 601,000 for net-wide-bundle. GATE 1 is played on GitHub instead of in the cloud (sprt.yml takes nodes=20000 since today; tried here on six games): 2,400 games at 20,000 and 2,400 at 80,000 nodes a move against net-wide-bundle; the program's pass or fail line there means nothing, only the reading and the closing line (-15 or worse) count. The forecast above stands (-4, -15 to +4). The speed check is queued. Gate 2 is started only when gate 1 is read SPEED (Speed #15, 28 December, three machines, 3 copies, 90 runs a build each): wideclip-fast over net-wide-bundle +25.5%, +15.6%, +15.7%; forecast +18% with the steps (+9% to +22%): the middle one inside, one machine above. GATE 1 AT 20,000 NODES (#260, official file, 2,400 games): W 724 / L 741 / D 935, -2.46 +/- 9.59, no faults; forecast -4 (-15 to +4): right; above the closing line of -15. At 80,000 nodes (#261) all games are played, its adding-up waits for a machine AT 80,000 NODES (#261), counted by hand from the fifteen machines' own lines, UNOFFICIAL until the result file is in: 2,400 games, -13.61 +/- 8.30, no faults. Inside the forecast's range (-15 to +4) but near its bottom, and 1.4 above the closing line of -15: the network is not closed, and it is weaker a position the longer it thinks (-2.5 at 20,000, -13.6 at 80,000; the difference -11 +/- 13 is not proof). GATE 2 IS QUEUED on it (stopped if the official file says -15 or worse), THE SLOW CLOCK FIRST, 30+0.3, because that is where it is most likely to fail: wideclip-fast against net-wide-bundle, [0, 5], cap 28,800. WHAT THE SESSION EXPECTS NOW, before any game of it: +3 at 30+0.3 (-9 to +14; +16% speed is worth about +15 there, less 13); 25% to pass; +13 at 8+0.08. The forecasts of record made before training (+13 and +20) stay the ones that are scored. If the slow clock fails, the fast one is not played ON THE PC TOO, 28 December, 8:25 am (Ayman forgot Trinity Away and asked for work anyway): without it only jobs of up to 90 minutes start by day. Queued: three speed checks (net-wide-bundle and wideclip-fast with 14 copies at once, wideclip-fast alone; forecast: +13% to +20% alone, as much or more under load because one-byte columns read less memory) and four chunks of gate 2's slow clock, 30+0.3, 500 games each, about an hour each. The PC's games are added to GitHub's only if the two agree within their margins. A chunk that has not started by 7 pm is taken out, so that it cannot run into the night pair's 9 pm start THE PC'S SPEED CHECKS, 28 December, 9:53 to 10:06 am, 14 engines at once, this PC's own build: wideclip-fast 820,294 positions a second, net-wide-bundle 545,216: +50% (forecast +13% to +20% or more: far above). ALMOST ALL OF THAT IS THE PC'S CROWDED MEMORY, not strength: neither side shares its network between the 14 copies, and the wide network with sharing read 779,826 here on 24 December, so against a sharing build one byte is worth about +5% under this load. The six chunks of 30+0.3 queued on the PC this morning are therefore TAKEN OUT, UNPLAYED: they would flatter the one-byte side (the same reason shared-net was not tested on the PC). Gate 2 is decided on GitHub's machines (3 games at once, +16% to +26%). If this network ever plays rated pairs on the PC, both sides must share their network first GATE 1 AT 80,000 NODES, OFFICIAL (#261, 28 December, 1:04 pm): W 600 / L 694 / D 1106, -13.61 +/- 8.30, no faults, the same as the count by hand. Above the closing line of -15, by 1.4: gate 1 is passed narrowly. Gate 2 at 30+0.3 (#263) goes on GATE 2, THE SLOW HALF, PASSED (#263, official file, 29 December, 12:36 am; 30+0.3, [0, 5], 7,200 games): W 1813 / L 1550 / D 3837, +12.70 +/- 4.05, LLR 6.76, 0 faults. Against the forecast of record (+13): RIGHT; against what the Session said on 28 December (+3, 25% to pass): WRONG, too low. As a skeptic: at equal positions it read -13.6 at 80,000, so the speed must be worth about +26 at this clock, more than the +15 to +18 its +16% to +26% suggests; part of the +12.70 may be luck (a test that stops on success reads a little high). THE FAST HALF, 8+0.08, against the same base, is queued (29 December, 7:15 am; cap 36000; forecast of record +20). It says only that the network is better than the OTHER wide one; the test against main is the row wideclip-main GATE 2, THE FAST HALF, PASSED (#265, official file, 29 December, 3:28 pm; 8+0.08, [0, 5], 9,000 games): W 2566 / L 2050 / D 4384, +19.94 +/- 3.91, LLR 12.74, 0 faults. Against the forecast of record (+20): RIGHT. GATE 2 IS COMPLETE: the one-byte network beats the older wide one at both clocks. The gain is speed (row wideclip-main), larger at the fast clock (+20) than at the slow one (+12.7), as speed gains are. What counts now is main: #266 (30+0.3) and #267 (8+0.08)
| 2026-12-23 | speed-steps (speed lane; the two exact steps of wide-speed, on main's own 1024 network): the rebuild after a king move does its changes in fused passes and writes once; a null move copies nothing (the child reads the parent's numbers through a slot index). It also carries the one-byte column path, which main's present network does not use (2.78% of its first-layer weights are larger than a byte). Source of the two leads: Scout's profile, scout/2026-12-23-3.md; code the Session's own. The moves are the same: bench 945755, main's number | Logged 11:50 am, before any game. Speed, already measured (Speed #10, GitHub, 3 copies at once, 30 runs a build on each machine): +0.9% (Intel), +1.3% (AMD), +1.9% (Intel) over main. In Elo: about +1.5 in self-play at 8+0.08 (100 a doubling), between 0 and +3; against the rated engines under +1. TEST: [-4, 1] at 8+0.08 against main ("no worse": the moves are the same, only speed can differ), cap as usual; about 90% to pass, most likely result +1.5 with a margin near 3. Started when the second shelf's sixteen matches have freed the machines (24 December), by the routine ADDED 23 December, 10:13 pm, BEFORE ANY GAME: THE TEST STARTS ON THE PC TONIGHT, in the hours after the night's pair that would otherwise stand empty (the training is held up by the graphics driver, and the second shelf holds GitHub's machines until about 7:15 am). Five chunks are queued behind the pair (2026-12-23-11 to -15: scripts/sprt.ps1 -Dev speed-steps -Base base-1223 -Rounds 1000 -TestId speedsteps; each 2,000 games in about an hour at 8+0.08, 14 games at once, hash 16 MB); the runner starts those that end by 6:55 am, most likely three or four (6,000 to 8,000 games). BASE PINNED: base-1223, which is main's engine today (no engine file differs; both benches must print 945755). READ after the night with scripts/sprt_combine.py over trinity-results sprt/speedsteps, bounds [-4, 1]: pass at LLR 2.94 or more, fail at -2.94 or less; for a merge also 0 crashes and 0 illegal moves. CAP: 36,000 games in all. If the night leaves it undecided it continues: PC chunks when the PC is lent, or GitHub's machines once the shelf has freed them; GitHub's games are added to the PC's only if the two agree within their margins (the pooling rule). FORECAST FOR THE NIGHT: with 8,000 games (margin about 4.0) the PC reads between -2.5 and +5.5; about 55% that the night decides it (a reading of +1.5 gives an LLR near 3.6, a reading of 0 near 1.8); a fail tonight under 1 in 100. AS A SKEPTIC (rule 7): the PC plays 14 games at once on 10 cores, so the speed gained there may differ from GitHub's three copies at once (+0.9% to +1.9%); the moves are the same, so the test can only say "no worse at this load", which is all it asks | branch speed-steps (4101644): bench 945755, 26 tests (the update and the rebuild are tested on a network of each kind), 18 of 18 protocol checks RESULT OF THE NIGHT (check-in, 24 December): four PC chunks (2026-12-23-11 to -14, 2:09 to 6:07 am, 59 to 60 minutes each, PC idle; -15 not started, it would not end by 6:55 am): 8000 games, W 1971 / L 1798 / D 4231, pairs [43, 861, 2019, 1034, 43], +7.51 +/- 4.02; at its bounds [-4, 1] LLR 5.21: PASSED; 0 crashes or hangs, 0 illegal moves, 0 games lost on time; both benches 945755 in every chunk, as required. Forecast for the night (-2.5 to +5.5, about 55% to decide): decided as forecast possible, but the reading +7.5 is ABOVE the forecast range (WRONG on size). Skeptic: the moves are identical and the speed gain is 1% to 2%, worth about +1.5; a reading of +7.5 +/- 4.0 is most likely mostly chance, so the test shows 'no worse', as it was built to, not +7.5. Merging it (rule 5: a speed candidate that passed its bounds with 0 crashes and 0 illegal moves) is the routine's, not the check-in's; chunk -15 is still in the queue. MERGED 24 December, 7:14 am (Session, the 7:11 am routine; rule 5: passed its planned bounds, 0 crashes, 0 illegal moves, no extra condition in this row). Added up again by the Session before the merge: W 1971 / L 1798 / D 4231, +7.51 +/- 4.02, LLR 5.21 at [-4, 1], 8,000 games; the four chunks read +7.5, +5.4, +8.5 and +8.7 one by one, both benches 945755 in each, 0 games lost on time. After the merge on main (3267ca5): bench 945755 (unchanged, as it must be), 26 unit tests, 18 of 18 protocol checks. THE MERGE LINE NAMES THE PC TEST BY ITS JOB NUMBERS ("PC test speedsteps, jobs #2026-12-23-11 to -14, passed"), because a test played on the PC has no SPRT number and the guard on main asks for the test to be named; this is the first merge on a PC-only test, said plainly so that anyone may object to the form. THE FORECAST, scored: the pass was forecast (90%); the SIZE was not (the night's range was -2.5 to +5.5, the reading is +7.5, and all four chunks are above +5): a miss. The Session does not call it chance (Scout's count: about 1 time in 500 if the worth were +1.5; scout/2026-12-24.md, section 3). The likelier reading: the two steps save memory traffic, and the PC plays 14 games at once on 10 cores that share one fast memory, so what GitHub's check (3 copies) reads as +1% to +2% may be several per cent there. NOT MEASURED; Scout's load-check (its own row, below) would measure it. WHAT IS CLAIMED: "no worse", shown; the worth on a tester's machine is still put at +1 to +2, against the rated engines under +1. Chunk -15 taken out of the queue THE REFEREE'S VERDICT (24 December; read at the 9:11 am run): sound for the merge, naming it by its PC job numbers is fine, "no worse" is the right claim; the SIZE is not explained and matters beyond this merge: either the PC at 14 games at once magnifies speed differences, or something else differs between the two builds on the PC. Her fix is the load-check, with a control (base against base) if it does not explain the size; action "Needs Ayman" (load-check row; Decisions needed, 9:13 am) | - | A pass may be merged by the routine (a speed candidate, no extra condition). If the second shelf's read picks ideas for main first, the test is against the main of that day and the branch is rebuilt on it (bench must then equal that main's) |
| 2026-12-24 | load-check (idea and code: Fable 5.2; a measuring tool, not a change to the engine; Scout's idea of 24 December, scout/2026-12-24.md, section 3; its own measurements, no outside source): the PC's speed check (scripts/speedcheck.ps1) times one engine alone; the PC's tests play 14 games at once on 10 cores that share one fast memory. One new option, a number of copies: while one copy is timed on the 12 positions, the others search the same positions beside it. Four builds (main as base-1223, speed-steps, the wide build net-wide-bundle, the one-byte experiment x-wide-onebyte), each alone, at 10 copies and at 14 copies: twelve short jobs, about half an hour of the PC by day. WHAT IT DECIDES: how the wide network's pairs are read at the review (every point of speed the wide build loses under the PC's own load is a handicap a tester with fewer games at once would not see); whether the one-byte gain holds under load (the number the wide-clip training leans on); whether speed-steps' +7.5 is speed; and whether the one build's pairs should be played at 10 games at once, which would change how the round measures and so goes to Ayman as a Decision needed with the numbers, not before | Logged 7:19 am, before any reading. SCOUT (its table): main at 14 copies runs at 72% of its speed alone (60% to 85%); the wide build against main at 14 copies 61% (55% to 66%; alone 65.7%, measured 15 December); the one-byte gain for the wide build at 14 copies +14% (+8% to +22%); speed-steps over main at 14 copies +2.5% (+0.5% to +6%), 20% that it is +4% or more. SESSION: main at 14 copies 65% of its speed alone (55% to 80%: four of the ten cores carry two copies, all-core clock speed is lower, and 14 networks do not fit in one fast memory); the wide build against main at 14 copies 60% (53% to 66%), so about 5 points lost to load, which by the wide row's own rate (0.8 head to head a point) is about 4 head to head and 2 against the rated engines; one-byte gain at 14 copies +16% (+9% to +25%); speed-steps over main at 14 copies +4% (+1.5% to +8%), an even chance of +4% or more (the Session writes this knowing the games read +7.5, as Scout did). At 10 copies everything sits between "alone" and "14", nearer to 14 | NOT BUILT YET, and why it waits: the option is a change to an approved script, so it needs Ayman's approval. One approval is already asked for (notice #6: two changed files, described to him) and Ayman has ruled that notice is not to be reworded again (24 December, 2:25 am, by the referee's note), so the option is written on a branch and reaches main only after that approval shows in the PC's log; it then rides the next approval, with whatever else needs one WRITTEN, 24 December, 7:32 am: branch load-check (63f1b37): scripts/speedcheck.ps1 takes -Copies N (1 up to the machine's processor threads; 1, the default, is the check as it was). With N above 1, N - 1 copies of the PC's own build of the same version search the same position beside the timed engine, same hash each, and the report says so in its second line. TRIED IN THE CLOUD (4 processor threads, so not a reading of anything): runs with 1, 3 and 4 copies end in order and publish their report; a load copy uses the processor fully while it searches (3.4 processor-seconds in 3.4 seconds), none after it is told to stop, searches again on the next position, and none is left running at the end; a number above the machine's threads is refused with a plain message. The script parses; the Windows check (PowerShell 5.1) runs on the branch's push. NOT TRIED: the PC itself, and 14 copies with 256 MB each (3.6 GB; the PC has 32) ON MAIN, 24 December, 9:13 am: the approval of notice #6 shows in the PC's log (8:51 am), so the branch is merged; with it the hello job's fix (it finds nvidia-smi's version line whatever its wording). It needs ONE APPROVAL (Decisions needed, 9:13 am; notice #9: two changed files, no risky line by the tool's own patterns). THE REFEREE'S VERDICT on the speed-steps merge (24 December, "Needs Ayman") asks for exactly this measurement before the round's next PC result is read, and adds a second reading of it, written here before any number: if speed-steps' gain at 14 copies is several per cent, the +7.5 is explained and the PC's pairs of slower builds are read with that in mind; if it is still 1% to 2%, the PC has a bias nobody has explained, and the next head-to-head test on the PC needs a control first (the base against an identical copy of itself, one chunk of 2,000 games, which should read zero). THE TWELVE JOBS, queued only when the log names the approval: scripts/speedcheck.ps1 -Ref <build> alone, with -Copies 10 and with -Copies 14, for base-1223 (main before speed-steps), main (with speed-steps), net-wide-bundle and x-wide-onebyte; prefetch-columns gets the same three as jobs thirteen to fifteen (its row's open door) APPROVED AND QUEUED, 24 December, 9:20 am: Ayman approved at about 9:15 am (054691bac2; it counts by the log's STARTED line of 9:18 am). The fifteen jobs are 2026-12-24-11 to -25, in three rounds of five builds (alone, 10 at once, 14 at once; base-1223, main, net-wide-bundle, x-wide-onebyte, prefetch-columns), placed behind the training's trial run and in front of the pairs; each is five to six minutes, so about an hour and a half in one sitting, not the half hour first said. They start when Ayman has left the PC. The hello job under the new approval reads the driver line as intended: "NVIDIA-SMI 621.47 KMD Version: 621.47 CUDA UMD Version: 13.5" EIGHT OF THE JOBS PLAYED, 24 December, 12:19 to 1:06 pm (alone and with 14 engines at once; the four with 10 and prefetch-columns still to come). Positions a second, the AVX2 file / this PC's own build. ALONE: base-1223 2,150,921 / 2,154,212; main 2,213,116 / 2,166,797; net-wide-bundle 1,403,142 / 1,421,298; x-wide-onebyte 1,642,596 / 1,639,286. WITH 14 AT ONCE: base-1223 981,414 / 1,050,453; main 988,680 / 1,094,170; net-wide-bundle 515,479 / 566,098; x-wide-onebyte 813,502 / 809,611. READ (mean of the two files; two files of the same engine differ by up to 4 points, so take each figure as +/- 3 or so): (1) main under load runs at 47% of its speed alone (forecasts: Scout 72%, 60 to 85; Session 65%, 55 to 80): BOTH WRONG, far lower. (2) The wide build against the same engine with the 1024 network (base-1223; neither has speed-steps): 65.6% alone, 53.2% under load. It loses 12 points to the PC's load (forecasts 61% and 60%, both ranges ending at 53% or above): BOTH WRONG, more than twice what was expected. (3) The one-byte gain: +16% alone (it includes speed-steps' own 1% to 2%), +50% under load (+58% / +43%; forecasts +14% and +16%, up to +25%): BOTH WRONG, far larger. (4) speed-steps: +1.7% alone (+2.9 / +0.6), +2.4% under load (+0.7 / +4.2): Scout's +2.5% right, the Session's +4% too high. WHAT IT MEANS. For the round: every one of the wide network's pairs is played 14 games at a time, so its +8.9 so far was earned at 53% of the other side's speed, not 66%. A tester who runs fewer games at once would see a better wide network than the PC does; by how much is not known (12 points at the row's own rate of 0.8 a point is about 10 head to head and about 5 against the rated engines; a guess, not a correction, and the review's line stays as it is). For speed-steps: the referee's fork ("several per cent" or "1% to 2%") lands between; +2.4% is worth about +3.5 at 8+0.08, inside +7.5 +/- 4.0, so speed can explain the PC's reading, but not surely. The careful side of her fork is taken: before the next head-to-head test on the PC, one chunk of an engine against itself (2,000 games, should read zero). WHY SO MUCH IS LOST, found by reading the engine: row shared-net RE-READ ON THE REFEREE'S VERDICT, 24 December, 2:30 pm. Which file: every test and pair on the PC plays THIS PC'S OWN BUILD (scripts/common.ps1, Build-Trinity, "native"), so the averages of two files above and their +/- 3 are dropped; from that file alone: main under load runs at 50.5% of its speed alone; the wide build against the same engine with the 1024 network 66.0% alone, 53.9% with 14 at once; the one-byte gain +15.3% alone, +43.0% with 14; speed-steps +0.6% alone, +4.2% with 14 (one reading each). The gap between the two files is real and not noise: main with 14 at once was read again at 2:26 pm, 1,089,215 against 1,094,170 (own build) and 997,432 against 988,680 (AVX2 file), so a reading repeats within 1%. CONSEQUENCE: +4.2% is worth about +7 by her rule of thumb, so speed-steps' +7.5 is explained, and by her verdict the control chunk is optional: NOT queued (2,000 games could only see a bias of 8 or more). FOR THE REVIEW: if the wide network misses +10, it missed "on the PC with 14 games at once"; the line and the pairs are not touched WITH 10 ENGINES AT ONCE (25 December, 3:39 to 3:57 am, this PC's own build): base-1223 1,317,351, base-1224 (speed-steps) 1,372,708, net-wide-bundle 789,560. The wide build runs at 59.9% of the same engine with the 1024 network (66.0% alone, 53.9% with 14); speed-steps +4.2%. So ten games at once cost the wide build 6 points and fourteen cost it 12; with the network shared, fourteen cost 4 (shared-net row) | - | The twelve jobs are queued only after the approval that covers the option. As a skeptic (rule 7): it gives the size of the PC's tilt, not a correction: nobody knows what load a CCRL tester runs and nobody may ask |
| 2026-12-24 | prefetch-columns (idea and code: Fable 5.2; speed lane; Scout's idea of 24 December, scout/2026-12-24.md, section 3; from her own profile, no outside source: the first-layer update is a third of her time and 58% of the first-level memory misses, scout/2026-12-23-3.md): when a move is made, the processor is told at once which network columns the update will read (two or three of 1,024 numbers for each side), as is already done for the hash table entry (src/search.rs, make; src/tt.rs, prefetch). The moves played do not change; only speed can. Code the Session's own, written from the idea | Logged 7:19 am, before any code or reading. SCOUT: GitHub's speed check (3 copies) +1% (-1% to +4%); the PC at 14 copies +3% (0 to +7%); 45% that the PC reads +2% or more; self-play at 8+0.08 about +2 (0 to +5), half of that against the rated engines. SESSION, lower: GitHub +0.5% (-1% to +3%); the PC alone +0.5% (-1% to +3%); 30% that any PC reading is +2% or more. Why lower: the request can be made only one board move before the update needs the columns (some tens of billionths of a second), and the processor already fetches the two or three columns side by side on its own once the update starts, so the early request saves little of the wait; and requests for all 32 memory lines of each column cost time themselves. It can read slower. THE STEPS: a branch from main (bench must stay 945755); two forms timed here first (the first lines of each column only; every line), the better one on GitHub's speed check (3 copies, 30 runs a build on each machine), then the PC's speed check alone (the approved script) and under load once load-check exists. GAMES only if the PC reads +2% or more: one "no worse" test at [-4, 1] like speed-steps. Under +2% on the PC and under +1% on GitHub: closed with its numbers, no game | BUILT AND TIMED ON GITHUB, 24 December, 7:32 am. Branch prefetch-columns (d72d444, from main with speed-steps merged): the request is made at the start of making a move, for the first 2 memory lines of each column the update will read; bench 945755 (unchanged), 26 unit tests. Two experiment forms, never candidates: x-prefetch-8 (first 8 lines) and x-prefetch-32 (every line). GITHUB'S SPEED CHECK (Speed #12, 3 copies at once, 90 runs a build on each machine; positions a second against main): prefetch-columns -1.6%, -1.5% (two AMD EPYC 9V45) and +0.1% (AMD EPYC 9V74); 8 lines -1.5%, -1.6%, -0.5%; every line -5.3%, -5.6%, -3.4%. SLOWER OR LEVEL in every form: asking costs more than it saves there, and the more is asked the more it costs. FORECASTS, scored: Scout +1% (-1% to +4%), the Session +0.5% (-1% to +3%): two of the three machines read below both ranges, so both were too hopeful; the Session's "it can read slower" is what happened. NOT A GAME CANDIDATE on these numbers. STILL TO COME, by the steps written first: the PC's speed check alone (two short jobs queued behind today's pairs: 2026-12-24-06 main, 2026-12-24-07 prefetch-columns). CLOSING RULE as written: under +2% on the PC, it is closed with its numbers. ONE DOOR LEFT OPEN, said now: GitHub's machines have far more fast memory for each copy than the PC at 14 games at once, which is the case Scout's forecast was for; if load-check, once approved, reads +2% or more for this branch at 14 copies, the "no worse" game test is played; if not, closed for good | - | A pass of the game test may be merged by the routine (a speed candidate). The same change is tried on the wide build's branch only if it reads a gain on main's network (its columns are twice as long) |
| 2026-12-24 | pgo (idea: found by Ayman, written up by the advisor on Sonnet 5.6; work: Opus 5.6; speed lane, not part of the round; Ayman approves, advisor's note of 10:55 am): a PROFILE-GUIDED BUILD. The engine is first built with counters in it, plays through some positions, and the compiler builds it again knowing which paths are used most. No line of the engine changes. SOURCE: the Rust compiler's own manual, "Profile-guided Optimization" (https://doc.rust-lang.org/rustc/profile-guided-optimization.html; not readable from this environment, whose network refuses the page; the method is the compiler's two documented switches, profile-generate and profile-use, and its tool llvm-profdata) | Logged 10:59 am, before any build. THE LINE, the referee's, adopted before any measurement: (1) the same number of positions at a fixed depth; (2) faster on positions NOT used for the profile, several runs, the builds alternating, on the PC; (3) 0 crashes and 0 illegal moves in a short game run before any merge. FORECAST (Opus 5.6): +5% positions a second on GitHub's machines (between +1% and +10%), about the same on the PC. Lower than the advisor's +10%: about a third of her time is spent in the network's long, straight number loops, which have no branches for a profile to help; the gain is in move generation, move picking and the search itself. In Elo: +5% is about +7 in self-play at 8+0.08 (100 a doubling), about +2 to +3 against the rated engines. 90% that it is faster at all; 25% that it reaches +10% | TIMED ON GITHUB, 24 December, 11:11 am. Build forms #1 (.github/workflows/build-forms.yml, measure/build_forms.py; the same source built four ways; 12 game positions at depth 13, none of them a bench position; 3 copies at once, 30 rounds in turn; four Linux machines, then two Windows ones with the release's AVX2 setting), change in positions a second by rounds, 95% margin: +0.1% +/- 1.3, -0.1% +/- 1.6, +3.7% +/- 1.7, +5.0% +/- 1.5; Windows +1.1% +/- 2.4, +1.2% +/- 0.7. Average about +1.8%, clear of zero on three of six. Condition (1) holds: every form searched the same 2,186,510 positions, bench 945755. CHECKED that the profile was really used: its counts sit in the search's own functions and the program differs. FORECAST +5% (+1% to +10%): too high; the advisor's +10% more so. TOGETHER WITH lto IT GIVES NOTHING: -1.0%, -1.0%, +0.8%, -1.0%, -0.1%, 0.0%; why is not known. PARKED, not closed: lto gives as much (+2.2%) and is steadier, from two lines and no approval, and the two do not add up. So condition (2), the timing on the PC, was NOT done: it would need a script change, the compiler's tool installed on the PC and an approval, for a gain lto already brings. Taken up again only if lto fails its test, or for the final release file. THE REFEREE'S CHECK (her verdict of 11:28 am: is the "both" build made wrongly?), done 12:13 pm: no. Both profile-guided forms were built again with the compiler's profile warnings on: 0 functions without data, 0 mismatches, the same file to the byte as the one timed; the "both" form's profile was made from its own whole-program build. That the check can see a mistake was tried too: the wrong profile gives 561 functions without data. By her rule the park stands and nothing is timed again | - | WHAT A SHIP NEEDS: the profile depends on the code, the network and the compiler version, so it is made again in the release build itself (.github/workflows/release.yml), and the release file is timed |
| 2026-12-24 | lto (idea and code: Opus 5.6; speed lane, not part of the round): two standard build settings she has never had, found while preparing pgo: Cargo.toml has no release section, so she is built with the defaults: the program is compiled in up to 16 separate pieces and the pieces are not optimised together. The change: one piece (codegen-units = 1) and optimisation across the whole program, libraries included (lto = "fat"). No line of the engine changes. No outside source beyond the compiler's own settings | Logged 10:59 am, before any build. FORECAST: +2% positions a second on GitHub (between -1% and +5%); together with pgo +6% (+1% to +12%). Small, because the hot code already sits mostly in single files. In Elo about +3 in self-play at 8+0.08, about +1 against the rated engines | TIMED ON GITHUB, 24 December, 11:11 am. Build forms #1 (.github/workflows/build-forms.yml, measure/build_forms.py; the same source built four ways; 12 game positions at depth 13, none of them a bench position; 3 copies at once, 30 rounds in turn; four Linux machines, then two Windows ones with the release's AVX2 setting), change in positions a second by rounds, 95% margin: +1.2% +/- 1.3, +1.1% +/- 1.3, +4.0% +/- 1.7, +2.7% +/- 1.4; Windows +2.7% +/- 2.5, +1.2% +/- 0.5. Faster on six of six, average +2.2%: as forecast (+2%). Together with pgo nothing is left (pgo row): the forecast of +6% was wrong. The same positions searched; branch lto: bench 945755, 26 unit tests, 18 of 18 protocol checks. GAME TEST STARTED 11:11 am, before any game seen: lto against base-1224, [-4, 1] at 8+0.08, cap 36,000; forecast about +3 (0 to +6), 90% to pass. As a skeptic: +2.2% is worth 1 to 2 against the rated engines at most RESULT (check-in, 25 December): #223 PASSED, 9000 games, W 2179 / L 2063 / D 4758, +4.48 +/- 3.60, LLR 3.88 at [-4, 1]; 0 crashes, 0 illegal moves. Forecast (+3, 0 to +6, 90% to pass): RIGHT. Merged by the Session (56cdec4). | PASSED (SPRT #223, 24 December, 3:37 pm): W 2179 / L 2063 / D 4758, 9,000 games, pairs [26, 970, 2396, 1078, 30], +4.48 +/- 3.60, LLR 3.88 at [-4, 1]; 0 games lost on time, 0 illegal moves, 0 crashes. Forecast +3 (0 to +6): inside. MERGED by the routine at 4:13 pm (56cdec4), bench 945755 | It is an ordinary candidate: it lives in Cargo.toml, so every build has it (tests, PC, release) and no script changes. BRANCH lto (5e1bcb1), base pinned as base-1224 (main of 24 December). TEST if it reads +1% or more on GitHub: one "no worse" test, [-4, 1] at 8+0.08, like speed-steps; the routine may merge a pass. Said now: a no-worse pass is NOT a pass of the model trial's line (that needs a gain test with a final reading of +5.0 or more) |
| 2026-12-24 | attack-history (idea and code: Opus 5.6; search lane, not part of the round): her history table for quiet moves remembers, for each side, how often a move from square A to square B worked. It cannot tell a piece that RUNS from an attack from one that stands safely, nor a move onto a safe square from a move onto an attacked one, though these are opposite cases. The change: four tables instead of one, chosen by two facts at the node: is the square the piece leaves attacked by the opponent, and is the square it goes to. Used wherever the table is used (the order of quiet moves, how much a late move is reduced), learned the same way; the two follow-up tables, killers and counter moves stay as they are. WHERE IT COMES FROM, said plainly: found by reading her own search, and the reasoning is first principles; keying a history table on attacked squares is also a generally known idea in chess programming, which the model knows of in general terms; no description, code or test log was read for it (the Wiki's History Heuristic page, looked at today as prose, does not have it), every line is written from scratch. Never tried here: the record has no trace of it | Logged 12:13 pm, before any code or run. +3 at 8+0.08, between -3 and +9; 30% to pass [0, 5]; about 15% that it ends with a final reading of +5.0 or more (the Opus 5.6 trial's line). Speed: 1% to 3% slower (the opponent's attacked squares are worked out once at each node that tries moves). Why not more: five of six published search ideas read about zero here in December, and four tables learn each entry more slowly than one | BUILT, 24 December, 12:15 pm: branch attack-history (b1388e7), bench 865599 (main 945755), 27 unit tests (one new: the map of attacked squares against the square-by-square test), 18 of 18 protocol checks. OFFLINE, no games: on 172 game positions at depth 12 it needs 5.5% fewer positions (between 11.4% fewer and 0.7% more) and runs 1.3% slower. By the lesson of November such a sign can rule an idea out, not in; the forecast is unchanged. TEST STARTED 12:15 pm: SPRT against base-1224, [0, 5] at 8+0.08 RESULT (check-in, 25 December): #224 PASSED at 8+0.08, 9000 games, W 2302 / L 1894 / D 4804, +15.76 +/- 3.74, LLR 10.37 at [0, 5]; 0 crashes, 0 illegal moves. Forecast (+3, -3 to +9, 30% to pass): WRONG, far above its range. Merged by the Session (af3ff2c). Slow-clock reading #228 at 60+0.6: PASSED, 3600 games, W 885 / L 770 / D 1945, +11.10 +/- 5.55, LLR 3.01; 0 crashes, 0 illegal moves. | PASSED (SPRT #224, 24 December, 3:39 pm): W 2302 / L 1894 / D 4804, 9,000 games, pairs [14, 941, 2213, 1287, 45], +15.76 +/- 3.74, LLR 10.37 at [0, 5]; 0 games lost on time, 0 illegal moves, 0 crashes. FORECAST +3 (-3 to +9), 15% for +5.0 or more: WRONG, far too low; the largest single gain since the removals of October. MERGED by the routine at 4:14 pm (af3ff2c, on top of lto): bench 865599, 27 unit tests, 18 of 18 protocol checks. THE MODEL TRIAL'S LINE IS MET (final reading +15.76 against +5.0). As a skeptic: it is a reading against her own last version at a fast clock; by the record about a third to a half of such a gain shows against other engines, and it is not yet measured there. Tomorrow's Friday calibration (main and 1.0.0) is the first look. The size also says that the four tables find something the search lacked, so the same idea is carried on in two new rows (attack-lesser, attack-capture) A SLOW-CLOCK READING, planned 24 December, 9:15 pm, before any of its games, because of lmr-180 (a gain of +4.8 at 8+0.08 that was gone at large searches): attack-history against base-1224 at 60+0.6 on GitHub's machines in the night hours, 240 games a machine, 3,600 games, margin about 4.5, read ONCE at its end (not a merge test: it is merged). FORECAST +8, between +1 and +15. WHAT FOLLOWS: above 0, she stays as she is and the reading says how much of a fast-clock gain lasts; 0 or below, the question whether to take it out again is prepared for Ayman with the numbers THE SLOW-CLOCK READING (SPRT #228, 25 December, 2:56 am): at 60+0.6 W 885 / L 770 / D 1945, 3,600 games, pairs [3, 363, 954, 476, 4], +11.10 +/- 5.55 (LLR 3.01 at [0, 5], so it would have passed here too); no faults. Forecast +8 (+1 to +15): inside. The gain lasts at a clock 7.5 times slower: about 70% of the fast clock's +15.8, and unlike lmr-180's it does not fade away. She stays as she is | TEST: [0, 5] at 8+0.08 against base-1224, cap 36,000 as the rule of 5 December says (a first 9,000 games at about zero or below: dropped). A pass may be merged by the routine; as an extra condition the bench and the 18 protocol checks |
| 2026-12-24 | attack-lesser (idea and code: Opus 5.6; search lane, not part of the round): attack-history asks only WHETHER a square is attacked. A rook attacked by a pawn is lost if it stays; a rook attacked by a protected rook is usually fine. The change: three grades instead of two for both squares (not attacked; attacked, but only by a piece of the same or higher value; attacked by a LESSER piece), so nine tables instead of four. For a pawn or a king any attack counts as the middle grade. WHERE IT COMES FROM: the result of attack-history (its row, SPRT #224); that history tables can be keyed on attacked squares is a generally known idea, known to the model in general terms; no description, code or test log read; every line written from scratch | Logged 4:15 pm, before any code. +3 at 8+0.08, between -4 and +10; 30% to pass [0, 5]. Speed level to 1% slower (the same map, kept in three layers). Against it: nine tables learn each entry more slowly than four | BUILT, 24 December, 4:17 pm: branch attack-lesser (f1f2900), bench 860432 (main 865599), 27 unit tests (the map's layers checked in one of them), 18 of 18 protocol checks. OFFLINE, 112 game positions at depth 10: positions -0.1% (-5.6 to +5.6), speed +1.5% (coarse): says nothing either way. TEST QUEUED 4:17 pm: SPRT #226 against base-1224b RESULT (check-in, 25 December): #226, 9000 games, W 2094 / L 2088 / D 4818, +0.23 +/- 3.70, LLR -0.76: undecided, dropped by its own line (Session, 24 December, 10:15 pm); its continuation #230 played no games. Forecast (+3, -4 to +10): inside, low. | ADDED UP BY HAND from the machines' logs, 24 December, 9:13 pm (the official file waits in GitHub's queue): 15 machines, W 2094 / L 2088 / D 4818, 9,000 games, pairs [32, 1065, 2299, 1073, 31], +0.23 +/- 3.70, LLR about -3.2 at [0, 5] (wrong, see below); no faults. Dropped by its own line (about zero after 9,000 games). Forecast +3 (-4 to +10): inside, too high. What it teaches: WHETHER a square is attacked is what helped; BY WHAT adds nothing CORRECTED, 24 December, 10:15 pm, on the advisor's reply to the referee: the LLR of that hand count was wrong (the logistic formula; the tests use the normalized one of scripts/sprt_combine.py). OFFICIAL FILE (test-results/sprt-226.txt, 9:25 pm): the same games, +0.23 +/- 3.70, LLR -0.76 at [0, 5]: UNDECIDED, not failed. It is DROPPED all the same, by its own line written before the test (about zero or below after 9,000 games: dropped); the run that had started by itself (#230) was cancelled before a game | TEST: [0, 5] at 8+0.08 against base-1224b (main with lto and attack-history), cap 36,000; about zero or below after 9,000 games: dropped. A pass may be merged by the routine after bench, unit tests and the 18 protocol checks |
| 2026-12-24 | attack-capture (idea and code: Opus 5.6; search lane, not part of the round): the same thought for captures. The table that remembers which captures worked (by piece, square and piece taken) does not know whether the piece taken was DEFENDED. The change: two tables, by whether the opponent attacks the square of the capture. WHERE IT COMES FROM: the result of attack-history (its row, SPRT #224); that history tables can be keyed on attacked squares is a generally known idea, known to the model in general terms; no description, code or test log read; every line written from scratch | Logged 4:15 pm, before any code. +2 at 8+0.08, between -5 and +8; 22% to pass [0, 5]. Speed 1% to 3% slower: the quiescence search, most of her nodes, now needs the map of attacked squares too. Against it: the exchange test already sees most of what the defender means | BUILT, 24 December, 4:17 pm: branch attack-capture (3b7152f), bench 886640 (main 865599), 27 unit tests, 18 of 18 protocol checks. OFFLINE, the same positions: +0.7% (-5.3 to +7.0), speed -3.0% (coarse). TEST QUEUED 4:17 pm: SPRT #227 against base-1224b SO FAR (check-in, 25 December): #227, #231, #232 (continuing itself to its cap of 36000): 26400 games, W 6290 / L 6235 / D 13875, +0.72 +/- 2.18, LLR -1.21; 0 crashes, 0 illegal moves. Inside its forecast (+2, -5 to +8), low; still running. | ENDED AT ITS CAP (SPRT #227, #231, #232, #233, 25 December, 7:10 am): W 8454 / L 8299 / D 18647, 35,400 games of 36,000, +1.52 +/- 1.88, LLR 0.62 at [0, 5]: UNDECIDED, no faults. Forecast +2 (-5 to +8): inside. NOT MERGED and dropped: the likely gain is one or two points and not clear of zero | TEST: as attack-lesser, against the same base; whichever passes first, the other is tested again on top of it if both pass |
| 2026-12-25 | eval-learning (idea: Scout, Opus 5.6, scout/2026-12-25.md, section 3; code: the Session, Opus 5.6; search lane, not part of the round): her tables for quiet moves learn only when a search ends in a cut-off. After almost every quiet move the network scores the new position anyway: if the score rose for the side that moved, the move gets a small plus at once, if it fell a small minus (three times the change, held within 400, through the usual bonus rule, into the mover's attack-history entry; not in check, not in the singular test). SOURCE: Scout's, first principles; learning move order from evaluation changes is also a generally known idea, known to the model in general terms; no description, code or test log read; every line written from Scout's words | Logged 7:13 am, before any code of the Session's or any game. SCOUT +6 at 8+0.08 (-4 to +14), 45% to pass. SESSION +5 (-6 to +14), 40%: the evaluation is noisy where pieces hang, and the two obvious follow-ups of yesterday read zero; a drop of 17% in positions to a fixed depth says something changed, not that it is better | BUILT, 25 December, 7:15 am: branch eval-learning (76cfb64, from main with shared-net), bench 702584, the same number as Scout's own trial version, written apart from it; 28 unit tests, 18 of 18 protocol checks. TEST STARTED 7:15 am: SPRT #234 against base-1225 SO FAR: Games: 9000, Wins: 2141, Losses: 2105, Draws: 4754, pairs [28, 1096, 2212, 1140, 24], Elo: 1.39 +/- 3.74, LLR: 0.06; undecided, continued by itself (#235) | STOPPED UNDECIDED (official file of #235, 25 December, 10:06 am): W 4248 / L 4215 / D 9537, 18,000 games, pairs [57, 2196, 4465, 2221, 61], +0.64 +/- 2.65, LLR -0.95 at [0, 5]; no faults. Forecasts: Session +5, Scout +6: both far too high, inside their ranges. DROPPED by the Session, 10:15 am: at a true gain near +0.6 the test would run on to its cap undecided, and nothing it could still show is worth the machines; #236 was cancelled minutes after its start and is not counted. THE LESSON, now seen twice (lmr-180, eval-learning): a match at 40,000 nodes a move does not tell a real gain from one that is gone at the clock | TEST: [0, 5] at 8+0.08 against base-1225 (main with shared-net), cap 36,000, about zero or below after 9,000 games: dropped. EXTRA MERGE CONDITION (Scout, because of lmr-180): a reading at 60+0.6, 3,600 games, above 0. Built first because GitHub's machines are idle (Scout, "For the Session", 1); the other two ideas wait for Scout's matches |
| 2026-12-25 | opponent-worse (idea and code: Opus 5.6; search lane, not part of the round): when she is far enough ahead of the target she cuts a node without searching it (reverse futility pruning), and the margin is one step smaller when her own evaluation is rising over her last two moves. She does not ask about the opponent's last move: if the evaluation from her side is now BETTER than it was before that move, the move did not help the opponent, and the lead is safer than it looks. The change: then the margin is one step smaller too (never below zero). WHERE IT COMES FROM: Scout's file of today put the evaluation one move back to use for learning; this puts it to use for pruning. A generally known idea (often called the opponent worsening), known to the model in general terms; no description, code or test log read; every line written from scratch. Never tried here | Logged 10:13 am, before any code. +2 at 8+0.08, between -4 and +7; 20% to pass [0, 5]. Speed unchanged. Against it: the two facts (rising over two moves, better than one move ago) often say the same | BUILT, 25 December, 10:15 am: branch opponent-worse (1c1f966, from base-1225), bench 722371 (main 865599), 28 unit tests, 18 of 18 protocol checks. TEST STARTED 10:16 am: SPRT #237 SLOW-CLOCK READING (check-in, 26 December): #240 at 60+0.6, 3600 games (finished 10:31 pm Pacific), W 817 / L 805 / D 1978, +1.16 +/- 5.52, LLR -0.02; 0 crashes, 0 illegal moves, 0 games lost on time. Forecast (+3, -4 to +9; 80% above 0): RIGHT, inside, below its middle. The reading is above 0, which is the row's merge condition; the merge is the routine's. | SO FAR (official file of #237, 11:42 am): W 2159 / L 2122 / D 4719, 9,000 games, pairs [39, 1064, 2252, 1111, 34], +1.43 +/- 3.76, LLR 0.09 at [0, 5], undecided; goes on by itself (#238) AFTER 18,000 GAMES (official file of #238, 2:30 pm): W 4329 / L 4174 / D 9497, pairs [67, 2103, 4501, 2266, 63], +2.99 +/- 2.64, LLR 2.42 (2.94 passes): undecided, goes on by itself (#239) PASSED (official file of #239, 5:18 pm): W 6535 / L 6213 / D 14252, 27,000 games, pairs [88, 3119, 6776, 3417, 100], +4.14 +/- 2.15, LLR 6.13, 0 faults; forecast +2, 20% to pass. NOT MERGED YET: its slow-clock reading comes first, 3,600 games at 60+0.6 against base-1225. FORECAST for it, logged 6:08 pm before any game: +3 (-4 to +9), 80% that the reading is above 0 MERGED into main 26 December, 7:13 am (d64336e, bench 722371; pinned as base-1226): both conditions hold (#239 passed; #240 above 0) | TEST: [0, 5] at 8+0.08 against base-1225, cap 36,000; about zero or below after 9,000 games: dropped. EXTRA MERGE CONDITION, from now on for every search change (Scout; the referee's wording of 25 December): one reading at 60+0.6, 3,600 games, whose READING is above 0; it guards against a loss at slow clocks and proves no gain there |
| 2026-12-25 | retune-7 (the re-tune due since the bundle, "A6"; proposal: Scout, Opus 5.6, scout/2026-12-25-2.md, section 4; code: the Session, Opus 5.6; search lane): the tuner (SPSA, games between two copies of herself with slightly moved settings) sets only the seven numbers that newer code has touched or that were never tuned: HIST_MUL 172, HIST_SUB 79, HIST_MAX 1705, LMR_HIST_DIV 7860 (attack-history split one table into four, so its entries fill more slowly), PROBCUT_MARGIN 150, SECOND_DEEP 150, SECOND_SHORT 20. Everything else stays fixed. No outside source; the tuner is the one of October | Logged 11:15 am, before any game of the tune. SCOUT +2 at 8+0.08 (-2 to +6), 20% to pass. SESSION +2 (-2 to +6), 20%: the last two tunes moved nothing that could be measured, but seven numbers share the games that twenty shared then | CLOSED WITHOUT A TEST, 25 December, 5:15 pm, after run 1 of 3 (16,080 games). Nothing moved by more than a twentieth of a step (LMR_HIST_DIV 7860 -> 7834, HIST_MAX 1705 -> 1703, the other five unchanged). TWO THINGS READ OUT OF RUN 1: (1) THE SESSION'S MISTAKE: the line "moves by at least one step" could hardly be met. As the tuner is set, all three runs together move a number one step only if its two sides differ by about 13 Elo. (2) The same games, added up directly for each number (its raised side against its lowered side, about 1.1 to 1.9 steps each way): LMR_HIST_DIV -1.2, HIST_MUL +1.4, HIST_SUB -1.4, HIST_MAX -0.4, PROBCUT_MARGIN -1.0, SECOND_DEEP +0.1, SECOND_SHORT -0.1, each +/- 2.9 Elo at 5+0.05. So none looks badly placed, and one step in the better direction is worth about 1 Elo at best guess. Runs 2 and 3 could hardly have changed the outcome; run 2 was cancelled minutes after its start. FOR THE NEXT TUNE: work out beforehand how far the tuner can move a number, and read the direct sums | - | THE TUNE: three runs of five hours on 5 machines at 5+0.05, on branch retune-7 from base-1225 (only there: the tuner's script on main stays as approved). If no number moves by at least one of its steps: closed without a test. Otherwise ONE candidate with the new numbers, [0, 5] at 8+0.08 against the main of that day, and the 60+0.6 reading above 0 before a merge |
| 2026-12-26 | after-look (idea and measurement: Scout, Opus 5.6, scout/2026-12-26.md; code: the Session, Opus 5.6; search lane, not part of the round): after a late quiet move she looks at her own evaluation of the new position before deciding how much shorter to search it: one ply shorter still if the evaluation fell by 1.00 or more, one ply less short if it fell by less than 0.20 or rose. From 901,926 checked moves: the first kind is good about 1 time in 400, the second about 1 in 20, and today both are shortened by nearly the same. First principles and own measurement; a generally known kind of idea, known to the model in general terms; no page, code or test log read; every line written from scratch | Logged before any game. SCOUT +4 at 8+0.08 (-5 to +12), 35% to pass [0, 5]. SESSION +3 (-5 to +10), 30%: eval-learning used the same number for move order and read +0.64; Scout's method failed one of its own checks | PASSED (official file of #241, 8:42 am): W 2214 / L 2012 / D 4774, 9,000 games, pairs [32, 987, 2266, 1177, 38], +7.80 +/- 3.74, LLR 4.66, 0 faults: inside both forecasts, above their middles. NOT MERGED YET: its slow-clock reading comes first (#242, asked for at 9:12 am), 3,600 games at 60+0.6 against base-1226. FORECAST for it, logged 9:13 am, before any game was finished: +5 (-2 to +11), 90% that the reading is above 0. SLOW-CLOCK READING (official file of #242, 1:29 pm): W 873 / L 849 / D 1878, 3,600 games, pairs [4, 423, 921, 449, 3], +2.32 +/- 5.67, 0 faults: above 0, inside the forecast, below its middle; it guards against a loss and proves no gain at slow clocks. COUNTED AS (referee): about +4 at fast clocks, because a test that stops early at 9,000 games tends to read high, and unknown at slow ones. MERGED into main 26 December, 2:13 pm (0c829e3, bench 783984; pinned as base-1226b) | - | BUILT, 26 December, 7:16 am: branch after-look (bb39e6d, from base-1226, the main with opponent-worse), bench 783984 (main 722371), 28 unit tests, 18 of 18 protocol checks. Scout's trial build gives 783986: the two nodes are explained (it reuses a remembered evaluation even when the fifty-move counter differs; rebuilt that way, this code gives 783986 too). TEST: [0, 5] at 8+0.08 against base-1226, cap 36,000; STARTED 7:17 am (#241); about zero or below after 9,000 games: dropped. Before a merge: one 60+0.6 reading above 0, 3,600 games |
| 2026-12-26 | shelf3 (search lane, not part of the round): FIVE small ideas of Scout's (Opus 5.6), measured together by the method of sixteen matches, on today's main (base-1226b) as base. THE LIST, fixed before the first match, alphabetical, bit 0 first: (1) fine-lmr: late-move reductions are added up in 1024ths of a ply and rounded down once at the end, instead of each part being rounded (scout/2026-12-25.md, "For the Session", 1). (2) no-double-discount: in a position that was itself reached by a shortened move, late quiet moves are shortened by one ply less (scout/2026-12-26.md). (3) once-main-line: a mark in the hash entry remembers that a position was once on the main line; its later moves are then shortened by one ply less (scout/2026-12-25.md). (4) pawn-layout: one more history table for quiet moves, by pawn layout, piece and target square (same file). (5) quiet-after-capture: right after the opponent captured, late quiet moves are shortened by one ply more (scout/2026-12-26.md). First principles and Scout's own counts; generally known kinds of ideas, known to the model in general terms; no page, code or test log read; every line written by the Session from Scout's words | Logged before any match has started. SCOUT (each alone, at 8+0.08): fine-lmr +1 (-4 to +5), no-double-discount +1.5 (-5 to +7), once-main-line and pawn-layout +1 (-5 to +6), quiet-after-capture +1.5 (-4 to +6). SESSION: fine-lmr +0.5 (-2 to +3), no-double-discount +0.5 (-2 to +4), once-main-line +0.5 (-3 to +4), pawn-layout +1.5 (-1 to +4), quiet-after-capture +0.5 (-3 to +4). Picked (+0.5 or more): two of the five in the middle case; the picked readings add up to +4 or more: 30%. Match 0 (all five against main): +3 (-3 to +8). The empty columns read zero: 90%. Faults: none | CHECKS BEFORE ANY GAME: branch shelf3 (e14e27c). All switches off: 783984, main's number. Each idea alone, put on the version Scout had used, gives Scout's own bench number exactly: fine-lmr 869907, once-main-line 949893, pawn-layout 911279 (on 865599); no-double-discount 713363, quiet-after-capture 757453 (on 722371). On today's main: 704346, 736356, 768897, 737096, 655480; all five 714265. 28 unit tests, 18 of 18 protocol checks. Runs #243 (trial) and #244 (match 0) | - | RULES, those of the first two shelves (scout/2026-12-20-3.md, sections 2 to 4), fixed now: a 600-game trial of match 0 first, not counted; sixteen matches of 9,000 games at 8+0.08, each played to the end; nothing read apart until all are in (match 0 may be); an idea is PICKED at +0.5 or more, below that it is closed with its number; the "combined estimate" is printed. WHAT A PICK LEADS TO: if the picked readings add up to +4 or more, one clean bundle and one test, [0, 5] at 8+0.08 against the main of that day, then the 60+0.6 reading above 0 before a merge; under +4 they are kept for the next shelf. As a skeptic (rule 7): four of the five change the same late-move reductions, so their readings lean on each other, and this week's gains read about half as much at slow clocks. About 22 hours of GitHub's 15 machines; a candidate of Scout's with a larger forecast may go in between two matches READ BY SCOUT, 29 December, once, all sixteen matches in (#244 to #264, 144,000 games, 0 faults; one idea's margin 0.93; checked by the Session with the same command, the same numbers): pawn-layout +1.92 and once-main-line +1.51 PICKED; no-double-discount -0.54, fine-lmr -0.72 and quiet-after-capture -2.86 CLOSED. The two picked add up to +3.42 (combined +3.3 +/- 1.3): UNDER THE LINE OF +4, SO NO BUNDLE; they are kept for the next shelf. The eleven empty columns read zero, as they should. Scout's forecasts of +1 to +1.5 each: two right in sign, three wrong FOR THE NEXT (FOURTH) SHELF, written 29 December, 12:15 pm, before any of its matches (the referee's fix, Scout's file of 29 December): (1) the list is now five: expected-cuts, modest-cutoffs, once-main-line, pawn-layout, whose-pieces-hang. (2) once-main-line and pawn-layout are judged by the fourth shelf's games ALONE; their +1.51 and +1.92 here are not added in (they were picked for reading high, so those numbers probably flatter them). (3) modest-cutoffs is Scout's October idea, on record as "premise not supported; no game test", not closed (rule and forecast 0, -4 to +4: scout/2026-12-29.md); at +0.5 or more it is picked like any other, below that closed for good. The shelf starts when GitHub is free of the tests already queued |
| 2026-12-30 | shelf4 (search lane, not part of the round): EIGHT small ideas of Scout's (Opus 5.6), measured together by the method of sixteen matches on today's main (base-1226b). THE LIST, fixed before the first match, alphabetical, bit 0 first: (1) expected-cuts and (8) whose-pieces-hang (scout/2026-12-27.md), (2) modest-cutoffs (scout/2026-12-29.md), (3) near-root, (6) split-follow-ups and (7) stored-credit (scout/2026-12-30.md), (4) once-main-line and (5) pawn-layout (scout/2026-12-25.md, picked on the third shelf). First principles, Scout's own counts and generally known kinds of ideas, known to the model in general terms; no page, code or test log read; every line written by the Session from Scout's words | Logged 30 December, before any match. SCOUT: expected-cuts and whose-pieces-hang +0.5 (-4 to +4), modest-cutoffs 0 (-4 to +4), near-root +1 (-4 to +7), split-follow-ups +1 (-4 to +6), stored-credit +0.5 (-4 to +5), once-main-line and pawn-layout +1 (-1 to +3); 2 to 4 picked, together +3 (0 to +7), line of +4 met 30%. SESSION (Opus 5.6): expected-cuts 0, modest-cutoffs 0, near-root +1, once-main-line +0.5, pawn-layout +1, split-follow-ups +0.5, stored-credit +0.5, whose-pieces-hang 0 (each -3 to +4); line of +4 met 25%. Match 0 (all eight against main): +2 (-6 to +9). Empty columns read zero: 90%. Faults: none | CHECKS BEFORE ANY GAME: branch shelf4 (2e73b25). All off: 783984, main's number. Each alone gives Scout's own bench number exactly: 747005, 727350, 684287, 768897, 737096, 739205, 772715, 816724; all eight 894121. 28 unit tests, 18 of 18 protocol checks | - | RULES, those of the earlier shelves (scout/2026-12-20-3.md), fixed now: a 600-game trial of match 0 first, not counted; sixteen matches of 9,000 games at 8+0.08, each played to the end; nothing read apart until all are in (match 0 may be). PICKED at +0.5 or more, below that closed. once-main-line and pawn-layout are judged by THESE games alone (the referee's fix of 29 December). Picked readings adding up to +4 or more: one clean bundle, one test [0, 5] at 8+0.08 against the main of that day, then 60+0.6 above 0 before a merge; under +4, kept for the next shelf. ORDER: the 40/300 runs of wideclip-main go first; the shelf fills what they leave. As a skeptic (rule 7): about one in four of Scout's ideas from counts has gained so far, two of the eight are second tries, and the last shelf ended under its line |
| 2026-12-27 | exchange-reductions (idea and measurement: Scout, Opus 5.6, scout/2026-12-27.md; code: the Session, Opus 5.6; search lane, not part of the round): a late capture that loses material by exchange is searched one ply shorter than now, one that does not one ply longer. From 1,026,892 checked shortened captures: the second kind is good 12 times as often (8.89% against 0.75%) and missed 11 times as often, and both are shortened by nearly the same. First principles and own measurement; a generally known kind of idea, known to the model in general terms; no page, code or test log read; every line written from scratch | Logged before any game. SCOUT +4 at 8+0.08 (-4 to +10), 35% to pass [0, 5]. SESSION +3 (-4 to +9), 30%: the same pattern as after-look, but captures are fewer than quiet moves, and attack-capture and capture ideas before it read near zero | DROPPED by its rule, 27 December, 10:12 am (official file of #252, 10:00 am): W 2034 / L 2084 / D 4882, 9,000 games, pairs [32, 1090, 2296, 1060, 22], -1.93 +/- 3.68, LLR -2.34, 0 faults: zero or below after 9,000 games. The next run (#254) was cancelled before a game. FORECASTS: Scout +4 (-4 to +10) and Session +3 (-4 to +9): inside both, near their low ends. LESSON: the counts of shortened moves have now given one pass (after-look) and one miss; a clear pattern in the counts does not say that acting on it gains. Not merged; the branch stays | - | BUILT, 27 December, 7:12 am: branch exchange-reductions (0b15a68, from base-1226b), bench 745053 (Scout's figure exactly; main 783984), 28 unit tests, 18 of 18 protocol checks. TEST: [0, 5] at 8+0.08 against base-1226b, cap 36,000, in between two matches of the third shelf; about zero or below after 9,000 games: dropped. Before a merge: one 60+0.6 reading above 0, 3,600 games |
| 2026-12-25 | turn-zero (Trinity 2.0, first turn of the self-learning loop; plan and forecast: the advisor, Sonnet 5.6, docs/trinity-2-plan.md; Ayman's yes of 25 December, about 11:31 am, up to $50 on AWS with a trial first; cloud script: the Session, Opus 5.6): about 1 billion positions from her own games (`trinity datagen nodes=5000`, main) are ADDED to the 3.65 billion Leela positions, and main's network is trained again with nothing else changed (1024 wide, seed 20261019, 900 superbatches, so the same number of training steps). No outside source | Logged 12:02 pm, before any position is made. ADVISOR: -8 to +4 against main, middle -2; 35% for 0 or better, 8% for +5 or better. SESSION: -3, between -10 and +4; 25% for 0 or better, 4% for +5 or better. Why lower: networks #1 to #4 of October were trained on her own games and lost to Leela's data, and the two earlier "more data" tests read -3.3 and -10.9; what is new is only that her games are now much better | TRIAL HOUR STARTED by Ayman, 25 December, 12:33 pm (stack trinity-trial, CREATE_COMPLETE); engine base-1225; its positions are not used. THE FULL RUN'S ENGINE (Scout's two points, scout/2026-12-25-3.md and -4.md): branch turn-zero-engine (e4c1c29, from base-1225; bench 865599, 29 unit tests, play unchanged): plain=1 saves the network's own scores without the ending shrink and the fifty-move drift, which the search would otherwise apply a second time; full_every=4 small_nodes=600 thinks long on one move in four and saves only those positions (D. J. Wu, 2019, https://arxiv.org/abs/1902.10565, section 3.1; every line written from Scout's words). plain=1 IS USED. The split budget: the Session agrees with Scout (about 3 times the games for the same money, 26% fewer positions); THE ADVISOR SAYS YES (12:45 pm): full_every=4 small_nodes=600 with plain=1, the same machine time and money as the plain run (about 26 hours, never above $45), so about 740 million positions instead of 1 billion; the split's own speed is read from the full run's first hour (cloud/turn-zero.sh stops by itself if the whole run would then give under 700 million). The advisor's forecast is unchanged; the Session's too. SAID BEFORE IT IS READ (referee): the gain of the split is not proven for Trinity, and a reading below zero is reported as "this recipe did not pass", not as "self-learning does not work" TRIAL HOUR DONE (report.txt, attached by Ayman, read by the advisor, 2:18 pm): 2,102,937 positions in 65 minutes on 4 cores (EPYC 9R14), 481,221 an hour for each core, bench 865599, every file whole, 45% to 47% drawn, wins and losses level. For 96 cores that is about 46 million an hour the plain way and, by Scout's ratio, about 34 million with the split: some 870 million in the 25.5 hours the $45 allows, above the floor of 700 million. THE FULL RUN'S TEMPLATE IS WRITTEN (cloud/turn-zero-full.yaml: at most $1.70 an hour, deleted after 1585 minutes, so never above $45; it stops itself after an hour if too slow), checked by AWS's format checker, NOT to be started before: the machine is seen gone, a file has come home, the Credits page is read, the core limit is 96, and pairs 9 and 10 are in | - | THE LINE (plan): 18,000 games at 8+0.08, fixed length, against main; below 0: the loop stops and comes back to Ayman; 0 or above: he is asked about turn 1. TWO CHECKS BEFORE TRAINING: the size of the scores in the two sources must agree (her own print is scaled by EVAL_SCALE and the ending scale), and the files must be whole. THE FULL RUN waits for the wide network's pairs 9 and 10. ORDER RULE (Scout): the lower of 1 billion positions and what $45 buys at the trial's speed and the price shown at launch; under 700 million Ayman is asked first FAULT FOUND BEFORE THE RUN, 26 December, 10:19 am (Session): the positions of one game are written next to each other, the trainer reads a file from front to back, and nothing in the cloud script or the training script shuffled them; training on them like that would have spoiled the test. Fixed: the rented machine shuffles every file (tools/net/mix.rs, written from scratch; checked here: the same positions come out, in another order) and mixes every 15 files into one of up to 10 GB, so two or three downloads bring all home. THE DATA SWITCH is written (branch turn-zero-pc, kb16.ps1 -OwnData; not on main, needs Ayman's approval once the files are on the PC): it measures what a score is worth in both sources, from their games' results, brings her scores to the Leela data's scale, refuses if they differ by more than half, and reads the two sources in turns. Tried here on made-up files whose scale was known: it found the 70% it had to find. Her own positions here (about 85,000): K about 620 (a score of 620 wins 91 in 100). The Leela data's figure can only be read on the PC. The full run: branch turn-zero-pc, commit 456c0d4, 1515 minutes instead of 1530 to leave time for the mixing; steps for Ayman in docs/trinity-2-aws-full-run.md. The core limit is 96 (26 December). THE REFEREE'S THREE POINTS (verdict of 26 December), done 11:16 am, before the run: (1) THE SCALE is not touched on the rented machine; it is set on the PC before training, where the Leela data is, so it cannot spoil the run. Zero control: two halves of her own real positions, treated as the two sources, read 97% (100% is right; 43,000 positions each from a few hundred games, so a few percent of chance; on the PC four million a file are read). New guard: the four Leela parts must agree among themselves within 5%, or nothing is trained; a part put 20% off on purpose was caught. NO FIGURE YET for the real Leela data: it is read and written here before the training starts. (2) THE READING ORDER WAS IN BLOCKS (a Leela part, then hers, and so on: up to 300 million of hers in a row). Changed: her positions are strewn evenly through the four Leela parts; measured on marked files: her share in the first, middle and last hundredth of each file 15.4% to 16.5%, 16.0% in all; every position once, the Leela scores untouched. It writes blended copies (about 145 GB), so if the disk is too full the script deletes the re-scored positions of 5 December (117 GB; their student failed; they can be made again in 45 minutes): said in the approval notice. The earlier "more data" tests (-3.3 and -10.9) were read in blocks too; whether that cost them anything is not known. (3) The first trial used 2 files to a big one; repeated with the run's own 15: 19 files, two big ones, "DONE". (Branch turn-zero-pc, commit 2acefa2.) THE REAL FACTOR IS READ BEFORE THE MONEY IS SPENT (referee, second verdict of 26 December; applied 12:14 pm): the training script (now on main) has a switch -MeasureOnly that reads the K of the four Leela parts on the PC in about a minute, trains nothing and publishes it; needs one approval by Ayman (notice of today). With her K of 624 that gives the factor: THE GO RANGE, fixed 1:13 pm before the factor is read (the referee's correction, centred on the expected 83%): 70% to 100%: the run goes as planned; outside it, above 100% in particular: the reason is found first. SESSION'S FORECAST, before it is read: about 85% (70% to 100%), because her saved scores are the network's times 1.2. THE CREDITS PAGE IS IN (Ayman's screenshot, 26 December, 4:43 pm): about $0.10 used, $119.90 left, so the credit paid for the trial machine. THE REAL FACTOR IS READ, 26 December, 4:55 pm (job 2026-12-26-03, trinity-results nets/scores-20261226-1655.txt; four million positions of each part): K 311, 309, 309, 309 in the four Leela parts (0.6% apart), 624 in hers: FACTOR 50%, OUTSIDE THE GO RANGE (70% to 100%), so the run is held. FORECAST (85%): WRONG. THE REASON, found the same hour, and no fault: the forecast forgot that the network is taught 75% score and 25% game result. In the Leela data a score of 100 already wins 68 in 100, but the trainer's curve gives a 100 only 56, so mixing the result in teaches the network to answer with bigger numbers than the scores it was shown: 1.38 times in this unit (arithmetic, three made-up spreads of scores give the same). Then her saved scores are 1.16 times the network's own number (scale 1.2 and the search), and her quick games end less often as the score says (1.23 times; K of the network's own number on 20,000 of her positions: 526, where arithmetic gives 428 for Leela's games). 1.38 x 1.23 x 1.16 = 1.97: the whole of it. (measure/turn0_scale.py.) WHAT IT MEANS: the money buys raw positions, which this factor does not touch; it is used on the PC before training. Without it her scores would have been taught at twice their size. PROPOSED FACTOR: a fixed 60%, not the measured 50%: the first and third part make the same position's score mean the same, the second is only her games being less exact. The training script must be changed for that (another approval, once the files are home), and with it a sample of 100,000 Leela positions is brought home to check the 1.38 directly. THE DISK IS THE NEXT PROBLEM: 87 GB free (120 before the one-byte training, which saves every 10 steps); the downloads need 28 and the blended files 145: room has to be made first, see Search lane status. THE REFEREE'S RULE, written 26 December, 6:20 pm, before X is seen (her verdict: "not yet proven", because the 1.38 is arithmetic): X = K of main's network's own number on Leela positions (240,000 of them brought to the cloud after the next approval). X between 385 and 470: the explanation holds and the factor is 309.8 x 526 / (609 x X), which is 57% to 70%; outside: no training until the reason is found. This replaces the Session's round 60%. SCRIPT READY on main, tried here (needs one approval, tomorrow): it brings the sample, takes the factor as a fixed number (-OwnPercent), refuses her files if their K is not 624 +/- 10%, and frees room (-MakeRoom: the re-scored positions of 5 December and the old steps of the one-byte run). Whether the rented run may start before X is in is asked of Ayman (notice #14). STILL OPEN: his answer, and pair 10 AYMAN SAYS YES TO THE START (27 December, 9:53 am, to the advisor, notice #14), nothing to be trained before X is in. LAST LOOK at the file, 9:57 am: the file on GitHub is the checked one; its scripts and its engine are found by a fresh copy of the repository; the ceiling is 1585 minutes at $1.70, $44.91. "START THE FULL RUN" given by the Session, 27 December, 9:57 am ONE SECOND TRY (Ayman's yes in the referee's chat, 27 December; advisor's note of 10:05 am): if turn zero reads below zero, she gets one second try; the change to be tried is written down before the first result is seen; no extra money without his OK. This replaces "below 0: the loop stops" for the first reading only. The advisor names the change in advisor-notes.md; TRAINING ON HER POSITIONS DOES NOT START BEFORE IT IS WRITTEN THERE (besides the condition on X) THE FULL RUN IS RUNNING (stack trinity-full-2, started by Ayman 27 December, 10:19 am; CREATE_COMPLETE 10:24 am). The first start at 10:08 am was refused: the price of the day is $1.8054 an hour, above the file's 1.70. The advisor raised the ceiling to $2.00 and shortened the timer to 1490 minutes (run 1420): at most $49.67, inside the $50 of 25 December but above the $45 in the question he had answered an hour before; about $44.84 at the day's price. Checked by the Session, 10:31 am: only the three numbers changed, the format checker passes, the last file has about 25 minutes to spare. Forecast about 805 million positions, floor 700 million unchanged. The machine is gone by about 11:10 am on 28 December. Next: report.txt at about 12:30 pm THE SECOND START STOPPED ITSELF (trinity-full-2, 27 December, 11:57 am), as it was built to: 25.4 and 25.6 million positions an hour against a forecast of 34, so 603 million in its time, floor 700. 40,005,167 positions are saved (turn0-big-1.data); about $3 spent. My forecast from the trial was a third too high: 96 cores together get 266,000 an hour each where the trial's four got 481,000, and the split budget gives fewer positions a minute. AYMAN'S YES TO A LONGER RUN (12:34 pm): 31 hours, at most $62.33 from the credit, 760 million more, floor 650 million, stack trinity-full-3; with the 40 million about 800 million in all. CHECKED by the Session, 1:20 pm, not yet known to be started: the format checker passes, the new file numbers start at 2 and the PC's script takes all of turn0-big-1 to -9; 38 files at 47 minutes end about 55 minutes before the timer, at worst about 10 minutes before it, and every small file is saved as it is made. THE LOWER SHARE OF DRAWS (40.8%, the trial 45% to 47%) IS NO FAULT: the trial thought 5,000 positions on every move, the full run on one move in four and 600 on the others; made here both ways, side by side: 46.9% and 38.3% drawn (12,659 and 12,367 positions), and Scout's table of 25 December has 40%. THE LONGER RUN IS GOING (trinity-full-3; report.txt from Ayman, 27 December, 2:51 pm): began 12:42 pm, passed its one-hour check: 24.49 and 24.71 million positions an hour, about 737 million in its time against a floor of 650; 40.9% drawn, bench 865599. Expected end about 6:55 pm on 28 December, timer about 7:50 pm; about 780 million positions in all THE TWO BATCHES ARE DIFFERENT GAMES (the referee's question, 27 December): every start of the generator takes its random numbers from the clock at that moment, mixed with the thread's number (src/datagen.rs, `run`), and the two runs started at different times; details in docs/trinity-2-aws-log.md. Both are used X IS READ, 27 December, 4:46 pm (240,000 Leela positions, job 2026-12-27-05; measure/turn0_x.py): X = 512 +/- 4 (506, 512, 517, 512 in the four parts), OUTSIDE 385 to 470. BY THE REFEREE'S RULE: NO TRAINING UNTIL THE REASON IS FOUND, and the line is not moved. The Session's expectation (428): WRONG. THE REASON, as the Session sees it, for her to rule on: 428 is what a network would answer that repeats exactly what it was taught. Hers is blurred: on Leela's positions its number and Leela's score agree only roughly (correlation 0.73), and a blurred number is worth less a point. The blur is there on both kinds of positions (512 on Leela's, 526 on hers), so the 1.23 put down to "her quick games end less often as the score says" was wrong: most of it is the network's blur. THE CHECK THAT COULD HAVE FAILED, forecast said before it was run (K about 593, 560 to 625): her own 5,000-position search, scores as the generator saves them, on 32,000 of LEELA'S positions, so the same positions and the same results for both scores: K 598 +/- 12 for hers, 310 for Leela's: ONE OF HER POINTS IS WORTH 51.7% +/- 0.9 OF A LEELA POINT. The same tool on 24,000 of her own positions gives 660 against 630 for the scores saved in the games (4.5% apart: the tool does not know the game before the position), which would make it 54%. Three ways agree: 50% (K against K, 26 December), 52% (this check), 52.3% (the referee's formula with X = 512). PROPOSED: factor 52%, in place of 57 to 70%. Nothing trains before her word, and before the advisor's written second-try change. ROOM ON THE PC: the list of -06 is as planned (the four re-scored files of 5 December, 109 GB, and 12 old steps of the one-byte run, 111 GB in all; kept: 100, 200 ... 800, 700, 750, 800, 810); the real clean-up is queued behind tonight's pair (2026-12-27-09). Sum: 92 GB free + 111 - about 23 (the AWS files) = 180, needed about 167 THE REFEREE ACCEPTS THE REASON AND THE 52% (27 December, verdict trinity-x-outside-the-range). THE LINE FOR THE NEXT READING, written before it: the K of her files, read on the PC before training, INSIDE 562 TO 686: train with 52% (-OwnPercent 52); OUTSIDE: stop and report. Known limit, to be named if turn zero reads below zero: one factor is a straight line, the two scales are not in one. Her remark for the advisor: that the network's number agrees with Leela's score only at 0.73 may be the bigger finding, a question of direction. Lesson of hers, taken: a forecast a decision rests on is pushed before the run, not told afterwards THE CHANGE FOR THE SECOND TRY IS WRITTEN (advisor-notes.md, 28 December, 7:17 am), before any reading: main's finished network trained on for 150 superbatches on the same blend, learning rate 0.0002 falling to the end, result weight 0.25; used only if the first reading is below 0. Both conditions for the training are now met (X ruled on, the change written); it waits only for the AWS files on the PC. WHETHER MAIN'S LAST CHECKPOINT IS STILL ON THE PC (trinity-20261116-1820-wdl25-900-900, trained 17 November by the runner) is not known: nothing in the record deletes it, but no list shows it; it is looked at with the next change to kb16.ps1 that needs an approval anyway, before the second try could start A CONTROL FOR THE SECOND TRY (the referee's verdict of 28 December; the advisor's note of 4:10 pm; before the first reading): if the second try reads 0 or better, then before Ayman is asked about a next turn the same training-on is done on Leela's files alone and the two networks play each other, 18,000 games at 8+0.08, fixed. Hers ahead with the margin clear of zero: her positions earn the credit; ahead inside the margin: "not shown"; level or behind: the gain came from training on, not from self-learning NO FURTHER APPROVAL IS NEEDED FOR THE TRAINING (the advisor's question of 28 December, 5:29 pm; read in the approved version itself, 0040decd01): it takes -OwnData and -OwnPercent 52 (50 or more), checks every file's size, measures the K of the Leela parts and of HER files before anything is written, stops with nothing trained if hers is outside 562 to 686 or the Leela parts differ by more than 5%, asks for the room it needs (about 167 GB; 203 free before the download of about 23), and writes the readings and the files' fingerprints into the result. THE QUEUE LINES ARE WRITTEN and held back in runner/queue.txt (2026-12-29-01, a trial that blends, reads K and trains one step; -02, the training: 900 superbatches, result weight 0.25, weight seed 20261019, 8 king buckets, exactly main's recipe). They are let go when his files are in the folder. WHETHER MAIN'S CHECKPOINT IS STILL THERE for a second try: the approved script can say it too (a dry run with -From wdl25-900 names the newest checkpoint and whether it can be read); queued for tonight's gap or tomorrow (2026-12-28-23) THE AWS RUN IS DONE (28 December, 7:11 pm: 760,094,381 positions; with turn0-big-1 800,099,548; every one of the 38 files 40.7% to 41.2% drawn; the advisor, from Ayman's report.txt); the four files have been downloading since about 8:05 am on 29 December. SIZES AND FINGERPRINTS (docs/trinity-2-aws-log.md) are checked before any training: the trial job (2026-12-29-01) prints each file's size and fingerprint, and the training line (-02) is let go only after the Session has compared them and read her files' K; the approved script needs no change for that. WHEN: the Session proposes WEDNESDAY EVENING, 30 December, in place of that night's pair: the trial at 7 pm (about 45 minutes), read at 8:11 pm, then the training until about 5 am (about 8 hours of the graphics card). One long job a night stays the rule; pair 4 moves to Thursday ROOM ON THE DISK, a gap in Wednesday's plan found on 29 December, 8:30 am (Session): 203 GB were free on 28 December (nets/room-20261228-0138.txt); the four AWS files take about 24, so about 179 now (worked out, not read; less if copies stay in Downloads). The training asks for about 168 to begin, and its blended files take about 133, which would leave about 46: under the 50 GB below which the runner starts no job at all, so neither the training after its trial nor the next night's pair would start. second-1.data and second-2.data (about 58 GB) are what can go: nothing planned uses them (the two trainings on them lost, -10.85 and -3.29; the only other idea for them, equal-passes of 7 November, was never built and #133 took its reason away). They can be made again from the public Leela file. Asked of Ayman the same morning THE TWO OLD FILES ARE GONE; the referee's check (8:38 am: do turn zero's blend, main's own recipe, the second try or its Leela-only control read them?) was made at 9:15 am, after Ayman had already deleted them at about 8:29: NOT USED BY ANY. kb16.ps1 reads second-<n>.data only with -MoreData, and none of those queue lines or plans has it. How they were made: tools/net/newdata.ps1, 2 parts of a billion positions, from a neighbouring month's file (about 13 GB) of the public dataset linrock/test80-2024; WHICH month is not on record here, so an exact copy could be made only if that download is still on the PC (C:\Trinity\data\leela2). FOR WEDNESDAY no new approval is needed: kb16.ps1 and mix.rs are the same as at the approved commit 0040decd01 (checked with git). The advisor says yes to Wednesday evening (8:30 am) |
| 2026-12-24 | shared-net (idea and code: Opus 5.6; speed lane and measuring): the network is part of the program file, but at the start every running copy of Trinity unpacks it into memory of its own: 12.6 MB each, 25 MB each for the wide one. The PC's tests think in 14 games at once, so 14 private copies of the same numbers compete for one fast memory of 20 MB. The change: read the network where it lies in the program file. Windows and Linux keep one copy of a program file's pages for all processes that run it, so 14 engines then share one copy, also in the fast memory. The moves are the same; only speed can change. SOURCE: the Session's own reading of her code after the load checks; that a system shares a program file's pages is textbook knowledge, and sharing a network between processes is a generally known idea; no description or code read | Logged 1:14 pm, before any code or run. On the PC with 14 at once, this PC's own build: main +15% (0 to +35%); the wide build +30% (+5% to +60%). Alone: 0 (-1% to +1%). On GitHub's machines (3 copies) 0 to +3%. 25% that nothing is gained (the load may be mostly the 14 engines on 10 cores, which no sharing cures) | BUILT, 24 December, 1:18 pm: branch shared-net (cadaf8b, from main): bench 945755 (unchanged), 27 unit tests (one new: the network is read in place and equals a copy of it), 18 of 18 protocol checks. Memory of its own per engine: 18 MB instead of 37 MB (Hash 16). Speed on the cloud machine (its fast memory is 260 MB, so no gain is expected there): one copy -1.4% +/- 5.2, three copies -2.0% +/- 4.4: no difference seen, too coarse to rule out a small loss. x-wide-shared (41cb7b9, an experiment, never a candidate) is the same with the 2048 network: bench 944902 as net-wide-bundle, 18 of 18; it also carries speed-steps, which net-wide-bundle does not. QUEUED: GitHub's speed check (main, shared-net; 30 runs, 3 copies); on the PC 2026-12-24-31 to -35 (both builds with 14 at once and alone, main with 14 once more to see how far a reading repeats). A network of one-byte weights would still make its small copy for each engine; that is to be moved into the build when such a network exists. If shared-net works, the one-byte network is worth less under load than the +50% above, about what it is alone FIRST READINGS, 24 December, 2:06 pm. The PC with 14 at once: this PC's own build (the file its tests and pairs play) 1,298,480 against main's 1,094,170 of 12:54 pm: +18.7%; the AVX2 file 1,217,293 against 988,680: +23.1%. GitHub (Speed #13, 3 copies, 90 runs a build on each of three machines): +2.4%, +2.6%, +3.0% (unpacking at the start is outside the timed part, so this is searching speed). Both inside the forecast. GAME TEST: SPRT against base-1224 (main's engine), [-4, 1] at 8+0.08 on GitHub, cap 36,000. FORECAST, logged before any game: +2.7% is worth +3 to +5 at that clock (the referee's 1.7 a per cent, the row pgo's 1.4 to 2), so +4, between -1 and +8; 93% to pass. It is not tested against main on the PC: there its gain would be mostly the 14 engines sharing, which is not strength STARTED 2:13 pm: SPRT #225, queued behind lto (#223) and attack-history (#224); a second speed check with one copy at a time (#14) is queued too. MORE FROM THE PC, 2:14 to 2:26 pm, own build: shared-net ALONE 2,200,564 against main's 2,166,797, +1.6% (AVX2 file 2,194,276 against 2,213,116, -0.9%): not slower, as forecast; the wide network with sharing (x-wide-shared), 14 at once, 779,826 against net-wide-bundle's 566,098, +37.8% (of which speed-steps is about 4 points; forecast +30%, +5% to +60%). So with sharing on both sides the wide build runs at 60.1% of the 1024 build with 14 at once, not 54%: half of the PC's handicap is gone. ALONE (2:31 pm) x-wide-shared reads 1,415,535, 64.3% of shared-net's: so with sharing the PC's 14 games cost the wide build 4 points against the 1024 one, without it 12. One caution: in this check all 14 search the same position, so they read the same columns; in real games the positions differ and the gain may be smaller. FOR AYMAN, to be asked only when the game test has passed, after the referee has seen it: whether the round's next comparison (the one build against the old main, after the wide network's tenth pair) should be played with sharing ON BOTH SIDES. Putting it on one side only would be a false gain. The wide network's own pairs 8 to 10 stay as they are GITHUB, ONE COPY AT A TIME (Speed #14, 3:22 pm, 40 runs a build): +0.8%, +1.6%, +1.5%: not slower alone, a little faster GAME TEST RESULT (check-in, 25 December): #225 then #229 (continued itself): PASSED at 17400 games, W 4131 / L 3992 / D 9277, +2.78 +/- 2.61, LLR 5.03 at [-4, 1]; 0 crashes, 0 illegal moves. Its merge is the Session's (sharing on both sides of every later PC comparison, as written). | ADDED UP BY HAND from the machines' own logs, 24 December, 8:12 pm, because the test's adding-up job has waited in GitHub's queue since 4:59 pm: 14 of 15 machines (one lost to a failed download), W 1956 / L 1926 / D 4518, 8,400 games, pairs [26, 947, 2222, 981, 24], +1.24 +/- 3.74, LLR about 3.8 at [-4, 1] (wrong, see below); no faults. Forecast +4 (-1 to +8): inside, on the low side. The merge waits for the official file CORRECTED, 24 December, 10:15 pm, on the advisor's reply to the referee: the LLR of that hand count was wrong (the logistic formula; the tests use the normalized one of scripts/sprt_combine.py). OFFICIAL FILE (test-results/sprt-225.txt, 9:24 pm): the same games, +1.24 +/- 3.74, LLR 1.38 at [-4, 1]: UNDECIDED, NOT PASSED. Nothing was merged on the hand count. The test goes on by itself (#229, cap 36,000) PASSED (SPRT #225 and #229, official file of 25 December, 3:07 am): W 4131 / L 3992 / D 9277, 17,400 games, pairs [66, 1898, 4630, 2043, 63], +2.78 +/- 2.61, LLR 5.03 at [-4, 1]; no faults. Forecast +4 (-1 to +8): inside. All merge conditions hold (alone on the PC +1.6% / -0.9%, on GitHub +0.8% to +1.6%). MERGED by the routine, 25 December, 7:12 am (ccec71a): bench 865599, 28 unit tests, 18 of 18 protocol checks; pinned as base-1225. FROM NOW ON main's copies share one network and older builds' do not, so on the PC a comparison of today's main with an older build gives main about 19% of speed that is not strength: both sides carry the sharing or neither does | - | SAID PLAINLY, before any number: a tester usually has ONE Trinity thinking at a time beside other engines, so she gains little or nothing in CCRL's own games. What it changes is OUR measurements: the PC's figures for the wide network would come closer to what one copy alone does. It also makes her start quicker and use less memory. MERGE CONDITIONS: bench unchanged, the unit tests, 18 of 18 protocol checks, not slower alone on the PC or on GitHub, and a "no worse" test ([-4, 1] at 8+0.08). A gain in games on the PC from this is not a CCRL gain and is never reported as one. It touches neither side of the round's pairs, which are pinned branches; whether the round's builds should carry it is Ayman's question, asked only with numbers |
| 2026-12-27 | how-we-measure, step 1: THE CLOCK (not a change to Trinity; plan: the referee, referee/verdicts/2026-12-27-trinity-how-we-measure.md, at Ayman's request; criticised by Scout, Opus 5.6, scout/2026-12-27-2.md; direction: advisor). Release 1.0.0 against release 1.2.0, each against the usual five rated engines on GitHub's machines (pool.yml), about 1,600 games a version at each clock: 60+0.6 (11 rounds, hash 64: 1,650 games a version, one run), then 300+3 (spread, 9 rounds, hash 256: about 270 a version a run, six runs), then, after main against main there has read zero inside its margin, 40/300. THE BUILDS: branches release-1.0.0 and freeze-1.2, whose engine source, settings and network are exactly those of the tags v1.0.0 and v1.2.0 (checked 27 December with git: no difference). NOT base-1222: it has the bench of 1.2.0 (948275) but already plans its time differently in increment games (tm-front, merged 10 December) and sees repetitions differently (rep-history), so it is not what CCRL plays; the reading at 10+0.1 (pool #9, 24 December, +107.4 +/- 4.6) was made with base-1222, and tm-front was worth about +2 there, too little to matter. The builds are made on the machine for its own processor, both alike; the published v3 file is as fast as the PC's own build (speed check, 3 December), so on the PC nothing is lost by that. READING LINES (the referee's, fixed before any game): thinking time is a cause if the gap at 300+3 is at least 25 below the gap at 10+0.1, clear of the margin; clock type is a cause if 300+3 and 40/300 differ by at least 20, clear of the margin; neither: the clock is cleared. All games of all three clocks are played whatever the first ones show. Faults under 1 in 1,000. | written before any game. Gap 1.2.0 over 1.0.0, Scout: +80 (+60 to +100) at 60+0.6, +50 (+25 to +75) at 300+3. Session: +85 (+65 to +105) and +55 (+30 to +80). Margin about +/- 12 at each clock. Session's skeptic: a smaller gap at slower clocks is also what more draws alone would do, so "thinking time is a cause" would say that gains shrink, not that they were false; and GitHub's machines are slower than the PC, so 300+3 there is a shorter think than 300+3 on CCRL's. | 60+0.6: dispatched 27 December after this row was pushed. PC (step 0, load): four speed checks queued, 2026-12-27-11 to -14: each version alone and with 14 copies at once; line: a speed ratio of the two versions that changes by more than 5% under load makes the PC's gap unfair (27 December, 1:20 pm:) the step 0 speed checks were taken out unplayed. CORRECTION to the skeptic's line in the forecast column: GitHub's machines are probably not slower than the PC as it plays (Scout, scout/2026-12-27-3.md, section 2: 1.13 to 1.61 million a second with 3 games at once against 0.98 to 1.09 on the PC with 14). ORDER OF EVENTS: pool #12 was started at 11:14 am, after the plan, forecasts and reading lines were pushed, but before the referee had ruled on Scout's seven criticisms; no number of it has been seen. #13 (300+3) waits in GitHub's queue behind other runs and is cancelled if she rules against it. Scout's proposed reading rules A to D (scout/2026-12-27-3.md, section 4), written before any result, are in her inbox THE REFEREE HAS RULED (27 December, verdicts trinity-measuring-plan-seven-criticisms and -reading-rules): the order 60+0.6, 300+3, 40/300 is accepted; the slower-file lead is closed (1.06, 0.94 to 1.20, on one machine); Alexandria 9.1.0 stays. Applied by the Session, 2:15 pm: (1) A SAME-FILE TEST goes first: release 1.0.0 against release 1.0.0, 60+0.6, 11 rounds, 1,650 games a side, same openings. Reads zero inside its margin: the procedure is fair and step 1 is read as planned. Outside: something favours one side; found before any step is read. Forecast, written before any game: 0, margin about +/- 12 (outside it 1 time in 20 by chance alone). NO STEP 1 GAP, #12's INCLUDED, IS LOOKED AT BEFORE IT IS IN. (2) Scout's reading rules A and D stand as written. B and C get a third outcome, CANNOT TELL, before any 300+3 number exists: in C, if the corrected margin is wider than 20, "cannot tell clock from method"; in B and C, if step 1 finds the kind of clock to be a cause (300+3 and 40/300 differ by 20 or more, clear of the margin), "cannot tell". Then the clock question goes back to step 1's own numbers, and step 2 is read on its uncorrected line with the clock named as a possible cause. B's "nothing else is shown" is told to Ayman as "not shown", never as "cleared". (3) The 300+3 run #13, still waiting with no game played, is taken out and queued again behind the same-file test READ BY SCOUT IN THE FIXED ORDER, 28 December, 7:05 am. (1) SAME-FILE TEST (pool #14, 1.0.0 against 1.0.0, 60+0.6, 1,650 games a side): -3.4 +/- 11.0, zero inside its margin, no faults: THE PROCEDURE IS FAIR (forecast 0 +/- 12: right). (2) 60+0.6 (pool #12): 1.2.0 over 1.0.0 +68.2 +/- 11.1, no faults. By rule A (+60 to +88): the gap falls smoothly with time; 10+0.1 is not an odd one out. Forecasts: Session +85 (+65 to +105): just inside, 17 too high; Scout +80 (+60 to +100): inside, 12 too high. (3) 300+3: two of six runs are in (#15, #17); read when all six are. STEP 2's two conditions are written and met before any game of it (rule E's margin 0.13, limit 0.20; rule C's 17.4, limit 20; scout/2026-12-27-5.md): it waits for step 1, plays on GitHub's machines, about 43 hours, the 10+0.1 games of all three pairs first. NEW ENGINES ON WINDOWS (pool #16, a machinery trial): Seer, rofChade, RubiChess and Alexandria play without a fault; SlowChess is "not responsive" to the match program and played nothing; a closer look is queued. It is needed for step 3 only THE REFEREE'S TWO QUESTIONS (28 December, verdict trinity-pools-12-14-read), answered from the record: the line for the 300+3 games (at least 25 below the 10+0.1 gap, clear of the margin) stands in this row since commit f3ece24, 27 December, 11:14 am, before any game of step 1 was played; Scout's rules A to D and the "cannot tell" outcome were written on 27 December between 12:50 and 2:53 pm; the first 300+3 run (#15) finished on 28 December at 2:22 am. SO THE LINE CAME FIRST and the six runs are read by it. The build called 1.2.0 in #12, #15, #17, #18 and #19 is freeze-1.2, the release's exact source, without the three December merges; only the older 10+0.1 figure (#9) used base-1222 40/300: Scout is right (scout/2026-12-28-2.md): the referee's same-file test at 60+0.6 took the place of main against main at 40/300 for this study, and it read zero, so the six runs (9 rounds, one opponent a machine, hash 256) may be played: queued from 28 December, 6:15 pm, behind the last 300+3 run, two at a time. FORECAST before any game of them (Session): +45 (+25 to +65); the PC's own figure is +54 +/- 16. The reading of 300+3 is now a program (scout/data/2026-12-28/read-300.py) that prints nothing until six runs are in. SLOWCHESS: a missing file was put back by Scout at 10:13 am; the check of the programs is queued again THE 300+3 READER, THE REFEREE'S TWO MADE-UP SETS (28 December, 7:15 pm, before the sixth run ended; 1,620 games a version, margin 11.5): a gap of +50.1 prints "left at CCRL +36 +/- 18; difference 41 +/- 49: not shown", a gap of +69.9 prints "+53 +/- 16; difference 58 +/- 49: something besides the clock": the table's own rows (+36 +/- 18 and 41 +/- 49; +54 +/- 16 and 59 +/- 49 at exactly 70). So the reading may be trusted when the last run is in. ALL EIGHT NEW ENGINES NOW PLAY ON WINDOWS: SlowChess names itself, answers and moves since its missing opening file is there (New engines check #5); its own book is switched off by our script in every match 300+3 IS READ (29 December, all six runs, #15, #17 to #21, by the program fixed beforehand; read by Scout, the same printout here): 1.0.0 W 170 / L 244 / D 1206, 1.2.0 W 249 / L 95 / D 1276, 1,620 games a version, 0 faults: +49.0 +/- 9.4. THINKING TIME IS A CAUSE: the gap falls from +107 at 10+0.1 over +68 at 60+0.6 to +49 (drop 58 +/- 10, line 25). Forecasts: Scout +50 (+25 to +75): right; Session +55 (+30 to +80): right. RULE B: the clock leaves about +36 +/- 16 at CCRL's longer think; CCRL reads -5 +/- 46; difference 41 +/- 49: anything besides the clock is NOT SHOWN (not "cleared"); final only when 40/300 is in (two of six runs in, not opened; four to come). THE FIX the plan names for this cause: fast tests only sort ideas; a round's gain is what the slow clock reads 29 December, 1:15 pm: THE LAST TWO 40/300 RUNS ARE QUEUED (six in all: #22, #23, #24, #27 and these two). A SLIP, on record: Scout opened one of the closed runs, #23, at 12:45 pm (+60.6 +/- 26.6, 270 games a build); the 40/300 reader and its line of 28 December were not touched after it, and the reading stays the one of all six. STEP 2's reader is fixed before any game of it (scout/data/2026-12-29/read-step2.py), with a margin for "it is Trinity" that the plan lacked: asked of the referee. Whether step 2's 43 hours of GitHub are worth it is the advisor's to say (Scout's question); it cannot start before the 40/300 reading in any case 29 December, 6:15 pm: STEP 3's reader and a stricter proof that the fix works are fixed before any game of either (scout/2026-12-29-3.md; read-step3.py); the proof is asked of the referee. A SECOND SLIP, on record: Scout opened #22 too (+34.8 +/- 21.1, 270 games a build), so both finished 40/300 runs have been seen by the agent that wrote the reader; the reader and its line are those of 28 December and stay. ORDER: 40/300 is read before any step 3 game is started, because its reader counts every run of these two versions at that clock |
| 2026-12-29 | wideclip-main (network lane; code: Opus 5.6; the network and its idea: row wide-clip): TODAY'S MAIN (base-1226b) with the 2048-neuron network trained within one byte a weight in place of its 1024 one. Two things besides the network file: the size is chosen from the file at build time (as in net-wide-main), and the build writes the one-byte columns next to the network into the program file, so that every running copy reads the same ones, as shared-net does for the two-byte ones (before this they were made anew in each copy's own memory, which costs speed when many run side by side, as on the PC). No new idea from outside | Logged before any game, 29 December, 7:30 am (Session). SPEED on GitHub (3 copies): 72% to 80% of main's positions a second (the old wide network: about 64%). AGAINST MAIN IN SELF-PLAY: 30+0.3, [0, 5], cap 28800: +8, between -5 and +20; 55% to pass. 8+0.08, [0, 5], cap 36000: -4, between -20 and +10; 20% to pass. (The old wide network lost at short clocks and was level to a little ahead at long ones; one byte gives it +12.7 at 30+0.3 and perhaps +20 at 8+0.08.) AGAINST THE RATED ENGINES AT 40/300, only if it gets there: +12 over main (0 to +24); about 4 chances in 10 to meet the review's +10 line with its margin clear of zero. What could be wrong: the search's numbers are tuned for main's network, not for this one; the wide network's own ten pairs read +10.9 +/- 11.7, whose low end is about zero | BUILT, 29 December: branch wideclip-main (9b0f1fe): bench 785104 (main 783984), 28 unit tests (the one-byte columns are read in place and equal the network's own), 18 of 18 protocol checks; one bench after another in the cloud: 1.26 to 1.35 million positions a second against main's 1.38 to 1.79. The program file is 40 MB. THE RULE FOR A NETWORK MERGE stands: both clocks, then the v2 check, calibration against rated engines, an SPSA re-tune, and Ayman's own yes. If it passes at 30+0.3 and not at 8+0.08, nothing is merged and Ayman is asked, because CCRL plays the slow kind SPEED (Speed #16, 29 December, three machines, 3 copies, 90 runs a build each): -27.5%, -21.8%, -26.2% against main, so 72% to 78% of its speed: inside the forecast (72% to 80%) A SLOW READING FIRST (the referee's fix, verdict of 29 December, applied by the Session at 8:32 am, before any result against main was seen; one of the 15 machines of the 30+0.3 test had already started): if the network passes at 30+0.3, it plays main at 60+0.6, 3,600 games, before anyone asks Ayman about it. ABOVE 0: he is asked, with the fast and slow numbers side by side and the old wide network's +10.9 +/- 11.7 at 40/300 beside them. BELOW 0: it is not put to him as a merge and is reported as "faster, but weaker where it counts". Forecast for that reading, Session, now: +4 (-9 to +17), 70% to read above 0. Why it is needed: against the other wide network at equal positions it read -13.6 +/- 8.3 at 80,000 a move, so its gain is speed, which is worth less in slow games 8+0.08 FAILED (#267, official file, 29 December, 4:15 pm; [0, 5], 9,000 games): W 2176 / L 2350 / D 4474, -6.72 +/- 3.82, LLR -5.64, 0 faults. Forecast -4 (-20 to +10), 20% to pass: RIGHT. At the fast clock the network costs more time than its judgement is worth. All 30+0.3 games (#266) are played, the adding-up waits in GitHub's line. If it passes there: the 60+0.6 reading, then Ayman is asked. If it fails there too, the one-byte wide network is closed for play and nothing further is run 30+0.3 PASSED (#266, official file, 29 December, 7:15 pm; [0, 5], 7,200 games): W 1837 / L 1691 / D 3672, +7.05 +/- 4.12, LLR 3.35, 0 faults. Forecast +8 (-5 to +20), 55% to pass: RIGHT. So she loses 6.7 at 8+0.08 and gains 7.1 at 30+0.3: longer thinking favours this network, the opposite of the usual fading, which is what one hopes for at CCRL's clock. As a skeptic: a test that stops on success reads a little high; its low end is +3; and against the other WIDE network it slid the other way with more positions, so part of the pattern may simply be that every wide network needs time. THE 60+0.6 READING is started (29 December, 8:15 pm; 3,600 games, line above 0). Forecast logged at 8:32 am: +4 (-9 to +17), 70% above 0; revised now, before any of its games, after #266: +9 (-1 to +19), 88% above 0. Nothing is merged; the network rule asks for both clocks, and 8+0.08 failed, so only Ayman's own yes could take it further, after the slow reading THE SLOW READING (#268, official file, 30 December, 6:56 am; 60+0.6, 3,600 games): W 965 / L 809 / D 1826, +15.06 +/- 5.74, 0 faults: ABOVE 0, the line is met (it also passes [0, 5]). Forecast +9 (-1 to +19): RIGHT. Against main she reads -6.7, +7.1, +15.1 at 8+0.08, 30+0.3 and 60+0.6. NEXT, the advisor's note of 6:57 am: the rated engines at 40/300, before Ayman is asked anything. THE SESSION'S PLAN, written 30 December, 7:25 am, before any game of it: ON GITHUB, not the PC (the PC has seven nights of main alone and the training before it; ten more nights would end after 16 January). SIZE: six pool runs, base-1226b against wideclip-main, 40/300, 9 rounds, hash 256, spread yes, the usual five: 1,620 games a build, margin about 9; read ONCE, when all six are in, by the combined score; under 1 fault in 1,000 games. LINE: the review's own, +10 or more with the margin clear of zero. More runs would not help much: if it is truly worth +13, six runs meet the line about 65 times in 100, twelve about 75. WHAT IT DECIDES: met, Ayman is asked about the network, with all four numbers and the old wide network's +10.9 +/- 11.7 beside them; below it but above zero, he is told so plainly and nothing is asked for; below zero, closed. FOR THE REVIEW it counts only when main against main at 40/300 on GitHub has read zero (rule of 25 December). That control needs about thirty runs for its margin of 5, so it is played only if the line is met, and until then the result is called "not counted yet". As with the other builds, a build that meets the line has to confirm it on fresh games (four same-night PC pairs above 0). FORECAST (Session, Opus 5.6): +13 (+1 to +25), 62% to meet the line, 97% above zero. As a skeptic: this is a fourth shot at the same +10 line, so the confirming games matter; self-play gains usually shrink against other engines, though this one has grown with every slower clock; and the search is not tuned for it yet, which would rather add than take away THE REFEREE'S VERDICT, 30 December, before any reading (sound; the control may follow a met line), adopted: the control is main against main at 40/300, margin about 5, zero inside the margin. Until it has read zero, a met line is told to Ayman as "met, not yet counted" and he is NOT asked about a merge (this replaces "met, Ayman is asked" above). If the control does not read zero, the pool result falls and PC pairs decide. A merge question, if it comes, must say plainly that the network failed at 8+0.08, so that merging it would be an exception to the rule that a network passes at both clocks, and why (CCRL plays slow games) |

## Test queue

Lanes: search and network, both the Session's since 16 October (Coder 2
folded back after the 2048 network failed). GitHub: at most 2 search tests and 1 network test
at once. PC: one heavy job at a time, in the order Ayman chooses.

Pace rules (owner with the advisor, 20 October; tests #28-#37 were all
network, and the second week merged nothing):
- (Ayman with the advisor, 11 November, replacing the 20 October quota
  and share below:) network lane one experiment at a time, using the
  GitHub time the search lane leaves spare; search lane: a candidate
  whenever a real idea exists, no daily quota, never a test only to keep
  the lane busy. Guard: the "search lane idle" alarm stays; it is
  satisfied only by a dated line under "Search lane status" (below) from
  the last 24 hours saying why nothing is running.
- Network lane (20 October; share replaced 11 November): about 20% of GitHub test time at most, one experiment at
  a time. Current one: KB16-Seed2 (stopping rule: no third 16-bucket run
  unless Seed2 passes against main). Main changed after Seed2 started
  (speed-picker, +21.5), and Seed2's published branch carries the older
  search: before its screen, merge main into that branch (checked: merges
  cleanly), so the test compares networks only.
- Search/speed lane (20 October; quota replaced 11 November): at least 2 new candidates tested per day, from the
  forensics, Scout's list and the speed profile below. Predictions in the
  Changes table before any game.
- Search lane status (dated lines; the pace routine writes one on any
  day no search test runs or starts):
  2026-11-11: nothing running. No idea worth a test: Scout's 11 November
  file proposes no search candidate (the last three, all small changes
  to settled rules, failed); the speed profile of 28 October found
  nothing left; the Prune forensics night needs a PC night (behind
  wdl25 and Friday's calibration).
  2026-11-12: nothing running. No idea worth a test: Scout's 12 November
  file has no search candidate (it is about resumable training); nothing
  new from forensics or the speed profile. The day went to the network
  lane (resumable training built, item (6) below).
  2026-11-13: nothing running. No idea worth a test: Scout's 13 November
  file proposes none (it looked at the 50-move eval drift and set it
  aside: removing it would add 50-move draws in won endgames); nothing
  new from forensics or the speed profile. GitHub time goes to wdl25's
  two screens (network lane).
  2026-11-14: nothing running. No idea worth a test: Scout's 14 November
  file is about networks only (wdl25-900, an eval-scale setting); nothing
  new from forensics or the speed profile. GitHub time goes to wdl25 x1.2
  vs main (network lane).
  2026-11-15: nothing running. No idea worth a test: Scout's 15 November
  file has nothing to start ("wdl25-900 first"); nothing new from
  forensics or the speed profile. GitHub time goes to lowlr-tail vs
  Control2 (network lane).
  2026-11-16: nothing running. No idea worth a test: Scout's 16 November
  file has no search candidate (it is about lowlr-tail's answer, the
  night-time input stops and the network order); nothing new from
  forensics or the speed profile. GitHub time goes to the SPSA re-tune
  of wdl25 x1.2 (network lane).
  2026-11-17: nothing running. No idea worth a test: no Scout file yet
  this morning; nothing new from forensics or the speed profile. GitHub
  time goes to wdl25-900 vs main and the re-tune's run 2 (network lane).
  2026-11-18: nothing running. No idea worth a test: Scout's 18 November
  file is about networks (the wdl25-900 vs wdl25 head-to-head); nothing
  new from forensics or the speed profile. GitHub time goes to that
  head-to-head and the re-tune's run 3 (network lane).
  2026-11-19: nothing running. No idea worth a test: Scout's 19 November
  file is about wdl0's screens; nothing new from forensics or the speed
  profile. GitHub time goes to the two wdl0 screens (network lane).
  2026-11-20: nothing running. No idea worth a test: Scout's 20 November
  file is about networks (moredata-600, the WDL lever closed); nothing
  new from forensics or the speed profile. GitHub time goes to
  wdl25-900s2 vs long900s2 (network lane).
  2026-12-03, later: row 1 (lazy updates) is written, measured and
  DROPPED without games: identical search, 3% to 10% slower (Changes).
  Row 2 (double extension) is next, then row 3.
  Row 2 is written (se-double) and its test is started on GitHub the
  same afternoon; prediction in its Changes row before any game.
  Running since 1:20 and 1:23 pm: SPRT #143 (se-double) and SPRT #144
  (cont-corr, row 3). Two search tests at once is the limit, so row 4
  (the evaluation scaled by the pieces left, to Scout's shape and
  numbers of today) waits for a free slot. Scout's other points: its
  own chat cannot open the Wiki either; the three site names were added
  to the environment this chat runs in ("Default"), which covers
  Scout's chat only if it runs in the same one (two environments carry
  that name); otherwise Ayman adds the same names there.
  2026-12-03, about 1 pm: the plan is approved (Ayman, about 12:45 pm).
  Rows 1 and 2 are being prepared: their Wiki pages are read first,
  then each gets its Changes row with source and prediction before any
  game. Scout's file of today gives row 4 its shape and numbers.
  2026-12-04: yesterday's two tests ended their first 9000 games
  undecided. se-double (#143): -2.24 +/- 3.71, LLR -2.55: stopped and
  dropped by its own rule. cont-corr (#144): 0.00 +/- 3.70: stopped at
  the fast clock; one 40/10 test is started, because its source says
  the gain grows with longer searches. New today: ending-scale (plan
  row 4, Scout's shape and numbers) at 8+0.08. So two search tests run:
  cont-corr at 40/10 and ending-scale at 8+0.08. No Scout file yet at
  7:15 am. PC: the Friday 10+0.1 pair (main, then 1.0.0) is queued by
  the check-in; Ayman runs it by day with Trinity Away.
  2026-12-04, 4:15 pm: both of this morning's tests ended undecided
  and are stopped. cont-corr at 40/10 (#146): +1.22 +/- 4.59, did not
  pass: dropped by its rule. ending-scale (#145): +1.70 +/- 3.65 after
  9000; a pass at the cap is 5% to 10% likely, and its 40/10 test was
  only for a pass or a close end: stopped, not merged. Started now:
  cont4 (plan row 5, move history over four plies) and probcut (plan
  row 6), one test each at 8+0.08. Rows 7 to 10 follow one or two at a
  time. PC: the Friday
  pair is done (+109 +/- 8); the new 2048 teacher's training waits for
  Ayman's approval of the changed training script.
  2026-12-05: last night's two tests ended their 9000 games undecided.
  cont4 (#147): -0.58 +/- 3.70: stopped and dropped. probcut (#148):
  +2.08 +/- 3.74: stopped (a pass at the cap is about 10% likely).
  Started today: combo-1205, ending-scale and probcut together, one
  test at 8+0.08 (cap 36000 games, so the routine continues it each
  morning until it passes, fails or reaches the cap); its 40/10 test
  follows only on a pass. Also started: lmr-ttcap (plan row 9), a
  first look of 9000 games. Why together:
  each showed a small plus these bounds cannot decide alone (Plan after
  1.2, "What the six tests taught"). Scout's file of today has no new
  strength idea; its low-clock cap (a safety change for fast increment
  clocks) is noted as optional and stays behind the plan's rows.
  2026-12-05, 4 pm: lmr-ttcap (#150): -0.19 +/- 3.73 after 9000:
  dropped. combo-1205 (#149): +1.93 +/- 3.74 after 9000, undecided:
  continued at once as planned (#151, to 18000 of its cap of 36000).
  One search test running; rows 7, 8 and 10 of the plan are left.
  4:55 pm: row 8 (staged move generation) dropped by measurement (its
  ceiling is about 1% of speed); rows 7 and 10 are left.
  2026-12-06, 2:50 am: no GitHub test is running. combo-1205 stands at
  +1.24 +/- 1.93 after 34000 pooled games (LLR -0.19) and reaches its
  cap with the PC's ninth chunk, undecided: not merged, both changes
  dropped by its own rule. Eight plan rows are closed with nothing
  merged; rows 7 (upcoming repetition, forecast 0 to +4) and 10 (hash
  table with several entries per slot, forecast -2 to +4) are left,
  and by what these tests taught neither can pass alone at these
  bounds. Nothing is started tonight; the 7:11 routine decides whether
  either is worth a first look. The PC and the network lane carry the
  work: the student's training (ts900) is queued.
  2026-12-06, 7:15 am (pace routine): combo-1205 ended at its cap:
  +1.03 +/- 1.88 after 36000 pooled games, undecided, not merged, both
  changes dropped. No search test is running and none is started this
  morning. Considered: plan rows 7 (upcoming repetition, forecast 0 to
  +4) and 10 (several entries per hash slot, -2 to +4), and Scout's
  low-clock cap (a safety change, forecast -1 to +1). None is forecast
  above +2, and nine tests in a row have shown that a gain under +2
  cannot pass these bounds, alone or in a pair; starting them the same
  way would be testing to keep the lane busy. What would change that
  is a way to decide small gains (see "Deciding small gains", written
  today under Plan after 1.2). Scout's file of today has no search
  idea (a second file may follow). The network lane has the work: the
  student ts900 is at 334 of 900 superbatches.
  8:15 am: Scout's second file of today brings a candidate from counts
  on Trinity itself (second searches after reductions take 26.7% of
  all nodes): second-depth, started as one test at 8+0.08 with a cap
  of 36000 games that it reaches by itself.
  2026-12-07, 7:10 am (pace routine): second-depth ended at its cap,
  +1.37 +/- 1.86 after 36000 games, undecided: dropped by its rule
  (ten candidates in a row have now ended between -2.2 and +2.1, none
  above the +2.5 these bounds can show). No search test runs or starts
  this morning: plan rows 7 and 10 and the low-clock cap are forecast
  smaller still ("Deciding small gains"), and Scout's file of today
  has no search idea. GitHub's time goes to the network lane: the
  first student's test (ts900) starts now.
  2026-12-08, 5:35 am (Session): no search test is running. The lane's
  top item since the advisor's note of 7 December, 5:45 pm, is the
  endings fault; its step 1, the measurement, is done this morning
  (section "Endings" below the plan; measurements/2026-12-08-endings).
  A candidate follows only after that note's order: measured first,
  then source and prediction, then code.
  2026-12-08, 6:05 am (Session): candidate ending-pawns is running:
  #161 at 8+0.08 against base-1203, [0, 5], continuing by itself up
  to 36000 games, and #162 at 40/10 as the second reading (up to
  24000). Before the first game it was checked on the measured
  positions (its row in Changes; measurements/2026-12-08-endings,
  "Step 2"): the endings of 6 to 13 pieces are +0.1 points too high
  with it against +6.0 for main. One small group missed the
  prediction, so by its merge rule a pass is Ayman's decision, not
  the routine's. PC: six chunks by day (TestId endpawns), and
  tonight the calibration of ending-pawns, main and 1.0.0.
  2026-12-08, 7:15 am (pace routine): ending-pawns is the lane's one
  test: #161 (8+0.08) and #162 (40/10) are both in their first run
  since 6:03 am (about four hours a run), no result file yet; they
  continue by themselves. Nothing else is started: the next endings
  candidate waits for this one's reading, and the two tests use the
  GitHub time. Read: Scout's second file of 7 December (plan row 10,
  the hash table: its figure corrected in the plan; about +1 at CCRL
  that no test of ours can show unless its cost per node comes under
  1%; not started). Scout's file of today was not in at 7:11 am. No
  new advisor note; the priority note of 7 December is marked.
  The second student (tsw14) stays untested by its rule, so Scout's
  forecast for its scale (1.00 to 1.03) is not measured.
  2026-12-08, 2:45 pm (Session; Ayman asked "where are we now?"):
  ending-pawns FAILED at 8+0.08 (#161: -5.64 +/- 3.67 after 9000,
  LLR -5.04) and is not merged. 40/10: -0.49 +/- 3.14 after 12000,
  running to its cap as a reading (#164). Calibration pair: 3559
  against main's 3561 (gap -3 +/- 8). Scout's file of today (read):
  the fault comes from the training data (games between far stronger
  engines, where such endings are won) and no training choice moves
  it, so no ending-weighted training; her ending moves are no better
  and no worse with the table (referee check). So the honest number
  is not a source of strength; the half-points lost in endings are
  single inaccurate moves (game 69: 62...Bc5 and 65...f4), which is
  ordinary playing strength. No second version is started for
  strength: every reading says about zero or less. What remains of
  this fix is what people read: the same table applied only to the
  score she PRINTS, her play unchanged (Scout names it and does not
  propose it; it is Ayman's choice: Decisions needed, 8 December).
  Search lane otherwise: nothing new started; plan rows 7 and 10 as
  on 7 December.
  2026-12-08, 3:46 pm (Session; advisor's note of 3:15 pm, brought by
  Ayman): its approach 1 is prepared as candidate ending-draws (row in
  Changes, logged before any code): three kinds of drawish ending
  only. Its "check first" is answered by counting: ending-pawns did
  not lose through the pruning margins (pruning-counts.txt). Approach
  3 (the network) is closed by Scout's measurement of this morning
  (scout/2026-12-08-2.md); no PC night is queued for it. Approach 2
  is the same mechanism as approach 1 (a low score for the drawish
  ending is the reluctance to trade into it); Scout's count of such
  trades comes on 9 December. Also on rereading: #161 and the 40/10
  test have nearly the same time per move (about 0.2 to 0.25 s), so
  their difference (-5.6 against -0.5) is more likely chance than a
  matter of time control; together they say about -2.6 +/- 2.4.
  2026-12-08, 4:04 pm (Session): ending-draws is coded (branch
  ending-draws, bench 927032), checked before any game (its row:
  the three kinds honest on fresh positions; in game 69 no 65...f4)
  and running: #165 at 8+0.08, [0, 5], up to 36000 games by itself.
  #164 (ending-pawns at 40/10) runs out to its cap as a reading; that
  candidate is closed. PC: eight chunks of ending-draws queued for
  the evening and night (2026-12-08-10 to -17), after the 1.0.0
  calibration that is due about 4:30 pm.
  2026-12-08, 5:20 pm (Session): Ayman answered the Decision of 2:45
  pm with YES on the advisor's three terms (advisor's note of 5:16
  pm). Planned as print-endings (row in Changes: the table on the
  printed score only, a RawScore switch, a "no worse" test that
  checks results). Not coded yet, by the note's timing: after #165
  is decided, so that one table is built, not two.
  2026-12-09, 7:35 am (pace routine): overnight both ending tables
  FAILED and are closed: ending-draws #165 -5.02 +/- 3.69 after 9000
  (PC chunks -1.93 +/- 2.74 after 16000; pooled about -3.0 +/- 2.2),
  dropped by its rule; ending-pawns at 40/10 reached its cap at
  -0.78 +/- 2.23 after 24000 (#166). Nothing merged. With #165
  decided, print-endings is built (the table on the printed score
  only, RawScore switch; bench equal to main's, 200 of 200 best
  moves equal) and running: #167 at 8+0.08, bounds [-4, 1], up to
  36000 games, with a count of how the games ended; it is merged on
  a pass (Ayman's yes of 8 December). PC: Ayman clicked Trinity Away
  at about 7:19 am ("continue with next thing"); eight chunks of
  print-endings are queued. No other search test: Scout's file of
  today, with its view of the advisor's approaches and its count of
  trades into drawn endings, was not in at 7:21 am; nothing else is
  started before it is read. No new advisor note since 8 December,
  5:16 pm.
  2026-12-09, 1:40 pm (Session; Ayman: "run", after the advisor's note
  of 9:57 am): tm-front (Scout's candidate of today: the clock divisor
  25 becomes 20) is logged, built (bench equal to main's) and running:
  #169 at 8+0.08, [0, 5], up to 36000 games; a time candidate, merged
  by the routine on a pass with 0 games lost on time. print-endings
  continues: #167 +1.35 +/- 3.61 after 9000 (LLR +1.56 of 2.94), #168
  running; with the PC's six chunks 21000 games, +0.15 +/- 2.40.
  Scout's file of today is read: no bad trade into an ending in her
  79 CCRL games (28 such captures, none costly), her lost points are
  spread over the whole game, and all three ending approaches are
  closed; what is left of the ending work is the printed score.
  2026-12-09, 4:10 pm (Session; Ayman: "run"): two tests are running:
  print-endings #170 (GitHub 18000 games so far, +1.16 +/- 2.56, LLR
  +2.83 of the 2.94 a pass needs; with the PC's 16000, -0.06 +/-
  1.88) and tm-front #169 (first run; first PC chunk since 3:20 pm).
  Scout's second file of today is read: tm-pieces (the clock divisor
  follows the pieces) is logged as planned and, by the advisor's note
  of 4:10 pm, waits for #169 and for the referee's verdict on Scout's
  phase measurement. New standing rules of today (CLAUDE.md, Visiting
  Referee) are in use: a "Raw numbers" block under every report, and
  an item in ayman803/referee for every merge and close (the two
  closes of this morning, ending-pawns and ending-draws, were filed
  at 4:10 pm).
  2026-12-10, 7:05 am (Session; Ayman at 7:00 am: "whats next"): both
  tests ended at their caps overnight, undecided: print-endings +0.22
  +/- 1.82 after 36000 (LLR 2.89 of 2.94; with the PC -0.29 +/- 1.52
  over 52000) and tm-front +1.48 +/- 1.82 after 36000 (LLR 0.62; with
  the PC +1.89 +/- 1.52 over 52000). Neither is merged by the routine:
  each rule says a pass. Both are put to Ayman as decisions with the
  Session's advice to merge (Decisions needed, 10 December), and both
  are filed for the referee. tm-pieces is built when he has answered
  about tm-front, on main as it is then. No search test is running
  this morning for that reason, not for want of an idea. Scout's file
  of today: no new idea; it keeps tm-pieces' forecast.
  2026-12-10, 7:14 am (Session): Ayman answered "yes to both". tm-front
  (85a6f3a) and print-endings (d3603df) are merged on his decision and
  pushed; base-1210 is the new base. Recorded as the advisor's note of
  7:15 am asks (tm-front: about +2, unconfirmed, increment games only;
  print-endings: no harm), here and in the referee's fact sheet. The
  test workflow asks Trinity for the raw score from now on and stops a
  self-continuing test when a game is lost on time. tm-pieces is coded
  in its increment form (branch tm-pieces, fd23bd3, bench 948275) and
  NOT started: by the same note it first gets a form for the
  moves-to-go branch, or a reason why not, and is then tested at 40/10
  as well as 8+0.08. No test is running this morning for that reason.
  2026-12-10, 7:36 am (Session, with the pace routine of 7:11 am):
  tm-pieces has its second form (games with a moves-to-go counter: a
  period's clock is divided over the moves expected before the ending
  when that is fewer than the moves to the control), measured first
  on her 82 CCRL games and in 40 clocked games (measurements/
  2026-12-10-clock), forecasts and merge rule logged before any game
  (its row). Running since 7:34 am against base-1210: #175, form A at
  8+0.08, [0, 5], up to 36000 games; #176, form B at 40/10, [-4, 1],
  up to 24000. Both stop for a look when a game is lost on time. PC:
  eight chunks of tm-pieces at 8+0.08 queued (2026-12-10-01 to -08).
  Decision open with Ayman: one approval for the six scripts (our own
  matches ask for the raw score).
  2026-12-11, 7:01 am (Session; Ayman at 6:59 am: "run"): tm-pieces is
  CLOSED in both forms: form A failed at its cap (#182, +0.21 +/-
  1.84 after 36000; with the PC's 32000 games -0.22 +/- 1.34), and
  by its rule form B goes with it although it passed its no-worse
  test at 40/10 (#181, +0.83 +/- 2.21 after 24000). Nothing merged.
  No test is running and none starts this morning: there is no
  candidate. Considered: the clock divisor 18 (closed with tm-pieces:
  tm-front's about +2 was the forecast's whole size and this follow-up
  found nothing more); plan rows 7 and 10 (forecast +1 or less each;
  row 10's cost per node would have to be under 1% first); the
  low-clock cap (about 0, a safety change); form B alone (no case
  without form A). Scout's file of today was not in at 7:01 am.
  PLAINLY, for Ayman and the advisor: since 1.2.0 was frozen on 1
  December fifteen candidates were written (the fourteen rows of
  Changes from 3 December on, and one network; search, speed,
  clock, endings). None passed a test for a gain (tm-pieces' second
  form passed a "no worse" test). Two were merged on Ayman's
  decision: tm-front (about +2, unconfirmed, increment games only)
  and print-endings (no strength). That is about +2 in ten days of
  steady testing, against a gap to rank 50 of about 15 on our own
  estimate. The search and clock lanes have no idea left that is
  forecast above +2. This is the flattening rule 8 speaks of, not yet
  "several weeks" of it: the last passed test was 19 November. The
  next facts are tonight's calibration of the new main and
  Saturday's weekly CCRL check (1.2.0's own rating).
  PC tonight: the Friday pair, main then 1.0.0 at 10+0.1 (queued;
  the check-in left it to the routine because one pair already ran
  this week, on 8 December, before the two merges). FORECAST, before
  any game: main's gap over 1.0.0 the same night +105 to +121,
  middle +113 (8 December: +111 with the 1.2.0 engine; tm-front adds
  about +2 at an increment clock; a gap moves by about 9 from night
  to night). It is the first measurement of the merged engine against
  the rated engines, and the first under the approved RawScore
  scripts, so her games there are stopped as before.
  2026-12-11, 7:15 am (Session): Scout's file of today arrived at
  about 7:05 am with one candidate, rep-history (a correction: a
  position seen once before the search began is not yet a draw).
  Logged before any code, built (bench equal to main's), checked on
  game 178 (the false 0.00 is gone, the moves are the same), and
  running: #183 at 8+0.08, bounds [-4, 1], up to 36000 games; merged
  by the routine on a pass. Scout also withdraws its phase sum as a
  way to forecast clock changes, and has no further clock idea.
  PC: Ayman clicked Trinity Away at about 7:08 am, so the two
  calibrations start from 7:30 am; eight chunks of rep-history follow.
  2026-12-11, 4:40 pm (Session; Ayman: "trinity away in 1 hr from
  now .. whats planned"): rep-history PASSED its no-worse test (#184:
  +1.66 +/- 2.60 after 18000, LLR 3.53) and is merged by its rule
  (40865c5): the first candidate to pass a test since 19 November.
  No test is running now and no candidate waits: Scout's tm-ahead
  (about +3 from "ahead" positions, less in whole games) is measured
  and not proposed for a test of its own. TODAY'S CALIBRATION PAIR
  (10+0.1, PC idle, 7:32 am to 1:27 pm): main about 3560, 1.0.0 about
  3451: gap +109; forecast +105 to +121, middle +113: RIGHT. The 11
  games main lost on time are not tm-front's doing: 1.0.0, with the
  old clock, lost 11 too the same day (6 and 8 on the two earlier
  days); it was the day, not the engine. The watch is closed.
  PC TONIGHT (queued; long jobs, so 5 minutes after Trinity Away or
  from 9 pm): a pair at 40 moves in 300 seconds with 256 MB, main
  then 1.0.0, about 4.5 to 5 hours each. Why: CCRL 40/15 is a
  repeating control, and our own figure at such a control rests on
  480 games of the 1.2.0 engine and 320 of 1.0.0 (1 to 3 December:
  main 3559, 3566, 3558; 1.0.0 3517, 3508; gap about +48, far below
  the +109 at 10+0.1). FORECAST, before any game: main 3545 to 3575,
  1.0.0 3500 to 3525, gap +30 to +70, middle +48 (160 games each: a
  gap from one pair is +/- 23). It adds to that figure; it decides
  nothing by itself.
  RESULT (check-in, 12 December; both runs idle throughout, no stop,
  0 games lost on time): main (bench 948275; the 1.2.0 engine plus
  tm-front, print-endings and rep-history) about 3575 (2026-12-11-11,
  4:57-8:46 pm; akimbo +137, Patricia +112, Bread +55, Prune +22,
  Hobbes -55 = 42.2%); 1.0.0 about 3497 (2026-12-11-12, 8:46 pm-0:37
  am; -11, -22, +22, -22, Hobbes -150). Same-night gap +78 +/- about
  23. Against the forecast: main 3545 to 3575: RIGHT (at its top);
  1.0.0 3500 to 3525: WRONG by 3 (below); gap +30 to +70: WRONG
  (above). With the earlier pairs (+66, +42) the slow-clock gap is
  about +60 over three pairs; this one's main is not the same engine
  (three merges since). Referee inbox:
  2026-12-12-trinity-slow-clock-pair.md.
  2026-12-12, 7:15 am (pace routine): nothing running and nothing
  starts: there is no candidate. Scout's file of today has no new idea
  (its measurement for the advisor: her printed score runs 1.5 to 2.6
  times the referee's, more with fewer pieces and more when ahead, but
  an overrated edge does NOT come before her give-aways, so a
  printed-score change is no fix for them); its clocked checks of
  yesterday gave tm-ahead +2.7 +/- 3.1 and the referee's own clock
  variant -1.9 +/- 5.1 (1,000 pairs), neither proposed for a test.
  Considered and not started, as on 11 December: plan rows 7 and 10
  (forecast +1 or less each), the low-clock cap (about 0), the clock
  divisor 18 (closed with tm-pieces). No advisor note is open for the
  Session. Network lane: no experiment (teacher-student closed on 8
  December; nothing else planned).
  The one open study is Scout's "weaker when ahead": its decisive
  check needs tools/net/data/calibration-sides.txt, which appears when
  Ayman double-clicks C:\Trinity\tools\net\Export-Sides.bat (asked 11
  December, about 5:08 pm; not yet there at 7:15 am). Scout's tool for it is
  ready (scout/sides-check.py), rule fixed before any number.
  ONE MEASUREMENT QUEUED (PC, about a minute when idle, an approved
  script: 2026-12-12-01, scripts/timeuse.ps1): how she spends the
  clock in her 40/300 calibration games, against the same opponents'
  use, from the game files of last night and of 29 November to 3
  December. Why: all December clock work used her CCRL tournament
  games, which have an increment; CCRL 40/15's own games count moves
  to a control, and for that branch of her clock nothing has been
  measured since October. FORECAST, before any number: she carries a
  median of 15 to 40 seconds over each 40-move control (5% to 13% of
  the 300), her opponents 5 to 25; her first 20 moves get less time
  than theirs. RULE, fixed now: only if she carries at least 10
  seconds more than her opponents over the first control, on at
  least three of the four nights of main, is a clock candidate for
  that branch written (forecast then: +0.5 to +2 at 40/10; it would
  face the same small-gain problem as tm-front). Otherwise the branch
  is left alone and this line of clock work is closed.
  PC tonight: nothing else. No more calibrations this week (the 10+0.1
  pair and the 40/300 pair both ran on 11 December; rule 13's once or
  twice a week is met), no candidate for test chunks, no network to
  train: the PC sleeps.
  RESULT of that measurement (Session, 12 December, 1:17 pm; job
  2026-12-12-01 ran 11:43 to 11:45 am, PC idle, DONE; reports in
  trinity-results, test-results/timeuse-<night>.txt). Main at 40/300,
  the five nights of 29 November, 1, 2, 3 and 11 December (160 games
  each; I wrote "four nights" above, there are five):
  - clock carried over a 40-move control, median: Trinity 15.1, 13.8,
    12.9, 14.1 and 13.7 seconds; her opponents 38.1, 38.0, 38.4, 38.2
    and 35.9. She carries about 24 seconds LESS than they do, every
    night.
  - seconds a move, median, Trinity against opponents (the five nights
    lie within 0.6 s of each other; these are 11 December's): moves
    1-10 5.6 against 7.8; 11-20 5.5 against 6.9; 21-30 5.6 against
    6.1; 31-40 6.0 against 5.0; 41-60 6.2 against 7.3; 61 on 5.9
    against 6.0.
  - move time as a share of the planned time, median: 0.71 to 0.73
    (opponents, measured by her rule, 0.85 to 0.88).
  - release 1.0.0 on its three nights, for comparison: carried over
    30.1, 34.3 and 28.3 seconds; 3.9 to 4.2 seconds on moves 1-10;
    share of the plan 0.53 to 0.54. Main already spends more and
    sooner than 1.0.0 did.
  AGAINST THE FORECAST: carry-over "15 to 40 seconds" for her: at its
  bottom edge and just under it on four nights; "5 to 25" for her
  opponents: WRONG (36 to 38); so the direction was WRONG: there is no
  unused clock at the control to win back. "Her first 20 moves get
  less time than theirs": RIGHT (about 28% less on moves 1-10, 20%
  less on 11-20; she gives more than they do on moves 31-40).
  BY THE RULE fixed before the numbers: the condition (she carries 10
  seconds or more above her opponents on at least three nights) is not
  met on any night, so no clock candidate is written for the
  moves-to-go branch and this line of clock work is CLOSED. What the
  numbers do show, for Scout and the advisor and not as a candidate:
  within a period she spreads her time almost evenly where engines of
  her strength spend it early. That is the shape tm-front moved in
  increment games (about +2, unconfirmed); a like shift here would be
  forecast at +2 or less, which the tests cannot confirm, so it
  belongs, with tm-ahead, in a bundle of small clock pluses if one is
  ever made. Referee inbox: 2026-12-12-trinity-clock-at-the-control.md.
  The referee's verdict on last night's slow-clock pair is read
  (verdicts/2026-12-12-trinity-slow-clock-pair.md: "sound as one
  reading, but +78 should not replace the earlier figure"; pooled
  +58 +/- 16; another pair can wait for the next scheduled
  calibration): the goal tracking of this morning already uses the
  pooled figure (+59 +/- about 18), and no further pair is queued.
  1:17 pm: Ayman wrote "trinity away"; nothing is queued, so the PC
  goes back to sleep. Nothing waits on the PC.
  2026-12-13, 7:13 am (pace routine): nothing running and nothing
  starts: there is no candidate in either lane.
  - Scout closed "weaker when ahead" last night (scout/2026-12-12-2.md):
    on 19,562 calibration games at 10+0.1 it is NOT shown. From a lead
    of 0.5 to 1.5 she scores 3.5 points above her opponents, not 3
    below; she won 1,152 of 2,222 games with a lasting lead (52%), her
    opponents 566 of 1,276 (44%). What is left (she draws a little more
    from leads than her standing predicts) is worth about 2 Elo if all
    of it is real. Not settled at slow clocks, where the games are too
    few; Scout keeps counting. Her score standing still in a shuffle is
    explained (stored results) and its repair gained nothing (-4.6 +/-
    9.9 over 600 pairs): not proposed.
  - Scout's file of today: nothing for the search lane. One network
    measurement, run by Scout in the cloud (no PC, no test of ours):
    the wide network at equal time with the clock taken out, at four
    search sizes; forecast -38, -26, -17, -10; "closed" at -10 or
    worse on the largest, "the question goes to Ayman" at 0 or better.
    Scout also measured where the points are made: against a stronger
    engine the leads are there with 24 or 25 pieces still on.
  - Considered and not started: an earlier use of the clock in games
    with a moves-to-go counter (yesterday's time-use numbers: 5.6
    seconds against her opponents' 7.8 on moves 1-10). It is the shape
    tm-front moved in increment games, where the calibration score
    did not move with it (55.2% on 8 December, 54.9% on 11 December);
    forecast +2 or less, which [0, 5] cannot confirm; closed yesterday
    with the carry-over rule, and the referee's verdict on that item
    ("sound") says to leave it unless a later finding points there.
    Scout's "leads are made early" is about who plays the full board
    better, not about time. Plan rows 7 and 10: as before.
  - No advisor note is open for the Session.
  PLAINLY, for Ayman and the advisor (rule 8): the last candidate to
  pass a test for a gain was the network of 19 November, 24 days ago.
  Since 1.2.0 was frozen on 1 December: sixteen candidates (the
  fifteen counted on 11 December, and rep-history) and one long study;
  merged: tm-front (about +2, unconfirmed), print-endings (no
  strength), rep-history (+1.7 +/- 2.6, a no-worse pass). If Scout's wide-network measurement
  ends "closed", both lanes are empty with no idea forecast above +2,
  and the choice rule 8 names (park, or a next line of work) is
  Ayman's to make; it is then written as a decision line. Two facts
  still come in by themselves: 1.2.0's own CCRL rating (3512 +/- 81
  after 29 games; a new 44-game tournament has started) and Scout's
  slow-clock counts.
  PC: nothing queued and nothing to queue (no candidate for chunks; the
  week's calibrations are done). If the wide-network question goes to
  Ayman and he says yes, the PC's idle nights are what it needs.
  2026-12-13, 9:36 am (pace routine again, on Ayman's "run"): still
  nothing running and nothing starts. New since 7:13 am:
  - The referee's verdict on Scout's study, read (ayman803/referee,
    verdicts/2026-12-12-trinity-converting-leads.md, 9:32 am): "sound
    with one issue". Solid: the arithmetic, the plan fixed beforehand,
    the Prune control (she converts as Prune does: 68.0% against 67.7%
    by positions, 69.2% against 67.1% in lasting-lead games). The
    issue: of Scout's four headline numbers one is outside its margin
    ("with draws", form (a): -2.82, -5.02 to -0.54), so the fair
    wording is "probably a small excess of draws when she is ahead,
    about 1 to 2 points of a hundred, between 0 and about 3; about 1
    to 2 Elo, under 5", not "nothing shown". It also says closing is
    Ayman's call (his brief made it depend on the result staying
    inside its margin), that Patricia's row needs a rerun before it is
    trusted, and that the slow clock, where it matters most, stays
    open (40/300: -10.1 and -11.5, margins just reaching zero, on 564
    positions). Put to Ayman as a decision line today.
  - CORRECTION to this morning's line and to the Session's reply of
    7:14 am: "she won 1,152 of 2,222 games with a lasting lead (52%),
    her opponents 566 of 1,276 (44%)" is true as counted but flatters
    her, because her opponents are on average weaker than she is
    (referee). The fair row is Prune, her equal: 154 wins of 378
    (40.7%) against 104 of 281 (37.0%). And "not shown" should have
    carried the referee's "one number of four is outside its margin".
  - The referee's bookkeeping point (59,885 scored against 57,348 +
    2,574 = 59,922), checked by the Session: nothing is missing. The
    file has 60,000 lines, 59,922 without file 11, and 37 of those
    positions occur twice, in two different games (59,885 different
    positions); Scout's score file holds one line a position.
  - Ayman ran Export-Sides.bat again at 9:33 am: the file is unchanged
    (Runner check-ins, 9:35 am). Nothing to redo.
  - Scout's wide-network measurement: no result yet (about ten hours
    from 7 am).
  No candidate from the verdict: an excess of draws worth 1 to 2 Elo
  at a fast clock is below what [0, 5] can confirm, and at 40/300 the
  PC plays 160 games in 3.8 hours. Scout's build for it (a draw
  counted as slightly bad when she is ahead) stays unrun; its repair
  of the stored score was tried in a cheap match (-4.6 +/- 9.9 over
  600 pairs) and is not proposed.
  2026-12-13, 10:19 am (Session; Ayman: "new from advisor at github"):
  the advisor's note of 10:09 am records Ayman's decision: "weaker
  when ahead" is closed at fast clocks and kept open at slow clocks
  (the decision line is closed: YES). No test starts from it. What the
  Session does for the open half:
  - PC, SLOW-CLOCK GAMES FOR SCOUT'S COUNT (queued: 2026-12-13-01 to
    -04, main at 40/300, 16 rounds, 160 games each, about 3.8 hours
    each; long jobs, so from 9 pm, two a night, or 5 minutes after
    Trinity Away). Why: the count has 826 slow games and 564 positions
    in its groups, "too thin to judge" (referee); its two numbers,
    -10.1 and -11.5, have margins that just reach zero. No new slow
    games come in unless the PC plays them, and the PC has nothing
    else to do. PLAN, fixed now: up to 16 runs (2,560 games, which
    with the 826 halves the margins), four queued at a time by the
    routine; stopped sooner when Scout's own rule is decided either
    way, or when Ayman wants the PC for something else. Main only;
    1.0.0 is not replayed for this (rule 13's reference run of the
    week is done; these runs' ratings are a by-product, "reference
    from 11 December").
    FORECAST, before any game: each run 3545 to 3590 (the five runs so
    far: 3574, 3559, 3566, 3558, 3575; a run is +/- 25); the mean of
    the first four 3555 to 3580; against Hobbes 39% to 45% over the
    four runs together (128 games; corrected at 10:21 am, before any
    game: "38% to 46% in each" was too narrow for 32 games, where one
    run moves by about 9 either way); 0 or 1 game lost on time in all
    four together. About Scout's
    count nothing is forecast here: its rule and forecast are Scout's
    to write before it looks.
    RESULT, run 1 (2026-12-13-01, 11:42 am to 3:32 pm, PC idle, DONE
    after 229 minutes; recorded 5:15 pm): main about 3560 +/- 16 by
    the script (W 26 / L 9 / D 125, 55.3%; akimbo 64.1%, Patricia
    59.4%, Bread 59.4%, Prune 51.6%, Hobbes 42.2% with 1 win and 6
    losses). Inside "3545 to 3590": RIGHT. Run 2 started at 3:32 pm
    and was stopped at 3:39 pm by Ayman's own use of the PC (not
    counted, plays again); he clicked Trinity Away again at about
    5:14 pm.
    RESULT, runs 2 and 3 (check-in, 14 December; both idle
    throughout, DONE, 0 games lost on time): run 2 (2026-12-13-02,
    5:20 to 9:49 pm, 269 minutes) about 3566 +/- 19 (W 31 / L 10 /
    D 119; akimbo 60.9%, Patricia 71.9%, Bread 57.8%, Prune 53.1%,
    Hobbes 39.1%, 0 wins 7 losses); run 3 (2026-12-13-03, 9:50 pm to
    2:06 am, 257 minutes) about 3559 +/- 20 (W 25 / L 11 / D 124;
    62.5%, 60.9%, 56.3%, 53.1%, Hobbes 39.1%, 0 wins 7 losses). Each
    inside "3545 to 3590": RIGHT. So far (three runs): mean 3562,
    Hobbes 38.5 of 96 = 40.1%, 0 time losses, all on track for the
    four-run forecasts. Gap over 1.0.0: +69 and +62, reference from
    11 December (3497 at 40/300). Run 4 (2026-12-13-04) is queued.
    Referee inbox: 2026-12-14-trinity-slow-runs-2-3.md.
    THE PLAN AND RULE 8 (advisor's note of 4:19 pm, Ayman's words):
    Trinity is parked when the CCRL tournament "Trouble at the
    Funplex" has ended, if Scout's wide-network check has failed or
    is not positive; until then the queued PC runs go on. So these
    runs stop at the park at the latest, whatever their number then.
    STOPPED AFTER THREE RUNS (pace routine, 14 December, 7:12 am):
    run 4 (2026-12-13-04) is taken out of the queue and no more are
    queued for the count. Scout's file of today (section 3) tested
    what the count can decide on made-up slow games: with all 16 runs
    (2,560 games) a real fault of 6 points of a hundred moves its
    number by about 2.5 while chance moves it by about 5.5 either way;
    to see 6 points would take more than 20,000 slow games. And the
    "lean" that made the runs worth playing is withdrawn: -10.1 and
    -11.5 read -7.4 to -10.4 when nothing is wrong (about -1 to -3
    left, margin about 11). The plan said "stopped sooner when Scout's
    own rule is decided either way"; it cannot be decided, so playing
    on would be games for their own sake. As slow readings of main the
    runs add little now: eight runs of main (3574, 3559, 3566, 3558,
    3575, 3560, 3566, 3559; mean 3565) against three of 1.0.0.
    THE FOUR-RUN FORECASTS, scored on the three runs played: mean
    3562 ("3555 to 3580": RIGHT); Hobbes 38.5 of 96, 40.1% ("39% to
    45%": RIGHT); 0 games lost on time ("0 or 1": RIGHT).
    Referee inbox: 2026-12-14-trinity-slow-runs-stopped.md.
  - THE FULL SLOW GAMES FOR SCOUT (fifty-move draws and frozen-score
    stretches cannot be counted from sampled positions): the hand-run
    Export-Sides is extended to publish, in the same double-click, the
    complete games main played at a moves-to-go clock
    (tools/net/data/calibration-slow-games.pgn; each game carries its
    game file's name in a Source tag). No runner script changes, so
    no approval is needed. Ayman is asked for the double-click when
    the first new runs are in, not before.
    Built and tested in the cloud (10:21 am) against a stand-in copy of
    the repository and stand-in game files: both files published; a
    second run publishes nothing ("unchanged since the last run", so
    no more empty commits like this morning's c4a143e); 16 of 16
    stand-in slow games came through with their Source tags and are
    read by the engine's own games reader; Check-Scripts clean. Not
    yet run on the PC.
  2026-12-14, 7:12 am (pace routine): nothing running and nothing
  starts: there is no candidate in either lane, and by Ayman's
  decision of 13 December Trinity is parked when the Funplex
  tournament has ended unless Scout's wide-network check is positive.
  - Scout's file of today: no new idea. Its wide-network check was cut
    off by a restart of its machine and started again at 6:47 am; the
    result comes tonight. It is OPEN, not failed and not passed (the
    one size seen before the restart: -48.4 +/- 15.0 at 20,000 nodes,
    forecast -38).
  - Fast clocks, the correction the referee asked for: every "with
    draws" number now has zero inside its margin; "no difference
    shown" is the wording.
  - Slow clocks: the lean is withdrawn and the count cannot decide at
    any number of games the PC can play (above, "STOPPED AFTER THREE
    RUNS"). Ayman's decision stands as it is: Scout keeps reporting on
    slow games that are played anyway; none are played for the count.
  - No advisor note is open for the Session. No new verdict on a
    Trinity item.
  PC TONIGHT (queued: 2026-12-14-01 main, then 2026-12-14-02
  release-1.0.0, 10+0.1, about 3 hours each, from 9 pm or after
  Trinity Away): this week's pair of rule 16, played on Monday instead
  of Friday. Same cost, and two uses besides the weekly reference: it
  is the first 10+0.1 night of main with rep-history, and its 1,000
  games against Patricia are the unseen games Scout needs for the
  rerun Ayman's decision asked for (scout/2026-12-14.md, section 6).
  Friday's check-in then finds the week's pair done. FORECAST, before
  any game: main 3545 to 3575 (3561 and 3560 on 8 and 11 December),
  1.0.0 3440 to 3465 (3450, 3451), same-night gap +100 to +120,
  middle +110; 4 to 12 games lost on time by each (6, 8 and 11 on the
  last three days). About Patricia nothing is forecast here: that
  number and its rule are Scout's.
  RESULT (check-in, 15 December; same night, PC idle throughout,
  Trinity Away; approved commit 6f25f3e9d5): main (bench 948275, with
  rep-history) about 3566 (2026-12-14-01, 5:30-8:32 pm; akimbo +103,
  Patricia +88, Bread +94, Prune +30, Hobbes -125 = 32.75%; W 1208 /
  L 668 / D 3124 of 5000): inside 3545 to 3575, RIGHT. 1.0.0 about
  3455 (2026-12-14-02, 8:32-11:27 pm; -26, -16, -27, -88, Hobbes
  -229 = 21.15%; W 592 / L 1616 / D 2792 of 5000): inside 3440 to
  3465, RIGHT. Same-night gap +111 +/- 8: inside +100 to +120, on its
  middle, RIGHT. Games lost on time: main 4 (Patricia 1, Bread 1,
  Hobbes 2), 1.0.0 7 (Bread 1, Prune 2, Hobbes 4): both inside 4 to
  12, RIGHT. This is the week's pair of rule 16. Referee inbox:
  2026-12-15-trinity-weekly-pair.md.
  2026-12-14, 5:35 pm (Session; Ayman: "trinity away now"): tonight's
  pair is running (2026-12-14-01, main, started 5:30 pm). Read this
  afternoon's three advisor notes (1:30 pm twice, 1:45 pm): Scout's
  wide-network check stands at -48, -30, -5, -3 at its four sizes
  (its last size, 5 million nodes, ends tomorrow morning); Ayman's
  review date is 4 January with a pass line of +10 over main against
  the rated engines, margin clear of zero (CLAUDE.md, rule 1); and
  one task for the Session, on Ayman's "Yes, measure it":
  THE 4-CORE MEASUREMENT.
  What CCRL does (read from its own pages by a separate session,
  ccrl/2026-12-14-4cpu.md; list of 14 December):
  - A 4CPU entry plays ONLY other 4CPU entries: 3,599 of 3,599 games
    on the pages of four 4CPU entries (Hobbes 4.0, Cinder 0.6.1,
    Velvet 8.1.1, Cataphract 1.5.1); Hobbes 4.0's 1-CPU entry met only
    1-CPU entries (1,034 of 1,034). The conditions page says only that
    4-CPU engines get up to four times the hash.
  - The same version listed both ways (278 pairs with a 1-CPU rating
    of 3450 to 3650): the 4CPU entry is higher by +40 on average, less
    for stronger engines: +55 at 3450-3499, +43 at 3500-3549, +35 at
    3550-3599, +25 at 3600-3650. Near her own rating (3503 to 3523, 31
    pairs): mean +44, median +45, from +2 to +68. Hobbes 4.0 +27;
    earlier versions of two of our other opponents: Patricia 5.0 +12,
    Prune 3.2.1 +64. Bread and akimbo have no 4CPU entry.
  PLAINLY, before any game: if she gains on 4 cores what engines of
  her rating gain, a 4CPU Trinity is listed at about 3513 + 44 = 3557,
  which is 20 below rank 50 (3577). From 3513 she would need +64; one
  pair of the 82 in her band got that much. So a 4-core entry alone
  reaches the top 50 only if she scales far better than her
  neighbours, or if her 1-core rating on CCRL is itself above 3513
  (CCRL has 1.2.0 level with 1.0.0 so far).
  DESIGN (matching CCRL: both sides on 4 threads): main on 4 threads
  against the five rated opponents on 4 threads each, hash 256 MB a
  thread (CCRL's "up to four times"), 40/300, 2 games at a time (at
  most 8 of the PC's 10 real cores thinking; the script limits it),
  2 rounds an opponent = 20 games a job, about 3.3 hours; eight jobs
  = 160 games, about 27 PC hours. The same night's 1-thread score is
  the reference: a normal 40/300 run of main on two of the nights,
  and the eight such runs already played. THE NUMBER: for each
  opponent and pooled, her score on 4 threads against it on 4 threads
  minus her score on 1 against it on 1: zero means she gains from 4
  cores what her opponents gain. Against Hobbes it also gives a
  direct reading, since Hobbes 4.0's 4CPU rating is known (3637).
  Script: scripts/calibrate.ps1 has two new options, -Threads and
  -OppThreads (a normal calibration's command line is unchanged; a
  threaded run is named "main-t4v4" so it is never taken for a
  calibration; it asks each opponent whether it has a Threads option
  and says so in the result if one has not; it counts crashes and
  illegal moves). Tried in the cloud with stand-in opponents: the
  match program reports "2t - 1t, 32MB - 16MB" and "2t, 32MB" as
  asked; an opponent without the option is named in a NOTE line; the
  normal run still reports "1t, 16MB". NEEDS AYMAN'S APPROVAL
  (Approve-Scripts) before any such job can be queued: the approved
  version does not know the options, so nothing is queued yet.
  FORECAST, before any game: pooled difference -15 to +15 Elo, middle
  0 (her own 4 threads against 1 gave +99.6 at 10+0.1 in October,
  an ordinary figure); against Hobbes on 4 threads 32% to 50% over
  its 32 games (41% on one thread; 32 games move by about 9 either
  way); 0 crashes or hangs, 0 illegal moves; 0 to 2 games lost on
  time in the 160; every opponent has a Threads option except
  possibly akimbo or Bread (no 4CPU entry on the list).
  FIRST TWO JOBS (check-in, 17 December; 2026-12-15-52, 10:08 pm to
  1:12 am, and -53, 1:13 to 4:04 am; PC idle; 2 games at a time, both
  sides on 4 threads, 256 MB a thread): 40 games, W 8 / L 3 / D 29
  (56.3%): akimbo 4.5 of 8, Patricia 6 of 8, Bread 5.5 of 8, Prune 4
  of 8, Hobbes 2.5 of 8 (31%); 0 crashes or hangs, 0 illegal moves, 0
  games lost on time. NOTE in both results: "Prune could not be asked
  whether it has a Threads option", so Prune may have played on one
  thread (the forecast named akimbo or Bread as the possible
  exceptions, not Prune). Not read yet: the rule is read after 160
  games (eight jobs); six remain, with one 1-thread run.
  THIRD JOB (2026-12-15-54, 18 December, 0:58 to 4:10 am, PC idle,
  the first under the corrected script): 20 games, W 6 / L 1 / D 13;
  0 crashes or hangs, 0 illegal moves, 0 games lost on time. THREE
  JOBS TOGETHER, 60 games: W 14 / L 4 / D 42 (58.3%): akimbo W 3 /
  L 0 / D 9, Patricia 6 / 0 / 6, Bread 4 / 0 / 8, Prune 1 / 1 / 10,
  Hobbes 0 / 3 / 9. Not read before 160 games.
  JOBS 4 AND 5 (2026-12-15-55 and -57, 18 December, 7:57 am to 1:24
  pm, PC idle, Trinity Away; still without the processor-use check):
  W 4 / L 0 / D 16 and W 3 / L 0 / D 17. FIVE JOBS TOGETHER, 100
  games: W 21 / L 4 / D 75 (58.5%): akimbo W 3 / L 0 / D 17, Patricia
  9 / 0 / 11, Bread 7 / 0 / 13, Prune 2 / 1 / 17, Hobbes 0 / 3 / 17;
  0 crashes or hangs, 0 illegal moves, 0 games lost on time. Not read
  before 160 games; three jobs remain (recorded 3:28 pm).
  JOB 6 (2026-12-15-58, 19 December, 1:53 to 5:46 am, PC idle, the
  first with the processor-use check; approved commit 4bedb6afc8):
  W 3 / L 1 / D 16. SIX JOBS TOGETHER, 120 games: W 24 / L 5 / D 91
  (57.9%): akimbo W 3 / L 0 / D 21, Patricia 11 / 0 / 13, Bread 8 /
  0 / 16, Prune 2 / 1 / 21, Hobbes 0 / 4 / 20; 0 crashes or hangs,
  0 illegal moves, 0 games lost on time. Not read before 160 games;
  two jobs remain. PROCESSOR USE, each engine started alone on 4
  threads on the PC, thinking 4 seconds: Trinity 4.0, akimbo 4.0,
  Patricia 4.0, Bread 4.0, Prune 4.0, Hobbes 4.0 cores busy. So
  Prune does use 4 threads when told to; the rule below (fewer than
  3 cores: left out) is not triggered. Still asked for by the
  referee (verdict of 18 December): the same reading inside a match
  (recorded 7:14 am).
  JOB 7 (2026-12-15-59, 20 December, 0:27 to 3:09 am, PC idle, the
  first with the in-match processor reading; approved commit
  72b0a47d6d): W 2 / L 1 / D 17. SEVEN JOBS TOGETHER, 140 games:
  W 26 / L 6 / D 108 (57.1%): akimbo W 3 / L 0 / D 25, Patricia 12 /
  0 / 16, Bread 9 / 0 / 19, Prune 2 / 1 / 25, Hobbes 0 / 5 / 23;
  0 crashes or hangs, 0 illegal moves, 0 games lost on time. Not
  read before 160 games; one job remains. PROCESSOR USE IN THE MATCH
  (processor time of an engine's programs over its own thinking time
  in its four games): against akimbo Trinity 3.8, akimbo 4.0;
  against Patricia 3.9 and 4.0; against Bread 3.7 and BREAD 2.6
  (1,481 seconds of thought); against Prune 3.8 and 4.0; against
  Hobbes 3.8 and 4.0. Started alone, all six again 4.0.
  BREAD IS LEFT OUT (Session, 20 December, 7:14 am, before the result is
  read): by the rule below it keeps fewer than 3 cores busy on 4
  threads where it counts, inside its games. Its 4-thread games (28
  so far, W 9 / L 0 / D 19 for her) and her 1-thread games against
  it leave both sides of the comparison, in all jobs. Without Bread
  the seven jobs are 112 games, W 17 / L 6 / D 89. The comparison is
  then read on four opponents (128 games at the end), so its margin
  is wider than the 27 the rule of 14 December reckoned with: about
  30. The eighth job plays all five as queued; Bread's second
  reading is recorded, and the result is given with and without
  Bread, the one without deciding.
  PRUNE'S THREADS (Session, 18 December, 7:15 am). What is known: in job
  3 the script's question was answered by all five engines; none was
  reported without a Threads option, by the script or by the match
  program (which did report the one option two engines lack:
  SyzygyPath, akimbo and Hobbes). So Prune says it has the option
  and was given 4. What is not yet seen directly: that it kept 4
  cores busy (referee, verdict of 17 December: check before the
  other jobs). A side look from the published games (only her
  losses are published, so one Prune game on 4 threads): Prune
  searched to depth 19.4 on average in it, against 18.0 in its 17
  published 1-thread games (per game 17.2 to 19.9); Hobbes 30.4
  against 26.2, Trinity 25.6 against 22.3. That fits 4 threads for
  all three but one game proves nothing for Prune. THE DIRECT CHECK
  is being added to the script for 4-thread runs: each engine is
  started alone on its threads before its match, thinks for a few
  seconds, and the result says how many processor cores it kept
  busy. RULE, written now: if Prune (or any opponent) keeps fewer
  than 3 cores busy on 4 threads, its games are left out of both
  sides of the 4-core comparison (the 4-thread games and the
  1-thread games against it), in the jobs already played too, and
  the record says so before the result is read. The one job that
  may play tonight before the approval is played as it is.
  RULE, fixed now, read after 160 games: pooled difference +20 or
  more with its margin clear of zero: she scales better than her
  pool, a 4CPU entry is expected above 3557, and it goes to Ayman as
  a decision (he alone writes to CCRL). Within 20 either way: "like
  her pool", expected about 3557, reported to Ayman with that
  arithmetic. -20 or worse, clear of zero: her use of 4 cores is
  weaker than her opponents', a finding of its own. One pooled
  160-game difference has a margin of about 27, so "clear of zero"
  needs about 30; if it lands between 15 and 30 either way, a second
  160 games are played before anything is said.
  A QUESTION THIS RAISES (decision line below): the 4 January pass
  line reads "a 4-core result is judged against 1-core main the same
  way" (+10, margin clear of zero). Played CCRL's way, with the
  opponents on 4 cores too, her rating against the pool does not rise
  by itself: what a 4-core entry gains is a fact of CCRL's two lists
  (+44 near her rating), not something this match can show as "+10
  over main". Played against 1-thread opponents it would pass easily
  and prove nothing about CCRL.
  2026-12-15, 7:12 am (pace routine): nothing running and nothing
  starts: no candidate in either lane (every agent keeps to the two
  open questions and the 4-core measurement; advisor's note of 14
  December, 1:30 pm).
  - The week's pair is played (check-in): main about 3566, 1.0.0 about
    3455, same-night gap +111 +/- 8; all four forecasts right.
  - The 4-core measurement waits for Ayman's Approve-Scripts (asked
    14 December, 5:40 pm; the log still names 6f25f3e9d5). Nothing is
    queued for it before the approval shows in the log (a hello job
    first), because the approved script would fail on the new options.
  - Scout: no file for today yet at 7:12 am; the last size of its
    wide-network check (5 million nodes) was still playing at 7:05 am.
    Last night's files: the correction the referee asked for holds;
    the first report of the slow-clock count on the 800 published
    games is "not shown".
  - THE REFEREE'S VERDICT ON THE SESSION'S STOP OF THE SLOW RUNS, read
    this morning (verdicts/2026-12-14-trinity-slow-runs-stopped.md,
    posted 14 December, 9:33 am; the Session should have read it
    before last evening's work): "sound with one issue". The numbers
    support stopping; but Ayman's decision of 13 December said the
    queued PC runs go on until the tournament ends, so taking run 4
    out needed HIS yes, not the Session's alone. And the record must
    give the real reason: the plan's own condition ("stopped sooner
    when Scout's own rule is decided either way") was NOT met; the
    count was shown unable to decide, which is a different reason.
    Both are right. The stop is now put to Ayman as a decision line;
    if he says no, the thirteen runs go back in the queue and Scout
    is asked to base the count's rule on the rule difference (the
    referee's stronger number).
  - The referee's other point (slow runs 2 and 3): Hobbes's line was
    the same in both (0 wins, 7 losses, 25 draws), "worth one glance".
    Checked: the seven lost games of run 2 (9:01 to 9:30 pm, Semi-Slav,
    Zukertort, Bogo-Indian and so on) and of run 3 (1:22 to 1:45 am,
    Levitsky, Nimzo-Indian, English and so on) are fourteen different
    games; no copy slip.
  PC tonight: nothing queued. With the approval, the 4-core jobs.
  2026-12-15, 12:33 pm (Session; Ayman: "Queue them again"): the slow
  runs for the count are QUEUED AGAIN, on Ayman's decision: thirteen
  runs of main at 40/300 (2026-12-15-01 to -13; 160 games each, about
  4.4 hours each; from 9 pm, two a night, or sooner after Trinity
  Away), which with the three played makes the sixteen of the plan of
  13 December. The Session's stop of 14 December is undone: it was
  not the Session's to make (referee's verdict), and Ayman chose to
  play them.
  FORECAST, before any game of the thirteen: each run 3545 to 3590
  (eight runs of main so far: mean 3565); the mean of the thirteen
  3555 to 3575; against Hobbes 38% to 44% over the thirteen together
  (416 games; 40.6% over the last five runs); 0 to 2 games lost on
  time in all. What Scout's count will show from them: Scout's own
  forecast stands, written before the games ("not shown" at every
  stage, whether or not a fault of up to 6 points is there).
  FOR SCOUT (the referee's advice in its verdict on the stop, to be
  used now that the runs are played): base the slow-clock count's
  rule on the rule difference, the stronger of the two numbers in the
  referee's reading (it catches a 6-point fault about 5 times in 10
  on 2,560 games, the "with draws" number about 3 in 10), with the
  rule fixed before the new games are looked at. Your file of 14
  December (fourth) found that the plain rule difference reads -1.6
  with nothing wrong and gives back only half of a planted fault:
  say in the rule how that is allowed for.
  These same runs are the 1-thread reference for the 4-core
  measurement (main on one thread at 40/300, the same nights), so
  when the scripts are approved the 4-core jobs are placed between
  them in the queue, not after all thirteen.
  2026-12-15, 12:34 pm (Session): Scout's file of today read (it came
  at 8:06 am, after the routine): the wide-network check is finished
  and POSITIVE by its rule (+10.4 +/- 11.0 at 5 million nodes; the
  five sizes rise by about 14 for every fourfold search). Put to
  Ayman as a decision line today, in the Session's words, as Scout
  asks. If he says yes the Session owes: a build of today's main with
  the 4 December teacher network, its bench and its speed on the PC
  against main's (Scout's node budgets assumed 70%), the head-to-head
  at 40/300 (the approved sprt.ps1 already takes -TC and -Hash; a
  2-hour chunk holds about 35 rounds), and its own forecast before any
  game.
  PC TIME UNTIL 4 JANUARY (twenty nights), all three jobs together:
  the thirteen slow runs of main 57 hours; the 4-core jobs 27 hours;
  the wide network, if yes, about 10 hours for the gate and about 35
  for its eight runs. About 130 hours: thirteen nights of ten hours,
  fewer with Trinity Away by day. It fits, because the slow runs of
  main are at the same time Scout's count, the 1-thread reference of
  the 4-core measurement and main's half of the wide network's
  same-night pairs. Order in the queue, the Session's proposal: the
  gate first once the build exists (it decides whether eight more
  nights are spent), a slow run of main every night, the 4-core jobs
  as soon as the scripts are approved.
  2026-12-15, 12:35 pm (Session): CORRECTION to the 12:33 pm line above
  ("QUEUED AGAIN"). Ayman's written answer, received at 12:35 pm, is
  the opposite of the button answer two minutes before it: the slow
  runs STAY STOPPED. The thirteen runs (2026-12-15-01 to -13) were in
  the queue from 12:34 to 12:35 pm and are out again; none started
  (the runner's log ends at "2026-12-14 23:27 SLEEP"). Their forecast
  above is void, and so is the note "FOR SCOUT" under it: with no
  runs for the count, the count's rule needs no change. The
  slow-clock half of "weaker when ahead" is closed as "not measurable
  with our hardware" (Scout's own decision line of 14 December is
  answered by this too). Slow runs of main are still played where
  another measurement needs them: as the same-night 1-thread
  reference of the 4-core measurement, and as main's half of the wide
  network's pairs if Ayman says yes to that test.
  The same message answers the yardstick: YES. A 4-core result is
  judged by the expected rating of a 4-core entry on CCRL's list
  against rank 50 (today: 3513 + 44 = about 3557 against 3577, before
  any game).
  Still open with Ayman: the wide-network test (decision line of
  12:34 pm) and the approval of the scripts.
  2026-12-15, 1:15 pm (Session; Ayman: "Test wide network"): the
  network lane has one experiment again. Branch net-wide-main
  (e089c11) is today's engine with the 4 December teacher network
  (2048 neurons); forecasts and rule are in its Changes row, logged
  before any game. QUEUED FOR THE PC, in this order:
  - 2026-12-15-21 and -22: the speed check of the wide build and of
    main, back to back (about 10 minutes each, when the PC has been
    idle 30 minutes, or 5 after Trinity Away). Forecast: the wide
    build at 62% to 72% of main's speed.
  - 2026-12-15-31 to -40: THE GATE, ten chunks of 40 games each
    against main's engine (base-1211) at 40/300 with 256 MB, 14 games
    at a time (400 games = 200 pairs). A chunk is about 70 to 90
    minutes and must end inside the script's 2-hour limit, hence 20
    rounds a chunk; as a new kind of job each counts as long, so they
    start from 9 pm or after Trinity Away: about six a night.
  Then, in this order as each becomes possible: the 4-core jobs (when
  the scripts are approved), and step 2 of the wide network if the
  gate gives +10 or better.
  2026-12-15, 5:38 pm (Session; Ayman's screenshot of Approve-Scripts):
  the scripts are APPROVED, 6f25f3e9d5 -> ed94153a8e (the window
  listed the six changed files and the five "move" lines foretold,
  then "Approved. The runner uses this version from its next check").
  ed94153 holds the threads options of calibrate.ps1; nothing under
  scripts/, tools/ or runner/jobs/ changed after it. By rule 10 it
  counts when the log shows it: a hello job (2026-12-15-20) is first
  in the queue for that.
  Read now, from the advisor's notes of 12:55, 1:10 and 1:15 pm (they
  were pushed while the Session was building the wide branch):
  - the review is on 11 January 2027 or when this round of tests ends
    (not 4 January), and the park does not happen before it;
  - THE WIDE NETWORK'S GATE PASSES AT +5 (was +10), fixed by Ayman at
    1:07 pm before any game. The Changes row is corrected; no gate
    game had been played.
  PC ORDER from here: hello, the two speed checks, the ten gate
  chunks (from 9 pm, about six or seven a night), then the 4-core
  jobs with their 1-thread reference runs (queued once the log shows
  the approved commit).
  2026-12-15, 5:40 pm (Session): THE WIDE NETWORK'S GATE WAITS FOR THE
  SPEED CHECK, and its forecast is restated with the speed cost in
  it, before the speed number is known (the referee's advice in its
  verdict of today on the PC depth; Scout's rule in
  scout/2026-12-15-2.md, which the Session had not read when it
  queued the gate at 1:15 pm):
  - Scout's rule: the gate is played only if the wide build keeps 65%
    of main's speed or more on the PC (speed check 2026-12-15-21 and
    -22, one engine at a time, 256 MB); under 65% the Session stops
    and reports. So the ten gate chunks are out of the queue until
    the two speed figures are read.
  - GATE FORECAST BY MEASURED SPEED (Session): +8 at 70% of main's
    speed, and 0.8 more or less for each point of speed above or
    below 70: +4 at 65%, +6 at 67%, +10 at 72%, +12 at 75%; 16 either
    way. The +6 logged at 1:15 pm is this line at 67%, the middle of
    the speed forecast (62% to 72%). Against the gate of +5: about
    45% at 65%, 55% at 67%, 65% at 72%.
  - What the speed check cannot show: with 14 games at once the wide
    network may lose more speed than alone (twice the weights to keep
    in the processor's memory). The gate itself is played that way,
    so its result has that cost in it.
  The approval is confirmed by the log (5:38 pm, ed94153a8e) and the
  4-core jobs are queued behind the speed checks (Runner check-ins).
  2026-12-15, 6:28 pm (Session): THE SPEED CHECK IS IN (PC idle, Trinity
  Away; jobs 2026-12-15-21 and -22, 6:15 to 6:26 pm; one thread, 256
  MB, 12 middle-game positions of 8 seconds, median nodes a second):
  - the wide build (bench 910983 on the PC, as here): 1,405,098 by
    the PC's own build, 1,409,429 by the AVX2 file;
  - main (bench 948275): 2,139,553 by the PC's own build, 2,181,718 by
    the AVX2 file.
  THE WIDE BUILD RUNS AT 65.7% OF MAIN'S SPEED by the PC's own build,
  which is the build our matches play, and at 64.6% by the AVX2 file,
  the one a tester would run. Speed forecast "62% to 72%": RIGHT, in
  its lower half; Scout's node budgets assumed 70%.
  SCOUT'S FLOOR (65% or more: play the gate; under 65%: stop and
  report): met by 0.7 of a point on the build that plays the gate,
  missed by 0.4 on the other file; the positions' own spread is
  several points, so this is "at the floor", said plainly. By the
  rule as written, on the build the gate is played with, THE GATE
  GOES AHEAD: the ten chunks are back in the queue behind the
  reference run that was already playing (2026-12-15-51, started
  6:27 pm).
  GATE FORECAST AT THE MEASURED SPEED, by the line logged at 5:40 pm
  before the number: +4.5, say +5, 16 either way; about an even
  chance of reaching the gate of +5 (Scout's +15 assumed 70%). With
  14 games at once the wide build may lose more; the gate includes
  that.
  REFERENCE RUN (check-in, 16 December): 2026-12-15-51, main at 40/300
  on 1 thread, 6:27 to 10:58 pm, PC idle, DONE after 271 minutes:
  about 3557 +/- 21 (W 25 / L 11 / D 124 of 160; akimbo +66, Patricia
  +124, Bread +44, Prune 0, Hobbes -77 = 39.1%, 0 wins 7 losses); 0
  games lost on time. Gap over 1.0.0 +60, reference from 11 December
  (3497 at 40/300). In line with main's eight earlier 40/300 runs
  (3557 to 3575). Referee inbox: 2026-12-16-trinity-reference-run.md.
  2026-12-16, 7:12 am (pace routine): nothing on GitHub and no search
  candidate (the round is the wide network's gate and the 4-core
  measurement; advisor's note of 14 December). Network lane: THE GATE
  IS SIX CHUNKS OF TEN IN. Overnight, PC idle, 14 games at a time:
  240 of the 400 games, W 58 / L 50 / D 132 for the wide build, 51.67%,
  +11.6; margin by pairs 21.9 either way (pairs 0, 26, 60, 34, 0), by
  games 29.6; 0 games lost on time, 0 illegal moves, 0 crashes;
  benches 910983 and 948275 in every chunk. NOT READ YET: the rule is
  read at 400 games, and with 240 the margin still covers everything
  from clearly worse to clearly better. The last four chunks
  (2026-12-15-37 to -40) play from 9 pm, or sooner after Trinity Away.
  Two things seen in the six chunks, for the record and not as a
  result: draws are 55% of the games (Scout expected about 85%; this
  book is the uneven one of our tests), so the 400 games will have a
  margin of about 17 by pairs, not the 11 Scout planned with; the
  gate is a coarser filter than it was meant to be. Scout asks for the
  margin by pairs beside the one by games when the 400 are in: it
  will be given both ways.
  Scout's file of today: one idea, two-nets-by-clock (both networks in
  the engine, the clock chooses: main's network for small searches,
  the wide one for large), only if the gate passes; nothing to build
  now. No advisor note is open for the Session. No verdict yet on the
  speed-check item.
  The reference run of last evening (check-in): main on one thread at
  40/300 about 3557, in line with the eight before it.
  PC tonight: the four gate chunks, then the 4-thread jobs
  (2026-12-15-52 on) fill the night.
  2026-12-17, 7:20 am (pace routine): nothing on GitHub and no search
  candidate (the round is the wide network and the 4-core measurement;
  nothing new is added to it). Network lane: THE WIDE NETWORK'S GATE
  IS IN AND PASSED, NARROWLY. 400 games head to head against main at
  40 moves in 300 seconds on the PC: W 100 / L 91 / D 209, +7.8 for
  the wide build, against the line of +5 that Ayman fixed before any
  game; margin 16.6 either way by pairs, 23.6 by games; 0 games lost
  on time, 0 illegal moves, 0 crashes in the nine published chunks,
  and none in what is saved of the tenth. Said plainly: the margin
  still covers zero. The gate was a filter ("worth eight more nights or
  not"), not a proof that she is stronger. One chunk of the ten
  (2026-12-15-38) was played in full but its upload failed; it is
  counted from the match program's final summary in the runner's
  saved output, and what that output does not hold is written in the
  Changes row (the nine published chunks alone give +5.8, also a
  pass). STEP 2 STARTS TONIGHT, by the plan written on 15 December:
  one pair a night, main and the wide build each against the five
  rated engines at 40/300 (160 games each), eight pairs, one look
  after four (closed if below 0), read against the review's line
  (+10 with the margin clear of zero). My forecast, logged in the
  Changes row before the first pair: about +3, about 1 chance in 9
  of clearing the line. QUEUED: 2026-12-17-01 (main) and -02 (wide
  build), ahead of the six remaining 4-thread jobs; the next pair is
  queued each morning by this routine, in the other order (one pair
  at a time, so that a night never ends on half a pair with the next
  one started). The pair's runs of main are also the 1-thread
  reference of the 4-core measurement, so the separate reference run
  2026-12-15-56 is taken out of the queue (it had not started).
  THE 4-CORE MEASUREMENT: two of its eight jobs are in (40 games,
  W 8 / L 3 / D 29; 0 crashes, 0 illegal moves, 0 games lost on
  time); not read before 160 games. Both results say "Prune could
  not be asked whether it has a Threads option": the script's
  question to Prune got no answer in time, so the result cannot say
  whether Prune really played on 4 threads. Being fixed today in
  scripts/calibrate.ps1 (the question waits for the answer properly,
  and the result lists any engine the match program itself reports
  as lacking the option); it needs one Approve-Scripts from Ayman.
  Timetable against the review (11 January, or the day the round
  ends): eight pairs take the nights of 17 to 24 December if none is
  lost; the six 4-thread jobs fit behind the pairs or on two nights
  of their own. No sign of drift.
  Scout's file of today read: count the chunk (done as above, with
  his condition's gap stated), the pairs as written on 15 December
  (done), and his deep-reductions idea is for after the review, to
  be listed in a park note with two-nets-by-clock if one is written.
  Referee's verdicts of 16 December read (speed check: "at the
  floor"; the gate read once at 400 games, then judged on the rated
  engines' games alone; reference run: use the mean of main's slow
  runs for the 1-thread side). No advisor note is open for the
  Session. Referee inbox: 2026-12-17-trinity-wide-network-gate.md
  (the gate's reading and the counting of the lost chunk); fact sheet
  brought up to date.
  2026-12-18, 7:15 am (pace routine): nothing on GitHub and no search
  candidate (the round is the wide network and the 4-core measurement;
  nothing new is added to it). Network lane, THE WIDE NETWORK'S STEP
  2: PAIR 1 OF 8 IS IN, NOT READ. Last evening and night, one sitting,
  PC idle: the wide build about 3560 (W 29 / L 12 / D 119), main about
  3531 (W 19 / L 12 / D 129), each 160 games against the five rated
  engines at 40 moves in 300 seconds; difference +29, margin 28. One
  pair decides nothing, and this one flatters the wide build: main's
  run is her lowest of eleven at this clock. The look comes after four
  pairs (closed if the mean is below 0; at or above 0 only means
  carry on), the reading after eight. Yesterday's daytime attempt:
  main's morning run finished (about 3556, kept as an unpaired
  reference); the wide build's run after it was stopped at 3:45 pm
  when Ayman came back to the PC, 228 minutes in, and was played again
  from 4:52 pm. QUEUED for tonight: pair 2 in the other order,
  2026-12-18-01 (main) and then 2026-12-17-03 (wide build), ahead of
  the five remaining 4-thread jobs. A pair needs about nine hours with
  the PC left alone: from an evening Trinity Away it fits, with one
  4-thread job behind it; by day it fits only if Ayman is away that
  long. If he tells the Session "trinity away" in the morning, the
  Session puts two 4-thread jobs (three hours each) first for the day
  and keeps the pair for the evening.
  THE 4-CORE MEASUREMENT: 3 of 8 jobs in, 60 games, W 14 / L 4 / D 42,
  not read before 160. The question about Prune is answered in part:
  with the corrected script (approved 17 December, confirmed in the
  log at 4:52 pm) job 3 asked every engine, Prune answered that it
  has a Threads option, and the match program reported no engine
  without one. The referee's verdict of 17 December asks for more:
  that somebody sees Prune really using 4 cores, before the other
  jobs are played. Being added today to scripts/calibrate.ps1 for
  4-thread runs only: before each match the script starts the engine
  alone on the given number of threads, lets it think for a few
  seconds and writes into the result how many processor cores it
  kept busy. It needs one Approve-Scripts (Decisions needed).
  Scout's file of today: no new idea; the round is on its timetable;
  deep-reductions (for after the review) now covers three settings.
  Nothing for the Session to do from it. Referee's verdicts of 17
  December read: the gate "sound" (the footnote about the lost chunk
  stays beside the +7.8; the look after four pairs declares no
  success: written into the Changes row today); the first 4-core
  jobs "not yet proven" (Prune's threads, above). No advisor note is
  open for the Session. No sign of drift: at a pair a night the pairs
  end about 24 December.
  2026-12-19, 7:14 am (pace routine): nothing on GitHub and no search
  candidate (the round is the wide network and the 4-core measurement;
  nothing new is added to it). Network lane, THE WIDE NETWORK'S STEP
  2: 2 PAIRS OF 8 ARE IN, NOT READ. Pair 2, last evening and night,
  one sitting, PC idle: main about 3558 (W 25 / L 10 / D 125), the
  wide build about 3573 (W 32 / L 8 / D 120); difference +15, margin
  29. With pair 1 (+29): mean +22, margin 20. The look comes after
  four pairs (closed if below 0, otherwise only "carry on"), the
  reading after eight. The referee recomputed pair 1 as +22, not +29:
  the reason is the script's weighting of the five opponents, written
  out in the Changes row; from today the plain average is given
  beside the script's figure for every pair and a pass must hold by
  both. His other question, whether anything else ran on the PC
  during main's low run of 17 December (8:28 pm to 0:58 am): the
  runner's log shows no keyboard or mouse use and no other job; its
  270 minutes are ordinary for a run of this kind (main: 271, 264,
  270, 257; the wide build: 215 and 281), so the length says nothing.
  The run stays in the count as played.
  QUEUED: pair 3, the wide build first (2026-12-19-01), then main
  (2026-12-19-02), ahead of the last two 4-thread jobs. The last
  three runs of this kind took up to 281 minutes, so the runner now
  allows 314 minutes for each: a pair fits in the night only if its
  first run starts by about 8:30 pm, that is, after an evening
  Trinity Away; from the automatic 9 pm start the second run may not
  fit, and the queue is then repaired the next morning.
  THE 4-CORE MEASUREMENT: 6 of 8 jobs in, 120 games, W 24 / L 5 /
  D 91, not read before 160. PRUNE'S THREADS: job 6 (the first with
  the processor-use check) reads 4.0 cores busy for every engine
  started alone on 4 threads: Trinity, akimbo, Patricia, Bread,
  Prune and Hobbes. The rule of 18 December (fewer than 3: left out)
  is not triggered; all games stand. The referee's verdict of 18
  December asks for one thing more: the same reading inside a match,
  because the script and the match program each set the option
  themselves. It cannot be read by hand (touching the PC stops the
  job), so it is being added to the script for the remaining jobs:
  processor time of each engine over its own thinking time in the
  match. One more Approve-Scripts (Decisions needed).
  WEEKLY CCRL CHECK (Saturday): started this morning in its own
  read-only session; its file (ccrl/2026-12-19.md) is copied to main
  when it is in.
  Scout's file of today: no new idea; the Funplex tournament ended
  (Trinity 1.2.0 third of twelve, 25 of 44: 6 wins, 38 draws, no
  loss); his final look at it comes later today. Nothing for the
  Session in it yet. No advisor note is open for the Session. No sign
  of drift: 2 pairs in 2 nights, the 4-core jobs 6 of 8.
  2026-12-20, 7:14 am (pace routine): nothing on GitHub and no search
  candidate (the round is the wide network and the 4-core measurement;
  nothing new is added to it). Network lane, THE WIDE NETWORK'S STEP
  2: 3 PAIRS OF 8 ARE IN, NOT READ. Pair 3, last evening and night,
  one sitting, PC idle: the wide build about 3560 (W 27 / L 8 /
  D 125), main about 3568 (W 29 / L 10 / D 121); difference -8,
  margin 27. Three pairs: +29, +15, -8; mean +12, margin 16 (by the
  plain average +15). THE LOOK COMES TOMORROW, after pair 4: closed
  if the mean is below 0 by either way of counting; at or above 0 it
  only means "carry on" to eight. The wide build's result file of
  last night was not published (connection reset at 7:55 pm, the
  second such failure in four days, both in the evening); the whole
  result is in the runner's saved output and is counted from there.
  QUEUED: pair 4, main first (2026-12-20-01), then the wide build
  (2026-12-20-02), ahead of the last 4-thread job. It needs an
  evening Trinity Away by about 8:30 pm to fit.
  THE 4-CORE MEASUREMENT: 7 of 8 jobs in, 140 games, not read before
  160. NEW, AND ACTED ON: job 7 is the first with the processor
  reading inside the match. Trinity kept 3.7 to 3.9 cores busy while
  thinking; akimbo, Patricia, Prune and Hobbes 4.0 each; BREAD ONLY
  2.6 (1,481 seconds of thought over its four games), although it
  keeps 4.0 busy when started alone. By the rule written on 18
  December before any reading (an opponent that keeps fewer than 3
  cores busy on 4 threads is left out of both sides), and the
  referee's wording of the same day (under 3 alone or inside the
  match), BREAD IS LEFT OUT OF THE 4-CORE COMPARISON: its 4-thread
  games and her 1-thread games against it, in all jobs. Why it
  matters: an opponent that does not use its 4 cores makes her own
  scaling look better than it is; she has not lost a 4-thread game
  to Bread. The last job plays as queued and gives a second reading
  for Bread; the result is given both ways when it is read, and the
  one without Bread decides. Recorded before the result is read.
  Scout's file of today: no new idea. The record line for the
  Funplex question whether she creates too few winning chances, in
  the referee's wording: "No large gap: 8 chances in 44 games
  against the field's 78 in 484. A gap of about half the field's
  rate could still be missed." (Tournament ended 19 December:
  Trinity 1.2.0 third of twelve, 25 of 44, no loss.) Scout also
  flagged Bread's reading; settled above. His open wish, no hurry:
  one double-click of Export-Sides.bat when Ayman is at the PC
  anyway. Referee's verdicts of 19 December read: pair 2 and the
  answers on the method and the processor checks both "sound". No
  advisor note is open for the Session. No sign of drift: 3 pairs in
  3 nights, the 4-core jobs 7 of 8.
  2026-12-20, 12:44 pm (Session; Ayman: "go to git and see what advisor
  wants you to do now not later"): the advisor's notes of today read
  and marked. DONE NOW: (1) THE CHECK ON GITHUB'S TEST MACHINES
  (advisor's note of 12:38 pm; Ayman: yes, check). What a test uses
  today: 5 machines, each with 4 processor cores and playing 3 games
  at a time (15 games at once); 1,800 games a machine take about 4
  hours 8 minutes (run #184 of 11 December: 247 to 250 minutes of
  play on each of the five, half a minute to build), so one run is
  9,000 games and a full test of 36,000 games is four runs one after
  another, about 16 hours 40. What GitHub allows: 20 machines running
  at once for the whole account, every workflow and repository
  together, free for a public repository, each job at most 6 hours.
  The 20 is seen in our own history, not taken from memory: on 1
  November six tests were started together (30 game machines); 20
  ran at once and the other 10 waited 61 to 75 minutes for a free
  place. Expected time for 36,000 games at 8+0.08, the run kept at
  9,000 games so the test has the same four looks: 10 machines about
  8 hours 25; 15 machines about 5 hours 40; 20 machines about 4
  hours 20. For method C's 144,000 games: 66 hours today, about 23
  with 15 machines, about 17 with 20. PROPOSED, NOT DONE (a workflow
  change is said before it is made): 15 machines. It leaves five
  places for the short check that runs at every push and for small
  jobs; 20 would leave none. The test itself stays the same test:
  9,000 games a run, each opening still used once in a run (15
  machines x 300 openings = 4,500 of the book's 4,852), 3 games at a
  time on each machine, same clock, bounds, looks and stop rules.
  What would change: one file, .github/workflows/sprt.yml, four
  lines: the list of machines 1 to 5 becomes 1 to 15, the count 5
  becomes 15, the usual games per machine 1,800 becomes 600 with its
  description. The adding-up script already takes the number of
  machines as given. Not a PC script: no Approve-Scripts. First use
  would be a 600-game trial (40 games a machine, a few minutes) to
  see fifteen machines start and the result add up. Limits, plainly:
  two full tests at the same time would not both fit (the second
  waits or runs on five); and it is heavier use of a free service,
  within its published limit and for its stated purpose (testing the
  repository's own software): if GitHub slows us, the same four
  lines go back. Put to Ayman (Decisions needed).
  (2) THE SCOREBOARD'S BLANK PAIR 3 (advisor's note of 9:52 am): the
  wide build's result of 19 December was never uploaded, so
  docs/scoreboard/scoreboard_extra.py now also reads a result block
  from the runner's saved output when its file is missing; run on
  today's data it gives three pairs (+29, +15, -8). Shows at the
  scoreboard's next refresh.
  READ, FOR LATER, as the notes themselves say: the shelf of small
  ideas joined the round this morning (CLAUDE.md, rule 1: method C on
  GitHub at about four full tests' size, one bundle test, a passing
  bundle in same-night pairs on the PC; the review stays on 11
  January, where Ayman judges whether the shelf is helping). The
  Session's part, the on/off switches for the shelf ideas in one
  build, starts when Scout's stage 1 trial of C has agreed and his
  plan of matches is written; neither exists yet. Scout's two other
  wishes (scout/2026-12-20-2.md): the test's opening book in
  trinity-results (the Session cannot write there today; not urgent,
  stage 1 does not need it) and four 9,000-game runs with one side
  on a shorter clock or another hash size (needs the workflow to
  give each side its own clock; best made together with the change
  above, if Ayman says yes). The referee's inbox takes changes only
  from today (CLAUDE.md, Visiting Referee, rule 4): followed.
  2026-12-20, 12:47 pm (Session; Ayman, on the decision of 12:44 pm: "Use
  15 machines"): THE GITHUB TEST NOW RUNS ON 15 MACHINES.
  .github/workflows/sprt.yml changed as said: the list of machines 1
  to 15, the count 15, the usual games per machine 600 (a run stays
  9,000 games). One line more than announced, a guard: a number of
  games per machine that would make two machines play the same
  opening in one run (more than 646, for example the old 1,800 given
  by habit) is refused with a plain message. FOR EVERY AGENT THAT
  STARTS A TEST: give 600 games per machine, or leave the field
  empty; a continued test (continue_from) goes on in runs of 9,000 as
  before. To go back to 5 machines: the same lines, written in the
  file's first comment.
  TRIAL, a check of the machinery and NOT a candidate test: one run
  of rep-history against base-1210 (a pair already tested and
  merged: +0.83 +/- 2.21 over 24,000 games at the 40-moves clock),
  40 games a machine, 600 games, 8+0.08, bounds 0 to 5, no cap.
  Forecast, before it starts: all 15 machines start within two
  minutes of each other; 600 games in all; play takes 5 to 7 minutes
  on each machine and the whole run under 15; the result reads "not
  decided yet" (600 games cannot decide anything, the Elo figure
  means nothing at this size); 0 illegal moves, crashes or games
  lost on time. Its result file is marked here as a trial so that it
  is not counted as a test of a candidate.
  2026-12-20, 12:55 pm (Session): THE TRIAL ON 15 MACHINES WORKED (run
  #185, test-results/sprt-185.txt; a check of the machinery, NOT a
  candidate test: it is not counted in the weekly count and not
  judged against a gain). All 15 machines started within 18 seconds
  of each other (12:47:40 to 12:47:58 pm) and finished within 7
  minutes; the whole run took 7 and a half minutes; "15 of 15 jobs
  finished"; 600 games added up: W 143 / L 131 / D 326 for
  rep-history against base-1210 at 8+0.08, "not decided yet", 0
  games lost on time, 0 illegal moves, 0 crashes or hangs (the Elo
  line, +7 with 15 either way, means nothing at this size). Forecast
  right on every point. From now a run of 9,000 games should take
  about 1 hour 25 and a full test of 36,000 about 5 hours 40; the
  first real test will show the true figure.
  2026-12-20, 5:32 pm (Session): THE SHELF (the round's third part).
  Scout's stage 1 trial of the many-changes method agreed at 5:11 pm
  (all three of its fixed tests passed; scout/2026-12-20-3.md), which
  is what the advisor's note of 11:35 am waited for. DONE SINCE: the
  shelf list is written down (Changes, row "shelf", 20 December):
  eight ideas, cont-corr, corr-cap64, corr-integral, ending-scale,
  imp-check, lazy-noisy, probcut, second-depth; two of Scout's ten
  (rep-history, tm-stable-floor) turned out to be in main already.
  The shelf build is on branch shelf (8a85e26): today's main with each
  idea behind its own switch. Checked before any game: every switch
  off gives main's bench number exactly (948275); each switch alone
  gives the number of that idea's own build; unit tests, protocol
  checks and a 60-game practice match clean. Forecasts of the Session
  and of Scout are in the row. NOT STARTED: the sixteen matches of
  9,000 games (144,000 in all) need each side of a GitHub run to get
  its own switch number, a change to the test workflow, which is said
  before it is made. PROPOSED, NOT DONE: .github/workflows/sprt.yml
  gets two fields that are empty for a normal test: "switches" (the
  two sides' switch numbers; both sides are then the shelf build) and
  "queue" (the matches still to play, so that each match starts the
  next by itself and the sixteen run one after another on the 15
  machines, about 23 hours in all); the result file names the
  switches; about 40 lines, tried here against a stand-in for
  GitHub's command. A normal test is untouched. Then, by Scout's
  rules: a 600-game trial of match 0 (not counted), and the sixteen
  matches in order. Put to Ayman (Decisions needed).
  PC TONIGHT: pair 4 of the wide network started at 5:27 pm (Trinity
  Away at about 5:18 pm); the look at four pairs is tomorrow
  morning's.
  2026-12-21, 7:14 am (pace routine): nothing on GitHub (the shelf's
  matches wait for Ayman's answer, see below) and no new search
  candidate. THE ROUND, PART BY PART.
  1. THE WIDE NETWORK, STEP 2: 4 PAIRS OF 8 ARE IN AND THE LOOK IS
  TAKEN. Pair 4, last evening and night, one sitting, PC idle: main
  about 3552 (W 27 / L 12 / D 121), the wide build about 3546 (W 19 /
  L 12 / D 129); difference -6. The four pairs: +29, +15, -8, -6;
  mean +7.5 (plain average +6.6). The rule written before any game:
  closed if the mean is below 0, otherwise carry on. IT CARRIES ON;
  no more is read into it. Plainly: the first two pairs went to the
  wide build, the last two to main, and counted game by game the
  lead is +6.0 with 17.9 either way, so the four pairs cannot tell a
  real gain from none. THE MARGIN IS CORRECTED BEFORE PAIR 5 (Scout's
  request of today; the referee's count of 18 December): the margin
  built from the script's printed figures was too narrow, as the
  nightly scatter now shows; from now the game-by-game margin
  decides (about 12.7 after eight pairs, 11.3 after ten); details in
  the Changes row. Two consequences, said before the games: by the
  rule of 17 December the pairs now go to TEN (the margin after
  eight is not under 10), so they end on the night of 26 December if
  none is lost; and a pass needs about +11.5 over all ten, about +14
  a pair from here. My odds: about 1 in 9.
  QUEUED: pair 5, the wide build first (2026-12-21-01), then main
  (2026-12-21-02), then the last 4-thread job. The runner allows 321
  minutes for a run of this kind now (the longest of the last three
  took 287), so the pair fits only from an evening Trinity Away by
  about 8:30 pm, and the 4-thread job behind it only from one by
  about 4:30 pm.
  2. THE 4-CORE MEASUREMENT: 7 of 8 jobs in (140 games; Bread left
  out by the rule, 112 games count); the last job did not fit last
  night (the pair ended at 2:46 am) and waits behind tonight's pair.
  3. THE SHELF: the list (eight ideas) and the checked build are on
  record since yesterday (Changes, row "shelf"; branch shelf). NO
  GAME YET: the sixteen matches need two new fields in the GitHub
  test, put to Ayman yesterday at 5:32 pm; no answer yet (Decisions
  needed). The prepared change is tested against a stand-in and can
  go in within minutes of his yes; the matches then take about 23
  hours. Against 11 January this costs nothing yet, but each day of
  waiting is a day less for a bundle's own test and PC pairs.
  Scout's file of today: one idea for after the review
  (reductions-by-size), the yardstick's status, and the margin point
  acted on above. His open wish stands: one double-click of
  Export-Sides.bat when Ayman is at the PC anyway. No advisor note
  is open for the Session. No new verdict. DRIFT CHECK: the pairs
  are on their nightly timetable (4 in 4 nights); the corrected
  margin lengthens the wide network's test by two nights, by a rule
  written before any game; it is said here so that Ayman can end it
  earlier if he sees drift in it.
  2026-12-21, 7:53 am (Session; Ayman at about 7:42 am: "Start the shelf
  matches"): THE SHELF'S SIXTEEN MATCHES ARE RUNNING ON GITHUB.
  Done in this order: (1) .github/workflows/sprt.yml got the two
  fields said yesterday, "switches" (each side's switch number) and
  "queue" (the matches still to play; each run starts the next by
  itself); both are empty for a normal test, which is unchanged.
  (2) THE TRIAL Scout's rule 3 asks for, run #186, 600 games of
  match 0 (all eight ideas on against none), NOT counted: 15 of 15
  machines, W 136 / L 145 / D 319, 0 games lost on time, 0 illegal
  moves, 0 crashes or hangs; the result file names the switches (255
  and 0), and the match program raised no warning about the option.
  (3) MATCH 0 started at 7:52 am as run #187 (9,000 games, 8+0.08),
  with matches 1 to 15 queued behind it by their switch numbers,
  taken from Scout's own table and checked (the two sides always
  share out the eight ideas exactly). Each match takes about an hour
  and a half on the 15 machines; all sixteen should be in by about
  7 am tomorrow if none breaks. A match that breaks is played again
  in full (Scout's rule 4).
  HOW TO READ THE RUNS UNTIL THEN (for the check-in and the phone
  summary): each "SPRT shelf vs shelf" result is one match of the
  plan, not a test of a candidate. It reads "not decided yet" by
  itself, as it must; it is not counted as an undecided test, not
  continued and not judged. Only match 0 may be looked at alone
  (everything on against main, margin about 3.7). The ideas are read
  apart only when all sixteen are in, with scout/yardstick_shelf.py
  and the list file test-results/shelf-matches.txt (one line per
  finished match). Forecasts: Changes, row "shelf".
  2026-12-21, 7:10 pm (Session; Ayman at 6:52 pm, with the advisor's
  words: "Build the Back-by-time box for Trinity Away"): three things.
  (1) THE BACK-BY BOX IS BUILT (advisor's note of 5:16 pm; Ayman's
  "Yes" of 5:14 pm). Clicking Trinity Away asks "Back by what time?".
  With a time, the runner starts a job only if it should be finished
  by then (rule 14's estimate), cuts tuning and resumable training to
  end by then, and ends Trinity Away when the time comes; a blank
  answer is no limit, as before. A queue line may be marked
  "with-next" (the first half of a pair): with a time in force it
  starts only if the next line's job fits before the time too.
  Written into CLAUDE.md, runner rule 11 (with the one place where the
  Session reads the advisor's note its own way: when the time passes,
  Trinity Away ends; it does not carry on without a limit). Checked
  in the cloud with a stand-in clock: 21 typed times and 39 runner
  situations, all as intended. NOT ON THE PC YET: it needs Ayman's
  reinstall, asked for tomorrow at 7 am when no job runs; no
  approval is needed (nothing under scripts/, tools/ or runner/jobs/
  changed). The first day of use is the live check, read from the
  runner's log.
  (2) TODAY ON THE PC. This morning's run of the wide build
  (2026-12-21-01, 7:48 am to 12:08 pm, PC idle): about 3568 +/- 21,
  W 31 / L 11 / D 118; it has no partner, as decided at 8:42 am
  before its result existed: recorded, NOT counted. The last
  4-thread job followed (12:09 to 2:20 pm). Then the morning's
  Trinity Away was still in force, so the runner started the
  evening pair's first run (2026-12-21-03) at 2:20 pm; Ayman came
  back and used the PC at 5:20 pm: DISTURBED after 180 minutes, not
  counted, it plays again. The Session's miss (advisor's note of
  5:15 pm): at 8:42 am it should have said plainly that a long job
  might be running when he came back, or held the pair until the
  evening. The box above is the fix. Pair 5 (2026-12-21-03 wide,
  then -02 main) plays tonight after Ayman's evening Trinity Away
  (about 6:50 pm).
  (3) THE 4-CORE MEASUREMENT IS READ: "LIKE HER POOL". All eight
  jobs are in, 160 games, read once by the rule of 14 December.
  Job 8 (2026-12-15-60): W 4 / L 2 / D 14. Bread's second reading
  inside a match: 2.7 cores busy (the first: 2.6; 4.0 when started
  alone), so Bread stays left out as decided on 20 December. Her own
  reading in job 8: 3.5 to 4.0 cores (job 7: 3.7 to 3.9); akimbo,
  Patricia, Prune and Hobbes 4.0 each.
  The 160 games, Trinity on 4 threads against opponents on 4: W 30 /
  L 8 / D 122 (56.9%): akimbo 4/0/28, Patricia 14/0/18, Bread 9/0/23,
  Prune 3/1/28, Hobbes 0/7/25. 0 crashes or hangs and 0 illegal moves
  (every file says so); her 8 losses all ended by adjudication, none
  on time.
  The 1-thread reference: every 40/300 run of main on one thread
  against the same five (the eight before 14 December, the reference
  run of 15 December, and the runs of main played since, which the
  note of 17 December, 7:20 am, named as the reference in place of a
  second run of its own): fourteen runs, 2,240 games, W 368 / L 140 /
  D 1732 (55.1%).
  THE NUMBER (4-thread score minus 1-thread score, in Elo; the count
  WITHOUT BREAD decides): 4 threads W 21 / L 8 / D 99 of 128
  (55.08%), 1 thread W 272 / L 132 / D 1388 of 1,792 (53.91%):
  +8.2, margin 29.3. With Bread: 56.88% against 55.09%, +12.6,
  margin 26.5. By opponent: akimbo -42 +/- 44, Patricia +82 +/- 76,
  Prune +9 +/- 44, Hobbes -9 +/- 54 (Bread +31 +/- 61).
  THE SAME WITH OTHER REFERENCES, said plainly because the choice
  moves the number: only the ten runs the rule's first wording names
  (the eight earlier ones, 15 December, and 17 December's morning
  run): +4.7 +/- 29.7 without Bread, +10.6 +/- 26.9 with. Only the
  six runs of 15 to 20 December (the nights of the measurement):
  +15.5 +/- 30.5 without Bread, +18.7 +/- 27.6 with. The rule's own
  reference includes the earlier runs, and by it the number is under
  15, so the second 160 games (kept for a result between 15 and 30)
  are not played; the six-night figure sits on that edge and is
  given to the referee as a question, not hidden.
  BY THE RULE: within 20 either way = "like her pool". She gains from
  4 cores about what her opponents gain. A 4-core entry is expected
  at about her 1-core CCRL rating plus 44: 3514 + 44 = 3558, or 3566
  with the +8 measured here (Ayman's yardstick of 15 December). Rank
  50 is 3578 (list of 18 December): ABOUT 12 TO 20 BELOW IT. The
  measurement cannot tell 3535 from 3595 (margin about 30, besides
  CCRL's own +/- 19 on 3514 and the spread of the +44, which runs
  from +2 to +68 among her neighbours). A second reading, direct:
  39.1% over 32 games against Hobbes 4.0 on 4 threads, whose 4CPU
  rating is known (3636): about 3559 +/- 52.
  FORECASTS of 14 December: pooled difference -15 to +15, middle 0:
  right (+8.2). Hobbes 32% to 50%: right (39.1%). 0 crashes, 0
  illegal moves: right. 0 to 2 games lost on time: right as far as
  the published games show (none of hers). "Every opponent has a
  Threads option": right, but not foreseen: Bread has the option and
  does not keep its 4 cores busy in a match.
  WHERE IT STANDS: this part of the round is finished. Nothing is
  asked of CCRL (rule 6). At the review on 11 January the 4-core
  entry is judged by the yardstick: expected below rank 50, not
  shown to reach it. One thing noted for later, not a test now: she
  keeps 3.5 to 4.0 cores busy while thinking where four opponents
  keep 4.0.
  WORDING CORRECTED 23 December (referee's verdict on this reading,
  "sound, with one issue"): the result is "+8 +/- 29: no proven
  difference from her pool; a 4-core entry is expected at about 3560
  +/- 40 against 3578 at rank 50", not "below rank 50": the three
  parts of the yardstick (her CCRL rating +/- 19, the +44 that runs
  from +2 to +68, this measurement +/- 29) together leave about
  +/- 35 to 40, so no gap to rank 50 is proven either way. The
  six-night figure (+15.5) was a subset chosen after the games and
  does not call for a second 160 games; none are played. Also for
  the record: the fourteen 1-thread runs (and the ten) mix builds
  with the same bench: the four of 29 November to 3 December were
  played before the merges of 10 and 11 December (tm-front,
  print-endings, rep-history). The 3514 in the yardstick is 1.0.0's
  CCRL rating; CCRL has not measured main. If a stronger main comes
  out of this round the question can be asked again; not before.
  2026-12-22, 7:20 am (pace routine): THE SHELF IS READ AND THE
  BUNDLE'S TEST IS RUNNING. All sixteen matches are in (#187 to
  #202, 144,000 games, 0 crashes, 0 illegal moves, 0 games lost on
  time). Read once with Scout's tool; my run and his agree: FIVE OF
  THE EIGHT IDEAS ARE PICKED (ending-scale +1.48, second-depth
  +1.17, lazy-noisy +0.94, imp-check +0.58, probcut +0.56, each
  +/- 0.94); the three that enlarge the evaluation's correction
  are not (cont-corr -0.65, corr-cap64 -1.50, corr-integral -2.68)
  and are closed. COMBINED ESTIMATE +4.35 +/- 2.13: AYMAN'S LINE OF
  20 DECEMBER (+4 or more, margin clear of zero) IS MET, by 0.35.
  By his rule of that day the review then waits for the bundle's
  test and, if it passes, the bundle's PC pairs, with 1 February as
  the last date. All eight together are worth nothing (match 0:
  -0.73 +/- 3.83). Numbers, checks and forecasts: Changes, row
  "shelf".
  THE BUNDLE (Changes, row "shelf-bundle"): main plus the five, a
  clean build with no switches (branch shelf-bundle, b9f1352). Its
  bench, 945755, equals the shelf build's with the five switched on
  (Scout's check, item 3 of his list): it is the thing the matches
  measured. Forecasts logged and pushed at 7:18 am; TEST #203
  started at 7:18 am against main pinned as base-1222, 8+0.08,
  bounds [0, 5], runs of 9,000, at most 36,000, from scratch (no
  shelf game counted). A run takes about an hour and a half; the
  test ends on a pass or a fail, or at about 1 pm at the latest. A
  PASS IS NOT MERGED BY THE ROUTINE: it goes to Ayman as a merge
  question (the plan, and the wide network's pairs build "main"
  fresh each night, so main should not change under them).
  THE WIDE NETWORK, 5 PAIRS OF 10 IN, NOT READ: pair 5 (last night,
  one sitting, PC idle) wide build about 3560 (W 28 / L 12 / D 120),
  main about 3544 (W 24 / L 16 / D 120), +16 (plain average +18).
  Five pairs: +29, +15, -8, -6, +16, mean +9.2 (plain +8.8); all
  games +8.3 with 16.2 either way. As it stands it would not pass;
  it needs about +14 a pair from here. QUEUED: pair 6, main first
  (2026-12-22-01, marked "with-next"), then the wide build
  (2026-12-22-02). It fits in the night if the first run starts by
  about 9 pm.
  THE 4-CORE MEASUREMENT: read yesterday ("like her pool"); no
  verdict from the referee yet on the question of the reference.
  THE BACK-BY BOX: first night without a fault (check-in). Not yet
  seen: a typed time holding a job back.
  Scout's two files of today, read. (1) The short-game yardstick
  (method A) does not pass Ayman's rule: 13 of 15 known changes on
  the right side; it fails on changes to the search. His forecast
  that it would pass was 20%: recorded here as he asks. Nothing for
  the Session to do. (2) His reading of the shelf and six items for
  the Session, all acted on: the list file is complete (item 1),
  the bundle is built and its test started by the plan (2), the
  bench check done (3), his forecast is in the row beside mine (4),
  the three ideas are closed in his wording (5), and the referee's
  inbox item is dropped by the Session (6). His question for Ayman
  (may the bundle and the wide network be judged in one build at
  the review?) waits for the bundle's result, as he says. No new
  advisor note since 21 December, 6:32 pm; none open. No sign of
  drift: pairs 5 of 10 in five nights, the shelf read on the day
  planned.
  2026-12-23, 7:23 am (pace routine, first part; more follows today):
  THE BUNDLE PASSED its one full test: +3.18 +/- 2.18 after 27,000
  games (#203 to #205; W 6498 / L 6251 / D 14251; 0 crashes, 0
  illegal moves, 0 games lost on time). Forecasts right (Session
  +3.2, 55% to pass; Scout +3.5, 60%). NOT MERGED by the routine, by
  its row: the merge is Ayman's (Decisions needed, question 1).
  THE WIDE NETWORK, 6 PAIRS OF 10 IN, NOT READ: pair 6 +6 (main
  about 3556, wide build about 3562); six pairs +29, +15, -8, -6,
  +16, +6, mean +8.7 (plain +8.2); all games +7.7 with 15.0 either
  way. It needs about +16 a pair from here; as it stands it would
  not pass. QUEUED: pair 7, the wide build first (2026-12-23-01,
  marked "with-next"), then main (2026-12-23-02).
  CONTEMPT (the round's fourth part, Ayman's yes of 22 December):
  BUILT, on its own branch. One value, option Contempt, default 8 on
  her own scale, fading as the pieces come off; with the option at 0
  the engine is main exactly (same bench). Row with source, forecast
  (Session about +1, Scout +1.5, advisor 0 to +10) and rules logged
  before any game. A sanity match against main is playing in the
  cloud (crashes, illegal moves and time losses only). Its PC pairs
  cannot start before the wide network's last pair (26 December);
  where and when it is measured is question 3.
  REFEREE'S THREE VERDICTS of 22 December read (4-core reading:
  "sound, with one issue"; Back-by box: "sound, with one issue";
  shelf: "sound, with one issue") and their record changes made:
  the 4-core result is worded "+8 +/- 29, no proven difference from
  her pool; entry expected about 3560 +/- 40 against 3578"; the
  shelf's readings are "with about half the others on"; the replayed
  run's file holds only games of its new start. STILL OPEN from the
  Back-by verdict: the box has not been seen refusing a job on the
  PC (22 December by day nothing started, but the published log
  cannot say whether the typed time did it).
  2026-12-23, 7:57 am (pace routine, second part):
  CONTEMPT'S SANITY MATCH (cloud, 5+0.05, against main; only for
  faults): 200 games, no crash, no illegal move, no game lost on
  time, no warning; W 58 / L 56 / D 86, which means nothing at that
  size. The match program still stops level games as drawn (58 of
  the 86 draws), as intended with the value 8. Branch contempt
  (cb4dd54) is pushed. Not queued on the PC yet (advisor's note
  marked with the reason; Decisions needed, questions 2 and 3).
  THE SECOND SHELF IS RUNNING ON GITHUB (Changes, row "shelf2"):
  three small ideas that never had a game test, on the bundle as
  base: lmr-180 (Scout's reduction setting), tm-ahead (no early stop
  when a pawn ahead) and upcoming-rep (a repetition seen one move
  earlier; written today). Each switch checked against its own
  clean build. The 600-game trial (#206, not counted): 15 of 15
  machines, W 148 / L 128 / D 324, 0 games lost on time, 0 illegal
  moves, 0 crashes, the switch numbers named in the file, no warning
  about the option. MATCH 0 started at 7:57 am as run #207 with the
  other fifteen queued behind it; all sixteen should be in by about
  6:40 am tomorrow. For the check-in and the phone summary: each
  "SPRT shelf2 vs shelf2" result is one match of the sixteen, not a
  candidate's test; it reads "not decided yet" by itself, is not
  continued and not judged; nothing is read apart until all sixteen
  are in (test-results/shelf2-matches.txt).
  WHY NOT EACH ALONE (the advisor's list asked for upcoming
  repetition alone): a gain of about +1 fails a test at [0, 5] six
  times in seven and would then be closed for good; together each
  is read to about +/- 0.94. What a pick leads to is in the row:
  the two small ones are kept on the shelf until the kept ideas add
  up to +4; lmr-180 needs a slow-clock test first, because by
  Scout's own numbers its gain is gone above half a million nodes a
  move and her CCRL moves search millions.
  FROM THE ADVISOR'S LIST AND SCOUT'S PART A, NOT STARTED, each with
  its reason: A1 (one build with the bundle and the wide network),
  A5 (the same openings for both runs of a night) and the pool-test
  wait for Ayman (Decisions needed). A2 (two small layers behind the
  network): three to five days of code and two training nights; it
  needs Ayman's word first, as the plan said, and is raised when the
  four open questions are answered. A3 (her thread search): for the
  4-core entry only; it needs the test workflow to play on four
  threads; next after the second shelf. A6 (re-tune): due when the
  bundle is merged. A8 (speed profile): Scout takes it (said in the
  advisor's notes). A10, A11, A12: after the above. NETWORK.md's old
  line (the 2048 network's second test "running") is corrected.
  No sign of drift in the tests themselves; the drift Scout names
  (twenty PC nights queued for answers known beforehand) is with
  Ayman as questions 2 and 3.
  2026-12-23, 8:53 am (Session; Ayman at 8:24 am: "Yes to all four",
  then "trinity away"): ALL FOUR ANSWERED YES, AND DONE SO FAR:
  (1) THE BUNDLE IS MERGED: main 1109af7, bench 945755, 26 tests.
  The wide network's remaining pairs keep the old main (branch
  base-1222) as their other side; tonight's second run was changed
  to it before the merge.
  (2) THE ONE BUILD FOR THE PC is built: branch net-wide-bundle
  (34f3279), the new main with the wide network; bench 944902, and
  945755 with main's own network in the same code. Row with
  forecast (Session +6.5, about 1 chance in 4 at the line; Scout
  +7) and rules logged before any game. Its ten pairs start after
  the wide network's last pair (the night of 26 December), sooner
  in any lent stretch that fits both runs, and only after the
  approval below.
  (3) THE POOL TEST IS BUILT (row "pool-test"): workflow, adding-up
  tool, and 21-Upload-Opponents.bat for Ayman. A machinery trial
  with no outside program is running on GitHub's Windows machines
  (run #1; it shares the 20 machine places with the second shelf,
  so both go a little slower today). It needs from Ayman: a private
  repository trinity-opponents, one double-click, and a key stored
  as a secret (steps given to him today).
  (4) THE SAME OPENINGS: scripts/calibrate.ps1 has -SameOpenings
  (the openings follow from the date of the sitting) and -Seed; a
  run on fixed openings also prints each game's result by round,
  and measure/pair_read.py reads a pair game by game. Checked on
  the cloud stand-in: two runs with the same number played the same
  12 of 12 openings; a run without the options is as before. The
  results upload is now tried up to four times (two results were
  lost to "Connection was reset" in December). NEEDS ONE
  APPROVE-SCRIPTS (72b0a47d6d to d2c2e820e3 or later); nothing that
  uses the new options is queued before the runner's log shows it.
  CONTEMPT is rebuilt on the new main (5fc1e4f, bench 947123; option
  0 gives 945755) and a six-hour day pair at 10+0.1 (main, then
  contempt) stands in the queue behind tonight's pair for the next
  lent stretch that fits it (advisor's note of 8:00 am).
  ON THE PC TODAY: the log's last line is "08:21 SLEEP (nothing
  queued can start now; wake timer set for 21:00)"; nothing has
  started since his "trinity away".
  2026-12-23, 9:37 am (Session): THE POOL TEST'S MACHINERY WORKS ON
  GITHUB'S WINDOWS MACHINES. Two trials with no outside program
  (main as candidate and as base, against release 1.0.0 as the
  stand-in opponent, 10+0.1, not measurements of anything):
  run #1, 5 rounds a machine: 15 of 15 machines, 150 games a build;
  its fault count was empty because Windows writes the match
  program's logs in another text format; the adding-up tool was
  corrected. Run #2, 20 rounds a machine: 15 of 15 machines; base
  W 212 / L 23 / D 365, candidate W 231 / L 21 / D 348, 600 games a
  build; the same build against itself reads +13.7 with 22.0 either
  way (paired; 23.3 apart), so inside its margin of zero, as it
  must; 1,200 games with no game lost on time, no illegal move, no
  crash or stall; both builds give bench 945755 there, the PC's
  number. The machines are 4-processor ones, 3 games at a time; a
  machine played 80 games in about ten and a half minutes, so 100
  rounds against five opponents (1,000 games a build on each
  machine, 15,000 a build in all) should take about four and a
  half hours and read a difference to about +/- 4. Pairing
  narrowed the margin by 6% in run #2 (forecast 0% to 15%). The
  results cannot be fetched into this chat's environment (the
  download host is not allowed), so they are read from the saved
  file test-results/pool-N.txt and the machines' logs. NEXT: the
  three known answers against the rated engines, which need
  Ayman's private repository and key.
   2026-12-23, 11:32 am (Session; the advisor's note of 11:00 am, two
   strength projects, Ayman "Yes"): BOTH STARTED. Speed of the wide
   network (wide-speed row): her starting point is 0.645 of main's
   speed on GitHub's machines (Speed #4). Steps 1 and 2 (the rebuild
   after a king move in fused passes; no copy at a null move) read
   +3.0% (median of nine machines), the moves unchanged. The larger
   find: with first-layer columns of one byte a number the wide build
   ran +10% to +23% faster (experiment, not her own evaluation), but
   the exact way of getting there with today's network was slower
   (-1% to -10%), so it needs a network trained to fit: the wide-clip
   row, which takes the longer run's place as the first training
   (wide1800 on hold, nothing of it trained). Prepared for wide-clip:
   the trainer's limit (branch net-wide-clip), kb16.ps1 -L0Clip with a
   check of the saved file at every pause, and the runner's rule that
   training by day never takes a night pair's place (35 situations on
   a stand-in clock, and the 39 of 21 December, all as intended).
   Needs Ayman at the PC (3 pm): pull, reinstall the runner, approve.
   Three 10-minute speed checks are queued for the PC's idle daytime
   (2026-12-23-05 to -07), behind tonight's pair in the file. GitHub:
   the second shelf's sixteen matches go on (speed checks take 3 of
   the 20 machines for a few minutes each).
   2026-12-23, 11:40 am (Session): THE REFEREE'S CHECK OF THE
   TM-AHEAD SWITCH (verdict of 23 December on the second shelf: the
   bench cannot show that switch 2 does anything, and the shelf plays
   only increment games). Done in the cloud with the stopping rule's
   own factors printed (temporary lines, not kept; branch shelf2
   unchanged, bench 945755 again afterwards). Position: White a pawn
   up from the start, her score +2.3 to +2.5; two clocks, 30 s plus
   0.3 s a move (planned think 1929 ms) and 40 moves in 60 s (1637
   ms). Depths 13 to 18, the two factors (work share, score change):
   switch off 1.030/1.010, 0.981/1.090, 1.195/1.060, 1.064/0.910,
   0.981/1.070, 1.010/1.080; switch on the same except that every
   factor below 1 is 1.000 (depth 14, 16 and 17). Identical at both
   clocks: the switch acts after the planned think is set, so the
   increment games of the shelf exercise the same lines as CCRL's
   moves-to-go clock. So the switch works; what it changes is small
   (2% to 9% of the stopping point at three depths of six), in line
   with its forecast of +0.7. A first try by wall clock and node
   counts could not show it: this chat's machine is too uneven (the
   level control position differed in 7 of 17 runs).
   2026-12-23, 2:14 pm (hourly routine, its first run under Ayman's
   rule of 1:56 pm; what changed since 11:54 am: four matches of the
   second shelf finished, Scout added a measurement, the rule itself).
   SECOND SHELF: matches 0 to 3 are in (runs #207 to #210, 9,000 games
   each, 0 crashes, 0 illegal moves, 0 games lost on time; their
   switch lines agree with the table) and listed in
   test-results/shelf2-matches.txt; match 4 (#211) is running; nothing
   is read apart before all sixteen, expected about 8 am on 24
   December at an hour and a half a match. SCOUT (scout/2026-12-23-2.md,
   section 8, "who gets the first edge"): a measurement, nothing for
   the Session in it. PC: no new log line since "08:21 SLEEP"; it
   sleeps until Ayman wakes it or 9 pm, with the three speed checks
   and tonight's pair queued. FOR NO RELAY: Ayman's steps at the PC
   are now written out in Decisions needed (2:14 pm), and the runner
   will publish a line "RUNNER UP (runner.ps1 of commit ...)" at every
   start, so the reinstall shows in its log without a screenshot;
   the hourly run that sees that line with commit e8b17d9 or later,
   and the approved commit b3c84d0 or later on a STARTED line, queues
   wide-clip's dry run and training. Not started: speed-steps' test
   (the second shelf has the machines until tomorrow).
   2026-12-23, 3:14 pm (hourly routine; what changed since 2:14 pm:
   four rule commits by the advisor on Ayman's word (NEEDS AYMAN; the
   advisor and referee loop; schedules turned off) and four verdicts
   of the referee's 2:26 pm run). THE REFEREE'S VERDICT ON THE TWO
   PROJECTS ("sound, with one issue"): her fix is applied (wide-clip
   row, 3:14 pm): the PC's own speed reading decides whether the
   one-byte network is trained (+9% or more: yes; under +5%: no, to
   Ayman; between: yes with the figure lowered), and the training is
   queued only after it. Her point 4, the runner's edge case (Away
   pressed at 5 pm, training running, a pair queued): by design his
   click is keyboard or mouse use, which pauses the training (rule
   18: a pause, at most 50 superbatches lost), and five minutes later
   the runner chooses the pair first because jobs that cannot pause
   go first (stand-in situation "Away with no time: the pair starts
   now, also with the training line ahead of it"); with a Back-by
   time too early for the pair, training runs to that time or 9 pm,
   whichever is sooner. Not yet seen on the PC: the first such
   evening is read from the runner's log. NEEDS AYMAN: three GitHub
   notices opened under the new rule, labelled needs-ayman: #3 (the
   three PC steps), #4 (the referee's two rules, yes or no), #5 (the
   pool test's private repository and key). Each is closed with a
   line signed "the Session" when it is answered or done. Second shelf:
   match 4 (#211) still running; PC: no new log line.
   2026-12-23, 4:01 pm (Session; Ayman at the PC from about 3:50 pm,
   his pull and two screenshots in this chat). REINSTALLED AND
   APPROVED: the log shows "15:57 RUNNER UP (runner.ps1 of commit
   e8b17d9)"; the approval window showed 72b0a47d6d -> a5d697a4df and
   "Approved." (it counts by rule 10 on the next STARTED line). THE
   QUEUE, reordered: the three 10-minute speed checks (-05 was started
   at 3:50 pm when the PC woke and stopped at 3:53 pm by his keyboard,
   not counted, one of its three tries), then wide-clip's dry run
   (2026-12-23-08, about 10 to 15 minutes), then tonight's pair 7
   (-01 wide first, -02 base-1222). The short jobs are now AHEAD of
   the pair in the file: with Trinity Away the pair would otherwise
   start at once and the PC's speed reading, which decides the
   training, would wait until tomorrow. If they have not run by 9 pm
   they run first then (about 35 minutes together); the pair still
   fits before 6:55 am (first half 255 minutes at most so far, the
   second needs 285 by the runner's reckoning and has about 290).
   TAKEN OUT FOR TONIGHT: the fast-clock day pair of main and contempt
   (2026-12-23-03 and -04, never started). After the night pair its
   first half would fit before 6:55 am and its second would not, so
   half a pair would be played for nothing (the Back-by guard does not
   cover the morning deadline) and the hours would be lost to the
   training. The 7:11 am routine puts it back for the day window.
   Second shelf: match 4 (#211) in and listed; five of sixteen.
   2026-12-23, 4:15 pm (hourly routine; what changed since 4:01 pm:
   Ayman's "yes to both" at 4:02 pm, recorded then; the advisor's note
   of 4:10 pm; the referee's verdicts of 3:26 pm). HER VERDICT ON THE
   SESSION'S FIXES ("Team can apply the fix"): the edge case is
   answered; one engine at a time is an acceptable stand-in on the PC,
   with a reading just above +9% treated as in between (the middle
   band now runs to +11%); and a cost nobody had counted, the work
   lost when Ayman touches the PC while it trains. Applied as far as
   it can be without him: the save interval is now a setting (trainer
   branch net-wide-clip2, kb16.ps1 -SaveEvery, refusals tried on the
   stand-in), waiting for one approval (notice #6); until then her
   fallback, counting pauses and lost work from the log. THE ADVISOR'S
   NOTE: lmr-180's slow-clock test now waits for Scout's point at
   2,560,000 nodes (shelf2 row). SECOND SHELF: match 4 has 8,400
   games, one machine lost by GitHub, counted as it is; match 5
   (#212) running. PC: no new line since "15:57 RUNNER UP"; Ayman is
   at it or has not been away 30 minutes yet.
   2026-12-23, 5:15 pm (hourly routine; what changed since 4:15 pm:
   the PC's log, match 5 of the second shelf, the advisor's note of
   4:50 pm, the referee's verdicts of 4:26 pm). THE APPROVAL COUNTS
   (runner rule 10): "17:08 STARTED 2026-12-23-05: scripts/
   speedcheck.ps1 -Ref net-wide-bundle (approved commit a5d697a4df)".
   A second "RUNNER UP (runner.ps1 of commit e8b17d9)" stands at
   16:47: the runner started again then (the PC or the runner was
   restarted; nothing was running). The other two speed checks and
   the dry run follow by themselves; the training line is queued when
   the PC's reading is in. SECOND SHELF: match 5 (#212, switches 2
   against 5, 9,000 games, 15 of 15 machines) listed; six of sixteen
   in; #213 running. TWO VERDICTS MARKED "Team can apply the fix (the
   Session)", both applied: the save interval's arithmetic and her
   first-day checks (wide-clip row); and the pass line for the four
   confirming pairs with the main contempt is measured against
   (CLAUDE.md rule 1, the fact sheet, the three rows). THE ADVISOR'S
   NOTE (the pool test's key cannot be stored through GitHub's page;
   find a route that needs nothing from Ayman): see the pool-test row
   and Decisions needed.
   2026-12-23, 5:27 pm (Session, same run): THE PC'S SPEED READING IS
   IN and the one-byte network's training is queued. One engine at a
   time, the PC's own build: the present wide build 1,415,780
   positions a second, with the two exact steps 1,440,390, with the
   one-byte cut as well 1,605,500. The number named beforehand
   (one-byte build against the same code without the cut): +11.5%
   (+10.6% by the AVX2 file), on the edge of the top band; training
   goes ahead and the row's speed figure is lowered to the PC's (about
   +11%, GitHub's machines +15.6%). Queued: 2026-12-23-09, behind the
   dry run, which is next on the PC. ALSO THIS RUN, for the advisor's
   note of 4:50 pm: the pool test's key without the browser
   (22-Store-Pool-Key.bat; pool-test row; notice #5 rewritten to two
   steps at the PC).
   2026-12-23, 6:23 pm (Session, the 6:11 pm run of the hourly
   routine). THE TRAINING'S DRY RUN FAILED ON THE PC at 5:26 pm (the
   graphics card refused the trainer: unsupported PTX version, which
   usually means the driver is older than the CUDA toolkit; wide-clip
   row). Nothing is trained; the training line is out of the queue, a
   hello job is queued after the pair, and Ayman is asked for one
   screenshot (Decisions needed, 6:22 pm; notice #7). PC TONIGHT: pair
   7 of the wide network started at 5:27 pm (wide first). TWO VERDICTS
   OF THE REFEREE'S APPLIED (5:28 pm, both "Team can apply the fix"):
   the wide-clip row's forecasts are put on the right machines (gate 2
   back to +14 and +8 on GitHub's speed; the PC games' forecast
   lowered from +5 to +3; the reading worded "about +11%, within about
   2 points"), and the pool key's route is checked before Ayman is
   asked to use it (three exposure checks hold; pool run #3 with no
   key stopped on all 15 machines within 37 seconds with its message
   and saved nothing; the tool now takes a refused step back, 25
   stand-in checks, 0 wrong; pool-test row). SECOND SHELF: match 6
   (#213, switches 1 against 6) is in, 9,000 games, 0 faults; seven of
   sixteen; #214 started 6:21 pm; at 86 minutes a match the sixteenth
   ends about 7:15 am on 24 December. Nothing is read apart before
   then. FOUND IN PASSING, low risk, not fixed: the hello output of 18
   October in trinity-results (runner/output/2026-10-18-03.txt) still
   shows the graphics card's id; later outputs hide it. Runner rule 10
   says no device ids there. This session cannot write to that
   repository; left for the advisor to raise with Ayman.
   2026-12-23, 7:25 pm (Session, the 7:11 pm run of the hourly
   routine). TWO MORE VERDICTS OF THE REFEREE'S (6:27 pm, both "Team
   can apply the fix"), APPLIED. (1) The driver: notice #7 and
   Decisions needed now ask for a second screenshot (Windows' update
   history, "Driver Updates") and one question (did the PC restart at
   about 4:45 pm), and the three cases are written before any answer
   (wide-clip row); checked here meanwhile that nothing the team
   changed in the runner or installer since 21 December touches an
   account, the search path or the toolkit. (2) The forecasts: the
   worked +20 (8+0.08) and +13 (30+0.3) are now gate 2's forecasts of
   record, the unexplained +14 and +8 kept as earlier figures; the row
   says what each speed figure holds. (3) The pool workflow has a
   guard before its upload (anything but result text and logs stops
   the job and uploads nothing); tried here on eight folders and on
   GitHub in a stand-in trial (pool #4: 15 of 15 machines passed it;
   pool-test row). SECOND SHELF: #214 (match 7) still running. PC:
   pair 7's first half running since 5:27 pm, no new log line.
   2026-12-23, 8:25 pm (Session, the 8:11 pm run of the hourly
   routine). SECOND SHELF: match 7 (#214, switches 0 against 7, 9,000
   games, 15 of 15 machines, 0 faults) listed; eight of sixteen in;
   #215 started 7:47 pm. ONE VERDICT OF THE REFEREE'S (7:27 pm, "Team
   can apply the fix"), APPLIED: the guard trial she asked for (pool
   #5: machine 3 carried two harmless planted files, the guard stopped
   it and nothing was uploaded from it; the other 14 passed; pool-test
   row). Her "right step" (the PC reporting its own driver) needs an
   approval, so the screenshots stay; the hello job's new read-only
   lines are written and join the approval already asked for (notice
   #6 now says two changed files; wide-clip row). NEW CHECK: a
   workflow runs every script through the PC's own PowerShell (5.1) on
   a Windows machine at GitHub on each push that changes one (first
   run: 37 scripts, 0 problems). PC: pair 7's first half still
   running, no new log line. Notices #5, #6, #7 open, no comment.
   2026-12-23, 9:14 pm (Session, the 9:11 pm run of the hourly
   routine). SECOND SHELF: match 8 (#215, switches 7 against 0, 9,000
   games, 15 of 15 machines, 0 faults) listed; nine of sixteen in;
   #216 started 9:13 pm; the sixteenth ends about 7:15 am. ONE VERDICT
   OF THE REFEREE'S (8:27 pm, "Team can apply the fix"), APPLIED: the
   PC's test job is trimmed to the driver and toolkit lines only,
   because its output is published (no starts or shutdowns, of the
   update history only NVIDIA or Display entries), and notice #6 says
   in its first lines what the approval now covers and that Ayman may
   say no to the second file (wide-clip row). SCOUT'S "For the
   Session" of 8:34 pm (scout/2026-12-23-2.md): no step to aim
   candidates at, nothing to queue; its correction (113 of CCRL's 564
   rating games are tournament games; 616 different games, not 726)
   was checked against the Session's own files: neither figure, nor
   the two sets as separate evidence, appears in ESTIMATES.md, so
   nothing to correct here. PC: pair 7's first half (started 5:27 pm)
   still running; the last four such runs took 235 to 278 minutes, so
   it should end between 9:22 and 10:05 pm. Not stalled.
   2026-12-23, 10:13 pm (Session, the 10:11 pm run of the hourly
   routine, the day's last). PC: pair 7's first half (the wide
   network) DONE at 9:46 pm after 259 minutes; the second half
   (base-1222) started 9:47 pm and should end between 1:42 and 2:25
   am. The pair is recorded when both halves are in. QUEUED BEHIND IT,
   so that the PC is not empty from 2 am to 6:55 am: the hello job,
   then five chunks of the speed-steps test (plan and forecast written
   first: speed-steps row). SECOND SHELF: #216 (match 9) running. ONE
   VERDICT OF THE REFEREE'S for the Session (9:27 pm, "Team can apply
   the fix"), APPLIED: notice #6 and Decisions needed now say that the
   test job's published lines include the dates of up to 8 driver
   updates. Her other verdict of 9:27 pm (the overlap of CCRL's rating
   games with the tournament games is 110 by the item's own totals,
   not 113) is marked for Scout, not acted on here. Notices #5, #6,
   #7 open, no comment.
   2026-12-24, 7:32 am (Session, the 7:11 am full routine). MERGED:
   speed-steps (its test passed on the PC overnight: +7.51 +/- 4.02,
   8,000 games, bounds [-4, 1], LLR 5.21, 0 faults; main is now
   3267ca5, bench 945755 as before; speed-steps row; the size was not
   forecast). SECOND SHELF READ, all sixteen matches in at 7:21 am:
   lmr-180 +4.79 picked and kept apart for Scout's point at 2,560,000
   nodes (read tonight); tm-ahead -4.33 and upcoming-rep -0.58 closed;
   nothing bundled (shelf2 row). PC OVERNIGHT: pair 7 of the wide
   network is in (the check-in's figures: wide about 3563, base-1222
   about 3553, +10; seven pairs mean +8.9); the hello job of 2:08 am
   (the approved, older version) reads the same toolkit folder (CUDA
   v13.4), card and tools as on 21 December, so for the driver
   question nothing differs in the lines it has; no approval and no
   screenshot yet. QUEUE FOR TODAY: a hello job; contempt's first look
   as a same-sitting pair on the same openings (base-1223, then
   contempt; contempt row); the wide network's pair 8 for the night
   (base-1222 first); two short speed checks last. THE EVENING RUNS
   put pair 8 in front if the first look has not started by then.
   SEARCH LANE: prefetch-columns (Scout's idea of this morning)
   written and timed on GitHub: slower or level in every form (-1.6%,
   -1.5%, +0.1%); not a game candidate; its PC reading is queued
   (prefetch-columns row). load-check (Scout's measuring option for
   the PC's speed check) written on a branch; it waits for an
   approval after notice #6's (load-check row). NO TEST IS RUNNING ON
   GITHUB NOW, and none starts, by choice: lmr-180 waits for Scout's
   point, prefetch-columns did not earn games, and nothing else is
   ready; no test is started only to keep the machines busy. POOL
   TEST: this morning's try of the first known answer (pool #6)
   stopped at the key check on all 15 machines: no key is stored yet
   (notice #5). SCOUT'S "For the Session" (scout/2026-12-24.md): 1,
   speed-steps merged by the rule, and its reading taken as Scout
   takes it; 2, load-check written, not on main (reason above); 3,
   prefetch-columns done as far as speed; 4, lmr-180's condition
   stands; 5, noted. THE REFEREE'S NOTE of 2:26 am (Ayman, 24
   December: the three rounds of rewording notice #6 were the loop's
   first bug): taken; no inbox item is sent for a "No action", and no
   notice is reworded again unless a verdict marked "Team can apply
   the fix" or Ayman asks.
   2026-12-24, 8:12 am (Session, the 8:11 am run). PC: the hello job
   ran at 7:56 am under the OLD approval (a5d697a4df), so it has no
   driver line; a short speed check started at 7:58 am and was
   stopped at 8:02 am by the keyboard (Ayman at the PC; it runs again
   by itself). No approval, screenshot or comment yet. One more hello
   job queued (2026-12-24-08, a minute): if the approval comes this
   morning, it is the first job to show it and prints the driver's
   version.
   2026-12-24, 8:28 am (Session; Ayman in the chat from 8:14 am). HIS
   THREE SCREENSHOTS AND ANSWER (notice #7, closed): driver 611.02
   supporting CUDA 13.3, installed by Windows Update on 19 December;
   the 4:45 pm restart was his own (Decisions needed, 24 December;
   wide-clip row). THE APPROVAL of notice #6 given at about 8:10 am
   by his screenshot (54a7ea4911); it counts when the PC's log names
   it. THE ROLL BACK IS NOT POSSIBLE: his screenshot of 8:25 am shows
   the button "Roll Back Driver" grey (driver date 9/22/2026, version
   32.0.16.1102). SECOND WAY given to him in the chat: the NVIDIA app
   on the PC (Drivers, Download, Install, Express installation), then
   nvidia-smi again; said plainly that the Session is not certain how
   that app looks today and that he stops with a screenshot if it
   differs. A trial run of the training is queued in front of today's
   jobs (2026-12-24-09). POOL TEST: the key is stored (Ayman, 8:15
   am; advisor's note); a one-round real run passed every check and
   known answer 1 is running (pool-test row; notice #5 closed). OPEN:
   notice #6 until the log shows the approval; notice #8 (the driver,
   and the yes/no on Windows' driver updates).
   2026-12-24, 8:45 am (Session; Ayman in the chat). THE GRAPHICS
   DRIVER IS FIXED: 621.47 through the NVIDIA app, "CUDA UMD Version:
   13.5" by his nvidia-smi screenshot of 8:43 am (wide-clip row).
   HIS ANSWER "Switch them off" (about 8:35 am): the installer now
   switches off driver updates through Windows Update on the PC
   (CLAUDE.md, runner rule 9; tried on a real Windows registry at
   GitHub, 12 checks, 0 wrong); it needs one reinstall, steps given
   to him and in notice #8. The PC's published log has no line since
   8:02 am (he is at the keyboard): the approval and the reinstall
   will show there. Next on the PC: the training's trial run, then
   contempt's first look.
   2026-12-24, 8:47 am (Session; Ayman in the chat). RUNNER
   REINSTALLED at 8:46 am: driver updates through Windows Update are
   OFF on the PC (Windows 10 Pro), and the log's new start line names
   both commits ("runner.ps1 of commit 741c053; installed from commit
   dcaa38c213"), as intended. Notice #8 closed. FOUND from the
   installer's window: the runner had been "Waiting" on the first real
   job in the file while Ayman was at the keyboard, and a hello job
   further down the file waits behind it; so the hello job
   2026-12-24-08 is moved to the front (it shows the approval and, for
   the first time, the new driver lines). After it: the trial run,
   then contempt's first look.
   2026-12-24, 9:13 am (Session, the 9:11 am run). THE APPROVAL
   COUNTS: the hello job started at 8:51 am under 54a7ea4911; notice
   #6 closed. Its new lines show the driver as Windows records it
   (32.0.16.2147, which is 621.47) and the toolkit's files; Windows'
   update history is not readable by the runner's account (wide-clip
   row). THE TRIAL RUN OF THE TRAINING HAS NOT STARTED: no job line
   since 8:52 am (Ayman at the keyboard, or Trinity Away not clicked
   yet); it is first in the queue. TWO VERDICTS OF THE REFEREE'S READ:
   on the speed-steps merge, "Needs Ayman" (measure the PC under load
   before the round's next PC result is read): load-check is merged to
   main and its one approval asked (Decisions needed, 9:13 am; notice
   #9); on the shelf read, her fix was Scout's and is done. POOL TEST:
   known answer 1 (pool #8) running since 8:28 am. The advisor's two
   notes of 8:55 am are for Scout (the edges she grows and the ones
   that fade); nothing in them for the Session yet. Open notice: #9.
   2026-12-24, 9:20 am (Session; Ayman in the chat). LOAD-CHECK
   APPROVED by Ayman at about 9:15 am (054691bac2, his screenshot; it
   counts by the hello job's STARTED line of 9:18 am); notice #9
   closed; no notice is open. QUEUED behind the training's trial run:
   the fifteen load-check jobs (load-check row). Contempt's first
   look is marked "with-next" again: the day is shorter than planned
   (Ayman was at the PC until after 9 am for the driver), and by the
   runner's estimates a first half started now could end with its
   second half not fitting before he is back; half a pair would be
   played for nothing. It stays queued for a day with room for both
   halves. TODAY ON THE PC, once he is away: the trial run, the load
   checks, then (on the trial's DONE) the training; pair 8 at 9 pm.
   2026-12-24, 10:12 am (Session, the 10:11 am run). PC: no job since
   the hello of 9:18 am; the trial run is first and waits for the PC
   to be free. POOL TEST: known answer 1 (pool #8) still running.
   THE REFEREE'S VERDICTS of 9:29 am: one for the Session, applied on
   a branch (a driver check before every training part; wide-clip
   row), no approval asked today. SCOUT'S EDGE STUDY
   (scout/2026-12-24-2.md): an edge fades where pieces come off, but
   the other engines show it just as much, so nothing in it asks for
   a candidate yet; its last parts are read tonight.
   2026-12-24, 10:14 am (Session; Ayman: "check git"). The advisor's
   note on the model switch read and applied: the Session is on Opus
   5.6 since 10:11 am; rows name their model. CORRECTED: the model
   before was Fable 5.2, not Opus 5.5 (CLAUDE.md rule 8). NO CANDIDATE
   BY OPUS 5.6 EXISTS YET; the trial runs to 7 January.
   2026-12-24, 11:11 am (Session; Ayman: "check git for news"; he is at
   the PC all day, Christmas Eve). The profile-guided build he found
   and approved is measured: about +1.8% on GitHub, patchy, parked
   (pgo row). Beside it two build settings she never had read +2.2%,
   faster on six machines of six (lto row); their "no worse" test is
   started and shares GitHub's machines with the pool test, so it
   goes slowly until that ends. PC: no job since 9:18 am, for a good
   reason (the PC is in use); everything queued there waits.
   2026-12-24, 12:03 pm (Session; Ayman: "trinity away now", about
   three hours). THE PC'S AFTERNOON: the training's trial run (-26,
   now with the exact trainer that will be used, net-wide-clip2
   saving every 10); eight load checks (-11 to -14 alone, -21 to -24
   with 14 engines at once: the two ends that answer the referee's
   question); then the one-byte training itself (-27, 900
   superbatches, first part). The training line is queued BEFORE the
   trial's result, unlike the plan of 24 December, 8:17 am: it cannot
   start until the load checks are over, the Session watches the
   trial, and if the trial fails the line is taken out in time.
   LEFT OUT FOR NOW, to be queued again: the five load checks with 10
   engines and prefetch-columns' alone and 14 (-15 to -20, -25; about
   40 minutes), and contempt's first look (-02, -03; six hours for
   both halves), which would also have gone in front of pair 8
   tonight. TONIGHT: the wide network's pair 8 (-04, -05).
   2026-12-24, 12:15 pm (Session, the 12:11 pm run). THE FIRST ENGINE
   IDEA BY OPUS 5.6 is in test: attack-history (its row), queued
   behind lto (#223); both wait for the pool test's machines. THE
   REFEREE'S VERDICTS of 11:28 am: her check of the "both" build is
   done and clean (pgo row); her "Needs Ayman" question on Scout's
   edge study goes to him through the advisor.
   2026-12-24, 12:19 pm (Session): the training's trial run PASSED
   (12:16 to 12:18 pm): the driver incident of 23 December is closed;
   the load checks are next, then the training's first part.
   2026-12-24, 1:20 pm (Session, the 1:11 pm run). THE LOAD CHECKS
   ARE READ (load-check row): with 14 engines at once the wide build
   runs at 53% of the old main's speed, not 66% as alone. THE SECOND
   IDEA BY OPUS 5.6 is built: shared-net (its row); GitHub's speed
   check is queued and the PC times it after the training's first
   part. TRAINING -27 STARTED 1:07 pm, first part 87 minutes. POOL
   TEST: known answer 1 is still playing (since 8:28 am, all 15
   machines); lto (#223) and attack-history (#224) wait for it.
   QUEUED on the PC behind pair 8: -31 to -38 (six minutes each; by
   day they go before the training, at night after the pair).
   BEFORE THE NEXT HEAD-TO-HEAD TEST ON THE PC: one chunk of an
   engine against itself (load-check row).
   2026-12-24, 2:30 pm (Session, the 2:11 pm run). shared-net reads
   +18.7% on the PC with 14 at once, +1.6% alone, +2.7% on GitHub
   (its row); its game test is #225. ON GITHUB: lto (#223) playing,
   attack-history (#224) starting, shared-net (#225) queued. POOL
   TEST: all 15 machines of known answer 1 are done since 2:15 pm;
   its adding-up job waits in GitHub's queue behind the tests, so the
   result comes by itself; known answer 2 starts after it is read.
   TRAINING: part 1 done, 47 of 900 superbatches in 53 minutes, 67
   seconds each (forecast 86), so about 16 hours are left; every
   first-layer weight inside -127..127. The control chunk before the
   next head-to-head test is no longer needed (load-check row).
   2026-12-24, 3:13 pm (Session, the 3:11 pm run). SCOUT'S PLAY-OUT
   TEST (scout/2026-12-24-3.md; "For the Session", point 1): its
   GitHub workflow is written (.github/workflows/play-out.yml: the
   pool test's key handling and upload guard; pieces that continue
   each other; it counts games and faults and never prints a share).
   A machinery trial with Trinity's own builds in all the other
   seats is queued, two machines, three minutes. The real trial with
   the rated engines (5 minutes, faults only) and the test itself (17
   hours of all machines, in pieces, behind the engine tests) start
   after the pool test's known answers are read. ON GITHUB: lto (#223)
   on its last five machines, attack-history (#224) playing,
   shared-net (#225) and the pool test's adding-up queued. PC: asleep
   since 2:32 pm until it is used or 9 pm (pair 8).
   2026-12-24, 4:20 pm (Session, the 4:11 pm run). TWO TESTS PASSED
   AND ARE MERGED: lto (#223, +4.48 +/- 3.60) and attack-history
   (#224, +15.76 +/- 3.74). Main is af3ff2c, bench 865599, pinned as
   base-1224b. shared-net (#225) is playing. POOL TEST: known answer
   1 is good (+3.3 +/- 3.9, no faults); known answer 2 (pool #9) has
   started and ends at about 10 pm. NEXT CANDIDATES: attack-lesser and
   attack-capture (forecasts logged; being built). PLAY-OUT TEST: the
   workflow's trial ran clean (play-out #1: two machines, 144 games,
   no faults); the trial with the rated engines follows the pool test.
   PC: pair 8 started at 3:56 pm, five hours early.
   2026-12-24, 5:15 pm (Session, the 5:11 pm run). shared-net (#225)
   HAS PLAYED: 14 of its 15 machines, about 8,400 games; its
   adding-up job waits in GitHub's queue, so the result comes with
   the next run. attack-lesser (#226) and known answer 2 (pool #9) are
   playing, attack-capture (#227) is queued. TWO MACHINES WERE LOST TO
   GITHUB, not to a fault of ours: "503 server unavailable" on a
   download (#225's machine 10, pool #9's machine 7; pool #9 goes on
   with 14 machines, margin about 4 percent wider). The downloads in
   sprt.yml, spsa.yml and pool.yml now try up to eight times.
   2026-12-24, 8:15 pm (Session, the 8:11 pm run). SCOUT'S TWO ITEMS
   (scout/2026-12-24-5.md): lmr-180 is closed (shelf2 row); the
   play-out test will play Trinity as base-1222 (9d871f7). shared-net
   (#225) reads as a pass by the machines' logs (+1.24 +/- 3.74); it
   is merged when the official file is in. FRIDAY'S CALIBRATION IS
   QUEUED FOR TONIGHT, behind pair 8 (2026-12-25-01 and -02, about 2
   hours 20 each; Friday night belongs to pair 9, so it would not fit
   there): base-1224b, which is main with lto and attack-history and
   WITHOUT memory sharing, then release 1.0.0, same openings. For the
   check-in: do not queue Friday's calibration again. WHY NOT "main":
   once shared-net is in main, 14 copies of main share one network and
   1.0.0's do not, so the PC would show a gain that CCRL does not. From
   then on both sides of a PC comparison carry the sharing or neither
   does. FORECAST, before any game: base-1224b's gap over 1.0.0 is
   +126, between +112 and +142 (base-1222 read +111 +/- 8 on 14
   December; the four merges since add up to +31 against herself, of
   which a third to a half should show). Training -27 gets the night's
   rest only if 85 minutes are left, so most likely nothing tonight.
   FRIDAY'S CALIBRATION, RESULT (check-in, 25 December): only its
   first half ran. base-1224b (2026-12-25-01, 0:38 to 3:38 am, PC
   idle, same openings) about 3580 +/- 5 (W 1332 / L 579 / D 3089 of
   5000; akimbo +130, Patricia +106, Bread +104, Prune +36, Hobbes
   -105 = 35.3%); Trinity lost 6 games on time (akimbo 2, Hobbes 4).
   1.0.0's half (2026-12-25-02) did NOT start: after 3:38 am a 3-hour
   run no longer fitted before 6:55 am, and the "with-next" mark only
   holds a job back under a Back-by time, not at the night's end. So
   the gap is against the reference from 14 December (1.0.0 3455):
   +125, inside +112 to +142 (middle +126), RIGHT, labelled "reference
   from 14 December". 2026-12-25-02 is still queued.
   2026-12-24, 9:15 pm (Session, the 9:11 pm run). attack-lesser
   (#226) reads as FAILED by the machines' logs (+0.23 +/- 3.70);
   dropped. attack-capture (#227) is playing, 14 machines (one more
   lost to a 503). FOR THE NIGHT on GitHub: attack-history at 60+0.6
   (its row; forecast logged first). PC: the base's half of pair 8 is
   done, the wide network's half is playing since 8:23 pm.
   2026-12-24, 10:15 pm (Session, the 10:11 pm run). A MISTAKE OF THE
   SESSION'S CORRECTED: its two hand counts of this evening used the
   wrong LLR formula. shared-net (#225) has NOT passed: LLR 1.38,
   undecided, continued by itself (#229). attack-lesser (#226) has
   not failed: LLR -0.76, undecided, but dropped by its own line; its
   continuation (#230) is cancelled. No merge was made on either
   count. From now on a hand count goes through
   scripts/sprt_combine.py's own formula or gives no LLR. ON GITHUB
   FOR THE NIGHT: attack-capture (#227), attack-history at 60+0.6
   (#228), shared-net (#229), known answer 2 (two machines left).
   2026-12-25, 7:20 am (Session, the full daily run). MERGED:
   shared-net (#229). KEPT: attack-history lasts at 60+0.6 (+11.10
   +/- 5.55). DROPPED: attack-capture (undecided at its cap).
   STARTED: eval-learning (#234, Scout's first idea of today); Scout's
   other two wait for its matches of this morning. POOL TEST: all
   three known answers are good; Ayman is asked whether such results
   may count (notice #11). PLAY-OUT TEST: a trial with the rated
   engines is queued (play-out #2: two machines, five minutes, faults
   only). PC: by day the training goes on when the PC is idle for
   long enough; tonight at 9 pm pair 9 (2026-12-25-03 and -04, the
   wide build first; both sides without memory sharing, as in the
   first eight). TAKEN OUT of the queue: 1.0.0's half of Friday's
   calibration (2026-12-25-02): it would have started before pair 9
   and pushed it out of the night, on another night than its other
   half it says little, and the pool test now gives that gap to +/- 5.
   2026-12-25, 8:15 am (Session, the 8:11 am run). SCOUT'S SCREEN of
   eval-learning reads +26.34 +/- 7.38 at 40,000 nodes a move (3,000
   games); its full test (#234) is playing. Scout's extra line is
   taken over: if its match at 640,000 nodes reads 0 or below, the
   60+0.6 reading comes before any merge (it does in any case).
   PLAY-OUT TEST: the trial with the rated engines is clean (play-out
   #2: 6 games, about 15 minutes each, no faults; no share was
   printed or read). THE TEST ITSELF STARTED 8:15 am with Trinity as
   base-1222 (9d871f7), five machines at a time, so that it uses only
   the places an engine test leaves free: about 55 hours in all,
   nothing hurries it. Group A = machines 1 to 5, B = 6 to 10, C = 11
   to 15; the last run gathers all three and saves the games for
   Scout's one reading.
   2026-12-25, 8:52 am (Session; Ayman, 8:49 am: "yes to both"). Both
   answers are in CLAUDE.md, rule 1, with the referee's conditions.
   DONE FOR THE ONE BUILD: base-1222-shared (ea60c23), the old main
   with memory sharing, bench 948275 as base-1222, 26 unit tests, 18
   of 18. DONE FOR THE SLOW CLOCK: pool.yml takes a hash size and can
   give each machine one opponent; a short trial of it is queued.
   NEXT: known answer 4 (pool-test row), tonight when the engine tests
   leave the machines free. eval-learning (#234) reads +1.39 +/- 3.74
   after 9,000 games, far below Scout's screen (+26 at 40,000 nodes);
   its test goes on by itself (#235).
   2026-12-25, 9:30 am (Session; Ayman: "git news"). THE REFEREE caps
   known answer 4's margin at 5: about three days of machines instead
   of ten hours, so it becomes a filler for idle hours and the one
   build goes to the PC's nights as planned (pool-test row). Her other
   question: both sides of the wide network's pairs are without memory
   sharing, and stay so to pair 10. OPEN: the advisor's note of 9:28
   am (which settings were tuned only in fast games), for Scout and
   the Session; the Session takes it up in its next run.
   2026-12-25, 10:15 am (Session, the 10:11 am run). DROPPED:
   eval-learning (+0.64 +/- 2.65 after 18,000 games). STARTED:
   opponent-worse (its row). THE ADVISOR'S NOTE of 9:28 am is answered
   by Scout (scout/2026-12-25-2.md) and the Session agrees: no slow
   re-tune. TAKEN OVER from it: every search change needs a 60+0.6
   reading above 0 before it is merged ("above 0" means the reading,
   not its low end; referee, 25 December). NEXT, in this order: the
   narrow re-tune of seven settings that is due since the bundle (A6;
   Scout's proposal, its forecast +2, 20%), when the engine tests
   leave machines free. ON HOLD for Scout's 640,000-node match:
   once-main-line, pawn-layout. SLOW-CLOCK POOL TRIAL (pool #10): 13
   of 15 machines clean; two could not download the opening book in
   eight tries, so the test workflows now keep the match program and
   the books in GitHub's own cache.
   2026-12-25, 11:15 am (Session, the 11:11 am run). STARTED:
   retune-7 (its row), run 1 of 3, beside opponent-worse (#237, still
   playing). SCOUT: once-main-line and pawn-layout are kept for the
   next shelf of small ideas with a third (late-move reductions added
   in fine steps); not tested alone. FOR THE WEEKLY CCRL CHECK of 26
   December, from Ayman's screenshot (advisor's note, 10:22 am): 1.0.0
   3513 +/- 19 on 516 games, rank 88 to 89; 1.2.0 3502 +/- 42 on 105
   games; rank 50 at 3578. The gap to rank 50 is quoted from the list
   (65 for 1.0.0, 76 for 1.2.0), not from the PC. AYMAN WANTS
   SELF-LEARNING TO START NOW, as Trinity 2.0 (referee's note, 11:03
   am): the plan is the advisor's; nothing is generated or trained for
   it before Ayman's yes.
   2026-12-25, 12:03 pm (Session; Ayman: "git news"). TURN ZERO IS
   APPROVED (his yes, 11:31 am, recorded by the advisor). DONE: its row
   and forecast; cloud/turn-zero.sh (runs on the rented machine; tried
   here with stand-ins for AWS, a good and a bad run);
   cloud/turn-zero-trial.yaml (one file AWS builds everything from; it
   passes AWS's own format checker, but has NOT met the real AWS yet);
   the click-by-click steps. TO DO: the data-mixing switch in the
   training script and the check that both sources' scores have the
   same size; the big machine's version, sized from the trial.
   opponent-worse (#237) +1.43 +/- 3.76, goes on (#238); retune-7's
   first run started at 11:38 am.
   2026-12-25, 2:22 pm (Session, the 2:11 pm run). A FAULT IN OUR OWN
   TOOL, FOUND AND FIXED: in the play-out test's first piece (#3, five
   hours, machines 1 to 5, 383 games) all 93 games of Hobbes were "no
   answer". Hobbes's greeting holds a letter that Windows' own text
   table does not have; Python's reading thread stopped on it, so the
   tool heard nothing more. The five-minute trial of the morning had
   not reached a Hobbes game (6 games, none of his), and the Session
   did not notice that. Now every engine's text is read as UTF-8;
   checked on GitHub (#6: 32 games, 8 of them Hobbes's, no faults).
   The 93 games are played again in piece 2 (started 2:22 pm); the
   other 290 stand, no share of wins was printed or read. TWO REAL
   FAULTS in those 290: Trinity and Patricia each lost one game on
   time, more than the 1 in 1,000 of the test's fault line; whether
   the tool should forgive a second of a busy machine's delay is
   Scout's to say before the next piece. TURN ZERO: the trial hour's
   report is read (its row).
   2026-12-25, 2:45 pm (Session; Ayman: "trinity away for about 4 hrs
   .. use it"). THE PC trains the one-byte wide network since 2:41 pm
   (part 3, from superbatch 143, 173 minutes; the Back-by time works:
   pair 9 was held back for 9 pm). PLAY-OUT TEST: Scout's rule (one
   second of delay forgiven, the same for all, from piece 3 on) is in;
   the referee asks besides that the two games lost on time in piece 1
   be played again under it: piece 3 is started with redo=late, which
   does that for every such game of pieces 1 and 2. How far past zero
   the two clocks went was not written down and cannot be read now;
   from piece 3 on it is.
   2026-12-25, 5:15 pm (Session, the 5:11 pm run). CLOSED: retune-7,
   the narrow re-tune, after one of its three runs: no number moved,
   and as the tuner is set hardly any could have moved a full step (the
   Session's mistake; its row has the numbers). STILL PLAYING:
   opponent-worse (#239) and the play-out test's piece 2. THE PC: the
   one-byte wide network's part 3 ended cleanly at 4:48 pm, superbatch
   256 of 900 (113 more in 2.1 hours); asleep until 9 pm, then pair 9
   of the wide network. No new search candidate: the machines are
   busy, and Scout's three small ideas wait for the next shelf.
   2026-12-25, 6:08 pm (Session; Ayman: "git news"). opponent-worse
   PASSED (#239, +4.14 +/- 2.15 after 27,000 games). STARTED: its
   slow-clock check at 60+0.6; it is merged only if that reading is
   above 0 (its row).
   2026-12-25, 8:13 pm (Session, the 8:11 pm run). PLAY-OUT TEST,
   piece 2 done: 602 of 3,228 games written; no new faults (still the
   two games lost on time in piece 1), and no game of
   Hobbes is marked "no answer" any more (148 of his played). STARTED: piece 3, the same
   five machines, with one second of delay forgiven and those two games
   played again. No share of wins was read. THE PC: pair 9 of the wide
   network since 6:21 pm (Ayman clicked Trinity Away early).
   2026-12-25, 10:13 pm (Session, the 10:11 pm run). PLAY-OUT TEST:
   the first pieces of group B (play-out #9, run 51907531642, machines
   6 to 10) and group C (#10, run 51907543590, machines 11 to 15) are
   queued behind opponent-worse's slow-clock check (#240), which would
   otherwise leave 15 machines idle overnight. Nothing else is new.
   2026-12-26, 7:22 am (Session, the daily run). MERGED:
   opponent-worse (its row; main's bench is now 722371, pinned as
   base-1226). STARTED: after-look (#241), Scout's idea of this
   morning. SCOUT'S "For the Session": (1) done; (2) agreed:
   no-double-discount and quiet-after-capture go to the next shelf with
   once-main-line, pawn-layout and the finely added reductions; (3)
   noted. PLAY-OUT TEST: group A 868 games, group B 305, group C 272,
   1,445 of 3,228 in all. ONE FAULT: Bread crashed once (group C), 1 in
   1,445. Machine 14 was cut off at GitHub's limit of 5 hours 50 (a
   late game ran long); its file was saved; from now on no game starts
   after 300 minutes instead of 315. Group A's fourth piece is started,
   B and C go on when the engine test leaves room. WIDE NETWORK: pair 9
   of 10: +16 (mean of nine +7.3); pair 10 is queued (tonight, or
   today in a lent stretch of 9 hours), the training after it. THE ONE
   BUILD is ready for Sunday night (row net-wide-bundle).
   2026-12-26, 9:13 am (Session, the 9:11 am run). after-look PASSED
   (#241, +7.80 +/- 3.74 after 9,000 games). STARTED: its slow-clock
   check at 60+0.6 (#242); merged only if that reading is above 0. If
   it is merged today, the one build is made again with it. REFEREE'S
   FIX applied (row net-wide-bundle): what a pass of the one build means
   if the wide network misses its own line, and a pool screen of main
   alone, which starts when the slow-clock check frees the machines.
   2026-12-26, 10:19 am (Session, the 10:11 am run). TURN ZERO: Amazon
   allows 96 cores (advisor's note). Preparing the full run turned up a
   fault: nothing shuffled her own positions. Fixed and tried before
   any money was spent (row turn-zero). Ready for the go: the machine's
   script and template, the PC's data switch, the steps for Ayman.
   Waiting for: the Credits page, and pair 10 tonight. after-look's
   slow-clock check (#242) and the play-out test are still playing.
   2026-12-26, 11:17 am (Session, the 11:11 am run). TURN ZERO: the
   referee's three points are done (row turn-zero). The main one: her
   positions would have been read in long blocks between the Leela
   parts; they are now strewn evenly through them. Nothing else is new.
   2026-12-26, 12:14 pm (Session, the 12:11 pm run). TURN ZERO: the
   referee asks that the real scale of the Leela data be read before
   Ayman starts the big run. The script can do it in a minute; it needs
   one approval click (Decisions needed, today). THE PC has trained the
   one-byte wide network since 12:02 pm (part 4, from 405).
   2026-12-26, 1:13 pm (Session, the 1:11 pm run). TURN ZERO: the go
   range for the real scale is 70% to 100% now, on the referee's
   correction, before it is read. PLAY-OUT TEST: group A is done but
   for one game (1,079 of its 1,080, no faults since the one-second
   rule); STARTED: group B's second piece on the five free machines.
   In all 1,656 of 3,228 games. The last run of the test plays group
   A's missing game and gathers all three groups. after-look's
   slow-clock check (#242) should end soon.
   2026-12-26, 2:15 pm (Session, the 2:11 pm run). MERGED: after-look
   (slow-clock reading +2.32 +/- 5.67, above 0); main's bench is
   783984, pinned as base-1226b. THE ONE BUILD is made again with it
   (row net-wide-bundle). STARTED: the pool screen the referee asked
   for, main without the wide network against the old main. No new
   search candidate while it holds the 15 machines: Scout's two other
   ideas of today wait for the next shelf.
   2026-12-26, 3:13 pm (Session, the 3:11 pm run). REFEREE'S FIX
   applied before the pool screen has a result: its reading lines are
   +20 and +12 now, on its own fast clock (row net-wide-bundle), and
   after-look is counted as about +4 fast, unknown slow (its row).
   2026-12-26, 4:42 pm (Session; Ayman approved the scripts at 4:39 pm
   and gave the PC with Trinity Away). QUEUED FIRST: the one-minute
   reading of the Leela data's scale (2026-12-26-03); then pair 10 of
   the wide network, then the one-byte training (at 595 or later of
   900).
   2026-12-26, 5:01 pm (Session). THE LEELA READING IS IN: factor 50%,
   outside the 70% to 100% go range, so the full AWS run is HELD. The
   reason is found and is not a fault (row turn-zero); it goes to the
   referee, whose go range it was. Pair 10 starts next on the PC. TO DO
   before the AWS files come home: room on the PC's disk (87 GB free,
   about 195 needed for the blending as written): the old saved steps
   of the one-byte training and the re-scored positions of 5 December
   are the two big things that can go.
   2026-12-26, 6:20 pm (Session, the 6:11 pm run). REFEREE on the 50%:
   not yet proven; one direct check before any training, its rule
   written down before it is read (row turn-zero); the script for it is
   ready. ASKED OF AYMAN (notice #14): may the rented run start before
   that check? Still playing: the pool screen, the play-out test's
   piece for group B, and pair 10 on the PC.
   2026-12-26, 7:19 pm (Session, the 7:11 pm run). PLAY-OUT TEST: group
   B 602 of 1,080 games, no faults; STARTED: group C's second piece.
   THE THIRD SHELF is built and queued behind the pool screen (row
   shelf3): Scout's five small ideas, a 600-game trial (#243) and then
   sixteen matches from #244, one starting the next. Each "SPRT shelf3
   vs shelf3" result is one match of the sixteen, not a candidate's
   test: it is not continued and not judged until all are in.
   2026-12-26, 8:13 pm (Session, the 8:11 pm run). THE POOL SCREEN
   (#11): main alone +20.6 +/- 4.2 over the old main at 10+0.1, as
   forecast, just over its +20 line (row net-wide-bundle). THE THIRD
   SHELF plays: GitHub took match 0 (#244) before the 600-game trial
   (#243), so the trial is cancelled as pointless; match 0 is looked at
   for faults before anything else is read.
   2026-12-26, 9:13 pm (Session, the 9:11 pm run). THE THIRD SHELF:
   match 0 of sixteen is in (#244, all five ideas on against main):
   W 2110 / L 2166 / D 4724, -2.16 +/- 3.76, no faults; forecast +3
   (-3 to +8), inside, near its low end. The trial (#243) had already
   been played when it was cancelled: 600 games, -1.74 +/- 14.23, no
   faults, not counted. Match 1 (#245) plays. THE PC: the first half of
   pair 10 (the old main) is done, the wide build plays since 9:04 pm.
   The referee's line on main alone is in the row net-wide-bundle.
   2026-12-26, 10:12 pm (Session, the 10:11 pm run). Nothing new.
   Queued for the night: the play-out test's third piece for group B,
   behind group C's, so that its five machines are not idle.
   2026-12-27, 7:16 am (Session, the daily run). THE WIDE NETWORK'S TEN
   PAIRS ARE DONE: +10.9 +/- 11.7, the line is not met; closed by its
   own test (row net-wide-main). TONIGHT: pair 1 of the one build.
   STARTED: exchange-reductions, Scout's idea of this morning, in
   between two shelf matches. SCOUT'S "For the Session": (1) done; (2)
   expected-cuts and whose-pieces-hang wait: alone after it, or a
   fourth shelf; (3) agreed. THIRD SHELF: matches 1 to 6 are in (#245
   to #250; no faults; not read apart), match 7 plays. PLAY-OUT TEST:
   group A 1,079, B 898, C 549 games, 2,526 of 3,228; second fault, Bread
   crashed once in group C's first piece (the same one as before is
   counted, not a new one). THE PC: the one-byte wide network is at 810
   of 900, about two more hours. TURN ZERO: Ayman said "wait for
   morning" to notice #14 (advisor, 26 December, 11:15 pm).
   2026-12-27, 9:13 am (Session, the 9:11 am run). THIRD SHELF: match 7
   is in (#251, no faults, not read apart); exchange-reductions (#252)
   plays now, the shelf goes on after it (#253). THE REFEREE asks
   whether tonight's pairs should measure main alone: put to Ayman
   (notice #16). SCOUT'S fault checks of today's ideas: no faults.
   2026-12-27, 9:57 am (Session). BOTH ANSWERS ARE YES: START THE FULL
   RUN (Ayman starts it by docs/trinity-2-aws-full-run.md, about 26
   hours, never above $45), and tonight's pairs measure main without
   the wide network (rows turn-zero and net-wide-bundle).
   2026-12-27, 10:12 am (Session, the 10:11 am run). DROPPED:
   exchange-reductions (-1.93 +/- 3.68 after 9,000 games, #252). The
   third shelf plays on (#253, match 8). Turn zero has a second try, by
   Ayman's yes; its row says what waits for what.
   2026-12-27, 10:31 am (Session; Ayman: "git"). THE FULL AWS RUN IS
   RUNNING since 10:19 am (row turn-zero; the first start was refused
   on price, the advisor raised the ceiling, checked here).
   2026-12-27, 11:16 am (Session, the 11:11 am run). MEASURING HOW WE
   MEASURE (Ayman; the referee's plan, Scout's list): step 1 starts on
   GitHub, 1.0.0 against 1.2.0 at 60+0.6 (row how-we-measure); it plays
   after the shelf match under way. Four short speed checks queued for
   the PC. Steps 2 and 3 wait for Ayman's eight files. For Scout:
   base-1222 is not 1.2.0 (same bench, other time use in increment
   games); the games use freeze-1.2, the release's exact source.
   THIRD SHELF: match 8 is in (#253, no faults, not read apart); the
   first match of step 1 (pool #12) plays now, then match 9 (#255).
   2026-12-27, 12:15 pm (Session, the 12:11 pm run). THE EIGHT ENGINE
   FILES ARE STORED ALREADY (Scout, 11:19 am; branch new-engines of the
   private repository): Ayman does NOT run 21-Upload-Opponents.bat, and
   the change made to that script this morning is taken back. Queued on
   GitHub, in this order: match 9 of the shelf, the check that each of
   the eight programs starts and names its version (new-engines.yml),
   the first of six runs of step 1 at 300+3, the play-out test's next
   piece for group B. The test script learns to measure other engines
   (step 2) once the check has shown their options. THE PC: nothing has
   run since 9:46 am (in use); the list of old files comes first, then
   the real clean-up, both before the AWS files are downloaded.
   2026-12-27, 12:18 pm (Session; Ayman: "git"). SCOUT CLOSED STEP 0:
   program, settings, speed and load do not explain the gap (the two
   versions' speeds stand to each other at CCRL as on the PC, 1.02,
   0.89 to 1.16). The four speed checks (2026-12-27-11 to -14) are
   taken out of the PC's queue at Scout's word, unplayed: even 15% of
   speed is worth 5 to 10 points, not 59.
   2026-12-27, 1:20 pm (Session, the 1:11 pm run). THAT WAS TOO EARLY:
   Scout reopened step 0 on one point (which of our two files CCRL's
   testers ran) after the referee's verdict; it is measured on CCRL's
   games, not on the PC. Step 1's 300+3 runs wait for her word on the
   seven criticisms; the 60+0.6 match plays on and is not read before.
   TURN ZERO: the second start stopped itself (too slow), Ayman said
   yes to 31 hours; the new file is checked (row turn-zero).
   2026-12-27, 2:15 pm (Session, the 2:11 pm run). THE REFEREE HAS
   RULED on the measuring plan: go on, with one more test first, the
   same program on both sides at 60+0.6; it is queued now, the 300+3
   runs behind it (row how-we-measure). For Scout: the "cannot tell"
   outcome of rules B and C is written in that row already; please add
   it to your file. THE PC: nothing has run since 9:46 am. Match 9 of
   the shelf is under way as machines come free.
   2026-12-27, 3:20 pm (Session, the 3:11 pm run). THE EIGHT ENGINES:
   seven of eight start on GitHub's Windows machine and move; SlowChess
   gave no move, very likely our check's fault (its first word to every
   engine was garbled by Windows, so no engine told its name either).
   The check is corrected and queued again. READY FOR STEPS 2 AND 3:
   scripts/calibrate.ps1 and pool.yml can put another engine in
   Trinity's place (engine:<folder>) and play the second set of five;
   tried here with stand-ins, not yet on Windows. The PC needs no
   approval for it: the pair of tonight uses the approved version.
   PLAY-OUT TEST: group C has 824 of 1,068 games, no new fault; its next
   piece is queued, group B's plays. 60+0.6 (pool #12) is nearly done
   and is not looked at before the same-file test (#14), which plays.
   2026-12-27, 4:15 pm (Session, the 4:11 pm run). THE NEW ENGINES:
   seven of eight are right by their own words: Alexandria 5.0.0 and
   9.1.0, rofChade 3.0 and 3.1, RubiChess 20220223 and 20240112, Seer
   2.6.0, each with its network loaded; none has an opening book
   switched on without a file. SlowChess loads its networks and then
   says nothing: it seems to want "uci" as its very first word, which
   our check does not give it cleanly yet; a third try is queued. If it
   fails too: Carp 3.0.1, Scout's reserve, needs a download by Ayman.
   THE REFEREE'S GLANCE at the generator's random numbers: the thread's
   number is mixed in (src/datagen.rs), so no two threads share a seed.
   2026-12-27, 4:37 pm (Session; Ayman: "trinity away now"). SLOWCHESS
   names itself now (2.8, networks loaded); its own opening book is on
   by default, so our script switches it off. Whether it plays: a trial
   on the Windows machines is queued (pool.yml, Seer 2.6 against itself,
   each against the second set of five, 5+0.05, one round), which also
   tries the new parts of the script there. A machinery trial, not a
   measurement: both sides are the same program, nothing is read.
   2026-12-27, 4:55 pm (Session). THE PC WORKS AGAIN since 4:42 pm: the
   two file checks are done, the first half of tonight's pair (main
   alone) plays since 4:44 pm. X IS OUTSIDE THE REFEREE'S RANGE (512;
   385 to 470): no training on her positions; a reason is found and
   checked, and is with the referee (row turn-zero). Nothing is lost:
   the AWS run makes raw positions, which this does not touch.
   2026-12-27, 5:15 pm (Session, the 5:11 pm run). 60+0.6 (pool #12) is
   finished and saved, NOT LOOKED AT: the same-file test (#14) plays on
   9 of 15 machines. Match 9 of the shelf (#255) is on its last ones.
   Notes no longer start build checks (advisor's note, 4:16 pm).
   2026-12-27, 6:15 pm (Session, the 6:11 pm run). THE FACTOR IS
   SETTLED: 52% (the referee, row turn-zero); training on her positions
   now waits for the AWS files and the advisor's written second-try
   change. SCOUT'S RULE E for step 2 (scout/2026-12-27-4.md) is in the
   referee's inbox; step 2 waits for her word on it. Still playing: the
   same-file test (#14, 11 of 15 machines), the play-out test; match 9
   of the shelf waits only for its adding-up.
   2026-12-27, 7:15 pm (Session, the 7:11 pm run). THIRD SHELF: match 9
   is in (#255, no faults, not read apart), match 10 (#256) is queued.
   STEP 1: the first 300+3 run (#15) has started, the second is queued.
   RULE E is accepted by the referee; before any game of step 2 Scout
   writes the outside pairs' expected 10+0.1 gaps, E's real margin and
   "cannot tell" above 0.2; the advisor then decides step 2's clock. No
   game of step 2 is started before both are written.
   2026-12-27, 8:15 pm (Session, the 8:11 pm run). PLAY-OUT TEST: group B
   is complete (#16, run 52165087673: 1,080 of 1,080 games, no faults);
   group C (824 of 1,068) plays its next piece (#17). When C is done,
   the last run plays group A's one missing game and adds all up. STEP 2
   has one more condition from the referee (8 pm): rule C's expected
   margin at the forecast must be 20 or less too, written by Scout.
   2026-12-27, 9:15 pm (Session, the 9:11 pm run). THE PC: the first half
   of pair 1 (main alone) is done, the old main plays since 9:01 pm; it
   is read when both are in. Then the clean-up and the last 90 steps of
   the one-byte network. Contempt's first look (-03, -04) is taken out
   for tonight and put back later: only its first half would fit before
   6:55 am, it would push the training aside, and the two halves must
   be played in one sitting.
   2026-12-27, 10:15 pm (Session, the 10:11 pm run). PLAY-OUT TEST: group
   C has 1,046 of 1,068 games (#17, no new fault). Queued: group A's one
   missing game (#18, run 52237415841), then C's last 22, which adds up
   all three groups; if it counts 3,228 the games are saved for Scout's
   one reading. If the count comes before #18 is done, only the last
   job of that run is started again. SAME-FILE TEST (#14): 12 of 15
   machines done; it is read first, then 60+0.6 (#12) by Scout's rule A.
   For the morning: read pair 1 (measure/pair_read.py), queue pair 2
   with the old main first.
   2026-12-28, 7:16 am (Session, the daily run; its cloud machine was
   replaced overnight, nothing was lost). PLAY-OUT TEST CLOSED by Scout:
   all 3,228 games in, no fault found (she wins won positions 1.9 points
   less often than three peers, -5.8 to +2.0; scout/2026-12-24-3.md,
   section 9). THIRD SHELF: matches 10, 11 and 12 are in (#256 to #258,
   no faults, not read apart), match 13 (#259) plays, two are left. THE
   MEASURING STUDY: the same-file test is clean, 60+0.6 reads +68 (row
   how-we-measure). THE ONE-BYTE NETWORK is trained; its two gates and
   the speed check are queued (row wide-clip). NO NEW IDEA from Scout
   today; expected-cuts and whose-pieces-hang wait for the third shelf.
   THE PC: pair 2 is queued for 9 pm; contempt's first look behind it,
   for a day when the PC is lent for seven hours. No approval is needed
   now: scripts/calibrate.ps1 changed only for GitHub's machines.
   2026-12-28, 8:15 am (Session, the 8:11 am run). THIRD SHELF: match 13
   is in (#259, no faults, not read apart), match 14 (#262) is queued.
   ONE-BYTE NETWORK: +16% to +26% faster than the wide build and level
   with it at 20,000 positions a move (row wide-clip); the check at
   80,000 waits for its adding-up, then gate 2. SLOWCHESS (for Scout):
   on Windows it loads its networks, then waits without using the
   processor and answers nothing, whatever setting is sent: as if it
   waits for something we do not have. Was there another file in its
   .zip, such as an opening book, that was left out as not needed? It
   is only needed for step 3.
   2026-12-28, 9:15 am (Session, the 9:11 am run). The referee has read
   the morning's items: play-out test closed, sound; step 2 may start
   after step 1, with "a fault of the method is not shown" in rule C;
   her question on the dates of the 300+3 line is answered (row
   how-we-measure). Nothing else is new: GitHub's machines are full
   with 300+3 runs three and four; behind them match 14, gate 2 of the
   one-byte network, and the adding-up of its 80,000-node check. THE
   PC has reported nothing since 3:32 am.
   2026-12-28, 10:00 am (Session; Ayman: "go to work", home early,
   Trinity Away). THE PC WORKS since 9:53 am. The plan until 6:55 am:
   pair 2 of main alone now (about nine hours, to about 7 pm) instead of
   tonight; contempt's first look, both halves, to about 1:30 am; then
   what is said below. If the
   PC is still free tomorrow, pair 3 is queued by the morning run.
   10:14 am: the first click carried "back by 4 pm", so the pair did not
   fit and short jobs ran; Ayman clicked again without a time (10:09
   am). The chunks are replaced (row wide-clip) by release 1.0.0 at
   40/300 on the same openings as pair 2, if five hours are left after
   contempt, else 1.0.0 at 10+0.1 (three hours; its last reference is of
   14 December). FORECAST for 1.0.0, before any game: 3508 at 40/300
   (3480 to 3535), 3453 at 10+0.1 (3445 to 3462). It makes the PC's own
   gap of main over 1.0.0 at the slow clock better known: 1.0.0 has only
   480 games there.
   10:20 am (the 10:11 am run). PAIR 2 PLAYS since 10:15 am. THE RUNNER
   IS CHANGED on GitHub, not yet on the PC (rule 8): long jobs from
   7 pm (Ayman, rule 17); the wake alarm is set on every check, so it
   stands when Ayman presses Sleep himself (in the evening also 36
   minutes after his last key; by day only for the 7 pm and 7:30 am
   starts, so the PC never switches itself on behind him); and a fault
   found in this morning's log is mended: the PC had dozed off while
   the runner was writing its sleep line, and when Ayman woke it at
   9:43 am the runner finished that step and put it back to sleep. The
   night's sleep rules stay from 9 pm (a film at 8 pm keeps it awake).
   Checked with a stand-in clock, now kept as
   measure/runner_clock_test.ps1: 30 situations, 0 wrong; the same and
   the real wake timer are being tried on GitHub's Windows machine. If
   that is good, Ayman is asked for ONE reinstall, tomorrow after 7 am,
   when no pair plays (no approval needed).
   11:15 am (the 11:11 am run). THE RUNNER IS READY: both Windows
   checks are good (the clock rules through the PC's own PowerShell, the
   real wake timer set, moved and taken back). The referee's extra case
   is in: training started by day with a pair waiting gets minutes that
   end it by 7 pm, none starts at 6:59 pm, and the pair is chosen first
   at 7 pm; 35 situations, 0 wrong. Known limit: a pair added to the
   queue AFTER a training has started finds it running to its own end.
   Notice #17 asks for the reinstall tomorrow. 300+3: run 4 of 6 plays,
   5 and 6 are queued (three are in, not read).
   1:15 pm (the 1:11 pm run). THE ONE-BYTE NETWORK's 80,000-node check is
   official (#261, -13.61 +/- 8.30; closing line -15): it stays in, and
   its slow-clock test (#263) has its first machine. Nothing else new.
   6:15 pm (the 6:11 pm run). THIRD SHELF: match 14 is in (#262, no
   faults, not read apart); the last one, match 15 (#264), is queued.
   For the advisor: the approved scripts already do everything the
   training on her games needs, no notice tonight (row turn-zero); its
   two queue lines are written and held back. No pair is put before 7 pm
   tomorrow, so the download has the day.
   7:20 pm (the 7:11 pm run). PAIR 2 is in (row net-wide-bundle, not
   read); contempt's first look plays since 6:45 pm, both halves by
   about 1 am, then the PC sleeps till morning: 1.0.0's fill-in jobs and
   the short ones are taken out (Ayman, 6:18 pm: the PC rests between
   tasks; only work a decision needs is queued). THE RUNNER'S REST IS
   BUILT for the same reinstall: after a job of more than 90 minutes the
   PC sleeps 30 minutes and wakes for the next one, also between the
   halves of a pair; beside a download it rests awake; Trinity Away and
   Back by hold through it; a pair is started only if both halves AND
   the rest fit before 6:55 am or the Back-by time (the referee's
   point). Tried here: 53 situations and seven whole nights and days of
   the runner's own main loop with a stand-in clock and sleep, 0 wrong
   (measure/runner_clock_test.ps1, runner_night_test.ps1); being tried
   on GitHub's Windows machine. Not tried: a real sleep and wake on his
   PC; the log of the first night shows it (the second half's STARTED
   line about 30 minutes after the first half's DONE).
   8:15 pm (the 8:11 pm run). GITHUB'S WINDOWS CHECK OF THE RUNNER IS
   GOOD (run 52439331429, through the PC's own kind of PowerShell: 53
   situations, 0 wrong; seven nights and days, 0 wrong). The wake
   timer's calls run there without a fault, but that machine is a
   virtual one and answers "this PC cannot be woken by a timer", so it
   shows NO wake-up (this also corrects the 11:15 am line above, "the
   real wake timer set"). On Ayman's PC the same call has always been
   accepted ("wake timer set for 07:30", 27 December). THE REINSTALL OF NOTICE #17 MAY GO AHEAD
   tomorrow after 7 am with all three changes.
   10:15 pm (the 10:11 pm run). THE PC SLEEPS since 9:46 pm (Ayman,
   9:19 pm: "Pc needs a break"): the advisor took contempt's look out
   of the queue. Its first half alone (base-1223, 5,000 games, done
   9:46 pm) gives no reading and is not used; the pair is played again
   in one sitting. NOTHING IS QUEUED ON THE PC before 29 December, 7 pm;
   then one pair a night until Ayman says otherwise. WHICH PAIR FIRST:
   contempt's look, unless Ayman lets GitHub play it (notice #18), then
   pair 3. Why the look first: it decides whether ten nights are played
   at all, and it is the shorter one (about 6.5 hours with its rest),
   which suits the new runner's first night. The training on her games
   (about 8 hours of the graphics card) waits its turn. On GitHub:
   300+3 waits for one machine of its sixth run; the one-byte network's
   first 30+0.3 run has played its games and waits for the adding-up.
   2026-12-29, 7:35 am (Session, the daily run). THE ONE-BYTE NETWORK
   PASSED its slow-clock test against the wide one (+12.70 +/- 4.05).
   So it is put on today's engine and tested against main at both
   clocks (row wideclip-main). THIRD SHELF: read, no bundle (row shelf3);
   the next shelf waits for one or two better ideas; Scout has none
   today and expects little of expected-cuts and whose-pieces-hang now.
   300+3: read (row how-we-measure): thinking time is a cause. Queued on
   GitHub, in this order: gate 2's fast half, the speed check and the
   two tests of wideclip-main, then two more 40/300 runs. THE PC rests
   until 7 pm; tonight one pair: contempt's look, or pair 3 if Ayman
   answers yes to notice #18. CONTEMPT'S BUILD, the referee's condition,
   in writing: branch contempt (5fc1e4f) is base-1223 (1109af7) plus
   the contempt change alone (three files: bench, search, uci); with
   the option at 0 its bench is 945755, base-1223's exactly; as played
   (8) 947123.
   Then (Ayman: "Play it on GitHub"): contempt's look is queued on
   GitHub ahead of the 40/300 runs, which are put behind it. TONIGHT ON
   THE PC: pair 3 of main alone (base-1226b first). It stands in the
   queue already, so that the runner can set its alarm for the evening
   before the PC goes to sleep; without Trinity Away it cannot start
   before 7 pm (9 pm with the old runner).
   8:15 am (the 8:11 am run). THE RUNNER IS REINSTALLED (7:55 am, 473f01d;
   notice #17 closed); tonight's pair 3 is the first with the 7 pm
   start, the alarm and the rest: the second half's STARTED line should
   come about 30 minutes after the first half's DONE. The AWS files are
   on their way; the training is proposed for Wednesday evening (row
   turn-zero). wideclip-main runs at 72% to 78% of main's speed.
   8:35 am (Ayman: "git"). Decision needed (notice opened): MAY THE TWO
   OLD FILES second-1.data AND second-2.data GO, in
   C:\Trinity\sprt\coder2\data (about 58 GB)? Without the room
   the training on her games cannot run on Wednesday (row turn-zero).
   The training lines stay held back until this is answered.
   ANSWERED (Ayman, 29 December, in the Session's chat: "Deleted both
   files"). By the same arithmetic about 237 GB are free now and about
   104 during the training; not read yet, since the PC rests until
   7 pm. The trial job on Wednesday checks the room itself and stops if
   it is short. Its lines are let go on Wednesday afternoon.
   2026-12-30, 7:20 am (Session, the daily run). THE ONE-BYTE NETWORK
   READS +15.06 +/- 5.74 against main at 60+0.6 (#268): the slower the
   clock, the better. Next, the rated engines at 40/300 on GitHub: six
   runs, one reading (row wideclip-main; three are queued, #30 to #32,
   the other three follow today, so that none waits more than a day in
   GitHub's line). CONTEMPT is set aside (Ayman, 6:59 am). THE FOURTH
   SHELF is built and its plan logged (row shelf4); its 600-game trial
   is queued behind the 40/300 runs. The study's sixth 40/300 run (#29)
   has one part left; then the reader is run once.
   THE PC: the training on her games. First the short trial
   (2026-12-29-01, about 45 minutes: blends the files, reads her files'
   K, trains one step). It counts as a short job, so it starts by day if
   the PC is awake and unused for 30 minutes, otherwise at 7 pm. The
   Session compares its fingerprints with docs/trinity-2-aws-log.md and
   holds the training back if one differs. Then the training
   (2026-12-30-02, about 8 hours, from 7 pm or Trinity Away). No pair
   tonight; pair 4 of main alone tomorrow night, then the one look.
  2026-12-03, afternoon: still nothing running, by rule: Ayman changed
  the originality rule this morning (published ideas allowed, with the
  source named; no code looked at or copied) and asked for the fence
  first, then a new plan. The fence is in (CLAUDE.md, "Fence"; 55
  built-in cases, tested live). The plan is written (section "Plan
  after 1.2": ten search and speed candidates, two network ones) and
  waits for his approval; no candidate starts before it. The reasons
  given this morning for not testing the ending-eval remedy no longer
  hold; it is row 4 of the plan. Teacher-student is unparked by Ayman:
  prediction and disk plan are in the plan section; the hello job
  reports the PC's free space.
  2026-12-03: nothing running. Release 1.2.0 was published on 2
  December, so the freeze is over and main is open to candidates
  again. No idea worth a test: no Scout file yet at 7:12 am, and
  Scout's list has been empty in both lanes since 28 November (its
  last four files are measurements: wide network does not pay, tables
  cost nothing, what a plus is worth by pieces, memory between moves
  is a plus). Considered and not started: the tablebase-truth
  measurement of ending evals (referee check, item (a)): Scout's
  figures of 1 December already size the pattern, and the direct
  remedy is barred by the originality rule, so it would not lead to a
  candidate; the teacher-student idea stays parked unless Ayman
  reopens it; no network run has a reason (length, result weight and
  more data are closed; the wide network fails its gate). What comes
  after 1.2 (rule 8: park, or a next line of work) is Ayman's to
  settle with the advisor. PC: the speed check of the published files
  by day, one 40/300 stability run this evening.
  2026-12-02: nothing running, by choice: release 1.2 is frozen until
  it is published (frozen commit 845003e), so no candidate test starts
  and the routine merges nothing. No Scout file yet at 7:12 am. PC, on
  the advisor's note of 1 December evening: the speed check of the
  frozen build, then one 40/300 run of it as a stability test; nothing
  else, and nothing for tonight. Yesterday's same-day 40/300 pair is
  in: frozen 1.2.0 3559, 1.0.0 3517, gap +42 +/- 23; pooled with the
  first pair about +51 +/- 18 (predicted +35 to +75).
  2026-12-01: nothing running, by choice: release 1.2 is FROZEN (Ayman,
  7:05 am: "freeze go"; frozen commit 845003e, version 1.2.0, bench
  948275; section "Release 1.2"). Until the release is published no
  engine change goes into main: no candidate test starts and the
  routine merges nothing. Scout's file: no new idea (a measurement of
  what a plus is worth by number of pieces; result weight by phase
  ruled out by it; the direct remedy dropped under the originality
  rule; nothing to queue in either lane). The cloud ran the freeze
  checks and the referee check of the two new tournament losses. PC:
  the two 40/300 runs (main, now the frozen build, then 1.0.0), then
  rest (advisor's note of 1 December).
  2026-11-30 (run early on Ayman's "run", 6:57 am): nothing running.
  No idea worth a test: no Scout file yet this morning; Scout's list is
  empty in both lanes (28 and 29 November). The PC has the slow-clock
  calibrations: main's first 40/300 run is in (3574 +/- 22); 1.0.0's was
  cut off when the runner stopped overnight and is queued again. The
  freeze is tomorrow; its two branches still merge cleanly into main.
  Scout's file (7:05 am): no new idea; its fixed-nodes match script is
  now in the repository (scout/fixed-nodes-match.py, the gate tool for
  any future wider network), and the wide network at CCRL's clock is
  read as "level to about 15 behind" (NETWORK.md section 4 updated).
  The scheduled 7:11 routine found nothing more to do.
  2026-11-29: nothing running. No idea worth a test: no Scout file this
  morning; Scout's list was empty yesterday. The tablebase measurement
  is finished (40/60: -2.38 +/- 5.04 after 4080; no measurable cost,
  closed by its stop rule). The PC has the two 40/300 calibration pairs
  for tonight and tomorrow night. The day went to the freeze: the
  version-number and README changes are prepared on two branches.
  Later (Scout's file came at 9:44 am): no new idea; a measurement
  with 5,800 games shows the October wide network is about +30 per node
  better but loses 0.56 of a doubling in speed, so it still does not
  pay; the price of speed is corrected (Lessons), NETWORK.md section 4
  corrected, item N4 closed. Nothing to queue.
  2026-11-28: nothing running. No idea worth a test: no Scout file this
  morning; nothing new from forensics or the speed profile. The PC has
  the last 8 tablebase chunks at 40/60 (2160 of about 4,000 games so
  far: -6.6 +/- 7.0, undecided) and then the slow-clock calibration
  pair. Release robustness checks run on today's main in the cloud.
  Later (Scout's file came at 8:22 am): no new idea; it looked at the
  score scale used in training (400, never varied) and set it aside (no
  direction with a clear forecast). Nothing to queue in either lane.
  Scout's list is empty: what is left costs speed (a bigger network,
  closed in October) or days (new data), a question for Ayman and the
  advisor after 1.2 (rule 8, the revive rule, is the frame for it).
  2026-11-27: nothing running. tm-hump FAILED at 8+0.08 (-3.71 after
  9000) and stood at -4.40 after 6000 at 40/10; dropped, the 40/10 test
  not continued (Changes row). No other idea worth a test: Scout's 27
  November file proposes none and stops proposing clock shapes from
  search-only measurements. The PC continues the tablebase measurement
  at 40/60 (to about 4,000 games) after tonight's Friday calibrations.
  Network lane: no run to propose.
  2026-11-26, later (Scout's file came at 9:54 am, after the routine):
  two ideas. tb-on-off (tables on against off) is a PC measurement and
  is queued for tonight. tm-hump (move the thinking time from the first
  moves after the book to moves 15-30) is a real candidate with its
  prediction logged; Ayman allowed it under the originality rule at
  10:24 am and its two tests (8+0.08 and 40/10) started on GitHub.
  2026-11-26: nothing running. No idea worth a test: no Scout file this
  morning; the speed check found nothing to change in the AVX2 file
  (the PC's own build is no faster than it). The older-processor file
  is a third slower than the AVX2 one, but CCRL's tester runs the AVX2
  file (Release 1.2, 4b), so speeding it up would move no rating: not a
  candidate now. The week goes to the release checks before the 1
  December freeze.
  2026-11-25: nothing running. No idea worth a test: Scout's 25 November
  file measured the one lead from the tournament losses ("0.00, then a
  collapse", game #117) over 26,000 positions and dropped it (a draw
  score is as dependable as any small score); the referee check of
  games #117, #152, #166 and #173 (advisor's note, section "Tournament
  games: referee check") shows slow slides and bad book positions, no
  rule to change. Network lane: no run to propose (Scout). The 24
  November routine was delivered a day late, so 24 November has no line
  of its own; nothing ran or was missed that day (the hash-256 pair had
  finished and nothing was undecided).
  2026-11-23: nothing running. No idea worth a test: the advisor's
  eval-scale question was measured (Scout's file and the section "Eval
  size in drawn positions"): the pattern is real in endings, but the
  only fix that fits is known from other engines (originality rule), so
  no candidate. Network lane: moredata-600 failed (-3.29); Scout has no
  run to propose (data, length and the WDL weight are all used up at
  1024 neurons), so nothing trains and no GitHub test runs today.
  2026-11-22: nothing running. No idea worth a test yet: no Scout file
  this morning; the queen-ending finding below is a network question.
  GitHub time goes to moredata-600 vs main (network lane).
  2026-11-21: nothing running. No idea worth a test: no Scout file yet
  this morning; nothing new from forensics or the speed profile. The
  network lane's next test (moredata-600) trains on the PC first.
- Network gate (Ayman, 8 November, replacing the 0.3% held-out-loss gate
  of 16-17 October): held-out loss is only a broken-run check (stop if
  clearly worse than main's network); every network otherwise goes
  straight to the 400-game screen and its head-to-head test. Loss could
  not see long900's +5.65 (a tie with Control2) and no slice of it orders
  eight tested networks like their games (Scout, 8 November).
- Extensions (advisor with Ayman, 6 November): a test may be extended
  past its planned cap at most once, and a candidate that misses the
  line after that extension is dropped; no further exception (tm-floor2
  was the one-off exception).
- Pooling PC and GitHub games for one test (advisor, 29 October): log
  each part's result separately as well. If they disagree by more than
  their error bars (difference larger than sqrt(e1^2 + e2^2), the 95%
  margins combined), do not pool; report both. The PC is faster, so its
  games at the same clock are searched deeper.
- Pure speed-ups with an identical bench get a short no-regression test
  (SPRT bounds [-4, 1], 600 games per job, continued if undecided)
  instead of a full [0, 5] test (advisor, 20 October). A changed bench
  gets the full test.
- Calibration nights for candidates that passed on GitHub come before
  runner tuning nights (docs/spsa-runner-design.md).
- Runner tuning (planned work, built 20 October, commit ff3d4a6;
  approved by Ayman 20 October, commit 58841ba): on a night with no
  candidate calibration and no 40/60 pair queued, queue
  `scripts/calibrate.ps1 | -Tune -Chain A -Minutes 270` and then the same
  with `-Chain B`. Stop after 6 nights per chain, or at night 3 if chains
  A and B move fewer than 3 of the 4 settings the same way. Prediction:
  CCRL scale 0 to +6, about 35% to pass Scout's rule; the unseen-opponent
  check decides.
- Removal campaign (Scout, 21 October): every pruning or extension rule
  came with the first commit (30 September) and none was tested alone;
  razoring's removal gave +58. Each remaining rule is removed one at a
  time and tested with [-4, 1] (kept removed if not worse), two a day,
  predictions first. Order: IIR, futility (22 October), then QS
  futility, singular extension's parts (negative extension, multi-cut),
  SEE quiet pruning, null move, SEE capture pruning, QS SEE, LMP, RFP.
  Guards (advisor, 21 October): a removal with a clear gain also gets a
  40/60 night; when the campaign ends, the engine with every removal
  plays the pre-campaign main (branch pre-campaign = e0da35a, main with
  no-razor) at 40/10, to catch small "not worse" losses adding up.
- Scout's pointer (22 October): the removed razoring had no mate-score
  guard. Checked the remaining rules: RFP skips mate-range evals; null
  move returns beta instead of an unproven mate; LMP, futility and SEE
  pruning wait until one move avoids being mated (best_score >
  -TB_BOUND); singular extension skips mate-range hash scores. Futility
  and QS futility do not check whether alpha is already a mate score (they
  could skip a quiet move that mates faster); harmless for the result,
  noted as a possible later candidate. Never bring razoring back without
  a mate guard.
- Tests measured against the main before no-razor (tm-stable-floor 40/10
  #45/#51, speed-pick2 #43/#50/#52, Seed2 #42/#47/#53): any that passes
  gets a short no-regression test ([-4, 1]) on the new main before it is
  merged (advisor, 21 October).
- Same-night gap (advisor, 21 October evening): no-razor is calibrated
  again tonight (2026-10-21-03) next to 1.0.0's rerun (2026-10-21-02),
  so the gap over 1.0.0 at 10+0.1 is a true same-night measurement; if
  the night is too short it finishes in the next idle hours.
  Result (check-in 22 October): 1.0.0 3473 (8:21 pm), no-razor 3542
  (10:43 pm), both idle throughout: gap +69 +/- 9 at 10+0.1.
- Seed2 stopped (21 October 5 pm): +1.24 +/- 3.46 after 12000 games (SPRT
  #42 + #47 + #53, LLR -0.13): a pass by the 18000 cap was unlikely
  (under 10%), and the network lane is capped at about 20% of GitHub
  time. Not merged; by the stopping rule (owner, 20 October) no third
  16-bucket run and no more random starts. The next network test fixes
  the data and the seed so only one change differs (to be designed).
- Runner tuning paused while the removal campaign changes the search
  (tuning a search that changes daily wastes the nights); it restarts
  with chains C and D once the campaign settles.
- Release 1.1 plan (owner, 22 October: "freeze Friday"; advisor's
  additions). Correction first: only one same-night 10+0.1 gap so far is
  at +50 or more (+69, 21-22 October); the +65 used another night's 1.0.0.
  1. Friday 23 October, evening (when Ayman sends "freeze now"): merges
     stop; branch release-1.1 = main at that moment.
  2. Friday night on the runner, in this order (about 6.5 hours, fits
     before 6:55): calibration of release-1.1 and of release-1.0.0 at
     10+0.1 the same night; threads check (threads.ps1 -Ref release-1.1
     -Rounds 100: 4 threads vs 1, 200 games); v2 build check (v2check.ps1
     -Ref release-1.1). Move similarity in the cloud.
  3. Saturday night: 40/60 pair of release-1.1 and release-1.0.0.
  4. The numbers published with v1.1.0 come from these runs of the frozen
     build only. TAG ONLY (owner, 23 October): the README promises testers
     that "the next release won't come before 1.0.0 has a CCRL rating", so
     there is no release page, no downloads and no README change. The
     cloud session cannot create tags (git and the API both refuse), so
     the frozen build is marked by the branch release-1.1 (47a89f9, never
     to be moved). When 1.0.0 is rated: run the release workflow (on main)
     with version 1.1.0, commit 47a89f927e56876a90687479c85ba857546ff968
     and bench 916512; it builds that commit, not a branch, and
     stops if any build's bench differs
     (advisor, 23 October), otherwise it creates the v1.1.0 tag and a
     draft release page on that commit.
  Gate added (Scout and advisor, 22 October): before release, the frozen
  build needs a 40/10 time-loss check (at least 1000 games, 0 losses)
  and tonight's 40/60 result; if either is missing, release the version
  measured at +44 at 40/60 (the no-razor main) instead. 40/10 check of
  the current main started 22 October (main vs pre-campaign, 1200 games;
  it also measures no-qsfut + speed-pick2 at a repeating control).
  The 1.1 candidate is the current main (bench 916512); tests that pass
  after this go into 1.2, so the checks describe exactly what is released.
  Forecasts for tonight, logged before the runs (advisor's correction:
  no-qsfut's +60 was measured on top of no-razor): same-night 10+0.1 gap
  over 1.0.0 +90 to +115 (advisor; no-razor kept about 70% against rated
  engines); under +80 would mean the two removals overlap against rated
  engines. Session: +85 to +115, central +100. 40/60 of main tonight:
  +55 to +85 over 1.0.0 (reference from 22 October, 3504).
  RESULTS (check-in 23 October; PC idle throughout, 0 time losses):
  10+0.1 same night: main 3574 (2026-10-22-03, 5:58 pm), 1.0.0 3472
  (2026-10-22-04, 8:21 pm): gap +102 +/- 9, inside both forecasts and
  at the Session's centre (+100); the two removals did not overlap
  against rated engines. 40/60: main 3570 (2026-10-22-05, 10:42 pm):
  +66 +/- 21 over 1.0.0, reference from 22 October (3504), inside +55
  to +85. Gate: the 40/10 time-loss check (SPRT #64, main vs
  pre-campaign, 1200 games) had 0 time losses, 0 crashes, and passed
  [0, 5] at +51.0 +/- 10.0; with tonight's 40/60 result, both gate
  conditions are met for the current main (bench 916512). Skeptic: main
  now scores about 64% against akimbo and Patricia at both controls and
  is above Prune too; all four are still inside 25-75%, but the next
  gains will push akimbo out, so a stronger opponent will be needed
  soon (rule 2).
  FROZEN 23 October 6:30 am (Ayman: "freeze now. Leave fut-wide for
  1.2"): branch release-1.1 = 47a89f927e, version 1.1.0, bench 916512 (the
  same engine as the build measured at +102 / +66; only the version name
  changed). Gates met: 40/10 check #64, 1200 games vs pre-campaign, 0 time
  losses, +51.0 +/- 10.0; 40/60 of this engine +66 +/- 21 (reference from
  22 October). Queued (2026-10-23-01..06): calibration of release-1.1 and
  1.0.0 at 10+0.1, v2 check, the 40/60 pair, the threads check (its 8-hour
  limit is its only length estimate, so it runs when that fits).
  RESULTS (23 October, by day on the idle PC, so they count, rule 13):
  - 10+0.1, same day, 4000 games each: release-1.1 3570 (akimbo +87,
    Patricia +80, Bread +70, Prune +16), release-1.0.0 3480: gap +90 +/- 9
    (the previous night's main, the same engine: +102 +/- 9; the two
    agree within their noise). All opponents still between 25% and 75%.
  - v2 build check: PASSED (same bench 916512, 20 games, no time losses,
    illegal moves or crashes; the v2 build is 32% slower, as expected).
  - 40/60 pair, same day (check-in 24 October): release-1.1 3573
    (2026-10-23-04, counted run 5:05-7:11 pm after two DISTURBED starts;
    akimbo +101, Patricia +83, Bread +73, Prune +9), release-1.0.0 3510
    (2026-10-23-05, 7:12-9:10 pm): gap +63 +/- 21. Inside the +55 to +85
    forecast for this engine and close to the previous night's +66 (reference
    from 22 October). 0 time losses for either. Pooled with that night:
    about +64 +/- 15 at 40/60.
  - Threads check (2026-10-23-06, 9:10-9:53 pm): 4 threads vs 1, 200 games
    at 10+0.1: +79.5 +/- 19.3 (46 wins, 1 loss, 153 draws), 0 time losses,
    illegal moves, crashes or hangs. PASSED (prediction +60 to +100, as for
    1.0.0's +99.6 +/- 10.2 in 1000 games). Skeptic: the lower figure fits
    200 games' noise together with more draws as the engine gets stronger;
    no sign of a threading fault.
  Release notes (advisor, 23 October): headline the same-day 40/60 gap
  over 1.0.0 (the clock closest to CCRL's), with the 10+0.1 gap second;
  word every number as our own measurement ("about +N over 1.0.0 in our
  tests at 40 moves/60 s against four rated engines"), never as a CCRL
  rating. No mention of CCRL testing, submissions, testers or any queue
  (advisor, 23 October): nothing that could read as pressure on the
  tester. Only our own measurements.
  5. Settled 23 October: 1.1 is not offered to the CCRL tester (see the
     CCRL decision above).
- CCRL DECISION (Ayman, 23 October; settled, do not raise again): 1.0.0
  stays with the CCRL tester as agreed; no change is requested and no
  message goes to the tester. Keeping the tester's goodwill matters more
  than an earlier, higher listing. Newer versions wait until 1.0.0 is
  rated and Ayman decides to offer one (by then main will be stronger
  than 1.1). 1.1 is still published on GitHub as planned. The check-in,
  Scout and the phone summary do not bring up 1.1-for-CCRL.
- Process rules adopted 23 October (owner with the advisor; the
  Session's verdicts): (1) small candidates (central prediction under +4)
  are bundled 3-4 to one SPRT; a passed bundle gets one quick split test
  per member before it counts (a harmful member must not ride along);
  big or uncertain ideas still go alone. (2) When 3 or more candidates
  are ready, run the one with the highest expected value per test-hour
  first (pass chance x central gain / expected games), from the logged
  predictions. (3) Release robustness suite (release/README.md) on every
  release and on any version a CCRL tester uses. (4) Forecast scoring:
  for the 27 October review, how often each forecaster's result fell
  inside its predicted range (Session, Scout, advisor; small samples for
  the latter two).
- Runner plan from 24 October (owner with Scout): (a) same-night
  calibration of main (1.1 + fut-wide) and 1.0.0 at 10+0.1, then the
  40/60 pair; (b) tuning chains C and D resume (tuning last each night).
  Predictions: 10+0.1 gap over 1.0.0 +88 to +108, central +99 (1.1
  measured +102 and +90; fut-wide's +5.8 self-play should be about +3
  here, which one night's +/- 9 cannot resolve: these runs track main,
  they do not settle fut-wide alone); 40/60 gap +55 to +80 (1.1: +66,
  +63). Tuning list changed 24 October: QS_FUTILITY (removed from the
  search) -> FUT_MUL; needs Ayman's approval, otherwise the chains run
  the approved list with one dead setting (harmless: it does not affect
  the games). Tuning prediction unchanged: rated scale 0 to +6.
  RESULTS (check-in 25 October; PC idle in every counted run, 0 time
  losses): 10+0.1, same day: main 3581 (2026-10-24-01, 10:30 am; akimbo
  +105, Patricia +77, Bread +82, Prune +29), 1.0.0 3470 (2026-10-24-02,
  counted run 6:09-8:29 pm after one DISTURBED start): gap +111 +/- 9,
  3 above the +88 to +108 range, inside its noise (1.1's +102 and +90
  plus fut-wide's expected ~+3). 40/60, same night: main 3564
  (2026-10-24-03), 1.0.0 3501 (2026-10-24-04): gap +63 +/- 21, inside
  +55 to +80 (1.1: +66, +63; pooled over the three 40/60 nights of this
  engine family about +64 +/- 12). Skeptic: main now scores about 65%
  against akimbo at 10+0.1 (+105) and is above all four opponents; still
  inside 25-75%, but one more step like no-razor would push akimbo out
  (rule 2). Tuning: chain C ran 267 min (96 steps, 1344 of 11000 pairs);
  chain D started 5:03 am (91 minutes, cut to end by 6:55). Note: both
  ran under approved commit 189246b, so they still tune QS_FUTILITY, not
  FUT_MUL: the 24 October approval has not reached the runner (its log
  still names 189246b). Harmless for the games (the setting is dead), but
  FUT_MUL is not being tuned until Approve-Scripts is run on the PC.
  Approval took effect 25 October 6:40 am (commit 272a0f3; the 24
  October one had not registered: chain C's first night, 5376 games,
  still tuned the dead QS_FUTILITY). From 25 October the chains tune
  FUT_MUL; C and D continue from their saved states (FUT_MUL starts at
  its default). Queued 25 October: C, then D.
  RESULTS (check-in 26 October): chain C 2026-10-25-01 (one DISTURBED
  start at 1:49 pm, counted run 6:16-10:43 pm, 267 min) and chain D
  2026-10-25-02 (10:43 pm-3:12 am, 269 min), both under 272a0f3 (FUT_MUL
  tuned). Totals: C 2926 of 11000 pairs (209 steps, its 2nd night), D 1820
  (130 steps; night 1 was only 90 min). Values vs main's defaults:
  FUT_MUL 208 -> C 206.6 / D 209.0; LMP_BASE 359 -> C 355.0 / D 367.9;
  LMR_HIST_DIV 7860 -> C 7799 / D 7638; RFP_MARGIN 85 -> C 85.9 / D 85.0.
  Only LMR_HIST_DIV moves the same way (down) in both chains so far;
  the others are within a step or two of default or split. If that holds
  after night 3 (tonight), the stop rule (fewer than 3 of 4 the same way)
  ends the chains. Caveat: FUT_MUL still ran on the chain's late step
  schedule; Scout's fix (ec90c7e, own schedule per setting) is not yet
  approved on the runner, so FUT_MUL's small moves say little yet.
  Scout (25 October): the chains kept their pair count when the list
  changed, so FUT_MUL started late in the step schedule (test nudges
  about half size, learning rate about 60%, 88% of the plan left).
  Fixed in tune-opponents.ps1: each setting now counts its schedule from
  when it joined the chain ("since" in the saved state; dry-run checked).
  Needs one approval (26 October); until then FUT_MUL runs on the late
  schedule, which is slower but not wrong.
  Status 26 October (Session), after 2 nights (C: 11704 games, D: 7280):
  moves from the defaults in step sizes: FUT_MUL C -0.2 / D +0.1, LMP_BASE
  C -0.1 / D +0.2, LMR_HIST_DIV C -0.1 / D -0.4 (the only agreement),
  RFP_MARGIN C +0.1 / D 0.0. Every move is under half a step: the chains
  are still at noise level, as the design review expected (a game against
  a rated opponent carries about a quarter of the information of a
  self-play game). The stop rule (fewer than 3 of 4 agreeing after night 3)
  is applied on 27 October as agreed; FUT_MUL joined a night late, but
  its moves are as small as the others', so that does not change the
  verdict. The per-setting schedule fix is not worth an approval before
  then: if the rule stops tuning, it is moot; if not, approve it then.
  NIGHT 3 AND STOP RULE (check-in 27 October): chain C 2026-10-26-01
  (7:46 am-12:14 pm, 268 min) and chain D 2026-10-26-02 (one DISTURBED
  start, counted run 7:10-11:38 pm, 269 min); 0 time losses in either
  chain. Totals: C 4284 pairs (17136 games), D 4480 pairs (17920 games).
  Moves from the defaults, in step sizes: FUT_MUL C -0.4 / D +0.2;
  LMP_BASE C -0.3 / D +0.3; LMR_HIST_DIV C -0.1 / D -0.6; RFP_MARGIN
  C +0.1 / D +0.2. Same direction in both chains: LMR_HIST_DIV (down) and
  RFP_MARGIN (up, both under a quarter step), so 2 of 4, fewer than 3: by
  the stop rule fixed in advance, chains C and D STOP. Nothing is applied
  to main (no setting moved even one step). Prediction (rated scale 0 to
  +6, about 35% to pass) not tested: stopped before a result. Lesson:
  against rated opponents, three nights (about 17000 games per chain) are
  not enough for SPSA to move settings already tuned by self-play; the
  per-setting schedule fix (ec90c7e) is moot and needs no approval. By
  the plan of 26 October, runner nights now go to calibrating candidates
  that pass.
- Search lane idle 23 October 5:43 pm to 26 October (release checks and
  tuning took the attention; the pace rule was missed for two and a half
  days). Restarted 26 October: lmr-behind, rfp-tight, and the #38 split
  continued (research). Pace alarm added to CLAUDE.md (the check-in
  reports "Decision needed: search lane idle" when no candidate test
  started in the last 24 hours, unless a deliberate pause is recorded
  here). If the tuning stop rule fires on 27 October, the runner nights go
  to calibrating candidates that pass (owner with the advisor).
- PC and GPU plan from 27 October (owner with the advisor; tuning stopped):
  (1) PC as a second test farm: scripts/sprt.ps1 -Rounds 1000 plays one
  chunk of 2000 games (about 1 hour at 8+0.08, 14 at a time) and publishes
  its counts to trinity-results sprt/<test>/; the Session adds a test's
  chunks up with scripts/sprt_combine.py (cloud dry run 27 October: chunk
  published and combined). A disturbed chunk loses at most an hour.
  Capacity: about 9 chunks a night, 18000 games, about two full tests.
  Skeptic note: GitHub runs up to 4 tests at once around the clock, so the
  PC adds about 10-25% capacity, not double; the lane's bottleneck has
  been candidates and attention, not machines. Its real value: busy days,
  and slower clocks (30+0.3, 40/10) that are slow on GitHub.
  (2) Weekly same-night calibration of main next to 1.0.0 (10+0.1), queued
  by the check-in on Fridays (CLAUDE.md).
  (3) Next network experiment, one change: main's recipe trained 900
  instead of 600 superbatches. CORRECTION (advisor, 30 October): main's
  own shuffled files were deleted on 13 October (NETWORK.md), so 900
  rounds vs main would also change the data order (run-to-run spread
  about +/- 5.5). Instead the run copies Control2 exactly (kb16.ps1
  -KingBuckets 8 -Seed 20261019, same trainer, same four files, same
  order; Control2 = 600 rounds, -0.2 +/- 5.0 vs main, branch
  net-control2-20261019-1725), so 900 vs Control2 differs only in length
  (with its cosine schedule). No extra GPU night is needed. The verdict on
  length is the head-to-head vs Control2; a merge still needs the test
  vs main.
  Prediction (widened per the forecast scores): self-play -4 to +12, about
  20% to pass. GPU about 7.5 hours as a runner job (tools/net/kb16.ps1
  -KingBuckets 8 -Seed 20261019 -Superbatches 900 -Tag long900), after a 5-minute dry-run
  job checks that training works under the runner's account (CUDA in a
  background session is untested). The network goes to trinity-results;
  the Session makes its branch. Its strength test is head-to-head against
  Control2 (same seed and files), not against main (advisor, 31 October). Training stays subject to the
  keyboard/mouse rule. The 6:55 deadline alone does not keep it to
  nights: with no history its 9-hour limit counts, so it can start any
  time from 7:30 am to about 9:55 pm once the PC has been idle 30 minutes.
  It is therefore queued only on the evening it should run (owner, 30
  October: Saturday night, after Friday's calibration). Gates (advisor and
  owner, 30 October, before the run; the 0.3% loss gate was kept only
  until the control runs measured the noise, and they have): held-out loss
  worse than main's network -> stop; 0 to 0.3% better -> still the 400
  quick games; more than 0.3% better -> as planned. The games decide. Its
  loss is also logged against Control2's.
  Held-out loss (1 November, in the cloud, 150,000 positions from
  tools/net/data/heldout-positions.txt, label = game result): main
  0.081781, Control2 0.081577 (-0.25%), long900 0.081565 (-0.26% vs main,
  -0.015% vs Control2). Gate (marked "new held-out set": the 0.3% bands
  were set on the old held-out positions): 0 to 0.3% better than main ->
  the 400 quick games anyway. long900 vs Control2 is a TIE within seed
  noise (Scout, 1 November): no evidence either way on length. The
  400-game screen (about +/- 30) only rules out large effects.
  CORRECTION (Scout, 4 November): the earlier line here said the next
  network experiment should change something other than length. In games
  length was worth +5.65 +/- 2.73 at the same seed and data (SPRT #93 +
  #100, 18400 games, passed vs Control2): the cleanest one-change network
  result so far. Training length is a working lever; held-out loss could
  not see it (a tie). Lesson: held-out loss is not a usable gate for
  small network changes; games decide.
  Next (advisor note of 3 November, Scout 4 November): test vs main
  (net-long900-main2 = today's main search with the long900 network,
  bench 991226, base base-1104; 8+0.08 [0, 5], started 4 November);
  calibration next to 1.0.0 and the v2 check on the PC the night of 4
  November (2026-11-04-01..03); SPSA re-tune after those. Then the merge
  decision goes to Ayman.
  Status 5 November: vs main PASSED +7.03 +/- 3.90 after 9000 games
  (SPRT #103, 0 crashes or illegal moves); calibration and v2 check done
  (v2 build: same bench 991226, 20 games without time losses, illegal
  moves or crashes); SPSA re-tune started on GitHub (spsa.yml on branch
  net-long900-main2, run 1 of about 3). Ayman's OK is given in advance
  (4 November): merge after the re-tune and its SPRT check show no loss.
  6 November: SPSA run 1 finished (5 hours); run 2 started (continues run
  42053009961).
  7 November: run 2 finished; run 3 (the last) started (continues run
  42241570393).
  8 November: SPSA done (3 runs, 5055 pairs per chain, 0 time losses).
  Every setting moved by less than its step (largest: LMP_BASE 359 ->
  367, LMR_HIST_DIV 7860 -> 7714): today's settings already fit long900.
  Re-tuned version: branch net-long900-tuned (bench 1090223). Its check,
  per Ayman's OK of 4 November ("re-tuned version shows no loss"): SPRT
  vs net-long900-main2, 8+0.08, [-4, 1], started 8 November on GitHub
  (plus 4 PC chunks, pooled only under the pooling rule). If it passes:
  merge long900 with the re-tune. CORRECTION (Session, 9 November): the
  8 November text said a failed check would merge long900 without the
  re-tune with no further decision. Ayman's OK of 4 November says the
  opposite: "If the re-tune or that check goes wrong, don't merge: put it
  to Ayman as a Decision needed with the numbers." So a failed check
  goes to Ayman.
  9 November: GitHub -4.29 +/- 6.37 after 3000 (SPRT #112); PC -2.35 +/-
  3.96 after 8000 (4 chunks); they agree within their error bars, both
  undecided and leaning negative. Continued on GitHub, 3 more PC chunks
  tonight.
  10 November: GitHub -1.16 +/- 4.46 after 6000 (SPRT #115); PC -0.8
  after 14000 (check-in): both near zero, agreeing; continued on GitHub. Check so far (check-in 9 November): GitHub
  -4.29 +/- 6.37 after 3000 (SPRT #112, [-4, 1], LLR -0.85); PC farm,
  reported separately (2026-11-08-01..04, one DISTURBED start; chunks
  set to [0, 5], judged at [-4, 1]): -2.35 +/- 3.96 after 8000 (LLR
  -1.00; pentanomial 27 / 993 / 2021 / 925 / 34). Both lean slightly
  negative, undecided; 0 time losses, illegal moves or crashes.
  Check-in 10 November: GitHub -1.16 +/- 4.46 after 6000 (SPRT #115,
  LLR -0.19); PC with 3 more chunks (2026-11-09-02..04, two DISTURBED
  restarts) -0.84 +/- 2.98 after 14000 (LLR -0.07; pentanomial 51 /
  1686 / 3567 / 1638 / 58). Both near zero now, undecided. Check-in 11 November: GitHub -0.08 +/- 3.69
  after 9000 (SPRT #119, LLR 0.50), undecided; no new PC chunks.
  STOPPED (pace routine 11 November, 7:20 am Pacific): GitHub -0.08 +/-
  3.69 after 9000 and PC -0.84 +/- 2.98 after 14000 agree (difference
  0.8, below sqrt(3.69^2 + 2.98^2) = 4.7), so pooled: -0.54 +/- 2.32
  after 23000 games (LLR 0.43, [-4, 1]), undecided, 0 time losses,
  illegal moves or crashes. Past the usual 18000 cap; at a true value
  near -0.5 it could take another 20000+ games to decide, and it holds
  the one network slot. Reading: the re-tune changes nothing measurable
  (as its moves, all under one step, suggested). The check neither
  passed nor failed, so neither branch of Ayman's OK of 4 November
  applies: put to him as a "Decision needed" (merge long900 without the
  re-tune, the version that passed vs main and was calibrated and
  v2-checked). MERGED untuned 11 November by Ayman's decision ("1 -
  yes"): commit 784e27e, "Merge long900 network (SPRT #103 passed vs
  main, ...)", bench 991226 (main's search with tm-floor2), tests pass.
  Base for new search candidates from now: main at 784e27e. Friday's
  calibration (13 November, rule 16) is the first same-night gap of the
  merged main over 1.0.0. RESULTS (check-in 5 November; PC idle in
  every run): test vs main PASSED, +7.03 +/- 3.90 after 9000 games
  (SPRT #103, LLR 3.89, [0, 5]), 0 time losses, illegal moves or
  crashes. Calibration the same day: long900 main 3575 (2026-11-04-01,
  8:20-10:38 am; akimbo +110, Patricia +68, Bread +81, Prune +17),
  1.0.0 3473 (2026-11-04-02): gap +102 +/- 9. v2 check (2026-11-04-03):
  PASSED (same bench 991226, v2 build 35% slower, as expected, 0 time
  losses, illegal moves or crashes). Skeptic: the gap equals main's
  recent same-night gaps (+109 on 31 October, +101 and +111 before), so
  against rated engines the +7 self-play does not show yet: a one-night
  difference of -7 +/- 13 says nothing either way, and self-play gains
  have often shrunk 1.3x to 6x. Trinity lost 2 games on time in 4000
  (main: 1 on 31 October): the watch item stays. SPSA re-tune next, then
  the merge (Ayman's OK, advisor note 4 November). (Control2 itself was
  -0.25% in loss and -0.2 Elo vs main: loss and Elo disagree again.)
  Screen: long900 vs Control2, both on today's main search (branches
  net-long900-main, bench 991226; net-control2-main, bench 924692), 400
  games at 8+0.08, started 1 November 8:20 am Pacific. Screen (SPRT #92): +12.17 +/- 18.30 after 400 games, 0 time losses:
  passes the screen (rules out a large loss only). Full SPRT [0, 5]
  against Control2 continued 2 November. A pass still waits for Ayman's
  OK and the network checks before any merge.
  Full SPRT so far (check-in 3 November): +4.88 +/- 3.86 after 9400
  games (SPRT #92 + #93, LLR 2.48, [0, 5]), 0 time losses: undecided,
  close to a pass (inside the -4 to +12 prediction).
  PASSED (check-in 4 November): +5.65 +/- 2.73 after 18400 games vs
  Control2 (SPRT #92 + #93 + #100, LLR 6.00, [0, 5]), 0 time losses,
  illegal moves or crashes. Inside the -4 to +12 prediction (about 20%
  to pass). Length helps: same seed, files and order, 900 vs 600
  superbatches. Not merged: the test vs main, calibration, v2 check and
  SPSA re-tune come first, then Ayman's OK (advisor note 3 November).
  Queued 31 October 10:25 am Pacific (owner's "train"): 2026-10-31-01
  (training), then a fresh calibration pair, main then 1.0.0 (2026-10-31-02
  and -03): Friday's 1.0.0 calibration (2026-10-30-02) ran in the day and
  was DISTURBED three times (12:23, 1:02, 2:37 pm), the most allowed, so
  it was dropped and Friday's main run has no same-day 1.0.0 partner.
  Needs: one runner reinstall (runner.ps1 and Approve-Scripts.ps1: the two
  scripts added to the runner's list and their time limits, 2 and 9
  hours; it also brings the opponent-copy fix of 21 October) and one
  approval (scripts/sprt.ps1, tools/net/kb16.ps1).
  (4) long900s2 (advisor with Ayman, 8 November evening; Ayman: "GPU is
  on and free all night", chose this over leaving it idle). Neither
  planned GPU job could run (lowlr-tail needs a new script and an
  approval; equal-passes needs resumable training), so the night goes to
  a replication of the length result with no new script: long900's recipe
  with a NEW weight seed (tools/net/kb16.ps1 -KingBuckets 8 -Seed
  20261108 -Superbatches 900 -Tag long900s2, queued as 2026-11-08-05
  ahead of tonight's four chunks; approved commit b2624557d1 accepts these
  arguments; the 31 October run took 451 minutes). Second half, a later
  GPU night: the SAME seed at 600 superbatches (-Tag control-s2), so
  900-s2 vs 600-s2 is a second paired one-change test of "longer training
  helps", at a different seed from long900 vs Control2 (+5.65 +/- 2.73).
  That pair decides whether resumable training for 11-hour runs (long1350,
  equal-passes) is worth building. TRAINED (check-in 9 November): 2026-11-08-05,
  7:17 pm-2:45 am (7.5 h, not disturbed), branch
  net-long900s2-20261108-1917, bench 901735, network in trinity-results
  nets/. Broken-run check (new gate, 9 November, cloud, 150,000 held-out
  positions): main 0.081781, long900 0.081565, long900s2 0.081550: not
  broken. Its games wait for long900's re-tune check (one network test
  at a time). The 600-superbatch partner control-s2 (kb16.ps1
  -KingBuckets 8 -Seed 20261108 -Tag control-s2) is queued for the night
  of 9 November (2026-11-09-01): with no run of its kind in the log it
  needs its 9-hour slot, so it starts only by about 9:55 pm; otherwise
  the chunks behind it run and it waits for the next night. 9-10 November: DISTURBED twice (5:05 pm after 1 minute, 10:02 pm
  after 216 minutes; 3.6 GPU hours lost); one more disturbance drops it
  (runner limit 3). Rule 17 (long jobs only from 9 pm) is still not in
  the installed runner: it needs Ayman's reinstall. TRAINED (check-in 11 November):
  third start 6:37-11:34 pm on 10 November (4.9 h, not disturbed), branch
  net-control-s2-20261110-1837, bench 865945; the 900-s2 vs 600-s2 test
  can start. Predictions, written before training:
  900-s2 vs 600-s2 (8+0.08, [0, 5]) self-play +1 to +9, about 50% to
  pass; 900-s2 vs main 0 to +12 (seed spread about +/- 5.5 on top of
  length's +5 to +7). The network's test waits for the long900 re-tune
  check to finish (one network test on GitHub at a time; the lane's 20%
  share), and a pass of either test merges nothing on its own: a merge
  still needs the usual checks and Ayman's OK. A single 900-s2 result on
  its own is weak evidence either way (one seed, spread +/- 5.5); the
  paired 600-s2 run is what makes it count.
  STARTED (pace routine 11 November, 7:17 am Pacific, after the re-tune
  check was stopped): SPRT #123 on GitHub, net-long900s2-main (bench
  1073582) vs net-control-s2-main (bench 1159767), both networks put on
  today's main search, 8+0.08, [0, 5], 9000 games; plus 2 PC chunks
  (2026-11-11-01 and -02, 2000 games each), logged separately and pooled
  only under the pooling rule. Prediction as above, written before
  training: +1 to +9, about 50% to pass.
  After 9000 (SPRT #123, 11 November, 11:17 am Pacific): +4.86 +/- 3.77
  (LLR 2.52 of 2.94, [0, 5]), undecided, close to a pass; 0 time losses,
  illegal moves or crashes; inside the +1 to +9 prediction. Continued on
  GitHub 1:15 pm Pacific (continue_from 43046814875); PC chunks not
  started yet (nothing new in the runner log since last night).
  PASSED (check-in 12 November): +4.81 +/- 2.71 after 18000 games (SPRT
  #123 + #124, LLR 4.86, [0, 5]), 0 time losses, illegal moves or
  crashes; inside +1 to +9. Second paired seed agrees with long900 vs
  Control2 (+5.65 +/- 2.73): longer training helps by about +5 at
  either seed.
  Not a merge candidate (pace routine 12 November): long900s2 is main's
  recipe (long900) at another seed; testing it against main would be the
  best-of-seeds lottery parked on 19 October (spread +/- 5.5, value
  small). Its job is done: the length lever is replicated.
  (5) wdl25 (Scout, Fable, 11 November; scout/2026-11-11.md): Control2's
  recipe, seed 20261019, files and 600 superbatches with one change, WDL
  0.25 instead of 0.5 (less weight on the game result, more on the search
  score in the data; every network so far used 0.5). Queued 11 November
  as 2026-11-11-03 (tools/net/kb16.ps1 -KingBuckets 8 -Seed 20261019 -Tag
  wdl25 -Wdl 0.25), after the two chunks; the approved commit b2624557d1
  accepts -Wdl. With no run of its kind in the runner's log it needs its
  9-hour slot, so it starts only by about 9:55 pm (rule 14); about 5 GPU
  hours. Prediction (Scout, Fable; written before training): self-play vs
  Control2 -5 to +6, about 20% to pass [0, 5]; kept against rated
  engines about 50% if it passes. Before games: broken-run check and the
  eval-scale check (mean |eval| ratio vs main, 0.95-1.05; outside it, a
  re-tune becomes part of the verdict). Its games wait for the s2 test
  (one network test at a time). If it passes, WDL 0.0 next; if it fails
  clearly, WDL 0.75.
  TRAINED (check-in 13 November): 2026-11-11-03, 6:06-11:04 pm on 12
  November (5.0 h, not disturbed), branch net-wdl25-20261112-1806, bench
  863609; its broken-run check and head-to-head vs Control2 come next.
  Checks (Scout, 13 November, in the cloud, 15,000 held-out positions):
  not broken (result loss 0.08260 vs Control2 0.08121, matched at a
  scale factor of about 1.25); eval scale 0.85 of Control2's (0.79 with
  25-32 pieces, 0.91 with 2-10). Screens (pace routine 13 November,
  written before any game): two 400-game screens at 8+0.08 against
  Control2, all on today's main search: net-wdl25-main (bench 1057786)
  and net-wdl25x12-main (eval x1.2 in search.rs, bench 959021), partner
  net-control2-main2 (bench 924692). Skeptic: a 400-game screen is
  +/- 30 or so, so the two can be told apart only if they differ by more
  than about 40; the rule fixed now: x1.2 goes into the head-to-head
  unless the unscaled screen beats it by more than 40 (the pruning
  margins are tuned to the old scale, and the rescaled loss matches
  Control2's). Either screen below -30 is a fail for that variant.
  Prediction: the better variant -5 to +6 vs Control2, about 20% to pass
  [0, 5] (Scout's, unchanged); x1.2 minus unscaled 0 to +10. A pass
  merges nothing on its own: test vs main, calibration, v2 check, SPSA
  re-tune (the scale is not uniform, so a re-tune is part of any merge)
  and Ayman's OK.
  Screens (13 November, 8:08 am Pacific): x1.2 +17.39 +/- 18.87 (SPRT
  #125, 400 games), unscaled +6.95 +/- 17.36 (SPRT #126, 400 games); 0
  time losses, illegal moves or crashes. Both pass the screen; by the
  rule fixed before the games, x1.2 goes into the head-to-head
  (continued from #125, 9000 more games, [0, 5], started 8:10 am). The
  10-point gap between the screens is well inside their noise.
  Head-to-head PASSED (check-in 14 November): x1.2 +8.91 +/- 3.79 after
  9400 games vs Control2 (SPRT #125 + #127, LLR 5.46, [0, 5]), 0 time
  losses, illegal moves or crashes. Above the -5 to +6 prediction (about
  20% to pass). Skeptic: x1.2 changes two things (WDL 0.25 and the eval
  scale); the pass says the pair helps, not which part. Next by the plan:
  test vs main, calibration, v2 check, SPSA re-tune, Ayman's OK.
  Test vs main (pace routine 14 November, written before any game):
  net-wdl25x12-main (bench 959021) vs base-1114 (= main, long900, bench
  991226), 8+0.08, [0, 5], 9000 games. Expected from the two results
  against Control2 (wdl25 x1.2 +8.9, long900 +5.65): about +3 +/- 5, so
  self-play -2 to +8, about 25% to pass. Skeptic: self-play results are
  not strictly additive, and x1.2 is a guessed scale. Even a pass is at
  600 superbatches: the merge candidate Scout proposes is wdl25-900
  (long900's recipe with WDL 0.25), queued for the PC.
  PASSED (check-in 15 November): +7.64 +/- 3.90 after 9000 games (SPRT
  #128, LLR 4.31, [0, 5]), 0 time losses; at the top of the -2 to +8
  prediction. Not merged: the 600-superbatch version is the test case;
  wdl25-900 (not yet trained: it did not fit before 6:55 last night) is
  the merge candidate.
  (7) wdl25-900 (Scout, Fable, 14 November; scout/2026-11-14.md): the
  merge candidate, one change against main's network: long900's recipe
  (seed 20261019, same files, 900 superbatches) with WDL 0.25. Queued 14
  November as 2026-11-14-01 (tools/net/kb16.ps1 -KingBuckets 8 -Seed
  20261019 -Superbatches 900 -Tag wdl25-900 -Wdl 0.25 -Resume; -Resume
  so a stopped run continues instead of starting over), right after the
  10-minute resume dry run and BEFORE lowlr-tail and the calibrations: it
  needs the whole night (about 7.5 hours; no history, so it must start by
  about 9:55 pm). Prediction (Scout, written before training): self-play
  vs main +3 to +12, about 40% to pass [0, 5]; kept against rated
  engines about 60%. Its test will use the x1.2 scale unless a re-tune
  has measured one (Scout's item 1: an EVAL_SCALE setting for SPSA; it
  changes engine code, so it goes on the candidate's branch for its
  re-tune, not on main, by the guard on main). The long1350 parts
  (2026-11-13-05/-06, WDL 0.5) were taken out of the queue (never
  started): if WDL 0.25 holds at 900, 1350 should use the new recipe
  (Scout); re-queued after wdl25-900's test.
  15 November: still queued (2026-11-14-01): on 14-15 November the
  Friday jobs ran first (Ayman's order) and it no longer fit. Tonight it
  is the first pending job: from 9 pm, if it starts by about 9:55 pm (or
  earlier after "Trinity Away"). Fallback for the 1.2 freeze (about 25-28
  November): if wdl25-900 is not trained and tested by about 20
  November, or fails, the 600-superbatch wdl25 x1.2 (passed vs main,
  +7.64) goes through the merge checks instead (calibration, v2 check,
  SPSA re-tune with an eval-scale setting, Ayman's OK).
  16 November: wdl25-900 has missed two nights (no 9-hour slot was free:
  Sunday evening the PC was in use until about 3:50 am, then an input at
  4:22 am stopped the 1.0.0 40/60 job). So the fallback's GitHub part
  starts now, while the PC part waits: SPSA re-tune of wdl25 x1.2 on
  branch net-wdl25x12-tune (= net-wdl25x12-main with the scale as a
  tunable, EVAL_SCALE = 120, range 90-150, step 4; same play, bench
  959021), 3 runs as for long900. If wdl25-900 later passes, its own
  re-tune starts from these values. Prediction (written before the
  tune): EVAL_SCALE settles at 110-135 (the held-out loss matched
  Control2's at about 1.25; screens +17 at x1.2 vs +7 at x1.0); the other
  settings move less than one step each, as for long900; the re-tuned
  version vs the untuned: 0 to +5, about 25% to pass [0, 5].
  Run 1 done (16 November, 5 chains): EVAL_SCALE 120 -> 120; the rest
  moved less than one step (largest LMR_HIST_DIV 7860 -> 7803, HIST_MAX
  1705 -> 1708, HIST_MUL 172 -> 173, LMR_QUIET_DIV 225 -> 224). Run 2
  started 17 November (continue_from 43894279338).
  Its replication (Scout, 15 November): wdl25-900s2, the same recipe at
  seed 20261108, partner long900s2 (same seed and length, WDL 0.5);
  queued as 2026-11-15-01 after it. Prediction (written before
  training): wdl25-900s2 vs long900s2 +3 to +12 self-play, about 40% to
  pass [0, 5] (as Scout's for wdl25-900); if both pass, the WDL lever is
  replicated as the length lever was; WDL 0.0 at 900 after both.
  Test (20 November, Ayman: "the second-seed check ... is a free GitHub
  test"; written before any game): wdl25-900s2 trained 17 November
  (bench 777027); broken-run check: held-out loss 0.082697 (wdl25-900
  0.082831, long900s2 0.081550): not broken. Branch net-wdl25-900s2-main
  (today's main search with EVAL_SCALE 120, bench 908037) vs
  net-long900s2-main (same search at x1.0, the s2 partner: same seed and
  length, WDL 0.5), 400-game screen, then [0, 5] to 9000 games, 8+0.08.
  Prediction as written on 15 November: +3 to +12, about 40% to pass.
  Reading: a pass replicates the result-weight gain at a second seed
  (wdl25-900 vs long900 was +5.54).
  Screen (20 November, 7:09 am Pacific): +0.00 +/- 17.71 after 400 games
  (SPRT #137), 0 time losses: no large loss; continued to the full [0, 5]
  test (continue_from 44758473867, 9000 more games).
  PASSED (20 November): +7.84 +/- 3.79 after 9400 games (SPRT #137 +
  #138, LLR 4.68, [0, 5]), 0 time losses, illegal moves or crashes;
  inside +3 to +12. The result-weight gain is replicated at a second
  seed (wdl25-900 vs long900 +5.54), as the length gain was.
  TRAINED (check-in 17 November): 2026-11-14-01 in two parts under the
  resumable runner, 6:20 pm-1:40 am (to superbatch 881, PAUSED) and
  1:41-1:52 am (to 900): branch net-wdl25-900-20261116-1820, bench
  873804. wdl25-900s2 (2026-11-15-01) started 3:45 am and PAUSED at
  superbatch 252 of 900 at 5:46 am; it continues in the next idle slot.
  Checks and test (pace routine 17 November, before any game): broken-
  run check in the cloud (150,000 held-out positions): wdl25-900
  0.082831, wdl25 0.082863, long900 0.081565: not broken (the WDL 0.25
  recipe's result loss is higher at its own scale, as for wdl25). Test
  branch net-wdl25-900-main = main's search with EVAL_SCALE 120 (x1.2,
  as a tunable; the scale the fallback re-tune is measuring) and the
  wdl25-900 network, bench 948275; base base-1117 (= main, long900).
  400-game screen, then [0, 5] to 9000 games, 8+0.08. Prediction (Scout,
  14 November, written before training): +3 to +12, about 40% to pass.
  Skeptic: wdl25 at 600 already beat main by +7.64; if the levers add,
  this should land above that, but x1.2 was measured for the 600 run and
  length may shift the scale again. A pass is the merge candidate for
  1.2: then calibration, v2 check, the SPSA re-tune (continuing from the
  fallback's tune) and Ayman's OK.
  Screen (17 November, 7:26 am Pacific): +22.62 +/- 18.48 after 400
  games (SPRT #131), 0 time losses: passes the screen; continued to the
  full [0, 5] test (continue_from 44111933534, 9000 more games).
  40/60 prior (advisor, 17 November, written before the run): main's +78
  +/- 21 plus 0 to +6. Result (check-in, above): +74 +/- 22 the same
  night: inside, no gain visible against rated engines.
  Head-to-head with wdl25 x1.2 (Scout, 18 November; pace routine, written
  before any game): net-wdl25-900-main vs net-wdl25x12-main (same search,
  same x1.2 scale), 8+0.08, [0, 5], 9000 games. One change: length at
  WDL 0.25. Prediction (Scout): -3 to +6, about 25% to pass. It picks the
  1.2 network (the winner, or wdl25-900 if undecided: it is the one being
  re-tuned) and the next GPU nights (if length adds nothing at WDL 0.25:
  600-superbatch WDL 0.0 and 0.1 runs instead of 1350). The wdl25-900s2
  replication test follows it (one network test at a time).
  Head-to-head so far (check-in 19 November): -1.00 +/- 3.90 after 9000
  games (SPRT #133, LLR -1.62, [0, 5]), undecided, 0 time losses; inside
  -3 to +6. So far length adds nothing at WDL 0.25.
  SPSA re-tune: the fallback's chain moves to wdl25-900 for run 3
  (continue_from 44111979940 on branch net-wdl25-900-main; Scout and the
  advisor: same recipe and scale). Run 2 (17 November): EVAL_SCALE 120 ->
  120 again; LMP_BASE 359 -> 365, LMR_HIST_DIV 7860 -> 7740, HIST_MUL 172
  -> 174, the rest within a step.
  Head-to-head RESULT and STOP (pace routine 19 November): -1.00 +/-
  3.90 after 9000 games (SPRT #133, LLR -1.62, [0, 5]), 0 time losses;
  inside -3 to +6. Stopped: whatever more games show, the decisions it was
  for are made: the two are equal within noise, so the 1.2 network is
  wdl25-900 (the one re-tuned, and the one tested against main), and
  length adds nothing measurable at WDL 0.25 (so no 1350 run at WDL 0.25;
  the next GPU questions are 600-superbatch runs, Scout's plan B).
  SPSA re-tune COMPLETE (run 3 on wdl25-900, 18 November; 4941 pairs per
  chain): no setting moved by a step: EVAL_SCALE 120 -> 120, LMP_BASE 359
  -> 365, LMR_HIST_DIV 7860 -> 7743, HIST_MAX 1705 -> 1715, HIST_MUL 172 ->
  174, the rest by 0-3. Inside the prediction (scale 110-135; other
  settings under a step). As for long900, the tuned values are not taken:
  the re-tune says today's settings and the x1.2 scale already fit.
  All merge checks of rule 5 are in: SPRT vs main +5.54 (#132), 40/60
  calibration +74 +/- 22 over 1.0.0 the same night (main +78 two nights
  apart: no gain visible against rated engines yet), v2 check passed,
  re-tune done. Put to Ayman (Decisions needed, 19 November).
  MERGED 19 November by Ayman's decision ("yes"): "Merge wdl25-900
  network (SPRT #131 + #132 passed vs main, +5.54)", bench 948275, tests
  pass. Main's network is now wdl25-900 with EVAL_SCALE 120. New search
  candidates and network tests use main from this commit. wdl0 x1.4's
  test (vs wdl25 x1.2, already running) is unaffected; a wdl0 pass would
  next be tested against this main.
  (9) wdl0 screens (Scout, 19 November; written before any game): wdl0's
  eval is 29% smaller than Control2's and flatter in openings (Scout's
  check); held-out loss 0.085230 (wdl25 0.082863): not broken, the result
  term is simply absent. Two 400-game screens against wdl25 x1.2
  (net-wdl25x12-main): net-wdl0x140-main (EVAL_SCALE 140, bench 868732)
  and net-wdl0x120-main (120, bench 917562); the better goes into the
  [0, 5] head-to-head (x140 unless x120 beats it by more than 40, the
  rule used for wdl25). Prediction (Scout): the better one -6 to +6
  against wdl25 x1.2, about 20% to pass.
  Screens (19 November, 7:27 am Pacific): x140 +17.39 +/- 19.63 (SPRT
  #134), x120 +0.00 +/- 18.19 (SPRT #135), 400 games each, 0 time losses
  in both. By the rule fixed before the games, x140 goes into the
  head-to-head (continue_from 44552669275, 9000 more games, [0, 5]).
  FAILED (check-in 20 November): -5.51 +/- 3.77 after 9400 games (SPRT
  #134 + #136, LLR -4.97, [0, 5]), 0 time losses; at the bottom of the
  -6 to +5 prediction. WDL 0.0 is worse than 0.25 at 600 superbatches.
  Scout (20 November): with 0.5 at 0, 0.25 at +8.9 and 0.0 at about +3.4
  (vs Control2), the curve peaks near 0.22, where main already is; no
  further WDL runs.
  (10) moredata-600 (Scout, Fable, 20 November; scout/2026-11-20.md):
  WDL 0.25, 600 superbatches, seed 20261019 on big-1..4 plus the 17
  October run's second-1/2.data (5.65 billion positions, interleaved),
  partner wdl25 (600) x1.2. One change: the data. Why now: the 17 October
  more-data run lost -10.85 at WDL 0.5 with fewer passes (10.7 vs 16.4),
  and at WDL 0.25 passes no longer matter (#133), so what is left is the
  benefit of 55% more distinct positions. Prediction (Scout, written
  before training): -4 to +6, about 25% to pass [0, 5]; kept against
  rated engines about 50%. Needs: kb16.ps1 -MoreData (commit 167dd2c,
  waiting for Ayman's approval) and the second-<n>.data files still on
  the PC (a -DryRun -MoreData job shows it first). Queue after the
  approval: tools/net/kb16.ps1 | -KingBuckets 8 -DryRun -MoreData, then
  tools/net/kb16.ps1 | -KingBuckets 8 -Seed 20261019 -Tag moredata600
  -Wdl 0.25 -MoreData -Resume.
  21 November: the dry run passed on the PC (2026-11-20-03, the second
  files are there); queued as 2026-11-21-01 after Friday's pair had run.
  TRAINED 21-22 November (11:02 pm-4:08 am, 5.1 h; the PC slept after).
  Broken-run check: held-out loss 0.082497 (wdl25 0.082863, wdl25-900
  0.082831): not broken, and the lowest of the WDL 0.25 networks. Test
  (pace routine 22 November, before any game): against MAIN, not wdl25
  (the freeze plan needs a test vs main; wdl25 at 600 tied wdl25-900, so
  the one change is still essentially the data): branch
  net-moredata600-main (main's search, EVAL_SCALE 120, bench 895357) vs
  base-1122 (= main, wdl25-900), 400-game screen, then [0, 5] to 9000.
  Prediction as Scout's (written 20 November): -4 to +6, about 25% to
  pass. A pass before 30 November: 40/60 calibration and v2 check, then
  Ayman's OK, and it is the 1.2 network (advisor, freeze plan).
  Screen (22 November, 7:29 am Pacific): -4.34 +/- 17.78 after 400 games
  (SPRT #139), 0 time losses: no large loss; continued to the full test
  (continue_from 45037493926, 9000 more games).
  FAILED (check-in 23 November): -3.29 +/- 3.77 after 9400 games (SPRT
  #139 + #140, LLR -3.36, [0, 5]), 0 time losses; inside the -4 to +6
  prediction, at its low end. More distinct positions did not help at 600
  superbatches; wdl25-900 stays the 1.2 network.
  TRAINED (check-in 22 November): 2026-11-21-01, 11:02 pm-4:08 am (5.1 h,
  one part, not disturbed), 5.6 billion positions, branch
  net-moredata600-20261121-2303, bench 830524; the PC slept at 4:09 am.
  (8) wdl0 (Scout's next one-change question, 11 and 18 November):
  Control2's recipe at WDL 0.0 (training target the search score only),
  600 superbatches, seed 20261019, queued 18 November as 2026-11-18-01
  (kb16.ps1 -KingBuckets 8 -Seed 20261019 -Tag wdl0 -Wdl 0.0 -Resume;
  about 5 hours, resumable). Partner: wdl25 (600, x1.2). Useful whatever
  the head-to-head says (Scout's plans A and B both ask for WDL 0.0).
  Prediction (written before training): vs wdl25 -6 to +5, about 20% to
  pass [0, 5]; its eval scale is likely smaller again (check before the
  screen, as for wdl25).
  TRAINED (check-in 19 November): 2026-11-18-01, 8:20 am-1:22 pm on 18
  November (5.0 h, one part), branch net-wdl0-20261118-0820, bench
  813661.
  PASSED vs main (check-in 18 November): +5.54 +/- 3.80 after 9400 games
  (SPRT #131 + #132, LLR 3.02, [0, 5]), 0 time losses; inside +3 to +12.
  40/60, same night (PC idle): wdl25-900 main 3581 (2026-11-17-01, 6:49-
  8:37 pm; akimbo +92, Patricia +117, Bread +83, Prune +20), 1.0.0 3507
  (2026-11-17-02): gap +74 +/- 22. Main (long900) at 40/60 was +78 on 15
  November (reference from 17 November) and +67 (reference from 23
  October): against rated engines at the slower clock wdl25-900 shows no
  gain over main yet, as long900 showed none at 10+0.1; one night each,
  so a 0 to 10 difference cannot be seen. v2 check (2026-11-17-03):
  PASSED (same bench 948275, v2 build 33% slower, 0 time losses, illegal
  moves or crashes). wdl25-900s2 TRAINED: 2026-11-15-01, second part 8:16
  am-1:46 pm on 17 November (5.5 h), branch net-wdl25-900s2-20261117-0345,
  bench 777027.
  (6) Resumable training BUILT (12 November; advisor note and Scout's
  12 November file), waiting for Ayman's approval (Decisions needed).
  Trainer branch net-kb16-resume (6c4e8af396 = net-kb16 + a "part" mode
  and a "compare" mode; existing modes unchanged); tools/net/kb16.ps1
  gets -Resume, -StopAt and -From and builds that branch, pinned to that
  commit. Facts checked in bullet's source (rev c004ebf): a checkpoint
  holds the weights AND AdamW's momentum and velocity, and
  load_from_checkpoint restores all three (no re-warm); the data loader
  skips the positions of superbatches 1..N, so a resumed part reads the
  same data as one uninterrupted run; the cosine rate depends only on the
  superbatch and the planned total. Cloud test: the trainer builds, the
  new modes parse, and kb16.ps1's logic was run end to end against a fake
  trainer (plain run, parts, a part stopped mid-way and resumed, re-run
  of a finished part, lowlr-tail from another run, dry runs, a moved
  branch refused, a faulty resume caught). A real training step cannot
  run in the cloud (bullet at this commit has no CPU backend), so the
  GPU check is the PC dry run, the first job after approval: runs A and
  A2 uninterrupted (3 superbatches), B stopped after 1 and resumed to 3;
  it fails if B's loss differs from A's by more than max(3x the A-A2
  difference, 0.2%), and it checks that Control2's checkpoint can be read.
  To queue AFTER the approval shows in the runner log (the approved
  b2624557d1 does not accept the new arguments):
    tools/net/kb16.ps1 | -KingBuckets 8 -DryRun -Resume -From control2
    tools/net/kb16.ps1 | -KingBuckets 8 -Seed 20261019 -Superbatches 600 -StopAt 700 -From control2 -Tag lowlr-tail -Resume
    tools/net/kb16.ps1 | -KingBuckets 8 -Seed 20261019 -Superbatches 1350 -StopAt 700 -Tag long1350 -Resume
    tools/net/kb16.ps1 | -KingBuckets 8 -Seed 20261019 -Superbatches 1350 -Tag long1350 -Resume
  (wdl25, already queued, runs first either way.) lowlr-tail: superbatches
  601-700 from Control2's 600 checkpoint at the floor rate (1e-5),
  optimiser state reloaded, data order continued: about 50 minutes, fits
  a daytime idle slot. long1350: two parts of about 5.8 and 5.4 hours,
  each starting by about 9:55 pm (no history: 9-hour slot); a stopped
  part loses at most 50 superbatches. Predictions, written before
  training: lowlr-tail vs Control2 -2 to +5, about 25% to pass [0, 5]
  (Scout, 6 November); long1350 vs main (long900, same seed) self-play +2
  to +5 (Scout, 12 November), Session 0 to +6, about 35% to pass [0, 5]
  (another 1.5x in length, with diminishing returns likely). RESULTS (check-in 15 November): resume dry
  run (2026-11-13-03, 9:04 pm, 6 min) PASSED: a resumed run matches an
  uninterrupted one (largest loss difference 0.008%, run-to-run 0.009%,
  allowed 0.2%). lowlr-tail TRAINED (2026-11-13-04, 9:11-10:06 pm, 54
  min), network in trinity-results nets/net-lowlr-tail-20261114-2111;
  its games are next. If
  lowlr-tail passes clearly before long1350 starts, reconsider 1350
  (Scout: then the cheap lever is the tail). equal-passes also needs
  kb16.ps1 to take the more-data files (it uses big-1..4 only): not built.
  lowlr-tail games (pace routine 15 November, before any game): broken-
  run check in the cloud (150,000 held-out positions): lowlr-tail
  0.081623, Control2 0.081577, long900 0.081565: not broken (the tail
  did not lower the held-out loss). Branch net-lowlr-tail-main (bench
  1049044) vs net-control2-main2 (bench 924692), both on today's main
  search: 400-game screen, then [0, 5] to 9000 games. Prediction as
  written on 6 November (Scout): -2 to +5, about 25% to pass. Reading
  fixed now: a pass says long900's gain was largely the low-rate tail
  (cheap lever: longer tails); a fail or about 0 says it was the extra
  passes (long runs worth their hours).
  Screen (15 November, 7:26 am Pacific): +4.34 +/- 17.94 after 400
  games (SPRT #129), 0 time losses: passes the screen; continued to the
  full [0, 5] test (continue_from 43728761535, 9000 more games).
  STOPPED (pace routine 16 November): -2.66 +/- 3.71 after 9400 games
  (SPRT #129 + #130, LLR -2.93, the fail line is -2.94), 0 time losses;
  counted as a FAIL. Reason for not adding games: the question it was
  for is answered whatever happens next (even its upper bound, +1.0, is
  far below long900's +5.65), so more games change no decision. Below
  the -2 to +5 prediction. Reading fixed before the games: long900's
  gain came from the extra passes at a working learning rate, not from
  more time at the floor rate. The low-rate tail is dropped from the
  plan; length (1350) and equal-passes stay the next one-change runs,
  at the WDL 0.25 recipe (Scout, 16 November).
  Result so far (check-in 16 November): screen +4.34 +/- 17.94 (SPRT
  #129, 400 games); full test -2.66 +/- 3.71 after 9400 (SPRT #129 +
  #130, LLR -2.93, a hair above the fail line -2.94), undecided, 0 time
  losses. By the reading fixed before the games, about 0 points to the
  extra passes, not the low-rate tail.
  APPROVED 13 November 7:13 am (Ayman, commit a55d874, which contains
  dc96ea7; advisor note; the runner log confirms it on the next STARTED
  line). Queued by the pace routine 13 November: 2026-11-13-03 (dry run)
  and -04 (lowlr-tail) BEFORE Friday's calibrations 2026-11-13-01/02, so
  tonight from 9 pm all four fit: the two kb16 jobs have no history, so
  each holds a 9-hour slot and must start by about 9:55 pm (dry run about
  10 minutes, lowlr-tail about 50), then the calibrations (about 2.6
  hours each by their history) end by about 3:30 am. If Ayman uses the PC
  past about 9:25 pm, the two kb16 jobs no longer fit and the
  calibrations run alone, as the Friday rule wants. long1350 parts
  2026-11-13-05/-06 come after: Saturday and Sunday nights. A lowlr-tail
  result is ignored if the dry run fails.
- Weekly count (for the phone summary): week of 19 October: tested 4
  (speed-picker, unsure-spread, lazy-noisy, rescore-quiets; the last two
  started 20 October evening as 21 October's pair: +1.9 undecided,
  -6.4 failed), merged 1 (speed-picker, +21.5; calibration gap over 1.0.0
  +26 +/- 9, 21 October). Updated by the check-in 22 October: tested 9 search
  candidates (adding speed-pick2, tm-stable-floor, no-razor, no-iir,
  no-fut; plus Seed2 in the network lane), merged 2 (speed-picker;
  no-razor, +58 self-play, same-night gap over 1.0.0 +69 +/- 9 at
  10+0.1 and +46 +/- 22 at 40/60). Updated by the check-in 23 October:
  tested 13 (adding no-qsfut, no-negext, rfp-wide, fut-wide), merged 4
  (adding speed-pick2 and no-qsfut, +60). fut-wide passed (#66, +5.75
  +/- 3.75) but is not merged; it was marked for after the 1.1 freeze.
  rfp-wide failed (#65, -10.2). Same-night gap of main over 1.0.0:
  +102 +/- 9 at 10+0.1.
  Week of 26 October (check-in 27 October): tested 2 (lmr-behind
  -4.0 failed, rfp-tight -4.0 failed; plus the #38 split, research,
  undecided), merged 0. Updated 28 October: tested 4 candidates
  (adding hist-prune2 -1.0 and nonpawn-corr2 +3.2, both undecided after
  9000 games; plus split38-drop, research, passed +18.6 against the
  base before #38), merged 0. Updated 29 October: tested 7 (adding
  lmp-early -23.4 failed, quiet-skip +1.8 after 9000 continued, lmp-notimp
  +3.7 after 10000 on the PC farm, undecided), merged 1 (nonpawn-corr2,
  +3.55 after 18000).
  Week of 2 November (check-in 3 November): tested 2 new (corr-integral,
  corr-integral-u14, both undecided); merged 1 (quiet-skip, passed [-4, 1]
  +1.72 after 18000). Passed and not yet merged: tm-floor2 (+4.11).
  Updated 7 November: tested 5 new (corr-integral, corr-integral-u14,
  corr-cap64, tm-lowclock, no-checkext) plus long900 in the network
  lane; merged 2 (quiet-skip; tm-floor2 by Ayman's decision of 6
  November). long900 passed vs main (+7.0) and waits for its re-tune.
  Week of 9 November (pace routine 11 November): tested 2 new search
  candidates (chk-noreduce -5.1 failed, tm-nodefloor -2.8 failed; plus
  no-checkext -4.4 failed and tm-lowclock stopped undecided at its cap,
  both started the week before); network lane: long900's re-tune check
  stopped undecided (-0.5 after 23000), 900-s2 vs 600-s2 started; merged
  0. Updated 12 November: 900-s2 vs 600-s2 PASSED (+4.81); merged 1
  (long900, network, by Ayman's decision of 11 November). Updated 13
  November: wdl25 trained (network lane), its two screens started.
  Updated 14 November: wdl25 x1.2 PASSED vs Control2 (+8.91); its test
  vs main started.
  Updated 15 November: wdl25 x1.2 vs main PASSED (+7.64, not merged:
  wdl25-900 is the candidate); resume dry run passed on the PC;
  lowlr-tail trained and its games started.
  Week of 16 November (pace routine 16 November): search lane idle by
  choice (dated lines above); network lane: lowlr-tail FAILED in effect
  (-2.66, stopped at LLR -2.93: the tail is not the lever), wdl25 x1.2
  SPSA re-tune started (the 1.2 fallback); wdl25-900 and wdl25-900s2
  still waiting for the PC; merged 0. Updated 17 November: wdl25-900
  trained (resumable runner, first night), its test vs main started;
  wdl25-900s2 at 252 of 900. Updated 20 November: wdl25-900 MERGED (19
  November, Ayman); wdl0 FAILED vs wdl25 (-5.51); wdl25-900s2 trained,
  its test vs long900s2 running. Merged this week: 1 (network).
  Updated 23 November: wdl25-900s2 PASSED vs long900s2 (+7.84, 20
  November); moredata-600 FAILED vs main (-3.29 after 9400, 22
  November). Week of 16 November in all: tested 4 networks (wdl25-900,
  wdl0, wdl25-900s2, moredata-600), 0 search candidates; merged 1
  (wdl25-900). Week of 23 November so far: tested 0, merged 0 (no idea
  ready in either lane; dated lines under "Search lane status").
  Updated 25 November: week of 23 November so far tested 0, merged 0.
  PC: the hash-256 40/60 pair with Hobbes (23 November night). No test
  is undecided.
  Updated 26 November: tested 0, merged 0. Release work: source
  comparison, move similarity (cloud and PC) and the speed check done;
  package plan written.
  Later on 26 November: 1 search candidate started (tm-hump, both
  clocks); tb-on-off queued on the PC (a measurement).
  Updated 27 November: week of 23 November: tested 1 search candidate
  (tm-hump, FAILED -3.71 at 8+0.08, dropped), merged 0. Measurements:
  tables on against off -0.09 +/- 3.81 at 10+0.1 (8000 games), 40/60
  continuing; hash-256 40/60 pair; speed check. Release checks for 1.2
  done except those of the freeze day.
  Updated 28 November (week's close): tested 1 search candidate
  (tm-hump, failed), merged 0. Friday pair: main +112 over 1.0.0 the
  same night at 10+0.1. CCRL: 1.0.0 3517 +/- 20, rank 79; rank 50 3574.
  Week of 30 November (pace routine 30 November): tested 0, merged 0 so
  far. Freeze of 1.2 planned for 1 December; slow-clock calibrations on
  the PC.
  Updated 1 December: week of 30 November: tested 0, merged 0. Release
  1.2 frozen on 1 December; nothing is tested until it is published.
  Updated 2 December: tested 0, merged 0 (frozen). Measured: the second
  40/300 pair (+42 +/- 23; pooled +51 +/- 18).
  Updated 3 December: tested 0, merged 0. Release 1.2.0 published on
  2 December (Ayman) and offered to CCRL by Ayman's email the same
  day. Measured: third 40/300 reading 3566 +/- 21 (average of three
  3565 +/- 11, rank 50 at 3574).
  Later on 3 December (the plan after 1.2 approved): 3 candidates
  written; 1 dropped by measurement without games (lazy-acc), 2 started
  on GitHub (se-double #143, cont-corr #144); merged 0. Fourth 40/300
  reading 3558 +/- 21 (average of four 3563 +/- 10).
  Updated 4 December: week of 30 November so far: 4 candidates written
  (lazy-acc, se-double, cont-corr, ending-scale); tested on GitHub 3
  (se-double -2.24 dropped; cont-corr 0.00 at the fast clock, 40/10
  running; ending-scale running); 1 dropped by measurement (lazy-acc);
  merged 0.
  Updated 4 December, 4 pm: tested on GitHub 3, all ended: se-double
  -2.24 (dropped), cont-corr 0.00 at 8+0.08 and +1.22 at 40/10
  (dropped), ending-scale +1.70 (undecided, stopped, not merged);
  merged 0. Friday pair at 10+0.1: main +109 +/- 8 over 1.0.0.
  4:21 pm: two more candidates written and started the same day:
  cont4 (#147) and probcut (#148). Week so far: 6 written, 3 tested
  to an end, 2 running, 1 dropped by measurement, merged 0.
  Updated 5 December, 7:25 am: week of 30 November so far: 8
  candidates written (lazy-acc, se-double, cont-corr, ending-scale,
  cont4, probcut, combo-1205, lmr-ttcap); 5 tested to an end on GitHub
  (se-double -2.24, cont-corr 0.00 and +1.22, ending-scale +1.70,
  cont4 -0.58, probcut +2.08), 1 dropped by measurement (lazy-acc),
  2 running (combo-1205 #149, lmr-ttcap #150); merged 0. Friday pair:
  main +109 +/- 8 over 1.0.0 at 10+0.1.
  4 pm: lmr-ttcap ended at -0.19 (dropped); combo-1205 at +1.93 after
  its first 9000 games, continued (#151). Week so far: 8 written, 6
  tested to an end, 1 running, 1 dropped by measurement, merged 0.
  Updated 6 December, 7:15 am (last day of the week of 30 November):
  8 candidates written; 7 tested to an end on GitHub (se-double -2.24,
  cont-corr 0.00 and +1.22, ending-scale +1.70, cont4 -0.58, probcut
  +2.08, lmr-ttcap -0.19, combo-1205 +1.03 after 36000 games with the
  PC's chunks), 2 dropped by measurement without games (lazy-acc,
  staged move generation); merged 0. Network lane: the 2048 teacher
  trained and passed its gate (+56.7 +/- 9.9 per node), the training
  positions re-scored, the student ts900 in training.
  Updated 7 December, 6:21 am (check-in): second-depth (started 6
  December, the ninth candidate of the week of 30 November) ended
  undecided at its cap of 36000, +1.37 +/- 1.86: dropped by its rule.
  The week of 30 November ends with 9 written, 8 tested to an end, 2
  dropped by measurement, merged 0. Network lane: the student ts900
  finished training 6 December, 7:54 pm. Week of 7 December so far:
  nothing written or tested yet.
  Updated 7 December, 7:12 am (pace routine): week of 7 December so
  far: search lane 0 written, 0 tested, merged 0 (no idea above what
  the bounds can show; see Search lane status). Network lane: the
  first student's test started (ts900 against main, GitHub #158 with
  twelve PC chunks queued); the second student's training queued for
  the PC's spare time.
  Updated 8 December, 7:15 am (pace routine): week of 7 December so
  far: 1 candidate written (ending-pawns, the endings fault; tests
  #161 and #162 running since 6:03 am), 0 tested to an end, merged
  0. Network lane: the first student FAILED (ts900: pooled -0.62 +/-
  1.62 after 51000 games); the second (tsw14) is trained and, by its
  rule, not tested; teacher-student in this form is closed.
  Updated 9 December, 7:35 am (pace routine): week of 7 December so
  far: 3 candidates written (ending-pawns, ending-draws,
  print-endings), 2 tested to an end, both FAILED (ending-pawns
  -5.64 and -0.78 at its two time controls, ending-draws about
  -3.0 pooled), merged 0; print-endings running (#167).
  Updated 9 December, 1:40 pm: 4 candidates written this week
  (tm-front added, #169 running); 2 tested to an end, merged 0.
  Updated 9 December, 4:10 pm: tm-pieces logged as planned (the
  fifth of the week; waits for #169); still 2 tested to an end,
  merged 0; print-endings (#170) and tm-front (#169) running.
  Updated 10 December, 7:05 am: week of 7 December so far: 5
  candidates written; 4 tested to an end (ending-pawns and
  ending-draws failed; print-endings and tm-front undecided at their
  caps, both with Ayman as decisions); merged 0; tm-pieces waits.
  Updated 10 December, 7:14 am: merged 2, both on Ayman's decision
  without a formal pass (tm-front, print-endings); tm-pieces coded,
  not started (it needs its moves-to-go form first).
  Updated 10 December, 7:36 am: tm-pieces running in both forms
  (#175, #176); week so far: 5 candidates written, 4 tested to an
  end, merged 2 (on Ayman's decision), 2 failed.
  Updated 11 December, 7:01 am (pace routine): week of 7 December:
  5 candidates written, 5 tested to an end: 3 failed (ending-pawns,
  ending-draws, tm-pieces), 2 undecided at their caps and merged on
  Ayman's decision (tm-front, print-endings); passed 0.
  Updated 11 December, 7:15 am: a sixth candidate of the week
  written and running: rep-history (#183, a no-worse test).
  Updated 11 December, 4:40 pm: rep-history PASSED and is merged.
  Week of 7 December: 6 candidates written, 6 tested to an end:
  passed 1 (rep-history, a no-worse test), merged 3 (rep-history by
  its rule; tm-front and print-endings on Ayman's decision), failed
  3 (ending-pawns, ending-draws, tm-pieces).
  Updated 30 December, 7:20 am (pace routine): week of 28 December so
  far: 2 candidate builds written (wideclip-main, shelf4 with eight
  ideas); wideclip-main tested at three clocks (8+0.08 failed, 30+0.3
  and 60+0.6 passed), contempt's first look read and set aside; 0
  merged. Main alone: 3 of 10 pairs.
  Updated 29 December, 7:35 am (pace routine): week of 28 December so
  far: 1 candidate build written (wideclip-main); the third shelf read
  (2 of 5 kept, 3 closed, no bundle); the one-byte network passed its
  slow gate against the wide one; 0 merged. Main alone: 2 of 10 pairs.
  Updated 28 December, 7:16 am (pace routine): week of 28 December, its
  first day: 0 candidates tested, 0 merged; the third shelf has 13 of 16
  matches in, the one-byte wide network is in its gates. (Last week's
  final count: 19 builds written, 7 merged, 6 dropped or closed, with
  exchange-reductions, -1.93 +/- 3.68.)
  Updated 27 December, 7:16 am (pace routine): week of 21 December, its
  last day: 19 candidate builds written (adding shelf3 and
  exchange-reductions); merged 7 (shelf-bundle, speed-steps, lto,
  attack-history, shared-net, opponent-worse, after-look); dropped or
  closed 5 (attack-lesser, attack-capture, eval-learning, retune-7, and
  the wide network by its own ten pairs, +10.9 +/- 11.7);
  exchange-reductions is queued for its test, the third shelf has 7 of
  16 matches in.
  Updated 26 December, 7:22 am (pace routine): week of 21 December so
  far: 17 candidate builds written (adding eval-learning,
  opponent-worse, retune-7's build and after-look); merged 7 (adding
  opponent-worse, #239 +4.14, slow-clock reading +1.16, and after-look,
  #241 +7.80, slow-clock reading +2.32, 2:13 pm); dropped or closed 4
  (attack-lesser, attack-capture, eval-learning, retune-7). Wide network: 9 pairs of 10 in (mean
  +7.3), the last one queued.
  Updated 25 December, 7:20 am (pace routine): week of 21 December so
  far: 14 candidate builds written; tested to an end: 7; passed and
  merged 5 (shelf-bundle, speed-steps, lto, attack-history,
  shared-net); dropped undecided 2 (attack-lesser, attack-capture);
  eval-learning is in test. Wide network: 8 pairs of 10 (mean +6.3).
  Updated 24 December, 4:20 pm (pace routine): week of 21 December so
  far: 13 candidate builds written; tested to an end: 4 (shelf-bundle
  #205, speed-steps on the PC, lto #223, attack-history #224), all four
  passed and merged; shared-net (#225) is playing; pgo and
  prefetch-columns closed without games. Wide network: 7 pairs of 10
  in (mean +8.9), pair 8 on the board.
  Updated 24 December, 7:18 am (pace routine): week of 21 December so
  far: 8 candidate builds written (adding speed-steps; wide-speed,
  wide-onebyte and the experiment branches are measurements, not
  candidates); tested to an end: 2 (shelf-bundle PASSED #205, +3.18
  +/- 2.18; speed-steps PASSED on the PC, +7.51 +/- 4.02 at [-4,
  1]); merged 2 (shelf-bundle on Ayman's yes of 23 December;
  speed-steps by its rule, 24 December). The second shelf's sixteen
  matches: fifteen in, the last running. Wide network: 7 pairs of 10
  in (mean +8.9). Not started: contempt's first look (queued for
  today), the one-byte training (waits for the graphics driver).
  Updated 23 December, 7:57 am (pace routine): week of 21 December so
  far: 7 builds written (shelf; shelf-bundle; contempt; lmr-180,
  tm-ahead, upcoming-rep and their switch build shelf2); tested to an
  end: 1 (shelf-bundle: PASSED, +3.18 +/- 2.18, waiting for Ayman's
  merge yes); merged 0. The first shelf's sixteen matches read (5 of
  8 picked, 3 closed); the second shelf's sixteen are running. Wide
  network: 6 pairs of 10 in. 4-core measurement: finished and read.
  Updated 22 December, 7:20 am (pace routine): week of 21 December so
  far: 2 builds written (shelf; shelf-bundle, the one candidate), 0
  tested to an end, 0 merged; the shelf's sixteen matches finished
  (one measurement: 5 of 8 ideas picked, 3 closed); the bundle's test
  #203 is running. Wide network: 5 pairs of 10 in. 4-core
  measurement: finished and read.
  Updated 21 December, 7:53 am: the shelf's sixteen matches started on
  GitHub (run #187 is match 0; #186 was its 600-game trial, not
  counted). They are one measurement of eight earlier ideas, not
  sixteen candidate tests.
  Updated 21 December, 7:14 am (pace routine): week of 21 December so
  far: 1 test build written (shelf: eight earlier ideas behind
  switches; no new candidate), 0 tested to an end, 0 merged. The wide
  network's step 2 has 4 pairs of 10 in and carries on after its
  look; the 4-core measurement is 140 of 160 games in.
  Week of 14 December: 1 candidate written (net-wide-main), 0 tested
  to an end, 0 merged; its gate passed (+7.8 against +5); one trial
  run of the test machinery (#185, not a candidate).
  Updated 20 December, 7:14 am (pace routine): week of 14 December,
  its last day: 1 candidate written (net-wide-main), 0 tested to an
  end, 0 merged. Its gate is passed (+7.8 against +5); step 2 has 3
  pairs of 8 in, not read. The 4-core measurement is 140 of 160
  games in.
  Updated 19 December, 7:14 am (pace routine): week of 14 December so
  far: 1 candidate written (net-wide-main), 0 tested to an end, 0
  merged. Its gate is passed (+7.8 against +5); step 2 has 2 pairs
  of 8 in, not read. The 4-core measurement is 120 of 160 games in.
  Updated 18 December, 7:15 am (pace routine): week of 14 December so
  far: 1 candidate written (net-wide-main), 0 tested to an end, 0
  merged. Its gate is passed (+7.8 against +5); step 2 has 1 pair of
  8 in, not read. The 4-core measurement is 60 of 160 games in.
  Updated 17 December, 7:20 am (pace routine): week of 14 December so
  far: 1 candidate written (net-wide-main), 0 tested to an end; its
  gate (400 games) is passed at +7.8 against +5, and its step 2, the
  pairs against the rated engines, starts tonight. Merged: 0. The
  4-core measurement is 40 of 160 games in.
  Updated 16 December, 7:12 am (pace routine): week of 14 December so
  far: 1 candidate written (net-wide-main), 0 tested to an end; its
  gate is 240 of 400 games in. The 4-core measurement is queued behind
  it (scripts approved 15 December).
  Updated 15 December, 1:15 pm: week of 14 December so far: 1
  candidate written (net-wide-main, a network; its gate is queued on
  the PC), 0 tested to an end.
  Updated 15 December, 7:12 am (pace routine): week of 14 December so
  far: 0 candidates written, 0 tested; nothing running. One
  measurement prepared (4 cores; waits for the approval).
  Updated 14 December, 7:12 am (pace routine): week of 14 December so
  far: 0 candidates written, 0 tested; nothing running. Park pending
  (Ayman, 13 December): after the Funplex tournament unless Scout's
  wide-network check is positive.
  Updated 13 December, 7:13 am (pace routine): week of 7 December,
  FINAL: 6 candidates written, 6 tested to an end: passed 1
  (rep-history, a no-worse test), merged 3 (rep-history by its rule;
  tm-front and print-endings on Ayman's decision), failed 3. One
  measurement besides (clock at the 40-moves control: no candidate).
  Updated 12 December, 7:15 am (pace routine): no change. Week of 7
  December, final unless something starts today: 6 candidates written,
  6 tested to an end: passed 1, merged 3, failed 3. Nothing is running
  and no candidate waits (Search lane status).
  Updated 11 December, 6:21 am (check-in): tm-pieces form A FAILED
  at 8+0.08 (-0.22 +/- 1.34 over 68000 pooled games); form B passed
  its no-worse test at 40/10 (+0.83). Week so far: 6 candidates
  written, 5 tested to an end, merged 2 (on Ayman's decision), 3
  failed.

### Speed profile on game positions (28 October; owner with the advisor)

After #38's lesson (dropping pruned quiets: 18% faster on game positions,
5.6% on the bench), the engine was profiled on 17 positions from
calibration games (150000 nodes each, callgrind, AVX2 build). Where the
instructions go: accumulator updates about 18% (inlined in the search),
search logic 12%, SEE 6.2% (bench 3.9%), move scoring 6.3%, quiet
history scoring 4.9%, evaluate 7.4%, move generation 6.5%, king
refreshes 3.3%, make_move 3.2%, memcpy 1.7%.

Three speed ideas from it, measured before any game (wall clock: 60 game
positions, 400000 nodes, both builds alternated, ratio new/old):
1. lazy-see: test a capture's SEE only when it comes up for search.
   Only 18% of the SEE calls are saved (most captures that are generated
   are reached), and the re-scan after a failed test costs more:
   instructions +0.5%. Dropped, no games.
2. quiet-later: generate quiet moves only after the hash move and the
   winning captures (38% of nodes cut off before any quiet move; only 6%
   have a quiet hash move). Instructions -3.7%, but wall clock -0.7% and
   -1.0% in two runs: fewer instructions, not faster. Dropped, no games.
   (It is also a textbook method, close to the deferred accumulator
   update dropped under the originality rule; that question is moot.)
3. quiet-skip: check late move and futility pruning before scoring the
   quiets. Same search; instructions -1.1%, wall clock +0.3%. Tested
   (Changes table).
Re-measured on game positions: lazy-noisy (20 October; bench timing
+2.3%, SPRT undecided +1.9) is 0.998 on game positions: no speed-up.
LESSON (skeptic check of "the bench understates speed about 3x"): it did
for #38's dropping, but not for lazy-noisy or quiet-later. The bench is
not reliably low or high; instruction counts are not time either. Judge
speed only by wall clock on game positions. What is left in the profile
is mostly the network (accumulator, evaluate, refreshes: about 30%) and
the search itself; no further large, original move-loop saving is in
sight, so the speed lane has less in it than the advisor's estimate
assumed.

### Speed profile (20 October; callgrind on bench, AVX2 build)

Instructions: search logic 20%, accumulator updates 13% (inlined in
negamax), move picking (selection scan) about 10%, quiet history scoring
8%, evaluate 8%, move generation 4%, SEE 4%, king refreshes 3.5%,
make_move 3%. Top 3 speed-ups:
1. Lazy quiet scoring: score quiets only when reached (most nodes cut off
   on the hash move or a capture). In speed-picker.
2. Drop pruned quiets from the list: after late-move or futility pruning
   the picker still scanned every remaining quiet for each capture left.
   In speed-picker. Together with 1: 11% fewer instructions per node,
   +5.6% nodes per second.
3. SEE computed twice for captures in quiescence (once to order, once to
   prune). Checked 20 October: reusing the ordering answer where it
   decides the pruning one keeps the bench identical (780879) but saves
   nothing (instructions +0.1%; timing +1.3%, within noise): the history
   lookup needed to reuse it costs as much as the SEE calls it avoids.
   Dropped before any games.
Not proposed: deferring accumulator updates until a node is evaluated (a
known technique elsewhere; dropped under the originality rule, as on 13
October).

| # | Test | Lane | Where | Status (15 October) |
|---|---|---|---|---|
| 1 | Merge combo (tm-control + nnue-simd) | search | - | DONE 15 October: v2 check passed (same bench 780879, 20 games, no errors); merged |
| 2 | Part A (tm-plan) gate test vs the new main, repeating 40/10, cap 12000 games | search | GitHub | FINAL: +0.71 +/- 3.40 after 10800 games at the cap (#21 + #22; one GitHub job lost; undecided, 0 time losses). Gate change 1 = gate LOSS by the rule fixed in advance; not merged, main kept. Gate change 2 (nnue-simd) won, so the Fable gate does not trigger. #21 alone: +2.72 +/- 4.55 after 6000 games. Started 15 October (SPRT #21). Version tested, fixed before any result: tm-plan with the new main merged in, so it keeps tm-control's 12% as well (part A added to main, nothing removed). Local check: 20 games at 40/10, 0 time losses |
| 3 | Calibration (5-Calibrate.bat) | search | PC CPU | owner, 15 October: now, on the main with combo (replaces the 14 October decision to wait for part A); part A needs its own calibration later |
| 4 | Quantisation check (Scout 14 October, idea 2): float vs integer eval gap | network | PC CPU or GitHub | Coder 2 to design |
| 5 | T1 (Coder 2's request): SPRT #23, net-wide2048-20261015-0709 vs main at 8+0.08: FAILED -29.76 +/- 4.16 after 9000 games (LLR -20.2, 0 time losses). Prediction self-play +15 to +45 (70% pass): badly wrong. By the time-odds ruler, 33% fewer nodes per second costs about -20 to -25 on its own, so the bigger network's better evaluation is worth only about 0 to +5 here; its held-out loss was only 1.3% lower. Eval-scale check (advisor, 16 October; 1505 positions from calibration games): 2048/1024 scale 0.99, mean |eval| 247 vs 240 cp, correlation 0.97: same scale, so scale mismatch does not explain the result. Verdict test at 30+0.3 (owner's rule: -5 to +5 there means one SPSA re-tune first; clearly negative closes the path) SPRT #24 at 30+0.3: FAILED -19.71 +/- 6.61 after 3000 games (LLR -4.93, 0 time losses): clearly negative, path closed (owner's rule). The deficit shrank from -30 to -20 at the slower clock, as a speed cost does, but not near zero. Review rule (owner, 15 October): Coder 2's first trained network did not pass, so the network work folds back into the Session. Started 15 October 6 PM. Local check: bench 781681, plays; 33% fewer nodes per second than main here. Loss check (Net-Loss.bat): held-out loss 0.0817 vs 1024's 0.0828, training loss 2.5% lower. Wide network (2048 neurons, same recipe as the 1024 run: 3.65B Leela positions, 600 superbatches, LR 0.001 cosine, WDL 0.5) | network | PC GPU, then GitHub SPRT | planned. Coder 2's prediction (logged before training): self-play +15 to +45, CCRL +5 to +25, about 70% chance to pass; speed cost -28% (AVX2 build). Owner's rule, fixed before training: if 2048 lands between -5 and +5 at 30+0.3, run one SPSA re-tune before the verdict; clearly negative closes the path. Session's review: test it at 8+0.08 and at 30+0.3 (a slower, bigger network is penalised more at a fast clock than at CCRL's 40/15, as with the 1024 net: +80 and +82); about 16 epochs over 3.65B positions for twice the weights, so under-training is the main risk |

## PC queue

One heavy job at a time on the PC; Ayman decides the order. Coder 2
requests PC time in NETWORK.md; the Session adds it here.

| # | Job | Owner | Hours | Status (15 October) |
|---|---|---|---|---|
| 1 | Quantisation check, step 1 (tools/net/Quant-Check.bat; reviewed by the Session 15 October: deletes nothing, writes only sprt\coder2) | Coder 2 | under 1 | next; Coder 2's prediction: mean gap 4-8 cp, 95th percentile 10-16 cp |
| 2 | Calibration of the new main, combo merged (5-Calibrate.bat) | Session | about 2.5 | DONE 14 October: about 3482 (+16) |
| 3 | Wide network, 2048 neurons (tools/net/Wide-Network.bat; reviewed by the Session 15 October: deletes only its own unshuffled .raw parts in sprt\coder2\data, peak disk about 150 GB, touches nothing of the Session's) | Coder 2 | about 20 (GPU) + 2-3 (CPU) | after 2; owner said go. No calibration or SPRT on the PC meanwhile. Coder 2 compares the training loss at superbatch 300 with the 1024 run and reports; if 2048 is not clearly ahead, Ayman may stop it. Loss comparison script tools/net/Net-Loss.bat (reviewed: deletes nothing), run after training |

| 5 | Control run: main's recipe unchanged, new random start, same data files as 4 (tools/net/Control-Network.bat; same script as 4; advisor and owner, 18 October) | Session | about 5 (GPU) | next GPU job after 4, whatever 4 gives. Measures run-to-run noise; prediction: self-play vs main within +/- 10 (nobody knows; this run is the measurement) |
| 4 (result) | 16 king buckets: FAILED, SPRT #28/#29/#31, -2.10 +/- 2.85 after 18000 games (screen +18 +/- 19; held-out loss -0.27%). Not merged. Head-to-head vs the control follows the control's extended test (NETWORK.md 6) | Session | - | done 19 October |
| 4 | 16 king buckets (tools/net/Dry-Run-KB16.bat, then KB16-Network.bat; owner's decision 18 October; reviewed by the Session: deletes only its own dry-run folder, converts nothing, writes only sprt\coder2) | Session | 5-8 (GPU) | ready. Runner jobs wait while it trains (the runner starts nothing while a trinity* program runs). Prediction and gates: NETWORK.md section 6 (self-play -8 to +10, central +2; about 30% to pass) |

Gates for the new-data network (owner, 16 October, before the run):
1. Dry run of every stage first (tools/net/Dry-Run-New-Data.bat, about 2
   minutes).
2. After training: held-out loss (Net-Loss.bat) at least 0.3% better than
   main's network (0.0828 -> 0.0825 or lower; owner chose 0.3% over 1% on
   16 October, before the run); then 400 quick games on
   GitHub at 8+0.08, stop if the estimate is -10 or worse; only then the
   full SPRT.
3. Training length: the 1024 run trained in about 5 hours (checkpoint
   times); the 2048 run took 9.6 hours. Expect about 5-6 hours plus 1 hour
   of conversion.
Result (17 October): trained 5.0 h on 5.6B positions (branch
net-data1024-20261016-1554). Gate 2a PASSED: held-out loss 0.08232 vs
main's 0.08276 (-0.54%, inside the predicted 0.3-0.8%; the 2048 net was
-1.3% but 33% slower). Training loss on the first file's positions is
slightly worse (0.02589 vs 0.02564), as expected with fewer passes over
them. Gate 2b: 400 games at 8+0.08 on GitHub, SPRT #25.
Note on the gate (advisor, 17 October): the first proposal was 1% (about
0.0819); the owner set 0.3% (0.0825) on 16 October, before training
started (commit b4003df, which the run itself built from). So the network
passes the gate in force, not the 1% first proposed; at 1% it would have
stopped here. Rule from now on (owner, 17 October): held-out loss at least
1% better than main's for networks slower than main, at least 0.3% for
networks of the same speed.
Full SPRT cap for this network (owner, 17 October, before #25 finished):
at most 18000 games at 8+0.08 (two GitHub runs); undecided at the cap =
not merged.
Gate 2b PASSED: -2.61 +/- 19.05 after 400 games (SPRT #25, 0 time
losses). Full SPRT started 17 October 9:06 AM as #26.
RESULT: SPRT #26 FAILED, -10.85 +/- 4.08 after 9000 games (LLR -8.05,
0 time losses). Not merged. Eval scale checked (1504 positions from
calibration games): new/main 1.00, so not a scale problem. Prediction
(self-play +3 to +12) wrong in sign.
Lesson: held-out loss on Trinity's games did not predict playing strength
twice in a row (2048 net: -1.3% loss, -30 Elo; this one: -0.54% loss,
-11 Elo). The loss gate can stop bad runs early but cannot pass good ones;
only games decide. Every network attempt since the 1024 run (9 October)
has failed: refinements, averaging, 2048, more data.
4. The 117 GB in sprt\coder2\data (big-1..4.data) are the first Leela
   file's 3.65B positions, the same ones main's network trained on; this
   run reuses them, so they stay.

## Time losses before 1.1 (17 October 2026)

Calibration of 14 October: Trinity lost 9 games on time in 4000 (1.0.0: 3).
All 9 were long games (53-96 moves), 8 of them already lost or drawn on
the board, ending with overruns of 2 to 103 ms. Rebuilding the clocks from
the PGN: in every one Trinity had played for many moves with only a few
tenths of a second left. Cause: in sudden death the plan spends t/25 plus
3/4 of the increment, so at 10+0.1 the clock settles near 0.6 s; the 12%
from tm-control lowers that to about 0.35 s. At 14 games at once on the
PC, a delay of 0.1 s then forfeits. Move Overhead was only 10 ms.
Fix, branch tm-reserve: with the clock under 10 increments, spend half
the increment and skip the 12% (the clock settles near 1 s); Move
Overhead default 30 ms. Bench unchanged.
Local stress test (3+0.05, 8 games at once on 4 cores, 400 games): 0 time
losses for either side, so the failure did not reproduce here; Elo
-21.7 +/- 19.9 (noise or a real cost, to be settled by #27).
PC calibration of tm-reserve (17 October, 4000 games): 0 time losses
(14 October main: 9), so rule (b) is met. Rating about 3471 against
main's 3482 (-11; the difference of two calibrations has about +/- 10 of
noise, but all four opponents were lower by 6 to 16). #27 decided the
strength question: -0.85 +/- 3.71 after 9000 games (undecided, 0 time
losses). Both rules met (Elo estimate -2 or better; at most 5 time
losses): MERGED 17 October. The time-loss condition for 1.1 is met. The
calibration's -11 against main stays a watch item for the next
calibration.
The sensitive check (advisor), all 4000 games each, book moves skipped:
moves started with under 0.3 s on the clock fell from 2.03% (14 October)
to 0.32% (tm-reserve), six times fewer; under 1 s 8.74% -> 7.89%. Time
use otherwise unchanged (12% unused at game end; opponents 7-8%).
Decision rule, fixed before results: merge tm-reserve only if (a) SPRT #27
(9000 games at 8+0.08) gives an Elo estimate of -2 or better, and (b) a PC
calibration of the branch shows at most 5 Trinity time losses in 4000
games (changed from 3 on 17 October, before any result: with a true rate
of 3, "at most 3" fails a working fix about 35% of the time; "at most 5"
passes it about 92% of the time and still catches an unchanged rate of 9
about 88% of the time). Target before 1.1: no more than 1.0.0's rate.
More sensitive check (advisor): share of Trinity's moves started with
under 0.3 s on the clock, before (calibration of 14 October) and after
(18-Time-Use.bat now prints it). Baseline from the 949 lost games of 14
October: 4.07% of Trinity's moves started under 0.3 s (opponents 2.00%),
13.95% under 1 s (opponents 12.29%). The tool now skips book moves (they
were counted as moves that earn the increment, which overstated clocks;
earlier time-use figures carry that small bias).

## Parked ideas

Note for the talk after 1.2 (Session, 29 November; nothing is reopened
by this, both items are Ayman's): Scout measured on 29 November that
the 2048 network is about +30 per node better than the 1024 one (the
October post-mortem had said about 0). (a) That is the premise the
teacher-student idea below rests on, and it is now measured instead of
doubted; its prediction of 17 October stands unrevised (self-play +5 to
+15, 55% to pass), and its open risk is unchanged: the training targets
are already deep-search scores, which a wider network's static eval may
not improve on. (b) A wider network itself stays closed; if it is ever
tried again its gate is a fixed-nodes match in the cloud first (+50 per
node for 2048 neurons, +30 for 1536; NETWORK.md, section 4).

UNPARKED 3 December 2026 (Ayman, 9:13 am: "lets start teacher-student").
Prediction (-8 to +10, 25% to pass), disk and script: section "Plan
after 1.2", table B and the notes under it. The text below is the entry
as it stood while parked.

**PARKED (not started; Ayman's decision, 17 October 2026): idea 6,
teacher-student.** Use the existing 2048 network (held-out loss 1.3% below
main's 1024, but 33% slower) to re-score the training positions, then
train a 1024 network on those scores: the better judgement without the
speed cost. Distillation is standard machine learning, not taken from any
engine. Replaces the self-play idea parked earlier the same day.
Why not self-play data: it was already tried. Networks #1 to #4 (30
September - 3 October) were trained on Trinity's own self-play games
(3-Generate-Training-Data.bat: 5000 nodes per move, about 120M
positions; README: "Trained first on Trinity's own games"). Switching to
Leela data gave +218 in self-play and +169 on the CCRL scale (network #5),
so self-generated data at this strength is far worse than Leela's.

Skeptic review before un-parking (Session, 18 October, owner said "go"):
(1) the training labels are already deep engine scores (the Leela data's
scores), far stronger than any static network; re-scoring with the 2048
network's static eval would replace good labels with weaker ones, so the
only gain left is distillation's "easier target", typically a fraction
of the teacher's 1.3% held-out edge; (2) held-out loss did not predict
Elo twice (2048: -1.3% and -30; more data: -0.54% and -11), so even a
student that inherits part of the edge is a coin flip; (3) disk: a
re-scored copy of the 3.65B positions needs another 117 GB (125 GB free).
Estimate if built: self-play -10 to +8, about 15-20% to pass. Put back to
the owner with the alternative below before any work.

**PARKED with a trigger (19 October): best of several random starts**
(Scout, scout/2026-10-19.md). Train the best recipe with 3-4 weight seeds,
keep the best on about 2000 games each, confirm with a fresh SPRT.
Taken up if the control's extended test (about 3000 games) shows -8 or
worse against main; dropped if within +/- 4 (NETWORK.md section 6). Taken up 19 October (control -9.7); with
three runs (0, -9.7, -0.2) the spread is about +/- 5.5, so its value is
small: it ends with KB16-Seed2 unless Seed2 passes against main.

## Proposed (not yet run)

| Idea | Predicted self-play | Predicted CCRL | GPU time |
|---|---|---|---|
| 1. Fresh Leela positions (next 1B, not re-used) | +10 to +25 | +5 to +20 | ~35 min (+25 min CPU conversion) |
| 2. King input buckets + horizontal mirroring | +20 to +40 | +10 to +30 | ~45-60 min |
| 3. Cosine LR to a low final value + WDL ramp in stage 2 | +5 to +15 | +0 to +10 | ~26 min |
| 4. Drill Trinity's biggest disagreements with Leela (quiet positions only: no check, quiet best move, qsearch = static eval; Leela's score agrees with the game result; top ~20% by abs(Trinity - Leela)) | -5 to +15 | -5 to +10 | ~30 min + CPU selection pass |
| 5. Drop contradictory labels (Leela > +3 pawns but lost, or < -3 but won) | +0 to +10 | +0 to +5 | ~35 min + conversion |
| 6. Teacher-student distillation (large GPU net re-scores positions for the fast net) | +5 to +25 | +0 to +15 | several hours + re-scoring |
| 7. Syzygy tablebases (3-4-5 piece) | small in self-play | +5 to +15 | engine work; library decision pending |
| 8. Multi-threading: test 4 threads vs 1, fix scaling if weak | n/a (1 thread) | +60 to +100 on the 4-CPU list only (CORRECTED 22 November, advisor: on CCRL 40/15 a 4CPU entry rates only about +20 to +30 over the same engine's 1CPU entry; our +99.6 is self-play at 10+0.1) | none; PC games at 4 threads |
| 9. Time management for repeating 40/15 | small at 8+0.08 | +5 to +20 | none; 40/20 calibration |
| 10. Second Leela file + longer 1024 (or wider) training | +15 to +40 | +10 to +25 | 3-4 days; needs ~200 GB free (PC has 93) |
| 11. Batch of small search ideas, GitHub SPRT | +2 to +5 each | +10 to +15 for ten | none |

## Calibrations

CCRL, weekly check of 26 December (ccrl/2026-12-26.md; list of 24
December; read by the Session itself at 8:12 am): "Trinity 1.0.0
64-bit" 3513 +/- 19 after 516 games (44 wins, 71 losses, 401 draws,
47.4%), rank 88-89. "Trinity 1.2.0 64-bit" 3502 +/- 42 after 105 games
(14 wins, 8 losses, 83 draws, 52.9%), no rank number. Rank 50: 3578;
rank 45: 3585; rank 55: 3572; 14 of the 21 entries at ranks 40-60 are
4CPU entries. 1.0.0 is 65 below rank 50, 1.2.0 76 below. Calibration
opponents unchanged.
GOAL TRACKING (rule 1): THE TWO READINGS NO LONGER FIT TOGETHER. Our
PC at 40/300: 1.2.0 over 1.0.0 +51 +/- 18. CCRL: -11 +/- about 46. They
are 62 apart, their margins together about 49. CCRL's is the one that
counts. Not proof yet (105 games, nearly all tournament games), but
our estimate of main's distance to rank 50 must not be quoted without
it.

CCRL, weekly check of 19 December (ccrl/2026-12-19.md; list of 18
December; read by a separate session at 7:13 am, recorded by the pace
routine at 7:27 am): "Trinity 1.0.0 64-bit" 3514 +/- 19 after 504 games
(44 wins, 67 losses, 393 draws, 47.7%), rank 86-87 on the
best-versions list (a week ago 3513 +/- 19, 492 games, rank 83): the
rating has not moved in three weeks; the rank fell three places
because entries above her changed. "Trinity 1.2.0 64-bit": 3505 +/- 55
after 60 games (7 wins, 7 losses, 46 draws, 50.0%; average opponent 1
below it), on the complete list only, no rank number; the
best-versions list still shows 1.0.0, the higher of the two by 9.
Rank 50: 3578 (Rebel 16.3 4CPU, alone; last week 3577); rank 45: 3584;
rank 55: 3570; 14 of the 21 entries at ranks 40-60 are 4CPU entries.
1.0.0 is 64 below rank 50, 1.2.0 73 below (+/- 55). Calibration
opponents on this list: akimbo 3473, Patricia 3487, Bread 3519, Prune
3543, Hobbes 3610 (the script has 3474, 3488, 3522, 3543, 3612:
differences of 0 to 3, left as they are). 4CPU entries among them:
Hobbes 4.0 3636 (+26 over its own 1-CPU entry); Patricia 5.1 and
Prune 4.0.1 have none.
GOAL TRACKING (rule 1), the same two readings as last week, further
apart:
(a) Our own estimate: 1.0.0's CCRL rating plus main's gap over 1.0.0
at the slowest clock measured here. Main's twelve runs at 40/300 (160
games each, 29 November to 18 December): mean 3560 (3531 to 3575);
1.0.0's three: mean 3507; gap about +53. 3514 + 53 = about
3567, which is 11 below rank 50.
(b) CCRL's own number for 1.2.0: 3505 +/- 55 on 60 games, 9 BELOW
1.0.0 (margin of that difference about 58) and 73 below rank 50.
Skeptic: (b) is the one that counts, and it is no longer only a
tournament of eleven engines: 26 opponents now. Our gap of about +53
at home sits just outside what CCRL's 60 games allow (-9, 58 either
way). The plain reading is that most of the gain measured at home has
not shown on CCRL's list so far, and that the distance to rank 50 is
nearer 64 to 73 than 11. Main is 1.2.0 plus three small December
merges, so this holds for main too. The 4-core arithmetic is
unchanged: 3514 + 44 = about 3558 against 3578. Nothing new to decide:
the review (11 January, or when the round ends) is where this is
weighed, and the lesson for a park note stands (home calibration
overstated 1.2.0's gain).

CCRL, weekly check of 12 December (ccrl/2026-12-12.md; list of 11
December; read by a separate session at 7:13 am, recorded by the pace
routine): "Trinity 1.0.0 64-bit" 3513 +/- 19 after 492 games (44 wins,
65 losses, 383 draws, 47.9%), rank 83 on the best-versions list (a week
ago 3513 +/- 20, 480 games, rank 82): unchanged for two weeks.
"Trinity 1.2.0 64-bit" is on the complete list for the first full
week: 3512 +/- 81 after 29 games (4 wins, 5 losses, 20 draws, 48.3%;
average opponent 11 above it), no rank yet; the best-versions list
still shows 1.0.0, the higher of the two by 1 point. All 29 games are
against the eleven engines of the tournament "Heimdall and the Rarog"
(an increment clock). Rank 50: 3577 (Minke 7.0.0, one core, tied 50-51
with Velvet 8.1.1 4CPU; last week 3577); rank 45: 3584; rank 55: 3569;
16 of the 21 entries at ranks 40-60 are 4CPU entries. 1.0.0 is 64
below rank 50, 1.2.0 65 below (+/- 81). Calibration opponents on this
list: akimbo 3473, Patricia 3489, Bread 3519, Prune 3543, Hobbes 3610
(the script has 3474, 3488, 3522, 3543, 3612: differences of 0 to 3,
left as they are).
GOAL TRACKING (rule 1), two readings that do not yet agree:
(a) Our own estimate: 1.0.0's CCRL rating plus main's gap over 1.0.0 at
the slowest clock measured here. All 40/300 runs (160 games each):
main 3574, 3559, 3566, 3558 and 3575 (29 November to 11 December; the
last with the three merges of 10 and 11 December), 1.0.0 3508, 3517
and 3497: gap of the means +59 +/- about 18 (the three same-night or
next-day pairs: +66, +42, +78). 3513 + 59 = about 3572, which is 5
below rank 50, +/- about 26 (a week ago 3562, 15 below).
(b) CCRL's own number for 1.2.0: 3512 +/- 81, level with 1.0.0 and 65
below rank 50. On 29 games it cannot tell +0 from +59: the two
readings are 60 apart and the margins together are about 85.
Skeptic: (b) is the one that counts, and it narrows by itself (about
+/- 45 at 100 games, +/- 31 at 200). If it stays near 3512 as games
come in, our gap of +59 does not carry over to CCRL's list and the
true distance to rank 50 is nearer 60 than 5; her 17.5 of 37 in the
tournament (opponents averaging about 3525) points that way more than
the other. Nothing to decide on it today; it is the number to watch
each Saturday.

CCRL, weekly check of 5 December (ccrl/2026-12-05.md; list of 4
December): "Trinity 1.0.0 64-bit" 3513 +/- 20 after 480 games (45 wins,
60 losses, 375 draws, 48.4%), rank 82 on the best-versions list (a week
ago 3517 +/- 20, 438 games, rank 79; the 42 new games were 2 wins, 8
losses, 32 draws). A move of 4; three weekly lists within 9 of each
other (3522, 3517, 3513), slipping a little each week. Trinity 1.2.0 is
NOT on the list yet (published 2 December). Rank 50: 3577 (Minke 7.0.0,
one core, tied with Velvet 8.1.1 4CPU; last week 3574); rank 45: 3582;
rank 55: 3569; 16 of the 22 entries at ranks 40-60 are 4CPU entries.
1.0.0 is 64 below rank 50 (57 last week). Calibration opponents on this
list: akimbo 3473, Patricia 3489, Bread 3519, Prune 3543, Hobbes 3609
(the script has 3474, 3488, 3522, 3543, 3612: differences of 0 to 3,
left as they are).
GOAL TRACKING (rule 1, an estimate): 1.2.0 = 1.0.0's CCRL rating plus
its gap over 1.0.0 at the slowest clock measured here (40/300: +49 +/-
16): 3513 + 49 = about 3562, which is 15 below rank 50 (a week ago 3566
against 3574, 8 below; by the direct reading of the four 40/300 runs,
3563 +/- 10, it is 14 below). The line rose by 3 and the anchor fell by
4. In words: within the noise (about +/- 16 to 25 on this gap) still
near rank 50, but now more likely a little below it than level; not
shown above it. The first real reading comes when CCRL lists 1.2.0.
Next check: Saturday 12 December.
CCRL, weekly check of 28 November (ccrl/2026-11-28.md; list of 27
November): "Trinity 1.0.0 64-bit" 3517 +/- 20 after 438 games (43 wins,
52 losses, 343 draws, 49.0%), rank 79 on the best-versions list (a week
ago 3522 +/- 26, 262 games, rank 76-78; the 176 new games, many of them
the tournament's, were 9 wins, 22 losses, 145 draws). A move of 5, well
under the 20 that would need a line of its own; the rating is settling
(the top-100 goal counts as met once it is ranked and settled: ranked
since 21 November, and two weekly lists within 5 of each other). Rank
50: 3574 (JustBot 0.5.0, one core, tied with Revenge 4.0 4CPU); rank
45: 3579; rank 55: 3568. One-core entries hold places down to 3574 at
rank 49-50, so the top-50 line on one core is 3574. 1.0.0 is 57 below
it. Calibration opponents on this list: akimbo 3473, Patricia 3489,
Bread 3521, Prune 3544, Hobbes 3607 +/- 21 (400 games; the script has
3474, 3488, 3522, 3543, 3612: differences of 1 to 5, left as they are
until a script change is due anyway).
GOAL TRACKING (rule 1, an estimate): main = 1.0.0's CCRL rating plus
main's same-night gap over 1.0.0. At 40/60: +74 +/- 22 (17 November)
and +58 +/- 19 (23 November, Hash 256; about +62 on the four common
opponents), together about +66 +/- 14: about 3583, 9 above rank 50. At
10+0.1: +112 +/- 8 on 27 November (five opponents; +117 on the four
common ones; +113 on 20 November): about 3632. Skeptic, and the point
to watch: the gap shrinks as the clock gets slower (+115 at 10+0.1,
about +66 at 40/60), and CCRL's clock is several times slower again
than 40/60, so the true figure on CCRL's list is more likely below
3583 than above it: about level with rank 50, not shown to be above
it. One measured reason (Scout, 29 November): part of main's lead is
speed. By the speed check 1.0.0 runs at 80% of main's speed, about 0.3
of a doubling, worth about +35 of the +115 at the fast clock (about 100
a doubling there) and only a few points at CCRL's (where 4 CPUs are
worth +20 to +30). Second sign that our fast-clock numbers flatter: Hobbes (CCRL 3607)
holds main to 34% at 10+0.1 and 38% at 40/60, which by itself would
put main at 3494 and 3529; either Hobbes is much stronger at fast
clocks than at CCRL's, or main is weaker at CCRL's than our pool says;
the first is likelier (main's score against it rises with the clock),
but it is the same warning. To measure the trend instead of guessing
it, a 40/300 pair (five times slower than 40/60) is queued for the
free nights before the freeze (Planned, below). Next check: Saturday
5 December.
PC work, 22-28 November (runner log, by the day a job ended): 5.1, 0,
4.9, 0.1, 2.4, 10.2, 8.1 hours; about 4.4 hours a day on average (the
week's nights went to the tablebase measurement, two calibration pairs
and the speed check).
CCRL, weekly check of 21 November (ccrl/2026-11-21.md; list of 21
November): "Trinity 1.0.0 64-bit" 3522 +/- 26 after 262 games (50.8%),
now RANKED 76-78 on the best-versions list (a week ago: 3527 +/- 42, 100
games, not ranked). The top-100 goal counts as met once this rating is
settled (CLAUDE.md rule 1); 262 games is not yet settled. Rank 50: 3573
(rofChade 3.1 4CPU); rank 45: 3579; rank 55: 3568; 14 of the 21 entries
at ranks 40-60 are 4CPU entries. GOAL TRACKING (rule 1, an estimate):
main's CCRL-scale estimate = 1.0.0's CCRL rating plus main's same-night
gap over 1.0.0: at 40/60 (closer to CCRL's 40/15) +74 +/- 22 (wdl25-900,
17 November) gives about 3596, which is 23 above rank 50; at 10+0.1, +113
+/- 9 (20 November) gives about 3635. Skeptic: the conversion assumes
our gaps carry over to CCRL's scale one to one; for 1.0.0 our own
estimate sat about 50 below CCRL's, so the scales may differ in stretch,
not only in offset; and 1.0.0's anchor is still +/- 26. So: probably
near or a little above rank 50 for main, not shown. CCRL's conditions
(about.html): 40/15 equivalent, 256 or 512 MB hash (4CPU engines up to
4x), 4-6 piece tablebases, generic book of at most 12 moves, pondering
off. Our tests use 16 MB hash and 3-4-5 piece tables: the hash-size
check (Planned) should use 256 MB. Next check: Saturday 28 November.
4 CPUs (advisor's correction, 22 November, from the same list): engines
rated both ways gain +21 to +31 from 4CPU (Stockfish 19 +21, Reckless
0.9.0 +23, Berserk 14 +27, Alexandria 9.0.0 +28, Obsidian 16.0 +31), not
the +80 to +100 our own 4-thread games gave (self-play at a fast clock
stretches it). Any CCRL-scale estimate of a 4CPU Trinity uses +20 to
+30. One-core engines hold ranked places down to about 3575, so the
top-50 line on one core is about 3575: main's 40/60 estimate (about
3596) is about 20 above it, inside the anchor's +/- 26.
PC work, 14-21 November (runner log, by the day a job ended): 1.0, 6.7,
0, 20.7 (the 7.3-hour wdl25-900 part that began on the 16th counts on
the 17th), 5.0, 0, 2.4, 2.3 hours; about 4.8 hours a day on average.

CCRL ANCHOR (weekly check, 14 November; ccrl/2026-11-14.md): the CCRL
40/15 list of 13 November rates "Trinity 1.0.0 64-bit" 3527 +/- 42 after
100 games (21 wins, 9 losses, 70 draws, 56.0% against an average
opponent 40 lower; opponents from Viridithas 20.0.0, 3611, to Askaig,
3396). It is in the complete list but not yet ranked; at 3527 it would
sit at about rank 73-74 (the goal, top 100, is about 3455). Our own
estimate for 1.0.0: 3466 by day (12 October), 3478 on the runner (10+0.1).
CCRL is 49 to 61 higher: more than the 20 the advisor set as the mark,
so said plainly; but with 100 games CCRL's own error is +/- 42, so the
difference is about 1.2 of its sigmas and may shrink as games are
added. Kept as the provisional anchor (runner rule 13): main's latest
same-night gap over 1.0.0 (long900, +102 +/- 9, 4 November) would put
main near 3630 on the CCRL scale, but that conversion is only as good as
the 100-game anchor. The forecast is re-scored when the rating settles
(the double gauntlet is still adding games). Next check: Saturday 21
November; it also reads, once, the testers' stated conditions for the
40/15 list (hash, book, tablebases, threads) if the site publishes them,
for the 1.2 pre-release checks (Scout, 16 November).

40/60 pair of 14-15 November (advisor's fallback; the advisor's prior,
written in the note before the run: gap +70 to +100): main (long900)
3577 at 40/60 (2026-11-14-02), +67 +/- 21 over 1.0.0 with the 1.0.0
"reference from 23 October" (3510); just below the prior. 1.0.0's own
40/60 (2026-11-14-03) did not fit before 6:55 am and is still queued; a
same-night pair is still owed before the freeze (advisor's release
note, item 5).

| Date | main | akimbo 3474 | Simbelmyne 3193 | Inanis 3046 | Estimate |
|---|---|---|---|---|---|
| 2026-10-02 | net #3 (bench 920942) | 10.95% | 61.95% | 79.00% | 3238 |
| 2026-10-03 | net #4 (bench 945619) | 10.95% | 63.65% | 79.25% | 3242 |
| 2026-10-03 | net #5 (bench 705171) | 34.40% | 85.90% | 93.15% | 3411 |

From 4 October 2026 the opponents changed (rule 2: keep scores within 25-75%).

| Date | main | akimbo 3474 | Patricia 3487 | Bread 3522 | Prune 3543 | Simbelmyne 3193 (dropped) | Estimate (in-range opponents only) |
|---|---|---|---|---|---|---|---|
| 2026-10-04 | net #6 (bench 689648) | 35.10% -> 3367 | 36.55% -> 3391 | 36.15% -> 3423 | 28.55% -> 3384 | 87.25% (out of range) | about 3390 (script, all five: 3402) |
| 2026-10-05 | fresh net + Syzygy 3-4-5 for all engines (bench 735643) | 34.25% -> 3361 | 32.90% -> 3363 | 33.80% -> 3405 | 27.45% -> 3374 | - | about 3377 |
| 2026-10-05 | same + faster tablebase probing (TT storage, no FEN) | 34.95% -> 3366 | 34.25% -> 3374 | 33.95% -> 3406 | 26.75% -> 3368 | - | about 3379 (no measurable change: the slowdown cost little) |
| 2026-10-06 | king buckets (bench 550859) | 39.00% -> 3396 | 36.00% -> 3387 | 36.70% -> 3427 | 27.20% -> 3372 | - | about 3396 |
| 2026-10-09 | SPSA-tuned search (bench 637984) | 38.65% -> 3394 | 36.85% -> 3393 | 36.20% -> 3424 | 28.65% -> 3384 | - | about 3399 |
| 2026-10-10 | 1024-neuron network (bench 626889) | 44.90% -> 3438 | 42.95% -> 3438 | 44.50% -> 3484 | 34.80% -> 3434 | - | about 3449 (6 games lost on time in 4000, worth watching) |
| 2026-10-10 | same, at repeating 40/20 (300 games per opponent) | 48.17% -> 3461 | 47.33% -> 3468 | 48.67% -> 3513 | 40.67% -> 3477 | - | about 3480 (+/- 11); 0 games lost on time in 1200. Higher than at 10+0.1, not yet explained |
| 2026-10-12 | release 1.0.0: + unsure-1024 + SPSA re-tune (bench 780879) | 47.00% -> 3453 | 45.75% -> 3458 | 45.80% -> 3493 | 38.45% -> 3461 | - | about 3466 (+17 over 3449; predicted +1 to +13). 3 games lost on time by Trinity in 4000 |
| 2026-10-14 | main with combo merged: tm-control + nnue-simd (bench 780879) | 49.05% -> 3467 | 47.60% -> 3471 | 48.95% -> 3515 | 40.45% -> 3476 | - | about 3482 (+16 over 3466; predicted +5 to +12, lowered to +2 to +8 after #19). All four opponents up 13-22. 9 games lost on time by Trinity in 4000 (1.0.0: 3), worth watching |

### First runner calibrations (queued 17 October 2026, predictions written first)

Run by the PC job runner, overnight or after 30 idle minutes (CLAUDE.md,
runner rules 11-12). Same PC, opponents, book, Syzygy and 10+0.1 as before.

| Job | What | Prediction | Pass rule | Result |
|---|---|---|---|---|
| 2026-10-18-11 | release 1.0.0, 200 games (plumbing check) | about 3466 | within +/- 35 (200 games: 1 sigma about 16) | 3472 (+/- 27): PASS. 9 minutes, all four opponents played |
| 2026-10-18-12 | release 1.0.0, 4000 games (known answer) | 3466 | within +/- 20 (two 4000-game runs differ by about 10 at 1 sigma, so the advisor's +/- 10 would fail a correct runner about 1 time in 3) | 3478 (+/- 6): PASS, +12 over 3466. Per opponent vs 12 Oct: akimbo 3454 (3453), Patricia 3469 (3458), Bread 3510 (3493), Prune 3481 (3461): all four up, so part of the +12 may be the conditions (overnight, PC otherwise idle) rather than noise. Compare runner results with runner results |
| 2026-10-18-13 | main (= tm-reserve merged), 4000 games | about 3476 (3471 and 3482 measured this week) | for information; a result under 3456 would repeat the watch item (-11 on 17 Oct) | 3492 (+/- 6). Same-night gap over 1.0.0 (3478): **+14 +/- 8.5** (rule 13). The absolute prediction (3476) was 16 low, the same conditions shift as 1.0.0's; the gap matches the daytime chain (+16 combo, then -11 tm-reserve, i.e. +5 to +16). Watch item closed: tm-reserve did not lose strength |

17 October, 5:46-5:49 pm: all three FAILED within a minute, before any game: the approved scripts' housekeeping tried to tidy `data\prepared` through the read-only link and could not even list it. No measurement; queued again as 11-13 after the approval of dabb545 (18 October, about 12:50 am). Also, job 07 started while Ayman was at the PC: the idle check took "No User exists" (what quser tells the background account) as idle. Both fixed (scripts: no housekeeping of linked folders under the runner; runner: unknown idle time means wait for 11 pm). The read-only wall did its job: the scripts could not touch Ayman's data.

### Runner analysis jobs (queued 18 October, predictions written first)

| Job | What | Prediction | Result |
|---|---|---|---|
| 2026-10-18-14 | time use, the three runner calibrations of 18 Oct | main: under 0.3 s about 0.3-0.6% of moves (tm-reserve by day: 0.32%), at most 5 time losses in 4000; 1.0.0: about 2% (by day 2.03%) | main (03:29 run): 0.06% of moves under 0.3 s (better than predicted 0.3-0.6%), 6.29% under 1 s; 0 time losses in 4000. 1.0.0 (01:07 run): 0.51%, not the predicted ~2% (by day 2.03%): the idle overnight PC clearly helps 1.0.0's clock too; 0 time losses in 4000. Opponents 7.2-7.6% under 0.3 s. Prediction for main: PASS (better); for 1.0.0: MISS (4x fewer) |
| 2026-10-18-15 | loss forensics, main's runner calibration (800 losses, 4x the usual sample) | close to 1.0.0's mix of 13 Oct: gradual 60-75%, search 15-25%, evaluation 4-10%, time 1% or less (fewer than 1.0.0 after tm-reserve). Stockfish referee only if copied into the runner's clone; otherwise Trinity judges itself and the mix is less reliable | 800 of 876 losses, Stockfish referee, 13 minutes (not the expected ~2 h). Gradual 75% (top of 60-75%), search 16% (low end of 15-25%), evaluation 6.5%, time 0% (predicted 1% or less), lost from the book 2%. Inside the prediction on every line. Search mistakes: median time ratio 0.77 (128 cases), again the base rate, so not under-thought. Gradual losses' worst moves at 10x time: search 568 / evaluation 487 |

### Slower time control on the runner (owner's decision, 18 October)

40 moves in 60 s, repeating (about 4x the time of 10+0.1; CCRL plays 40/15
on its own hardware). 480 games per version per night (60 rounds x 4
opponents, about 2 h each), main and 1.0.0 the same night; nights are
pooled until the gap's error is under about +/- 10.

| Job | What | Prediction | Result |
|---|---|---|---|
| 2026-10-18-16/17 | main and 1.0.0 at 40/60, 480 games each | gap over 1.0.0 +5 to +15 (+14 at 10+0.1; time-management gains may shrink with more time); one night is about +/- 21, so no verdict before 3 nights; 0-2 time losses per 480 games | Night 1 (18-19 Oct): main 3511, 1.0.0 3490 (each +/- 17): gap +21 +/- 24, above the +5 to +15 range but well inside one night's noise; no verdict (1 of 3 nights). Per opponent main minus 1.0.0: akimbo +41, Patricia -3, Bread +32, Prune +17, so akimbo drives most of it. 0 time losses for either (480 games each). Night 2 NOT queued 19 Oct: scripts/calibrate.ps1 changed since approved commit dabb545 (new -Affinity option, 1a03ff6), so the check-in may not queue it until a newer commit is approved Night 2 (19-20 Oct, jobs 2026-10-19-01/02): main 3514, 1.0.0 3506 (+/- 15-16): gap +8 +/- 22, inside +5 to +15. Main's first try was DISTURBED at 23:42 (keyboard used) and re-ran idle from 00:28, so both counted runs were idle throughout. Per opponent main minus 1.0.0: akimbo -15, Patricia +14, Bread +9, Prune +13. 0 time losses. Pooled over 2 nights (weighted): about +14 +/- 16 (2 of 3 nights; still no verdict). Night 3 queued 20 Oct (2026-10-20-01/02) Night 3 (20 Oct by day, idle PC, jobs 2026-10-20-01/02, still the old main before speed-picker): main 3503, 1.0.0 3517 (+/- 15-16): gap -14 +/- 22. Per opponent main minus 1.0.0: akimbo -30, Patricia -32, Bread +15, Prune 0. 0 time losses. RESULT over 3 nights (weighted): +4 +/- 13 (nights +21, +8, -14; their spread fits noise). Prediction +5 to +15: at its bottom edge, not distinguishable from 0. Reading: the +14 of the old main at 10+0.1 mostly does not carry over to 40/60, as the prediction warned for time-management gains. Series closed for the old main (main has changed); the new main's 40/60 pair is jobs 2026-10-20-09/10 |

Method from 18 October (CLAUDE.md runner rule 13): report each version as
its gap over 1.0.0 calibrated the same night on the runner. Lesson: the
earlier daytime gains (+17 for 1.0.0, +16 for combo) were measured under
changing conditions and carry more noise than their +/- 7 suggests.

## PC use: usefulness, not hours (owner and advisor, 19 October)

There is no hours target (the 80-90% use mentioned in chat is withdrawn;
it was never written here). Flag it only when useful work is waiting
and the PC is not doing it; an idle PC with nothing worth testing is
fine.

## Dated checks

- **26 October 2026: PC link decision** (owner and advisor, 19 October).
  Count the week's PC visits Ayman had to make for Trinity (clicks,
  pastes at the PC). Two or fewer: keep the current setup, no link. Three
  or more: set up a Claude session that can work in C:\Trinity, with the
  rule that it reads files and starts only approved scripts, never edits
  the runner, never trains without Ayman's "go". Correction to the
  advice: this cloud session cannot be linked to the PC; the option is a
  session running on the PC itself (desktop app or `claude
  remote-control` in C:\Trinity), which runs as Ayman, so the rule is a
  promise, not a Windows wall. Brought forward if Ayman will be away for
  days while the work needs his clicks. Before it: the runner's clean
  week ends about 24 October, after which training can become a runner
  job (fewer visits).
  Visits so far (week of 19 October): 19 Oct, 4 pm (git pull, reinstall,
  Control2); 19 Oct, about 11:45 pm (Drift-Check, run twice); 20 Oct
  (KB16-Seed2 start, planned). Training is the main reason for visits;
  after the clean week (about 24 October) it can become a runner job.

## Runner check-ins

One line per morning check-in (CLAUDE.md rule 5 exception): date, what
was read in trinity-results (last runner log line covered), what was queued.

- 2026-10-18 (set up by the Session): read up to "03:29 STARTED 2026-10-18-13". Nothing queued.
- 2026-10-18 6:20 am: the scheduled check-in ran without the repository (it could not attach it) and wrote nothing; the Session logged job 13 by hand: read up to "05:50 DONE 2026-10-18-13". Nothing queued. The check-in moves to a persistent session with the repository attached (as Scout).
- 2026-10-19 6:27 am: read up to "03:17 DONE 2026-10-18-17" (jobs 14-17, all done, 0 time losses). Nothing queued: scripts/calibrate.ps1 differs from the approved commit dabb545 (1a03ff6, -Affinity), so 40/60 night 2 waits for a new approval.
- 2026-10-19 7:10 am (Session): 40/60 night 2 queued (2026-10-19-01/02). The approved calibrate.ps1 (dabb545) runs these arguments as they are; the newer -Affinity option is only needed on the laptop, so no new approval is needed for the PC.
- 2026-10-20 6:21 am: read up to "04:31 DONE 2026-10-19-02" (40/60 night 2; one DISTURBED restart, then done). Queued 40/60 night 3: 2026-10-20-01 main, 2026-10-20-02 release-1.0.0 (approved dabb545 accepts these arguments; CLAUDE.md rule 5).
- 2026-10-20 4:30 pm (Session): 40/60 night 3 already ran by day (8:10 am - 12:18 pm, idle PC); results for the next check-in. Queue was empty, so tuning night 1 queued: 2026-10-20-03 chain A, 2026-10-20-04 chain B (approved 58841ba). They start after Seed2's training ends.
- 2026-10-20 4:50 pm (Session): speed-picker passed (+21.5) and is merged. Calibration of the new main comes before tuning (pace rules): tuning jobs 03/04 replaced by 05 main and 06 release-1.0.0 (10+0.1, 500 rounds each, the same night, rule 13), then 07/08 tuning chains A and B (they now tune the new main).
- 2026-10-20 5:00 pm (Session, advisor's check): #40 and #41 are built on and tested against the new main (both contain the merge 22cdaf1; base at dispatch c44a99a). Added a 40/60 pair for the new main (09 main, 10 release-1.0.0), after tuning chain A: order 05, 06, 07, 09, 10, 08. Chain A takes the early-morning slot because a stopped tuning job loses at most one step, while a stopped 40/60 game is lost.
- 2026-10-21 6:40 am (Session, Scout's points): (1) the 40/60 nights are treated as the CCRL-relevant number (old main: +14 at 10+0.1, +4 +/- 13 at 40/60). Prediction for the new main's 40/60 pair (jobs 09/10), written before it runs: gap over 1.0.0 +4 to +20, central +12 (Scout: +8 to +12); ordering gains should carry to slower clocks better than the time-management gains did, the speed part less. (2) The ablation audit gets a no-change baseline (the same engine with a different hash size, or 4% more or fewer nodes); a rule counts only if its net effect clearly beats that. RESULT (check-in 22 October, jobs 2026-10-20-09/10, 1:06-5:06 am, idle): main 3545, 1.0.0 3499 (+/- 15-16): gap +46 +/- 22. Above +4 to +20, but by then main also contained no-razor (merged 21 October 12:35 pm, +39 over the previous main at 10+0.1), which the prediction did not cover; +12 plus a part of no-razor's +39 fits. Per opponent main minus 1.0.0: akimbo +38, Patricia +50, Bread +20, Prune +83. 0 time losses. One night only.
- 2026-10-21 7:00 am (Session): Scout's split of #38 started on GitHub: split38-lazy (lazy quiet scoring only, no dropping) vs base-before-38 (df7be94), 4000 games. Scout's description had the halves reversed: dropping pruned quiets is pure speed (the old code already skipped them); lazy scoring is the ordering change. Prediction: +14 to +22 (if the ordering is the cause; dropping is worth about +1-2 by the ruler).
- 2026-10-21 (advisor): when GitHub is full, new candidates go ahead of research tests such as the #38 split (#46 had already started, so it runs on).
- 2026-10-21 9:30 am (Session): #38 split result (SPRT #46, 4 of 5 jobs; job 3 lost to a GitHub machine shutdown, exit 143, not a Trinity crash): lazy scoring alone vs the main before #38 +4.45 +/- 6.46 after 3200 games, undecided. Below the prediction (+14 to +22). Either the ordering half is smaller than thought (the whole of #38 was +21.5 +/- 3.8), the two halves are not additive, or one of the two tests drew lucky or unlucky (the gap of 17 +/- 7.5 is about 2 sd). To be continued with more games when GitHub has room (candidates first); a dropping-only test would complete the split.
- 2026-10-21 12:20 pm (Session): no-razor passed (+58). Tuning paused: chains A/B tuned RAZOR_MUL, which no longer exists once razoring is removed (jobs 07/08 removed from the queue; chain A had about 3 hours done). The tuning script now tunes LMR_HIST_DIV instead (fifth most moved; RAZOR_BASE, fourth, is razoring too) and has fresh chains C and D for the new engine; needs Ayman's approval. Queue now: no-razor calibration (2026-10-21-01) and 1.0.0 (02) the same night, then the 40/60 pair of main (09/10, which will include no-razor once merged). Running on GitHub against the current main, to finish before the merge: tm-stable-floor 40/10 (+1000 games), speed-pick2 (+3000), Seed2 (+6000).
- 2026-10-22 2:30 pm (Session): 40/60 night 2 ran by day (idle PC, 7:46 am - 11:58 am): main (no-razor) 3546, 1.0.0 3504: gap +42 +/- 21; with night 1 (+46 +/- 22, 22 October 1-5 am): pooled +44 +/- 15. Same-night 10+0.1 (21-22 October night): no-razor 3542, 1.0.0 3473: +69 +/- 9. Merged speed-pick2 and no-qsfut (+60). Queued tonight: main (with no-qsfut) and 1.0.0 at 10+0.1, then main at 40/60 (2026-10-22-03/04/05; about 7 hours, fits before 6:55 if the PC is idle by 10 pm). Tuning stays paused; QS_FUTILITY (in its list) is gone too, so the list changes again before tuning resumes (one approval).
- 2026-10-21 6:22 am: read up to "05:55 DISTURBED 2026-10-20-07" (40/60 night 3 logged: old main +4 +/- 13 over 3 nights; 05/06 already logged by the Session; tuning chain A stopped at 05:55 by keyboard use, reruns by itself). Nothing queued: 07 (rerun), 09, 10 and 08 are still waiting.
- 2026-10-22 6:23 am: read up to "05:06 DONE 2026-10-20-10" (tuning chain A finished 12:45 pm; no-razor and 1.0.0 same-night pair at 10+0.1: gap +69 +/- 9; main 40/60: +46 +/- 22; three DISTURBED restarts of 1.0.0, all re-run idle; 0 time losses). Two nights now show a gap of +50 or more at 10+0.1 (+65 reference from 21 October, +69 same night), so Ayman is told about the 1.1 question. Queued a second 40/60 pair for main (2026-10-22-01 main, 2026-10-22-02 release-1.0.0) to firm up the slower-clock gap for that decision.
- 2026-10-23 6:26 am: read up to "00:42 DONE 2026-10-22-05" (main and 1.0.0 the same night at 10+0.1: gap +102 +/- 9; main at 40/60: +66 +/- 21, reference from 22 October; 0 time losses, no disturbances). Nothing queued: tonight's release-1.1 jobs need the branch that Ayman's "freeze now" creates, so the Session queues them.
- 2026-10-24 6:22 am (run by Ayman's "run"): read up to "21:53 DONE 2026-10-23-06" (all six release-1.1 jobs done; 40/60 same day +63 +/- 21; threads +79.5 +/- 19.3, no errors; 0 time losses). The Session had already logged 01-03. Nothing queued: no further runner work is planned (tuning stays paused, and the 1.1 measurements are complete).
- 2026-10-25 6:24 am: read up to "05:03 STARTED 2026-10-24-06" (tuning chain D still running, due about 6:34). Main vs 1.0.0 same day: +111 +/- 9 at 10+0.1, +63 +/- 21 at 40/60; tuning chain C done. The runner still uses approved commit 189246b (QS_FUTILITY, not FUT_MUL). Queued tonight's tuning (planned: chains C and D each night, tuning last): 2026-10-25-01 chain C, 2026-10-25-02 chain D (270 minutes each; the runner cuts them to end by 6:55).
- 2026-10-26 6:25 am: read up to "03:12 DONE 2026-10-25-02" (tuning chains C and D, one DISTURBED restart; approval 272a0f3 in effect). APPROVAL PENDING: ec90c7e (scripts/tune-opponents.ps1, per-setting step schedule) is newer than the approved 272a0f3. Queued tonight's tuning (night 3, planned): 2026-10-26-01 chain C, 2026-10-26-02 chain D.
- 2026-10-27 5:36 am (run by Ayman's "run"): read up to "23:38 DONE 2026-10-26-02" (tuning night 3; one DISTURBED restart; 0 time losses). Tuning stop rule fired: only 2 of 4 settings move the same way in C and D, so the chains stop and nothing is queued (no candidate is waiting for a calibration). The pending approval (ec90c7e) is moot. Search lane: no SPRT running; the last candidates (#69, #70) started about 7 am on 26 October and both failed, so the 24-hour pace alarm trips about 7 am today.
- 2026-10-28 6:37 am: read up to "23:38 DONE 2026-10-26-02" (no runner job since; queue empty). Nothing queued: no candidate to calibrate and no other planned job runs on the approved scripts (Friday brings the weekly calibration). APPROVAL PENDING: 7ad796a (scripts/sprt.ps1, tools/net/kb16.ps1; also needs a runner reinstall) is newer than the approved 272a0f3. Search lane idle: the last candidate tests (#72-#74) started 27 October 12:49 UTC, over 24 hours ago, and none is running.
- 2026-10-29 6:25 am: read up to "05:22 DONE 2026-10-28-06" (training dry run 2026-10-28-01 FAILED after 1 min on the runner's read permission; the Session fixed the installer and queued it again as 2026-10-29-01, which needs the runner reinstalled first. First PC test-farm night: 5 chunks of lmp-notimp, 10000 games, +3.72 +/- 3.55, undecided; two DISTURBED stops at 10:23 pm and 3:26 am). Nothing queued: whether to add more lmp-notimp chunks is the Session's call; the Friday calibration is queued tomorrow.
- 2026-10-30 4:42 am (run by Ayman's "run"): read up to "17:31 DONE 2026-10-29-02". Training dry run: 2026-10-29-01 FAILED again (big-1.data not found: the PC still had the old deny entry); after the reinstall, 2026-10-29-02 printed DRY RUN OK (training, saving at the right size, 12617792 bytes, and loading in the engine all worked under the runner account). The real long900 training run is now possible, but the check-in never queues training: that is the Session's and Ayman's call. Friday rule (runner rule 16, none this week): queued 2026-10-30-01 main, then 2026-10-30-02 release-1.0.0, both 10+0.1 the same night. No approval pending (nothing under scripts/, tools/ or runner/jobs/ changed after b262455).
- 2026-10-31 6:22 am: read up to "14:37 DISTURBED 2026-10-30-02". Friday calibration: main (bench 982007, with nonpawn-corr2) 3571 (2026-10-30-01, 7:53-10:12 am, idle; akimbo +93, Patricia +80, Bread +73, Prune +12): +101 +/- 9 over 1.0.0, reference from 24 October (3470), against +111 for the previous main on 24 October: -10, inside two runs' noise (+/- 9 each); nonpawn-corr2's +3.55 self-play should be about +2 here. Trinity lost 2 games on time in 4000 (both against akimbo, at moves 85 and 89; 0 on 24 October): watch item, not yet a pattern. 1.0.0 (2026-10-30-02) was DISTURBED three times (12:23, 1:02 and 2:37 pm), the runner's limit, so it was left and no same-day 1.0.0 exists. Nothing queued: a new 1.0.0 run could slip into the evening and block tonight's long900 training (its 9-hour limit must start by about 9:55 pm), so the order is the Session's call.
- 2026-11-01 6:22 am PST: read up to "04:19 DONE 2026-10-31-13". long900 training (2026-10-31-11, 4:09-11:40 pm, 7.5 h, not disturbed): done, network in trinity-results nets/net-long900-20261031-1609.nnue, bench 860692; the loss gate and the head-to-head with Control2 are the Session's next steps. Same-night calibration pair: main 3573 (2026-10-31-12; akimbo +106, Patricia +81, Bread +76, Prune +9), 1.0.0 3464 (2026-10-31-13): gap +109 +/- 9, in line with +111 (24 October) and +101 (30 October, reference from 24 October). Time losses: main 1 in 4000 (30 October: 2), 1.0.0 8 (its known weakness before tm-reserve); the watch item stays open at a low level. Nothing queued: no other planned job; the network tests are the Session's. Search lane idle: the last candidate tests on GitHub (#84-#86) started 29 October 14:08 UTC, three days ago, and none is running; no deliberate pause is recorded.
- 2026-11-02 6:45 am PST: read up to "22:13 DONE 2026-11-01-05" (PC farm night: corr-avg 10000 games, -6.64 +/- 3.59, FAILED; one DISTURBED restart). No calibration, no approval pending. Nothing queued: corr-avg is decided, and new farm work is the Session's or the pace routine's.
- 2026-11-03 6:22 am PST: read up to "13:08 DONE 2026-11-02-05" (PC farm by day: corr-integral-u14 10000 games, +1.25 +/- 3.51, undecided; no disturbances). GitHub results of the last 24 hours logged too (CLAUDE.md rule 5): tm-floor2 PASSED (+4.11, 18000), lmp-notimp FAILED on GitHub (-1.24, 18000), lmr-imp-off FAILED (-5.48), imp-check stopped at its cap (+1.85), corr-integral undecided (+0.62, 9000), long900 vs Control2 undecided (+4.88, 9400). No approval pending. Nothing queued: continuing the undecided tests is the pace routine's job.
- 2026-11-04 6:22 am PST: read up to "12:08 DONE 2026-11-03-04" (PC farm by day: 4 more chunks of corr-integral-u14, now +0.75 +/- 2.64 after 18000, undecided at the cap; one DISTURBED start). GitHub, last 24 hours: long900 PASSED vs Control2 (+5.65, 18400); tm-floor2 at 40/10 undecided (+4.52, 6000); corr-integral undecided at the cap (+0.29, 18000); corr-cap64 undecided (+1.89, 9000). No approval pending. Nothing queued: the next PC work is the pace routine's (Friday brings the weekly calibration).
- 2026-11-05 6:23 am PST: read up to "13:02 DONE 2026-11-04-03" (long900 calibration +102 +/- 9 over 1.0.0 the same day; v2 check passed; no disturbances). GitHub, last 24 hours: long900 vs main PASSED (+7.03, 9000); tm-floor2 at 40/10 undecided (+3.82, 12000, extended); corr-cap64 undecided at the cap (+2.24, 18000). No approval pending. Nothing queued: the SPSA re-tune for long900 is the pace routine's to queue; Friday's weekly calibration is queued tomorrow.
- 2026-11-06 6:22 am PST: read up to "11:39 DONE 2026-11-05-04" (PC farm by day: tm-lowclock 8000 games, +0.30 +/- 3.90, 0 time losses). GitHub, last 24 hours: tm-floor2 at 40/10 undecided at its 18000 cap (+3.24, LLR 2.94, just under the pass line); tm-lowclock +1.27 after 3000. No approval pending. Friday rule (runner rule 16; main has not been calibrated this week, only the long900 branch on 4 November): queued 2026-11-06-01 main, then 2026-11-06-02 release-1.0.0, both 10+0.1 (rule 17: they start from 9 pm).
- 2026-11-07 6:22 am PST: read up to "12:30 DONE 2026-11-06-02". Friday calibration (runs in the day: rule 17 is not yet in the installed runner; both idle throughout): main (bench 982007, before the tm-floor2 merge at 8:27 am; with quiet-skip and nonpawn-corr2) 3573 (2026-11-06-01; akimbo +102, Patricia +78, Bread +79, Prune +10), 1.0.0 3468 (2026-11-06-02): gap +105 +/- 9, in line with +109 (31 October) and +101/+111 before. Time losses: main 1 in 4000, 1.0.0 1 (its usual 7-8). GitHub, last 24 hours: tm-lowclock +1.33 after 6000 [-4, 1], undecided; no-checkext -3.24 after 3000 [-4, 1], undecided. No approval pending. Nothing queued: the PC's next work is the pace routine's.
- 2026-11-08 6:22 am PST: read up to "21:00 DONE 2026-11-07-04" (PC farm: 4 more chunks of tm-lowclock, PC total +0.11 +/- 2.75 after 16000, undecided at [-4, 1]). GitHub, last 24 hours: tm-lowclock +0.31 after 9000, undecided; no-checkext -5.04 after 6000, leaning towards a fail. No approval pending. Nothing queued: the PC's next work is the pace routine's.

- 2026-11-08 6:30 pm PST (advisor, Ayman live: "GPU is on and free all night"): queued 2026-11-08-05 (tools/net/kb16.ps1 -KingBuckets 8 -Seed 20261108 -Superbatches 900 -Tag long900s2, about 7.5 hours) ahead of the four net-long900-tuned chunks (2026-11-08-01..04; -01 was DISTURBED at 4:01 pm and reruns). Rule 14: with the 31 October run's 451 minutes it must start by about 10:30 pm to end by 6:55 am; if it starts later it waits and the chunks run instead. Plan and predictions in the Test queue, network experiment (4).
- 2026-11-09 6:24 am PST: read up to "05:35 DONE 2026-11-08-04" (long900s2 trained, 7.5 h; 4 chunks of net-long900-tuned, PC -2.35 +/- 3.96 after 8000 at [-4, 1], undecided). GitHub, last 24 hours: net-long900-tuned -4.29 after 3000, undecided; tm-lowclock +0.03 after 12000, undecided; no-checkext -4.21 after 9000, close to a fail. No approval pending. Nothing queued: control-s2 is training (never the check-in's), and test chunks are the pace routine's.
- 2026-11-10 6:24 am PST: read up to "03:59 DONE 2026-11-09-04". control-s2 training (2026-11-09-01) was DISTURBED twice (5:05 pm after 1 minute; 10:02 pm after 216 minutes, so 3.6 GPU hours lost) and did not finish; one more disturbance would drop it (runner limit 3). Keyboard or mouse use also stopped chunks at 11:49 pm and 2:12 am. Re-tune check: PC -0.84 +/- 2.98 after 14000, GitHub -1.16 +/- 4.46 after 6000, both undecided. GitHub, last 24 hours: chk-noreduce FAILED (-5.10); no-checkext -3.65 after 12000 (edge of a fail); tm-lowclock -0.35 after 15000. No approval pending. Nothing queued (training is never the check-in's; control-s2 stays in the queue and may start again tonight).
- 2026-11-11 6:24 am PST: read up to "23:34 DONE 2026-11-09-01" (control-s2 trained on its third start, 4.9 h). GitHub, last 24 hours: no-checkext FAILED (-4.38, 15000); tm-nodefloor FAILED (-2.82); tm-lowclock -0.77 at the 18000 cap, undecided; long900 re-tune check -0.08 after 9000, undecided. No approval pending. Nothing queued: the PC's next work (900-s2 vs 600-s2, re-tune chunks) is the pace routine's. CCRL list check for 1.0.0 (advisor note 10 November) is due Saturday 14 November, when the lists update.
- 2026-11-12 6:22 am PST: RUNNER SILENT. The last log line is still "23:34 DONE 2026-11-09-01" (10 November): nothing started in about 31 hours, including the whole night of 11-12 November, although 2026-11-11-01..03 (two s2 chunks, wdl25 training) were queued at 7:22 am on 11 November. No FAILED or REFUSED line, so the runner did not see or did not try them: likely the PC was off or asleep (wake timer), a Windows restart is pending (rule 9), or the STOP file exists (rule 6). Reported to Ayman. GitHub, last 24 hours: 900-s2 vs 600-s2 PASSED (+4.81, 18000); long900 merged 11 November (Ayman, untuned). No approval pending. Nothing queued.
- 2026-11-13 7:45 am PST (the check-in fired late, at 7:44): read up to "23:04 DONE 2026-11-11-03" (wdl25 trained, 5.0 h). No GitHub results in the last 24 hours (the newest is #124, 12 November); no search test running, and the last "Search lane status" line is from 12 November, so the 24-hour pace alarm is due unless today's pace routine adds one. Reinstall and approval of a55d874 done by Ayman at 7:10-7:13 am (advisor note); the runner log will confirm it on the next STARTED line. Friday rule (runner rule 16; main, now with long900, not calibrated this week): queued 2026-11-13-01 main, then 2026-11-13-02 release-1.0.0, 10+0.1 the same night.
- 2026-11-14 6:21 am PST: RUNNER SILENT AGAIN. The last log line is still "23:04 DONE 2026-11-11-03" (12 November): nothing started, failed or was refused in about 31 hours, including the whole Friday night, although 2026-11-13-03 (resume dry run), -04 (lowlr-tail), -01/-02 (Friday calibration) and -05/-06 (long1350) were queued. The silence began after Ayman's reinstall and approval of a55d874 on 13 November at 7:10-7:13 am, so the reinstalled runner may not be running at all (its scheduled task, the trinity-runner account, or the PC itself). Reported to Ayman. GitHub, last 24 hours: wdl25 x1.2 PASSED vs Control2 (+8.91, 9400). CCRL weekly check of 1.0.0: the CCRL site is refused from this session (as on 11 November); it is the pace routine's, from the "trinity" environment. Nothing queued.
- 2026-11-15 6:22 am PST: RUNNER BACK (approved commit a55d874 now in the log). Read up to "04:50 DONE 2026-11-14-02". Resume dry run PASSED; lowlr-tail trained (54 min). Calibration, same night: main (with long900, bench 991226) 3577 (2026-11-13-01; akimbo +106, Patricia +73, Bread +87, Prune +16), 1.0.0 3470 (2026-11-13-02): gap +107 +/- 9, the same as before long900 (+105 on 6 November): long900's self-play +7 does not show against rated engines yet. 40/60: main 3577 (2026-11-14-02): +67 +/- 21 over 1.0.0, reference from 23 October (3510); 1.0.0's 40/60 (2026-11-14-03) did not fit before 6:55 and waits. Time losses: main 1 + 0, 1.0.0 2. wdl25-900 (2026-11-14-01) did not start (no fit), still queued. GitHub, last 24 hours: wdl25 x1.2 vs main PASSED (+7.64). CCRL anchor logged by the pace routine 14 November: 1.0.0 3527 +/- 42 (100 games), 49-61 above our own estimate. No approval pending. Nothing queued (training is not the check-in's; the 1.0.0 40/60 job is still queued).
- 2026-11-16 6:21 am PST: read up to "04:22 DISTURBED 2026-11-14-03". Nothing ran on Sunday 15 November or overnight until 4:21 am: wdl25-900 (2026-11-14-01) and wdl25-900s2 (2026-11-15-01) did not start, and the 1.0.0 40/60 run started at 4:21 am and was stopped one minute later by keyboard or mouse use (the fourth night-time stop since 9 November: 11:49 pm, 2:12 am, 4:22 am; something may be touching the mouse at night). GitHub, last 24 hours: lowlr-tail vs Control2 -2.66 after 9400, undecided at the edge of a fail. No approval pending (the runner fixes of 70d833d are under runner/, so they need a reinstall, not an approval). Nothing queued.
- 2026-11-17 6:21 am PST: read up to "05:46 PAUSED 2026-11-15-01" (new runner with resumable training at work: wdl25-900 trained in two parts; wdl25-900s2 at 252/900, paused). 1.0.0 at 40/60 (2026-11-14-03, 1:52-3:45 am, idle): 3499; main's 40/60 of 15 November (3577) is +78 +/- 21 over it, 1.0.0 reference from 17 November (the two runs are two nights apart). 0 time losses for 1.0.0 in 480 games. No GitHub results in the last 24 hours. No approval pending (52f6e65 is in the log). Nothing queued (training is not the check-in's; wdl25-900s2 continues by itself).
- 2026-11-18 6:21 am PST: read up to "22:37 DONE 2026-11-17-03" (wdl25-900s2 trained; wdl25-900 at 40/60 +74 +/- 22 over 1.0.0 the same night; v2 check passed; no disturbances). GitHub, last 24 hours: wdl25-900 vs main PASSED (+5.54, 9400). No approval pending. Nothing queued: the re-tune and the merge decision are the Session's and Ayman's.
- 2026-11-19 6:21 am PST: read up to "13:22 DONE 2026-11-18-01" (wdl0 trained, 5.0 h; nothing ran overnight, the queue was empty after it). GitHub, last 24 hours: wdl25-900 vs wdl25 x1.2 -1.00 after 9000, undecided. No approval pending. Nothing queued: the Friday calibration is tomorrow's; network tests are the pace routine's.
- 2026-11-20 6:17 am PST (run early by Ayman's "run early"): read up to "13:22 DONE 2026-11-18-01" (no runner job since; the queue was empty). GitHub, last 24 hours: wdl0 x1.4 vs wdl25 x1.2 FAILED (-5.51, 9400). wdl25-900 merged 19 November (Ayman). No approval pending. Friday rule (runner rule 16; main, now with wdl25-900, not calibrated at 10+0.1 this week): queued 2026-11-20-01 main, then 2026-11-20-02 release-1.0.0, 10+0.1 the same night.
- 2026-11-21 6:21 am PST: read up to "01:42 SLEEP" (the new night sleep worked: the PC went to sleep at 1:42 am when nothing else fitted). -MoreData dry run (2026-11-20-03, 5:29 pm): DRY RUN OK. Friday calibration, same night (PC idle): main with wdl25-900 (bench 948275) 3583 (2026-11-20-01, 9:02-11:24 pm; akimbo +123, Patricia +82, Bread +82, Prune +26), 1.0.0 3470 (2026-11-20-02): gap +113 +/- 9, against +107 for main with long900 (13-14 November): +6, inside the noise of two runs (+/- 13); wdl25-900's +5.5 self-play would be expected to show as about +2 to +4 here. Skeptic: akimbo now 67% (+123), still inside 25-75% but the next step up will push it out (rule 2). Time losses: main 2 in 4000, 1.0.0 4. GitHub, last 24 hours: wdl25-900s2 vs long900s2 PASSED (+7.84; logged by the Session). No approval pending (034f5f1 is in the log). Nothing queued. The weekly CCRL check is the pace routine's (from the "trinity" environment).
- 2026-11-22 6:21 am PST: read up to "04:09 SLEEP" (moredata600 trained, 5.1 h; the PC also slept at 6:44 am on 21 November with nothing queued). No GitHub results in the last 24 hours. No approval pending. Nothing queued (its broken-run check and games are the pace routine's; the advisor's urgent queen-ending note of 21 November is for the pace routine).
- 2026-11-23 6:21 am PST: read up to "06:08 SLEEP" (nothing queued, so no job ran; the PC slept at 11:01 pm and again at 6:08 am). GitHub, last 24 hours: moredata600 vs main FAILED (-3.29, 9400). No approval pending. Nothing queued: no planned PC work is waiting (the next network or search test is the pace routine's).
- 2026-11-24 6:21 am PST: read up to "03:55 SLEEP". Hash-256 40/60 pair with Hobbes as fifth opponent (approval b1c2cef in the log): main +58 +/- 19 over 1.0.0 the same night on five opponents, about +62 on the four common ones (prediction +50 to +100); Hobbes: main 38%, 1.0.0 28%. 0 time losses. No GitHub results in the last 24 hours. No approval pending. Nothing queued.
- 2026-11-25 6:21 am PST: read up to "06:03 SLEEP" (no jobs since the 40/60 pair; the PC slept each night). No GitHub results in the last 24 hours. Pace alarm: no test is running or started on GitHub since 22 November, and the last "Search lane status" line is from 23 November; neither the pace routine nor Scout left a commit on 24 November (no scout/2026-11-24.md), so both may not have run. No approval pending. Nothing queued.
- 2026-11-26 6:21 am PST: read up to "05:41 SLEEP" (speed check 2026-11-25-01: main AVX2 2.18M nps, above the 1.3-1.9M prediction; older-processor file 67%, just below 70-85%; 1.0.0 80% of main, inside). Approval 0d5c769 confirmed in the log. No GitHub results in the last 24 hours (the pace routine of 25 November logged "no candidate"). Nothing queued.
- 2026-11-27 6:21 am PST: read up to "06:03 SLEEP" (tb-on-off: 8 PC chunks, tables on vs off -0.09 after 8000 at 10+0.1, -11.2 +/- 11.1 after 960 at 40/60, not yet a result). GitHub, last 24 hours: tm-hump FAILED at 8+0.08 (-3.71), -4.40 at 40/10 (heading for a fail). No approval pending. Friday rule (runner rule 16; this week only the 40/60 pair of 23-24 November ran, no 10+0.1): queued 2026-11-27-01 main, then 2026-11-27-02 release-1.0.0, 10+0.1 the same night, the last weekly pair before the 1 December freeze.
- 2026-11-28 6:21 am PST: read up to "06:11 SLEEP". Friday calibration, same night (PC idle; five opponents with Hobbes, 5000 games each, so 3 hours a run): main (wdl25-900, bench 948275) 3563 (2026-11-27-01; akimbo +109, Patricia +87, Bread +80, Prune +18, Hobbes -118), 1.0.0 3451 (2026-11-27-02; Hobbes -223): gap +112 +/- 8 on five opponents, about +117 on the four common ones (13 November with long900 +107, 20 November with wdl25-900 +113: steady). Skeptic: 1.0.0 scores about 22% against Hobbes at 10+0.1, below rule 2's 25%; main scores about 34%, inside, and main is the engine the rule protects, so Hobbes stays; 1.0.0's five-opponent estimate is pulled down by it, so gaps are compared on the four common opponents. Time losses: main 4 in 5000, 1.0.0 10. tb-on-off at 40/60: -6.60 +/- 7.01 after 2160, undecided (8 chunks left). No GitHub results in the last 24 hours. No approval pending. Nothing queued (the remaining tb chunks are already in the queue).
- 2026-11-29 6:21 am PST: read up to "02:16 SLEEP" (the last 8 tablebase chunks; tables on vs off at 40/60 FINAL -2.38 +/- 5.04 after 4080: no measurable cost, topic closed). The 40/300 pair (2026-11-28-01/02) did not start: after 2:15 am it no longer fitted before 6:55 (planned at about 3.4 hours each); it waits for tonight. No GitHub results in the last 24 hours. No approval pending. Nothing queued (the 40/300 pairs are queued already).
- 2026-11-30 6:21 am PST: read up to "16:52 STARTED 2026-11-28-02" (29 November). RUNNER SILENT: 1.0.0's 40/300 calibration restarted at 4:52 pm and nothing has been logged since, more than 13 hours for a job of about 4 hours (no DONE, no time-limit stop, no SLEEP line): the PC may be off, stuck or offline. main at 40/300: 3574 +/- 22, Hobbes 42% (predicted 36-46%), 0 time losses; no 1.0.0 partner yet, so no gap. No GitHub results in the last 24 hours. No approval pending. Nothing queued.
- 2026-11-30 6:57 am PST (re-run on Ayman's "run"): new log line "06:48 INTERRUPTED 2026-11-28-02 (the runner stopped while it ran)": the runner itself stopped during 1.0.0's 40/300 run some time after 4:52 pm (a PC restart, shutdown or crash; no result), and it is running again since 6:48 am. 2026-11-28-02..04 are still queued; whether the interrupted job runs again is up to the runner. Nothing new queued.
- 2026-12-01 6:21 am PST: read up to "19:07 STARTED 2026-11-28-03" (30 November). 1.0.0's 40/300 run (2026-11-30-01) finished at 11:41 am (gap +66 +/- 31, logged by the Session). RUNNER SILENT AGAIN: main's second 40/300 run restarted at 7:07 pm after a DISTURBED stop at noon, and nothing has been logged in the 11 hours since, for a job of about 4 hours. Same pattern as the night of 29-30 November (a 40/300 run that never reports, then "INTERRUPTED" when the runner comes back): the cause may be the PC itself (restart, shutdown or sleep during a long job), now twice in a row on long slow-clock runs. No GitHub results in the last 24 hours. No approval pending. Nothing queued.
- 2026-12-01 7:15 am PST (pace routine, Session): new log lines "06:52 INTERRUPTED 2026-11-28-03" and "06:52 SLEEP (the night's work is done; no queued job fits before 06:55; wake timer set for 21:00)". Main's second 40/300 run was cut off like 1.0.0's the night before: started 7:07 pm (before 9 pm, so Trinity Away was on), nothing logged, and the runner came back at 6:52 am freshly started, which means Windows itself had just started (Scout, 1 December: the PC was off or frozen since the evening, not asleep; these are the only two INTERRUPTED lines in 170 job starts, both 40/300 runs begun in the evening; the two 40/300 runs begun in the morning finished). An INTERRUPTED job is not run again by itself: queued again as 2026-12-01-01, ahead of 1.0.0's 2026-11-28-04 (advisor's note of 1 December: let the two runs finish today, then nothing new for the PC until Ayman says so). If a third long run is cut off the same way it goes to Ayman as a decision (advisor's note), not a fix by the Session. Two runner findings: (1) the day sleep of the new rule worked twice on 30 November (3:16 pm and 4:23 pm, each with "wake timer set for 21:00"); the 9 pm self-wake was not put to the test, because the run started at 7:07 pm. (2) A defect: at 6:52 am the runner put the PC to sleep two minutes after it was switched on (at night an unknown idle time counted as idle, and right after a start nobody has signed in yet). Fixed in runner.ps1 (no sleep in the first 30 minutes after the PC was switched on or woke while the idle time is unknown; 36 simulated cases pass); it reaches the PC with the next reinstall (Decisions needed). The partial result files an INTERRUPTED calibration leaves in sprt\results are harmless: every run's files carry its own start time in their names, so a later run never mixes them in. No approval pending.
- 2026-12-02 6:21 am PST: read up to "06:07 SLEEP". Second 40/300 pair, same day (1 December, both by day, neither cut off): frozen 1.2.0 3559, 1.0.0 3517: gap +42 +/- 23; pooled with the first pair about +51 +/- 18 (prediction +35 to +75); Hobbes 42%; 0 time losses. The PC then slept (4:38 pm, 11:07 pm, 6:07 am) with nothing queued. No GitHub results in the last 24 hours. No approval pending. Nothing queued (the advisor's note names this morning's PC work; that is the Session's to queue).
- 2026-12-02 1:50 pm PST (Session, after Scout's file): read up to "12:36 SLEEP (nothing queued can start now)". Both jobs of the advisor's note ran by day, back to back: the speed check (2026-12-02-01, 7:31-7:40 am; the frozen build's AVX2 file 2,198,174 nps, 0.8% above 25 November; every figure but one inside its prediction) and the third 40/300 run of the frozen build (2026-12-02-02, 7:40 am-12:35 pm, DONE after 295 min; 3566 +/- 21, inside 3545-3585; Hobbes 42.2%; 0 time losses). No unexpected stop. The PC slept at 12:36 pm. Nothing is queued, and nothing goes in for tonight (advisor's note). No approval pending. Results are in "Release 1.2" (speed check) and "Planned, not started" (slow-clock pair).
- 2026-12-03 6:21 am PST: read up to "2026-12-03 06:01 SLEEP". Nothing new since the Session's 2 December line: the PC slept at 11:07 pm and 6:01 am with nothing queued. No GitHub results in the last 24 hours. No approval pending (approved commit 0d5c7699ac). Nothing queued: tonight's evening stability run (advisor's note of 2 December) is the pace routine's to queue, timed so it cannot start by day.
- 2026-12-03 12:56 pm PST (Session): read up to "12:23 SLEEP (nothing queued can start now)". Three jobs ran back to back after Trinity Away, none stopped: the 40/300 run of the 1.2.0 engine (2026-12-03-02, 7:32 am-12:12 pm, DONE after 280 min: 3558 +/- 21, inside 3545-3585, Hobbes 42.2%), the speed check of the published 1.2.0 files (2026-12-03-01, 12:12-12:21 pm: AVX2 file 2,165,184 nps = 100% of our own build, older-processor file 67%, both inside their predictions) and the hello job (2026-12-03-03: 216 GB free, write checks good). Stability: fourth full-load run without a stop; the check is closed (advisor's note) and the PC is back to normal use. Nothing is queued. No approval pending.
- 2026-12-04 6:21 am PST: read up to "2026-12-03 23:05 SLEEP" (the Session logged the 3 December day jobs; nothing ran after 12:22 pm). GitHub, last 24 hours: se-double #143 -2.24 +/- 3.71 after 9000, LLR -2.55, undecided (near the fail line); cont-corr #144 0.00 +/- 3.70 after 9000, LLR -0.93, undecided; both stopped at their first 9000 and wait for "Continue from run" (pace routine). No approval pending (approved commit 0d5c7699ac). Friday rule (runner rule 16; this week only 40/300 runs, no 10+0.1): queued 2026-12-04-01 main (the frozen 1.2.0), then 2026-12-04-02 release-1.0.0, 10+0.1 the same night (about 3 hours each, from 9 pm).
- 2026-12-04 7:15 am PST (pace routine, Session): prediction for the Friday pair queued by the check-in (2026-12-04-01 main = the 1.2.0 engine, then 2026-12-04-02 release-1.0.0; 10+0.1, five opponents, about 3 hours each), written before any game: the engine is the one of 27 November's pair (+112 +/- 8 over 1.0.0 the same night, +117 on the four common opponents), so the gap should be +100 to +125; main against Hobbes 30% to 38% (it was 34%); 0 to 3 games lost on time per 5000. Ayman said (7:10 am) he would rather it ran in the daytime: with Trinity Away clicked both runs start 5 minutes after his last key press instead of at 9 pm; a same-day pair either way.
- 2026-12-04 4:10 pm PST (Session): read up to "13:54 SLEEP (nothing queued can start now)". Ayman reinstalled the runner at 7:53 am (his screenshot: "INSTALLED on 'pc'"); the first start of 2026-12-04-01 (7:51 am) was stopped after 1 minute by his use of the PC (DISTURBED, 1 of 3) and it ran again at 7:58 am. FRIDAY PAIR, same day, PC idle throughout (Trinity Away; five opponents, 5000 games each, 3 hours a run; approved commit 0d5c7699ac): main (the 1.2.0 engine, bench 948275) 3563 (2026-12-04-01; akimbo +111, Patricia +74, Bread +90, Prune +22, Hobbes -119), 1.0.0 3454 (2026-12-04-02; akimbo -16, Patricia -28, Bread -29, Prune -94, Hobbes -227): gap +109 +/- 8 on five opponents, +116 on the four common ones (27 November: +112 and +117; 20 November +113: steady). Against the prediction written at 7:15 am: gap +100 to +125: INSIDE; main against Hobbes 30% to 38%: 33.55%, INSIDE; time losses 0 to 3 per 5000: main lost 5, OUTSIDE, and the forecast was careless (27 November already had 4). Rule 2: main scores 65.5%, 60.5%, 62.7%, 53.2% and 33.6%: all five opponents inside 25% to 75%. One thing to look at (for Scout or a later forensics job, not acted on): all 5 of main's time losses, and 6 of 1.0.0's 8, came against Hobbes. The runner put the PC to sleep at 1:54 pm.
- 2026-12-04 6:10 pm PST (Session): no new log line since "13:54 SLEEP". Queued after the advisor's note that Ayman approved 4f5cc6678f at 4:25 pm: 2026-12-04-03 hello (its STARTED line shows the approved commit), 2026-12-04-04 kb16.ps1 -Hidden 2048 -KingBuckets 8 -Branch net-teacher2048 -Tag teacher2048 -DryRun (about 10 minutes; the first time a 2048 network is trained, saved and loaded on the PC with this script), 2026-12-04-05 the new teacher: kb16.ps1 -Hidden 2048 -KingBuckets 8 -Seed 20261019 -Superbatches 900 -Branch net-teacher2048 -Tag teacher2048 -Wdl 0.25 -Resume (runner rule 18: parts of up to 373 superbatches, any idle slot of 85 minutes or more). Predictions are in "Plan after 1.2", A NEW TEACHER FIRST (6). No script changed between the approved commit and main.
- 2026-12-05 6:21 am PST: read up to "2026-12-05 06:04 SLEEP" (the Session logged the Friday pair, +109 +/- 8, and the queueing of 4 December). Overnight: hello 6:10 pm and the 2048 dry run 6:16-6:18 pm DONE (approved commit 4f5cc6678f); the new 2048 teacher (2026-12-04-05) trained in three parts under runner rule 18, each PAUSED at the deadline as planned: 0 to 373 (6:19 pm-12:29 am), 373 to 629 (12:30-5:04 am), 629 to 674 (5:05-5:56 am). 674 of 900 superbatches done, 68.4 seconds each (predicted 72; running loss 0.0093); about 226 left, about 4.5 hours, so one more part in the next idle slot of that length (the prediction said three parts of 373, 373 and 154; the last two were cut short by the 6:55 am deadline). Each part's checkpoint note is in trinity-results nets/. The 5:56 am part ended with a harmless git message ("unable to get credential storage lock") after its note was saved. GitHub, last 24 hours: cont4 #147 -0.58 +/- 3.70 after 9000, undecided; probcut #148 +2.08 +/- 3.74 after 9000, undecided (both inside their predictions; continuing is the pace routine's call). No approval pending (4f5cc6678f; no script changed since). Nothing new queued: the teacher's job stays in the queue and continues by itself.
- 2026-12-05 7:18 am PST (pace routine, Session): no log line after "06:04 SLEEP ... wake timer set for 07:30". The teacher's time against the prediction of 4 December: 72 seconds a superbatch predicted, about 60 to 68 measured (373 superbatches in 371 minutes, builds included); every part ended before 6:55 am, as the changed script planned (parts of 373, 256 and 45; the forecast of "373, 373, 154" did not allow for the 6:55 deadline). The trial run took 2 minutes and passed: a 2048 network trains, saves at the right size and loads in the branch's engine on the PC. Left: about 226 superbatches, about 4.5 hours, in the PC's next idle time after 7:30 am; queued behind it (routine step 5): ten PC chunks of the combined candidate, 2026-12-05-01 to -10 (scripts/sprt.ps1 -Dev combo-1205 -Base base-1203 -Rounds 1000 -TestId combo-1205; 2000 games and about an hour each at 8+0.08, the same clock as GitHub's), for the PC's idle time after the teacher is done. Scout's file of 5 December, for the record: the 17 games lost on time in the three Friday runs are explained (games against Hobbes are never stopped early because Hobbes prints small numbers, so both sides live on the increment for dozens of moves; 15 of the 17 were already lost; cost to main under 0.1 Elo; no Friday number needs correcting); its low-clock cap is an optional safety change, not started; ending-scale's build does what its numbers intended; for the teacher's gate the opponent is today's 1024 network as a file inside the same October engine (Scout runs the match if the network is on GitHub and the match has not been run when its next run starts).
- 2026-12-08 5:00 am PST (Session): read up to "2026-12-08 04:44 SLEEP (the night's work is done; no queued job fits before 06:55)". Yesterday's plan ran in full: twelve test chunks of the student (2026-12-07-01 to -12, 57 to 58 minutes each; the tenth was stopped once by Ayman's use of the PC at 4:40 pm and ran again at 6:17 pm), then the second student's training 9:10 pm to 4:44 am (DONE, 454 minutes). The student's test FAILED: pooled -0.62 +/- 1.62 after 51000 games (Plan after 1.2, RESULT OF THE STUDENT'S TEST); the second student is not tested, by its rule. Teacher-student in this form is closed. The queue is empty. New top item (advisor's note of 7 December, 5:45 pm; Ayman: "make this a major problem to fix now"): Trinity misjudges endings; measurement first, started this morning.
- 2026-12-08 6:05 am PST (Session): no new log line since the 4:44 am SLEEP. Queued for the endings candidate (approved commit c39f035aff holds both scripts unchanged; -Ref and -Dev take a branch name, as for no-razor on 21 October): 2026-12-08-01 to -03 `scripts/calibrate.ps1 -Ref ending-pawns`, `-Ref main`, `-Ref release-1.0.0` (10+0.1; long jobs, so from 9 pm or after Trinity Away; about 3 hours each, so all three fit only if the first starts by about 9:30 pm; the pair candidate and main comes first, and 1.0.0 moves to the next night if it does not fit), then 2026-12-08-04 to -09: six test chunks `scripts/sprt.ps1 -Dev ending-pawns -Base base-1203 -Rounds 1000 -TestId endpawns` for idle hours in the day. If GitHub's #161 fails outright, the chunks still waiting are taken out of the queue.
- 2026-12-08 7:03 am PST (Session): Ayman wrote "im doing trinity away now". Expected (not yet in the log; the runner's last line is the 6:05 am SLEEP with a wake timer for 21:00): nothing starts from 6:55 to 7:30 (rule 14), so the first calibration (2026-12-08-01, ending-pawns) should start at about 7:30 am, main at about 10:30 am, 1.0.0 at about 1:30 pm, then the six test chunks, as long as he stays away from the PC. A job he interrupts is stopped and runs again later. He also wrote "allow" (4:56 am and 7:03 am) without saying what it answers; nothing of mine is waiting for a permission, so it is not taken as an approval of anything. A merge of ending-pawns still needs his yes with the numbers in front of him.
- 2026-12-08 2:45 pm PST (Session): read up to "2026-12-08 13:30 STARTED 2026-12-08-03". After Ayman's Trinity Away the day ran as planned, undisturbed: 7:33 am calibration of ending-pawns (DONE 10:30, 177 minutes: about 3559), 10:30 am main (DONE 1:29 pm, 179 minutes: about 3561), 1:30 pm release-1.0.0 (running, due about 4:30 pm). GitHub's #161 failed outright at 10:08 am, so the six test chunks 2026-12-08-04 to -09 are taken out of the queue unplayed, as written this morning. After the 1.0.0 calibration the queue is empty.
- 2026-12-08 4:04 pm PST (Session): read up to "2026-12-08 13:30 STARTED 2026-12-08-03" (still running). Queued behind it: 2026-12-08-10 to -17, eight test chunks `scripts/sprt.ps1 -Dev ending-draws -Base base-1203 -Rounds 1000 -TestId enddraws` (about an hour each; the approved script, c39f035aff, unchanged). Ayman's Trinity Away of 7:03 am is still in force as long as he has not used the PC, so they start 5 minutes after one another; otherwise after 30 minutes without use.
- 2026-12-08 5:18 pm PST (Session): read up to "2026-12-08 17:02 DISTURBED 2026-12-08-10". The 1.0.0 calibration ended at 4:25 pm (DONE, 175 minutes): about 3450 (akimbo -22, Patricia -29, Bread -28, Prune -97, Hobbes -241; 6 games lost on time). Same day, PC idle throughout (7:33 am to 4:25 pm): main about 3561, ending-pawns about 3559, 1.0.0 about 3450, so main's gap over 1.0.0 is +111 and the failed candidate's +109. The first chunk of ending-draws started at 4:25 pm and was stopped by Ayman's use of the PC at 5:02 pm (DISTURBED, 1 of 3; it runs again). Trinity Away has ended with that; the eight chunks now start after 30 minutes without use.
- 2026-12-07 7:10 am PST (Session, with the pace routine; Ayman at 7:05 am: "pc is free today .. plan something"): read up to "2026-12-06 19:54 SLEEP (nothing queued can start now)" (the check-in's line of 6:21 am covers the night). PLAN FOR THE PC TODAY, queued now: (1) twelve test chunks of the first student, 2026-12-07-01 to -12 (scripts/sprt.ps1 -Dev net-ts900-main -Base base-1203 -Rounds 1000 -TestId ts900; about an hour and 2000 games each), which with GitHub's games give the student's verdict by tonight or tomorrow morning; (2) behind them, 2026-12-07-13, the second student's training (tsw14, result weight 0.14; about 7.6 hours in parts), tested only if the first ends near zero or passes. Both use approved scripts with parameters the approved versions accept (approved commit c39f035aff; no script changed since). second-depth is closed (the check-in logged it: +1.37 +/- 1.86 after 36000, undecided at its cap, dropped). Scout's file of 7 December: the scale check is done (1.093, EVAL_SCALE 110), acted on in the student's test build.
- 2026-12-06 7:25 am PST (Session): the GitHub test can now continue by itself (.github/workflows/sprt.yml, new optional field "cap", a total number of games). After each run, while the result is undecided and one more run still fits under the cap, it starts its own next run; it stops on a pass, a fail, the cap, an illegal move or crash, or a run that played less than half its games. Without a cap nothing changes. Tried live with the test base against itself, 100 games a run, cap 200: run #152 ended undecided and started #153 by itself ("Continues by itself: the next run starts now"); #153 added its games to #152's and stopped ("one more run of 100 games would pass the cap of 200"). The decision step was also tried on eight made-up cases here. The two trial result files (sprt-152.txt, sprt-153.txt) are taken out of test-results again so that no list shows them as tests; the next real test is #154. From now on a test whose row names a cap is started with that cap and needs no morning continuation; the routine must not continue such a test by hand as well. Also new: cloud/eval_scale.py, the one-minute scale check Scout asked for (tried: today's network against itself 1.000; the 2048 teacher against main 1.010).
- 2026-12-06 7:15 am PST (pace routine, Session): read up to "06:04 SLEEP ... wake timer set for 07:30" (the check-in's line of 6:21 am covers the night). ts900's first part: 334 superbatches in 162 minutes, as the script planned for its 209 minutes (forecast 334). combo-1205's final pooled figure is in its row. Scout's file of 6 December, acted on: (1) before ts900's screen, the one-minute scale check Scout asks for (mean size of the raw eval number, student against main, on the held-out positions; Scout expects 1.05 to 1.10 because the re-scoring blended in the teacher's raw number, which runs larger than the old scores); if the ratio is near 1.08 the student's test build gets EVAL_SCALE 120 divided by the ratio, fixed before its first game; (2) a second student is tried only if the first ends near zero, and then with -Wdl 0.14 at blend 50 (Scout's reasoning: the teacher's half already carries game results), not another blend; (3) the wide network as a playing network: no case, agreed. Advisor's file ccrl/2026-12-06-tournament.md: Trinity 1.2.0 has 2.5 of 4 in its first CCRL tournament (too few games to read). Nothing new is queued for the PC: the student continues by itself, and its test chunks can only be queued once its network exists.
- 2026-12-06 2:50 am PST (Session, on Ayman's "Status"): read up to "02:02 STARTED 2026-12-05-09". Since 4:25 pm: hello 4:41 pm (approved commit c39f035aff); re-scoring trial 5:28 pm DONE; re-scoring 5:29 to 6:14 pm DONE (46 minutes); test chunks 2026-12-05-01 to -08 DONE, 58 minutes each, the ninth running. Queued at 2:48 am, ahead of what is left: 2026-12-06-01, the student's training (ts900). The tenth chunk is taken out (the test's cap is reached with the ninth). GitHub: #151 finished 8:02 pm (combo-1205, 18000 games: +0.25 +/- 2.64). CCRL (advisor's file ccrl/2026-12-06-tournament.md): Trinity 1.2.0 plays its first CCRL games in a 12-engine tournament, 44 games.
- 2026-12-05 4:25 pm PST (Session): read up to "16:05 DISTURBED 2026-12-05-01". The teacher's last part ran 11:37 am to 4:03 pm: DONE, network and summary in trinity-results nets/ (bench 725267). Ayman asked at about 3:59 pm to stop "at a point of least damage"; he was told to leave the PC alone until the training's last minutes were over, and did. The first test chunk (2026-12-05-01) then started at 4:04 pm and was stopped by his use of the PC at 4:05 pm (DISTURBED, 1 of 3; it runs again later). Gate match in the cloud: PASSED, +56.7 +/- 9.9 (Plan after 1.2, GATE RESULT). GitHub: lmr-ttcap #150 -0.19 +/- 3.73 (dropped); combo-1205 #149 +1.93 +/- 3.74 after 9000, continued as #151. Decision needed: one approval for the re-scoring with the new teacher (Decisions needed, 5 December). Planned, to be queued by whoever first sees the re-scoring DONE in the log: the student's training (the exact line is in Plan after 1.2, WHAT FOLLOWS (e)).
- 2026-12-06 6:21 am PST: read up to "2026-12-06 06:04 SLEEP" (the Session's 2:50 am line covers everything to the ninth test chunk; #151 is in combo-1205's row). New since: chunk 2026-12-05-09 DONE 3:00 am (58 min); the student ts900 (2026-12-06-01) trained its first part 3:00-5:42 am, PAUSED at the deadline as planned: 334 of 900 superbatches, about 29 seconds each (forecast about 7.5 hours for 900, i.e. 30 seconds: on track); about 566 left, about 4.6 hours, one or two more parts. No GitHub result in the last 24 hours that is not already logged. No approval pending (c39f035aff; no script changed since). 1.0.0 last ran 4 December (within 4 nights). Nothing new queued: the student's job stays in the queue and continues by itself.
- 2026-12-07 6:21 am PST: read up to "2026-12-06 19:54 SLEEP (nothing queued can start now)". The student ts900 (2026-12-06-01) FINISHED: second part 10:51 am-12:44 pm, PAUSED by keyboard or mouse use (counted as a pause, rule 18; it continued from superbatch 550), last part 4:52-7:53 pm, DONE 7:54 pm. 900 superbatches in about 7.6 hours of training (forecast about 7.5: on target); final running loss 0.0075; bench with the new network 840274 nodes (main 948275), 1.82M nps on the PC. Network and summary in trinity-results nets/net-ts900-20261206-0300.nnue and .txt. Its next steps (held-out loss, the 400-game screen in the cloud, then the test against main; forecast -6 to +12, middle +3, 30% to pass) are the Session's. GitHub, last 24 hours: second-depth #155 to #157, continued by itself to its cap: +1.37 +/- 1.86 after 36000, undecided at the cap, dropped by its rule (inside its predictions). The PC has slept since 7:54 pm with an empty queue. No approval pending (c39f035aff; no script changed since). 1.0.0 last ran 4 December (3 nights ago). Nothing queued.
- 2026-12-08 6:21 am PST: read up to "2026-12-08 06:05 SLEEP (... wake timer set for 21:00)". Nothing new since the Session's lines of 5:00 and 6:05 am, which cover the night (the student ts900 FAILED, pooled -0.62 +/- 1.62 after 51000; the second student tsw14 trained 9:10 pm-4:44 am). GitHub, last 24 hours: #158 to #160 (ts900) already logged; #161 and #162 (ending-pawns) still running. No approval pending (c39f035aff). Nothing queued by the check-in: tonight's calibrations of ending-pawns, main and 1.0.0 and six test chunks were queued by the Session at 6:05 am.
- 2026-12-09 6:21 am PST: read up to "2026-12-09 02:55 SLEEP". Since the Session's 5:18 pm line: eight test chunks of ending-draws (2026-12-08-10 to -17), the first stopped once by PC use at 5:02 pm and played again at 5:48 pm, then all DONE by 1:38 am (58 minutes each): 16000 games, -1.93 +/- 2.74. GitHub: ending-draws #165 FAILED (-5.02 +/- 3.69 after 9000); pooled with the PC about -3.0 +/- 2.2 after 25000, below its prediction (-1.5 to +1.5). ending-pawns at 40/10 reached its cap: #166 -0.78 +/- 2.23 after 24000, FAILED. No approval pending (c39f035aff). 1.0.0 last ran 8 December. The queue is empty; nothing queued.
- 2026-12-09 7:35 am PST (pace routine, Session): read up to "2026-12-09 02:55 SLEEP" (the check-in's line above covers the night; its pooled figure checked: the two results differ by 3.1, less than the 4.6 their error bars allow, so pooling was right). Ayman wrote at about 7:19 am: "trinity away .. continue with next thing". Queued at 7:21 am: 2026-12-09-01 to -08, eight chunks `scripts/sprt.ps1 -Dev print-endings -Base base-1203 -Rounds 1000 -TestId printend` (the approved script, c39f035aff, unchanged; the candidate prints the honest score by default, which is what the chunks should test; the script will remark that both versions have the same bench, as for a speed-up). Nothing starts from 6:55 to 7:30 (rule 14), so the first should start at about 7:35 am.
- 2026-12-09 1:40 pm PST (Session): read up to "2026-12-09 13:23 STARTED 2026-12-09-07". Six chunks of print-endings DONE since 7:30 am, 58 or 59 minutes each, none disturbed (Trinity Away): 12000 games, -0.75 +/- 3.20, 0 lost on time, 0 crashes. The seventh is running, the eighth follows. Queued behind them, as the advisor's note of 9:57 am says: 2026-12-09-09 to -16, eight chunks `scripts/sprt.ps1 -Dev tm-front -Base base-1203 -Rounds 1000 -TestId tmfront` (approved script, c39f035aff, unchanged).
- 2026-12-09 4:10 pm PST (Session): read up to "2026-12-09 15:20 STARTED 2026-12-09-09". All eight chunks of print-endings DONE by 3:19 pm, none disturbed: 16000 games, W 3678 / L 3744 / D 8578, -1.43 +/- 2.76, 0 lost on time, 0 crashes. The first of the eight tm-front chunks started at 3:20 pm; they end at about 11 pm if the PC stays unused.
- 2026-12-10 6:21 am PST: read up to "2026-12-10 04:55 SLEEP". Since the Session's 4:10 pm line: tm-front's eight PC chunks (2026-12-09-09 to -16), -11 stopped once by PC use at 5:20 pm and played again at 11:02 pm, all DONE by 4:55 am: 16000 games, +2.82 +/- 2.78. GitHub, last 24 hours: print-endings #168, #170, #172 reached its cap of 36000 at +0.22 +/- 1.82, LLR 2.89 of 2.94 for [-4, 1], undecided; pooled with the PC -0.29 +/- 1.52 over 52000. tm-front #169, #171, #173, #174 reached its cap at +1.48 +/- 1.82, LLR 0.62, undecided; pooled with the PC +1.89 +/- 1.52 over 52000 (inside its prediction, -1 to +4). Both stopped at their caps; what follows is the pace routine's call. No approval pending (c39f035aff). 1.0.0 last ran 8 December. The queue is used up; nothing queued.
- 2026-12-10 7:36 am PST (pace routine, Session): read up to "2026-12-10 06:45 SLEEP" (the check-in's line above covers the night). Queued: 2026-12-10-01 to -08, eight chunks `scripts/sprt.ps1 -Dev tm-pieces -Base base-1210 -Rounds 1000 -TestId tmpieces` (the approved script, c39f035aff; base-1210 is main's engine after today's two merges). The PC is asleep; the chunks start when it is next awake and unused for 30 minutes (5 after Trinity Away), or at the 11 pm wake. Approval pending from now: six scripts under scripts/ changed today (the RawScore switch for our own matches; Decisions needed, 10 December). Until it is approved the PC plays with the approved scripts, in which both sides print the corrected score: fair for a test, since both sides are stopped alike.
- 2026-12-10 7:54 am PST (Session): Ayman wrote at about 7:43 am: "approved trinity away". Trinity Away shows in the log: "2026-12-10 07:53 STARTED 2026-12-10-01: scripts/sprt.ps1 -Dev tm-pieces -Base base-1210 -Rounds 1000 -TestId tmpieces". The approval does NOT show: that line still names "approved commit c39f035aff", the approval of 5 December, and by rule 10 an approval counts only when the log names it. So the approval for the six scripts is still pending; the chunks run correctly with the old approved scripts in the meantime. Asked him for a screenshot of the Approve-Scripts window the next time he is at the PC (not now: touching the PC stops the running chunk).
- 2026-12-10 4:28 pm PST (Session): Ayman sent a screenshot taken at about 4:25 pm. (1) Trinity Power-History: the PC slept at 3:43 pm ("Application API", the runner's own sleep) after the eighth chunk, whose output file was last written at 3:42 pm; chunks -04 to -08 wrote last at 11:47 am, 12:46, 1:45, 2:43 and 3:42 pm. So all eight tm-pieces chunks ran undisturbed from 7:53 am: 16000 games, W 3729 / L 3706 / D 8565, +0.50 +/- 2.75, 0 lost on time. (2) The Approve-Scripts window, waiting at its question, not yet answered: "Scripts changed since your last approval (c39f035aff -> 6f25f3e9d5)", the six files under scripts/ (calibrate, sprt, spsa.py, threads, tune-opponents, v2check; 15 insertions, 9 deletions), and the green line "Risky changes: none found". That is exactly the change of this morning and main's head, so he was told to type Y. This morning's "approved" had not registered (the window still starts from c39f035aff). Queued so the log shows the new approval at once and the PC has work tonight: 2026-12-10-09 hello, then 2026-12-10-10 to -17, eight more chunks of tm-pieces at 8+0.08.
- 2026-12-10 4:32 pm PST (Session): read up to "2026-12-10 16:31 STARTED 2026-12-10-09: runner/jobs/hello.ps1 (approved commit 6f25f3e9d5)". The approval of the six scripts is done by rule 10: the log names the new commit (Ayman typed Y at about 4:29 pm; his screenshot shows "Approved."). No approval is pending: nothing under scripts/, tools/ or runner/jobs/ changed after 6f25f3e9d5. The eight chunks 2026-12-10-10 to -17 follow, now with RawScore on for both sides.
- 2026-12-10 5:48 pm PST (Session): Ayman wrote "Trinity away" at about 5:47 pm. The log shows it: "2026-12-10 17:47 STARTED 2026-12-10-10: scripts/sprt.ps1 -Dev tm-pieces -Base base-1210 -Rounds 1000 -TestId tmpieces (approved commit 6f25f3e9d5)", the first chunk under the new approval. The hello job ran at 4:31 pm (DONE after 1 minute). Eight chunks of about 59 minutes: due to end at about 1:40 am if the PC stays unused.
- 2026-12-11 6:21 am PST: read up to "2026-12-11 01:47 SLEEP". Since the Session's 5:48 pm line: tm-pieces chunks 2026-12-10-10 to -17 all DONE by 1:46 am, none disturbed (approved commit 6f25f3e9d5): with -01 to -08, 32000 games at 8+0.08, -0.72 +/- 1.95. GitHub, last 24 hours: tm-pieces form A (8+0.08, [0, 5]) FAILED at its cap, #182, +0.21 +/- 1.84 after 36000; pooled with the PC -0.22 +/- 1.34 after 68000 (forecast +1 to +9: wrong, below). Form B (40/10, [-4, 1]) PASSED, #181, +0.83 +/- 2.21 after 24000 (forecast -1 to +3: right). No calibration overnight, so no referee inbox item from the check-in. No approval pending (6f25f3e9d5). Friday rule: not queued, a 10+0.1 pair of main and 1.0.0 already ran this week (8 December); main has changed since (tm-front and print-endings merged 10 December), so a fresh pair is the routine's choice, not the rule's. The queue is used up; nothing queued.
- 2026-12-11 7:01 am PST (pace routine, Session): read up to "2026-12-11 06:46 SLEEP" (the check-in's line above covers the night; its pooled figure checked from the chunk files: 16 chunks, W 7398 / L 7464 / D 17138, -0.72 +/- 1.95; with GitHub's 36000, -0.22 +/- 1.34 over 68000). Queued for tonight, long jobs, so from 9 pm or 5 minutes after Trinity Away, about 3 hours each: 2026-12-11-01 `scripts/calibrate.ps1 -Ref main` and 2026-12-11-02 `scripts/calibrate.ps1 -Ref release-1.0.0` (approved commit 6f25f3e9d5; calibrate.ps1 there asks Trinity for the raw score; 1.0.0 has no such option and prints a warning only). Forecast in the lane status line of 7:01 am.
- 2026-12-11 7:10 am PST (Session): Ayman wrote "trinity away" at about 7:08 am. Nothing starts from 6:55 to 7:30 (rule 14); with Trinity Away a long job need not wait for 9 pm, so the calibration of main (2026-12-11-01) should start at about 7:30 am and that of 1.0.0 at about 10:30 am, both done by about 1:30 pm if the PC stays unused. Not yet in the log.
- 2026-12-11 7:15 am PST (Session): queued behind the two calibrations: 2026-12-11-03 to -10, eight chunks `scripts/sprt.ps1 -Dev rep-history -Base base-1210 -Rounds 1000 -TestId rephistory` (approved commit 6f25f3e9d5).
- 2026-12-11 12:47 pm PST (Session; Ayman: "check out what is going on at trinity github"): read up to "2026-12-11 10:33 STARTED 2026-12-11-02". Trinity Away worked: the calibration of main ran 7:32 to 10:33 am (DONE, 181 minutes), that of 1.0.0 is running and due at about 1:30 pm; the eight rep-history chunks follow. MAIN (10 December's merges in; 10+0.1; the first under the RawScore scripts): about 3560 (akimbo +107, Patricia +74, Bread +88, Prune +27, Hobbes -125; W 1160 / L 671 / D 3169, 2744.5 of 5000, 54.89%). On 8 December the 1.2.0 engine gave about 3561 (2759.0 of 5000, 55.18%). The gap over 1.0.0 waits for 1.0.0's run; the forecast was +105 to +121. ONE THING TO WATCH, not yet a finding: she lost 11 games on time today (akimbo 5, Patricia 1, Hobbes 5); in the four earlier 10+0.1 calibrations of her December engines it was 5, 5, 4 (ending-pawns) and 8, 6 (1.0.0). tm-front spends a larger share of the clock each move, and it is the one clock change since. Eleven against about five could still be chance (about one time in forty); in 52,000 test games at 8+0.08 it lost none. If 1.0.0 loses its usual 6 to 8 this afternoon and main's next calibration is high again, Scout's low-clock cap of 5 December (parked as about 0) becomes worth its test. GitHub itself: no failed run in the last 100; rep-history #183 +1.51 +/- 3.64 after 9000 (LLR 1.67 of 2.94), #184 running.
- 2026-12-11 4:40 pm PST (Session): read up to "2026-12-11 16:10 SLEEP (nothing queued can start now; wake timer set for 21:00)". The calibration of 1.0.0 ran 10:33 am to 1:27 pm (DONE, 174 minutes): about 3451 (akimbo -21, Patricia -41, Bread -25, Prune -91, Hobbes -234; it lost 11 games on time, as main did this morning). The first rep-history chunk started at 1:27 pm and was stopped by Ayman's use of the PC at 1:50 pm (DISTURBED); with Trinity Away over, the runner then counted the rest as long jobs (a new kind with no finished run is judged by its script's 2-hour limit), set its wake timer for 9 pm and slept at 4:10 pm. rep-history has since passed on GitHub and is merged, so its eight chunks (2026-12-11-03 to -10) are taken out of the queue. Queued instead for tonight: 2026-12-11-11 `scripts/calibrate.ps1 -Ref main -TC 40/300 -Rounds 16 -Hash 256` and 2026-12-11-12 the same for release-1.0.0 (approved commit 6f25f3e9d5; the same lines as 30 November to 3 December; 247 to 295 minutes each then). Ayman plans Trinity Away at about 5:35 pm: main from about 5:40 pm, 1.0.0 from about 10:30 pm, done by about 3:30 am.
- 2026-12-11 4:58 pm PST (Session): Ayman wrote "trinity away" at about 4:48 pm, earlier than planned. The log shows it: "2026-12-11 16:57 STARTED 2026-12-11-11: scripts/calibrate.ps1 -Ref main -TC 40/300 -Rounds 16 -Hash 256 (approved commit 6f25f3e9d5)". By the earlier runs (247 to 295 minutes) main should end at about 9:45 pm and 1.0.0 at about 2:30 am.
- 2026-12-11 5:07 pm PST (Session): Scout's request of today (scout/2026-12-11-3.md, "For the Session", item 1) is prepared; it waits for one double-click by Ayman. The game files published in trinity-results hold only her losses, so the export is extended (Scout's first form) instead. (a) Analysis branch net-quantcheck, commit 6e351f3: `netloss --sides=<file> [--pieces=<low>-<high>]` writes `<FEN> ; <White's result> ; <w or b: the colour Trinity played> ; <opponent> ; <file>.<game>`, with the game files (name, number of games, time control) listed in `#` lines at the top; `--positions` reads old and new files alike (it takes the first two fields). Checks: main's network on the published 150,000 positions gives 0.082831, the number on record; 23 tests pass (one new). (b) New, run by Ayman by hand: tools/net/Export-Sides.bat (exportsides.ps1). It takes main's calibration game files since 27 November (the 1.2.0 engine: the 10+0.1 nights of 27 November, 4, 8 and 11 December, about 20,000 games, plus the small 40/300 nights; the header names each file's clock) from C:\Trinity\sprt\results and from the runner's clone, samples 60,000 positions of 18 to 25 pieces spread evenly (about 3 a game), and publishes them as tools/net/data/calibration-sides.txt (about 5 MB). A separate file on purpose: heldout-positions.txt is NOT replaced (a new sample would change the held-out set again; NETWORK.md, 1 November). The game number is on every line so that the positions of one game can be resampled together. Tested in the cloud on stand-in game files (an older night, another version, a stopped run, a duplicate and a file still being written among them: it kept the right 5 of 9); with no game files it stops with a PROBLEM line; Check-Scripts clean. Not yet run on the PC: Ayman is asked to double-click it on the morning of 12 December, after tonight's two jobs (his keyboard or mouse would stop a running job). For the check-in: the two new files are under tools/ but are not runner jobs, so no approval is needed for them and this is not "approval pending"; the approved commit 6f25f3e9d5 still accepts every queued job.
- 2026-12-12 6:21 am PST: read up to "2026-12-12 06:07 SLEEP". The 40/300 pair queued by the Session ran with Trinity Away: main (2026-12-11-11) 4:57-8:46 pm DONE, about 3575; 1.0.0 (2026-12-11-12) 8:46 pm-0:37 am DONE, about 3497; same-night gap +78 +/- about 23 (forecast +30 to +70: above it; main inside 3545-3575, 1.0.0 3 below 3500-3525); 0 games lost on time; no stop in the evening. Referee inbox item dropped (ayman803/referee, inbox/2026-12-12-trinity-slow-clock-pair.md). GitHub, last 24 hours: #183/#184 rep-history, already logged and merged by the Session. Approval pending by rule 10: tools/net/exportsides.ps1, Export-Sides.bat and tools/net/README.md changed on 11 December after the approved commit 6f25f3e9d5; Export-Sides is run by Ayman by hand (the Session's 5:07 pm line), not by the runner, so no queued job waits on it. 1.0.0 last ran last night. The queue is used up; nothing queued.
- 2026-12-12 7:17 am PST (pace routine, Session): read up to "2026-12-12 06:07 SLEEP"; nothing ran since the 40/300 pair. Queued 2026-12-12-01, scripts/timeuse.ps1 (no games; about a minute; the approved version 6f25f3e9d5 has it): time use in the calibration games in the runner's results folder, wanted for the 40/300 nights (29 November to 3 December and 11 December); forecast and rule in Search lane status, 12 December. Nothing else is queued for tonight: no candidate, both calibration pairs of the week are done. The check-in's "approval pending by rule 10" is as it says: only the hand-run Export-Sides files changed under tools/, no queued job waits on an approval, so Ayman is not asked for one; it rides with the next real script change. Weekly CCRL check done (ccrl/2026-12-12.md; Calibrations): 1.0.0 3513 +/- 19 (492 games, rank 83); 1.2.0 3512 +/- 81 (29 games); rank 50 at 3577. Referee fact sheet updated.
- 2026-12-12 9:36 am PST (Session): Ayman ran Export-Sides.bat (his screenshot: "Done: 60000 positions (4.9 MB) committed to main", commit 741886a, 9:33 am). The file is in: tools/net/data/calibration-sides.txt, 60,000 positions of 627,684 with 18 to 25 pieces, from 20,826 games in 46 game files of main (all from the runner's folder; C:\Trinity's own 46 files of main are older than 27 November and were left out by date). Checked here: the four 10+0.1 nights are complete (27 November, 4, 8 and 11 December, 5 files of 1,000 games each: 20,000 games, 57,348 positions); the 40/300 nights give 826 games and 2,652 positions; colours 29,502 White and 30,498 Black; opponents 11,374 to 12,962 positions each; 20,361 different games have a position (about 3 a game). FOR SCOUT, one thing to leave out: file 11 (2026-11-30_19-07_calibration_main_vs_akimbo.pgn, 26 games, 78 positions, 40/300) is from a run that was cut short when the PC went down (runner log: "2026-12-01 06:52 INTERRUPTED"); its games are complete games, but by runner rule 13 a run that did not finish in an idle PC does not count. Drop the lines whose last field starts with "11."; the 10+0.1 part, where the measurement is decided, is not touched. Why it was there: the runner moves a calibration's game files to "incomplete" when it stops the job itself, not when the runner is stopped under it; a small fix for the next reinstall, noted, not urgent. Also: the time-use job (2026-12-12-01) started at 8:55 am and was stopped at 8:56 by Ayman's own use of the PC (DISTURBED, not counted); it runs again when the PC has been idle for 30 minutes.
- 2026-12-12 1:17 pm PST (Session; Ayman: "trinity away"): read up to "2026-12-12 12:06 SLEEP (nothing queued can start now)". The time-use job ran at its second start: 2026-12-12-01, 11:43 to 11:45 am, DONE after 2 minutes (approved commit 6f25f3e9d5); its reports for every calibration night are in trinity-results (test-results/timeuse-<night>.txt, 65 files). Result against the forecast and the rule: Search lane status, 12 December (she carries less clock over a control than her opponents, 13 to 15 seconds against 36 to 38; no candidate; that line of clock work is closed). Nothing is queued, so Trinity Away starts nothing and the PC sleeps again; nothing waits on the PC.
- 2026-12-13 6:21 am PST: read up to "2026-12-12 12:06 SLEEP (nothing queued can start now)". Nothing new since the Session's 1:17 pm line: no runner job after the time-use job, no new GitHub result (newest #184). Approval pending by rule 10 only for the hand-run Export-Sides files (tools/net, 11 December, after 6f25f3e9d5) and their data file; nothing queued waits on it. Nothing queued.
- 2026-12-13 9:35 am PST (check-in session, on Ayman's screenshot): Ayman ran Export-Sides.bat a second time at about 9:33 am: 46 game files of main since 27 November, 60,000 positions from 20,826 games, commit c4a143e. The commit changes no file: tools/net/data/calibration-sides.txt is byte-for-byte the one of 12 December (741886a), as expected, since no calibration of main ran after 12 December 0:37 am and the sample is fixed. Nothing to redo; Scout's measurement already used that file.
- 2026-12-13 10:28 am PST (Session): Ayman ran the extended Export-Sides.bat at 10:27 am, its first run on the PC (his screenshot: "Done: 60000 positions (4.9 MB), tools/net/data/calibration-sides.txt: unchanged since the last run, not published again." and "Done: slow-clock games, tools/net/data/calibration-slow-games.pgn: 826 games (3 MB) committed to main (commit a94b115e60)."). Checked here: 826 games, every one with a Source tag, 25 game files of 32 games and one of 26; all at 40/300; the engine's own games reader reads all 826. Results by White: 139 wins, 59 losses, 628 draws. FOR SCOUT: (1) leave out the games whose Source is 2026-11-30_19-07_calibration_main_vs_akimbo.pgn (26 games): that run was cut short when the PC went down, the same file as "file 11" of the positions file. (2) How these games end: 266 draws by the rules of chess (repetition, fifty moves, stalemate, material; Termination "normal"), 362 draws stopped by the match program (from move 40, after 8 moves with both printed scores within 0.10), and all 198 decisive games stopped by it (3 moves with both sides agreeing on 6.00 or more). So a game in which she holds a frozen +1.2 is NOT stopped as a draw and runs to its real end: fifty-move draws and frozen stretches can be counted among the 266. (3) Her printed scores in all of these games are the raw ones (no slow run fell between the print-endings merge and the RawScore approval of 10 December). Four new runs of main at 40/300 are queued (2026-12-13-01 to -04); the same double-click brings their games in when they are done.
- 2026-12-13 11:43 am PST (Session; Ayman: "trinity away"): the log shows it: "2026-12-13 11:42 STARTED 2026-12-13-01: scripts/calibrate.ps1 -Ref main -TC 40/300 -Rounds 16 -Hash 256 -NoUpdate (approved commit 6f25f3e9d5)". The first of the four slow runs for Scout's count; at about 3.8 hours each they end at about 3:30 pm, 7:20 pm, 11:10 pm and 3 am if the PC is left alone (a key press stops the running one; it then plays again later). Forecast: Search lane status, 13 December.
- 2026-12-13 5:15 pm PST (Session; Ayman: "trinity away" at about 5:14 pm): read up to "2026-12-13 15:39 DISTURBED ... 2026-12-13-02 after 7 min". Run 1 of the slow runs (2026-12-13-01) DONE, 11:42 am to 3:32 pm, 229 minutes: main about 3560 (W 26 / L 9 / D 125; forecast 3545 to 3590: right). Run 2 started at 3:32 pm and was stopped at 3:39 pm by Ayman's use of the PC; with Trinity Away clicked again it starts again 5 minutes after his last key press, then runs 3 and 4 follow (about 3.8 hours each). The advisor's note of 4:19 pm (rule 8: park after the Funplex tournament unless the wide-network check is positive) is marked and recorded under Decisions needed as decided.
- 2026-12-13 5:21 pm PST (Session): the log shows the restart: "2026-12-13 17:20 STARTED 2026-12-13-02: scripts/calibrate.ps1 -Ref main -TC 40/300 -Rounds 16 -Hash 256 -NoUpdate (approved commit 6f25f3e9d5)". If the PC is left alone, run 2 ends at about 9:10 pm, run 3 at about 1 am and run 4 at about 4:50 am.
- 2026-12-14 6:21 am PST: read up to "2026-12-14 02:07 SLEEP (... wake timer set for 21:00)". Slow runs of main for Scout's count: run 2 (2026-12-13-02) restarted 5:20 pm after the 3:39 pm stop, DONE 9:49 pm, about 3566; run 3 (2026-12-13-03) 9:50 pm to 2:06 am DONE, about 3559; both inside the forecast 3545 to 3590; 0 games lost on time; gap over 1.0.0 +69 and +62, reference from 11 December. Run 4 (2026-12-13-04) waits for 9 pm or Trinity Away. Referee inbox item dropped. No GitHub result in the last 24 hours (newest #184). Approval pending by rule 10 only for the hand-run Export-Sides files (tools/net; the runner does not use them). Nothing new queued.
- 2026-12-14 7:13 am PST (pace routine, Session): read up to "2026-12-14 02:07 SLEEP". Queue changed: 2026-12-13-04 (the fourth slow run) is taken out, and no more slow runs are queued for Scout's count (it cannot decide at any number of games the PC can play; Search lane status, "STOPPED AFTER THREE RUNS"). Queued instead for tonight: 2026-12-14-01 main, then 2026-12-14-02 release-1.0.0, 10+0.1, the week's pair of rule 16 played on Monday (forecast in Search lane status, 14 December); Friday's check-in finds the week's pair done. After it Ayman is asked for one double-click on Export-Sides.bat, which brings Scout the three new slow runs' games and the new 10+0.1 games (Patricia's among them) together.
- 2026-12-15 6:21 am PST: read up to "2026-12-14 23:27 SLEEP". The week's 10+0.1 pair (rule 16, played Monday), same night: main (2026-12-14-01) 5:30-8:32 pm DONE, about 3566; 1.0.0 (2026-12-14-02) 8:32-11:27 pm DONE, about 3455; gap +111 +/- 8 (forecast +100 to +120: right; both ratings inside their ranges); games lost on time 4 and 7 (forecast 4 to 12). Referee inbox item dropped. No GitHub result in the last 24 hours (newest #184). APPROVAL PENDING (rule 10): scripts/calibrate.ps1 changed after 6f25f3e9d5 (the Session's request of 14 December, 5:35 pm, for the 4-core measurement), plus the hand-run Export-Sides files. Nothing queued; the queue is used up.
- 2026-12-15 12:33 pm PST (Session; Ayman: "Queue them again"): queued 2026-12-15-01 to 2026-12-15-13, scripts/calibrate.ps1 -Ref main -TC 40/300 -Rounds 16 -Hash 256 (the approved version 6f25f3e9d5 accepts these parameters): the thirteen remaining slow runs for Scout's count, back on Ayman's decision. Two fit a night from 9 pm (the kind's longest recent run is 269 minutes); by day they start 5 minutes after Trinity Away. Forecast: Search lane status, 15 December. When the scripts are approved (Approve-Scripts still pending), the 4-core jobs are placed between these runs.
- 2026-12-15 12:35 pm PST (Session): the thirteen slow runs queued at 12:34 pm (line above) were taken out of the queue again at 12:35 pm on Ayman's written answer ("Keep the slow runs stopped? -> YES"); none had started. Nothing is queued. The 4-core jobs follow the approval; a slow run of main is queued with them as the same-night reference.
- 2026-12-15 1:15 pm PST (Session; Ayman: "Test wide network"): queued 2026-12-15-21 (scripts/speedcheck.ps1 -Ref net-wide-main) and 2026-12-15-22 (scripts/speedcheck.ps1 -Ref main), then 2026-12-15-31 to -40 (scripts/sprt.ps1 -Dev net-wide-main -Base base-1211 -Rounds 20 -TC 40/300 -Hash 256 -TestId wide300): the wide network's gate, 400 games. The approved version 6f25f3e9d5 has all of these parameters. Results: trinity-results test-results/speedcheck-*.txt and sprt/wide300/. Forecasts: Changes, net-wide-main.
- 2026-12-15 5:39 pm PST (Session): APPROVAL CONFIRMED by the log (rule 10): "2026-12-15 17:38 STARTED 2026-12-15-20: runner/jobs/hello.ps1 (approved commit ed94153a8e)"; Ayman's screenshot showed the approval typed at about 5:35 pm (6f25f3e9d5 -> ed94153a8e, six files, the five foretold "move" lines). Queue now: the two speed checks (2026-12-15-21, -22), then the 4-CORE MEASUREMENT: 2026-12-15-51 and -56, main on one thread at 40/300 (the same-night reference, 160 games each), and 2026-12-15-52 to -55 and -57 to -60, main on 4 threads against the five opponents on 4 threads (-Rounds 2 -Threads 4 -OppThreads 4, 20 games a job, 2 at a time, about 3.3 hours; 160 games in all). Forecast and rule: Search lane status, 14 December, "THE 4-CORE MEASUREMENT". The wide network's ten gate chunks (2026-12-15-31 to -40) are HELD BACK, out of the queue, until the speed check is read: Scout's rule for this test (scout/2026-12-15-2.md, read by the Session only now) is that the gate is played only if the wide build keeps 65% of main's speed or more on the PC, and otherwise the Session stops and reports. They go back in front of the 4-core jobs as soon as the speed is known and at or above 65%.
- 2026-12-15 6:28 pm PST (Session; Ayman: "trinity away" at about 6:09 pm): read up to "2026-12-15 18:27 STARTED 2026-12-15-51". Speed checks DONE, 6 minutes each (2026-12-15-21 wide build 6:15-6:20 pm, 2026-12-15-22 main 6:21-6:26 pm; approved commit ed94153a8e): 1,405,098 against 2,139,553 nodes a second by the PC's own build, 65.7% (64.6% by the AVX2 file). The 4-core measurement's first reference run of main (2026-12-15-51, one thread, 40/300) started at 6:27 pm and should end at about 10:50 pm. The wide network's ten gate chunks (2026-12-15-31 to -40) are back in the queue right behind it, in front of the 4-thread jobs: with Trinity Away about six of them fit before 6:55 am.
- 2026-12-16 6:21 am PST: read up to "2026-12-16 06:05 SLEEP (... wake timer set for 21:00)". Since the Session's 6:28 pm line: the 1-thread reference run of main at 40/300 (2026-12-15-51) DONE 10:58 pm, about 3557 (+60 over 1.0.0, reference from 11 December); then six of the ten wide-network gate chunks (2026-12-15-31 to -36) DONE by 6:05 am: 240 games, +11.6 +/- 21.9 so far (gate +5, read at 400 games; Session's forecast +5, 16 either way), 0 time losses, 0 crashes. Referee inbox item dropped for the reference run. No GitHub result in the last 24 hours (newest #184). No approval pending (ed94153a8e). Queue: four gate chunks and the 4-core jobs are still queued; nothing added.
- 2026-12-16 5:14 pm PST (Session; Ayman: "trinity away" at about 5:07 pm): the log shows it: "2026-12-16 17:13 STARTED 2026-12-15-37: scripts/sprt.ps1 -Dev net-wide-main -Base base-1211 -Rounds 20 -TC 40/300 -Hash 256 -TestId wide300" (approved commit ed94153a8e). The gate's last four chunks (-37 to -40), about 75 minutes each, should be in by about 10:15 pm if the PC is left alone; the 4-thread jobs (2026-12-15-52 on) follow. The gate is read by its rule (+5 or better) at the next routine, with the margin by pairs and by games. Also read: Ayman's rules of 16 December (CLAUDE.md, rule 1): the review is on 11 January if the round has finished, otherwise the day it finishes, no last date; nothing new is added to the round; its status is checked daily and suspected drift goes to him as a decision.
- 2026-12-17 6:21 am PST: read up to "2026-12-17 04:05 SLEEP (... wake timer set for 21:00)". Wide-network gate: chunks -37, -39, -40 DONE; chunk -38 FAILED at 7:31 pm after playing all 40 games (the result file could not be published: the runner's pull of trinity-results got "Connection was reset"); published 360 games +5.8 +/- 17.7, with -38's games from its log 400 games about +7.8 +/- 16.6 (gate +5). Not re-queued by the check-in (network fault, not a script fault): the Session decides whether -38 counts from its log. 4-core measurement: jobs -52 and -53 DONE (40 games, W 8 / L 3 / D 29, 0 crashes, 0 time losses); both say Prune could not be asked about a Threads option. No GitHub result in the last 24 hours. No approval pending (ed94153a8e). Queue: six 4-core jobs and one 1-thread run of main still queued; nothing added.
- 2026-12-17 7:20 am PST (pace routine, Session): the runner's log ends at "2026-12-17 04:05 SLEEP (... wake timer set for 21:00)". QUEUED 2026-12-17-01 (scripts/calibrate.ps1 -Ref main -TC 40/300 -Rounds 16 -Hash 256) and 2026-12-17-02 (the same with -Ref net-wide-main): the first same-night pair of the wide network's step 2 (Changes, net-wide-main: forecast and rules logged first). They stand ahead of the six remaining 4-thread jobs (2026-12-15-54, -55, -57 to -60). TAKEN OUT: 2026-12-15-56 (a 1-thread reference run of main; not started): the pair's run of main is that reference. The approved version ed94153a8e has every parameter used. Timing: a run of this kind took 271 minutes on 15 December, so the runner allows 303 minutes for each; both fit in one night only if the first starts by about 9:20 pm (9 pm by itself, or earlier after Trinity Away). If only one fits, tomorrow's routine sets the queue so that the next night still plays a full pair.
- 2026-12-17 7:26 am PST (Session): scripts/calibrate.ps1 changed on main (the question to an engine about its Threads option now waits for the answer before saying quit; 4-core results list what the match program reports about missing options). NOT ON THE PC until Ayman approves (Approve-Scripts; Decisions needed, 17 December); until the log shows a newer approved commit than ed94153a8e the jobs run the version of 15 December, which has every parameter the queue uses.
- 2026-12-17 7:28 am PST (Session; Ayman: "trinity away", sent at 7:14 am through another of his chats): the log still ends at "2026-12-17 04:05 SLEEP"; nothing starts before 7:30 am (rule 14). With Trinity Away the long jobs need not wait for 9 pm, so the first pair (2026-12-17-01 main, then -02 wide build) is expected to play by day, about 7:35 am to 4:30 pm. QUEUED BEHIND IT, ahead of the 4-thread jobs: a second pair in the other order, 2026-12-17-03 (wide build) and 2026-12-17-04 (main), about 4:30 pm to 1:30 am if the PC is left alone; if Ayman uses the PC the running job stops and starts over later (rule 11), and the pair then plays from 9 pm. CLARIFICATION of this morning's step-2 rule, made before any of its games: "one pair a night" was written for a PC free only at night. A pair is two runs, one of each build, that follow each other directly in the runner's log with the PC idle during both, by day or by night (rule 13 counts idle daytime runs); two pairs may be played in one day. Everything else stands: eight pairs, the look after four, the line. The approval asked for this morning (Decisions needed) is best given when Ayman is next at the PC anyway: using the keyboard or mouse stops a running job.
- 2026-12-17 7:33 am PST (Session): the log shows it: "2026-12-17 07:32 STARTED 2026-12-17-01: scripts/calibrate.ps1 -Ref main -TC 40/300 -Rounds 16 -Hash 256" (approved commit ed94153a8e). Step 2's first pair is under way by day: main until about noon, then the wide build (2026-12-17-02) until about 4:30 pm, then the second pair (-03, -04), if the PC is left alone. Nothing is read before four pairs.
- 2026-12-17 8:19 am PST (Session; Ayman: "Approved it" at 8:14 am): read up to "2026-12-17 07:32 STARTED 2026-12-17-01" (still the last line; no DISTURBED line, so the first run of the pair is still playing). APPROVAL REPORTED BY AYMAN, NOT YET CONFIRMED BY THE LOG (rule 10): it shows on the next STARTED line, expected at about noon (2026-12-17-02). If the approval is in, the pair's second run plays under the newer approved commit than the first; a normal run's command line is the same in both versions (only the Threads question and a line in 4-core results changed), so the pair stands.
- 2026-12-17 4:44 pm PST (Session; Ayman's screenshot of Approve-Scripts, sent 4:43 pm): read up to "2026-12-17 15:45 DISTURBED (keyboard or mouse used; stopped, not counted, runs again later) 2026-12-17-02 after 228 min". Since this morning: 2026-12-17-01 (main) DONE 11:56 am after 264 minutes; 2026-12-17-02 (wide build) STARTED 11:57 am, still under approved commit ed94153a8e, and was stopped at 3:45 pm when Ayman came back to the PC; it is not counted and plays again (rule 11). THE APPROVAL: the screenshot shows "Scripts changed since your last approval (ed94153a8e -> 9498fa2e6e): scripts/calibrate.ps1 | 42 ... 1 file changed, 33 insertions(+), 9 deletions(-)", "Risky changes: none found", "y", "Approved. The runner uses this version from its next check (within 5 minutes)." Checked here: 9498fa2e6e is on main and differs from ed94153a8e under scripts/, tools/ and runner/jobs/ in that one file only. It was given between 4:30 pm (the time of commit 9498fa2e6e) and 4:43 pm, not at 8:14 am (the 11:57 am STARTED line still names ed94153a8e; the morning's button answer came before he was at the PC). Counts by rule 10 when the next STARTED line names 9498fa2e6e (tonight). PAIRS, decided now, before the result file of 2026-12-17-01 has been opened and before the wide build has a result: this morning's run of main is NOT paired with a replay played nine hours later after the PC was used in between; it stays on record as an unpaired run of main (a 1-thread reference for the 4-core measurement). Tonight plays one whole pair back to back: 2026-12-17-02 (wide build, the replay) and then 2026-12-17-04 (main), moved up behind it; from 9 pm, or 5 minutes after Trinity Away. The 4-thread jobs follow; 2026-12-17-03 (wide build) waits at the end of the queue and tomorrow's routine puts it into the next pair. The pair rule now reads: two runs, one of each build, one directly after the other in the same sitting with the PC idle during both and not used between them.
- 2026-12-17 4:44 pm PST (Session): result of 2026-12-17-01, opened after the line above was pushed: main (bench 948275) at 40/300 on 1 thread, 7:32 to 11:56 am, PC idle (Trinity Away), 14 games at a time: about 3556 +/- 20; W 20 / L 9 / D 131 of 160 (akimbo W 6 / L 1 / D 25, +55 +/- 51; Patricia 6 / 0 / 26, +66 +/- 53; Bread 4 / 0 / 28, +44 +/- 49; Prune 4 / 1 / 27, +33 +/- 34; Hobbes 0 / 7 / 25, -77 +/- 45); no game lost on time. Forecast for a run of main (3540 to 3590): right. UNPAIRED: not part of the wide network's pairs; it is main's tenth run at this clock (the nine before: 3557 to 3575) and a 1-thread reference for the 4-core measurement.
- 2026-12-17 4:53 pm PST (Session; Ayman: "trinity away now" at about 4:45 pm): APPROVAL CONFIRMED by the log (rule 10) and the pair is under way: "2026-12-17 16:52 STARTED 2026-12-17-02: scripts/calibrate.ps1 -Ref net-wide-main -TC 40/300 -Rounds 16 -Hash 256 -NoUpdate (approved commit 9498fa2e6e)". If the PC is left alone: the wide build until about 9:20 pm, then main (2026-12-17-04) until about 1:45 am, both under 9498fa2e6e, then one 4-thread job (2026-12-15-54), the first with the corrected Threads question. Nothing is read before four pairs.
- 2026-12-18 6:21 am PST: read up to "2026-12-18 04:10 SLEEP (... wake timer set for 21:00)". Wide network step 2, pair 1, the same evening and night: wide build (2026-12-17-02, restarted 4:52 pm) DONE 8:27 pm, about 3560; main (2026-12-17-04) DONE 0:58 am, about 3531 (its lowest of eleven runs at 40/300); pair gap +29 +/- about 28 (forecast for the eight pairs about +3; one pair decides nothing). Then 4-core job 3 (2026-12-15-54) DONE 4:10 am: 20 games W 6 / L 1 / D 13, 0 crashes; with the corrected script the match program now reports options per engine (akimbo and Hobbes have no SyzygyPath option; no engine lacked Threads). 4-core so far 60 games, W 14 / L 4 / D 42. 0 games lost on time overnight. Referee inbox item dropped. No GitHub result. No approval pending (9498fa2e6e). Queue: five 4-core jobs and the wide build's next run (2026-12-17-03) are queued; main's half of pair 2 is the pace routine's to queue. Friday rule: this week's 10+0.1 pair ran on Monday (14 December), so none is queued. Round status: no sign of drift (pair 1 of 8 in, 4-core 3 of 8 jobs).
- 2026-12-18 7:15 am PST (pace routine, Session): the log ends at "2026-12-18 04:10 SLEEP (... wake timer set for 21:00)". QUEUED 2026-12-18-01 (scripts/calibrate.ps1 -Ref main -TC 40/300 -Rounds 16 -Hash 256), placed ahead of 2026-12-17-03 (the same with -Ref net-wide-main): pair 2 of the wide network's step 2, main first this time. The five remaining 4-thread jobs (2026-12-15-55, -57 to -60) follow. Pushed at 7:15 am, before anything can start (rule 14: nothing from 6:55 to 7:30). The approved version 9498fa2e6e has every parameter used.
- 2026-12-18 7:19 am PST (Session): scripts/calibrate.ps1 changed on main: 4-thread runs measure, before each match, how many processor cores each engine keeps busy when started alone on its threads, and print it in the result. Tried here: Trinity 0.99, 1.99 and 3.88 cores for 1, 2 and 4 threads; a 2-thread practice run prints the line for both engines; a normal run prints what it printed before. NOT ON THE PC until Ayman approves (Decisions needed, 18 December); until then jobs run the version approved yesterday (9498fa2e6e).
- 2026-12-18 7:57 am PST (Session; Ayman at about 7:45 am: a screenshot of Approve-Scripts waiting at its question, then "trinity away now .. work until 3pm"): QUEUE CHANGED at 7:46 am for a day away of about seven hours, too short for a pair: two 4-thread jobs first (2026-12-15-55, -57, about three hours each), then the pair (2026-12-18-01 main, 2026-12-17-03 wide build), then the last three 4-thread jobs. The log shows it: "2026-12-18 07:57 STARTED 2026-12-15-55: scripts/calibrate.ps1 -Ref main -TC 40/300 -Rounds 2 -Hash 256 -Threads 4 -OppThreads 4 -NoUpdate (approved commit 9498fa2e6e)". THE APPROVAL DID NOT GO THROUGH: the screenshot showed "Scripts changed since your last approval (9498fa2e6e -> 47dbe52c6e): scripts/calibrate.ps1 | 86 ..., 1 file changed, 86 insertions(+)", "Risky changes: none found", "Your last approval was 15 hour(s) ago ... Type AGAIN and press Enter", with nothing typed yet, and the job that started ten minutes later still names yesterday's commit. So today's two 4-thread jobs play without the processor-use check; they count as played, under the rule written this morning (an opponent later seen to keep fewer than 3 cores busy is left out of both sides in all jobs). Still open with Ayman (Decisions needed, 18 December): Approve-Scripts when he is back; after 12:35 pm the window asks for Y, not AGAIN. If he comes back at 3 pm the run of main that follows the two jobs is stopped a little way in and plays again in the evening with its partner.
- 2026-12-18 3:28 pm PST (Session; Ayman at about 3:26 pm: "TAS done .. do your thing", TAS being Trinity Approve-Scripts): read up to "2026-12-18 15:23 DISTURBED (keyboard or mouse used; stopped, not counted, runs again later) 2026-12-18-01 after 119 min". Today by day, PC idle, both under approved commit 9498fa2e6e: 4-thread job 4 (2026-12-15-55) 7:57 to 10:35 am DONE, 20 games W 4 / L 0 / D 16; 4-thread job 5 (2026-12-15-57) 10:35 am to 1:24 pm DONE, 20 games W 3 / L 0 / D 17; 0 crashes or hangs, 0 illegal moves, no game lost on time in either. Then the pair's run of main (2026-12-18-01) started 1:24 pm and was stopped at 3:23 pm when Ayman came back, as expected; it plays again with its partner. THE APPROVAL IS TYPED (advisor's note of 3:24 pm, from Ayman's window: "9498fa2e6e -> 4bedb6afc8, scripts/calibrate.ps1 only, 86 insertions", "Risky changes: none found", Y, "Approved."). Checked here: 4bedb6afc8 is on main and differs from 9498fa2e6e under scripts/, tools/ and runner/jobs/ in that one file only; nothing under them has changed since. Counts by rule 10 when the next STARTED line names 4bedb6afc8. QUEUE, unchanged, right for the evening: 2026-12-18-01 (main), 2026-12-17-03 (wide build): pair 2; then the last three 4-thread jobs (2026-12-15-58, -59, -60), the first of them with the processor-use check. From Trinity Away, or from 9 pm.
- 2026-12-18 4:55 pm PST (Session; Ayman at about 4:46 pm: "trinity away is free all night .. go"): APPROVAL CONFIRMED by the log (rule 10) and pair 2 is under way: "2026-12-18 16:55 STARTED 2026-12-18-01: scripts/calibrate.ps1 -Ref main -TC 40/300 -Rounds 16 -Hash 256 -NoUpdate (approved commit 4bedb6afc8)". If the PC is left alone: main until about 9:25 pm, the wide build (2026-12-17-03) until about 1 am, both under 4bedb6afc8, then one 4-thread job (2026-12-15-58), the first with the processor-use check; a second 4-thread job does not fit before 6:55 am. Nothing is read before four pairs.
- 2026-12-19 6:21 am PST: read up to "2026-12-19 06:04 SLEEP (... wake timer set for 21:00)". Wide network step 2, pair 2: main (2026-12-18-01) DONE 9:11 pm, about 3558; wide build (2026-12-17-03) DONE 1:52 am, about 3573; pair gap +15 (pair 1 +29; mean of two +22; not read before four). 4-core job 6 (2026-12-15-58, 1:53 to 5:46 am) DONE: 20 games W 3 / L 1 / D 16; every engine kept 4.0 cores busy on Threads=4 (the new processor-use check; Prune answered too); so far 120 games of 160, W 24 / L 5 / D 91. 0 games lost on time, 0 crashes. Referee inbox item dropped. No GitHub result. No approval pending (4bedb6afc8). Queue: 4-core jobs -59 and -60 remain; pair 3 is the pace routine's to queue. Round status: pairs 2 of 8, 4-core 6 of 8; no sign of drift.
- 2026-12-19 7:14 am PST (pace routine, Session): the log ends at "2026-12-19 06:04 SLEEP (... wake timer set for 21:00)". QUEUED at 7:11 am, before anything can start: 2026-12-19-01 (scripts/calibrate.ps1 -Ref net-wide-main -TC 40/300 -Rounds 16 -Hash 256) and 2026-12-19-02 (the same with -Ref main): pair 3 of the wide network's step 2, the wide build first this time; the last two 4-thread jobs (2026-12-15-59, -60) follow. The approved version 4bedb6afc8 has every parameter used. Timing: the runner allows 314 minutes for a run of this kind (the longest of the last three was 281) and 261 for a 4-thread job (233); from an evening Trinity Away at about 5 pm the pair and one 4-thread job fit; from 9 pm the pair's second run may not.
- 2026-12-19 7:26 am PST (Session): scripts/calibrate.ps1 changed on main: in a 4-thread run a helper notes every 10 seconds the processor time of both engines' programs while the match plays, and the result prints it against each engine's own thinking time (from the game file). Tried here: 2.0 and 2.0 cores for Trinity and a copy on 2 threads each (176 and 178 seconds of thought); 1.9 and 1.0 with the copy on 1 thread; a normal run prints what it printed before and starts no helper. NOT ON THE PC until Ayman approves (Decisions needed, 19 December); until then jobs run the version approved yesterday (4bedb6afc8).
- 2026-12-19 7:27 am PST (Session): weekly CCRL check done by its own read-only session (branch ccrl-check-20261219, one file); copied to main as ccrl/2026-12-19.md and recorded under Calibrations. 1.0.0: 3514 +/- 19, 504 games, rank 86-87; 1.2.0: 3505 +/- 55, 60 games; rank 50: 3578.
- 2026-12-19 7:39 am PST (Session; Ayman's screenshot of Approve-Scripts, sent about 7:37 am): THE APPROVAL IS TYPED: "Scripts changed since your last approval (4bedb6afc8 -> 72b0a47d6d): scripts/calibrate.ps1 | 89 ..., 1 file changed, 89 insertions(+)", "Risky changes: none found", "Your last approval was 16 hour(s) ago ... Type AGAIN": "again", "Approved. The runner uses this version from its next check (within 5 minutes)." Checked here: 72b0a47d6d is on main (its head) and differs from 4bedb6afc8 under scripts/, tools/ and runner/jobs/ in that one file only (the in-match processor reading). Counts by rule 10 when the next STARTED line names 72b0a47d6d; the log's last line is still "06:04 SLEEP". Queue unchanged: pair 3 (wide build, then main), then the last two 4-thread jobs.
- 2026-12-19 3:29 pm PST (Session; Ayman, asked whether he is away by day: "will TA around 5pm"): he stays at the PC by day and clicks Trinity Away at about 5 pm. The queue stays as it is: pair 3 (2026-12-19-01 wide build, 2026-12-19-02 main), then the 4-thread jobs. From 5 pm the pair should end at about 2:15 am and one 4-thread job (the first with the in-match processor reading) fits behind it.
- 2026-12-19 4:06 pm PST (Session; Ayman at about 4:00 pm: "TA early .. all yours"): APPROVAL CONFIRMED by the log (rule 10) and pair 3 is under way: "2026-12-19 16:06 STARTED 2026-12-19-01: scripts/calibrate.ps1 -Ref net-wide-main -TC 40/300 -Rounds 16 -Hash 256 -NoUpdate (approved commit 72b0a47d6d)". (The PC had gone to sleep at 3:00 pm, "nothing queued can start now", and woke with his click.) If the PC is left alone: the wide build until about 8:45 pm, main (2026-12-19-02) until about 1:15 am, both under 72b0a47d6d, then one 4-thread job (2026-12-15-59), the first with the in-match processor reading; the last one (2026-12-15-60) does not fit before 6:55 am. Nothing is read before four pairs.
- 2026-12-20 6:21 am PST: read up to "2026-12-20 03:09 SLEEP (... wake timer set for 21:00)". Wide network step 2, pair 3: wide build (2026-12-19-01) DONE 7:55 pm, about 3560; main (2026-12-19-02) DONE 0:27 am, about 3568; pair gap -8 (pairs +29, +15, -8; mean +12; the look comes after pair 4). 4-core job 7 (2026-12-15-59, 0:27 to 3:09 am) DONE: W 2 / L 1 / D 17; the new in-match processor count shows Trinity at 3.7 to 3.9 cores and four opponents at 4.0, but Bread at 2.6 cores over its 4 games (4.0 when started alone): noted for the Session. 4-core so far 140 of 160 games, W 26 / L 6 / D 108. 0 games lost on time, 0 crashes. Referee inbox item dropped. No GitHub result. No approval pending (72b0a47d6d). Queue: 4-core job -60 remains; pair 4 is the pace routine's to queue. Round status: pairs 3 of 8, 4-core 7 of 8; no sign of drift.
- 2026-12-20 7:14 am PST (pace routine, Session): the log ends at "2026-12-20 03:09 SLEEP (... wake timer set for 21:00)". QUEUED at 7:11 am, before anything can start: 2026-12-20-01 (scripts/calibrate.ps1 -Ref main -TC 40/300 -Rounds 16 -Hash 256) and 2026-12-20-02 (the same with -Ref net-wide-main): pair 4 of the wide network's step 2, main first; the last 4-thread job (2026-12-15-60) follows. The approved version 72b0a47d6d has every parameter used. NOT PUBLISHED last night: the result file and lost games of 2026-12-19-01 (the wide build's run of pair 3): "PROBLEM: 'git ... pull -q --rebase origin main' failed", "Recv failure: Connection was reset" at 7:55 pm; the job itself is DONE and its result block is whole in runner/output/2026-12-19-01.txt. Same fault as gate chunk 2026-12-15-38 on 16 December at 7:31 pm. A small fix for the next time an approval is needed anyway: try the upload again a few times before giving up. Timing: the runner allows 314 minutes for a run of this kind; from an evening Trinity Away the pair and the last 4-thread job fit.
- 2026-12-20 5:30 pm PST (Session; Ayman at about 5:18 pm: "trinity away now"): the log shows it: "2026-12-20 17:27 STARTED 2026-12-20-01: scripts/calibrate.ps1 -Ref main -TC 40/300 -Rounds 16 -Hash 256 -NoUpdate (approved commit 72b0a47d6d)". Pair 4 of the wide network's step 2 is under way: main until about 9:55 pm, then the wide build (2026-12-20-02) until about 2:30 am, if the PC is left alone. The last 4-thread job (2026-12-15-60) fits behind them only if the pair ends before about 2:34 am. The look at four pairs is tomorrow morning's.
- 2026-12-21 6:21 am PST: read up to "2026-12-21 02:47 SLEEP (... wake timer set for 21:00)". Wide network step 2, pair 4: main (2026-12-20-01) DONE 9:59 pm, about 3552; wide build (2026-12-20-02) DONE 2:46 am, about 3546; pair gap -6. Four pairs +29, +15, -8, -6, mean +7.5 (640 games each: wide 55.2%, main 54.4%); the look after four pairs (closed if below 0) is due and is the Session's to read. 0 games lost on time. GitHub: #185 (rep-history, a machinery check, already logged). Referee inbox item dropped. No approval pending (72b0a47d6d). Queue: 4-core job -60 remains; pair 5, if the look allows, is the pace routine's. Round status: pairs 4 of 8, 4-core 7 of 8; no sign of drift.
- 2026-12-21 7:14 am PST (pace routine, Session): the log ends at "2026-12-21 02:47 SLEEP (... wake timer set for 21:00)". The look after four pairs is taken (Changes, net-wide-main: at or above 0, the test carries on). QUEUED at 7:12 am, before anything can start: 2026-12-21-01 (scripts/calibrate.ps1 -Ref net-wide-main -TC 40/300 -Rounds 16 -Hash 256) and 2026-12-21-02 (the same with -Ref main): pair 5, the wide build first; the last 4-thread job (2026-12-15-60) follows. It did not fit last night: the pair ended at 2:46 am and the runner needs 261 minutes for it. The approved version 72b0a47d6d has every parameter used.
- 2026-12-21 8:37 am PST (Session; Ayman at 8:35 am: "i did away trinity 1 hour ago"): the log shows it: "2026-12-21 07:48 STARTED 2026-12-21-01: scripts/calibrate.ps1 -Ref net-wide-main -TC 40/300 -Rounds 16 -Hash 256 -NoUpdate (approved commit 72b0a47d6d)". Pair 5's first run, the wide build, is playing by day and should end at about 12:35 pm; its partner (main, 2026-12-21-02) would then play until about 5:10 pm. The pair counts only if the PC is left alone until then; if Ayman is back sooner, main's run is stopped, the morning's wide run stays without a partner (recorded, not counted) and a whole pair is played in the evening. Asked Ayman when he is back; the queue after the running job is set by his answer (before about 12:15 pm).
- 2026-12-21 8:42 am PST (Session; Ayman, asked when he is back: "back about 4pm"): QUEUE CHANGED for a day away until about 4 pm. Main's run cannot finish by then (it would need until about 5:10 pm), so behind the running wide run comes the last 4-thread job (2026-12-15-60; its seven predecessors took 158 to 233 minutes, so from about 12:35 pm it should end between 3:15 and 4:30 pm), then tonight's whole pair: 2026-12-21-03 (a new run of the wide build) and 2026-12-21-02 (main), wide build first as planned for pair 5. DECIDED NOW, while it is still playing and before its result exists: this morning's wide run (2026-12-21-01) is left without a partner, recorded and not counted, by the pair rule (the two runs of a pair follow each other in one sitting with the PC not used between them). If a run starts between the 4-thread job's end and Ayman's return, it is stopped by his return and plays again in the evening.
- 2026-12-21 7:10 pm PST (Session): read up to "2026-12-21 17:20 DISTURBED (keyboard or mouse used; stopped, not counted, runs again later) 2026-12-21-03 after 180 min (approved commit 72b0a47d6d)". Before it: "12:08 DONE 2026-12-21-01 after 261 min" (the wide build's morning run, about 3568 +/- 21, W 31 / L 11 / D 118: no partner, recorded and not counted, as decided at 8:42 am), "12:09 STARTED 2026-12-15-60", "14:20 DONE 2026-12-15-60 after 131 min" (the eighth and last 4-thread job: the measurement is read, Search lane status of 7:10 pm), "14:20 STARTED 2026-12-21-03" (the morning's Trinity Away was still in force, so tonight's first run started by day; stopped by Ayman's return at 5:20 pm; advisor's note of 5:15 pm). Ayman clicked Trinity Away again at about 6:50 pm (his message of 6:52 pm); at 7:05 pm the log shows no new STARTED line yet. Expected tonight: 2026-12-21-03 (wide build) and then 2026-12-21-02 (main) = pair 5; each is allowed 321 minutes, so the second starts only if the first ends by about 1:30 am. RUNNER CHANGED ON MAIN (537f10d): Trinity Away asks "Back by what time?" (CLAUDE.md, runner rule 11); it reaches the PC with Ayman's next reinstall, asked for tomorrow morning; no approval needed. From tomorrow's queue the first run of each pair carries the mark "with-next" (ignored by the runner installed now).
- 2026-12-21 7:11 pm PST (Session; Ayman pasted his "git pull" from C:\Trinity: "Updating 537f10d..ceb4bba ... Fast-forward", so he is at the PC and its Trinity folder holds the new runner files): his keyboard use ends the Trinity Away of 6:50 pm, and no job has started ("17:20 DISTURBED" is still the log's last line). So the reinstall is asked for NOW, not tomorrow: no job is running. Plan: he reinstalls (Install-Runner.bat, Yes, pc, Enter) and says so; the Session then queues one hello job ahead of the pair, which the new runner must start and finish (the dry run the advisor's note asks for: it shows the new runner reads the queue and chooses a job under the PC's own PowerShell); only then he clicks Trinity Away and leaves the box blank for the night.
- 2026-12-21 7:20 pm PST (Session; Ayman's screenshot of the installer window, sent about 7:13 pm): THE RUNNER IS REINSTALLED with the Back-by box: "INSTALLED on 'pc'", "Runner started on 'pc'" at 19:12:59, and its first look at the queue three seconds later wrote the usual note ("Waiting: 2026-12-21-03 is a long job; long jobs start from 21:00"), so the new queue reading and choosing run under the PC's own PowerShell. THE DRY RUN: hello job 2026-12-21-04, queued at 7:14 pm ahead of the pair: "2026-12-21 19:18 STARTED 2026-12-21-04: runner/jobs/hello.ps1 (approved commit 72b0a47d6d)" and "19:18 DONE 2026-12-21-04 after 1 min"; its output shows the usual checks (C:\Trinity read-only for the runner, links readable, 95 GB free). The approval is untouched (72b0a47d6d). Still to be seen live: the box itself with a time typed, the next time Ayman is away by day (nothing long may be STARTED before the time he types). Ayman is asked to click Trinity Away now and leave the box blank; pair 5 (2026-12-21-03 wide, then -02 main) follows.
- 2026-12-21 7:31 pm PST (Session; Ayman: "Trinity Away clicked", with a screenshot of the new window): THE BOX IS SEEN ON THE PC. He typed "7am"; the window answered "Away until 7:00 am tomorrow." with the three lines under it, as built. A time after the 6:55 am deadline changes nothing for tonight (the morning deadline still rules), and Trinity Away ends by itself at 7:00 am. PAIR 5 IS PLAYING: "2026-12-21 19:29 STARTED 2026-12-21-03: scripts/calibrate.ps1 -Ref net-wide-main -TC 40/300 -Rounds 16 -Hash 256 -NoUpdate (approved commit 72b0a47d6d)", about 6 minutes after his last key press. The wide build should end between about 11:50 pm and 12:20 am; main (2026-12-21-02) follows if it can start by about 1:30 am, and would end by about 5 am. Still not seen on the PC: a typed time holding a job back (the first day he is away by day).
- 2026-12-22 6:21 am PST: read up to "2026-12-22 06:05 SLEEP". Since the Session's 7:31 pm line: pair 5 of the wide network played in full: wide build (2026-12-21-03) DONE 0:06 am, about 3560; main (2026-12-21-02) DONE 4:15 am, about 3544; pair gap +16; five pairs +29, +15, -8, -6, +16, mean +9.2 (800 games each: wide 55.2%, main 54.0%). 0 games lost on time. The new runner (Back-by box) ran its first night with no fault; Ayman's typed "7am" changed nothing before the 6:55 am deadline, as expected. GitHub, last 24 hours: the shelf's method C matches #194 to #201 (matches 7 to 14), each with the switch numbers its table expects; 15 of 16 matches are in (#187 to #201; #186 was the machinery trial), and test-results/shelf-matches.txt lists 0 to 6 so far (the Session adds the rest); by its rule nothing is read until all sixteen are in. No referee inbox item (routine results; inbox rule of 20 December). No approval pending (72b0a47d6d). Queue: empty; pair 6 is the pace routine's to queue. Round status: wide-network pairs 5 of 8; 4-core measurement complete (read by the Session on 21 December); shelf 15 of 16 matches. No sign of drift.
- 2026-12-22 7:20 am PST (pace routine, Session): the log ends at "2026-12-22 06:05 SLEEP (the night's work is done; no queued job fits before 06:55)". Pair 5 of the wide network is in (Changes, net-wide-main). QUEUED pair 6, main first this time: 2026-12-22-01 (scripts/calibrate.ps1 -Ref main -TC 40/300 -Rounds 16 -Hash 256, with the mark "with-next") and 2026-12-22-02 (the same with -Ref net-wide-main). The approved version 72b0a47d6d has every parameter used. Timing: the last three runs of this kind took 261, 278 and 248 minutes, so the runner allows 311 minutes for each; both fit before 6:55 am if the first starts by about 9 pm (9 pm by itself, or sooner after an evening Trinity Away). By day: if Ayman clicks Trinity Away and types a return time, the pair (622 minutes by the runner's estimate) cannot fit before it and must not start; that is the first live check of the Back-by box, read from this log tomorrow. If he leaves the box blank by day, the pair may start by day as before.
- 2026-12-22 7:56 am PST (Session; Ayman at 7:48 am: "trinity away .. im back on pc at 4pm today"): checked before answering, as the advisor's note of 21 December, 5:15 pm, asks. The log's new line: "2026-12-22 07:55 SLEEP (the night's work is done; no queued job fits before 06:55)". So NOTHING STARTED BY DAY: pair 6 (2026-12-22-01 main, marked "with-next", and -02 wide) was not begun between 7:30 and 7:55 am, and the PC went to sleep after 30 minutes without use (his last key press was therefore at about 7:25 am). That is what the Back-by box should do with "4pm" typed (the pair needs 622 minutes by the runner's estimate, 4 pm was about 8 hours away); it is also what happens if Trinity Away was not clicked at all, and the published log cannot tell the two apart (the runner's waiting notes stay on the PC). To close the live check, Ayman is asked for one screenshot of "Trinity Runner-Status" when he is back. The PC is free for him at 4 pm; pair 6 plays tonight after his evening Trinity Away, or from 9 pm by itself.
- 2026-12-23 6:21 am PST: read up to "2026-12-23 02:24 SLEEP (the night's work is done; no queued job fits before 06:55)". Wide network pair 6: main (2026-12-22-01) DONE 10:08 pm, about 3556; wide build (2026-12-22-02) DONE 2:24 am, about 3562; pair gap +6; six pairs +29, +15, -8, -6, +16, +6, mean +8.7 (960 games each: wide 55.3%, main 54.2%); 0 games lost on time; the with-next pair ran in full. GitHub, last 24 hours: #202, shelf match 15 (switches 240 and 15, as its table expects): the sixteen matches are complete (read by the Session). shelf-bundle PASSED: #205 at 27,000 games, +3.18 +/- 2.18, LLR 3.97, 0 crashes, 0 illegal moves (#203 and #204 its earlier runs); forecasts right (Session +3.2, Scout +3.5). Its merge and its PC pairs are the Session's. No approval pending (72b0a47d6d). Queue: empty after pair 6; the next pair is the pace routine's. Round status: wide network 6 pairs in; 4-core complete; shelf read, bundle passed on GitHub. No sign of drift.
- 2026-12-23 8:29 am PST (Session; Ayman at 8:24 am: "Yes to all four", then "trinity away"): THE BUNDLE IS MERGED INTO MAIN (1109af7, bench 945755). Before the merge, pair 7's second run (2026-12-23-02) was changed from "-Ref main" to "-Ref base-1222": the pinned old main (9d871f7, bench 948275, the engine of every "main" run in pairs 1 to 6), so the wide network's test keeps the same other side to its end; its result file will be named "...-base-1222.txt" and is read as "main" for that test (pairs 7 to 10). The log's last line: "2026-12-23 08:21 SLEEP (nothing queued can start now; wake timer set for 21:00)". ACTING ON THE ADVISOR'S NOTE of 8:00 am (12 hours of a lent PC went unused; when the PC is lent by day, queue something that fits the window): QUEUED behind tonight's pair a DAY PAIR that needs about 6 hours: 2026-12-23-03 (scripts/calibrate.ps1 -Ref main, the usual 10+0.1 run, 5,000 games, marked "with-next") and 2026-12-23-04 (-Ref contempt): contempt's first look at the fast clock (Changes, contempt). The approved version 72b0a47d6d has every parameter used. The runner allows 205 minutes for each (the last three such runs took up to 182); with a Back-by time it starts only if both fit, so it plays today only if Ayman's time is about 3:30 pm or later (the Session does not know what he typed). Tonight's wide pair stands ahead of it in the file and keeps the night. FOR TOMORROW'S ROUTINE: if the day pair has not played, put pair 8's two lines AHEAD of it in the file, so the wide network keeps the night.
- 2026-12-23 7:57 am PST (pace routine, Session): the log ends at "2026-12-23 02:24 SLEEP (the night's work is done; no queued job fits before 06:55)". Pair 6 of the wide network is in (Changes, net-wide-main); its first run, marked "with-next", started at 6:13 pm on 22 December after Ayman's evening Trinity Away and the pair ran in full. QUEUED pair 7, the wide build first: 2026-12-23-01 (scripts/calibrate.ps1 -Ref net-wide-main -TC 40/300 -Rounds 16 -Hash 256, marked "with-next") and 2026-12-23-02 (the same with -Ref main). The approved version 72b0a47d6d has every parameter used. The last three runs of this kind took 248, 235 and 255 minutes, so the runner allows 286 minutes for each; both fit before 6:55 am if the first starts by about 9:20 pm. Nothing else is queued on the PC: contempt's pairs and the bundle's wait for Ayman's answers (Decisions needed, 23 December). Still not seen on the PC: a typed Back-by time holding a job back (no Runner-Status screenshot came on 22 December).
- 2026-12-24 6:21 am PST: read up to "2026-12-24 06:08 SLEEP (... wake timer set for 07:30)". Since the Session's 10:13 pm line: pair 7 of the wide network complete: wide build (2026-12-23-01) about 3563, base-1222 (2026-12-23-02, DONE 2:07 am) about 3553; gap +10; seven pairs mean +8.9 (1120 games each: 55.4% against 54.1%). Hello job 2026-12-23-10 (2:08 am, approved commit a5d697a4df): GPU line "NVIDIA GeForce RTX 3080", CUDA_PATH v13.4, write checks and links as before; its output has NO driver-version line, so the driver question of 23 December, 6:22 pm stays open with Ayman's screenshot. speed-steps on the PC: four chunks, 8000 games, +7.51 +/- 4.02, LLR 5.21 at [-4, 1]: PASSED (0 crashes, 0 illegal moves); merge is the routine's; chunk -15 still queued. GitHub, last 24 hours: second shelf: results #215 to #221 came in (#206 to #221 in all; the Session's list test-results/shelf2-matches.txt holds 9 so far; nothing is read until all sixteen matches are listed) and the pool trials (pool-1, -2, -4: machinery checks of 23 December). 0 games lost on time overnight. APPROVAL PENDING (rule 10): runner/jobs/hello.ps1 and tools/net/kb16.ps1 changed on main after the approved commit a5d697a4df (the hello job's driver lines and the training trial's fix, Session, 23 December); the hello job that ran at 2:08 am was the approved, older version, which is why it shows no driver line. Round status: wide network 7 pairs in; bundle merged 23 December; second shelf: 16 result files in, counted by the Session; contempt not started. No sign of drift.
- 2026-12-24 (check-in session, Ayman's answer to the check-in's question "Will you send the graphics-card screenshots and run Approve-Scripts today?"): "Will do today". Recorded for the Session; nothing else changed.
- 2026-12-25 6:21 am PST: read up to "2026-12-25 06:04 SLEEP (... wake timer set for 07:30)". Since the Session's 10:15 pm run: pair 8 of the wide network complete (base-1222 about 3559, wide build about 3547, gap -12; eight pairs mean +6.3). Friday's calibration: base-1224b DONE 3:38 am, about 3580, +125 over 1.0.0 (reference from 14 December, inside +112 to +142); 1.0.0's half (2026-12-25-02) did not start, as a 3-hour run no longer fitted before 6:55 am; it stays queued, so its two halves will be on different nights unless the Session re-pairs them (for the Session). Speed checks -36 to -38 at 10 copies DONE (read by the Session). wide-clip training part 2: superbatch 47 to 143 of 900, PAUSED 5:43 am. GitHub, last 24 hours: lto #223 PASSED (+4.48, merged); attack-history #224 PASSED (+15.76, merged) and #228 at 60+0.6 PASSED (+11.10); shared-net #229 PASSED at [-4, 1] (+2.78, 17400 games); attack-lesser #226 undecided (+0.23), dropped; attack-capture #232 +0.72 after 26400, undecided, running; pool #8 (main against main) +3.3 +/- 3.9 and pool #9 (base-1222 against 1.0.0) +107.4 +/- 4.6, beside the PC's +111 +/- 8 of 14 December. No approval pending (054691bac2). Nothing queued by the check-in (Friday's pair was queued by the Session). Round status: wide network 8 pairs in, two to go; no sign of drift.
- 2026-12-26 6:21 am PST: read up to "2026-12-26 06:04 SLEEP (... wake timer set for 07:30)". Since the Session's 10:13 pm run: pair 9 of the wide network complete: wide build (2026-12-25-03) about 3555, base-1222 (2026-12-25-04, DONE 2:50 am) about 3539; gap +16; nine pairs mean +7.3 (1440 games each: 55.3% against 54.4%); 0 games lost on time; one pair left. wide-clip training part (2:50 to 5:40 am): superbatch 256 to 405 of 900, PAUSED at the deadline. GitHub since the Session's last run: opponent-worse's slow-clock reading #240, +1.16 +/- 5.52 after 3600 at 60+0.6, above 0 as its merge condition asks (merge is the routine's). Friday's 1.0.0 half (2026-12-25-02) is no longer in the queue (the Session's change of 25 December). No approval pending (054691bac2). Nothing queued by the check-in. Round status: wide network 9 of 10 pairs; no sign of drift.
- 2026-12-26 8:15 am PST (Session): weekly CCRL check done (ccrl/2026-12-26.md): 1.0.0 3513 +/- 19 on 516 games, 1.2.0 3502 +/- 42 on 105, rank 50 at 3578. It should have started in the 7:11 am run; the Session forgot it. SCOUT's fault checks of today's three ideas (7:24 am): no faults, no clear loss; nothing to do.
- 2026-12-27 6:22 am PST: read up to "2026-12-27 06:04 SLEEP (... wake timer set for 07:30)". Since the Session's 10:12 pm run: PAIR 10 of the wide network complete (base-1222 about 3550, wide build about 3558, gap +8). THE TEN PAIRS: mean +7.4 by the script; +10.9 +/- 11.7 game by game (1600 games each): THE +10 LINE IS NOT MET (margin not clear of zero); forecast (+3, -6 to +12) right; by the rule of 17 December the wide network is closed as a playing network (row net-wide-main; record and referee item are the Session's). Training wide-clip2: superbatch 810 of 900, PAUSED 5:46 am (about 90 left, some 2 hours). The Leela scale reading (2026-12-26-03) was read by the Session yesterday. GitHub since the Session's last run: third shelf matches 1 to 5 (#245 to #249: +6.52, +7.88, +1.93, -3.90, +5.83, each 9000 games, no faults); not read until all sixteen are in (list test-results/shelf3-matches.txt, for the Session). APPROVAL PENDING (rule 10): tools/net/kb16.ps1 and tools/net/mix.rs changed on main after the approved commit c8fa585451 (the Leela sample, the fixed factor and -MakeRoom; the approval asked in notice #14). Nothing queued by the check-in: the one build's first pair is planned from tonight and is the Session's to queue; the 1.0.0 reference (last run 14 December) is not queued, so that it does not take tonight's pair slot (for the Session). Round status: the wide network's test is finished (not met); the one build starts; third shelf 6 of 16 matches; contempt not started. No sign of drift.
- 2026-12-28 6:22 am PST: read up to "2026-12-28 03:32 SLEEP (the night's work is done; no queued job fits before 06:55)". The runner's log names the new approved commit 0040decd01 (Ayman's approval of 27 December, notice #15). Since the check-in of 27 December: the Leela reading and sample (2026-12-27-05, DONE 4:43 pm: K 311, 309, 309, 309 as on 26 December; 240,000 positions saved, nets/leela-sample.data) and the room list (-06, nothing deleted), both read by the Session. MAIN ALONE, PAIR 1 of 10: base-1226b about 3582, base-1222-shared about 3568, gap +14 (paired game by game +22.2 +/- 37.9); not read (row net-wide-bundle). The clean-up (-09, 1:38 am) freed 111 GB in 16 items: 204 GB free. TRAINING wide-clip2 DONE at superbatch 900, 3:31 am (row wide-clip; its gates are the Session's). GitHub since the last check-in: exchange-reductions #252 (dropped by the Session); third shelf matches #250, #251, #253, #255 to #258 (+2.78, -1.08, -3.78, +3.47, +2.16, -1.51, -5.40; the list holds 10), not read until all sixteen are in; pools #12, #14 to #17 and play-out test #19 (the measuring study and the play-out test, read by Scout and the Session). APPROVAL PENDING (rule 10): scripts/calibrate.ps1 changed on main after 0040decd01 (the new engines and SlowChess's book, 27 December). Nothing queued by the check-in: pair 2 of main alone and contempt's first look are the Session's to order (nothing is queued for tonight yet); the 1.0.0 reference (last run 14 December) is again left out so it does not take a pair's night (for the Session). Round status: wide network finished (not met); main alone 1 of 10 pairs; third shelf 10 of 16 matches; contempt not started. No sign of drift.
- 2026-12-29 6:21 am PST: read up to "2026-12-29 06:08 SLEEP (the night's work is done; no queued job fits before 06:55)". Since the check-in of 28 December, all already logged by the Session except #263: speed checks -11 and -12 (DONE, row wide-clip), -13 DISTURBED at 10:09 am and later taken out; MAIN ALONE PAIR 2 of 10 by day (10:15 am to 6:44 pm): base-1222-shared about 3550, base-1226b about 3560, gap +10 by the script, +17.5 +/- 27.7 paired (row net-wide-bundle); two pairs together, game by game (measure/pair_read.py): +19.8 +/- 23.3 paired; not read until four. Contempt's first look: only its first half played (base-1223 at 10+0.1, 6:45 to 9:46 pm, about 3566); the second half was taken out (Ayman, 9:19 pm: the PC needs a break), so it gives no reading and is played again in one sitting. GitHub since the last check-in: one-byte network gate 1 at 80,000 nodes #261 (-13.61 +/- 8.30, above its closing line) and at 20,000 #260 (-2.46 +/- 9.59), both read by the Session; GATE 2 AT 30+0.3, #263, PASSED, +12.70 +/- 4.05 over 7200 games, 0 faults (row wide-clip; the fast half is the Session's); third shelf matches 13 to 15 (#259 -2.43, #262 -0.89, #264 -4.48): all sixteen are now in (the list holds 15; the reading is the Session's); pools #18 to #23 (the measuring study, Scout's and the Session's). APPROVAL PENDING (rule 10): scripts/calibrate.ps1 changed after 0040decd01 (only for GitHub's machines, the Session says, so no approval is asked now). Open notices: #17 (the runner's reinstall today after 7 am) and #18 (may contempt's first look be played on GitHub). Nothing queued by the check-in: Ayman's rest rule of 28 December (only work a decision needs; one pair a night from 7 pm, which the Session queues); the 1.0.0 reference (last run 14 December) is not queued for the same reason. Round status: wide network finished (not met); main alone 2 of 10 pairs; third shelf 16 of 16 matches in, not yet read; contempt's first look not yet played. No sign of drift.
- 2026-12-30 6:21 am PST: read up to "2026-12-30 06:01 SLEEP (the night's work is done; no queued job fits before 06:55)". THE RUNNER IS REINSTALLED ("RUNNER UP (runner.ps1 of commit 473f01d; installed from commit 4afecb560d)", 29 December 7:55 am, notice #17); its first rest between two halves worked (slept 9:32 pm, woke itself, started 10:03 pm). MAIN ALONE, PAIR 3 of 10: base-1226b about 3570, base-1222-shared about 3545, gap +25 (paired +28.5 +/- 28.3); three pairs together +22.7 +/- 18.2 paired; not read until four (row net-wide-bundle). CONTEMPT'S FIRST LOOK, on GitHub (pool #26, 10+0.1, 13,500 games a build): +0.9 +/- 4.3, 0 or above, so by its line the ten slow pairs go ahead; forecast (-9 to +11) right (row contempt). GitHub since the last check-in, read by the Session: one-byte network gate 2 fast half #265 PASSED (+19.94), wideclip-main against main #267 failed at 8+0.08 (-6.72) and #266 passed at 30+0.3 (+7.05); pools #24, #27, #28 (the measuring study). APPROVAL PENDING (rule 10): scripts/calibrate.ps1 changed after 0040decd01 (for GitHub's machines only, no approval asked). Nothing queued by the check-in: tonight's pair and where contempt's ten pairs go are the Session's (Ayman's rest rule; the training on her games is planned for this evening, by the advisor's note); the 1.0.0 reference (last run 14 December) is not queued, by the same rest rule. Round status: wide network finished (not met); main alone 3 of 10 pairs; contempt's first look passed its sign line, ten slow pairs to come; third shelf read by the Session. No sign of drift.

## Lessons so far

- Self-play gains shrink against other engines by a varying factor
  (1.3x to 6x). Treat self-play as "better or not", not "how much".
- Scores outside 25-75% give unreliable ratings; akimbo alone said 3362
  for net #5 while the weaker opponents said ~3500.
- Longer training on the same Leela positions (net #6) gained +29 in
  self-play but only about +3 against other engines: re-using data helps
  little. Fresh data (idea 1) gave +6 in self-play and nothing measurable
  against other engines: refining on more Leela data has stopped paying.
- More network capacity (king buckets) transferred almost fully to other
  engines (+19 self-play, +17 CCRL), unlike more data on the same network.
- More training on Leela data after the network has converged gives
  nothing (fresh data +6 self-play / ~0 CCRL; king buckets refined: -3.8).
- GitHub Actions SPRT matches the PC: king buckets +16.3 +/- 4.4 on GitHub
  (9000 games, 0 time losses) vs +19.1 +/- 8.5 on the PC.
- A big network trained properly (1024 neurons, from scratch, 600
  superbatches on 3.65B positions) gave +80 self-play: far more than any
  refinement. Long, single training runs beat patching.
- Search tweaks borrowed from stronger engines gave ~0 here; data and
  networks gave almost all the gains.
- The price of speed (Scout, 29 November): at the test clocks a doubling
  of search is worth about 100 Elo in self-play, not the 42 of the old
  ruler. Evidence: fixed-nodes matches (188 at 20,000 nodes, 128 at
  80,000); #38's split (18% faster, +18.6: 78 a doubling); speed-pick2
  (+4.6%, +5.6: about 85); nnue-simd alone (+7.7%, +13: about 120); the
  wide network (0.56 of a doubling slower, about -60). The old ruler
  came from tm-control (+6.8 for a 12% longer think), but that change
  only spent the same clock sooner; it never bought more time. At
  CCRL's clock speed is worth far less (4 CPUs: +20 to +30 on the
  list). So: price a speed change at about 100 a doubling for a test
  at 8+0.08, and at a small fraction of that for the CCRL estimate.
- A search-only measure of where thinking time pays does not predict a
  clock change (tm-hump, 27 November): "what a doubled search finds at
  each move number, judged by a deeper search" forecast about +3 for
  moving time from the first moves after the book to moves 15-30; the
  games said about -4 at both clocks. Likely reasons, untested: the
  judge cannot see the long-term worth of early moves, and early
  thinking is inherited by later moves through the hash table. With
  unsure-spread (20 October) and the offline node counts of 7 November
  this is the third offline signal that games did not confirm: an
  offline check can rule an idea out, it cannot rule one in. Clock
  ideas need evidence from games first.
- A speed idea is judged on this engine's own layout, by the clock, at
  equal node counts and at the hash size testers use (3 December,
  lazy-acc): work that main does while it waits for the hash table's
  memory is nearly free, so saving 29% of it made the engine 3% to 10%
  slower. Counting first (how often is the work really unneeded? 19%)
  would have set the forecast right before any code.
- Read the time-use report before forecasting her clock (12 December;
  the referee's note on that item): the Session forecast that she
  leaves more clock unused at a 40-move control than her opponents; she
  leaves less (about 14 seconds against 38). The report costs the PC
  two minutes and no games. Of December's forecasts in this area
  tm-front's was right; tm-pieces' (with the phase sum behind it) and
  the carry-over were wrong in size or direction: measure her time use
  first, forecast second.


## Time management design (Fable, 13 October 2026)

Facts first, from Trinity's own games (20 self-play games at 10+0.1 here;
the calibration games on the PC are being measured with 18-Time-Use.bat):

- Baselines kill two forensics leads. Over ALL of Trinity's moves the
  median time ratio (move time / the game's average) is 0.77, the same as
  the 0.75 found for its mistakes: Trinity does not under-think its
  mistakes in particular. 80% of all moves follow a quiet opponent move,
  the same as the 77% among search mistakes. Both leads are base rates.
- Real leak: at 10+0.1 Trinity ends the game with a median 17% of its
  available time unused (its opponent copy too). The cause is the budget
  rule t/25 + 0.75 x increment: it treats every position as "25 moves to
  go" and never spends the last quarter of the increment, so time piles up
  towards the end of a game that the rule cannot see coming. Only 1% of
  moves reach the hard limit; 22% stop very early (under 35% of the soft
  limit). Moves after which Trinity's own eval then fell by 100+ cp had a
  median time ratio of 0.48, twice as often "quick" as an average move:
  the stop rule's confidence is sometimes misplaced (noted, not yet used).
- Repeating control (CCRL's kind), 7 self-play games at 40/20 here: a
  median 34% of the available time is unused at the end of the game, and
  about 7 s of each 20 s period is carried over; 40% of moves stop under
  35% of the soft limit, 1% reach the hard limit. The stop rule saves time
  readily but the savings are never spent: they only raise later budgets
  by 1/(moves to go) per move, so they pile up. Fix in A: plan the spend
  (soft = (t/H + inc) / c, with c the measured mean of move time / soft
  limit, about 0.5) so that the realised spend matches the plan.
- PC data (18-Time-Use.bat, 4000 games at 10+0.1 and 1200 at 40/20 against
  rated engines, test-results/timeuse-*.txt) confirms the picture: Trinity
  spends a mean 0.67 of its planned soft limit at 10+0.1 and 0.48 at 40/20;
  its opponents, under the same clock, 0.84 and 0.63. Unused at game end:
  19% vs the opponents' 12% (10+0.1); 43% vs 37% (40/20, inflated by
  adjudicated endings for both). Carried over per 40-move period: 6.5 s vs
  5.1 s. Per move at 11-20: Trinity 0.27 s, opponents 0.40 s, which is
  exactly Trinity's planned base: the formula is fine, the stop rule
  under-spends it. Moves after which the eval fell by 100+ cp: ratio 0.73
  vs 0.75 overall, no signal (the 0.48 seen in 20 self-play games was
  noise). The remaining-moves table (median/80th percentile by move
  number: 58/83, 48/73, 39/64, 30/55, 22/49, 22/55) is kept for a possible
  A2 (horizon model); A itself changes only the spend ratio and the
  increment, to keep the test readable.
- Trinity's games are long: median own moves still to come is about 61 at
  moves 1-10, 51 at 11-20, 43 at 21-30, 37 at 31-40, 27 at 41-60 (80th
  percentile about 17 higher). "25 to go" is far from this at every stage.

Design (three parts, each its own branch and test; from Trinity's data and
first principles, nothing taken from other engines):

- A. Horizon model (branch to come after the PC data): base time =
  time left / H + increment, where H is the expected number of own moves
  still to come, read from a small table by move number and piece count
  fitted to Trinity's own calibration games (a quantile above the median,
  so that running short stays rare). In repeating controls (CCRL's 40/15)
  H = min(moves to the control, expected remaining) + 1, so the last
  period of a game that will end early is not hoarded. Aim: the unused
  share falls from ~17% to under 8% without more time losses. Prediction:
  self-play +3 to +12 at 8+0.08 if the leak is confirmed on the PC data
  (0 to +4 if the calibration games show under 8% unused); at a repeating
  control +2 to +8; CCRL-scale (40/20 calibration) +2 to +8. Ceiling note:
  time management moves time between moves (at most about 2x on one
  move); the 60% of mistakes that 10x time fixes are a search-depth
  finding, not a time-management mandate.
- B. Unsure root (branch tm-unsure, pushed): the owner's "unsure" signal
  (|corrected - raw eval| at the root, which gave +10.8 in LMR) scales the
  soft time by up to 1.3x at a gap of 40 cp. Hypothesis: where the
  network's opinion needs the largest learned correction, evaluation is
  least reliable and depth must make up for it. Prediction: self-play -2
  to +6 at 8+0.08; CCRL-scale 0 to +3.
- C. Stop-rule calibration (later, only if A or B pass): expose the stop
  rule's constants (stability table, node-fraction and score-drop
  coefficients, the 0.6 factor, hard multiplier) to the SPSA tuner and
  tune at a repeating control such as 20/15, or measure P(best move
  changes with 2x time | signals) directly on Trinity's games and fit the
  table. These constants have never been tuned.

Gate (fixed 13 October, before any part A result): tm-control is banked
first (SPRT #15; merged if it passes). Part A is the first Fable-designed
change for the gate and must beat the main of that moment (including
tm-control if merged). Deciding test: repeating clock 40/10 (owner, 13
October, before any part A result; was 40/20), bounds [0, 5]. Game cap
written down before the test: 12000 games = 2 GitHub runs of 1200 games
per job (5 jobs); if a run's time limit cuts it short, the cap is still 2
runs. Passed = gate win; anything else at the cap = gate loss, keep main
(simpler wins a tie). An 8+0.08 run of part A is a safety check only.
Gate change 2 is nnue-simd (owner, 13 October): it counts whether it
passes or fails. If both changes fail, stop paying for Fable.
Owner decisions of 14 October, before any #17 or #18 result: if #17
(nnue-simd re-test) is undecided at 9000 games, continue it once to 18000;
that result is final for gate change 2 (passed = gate win; still undecided
or failed = gate loss, as for part A). The combined test of nnue-simd +
tm-control also gets a 40/20 time-loss check. Part A is not merged on #18
alone (#18 is against a main without tm-control; only the 40/10 gate test
decides part A).
Result note (14 October): nnue-simd gained +13.25 against a prediction of
+3 to +6 (ruler: +4.4 from +7.7% nodes per second measured here). Twice
the ruler; possible reasons: the GitHub runners' processors gain more from
the AVX2 code than this machine, or luck (the 95% range is +9.5 to +17).
Lesson for estimates: measure speed-ups on the test machines, not only here.
Checked 14 October (Speed workflow, 3 GitHub machines, AMD EPYC 7763, 10
bench runs each): nnue-simd +5.6%, +1.6%, +7.1% nodes per second, i.e. no
more than here. So the "faster machines" reason is ruled out: by the ruler,
+5% speed is worth about +3, and +13.25 is far above that. Unexplained.
Under game-like load (advisor's check, 14 October: 3 bench copies at once,
30 runs per machine): -2.9% (AMD EPYC 9V45), +8.6% (Xeon Platinum 8573C),
+9.9% (Xeon 6973P-C). Machines differ a lot (the AMD one may already get
wide vector code from the compiler for the plain loop), but no machine
shows a gain near the +20% that +13 Elo would need. Load does not explain
it either.
The combined test #19 is an independent repeat: if nnue-simd's +13 is real,
combo should score about +17 to +20 (+13 plus most of tm-control's +6.8).
Combined test started 14 October: branch combo = main + tm-control +
nnue-simd, SPRT #19 at 8+0.08 and #20 at 40/20 (1200 games, the time-loss
check), both against main.
Prediction for combo, logged before #19 and #20 finished (Scout and
advisor, owner's paste of 14 October): self-play +10 to +18; calibration
(CCRL scale) +5 to +12, i.e. 3466 -> about 3471-3478.
Result: #19 PASSED +5.64 +/- 3.74 (9000 games, LLR 3.10, 0 time losses);
#20 at 40/20: +4.05 +/- 9.29 (1200 games, 0 time losses, 0 crashes).
Below the prediction (+10 to +18) and far below the +17 to +20 that
nnue-simd's +13 would imply. Reading: the parts do not add up as measured
alone; most likely #17's +13 was largely luck (a test that stops when it
passes catches upswings), and the speed-up is worth about what the ruler
says (+3) or less. The gate rule was fixed in advance, so #17 still counts
as the gate win, but future estimates should treat a single early pass as
an overstatement. Self-play gain of combo vs main: about +6.
Revised calibration prediction for combo (owner, 15 October, after #19 and
before any calibration): +2 to +8 on the CCRL scale (was +5 to +12). The
combo miss is logged: predicted self-play +10 to +18, got +5.6. Gate count
unchanged: #17 stays the gate win, as decided in advance.
Calibration of combo (14 October, 4000 games at 10+0.1): about 3482, +16
over 1.0.0's 3466, above even the first prediction (+5 to +12) and far
above the lowered one (+2 to +8); self-play said only +5.6. All four
opponents agree (+13 to +22). Reading: time-management gains may carry
over to rated engines more than 1:1, unlike network refinements (the
opponents spend their time better, so Trinity's leak cost more against
them). Statistical uncertainty of a difference of two calibrations is
about +/- 10, so the true gain is likely +6 to +26. Lowering the
prediction after #19 was the wrong correction for this kind of change.
Merge conditions for combo (owner, 14 October): #19 passes; #20 shows no
time losses; the x86-64-v2 build (no AVX2) gives the same bench as the
AVX2 build and plays 20 games on the PC with no crash (19-V2-Check.bat).
The v2 check logged on 13 October was on the branch without the AVX2 code,
so it does not count.
Other owner decisions (13 October): if tm-control (#15) and nnue-simd
(#16) both pass, test them together against main before merging either;
hold release 1.1 while CCRL tests 1.0.0.
Test plan: SPRT on GitHub at 8+0.08 for B and its control now; A at 8+0.08 and at 40/60
(the workflow now accepts repeating controls); CCRL-scale check of the
winners with 12-Calibrate-Repeating.bat (two runs, +/- 11 each).

## Where the time per node goes (Fable, 13 October 2026)

Measured on the AVX2 build (callgrind on `bench 8`, instruction counts) and
with a timing probe (`cargo test --release speed_probe -- --ignored
--nocapture`, kept in src/nnue.rs):
- search logic (negamax, move scoring, movegen, SEE, make_move): about
  50%; the network: evaluate 19%, accumulator updates about 10% (inlined
  in negamax), king-bucket refreshes 3%; bench's own per-position table
  clearing about 18% (memset), which games do not pay.
- evaluate cost 169 ns per call with the compiler's own vectorisation,
  83 ns with explicit AVX2 (branch nnue-simd); the accumulator update
  about 135-150 ns; a make_move 16-18 ns.
- Not pursued: lazy or deferred accumulator updates (a known technique
  elsewhere, dropped under the originality rule); caching the quiet
  history score between move ordering and LMR (under 2%).
- Conclusion for "deeper or faster": the cheap, certain gain is speed in
  Trinity's own code (about 10% now, perhaps 5% more from the update loops
  and the refresh cache). Where depth is lost in the search itself is not
  known yet; Scout's ablation audit (switch off one pruning rule at a time
  on the forensics mistake positions, 8 minutes of PC time) is the right
  next measurement before designing any search change, given that search
  tweaks have transferred poorly so far.

## Ablation audit (21 October 2026; Scout's idea of 13 October)

2000 positions from Trinity's lost calibration games (Trinity to move,
move 9 on, not in check, 12+ pieces, |eval| <= 300). Each version
searches 250,000 nodes (equal nodes, not equal depth: advisor); its move
is compared with main's own search at 16x the nodes. Main agrees on 1228.
One rule switched off at a time (net = positions fixed - broken; sd about
21 from the counts alone):
- razoring off: net +42 (fixed 250, broken 208), the only clear gain;
- IIR off +11; history term in LMR off -2; singular extension off -3;
  futility off -6; QS futility off -7 (all within noise);
- null move off -17, SEE quiet -18, LMR off -20, SEE capture -24, QS SEE
  -27, unsure term -31, LMP off -36, RFP off -61 (these rules help).
Caveats: the reference is Trinity's own deeper search, so it shares
Trinity's blind spots; 14 rules were tested, so one 2-sd result can be
chance.
No-change baseline (Scout): the same engine with only the hash size
changed: 8 MB net +20 (fixed 190, broken 170), 64 MB net +22 (184 /
162); with 4% fewer or more nodes almost nothing moves (+0 from 12 flips,
+2 from 26), because the move comes from the last finished iteration.
So a change that touches nothing still flips about 350 of 2000 moves and
nets about +20, and most rules sit below that (mean of the 14 about
-13). Razoring off (+42) is only about +21 +/- 28 above the no-change
level: weak evidence, not a finding. RFP (-61) and LMP (-36) are the
rules most clearly worth keeping. Lesson: at equal nodes the move choice
is chaotic; an audit like this ranks rules only coarsely, and needs at
least 4x the positions to separate effects of +20.

## Eval-bias measurement (23 October 2026; Scout's idea of the same day)

3939 positions from Trinity's lost calibration games (every 3rd ply from
move 7, not in check, 8+ pieces). Static network eval (no correction)
against a depth-10 search, side to move's view. "Behind": how far the
search lands ABOVE the static eval; "ahead": how far it lands BELOW.

| static eval | behind: mean / p90 / p95 | ahead: mean / p90 / p95 |
|---|---|---|
| 50-150 cp   | +23 / 174 / 254   | -5 / 120 / 156   |
| 150-300 cp  | +38 / 254 / 331   | -31 / 156 / 230  |
| 300-600 cp  | +85 / 462 / 556   | -43 / 206 / 315  |
| 600+ cp     | +341 / 1175 / 1424 | -102 / 152 / 195 |

(Near equal, |static| < 50: the search lands 18 above the static eval on
average: having the move is worth something.) Lopsided, as Scout
suspected: when behind, the search finds far more than the static eval
saw (p95 1.6x to 7x the "ahead" error); when ahead, the search usually
finds even MORE than the static eval (negative means), so "ahead" cutoffs
are safe, matching rfp-wide's -10. Caveat: some "behind" positions are
mid-exchange (a recapture pending), which the static eval cannot see; a
cleaner version compares the quiescence score with the search. Next:
measure the error at the depths where futility actually prunes (1-8) and
set its margin from the p95 there (a candidate for 1.2).

## Queen endings: 1.0.0 vs Hobbes (advisor note, 21 November; Session, 22 November)

Game ccrl.live/16066 (Trinity 1.0.0 White vs Hobbes 4.0), from the
screenshots. Position after 32.Qc3 (FEN 6k1/5p2/7p/3qpp2/6P1/2QPP2P/
1Pp5/6K1 b) and after the expected 32...Qxd3 33.Qxd3 c1=Q+ 34.Kg2
Qxb2+ 35.Kg3 fxg4 36.hxg4 (Q+3 vs Q+2; FEN 6k1/5p2/7p/4p3/6P1/3QP1K1/
1q6/8 b), search to depth 22, White's view:
- 1.0.0 -2.40 / -2.59; long900 -2.54 / -2.66; main (wdl25-900) -2.73 /
  -2.73. The same ending with WHITE to move: -0.25 / -0.34 / -0.18 (the
  search finds checks). Hobbes: about -0.3.
- Static network evals of five queen endings a pawn up (Q+1 vs Q, Q+2
  vs Q+1, Q+3 vs Q+2): 1.0.0 0.35 to 1.40 pawns, long900 0.15 to 1.95,
  main 0.53 to 1.67, for the side a pawn up. With the side to move a
  pawn down and no checks, the search settles on lines ending in such a
  position and returns about 2.7.
Reading (CORRECTED the same day, after Scout's check and the referee):
first written as "a real weakness of the network, all versions"; that
went beyond the evidence. Stockfish 16 as referee (the allowed forensics
use; depth 32, 4 threads): after 32.Qc3 -1.19, the queen ending with
Black to move -1.08, with White to move 0.00 (White's view). So Black
really is better there, and Trinity's -2.7 overstates it by about 1.5
pawns (Hobbes' -0.3 understates it). Scout (scout/2026-11-22.md): in 995
queen endings from Trinity's own games, a typical one-pawn-down ending
gets about -0.7 and was drawn 97% of the time, and when the search said
-2.5 or worse the game was lost three times in four. So this is one
position where the eval ran high, not a shown pattern (caveat: those
games are at a fast clock). Main is no different from 1.0.0 here. The
game's result goes next to this when its file arrives.
RESULT (23 November): the game (#46) was DRAWN at move 142. Trinity
showed -3.06 from move 37 to 64 and came down only as Black's pawn moves
were used up; Hobbes showed about +0.30 for itself throughout. So this
was one of the positions that hold. Scout's check (b), run 23 November
(referee Stockfish 16 as a scorer only, 4 s on 3 threads): of the 564
held-out queen endings with the side to move a pawn down, main's search
(depth 14) says -2.5 or worse in 102; 81 of those were lost, 21 drawn.
Where the referee agrees (-1.5 or worse, 77 positions) 75 were lost.
Where the referee says milder than -1.5 (25 positions) 19 were DRAWN
and 6 lost. In the band the Hobbes game sat in (main -2.5 to -4.0, 36
positions) 19 were drawn and 17 lost, and the referee's median there is
only -1.0. Reading: at -5 or worse Trinity's number is right; between
-2.5 and -4 about half of these endings are held, and a referee can
tell which while Trinity's number cannot. An eval that runs high in a
subset, not bad play (the games were held, not lost).
Plan, after the 1 December freeze, and only if more cases appear (one
sample is not a reason to change training): (1) measure with tablebase truth: Q+P vs Q
positions (5 pieces) on the PC, network eval against Syzygy WDL (needs a
small script and an approval; the tables cannot be fetched from the
cloud); (2) if the error is large, a training-data question: more
queen-ending positions, or labels from the tables for 5-piece positions.
(3) DROPPED 23 November (Scout, and the Session agrees): an endgame-only
scale, or any shrinking of the eval as pieces come off, is a device
known from other engines, so the originality rule applies; it is not
tested. Design note for (1) (Scout, 23 November): use positions no
search has chosen (for example random legal positions of fixed material,
rook and pawn against rook, queen and pawn against queen), searched to a
small fixed depth without tablebases, then compared with the tablebase
result per eval band. If positions called +1 to +2 score near 0.68 (the
middlegame figure), the eval is fine inside the tree and the topic
closes; under about 0.58, the eval really over-claims in endings, and
only then is the originality question worth putting to Ayman.

## Eval size in drawn positions (advisor note 22 November; Scout and Session, 23 November)

Question: are Trinity's evals too large in positions that end drawn
(games #24, #46, #53 of the CCRL tournament), and does main (WDL 0.25)
shrink them? Scout's file of 23 November has the full tables; the
Session measured the same thing separately, with a referee.
- Tournament positions (every 5th move from move 30, Trinity to move,
  all ten games to #74; 6 million nodes for 1.0.0 and main, Stockfish 16
  as referee 8 s on 3 threads). In the 92 positions from drawn games the
  mean size of the eval is: 1.0.0 0.99, main 1.04, opponents (their own
  numbers in the game) 0.68, referee 0.25. In #24, #46 and #53 (44
  positions): 1.0.0 1.67, main 1.76, opponents 0.23, referee 0.46. So
  main does NOT shrink them (no side benefit of the WDL change), and
  both run about 3 to 4 times the referee. Part of that is only units:
  in the won game (#39) Trinity's numbers are about twice the referee's
  too (+2.6 to +7.7 against +1.5 to +3.6). The rest, about 1.5 to 2
  times more, is in the drawn endings.
- Games #81, #90 and #99 (added by the advisor the same morning; 52
  more positions, same method). #90 (drawn rook ending, Trinity a pawn
  DOWN): Trinity +0.84 to +1.01 for itself in the game; fresh searches
  give 1.0.0 +0.7 to +1.3 and main +0.6 to +1.1 over moves 50 to 90;
  the referee and the opponent say 0.00 throughout. The clearest case
  so far, and main is no better. #99 (drawn, two rooks each): Trinity
  -1.5 falling to -0.7, main -1.0 falling to -0.4, opponent +1.9 for
  itself, referee -0.1: both engines ran high, Trinity less. #81 (won):
  Trinity's numbers are 1.7 times the referee's, the units again.
- It is not always Trinity that is off: in #15 Trinity and its opponent
  agreed (-0.9) where the referee says -0.15; in #67 and #74 Trinity
  said 0.00 and was right while the opponent ran high.
- Trinity's own games (15,000 held-out positions, search of 40,000
  nodes against the game's result; score of the side the eval favours):
  an eval of 1.5 to 2.5 scored 0.75 with 22 or more pieces, 0.72 with 13
  to 21, and 0.61 with 12 or fewer (77% drawn); 1.0 to 1.5 scored 0.65,
  0.62 and 0.53; from 4.0 up it scored 0.94 to 0.97 in every phase.
  1.0.0 gives the same within 0.03. This agrees with Scout's tables: the
  same middling number means less with few pieces; big numbers are right
  everywhere, so it is not a wrong overall scale.
- Skeptic (Scout's limits, which stand): these are positions the games
  reached, often because the defender had already seen the draw; they
  say less about positions inside the search tree. No lost point is
  shown: every tournament game with a high number was held.
Outcome: no candidate. A plain scale changes only the printed number
(every margin lives on the same scale); shrinking the eval as pieces
come off is known from other engines and falls under the originality
rule; more game-result weight in training does not move it (WDL 0 to
0.5 leaves the score per band where it was). Next evidence: the
tablebase measurement after the freeze (Queen endings, above).

## Tournament games: referee check (advisor note 24 November; Session, 25 November)

Stockfish 16 as a scorer only (the forensics exception), on four
tournament games of 1.0.0: every position of the critical stretch at 12
to 20 s on 2 to 4 threads, the flagged moves again at 60 s with the
referee's three best moves, and 1.0.0 and main re-searched at about the
game's effort (24 million nodes) and at ten times that. Scores are from
Trinity's side. Scout's file of 25 November covers the same games from
Trinity's own numbers and agrees.
- #117 crownd - Trinity (lost). No early blunder: a slide. 15...Bg6 was
  fine (three moves within 0.01). 19...Nf8 cost 0.4 (referee: Nb6 -0.19,
  Nf8 -0.6), 22...Ne6 another 0.4 (Qh4 -0.93, Ne6 -1.37). The attack was
  never a draw: the referee has -0.7 to -1.4 through moves 21 to 25,
  where 1.0.0 printed 0.00 (and crownd's +1.5 to +2.9 was too high the
  other way). The decisive mistake is 28...Nxe3: Rf8 -0.74, Nxe3 -2.02.
  1.0.0's 0.00 is a search misjudgement of its own: at 22...Ne6 it still
  says -0.01 after ten times the nodes (depth 34). Main does not share
  it (-1.0 to -1.9 on the same moves at the game's effort), but main
  does play 28...Nxe3 at the game's effort and finds Rf8 only at ten
  times: one search mistake that more time fixes.
- #152 clrsrc - Trinity (drawn). There was no advantage to lose: the
  referee has +0.1 to +0.3 from move 9 to 18 and 0.00 after, while
  Trinity said +0.8 to +1.2 and clrsrc agreed with it. 17...Rxa1 and
  18...Rd6 were each within 0.05 of the referee's best. Both engines'
  numbers ran high; nothing was thrown away.
- #166 Hobbes - Trinity (lost). The regrouping 21...Ng8, 22...g6,
  23...Ngf6 was not the mistake (21...Ng8 cost nothing; 22...g6 is
  within 0.2 of the best). The ground went earlier, on the queenside
  pawn moves: 15...a5 (+0.25 to 0.00), 17...c5 (0.00 to -0.5; the
  referee's f6, Ng5 or Ra7 all hold 0.00) and 20...Ra6 (another 0.25).
  By move 24 the referee has -1.0 to -1.2, by move 40 -1.8, by move 54
  -3.8. Main picks other moves at 15, 17 and 20 but is also at -0.6 by
  move 20 by its own count. Eval size (the note's point 3): through
  moves 24 to 66 Trinity's number is 1.3 to 2.5 times the referee's
  (-1.4 against -1.1, -3.0 against -1.7, -7.1 against -3.8, -14 against
  -6.2), the same factor of about 2 as in its won games, so units, and
  Trinity was right that it was losing. Hobbes's number is about 0.4
  times the referee's and stops near +2 while the referee goes to -6
  and beyond: the "4 to 7 times" is Hobbes's own compressed scale
  (Scout measured the same from the calibration games: Hobbes prints
  about a quarter of Trinity's number in games it wins). So #166 is not
  evidence for the eval-size question; the endgame finding of 23
  November, which rests on game results, stands as written.
- #173 PZChessBot - Trinity (lost). The book position was already
  worse: the referee has -0.4 to -0.6 from Trinity's first own move.
  14...b5 was not the mistake (it is the referee's own first choice;
  -0.67 before, -0.64 after, and the pawn comes back in the line). A
  slow slide to -1.2 by move 29 and -2.0 by move 39, then the losing
  move 40...Nf3 (Be7 -1.6, Nf3 -3.0), followed by 41...Nxh2+ and
  42...Qxd7. At that point both versions already rate the game -3.
- Main's losses to Hobbes at 40/60 (23 November: 30 losses, 2 wins, 88
  draws), referee 8 s at the first own move and 5, 10, 15, 20 and 30
  moves later. 26 of the 30 losses were with Black. Referee's median:
  -0.37 at the first own move, -0.46, -0.60, -1.08 (15 moves on), -1.20,
  -1.96; 10 of 30 start at -0.5 or worse, 17 of 30 are at -1.0 or worse
  15 moves after the book. Trinity's own medians run next to it (-0.69,
  -0.81, -1.10, -1.54, -2.32, -3.25). The 10 losses to Prune are a
  different shape: level after the book (-0.06) and still only -0.36
  twenty moves on; they are lost later. Reading: against Hobbes the
  points go in the 15 moves after the book, from positions that start a
  little worse (Scout's section 3 says the same). Skeptic: these are
  lost games only (the drawn games are not published), so a slide is
  what selection alone would show; it is a place to look, not a
  finding.
Outcome: no candidate. Three of the four games are slow slides against
stronger or equal engines, one from a bad book position; the two clear
single mistakes (28...Nxe3, 40...Nf3) are ordinary search misses. The
"0.00, then a collapse" lead from #117 was measured by Scout over
26,000 positions and dropped. After the freeze, if a forensics night is
wanted: main's first 15 moves after the book against Hobbes, with the
drawn games kept as the control.

## Tournament games: second referee check (advisor note 30 November; Session, 30 November)

Same method as on 25 November, with Stockfish 18 as the referee (a
scorer only; the cloud machine was rebuilt, so 18 instead of 16; 20 s
on 2 threads per position, the two flagged moves again at 90 s on 3
threads; no tablebases here). Next to each of 1.0.0's numbers from the
game: today's main on the same position (6 million nodes, fresh hash).
Scores from Trinity's side. Nothing here changes release 1.2 (Ayman, 30
November); findings are for after it.
1. The loss, #348 Cinder - Trinity: lost from the book. The referee has
   -0.7 at Trinity's first own move (Trinity itself -1.0), -1.3 by move
   15, -1.5 by move 20, -2 by move 38, -3 by move 45, with no single
   losing move (the largest slips are 0.3: 10...h5, 45...Bd6, 50...Re7).
   A slow squeeze from a bad opening, like #108 against the same
   opponent. Main gives the same numbers as 1.0.0 (-1.5 and -3.6 on
   average where the referee has -1.2 and -2.4).
2. Edges not converted:
   - #228 Trinity - Cinder: there was no win. The referee has +0.5 at
     move 20, +0.25 by move 23 and 0.00 from move 26; four small slips
     of 0.1 (20.h5, 21.Rxd4, 23.h6, 24.Re2; the referee preferred
     24.Ra4). Trinity showed +1.2 to +1.5 there, main +0.9 to +1.3.
   - #399 Valkand - Trinity: no win either. The referee has +0.2 to
     +0.4 from move 9 to 24 and 0.00 from move 30 to the end, while
     Trinity showed +0.9 to +1.7. One real slip: 29...Qxa2 (referee:
     29...Qd2 +0.73, Qxa2 +0.13; 0.6 lost). 1.0.0 plays Qxa2 even with
     ten times the nodes (it rates the pawn grab +1.0); main plays Qxa2
     at the game's effort and Qd2 at ten times.
   - #339 CeylonDemon - Trinity: mostly no win (referee +0.1 to +0.5
     over moves 100 to 122, where Trinity showed +1.1 to +3.0 and its
     opponent agreed with it), but ONE MISSED WIN: after White's 123.f5
     the referee has 123...Ra2+ at +4.2 (rooks come off, and the knight
     ending wins) and every other move at +0.7 or less; Trinity played
     123...Ra3 (+0.3) and the game was drawn. Why it missed: with a
     fresh hash 1.0.0 finds Ra2+ at once (2 million nodes). Replayed
     here from move 112 with the hash kept from move to move, as in a
     game, it plays Ra3 at 8 million nodes a move (about its 7 seconds
     in the game) and Ra2+ at 12 million: it stayed on the line it had
     chosen two moves earlier. Main, replayed the same way, finds Ra2+
     at 8 and at 12 million. Half a point lost by 1.0.0 to a kept-hash
     search miss; one case, not repeated by main.
3. Does the evaluation run high in endings a pawn up or level? Yes,
   and main is no better. Averages over the positions scanned
   (1.0.0 in the game / main today / referee):
   - #339 moves 100-122 (20 to 12 pieces): +2.09 / +2.05 / +0.25;
   - #339 moves 126-160 (rook and knight with two pawns against rook
     and bishop with one): +1.42 / +1.16 / 0.00;
   - #399 moves 30-44: +0.88 / +1.01 / 0.00;
   - #399 moves 48-128 (rook ending, two pawns against one on the same
     side, a textbook draw): +0.68 / +0.78 / 0.00;
   - #228 moves 20-25: +1.33 / +1.11 / +0.29.
   Main is within 0.3 of the referee on 2 of these 69 positions. Only
   at 7 pieces in #339 do all three agree on 0.00. A correction to the
   note's list: of #46, #53 and #90 only #90 is a rook ending (Trinity
   a pawn down, +0.6 to +1.1 on main, referee 0.00; measured 23
   November); #46 is the queen ending and #53 a blocked middlegame.
Pattern in one line: with the win gone, Trinity (1.0.0 and main alike)
keeps +0.7 to +2 on the board for dozens of moves where the referee
says 0.00; about half of such a number is units (Trinity prints about
twice the referee's size even in won games), the rest is the
"drawish endings stay high" pattern of 23 November, now also seen in
rook and minor-piece endings. It cost no points in these games (a high
number for a drawn position loses nothing by itself); the costs were a
bad book position (#348), one search miss with a kept hash (#339) and
one pawn grab (#399).
For after 1.2: (a) input for the network lane, as the note says: the
evidence that the eval over-claims in drawish endings is now six
tournament games; the tablebase measurement on positions no search
chose (Queen endings, design note) is still the test that would settle
it. (b) A measurement, not yet a candidate: how often a hash kept from
earlier moves makes the search play a worse move than a fresh search
of the same size (replay Trinity's own games both ways; one case found
here, in 1.0.0 only).
(b) ANSWERED 2 December (Scout, scout/2026-12-02.md; tool
scout/kept-vs-fresh.py; the frozen engine against itself at the same
number of nodes per move, one side playing as in a game, the other
told "new game" before every move, which clears the hash table and the
move statistics). The memory between moves is a large plus: +241 +/-
17 at 20,000 nodes (1,200 games; Scout had predicted +50 to +110) and
+121 +/- 28 at 200,000 (200 games). On the same positions a fresh
search of the same size plays another move in 37 to 39%; where the two
differ, the kept search's move is better by 0.22 +/- 0.06 pawns at
20,000 nodes and 0.12 +/- 0.08 at 200,000 (judged by a fresh search 20
times as large). The kept search has the worse move by more than 0.2
pawn in 8.3% and 4.2% of positions and the better one in 13.6% and
8.2%: wrong sometimes, right about twice as often. So a miss like #339
is the rare side of ordinary scatter between two searches, nothing
tells the bad cases apart in advance, and giving the memory up would
cost far more than they do: no candidate. Limits (Scout's own, and
they stand): 20,000 and 200,000 nodes against about 10 million for a
tournament move, with the match gap halving over that tenfold step;
and the figure mixes the hash table with the move statistics, which
cannot be separated without changing code.
(c) Measured by Scout on 1 December (scout/2026-12-01.md; tool
scout/eval-worth-by-pieces.py, one minute for any build): on 66,703
positions from Trinity's own calibration games (only those right after
a capture or pawn move, so a long drawn ending does not count dozens of
times), main's own number set against how the game ended. With 6 to 9
pieces a plus below about +1.4 is worth under half of what the same
number is worth in the middlegame (+0.7 to +1.4: 3.9 points over 50%
against 8.8); with 10 to 13 pieces about two thirds; from +1.4 up, or
from 14 pieces up, a number means the same everywhere. So the pattern
of the six tournament games is real but narrow, about half the size
the all-positions count suggests. It comes from the training games,
not from the result weight: the three networks that differ only in
result weight (0, 0.25, 0.5) show the same gap (0.56, 0.51 and 0.49 of
the middlegame's slope), so more result weight in endings is ruled out
by measurement. The direct remedy (count a number for less with few
pieces left) is known from other engines and is dropped under the
originality rule, as on 23 November. No candidate follows; the tool
checks any later network the same way. Scout's guess at the cost: a
few Elo at most, not measured.

### Losses #406 and #413, and the frozen build at each loss's mistake (advisor's additions of 30 November; Session, 1 December)

Same method (Stockfish 18 as a scorer only). Scan: every move from
Trinity's first own move, 20 s on 2 threads per position. The named
moves again with the referee restricted to the moves in question (60 s
on 3 threads), so their scores stand side by side; where the two looks
differ, the longer one is given. Scores from Trinity's side.
- #406 Hobbes - Trinity: not 16...Rhg8 and not 17...e5; both are the
  referee's own choice, and so is 9...O-O-O. The long-castled position
  was slightly worse from the book and stayed so: referee -0.3 to -0.5
  from move 9 to move 18. The mistake is 19...Rg4 (19...f4 -0.4, Rg4
  -1.2: 0.8 lost), then 25...Rdg8 (Nb3 -1.6, Rdg8 -1.9), and a slide
  from -2.1 at move 26 to -2.8 at move 32. 15...f5 looked like a slip
  in the scan (0.4) but not on the longer look (f5 -0.45, Nb3 -0.38).
- #413 PZChessBot - Trinity: not 18...Nb4 (the referee's own choice,
  in a position already at -2.5). The book position was already bad:
  referee -1.0 at Trinity's first own move (Trinity itself -0.9). Then
  13...Nc8 (Ne8 -0.9, Nc8 -1.4: 0.5 lost) and 17...Bxg5 (17...h6 -1.9,
  Bxg5 -2.3: 0.4 lost on the longer look, 0.7 in the scan); 16...Qc8
  cost nothing measurable. From move 19 the referee has -2.9 to -3.5.
  Lost mostly from the book, like #348 and #173.
- Would 1.2 have avoided the mistakes (Ayman: "would 1.2 have drawn?")
  Twelve positions: the moves named above, the three largest slips of
  #348, and the named moves of #117, #173 and #166. 1.0.0 and the
  frozen 1.2.0 build each think 20 s on one thread, Hash 256, fresh
  hash (about the game's time per move, on a machine of about the
  tester's speed). In brackets: the referee's score of that move.

  | game, move played | referee: game move / its best | 1.0.0 at 20 s | 1.2.0 at 20 s |
  |---|---|---|---|
  | #406 15...f5 | -0.45 / Nb3 -0.38 | Nb3 (-0.38) | Nb3 (-0.38) |
  | #406 19...Rg4 | -1.17 / f4 -0.37 | f4 (-0.37) | Rg4 (-1.17) |
  | #406 25...Rdg8 | -1.93 / Nb3 -1.59 | Rdg8 (-1.93) | Nb3 (-1.59) |
  | #413 13...Nc8 | -1.43 / Ne8 -0.93 | Ne8 (-0.93) | Ne8 (-0.93) |
  | #413 16...Qc8 | -1.75 / Qe8 -1.71 | h6 (-1.64) | h6 (-1.64) |
  | #413 17...Bxg5 | -2.33 / h6 -1.89 | Bxg5 (-2.33) | Bxg5 (-2.33) |
  | #348 10...h5 | -0.87 / a6 -0.75 | h5 (-0.87) | h5 (-0.87) |
  | #348 45...Bd6 | -3.24 / Rf7 -3.33 | Bd6 (-3.24) | Bd6 (-3.24) |
  | #348 50...Re7 | -3.90 / Re7 -3.90 | Re7 (-3.90) | Rc7 (-4.14) |
  | #117 28...Nxe3 | -1.69 / Rf8 -1.54 | Nh2 (-2.20) | Nxe3 (-1.69) |
  | #173 40...Nf3 | -2.47 / Be7 -0.36 | Nf3 (-2.47) | Nf3 (-2.47) |
  | #166 17...c5 | -0.42 / Ng5 -0.25 | Be6 (-0.24) | Be6 (-0.24) |

  Reading: the frozen build plays a better move than the game's in 5
  of the 12 (Nb3 twice, Ne8, h6, Be6), the same move in 6 and a
  slightly worse one in 1. But 1.0.0 itself, given a fresh 20 seconds,
  also leaves its own game move in 6 of the 12, for the better in 5.
  So the difference is not 1.0.0 against 1.2. (Corrected 2 December,
  Scout: nor does it point at the hash kept from earlier moves, as
  this entry first said. These 12 positions were picked because the
  game move was a mistake; search such a position a second time, with
  any hash, and the second search often does better simply because
  the first was chosen for doing badly. On positions nobody picked, a
  second search of the same size plays another move 37 to 39% of the
  time anyway.) At the three moves
  that cost most (#173 40...Nf3, 2.1; #406 19...Rg4, 0.8; #413
  17...Bxg5, 0.4) the frozen build plays the game's move all three
  times; 1.0.0 with a fresh hash avoids one (19...f4), and main chose
  f4 too at 6 million nodes in the scan but Rg4 at 20 seconds: a close
  call for both versions. Answer: nothing here says 1.2 would have
  drawn these games. One position per game is not proof either way
  (the advisor's caution); the fair measure of 1.2 against 1.0.0 is
  games, and those say +66 +/- 31 at 40/300 against the same pool.
- Correction to 25 November: for #117 the first check (Stockfish 16)
  had 28...Rf8 at -0.7 and Nxe3 at -2.0; today's longer side-by-side
  look (Stockfish 18) has -1.54 and -1.69. The position was already
  about -1.5, and Nxe3 was not the single losing move it looked like.
- The seven losses in one line: #348, #413 and #173 start from book
  positions the referee already has at -0.5 to -1.0 (#173 then has one
  real losing move, 40...Nf3); #406 and #117 start near -0.4 and have
  one or two real mistakes; #166 is a slide; #108 was not checked.
  (A sentence here said the five of twelve "add weight" to item (b),
  the kept-hash measurement. Struck 2 December: they do not; item (b)
  is now answered by Scout's measurement, below it.) Nothing here
  changes release 1.2.

## Plan after 1.2 (public ideas allowed; owner's rule of 3 December 2026)

Status: APPROVED by Ayman on 3 December 2026, about 12:45 pm ("YES ...
follow advisors advice"; the advisor's advice: approve the plan). The
Session starts with rows 1 and 2. Proposed by the Session the same
morning. Teacher-student was already his decision (3 December, 9:13 am:
"lets start teacher-student").
Reading the sources: since about 12:50 pm the Session can open the Chess
Programming Wiki and arXiv (Ayman approved www.chessprogramming.org and
arxiv.org; the www address only forwards to chessprogramming.org, the
same site, so that name was added too). talkchess.com is left out on
the advisor's advice (a forum where code and test results are often
pasted); the Session does not search it either.

How the list was made. (1) An inventory of Trinity's own code: what it
has and what it lacks. (2) Every earlier test: about 47 search, speed
and time candidates since October, 16 merged; about 27 networks. (3)
Published descriptions only; each row names its page. No other engine's
code was opened (the fence was on first). One limit today: this
session's network setting does not let it open the Chess Programming
Wiki, so the pages were found by web search (titles and summaries) and
each description is read in full before its candidate is written
(Decisions needed).

As a skeptic, first (rule 7):
- The lesson on file is "search tweaks borrowed from stronger engines
  gave about 0 here; data and networks gave almost all the gains", and
  small changes to settled rules failed about 3 times in 4. Trinity
  already has most of the standard list (null move, reductions, singular
  extensions, three history tables, two correction tables, a refresh
  table for the network). What is left are refinements, two speed items
  and the network's shape.
- Pass chances ran 1.6 times too high in the October review; the
  chances below are already cut for that.
- Expected, for all ten rows of table A together: about +7 self-play
  (two passes of ten is the likeliest count), which history turns into
  +2 to +5 on the CCRL scale. The network rows add about +1 and +3 in
  expectation. The gap to rank 50 is about 9 with noise of 11 on our
  side alone: the list can plausibly close it, not by a wide margin.

Table A. Search and speed lane, in order of expected gain per cost.
Once the plan is approved, the pace routine may test these and merge
the ones that pass their planned bounds with 0 crashes and 0 illegal
moves (rule 5). Each gets its Changes row with the source before any
game. Cost is GitHub time; none needs the PC.

| # | idea | lane | public source | what it does, in one line | predicted self-play | chance to pass | cost |
|---|---|---|---|---|---|---|---|
| 1 | Lazy updates of the network's first layer | speed | Chess Programming Wiki, NNUE, "lazy updates": https://www.chessprogramming.org/NNUE | Work out the network's first layer only when a position is really evaluated, not at every move made; many positions are cut off before that. | 3% to 8% faster; +2 to +9 | 40% | 1 test (9,000 to 18,000 games, 4 to 8 hours), bounds [-4, 1] if the search is unchanged. Dropped on 13 and 20 October under the old rule. |
| 2 | Double extension of a singular move | search | Wiki, Singular Extensions: https://www.chessprogramming.org/Singular_Extensions ; Search Progression: https://www.chessprogramming.org/Search_Progression | When one move is far better than all the others, look two plies deeper at it instead of one. | +1 to +7 | 25% | 1 test [0, 5] |
| 3 | Correction history keyed on the last moves | search | Wiki, Static Evaluation Correction History: https://www.chessprogramming.org/Static_Evaluation_Correction_History | A third memory of how wrong the evaluation has been, looked up by the moves just played instead of the pawn or piece layout. | 0 to +6 | 25% | 1 test [0, 5]. The two tables Trinity has both passed (+4.0, +3.55). |
| 4 | Evaluation scaled by the pieces left | search (evaluation code, no training) | Principle: Wiki, Tapered Eval: https://www.chessprogramming.org/Tapered_Eval ; the amounts from Scout's own measurement of 1 December | Make a small plus count for less when few pieces are left, so that +1.0 means the same in an ending as in a middlegame. | 0 to +6 | 25% | 1 test [0, 5] at 8+0.08 and, as an extra merge condition, one at 40/10 (endings weigh more in longer games); a re-tune of the margins if merged. Dropped on 23 November and 1 December under the old rule. |
| 5 | Move history over four plies | search | Wiki, History Heuristic (continuation history): https://www.chessprogramming.org/History_Heuristic | Order and reduce quiet moves also by what was played four plies earlier (now: one and two). | 0 to +5 | 25% | 1 test [0, 5] |
| 6 | ProbCut | search | Wiki, ProbCut (M. Buro, 1994): https://www.chessprogramming.org/ProbCut | Cut a line early when a shallow look at the captures already beats the target by a margin. | -1 to +6 | 20% | 1 test [0, 5] |
| 7 | Upcoming repetition | search | Wiki, Repetitions: https://www.chessprogramming.org/Repetitions ; M. van Kervinck, "A fast software-based method for upcoming cycle detection in search trees", 2013 | See one move earlier that a repetition can be forced, and score it as a draw at once. | 0 to +4 | 15% | 1 test [0, 5]; about a day of code |
| 8 | Staged move generation | speed | Wiki, Move Generation: https://www.chessprogramming.org/Move_Generation | Produce the stored best move, then the captures, then the quiet moves in turn, so a cut-off saves producing the rest. | 0% to 4% faster; 0 to +4 | 20% | 1 test [-4, 1]; a large rewrite of the move loop, so the highest risk of a bug |
| 9 | Reduce more when the stored best move is a capture | search | Wiki, Late Move Reductions ("heuristic reductions"): https://www.chessprogramming.org/Late_Move_Reductions | Search the other moves a little less deep when the stored best move is a capture. | -2 to +4 | 15% | 1 test [0, 5]; a small change to a settled rule |
| 10 | Hash table with several entries per slot | search | Wiki, Transposition Table (buckets, replacement schemes): https://www.chessprogramming.org/Transposition_Table | Keep three or four positions per slot and replace the least useful one. | -2 to +4 | 10% | 2 tests (8+0.08 and 40/10). A two-slot trial in October was a wash, and at CCRL's settings one search fills only 12 to 14% of the table (Scout, 2 December). CORRECTED by Scout, 7 December (scout/2026-12-07-2.md): that figure was for half the real search; at CCRL's real size (about 20 million nodes a move, 256 MB) one search rewrites 25% of the table. Counted there: the full table costs Trinity 4.4% of its nodes, this row would save 2.7%, and a plain version costs about 1.5% in speed: about +1 at CCRL and about -1 in the fast test. Scout: worth its tests only if the cost per node comes under 1% (speed checked on replayed games before any game); if tested, Hash 2 for both engines at 8+0.08 has CCRL's table pressure (Scout's forecast there 0 to +5, middle +2, one chance in four). Not started (pace routine, 8 December): the endings fault comes first |

Row 1 (lazy updates): DROPPED 3 December by measurement, no games: the
same search, 3% to 10% slower at every hash size (Changes, lazy-acc).
Row 2 (double extension): DROPPED 4 December, -2.24 +/- 3.71 after 9000
games (SPRT #143). Row 3 (third correction table): 0.00 +/- 3.70 after
9000 at the fast clock (SPRT #144) and +1.22 +/- 4.59 after 6000 at
40/10 (SPRT #146): did not pass, DROPPED 4 December. Row 4 (evaluation
scaled by the pieces left): +1.70 +/- 3.65 after 9000 (SPRT #145),
undecided, stopped, NOT MERGED (4 December). Row 5 (move history over
four plies): -0.58 +/- 3.70 after 9000 (SPRT #147), DROPPED 5 December.
Row 6 (ProbCut): +2.08 +/- 3.74 after 9000 (SPRT #148), undecided,
stopped. Six rows done: none merged alone (the plan's guess was two
passes of ten). Rows 4 and 6, the two that showed a small plus, are
tested once more TOGETHER as combo-1205 (5 December): +1.93 +/- 3.74
after its first 9000 games (SPRT #149), continued as planned (#151).
Final at its cap (6 December): 36000 games (GitHub 18000 and nine PC
chunks, pooled), +1.03 +/- 1.88, LLR -0.79, undecided: NOT MERGED,
both dropped.
Row 9 (a reduction rule for when the stored best move is a capture):
-0.19 +/- 3.73 after 9000 (SPRT #150), DROPPED 5 December.
Row 8 (staged move generation, a speed idea): DROPPED 5 December by
measurement, no code and no games (lesson of row 1: count first).
Counted on main (bench positions, depth 13): of 1.72 million full move
generations in the main search, 14.0% end with a cut by the stored
best move tried first (nothing else needed), 21.8% with a cut by a
capture before any quiet move (the quiet moves not needed), 16.7% cut
later, 47.6% not at all. And by a count of the machine's work on the
bench (valgrind, depth 9): producing moves is 3.2% of all the work
(quiescence included), giving them their order 2.4%. So staging could
save about a third of the main search's share of that: about 1% of the
work at the very most, before the cost of the staging itself. The plan
said "0% to 4% faster"; the measured ceiling is about 1%, which is
worth about +1 at the test clocks and is not worth the plan's own
warning ("a large rewrite of the move loop, the highest risk of a
bug"). Rows 7 (upcoming repetition) and 10 (hash table with several
entries per slot) are left.
What the six tests taught about the method (5 December): with bounds
[0, 5] and a cap of 18000 games a real gain of +2 passes about one
time in twenty and a real +4 about five times in six. The plan's ideas
were forecast at +1 to +3 each, so testing them one by one could
hardly pass any of them, whatever their worth. From now on a row that
ends its first 9000 games with a clear plus is not continued alone to
the cap; it waits for a second such row and the two are tested
together, once, with the merge conditions fixed before the first game
and a cap of 36000 games (a longer run does not raise the test's risk
of a lucky pass, which stays at one in twenty; it only lets a gain of
+2 to +3 be decided instead of left open).
A row that ends at about zero or below is dropped as before.
Running the other nine: about 11 tests of 4 to 8 hours, two at a time,
one or two new candidates a day: about two weeks. An SPSA re-tune follows every
two merged changes.

Table B. Network lane. Merged only on Ayman's OK, after SPRT, the v2
check, calibration and an SPSA re-tune (CLAUDE.md).

| # | idea | public source | what it does, in one line | predicted self-play | chance to pass | cost |
|---|---|---|---|---|---|---|
| A | Teacher-student (STARTED, Ayman, 3 December) | G. Hinton, O. Vinyals, J. Dean, "Distilling the Knowledge in a Neural Network", 2015: https://arxiv.org/abs/1503.02531 | Re-score the training positions with the stronger but slower 2048 network and train a 1024 network on a blend of the old scores and the new ones. | -8 to +10, middle +2 | 25% | One new re-scoring script (Ayman's approval), about 117 GB of disk for the re-scored copy, 1 to 2 hours of re-scoring, one training night (900 superbatches, 7.5 hours), one day of GitHub tests, then the usual checks. |
| B | Two small layers behind the big one | Wiki, Stockfish NNUE (a network of four layers): https://www.chessprogramming.org/Stockfish_NNUE ; NNUE: https://www.chessprogramming.org/NNUE | Let the network combine its 1024 features in two small further layers before the output; it costs some speed. | 0 to +25 | 20% | New network code in the engine and a trainer change (3 to 5 days), two training nights, two GitHub days; a fixed-nodes match first, as for a wide network. The price of speed is the risk: the 2048 network was better per node and still lost 30. |

Teacher-student, prediction and disk (advisor's note of 3 December):
- Prediction, written before any PC work. The 18 October skeptic
  estimate was -10 to +8 with 15 to 20% to pass. Since then Scout
  measured the teacher: the 2048 network is +36 +/- 10 better per node
  at 20,000 nodes and +28 +/- 10 at 80,000 (29 November). That moves
  the estimate UP, modestly: -8 to +10, 25% to pass. Why not more: (1)
  the old labels are deep-search scores and the teacher's are single
  looks, so a pure re-score could swap good labels for weaker ones;
  hence a blend, half and half to start; (2) held-out loss failed twice
  to predict games; (3) a student usually keeps a fraction of the
  teacher's edge, here perhaps 3 to 9 of the 30; (4) pass chances have
  run high. The 55% and "+5 to +25" of 17 October are withdrawn.
- Disk. The re-scored copy of the 3.65 billion positions is about 117
  GB; the runner starts no job under 50 GB free and stops one under 30,
  so about 170 GB must be free at the start. The last figure on file is
  125 GB free (18 October), before the 5.65-billion set was made, so it
  is probably too little as things stand. The hello job 2026-12-03-03
  is queued to report today's free space (it is harmless and already
  approved). If space is short, the choices go to Ayman as a decision:
  delete the extra 2 billion positions of the two failed more-data
  runs, or re-score a part. The big1024 checkpoints are never deleted.
- Script. Re-scoring needs a new tool (read each position, write the
  blended score), so it needs one approval. It is written and dry-run
  in the cloud first; nothing runs on the PC before Ayman approves it.

Not on the list, because already tested here: history pruning (twice:
+0.3 +/- 4.1 and -1.0 +/- 3.7); razoring and futility in the quiescence
search (removed, +58 and +60); the margins and counts of reverse
futility, late move pruning and futility (tested both ways); removing
the check extension, the negative extension or the reduction at
non-improving nodes (all kept); 16 king buckets, a 2048-wide network,
more data, result weight and training length (network lane, closed by
test).
Known to the Session but with no published description in words found
yet, so not candidates under the rule until a source is named: history
tables that know which squares are attacked; "pairwise" outputs of the
network's first layer; depth offsets between search threads.

Under the fence: before the next release, the source comparison needs
its own narrow opening (CLAUDE.md, "Fence"), and the move-similarity
test runs as before.

Added 3 December, afternoon:
- Row 4 is built to Scout's shape, not one factor per piece group
  (scout/2026-12-03.md, tool scout/ending-scale-fit.py): with 13 pieces
  or fewer a SMALL evaluation is shrunk and a large one left alone,
  e' = e * (k + (1 - k) * min(|e|, W) / W), with k and W per group (2
  to 5 pieces: 0.25 and 600; 6 to 9: 0.25 and 300; 10 to 13: 0.35 and
  200; 14 and more: no change). Reason, from Scout's table: with 6 to 9
  pieces a plus of +0.7 to +1.4 wins far less than in the middlegame,
  but a plus of +2.4 to +4.2 wins as much or more, so a plain factor
  would repair the first and break the second. Scout's forecast: +1 to
  +6, one chance in three; the plan's stays 0 to +6 and 25%.
- Teacher-student disk: the PC has 216 GB free (hello job 2026-12-03-03,
  12:21 pm). The re-scored copy (about 117 GB) fits and leaves about 99
  GB, above the runner's 50 GB floor. Nothing has to be deleted. Still
  to come: the re-scoring script, dry-run in the cloud, then one
  approval.
- Teacher-student, the re-scoring tool (Session, 4 December). Written
  and tried in the cloud; nothing has run on the PC.
  (1) The engine command `trinity rescore` on a new branch, net-rescore
  (0484cb3): the 2048 network's branch of 15 October plus that one
  command; main's engine is untouched. It reads the converted positions
  and writes the same positions, in the same order, with each score
  replaced by a blend of the old score and the 2048 network's own.
  Unit tests, and a check on 116,038 sample positions made here: only
  the score changes, blend 50 is exactly the midpoint, blend 0 copies
  the file byte for byte, the output may not be the input file.
  (2) tools/net/rescore.ps1 for the PC: big-1..4.data (read only) into
  sprt\coder2\rescored\ in the runner's own folder, about 117 GB;
  refuses to start unless 60 GB stay free afterwards; a finished part
  is not redone, so a stopped job carries on with the next part;
  -DryRun does the first 2 million positions and leaves nothing behind.
  Run here on four small sample parts: full run, dry run, a restart
  with one part missing and a stale unfinished file, all correct. The
  branch it builds is pinned by commit, as for the training script.
  (3) tools/net/kb16.ps1 -Rescored: train on the re-scored parts; it
  refuses a missing part or one that is not the full size (tried).
  The training itself cannot be tried in the cloud (no graphics card).
  (4) The runner's list and the approval tool's limits have the new
  script (4 hours). Estimated time on the PC: 1 to 3 hours for the
  re-scoring (about 100,000 positions a second per processor thread
  here; reading and writing 117 GB on one disk is the unknown), then
  the usual 7.5 hours for 900 superbatches.
  Planned jobs once Ayman has reinstalled and approved (Decisions
  needed, 4 December): `tools/net/rescore.ps1 -DryRun`, then
  `tools/net/rescore.ps1`, then `tools/net/kb16.ps1 -KingBuckets 8
  -Seed 20261019 -Superbatches 900 -Tag ts900 -Wdl 0.25 -Rescored
  -Resume`: main's own recipe (seed, length, result weight) with one
  change, the scores. Blend 50 is a first choice, not a measured one.
- Teacher-student, A NEW TEACHER FIRST (Scout's measurement of 4
  December; advisor's note of 9:31 am with Ayman's "go ahead"; Session,
  4 December, 4 pm). The jobs in the paragraph above are NOT queued.
  (1) Why (scout/2026-12-04.md; one and the same search, the engine of
  16 October, a fixed number of nodes per move): today's 1024 network
  over October's 1024 +43.4 +/- 14.1 at 20,000 nodes; October's 2048
  over today's 1024 -6.4 +/- 10.0 at 20,000 nodes and -5.6 +/- 14.5 at
  80,000. The October teacher is no stronger than the network that
  would learn from it. The sentence above, "Scout measured the teacher
  ... that moves the estimate UP", held against October's 1024 network
  and no longer holds: with the October teacher Scout's forecast is -10
  to +3 and one chance in twenty.
  (2) The new teacher: 2048 neurons trained exactly as main's network
  was (wdl25-900): the same 3.65 billion positions, 8 king buckets,
  seed 20261019, 900 superbatches, result weight 0.25; one change, the
  width.
  (3) What the approved training script could not do, found before
  anything was queued: (a) the engine on its branch loads 512 or 1024
  neurons only, so the script's own check after the training would have
  failed; (b) it reckons 0.55 minute per superbatch, and a 2048 network
  takes 1.2 (72 seconds, the October run, NETWORK.md), so a night's
  part would have run to the 9-hour limit, past 6:55 am; (c) it does
  not refuse a branch it has no pin for, and using that would run code
  Ayman never approved, so it was not used.
  (4) Done for it: branch net-teacher2048 (238fccd5dc) = the approved
  training branch net-kb16-resume plus engine support for 2048 neurons
  with 8 king buckets, the same small change the October branch had,
  nothing else. Checked in the cloud: with its own 1024 network the
  bench is unchanged (780879); with October's 2048 network it is
  781681, the bench recorded for the October 2048 branch; unit tests
  pass with the 2048 network built in. tools/net/kb16.ps1: pins that
  branch, refuses any branch it has no pin for, refuses a width above
  1024 unless it is -Hidden 2048 -KingBuckets 8 -Branch net-teacher2048,
  and reckons 1.3 minutes per superbatch for 2048 (tried: 510 minutes
  give a part of 373 superbatches; 1024 runs are planned exactly as
  before). The runner's estimate for a 2048 run without -Resume is
  corrected too (from the next reinstall; not needed for this run).
  The training cannot be tried in the cloud (no graphics card): the
  PC's dry run is the first real check.
  (5) So ONE approval is needed after all (Decisions needed, 4
  December, afternoon); the window shows what Ayman was told in the
  morning. Jobs, queued only when the runner's log or his screenshot
  shows the approval: `tools/net/kb16.ps1 -Hidden 2048 -KingBuckets 8
  -Branch net-teacher2048 -Tag teacher2048 -DryRun` (about 10 minutes),
  then `tools/net/kb16.ps1 -Hidden 2048 -KingBuckets 8 -Seed 20261019
  -Superbatches 900 -Branch net-teacher2048 -Tag teacher2048 -Wdl 0.25
  -Resume`.
  (6) PREDICTIONS, written before any training. Time: 18 hours of
  training (900 x 72 seconds; Scout guessed 13 to 15), in three parts
  of about 373, 373 and 154 superbatches under runner rule 18: done
  within about a day if the PC is left alone, otherwise in three
  nights. Disk: about 5 GB of checkpoints (216 GB free). THE GATE
  (advisor, fixed before any training): the new 2048 network against
  today's 1024 network at 20,000 nodes a move in the same search
  (scout/fixed-nodes-match.py, one hour in the cloud): at least about
  +25, re-score with it (a new approval, Ayman's); less, stop and park
  teacher-student. My forecast for that match: +20 to +50, middle +33;
  65% that it reaches +25. For it: width gave +36 +/- 10 under the
  October recipe, and a wider network usually gains more, not less,
  from longer training. Against it: the recipe change gave the 1024
  network +43 by itself, and part of that may be ground the 2048
  network had already covered (its October advantage was partly a
  head start in training, NETWORK.md section 4), so the two gains need
  not add. Held-out loss, a side reading: about 1% below main's
  network (October: 1.0% to 1.3% below).
  RESULT of the training (5 December): DONE at 4:03 pm Pacific (job
  2026-12-04-05, four parts: 373, 256 and 45 superbatches overnight,
  the last 226 from 11:37 am to 4:03 pm; every part ended in time and
  none was lost). Time: the four parts took 371, 274, 52 and 267
  minutes, 16.1 hours in all with their builds and checks (predicted
  18 hours of training): about 60 seconds a superbatch in the first
  part and 72 in the last (predicted 72). The network:
  trinity-results nets/net-teacher2048-20261204-1819.nnue (25,235,520
  bytes, the right size); bench on the PC 725267, and the same file
  built into the branch's engine here gives 725267 too. Running
  training loss at the end 0.009163.
  THE GATE, started 5 December 4:05 pm in the cloud (Session): engine A
  = branch net-teacher2048 (238fccd, October's search) with the new
  2048 network; engine B = the same engine with today's 1024 network
  as a file (checked as Scout asked: its eval command gives main's raw
  numbers, 35, 46, 20 and 62 on four positions; bench 873804). 20,000
  nodes a move each, 1200 openings played twice (2400 games), seed 11,
  scout/fixed-nodes-match.py. Forecasts written before it: Session +20
  to +50 and 65% to reach +25; Scout +15 to +45 and six in ten.
  GATE RESULT (5 December, 4:21 pm): the new 2048 network over today's
  1024 network +56.7 +/- 9.9 at 20,000 nodes (2400 games, 58.08%;
  pairs 37, 197, 444, 385, 137). PASSED (the bar was +25). Above both
  forecasts (+20 to +50; +15 to +45): the gains of width and of the
  new recipe did more than add (width gave +36 under the October
  recipe). The wider-network bar of NETWORK.md, section 4 (+50 per
  node for 2048) is reached too, just (the margin runs from 47 to 67);
  whether to test this network as a PLAYING network is Ayman's call by
  that section and is not started. A second match at 80,000 nodes
  (1200 games, seed 13, finished 4:54 pm): +37.8 +/- 11.4 (55.42%;
  pairs 4, 100, 292, 170, 34). The lead shrinks as the search deepens
  (20,000 nodes +57, 80,000 nodes +38; October's pair: +36 and +28).
  No forecast was written for this second match. What it says about
  the wide network as a PLAYING network: it runs about 30% slower,
  which costs about 0.56 of a doubling (about 55 at the test clocks),
  and games are played at far more than 80,000 nodes a move, where the
  lead is under 38 and still falling. So on these numbers it would
  again lose at the test clocks and be about level at best near
  CCRL's; the Session sees no case to put that question to Ayman now.
  As a TEACHER the 20,000-node figure is the one that counts (it
  grades single positions).
  WHAT FOLLOWS (Session, 5 December, 4:25 pm): teacher-student goes on
  with this teacher. (a) Branch net-rescore2 (8c2288fb4d) = net-rescore
  (the October 2048 engine plus the rescore command) with this network
  as its own; its bench is 725267, the same as the teacher's on the PC.
  (b) tools/net/rescore.ps1 now pins that branch only and refuses any
  other; tried in the cloud on the four sample parts (trial run, full
  run, refusal of the old branch): on them the teacher's score differs
  from the old one by 116 on average, correlation 0.95. (c) It needs
  ONE approval (Decisions needed, 5 December); the window will show 1
  changed file and no risky line. (d) Jobs after the approval shows:
  `tools/net/rescore.ps1 -DryRun`, then `tools/net/rescore.ps1` (a long
  job: from 9 pm, or 5 minutes after Trinity Away). (e) ONLY when the
  log shows the re-scoring DONE, queue the student: `tools/net/kb16.ps1
  -KingBuckets 8 -Seed 20261019 -Superbatches 900 -Tag ts900 -Wdl 0.25
  -Rescored -Resume` (queued earlier it would start in a slot the long
  job cannot use, find no re-scored files and fail). This is planned
  and approved work: the morning check-in or the pace routine queues
  it, whichever first sees the DONE line.
  RE-SCORING DONE (5 December, 5:29 to 6:14 pm, job 2026-12-05-13;
  the trial 2026-12-05-12 passed at 5:28 pm): all 3,647,126,156
  positions in 45 minutes (forecast 1 to 3 hours: the disk was no
  limit), 114 GB free afterwards. On the real data the teacher's score
  differs from the old one by 78 on average, correlation 0.84 (0.95 on
  the small sample here, which came from other games), and in 0.27% of
  positions the two disagree by more than 100 about who is better.
  THE STUDENT is queued (6 December, 2:48 am, job 2026-12-06-01):
  `tools/net/kb16.ps1 -KingBuckets 8 -Seed 20261019 -Superbatches 900
  -Tag ts900 -Wdl 0.25 -Rescored -Resume`, main's own recipe with one
  change, the scores; about 7.5 hours in parts under runner rule 18.
  Then the usual network path: held-out loss and the 400-game screen
  in the cloud, the test against main, and only on a pass the v2
  check, calibration, a re-tune and Ayman's OK.
  THE STUDENT IS TRAINED (6 December, 7:54 pm; job 2026-12-06-01 in
  three parts, 7.6 hours, forecast 7.5): trinity-results
  nets/net-ts900-20261206-0300.nnue; final running loss 0.0075.
  SCALE (Scout, 7 December, with cloud/eval_scale.py on all 150,000
  held-out positions): the student prints numbers 1.093 times main's
  (1.10 by a second way, from game results); Scout had forecast 1.05
  to 1.10. So its build gets EVAL_SCALE 110 instead of 120, fixed
  before the first game, not chosen between two tries.
  THE STUDENT'S TEST, set before any game (Session, 7 December, 7:10
  am): branch net-ts900-main (be6f20b) = main's engine with the student
  network and EVAL_SCALE 110; bench 869842 (958222 at 120; both as in
  Scout's builds; unit tests and the 18 UCI checks pass). Against
  base-1203 (main's engine with main's network). GitHub, 8+0.08, [0,
  5], 9000 games a run, continuing by itself to 36000: SPRT #158 (run
  id 47850787238), started 7 December 7:10 am Pacific. PC chunks at
  the same clock (2000 games each, test id ts900) are pooled with them
  under the pooling rule, up to 60000 pooled games in all (the cap of
  this test); the verdict is read from the pooled games. The 400-game
  screen is folded into the first run: a clearly losing network fails
  this test by itself within it. A pass is NOT merged by the routine:
  v2 check, a same-night calibration with main and 1.0.0, a re-tune
  (the scale among its values), then Ayman's OK. A fail closes this
  recipe. Undecided at the cap counts as "near zero" and brings the
  second student to its test.
  RESULT OF THE STUDENT'S TEST (Session, 8 December, 5:00 am): FAILED.
  GitHub (#158 to #160, finished 7 December 7:16 pm Pacific): -0.17
  +/- 2.19 after 27000 games, LLR -3.15, the test's own verdict
  "FAILED" (it stopped itself). PC, twelve chunks (7 December 7:22 am
  to 9:09 pm; 0 time losses, 0 illegal moves, 0 crashes): -1.13 +/-
  2.41 after 24000, LLR -4.53. They differ by 1.0, inside their
  combined margin of 3.3: pooled 51000 games, -0.62 +/- 1.62, LLR
  -7.71. The student is as strong as main's network or a hair weaker;
  it is no gain. Against the forecast (-6 to +12, middle +3, 30% to
  pass): inside the range, well under its middle. NOT a merge
  candidate; this recipe (blend 50, result weight 0.25) is closed.
  What it says: a teacher 57 ahead per node did not make a better
  student this way. The likeliest reasons, none measured: the old
  scores come from a far stronger judge than the teacher (the skeptic's
  point before the test); the student has the same size as main's
  network and may simply be at what that size can hold.
  THE SECOND STUDENT (tsw14), trained on the PC's spare time of 7
  December (Ayman: "pc is free today .. plan something"), behind the
  first student's test chunks: the same re-scored positions and recipe
  with ONE change, result weight 0.14 instead of 0.25 (Scout, 6
  December: half of each new score already carries the teacher's own
  0.25 share of game results, so the student's total share is about
  0.34 at 0.25 and about 0.25 at 0.14; November's weight curve peaked
  near 0.22). `tools/net/kb16.ps1 -KingBuckets 8 -Seed 20261019
  -Superbatches 900 -Tag tsw14 -Wdl 0.14 -Rescored -Resume`. It is the
  second arm of the same experiment, not a new one: it is TESTED only
  if the first student ends near zero or passes, after its own scale
  check; if the first fails outright it is not tested. Forecast,
  before training: against the first student -2 to +4 (Scout);
  against main -5 to +12, middle +3.5, 30% to pass.
  THE SECOND STUDENT IS TRAINED (8 December, 4:44 am, job
  2026-12-07-13, 7.6 hours in one part): trinity-results
  nets/net-tsw14-20261207-2110.nnue (bench 724916 in the training
  branch's engine). It is NOT TESTED, by the rule above: the first
  student failed outright (LLR -7.71 on 51000 games), and with the
  first at -0.6 the second would have to be 3 better than it to pass,
  the top of Scout's own range for the difference (-2 to +4): about
  one chance in fifteen. The file is kept; if the advisor or Scout see
  a reason to test it after all, it is one scale check and one start.
  TEACHER-STUDENT IN THIS FORM IS CLOSED (8 December).
  FORECAST for the student (ts900 against main), written before any
  re-scoring: self-play -6 to +12, middle +3; 30% to pass [0, 5]
  (before the gate: -8 to +10 and 25%; raised a little because the
  teacher is 57 ahead per node, not the 30 assumed). Skeptic: the old
  scores come from a far stronger judge than this teacher (the data is
  Leela's); half of each new score is a single look by a 2048 network.
  What may still help is that such scores are closer to what a network
  of this kind can learn. Blend 50 is a first choice; a second blend
  is tried only if the first student ends near zero, not if it fails.
  (7) The forecast for teacher-student as a whole stays at -8 to +10
  and 25%, and only if the gate is passed. Skeptic: even a teacher 30
  ahead per node teaches single looks against labels from deep
  searches; the blend may need more than one try; and a student keeps
  a fraction of the edge.

Deciding small gains (Session, 6 December; for the advisor and Ayman;
no decision is asked today):
- What nine tests showed. Seven candidates of this plan were played to
  an end: -2.2, 0.0 (and +1.2 at the slower clock), +1.7, -0.6, +2.1,
  -0.2, and the two best together +1.0 +/- 1.9 after 36000 games. None
  passed. Their average is about +0.3; the ideas are worth about +1 or
  less each in self-play, not the +1 to +3 the plan forecast.
- Why none can pass. The bounds [0, 5] are in the test's own units, in
  which 5 is about +2.6 Elo here. The test is built to pass a gain of
  about +2.6, to fail a gain of 0, and a gain of +1.3 sits exactly
  between the two and can run without end. With a cap, anything under
  about +2.5 ends undecided nearly every time: that is what happened.
- Two ways on. (A) Keep the bounds: then the search lane merges only
  ideas worth +2.5 or more, and the plan's remaining rows are not worth
  starting; the lane waits for bigger finds (forensics, Scout's
  measurements). (B) Narrower bounds for small ideas, [0, 3]: a gain of
  about +1.6 passes, 0 fails, and the risk of a lucky pass stays one in
  twenty for each test; it needs about three times the games, 30,000 to
  90,000 for one candidate. What (B) buys: about +1 to +2 in self-play
  for each merge, about half of that on CCRL's scale, perhaps three or
  four merges a month.
- A change that helps under either: let a GitHub test continue itself,
  run after run, until it passes, fails or reaches the cap written in
  its row, instead of waiting for each morning's routine. Today a test
  with a cap of 36000 games takes four mornings; continuing by itself
  it takes about 16 hours. Only the test's workflow file changes; no
  rule does (the routine already continues undecided tests). Built and
  tried on 6 December (see the Runner check-ins line of that day for
  the outcome).
- The Session's view, as a skeptic: (B) is the usual way to bank small
  gains, and its yield is small against the gap to rank 50 (about 15
  on our estimate). The network lane is where a gain of that size can
  come from. Advice: decide between (A) and (B) after the student's
  result is in, not before.

## Endings: Trinity's score is too optimistic (advisor's priority note of 7 December; measurement of 8 December)

Step 1 of the note, measured before any code. Full report, data and
tools: measurements/2026-12-08-endings/README.md.
- What: all 45,026 ending positions of 6 to 13 pieces from Trinity's
  own calibration games (the held-out file, with each game's result),
  scored by today's main (20,000 nodes) and by the referee (100,000
  nodes), grouped by balance of pieces and by pawns; and the 1,412
  ending positions of the 78 CCRL tournament games with the score she
  printed.
- Result. A plus of +1.5 to +3.0 scored 67% in these endings against
  76% for the same plus in the middlegame; the referee calls half of
  those positions +0.5 or less. The error grows as the favoured side's
  pawns go: at +1.5 to +3.0 it is 19 points with no pawn, 13 with one,
  10 with two, 8 with three, 7 with four or more; at +3.0 to +6.0 it is
  19, 9, 6, 2, 2. Bishops of opposite colour alone: 20 and 13. The
  balances the advisor named are too high too (two minors against a
  rook 9 to 11, queen against rook with or without a minor 7 to 14, a
  minor piece up with one pawn or none 10 to 16) but most of the error
  is in the common endings, because there are so many of them.
- Tournament games: at +3.0 to +6.0 Trinity printed +4.19 on average
  where the referee has +0.88, and 42% of those positions the referee
  calls +0.5 or less. Bishop and two knights against rook (the Mythos
  game): +4.14 against +0.20.
- Reading: one general fault with a clear shape, plus two special
  cases (opposite bishops; a piece advantage with almost no pawns). It
  is the shape Scout's ending-scale had, which was worth about +1 in
  self-play; new here are the stronger side's pawns and the opposite
  bishops, and the point that self-play may hide the gain because both
  sides share the fault.
- Next (step 2, nothing coded yet): a scaling by the stronger side's
  pawns and for opposite bishops, fitted on half of these positions and
  checked on the other half and on the tournament positions; tested by
  the usual self-play test AND against the rated engines, with the
  prediction and the published source logged first.

## Planned, not started

- Measured and dropped before any game (Scout, 7 November; offline node
  counts on today's main, bench + held-out positions + a replay of 8
  game lines with the table carried over): no-killerclear (16% MORE
  nodes), no-multicut (multi-cut saves about 4%), tt-depth, tt-coll and a
  two-slot TT prototype (worse or a wash under game pressure). None gets
  a game. Offline node counts resolve about 3-5% at best; small effects
  need games.
- Slow-clock calibration pair (Session, 28 November): main and 1.0.0
  at 40/300 (five minutes for 40 moves, five times slower than 40/60),
  Hash 256, five opponents, 16 rounds (160 games each, about 3.3 hours
  each: a 40/300 game lasts about 17 minutes, and the runner plans a
  calibration at 3.4 hours from its history, so a longer job could run
  into 7 am), on the free nights before the freeze: 2026-11-28-01/-02
  and 2026-11-28-03/-04, queued behind the tablebase chunks (so most
  likely Sunday and Monday night). Why: the gap of main over 1.0.0 is
  +115 at 10+0.1 and about +66 at 40/60, and the goal estimate needs to
  know where it goes at CCRL's still slower clock. Prediction, before
  any game: gap +35 to +75 (middle +55), the two nights together at
  about +/- 37; main against Hobbes 36% to 46%; 0 or 1 games lost on
  time per run. One night is about +/- 52: no reading from a single
  night, and a pair split over two nights is labelled as such.
  30 November: main's first run is in (2026-11-28-01, 29 November
  10:02 am to 2:05 pm, started by day, so the Away button was on; PC
  idle; 160 games): 3574 +/- 22; akimbo +89, Patricia +124, Bread +100,
  Prune 0, Hobbes -55 (42.2%, inside the predicted 36% to 46%; it was
  34% at 10+0.1 and 38% at 40/60, so main gains on Hobbes as the clock
  slows); 0 games lost on time. It took 4.05 hours, not the 3.3 planned
  (about 21 minutes a game). 1.0.0's run (2026-11-28-02) was stopped
  once by keyboard or mouse use and then cut off: the runner itself
  stopped some time after 4:52 pm (PC restart, shutdown or crash;
  cause not known, Ayman asked) and came back at 6:48 am. The runner
  does not repeat such a job by itself, so it is queued again as
  2026-11-30-01, ahead of the second pair, so that the next finished
  run gives the first gap. No gap yet.
  FIRST GAP (30 November, afternoon): 1.0.0's run is in
  (2026-11-30-01, 7:34 to 11:41 am, PC idle, 160 games): 3508 +/- 22;
  akimbo +11, Patricia +66, Bread 0, Prune -55, Hobbes -137 (31%); 0
  games lost on time. Gap of main (29 November) over 1.0.0 (reference
  from 30 November, another day): +66 +/- 31, inside the predicted +35
  to +75. On this thin evidence the lead does not keep shrinking past
  40/60 (+115 at 10+0.1, about +66 at 40/60, +66 +/- 31 at 40/300). Two
  other readings from the slow clock: our pool rates 1.0.0 at 3508
  there, close to CCRL's own 3517 (it says 3451 to 3470 at 10+0.1), so
  the slower our clock, the closer our scale sits to CCRL's; and main's
  3574 +/- 22 is the rating at rank 50 (3574). Goal estimate unchanged
  in words: about level with rank 50, not shown above it. The second
  pair (2026-11-28-03 main, stopped once by keyboard use at noon, and
  2026-11-28-04 1.0.0) is queued for tonight.
  1 December: main's second run (2026-11-28-03) was cut off overnight
  like 1.0.0's the night before (started 7:07 pm, runner back at 6:52
  am, INTERRUPTED; Runner check-ins). Queued again as 2026-12-01-01,
  first, then 1.0.0's 2026-11-28-04; with Trinity Away clicked this
  morning (advisor's note) both can run today, in the day, like the
  two runs that finished. Main is now the frozen 1.2.0 build (same
  engine, new version number), so this pair is also the freeze
  measurement. Prediction, unchanged and written before any game: gap
  +35 to +75; this pair alone about +/- 31; pooled with the first pair
  (+66 +/- 31) about +/- 22; main against Hobbes 36% to 46%; 0 or 1
  games lost on time per run; about 4.1 hours each. Skeptic: two of
  four 40/300 runs were cut off, both begun in the evening; if one of
  today's stops the same way it is the third, and goes to Ayman as a
  decision (advisor's note of 1 December). A gap from runs on two
  different days is labelled as such.
  SECOND PAIR RESULT (check-in 2 December; same day, PC idle, neither
  run cut off): main = frozen 1.2.0 (bench 948275) 3559 +/- 16
  (2026-12-01-01, 7:34-11:56 am; akimbo +89, Patricia +66, Bread +77,
  Prune +11, Hobbes -55 = 42.2%, inside 36-46%), 1.0.0 3517 +/- 17
  (2026-11-28-04, 11:57 am-4:37 pm; Hobbes -112): gap +42 +/- 23, inside
  +35 to +75. 0 games lost on time in either run. Pooled with the first
  pair (+66 +/- 31, two days): about +51 +/- 18 at 40/300, close to the
  predicted middle (+55). 1.0.0 at 3508 and 3517 at 40/300 sits on
  CCRL's own 3517 (rank 79): at this clock our scale matches CCRL's, so
  1.2.0 at about 3559 to 3574 is about level with rank 50 (3574), within
  the noise, as the goal estimate says.
  THIRD READING QUEUED (pace routine 2 December, advisor's note of 1
  December evening; Ayman: "start tomorrow morning with something"):
  2026-12-02-02, one 40/300 run of main (the frozen 1.2.0 build), no
  1.0.0 run after it. First purpose: a stability test after Razer
  Cortex was removed on 1 December (the same full load as the two runs
  that were cut off; Windows' own record says both were unexpected
  stops, not sleep and not the runner). It passes if the log shows
  DONE. Prediction, before any game: 3545 to 3585 (the two readings
  were 3574 +/- 22 and 3559 +/- 16); Hobbes 36% to 46%; 0 or 1 games
  lost on time; 4.4 to 4.7 hours. A gap against 1.0.0 from this run is
  "reference from 1 December". Skeptic: one clean run proves little,
  since two of five 40/300 runs were cut off and yesterday's two were
  clean before anything was removed; and both cut-offs came in the
  evening, while this run is meant for the day. A long job starts by
  day only after Ayman clicks Trinity Away; without the click it starts
  by itself at 9 pm (the runner's rule), which the advisor's note does
  not want for tonight: put to Ayman (Decisions needed).
  THIRD READING RESULT (Session, 2 December, 1:50 pm; 2026-12-02-02,
  7:40 am to 12:35 pm, by day with Trinity Away, PC idle, DONE): 3566
  +/- 21, inside 3545 to 3585; akimbo +89, Patricia +55, Bread +77,
  Prune +22, Hobbes -55 = 42.2% (inside 36% to 46%; the third run in a
  row at exactly 13.5 of 32); 0 games lost on time (all 8 lost games
  were adjudicated). It took 4.9 hours, a little over the predicted 4.4
  to 4.7. Stability: the run finished and the PC went to sleep at 12:36
  pm; that is three full-load runs in two days without a stop, all by
  day. It does not yet clear the evening, when both stops came, and it
  cannot say Razer Cortex was the cause (yesterday's two runs were
  clean before it was removed). All three readings of main at 40/300
  (3574 +/- 22, 3559 +/- 16, 3566 +/- 21; 480 games) average 3565 +/-
  11; 1.0.0's two (3508, 3517) average 3514 +/- 13, three below CCRL's
  own 3517. Gap over all runs +51 +/- 17 (runs of four different days;
  the one same-day pair gave +42 +/- 23). Goal estimate, unchanged in
  words: 1.2.0 at about 3565 against 3574 at rank 50, so about level
  with rank 50 and not shown above it; the gap is 9 below, inside the
  noise of either number.
  EVENING STABILITY RUN (advisor's note of 2 December; Ayman: "Yes"):
  one more 40/300 run of main (the frozen engine; main differs from
  the release only in documents), tonight, 3 December, nothing before
  or after it. Queued in the morning routine as 2026-12-03-02. It
  must not start by day, and the only way a long job starts by day is
  a Trinity Away click, so the guard is Ayman's: no Trinity Away
  before 6 pm today (Decisions needed; the advisor's note allows
  "say in the summary how that is avoided"). Queueing it at 6 pm by a
  timer of the Session's was tried and refused here (rule 5: no
  scheduled check-ins), and that is right. With the job known all
  day, the runner sets its own wake timer, so it starts by itself at
  9 pm, or 5 minutes after a Trinity Away click in the evening. It is
  first in the queue, ahead of the speed check, so nothing runs
  before it; by day the runner skips it and takes the speed check.
  Prediction, before any game: 3545 to 3585 again; Hobbes 36% to 46%;
  0 or 1 games lost on time; 4.4 to 5.0 hours. What decides: DONE in
  the log clears evening and night runs again; INTERRUPTED means the
  PC stopped once more, and goes to Ayman as a decision with the
  Power-History screenshot request (no fix by the Session).
  OVERTAKEN the same morning (advisor's note of 3 December): Ayman
  clicked Trinity Away and the run started at 7:32 am; he says day and
  night make no difference for the PC, and the advisor closed the
  stability check with this run: no separate evening test. If it
  finishes, it is the fourth full-load run without a stop since Razer
  Cortex was removed and the PC is back to normal use, night runs
  included. Its result is logged when it is in.
  FOURTH READING RESULT (Session, 3 December; 2026-12-03-02, 7:32 am
  to 12:12 pm, DONE after 280 minutes, PC idle): 3558 +/- 21, inside
  3545 to 3585; akimbo +55, Patricia +55, Bread +89, Prune +11, Hobbes
  -55 = 42.2% (13.5 of 32 for the fourth time running); no game lost on
  time is reported. It finished without a stop: four full-load runs in
  three days since Razer Cortex was removed, so by the advisor's note
  the stability check is closed and the PC is back to normal use, night
  runs included. All four readings of the 1.2.0 engine at 40/300 (3574,
  3559, 3566, 3558; 640 games) average 3563 +/- 10; 1.0.0's two average
  3514 +/- 13; gap +49 +/- 16 (runs of different days). Goal estimate,
  unchanged in words: about level with rank 50 (3574), 11 below it on
  these numbers, inside the noise.
  RESULT so far (check-in 30 November): main at 40/300 3574 +/- 22
  (2026-11-28-01, 10:02 am-2:05 pm on 29 November, 160 games, PC idle;
  akimbo +89, Patricia +124, Bread +100, Prune 0, Hobbes -55 = 42.2%,
  inside the predicted 36-46%); 0 games lost on time. 1.0.0's 40/300 run
  (2026-11-28-02) was DISTURBED at 3:21 pm, restarted at 4:52 pm and has
  no DONE, FAILED or stop line since (runner log silent): no gap yet.
- Hash-size check (Scout, 7 November): every test and calibration runs
  with Hash 16 MB; at 40/15 about 50x more nodes per move go through the
  table. When the CCRL tester's hash setting is known, run one
  calibration at that setting (memory, hashfull, time use). A check, not
  an Elo test; no decision needed.
  QUEUED 23 November (CCRL's setting is known since 21 November: 256 or
  512 MB): 2026-11-23-01 main and 2026-11-23-02 release-1.0.0, 40/60, 60
  rounds, -Hash 256 (the approved calibrate.ps1 takes it; one change
  against the 17 November pair: the hash). Prediction, before any game:
  gap of main over 1.0.0 +50 to +100 (it was +74 +/- 22 at 16 MB; one
  night cannot show a hash effect smaller than about 30); 0 to 2 time
  losses per 480 games each, no crash; about 2 hours each. What it is
  for: a clean run of both versions at the tester's hash before the
  freeze, and a second same-night 40/60 gap for the goal estimate.
  Added the same day: if Ayman's approval and reinstall are in before the
  jobs start, the pair also plays Hobbes 4.0 (600 games each, about 2.5
  hours each). The gap of main over 1.0.0 is then compared with 17
  November on the four common opponents only. Prediction for Hobbes
  (3612; before any game): main about 40% to 55%, 1.0.0 about 28% to
  42%, both inside rule 2's 25-75%.
  RESULTS (check-in 24 November; same night, PC idle, Hash 256, 600
  games each with Hobbes): main (wdl25-900, bench 948275) 3558
  (2026-11-23-01, 11:01 pm-1:26 am), 1.0.0 3500 (2026-11-23-02, 1:27-
  3:55 am): gap +58 +/- 19 on all five opponents. On the four common
  opponents only (as planned): main akimbo +95, Patricia +98, Bread +61,
  Prune +6 (mean rating about 3572); 1.0.0 +3, +17, -6, -3 (about 3510):
  gap about +62, inside +50 to +100 and close to 17 November's +74 +/-
  22 at Hash 16: no hash effect visible at this resolution. Hobbes: main
  38.3% (2 wins, 30 losses, 88 draws; -83), a little below the predicted
  40-55%; 1.0.0 28.3% (0 wins, 52 losses; -161), at the low end of
  28-42%. Both inside rule 2's 25-75%, so Hobbes stays. 0 time losses,
  no crashes in either run. Skeptic: Hobbes pulls main's five-opponent
  estimate down to 3558 from about 3572 on the four; estimates with and
  without Hobbes must not be compared directly.
- equal-passes data test (Scout, Fable, 7 November): long900's recipe and
  seed on the 5.65 billion positions of the more-data run at about 24.6
  passes (1390 superbatches, about 11.6 GPU hours). Needs resumable
  training first; after lowlr-tail. 12 November: resumable training
  built (Test queue, item (6)); equal-passes still needs kb16.ps1 to take
  the more-data files.

- lowlr-tail (Scout, Fable, 6 November): continue Control2's 600
  checkpoint for 100 superbatches at the floor learning rate, to tell
  "more passes" from "more time at a low rate" behind long900's +5.65.
  Needs a new tools/net script (approval) and Control2's checkpoint on the
  PC (sprt\coder2\checkpoints\...control2...-600; not visible from the
  cloud). Not started 6 November: the GPU lane waits for long900's
  re-tune and merge first (one network experiment at a time).
  12 November: no separate script needed; it is a kb16.ps1 queue line
  with -From control2 (Test queue, item (6)), waiting for the approval.

## Decisions needed (dated; read by the phone summary)

(Lines go here only when Ayman can answer yes or no; advisor, 4 November.)
- 2026-12-28, 10:15 pm (Session; GitHub notice #18). Decision needed, by
  29 December, 7 pm: may contempt's first look (5,000 games a side at
  10+0.1; rule of 23 December: on the PC, in one sitting) be played on
  GitHub's machines instead? Yes = one pool run of about 5 hours, 13,500
  games a side, and the PC plays pair 3 of main alone tomorrow evening;
  the line stays (below 0: the ten slow pairs are not played). No = the
  PC plays the look tomorrow evening and pair 3 the day after. SESSION'S
  ADVICE: yes: the PC now plays one pair a night, and this saves one.
  No answer by 7 pm: the PC plays the look.
  ANSWERED: yes, on GitHub (Ayman, 29 December, morning).
- 2026-12-28, 11:15 am (Session; GitHub notice #17). Step at the PC,
  tomorrow, 29 December, any time after 7:00 am (not today: a pair is
  playing): ONE REINSTALL of the runner, for the 7 pm start and the
  wake alarm that stands when he presses Sleep. No approval needed.
  Open C:\Trinity\runner, double-click Install-Runner.bat, click Yes,
  type pc if asked, press Enter to keep the key; it ends with the green
  line "INSTALLED on 'pc'". Nothing to send back. Without it long jobs
  start from 9 pm as before, or at once after Trinity Away.
- 2026-12-27, 9:13 am (Session; GitHub notice #16). Decision needed,
  before 9 pm tonight: shall the PC's ten nights test today's main
  WITHOUT the wide network, in place of the one build? The network
  missed its line, so it does not go in, and the one build still holds
  it. Yes = what would be released is measured (about 4 chances in 10 to
  pass). No = the one build as approved (about 7 in 10), and main alone
  stays unmeasured on the PC. SESSION'S ADVICE: yes. No answer by 9 pm:
  the one build plays.
  ANSWERED: yes (Ayman, 27 December, 9:52 am, to the advisor).
- 2026-12-27, 7:17 am (Session; GitHub notice #15). ONE STEP AT THE PC,
  1 minute, today after 12:45 pm, no question in it: double-click
  "Trinity Approve-Scripts" on the desktop. It lists 2 changed files
  (kb16.ps1, mix.rs) and one expected yellow line, [DELETE] (old files,
  to make room; listed first, deleted only after the Session has read
  the list). Type Y, press Enter; it ends with a green "Approved." Then
  send "approved". If nothing is done: only the training on the new
  positions waits. DONE (Ayman's screenshot in the Session's chat, 27
  December, before 9:50 am: c8fa585451 -> 0040decd01, 2 files, the one
  expected line, "again", "Approved."). It counts once the runner's log
  names it. Queued: 2026-12-27-05 (the reading and the sample of the
  Leela data) and -06 (the list of old files; nothing is deleted by it). STILL OPEN from yesterday: notice #14, may the AWS
  run start now that pair 10 is in (yes or no)?
- 2026-12-26, 6:20 pm (Session; GitHub notice #14). Decision needed: may
  the $45 AWS run start once pair 10 is in, if nothing is trained until
  the direct check of the network on Leela positions is good? The
  factor came out at 50%, outside the agreed 70% to 100%; the referee
  finds the explanation plausible and not proven, and says that the
  rented run is not touched by it. SESSION'S ADVICE: yes. No = the
  check first, about a day.
  ANSWERED: yes (Ayman, 27 December, 9:53 am, to the advisor).
- 2026-12-26, 12:14 pm (Session; GitHub notice #13). ONE STEP AT THE PC,
  1 minute, no question in it: on the desktop double-click "Trinity
  Approve-Scripts". The window lists 3 changed files (kb16.ps1, mix.rs,
  net-common.ps1) and two yellow lines, both expected: [DELETE] (only if
  the disk is too full when the new training starts: the 117 GB of
  re-scored positions of 5 December, whose network failed; they can be
  made again in 45 minutes) and [MOVE] (a finished file gets its name).
  Type Y, press Enter; it ends with a green "Approved." Then send
  "approved". WHY: the PC can then read, in a minute, how big the
  scores in the Leela data are; the referee wants that number before up
  to $45 are spent on the big run. If nothing is done: only that run
  waits.
  DONE, 4:39 pm (his screenshot, read by the advisor: 054691bac2 ->
  c8fa585451, "Approved."). It counts once the runner's log names the
  new commit. The reading is queued as job 2026-12-26-03.
- 2026-12-25, 12:03 pm (Session; GitHub notice #12). ONE STEP IN THE
  BROWSER, about 5 minutes, for the trial hour of Trinity 2.0 that Ayman
  approved this morning: docs/trinity-2-aws-steps.md, Part 1; an hour
  and a half later Part 2 (a screenshot of the report). Cost well under
  $1. Nothing else waits for it today. ADDED 12:13 pm (referee, advisor):
  not before two-step sign-in is on; the machine deletes itself, its
  disk included; Part 2 shows how to see that it is gone and whether
  the credit paid.
- 2026-12-25, 7:20 am (Session, the full daily run; GitHub notice #11).
  ANSWERED: "yes to both" (Ayman, 25 December, 8:49 am).
  The referee's condition is taken over: only at 40/300, only after a
  main-against-main known answer there (CLAUDE.md, rule 1).
  QUESTION: MAY RESULTS OF THE POOL TEST ON GITHUB'S MACHINES COUNT AT
  THE REVIEW? Asked now because the rule of 23 December (question 3)
  says so: after three known answers. They are in and good: main
  against itself reads +3.3 +/- 3.9 (should be zero); the old main
  against release 1.0.0 +107.4 +/- 4.6 (the PC read +111 +/- 8); 2
  games lost on time in 55,200. YES: a same-openings comparison there
  counts like same-night pairs on the PC, by the same +10 line, each
  one with its forecast and size written down before it starts; the PC
  is then free for training by night. NO: it only informs. THE
  SESSION'S ADVICE: yes. At the slow clock (40/300) one day of
  GitHub's 15 machines plays about as many games as ten PC nights (an
  estimate; at the fast clock it read to +/- 4 to 5 in six hours), and
  it plays 3 games at a time on 4 processors, so a slower network may
  be less punished than on the PC (not measured there). SAID AGAINST IT: other processors than the
  PC's and no endgame tables; the slow clock (40/300) has not been
  tried there yet and has no known answer of its own, so the first run
  at it would be main against itself.
- 2026-12-24, 4:20 pm (Session, the 4:11 pm run; GitHub notice #10).
  ANSWERED: "yes to both" (Ayman, 25 December, 8:49 am).
  The referee's condition is taken over (CLAUDE.md, rule 1).
  QUESTION: SHALL THE
  "ONE BUILD" BE MADE FROM THE NEWEST MAIN? The rule of 23 December
  (question 2) says that after the wide network's tenth pair ONE build,
  the bundle plus the wide network, plays ten nights against the old
  main (base-1222), judged by the +10 line. Since then main has gained
  three merges: speed-steps (+7.5), lto (+4.5) and attack-history
  (+15.8), all against her own last version. YES: the one build is the
  newest main (of the day before its first pair) plus the wide network;
  the old main, the ten nights and the line stay exactly as they are;
  and if shared-net is in main by then, the old main gets the same
  memory sharing, so that neither side has the PC's advantage. NO: the
  build of 23 December plays as planned, and the new merges are not
  measured in the round. THE SESSION'S ADVICE: yes. Ten PC nights are
  the round's costliest measurement and should be spent on the best
  she can be. SAID AGAINST IT: with more in the build the line is
  easier to pass, so it is only fair because it is decided now, before
  any of its pairs is played. Needed by Sunday 27 December, 4 pm.
  THE REFEREE (verdict of 24 December, about 4:30 pm): yes, ON ONE
  CONDITION, which the Session takes over: a pass of the one build is
  credited to the round's code together; the wide network's merge is
  judged by its own ten pairs against base-1222, not by the one build.
  If Ayman says yes, that sentence goes into the facts before the one
  build's first pair.
- 2026-12-24, 9:13 am (Session, the 9:11 am run; GitHub notice #9). ONE
  STEP FOR AYMAN AT THE PC, one minute, any time; nothing running
  waits for it. WHY: the speed-steps test on the PC read +7.5, far
  more than its 1% to 2% of speed is worth. The referee's verdict of
  this morning ("Needs Ayman"): measure the PC's speed under its own
  load with Scout's load-check BEFORE the round's next PC result is
  read, because the round compares builds of different speeds (the
  wide network runs at about 65.7% of main's) and 14 games at once may
  magnify that. Her question, word for word: "Approve Scout's
  load-check on the PC (both builds at 1, 10 and 14 copies at once)
  before the next PC result in the round is read? Yes means the PC's
  scale is known before it judges the wide network or contempt; no
  means the merge stands as it is but this +7.5 stays unexplained."
  A YES IS THIS STEP: on the desktop double-click "Trinity
  Approve-Scripts". The window will show two changed files,
  runner/jobs/hello.ps1 and scripts/speedcheck.ps1, and the green
  line "Risky changes: none found" (tried here with the tool's own
  patterns). Type  Y  and press Enter. If less than 24 hours have
  passed since this morning's approval (about 8:10 am), the window
  asks for the word AGAIN instead: type  AGAIN  and press Enter.
  WHAT THE TWO FILES ARE: speedcheck.ps1 gets one option, a number of
  engines busy at once (without it the check is as it was); hello.ps1
  finds the driver's version line whatever its wording. AFTER IT:
  twelve short speed checks (four builds, each alone, at 10 and at 14
  engines at once; about half an hour of the PC), queued only when
  the PC's log names the approval. Nothing to send.
  DONE BY AYMAN at about 9:15 am (his screenshot of the window:
  "54a7ea4911 -> 054691bac2", the two files, "Risky changes: none
  found", AGAIN typed because the last approval was an hour earlier,
  "Approved."). IT COUNTS by the log: "2026-12-24 09:18 STARTED
  2026-12-24-10: runner/jobs/hello.ps1 (approved commit 054691bac2)".
  Notice #9 closed. The checks are queued (9:20 am). CORRECTION: they
  take about an hour and a half in all, not half an hour (fifteen
  jobs of five to six minutes: each times three builds of a version),
  told to Ayman in the chat.
- 2026-12-24, 8:17 am (Session; GitHub notice #8). AYMAN ANSWERED NOTICE
  #7 AT 8:14 AM (three screenshots and "Yes, me" in the Session's
  chat). WHAT THEY SHOW: the graphics driver is 611.02 and supports
  CUDA 13.3 (nvidia-smi's top line on this driver reads "KMD Version:
  611.02" and "CUDA UMD Version: 13.3"); the trainer's toolkit is
  13.4. Windows' update history, Driver Updates: "NVIDIA Display
  Driver Update (32.0.16.1102)", successfully installed on 12/19/2026
  (32.0.16.1102 is Windows' way of writing 611.02). The PC was
  restarted at about 4:45 pm on 23 December by Ayman himself. So it is
  the first of the three cases written beforehand, with the date 19
  December instead of 23: WINDOWS UPDATE CHANGED THE DRIVER, between
  the last training (8 December) and the failed trial run. The
  runner and the reinstall are not the cause.
  ONE STEP FOR AYMAN AT THE PC, about 2 minutes (given to him in the
  chat at 8:15 am, while he was there): ROLL THE DRIVER BACK.
  1. Right-click the Start button and click Device Manager.
  2. Double-click "Display adapters", then double-click "NVIDIA
     GeForce RTX 3080". A small window opens.
  3. Click the tab "Driver", then the button "Roll Back Driver". If
     that button is grey, stop: a screenshot of the window.
  4. A window asks why: pick "Previous version of the driver performed
     better" and click Yes. The screen may go black for a few seconds.
     If Windows asks to restart, Yes, and sign in again afterwards.
  5. In the black window (Start, cmd, Enter) type  nvidia-smi  and
     send a screenshot. The top line should now show "CUDA UMD
     Version: 13.4" or higher.
  WHY ROLL BACK AND NOT "the newest driver": the driver that worked is
  still on the PC and is known to work; whether the newest public
  driver supports 13.4 is not known from here.
  (8:28 am: THE ROLL BACK IS NOT POSSIBLE. Ayman's screenshot of 8:25
  am shows the button grey, so Windows did not keep the earlier
  driver; the Session was wrong to say it was still on the PC. SECOND
  WAY, given to him in the chat at 8:26 am: 1. Cancel, and close
  Device Manager. 2. Start, type NVIDIA, click "NVIDIA app". 3. In the
  app click "Drivers" on the left; the newest driver is shown with a
  green "Download" button; click it and wait. 4. Click "Install",
  choose "Express installation"; the screen may go black a few times;
  restart if asked. 5. nvidia-smi again and a screenshot: "CUDA UMD
  Version: 13.4" or higher. If the app looks different, or shows no
  Download button, he stops and sends a screenshot of the app.)
  THE DRIVER IS FIXED, 8:45 am (Ayman's two screenshots from the NVIDIA
  app): GeForce Game Ready Driver 621.47, released 1 December 2026,
  "Installation has finished"; nvidia-smi at 8:43 am reads "NVIDIA-SMI
  621.47", "KMD Version: 621.47", "CUDA UMD Version: 13.5", which
  covers the toolkit's 13.4. What is left for Ayman: the runner
  reinstall below (so that Windows cannot swap the driver again) and
  Trinity Away with his time.
  AFTER IT: a trial run is queued in front of today's jobs
  (2026-12-24-09, ten minutes); the training line goes in only on its
  DONE. No new approval is needed for either.
  DECISION NEEDED, yes or no, any day: "Shall the installer switch off
  driver updates through Windows Update on the PC?" Why: Windows may
  put 611.02 back at its next update, and the training would fail
  again until someone notices. What a yes means: Windows Update no
  longer installs any device's driver by itself (in two years it
  installed 47, most of them in 2024 and 2025); drivers are then
  updated by hand when wanted. The Session's recommendation: yes. On a
  yes the installer is changed and Ayman reinstalls the runner once
  (the three steps he knows). Until then a second swap would show as
  a FAILED training start within the hour.
  ANSWERED by Ayman, 24 December, about 8:35 am, in the Session's
  chat: "Switch them off". DONE the same hour (8:40 am): the installer,
  on the PC only, sets Windows' policy "Do not include drivers with
  Windows Updates" and "Device installation settings: No", remembers
  what was there, and the uninstaller puts it back
  (runner/driver-updates.ps1). Tried on a real Windows machine at
  GitHub, on its own registry (Windows PowerShell 5.1): off, off
  again, back as it was; 12 checks, 0 wrong. NOT SHOWN, and it cannot
  be shown beforehand: that Windows Update on Ayman's Windows 10 obeys
  the two settings; a driver swapped again would show as a failed
  training start. IT REACHES THE PC WHEN AYMAN REINSTALLS THE RUNNER
  (no approval needed). TWO STEPS, best done before he clicks Trinity
  Away (a reinstall stops a running job, which then runs again):
  1. Click the Start button, type cmd, press Enter. In the black
     window type  cd C:\Trinity  and press Enter, then  git pull  and
     press Enter. He will see "Fast-forward" and a list of files.
  2. In File Explorer open the folder C:\Trinity\runner and
     double-click Install-Runner.bat. When Windows asks "Do you want
     to allow this app to make changes?", click Yes. When the window
     asks for the machine, type  pc  and press Enter. Near the end a
     green line reads "Driver updates through Windows Update: OFF",
     and the last green lines begin "INSTALLED on 'pc'". Nothing to
     send: the runner's log shows the reinstall by itself. Only if a
     YELLOW line says they could NOT be switched off: a screenshot.
  REINSTALLED BY AYMAN, 24 December, 8:46 am (his screenshot of the
  installer's window, and the PC's published log): the green line
  "Driver updates through Windows Update: OFF (set by the installer;
  Microsoft Windows 10 Pro)", "INSTALLED on 'pc'", and in the log
  "2026-12-24 08:46 RUNNER UP (runner.ps1 of commit 741c053; installed
  from commit dcaa38c213)". Windows 10 Pro is an edition on which the
  policy is meant to be obeyed. Notice #8 closed. NOTHING IS LEFT FOR
  AYMAN from this entry.
- 2026-12-23, 6:22 pm (Session, the 6:11 pm run of the hourly routine;
  GitHub notice #7; ANSWERED 24 December, 8:14 am, see the entry
  above; notice closed). ONE SCREENSHOT AT THE PC, about one minute, next
  time Ayman is there. WHAT HAPPENED: the new training's trial run
  (2026-12-23-08) failed at 5:26 pm after one minute. The graphics
  card refused the trainer: "CUDA_ERROR_UNSUPPORTED_PTX_VERSION: the
  provided PTX was compiled with an unsupported toolchain". Nothing
  was trained, nothing is lost, and the night's games are not affected
  (they do not use the graphics card). That message usually means the
  card's driver is older than the CUDA toolkit on the PC; training
  last worked on 4 to 7 December with the same toolkit, so something
  on the PC changed since. The Session cannot see the driver's version
  from here and is not guessing. THREE STEPS:
  1. Click the Start button, type cmd, press Enter. A black window
     opens.
  2. In the black window type  nvidia-smi  and press Enter. A table
     appears; its top line reads "NVIDIA-SMI ...", "Driver Version:
     ..." and "CUDA Version: ...".
  3. Send a screenshot of that window in the Session's chat (or to
     any agent). If the window says "'nvidia-smi' is not recognized"
     instead, a screenshot of that.
  ADDED 7:15 pm ON THE REFEREE'S VERDICT of 6:27 pm, so that one visit
  answers both of her questions (notice #7 rewritten the same way):
  4. Click the Start button, then the gear icon (Settings). Click
     "Update & Security". On the page that opens ("Windows Update"),
     click "View update history".
  5. In the list, click the line "Driver Updates" so that it opens
     and shows its entries with their dates.
  6. Send a screenshot of that page (if the screen looks different
     from these words, a screenshot of what is there).
  AND ONE QUESTION: did the PC restart this afternoon at about 4:45
  pm, by Ayman or by Windows? ("Yes, me", "yes, Windows", "no" or
  "don't know"; the runner's log shows it started a second time at
  4:47 pm.)
  WHAT HAPPENS NEXT, three cases written before any answer: (1) "CUDA
  Version" below 13.4 and an NVIDIA entry dated today in the update
  history: Windows changed the driver; the fix is a newer graphics
  driver, about 10 minutes at the PC, and the team writes down how to
  keep Windows from changing it again. (2) Below 13.4 and no such
  entry: the same fix; why training worked until 8 December stays an
  open question on file. (3) 13.4 or higher: the driver is not the
  cause; the next suspect is what the runner's own account sees, and
  the team checks that from the runner's reports (the hello job after
  tonight's pair, beside the one of 21 December) before asking Ayman
  for anything else. In cases 1 and 2 the Session answers with the
  exact steps as soon as it sees the screenshots (in the same sitting
  if Ayman is still there). Until then the training line is out of the
  queue; after the fix the trial run is repeated and training starts
  only when it has passed (no new approval). (Corrected: training last
  worked in the job that ended on 8 December at 4:44 am, not "4 to 7
  December".)
- 2026-12-23, 5:18 pm (Session, hourly routine; GitHub notice #5,
  rewritten; its first lines rewritten again at 6:22 pm on the
  referee's verdict). THE POOL TEST'S KEY WITHOUT THE BROWSER, replacing steps
  6 and 7 of part 2 below (the advisor's note of 4:50 pm: the page
  "Add secret" failed for Ayman every time). No question in it; any
  day; nothing else waits for it. TRIED AGAINST A STAND-IN FOR GITHUB
  ONLY (25 checks, 0 wrong): it has never run on the PC or against
  GitHub itself, so its first run is its first real test. IF ANYTHING
  FAILS, NOTHING IS CHANGED: the window shows a red line starting
  "PROBLEM:", and a step GitHub refuses is taken back. TWO STEPS AT
  THE PC:
  1. Click the Start button, type cmd, press Enter. In the black
     window type  cd C:\Trinity  and press Enter, then  git pull  and
     press Enter (it brings the new button).
  2. In File Explorer open C:\Trinity and double-click
     22-Store-Pool-Key.bat. It says what it found (the repository is
     private and holds the five programs), then asks: type  Y  and
     press Enter. It ends with a green line starting "DONE."
  WHAT IT DOES: with the GitHub sign-in Git already keeps on the PC,
  it makes a new key on the PC that can only READ the private
  repository trinity-opponents, and stores it for the pool test. No
  key is shown, typed or pasted. It may first ask to install one
  Python package (PyNaCl): type  Y. If it stops with a line starting
  "PROBLEM:", a screenshot of the window to any agent; nothing is
  changed in that case. It needs steps 4 and 5 below done first (the
  private repository and 21-Upload-Opponents.bat); if they are not, it
  says so and changes nothing. The key made in the browser earlier
  (trinity-opponents-read) is not needed any more.
- 2026-12-23, 4:15 pm (Session, hourly routine; GitHub notice #6).
  DONE BY AYMAN on 24 December at about 8:10 am (his screenshot of the
  window, in the Session's chat: "a5d697a4df -> 54a7ea4911", the two
  files runner/jobs/hello.ps1 and tools/net/kb16.ps1, the one yellow
  line as described, "Approved."). The window asked for the word
  AGAIN because the last approval was 16 hours earlier: the rule
  counts 24 hours, not the calendar day, so "any time from tomorrow
  morning" below was WRONG by the Session; he typed it and went on. By
  rule 10 the approval counts when a STARTED line of the PC's log
  names 54a7ea4911; the notice is closed then.
  IT COUNTS (9:13 am): "2026-12-24 08:51 STARTED 2026-12-24-08:
  runner/jobs/hello.ps1 (approved commit 54a7ea4911)". Notice #6
  closed.
  ONE STEP FOR AYMAN AT THE PC, any time from tomorrow morning (24
  December); no question in it, and nothing waits on it tonight.
  (CHANGED 8:18 pm, reworded 9:14 pm on the referee's verdict: the
  window will show TWO changed files, not one; the yellow line is the
  same. The second file is runner/jobs/hello.ps1: the PC's harmless
  test job now also reads and prints the graphics driver's version,
  the CUDA toolkit it finds and the entries of Windows' update history
  that name NVIDIA or Display. Read-only. Its output is published in
  the public results repository like every job's, so it prints no
  user or computer name and nothing about when the PC is started or
  shut down, apart from the dates of up to 8 driver updates (each
  shows a day on which the PC was on and Windows installed a graphics
  driver; the referee's wording fix of 9:27 pm, added 10:13 pm; the
  dates are kept because the date is what the diagnosis needs). After
  this approval the team can read the driver's
  version by itself, which is what notice #7 is about. AYMAN MAY SAY
  NO TO THE SECOND FILE: he then does not approve and says "one file
  only" (a comment on notice #6, or to any agent); the Session takes
  the second file out again, the approval is the one file as first
  described, and the screenshots of notice #7 stand alone. Run on a
  Windows machine at GitHub with the PC's PowerShell, 0 problems; not
  yet on the PC.) On
  the desktop double-click "Trinity Approve-Scripts". The window will
  show two changed files, runner/jobs/hello.ps1 and
  tools/net/kb16.ps1, and one yellow line,
  expected: [DELETE] tools/net/kb16.ps1: Remove-Item
  Env:TRINITY_SAVE_EVERY (it clears a setting the script itself made;
  no file is deleted). Type  Y  and press Enter. (If you do it today
  instead, the window asks for the word AGAIN first, because one
  approval was already made today.) WHAT IT IS FOR, the referee's fix:
  the training of the one-byte network is saved every 50 steps, about
  an hour; when you touch the keyboard while it trains, the work since
  the last save is lost. After this approval it is saved every 10
  steps, so a touch costs a quarter of an hour at most. Nothing to
  send: the log's next STARTED line shows the approval.
- 2026-12-23, 2:14 pm (Session, the 2:11 pm run of the hourly routine;
  for the advisor's 3:41 pm list; GitHub notices #3 for part 1 and #5
  for part 2, opened 3:14 pm). STEPS FOR AYMAN AT THE PC, no
  question in them. PART 1 is what the new training waits for (about 10
  minutes); PART 2 is for the pool test and can be done any day.
  PART 1, three steps, in this order:
  1. Click the Start button, type cmd, press Enter. In the black
     window type  cd C:\Trinity  and press Enter, then type  git pull
     and press Enter. You will see the word "Fast-forward" and a list
     of files.
  2. In File Explorer open the folder C:\Trinity\runner and
     double-click Install-Runner.bat. When Windows asks "Do you want to
     allow this app to make changes?", click Yes. When the window asks
     for the machine, type  pc  and press Enter. It ends with a green
     line: INSTALLED on 'pc'.
  3. On the desktop double-click "Trinity Approve-Scripts". The window
     lists 3 changed files and two yellow lines, both expected:
     [GIT PUSH] scripts/common.ps1 (the upload of results, now with
     retries) and [DELETE] tools/net/kb16.ps1: Remove-Item
     Env:TRINITY_L0_CLIP (it clears a setting the script itself made;
     no file is deleted). Type  Y  and press Enter.
  Then, when you leave the PC: click "Trinity Away" and type the time
  you will be back.
  ALL THREE STEPS DONE, 4:01 pm (Ayman's two screenshots in the
  Session's chat; GitHub notice #3 closed). The installer ended with
  "INSTALLED on 'pc'", and the runner's published log has the new line
  "2026-12-23 15:57 RUNNER UP (runner.ps1 of commit e8b17d9)": the
  reinstall shows by itself, as intended. Approve-Scripts showed
  "72b0a47d6d -> a5d697a4df", 3 files, the two expected yellow lines,
  and "Approved." after his y; by runner rule 10 it counts once the
  next STARTED line names a5d697a4df. Queued at once, in this order:
  the three speed checks, wide-clip's dry run (2026-12-23-08), then
  tonight's pair. The training line follows when the PC's speed
  reading is in and clears its line (wide-clip row).
  STEP 1 DONE, 3:56 pm (Ayman pasted his git pull into the Session's
  chat: "Updating 759b83b..ec2124c", Fast-forward; that main holds the
  runner of commit e8b17d9 and the training script with the one-byte
  option). Steps 2 and 3 are still to do. The PC is awake: its first
  speed check started at 3:50 pm and was stopped at 3:53 pm by his
  keyboard (not counted; it runs again when the PC is left alone).
  NOTHING TO SEND. The runner's own log shows both: a new line "RUNNER
  UP (runner.ps1 of commit e8b17d9)" for the reinstall (or a later
  commit), and the approved commit on its next STARTED line (b3c84d0 or
  later). The hourly routine reads the log and then queues the
  10-minute dry run of wide-clip by itself, and its training once the
  PC's own speed reading is in and clears its line (three 10-minute
  speed checks, already queued; wide-clip row, 3:14 pm). If a
  window shows something else than described, a screenshot to any
  agent.
  PART 2, the pool test (unchanged since this morning):
  4. In the browser open github.com/new. Repository name:
     trinity-opponents. Choose "Private". Click "Create repository".
  5. In File Explorer open C:\Trinity and double-click
     21-Upload-Opponents.bat. It lists the five programs and ends with a
     green line: DONE. (It refuses if the repository can be read
     without signing in.)
  6. The key. In the browser: your picture at the top right, Settings,
     then at the bottom of the left list "Developer settings", then
     "Personal access tokens", "Fine-grained tokens", "Generate new
     token". Token name: trinity-opponents-read. Repository access:
     "Only select repositories", and pick trinity-opponents.
     Permissions, "Repository permissions", the line "Contents": choose
     "Read-only". Click "Generate token" and copy the long text it
     shows (it starts with github_pat_). Do not send that text to
     anyone, the agents included.
  7. Open github.com/ayman803/trinity/settings/secrets/actions/new.
     Name: OPPONENTS_TOKEN. Secret: paste the text. Click "Add secret".
  NOTHING TO SEND here either. The agents cannot see whether the key
  is stored (GitHub does not show them that page), so each morning's
  7:11 am routine starts the first known answer of the pool test once:
  without the key that run stops in its first minute and nothing is
  lost; with it the three known answers begin. A word to any agent
  ("key done") starts it the same hour instead.
- 2026-12-23, 11:40 am (Session; GitHub notice #4, opened 3:14 pm).
  ANSWERED: YES TO BOTH (Ayman, 23 December, 4:02 pm, in the
  Session's chat: "yes to both"). Both rules are in CLAUDE.md, rule 1,
  and in the contempt row; notice #4 closed. The question as asked:
  ONE QUESTION, yes or no, from the
  referee's two verdicts of this morning (verdicts/2026-12-23-trinity-
  bundle-merged-and-four-rule-changes and ...-contempt-built-second-
  shelf-started; advice, read before anything they touch was acted
  on). "Shall both of the referee's two rules be adopted?" (1) THREE
  SHOTS AT ONE LINE: the wide network, the one build and contempt are
  each judged by the +10 line; with three tries the chance that one
  clears it by luck is up to three times one test's. Rule: whichever
  build meets the line plays four fresh pairs before the review counts
  it. (2) CONTEMPT'S TEN NIGHTS: its forecast is about +1 against a
  line of +10. Rule, written before its first look at the fast clock
  is played (the day pair 2026-12-23-03 and -04, not yet started): if
  that look reads below 0, the ten slow pairs are not played and
  contempt waits for the pool test; at 0 or above they go ahead as
  planned. The Session recommends yes to both: (1) costs four nights
  only if a build passes, and guards the one result the review rests
  on; (2) gives up to ten PC nights back for a test its own
  forecasts give under 1 chance in 20. Both change a rule of the
  round, so they are Ayman's. Not a rule and done already, on the same
  verdicts: the fact sheet says in words what the +10 line means for
  the one build (against the main of before the merge, so the bundle's
  gain counts), and the tm-ahead switch of the second shelf was
  checked (Search lane status, 23 December, 11:40 am).
- 2026-12-23, 8:53 am (Session). WAITING FOR AYMAN, two things to do
  at the PC, no question in them (steps in the Session's reply of this
  morning): (a) "Trinity Approve-Scripts" on the desktop: the
  calibration script's same-openings option and the upload retry
  (72b0a47d6d to d2c2e820e3 or later). (b) For the pool test: create
  the private repository trinity-opponents, double-click
  C:\Trinity\21-Upload-Opponents.bat, then store a read-only key for
  it as the secret OPPONENTS_TOKEN of the trinity repository.
  STILL WAITING, 10:55 am (Session): Ayman pressed the button "All three
  done" by mistake and corrected it at once: "sorry i have not .. will
  do today at 3pm". Nothing is approved, uploaded or stored yet; the
  runner's log still shows the approved commit 72b0a47d6d, and no job
  that needs the new options is queued.
  ADDED FOR 3 PM, 11:31 am (Session, on the advisor's note of 11:00 am,
  two strength projects): (c) reinstall the runner
  (C:\Trinity\runner\Install-Runner.bat, after `git pull` in
  C:\Trinity): training by day then never takes a night pair's place
  (runner rule 18's addition). (a) now also covers the training
  script's one-byte option (kb16.ps1 -L0Clip; approve b3c84d0 or
  later). The approval window will show two yellow lines, both
  expected: [GIT PUSH] in scripts/common.ps1 (the upload to
  trinity-results, now with retries) and [DELETE] in
  tools/net/kb16.ps1, "Remove-Item Env:TRINITY_L0_CLIP" (clears a
  setting the script itself made; deletes no file). After (a) and
  (c) are confirmed the Session queues the dry run and the training
  of wide-clip (Changes, 23 December). Queued meanwhile, working with
  either approval: three 10-minute speed checks on the PC
  (2026-12-23-05 to -07: net-wide-bundle, x-wide-i8, wide-speed),
  behind tonight's pair in the file, so they run in idle daytime and
  never before the pair at 9 pm.
- THE FOUR QUESTIONS BELOW ARE ANSWERED: YES TO ALL FOUR (Ayman, 23
  December, 8:24 am, the button "Yes to all four"). Done the same
  morning: the bundle is merged (main 1109af7, bench 945755), with the
  wide network's remaining pairs kept against the old main (base-1222).
  Recorded in CLAUDE.md, rule 1. Still to do, in the Search lane
  status of 23 December: the one build for the PC, the same-openings
  change (one Approve-Scripts), the rated engines on GitHub's machines
  (steps for Ayman).
- 2026-12-23, 7:23 am (pace routine). FOUR QUESTIONS, each a yes or
  a no. The first is the plan's own; the other three bend the round's
  rules and are put to Ayman as his note of 22 December, 5:54 pm, asks
  (Scout's file of today, "For the Session", items 2 to 4 and 6; the
  Session agrees with all three).
  1. MERGE THE BUNDLE? "Shall I merge the bundle into Trinity?" The
     five shelf ideas in one build passed their one full test: +3.18
     +/- 2.18 after 27,000 games (#203 to #205), 0 crashes, 0 illegal
     moves, 0 games lost on time. If yes: merged the same day. The
     wide network's last four pairs keep the old main as their other
     side (pinned as base-1222), so that test is not changed in
     mid-run.
  2. ONE BUILD ON THE PC? After the wide network's own ten pairs (the
     last one on the night of 26 December): shall the PC measure ONE
     build holding both the bundle and the wide network, ten nights
     against the old main, in place of the bundle alone? Why: alone
     the bundle is worth about +1.5 to +2 against the rated engines
     and ten nights read to about +/- 11, so its answer is known
     beforehand ("not shown"). The build with both is forecast at
     about +7 (Scout: 1 chance in 4 to show the +10 line, the best
     odds of anything in the round) and is the engine the team would
     release.
  3. THE RATED ENGINES ON GITHUB'S MACHINES? May the five rated
     engines' Linux programs be used on GitHub's 15 machines for
     tests, supplied by Ayman (the programs put in a private
     repository of his own, or their download addresses given), with
     no agent opening another engine's page? Why: contempt (forecast
     about +1) and the bundle alone cannot be seen on the PC in ten
     nights; the same kind of match on GitHub reads to about +/- 4 in
     nine hours at 10+0.1 (Scout's arithmetic, not yet measured).
     Three known answers are checked before it is trusted; whether
     its results may count at the review is asked after those checks.
     If no: contempt takes ten PC nights after the other pairs, to
     about 16 January.
  4. THE SAME OPENINGS FOR BOTH RUNS OF A NIGHT? From the next PC
     test on (not the wide network's, which is in mid-test): shall
     the two runs of a pair play the same openings in the same order?
     Part of the luck then cancels in their difference (Scout's guess:
     the pairs' margin narrows by 15% to 30%). It is one small change
     in scripts/calibrate.ps1 and one Approve-Scripts.
  DRIFT, said plainly as rule 1 asks (Scout raised it; the Session
  agrees): the round grew from two parts to four in a week, each by
  Ayman's word, and as queued the PC is booked for twenty nights
  after 27 December (the bundle's pairs and contempt's) whose answer
  is known beforehand. Questions 2 and 3 are the remedy; with both,
  the round has a real answer by about 6 January.
- THE QUESTION BELOW IS ANSWERED: YES (Ayman, 21 December, about 7:42
  am, the button "Start the shelf matches"). The workflow change went
  in at 7:43 am; the 600-game trial and then the sixteen matches follow
  (Search lane status, 21 December).
- STILL OPEN on 21 December, 7:14 am (pace routine): the question below
  (start the shelf's sixteen matches?). Nothing runs on GitHub until
  it is answered.
- 2026-12-20, 5:32 pm (Session): shall the GitHub test get the two fields
  the shelf's matches need, and the sixteen matches start? The shelf
  build is ready and checked (eight ideas, each behind a switch;
  Changes, row "shelf"). What changes: one file,
  .github/workflows/sprt.yml, about 40 lines: a field for the two
  sides' switch numbers and a field for the matches still to play,
  so that each match starts the next by itself. Both are empty for a
  normal test, which stays as it is. No Approve-Scripts, nothing on
  the PC. Then: a 600-game trial (a few minutes), and sixteen matches
  of 9,000 games one after another on the 15 machines, about 23
  hours. Nothing is read from them before all sixteen are in
  (Scout's rule).
- THE LINE BELOW IS ANSWERED: YES (Ayman, 20 December, about 12:45 pm,
  the button "Use 15 machines"). Changed the same hour (Search lane
  status, 20 December); a 600-game trial follows.
- 2026-12-20, 12:44 pm (Session, from the advisor's note of 12:38 pm): shall
  the GitHub test use 15 machines at once instead of 5? A full test
  of 36,000 games would take about 5 hours 40 instead of about 16
  hours 40; method C's 144,000 games about 23 hours instead of 66.
  GitHub allows 20 at once for the account (seen in our own history
  on 1 November); 15 leaves room for the small jobs. The test stays
  the same test (9,000 games a run, the same looks, each opening once
  a run, 3 games at a time on each machine). One file changes,
  .github/workflows/sprt.yml, four lines; no Approve-Scripts. First
  use: a 600-game trial of a few minutes. Details: Search lane
  status, 20 December.
- THE APPROVAL BELOW IS CONFIRMED BY THE LOG (19 December, 4:06 pm:
  a STARTED line names approved commit 72b0a47d6d). Nothing is open
  with Ayman.
- THE APPROVAL BELOW IS GIVEN (Ayman's screenshot of Approve-Scripts,
  19 December, about 7:37 am): 4bedb6afc8 -> 72b0a47d6d, one file,
  "Risky changes: none found", AGAIN, "Approved." It counts by rule
  10 when the next STARTED line in the runner's log names 72b0a47d6d.
  Nothing else is open with Ayman.
- 2026-12-19, 7:26 am (Session): may the runner use scripts/calibrate.ps1
  with the in-match processor reading (one Approve-Scripts)? One file
  changed since yesterday's approval, nothing else. Why: last night's
  check showed every engine keeping 4.0 cores busy when started alone
  on 4 threads, Prune included. The referee (verdict of 18 December)
  asks for the same reading inside a real match, since the match
  program sets the option itself; it cannot be read by hand, because
  touching the PC stops the job. What the script now does in a 4-core
  run only: a helper notes every 10 seconds how much processor time
  each engine has used, and the result gives it against the engine's
  own thinking time. Tried here: 2.0 and 2.0 cores for two engines on
  2 threads; 1.9 and 1.0 when one of them was put on 1 thread. A
  normal run prints what it printed before. What Approve-Scripts
  will show: one file, scripts/calibrate.ps1. Best done when Ayman
  is at the PC anyway, before he clicks Trinity Away for the evening.
  Without it the last two 4-core jobs play as they are.
- THE APPROVAL BELOW IS CONFIRMED BY THE LOG (18 December, 4:55 pm:
  a STARTED line names approved commit 4bedb6afc8). Nothing is open
  with Ayman.
- THE APPROVAL BELOW IS GIVEN (Ayman, 18 December, about 3:24 pm;
  advisor's note of 3:24 pm and his message to the Session, "TAS
  done"): 9498fa2e6e -> 4bedb6afc8, one file. It counts by rule 10
  when the next STARTED line in the runner's log names 4bedb6afc8
  (this evening's first job). Nothing else is open with Ayman.
- NOTE ON THE LINE BELOW (Ayman, 18 December, 9:25 am, the button "Will
  do at 3"): he will run Approve-Scripts when he is back at the PC at
  about 3 pm. This morning's attempt stopped at the window's question
  (Runner check-ins, 7:57 am). Still open until the log names a newer
  approved commit than 9498fa2e6e.
- 2026-12-18, 7:19 am (Session): may the runner use scripts/calibrate.ps1
  with the processor-use check (one Approve-Scripts)? One file
  changed since yesterday's approval, nothing else. Why: the referee
  (verdict of 17 December) asks that somebody sees Prune really use
  4 cores before the remaining 4-core jobs count; Prune says it has a
  Threads option, which is not the same thing. What the script now
  does in a 4-core run only: before each match it starts the engine
  alone on its threads, lets it think for 4 seconds and writes into
  the result how many processor cores it kept busy (tried here on
  Trinity: 1.0, 2.0 and 3.9 for 1, 2 and 4 threads). A normal run
  prints what it printed before. What Approve-Scripts will show: one
  file, scripts/calibrate.ps1. Best done when Ayman is next at the
  PC anyway, just before he clicks Trinity Away for the evening.
  Without it the 4-core jobs go on as they are and Prune's threads
  stay unseen.
- THE APPROVAL BELOW IS CONFIRMED BY THE LOG (17 December, 4:52 pm:
  a STARTED line names approved commit 9498fa2e6e). Nothing is open
  with Ayman.
- THE APPROVAL IS GIVEN (Ayman's screenshot of Approve-Scripts, 17
  December, sent 4:43 pm): ed94153a8e -> 9498fa2e6e, one file
  (scripts/calibrate.ps1), "Risky changes: none found", "Approved."
  Given between 4:30 and 4:43 pm. It counts by rule 10 when the next
  STARTED line in the runner's log names 9498fa2e6e (tonight's first
  job). The note below it (8:14 am) is kept as it was written.
- THE LINE BELOW IS ANSWERED (Ayman, 17 December, 8:14 am, the
  button "Approved it"): he reports the approval as given. NOT YET
  SHOWN BY THE LOG (rule 10): at 8:19 am the log's last line is still
  "07:32 STARTED 2026-12-17-01 ... (approved commit ed94153a8e)", and
  that job was not stopped. The approval counts when a STARTED line
  names a newer commit than ed94153a8e (691d65fb0d or later); the
  next job starts at about noon. No screenshot was sent. If the next
  STARTED line still names ed94153a8e, the morning check-in flags
  "approval pending".
- 2026-12-17, 7:26 am (Session): may the runner use the corrected
  scripts/calibrate.ps1 (one Approve-Scripts)? One file changed since
  the approval of 15 December, nothing else. Why: both 4-core results
  so far say "Prune could not be asked whether it has a Threads
  option". The script asked each engine and told it to quit in the
  same breath, then waited for it to leave; Prune is slow to leave,
  so the wait ran out. Now it waits for the engine's answer and only
  then tells it to quit, and a 4-core result also lists any engine
  that the match program itself reports as lacking an option.
  Nothing in a normal run changes (tried here: the old question
  fails on a stand-in engine that is slow to quit, the new one gets
  its answer in 3 seconds; a normal run prints what it printed
  before). What Approve-Scripts will show: one file,
  scripts/calibrate.ps1. Without the approval the jobs go on as they
  are and the 4-core results keep that open note about Prune. Best
  done today before 9 pm, while no job is running.

- THE LINE BELOW IS ANSWERED: YES (Ayman, 15 December, about 1:10 pm:
  "Test wide network"). Built and queued the same afternoon (Changes,
  net-wide-main; Search lane status, 15 December).
- 2026-12-15, 12:34 pm (Session, from Scout's file of today, section 1;
  by Ayman's decision of 13 December a positive check comes to him
  first): Scout's wide-network check is POSITIVE by its rule, by a
  small margin. Shall the PC test the wide network at the slow clock?
  What was measured (the two networks at equal thinking time, clock
  taken out, October's search in both): the wide network loses in
  short searches and the loss shrinks steadily as the search grows:
  -48, -30, -5, -3, and at 5 million nodes a move +10.4 +/- 11.0
  (rule: +5 or better is positive; its margin just includes zero).
  Self-play only; such gains shrink against other engines. YES: the
  Session builds today's main with that network, measures its speed
  on the PC, and plays (1) a gate of 200 pairs against main at 40/300
  (go on only at +10 or better), then (2) same-night runs against the
  five rated engines until the difference is known to under 10; the
  4 January line (+10, margin clear of zero) decides. Scout gives it
  about 1 chance in 3 of clearing that line. Cost: about ten PC hours
  for the gate, then one extra run of about 4.4 hours a night for
  about eight nights (main's half of each pair is a slow run that is
  queued anyway). No training; no script approval needed for it. NO:
  it is recorded as "level at 1 to 5 million nodes, never tested
  against other engines", and the park goes ahead as decided. If it
  were to pass, one more question would be Ayman's: may a network
  that is worse in fast games and better in slow ones be merged (the
  standing rule asks for tests at 8+0.08 and 30+0.3, which it loses
  by construction)?

- THE LINE BELOW IS ANSWERED: YES, THE RUNS STAY STOPPED (Ayman, 15
  December, 12:35 pm, in writing: "Keep the slow runs stopped? -> YES.
  Scout showed that even 16 runs couldn't settle the 'weaker when
  ahead' question at slow clocks; it would take about 120. The
  Session, Scout and the referee all agree."). So the stop of 14
  December stands, now on his word, and the slow-clock half of "weaker
  when ahead" is closed as "not measurable with our hardware"; Scout
  still reports on slow games that are played for other reasons.
  (Two minutes earlier the Session had received "Queue them again",
  the second button under its question, and had queued the thirteen
  runs, 2026-12-15-01 to -13, at 12:34 pm. His written answer came
  while that was being recorded and is the one that counts: the
  thirteen were taken out again at 12:35 pm, before any had started.)
  CONFIRMED by Ayman at 12:36 pm: "Queue them again--was a mistake ...
  stop". Checked again then: no slow run is in the queue and the
  runner's log shows none started.
- 2026-12-15, 7:12 am (Session, pace routine; the referee's verdict says
  this needs Ayman's yes): the slow runs for the "holds a lead"
  count: do they stay stopped? On 14 December the Session took the
  fourth run out of the queue and queued no more, after three runs
  (about 3560, 3566, 3559). Your decision of 13 December had said the
  queued PC runs go on until the tournament ends, so this was yours
  to decide. The reason: Scout showed the count cannot decide at any
  number of games the PC can play (with all 16 runs a real fault of 6
  points of a hundred would be caught about 3 to 5 times in 10; a
  reliable answer would take about 120 runs). YES: they stay stopped,
  and the slow-clock half of "weaker when ahead" is closed as "not
  measurable with our hardware" (Scout still reports on slow games
  that are played for other reasons). NO: the thirteen remaining runs
  go back in the queue, about 4.5 hours each. The Session's advice,
  Scout's and the referee's reading of the numbers: YES.

- THE LINE BELOW IS ANSWERED: YES (Ayman, 15 December, 12:35 pm: "How
  to judge the 4-core entry -> YES to the Session's yardstick"). The
  4-core result is judged by the rating a 4-core entry is expected to
  get on CCRL's list, against the rating at rank 50: her 1-core CCRL
  rating, plus 44, plus or minus what the PC measures of her scaling
  against her opponents'. Written into CLAUDE.md, rule 1.
- 2026-12-14, 5:35 pm (Session, for Ayman, through the advisor if he
  prefers): how shall the 4-core result be judged on 4 January?
  CCRL plays a 4-core entry only against other 4-core entries, so
  the PC measurement gives the opponents 4 cores too and cannot show
  "+10 over 1-core main" (her rating against the pool stays about
  where it is). Shall it be judged instead by the rating a 4-core
  entry is expected to get on CCRL's list, against rank 50's 3577:
  her 1-core CCRL rating, plus 44 (what engines near her rating gain
  as a 4CPU entry, 31 pairs), plus or minus what the PC measures of
  her scaling against her opponents'? YES: that is the yardstick;
  today's arithmetic is 3513 + 44 = about 3557, 20 short of rank 50,
  before any game. NO: say how you want it judged. The measurement
  itself is the same either way and starts as soon as the scripts
  are approved.
- 2026-12-14, 5:35 pm (Session, the scripts): one approval
  (Approve-Scripts), so that the 4-core measurement can be queued?
  Changed since the approved version: scripts/calibrate.ps1 (the two
  threads options) and the hand-run Export-Sides files with their two
  data files. The approval window will list 5 "risky" lines, all the
  word "move" and none of them a file move: one line of calibrate.ps1
  that counts "illegal move" in a game file, and four lines of the
  published games file that hold the opening name "Semi-Slav Defense:
  Accelerated Move Order". Best done in the morning when no job runs.

- DECIDED, not open (recorded here so the phone summary and a later
  session see it): RULE 8, Ayman, 13 December, 4:19 pm (his words in
  advisor-notes.md): Trinity is PARKED when the CCRL tournament
  "Trouble at the Funplex" (44 rounds) has ended, if Scout's
  wide-network check has failed or is not positive. Until then nothing
  changes: tests, Scout's work and the queued PC runs go on. If the
  check is positive, it comes to Ayman as a "Decision needed" before
  any network training; the park is not undone by default. When
  parked: no new candidates, tests or PC jobs; ESTIMATES.md gets the
  park note (where things stand, parked ideas, what a revived session
  reads first); 1.2.0's CCRL rating keeps being watched.

- THE LINE BELOW IS ANSWERED: YES (Ayman, 13 December; his decision as
  recorded by the advisor at 10:09 am, advisor-notes.md): fast clocks
  closed; slow clocks (40/300) kept open, Scout counts wins, draws,
  fifty-move draws and frozen-score stretches in games where she holds
  a lead, with the draw correction the referee asked for and its rule
  written before the numbers; Patricia's row is rerun before anyone
  builds on it; no fix is tried until the slow-clock count shows the
  pattern outside its margin.
- 2026-12-13, 9:36 am (Session, pace routine; the referee's verdict on
  Scout's study says this is Ayman's call): "Weaker when ahead" at
  fast clocks: shall we treat it as closed? What was found on 19,562
  calibration games at 10+0.1: she does not lose leads more than her
  strength predicts (wins against losses: -0.5 and -1.1, zero inside
  both margins); she probably draws a little more often from a lead
  than she should (with draws counted: -2.8, margin -5.0 to -0.5, and
  -1.8, margin -4.2 to +0.9; this number reads up to 1.2 below zero
  when nothing is wrong). Worth about 1 to 2 Elo if all of it is real,
  under 5. YES means: no fix is tried now; Scout keeps counting her
  slow-clock games (CCRL's and the PC's 40/300 games), and the
  question comes back only if those show the same thing outside the
  margin. NO means: Scout's build that counts a draw as slightly bad
  when she is ahead gets a test, knowing that a gain of 1 to 2 Elo is
  too small for our tests to confirm either way. The Session's advice,
  and the referee's reading ("closing still looks reasonable"): YES.

- BOTH LINES BELOW ANSWERED: YES (Ayman, 10 December, about 7:05 am:
  "yes to both"). Both merged at 7:06 and 7:07 am and pushed; bench
  948275, 25 tests, 18 of 18 UCI checks; main's new engine is pinned
  as branch base-1210 for the next tests.
- 2026-12-10, 7:14 am (Session, the scripts): one approval, so that
  our own tests and calibrations on the PC keep using the score she
  plays by? print-endings is merged; six match scripts now pass the
  RawScore switch to Trinity (sprt, calibrate, threads,
  tune-opponents, v2check, spsa), nothing else in them changed. Until
  it is approved the PC's games are stopped on the new, lower number
  (both sides alike, so test results stay fair) and its game files
  carry that number; a calibration against other engines would no
  longer be quite like the earlier ones, and Friday's is due on 11
  December. One step, at any time: on the desktop double-click
  "Trinity Approve-Scripts". The window should list 6 changed files,
  all under scripts/, and the green line "Risky changes: none found".
  If it shows exactly that, type the letter Y and press Enter; it
  answers "Approved." If it shows anything else, type nothing. Either
  way a screenshot to whichever of us you are talking to.
  STILL OPEN (10 December, 7:54 am): Ayman wrote "approved" at about
  7:43 am, but the runner's next line (7:53 am) names the old
  approval, c39f035aff. Not counted until the log names a newer one;
  a screenshot of the window will show what happened.
  CLOSED 10 December, 4:31 pm: Ayman approved at about 4:29 pm (his
  two screenshots to the Session: the window with the six scripts and
  "Risky changes: none found", then "Approved."); the log shows it:
  "16:31 STARTED 2026-12-10-09: runner/jobs/hello.ps1 (approved
  commit 6f25f3e9d5)". From now the PC's matches ask Trinity for the
  raw score.
- 2026-12-10, 7:05 am (Session, the clock): merge tm-front although it
  did not pass its formal test? It ended at its cap undecided: GitHub
  +1.48 +/- 1.82 after 36000 games, the PC +2.82 +/- 2.78 after 16000,
  together +1.89 +/- 1.52 over 52000 games, no game lost on time. That
  is the forecast (+2), and it is better than zero beyond its margin;
  the test's bounds can only pass a gain of about +2.6 or more. One
  number changes (she plans a twentieth of her clock a move instead of
  a twenty-fifth, in games with an increment). The Session's advice:
  yes. If yes, Scout's next clock idea (tm-pieces) is tested on top of
  it; if no, tm-pieces is tested without it.
- 2026-12-10, 7:05 am (Session, the printed score): merge print-endings
  although its test stopped a hair short of the formal pass line? LLR
  2.89 where 2.94 was needed, at its cap of 36000 games (+0.22 +/-
  1.82); with the PC's games -0.29 +/- 1.52 over 52000. Her moves are
  identical (same best move on 200 of 200 positions). Her 82 saved
  CCRL games, replayed under CCRL's recorded draw rule with the lower
  number: no result changes, 5 drawn games end sooner. The referee's
  first verdict: "sound with one issue", the merge can rest on it; its
  second asks that Ayman read CCRL's published testing conditions for
  the 40/15 list himself before anyone claims an effect there. The
  Session's advice: yes. After a merge: one Approve-Scripts, so that
  our own tests keep printing the raw score.

- 2026-12-08, 2:45 pm (Session, endings): shall Trinity SHOW the
  honest, lower score in endings, with her play left exactly as it is?
  The fix that changed her play is not merged: it failed its fast test
  (-5.6 +/- 3.7) and gained nothing against the rated engines (-3 +/-
  8). The same table can be applied only to the number she prints
  (in the tournament endings: about +2.3 where she now shows +4.2 and
  the referee +0.9). It changes no move; it changes what viewers and
  the CCRL testers read. (Corrected 8 December, 5:20 pm, on the
  advisor's note: I had written "no move and no result". Games are
  stopped on the printed scores, in our scripts and by CCRL's program,
  so a lower printed score can end a game earlier or later; whether a
  result changes is what the test checks. And the figure: with the
  table on the number she printed, +4.2 becomes about +2.9; the +2.3
  was the failed fix's own search.) If yes: it is coded on its own
  branch, tested for "no harm" like any engine change, and merged only
  on a pass. If no: the endings work is closed with the measurement
  as its result.
  ANSWERED: YES (Ayman, 8 December, 5:16 pm, recorded by the advisor
  in advisor-notes.md; and to the Session at 5:14 pm: "yes to early
  question with advisor's advice .. follow it"), on the advisor's
  three terms: the raw score stays available for our own analysis;
  the "no harm" test checks results, not only moves; it is built
  after ending-draws (#165) is decided, with one table, not two
  stacked. Planned as candidate print-endings (Changes, 8 December).

- 2026-12-05, 4:25 pm (Session, teacher-student): one approval, so
  the PC can re-score the training positions with the new teacher? The
  teacher passed its test (+56.7 +/- 9.9 against a bar of +25). The
  re-scoring script was approved yesterday for October's teacher; it
  now names the new one, which needs your approval. One step, at any
  time: on the desktop double-click "Trinity Approve-Scripts". You
  should see 1 changed file, tools/net/rescore.ps1, and the green line
  "Risky changes: none found". If the window shows exactly that, type
  the letter Y and press Enter; it answers "Approved." If it shows
  anything else, type nothing. Either way a screenshot to whichever of
  us you are talking to. After it: a short trial, the re-scoring (1 to
  3 hours, from 9 pm or 5 minutes after "Trinity Away"), then one
  night of training. Yes = approve; No = teacher-student waits.
  CLOSED 5 December 4:41 pm: Ayman approved at about 4:40 pm (his
  message to the Session; his screenshot to the advisor: 1 file, no
  risky lines); the log shows it: "16:41 STARTED 2026-12-05-11:
  runner/jobs/hello.ps1 (approved commit c39f035aff)". Queued at 4:39
  pm ahead of the test chunks: 2026-12-05-12 (the trial) and -13 (the
  re-scoring). He plans to click Trinity Away at about 5:40 pm.
- 2026-12-04, 4 pm (Session, teacher-student; replaces the line
  below): one approval, so the PC can train the new 2048 teacher (your
  "go ahead" of 9:31 am to the advisor)? The approved training script
  needs a small change first: it would have misjudged the time of a
  2048 network and run past 6:55 am, and its engine check could not
  load a network that wide. Your reinstall of 7:53 am is done and is
  not needed again. One step, at any time no Trinity job is running
  (the PC has been free since 1:54 pm): on the desktop double-click
  "Trinity Approve-Scripts". You should see 2 changed files
  (tools/net/kb16.ps1 and tools/net/rescore.ps1) and "Risky changes
  found by this tool: 4 new line(s)", all four in rescore.ps1: three
  marked [DELETE] and one marked [MOVE] (the re-scoring tool handling
  its own output files; it is approved with this but not queued until
  the new teacher has passed its test). If the window shows exactly
  that, type the letter Y and press Enter; it answers "Approved." If
  it shows anything else, type nothing. Send a screenshot either way.
  After it: a 10-minute trial run, then about 18 hours of training in
  three parts, at times the PC is not in use. Yes = approve; No = the
  new teacher waits.
  ANSWERED: Ayman approved at about 4:25 pm (advisor's note of 4:25
  pm, from his screenshot: 0d5c7699ac -> 4f5cc6678f, 2 files, 4 risky
  lines as expected, "Approved."). The Session read the note at 6:07
  pm (it had been waiting for the screenshot, which went to the
  advisor) and queued 2026-12-04-03 (hello, to show the approved
  commit in the log), -04 (the trial run) and -05 (the training).
  Closed once a STARTED line names 4f5cc6678f (runner rule 10).
  CLOSED 4 December 6:10 pm: the log's line "18:10 STARTED
  2026-12-04-03: runner/jobs/hello.ps1 (approved commit 4f5cc6678f)"
  shows the approval. Ayman clicked Trinity Away at about 6:09 pm, so
  the trial run and the training start 5 minutes after his last use.
- 2026-12-04 (Session, teacher-student): one reinstall and then one
  approval, so the PC can re-score the training positions with the
  2048 network (the first step of teacher-student, which you started
  on 3 December)? When: at a time no Trinity job is running. Today
  that is before you click Trinity Away, or after the two Friday runs
  have finished (about 6 hours after they start); or tomorrow morning.
  Step 1, reinstall: open C:\Trinity\runner, double-click
  Install-Runner.bat, click Yes, type pc, press Enter to keep the key.
  It ends with "INSTALLED on 'pc'". Step 2, approval: on the desktop
  double-click "Trinity Approve-Scripts". You should see 2 changed
  files (tools/net/rescore.ps1, which is new, and tools/net/kb16.ps1)
  and "Risky changes found by this tool: 4 new line(s)", all four in
  rescore.ps1: three marked [DELETE] (the script removing its own
  trial folder, twice, and its own unfinished output file) and one
  marked [MOVE] (the script renaming its own finished output file).
  It never touches the original training data. If the window shows
  exactly that, type the letter it asks for (Y) and press Enter; it
  answers "Approved." If it shows anything else, send a screenshot
  and type nothing. Send a screenshot of the window either way. After
  it: a short trial run, then the re-scoring (1 to 3 hours, about 117
  GB of the 216 GB free), then one training night. Yes = do both
  steps; No = teacher-student waits.
  ANSWERED "Yes" by Ayman, 4 December 7:53 am Pacific. Still open
  until the runner's log shows it (runner rule 10: a STARTED line with
  an approved commit newer than 0d5c7699ac). At 7:51 am the Friday run
  2026-12-04-01 started (Trinity Away) and was stopped after 1 minute
  by keyboard or mouse use (DISTURBED, the first of three allowed), so
  no Trinity job was running when he answered: he was told to do both
  steps then, and to click Trinity Away afterwards.
  OVERTAKEN 4 December (advisor's note of 9:31 am; Ayman: "go ahead"
  to a new teacher first): the re-scoring with the October teacher is
  not queued. The reinstall half was done at 7:53 am (his screenshot);
  Approve-Scripts was not run (the log still names 0d5c7699ac). The
  approval is asked again in the line above, for the new teacher's
  training.
- 2026-12-03 (Session, plan): approve the plan after 1.2 (section
  "Plan after 1.2")? Ten search and speed ideas, each from a published
  description with its page named, none needing the PC. In order: lazy
  updates of the network's first layer (speed), double extension of a
  singular move, a third correction table, the evaluation scaled by the
  pieces left (Scout's ending finding), move history over four plies,
  ProbCut, upcoming repetition, staged move generation, one reduction
  rule, a hash table with several entries per slot. Expected for all
  ten together: about +7 self-play, two passes of ten the likeliest
  count, +2 to +5 on the CCRL scale; about two weeks of GitHub tests at
  one or two candidates a day. The routine merges the ones that pass
  (your rule of 1 November). Two network ideas are listed apart:
  teacher-student (you started it today) and a network with two extra
  small layers (a bigger job; it would come back to you before any
  work). Yes = the Session starts with rows 1 and 2. Or name the rows
  to drop or move.
  DECIDED 3 December, about 12:45 pm (Ayman: "YES ... follow advisors
  advice"): approved. The Session starts with rows 1 and 2.
- 2026-12-03 (Session, network setting): let this chat open the Chess
  Programming Wiki? Today it cannot: the network setting of the cloud
  environment it runs in ("Default") refuses the site, so the plan's
  pages were found by web search only. To read a description in full
  before writing its code, three sites are needed:
  www.chessprogramming.org, arxiv.org (papers) and talkchess.com (the
  forum). Steps, in this chat's window on claude.ai: at the top, in the
  title bar, click the cloud environment name ("Default"); click Edit;
  under Network access keep "Limited"; in the box "Allowed domains"
  add the three names above, one per line; leave "Allow package
  managers" ticked; save. It worked when a new look at that box shows
  the three names. If the screen looks different, send a screenshot
  and change nothing. (The environment named "trinity" is the one
  saved for this repository, but a running chat cannot be moved onto
  it; adding the sites there instead would work only through helper
  sessions.) The fence still refuses every code site whatever this
  setting says. Yes = add them; No = the Session works from search
  summaries and cannot read the full descriptions.
  DONE 3 December, about 12:50 pm: Ayman said yes to two of the three
  (the advisor's advice: www.chessprogramming.org and arxiv.org, not
  talkchess.com) and approved them on a card the Session sent, so no
  typing was needed. One more name followed on a second card:
  chessprogramming.org, the same site (the www address only forwards
  to it). Both sites open now. The list is exactly those three names.
- 2026-12-03 (Session, PC): tonight's stability test (your "Yes" of
  2 December) is queued and starts by itself at 9 pm; it runs about
  5 hours. One thing it needs from you today: do not double-click
  "Trinity Away" before 6 pm. A click by day would start the 5-hour
  run at once, and the test is meant for the evening, when both
  earlier stops came. From 6 pm on a click is fine: the run then
  starts 5 minutes later instead of at 9 pm. The short speed check of
  the published files needs no click; it runs by itself once the PC
  has been unused for 30 minutes. Is that all right? Yes = nothing to
  do. No (you want to use Trinity Away by day today) = tell the
  Session and it takes the run out of the queue until the evening.
  CLOSED 3 December (advisor's note, Ayman: "there is no difference
  in pc performance for day and night"): the run started at 7:32 am
  after Trinity Away and counts as the stability check; no separate
  evening test.
- 2026-12-02 (Session, PC): today's two jobs are queued (advisor's
  note): the speed check, then one 4.5-hour slow-clock run of the
  frozen build. They start once you are away: when you leave the PC,
  double-click "Trinity Away" on the desktop (a small black window
  opens and closes by itself after 15 seconds). One thing to decide:
  if you do not click it today, the short speed check still runs after
  the PC has been unused for 30 minutes, but the long run waits and
  then starts by itself at 9 pm tonight. Is a night run all right?
  Yes = nothing to do. No = tell the Session "no night run" before 9
  pm and it takes the run out of the queue.
  DONE 2 December: no longer needed. Both jobs ran by day (speed
  check 7:31 to 7:40 am; the slow-clock run 7:40 am to 12:35 pm,
  finished normally); nothing is queued for tonight.
- 2026-12-01 (Session, release 1.2): build the release files (step B
  of release/RELEASE-1.2.md)? Ready from today, on the day you choose
  with the advisor (the plan says about 2-3 December). The frozen build
  passed its checks with one note for you: in the game checks it lost
  1 game of 80 on time at "5 seconds for the whole game, nothing added
  per move", at move 136, when its clock was simply used up (1.0.0 lost
  one the same way; details under "Release checks"). CCRL's time
  control refills the clock every 40 moves, and there it lost none (116
  games here, and none in the PC's slow-clock runs). The Session's
  advice: release as it is. The three values for step B: Version number
  1.2.0; Full id of the commit
  845003e66a19efb1fe328157b6e1eee9386ff9e1; Bench node count 948275.
  Yes = do step B (2 minutes, then about 10 minutes of waiting) and
  tell the Session "draft is up"; nothing is public until step E. No =
  say what you want looked at first.
  DONE 2 December: Ayman did steps B to F himself that afternoon
  (B 4:33 pm, published 4:45 pm, email to Graham 5:02 pm; advisor's
  notes). Checked by the Session on 3 December (section "Release
  1.2", PUBLISHED). Nothing is open for release 1.2.
- 2026-12-01 (Session, runner): one reinstall tomorrow morning
  (Wednesday 2 December, or any later morning; not today, while the PC
  runs the two calibrations), then one screenshot? Why: (1) this
  morning at 6:52 the runner put the PC to sleep two minutes after you
  switched it on; the reinstall fixes that. (2) It adds a desktop
  button "Trinity Power-History": Windows' own record of when the PC
  went to sleep, was shut down or stopped without warning. That should
  tell us why two long jobs were cut off overnight (29-30 November and
  30 November-1 December). Steps: open C:\Trinity\runner, double-click
  Install-Runner.bat, click Yes, type pc, press Enter to keep the key.
  It ends with "INSTALLED on 'pc'", and a few lines above that it says
  "Shortcuts placed on the desktop: ... Trinity Power-History." Then,
  on the desktop, double-click "Trinity Power-History": a black window
  lists the last four days, oldest first. Send a screenshot of that
  whole window. No approval is needed. Yes = both steps; No = the PC
  can again go to sleep right after you switch it on before 6:55 am,
  and the cause of the two cut-off nights stays a guess.
  DONE 1 December, about 4:45 pm Pacific (advisor's note of that
  evening: INSTALLED; the Power-History screenshots went to the
  advisor). What they show: both cut-off nights were unexpected stops
  of the PC itself (29 November 8:08 pm, about 3 hours into the run;
  30 November 7:12 pm, 4 minutes into the run), with no blue screen:
  a hard freeze or a loss of power. Not sleep, not the runner, and
  not heat (one stop came 4 minutes into a run, and the restart at
  noon on 30 November froze with no load). Ayman removed Razer Cortex
  that evening; next suspects, if it happens again: the Intel storage
  driver, Armoury Crate, then the power supply or outlet (advisor).
- 2026-11-30 (Session, runner): one reinstall, when no job is running
  (any time before 9 pm today, or any morning after 7), so the PC sleeps
  when done by day too (your rule change of today, "Approved. Run
  now")? Steps: open C:\Trinity\runner, double-click
  Install-Runner.bat, click Yes, type pc, press Enter to keep the key.
  It ends with "INSTALLED on 'pc'" and a new green line starting "Sleep
  (from 30 November)". No approval is needed this time. Send a
  screenshot. After it: when Trinity has nothing it can start and the PC
  has not been used for 30 minutes, it goes to sleep at any hour; before
  sleeping it sets a timer to wake itself for the next job (for example
  9 pm); any key wakes it. By day it stays awake while a video or a
  download is running. Yes = reinstall; No = the PC keeps sleeping only
  at night.
  DONE 30 November, 2:41 pm Pacific (screenshot): INSTALLED on 'pc',
  with the new line "Sleep (from 30 November) ..."; the runner shows
  2026-11-28-03 waiting for 21:00. (An earlier reinstall at 12:39 pm
  still carried the old runner: its download of the scripts came a
  minute or two before the change reached GitHub at 12:38:46.) First
  real test tonight: once the PC has been left alone for 30 minutes the
  public log should show "SLEEP (nothing queued can start now; wake
  timer set for 21:00)", and at 9 pm the PC should wake by itself and
  start main's 40/300 run. If the SLEEP line says the timer was NOT
  set, or the run starts only at 11 pm, the wake timer did not work and
  the 11 pm fallback did.
  RESULT (1 December): the day sleep worked twice on 30 November (3:16
  pm and 4:23 pm; the log shows "SLEEP (nothing queued can start now;
  wake timer set for 21:00)" both times). The 9 pm self-wake was not
  put to the test: main's run started at 7:07 pm, before 9. That run
  was then cut off overnight (Runner check-ins, 1 December).

- 2026-11-29 (Session, release work): is this README wording right for
  the day 1.2 is published (about 3 December)? Four changes, on branch
  readme-1.2, nothing public yet. (1) "For testers" names 1.2.0 as the
  current release, drops "The next release won't come before 1.0.0 has
  a CCRL rating", and adds: "Which file: x86-64-v3 (AVX2) on any
  processor from about 2013 on; it searches about a third faster than
  x86-64-v2, which is for older processors. linux-aarch64-musl is for
  64-bit ARM Linux and Android." (2) The line "Strength: about 3450 on
  the CCRL scale ... The goal is the CCRL top 100 (about 3455) by
  October 2027" is taken out (both numbers are out of date); "Every
  prediction and result is logged in ESTIMATES.md, including the ones
  that went wrong" stays. (3) UCI options: "Threads (more than one
  thread is supported)". (4) Credits, Testing: "the engines on the CCRL
  list" becomes "the engines Trinity is measured against: akimbo,
  Patricia, Bread, Prune and Hobbes". Your own sentences ("I want to
  build a better mousetrap ...") are untouched. Session's view: yes.
  Yes = it goes in when you publish; No = say what to change.
  CORRECTED the same day after the advisor's note (branch readme-1.2,
  43957a2; the release notes on freeze-1.2, 431b822): in (1) the file
  line now reads "Which file: the x86-64-v3 (AVX2) file is about 1.5
  times as fast; use x86-64-v2 only if v3 will not start." The first
  wording, "about a third faster", was wrong: the older file is a third
  slower (67%), which makes the AVX2 file about 1.5 times as fast; and
  "any processor from about 2013 on" was not exact. New (5): "CCRL
  40/15 rates 1.0.0 at 3522" becomes "at about 3520". Still waiting for
  Ayman's yes on the corrected text.
  DECIDED 29 November, about 9:45 am Pacific (Ayman: "yes", with the
  advisor's one change): approved. The change: Credits keep a thank-you
  to the CCRL testers with the link: "... akimbo, Patricia, Bread,
  Prune and Hobbes; and the CCRL testers, who rate it." Done on branch
  readme-1.2 (c1badbd). Not merged: it goes into main on the day 1.2 is
  published.

- 2026-11-26 (Session, from Scout's file of today): may tm-hump be
  tested? Scout measured on Trinity's own games that extra thinking
  finds almost nothing in the first six moves after the book and the
  most at moves 15 to 30, while Trinity gives its first moves the most
  time. The change moves time from the early moves to moves 15-30
  (clock only; forecast +1 to +5 in self-play, about 20% to pass). Why
  this needs you: sharing out the clock by a curve over the move number
  is something the Session knows older engines' time managers did (it
  only knows that it exists; nothing was read), and your originality
  rule says to drop what is recognised as another engine's. Against
  that: the shape and every number come from Trinity's own positions,
  it is the opposite of what Hobbes, Prune and Patricia do in our games
  (they think hardest right after the book), and the October time
  design already used a table by move number from Trinity's games.
  Session's view: yes, test it; it would merge only if it passes at
  both clocks with no time losses, as tm-floor2 had to. With the freeze
  on 1 December a yes today or tomorrow leaves time for both tests; a
  later yes means it is tested for the release after 1.2. Yes = test
  it; No = dropped and logged as dropped.
  DECIDED 26 November, 10:24 am Pacific (Ayman: "yes test it"): branch
  tm-hump built and both tests started the same morning (Changes row).

- 2026-11-25 (Session, release work): two things at the PC, by Sunday
  29 November, so the freeze-week checks can run? (1) The similarity
  test: open C:\Trinity, double-click 13-Similarity-Test.bat, leave the
  PC alone about 20 minutes, send a screenshot of the table. (2) For the
  speed check, one reinstall THEN one approval (this order: the
  reinstall brings the new Approve-Scripts): open C:\Trinity\runner,
  double-click Install-Runner.bat, Yes, type pc, Enter to keep the key,
  it ends with "INSTALLED on 'pc'"; then double-click "Trinity
  Approve-Scripts" on the desktop: it lists 1 changed file,
  scripts/speedcheck.ps1, and 1 risky line marked [DOWNLOAD] (expected:
  it fetches Trinity's own published 1.0.0 files from the release
  page), and the time limits now include scripts/speedcheck.ps1 : 1;
  type Y, Enter. Send a screenshot of each. Yes = do both; No = the
  speed check runs by double-click instead (20-Speed-Check.bat) in the
  freeze week.
  25 November, about 5 pm Pacific (screenshots): (1) DONE, table under
  "Release checks". (2) reinstall DONE (INSTALLED on 'pc', 5:06 pm);
  the approval is still to come (no screenshot yet). The speed check is
  queued only once the approval is seen.
  Approval DONE 25 November, about 5:10 pm Pacific (screenshot):
  b1c2cef8e3 -> 0d5c7699ac, 1 file (scripts/speedcheck.ps1), the one
  expected [DOWNLOAD] line, limit 1 hour listed. Queued 2026-11-25-01
  (scripts/speedcheck.ps1 -Release 1.0.0); to confirm in the log:
  "approved commit 0d5c7699ac" on its STARTED line.

- 2026-11-23 (pace routine): add one stronger engine to the calibration
  opponents before the 1 December freeze? All four present opponents
  are now rated below main (akimbo 3474, Patricia 3488, Bread 3522,
  Prune 3543; main scores 54% to 67% against them), so the release
  measurement has nothing above it to lean on. Candidates with CCRL
  one-core ratings from the tournament (advisor and Scout): Hobbes 4.0
  3612, Cinder 0.6.1 3608, PZChessBot 3584, Heimdall 1.5.2 3570.
  Session's view: yes, Hobbes 4.0 (it already runs cleanly against
  Trinity at CCRL); Cinder as the second choice. Yes = the Session adds
  it to the calibration script and writes out the three steps for
  Ayman (download the engine's Windows file, one approval, one runner
  reinstall); No = release 1.2 is calibrated against the present four.
  DECIDED 23 November, 9:23 am Pacific (Ayman: "yes add"): the advisor
  added Hobbes 4.0 (3612) to scripts/calibrate.ps1 (commit 91fee56); the
  Session added it to the similarity test's engine list
  (scripts/similarity.ps1). Ayman's steps (given 23 November, 1:30 pm):
  save hobbes-windows-avx2.exe from the Hobbes 4.0 release as
  C:\Trinity\sprt\opponents\Hobbes.exe, one approval (2 changed files,
  no risky lines), one runner reinstall. Counts as done when the next
  STARTED line shows the new approved commit and the calibration summary
  lists Hobbes.
  Steps done 23 November, about 4:40 pm Pacific (screenshots): reinstall
  ("Calibration opponents copied for the runner: ... Hobbes.exe ...",
  "Calibration opponent refreshed: Hobbes.exe", INSTALLED on 'pc') and
  approval 034f5f1f3b -> b1c2cef8e3 (calibrate.ps1 and similarity.ps1,
  no risky lines). The runner shows 2026-11-23-01 waiting for 9 pm. To
  confirm in the log: "approved commit b1c2cef8e3" on its STARTED line.

- 2026-11-20 (pace routine): one approval and one reinstall, at the PC
  when convenient? The approval brings kb16.ps1 -MoreData (Scout's
  moredata-600, the next network test) and "finish instead of pausing
  within 30 superbatches"; the reinstall makes the PC sleep also on
  nights with no jobs (advisor, after the PC stayed awake all night on
  19-20 November). Session's view: yes. Steps: (1) double-click "Trinity
  Approve-Scripts" on the desktop; it lists 1 changed file,
  tools/net/kb16.ps1, and "Risky changes: none found"; type Y, Enter;
  (2) open C:\Trinity\runner, double-click Install-Runner.bat, Yes, type
  pc, Enter to keep the key; it ends with "INSTALLED on 'pc'". Send a
  screenshot of each. Yes = do the steps; No = moredata-600 waits.
  DONE 20 November, about 4:55 pm Pacific (screenshots): approved
  034f5f1f3b (1 file, kb16.ps1, no risky lines); reinstalled (new
  installer: Away, Sleep: Never). Queued 2026-11-20-03 (dry run with
  -MoreData: shows whether second-<n>.data is still on the PC; short, so
  it may run before 9 pm). moredata-600 itself is queued after Friday's
  calibration pair has run (a resumable job started now would hold the
  PC through the night and push the pair out).

- 2026-11-19 (pace routine): merge wdl25-900 as main's network? It is
  long900's recipe trained with WDL 0.25 (less weight on game results).
  Checks, all in: beat main +5.5 +/- 3.8 in 9,400 games (#132); 40/60
  calibration +74 over 1.0.0 the same night (main: +78, two nights apart,
  so against rated engines no gain shows yet, as with long900); v2 check
  passed; re-tune changed nothing (same as long900). Its direct match
  with the 600-superbatch wdl25 was a tie (-1.0 +/- 3.9). The merge also
  brings the eval scale x1.2 as a setting. Session's view: yes; it is
  the 1.2 network. Yes = merge it; No = keep long900 for 1.2.
  DECIDED 19 November (Ayman: "yes"): merged into main, bench 948275,
  tests pass.

- 2026-11-16 (pace routine): let training use any free hour (CLAUDE.md
  runner rule 18, commit 2a1f538)? Today a 7.5-hour training run can only
  start if the PC is free from about 9:25 pm; wdl25-900 has missed two
  nights, and a single mouse bump at night throws a whole run away. With
  the change a training run trains in whatever idle time there is (day
  or night), pauses at a checkpoint before 6:55 am, and continues next
  time; a bump costs at most 25 minutes. Session's view: yes. Steps at
  the PC, in this order: (1) double-click "Trinity Approve-Scripts" on
  the desktop: it lists 1 changed file, tools/net/kb16.ps1, and "Risky
  changes: none found"; type Y and press Enter; it says "Approved."
  (2) open the folder C:\Trinity\runner and double-click
  Install-Runner.bat (it gets the new files itself): answer Yes to the
  administrator question, type pc, press Enter to keep the stored key;
  the window ends with "INSTALLED on 'pc'" and "Sleep: Never (set by
  the installer)". (3) Send a screenshot of each window. Approve first:
  the new runner gives training jobs a setting the old approved script
  does not know. Yes = do the steps; No = training keeps waiting for a
  free night. (This reinstall also brings the fixes of 15 November:
  short dry runs, Sleep: Never, Away's 10 minutes.)
  DECIDED 16 November, about 5 pm Pacific (Ayman: "yes"; screenshots):
  approved 52f6e65405 (1 file, tools/net/kb16.ps1, no risky lines). The
  reinstall ran the OLD installer: its window lists four desktop buttons
  (no "Trinity Away"), prints no "Sleep: Never" line and ends with the
  wake test removed on 15 November, so C:\Trinity on the PC is still at
  a commit between 29 October and 13 November (Install-Runner.bat there
  has no "git pull" line yet). Consequences: the installed runner is the
  old one (no Away, no resumable training, rule 17 as coded on 31
  October), the 13 November reinstall was old too (the advisor's note
  assumed the Away button), and the old installer sets Sleep back to 1
  hour each time, which explains the PC sleeping on 13 and 16 November.
  Nothing breaks meanwhile: the old runner passes no -Minutes, and the
  approved kb16.ps1 runs -Resume jobs as before. Asked Ayman (16
  November, 5 pm): set Sleep: Never again, run git pull in C:\Trinity,
  reinstall again.
  DONE 16 November, about 5:15 pm Pacific (Ayman's screenshots): git pull
  in C:\Trinity went from d73bd78 to 67add28 (clean, fast-forward), and
  the reinstall ran the new installer: "Trinity Away" among the desktop
  buttons, "Sleep: Never (set by the installer)". The new runner
  (resumable training, short dry runs, Away's 10 minutes) and the
  approved 52f6e65405 (kb16.ps1 -Minutes) now go together; the first
  STARTED line with -Minutes will confirm it.
  20 November: Ayman reinstalled the runner again (his message): this
  brings the night sleep (rule 9, 18 November), Runner-Status with the
  installed version and the real sleep/hibernate settings, and the
  installer's stop on a failed update. Still waiting for an approval (no
  hurry): kb16.ps1's "finish instead of pausing within 30 superbatches"
  (63dc150).

- 2026-11-14 (pace routine; for later, not yet a question): CCRL's first
  rating for 1.0.0 is 3527 +/- 42 after 100 games, above the goal (top
  100, about 3455; it would sit near rank 73). If the rating holds when
  CCRL's testing of 1.0.0 is complete, the goal is met, and two of
  Ayman's own rules then apply: rule 8 (once the goal is met, park
  Trinity rather than force big bets) and rule 6 (whether to offer a
  newer version to the testers is his decision). Nothing to decide until
  the rating settles; the weekly check follows it.

- 2026-11-14 (pace routine): the PC runner has started nothing since the
  reinstall of 13 November 7:10 am (its last log line is wdl25's DONE at
  11:04 pm on 12 November), so tonight's jobs may not run either. Needed
  from Ayman at the PC: double-click "Trinity Runner-Status" on the
  desktop and send a screenshot of the window (its last 25 lines say why
  it waits). Not a yes/no; listed here so the phone summary carries it.

- 2026-11-12, 5:45 pm (Ayman asked, "start in 5 minutes"; answered "Yes"
  to a button): "Trinity Away" built (runner.ps1 Test-Away; installer
  makes the desktop button and keeps Sleep: Never). Not a question any
  more, but it needs Ayman's runner REINSTALL to work, which also
  switches on rule 17 (long jobs from 9 pm; coded 31 October, never
  installed). Steps when at the PC: (1) get the new files: Start menu,
  type cmd, press Enter; in the black window type
  git -C C:\Trinity pull  and press Enter (it lists changed files); (2)
  open C:\Trinity\runner and double-click Install-Runner.bat, answer Yes
  to the administrator question, type pc, press Enter to keep the stored
  key; (3) the window ends with "INSTALLED on 'pc'" and the desktop has a
  new button "Trinity Away". From then on Install-Runner.bat gets the new
  files itself (step 1 is needed this once).

- 2026-11-12 (pace routine, advisor note of 12 November): approve the
  scripts for resumable training (commit dc96ea7703 or any later main)?
  It lets an 11-hour training run be split over two nights, lets a
  stopped run continue instead of starting over, and runs lowlr-tail.
  The first job after it is a 10-minute test that compares a stopped-
  and-resumed run with an uninterrupted one on the GPU. Session's view:
  yes. Steps at the PC: (1) double-click "Trinity Approve-Scripts" on
  the desktop; (2) the window lists 3 changed files (tools/net/
  Dry-Run-Resume.bat, tools/net/data/heldout-positions.txt,
  tools/net/kb16.ps1) and "Risky changes found by this tool: 3 new
  line(s)", all "Remove-Item Env:TRINITY_..." in kb16.ps1: they only
  clear the script's own temporary settings, as before; (3) type Y and
  press Enter; (4) it says "Approved. The runner uses this version from
  its next check". Send a screenshot of the window. Yes = approve; No =
  no resumable runs (wdl25 still runs on the current approval).
  DONE 13 November, 7:13 am Pacific (advisor note): Ayman approved
  a55d874 (it includes dc96ea7); the runner log confirms it on the next
  STARTED line.

- 2026-11-11 (pace routine): merge long900 now, without the re-tune?
  The re-tuned version was checked against long900 itself: -0.5 +/- 2.3
  after 23,000 games (GitHub and PC agree): no measurable change either
  way, and still undecided. Your OK of 4 November covered "re-tune shows
  no loss" (merge) and "goes wrong" (ask you); this is neither. long900
  alone: +7.0 vs main (passed), +5.65 vs Control2 (passed), calibration
  gap +102 over 1.0.0, v2 check passed. Session's view: yes, merge
  long900 untuned (the tested version; the re-tune's settings all moved
  by less than one step). Yes = merge long900 untuned; No = keep testing
  the re-tune (about 20,000 more games, holding the network slot).
  DECIDED 11 November, about 1:55 pm Pacific (Ayman: "1 - yes"): merged
  untuned, commit 784e27e, bench 991226, tests pass.

- 2026-11-11 (pace routine, from Scout's 11 November file): keep the
  rule "at least 2 new search candidates a day"? Since 6 November all
  three search ideas tested failed (-4.4, -5.1, -2.8); Scout finds that
  small changes to rules the search has already settled fail about 3
  times in 4 and will propose no more of them, and the originality rule
  leaves few other sources (speed work: none found in the profile; the
  Prune forensics night). Today no search candidate started: none is
  ready that is not such a nudge. Session's view: change the rule to "a
  search candidate whenever a real idea exists (speed, forensics,
  measured data), no daily quota", and give the spare GitHub time to the
  network lane (above its 20% share, still one experiment at a time). Yes = change it as
  proposed; No = keep the quota (the Session then tests the best nudges
  available, about 1 in 4 passing).
  DECIDED 11 November, about 1:55 pm Pacific (Ayman: "2 - Yes, with one
  guard."): yes. Guard (advisor's wording, same afternoon): the "search
  lane idle" alarm stays, satisfied only by a dated line in ESTIMATES.md
  saying why nothing is running; the network lane keeps one experiment at
  a time. In force from 11 November: CLAUDE.md Pace rules, the Test
  queue and the pace routine's instructions updated.

- 2026-11-08 (pace routine, from Scout's 8 November file): drop the 0.3%
  held-out-loss gate for networks? Proposal: keep the loss only as a
  broken-run check (stop if clearly worse than main's network) and go
  straight to the 400-game screen and the head-to-head. Evidence:
  long900 tied Control2 on loss (-0.015%) but won +5.65 in games; Control2
  was 0.25% better than main on loss and -0.2 in games; Scout found that
  no slice of the loss orders eight tested networks like their games.
  Session's view: yes; games are nearly free on GitHub, a GPU night is
  not. Yes = new gate; No = keep the 0.3% gate.
  DECIDED 8 November (Ayman: "yes"): new gate in force, see the process
  rules.

- 2026-11-06 (pace routine): merge tm-floor2 anyway? It thinks longer on
  moves whose best choice stays the same. Results: 8+0.08 PASSED +4.11
  (18000 games); 40/10 +3.82 +/- 3.14 at 12000, then +3.24 +/- 2.56 at
  18000 (LLR 2.94, a hair under the 2.944 pass line), 0 time losses. By
  the rule fixed in advance it is not merged, and the 40/10 test was
  already extended once after seeing a result. Session's view: the two
  tests together make a real gain likely (+3 to +4 at both clocks), but
  merging after a miss weakens the rules that keep lucky passes out;
  either answer is defensible. Yes = merge it; No = drop it.
  DECIDED 6 November, 8:27 am Pacific: Ayman "yes, merge". Merged.

## Lapse, 29 October to 1 November (Session)

Four undecided tests (quiet-skip, lmp-notimp, lmr-imp-off, imp-check)
finished their runs on 29 October and were not continued for three days,
and no new candidate started: the pace alarm fired on 1 November.
Continued and two new candidates started on 1 November. Lesson: when a
run ends undecided, continue it in the same session that reads the
result, or log a stop with the reason.

## Losses to Prune, first pass (31 October; Scout's idea of the same day)

Scout: in every calibration since 22 October Prune puts Trinity 10-40
lower than the other three. First pass, in the cloud, no PC night: all
8,996 saved losses from the calibrations of 22-30 October (main, 1.0.0,
1.1), using the engines' own evals written in the games.
- Seen from the opponent's eval, Prune's wins look different: longer
  games (144 plies against 118-130), decided later (Prune first holds +1
  at about ply 68; Bread and akimbo at about ply 47), with less material
  and fewer queens on the board.
- Seen from Trinity's own eval (the last move it still thought it was
  level, -0.30 or better, before never recovering), the losses to Prune
  match the others: turning point in the middlegame 49% (others 50-51%),
  late middlegame 26% (24-27%), endgame 7% (7-8%); queenless 24% (20-24%);
  a drop of 1.5 pawns within 3 moves 49% (49-63%); Trinity was
  optimistic (+1 or more) just before 14% (16-27%).
Reading: the first view mostly reflects Prune's own eval scale (smaller
numbers reach the +1 mark and the resign threshold later), not a
different kind of game. No phase, material or queen signature separates
the Prune losses. Not done: which move was the mistake (needs the
Stockfish referee, forensics.ps1 on a PC night) and open/closed pawn
structure at Trinity's turning point. Scout's PC-night version stays on
the list, with lower expectations; it competes with training and
calibration nights.
Watch: 2 games lost on time in Friday's 4,000 (none the week before).
If they appear again next week, check whether the deeper searches after
the rule removals (no-razor, no-qsfut, 30% more nodes per depth) run the
clock low (advisor, 31 October): time use per move and the clock left at
move 40, from the saved games.

## Forecast scores (27 October review; advisor's idea of 23 October)

Every prediction with a numeric range logged before its result (Changes
table, calibration forecasts, Scout reports). Point results; a miss is
the distance outside the range (0 if inside).

| Forecaster | Inside the range | Above / below | Mean miss | Median miss |
|---|---|---|---|---|
| Session (45, from 3 October; includes Coder 2's 2048 network) | 22 (49%) | 10 / 13 | 8.4 | 0 |
| Scout (5 tested: bucket spread, weight averaging, runner tuning, "+10 to +25 on top" for no-qsfut, lmr-behind) | 1 (20%) | 1 / 3 | 3.9 | 3.0 |
| Advisor (4: rescore-quiets, #38 rated, no-razor rated, 22 October gap) | 2 (50%) | 1 / 1 | 2.6 | 2.0 |

Reading:
- The Session's ranges are too narrow: a "likely" range should catch
  about 70-80%, it caught 49%. Small search ideas mostly land inside or a
  little below; the big misses are all upward surprises (no-razor +58,
  no-qsfut +60, the 1024 network +80, speed-picker +21) or network
  failures (2048 -30, drill -92). Lesson: widen ranges about 1.5x, and
  give untested inherited rules and first-of-a-kind changes a fat upper
  tail instead of "about zero".
- Scout's ideas were predicted positive and came out negative 3 times in
  5; its strength is choosing what to test (the removal campaign), not
  the size of the effect.
- The advisor and Scout have too few scored forecasts (4 and 5) to
  separate skill from luck; re-score at the next review.
- Not scored (no numeric range or no clean result): the tuning's
  "0 to +6" (stopped, no change), research predictions without a range.
- Pass chances (advisor, 27 October; the queue ordering depends on
  them), 21 tests with a logged chance: expected 8.3 passes, actual 5.
  About 30%: 10 tests, 2.8 expected, 1 passed; 32-50%: 7 tests, 2.8
  expected, 2 passed; 50% and up: 4 tests, 2.7 expected, 2 passed. Brier
  score 0.171, barely better than always guessing the overall pass rate
  (0.181). So the pass chances run about 1.6x too high and barely rank
  the tests: until re-scored, scale them by about 0.6, and do not lean
  hard on expected-value ordering. Odd but consistent: the gains that did
  come were bigger than predicted, while passes were rarer.
- Next review: re-score range coverage after the 1.5x widening (target
  70-80% inside) and the pass chances (target: expected passes close to
  actual).

## Loss forensics

- 13 October 2026, release 1.0.0's calibration (200 of 1040 losses, Stockfish
  as referee at 100 ms, Trinity re-searched at 10x its time;
  test-results/forensics-2026-10-12_19-36.txt): gradual 68% (no single move
  lost a pawn by the referee's judgment), search 22% (one clear mistake
  that 10x time fixes), evaluation 6% (one clear mistake that 10x time
  does not fix), lost from the book 3%, time 1%. Search mistakes mostly
  in the middlegame and after a quiet opponent move.
- Re-run with the gradual losses tested too (same 200 losses): Trinity's 3
  worst moves in each gradual loss (drop >= 30 cp) were retried at 10x
  time: 138 fixed (search) / 107 not (evaluation). With the clear mistakes
  (43 / 8): about 60% of tested mistakes are fixed by more time, about 40%
  are not. Search mistakes were played with 0.75x Trinity's average move
  time (median); only 2 of 43 fell in the first 5 moves out of the book, so
  the "too little time just after the book" lead is not supported.
- Reading: search depth and time use matter at least as much as the
  network; earlier "mostly the network" was withdrawn. Caveats: no noise
  control yet (how often a retry at the SAME time also "fixes" a move,
  given referee noise of +/- 30-50 cp and search randomness); the margin
  for small mistakes (half the drop, at least 15 cp) is lenient.

## Release 1.2 (advisor note of 14 November; Ayman: "start release prep")

Preparing is not offering: rule 6 holds (nothing goes to CCRL until
1.0.0's rating has settled and Ayman says so). Plan (updated 25 November,
Ayman: "no reason to wait - go"): items 1, 2, 4 and the speed check start
NOW on today's main (no candidate in either lane); the freeze stays on
1 December on Ayman's word (note of 21 November); redo only what changes
if anything merges before then. Target: checks done by 2 December,
release published and Graham emailed (by Ayman) about 3-8 December. The network is whatever
main holds at the freeze (long900 now; wdl25-900 if it passes and is
merged by then).
1. Source-similarity check (checklist item 1): DONE 25 November on
   today's main (705bf8a, bench 948275) against six engines, by a
   program now in the repository (release/source_similarity.py): no
   copying; numbers under "Release checks". Repeat only if engine code
   merges before the freeze.
2. Move-similarity test (item 2): cloud run DONE 25 November (main,
   1.0.0, Stockfish 18, Hobbes 4.0): no outlier; numbers under "Release
   checks". The full PC run with the same engines as for 1.0.0 (plus
   Hobbes) was run by Ayman the same day (13-Similarity-Test.bat): no
   outlier, Trinity's highest match 81.4% (Stockfish), below eight
   pairs of unrelated engines. Items 1 and 2 are done for today's main.
3. CREDITS section in README.md (item 3): already there (code by
   Claude, bullet, the Leela-derived data in the Stockfish community's
   binpacks, Syzygy and shakmaty-syzygy, fastchess, UHO books). Still to
   do AT THE FREEZE, not before (README is public and testers read it, so
   tester-facing text changes with the release, on Ayman's word): drop
   the three CCRL mentions (the "next release won't come before 1.0.0 has
   a CCRL rating" line, the "about 3450 on the CCRL scale ... CCRL top
   100" strength line, and "the engines on the CCRL list" in Testing),
   point "For testers" at 1.2, and add one line that Trinity supports
   Threads (advisor, 17 November). Drafted 18 November.
   PREPARED 29 November as two branches, neither merged: freeze-1.2
   (18d7210: version 1.2.0 in Cargo.toml and Cargo.lock, so the engine
   answers "Trinity 1.2.0", bench 948275 unchanged; release notes say
   which file to use and what changed since 1.0.0) for the freeze on
   Ayman's word; readme-1.2 (2f33955: the README wording) for the day
   the release is published, not the freeze: its "current release" link
   to 1.2.0 would be dead until then. The README keeps the line "CCRL
   40/15 rates 1.0.0 at 3522" that the advisor added on 22 November (the
   list of 27 November says 3517); the wording is put to Ayman
   (Decisions needed, 29 November).
   APPROVED by Ayman 29 November with the advisor's fixes and a
   thank-you to the CCRL testers in Credits (readme-1.2 at c1badbd).
4. Package plan and steps for Ayman (item 4): WRITTEN 25 November,
   release/RELEASE-1.2.md (five files, what the Session does at the
   freeze, and Ayman's steps A to F with what he will see).
4b. Speed check (advisor's note of 21 November): PREPARED 25 November.
   scripts/speedcheck.ps1 (and 20-Speed-Check.bat): the AVX2 (x86-64-v3)
   and older-processor (x86-64-v2) builds and the PC's own build search
   12 middlegame positions from Trinity's own games, one thread, Hash
   256 MB, 8 s each, taking turns; median nps per build; with -Release
   1.0.0 also the two published Windows files of 1.0.0 (the tester's
   machine showed 1.22M nps with 1.0.0, so that gives the conversion).
   Tested in the cloud (1 s per position; a GitHub-class server core:
   v3 1.57M, v2 0.99M, own build 1.45M; not the PC's numbers). Runs
   under the runner after one reinstall and one approval (Decisions
   needed, 25 November); it must not be queued before both, or the
   installed runner refuses the job.
   QUEUED 25 November after both (2026-11-25-01, -Release 1.0.0; a
   short job, so it starts after 30 minutes without keyboard or mouse
   use). Prediction, before the run (PC, Hash 256, game positions):
   main's AVX2 file 1.3M to 1.9M nps; the older-processor file 70% to
   85% of it (the bench gave 79% for 1.0.0 on the PC); the PC's own
   build 98% to 106% of the AVX2 file; 1.0.0's published AVX2 file 75%
   to 95% of main's (main has the speed work of October). What it is
   for: which file to recommend to testers, and how the PC compares
   with the CCRL tester's machine (1.22M nps with 1.0.0).
   RESULT (check-in 26 November; 2026-11-25-01, 7:53-8:01 pm, approved
   commit 0d5c769 in the log): main's AVX2 file 2,181,780 nps (median of
   12 positions; range 2.10M-2.31M): ABOVE the 1.3M-1.9M prediction.
   Older-processor file 1,456,018 = 67%: just BELOW 70-85%. PC's own
   build 2,182,532 = 100%: inside 98-106%. 1.0.0's published AVX2 file
   1,750,242 = 80% of main: inside 75-95%. So for testers the AVX2 file is
   the one to recommend (the older-processor file loses a third of the
   speed), and the PC is about 1.43x the CCRL tester's machine for 1.0.0
   (1.75M vs 1.22M nps).
   WHICH FILE THE TESTER RUNS (pace routine 26 November; the question of
   the advisor's note of 21 November): the AVX2 file. The 1.43x above
   assumes that, and 1.22M also sits near the PC's figure for 1.0.0's
   older-processor file (1.36M), so the PC figures alone cannot tell.
   A yardstick settles it: in the live game of the screenshot Trinity
   1.0.0 showed 1.22M nps and Hobbes 4.0 488K, a ratio of 2.50. Measured
   here on one cloud machine, on the 16 positions of that game's moves 9
   to 16 (Hash 256, 12 s each, engines taking turns; Hobbes only run, as
   a yardstick): 1.0.0 built as the AVX2 file 1.17M, as the
   older-processor file 0.88M, Hobbes 475K: ratios 2.47 and 1.86. The
   tester's 2.50 matches the AVX2 file and is a third above the other.
   His machine under tournament load gives almost exactly this cloud
   machine's figures for both engines, so it is about 0.7 of the idle
   PC per core, as the check-in wrote. Skeptic: one screenshot, another
   processor type (the ratio could shift 10 to 15% between makers, not
   33%), Hobbes's Linux file here and its Windows file there. Nothing to
   tell the tester. For 1.2 the gap between the files is wider (the
   older-processor file is a third slower, 1.0.0's was a fifth), so the
   release page and README say plainly: use the AVX2 file on any
   processor from about 2013 on (added to release/RELEASE-1.2.md).
   Prediction miss noted: main's AVX2 figure was 2.18M against a
   predicted 1.3M to 1.9M: game positions run faster than the bench
   (1.0.0: 1.75M against a bench of 1.62M), and main is 25% faster than
   1.0.0 on them.
5. At the freeze, on Ayman's word: same-night 40/60 of the release build
   and 1.0.0; a stability run at CCRL-like settings; the package.
   28 November: the robustness suite passed on today's main (Release
   checks); the stability run at CCRL-like settings is covered by the
   40/60 Hash-256 pair of 23 November (1,200 games, no crash, no time
   loss) and the 40/300 pairs queued for 29-30 November.
   FROZEN 1 December 2026 (Ayman, 7:05 am Pacific: "freeze go").
   Frozen commit: 845003e66a19efb1fe328157b6e1eee9386ff9e1 (the merge
   of freeze-1.2 into main). Version 1.2.0; bench 948275. The engine
   answers "id name Trinity 1.2.0". Against the code the release checks
   ran on (705bf8a, 25 November) the only difference in the engine's
   files is the version number in Cargo.toml and Cargo.lock; the
   release workflow's notes got the two prepared lines. Checked on the
   frozen commit: clean rebuild in the cloud, bench 948275; GitHub's
   own CI on that commit passes on Linux and Windows (19 unit tests
   each, bench 948275 on both); UCI checks 18 of 18. The game checks
   against 1.0.0 are under "Release checks". From now until the
   release is published no engine change goes into main (the guard on
   main stays on; the routine merges nothing).
   The three values for Ayman's step B (release/RELEASE-1.2.md):
   version number 1.2.0; full id of the commit
   845003e66a19efb1fe328157b6e1eee9386ff9e1; bench node count 948275.
   Tag: this session cannot push a tag (GitHub refuses it here, as it
   allows this session branches only); the Release workflow puts tag
   v1.2.0 on the frozen commit itself when Ayman publishes, as it did
   for 1.0.0, so nothing is missing.
   Freeze measurement on the PC: the plan was a same-night 40/60 pair
   and the speed check. Changed by the advisor's note of 1 December
   (rest for the PC after today's runs): nothing new is queued. The
   two 40/300 runs already planned are the freeze measurement, and
   main's is now a run of the frozen build itself (2026-12-01-01, then
   1.0.0's 2026-11-28-04; "Planned, not started", slow-clock pair).
   The 40/60 Hash-256 pair (23 November) and the speed check (25
   November) were made on the same engine and stand. The speed check
   of the published files (after step E) waits for Ayman's word on PC
   use.
   SPEED CHECK OF THE FROZEN BUILD QUEUED (pace routine 2 December,
   advisor's note of 1 December evening): 2026-12-02-01,
   scripts/speedcheck.ps1 -Release 1.0.0, the same job as on 25
   November (about 8 minutes; it starts after 30 minutes without
   keyboard or mouse use, 5 after Trinity Away). Prediction, before the
   run: the engine is the one measured on 25 November, so the same
   figures within 3%: AVX2 file 2.10M to 2.26M nps (it was 2,181,780);
   older-processor file 65% to 69% of it (67%); the PC's own build 98%
   to 102% (100%); 1.0.0's published AVX2 file 78% to 82% of main's
   (80%). What it also tells: Razer Cortex, removed on 1 December, was a
   program that changes power and performance settings. If the figures
   are off by more than 3% in either direction, the PC's own speed
   changed with its removal, and calibrations before and after are not
   on the same footing.
   RESULT (Session, 2 December; 2026-12-02-01, 7:31 to 7:40 am,
   approved commit 0d5c769 in the log; "main (bench 948275)" = the
   frozen build): AVX2 file 2,198,174 nps (2.08M to 2.29M over the 12
   positions): inside 2.10M to 2.26M, 0.8% above 25 November.
   Older-processor file 1,460,144 = 66%: inside 65% to 69%. The PC's
   own build 2,138,464 = 97%: just BELOW 98% to 102% (it was 100%; a
   2% difference between two builds of the same code on one day, noted,
   no reading). 1.0.0's published AVX2 file 1,738,506 = 79% of main's:
   inside 78% to 82%; its older-processor file 1,338,559. So the frozen
   build is as fast as the engine measured on 25 November, the advice
   to testers stands (the AVX2 file, about 1.5 times as fast), and the
   PC's speed did not change when Razer Cortex was removed: calibrations
   before and after are on the same footing.
   PUBLISHED 2 December 2026 (Ayman did every step himself; times
   from the advisor's notes): step B at 4:33 pm (Release workflow, run
   47004218816), C (draft with five files), D on the laptop (the
   downloaded Windows AVX2 file answers "id name Trinity 1.2.0", bench
   948275), E at 4:45 pm: "Trinity 1.2.0" is public and marked Latest,
   https://github.com/ayman803/trinity/releases/tag/v1.2.0 . Step F:
   Ayman emailed Graham at 5:02 pm (the link, the AVX2 file, the
   settings, "about 50 Elo stronger than 1.0.0 at longer time
   controls" as his own test); Graham answered at 5:05 pm: "Thanks
   :-)". Nothing more is sent; nobody but Ayman contacts Graham or
   CCRL. The weekly CCRL check watches for 1.2.0 on the list.
   Checked by the Session, 3 December: the tag v1.2.0 points at the
   frozen commit 845003e66a19efb1fe328157b6e1eee9386ff9e1; the release
   is not a draft; all five build jobs printed "bench: 948275 nodes"
   (the ARM one too); all five published files, downloaded here, have
   the fingerprints GitHub lists (sha256 08676d9f...caa9 for the
   Windows AVX2 file); the two Linux x86 files answer "Trinity 1.2.0"
   with bench 948275 in the cloud. The notes on the page are the
   prepared ones. README: the approved tester text (branch readme-1.2)
   is on main since 3 December, 7:15 am. The freeze is over.
   SPEED CHECK OF THE PUBLISHED FILES QUEUED (3 December, advisor's
   note): 2026-12-03-01, scripts/speedcheck.ps1 -Release 1.2.0, by
   day (a short job: it starts after 30 minutes without keyboard or
   mouse use). Prediction, before the run: the published AVX2 file
   within 3% of the PC's own AVX2 build of the same code, 2.13M to
   2.27M nps (GitHub may build with a newer compiler than the PC);
   the published older-processor file 64% to 69% of the AVX2 figure.
   It is second in the queue, behind the evening stability run, which
   cannot start by day, so by day the speed check is the job that
   runs. If the PC is never free for 30 minutes today, it runs after
   the stability run instead (about 2 am, 9 minutes, one thread),
   which does not touch that run's result.
   RESULT (Session, 3 December; 2026-12-03-01, 12:12 to 12:21 pm,
   right after the stability run, approved commit 0d5c769 in the log):
   the published 1.2.0 AVX2 file 2,165,184 nps (2.05M to 2.34M), inside
   2.13M to 2.27M and 100% of the PC's own AVX2 build of the same code
   (2,174,769); the published older-processor file 1,450,958 = 67%,
   inside 64% to 69%. The files testers download are exactly as fast
   as the builds we measured. Nothing is left open for release 1.2.
6. ARM (Ayman, 22 November): release.yml now builds a fifth file,
   `trinity-1.2.0-linux-aarch64-musl` (static, GitHub's arm64 runner),
   with the same bench gate as the others; check that it is on the draft
   release before it is made public. 1.0.0's ARM file: see Release checks.

## Release checks

- Move similarity (`trinity similarity`, 1000 positions from short random
  games, 100 ms per move, 10 October 2026). Share of positions with the
  same move:

  |          | Trinity | Reckless | akimbo | Patricia |
  |---|---|---|---|---|
  | Trinity  | -       | 78.3%    | 78.3%  | 77.4%    |
  | Reckless | 78.3%   | -        | 77.0%  | 74.9%    |
  | akimbo   | 78.3%   | 77.0%    | -      | 76.1%    |
  | Patricia | 77.4%   | 74.9%    | 76.1%  | -        |

  Trinity against itself (two runs, timing noise only): 86%. Trinity is no
  closer to any engine than the unrelated pairs are to each other (75-77%);
  all values are high because many test positions have an obvious best
  move. Stockfish to be added from the PC run (13-Similarity-Test.bat).
- PC run (13-Similarity-Test.bat, 1000 positions, 100 ms, 10 October 2026;
  Stockfish download failed, fixed afterwards):

  |          | Trinity | Reckless | akimbo | Patricia | Bread | Prune |
  |---|---|---|---|---|---|---|
  | Trinity  | -     | 77.7% | 80.5% | 77.4% | 81.2% | 77.2% |
  | Reckless | 77.7% | -     | 81.4% | 76.3% | 79.8% | 80.8% |
  | akimbo   | 80.5% | 81.4% | -     | 77.7% | 82.1% | 79.9% |
  | Patricia | 77.4% | 76.3% | 77.7% | -     | 76.6% | 76.3% |
  | Bread    | 81.2% | 79.8% | 82.1% | 76.6% | -     | 80.2% |
  | Prune    | 77.2% | 80.8% | 79.9% | 76.3% | 80.2% | -     |

  Trinity's highest match (Bread, 81.2%) is below the highest match between
  two unrelated engines (akimbo-Bread, 82.1%). No outlier.
- With Stockfish 18 (PC, 11 October 2026): Trinity-Stockfish 81.0%;
  Stockfish-Reckless 82.0%, Stockfish-Bread 82.3%, Reckless-Bread 82.3%.
  Trinity against the others in the same run: Bread 80.1%, akimbo 79.6%,
  Reckless 78.9%, Prune 77.1%, Patricia 76.2%. All within the 73-82% range
  of the unrelated pairs. No outlier.
- Release 1.1 (cloud, 23 October; `trinity similarity 1000 100`, Linux,
  Stockfish 18 downloaded as a binary only; the other engines' release
  pages are not reachable from the cloud):

  |               | 1.1   | 1.1 again | 1.0.0 | Stockfish 18 |
  |---|---|---|---|---|
  | 1.1           | -     | 85.0% | 84.6% | 77.4% |
  | 1.1 again     | 85.0% | -     | 83.5% | 78.3% |
  | 1.0.0         | 84.6% | 83.5% | -     | 78.4% |
  | Stockfish 18  | 77.4% | 78.3% | 78.4% | -     |

  1.1 is no closer to Stockfish than 1.0.0 was (77.4-78.3% vs 78.4%),
  and 1.1 against 1.0.0 (84.6%) is about as close as 1.1 against itself
  (85.0%): same network, search changed only by removals and margins.
  The full six-engine PC run (13-Similarity-Test.bat) waits until a
  version is offered to CCRL (Ayman's decision, 23 October: not 1.1).
- Robustness suite (release/README.md), 23 October, cloud, 1.1 and 1.0.0:
  UCI checks 18 of 18 passed for both. Games (1.1 vs 1.0.0, 196 games):
  Hash 1 MB at 40/4 (80 games), Hash 1024 MB at 40/4 (20), 2 threads each
  at 40/8 (16): no crash, no illegal move, no disconnect, no time loss.
  Sudden death 5 s with no increment (80 games): 1.0.0 lost 6 games on
  time (overruns of 1-3 ms), 1.1 none. Cause known (17 October): 1.0.0's
  Move Overhead default is 10 ms and its clock runs very low in sudden
  death; 1.1 has tm-reserve (30 ms, keeps about 1 s). Not a CCRL 40/15
  risk: a repeating control refills the clock every 40 moves, and the
  movestogo checks passed (1.0.0 used 0.4 s of 2 s on the last move
  before the control). Verdict: 1.1 passes; 1.0.0 passes for repeating
  controls, with a known weakness in no-increment sudden death.
- Caveat: this test separates engines poorly. Unrelated engines match up to
  82%, and Trinity matches itself 86%, so only about 4 points separate
  "unrelated" from "identical". The positions are too easy (many have one
  obvious move). It would catch a near-copy, not a partial one.
- Source comparison (release checklist item 1, 11 October 2026). Every Rust
  or C++ file, comments and strings removed, cut into 25-token windows;
  share of Trinity's windows also found in the other engine's source:

  | Trinity vs | exact | names and numbers renamed |
  |---|---|---|
  | akimbo     | 0.1% | 0.5% |
  | Viridithas | 0.1% | 0.6% |
  | Reckless   | 0.2% | 0.7% |
  | Patricia   | 0.0% | 0.0% |

  For comparison, Reckless vs Viridithas: 2.7% / 3.3%; Patricia vs Reckless:
  4.1% / 3.6%. Trinity's longest shared runs are boilerplate: a list of
  bench positions (5 of its 44 positions are the usual public test
  positions), a zeroed heap allocation, a prefetch call, and a row of
  println! lines. Svart could not be checked (its repository now holds only
  a README). Limits: this finds copied text, even renamed. It cannot find
  ideas or structure re-expressed in new code.
- Repeating time control 40/20: 0 games lost on time in 1200.
- Release 1.0.0 download check (PC, 12 October 2026): the GitHub-built
  `windows-x86-64-v3` file gives bench 780879 at 1.62M nps, against 1.69M
  nps for the PC's own build (4% slower, normal for a generic build); `uci`
  shows `id name Trinity 1.0.0` and `id author Ayman Mikhail`. The
  `x86-64-v2` Windows file also gives bench 780879 on the PC, at 1.28M nps
  (about 21% slower than v3, as expected without AVX2).
- Release 1.2, source comparison (25 November 2026, today's main
  705bf8a; release/source_similarity.py, the 11 October method: Rust, C
  and C++ files, comments and string contents removed, windows of 25
  tokens; share of Trinity's windows also found in the other engine).
  The other engines' repositories were fetched and read by the program
  only (originality rule, first exception); it prints percentages and
  Trinity's own line numbers, nothing of theirs.

  | Trinity (src and trainer, 51,028 tokens) vs | exact | names and numbers renamed |
  |---|---|---|
  | akimbo     | 0.34% | 1.21% |
  | Viridithas | 0.31% | 1.21% |
  | Reckless   | 0.38% | 1.13% |
  | Patricia   | 0.21% | 0.37% |
  | Stockfish  | 0.21% | 0.37% |
  | Hobbes     | 0.43% | 1.44% |

  The 0.21% that every engine shares, the C++ ones included, is one
  thing: the list of bench positions in src/bench.rs, which with the
  string contents removed is just a row of empty quotes and commas
  (about 110 of Trinity's 51,000 windows). Without it the exact figures
  are 0.0% to 0.22%, as on 11 October (0.0% to 0.2%). The other shared
  runs, all on Trinity's side: the row of `option name ...` print lines
  in uci.rs, the zeroed heap allocation in search.rs, the prefetch call
  in tt.rs, the pattern line of the tune macro, the Display and Debug
  lines for a move in types.rs, and "queen = rook | bishop" in
  attacks.rs: boilerplate, the same kinds as in October. The same
  program on 1.0.0's source gives slightly more (0.27% to 0.55% exact,
  0.48% to 1.76% renamed), so the code written since then added nothing
  shared; and main against 1.0.0 itself gives 75%, so the program does
  see shared text when it is there. Yardstick, the other engines among
  themselves: unrelated pairs 0.0% to 1.8% exact (Hobbes in Reckless
  1.1%, akimbo in Hobbes 1.8%), and far more where repositories carry
  the same third-party files (Reckless, Viridithas and Patricia: 7% to
  34%), which says nothing about copying either. Svart's repository
  still holds no source. Limits as before: this finds copied text, even
  renamed, not ideas re-expressed in new code. Verdict: no copying.
- Release 1.2, move similarity (cloud, 25 November; `trinity similarity
  1000 100`, Linux; Stockfish 18 and Hobbes 4.0 as downloaded release
  builds). Share of positions with the same move:

  |              | main  | main again | 1.0.0 | Stockfish 18 | Hobbes 4.0 |
  |---|---|---|---|---|---|
  | main         | -     | 85.0% | 82.6% | 81.5% | 80.4% |
  | main again   | 85.0% | -     | 82.0% | 79.3% | 77.8% |
  | 1.0.0        | 82.6% | 82.0% | -     | 79.9% | 77.8% |
  | Stockfish 18 | 81.5% | 79.3% | 79.9% | -     | 82.7% |
  | Hobbes 4.0   | 80.4% | 77.8% | 77.8% | 82.7% | -     |

  Main matches Stockfish 79.3% to 81.5% and Hobbes 77.8% to 80.4% (its
  two runs differ by that much from timing alone); the two unrelated
  engines match each other 82.7%, more than either matches Trinity, and
  main matches itself 85.0%. No outlier. Against Stockfish main is 1 to
  3 points closer than 1.1 was (77.4% to 78.3%): stronger engines agree
  more often on the best move; it stays inside the 73% to 82% of
  unrelated pairs. The speed-check test ran on the same machine for
  about two minutes of this run. The caveat of October stands (the test
  separates poorly). The six-engine PC run is step A1 of
  release/RELEASE-1.2.md.
- Release 1.2, robustness suite (release/README.md) on today's main
  (28 November, cloud; engine 0a5cf65, bench 948275, against 1.0.0).
  UCI checks: 18 of 18 passed. Games, 196 in all: Hash 1 MB at 40/4 (80
  games: 38 wins, 3 losses, 39 draws), Hash 1024 MB at 40/4 (20: 10
  wins, 10 draws), 2 threads each at 40/8 (16: 5 wins, 1 loss, 10
  draws), sudden death 5 s with no increment (80: 35 wins, 3 losses, 42
  draws). No crash, no illegal move, no disconnect, and no game lost on
  time by main; 1.0.0 lost one on time in sudden death (1 ms over), its
  known weakness there. One warning from the match program in 80
  sudden-death games: a line main printed went on past the point where
  the fifty-move rule ends the game. That concerns the printed line
  only, not a move played (the search itself scores that point as a
  draw); noted as cosmetic, not changed before the freeze. Verdict:
  passes. The one-minute UCI part is repeated on the frozen build.
- Release 1.2, robustness suite on the FROZEN build (1 December, cloud;
  commit 845003e, "Trinity 1.2.0", bench 948275, against 1.0.0). UCI
  checks: 18 of 18 passed. Games, 196 in all: Hash 1 MB at 40/4 (80
  games: 36 wins, 1 loss, 43 draws), Hash 1024 MB at 40/4 (20: 10 wins,
  2 losses, 8 draws), 2 threads each at 40/8 (16: 10 wins, 6 draws),
  sudden death 5 s with no increment (80: 33 wins, 7 losses, 40 draws).
  No crash, no illegal move, no disconnect. In the 116 games at
  repeating controls (CCRL's kind) no game was lost on time by either
  side. NOT CLEAN in one line: in sudden death the frozen build lost 1
  game of 80 on time (1 ms over, at move 136), and 1.0.0 lost 1 the same
  way (2 ms over, at move 153). Cause, from the game's own clock: with
  5 seconds for the whole game and nothing added per move, the frozen
  build had 0.8 s left at move 41, 0.105 s at move 81, 0.051 s at move
  101 and 0.014 s at move 126; from there every move was played in 1 to
  2 ms, which is what the match program measures for an instant reply,
  and the clock was simply used up ten moves later. No fault in how the
  clock is handled: no engine can play on once a no-increment clock is
  at zero. The same engine lost none of 80 on 28 November (its longest
  games ended with 0.02 to 0.07 s left; today 7 games passed 120 moves,
  4 then). Over the three runs of this check the release line (1.1,
  main, 1.2.0) lost 1 game in 240 on time in sudden death, 1.0.0 lost 8
  in 240; none of 1.0.0's seven losses in the CCRL tournament (notes in
  ccrl/) was on time. Not a risk at
  CCRL's 40/15 (the clock is refilled every 40 moves; 0 time losses in
  116 games here and in the PC's 40/60 and 40/300 runs), nor with an
  increment (0 in the Friday 10+0.1 pairs). It would matter only in
  games of well over 100 moves at a few seconds for the whole game with
  no increment. By the letter of the suite ("no game lost on time by
  the release") the sudden-death line is not met; by cause it is the
  end of the clock, not a defect. The Session's reading: not a reason to
  hold the release, and not a reason to touch the time code after the
  freeze; put to Ayman with the step-B decision. Two cosmetic warnings
  as on 28 November (a printed line going on past a draw by rule: once
  from the frozen build, five times from 1.0.0).
- Release 1.2, move similarity on the PC (Ayman, 25 November, about 5 pm
  Pacific; 13-Similarity-Test.bat, main 123325e = the same engine as
  705bf8a, 1000 positions, 100 ms; the engines of the 1.0.0 run plus
  Hobbes):

  |           | Trinity | Stockfish | Reckless | akimbo | Patricia | Bread | Prune | Hobbes |
  |---|---|---|---|---|---|---|---|---|
  | Trinity   | -     | 81.4% | 77.9% | 79.3% | 77.6% | 81.3% | 79.9% | 80.4% |
  | Stockfish | 81.4% | -     | 81.9% | 80.2% | 77.0% | 82.0% | 80.0% | 82.8% |
  | Reckless  | 77.9% | 81.9% | -     | 80.7% | 75.1% | 81.1% | 80.4% | 82.0% |
  | akimbo    | 79.3% | 80.2% | 80.7% | -     | 77.1% | 82.8% | 78.1% | 81.6% |
  | Patricia  | 77.6% | 77.0% | 75.1% | 77.1% | -     | 77.3% | 75.8% | 77.9% |
  | Bread     | 81.3% | 82.0% | 81.1% | 82.8% | 77.3% | -     | 81.0% | 83.8% |
  | Prune     | 79.9% | 80.0% | 80.4% | 78.1% | 75.8% | 81.0% | -     | 81.4% |
  | Hobbes    | 80.4% | 82.8% | 82.0% | 81.6% | 77.9% | 83.8% | 81.4% | -     |

  Trinity's highest match is Stockfish at 81.4% (1.0.0: 81.0%), then
  Bread 81.3% and Hobbes 80.4%. Eight pairs of unrelated engines match
  each other more than that (Bread-Hobbes 83.8%, Stockfish-Hobbes and
  akimbo-Bread 82.8%, Stockfish-Bread and Reckless-Hobbes 82.0%, and
  more), and Trinity's average match with the seven (79.7%) is below
  Stockfish's (80.8%), Bread's (81.3%) and Hobbes's (81.4%). No outlier:
  Trinity is no closer to any engine than they are to each other.
  Against the 1.0.0 run the changes are within 1 to 3 points either way
  (Reckless 78.9 to 77.9, akimbo 79.6 to 79.3, Patricia 76.2 to 77.6,
  Bread 80.1 to 81.3, Prune 77.1 to 79.9). Release checklist item 2:
  done for today's main.
- Release 1.0.0 ARM file (advisor note and Ayman, 22 November 2026;
  GitHub issue #2, for the Mobile Chess Engine Circuit):
  `trinity-1.0.0-linux-aarch64-musl`, built by "Release add-on (ARM)"
  (release-add.yml) on GitHub's arm64 Ubuntu runner from the 1.0.0 commit
  faef85c6 (tag v1.0.0 checked), statically linked against musl, no
  engine code changed. Check-only run 45043401880: bench 780879 (the same
  as the x86 files, so identical play) at 1,049,266 nps on that runner;
  `uci` answers `id name Trinity 1.0.0`; searches to depth 1, 8 and 16 on
  four positions; four self-play games at 0.05 s a move (268, 119, 300 and
  85 plies; one stopped at the 300-ply cap) with no crash and no illegal
  move. The cloud cross-build under qemu had also given bench 780879.
  Attached by run 45043557965 (attach = yes), which rebuilt the file and
  passed the same checks first; the release notes got one added line, the
  rest unchanged. The published file, downloaded afterwards: sha256
  abca5081...9213 (the same as GitHub's digest), static, bench 780879
  under qemu, `id name Trinity 1.0.0`.
  Speed is on a GitHub server's ARM core, not a phone: a phone will be
  slower, and the nps is not comparable with the PC's x86 figures above.
  No hand-written NEON code (not now, per the note). From 1.2 on, the
  same file is built by release.yml with the same bench gate.
- CCRL 40/15 list of 9 October 2026 (best versions only): #100 is Houdini 6
  4CPU at 3455 (#99 3456, #101 3451, #102 3449). The goal line of about
  3455 stands. Trinity's 3449 (1 CPU, 10+0.1, our own calibration) would sit
  near #102; the difference is inside our measurement error (about +/- 15).
  Opponent ratings unchanged except Patricia 5.1: 3487 -> 3488.
