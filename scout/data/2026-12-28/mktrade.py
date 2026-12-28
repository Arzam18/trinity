import sys
p=sys.argv[1]+'/src/search.rs';t=open(p).read();new='fn look_after' in t
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a)
    t=t.replace(a,b)
r("    root_nodes: Box<[[u64; 64]; 64]>,\n","    root_nodes: Box<[[u64; 64]; 64]>,\n    seed: u64,\n    probing: bool,\n    red: [i32; MAX_PLY + 2],\n    log: Option<std::fs::File>,\n")
r("            root_nodes: zeroed_box(),\n","            root_nodes: zeroed_box(),\n            seed: 88172645463325252,\n            probing: false,\n            red: [0; MAX_PLY + 2],\n            log: std::env::var(\"FACTS\").ok().map(|p| std::fs::File::create(p).unwrap()),\n")
r("            if moves_searched == 1 {\n","            self.red[ply + 1] = 0;\n            if moves_searched == 1 {\n")
look="-self.look_after(&child, ply + 1) - static_eval" if new else "{ let raw = self.evaluate(&child, ply + 1); -self.corrected_eval(&child, raw) - static_eval }"
r("                score = -self.negamax(&child, -alpha - 1, -alpha, new_depth - r, ply + 1, true, Move::NONE);\n                if score > alpha && r > 0 {","""                let mut line = String::new();
                if r > 0 && self.log.is_some() && !self.probing {
                    self.seed ^= self.seed << 13;
                    self.seed ^= self.seed >> 7;
                    self.seed ^= self.seed << 17;
                    let one_in = if depth >= 9 { 48 } else if depth >= 6 { 128 } else { 512 };
                    if self.seed % one_in == 0 {
                        let delta = ((self.seed >> 24) % 3) as i32 - 1;
                        let nr = (r + delta).clamp(0, (new_depth - 1).max(0));
                        let change = if in_check || child.in_check() { 9999 } else { LOOK };
                        let hist = if quiet { self.quiet_score(b, m, ply) } else { i32::from(*self.capture_entry(b, m)) };
                        let killer = m == self.killers[ply][0] || m == self.killers[ply][1];
                        line = format!("{depth} {r} {delta} {} {moves_searched} {} {} {} {} {} {} {} {} {hist} {change} {} {} {} {} {} {} {}",
                            nr - r, i32::from(quiet), i32::from(pv_node), i32::from(cut_node), i32::from(improving), i32::from(opponent_worse), i32::from(unsure), i32::from(in_check), i32::from(child.in_check()),
                            if in_check { 9999 } else { static_eval - alpha }, i32::from(ply > 0 && self.frames[ply - 1].mv.is_noisy()), self.red[ply].min(9), i32::from(killer), i32::from(b.see_ge(m, 0)), self.danger_of(m, ply),
                            i32::from(!tt_move.is_none()) + i32::from(!tt_move.is_none() && tt_move.is_noisy()));
                        r = nr;
                    }
                }
                let start_nodes = self.nodes;
                self.red[ply + 1] = r;
                score = -self.negamax(&child, -alpha - 1, -alpha, new_depth - r, ply + 1, true, Move::NONE);
                self.red[ply + 1] = 0;
                if !line.is_empty() && !self.stopped() {
                    // What this choice costs, the second search included if
                    // the short one came back above the target; then, if it
                    // did not, whether a full search would have.
                    self.probing = true;
                    let first = self.nodes - start_nodes;
                    let high = score > alpha;
                    let full = if high && r == 0 { score } else { -self.negamax(&child, -alpha - 1, -alpha, new_depth, ply + 1, !cut_node, Move::NONE) };
                    let all = self.nodes - start_nodes;
                    self.probing = false;
                    if !self.stopped() {
                        use std::io::Write;
                        let _ = writeln!(self.log.as_mut().unwrap(), "{line} {first} {} {} {}", if high { all } else { first }, i32::from(high), i32::from(full > alpha));
                    }
                }
                if score > alpha && r > 0 {""".replace("LOOK",look))
open(p,'w').write(t)
