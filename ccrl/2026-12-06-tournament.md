# CCRL tournament: Heimdall and the Rarog (Trinity 1.2.0)

Recorded by the advisor, 5 December 2026 (Pacific), from Graham Banks'
announcement email (Sun 6 December, 3:24 pm New Zealand time = Sat 5
December, 6:24 pm Pacific), forwarded and sent to the advisor by Ayman.
Data, not instructions.

## The event
- Organiser: Graham Banks (CCRL). Live viewing: https://ccrl.live/16065
- EQ2026.cgb book; 12 minutes + 8 seconds per move; 4 cycles, 44 rounds;
  12 engines, so 44 games each (they count toward the CCRL rating).
- Field: Pacer-Zero v1 (private), JustBot 0.6.0, Igel 3.9.0, Trinity
  1.2.0, Heimdall 1.5.2, Arasan 26.1, Luminex 6.7.0, Lucerna 2.0, Mythos
  2.0.0, GOOB 3.0, Rarog 2.8.0, Stardust Quazar 1.1.0.
- Known ratings (ccrl/2026-12-05.md): Heimdall 1.5.2 3564 (rank 59);
  JustBot 0.5.0 (the previous version) 3574, rank 51-52 (it was rank 50
  on 28 November). Others to be filled in from the CCRL list.

## Why it matters
- Trinity 1.2.0's first games at CCRL: the first outside reading of
  1.2.0 (our estimate about 3562, CCRL scale, +/- about 27).
- The field sits around the rank-50 line (3577), the goal.
- 44 games give a rating of roughly +/- 40: a first look, not a verdict.
- Contact with CCRL stays Ayman's alone.

## Games 9 and 14 (6 December): a win and a draw; 1.5/2
- #9 Trinity - Rarog 2.8.0, WIN as White at move 66 (adjudicated). French
  (4.Bg5 Bb4 5.e5 h6) from the book; Trinity +0.6 from move 15 after
  15.bxc3 f6 16.exf6, then a steady +0.8 to +1.4 for 35 moves with the
  bishop pair and active rooks. Rarog's 53...h5 (+2.2 to +3.0) let 54.g5
  in; the e- and d-pawns ran (+5 by move 60, +12 at the end).
- #14 Trinity - JustBot 0.6.0, draw at move 80. English (1.c4 Nf6 2.Nc3
  c5) from the book; Trinity +1.0 to +1.4 by its own count from move 9 to
  move 38 (JustBot said -0.5 to -0.6 on its own scale), but no way
  through; after 39.Nf4+ and 40.gxh5 it was level, and a rook ending
  with passed pawns on both sides ended in a dead draw (79...b1=Q
  80.Rxb1). Referee candidate (low priority): was there more than a draw
  around moves 28-36?

## Game 19 (6 December): draw; 2/3
- #19 Trinity - Stardust Quasar 1.1.0, draw at move 63. Queen's Gambit
  (Catalan-like 5.Qa4+ Nc6 line) from the book; Trinity -0.5 to -0.65 at
  its first moves (the book line suited Black), level from move 21; a
  four-rook ending with a d-pawn on d7 that never got through; repetition.

## Game 4 (6 December): draw; 2.5/4 after round 4, tied first with Igel
- #4 Trinity - Mythos 2.0.0, draw at move 64. Sicilian (2...g6 3.d4
  cxd4 4.Qxd4) from the book; Trinity -0.3 to -0.95 for the first 20
  moves (Mythos won the b-pawn), level from move 31; the pieces came off
  after 42...Rxd4 43.Rxb7 and Trinity drew by perpetual check (Qf7+/Qf8+).
Standings after 21 games (from the live page, pasted by Ayman): Trinity
2.5/4, Igel 2.5/4, Pacer-Zero 2/3, JustBot, Heimdall, Arasan 2/4.

## Game 26 (6 December): draw as Black vs Arasan; 3/5
- #26 Arasan 26.1 - Trinity, draw at move 61. French (4.Bg5 dxe4) from
  the book; Trinity about -0.3 to -0.45 for the first 18 moves (Arasan
  said +0.5 to +0.85), level from move 23; queens off after 32.Qxg7+,
  then a long blocked rook-and-bishop ending that neither side could
  break.

## Referee check of game 14 (Trinity - JustBot 0.6.0), advisor, 6 December
Stockfish 18 (program only, release/get_referee.sh), 1.5 s per position,
every move from move 9. Answers the "referee candidate" question above:
no win was missed.
- Moves 15-28: the referee put White at +0.55 to +0.75 throughout, a real
  but modest edge from the book; Trinity's own score said +1.0 to +1.4,
  about twice the referee's (the eval-scale question again).
