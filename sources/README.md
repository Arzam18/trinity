# Sources read

Owner's rule of 3 December 2026 (CLAUDE.md, "Originality rule"): a public
idea may be used from its published description, with the source named;
no code is looked at or copied, "including code snippets shown on the
Wiki or in papers".

`read_page.py` is how a page is read here: it downloads one page of the
Chess Programming Wiki (or an arXiv page) and prints the prose only.
Every code block and code fragment is cut out before anything is shown
and replaced by "[code removed]". It reads those two sites and no other.

    python3 -I sources/read_page.py <address>              sections of the page
    python3 -I sources/read_page.py <address> <word> ...   sections whose heading has a word

Log of pages read, newest last. One line each: date, page, sections,
what for. The candidate's row in ESTIMATES.md ("Changes") names the same
page.

| date | page | sections read | for |
|---|---|---|---|
| 2026-12-03 | https://www.chessprogramming.org/NNUE | Accumulator, Efficient Updates, Fused Updates, Copy-Make, Lazy Updates, Accumulator Refresh Table, Pairwise Multiplication, Multiple Layers, LayerStacks | plan row 1 (lazy updates; measured, dropped) and table B |
| 2026-12-03 | https://www.chessprogramming.org/Singular_Extensions | Singular Extensions, Restricted SE, Modern Singular Extensions (the section "Singularity and Pathology" is a quotation shown as code and was removed whole) | plan row 2 (double extension) |
| 2026-12-03 | https://www.chessprogramming.org/Search_Progression | all | plan row 2: the page names "Double/triple/negative extensions" in its list of features and gives no mechanism |
| 2026-12-03 | https://www.chessprogramming.org/Static_Evaluation_Correction_History | all (Correction Conditions, Updates, Applying Correction, Types, Additional Uses); the two update formulas are shown as code and were removed | plan row 3 (cont-corr); the Types table also names material, minor-piece, major-piece, threats and last-move tables |
| 2026-12-04 | https://www.chessprogramming.org/Tapered_Eval | Tapered Eval, History, Implementation example (its two formulas are shown as code and were removed) | plan row 4 (ending-scale): the published principle of weighting an evaluation by the material left; the candidate's shape and numbers are Scout's, from Trinity's own games |
| 2026-12-04 | https://www.chessprogramming.org/History_Heuristic | History Bonuses, History Maluses, Counter Moves History, Continuation History (three code blocks removed: the two bonus formulas and the penalty) | plan row 5 (cont4): the history score indexed by the move played n plies ago and the current move; the page names 3, 4, 5 and 6 plies as in use |
| 2026-12-04 | https://www.chessprogramming.org/ProbCut | ProbCut, The Idea, Pseudo Code, Multi-ProbCut, ProbCut in Chess (21 code blocks or fragments removed: the model's formulas, the pseudo code and three quotations shown as code); the table of measured spreads between shallow and deep results was read | plan row 6 (probcut): cut when a shallower search clears the bound by a margin; the margin comes from the measured spread, here from Trinity's own count |
| 2026-12-05 | https://www.chessprogramming.org/Late_Move_Reductions | Late Move Reductions, Common Conditions, Uncommon Conditions, Base Reduction, Heuristic Reductions, Reduction Range, Re-searches (no code blocks on the page; the Base Reduction section gives other engines' reduction formulas in its running text: seen, not used) | plan row 9 (lmr-ttcap): "reduce more when hash move is a capture"; the amounts and the capture half are from Trinity's own count |
| 2026-12-06 | https://www.chessprogramming.org/Late_Move_Reductions | Uncommon Conditions, Heuristic Reductions, Reduction Range, Re-searches (no code blocks on the page) | Scout's candidate second-depth (scout/2026-12-06-2.md): the Re-searches section says the re-search depth can follow the result of the reduced search and gives no mechanism |
| 2026-12-07 | https://www.chessprogramming.org/Texel%27s_Tuning_Method | Texel's Tuning Method, Method, Concerns (2 code blocks or fragments removed: the error formula and the pseudo code) | Scout's note on the trainer's scale (scout/2026-12-07-2.md, no candidate): the method fits the scaling constant of the score-to-result curve to the games first and never changes it afterwards |
| 2026-12-07 | https://www.chessprogramming.org/Transposition_Table | Bits Required, Replacement Strategies, Always Replace, Priority by Searched Nodes Count, Priority by Move Ordering Position, Depth-Preferred, Two-tier System, Bucket Systems, Aging (no code blocks on the page) | Scout's count for plan row 10 (scout/2026-12-07-2.md): the rule counted is the page's bucket system (several entries per slot, the new entry overwrites the one with the lowest depth) with its aging (entries of earlier searches go first); the numbers are from Trinity's own CCRL games |
| 2026-12-08 | https://www.chessprogramming.org/Draw_Evaluation | Draw Evaluation, Obvious Draws, Simple Heuristics, Complex Heuristics, One-sided Heuristics (no code blocks on the page) | the endings fault (advisor's note of 7 December): likely-drawn piece sets; "divide a score by a large constant ... when the side nominally ahead has the wrong piece combination"; "a single minor piece should not win against any number of pawns" |
| 2026-12-08 | https://www.chessprogramming.org/Bishops_of_Opposite_Colors | Bishops of Opposite Colors, Scaling down (no code blocks) | the endings fault: "scale down the material value when the pure bishop of opposite colors ending is encountered" |
| 2026-12-08 | https://www.chessprogramming.org/Material | Other Material Considerations, Insufficient Material (one code block on the page, removed; not in these sections) | the endings fault: "penalty for having no pawns, as it makes it more difficult to win the endgame"; "if one side has no pawns left, it needs the equivalent of +4 pawns more material to win"; "trade down bonus that encourages the winning side to trade pieces but no pawns" |
| 2026-12-08 | https://www.chessprogramming.org/Fifty-move_Rule | Fifty-move Rule, Fide Rule, Since July 01, 2014, Temporary Exceptions (11 code blocks or fragments removed: the quoted rule texts) | Scout's trial of a steeper no-progress drift (scout/2026-12-08.md, ruled out): the page states the rule and that a node with the counter at 100 gets the draw score; it describes no fading of the score before that |
| 2026-12-08 | https://www.chessprogramming.org/Draw_Evaluation | Simple Heuristics, Complex Heuristics, One-sided Heuristics (read again; no code blocks on the page) | candidate ending-draws (advisor's note of 8 December, approach 1): the page's pawnless minor-piece sets, "be consistent" when the weaker side has a pawn, a pawn and a bishop against a minor piece "almost certainly drawn" in the named case, "a single minor piece should not win against any number of pawns"; the three kinds and all numbers of the candidate are from Trinity's own games |
