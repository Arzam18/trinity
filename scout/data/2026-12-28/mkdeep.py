import sys
p=sys.argv[1];t=open(p).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a)
    t=t.replace(a,b)
r("    root_nodes: Box<[[u64; 64]; 64]>,\n","    root_nodes: Box<[[u64; 64]; 64]>,\n    seed: u64,\n    probing: bool,\n    red: [i32; MAX_PLY + 2],\n    threat: [Move; MAX_PLY + 2],\n    log: Option<std::fs::File>,\n")
r("            root_nodes: zeroed_box(),\n","            root_nodes: zeroed_box(),\n            seed: 88172645463325252,\n            probing: false,\n            red: [0; MAX_PLY + 2],\n            threat: [Move::NONE; MAX_PLY + 2],\n            log: std::env::var(\"FACTS\").ok().map(|p| std::fs::File::create(p).unwrap()),\n")
r("        self.killers[ply + 1] = [Move::NONE; 2];\n","        self.killers[ply + 1] = [Move::NONE; 2];\n        self.threat[ply] = Move::NONE;\n")
r("                if score >= beta {\n                    return if score >= TB_BOUND { beta } else { score };","                if score < beta {\n                    if let Some(e) = self.shared.tt.probe(nb.hash) { self.threat[ply] = e.mv; }\n                }\n                if score >= beta {\n                    return if score >= TB_BOUND { beta } else { score };")
r("            if moves_searched == 1 {\n","            self.red[ply + 1] = 0;\n            if moves_searched == 1 {\n")
r("                score = -self.negamax(&child, -alpha - 1, -alpha, new_depth - r, ply + 1, true, Move::NONE);\n                if score > alpha && r > 0 {","""                let mut line = String::new();
                if r > 0 && self.log.is_some() && !self.probing {
                    self.seed ^= self.seed << 13;
                    self.seed ^= self.seed >> 7;
                    self.seed ^= self.seed << 17;
                    let one_in = if depth >= 12 { 2 } else if depth >= 10 { 8 } else if depth >= 8 { 64 } else { 4096 };
                    if self.seed % one_in == 0 {
                        let piece = b.piece_at(m.from());
                        let change = if in_check || child.in_check() { 9999 } else { -self.look_after(&child, ply + 1) - static_eval };
                        let th = self.threat[ply];
                        let th_cap = !th.is_none() && b.piece_at(th.to()) != NO_PIECE;
                        let (h0, h1, h2) = if quiet { (i32::from(self.history[b.stm][self.danger_of(m, ply)][m.from()][m.to()]), self.cont_score(ply, 1, piece, m.to()), self.cont_score(ply, 2, piece, m.to())) } else { (i32::from(*self.capture_entry(b, m)), 0, 0) };
                        let killer = m == self.killers[ply][0] || m == self.killers[ply][1];
                        line = format!("{depth} {r} {moves_searched} {} {} {} {} {} {} {} {} {h0} {h1} {h2} {change} {} {} {} {} {} {} {} {} {} {} {ply} {} {}",
                            i32::from(quiet), i32::from(pv_node), i32::from(cut_node), i32::from(improving), i32::from(opponent_worse), i32::from(unsure), i32::from(in_check), i32::from(child.in_check()),
                            if in_check { 9999 } else { static_eval - alpha }, if in_check { 9999 } else { eval - alpha }, i32::from(th_cap), i32::from(th_cap && th.to() == m.from()), i32::from(ply > 0 && self.frames[ply - 1].mv.is_noisy()), self.red[ply].min(9), i32::from(killer),
                            i32::from(b.see_ge(m, 0)), self.danger_of(m, ply), piece_type(piece), i32::from(alpha > orig_alpha), tt_entry.map_or(-1, |e| i32::from(e.depth)));
                    }
                }
                self.red[ply + 1] = r;
                score = -self.negamax(&child, -alpha - 1, -alpha, new_depth - r, ply + 1, true, Move::NONE);
                self.red[ply + 1] = 0;
                if !line.is_empty() && !self.stopped() {
                    self.probing = true;
                    let n0 = self.nodes;
                    let full = -self.negamax(&child, -alpha - 1, -alpha, new_depth, ply + 1, !cut_node, Move::NONE);
                    let cost = self.nodes - n0;
                    self.probing = false;
                    if !self.stopped() {
                        use std::io::Write;
                        let _ = writeln!(self.log.as_mut().unwrap(), "{line} {} {cost} {} {}", (score - alpha).clamp(-3000, 3000), i32::from(score > alpha), i32::from(full > alpha));
                    }
                }
                if score > alpha && r > 0 {""")
open(p,'w').write(t)
