//! Alpha-beta search.
//!
//! Overview for readers new to chess programming:
//! - *Iterative deepening*: search depth 1, then 2, 3, ... until time runs
//!   out; each iteration's results make the next one faster.
//! - *Principal variation search (PVS)*: assume the first move is best and
//!   prove the others worse with cheap "null window" searches.
//! - *Pruning / reductions*: skip or search less deeply the moves and
//!   positions that are very unlikely to matter (null move, futility,
//!   late-move reductions, ...). Every such idea must be confirmed by SPRT
//!   testing before it is kept.
//! - *Quiescence search*: at the end of the main search, keep looking at
//!   captures so we never evaluate a position in the middle of a trade.

use std::sync::Arc;
use std::sync::atomic::{AtomicBool, AtomicU64, Ordering};
use std::time::Instant;

use crate::board::Board;
use crate::eval;
use crate::movegen;
use crate::nnue::{self, AccPair, Network, RefreshCache};
use crate::tt::*;
use crate::tune;
use crate::types::*;

pub const MAX_PLY: usize = 128;
pub const INF: i32 = 32_000;
pub const MATE: i32 = 31_000;
/// Scores beyond this are "mate in N".
pub const MATE_BOUND: i32 = MATE - 2 * MAX_PLY as i32;
/// Tablebase win (minus the ply), kept below the mate range.
pub const TB_WIN: i32 = MATE_BOUND - 1 - MAX_PLY as i32;
/// Scores beyond this are tablebase wins or mates (adjusted by ply in the TT).
pub const TB_BOUND: i32 = TB_WIN - MAX_PLY as i32;

/// What the GUI (or datagen/bench) asked for.
#[derive(Clone, Default)]
pub struct Limits {
    pub depth: Option<i32>,
    /// Hard node limit (`go nodes`).
    pub nodes: Option<u64>,
    /// Soft node limit: finish the current iteration, then stop (datagen).
    pub soft_nodes: Option<u64>,
    pub movetime: Option<u64>,
    pub time: Option<u64>,
    pub inc: u64,
    pub movestogo: Option<u64>,
    pub infinite: bool,
    pub move_overhead: u64,
    /// Print the score the search plays by, not the ending-corrected one
    /// (UCI option RawScore).
    pub raw_score: bool,
}

/// State shared by all search threads.
pub struct Shared {
    pub tt: TranspositionTable,
    pub stop: AtomicBool,
    pub nodes: AtomicU64,
}

impl Shared {
    pub fn new(hash_mb: usize) -> Arc<Shared> {
        Arc::new(Shared {
            tt: TranspositionTable::new(hash_mb),
            stop: AtomicBool::new(false),
            nodes: AtomicU64::new(0),
        })
    }
}

#[derive(Clone, Copy)]
struct Frame {
    static_eval: i32,
    /// Move played from this ply (NONE for a null move) and the piece moved.
    mv: Move,
    piece: Piece,
}

impl Default for Frame {
    fn default() -> Self {
        Frame { static_eval: -INF, mv: Move::NONE, piece: NO_PIECE }
    }
}

/// [colour][danger][from][to]. "Danger" keeps apart the cases one table
/// would mix up: 2 when the opponent attacks the square the piece leaves,
/// plus 1 when it attacks the square the piece goes to.
type History = [[[[i16; 64]; 64]; 4]; 2];
type ContHistory = [[[[i16; 64]; 12]; 64]; 12]; // [prev piece][prev to][piece][to]
type CaptHistory = [[[i16; 6]; 64]; 12]; // [piece][to][captured type]

/// Heap-allocate a zeroed value (these tables are too big for the stack).
fn zeroed_box<T>() -> Box<T> {
    unsafe {
        let layout = std::alloc::Layout::new::<T>();
        let ptr = std::alloc::alloc_zeroed(layout) as *mut T;
        if ptr.is_null() {
            std::alloc::handle_alloc_error(layout);
        }
        Box::from_raw(ptr)
    }
}

const HISTORY_MAX: i32 = 16_384;

/// Correction history: per side to move and pawn structure, a running
/// average of how far the search result differed from the static eval.
/// Values are stored in units of 1/CORR_GRAIN centipawns.
const CORR_SIZE: usize = 16_384;
const CORR_GRAIN: i32 = 256;
const CORR_WEIGHT_SCALE: i32 = 256;
const CORR_MAX: i32 = CORR_GRAIN * 32;

/// ProbCut (test #148, shelf bundle of 22 December 2026): tried from this
/// depth on (its check search is 4 plies less deep), a capture must stay
/// this far above beta.
const PROBCUT_MIN_DEPTH: i32 = 5;
const PROBCUT_MARGIN: i32 = 150;

/// Second-search depth (test #157, shelf bundle): the second search after a
/// reduced one came back above alpha goes one ply deeper when it came back above by
/// more than SECOND_DEEP, and stops one ply short of full depth when above
/// by SECOND_SHORT or less after a reduction of three plies or more
/// (Scout's counts, 6 December 2026).
const SECOND_DEEP: i32 = 150;
const SECOND_SHORT: i32 = 20;
/// After-look (Scout's counts, 26 December 2026): a late quiet move is
/// reduced one ply more when our evaluation right after it is lower by
/// LOOK_DROP or more, and one ply less when it fell by less than LOOK_KEEP.
const LOOK_DROP: i32 = 100;
const LOOK_KEEP: i32 = 20;

/// Ending scale (test #145, shelf bundle). With 13 pieces or fewer, shrink a SMALL
/// evaluation and leave a large one alone: e' = e * (k + (1 - k) * min(|e|,
/// W) / W). Shape and numbers are Scout's, fitted on Trinity's own games
/// (scout/2026-12-03.md, scout/ending-scale-fit.py): with few pieces a plus
/// under about +1.4 wins far less often than the same number in the
/// middlegame, while a large plus wins as often. The published principle,
/// an evaluation weighted by how much material is left: Chess Programming
/// Wiki, Tapered Eval (https://www.chessprogramming.org/Tapered_Eval).
#[inline(always)]
fn ending_scale(e: i32, pieces: u32) -> i32 {
    let (k, w) = match pieces {
        0..=5 => (25, 600),
        6..=9 => (25, 300),
        10..=13 => (35, 200),
        _ => return e,
    };
    let a = e.abs().min(w);
    e * (k * w + (100 - k) * a) / (100 * w)
}

/// Table for the PRINTED score in endings: (LOW, HIGH) factors in
/// hundredths by the pawns of the side the score favours (none, 1, 2, 3,
/// 4 or more).
const SHOWN_UP_TO_9: [(i32, i32); 5] = [(15, 50), (20, 65), (25, 75), (30, 90), (35, 95)];
const SHOWN_10_TO_13: [(i32, i32); 5] = [(40, 70), (50, 80), (55, 85), (55, 90), (45, 100)];
/// A plus of this size or more gets the HIGH factor.
const SHOWN_FULL_AT: i32 = 400;
const LIGHT_SQUARES: Bitboard = 0x55AA_55AA_55AA_55AA;

