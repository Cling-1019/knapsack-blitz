[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Cling-1019/knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Cling-1019/knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# 0/1 Knapsack Blitz — Fastest Solver

Entry for [0/1 Knapsack Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) on [make.fun](https://make.fun).

A Python 3.13 program that answers batches of exact 0/1 knapsack
instances, standard library only, no network.

## How it runs

The entrypoint is `main.py` at the repository root. Per test it reads the
batch from `/input/<id>.in` (the only file in `/input`) and writes its
answers to `/output/<id>.out`. When `/input` holds no case file it reads
from standard input and writes to standard output, so it can also be run
directly:

```
python3 main.py < case.in > answers.out
```

Input: first line `T`, then per case a line `N W`, then `N` lines
`weight value`. Output: one line per case, the exact maximum total value
within capacity `W`, or `0` when nothing fits.

## Algorithm

Every case meets at least one of four bounds, and the solver picks the
cheapest exact method per case:

- everything fits (usable items' total weight at most `W`): sum the values.
- at most 30 usable items: meet in the middle (two halves, sorted
  prefix-maxima, binary search).
- `n * W` small: DP over capacities (reversed in-place loop).
- `n * total value` small: DP over values (min weight per value).
- otherwise (only as a fallback): Pareto-frontier DP.

Usable items are those with weight at most `W` and value above 0; a
weight class keeps only its best `W // w` items by value, since no more
of that weight can ever fit.

## Local verification

All four public examples pass (ex1-brief, ex2-brief, ex3-edges,
p1-practice), plus 400 random cases checked against independent
implementations (exhaustive subsets for small `n`, textbook DP, and a
separate Pareto-frontier reference for large capacities). On this machine
(Python 3.12) the p1-practice example takes about 0.08 s of CPU.
