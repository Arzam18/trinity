import sys
p=sys.argv[1]+'/src/search.rs';t=open(p).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a)
    t=t.replace(a,b)
r("    root_nodes: Box<[[u64; 64]; 64]>,\n","    root_nodes: Box<[[u64; 64]; 64]>,\n    seed: u64,\n    probing: bool,\n    cuts: [u64; 4],\n    log: Option<std::fs::File>,\n")
r("            root_nodes: zeroed_box(),\n","            root_nodes: zeroed_box(),\n            seed: 88172645463325252,\n            probing: false,\n            cuts: [0; 4],\n            log: std::env::var(\"FACTS\").ok().map(|p| std::fs::File::create(p).unwrap()),\n")
# 1: how many nodes end at once on a stored result, with which move
r("""                return s;
            }
        }

        // Endgame tablebases""","""                if s >= beta { self.cuts[if tt_move.is_none() { 0 } else if tt_move.is_noisy() { 1 } else { 2 }] += 1; }
                return s;
            }
        }

        // Endgame tablebases""")
r("            let bonus = history_bonus(depth);\n            if best_move.is_noisy() {","            if !best_move.is_noisy() { self.cuts[3] += 1; }\n            let bonus = history_bonus(depth);\n            if best_move.is_noisy() {")
# 2: the reduction before it is cut off at zero
r("            let mut score;\n            if moves_searched == 1 {","            let mut raw_r = 99;\n            let mut score;\n            if moves_searched == 1 {")
r("                    r = r.clamp(0, (new_depth - 1).max(0));\n","                    raw_r = r;\n                    r = r.clamp(0, (new_depth - 1).max(0));\n")
r("            self.unmake();\n            if root {","""            if self.log.is_some() && !self.probing && !self.stopped() {
                self.seed ^= self.seed << 13;
                self.seed ^= self.seed >> 7;
                self.seed ^= self.seed << 17;
                use std::io::Write;
                if raw_r < 2 && depth >= 3 && self.seed % (if depth >= 7 { 32 } else { 256 }) == 0 {
                    let cost = self.nodes - nodes_before;
                    let n0 = self.nodes;
                    self.probing = true;
                    let more = -self.negamax(&child, -alpha - 1, -alpha, new_depth + 1, ply + 1, !cut_node, Move::NONE);
                    self.probing = false;
                    if !self.stopped() {
                        let extra = self.nodes - n0;
                        let _ = writeln!(self.log.as_mut().unwrap(), "R {depth} {raw_r} {} {moves_searched} {} {} {cost} {extra}", i32::from(quiet), i32::from(score > alpha), i32::from(more > alpha));
                    }
                } else if !quiet && !root && !in_check && !child.in_check() && depth <= 9 && (self.seed >> 20) % 64 == 0 && alpha.abs() < 2000 {
                    let cap = b.captured_piece(m);
                    let v = if cap == NO_PIECE { 0 } else { crate::board::SEE_VALUES[piece_type(cap)] };
                    let _ = writeln!(self.log.as_mut().unwrap(), "C {depth} {} {moves_searched} {} {} {}", eval + v - alpha, i32::from(pv_node), i32::from(score > alpha), self.nodes - nodes_before);
                }
            }
            self.unmake();
            if root {""")
r("        self.flush_nodes();\n        result\n    }","        self.flush_nodes();\n        if let Some(f) = self.log.as_mut() {\n            use std::io::Write;\n            let _ = writeln!(f, \"H {} {} {} {}\", self.cuts[0], self.cuts[1], self.cuts[2], self.cuts[3]);\n        }\n        result\n    }")
open(p,'w').write(t)
