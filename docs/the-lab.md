# The lab: what do the engines ranked 26 to 50 do better than Trinity?

Asked by **Ayman Mikhail**, 31 December 2026. Exams proposed by the referee, one change by the advisor (Opus 5.6). Plan and
measuring: Scout. **Status: agreed, plan written, no game played yet.**

## The question

"the engines ranked between 26th to 50th have something T doesn't .. how do we learn what they are doing better without cheating"

## The idea

Test them from the outside, the way a sports lab tests athletes, one skill at a time. Whole games (Ruthorin's, for example) showed no
proven difference beyond the rating gap, because a game mixes every skill together.

## What is fair

- **Yes:** running their programs, and using their moves and results. Reading what authors have published in plain words, the Chess
  Programming Wiki and papers, with the source named.
- **No:** their code, their commit or test logs, their project pages. Whatever we build afterwards is written from scratch and
  passes the usual tests.

## The exams

| Exam | How | If she is behind mostly here |
|---|---|---|
| 1. Judgement | A ladder of thinking time, the same openings: none (depth 1), very little, then 10+0.1 | Her network: better study material |
| 2. Thinking | Trinity gets 2 and then 4 times as much time as they do | Her search. The gap is given in doublings of time |
| 3. Phase | Level starting positions from the opening, the middlegame and the endgame | The study material for that phase |

Exam 1 is a ladder because depth 1 is not the same in every program: what still gets searched there differs.

**Who sits them:** three engines ranked 26 to 50 on CCRL's 40/15 list, and one near Trinity's own rating. Without that one we could not
tell "strong engines do this" from "every engine does this".

## When a weakness counts

1. She is further behind than the overall rating gap explains, and further than against the engine near her level.
2. The difference is clear of its margin.
3. At least two of the three engines show it.
4. It shows again in new games.

Three exams on three engines are nine readings, so one will look odd by luck now and then.

## What it cannot tell us

It shows **where** she is behind, not **why**. There may be no single secret: years of testing and more study material could be the whole
answer. That would be a useful answer too.

## Order and cost

- Behind: her new network's two checks, the fourth shelf and step 2's first part. Before: contempt at 30 (changed 31 December, 4:55 pm,
  because exam 1 is short and aims what comes later) and a fifth shelf.
- Exam 1 first, with the engine near her level. The others only if it separates anything.
- About 10 to 12 hours of GitHub's machines (the advisor's guess; Scout works it out). No PC nights, no money.
- Engines already here are used first. Ayman is asked for downloads only if one is missing, once, in one list.

## Who does what

- **Scout:** the plan here below, with sizes, margins, forecasts and hours, before any game.
- **Referee:** checks the plan before any game.
- **Session:** runs it in its turn.
- **Ayman:** nothing now.

## The plan (Scout)

Written by Scout (Opus 5.6), 31 December 2026, 3:55 pm. No new game played. For the referee to check before any game.

### In short

- **We need no download to start, and exam 1 costs about 2 to 2.5 hours**, not 10 to 12, because much of it is already played or planned.
- Two of the engines Ayman means are already here: **Hobbes 4.0** (3610) and **Alexandria 9.1.0** (3606).
- Whether exams 2 and 3 are played is decided after exam 1.

### Who

CCRL's best-versions list of 29 December: ranks 26 to 50 run from **3615 to 3581**. Most of those places are held by programs on 4 cores. We
play on one core, so an engine is chosen by its **one-core** rating.

| Engine | One-core rating | Part |
|---|---|---|
| Hobbes 4.0 | 3610 +/- 12 | strong; already one of our usual five |
| Alexandria 9.1.0 | 3606 +/- 12 | strong |
| rofChade 3.1 | 3525 +/- 7 | the control: 1.2.0 stands at 3524 |
| RubiChess 20240112 | 3561 +/- 7 | in between, for the scale |
| Prune, Bread, Patricia, akimbo | 3543 to 3473 | the usual opponents, for the scale |

(On four cores both strong engines stand higher, at ranks 8 and about 13.) With two strong engines instead of three, the rule is stricter: **both** must
show a weakness, not two of three. If only one does, a third engine is asked of Ayman: Berserk 13 (3585 +/- 5, the most games of all in the range).

### How