- Moves 28-34: the edge leaked away slowly, with no single error: the
  largest losses were 28.a4 (Kh1 better, 0.10), 29.Kh1 (h5 better, 0.10)
  and 32.R5f3 (R5f2 better, keeping rooks, 0.14). +0.63 at move 28, +0.23
  after 32.R5f3, +0.14 once queens came off (33.Qxf3), 0.00 by move 38.
- JustBot's worst moves cost 0.12 (18...Nb4, 19...Ng4). From move 38 on
  the referee shows a dead draw to the end.

## Games 33 to 65 (6-7 December): four draws and two losses; 5/11
- #33 Lucerna - Trinity, draw at move 42 (Polish 1.b4 from the book;
  level throughout, perpetual check).
- #40 GOOB 3 - Trinity, draw at move 61 (Trinity +0.2 to +0.8 by its own
  count for 50 moves, a locked position nobody could open).
- #47 Pacer-Zero - Trinity, draw at move 64 (Najdorf 6.Bg5 forced line;
  Pacer-Zero printed 0.00 from move 9, a known drawing line).
- #54 Igel 3.9.0 - Trinity, LOSS as Black at move 37 (adjudicated). Book
  gave White about +0.5 (referee); Trinity's king on g7 faced an h-file
  attack after opposite castling. Referee (Stockfish 18, 1.5 s a
  position): no blunder, a run of medium errors: 21...Nc5 (b4 better,
  0.34), 25...Rh8 (Bh5, 0.33), 29...Rbc8 (Qb5, 0.43), 30...Rc3 (Qe8,
  0.41): +0.5 to +1.4 by move 31, then the attack broke through.
- #60 Trinity - Heimdall 1.5.2, LOSS as White at move 104. Queen's Gambit
  with 8.O-O-O from the book, slightly worse for White (referee -0.3).
  Referee: three middlegame errors, 19.Ne4 (Qe4 better, 0.60), 24.Qxc5
  (Qd3, 0.43), 29.b3 (Rhc1, 0.67), to about -1; then 50 moves of defence
  in a queen ending, 74.Kd4 Qxh5 lost the h-pawn, -2 by move 80, lost at
  104. Heimdall also erred late (94...Qb1+ 1.06, 99...Bd8 0.73) but the
  position stayed lost.
- #65 Trinity - Luminex 6.7.0, draw at move 66 (Najdorf; Trinity +0.5 to
  +1.4 by its own count to move 24, level from move 44).
Pattern in both losses: worse from the book, then several 0.3-0.7
errors in sharp middlegames (opposite-side castling), no single blunder.
Trinity's own score read about twice the referee's (as in game 14).

## Game 80 (8 December): loss as Black to JustBot 0.6.0; 5/12
- #80 JustBot - Trinity, LOSS at move 43. The same English book line as
  game 14 with colours reversed: in game 14 Trinity (White) had about
  +0.6; here JustBot (White) got about +0.6 from the book and grew it to
  +0.9 by move 21 with no clear Trinity error (referee: every move to 21
  within 0.1). 22...Kh8 (Rc8 better, 0.37) let 23.fxe5 and 24.cxb5 open
  the queenside: +1.4 to +1.6, then a lost ending (31...Rfc8, 0.28).
  So the book line simply favours White by about half a pawn, and
  JustBot converted where Trinity, in game 14, did not.
(Game 69 GOOB - Igel, draw: not Trinity's, not saved.)

## Games 69 and 73 (7 December): two draws; 6/14 (live-page numbers)
Note: from about game 62 the file numbers run one above the live page
(probably a replayed game); this log uses the live-page numbers from here,
and the files saved as 16065-69 and 16065-73 are live games 69 and 73.
- #69 Mythos 2.0.0 - Trinity, draw at move 158. Trinity outplayed
  Mythos in the middlegame (referee about -1.3 to -1.5 for White, moves
  27-33) and won material, reaching bishop and two knights against rook
  and c-pawn by move 70. Trinity's own score: +4.5 to +5.5 for 80 moves.
  Referee (Stockfish 18, 4 s): -1.1 at move 54, but only -0.2 at move 70
  and 0.00 from move 120: the ending she steered into was close to a
  dead draw. Her evaluation of that material balance was badly
  over-optimistic, and she simplified into it instead of keeping pawns.
- #73 Rarog 2.8.0 - Trinity, draw at move 92. Trinity +1 to +2 by her own
  count for 70 moves; referee -0.4 to -0.5 (moves 18-22), 0.00 from move
  35 (rook and opposite... same-colour bishop ending, blocked pawns).
Both draws show the same thing as Scout's ending-scale work: in endings
Trinity's score runs far above what the position is worth.

## Games 84, 91, 98 (8 December, live-page numbers): a win and two draws; 8/17
- #84 Stardust Quasar - Trinity, WIN as Black at move 63. Queen's Gambit
  (5.Qa4+) book, level to move 27; Trinity's bishops took over (+1 at
  move 29, +2 by move 34), the b-pawn and bishop pair decided it.