/// The score Trinity shows for a position, given the score her search
/// plays by. With few pieces left a plus wins less often than the same
/// number in the middlegame, and the less so the fewer pawns the stronger
/// side has (measured on her own games, 8 December 2026:
/// measurements/2026-12-08-endings). So the number shown is multiplied by
/// a factor that rises from LOW for a tiny plus to HIGH at +4.00, read
/// from a table by the pieces on the board and the pawns of the side the
/// score favours; bishops of opposite colour with nothing but pawns have
/// their own pair. Only the printed number changes: the search, the hash
/// table and every move use the score as it was (putting the same table
/// inside the search was tested and did not make her play better). The
/// published principles: Chess Programming Wiki, Material, Draw
/// Evaluation and Bishops of Opposite Colors.
pub fn shown_score(score: i32, root: &Board) -> i32 {
    let pieces = root.occupied().count_ones();
    if pieces > 20 {
        return score;
    }
    let bishops = root.pieces[BISHOP];
    let opposite_bishops_alone = (root.pieces[KNIGHT] | root.pieces[ROOK] | root.pieces[QUEEN]) == 0
        && (bishops & root.colors[WHITE]).count_ones() == 1
        && (bishops & root.colors[BLACK]).count_ones() == 1
        && (bishops & LIGHT_SQUARES).count_ones() == 1;
    let (low, high) = if opposite_bishops_alone {
        match pieces {
            0..=9 => (10, 55),
            10..=13 => (10, 60),
            _ => (25, 60),
        }
    } else if pieces <= 13 {
        let favoured = if score >= 0 { root.stm } else { root.stm ^ 1 };
        let pawns = (root.pieces[PAWN] & root.colors[favoured]).count_ones().min(4) as usize;
        if pieces <= 9 { SHOWN_UP_TO_9[pawns] } else { SHOWN_10_TO_13[pawns] }
    } else {
        return score;
    };
    let size = score.abs().min(SHOWN_FULL_AT);
    // The factor in 1/40000: low at 0, high at SHOWN_FULL_AT.
    let factor = low * SHOWN_FULL_AT + (high - low) * size;
    (i64::from(score) * i64::from(factor) / i64::from(100 * SHOWN_FULL_AT)) as i32
}

/// The `score` part of an info line. Mates and tablebase results are
/// printed as they are; `raw` (UCI option RawScore) prints every score as
/// the search has it.
fn score_text(score: i32, root: &Board, raw: bool) -> String {
    if score.abs() >= MATE_BOUND {
        let plies = MATE - score.abs();
        let moves = (plies + 1) / 2;
        format!("mate {}", if score > 0 { moves } else { -moves })
    } else if raw || score.abs() >= TB_BOUND {
        format!("cp {score}")
    } else {
        format!("cp {}", shown_score(score, root))
    }
}

/// Nudge a history value towards `bonus` while keeping it in range.
#[inline(always)]
fn apply_bonus(entry: &mut i16, bonus: i32) {
    let e = i32::from(*entry);
    *entry = (e + bonus - e * bonus.abs() / HISTORY_MAX) as i16;
}

#[inline(always)]
fn history_bonus(depth: i32) -> i32 {
    (tune::HIST_MUL() * depth - tune::HIST_SUB()).min(tune::HIST_MAX())
}

/// Late-move-reduction table: [noisy/quiet][depth][moves searched].
fn init_lmr(lmr: &mut [[[i32; 64]; 64]; 2]) {
    let (nb, nd) = (f64::from(tune::LMR_NOISY_BASE()) / 100.0, f64::from(tune::LMR_NOISY_DIV()) / 100.0);
    let (qb, qd) = (f64::from(tune::LMR_QUIET_BASE()) / 100.0, f64::from(tune::LMR_QUIET_DIV()) / 100.0);
    for d in 1..64 {
        for m in 1..64 {
            let l = (d as f64).ln() * (m as f64).ln();
            lmr[0][d][m] = (nb + l / nd) as i32; // noisy moves
            lmr[1][d][m] = (qb + l / qd) as i32; // quiet moves
        }
    }
}

/// The moves of one node with their ordering scores. Scores are only
/// written for existing moves, so nothing is cleared up front.
/// Ordering score of a quiet move not scored yet (see `score_moves`).
const QUIET_PENDING: i32 = 600_000_000;
/// Lazy scoring (test #40, shelf bundle): ordering score of every move but
/// the hash move until the hash move has been searched (most nodes with one
/// end right there).
const REST_PENDING: i32 = 1_500_000_000;

struct ScoredMoves {
    list: MoveList,
    scores: [std::mem::MaybeUninit<i32>; 256],
}

impl ScoredMoves {
    #[inline(always)]
    fn new(list: MoveList) -> Self {
        ScoredMoves { list, scores: [std::mem::MaybeUninit::uninit(); 256] }
    }

    #[inline(always)]
    fn len(&self) -> usize {
        self.list.len()
    }

    #[inline(always)]
    fn score(&self, i: usize) -> i32 {
        debug_assert!(i < self.len());
        // SAFETY: `score_moves` writes a score for every move in the list.
        unsafe { self.scores[i].assume_init() }
    }

    /// Remove the quiet moves after position `i` (they will all be pruned),
    /// keeping the order of the rest, so later picks scan fewer moves.
    #[inline(always)]
    fn drop_quiets_after(&mut self, i: usize) {
        let mut k = i + 1;
        for j in i + 1..self.len() {
            if self.list[j].is_noisy() {
                self.list.swap(k, j);
                self.scores.swap(k, j);
                k += 1;
            }
        }
        self.list.truncate(k);
    }

    /// Selection sort step: bring the best remaining move to position `i`.
    #[inline(always)]
    fn pick(&mut self, i: usize) -> Move {
        let mut best_i = i;
        let mut best = self.score(i);
        for j in i + 1..self.len() {
            let s = self.score(j);
            if s > best {
                best = s;
                best_i = j;
            }
        }
        self.scores.swap(i, best_i);
        self.list.swap(i, best_i);
        self.list[i]
    }
}

pub struct SearchResult {
    pub best_move: Move,
    pub score: i32,
}

/// One search thread's private state.
pub struct Searcher {
    pub shared: Arc<Shared>,
    pub id: usize,
    /// Suppress UCI output (bench, datagen, helper threads).
    pub silent: bool,
    pub nodes: u64,
    unflushed: u64,
    seldepth: usize,
    limits: Limits,
    start: Instant,
    soft_ms: u64,
    hard_ms: u64,
    /// Sudden death with the clock under 10 increments: keep a reserve.
    low_clock: bool,
    root_depth: i32,

    history: Box<History>,
    cont_hist: Box<ContHistory>,
    capt_hist: Box<CaptHistory>,
    corr_hist: Box<[[i32; CORR_SIZE]; 2]>,
    /// Like `corr_hist`, keyed by each side's non-pawn pieces:
    /// [side to move][colour of the pieces][key].
    non_pawn_corr: Box<[[[i32; CORR_SIZE]; 2]; 2]>,
    killers: [[Move; 2]; MAX_PLY + 2],
    /// The squares the opponent attacks, at each ply of the search path
    /// (set before a node's quiet moves are scored).
    danger: [Bitboard; MAX_PLY + 2],
    counters: Box<[[Move; 64]; 12]>,
    frames: [Frame; MAX_PLY + 2],
    /// Hashes of earlier positions (game + search path) for repetition checks.
    pub keys: Vec<u64>,
    pv: Box<[[Move; MAX_PLY + 1]; MAX_PLY + 1]>,
    pv_len: [usize; MAX_PLY + 1],
    net: Option<&'static Network>,
    /// Accumulators for each ply of the current search path.
    acc: Box<[AccPair; MAX_PLY + 2]>,
    /// Which slot of `acc` holds the accumulators of the node at each ply:
    /// its own slot after a move, the parent's slot after a null move (the
    /// pieces have not changed, so nothing is copied).
    acc_slot: [usize; MAX_PLY + 2],
    /// Accumulators kept per king bucket, for cheap rebuilds.
    refresh_cache: Option<Box<RefreshCache>>,
    lmr: Box<[[[i32; 64]; 64]; 2]>,
    /// The position evaluated last by the look after a late quiet move
    /// (hash key and fifty-move counter) and its evaluation, so that the
    /// search of that position does not ask the network again.
    looked_at: (u64, i32),
    looked_eval: i32,
    /// Nodes spent below each root move (by from/to), for time management.
    root_nodes: Box<[[u64; 64]; 64]>,
}

