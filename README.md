# Tiny Checkers — K120

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/yamamoto78/tiny-checkers-engine-v3/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/yamamoto78/tiny-checkers-engine-v3/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,096 bytes of Python, written for make.fun's "The strongest checkers engine in 4 KB of Python" bounty. It plays 8x8 English draughts (OpenSpiel dialect: compulsory captures, multi-jumps, crowning ends the move, no flying kings) against the house ladder through the env at `MAKEFUN_ENV_URL`.

This is the king-120 variant (K120): the same engine as the K130 entry, with the king value tuned from 130 to 120, plus the v5 search fix — a stable sort of root moves by exact score (narrow-window bounds are no longer sorted as exact values) and a transposition-table/history clear at the start of each game. Fixed-gauntlet scores: trial-1 47.0/48 (depth-2 23.5 + depth-4 23.5), trial-2 47.0/48 (depth-2 24.0 + depth-4 23.0), combined 94.0/96 — the only variant that never lost to the previous best (v5full, 92.5/96) on either set.

How it plays: bitboard move generator (full legal moves, compulsory captures, multi-jumps, crowning), alpha-beta search with iterative deepening to a fixed node budget (sized from the remaining clock, never from a wall clock), a transposition table, killer moves and a history table for ordering, quiescence that extends through every forced capture, and an evaluation of material (man 100, king 120) with piece-square tables plus a trade term. Deterministic: the same position always gets the same move.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 -P -s main.py
```

`main.py` is the whole engine (Python 3.13 standard library only, 4,047 bytes). It serves each game from the env, searches, and sends its moves until the trial is over.

---

<sub>Entered on [make.fun](https://make.fun/?ref=zpha5r25&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