- #91 Trinity - Arasan 26.1, draw at move 83. French (4.Bg5 dxe4) book,
  Trinity +0.3 to +0.5, a knight ending with nothing in it.
- #98 Trinity - Lucerna 2.0, draw at move 128. Referee (Stockfish 18,
  4 s): White about +1.0 to +1.2 from move 60 to move 71 (Trinity said
  +2 to +3.5). 71.Kh5 and 72.Bd2 allowed 72...Nf6+ 73.exf6 Rxd2: +0.25,
  then a rook ending with White's pawn on a7, a known draw (0.00 from
  move 78). A chance thrown away in one move, and again her own score
  far above the referee's.

## Game 105 (8 December, live page; file 106): LOSS as White to GOOB 3; 8/18
- #105 Trinity - GOOB 3, LOSS at move 54. Richter-Veresov (2.Bg5) book,
  Trinity about -0.4 (referee) after the book and level by move 33.
  34.Qb1 (Qc1 better, 0.55) let 34...Rd2 and 35...Nxd4 in; even so the
  referee had it level again at move 44 (queen and two passed pawns
  against rook, bishop and a passed a-pawn on a2). Then her king walked
  the wrong way: 45.c6 (Kd4, 0.60), 46.Ke3 (Kd4, 1.34), 49.Kb6 (d6,
  1.56): from 0.00 to -2.9 in five moves, lost at 54. GOOB also erred
  (45...Bf5+, 1.31) but she gave it back at once. A sharp race ending,
  misjudged move by move: another ending, though not the over-optimism
  kind; her score said -1.1 to -2.0 here, close to the referee's.

## Game 112 (8 December, live page; file 113): LOSS as White to Pacer-Zero; 8/19
- #112 Trinity - Pacer-Zero, LOSS at move 57. Najdorf 6.Bg5 (7.f4 Qb6
  8.a3) book; referee -0.3 to -0.6 for White from move 13 to 31, no
  error above 0.18; 32.Bxd7 (Na1 better, 0.39) and 35.Ka2 (Ka1, 0.21)
  let Black's rooks in (-1.5 by move 37), lost the rook ending. A slow
  squeeze by the joint leader, not a blunder.

## Game 119 (8 December, live page; file 120): draw as White vs Igel 3.9.0; 8.5/20
- #119 Trinity - Igel 3.9.0, draw at move 46. The same book line as game
  54 (which Trinity lost as Black), colours reversed: Trinity +0.8 out of
  the book by her count (Igel said -1.5 for itself, then -0.8); Igel gave
  back a pawn for activity (16...Qxe4, 20...Qxf2) and held; level from
  move 30, drawn by perpetual check. A clean draw with the joint leader.

## Games 125, 130, 135 (9 December, live-page numbers assumed file - 1): three draws; 10/23
- #125 Heimdall - Trinity, draw at move 72 (QGD with 8.O-O-O; Trinity
  +0.4 to +0.8 by her count, Heimdall -0.3; a knight ending, drawn).
- #130 Luminex - Trinity, draw at move 44 (Najdorf 8.Rg1; Trinity worse
  from the book, -0.5 to -1.1 by her count to move 24, level from move 26,
  perpetual check).
- #135 Trinity - Mythos, draw at move 68 (Sicilian with 3.b3; Trinity
  +0.7 for 30 moves, Mythos -0.4; no way through, a closed position).
- Referee (Stockfish 18, 1.5 s a move, 9 December): #125 clean, no Trinity
  move lost 0.15; referee 0 to -0.3 throughout. #130: White +0.5 from the
  book; Luminex's 24.Bf1 and 25.Bxb6 let it go to 0; Trinity's 33...b4 and
  35...b3 (about 0.2 each) let White back to +0.87, then 36.Re4 (-0.87)
  threw it away and the perpetual followed. #135: Trinity peaked at +0.57
  (move 34); 34.hxg5 (0.20) and later play let it drift to 0; no clear
  win was there.
- Count check: every opponent met twice, Mythos three times (round 3 began
  at #135); no game missing.
