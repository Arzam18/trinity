import sys
p=sys.argv[1]+'/src/search.rs';t=open(p).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a)
    t=t.replace(a,b)
r("    root_nodes: Box<[[u64; 64]; 64]>,\n","    root_nodes: Box<[[u64; 64]; 64]>,\n    seed: u64,\n    probing: bool,\n    log: Option<std::fs::File>,\n")
r("            root_nodes: zeroed_box(),\n","            root_nodes: zeroed_box(),\n            seed: 88172645463325252,\n            probing: false,\n            log: std::env::var(\"FACTS\").ok().map(|p| std::fs::File::create(p).unwrap()),\n")
r("            self.shared.tt.store(b.hash, best_move, score_to_tt(best_score, ply), raw_eval, depth, bound);\n","""            self.shared.tt.store(b.hash, best_move, score_to_tt(best_score, ply), raw_eval, depth, bound);
            if !pv_node && !in_check && self.log.is_some() && !self.probing && best_score.abs() < 2000 {
                self.seed ^= self.seed << 13;
                self.seed ^= self.seed >> 7;
                self.seed ^= self.seed << 17;
                if self.seed % (if depth >= 6 { 128 } else { 1024 }) == 0 {
                    self.probing = true;
                    let deep = self.negamax(b, best_score - 1500, best_score + 1500, depth + 2, ply, false, Move::NONE);
                    self.probing = false;
                    if !self.stopped() {
                        use std::io::Write;
                        let edge = if best_score >= beta { beta } else { orig_alpha };
                        let _ = writeln!(self.log.as_mut().unwrap(), "{} {depth} {} {} {} {moves_searched} {}", i32::from(best_score >= beta), best_score - edge, deep - edge, static_eval - edge, i32::from(best_move.is_noisy()));
                    }
                }
            }
""")
open(p,'w').write(t)
