# Where Trinity misjudges endings: the measurement (8 December 2026)

Asked for by the advisor's note of 7 December, 5:45 pm (Ayman: "make
this a major problem to fix now"). Step 1 of that note: measure first,
no code. This is the Session's part; Scout may add to it.

## In plain words

1. Trinity's score in endings is too optimistic, and broadly so. In
   endings of 6 to 13 pieces a plus of +1.5 to +3.0 scored 67% in her own
   games; the same plus in the middlegame scored 76%. The referee calls
   half of those positions +0.5 or less.
2. The fewer pawns the side she favours has, the worse it gets. Same
   plus (+1.5 to +3.0), points too high: no pawn 19, one pawn 13, two
   pawns 10, three pawns 8, four or more 7.
3. Bishops of opposite colour with no other pieces are the worst sizeable
   group: 20 points too high at +1.5 to +3.0, 13 at +3.0 to +6.0.
4. Large pluses are nearly right when pawns are left: at +3.0 to +6.0
   with three pawns or more the error is 2 points.
5. The piece balances the advisor named are too high as well, but they
   are not where most of the error is: two minor pieces against a rook
   9 to 11 points, queen against rook (with or without a minor) 7 to 14,
   a minor piece up with one pawn or none 10 to 16, two knights alone 26
   to 32. Three minor pieces against a rook (the Mythos game) is too rare
   to count in 45,000 positions; in the tournament file it is 82
   positions from one game, Trinity +4.1, referee +0.2.
6. So it is one general fault with a clear shape (small and middling
   pluses in endings are worth less than she thinks, the less so the
   fewer pawns the stronger side has), plus two special cases (opposite
   bishops, pawnless or nearly pawnless piece advantages). Most of the
   lost expectation sits in the common endings (level pieces, rook
   endings), because there are so many of them.

## What was measured