impl Searcher {
    pub fn new(shared: Arc<Shared>, id: usize) -> Searcher {
        let mut lmr: Box<[[[i32; 64]; 64]; 2]> = zeroed_box();
        init_lmr(&mut lmr);
        let net = nnue::network();
        Searcher {
            shared,
            id,
            silent: id != 0,
            nodes: 0,
            unflushed: 0,
            seldepth: 0,
            limits: Limits::default(),
            start: Instant::now(),
            soft_ms: u64::MAX,
            low_clock: false,
            hard_ms: u64::MAX,
            root_depth: 0,
            history: zeroed_box(),
            cont_hist: zeroed_box(),
            capt_hist: zeroed_box(),
            corr_hist: zeroed_box(),
            non_pawn_corr: zeroed_box(),
            killers: [[Move::NONE; 2]; MAX_PLY + 2],
            danger: [0; MAX_PLY + 2],
            counters: zeroed_box(),
            frames: [Frame::default(); MAX_PLY + 2],
            keys: Vec::with_capacity(1024),
            pv: zeroed_box(),
            pv_len: [0; MAX_PLY + 1],
            net,
            acc: zeroed_box(),
            acc_slot: [0; MAX_PLY + 2],
            refresh_cache: net.map(RefreshCache::new),
            lmr,
            looked_at: (0, -1),
            looked_eval: 0,
            root_nodes: zeroed_box(),
        }
    }

    /// Forget everything learned (UCI `ucinewgame`).
    pub fn clear(&mut self) {
        self.history = zeroed_box();
        self.cont_hist = zeroed_box();
        self.capt_hist = zeroed_box();
        self.corr_hist = zeroed_box();
        self.non_pawn_corr = zeroed_box();
        self.counters = zeroed_box();
        self.killers = [[Move::NONE; 2]; MAX_PLY + 2];
    }

    fn setup_time(&mut self, stm_time: Option<u64>) {
        let l = &self.limits;
        self.soft_ms = u64::MAX;
        self.hard_ms = u64::MAX;
        self.low_clock = false;
        if let Some(mt) = l.movetime {
            // Fixed time per move: use all of it (only the hard limit applies).
            self.hard_ms = mt.saturating_sub(l.move_overhead).max(1);
        } else if let Some(time) = stm_time {
            let t = time.saturating_sub(l.move_overhead).max(1);
            // With the clock under 10 increments (1 s without increment),
            // spend only half the increment so the clock settles at about
            // 1 s instead of a few tenths, where a short delay on a busy
            // machine loses on time.
            self.low_clock = l.movestogo.is_none() && t < if l.inc > 0 { 10 * l.inc } else { 1000 };
            let inc_part = if self.low_clock { l.inc / 2 } else { l.inc * 3 / 4 };
            let base = match l.movestogo {
                Some(mtg) => t / (mtg.clamp(1, 50) + 1) + inc_part,
                // A twentieth of the clock a move (25 until December 2026):
                // her tournament games left time unused that her opponents
                // spent between moves 16 and 80.
                None => t / 20 + inc_part,
            };
            self.soft_ms = base.min(t / 2).max(1);
            self.hard_ms = (base * 3).min(t * 3 / 5).max(1);
        }
    }

    fn elapsed_ms(&self) -> u64 {
        self.start.elapsed().as_millis() as u64
    }

    /// Called at every node. Flushes node counts and, on the main thread,
    /// enforces the hard time and node limits.
    #[inline(always)]
    fn should_stop(&mut self) -> bool {
        self.nodes += 1;
        self.unflushed += 1;
        if self.unflushed >= 1024 {
            self.shared.nodes.fetch_add(self.unflushed, Ordering::Relaxed);
            self.unflushed = 0;
            if self.id == 0 && self.root_depth > 1 {
                let over_time = self.elapsed_ms() >= self.hard_ms;
                let over_nodes = self.limits.nodes.is_some_and(|n| self.shared.nodes.load(Ordering::Relaxed) >= n);
                if over_time || over_nodes {
                    self.shared.stop.store(true, Ordering::Relaxed);
                }
            }
        }
        self.root_depth > 1 && self.shared.stop.load(Ordering::Relaxed)
    }

    fn flush_nodes(&mut self) {
        self.shared.nodes.fetch_add(self.unflushed, Ordering::Relaxed);
        self.unflushed = 0;
    }

    #[inline(always)]
    fn stopped(&self) -> bool {
        self.root_depth > 1 && self.shared.stop.load(Ordering::Relaxed)
    }

    fn evaluate(&self, b: &Board, ply: usize) -> i32 {
        let raw = match self.net {
            // The network's output in hundredths (wdl25: its evals are about
            // 15% smaller than Control2's, so 120; tuned by SPSA).
            Some(net) => nnue::evaluate(net, &self.acc[self.acc_slot[ply]], b) * tune::EVAL_SCALE() / 100,
            None => eval::evaluate(b),
        };
        let raw = ending_scale(raw, b.occupied().count_ones());
        // Drift towards a draw as the fifty-move counter grows.
        let scaled = raw * (200 - i32::from(b.halfmove)) / 200;
        scaled.clamp(-TB_BOUND + 1, TB_BOUND - 1)
    }

    /// The corrected evaluation of the position a move has just led to, for
    /// the side to move there. The network's answer is kept for its search.
    #[inline(always)]
    fn look_after(&mut self, child: &Board, ply: usize) -> i32 {
        let raw = match self.shared.tt.probe(child.hash) {
            Some(e) => i32::from(e.eval),
            None => {
                self.looked_eval = self.evaluate(child, ply);
                self.looked_at = (child.hash, i32::from(child.halfmove));
                self.looked_eval
            }
        };
        self.corrected_eval(child, raw)
    }

    /// Static eval adjusted by the correction histories for this pawn
    /// structure and for each side's non-pawn pieces (re-test of 4 October).
    #[inline(always)]
    fn corrected_eval(&self, b: &Board, raw: i32) -> i32 {
        let pawn = self.corr_hist[b.stm][b.pawn_key as usize & (CORR_SIZE - 1)];
        let non_pawn: i32 = [WHITE, BLACK]
            .into_iter()
            .map(|c| self.non_pawn_corr[b.stm][c][b.non_pawn_keys[c] as usize & (CORR_SIZE - 1)])
            .sum();
        // The two non-pawn tables share the weight of the pawn table.
        let c = pawn + non_pawn / 2;
        (raw + c / CORR_GRAIN).clamp(-TB_BOUND + 1, TB_BOUND - 1)
    }

    fn update_correction(&mut self, b: &Board, depth: i32, diff: i32) {
        let weight = (depth + 1).min(16);
        let target = diff * CORR_GRAIN;
        let update = |entry: &mut i32| {
            *entry = ((*entry * (CORR_WEIGHT_SCALE - weight) + target * weight) / CORR_WEIGHT_SCALE)
                .clamp(-CORR_MAX, CORR_MAX);
        };
        update(&mut self.corr_hist[b.stm][b.pawn_key as usize & (CORR_SIZE - 1)]);
        for c in [WHITE, BLACK] {
            update(&mut self.non_pawn_corr[b.stm][c][b.non_pawn_keys[c] as usize & (CORR_SIZE - 1)]);
        }
    }

    /// Has this position occurred before, so that it counts as a draw?
    /// Inside the line being searched (`i <= ply` plies back, the root
    /// included) one earlier occurrence is enough: the side that could
    /// repeat can do so again. A position that was on the board only
    /// before the search began counts when it has been there twice: the
    /// next time is the real threefold. Once is not enough there, because
    /// stepping back into it forces nothing: the opponent is free to play
    /// another move (she used to show 0.00 for such a move with no search
    /// behind it; Scout, 11 December 2026). The published description:
    /// Chess Programming Wiki, Repetitions, "Assigning Draw Score".
    fn is_repetition(&self, b: &Board, ply: usize) -> bool {
        let n = self.keys.len();
        let limit = (b.halfmove as usize).min(n);
        let mut seen_before_search = false;
        let mut i = 2;
        while i <= limit {
            if self.keys[n - i] == b.hash {
                if i <= ply || seen_before_search {
                    return true;
                }
                seen_before_search = true;
            }
            i += 2;
        }
        false
    }

    #[inline(always)]
    fn make(&mut self, b: &Board, m: Move, ply: usize) -> Board {
        self.shared.tt.prefetch(b.approx_key_after(m));
        self.keys.push(b.hash);
        self.frames[ply].mv = m;
        self.frames[ply].piece = b.piece_at(m.from());
        let child = b.make_move(m);
        if let (Some(net), Some(cache)) = (self.net, self.refresh_cache.as_deref_mut()) {
            let (done, rest) = self.acc.split_at_mut(ply + 1);
            done[self.acc_slot[ply]].update_into(&mut rest[0], net, cache, b, &child, m);
            self.acc_slot[ply + 1] = ply + 1;
        }
        child
    }

