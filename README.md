[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/17T-ProGimank/makefun-tiny-checkers/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/17T-ProGimank/makefun-tiny-checkers/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

# Tiny Checkers — Round 4

A 4 KB checkers engine (English draughts, OpenSpiel rules) in pure
Python 3.13 standard library, written for the
[make.fun tiny-checkers bounty](https://make.fun/c/tiny-checkers-01-run-20261201).

Referral code: `m4psg5rh` — https://make.fun/r/m4psg5rh

Run it with `python3 main.py`; it talks to the contest environment
through `MAKEFUN_ENV_URL`.

## What changed in round 4

Round 3 lost games on the clock: a 10,000-node budget per move spent
the whole 360-second trial budget before the 24th game (9 games lost
on time on practice trial-0). Round 4 fixes the two things the
tuning found:

- **Late-move reductions start at the 2nd move** (`j>=1`, was `j>=3`):
  every non-first quiet move is searched at reduced depth first and
  re-searched only if it looks good. Worth about +57 Elo over round 3
  on 48 practice games.
- **Node budget 7,000 per move** (was 10,000; 14,000 in the endgame):
  the search is a little shallower, but the trial now finishes all
  24 games inside the clock — practice trials 0–2 average Elo 1184
  with zero games lost on time.

## How it plays

- **Board:** the 32 dark squares live in three Python ints (bitboards
  for black, white and kings). Step/jump tables are precomputed, and a
  move is one packed int: from-square, to-square, crown flag, and the
  whole jump path for multi-jumps.
- **Search:** negamax alpha-beta with iterative deepening inside a
  fixed node budget per move — 7,000 nodes, 14,000 once 12 or fewer
  pieces remain. Principal-variation search with null-window probes,
  late-move reductions from the second move, a transposition table,
  killer moves and a history table. No clock and no unseeded
  randomness, so any trial replays move for move.
- **Quiescence:** if depth runs out while a capture is on the board,
  the search follows the forced captures to the end, so a leaf never
  sits on an available capture. Forty quiet plies in a row score 0.
- **Evaluation (Black's side):** man 100, king 200. Men gain for
  advancing, for the centre and for guarding the back rank, and lose
  for hugging the edge; kings gain for centralising. A trade bonus
  grows as pieces come off the board.
- **Move order:** transposition-table move first, then captures scored
  by the value of the pieces taken, then crowning moves, then killers,
  then history.
- **Protocol:** it asks the env for the current game (`POST /game`),
  answers each move as the squares the piece visits (`c3d4`,
  `a3c5e7`), plays lost positions out to mate, and never sends an
  illegal move — if its choice is not in the env's legal list it
  falls back to the first legal move.

## Files

- `main.py` — the entire engine (under 4,096 bytes)
- `LICENSE` — 0BSD
