#!/bin/bash
# Trinity 2.0, turn zero (docs/trinity-2-plan.md; Ayman's yes of 25 December
# 2026): makes positions from Trinity's own games on a rented Linux machine
# and copies them to Ayman's own storage bucket. Started by the machine
# itself from cloud/turn-zero-trial.yaml; nobody signs in to it.
#
# It gets these settings from the template: BUCKET, ENGINE_COMMIT,
# EXPECT_BENCH, POSITIONS (in all), CHUNK (positions a file),
# RUN_MINUTES (no new file is begun after this), NODES (a move), NAME,
# FLOOR (the least the whole run must promise after its first hour),
# OPTIONS (more datagen settings, for example "plain=1"; may be empty),
# BUNDLE (this many files are mixed into one big file to download; 0 or
# empty: none), BIG_FIRST (the number of the first big file, 1 if empty: a
# second run counts on, so that no two files share a name), SCORES (the scores' size in hundredths, 100 = as made).
#
# The generator writes a game's positions next to each other, and the
# trainer reads from front to back, so the positions must be shuffled
# (tools/net/mix.rs). Each file is shuffled and saved at once, against the
# machine being taken back; every BUNDLE files, those are mixed again
# into one big file, <name>-big-1.data and so on: only these are
# downloaded.
#
# The machine switches itself off when the script ends, for whatever
# reason; the template also sets a hard limit before this script starts.
# Whatever happens, report.txt says how far it came.

set -uo pipefail
WORK=/work
REPORT=$WORK/report.txt
mkdir -p "$WORK/out" "$WORK/keep"
cd "$WORK" || exit 1

say() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" | tee -a "$REPORT"; }
save_report() { aws s3 cp --only-show-errors "$REPORT" "s3://$BUCKET/$NAME/report.txt"; }
# Mixes the files made since the last big one into the next big one.
BIG=$(( ${BIG_FIRST:-1} - 1 ))
bundle() {
  local parts=("$WORK"/keep/*.data) out
  [ -e "${parts[0]}" ] || return 0
  BIG=$(( BIG + 1 ))
  out=$WORK/out/$NAME-big-$BIG.data
  "$WORK/mix" "$(( 1000 + BIG ))" 100 "$out" "${parts[@]}" >> /dev/null || { say "Big file $BIG could not be mixed; its ${#parts[@]} small files are saved."; return 1; }
  if aws s3 cp --only-show-errors "$out" "s3://$BUCKET/$NAME/$(basename "$out")"; then
    say "BIG FILE $BIG saved: $(( $(stat -c %s "$out") / 32 )) positions from ${#parts[@]} files, $(stat -c %s "$out") bytes, fingerprint $(sha256sum "$out" | cut -c1-16)"
  else
    say "Big file $BIG could not be saved; its ${#parts[@]} small files are."
  fi
  rm -f "$out" "${parts[@]}"
}
finish() {
  bundle
  say "END: $1"
  tail -c 200000 /var/log/turn-zero.log > "$WORK/log.txt" 2>/dev/null
  save_report
  aws s3 cp --only-show-errors "$WORK/log.txt" "s3://$BUCKET/$NAME/log.txt"
  shutdown -h now
  exit 0
}

say "TRINITY 2.0, TURN ZERO: $NAME"
say "Processor: $(sed -n 's/^model name[^:]*: *//p' /proc/cpuinfo | head -1); cores: $(nproc)"
save_report || say "The bucket could not be written to."

export HOME=/root
dnf -y -q install git gcc || finish "FAILED: the build tools could not be installed"
curl -sSf --retry 8 --retry-all-errors https://sh.rustup.rs | sh -s -- -y -q --profile minimal || finish "FAILED: Rust could not be installed"
source "$HOME/.cargo/env"
git -C "$SOURCE" checkout -q --detach "$ENGINE_COMMIT" || finish "FAILED: the engine's commit was not found"
RUSTFLAGS="-C target-cpu=native" cargo build -q --release --manifest-path "$SOURCE/Cargo.toml" --target-dir "$WORK/target" || finish "FAILED: the engine did not build"
ENGINE=$WORK/target/release/trinity
BENCH=$("$ENGINE" bench | tail -1)
say "Engine: commit $(git -C "$SOURCE" rev-parse --short=10 HEAD), bench $BENCH"
[ "$(echo "$BENCH" | cut -d' ' -f1)" = "$EXPECT_BENCH" ] || finish "FAILED: bench is not $EXPECT_BENCH, so this is not the same engine"
rustc --edition 2021 -O -o "$WORK/mix" "$SOURCE_FILES/mix.rs" || finish "FAILED: the shuffler did not build"
save_report

BEGAN=$SECONDS
MADE=0
FILE=0
while [ "$MADE" -lt "$POSITIONS" ] && [ $(( SECONDS - BEGAN )) -lt $(( RUN_MINUTES * 60 )) ]; do
  FILE=$(( FILE + 1 ))
  T=$SECONDS
  rm -rf "$WORK/chunk"
  "$ENGINE" datagen "threads=$(nproc)" "positions=$CHUNK" "nodes=$NODES" "out=$WORK/chunk" ${OPTIONS:-} || finish "FAILED: the generator stopped in file $FILE"
  OUT=$WORK/out/$NAME-$(printf %03d "$FILE").data
  "$WORK/mix" "$FILE" "${SCORES:-100}" "$OUT" "$WORK"/chunk/*.data || finish "FAILED: file $FILE could not be shuffled"
  rm -rf "$WORK/chunk"
  BYTES=$(stat -c %s "$OUT")
  [ $(( BYTES % 32 )) = 0 ] && [ "$BYTES" -gt 0 ] || finish "FAILED: file $FILE has a broken size ($BYTES bytes)"
  N=$(( BYTES / 32 ))
  D=$(( SECONDS - T ))
  SUM=$(sha256sum "$OUT" | cut -c1-16)
  aws s3 cp --only-show-errors "$OUT" "s3://$BUCKET/$NAME/$(basename "$OUT")" || finish "FAILED: file $FILE could not be saved"
  MADE=$(( MADE + N ))
  say "File $FILE saved: $N positions in $D s, $(( N * 3600 / (D > 0 ? D : 1) )) an hour; $BYTES bytes, fingerprint $SUM; $MADE in all"
  python3 -I - "$OUT" <<'PY' | tee -a "$REPORT"
import random, struct, sys
data = open(sys.argv[1], "rb").read()
n = len(data) // 32
random.seed(1)
pick = random.sample(range(n), min(n, 200000))
score = sorted(abs(struct.unpack_from("<h", data, 32 * i + 24)[0]) for i in pick)
res = [data[32 * i + 26] for i in pick]
print("    side to move won %.1f%%, drew %.1f%%, lost %.1f%%; size of the score: middle one %d, nine in ten below %d" % (
    100 * res.count(2) / len(res), 100 * res.count(1) / len(res), 100 * res.count(0) / len(res), score[len(score) // 2], score[int(len(score) * .9)]))
PY
  if [ "${BUNDLE:-0}" -gt 0 ]; then
    mv "$OUT" "$WORK/keep/"
    [ $(( FILE % BUNDLE )) != 0 ] || bundle
  else
    rm -f "$OUT"
  fi
  # Too slow to be worth its money: after an hour, stop if the whole time
  # would give fewer positions than FLOOR (0 or empty: no such check).
  GONE=$(( SECONDS - BEGAN ))
  if [ "${FLOOR:-0}" -gt 0 ] && [ "$GONE" -ge "${FLOOR_AFTER:-3600}" ]; then
    WOULD=$(( MADE * RUN_MINUTES * 60 / GONE ))
    say "    at this speed: $WOULD positions in $RUN_MINUTES minutes (at least $FLOOR wanted)"
    [ "$WOULD" -ge "$FLOOR" ] || finish "STOPPED: too slow, ask Ayman before going on"
  fi
  save_report
done
D=$(( SECONDS - BEGAN ))
say "RATE: $MADE positions in $(( D / 60 )) minutes on $(nproc) cores, $(( MADE * 3600 / D )) an hour, $(( MADE * 3600 / D / $(nproc) )) an hour for each core"
finish "DONE"