    #[inline(always)]
    fn unmake(&mut self) {
        self.keys.pop();
    }

    fn cont_score(&self, ply: usize, back: usize, piece: Piece, to: Square) -> i32 {
        if ply < back {
            return 0;
        }
        let f = &self.frames[ply - back];
        if f.piece == NO_PIECE {
            return 0;
        }
        i32::from(self.cont_hist[f.piece as usize][f.mv.to()][piece as usize][to])
    }

    /// Which of the four history tables a move belongs to at this ply.
    #[inline(always)]
    fn danger_of(&self, m: Move, ply: usize) -> usize {
        let d = self.danger[ply];
        (2 * (d >> m.from() & 1) + (d >> m.to() & 1)) as usize
    }

    fn quiet_score(&self, b: &Board, m: Move, ply: usize) -> i32 {
        let piece = b.piece_at(m.from());
        i32::from(self.history[b.stm][self.danger_of(m, ply)][m.from()][m.to()])
            + self.cont_score(ply, 1, piece, m.to())
            + self.cont_score(ply, 2, piece, m.to())
    }

    fn update_quiet_histories(&mut self, b: &Board, ply: usize, best: Move, tried: &[Move], depth: i32) {
        let bonus = history_bonus(depth);
        for &m in tried.iter().chain(std::iter::once(&best)) {
            let delta = if m == best { bonus } else { -bonus };
            let piece = b.piece_at(m.from());
            let danger = self.danger_of(m, ply);
            apply_bonus(&mut self.history[b.stm][danger][m.from()][m.to()], delta);
            for back in [1, 2] {
                if ply >= back {
                    let f = self.frames[ply - back];
                    if f.piece != NO_PIECE {
                        apply_bonus(&mut self.cont_hist[f.piece as usize][f.mv.to()][piece as usize][m.to()], delta);
                    }
                }
            }
        }
        if self.killers[ply][0] != best {
            self.killers[ply][1] = self.killers[ply][0];
            self.killers[ply][0] = best;
        }
        if ply > 0 {
            let f = self.frames[ply - 1];
            if f.piece != NO_PIECE {
                self.counters[f.piece as usize][f.mv.to()] = best;
            }
        }
    }

    fn capture_entry(&mut self, b: &Board, m: Move) -> &mut i16 {
        let piece = b.piece_at(m.from()) as usize;
        let cap = b.captured_piece(m);
        let ct = if cap == NO_PIECE { PAWN } else { piece_type(cap) };
        &mut self.capt_hist[piece][m.to()][ct]
    }

    /// Assign every move an ordering score (higher = searched earlier).
    /// Score every move for ordering. With `lazy`, ordinary quiet moves get
    /// the placeholder `QUIET_PENDING` (below killers, above bad captures);
    /// `score_quiets` replaces it once the first of them is picked, so
    /// nodes that cut off earlier never pay for their history lookups.
    fn score_moves(&self, b: &Board, moves: &mut ScoredMoves, tt_move: Move, ply: usize, lazy: bool, from: usize) {
        let counter = if ply > 0 {
            let f = self.frames[ply - 1];
            if f.piece != NO_PIECE { self.counters[f.piece as usize][f.mv.to()] } else { Move::NONE }
        } else {
            Move::NONE
        };
        for i in from..moves.len() {
            let m = moves.list[i];
            let score = if m == tt_move {
                2_000_000_000
            } else if m.is_noisy() {
                let cap = b.captured_piece(m);
                let victim = if cap == NO_PIECE { 0 } else { crate::board::SEE_VALUES[piece_type(cap)] };
                let piece = b.piece_at(m.from()) as usize;
                let ct = if cap == NO_PIECE { PAWN } else { piece_type(cap) };
                let hist = i32::from(self.capt_hist[piece][m.to()][ct]);
                let promo = if m.is_promotion() && m.promo_piece() == QUEEN { 1000 } else { 0 };
                let base = if b.see_ge(m, -hist / 32) { 1_000_000_000 } else { -1_000_000_000 };
                base + 16 * (victim + promo) + hist
            } else if m == self.killers[ply][0] {
                900_000_000
            } else if m == self.killers[ply][1] {
                800_000_000
            } else if m == counter {
                700_000_000
            } else if lazy {
                QUIET_PENDING
            } else {
                self.quiet_score(b, m, ply)
            };
            moves.scores[i].write(score);
        }
    }

    /// Replace the placeholder of every quiet move from position `i` on by
    /// its history score.
    fn score_quiets(&self, b: &Board, moves: &mut ScoredMoves, i: usize, ply: usize) {
        for j in i..moves.len() {
            if moves.score(j) == QUIET_PENDING {
                moves.scores[j].write(self.quiet_score(b, moves.list[j], ply));
            }
        }
    }

    /// Late move pruning or futility pruning of the next quiet move. Neither
    /// depends on which quiet move it is, so when one applies, every quiet
    /// move left in the node is skipped.
    #[inline(always)]
    fn quiets_cut(
        &self,
        depth: i32,
        moves_searched: usize,
        improving: bool,
        in_check: bool,
        eval: i32,
        alpha: i32,
    ) -> bool {
        // Late move pruning: after enough quiet moves, the rest are very
        // unlikely to be good.
        if moves_searched as i32
            >= (tune::LMP_BASE() + tune::LMP_MUL() * depth * depth) / (100 * (2 - i32::from(improving)))
        {
            return true;
        }
        // Futility pruning: no quiet move can lift us to alpha.
        let lmr_depth = (depth - self.lmr[1][depth.min(63) as usize][moves_searched.min(63)]).max(0);
        !in_check && lmr_depth <= 8 && eval + tune::FUT_BASE() + tune::FUT_MUL() * lmr_depth <= alpha
    }

    fn update_pv(&mut self, ply: usize, m: Move) {
        self.pv[ply][ply] = m;
        let child_len = self.pv_len[ply + 1];
        for i in ply + 1..child_len {
            self.pv[ply][i] = self.pv[ply + 1][i];
        }
        self.pv_len[ply] = child_len.max(ply + 1);
    }

