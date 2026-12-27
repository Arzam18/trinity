//! Shuffles training positions and puts their scores on the scale of the
//! other training data (Trinity 2.0, turn zero; Session, 26 December 2026).
//!
//! Usage: mix <seed> <percent> <out file> <in files...>
//!        mix measure <in files...>
//!        mix sample <out file> <positions per file> <in files...>
//!        mix blend <seed> <percent> <out file> <main file> <part> <parts> <own files...>
//!
//! Trinity saves the positions of one game next to each other, and the
//! trainer reads a file from front to back: without shuffling, neighbours
//! in training would come from the same game. All files are read into
//! memory, put in random order (Fisher and Yates) and written as one.
//! <percent>: each score is multiplied by this many hundredths (100 leaves
//! them alone). Records are bulletformat, 32 bytes; the score is the
//! two-byte number at byte 24.
//!
//! `measure` reads up to four million positions spread over each file and
//! prints what a score is worth: the K for which 1 / (1 + 10^(-score / K))
//! fits the games' results best. Two sources whose K differ give the same
//! position different scores; percent = 100 x (K of the one) / (K of the
//! other) puts the second on the scale of the first.
//!
//! `sample` copies positions spread evenly over each file into a small one.
//!
//! `blend` writes the main file with part <part> of <parts> of our own
//! positions strewn evenly through it (all files are shuffled already), so
//! that every stretch of training sees both sources in the same shares.
//! Only our own scores are multiplied by <percent>. It streams, so the size
//! of the files does not matter.
//!
//! No crates: built with `rustc --edition 2021 -O`.

use std::fs::File;
use std::io::{BufReader, BufWriter, Read, Seek, SeekFrom, Write};

/// xorshift64*, a generally known small random number generator.
struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 ^= self.0 >> 12;
        self.0 ^= self.0 << 25;
        self.0 ^= self.0 >> 27;
        self.0.wrapping_mul(0x2545_F491_4F6C_DD1D)
    }
    /// A number from 0 to n - 1.
    fn below(&mut self, n: usize) -> usize {
        ((u128::from(self.next()) * n as u128) >> 64) as usize
    }
}

/// Multiplies a record's score by `percent` hundredths, rounded to the
/// nearest whole number, halves away from zero.
fn rescale(r: &mut [u8; 32], percent: i32) {
    let score = i32::from(i16::from_le_bytes([r[24], r[25]])) * percent;
    let score = (score + 50 * score.signum()) / 100;
    r[24..26].copy_from_slice(&(score.clamp(-32767, 32767) as i16).to_le_bytes());
}

fn records(name: &str) -> u64 {
    let size = std::fs::metadata(name).unwrap_or_else(|e| panic!("cannot open {name}: {e}")).len();
    assert!(size % 32 == 0 && size > 0, "{name} has a broken size ({size} bytes)");
    size / 32
}

fn blend(args: &[String]) {
    let number = |i: usize| args[i].parse::<u64>().expect("bad number");
    let (seed, percent, part, parts) = (number(0), number(1) as i32, number(4), number(5));
    let own = &args[6..];
    assert!((1..=parts).contains(&part), "no such part");
    // Our own files as one long row of records, cut into equal parts.
    let own_all: u64 = own.iter().map(|f| records(f)).sum();
    let (from, to) = (own_all * (part - 1) / parts, own_all * part / parts);
    let mut chain: Box<dyn Read> = Box::new(std::io::empty());
    let mut start = 0;
    for name in own {
        let n = records(name);
        let (a, b) = (from.max(start), to.min(start + n));
        if a < b {
            let mut file = File::open(name).expect("cannot open a file");
            file.seek(SeekFrom::Start((a - start) * 32)).expect("cannot read a file");
            chain = Box::new(chain.chain(file.take((b - a) * 32)));
        }
        start += n;
    }
    let mut ours = BufReader::with_capacity(1 << 22, chain);
    let mut main = BufReader::with_capacity(1 << 22, File::open(&args[3]).expect("cannot open the main file"));
    let (mut left_main, mut left_ours) = (records(&args[3]), to - from);
    let mut out = BufWriter::with_capacity(1 << 22, File::create(&args[2]).expect("cannot create the output"));
    let mut rng = Rng(seed.wrapping_mul(0x9E37_79B9_7F4A_7C15) | 1);
    let mut r = [0u8; 32];
    while left_main + left_ours > 0 {
        // Each record left is as likely as any other to come next.
        if (rng.below((left_main + left_ours) as usize) as u64) < left_ours {
            ours.read_exact(&mut r).expect("cannot read our own positions");
            rescale(&mut r, percent);
            left_ours -= 1;
        } else {
            main.read_exact(&mut r).expect("cannot read the main file");
            left_main -= 1;
        }
        out.write_all(&r).expect("cannot write the output");
    }
    out.flush().expect("cannot write the output");
    println!("{} positions blended into {}, scores at {percent}%", to - from, records(&args[3]));
}

