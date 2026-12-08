[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/gunnnntn/knapsack-blitz-bot/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/gunnnntn/knapsack-blitz-bot/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# 0/1 Knapsack Blitz — Fastest Solver

Exact 0/1 knapsack solver (Python 3.13, standard library only) for the
[make.fun bounty](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313).

## How it works

`main.py` reads one batch from `/input/<id>.in` and writes the answers to
`/output/<id>.out` (one maximum total value per case). Each case is solved
exactly by the cheapest method its bounds allow:

- **All fit** — if the usable items' total weight is at most `W`, the answer
  is their total value.
- **Capacity DP** — when `n × W` is small, one list-comprehension pass per
  item over the capacity array.
- **Value DP** — when `n × total-value` is small, a min-weight DP over
  values instead.
- **Meet-in-the-middle** — when `n ≤ 30`, split the items, enumerate both
  halves, prune the right half to its Pareto frontier and binary-search it.

Two exact reductions keep the work small before dispatch: zero-value items
are dropped, and among items of equal weight only the `W // w` largest
values can ever be used.

## Testing

- All 4 public examples reproduce the kit reference outputs byte-identically.
- 660 randomized cases cross-checked against independent verifiers (subset
  enumeration for `n ≤ 20`, Pareto-frontier solver otherwise).
- Worst-case benchmarks on this machine (incl. Python startup): 1.2M-cell
  capacity DP ~92 ms, 20,000 items with `W = 60` ~50 ms, meet-in-the-middle
  `n = 30` ~118 ms, 1,500 small cases ~49 ms.
