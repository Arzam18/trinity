#!/bin/bash
# Fetch the referee program (Stockfish, ready-made) for loss forensics and
# the move-similarity check, WITHOUT its source code (owner's rule of 3
# December 2026: nobody looks at other engines' code; CLAUDE.md, "Fence").
# Stockfish's release archive carries the program and a source folder; this
# takes out only the program and deletes the archive at once.
#
# Usage: bash release/get_referee.sh <empty folder to put it in> [version tag]
# Result: <folder>/stockfish (Linux, AVX2). Cloud sessions only.
set -euo pipefail
dest="${1:?give a folder for the program}"
tag="${2:-sf_18}"
file="stockfish-ubuntu-x86-64-avx2"
mkdir -p "$dest"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
curl -sSL --fail -o "$tmp/sf.tar" "https://github.com/official-stockfish/Stockfish/releases/download/$tag/$file.tar"
# Only the one program file leaves the archive.
tar -xf "$tmp/sf.tar" -C "$tmp" --wildcards "*/$file" --no-anchored
found="$(find "$tmp" -type f -name "$file" | head -1)"
[ -n "$found" ] || { echo "The program was not found in the archive."; exit 1; }
mv "$found" "$dest/stockfish"
chmod +x "$dest/stockfish"
echo "Referee program ready: $dest/stockfish ($(printf 'uci\nquit\n' | "$dest/stockfish" | grep -m1 '^id name' | cut -c9-)); no source code kept."
