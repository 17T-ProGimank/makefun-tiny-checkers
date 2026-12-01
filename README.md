[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/17T-ProGimank/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/17T-ProGimank/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers

A checkers engine (English draughts, OpenSpiel dialect) in under 4 KB of
Python 3.13 standard library, built for the
[make.fun tiny-checkers bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

Referral code: `m4psg5rh` — https://make.fun/r/m4psg5rh

Run: `python3 main.py` (talks to the contest env at `MAKEFUN_ENV_URL`).

## How it plays

- **Board:** the 32 dark squares as Python ints (bitboards for black,
  white and kings), with precomputed step/jump tables.
- **Search:** negamax alpha-beta with iterative deepening to a fixed
  node budget per move (12,000 nodes; 24,000 in endgames with 12 or
  fewer pieces). No clock, no unseeded randomness, so every trial
  replays move for move.
- **Transposition table:** keyed by the exact position tuple — no
  Zobrist hashing, no collisions.
- **Move ordering:** transposition-table move first, then captures by
  the value of the pieces taken, then crowning moves.
- **Quiescence:** when depth runs out while a capture is available the
  search extends through the forced captures, so a leaf never has a
  capture to make.
- **Evaluation (from Black's perspective):** man 100, king 200; men earn
  advancement, centre and back-rank-guard bonuses and pay an edge
  penalty; kings earn a centralisation bonus; a trade term grows as
  pieces leave the board.

## Protocol

The engine asks for the game in play (`POST /game`), sends each move
as the squares its piece stands on in turn (`c3d4`, `a3c5e7`), and
plays lost positions out to mate instead of resigning. It never sends
an illegal move: if its computed move is not in the env's legal list
it falls back to the first legal move.

## Files

- `main.py` — the whole engine (under 4,096 bytes)
- `LICENSE` — MIT
