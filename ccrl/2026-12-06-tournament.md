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
