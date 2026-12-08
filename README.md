# Knapsack Blitz Solver

![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)
![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/dewhush/makefun-knapsack-1607B/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/dewhush/makefun-knapsack-1607B/reward.svg)

Exact 0/1 knapsack solver in Python 3.13 (standard library only) for the
[make.fun bounty](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313).

`main.py` reads the batch in `/input/<id>.in` and writes one exact optimum
per case to `/output/<id>.out`. Per case it picks the cheapest exact method:
all-fit sum, Pareto frontier of nondominated states (with an abort budget),
DP over capacity, DP over value, or meet-in-the-middle. It never allocates
by a huge capacity or total value.

MIT licensed.