fn take_sample(out: &str, per_file: u64, files: &[String]) {
    let mut out = BufWriter::new(File::create(out).expect("cannot create the output"));
    for name in files {
        let all = records(name);
        let n = per_file.min(all);
        let mut file = File::open(name).expect("cannot open a file");
        let mut r = [0u8; 32];
        for i in 0..n {
            file.seek(SeekFrom::Start((u128::from(all) * u128::from(i) / u128::from(n)) as u64 * 32)).expect("cannot read a file");
            file.read_exact(&mut r).expect("cannot read a file");
            out.write_all(&r).expect("cannot write the output");
        }
        println!("{n} positions of {}", name.rsplit(['/', '\\']).next().unwrap_or(name));
    }
    out.flush().expect("cannot write the output");
}

/// Score and result (0, 0.5 or 1, both for the player whose turn it is) of positions
/// spread evenly over a file.
fn sample(name: &str) -> Vec<(f64, f64)> {
    const BLOCK: usize = 4096;
    let mut file = File::open(name).unwrap_or_else(|e| panic!("cannot open {name}: {e}"));
    let records = file.metadata().expect("no file size").len() / 32;
    let blocks = (records / BLOCK as u64).clamp(1, 1000);
    let mut out = Vec::new();
    let mut buf = vec![0u8; BLOCK * 32];
    for i in 0..blocks {
        let first = i * (records / blocks);
        let n = (records - first).min(BLOCK as u64) as usize;
        file.seek(SeekFrom::Start(first * 32)).expect("cannot read the file");
        file.read_exact(&mut buf[..n * 32]).expect("cannot read the file");
        for r in buf[..n * 32].chunks_exact(32) {
            out.push((f64::from(i16::from_le_bytes([r[24], r[25]])), f64::from(r[26]) / 2.0));
        }
    }
    out
}

fn measure(name: &str) {
    let data = sample(name);
    let n = data.len() as f64;
    // Newton's method for the one number a in 1 / (1 + exp(-a x score));
    // scores beyond 1500 are left out (won anyway, and few).
    let mut a = 0.003;
    for _ in 0..50 {
        let (mut slope, mut bend) = (0.0, 0.0);
        for &(s, r) in data.iter().filter(|(s, _)| s.abs() <= 1500.0) {
            let p = 1.0 / (1.0 + (-a * s).exp());
            slope += (r - p) * s;
            bend += p * (1.0 - p) * s * s;
        }
        a += slope / bend.max(1e-9);
    }
    let mean = data.iter().map(|(s, _)| s.abs()).sum::<f64>() / n;
    let share = |x: f64| 100.0 * data.iter().filter(|(_, r)| *r == x).count() as f64 / n;
    println!(
        "MEASURE {name}: {} positions read, K {:.1}, mean size of the score {mean:.1}, player whose turn it is won {:.1}% drew {:.1}% lost {:.1}%",
        data.len(),
        std::f64::consts::LN_10 / a,
        share(1.0),
        share(0.5),
        share(0.0)
    );
}

fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    if args.first().map(String::as_str) == Some("measure") {
        args[1..].iter().for_each(|name| measure(name));
        return;
    }
    if args.first().map(String::as_str) == Some("sample") {
        assert!(args.len() >= 4, "usage: mix sample <out file> <positions per file> <in files...>");
        take_sample(&args[1], args[2].parse().expect("bad number"), &args[3..]);
        return;
    }
    if args.first().map(String::as_str) == Some("blend") {
        assert!(args.len() >= 8, "usage: mix blend <seed> <percent> <out file> <main file> <part> <parts> <own files...>");
        blend(&args[1..]);
        return;
    }
    assert!(args.len() >= 4, "usage: mix <seed> <percent> <out file> <in files...>");
    let seed: u64 = args[0].parse().expect("bad seed");
    let percent: i32 = args[1].parse().expect("bad percent");
    let mut data: Vec<[u8; 32]> = Vec::new();
    for name in &args[3..] {
        let mut file = File::open(name).unwrap_or_else(|e| panic!("cannot open {name}: {e}"));
        let size = file.metadata().expect("no file size").len() as usize;
        assert!(size % 32 == 0 && size > 0, "{name} has a broken size ({size} bytes)");
        let start = data.len();
        data.resize(start + size / 32, [0; 32]);
        file.read_exact(data[start..].as_flattened_mut()).expect("cannot read the file");
    }
    data.iter_mut().for_each(|r| rescale(r, percent));
    let mut rng = Rng(seed.wrapping_mul(0x9E37_79B9_7F4A_7C15) | 1);
    for i in (1..data.len()).rev() {
        let j = rng.below(i + 1);
        data.swap(i, j);
    }
    let mut out = BufWriter::with_capacity(1 << 22, File::create(&args[2]).expect("cannot create the output"));
    out.write_all(data.as_flattened()).expect("cannot write the output");
    out.flush().expect("cannot write the output");
    println!("{} positions mixed, scores at {percent}%", data.len());
}
