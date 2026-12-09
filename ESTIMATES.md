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
| 2026-12-08 | ending-pawns (the endings fault, advisor's priority note of 7 December, step 2; evaluation code, no training): with 13 pieces or fewer the evaluation, as the search uses it, is multiplied by a factor read from a small table: by the pieces left (9 or fewer; 10 to 13), by the PAWNS OF THE SIDE THE SCORE FAVOURS (none, 1, 2, 3, 4 or more) and by the size of the plus (the factor rises from LOW for a tiny plus to HIGH at +4.00). Bishops of opposite colour with nothing but pawns have their own pair at any number of pieces. The table (LOW/HIGH in hundredths; measurements/2026-12-08-endings/table-a.json): 9 or fewer pieces: 15/50, 20/65, 25/75, 30/90, 35/95 for 0, 1, 2, 3, 4+ pawns; 10 to 13 pieces: 40/70, 50/80, 55/85, 55/90, 45/100; opposite bishops alone 10/55 (9 or fewer), 10/60 (10 to 13), 25/60 (more). SOURCES (rule of 3 December), all read as prose and logged in sources/README.md: Chess Programming Wiki, Material ("penalty for having no pawns, as it makes it more difficult to win the endgame"; "if one side has no pawns left, it needs the equivalent of +4 pawns more material to win"), https://www.chessprogramming.org/Material ; Draw Evaluation ("divide a score by a large constant ... when the side nominally ahead has the wrong piece combination"), https://www.chessprogramming.org/Draw_Evaluation ; Bishops of Opposite Colors ("scale down the material value when the pure bishop of opposite colors ending is encountered"), https://www.chessprogramming.org/Bishops_of_Opposite_Colors . Every number is from Trinity's own games: MEASURED FIRST (measurements/2026-12-08-endings): in 45,026 endings of 6 to 13 pieces from her calibration games a plus of +1.5 to +3.0 scored 67% against 76% for the same plus in the middlegame, 19 points too high with no pawn on the favoured side, 13 with one, 10 with two, 8 with three, 7 with more; opposite bishops alone 20. The table was fitted on every second position and checked on the others: the error falls from +4 to +10 points to between -0.4 and +1.9 in every group. It differs from Scout's ending-scale (dropped, about +1 in self-play) in using the stronger side's pawns and the opposite bishops, and in shrinking large pluses too when pawns are few | Before any code. (1) Positions: re-scored with the candidate's own search, the held-out endings should come out within about 3 points of their real results in every group of 400 positions or more (today 4 to 10 too high), and in the tournament games her mean score where she printed +3 to +6 should fall from +4.2 to about +2 (the referee, doubled as in the middlegame, says +1.8). (2) Self-play: -1 to +5, middle +2; 20% to pass [0, 5] within 36000 games. (3) Against the rated engines (one same-night calibration pair with main at 10+0.1): gap over main -3 to +8, middle +2, with about +/- 8 of noise, so only a large effect would show. Skeptic: ending-scale said this shape is worth about +1 in self-play, and ten candidates in a row have stayed under +2.5; a scaling only changes which endings she steers into, which decides a few games in a hundred; the factors were fitted on the scores of an unscaled search and applied here at the search's leaves; GitHub's games have no tablebases while CCRL's have, so the smallest endings count in the test and hardly at CCRL. PREDICTION (1) CHECKED BEFORE ANY GAME (8 December, 6:05 am; measurements/2026-12-08-endings, "Step 2" and candidate-check.txt): held-out endings, unseen half, the candidate's own search at 20,000 nodes: all 6 to 13 pieces +0.1 too high (main +6.0); a plus of +1.5 to +3.0 now scores 76.7% against a promise of 76.5% (main: 66.5% against 76%). By group (400 or more): within 1.8 in six of eight; no pawns +3.1 +/- 1.0 (at the line; main +9.6); opposite bishops alone with 9 or fewer +4.7 +/- 1.2 (MISSED; main +10.5). Tournament endings at 300,000 nodes, where she printed 3 to 6: main +3.75, candidate +2.29, referee +0.88 (held: about +2). So (1) holds in the main and misses in one small group; the table stays as logged (no re-fit after seeing the unseen half) | branch ending-pawns (59be74d), bench 957252 (main 948275), 24 tests and 18 of 18 UCI checks. #161 at 8+0.08, [0, 5], against base-1203: FAILED after 9000 games, -5.64 +/- 3.67 (LLR -5.04; 0 crashes, 0 illegal moves, 0 lost on time). Prediction (2) (-1 to +5, middle +2) was WRONG: below its range. 40/10 (#162, #163): -0.49 +/- 3.14 after 12000 (LLR -1.73), running to its cap of 24000 as a reading only (#164). The six PC chunks were taken out of the queue unplayed. NOT MERGED | Same-day pair at 10+0.1 on the PC, idle throughout (Trinity Away; 7:33 am to 1:29 pm, 8 December): ending-pawns about 3559, main about 3561; against the five opponents 54.86% and 55.18% of 5000 games each; by opponent -6, -1, -3, 0, -3: gap -3 +/- 8. Prediction (3) (-3 to +8, middle +2): at the bottom edge; no gain shows. 1.0.0 (rule 13) running since 1:30 pm | RESULT (8 December, 2:45 pm): the table makes her numbers honest (prediction (1)) and does not make her play better: fast self-play -5.6, slower self-play about 0, rated engines about -3 +/- 8, and Scout's referee check of her ending moves (scout/2026-12-08.md, finding 2: a third of the moves change, +0.02 +/- 0.11 game points per 100 positions) agrees. Why the fast test lost, measured (measurements/2026-12-08-endings/depth-check.txt): NOT from lost depth; with the table she reaches depth 14 with 20% fewer nodes at 6 to 9 pieces and 7% fewer at 10 to 13, because the shrunk scores are coarser (root scores within +/-0.10: 34% against 17% at 6 to 9 pieces; exactly 0: 5.3% against 0.6%) and coarse scores cut off more. The likely cost is that resolution: a small plus is multiplied by 0.15 to 0.55, so differences of a few hundredths of a pawn, which is how an ending is nursed forward, vanish (likely, not proven). Scout's correction for any second version: fit on positions with a fifty-move counter of 9 or less (the table shrinks fresh positions 12 to 16% too much). MERGE RULE, set before any game: the routine may merge it on a pass at 8+0.08 with 0 crashes and 0 illegal moves AND prediction (1) holding. Undecided at the cap with a plus and (1) holding: put to Ayman as a decision with all the numbers, because the purpose is the fault he named, not self-play points. A second test at 40/10 runs beside it as a second reading for that decision; it does not make a merge by itself. APPLIED TO THE CHECK (8 December, before any game): because (1) missed in one group, a pass is NOT merged by the routine; it goes to Ayman as a decision with the numbers |
| 2026-12-08 | ending-draws (the endings fault, advisor's note of 8 December, 3:15 pm, Ayman's yes; approach 1, NARROW scaling, which is also approach 2, the decision: a lower score for a drawish ending is what makes the search reluctant to trade into it; evaluation code, no training). Only three kinds of ending are scaled, every other ending is left exactly as it is: (a) bishops of opposite colour with nothing else but pawns; (b) the side the score favours has NO pawn; (c) that side has ONE pawn and is ahead by one to three points of pieces (a minor piece up, the exchange up, two minors for a rook). Same rule as ending-pawns (factor rises from LOW at a tiny plus to HIGH at +4.00), new numbers, fitted on FRESH positions only (fifty-move counter 9 or less: Scout's correction, scout/2026-12-08.md, finding 3), on every second one, checked on the others (measurements/2026-12-08-endings/table-narrow.json, narrow-fit.txt, table-narrow-check.txt; cloud/endings_narrow.py): 9 pieces or fewer: opposite bishops 10/75, no pawn 10/60, one pawn 20/75; 10 to 13 pieces: opposite bishops 10/80, one pawn 55/85 (no pawn with 10 to 13 pieces and opposite bishops above 13: too few positions, left alone). SOURCES (rule of 3 December; read as prose, logged in sources/README.md): Chess Programming Wiki, Draw Evaluation, Simple, Complex and One-sided Heuristics (pawnless minor-piece sets that cannot be won; "divide a score by a large constant ... when the side nominally ahead has the wrong piece combination"; "be consistent": the same when the weaker side has a pawn; stronger side with a pawn and a bishop against a minor piece "almost certainly drawn" in the named case), https://www.chessprogramming.org/Draw_Evaluation ; Material ("if one side has no pawns left, it needs the equivalent of +4 pawns more material to win"), https://www.chessprogramming.org/Material ; Bishops of Opposite Colors ("scale down ... when the pure bishop of opposite colors ending is encountered"), https://www.chessprogramming.org/Bishops_of_Opposite_Colors . Which kinds, and every number, are from Trinity's own games. MEASURED FIRST: where she shows +1.5 to +3.0 the middlegame scores 76%; these three kinds score 55%, 56% and 62% (opposite bishops, no pawn, one pawn with a piece lead), every other ending 66 to 69%; at +3.0 to +6.0: 78%, 72%, 81% against a promise of 91% (other endings 86 to 89%). They are 5,200 of the 28,000 ending positions with a visible plus. CHECKED FIRST, as the note asks, whether ending-pawns lost through the search's pruning margins: it did not (measurements/2026-12-08-endings/pruning-counts.txt: every score-keyed rule fires at nearly the same rate; she even needs 16% fewer nodes for the same depth at 6 to 9 pieces); what changed is the judgement itself | Before any code. (1) Positions, the candidate's own search at 20,000 nodes, unseen half: the three kinds come out within about 3 points of their results on fresh positions (main: +5 to +8) and within about 4 on all positions; every other ending stays where main has it (+5.3). (2) Game 69 (Mythos, the game that started this), at CCRL's search size (20 million nodes): she no longer plays 65...f4 (the last pawn for the bishop); for 62...Bc5 no forecast better than a coin. (3) Self-play: -1.5 to +1.5, middle 0; a pass of [0, 5] within 36000 games: about 1 in 30. The kinds are a fifth of the endings, and the whole table changed a third of her ending moves without the referee seeing them better or worse (Scout, finding 2), so no test of ours can show this candidate's gain; what a test can show is that it does no harm. Skeptic: ending-pawns, which holds these three kinds too, came out at -5.6 +/- 3.7 and -0.5 +/- 3.1 (together about -2.6 +/- 2.4) and -3 +/- 8 against the rated engines; if its loss came from these kinds (the strongest shrinking, so the most detail lost), this candidate inherits it; a table that says "drawish" also makes her avoid trades that win; Scout's count of how often she trades a won position into a drawn ending (due 9 December) may show the whole matter is too rare to matter. CHECKED BEFORE ANY GAME (8 December, 4:02 pm; measurements/2026-12-08-endings/draws-check.txt): (1) unseen half, the candidate's own search, fresh positions: opposite bishops with 9 or fewer +3.3 +/- 2.1 (main +8.3), no pawn +1.8 +/- 1.5 (+7.7), one pawn with a piece lead -0.1 +/- 0.9 (+6.7), opposite bishops with 10 to 13 -0.6 +/- 2.4 (+7.7), one pawn with 10 to 13 -0.9 +/- 2.5 (+5.0): HELD (one at the line). On all positions: +7.4, +4.7, +2.6, +3.1, +0.3: MISSED for opposite bishops with 9 or fewer (and a little over for no pawn): the long shuffles with a high fifty-move counter, which the table does not reach (Scout's finding 3). Every other ending: +4.9 (main +5.3), left alone as meant. (2) Game 69 at 20 million nodes: main plays 62...Bc5 and 65...f4 as in the game (+4.97, +4.59); the candidate plays 62...Bc5 and then 65...Ke4, not 65...f4 (+2.91, +2.80): HELD | branch ending-draws (1e010fa), bench 927032 (main 948275), 24 tests and 18 of 18 UCI checks; 8+0.08, [0, 5], against base-1203, cap 36000: #165, started 8 December, 4:03 pm; eight PC chunks queued (TestId enddraws), pooled with GitHub's games only under the pooling rule | - | RULE, set before any game: no merge by the routine. Dropped if the test at 8+0.08 fails outright or stands below -1.0 at its cap of 36000. If it stands at -1.0 or better at the cap with 0 crashes and 0 illegal moves, and (1) holds: put to Ayman as a decision with all the numbers ((2) and Scout's count beside them), and a same-night calibration pair with main is run before any merge as a safety reading. No calibration before that: its +/- 8 cannot show an effect this small |
| 2026-12-08 | print-endings (PLANNED, not coded: by the advisor's note of 8 December, 5:16 pm, it is built after ending-draws (#165) is decided; Ayman's yes of 5:16 pm to the Decision of 2:45 pm). The ending table is applied ONLY to the score Trinity prints (the `score cp` of her `info` lines, at every depth); the search, the hash table, the time use and every move stay exactly main's. Mate and tablebase scores are printed as they are. ONE TABLE, not two stacked: if ending-draws is merged, its three kinds are already honest inside the search and the printed table covers only the other endings (fitted then, on all positions, since a printed number is read at every counter); if ending-draws is not merged, the printed table is ending-pawns' table A (measurements/2026-12-08-endings/table-a.json). THE RAW SCORE STAYS AVAILABLE (the advisor's first term; my choice): a UCI option `RawScore`, off by default, so that CCRL's testers and any viewer see the honest number without setting anything; switched on, she prints the score she plays by, exactly as today. Our own test and calibration scripts will switch it on for Trinity, so our game files keep the number the ending fault was found with and our adjudication stays as it has been; that script change needs one Approve-Scripts from Ayman, and until then our game files carry the honest number. SOURCES: as for ending-pawns (Chess Programming Wiki: Material, Draw Evaluation, Bishops of Opposite Colors; links in that row); numbers from Trinity's own games | Before any code (restated before the code if ending-draws is merged, because the table then changes). (1) Moves: bench equal to main's (948275), and with RawScore on her whole output on 200 positions at a fixed depth is identical to main's, line for line. (2) Printed numbers: on the unseen half of the held-out endings the printed score is within about 2 points of the results in every group of 400 or more (as table-a-check.txt: -0.4 to +1.9; main +4 to +10.5); in the tournament endings where she printed 3 to 6 she would have shown about +2.9 instead of +4.2 (referee +0.9). (3) RESULTS (the advisor's second term): at 8+0.08 against base-1203 with our usual stopping rules (draw: both within 0.10 for 8 moves after move 40; win: both beyond 6.00 for 3 moves), bounds [-4, 1] ("no worse"): between -1 and +1; passes within 20000 games, 9 in 10. Counted beside it from the game logs: how many games ended by each stopping rule, for her and for base; forecast: fewer early wins by the 6.00 rule (she shows less than 6.00 longer, so she must play those wins out), a few more early draws, no change in points. Skeptic: every difference this test can show comes from when games are stopped, not from her play; CCRL's own stopping rules are not ours and are not known to us (to be read from CCRL's published testing conditions before a merge; nobody but Ayman contacts CCRL); a drawish position she would still have won can be stopped as a draw sooner when the opponent also shows about zero; not included: fading the printed number with the fifty-move counter (Scout, finding 3: game 69 showed +4.5 for 80 moves), which would be a second step with its own check | - | - | RULE, set before any code: merged by the routine on a pass of [-4, 1] with 0 crashes, 0 illegal moves and (1) holding; that merge is covered by Ayman's yes of 8 December (the Decision said "merged only on a pass"). A fail, or (1) not holding: not merged, reported. After a merge: the script change that switches RawScore on in our own tests and calibrations, as "Decision needed: one approval" |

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
