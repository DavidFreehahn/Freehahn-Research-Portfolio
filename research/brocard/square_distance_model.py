#!/usr/bin/env python3
"""square_distance_model.py -- Logged 49.1: Open 17.6 and Brocard as one kind of problem.

Open 17.6 asks why the distance from L = lcm(1..n) up to the next square stops being a square after n = 36.
That distance a^2 - L (a = ceil(sqrt L)) is a square b^2 exactly when L = x*y with x <= y both even and (x+y)/2 = a,
that is, when L has a divisor x within about sqrt(2f) L^(1/4) of sqrt(L) (f = a - sqrt L). Brocard's n! + 1 = m^2 is
n! = x(x+2): a divisor of n! within about 1 of sqrt(n!).

The model: the logarithms of the divisors of N are roughly Gaussian, with mean ln sqrt(N) and variance
sum (ln p)^2 k(k+2)/12 over p^k || N, so their density at the centre is tau(N)/sqrt(2 pi var). The expected number of
hits is that density times the width of the window in log scale, times the share of divisor pairs that are both even.
It is a heuristic, not a proof. Standard library only; a few seconds.
"""
from math import exp, isqrt, lgamma, log, pi, sqrt


def primes(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, isqrt(p) + 1))]


def nu_fact(n, p):
    e, q = 0, p
    while q <= n:
        e += n // q
        q *= p
    return e


def density(exps):
    tau = 1
    for k in exps.values():
        tau *= k + 1
    var = sum(log(p) ** 2 * k * (k + 2) / 12 for p, k in exps.items())
    return tau / sqrt(2 * pi * var)


rows, prev = [], None
for n in range(4, 4001):
    E = {p: max(k for k in range(1, 64) if p ** k <= n) for p in primes(n)}
    if E == prev:
        continue                       # lcm(1..n) changes only at prime powers
    prev = E
    L = 1
    for p, k in E.items():
        L *= p ** k
    a = isqrt(L)
    a += a * a < L
    d = a * a - L
    hit = isqrt(d) ** 2 == d
    e2 = E[2]
    expected = density(E) * (2 * sqrt(2) / 3) * exp(-log(L) / 4) * (e2 - 1) / (e2 + 1)   # mean of sqrt(2f) is 2 sqrt 2/3
    rows.append((n, hit, expected))

hits = [n for n, h, _ in rows if h]
print("Open 17.6: jumps n of lcm(1..n) at which the distance to the next square is a square:", hits)
print(f"  jumps up to 36: {len([n for n, _, _ in rows if n <= 36])}, hits {len([n for n in hits if n <= 36])}, "
      f"model {sum(e for n, _, e in rows if n <= 36):.2f}")
for lo, hi in ((37, 60), (61, 100), (101, 4000)):
    print(f"  model, expected hits for {lo} <= n <= {hi}: {sum(e for n, _, e in rows if lo <= n <= hi):.4f}; "
          f"actual {len([n for n in hits if lo <= n <= hi])}")

br, tot = {}, 0.0
for n in range(4, 61):
    ex = {p: nu_fact(n, p) for p in primes(n)}
    e2 = ex[2]
    E = density(ex) * exp(-lgamma(n + 1) / 2) * (e2 - 1) / (e2 + 1)                  # log-window about 1/sqrt(n!)
    br[n] = E
    if n >= 8:
        tot += E
print("Brocard, the same model: expected solutions "
      + ", ".join(f"{br[n]:.2f} at n = {n}" for n in (4, 5, 7))
      + f"; {br[8]:.3f} at n = 8, {br[20]:.1e} at n = 20; {tot:.3f} for all n >= 8 together")
