# Trinity Android ARM64 Bionic verification notes

## Decision: Bionic for DroidFish

The existing `aarch64-unknown-linux-musl` build is a static Linux ARM64
executable. The project README already describes it as intended for Android,
and it can remain a useful portable single-file Linux/ARM build. This port
adds a native Android target (`aarch64-linux-android`) linked through the
Android NDK, with `/system/bin/linker64` and Android Bionic system libraries.
For DroidFish/Android, prefer the Bionic artifact; retain musl for generic
Linux ARM distribution and as an alternate static build.

## Stack-size audit

The existing code requests 64 MiB stacks for the main engine thread, UCI
search thread, Lazy-SMP helper threads, and datagen workers through
`uci::STACK_SIZE`.

On Android only, `STACK_SIZE` is now 4 MiB. Non-Android builds retain the
original 64 MiB constant. All listed thread creation sites use the common
constant, so this affects the main thread, search thread, Lazy-SMP helper
threads, and data-generation workers consistently.

The search depth is capped at `MAX_PLY = 128`. Large persistent search
structures are heap-backed: history tables, correction histories, LMR table,
PV table, NNUE accumulators, refresh cache, and root-node table are Box/Vec
allocations. The remaining per-ply state includes bounded move lists and
scoring arrays. Four MiB is a conservative Android-specific stack allocation
relative to this bounded search path and avoids reserving 64 MiB per thread.

This is a source-structure audit, not a compiler-generated stack-frame report
or an on-device worst-case stack-watermark measurement. The GitHub build
verifies compilation and ELF structure; DroidFish depth stress remains the
runtime validation step.

## Build configuration

- Rust target: `aarch64-linux-android`
- NDK: r27c (`27.2.12479018`)
- Android API: 24
- CPU target: generic ARMv8-A
- Target-specific `CARGO_TARGET_AARCH64_LINUX_ANDROID_RUSTFLAGS` keeps Android CPU flags off host build scripts
- NEON enabled; DotProd explicitly disabled
- Linker: `aarch64-linux-android24-clang`
- Page alignment: 16 KiB max/common page size
- Output: Bionic PIE executable

## Network availability

The supplied source archive contains only `nets/README.md`, not
`nets/default.nnue`. `build.rs` already treats the network as optional and
uses the engine's hand-written evaluation if no network is present. The
workflow reports this clearly rather than inventing or substituting a model.

## Verification still required in GitHub Actions/device

- Host unit tests and bench
- Android Cargo cross-build
- AArch64 PIE and `/system/bin/linker64`
- Every PT_LOAD alignment >= 0x4000
- Bionic `libc.so` dependency and no musl/C++ runtime dependency
- Android UCI startup and deep-search stack stress in DroidFish
