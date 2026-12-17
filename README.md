# Quartz Sigma Ledger

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/tukangfitnah/quartz-sigma-ledger/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/tukangfitnah/quartz-sigma-ledger/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Entry for the make.fun "128 Big Numbers Divisor Sum: Fastest Python" bounty:
exact sum-of-divisors for up to 128 integers below 2^62.

`main.py` reads `/input/<id>.in` (or stdin locally): N, then N integers.
It writes one sigma value per line to `/output/<id>.out` (or stdout).

Approach: one primorial gcd strips every prime factor up to 97, a
deterministic Miller-Rabin witness set exact below 2^64 settles primality,
and Brent's Pollard rho with batched gcds splits the remaining composites.
Sigma is assembled multiplicatively from prime exponents; duplicate inputs
in a batch are answered from a cache. No network, no randomness.
