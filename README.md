# Trinity

A UCI chess engine in Rust with an NNUE evaluation.

**For testers:** the current release is
[1.2.0](https://github.com/ayman803/trinity/releases/tag/v1.2.0). The
`main` branch is ongoing development and is not meant for testing.
Which file: the `x86-64-v3` (AVX2) file is about 1.5 times as fast;
use `x86-64-v2` only if v3 will not start. `linux-aarch64-musl` is a
static 64-bit ARM Linux build and is also intended to run on Android. For
DroidFish and Android-native use, the separate Android workflow builds a
Bionic-linked `aarch64-linux-android` executable with a 16 KiB ELF page
alignment. Prefer that Bionic artifact on Android; keep the musl artifact
for portable Linux/ARM distribution.

I want to build a better mousetrap. I'm not a programmer, so Claude writes the code and I call the shots. I'd rather try an original idea and fail than to have no original ideas at all.

Claude (Anthropic's AI) writes the code in Claude Code. I run every test
on my own two machines and decide what gets merged. No code is copied from
other engines.

Since 3 December 2026 (after release 1.2.0) Trinity may use published
ideas, for example from the Chess Programming Wiki or a paper, each with
its source named in ESTIMATES.md. The code for them is still written from
scratch: nobody looks at other engines' code, and the originality checks
run before every release. Up to 1.2.0 the rule was stricter: from 13
October no new idea came from other engines at all.

Every prediction and result is logged in
[ESTIMATES.md](ESTIMATES.md), including the ones that went wrong.

## Building

```
cargo build --release
```

or `make EXE=<name> [EVALFILE=<net>]`. The network in `nets/default.nnue`
is built into the binary. `trinity bench` prints `<nodes> nodes <nps> nps`.

UCI options: `Hash`, `Threads` (more than one thread is supported),
`Move Overhead`, `SyzygyPath`.

**How it was built:** [the story, with numbers](docs/how-trinity-was-built.md): written by Claude, directed and tested by a non-programmer; CCRL 40/15 rates 1.0.0 at about 3520.

## What's inside

- Bitboards, legal move generation, perft-tested.
- Alpha-beta (PVS) with the usual pruning, reductions and extensions,
  history-based move ordering, correction history, Lazy SMP.
- NNUE: (768x8 king buckets, mirrored -> 1024)x2 -> 8 output buckets,
  SCReLU. Trained from scratch on 3.65 billion Leela-derived positions.
  Trained first on Trinity's own games, then on Leela-derived data.
- Syzygy tablebases.

The Windows `.bat` files and `scripts/` are what I use to generate data,
train networks and run SPRT tests. [GUIDE.md](GUIDE.md) explains them.

## Credits

- Code: Claude (Anthropic), directed and tested by Ayman Mikhail.
- Trainer: [bullet](https://github.com/jw1912/bullet) by Jamie Whiting and
  contributors.
- Training data: Leela Chess Zero self-play positions, in the binpack form
  the Stockfish community published for its own training. Thanks to both.
- Tablebases: Syzygy by Ronald de Man, read with
  [shakmaty-syzygy](https://github.com/niklasf/shakmaty-syzygy) by Niklas
  Fiekas.
- Testing: [fastchess](https://github.com/Disservin/fastchess), Stefan
  Pohl's UHO books, python-chess for perft checks, and the engines
  Trinity is measured against: akimbo, Patricia, Bread, Prune and Hobbes;
  and the [CCRL](https://computerchess.org.uk/ccrl/) testers, who rate it.
- Ideas: the Chess Programming Wiki and the open engine community.

## Licence

GPL-3.0-or-later, see [LICENSE](LICENSE).