    fn negamax(
        &mut self,
        b: &Board,
        mut alpha: i32,
        mut beta: i32,
        mut depth: i32,
        ply: usize,
        cut_node: bool,
        excluded: Move,
    ) -> i32 {
        let pv_node = beta - alpha > 1;
        let root = ply == 0;
        let in_check = b.in_check();
        self.pv_len[ply] = ply;

        // Check extension: never stop searching while in check.
        if in_check {
            depth = depth.max(0) + 1;
        }
        if depth <= 0 {
            return self.qsearch(b, alpha, beta, ply);
        }
        if self.should_stop() {
            return 0;
        }
        self.seldepth = self.seldepth.max(ply);

        if !root {
            if b.halfmove >= 100 || b.insufficient_material() || self.is_repetition(b, ply) {
                // Tiny randomisation helps avoid repetition blindness.
                return 1 - (self.nodes & 2) as i32;
            }
            if ply >= MAX_PLY - 1 {
                return if in_check { 0 } else { self.evaluate(b, ply) };
            }
            // Mate distance pruning: no line can beat a mate we already have.
            alpha = alpha.max(-MATE + ply as i32);
            beta = beta.min(MATE - ply as i32 - 1);
            if alpha >= beta {
                return alpha;
            }
        }

        let tt_entry = if excluded.is_none() { self.shared.tt.probe(b.hash) } else { None };
        let tt_move = tt_entry.map_or(Move::NONE, |e| e.mv);
        if let Some(e) = tt_entry {
            let s = score_from_tt(i32::from(e.score), ply);
            if !pv_node
                && i32::from(e.depth) >= depth
                && (e.bound == BOUND_EXACT
                    || (e.bound == BOUND_LOWER && s >= beta)
                    || (e.bound == BOUND_UPPER && s <= alpha))
            {
                return s;
            }
        }

        // Endgame tablebases: exact result right after a capture or pawn
        // move. Stored in the TT so that revisits cost no file lookup.
        if !root && excluded.is_none() && b.occupied().count_ones() <= crate::tb::max_pieces() {
            if let Some(wdl) = crate::tb::probe_wdl(b) {
                let (score, bound) = match wdl {
                    1 => (TB_WIN - ply as i32, BOUND_LOWER),
                    -1 => (-TB_WIN + ply as i32, BOUND_UPPER),
                    _ => (0, BOUND_EXACT),
                };
                let tb_depth = (depth + 6).min(MAX_PLY as i32 - 1);
                self.shared.tt.store(b.hash, Move::NONE, score_to_tt(score, ply), 0, tb_depth, bound);
                return score;
            }
        }

        // `raw_eval` (what the TT stores) is the network's opinion;
        // `static_eval` adds the learned correction for this pawn structure.
        let static_eval;
        let mut raw_eval = -INF;
        let mut eval;
        if in_check {
            static_eval = -INF;
            eval = -INF;
        } else if !excluded.is_none() {
            static_eval = self.frames[ply].static_eval;
            eval = static_eval;
        } else {
            raw_eval = match tt_entry {
                Some(e) => i32::from(e.eval),
                None if self.looked_at == (b.hash, i32::from(b.halfmove)) => self.looked_eval,
                None => self.evaluate(b, ply),
            };
            static_eval = self.corrected_eval(b, raw_eval);
            eval = static_eval;
            if let Some(e) = tt_entry {
                let s = score_from_tt(i32::from(e.score), ply);
                if (e.bound == BOUND_LOWER && s > eval)
                    || (e.bound == BOUND_UPPER && s < eval)
                    || e.bound == BOUND_EXACT
                {
                    eval = s;
                }
            }
        }
        self.frames[ply].static_eval = static_eval;
        // "Unsure" node: the learned correction moves the network's opinion
        // a lot here, so the evaluation is less trustworthy; reduce less.
        let unsure = raw_eval > -INF && (static_eval - raw_eval).abs() >= 12;
        // Improving: better than our last static eval, two plies ago, or
        // four plies ago if we were in check then and have no eval to
        // compare (test #96, shelf bundle).
        let mut before = if ply >= 2 { self.frames[ply - 2].static_eval } else { -INF };
        if before == -INF && ply >= 4 {
            before = self.frames[ply - 4].static_eval;
        }
        let improving = !in_check && ply >= 2 && static_eval > before;
        // The opponent's last move did not help: from our side the
        // evaluation is better now than it was before that move.
        let their_eval = if ply >= 1 { self.frames[ply - 1].static_eval } else { -INF };
        let opponent_worse = !in_check && their_eval > -INF && static_eval > -their_eval;
        self.killers[ply + 1] = [Move::NONE; 2];

        if !pv_node && !in_check && excluded.is_none() {
            // Reverse futility pruning: we are so far ahead that even a
            // generous margin keeps us above beta. The margin shrinks when
            // things go our way.
            let steps = (depth - i32::from(improving) - i32::from(opponent_worse)).max(0);
            if depth <= 8 && eval.abs() < TB_BOUND && eval - tune::RFP_MARGIN() * steps >= beta {
                return (eval + beta) / 2;
            }


            // Null move pruning: give the opponent a free move. If we are
            // still above beta, this node is almost surely a cut-off.
            if depth >= 3
                && eval >= beta
                && static_eval >= beta
                && ply > 0
                && self.frames[ply - 1].piece != NO_PIECE
                && b.has_non_pawn_material(b.stm)
            {
                let r = 3 + depth / 3 + ((eval - beta) / tune::NMP_EVAL_DIV()).min(3);
                let nb = b.make_null();
                self.keys.push(b.hash);
                self.frames[ply].mv = Move::NONE;
                self.frames[ply].piece = NO_PIECE;
                // The null move changes no piece: the child reads this
                // node's accumulators where they are.
                self.acc_slot[ply + 1] = self.acc_slot[ply];
                let score = -self.negamax(&nb, -beta, -beta + 1, depth - r, ply + 1, !cut_node, Move::NONE);
                self.keys.pop();
                if self.stopped() {
                    return 0;
                }
                if score >= beta {
                    return if score >= TB_BOUND { beta } else { score };
                }
            }

            // ProbCut (M. Buro, 1994; test #148, shelf bundle): the result
            // of a shallow search is a good estimate of a deep one. If a
            // capture, searched four plies less deep, still beats beta by a
            // wide margin, the full search would very likely fail high as
            // well: cut here. Only captures that win the missing material by
            // exchange are tried, and each must first hold in the
            // quiescence search.
            let pc_beta = beta + PROBCUT_MARGIN;
            if depth >= PROBCUT_MIN_DEPTH
                && beta.abs() < TB_BOUND
                && !tt_entry.is_some_and(|e| {
                    i32::from(e.depth) >= depth - 3 && score_from_tt(i32::from(e.score), ply) < pc_beta
                })
            {
                let mut caps = ScoredMoves::new(MoveList::new());
                movegen::generate(b, &mut caps.list, true);
                self.score_moves(b, &mut caps, tt_move, ply, false, 0);
                for i in 0..caps.len() {
                    let m = caps.pick(i);
                    if !b.see_ge(m, pc_beta - static_eval) {
                        continue;
                    }
                    let child = self.make(b, m, ply);
                    let mut score = -self.qsearch(&child, -pc_beta, -pc_beta + 1, ply + 1);
                    if score >= pc_beta {
                        score = -self.negamax(&child, -pc_beta, -pc_beta + 1, depth - 4, ply + 1, !cut_node, Move::NONE);
                    }
                    self.unmake();
                    if self.stopped() {
                        return 0;
                    }
                    if score >= pc_beta {
                        // True of a search three plies less deep than this node.
                        self.shared.tt.store(b.hash, m, score_to_tt(score, ply), raw_eval, depth - 3, BOUND_LOWER);
                        return if score >= TB_BOUND { beta } else { score - (pc_beta - beta) };
                    }
                }
            }
        }

        // Internal iterative reduction: without a hash move our ordering is
        // poor, so spend less effort here.
        if tt_move.is_none() && depth >= 4 && (pv_node || cut_node) {
            depth -= 1;
        }

        // Generated straight into the list that is sorted (no copy).
        let mut moves = ScoredMoves::new(MoveList::new());
        movegen::generate(b, &mut moves.list, false);
        if moves.list.is_empty() {
            return if in_check { -MATE + ply as i32 } else { 0 };
        }
        self.danger[ply] = b.attacked_by(b.stm ^ 1);
        if !tt_move.is_none() && moves.list.contains(tt_move) {
            // Lazy scoring (test #40, shelf bundle): search the hash move
            // first; score the rest only if needed, with the history its
            // search has just updated.
            for j in 0..moves.len() {
                moves.scores[j].write(if moves.list[j] == tt_move { 2_000_000_000 } else { REST_PENDING });
            }
        } else {
            self.score_moves(b, &mut moves, tt_move, ply, true, 0);
        }

        let orig_alpha = alpha;
        let mut best_score = -INF;
        let mut best_move = Move::NONE;
        let mut moves_searched = 0usize;
        let mut skip_quiets = false;
        let mut quiets_tried = MoveList::new();
        let mut noisies_tried = MoveList::new();

        let mut i = 0;
        while i < moves.len() {
            let mut m = moves.pick(i);
            if moves.score(i) == REST_PENDING {
                self.score_moves(b, &mut moves, tt_move, ply, true, i);
                m = moves.pick(i);
            }
            if moves.score(i) == QUIET_PENDING {
                // First quiet move reached. If the pruning below would skip
                // it, it skips every quiet move, so don't score them.
                if !root
                    && best_score > -TB_BOUND
                    && self.quiets_cut(depth, moves_searched, improving, in_check, eval, alpha)
                {
                    skip_quiets = true;
                    moves.drop_quiets_after(i);
                    i += 1;
                    continue;
                }
                // Only now are quiets worth scoring.
                self.score_quiets(b, &mut moves, i, ply);
                m = moves.pick(i);
            }
            i += 1;
            if m == excluded {
                continue;
            }
            let quiet = !m.is_noisy();
            if quiet && skip_quiets {
                continue;
            }

            if !root && best_score > -TB_BOUND {
                let lmr_depth =
                    (depth - self.lmr[usize::from(quiet)][depth.min(63) as usize][moves_searched.min(63)]).max(0);
                if quiet {
                    if self.quiets_cut(depth, moves_searched, improving, in_check, eval, alpha) {
                        skip_quiets = true;
                        moves.drop_quiets_after(i - 1);
                        continue;
                    }
                    // SEE pruning: the move hangs material.
                    if lmr_depth <= 8 && !b.see_ge(m, -tune::SEE_QUIET() * lmr_depth * lmr_depth) {
                        continue;
                    }
                } else if depth <= 8 && !b.see_ge(m, -tune::SEE_NOISY() * depth) {
                    continue;
                }
            }

            // Singular extension: if the hash move is much better than every
            // alternative, search it deeper.
            let mut extension = 0;
            if let Some(e) = tt_entry {
                if !root
                    && m == tt_move
                    && excluded.is_none()
                    && depth >= 8
                    && i32::from(e.depth) >= depth - 3
                    && e.bound != BOUND_UPPER
                    && i32::from(e.score).abs() < TB_BOUND
                {
                    let tt_score = score_from_tt(i32::from(e.score), ply);
                    let s_beta = tt_score - depth * tune::SE_MUL() / 16;
                    let s_score = self.negamax(b, s_beta - 1, s_beta, (depth - 1) / 2, ply, cut_node, m);
                    if self.stopped() {
                        return 0;
                    }
                    if s_score < s_beta {
                        extension = 1;
                    } else if s_beta >= beta {
                        // Multi-cut: several moves beat beta.
                        return s_beta;
                    } else if tt_score >= beta {
                        extension = -1;
                    }
                }
            }

            let child = self.make(b, m, ply);
            let nodes_before = self.nodes;
            moves_searched += 1;
            let new_depth = depth - 1 + extension;
            let mut score;
            if moves_searched == 1 {
                score = -self.negamax(&child, -beta, -alpha, new_depth, ply + 1, !pv_node && !cut_node, Move::NONE);
            } else {
                // Late move reductions.
                let mut r = 0;
                if depth >= 3 && moves_searched > 1 + usize::from(root) {
                    r = self.lmr[usize::from(quiet)][depth.min(63) as usize][moves_searched.min(63)];
                    r -= i32::from(pv_node);
                    r += i32::from(cut_node);
                    r += i32::from(!improving);
                    r -= i32::from(child.in_check());
                    r -= i32::from(unsure);
                    if quiet {
                        r -= self.quiet_score(b, m, ply) / tune::LMR_HIST_DIV();
                        if m == self.killers[ply][0] || m == self.killers[ply][1] {
                            r -= 1;
                        }
                        // A look at the position after the move: one that
                        // drops our evaluation by a pawn or more is hardly
                        // ever good, one that keeps it often is.
                        if r > 0 && !in_check && !child.in_check() {
                            let change = -self.look_after(&child, ply + 1) - static_eval;
                            r += i32::from(change <= -LOOK_DROP) - i32::from(change > -LOOK_KEEP);
                        }
                    }
                    r = r.clamp(0, (new_depth - 1).max(0));
                }
                score = -self.negamax(&child, -alpha - 1, -alpha, new_depth - r, ply + 1, true, Move::NONE);
                if score > alpha && r > 0 {
                    // Second-search depth (test #157, shelf bundle): the
                    // second search's depth follows the margin: a move that
                    // came back far above alpha gets one ply more, a move
                    // that came back above by a hair after a deep reduction
                    // one ply less than full depth.
                    let margin = score - alpha;
                    let second_depth = if margin > SECOND_DEEP {
                        new_depth + 1
                    } else if margin <= SECOND_SHORT && r >= 3 {
                        new_depth - 1
                    } else {
                        new_depth
                    };
                    score = -self.negamax(&child, -alpha - 1, -alpha, second_depth, ply + 1, !cut_node, Move::NONE);
                }
                if score > alpha && pv_node {
                    score = -self.negamax(&child, -beta, -alpha, new_depth, ply + 1, false, Move::NONE);
                }
            }
            self.unmake();
            if root {
                self.root_nodes[m.from()][m.to()] += self.nodes - nodes_before;
            }
            if self.stopped() {
                return 0;
            }

            if score > best_score {
                best_score = score;
                if score > alpha {
                    best_move = m;
                    alpha = score;
                    if pv_node {
                        self.update_pv(ply, m);
                    }
                    if score >= beta {
                        break;
                    }
                }
            }
            if m != best_move {
                if quiet {
                    quiets_tried.push(m);
                } else {
                    noisies_tried.push(m);
                }
            }
        }

        if moves_searched == 0 {
            // Only possible when the single legal move was excluded.
            return if !excluded.is_none() {
                alpha
            } else if in_check {
                -MATE + ply as i32
            } else {
                0
            };
        }

        if best_score >= beta {
            let bonus = history_bonus(depth);
            if best_move.is_noisy() {
                apply_bonus(self.capture_entry(b, best_move), bonus);
            } else {
                self.update_quiet_histories(b, ply, best_move, quiets_tried.as_slice(), depth);
            }
            for &m in noisies_tried.iter() {
                apply_bonus(self.capture_entry(b, m), -bonus);
            }
        }

        if excluded.is_none() {
            let bound = if best_score >= beta {
                BOUND_LOWER
            } else if alpha > orig_alpha {
                BOUND_EXACT
            } else {
                BOUND_UPPER
            };
            // Learn how wrong the static eval was, when the search result is
            // trustworthy in that direction (quiet best move, bound agrees).
            if !in_check
                && !best_move.is_noisy()
                && best_score.abs() < TB_BOUND
                && !(bound == BOUND_LOWER && best_score <= static_eval)
                && !(bound == BOUND_UPPER && best_score >= static_eval)
            {
                self.update_correction(b, depth, best_score - static_eval);
            }
            self.shared.tt.store(b.hash, best_move, score_to_tt(best_score, ply), raw_eval, depth, bound);
        }
        best_score
    }

