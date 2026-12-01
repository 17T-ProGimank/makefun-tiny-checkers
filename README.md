# Tiny Checkers

A checkers engine (English draughts, OpenSpiel dialect) in under 4 KB of
Python 3.13 standard library, built for the make.fun tiny-checkers bounty.

## How it plays

- **Board:** the 32 dark squares as Python ints (bitboards for black,
  white and kings), with precomputed step/jump tables.
- **Search:** negamax alpha-beta with iterative deepening to a fixed
  cumulative node budget per move (12,000 nodes; 24,000 in endgames with
  12 or fewer pieces). No clock, no unseeded randomness, so every trial
  replays move for move.
- **Transposition table:** keyed by the exact position tuple (black bits,
  white bits, kings bits, side to move, quiet-ply count) — no Zobrist
  hashing, no collisions.
- **Move ordering:** transposition-table move first, then captures by the
  value of the pieces taken, then crowning moves.
- **Quiescence:** when depth runs out while a capture is available the
  search extends through the forced captures, so a leaf never has a
  capture to make. Forty plies without a capture is a draw inside the
  search.
- **Evaluation (from Black's perspective):** man 100, king 200; men earn
  advancement, centre and back-rank-guard bonuses and pay an edge
  penalty; kings earn a centralisation bonus; a trade term grows as
  pieces leave the board, so the side ahead in material gets more ahead.

## Protocol

The engine talks to the contest env at `MAKEFUN_ENV_URL`: it asks for
the game in play (`POST /game`), sends each move as the squares its
piece stands on in turn (`c3d4`, `a3c5e7`), and plays lost positions out
to mate instead of resigning. It never sends an illegal move: if its
computed move is not in the env's legal list it falls back to the first
legal move.

## Files

- `main.py` — the whole engine (under 4,096 bytes)
- `LICENSE` — MIT