- **Positions.** The 150,000 held-out positions from Trinity's own
  calibration games (tools/net/data/heldout-positions.txt; each carries
  its game's result). All 53,565 with 13 pieces or fewer, and 6,000 with
  18 to 25 pieces as the middlegame reference. Endings of 5 pieces or
  fewer are left out of the main tables: there the tablebases give
  Trinity the exact answer in real games (report-all-endings.txt has
  them; they look far worse, e.g. bishop and pawn against a bare king,
  but that is not what happens in play).
- **Trinity's score.** A search of 20,000 nodes with today's main (bench
  948275), no tablebases. This is the kind of number she prints in a game.
- **The referee.** Stockfish 18 (release/get_referee.sh), 100,000 nodes a
  position, used only as a judge of positions (CLAUDE.md, Originality
  rule, the referee exception).
- **"Too high".** For each size of plus, how that side scored in the
  middlegame positions (Trinity's own "promise"), minus how it scored in
  the ending positions of the group, in points of a hundred. It uses the
  games' real results, not any engine's opinion.
- **The tournament games.** games/ccrl (78 games of the two CCRL
  tournaments): every ending position with Trinity to move and the score
  she printed, 1,412 positions, with the referee at 300,000 nodes
  (report-ccrl-games.txt).

## The main table (endings of 6 to 13 pieces)

All balances together:

| Trinity's plus | positions | Trinity | referee | scored | middlegame scored | referee +0.5 or less |
|---|---|---|---|---|---|---|
| +0.5 to +1.5 | 9,915 | +0.91 | +0.16 | 54% | 60% | 95% |
| +1.5 to +3.0 | 6,109 | +2.14 | +0.69 | 67% | 76% | 50% |
| +3.0 to +6.0 | 5,377 | +4.31 | +2.00 | 87% | 90% | 7% |
| +6.0 or more | 8,968 | +11.36 | +4.72 | 99% | 99% | 0% |

(In the middlegame Trinity's number is about twice the referee's: +2.11
against +1.00. In endings at small pluses it is three to five times.)

By pawns of the favoured side, points too high:

| Trinity's plus | no pawn | 1 pawn | 2 pawns | 3 pawns | 4 or more | opposite bishops only | other sets with opposite bishops |
|---|---|---|---|---|---|---|---|
| +0.5 to +1.5 | 7 | 6 | 6 | 5 | 5 | 8 | 5 |
| +1.5 to +3.0 | 19 | 13 | 10 | 8 | 7 | 20 | 8 |
| +3.0 to +6.0 | 19 | 9 | 6 | 2 | 2 | 13 | 6 |

Piece balances that stand out (Trinity +1.5 or more; n positions):

| balance | n | Trinity | referee | scored | too high |
|---|---|---|---|---|---|
| two knights against none | 32 | +5.70 | +1.34 | 62% | 26 |
| bishops of opposite colour | 606 | +4.25 | +1.75 | 68% | 15 |
| queen against rook and bishop | 216 | +5.48 | +2.25 | 76% | 12 |
| queen against rook | 271 | +7.16 | +2.91 | 81% | 9 |
| two minors against rook | 326 | +6.72 | +2.35 | 81% | 9 |
| a minor piece up, one pawn | 359 | +7.42 | +2.54 | 83% | 10 |
| a minor piece up, no pawn | 69 | +3.13 | +0.69 | 64% | 16 |
| rook against one minor, one pawn | 281 | +4.94 | +1.99 | 78% | 10 |
| rook against rook, one pawn | 68 | +5.65 | +2.28 | 79% | 10 |
| rook against rook, two pawns | 977 | +7.31 | +2.83 | 83% | 7 |
| rook against rook, three or more | 1,694 | +6.42 | +2.66 | 85% | 5 |

The full tables are in report-6-to-13-pieces.txt.

## The tournament games

1,412 ending positions with the score Trinity printed:

| Trinity's plus | positions | Trinity | referee | scored | referee +0.5 or less |
|---|---|---|---|---|---|
| +0.5 to +1.5 | 190 | +0.82 | +0.15 | 50% | 89% |
| +1.5 to +3.0 | 149 | +2.44 | +0.57 | 57% | 52% |
| +3.0 to +6.0 | 183 | +4.19 | +0.88 | 65% | 42% |
| +6.0 or more | 50 | +10.27 | +3.12 | 100% | 0% |

Bishop and two knights against rook (one game): 82 positions, Trinity
+4.14, referee +0.20. Rook endings with three or more pawns: 55
positions, Trinity +5.51, referee +1.12, scored 61%. These are few
games, so they illustrate; the 45,000 positions above carry the weight.

## As a skeptic

- The held-out games were played by earlier versions (up to 1 November);
  the scores are today's engine on those positions. The results say how
  such positions end between engines of about that strength, which is
  what matters, but it is not today's Trinity playing them.
- "Promised" compares endings with the middlegame at the same printed
  plus. A middlegame plus has more ways to grow, so some gap is natural;
  the gradient by pawns and the opposite-bishop figure do not depend on
  that.
- The referee's number is on its own scale (about half of Trinity's in
  the middlegame). The "too high" column does not use it.
- A search of 20,000 nodes is shorter than a game's. In the tournament
  file, with real game searches, the gap is as large or larger.
- This is the shape Scout's ending-scale had (shrink a small plus when
  few pieces are left), which gained +1.7 +/- 3.7 alone and about +1 with
  ProbCut over 36,000 games. So fixing the shape by piece count was worth
  little in self-play. What is new here: the pawn count of the stronger
  side and the opposite bishops, which that candidate did not use; and
  that self-play may hide the gain, because both sides share the fault.

## What could follow (step 2 of the note; nothing is coded)

1. Scale the ending score by the stronger side's pawns and for opposite
   bishops, with the amounts fitted to these tables and checked on the
   unseen half of the positions and on the tournament positions.
2. Test it also where self-play cannot hide it: against the rated
   engines (calibration), and by replaying the tournament positions.
3. If the scaling helps, the same fault can be trained out of the network
   later (more weight on results in endings); that is network-lane work.

## Files

- positions.jsonl.gz: the 59,565 positions (fen, result for White, pieces).
- trinity-20k.jsonl.gz, referee-100k.jsonl.gz: the two scores for each
  (for the side to move, each engine's own centipawns).
- ccrl-positions.jsonl.gz, ccrl-referee-300k.jsonl.gz: the tournament
  positions with Trinity's printed score, and the referee's.
- report-*.txt: the tools' full output.
- Tools: cloud/endings_by_material.py, cloud/score_positions.py,
  cloud/endings_from_games.py, cloud/endings_report.py.