    fn qsearch(&mut self, b: &Board, mut alpha: i32, beta: i32, ply: usize) -> i32 {
        if self.should_stop() {
            return 0;
        }
        self.seldepth = self.seldepth.max(ply);
        self.pv_len[ply] = ply;
        let in_check = b.in_check();
        if ply >= MAX_PLY - 1 {
            return if in_check { 0 } else { self.evaluate(b, ply) };
        }
        let pv_node = beta - alpha > 1;

        let tt_entry = self.shared.tt.probe(b.hash);
        if let Some(e) = tt_entry {
            let s = score_from_tt(i32::from(e.score), ply);
            if !pv_node
                && (e.bound == BOUND_EXACT
                    || (e.bound == BOUND_LOWER && s >= beta)
                    || (e.bound == BOUND_UPPER && s <= alpha))
            {
                return s;
            }
        }

        let mut best;
        let mut raw_eval = -INF;
        if in_check {
            best = -MATE + ply as i32;
        } else {
            raw_eval = match tt_entry {
                Some(e) => i32::from(e.eval),
                None => self.evaluate(b, ply),
            };
            best = self.corrected_eval(b, raw_eval);
            if let Some(e) = tt_entry {
                let s = score_from_tt(i32::from(e.score), ply);
                if (e.bound == BOUND_LOWER && s > best)
                    || (e.bound == BOUND_UPPER && s < best)
                    || e.bound == BOUND_EXACT
                {
                    best = s;
                }
            }
            // Stand pat: we may decline to capture anything.
            if best >= beta {
                return best;
            }
            alpha = alpha.max(best);
        }

        let mut moves = ScoredMoves::new(MoveList::new());
        movegen::generate(b, &mut moves.list, !in_check);
        let tt_move = tt_entry.map_or(Move::NONE, |e| e.mv);
        if in_check {
            // Only here does the quiescence search try quiet moves.
            self.danger[ply] = b.attacked_by(b.stm ^ 1);
        }
        self.score_moves(b, &mut moves, tt_move, ply, false, 0);

        let mut best_move = Move::NONE;
        let mut searched = 0;
        for i in 0..moves.len() {
            let m = moves.pick(i);

            if !in_check {
                // Skip captures that lose material or can't reach alpha.
                if !b.see_ge(m, 0) {
                    continue;
                }
            }

            let child = self.make(b, m, ply);
            searched += 1;
            let score = -self.qsearch(&child, -beta, -alpha, ply + 1);
            self.unmake();
            if self.stopped() {
                return 0;
            }
            if score > best {
                best = score;
                if score > alpha {
                    alpha = score;
                    best_move = m;
                    if pv_node {
                        self.update_pv(ply, m);
                    }
                    if score >= beta {
                        break;
                    }
                }
            }
        }

        if in_check && searched == 0 {
            return -MATE + ply as i32; // checkmate: no evasions exist
        }

        let bound = if best >= beta { BOUND_LOWER } else { BOUND_UPPER };
        self.shared.tt.store(b.hash, best_move, score_to_tt(best, ply), raw_eval.max(-MATE_BOUND), 0, bound);
        best
    }