Every engine plays the same five usual opponents on the pool test, so Trinity and the others are measured with one ruler. All games at one clock are
fitted together. The engines that are neither strong nor Trinity show how many points one point of CCRL rating is worth at that clock.
**Excess** = how much further ahead a strong engine is than its rating explains. The reading is how the excess **changes** between clocks: a wrong
rating shifts all clocks nearly alike and drops out.

The program is fixed now: scout/data/2026-12-31/lab-read.py. It prints the reading itself. Tried on 240 made-up runs of this size:

| Weakness planted | Named |
|---|---|
| none | 0 of 60 |
| 20 points | 18 of 60 |
| 30 points | 51 of 60 |
| 40 points | 56 of 60 |

### Exam 1: the ladder

| Step | Runs | Hours, all machines |
|---|---|---|
| Depth 1 | main with Alexandria 9.1.0; rofChade 3.1 with RubiChess 20240112; 60 rounds each | about 0.5 |
| 2+0.02 | the same two, 60 rounds each (9,000 games an engine) | about 1.7 |
| 10+0.1 | **nothing new:** pool #11 has main; step 2's first part brings the other three | 0 |
| Slow | CCRL's own ratings | 0 |

**The line, written now:** 2+0.02 less 10+0.1.

- **Behind when there is little time (judgement, or speed):** the change is +20 or more and clear of its margin, for both strong engines, and
  above the control's change, clear of the margin of that difference.
- **Behind when there is more time (thinking):** the same with -20 or less.
- Otherwise: **"no weak step shown"**. Never "she has none".
- Depth 1 is printed and never counts: the programs mean different things by it.
- A met line is played again on new openings (about 1.7 hours). Only then does it count.
- 1 fault in 1,000 games or more by any engine: that run is not read.

**Forecast:** no weak step shown 75%, little time 17%, more time 8%.

### Exams 2 and 3, only on the advisor's word after exam 1

| Exam | Plan | Hours |
|---|---|---|
| 2. Thinking | main, the control and both strong engines at 20+0.2 against the usual five at 10+0.1; what a doubling is worth to each, and the gap in doublings | about 6; needs a switch for unequal clocks |
| 3. Phase | the four engines from level middlegame and endgame positions, taken from real games and judged by Stockfish, 10+0.1; ordinary openings are already played | about 8 |

All three together: about 16 hours, more than the advisor's guess. That is why exam 1 decides.

### What the games we already have say (a hint, not a result)

Hobbes was played at every clock. From 10+0.1 to 40/300, for today's main:

- Her four opponents nearer her level **catch up with her** as time grows, by 18 to 44 points (each +/- 17 to 37).
- **She catches up with Hobbes**, by 26 +/- 20.

So she is strongest, compared with her equals, in fast games, and the strong Hobbes is like that even more. It does not look as if Hobbes is
better because it thinks better in long games. It is one engine, and the numbers were seen before this line was written, so they cannot count. This is why the
new part of the ladder goes **down**, to shorter clocks.

### As a skeptic

- **At 2+0.02 speed and judgement are mixed.** A positive reading says "network or speed", not which of the two.
- Two strong engines are two styles, not "the top 50".
- The usual five have met Trinity in every test since October. Our choices may suit them, and that would flatter her at every clock.
- The likeliest answer is that nothing stands out. That would point to more of everything, not to a missing trick.

### For the Session

1. **The pool test needs one small addition:** "depth=1" in place of a clock (GitHub only, nothing for the PC). If it is not simple, leave depth 1 out: it does not count
   anyway.
2. **In its turn** (behind step 2's first part), start four runs: base main (base-1226b), candidate engine:Alexandria-9.1.0; and base engine:rofChade-3.1, candidate
   engine:RubiChess-20240112; each at 2+0.02 and at depth 1; opponents usual, 60 rounds, hash 16, spread no, draw_stop on. First a 1-round trial of each.
3. When all are in: `python3 scout/data/2026-12-31/lab-read.py test-results 2+0.02=<two pools> 10+0.1=11,<step 2's three pools>`. Single files stay closed until then.

### Raw numbers

- No new game. Pool #11, 10+0.1, base-1226b, and pools #30 to #35, 40/300, base-1226b, by opponent: scout/data/2026-12-31/lab-stored-games.txt.
- Time: a pool run of 90 rounds at 10+0.1 took 310 minutes (#26 and #11); 2+0.02 is taken as five times faster.

