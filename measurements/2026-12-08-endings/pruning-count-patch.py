import sys
root = sys.argv[1]
p = root + "/src/search.rs"
s = open(p).read()
def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)
s = s.replace("\n/// Nudge a history value towards `bonus`", """
pub static CNT: [std::sync::atomic::AtomicU64; 12] = [const { std::sync::atomic::AtomicU64::new(0) }; 12];
#[inline(always)]
fn cnt(i: usize) {
    CNT[i].fetch_add(1, Ordering::Relaxed);
}

/// Nudge a history value towards `bonus`""", 1)
assert "pub static CNT" in s
# 0: negamax nodes past the eval (non-pv, not in check): candidates for RFP/NMP
rep("        if !pv_node && !in_check && excluded.is_none() {\n            // Reverse futility pruning",
    "        if !pv_node && !in_check && excluded.is_none() {\n            cnt(0);\n            // Reverse futility pruning")
# 1: RFP returns
rep("            {\n                return (eval + beta) / 2;\n            }", "            {\n                cnt(1);\n                return (eval + beta) / 2;\n            }")
# 2: NMP tried, 3: NMP cut
rep("                let r = 3 + depth / 3 + ((eval - beta) / tune::NMP_EVAL_DIV()).min(3);", "                cnt(2);\n                let r = 3 + depth / 3 + ((eval - beta) / tune::NMP_EVAL_DIV()).min(3);")
rep("                if score >= beta {\n                    return if score >= TB_BOUND { beta } else { score };", "                if score >= beta {\n                    cnt(3);\n                    return if score >= TB_BOUND { beta } else { score };")
# 4: LMP true, 5: futility true, 6: asked
rep("""        if moves_searched as i32
            >= (tune::LMP_BASE() + tune::LMP_MUL() * depth * depth) / (100 * (2 - i32::from(improving)))
        {
            return true;
        }""", """        cnt(6);
        if moves_searched as i32
            >= (tune::LMP_BASE() + tune::LMP_MUL() * depth * depth) / (100 * (2 - i32::from(improving)))
        {
            cnt(4);
            return true;
        }""")
rep("        !in_check && lmr_depth <= 8 && eval + tune::FUT_BASE() + tune::FUT_MUL() * lmr_depth <= alpha\n",
    "        let f = !in_check && lmr_depth <= 8 && eval + tune::FUT_BASE() + tune::FUT_MUL() * lmr_depth <= alpha;\n        if f {\n            cnt(5);\n        }\n        f\n")
# 7: singular searches, 8: extensions
rep("                    let s_beta = tt_score - depth * tune::SE_MUL() / 16;", "                    cnt(7);\n                    let s_beta = tt_score - depth * tune::SE_MUL() / 16;")
rep("                    if s_score < s_beta {\n                        extension = 1;", "                    if s_score < s_beta {\n                        cnt(8);\n                        extension = 1;")
# 9: aspiration re-searches
rep("                if score <= alpha {\n                    beta = (alpha + beta) / 2;", "                if score <= alpha {\n                    cnt(9);\n                    beta = (alpha + beta) / 2;")
rep("                } else if score >= beta {\n                    beta = (score + delta).min(INF);", "                } else if score >= beta {\n                    cnt(9);\n                    beta = (score + delta).min(INF);")
# 10: qsearch calls
rep("    fn qsearch(&mut self, b: &Board, mut alpha: i32, beta: i32, ply: usize) -> i32 {\n", "    fn qsearch(&mut self, b: &Board, mut alpha: i32, beta: i32, ply: usize) -> i32 {\n        cnt(10);\n")
# 11: all negamax calls
i = s.index("    fn negamax(")
j = s.index("{\n", s.index(") -> i32", i)) + 2
s = s[:j] + "        cnt(11);\n" + s[j:]
open(p, "w").write(s)
p = root + "/src/uci.rs"
u = open(p).read()
old = '            Some("quit") => return false,'
assert u.count(old) == 1
u = u.replace(old, old + '\n            Some("counts") => {\n                let v: Vec<String> = crate::search::CNT.iter().map(|c| c.load(std::sync::atomic::Ordering::Relaxed).to_string()).collect();\n                println!("counts {}", v.join(" "));\n            }')
open(p, "w").write(u)
