import sys
p=sys.argv[1]+'/src/search.rs';t=open(p).read();k=sys.argv[2]
a="""                return s;
            }
        }

        // Endgame tablebases"""
assert t.count(a)==1
t=t.replace(a,"""                // The position ends here on a stored result. Its quiet move has
                // just proved itself once more: it gets the same credit in the
                // history tables as one that was searched.
                if s >= beta && !tt_move.is_none() && !tt_move.is_noisy() && b.piece_at(tt_move.from()) != NO_PIECE && (b.piece_at(tt_move.from()) as usize >= 6) == (b.stm as usize == 1) {
                    self.danger[ply] = b.attacked_by(b.stm ^ 1);
                    let bonus = history_bonus(depth.min(i32::from(e.depth))) / DIV;
                    let piece = b.piece_at(tt_move.from());
                    let danger = self.danger_of(tt_move, ply);
                    apply_bonus(&mut self.history[b.stm][danger][tt_move.from()][tt_move.to()], bonus);
                    for back in [1, 2] {
                        if ply >= back {
                            let f = self.frames[ply - back];
                            if f.piece != NO_PIECE {
                                apply_bonus(&mut self.cont_hist[f.piece as usize][f.mv.to()][piece as usize][tt_move.to()], bonus);
                            }
                        }
                    }
                }
                return s;
            }
        }

        // Endgame tablebases""".replace('DIV',k))
open(p,'w').write(t)
