#!/usr/bin/env python3
"""Collect ending positions from Trinity's own games, with the score
Trinity printed in the game (advisor's note of 7 December 2026).

  python3 -I cloud/endings_from_games.py <out.jsonl> <pgn files...>

Reads PGN files whose move comments carry each engine's score (the CCRL
tournament files in games/ccrl and the calibration files in
trinity-results/games). For every position with 13 pieces or fewer in
which Trinity is to move and printed a score, it writes one line:
fen, Trinity's score in centipawns (for Trinity), the game's result for
Trinity, the file, the game's number in it and the move number.
Book moves and moves without a score are skipped.
"""
import io
import json
import re
import sys

import chess
import chess.pgn

sys.dont_write_bytecode = True
SCORE = re.compile(r"([+-]?\d+\.\d+|[+-]?M\d+|[+-]?#-?\d+)/\d+")


def score_cp(comment):
    m = SCORE.search(comment or "")
    if not m:
        return None
    t = m.group(1)
    if "M" in t or "#" in t:
        return -3000 if "-" in t else 3000
    return int(round(float(t) * 100))


def main():
    out = open(sys.argv[1], "w")
    total = 0
    for path in sys.argv[2:]:
        text = open(path, encoding="utf-8", errors="replace").read()
        handle = io.StringIO(text)
        number = 0
        while True:
            game = chess.pgn.read_game(handle)
            if game is None:
                break
            number += 1
            white, black = game.headers.get("White", ""), game.headers.get("Black", "")
            if "Trinity" in white:
                trinity = chess.WHITE
            elif "Trinity" in black:
                trinity = chess.BLACK
            else:
                continue
            res = {"1-0": 1.0, "0-1": 0.0, "1/2-1/2": 0.5}.get(game.headers.get("Result", ""))
            if res is None:
                continue
            res_trinity = res if trinity == chess.WHITE else 1.0 - res
            opponent = black if trinity == chess.WHITE else white
            board = game.board()
            for node in game.mainline():
                if board.turn == trinity and len(board.piece_map()) <= 13:
                    cp = score_cp(node.comment)
                    if cp is not None:
                        out.write(json.dumps({"fen": board.fen(), "trinity_cp": cp, "res_trinity": res_trinity,
                                              "file": path.split("/")[-1], "game": number, "move": board.fullmove_number,
                                              "opponent": opponent}) + "\n")
                        total += 1
                board.push(node.move)
        print("%s: %d games" % (path.split("/")[-1], number), flush=True)
    print("positions written: %d" % total)
    return 0


if __name__ == "__main__":
    sys.exit(main())
