import sys,re
d,what=sys.argv[1],sys.argv[2];p=d+'/src/search.rs';t=open(p).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a)
    t=t.replace(a,b)
if 'near' in what:
    r("    cont_hist: Box<ContHistory>,\n","    cont_hist: Box<ContHistory>,\n    /// Quiet moves near the root: one table for each of the first four\n    /// plies, emptied at the start of every search.\n    near_root: Box<[[[i16; 64]; 64]; 4]>,\n")
    r("            cont_hist: zeroed_box(),\n","            cont_hist: zeroed_box(),\n            near_root: zeroed_box(),\n")
    r("            + self.cont_score(ply, 2, piece, m.to())\n    }","            + self.cont_score(ply, 2, piece, m.to())\n            + if ply < 4 { i32::from(self.near_root[ply][m.from()][m.to()]) } else { 0 }\n    }")
    r("            apply_bonus(&mut self.history[b.stm][danger][m.from()][m.to()], delta);\n","            apply_bonus(&mut self.history[b.stm][danger][m.from()][m.to()], delta);\n            if ply < 4 {\n                apply_bonus(&mut self.near_root[ply][m.from()][m.to()], delta);\n            }\n")
    r("        *self.root_nodes = [[0; 64]; 64];\n","        *self.root_nodes = [[0; 64]; 64];\n        *self.near_root = [[[0; 64]; 64]; 4];\n")
if 'split' in what:
    r("type ContHistory = [[[[i16; 64]; 12]; 64]; 12];","type ContHistory = [[[[[i16; 64]; 12]; 64]; 12]; 2];")
    r("self.cont_hist[f.piece as usize]","self.cont_hist[usize::from(f.mv.is_noisy())][f.piece as usize]",2)
open(p,'w').write(t)