    /// Run iterative deepening on `root`. `history` holds the hashes of the
    /// positions played before `root` (for repetition detection).
    pub fn search(&mut self, root: &Board, history: &[u64], limits: &Limits) -> SearchResult {
        self.limits = limits.clone();
        self.start = Instant::now();
        // The tuner may have changed the LMR settings since this searcher
        // was created.
        #[cfg(feature = "tune")]
        init_lmr(&mut self.lmr);
        let stm_time = limits.time;
        self.setup_time(stm_time);
        self.nodes = 0;
        self.unflushed = 0;
        self.keys.clear();
        self.keys.extend_from_slice(history);
        self.frames = [Frame::default(); MAX_PLY + 2];
        *self.root_nodes = [[0; 64]; 64];
        if let Some(net) = self.net {
            self.acc[0] = AccPair::from_board(net, root);
            self.acc_slot[0] = 0;
        }
        // Control for branch tm-unsure: think 12% longer on every move, the
        // average extra time tm-unsure gives (measured: mean multiplier 1.12).
        if self.soft_ms != u64::MAX && !self.low_clock {
            self.soft_ms = self.soft_ms * 112 / 100;
        }

        let legal = movegen::legal_moves(root);
        let mut result = SearchResult { best_move: legal.as_slice().first().copied().unwrap_or(Move::NONE), score: 0 };
        if legal.is_empty() {
            return result;
        }

        let max_depth = limits.depth.unwrap_or(MAX_PLY as i32 - 1).clamp(1, MAX_PLY as i32 - 1);
        let mut prev_score = 0;
        let mut stability = 0;
        for depth in 1..=max_depth {
            self.root_depth = depth;
            self.seldepth = 0;
            let mut delta = tune::ASP_DELTA();
            let (mut alpha, mut beta) = if depth >= 5 { (prev_score - delta, prev_score + delta) } else { (-INF, INF) };
            let mut score;
            loop {
                score = self.negamax(root, alpha, beta, depth, 0, false, Move::NONE);
                if self.stopped() {
                    break;
                }
                if score <= alpha {
                    beta = (alpha + beta) / 2;
                    alpha = (score - delta).max(-INF);
                } else if score >= beta {
                    beta = (score + delta).min(INF);
                } else {
                    break;
                }
                delta += delta / 2;
            }
            if self.stopped() {
                break;
            }

            let best = if self.pv_len[0] > 0 { self.pv[0][0] } else { result.best_move };
            stability = if best == result.best_move { stability + 1 } else { 0 };
            let score_drop = if depth > 1 { prev_score - score } else { 0 };
            result = SearchResult { best_move: best, score };
            prev_score = score;

            if self.id == 0 {
                self.flush_nodes();
                if !self.silent {
                    self.print_info(root, depth, score);
                }
                // Soft limits: don't start an iteration we can't finish.
                // Think longer when the best move keeps changing, when the
                // search effort is spread over several moves, or when the
                // score just dropped; stop sooner when all signs agree.
                // A stable best move no longer shortens the think below
                // plan (forensics: search mistakes were played with 0.75x
                // the game's average move time).
                let stability_scale = [2.0, 1.4, 1.1, 1.0, 1.0][stability.min(4)];
                let node_scale = if depth >= 6 {
                    let best_nodes = self.root_nodes[best.from()][best.to()] as f64;
                    let fraction = best_nodes / self.nodes.max(1) as f64;
                    (1.5 - fraction) * 1.35
                } else {
                    1.0
                };
                let score_scale = (1.0 + f64::from(score_drop) * 0.01).clamp(0.75, 1.5);
                let scale = stability_scale * node_scale * score_scale;
                if !limits.infinite && self.elapsed_ms() as f64 >= self.soft_ms as f64 * scale * 0.6 {
                    break;
                }
                if limits.soft_nodes.is_some_and(|n| self.nodes >= n) {
                    break;
                }
                // A forced mate that has been confirmed well beyond its
                // length will not change with more depth.
                if !limits.infinite && score.abs() >= MATE_BOUND && depth > 2 * (MATE - score.abs()) + 8 {
                    break;
                }
            }
            if self.shared.stop.load(Ordering::Relaxed) {
                break;
            }
        }
        self.flush_nodes();
        result
    }

    fn print_info(&self, root: &Board, depth: i32, score: i32) {
        let ms = self.elapsed_ms().max(1);
        let nodes = self.shared.nodes.load(Ordering::Relaxed);
        let score_str = score_text(score, root, self.limits.raw_score);
        let pv: Vec<String> = self.pv[0][..self.pv_len[0]].iter().map(|m| m.to_uci()).collect();
        println!(
            "info depth {depth} seldepth {} score {score_str} nodes {nodes} nps {} hashfull {} time {ms} pv {}",
            self.seldepth,
            nodes * 1000 / ms,
            self.shared.tt.hashfull(),
            pv.join(" ")
        );
    }
}

fn score_to_tt(score: i32, ply: usize) -> i32 {
    if score >= TB_BOUND {
        score + ply as i32
    } else if score <= -TB_BOUND {
        score - ply as i32
    } else {
        score
    }
}

fn score_from_tt(score: i32, ply: usize) -> i32 {
    if score >= TB_BOUND {
        score - ply as i32
    } else if score <= -TB_BOUND {
        score + ply as i32
    } else {
        score
    }
}

/// Run a search with `searchers.len()` threads (Lazy SMP: all threads
/// search the same position and share results through the hash table).
/// Returns the main thread's result.
///
/// The caller must clear `shared.stop` beforehand (the UCI loop does so
/// before starting the search thread, so an early `stop` is never lost).
pub fn search_parallel(searchers: &mut [Searcher], root: &Board, history: &[u64], limits: &Limits) -> SearchResult {
    let shared = searchers[0].shared.clone();
    shared.nodes.store(0, Ordering::Relaxed);
    shared.tt.new_search();
    // In tablebase territory, play the tablebase move directly.
    if let Some((m, outcome)) = crate::tb::root_move(root) {
        let score = outcome * TB_WIN;
        println!("info depth 1 score cp {score} nodes 0 pv {m}");
        println!("info string tablebase move");
        while limits.infinite && !shared.stop.load(Ordering::Relaxed) {
            std::thread::sleep(std::time::Duration::from_millis(1));
        }
        return SearchResult { best_move: m, score };
    }
    let (main, helpers) = searchers.split_first_mut().unwrap();
    std::thread::scope(|s| {
        for h in helpers.iter_mut() {
            let mut helper_limits = limits.clone();
            helper_limits.infinite = true;
            helper_limits.nodes = None;
            helper_limits.soft_nodes = None;
            std::thread::Builder::new()
                .stack_size(crate::uci::STACK_SIZE)
                .spawn_scoped(s, move || {
                    h.search(root, history, &helper_limits);
                })
                .expect("failed to spawn helper thread");
        }
        let result = main.search(root, history, limits);
        // UCI: after `go infinite`, report only once the GUI says `stop`.
        while limits.infinite && !shared.stop.load(Ordering::Relaxed) {
            std::thread::sleep(std::time::Duration::from_millis(1));
        }
        shared.stop.store(true, Ordering::Relaxed);
        result
    })
}

/// Single-threaded search for internal callers (bench, datagen).
pub fn search_once(searcher: &mut Searcher, root: &Board, history: &[u64], limits: &Limits) -> SearchResult {
    searcher.shared.stop.store(false, Ordering::Relaxed);
    search_parallel(std::slice::from_mut(searcher), root, history, limits)
}


#[cfg(test)]
mod tests {
    use super::*;

    fn board(fen: &str) -> Board {
        Board::from_fen(fen).unwrap()
    }

    // Rook and two pawns each: 8 pieces.
    const ROOKS_2_PAWNS: &str = "8/5pk1/6p1/3R4/5P2/6PK/r7/8 w - - 0 40";
    // White has three pawns, Black none: 7 pieces.
    const THREE_PAWNS_V_NONE: &str = "8/8/4k3/8/8/1PPP4/4K3/R6r w - - 0 1";
    // Bishops of opposite colour, nothing else but a pawn each: 6 pieces.
    const OPPOSITE_BISHOPS: &str = "8/4k3/3b4/2p5/2P5/4K3/6B1/8 w - - 0 50";
    // The same with both bishops on dark squares.
    const SAME_BISHOPS: &str = "8/4k3/3b4/2p5/2P5/4K3/5B2/8 w - - 0 50";
    // Rook, bishop and three pawns each: 12 pieces.
    const TWELVE: &str = "4r1k1/5ppp/3b4/8/8/6B1/5PPP/4R1K1 w - - 0 1";
    // Opposite bishops with rooks on, 14 pieces: shown as it is.
    const FOURTEEN_WITH_ROOKS: &str = "4r1k1/1p3ppp/3b4/8/8/5B2/1P3PPP/4R1K1 w - - 0 1";
    // Opposite bishops and pawns only, 16 pieces.
    const OPPOSITE_BISHOPS_16: &str = "6k1/pp3ppp/3bp3/8/8/4PB2/PP3PPP/6K1 w - - 0 1";

    #[test]
    fn repetition_before_the_search_needs_two() {
        let mut s = Searcher::new(Shared::new(1), 0);
        let b = board("8/5pk1/6p1/3R4/5P2/6PK/r7/8 w - - 10 40");
        let h = b.hash;
        // The position once before, four plies back.
        s.keys = vec![h, 1, 2, 3];
        // Inside the line being searched: a draw at once.
        assert!(s.is_repetition(&b, 4));
        assert!(s.is_repetition(&b, 5));
        // Before the search began: once is not yet a draw.
        assert!(!s.is_repetition(&b, 3));
        assert!(!s.is_repetition(&b, 0));
        // Twice before the search: the next time is the real threefold.
        s.keys = vec![h, 1, 2, 3, h, 5, 6, 7];
        assert!(s.is_repetition(&b, 0));
        assert!(s.is_repetition(&b, 2));
        // Once before the search and once inside it.
        assert!(s.is_repetition(&b, 4));
        // The fifty-move counter still bounds how far back it looks.
        let fresh = board("8/5pk1/6p1/3R4/5P2/6PK/r7/8 w - - 2 40");
        s.keys = vec![fresh.hash, 1, 2, 3];
        assert!(!s.is_repetition(&fresh, 4));
    }

    #[test]
    fn shown_score_leaves_larger_positions_alone() {
        for fen in [None, Some(FOURTEEN_WITH_ROOKS)] {
            let b = fen.map_or_else(Board::startpos, board);
            for e in [-2000, -400, -120, -1, 0, 1, 37, 400, 2000] {
                assert_eq!(shown_score(e, &b), e);
            }
        }
    }

    #[test]
    fn shown_score_reads_the_table() {
        // 8 pieces, two pawns for the stronger side: 25 rising to 75.
        let b = board(ROOKS_2_PAWNS);
        assert_eq!(shown_score(400, &b), 300);
        assert_eq!(shown_score(1000, &b), 750);
        assert_eq!(shown_score(200, &b), 100);
        assert_eq!(shown_score(-200, &b), -100);
        assert_eq!(shown_score(0, &b), 0);
        // 12 pieces, three pawns for the stronger side: 55 rising to 90.
        let b = board(TWELVE);
        assert_eq!(shown_score(400, &b), 360);
        assert_eq!(shown_score(-400, &b), -360);
    }

    #[test]
    fn shown_score_counts_the_stronger_sides_pawns() {
        let b = board(THREE_PAWNS_V_NONE);
        // White to move and better: White's three pawns, 30 rising to 90.
        assert_eq!(shown_score(200, &b), 120);
        // White to move and worse: Black's none, 15 rising to 50.
        assert_eq!(shown_score(-200, &b), -65);
        // The same position with Black to move: the sides swap.
        let b = board(&THREE_PAWNS_V_NONE.replace(" w ", " b "));
        assert_eq!(shown_score(200, &b), 65);
        assert_eq!(shown_score(-200, &b), -120);
    }

    #[test]
    fn shown_score_knows_opposite_bishops() {
        // Pure opposite bishops, 6 pieces: 10 rising to 55.
        let b = board(OPPOSITE_BISHOPS);
        assert_eq!(shown_score(400, &b), 220);
        assert_eq!(shown_score(200, &b), 65);
        // Same-coloured bishops use the ordinary table (one pawn: 20 to 65).
        let b = board(SAME_BISHOPS);
        assert_eq!(shown_score(400, &b), 260);
        // Pure opposite bishops with 16 pieces: 25 rising to 60.
        let b = board(OPPOSITE_BISHOPS_16);
        assert_eq!(shown_score(400, &b), 240);
        assert_eq!(shown_score(100, &b), 33);
    }

    #[test]
    fn shown_score_shrinks_but_keeps_sign_and_order() {
        for fen in [ROOKS_2_PAWNS, THREE_PAWNS_V_NONE, OPPOSITE_BISHOPS, SAME_BISHOPS, TWELVE, OPPOSITE_BISHOPS_16] {
            let b = board(fen);
            let mut last = shown_score(-3001, &b);
            for e in -3000..=3000 {
                let s = shown_score(e, &b);
                assert!(s.abs() <= e.abs(), "{fen}: {e} grew to {s}");
                assert!(s == 0 || s.signum() == e.signum(), "{fen}: {e} changed sign to {s}");
                assert!(s >= last, "{fen}: order broken at {e}");
                last = s;
            }
        }
    }

    #[test]
    fn score_text_changes_only_ordinary_ending_scores() {
        let ending = board(ROOKS_2_PAWNS);
        let start = Board::startpos();
        // An ordinary score in an ending is shown lower; raw shows it as it is.
        assert_eq!(score_text(400, &ending, false), "cp 300");
        assert_eq!(score_text(400, &ending, true), "cp 400");
        assert_eq!(score_text(-200, &ending, false), "cp -100");
        // The middlegame is never changed.
        assert_eq!(score_text(137, &start, false), "cp 137");
        // Mates are printed as mates, with the same distance.
        assert_eq!(score_text(MATE - 5, &ending, false), "mate 3");
        assert_eq!(score_text(-(MATE - 4), &ending, false), "mate -2");
        assert_eq!(score_text(MATE - 5, &ending, true), "mate 3");
        // Tablebase results keep their number.
        assert_eq!(score_text(TB_WIN - 12, &ending, false), format!("cp {}", TB_WIN - 12));
        assert_eq!(score_text(-(TB_WIN - 12), &ending, false), format!("cp {}", -(TB_WIN - 12)));
        assert_eq!(score_text(TB_BOUND, &ending, false), format!("cp {TB_BOUND}"));
    }
}
