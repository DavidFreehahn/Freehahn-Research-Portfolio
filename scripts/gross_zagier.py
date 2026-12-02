#!/usr/bin/env python3
"""Gross-Zagier predictor for singular moduli (Supplement 24).

For coprime negative fundamental discriminants d1, d2 with D = d1*d2, Gross-Zagier
("On singular moduli", J. reine angew. Math. 355 (1985), Theorem 1.3) give

  J(d1,d2)^2 = +- prod_{x^2 < D, x^2 = D mod 4} F((D - x^2)/4),
  J(d1,d2)   = ( prod over class representatives (j(t1) - j(t2)) )^(4/(w1 w2)),
  F(m)       = prod_{n n' = m} n^eps(n'),  eps multiplicative on primes:
               eps(p) = (d1/p) if p does not divide d1, else (d2/p).

So the full factorization of J^2 is predicted from d1, d2 alone. A prime p can divide J
only if p <= D/4 and eps(p) = -1 (p does not split in either field).

Standard library only.
  python3 gross_zagier.py -43 -163          predicted factorization of J^2
  python3 gross_zagier.py --who 71 --upto 200   pairs with |d| <= 200 where 71 divides J
"""
import sys
from math import gcd


def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def kron(d, p):
    if p == 2:
        return 0 if d % 2 == 0 else (1 if d % 8 in (1, 7) else -1)
    a = d % p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


def is_fundamental(d):
    if d >= 0:
        return False
    if d % 4 == 1:
        return all(e == 1 for e in factor(-d).values())
    if d % 4 == 0:
        m = d // 4
        return m % 4 in (2, 3) and all(e == 1 for e in factor(-m).values())
    return False


def eps(p, d1, d2):
    return kron(d1, p) if d1 % p else kron(d2, p)


def F(m, d1, d2):
    """prime -> exponent of F(m)."""
    fm = factor(m)
    primes = list(fm)
    out = {}
    def divisors(i, n):
        if i == len(primes):
            yield n; return
        p = primes[i]
        for e in range(fm[p] + 1):
            yield from divisors(i + 1, n * p ** e)
    for n in divisors(0, 1):
        nprime = m // n
        e = 1
        for p, k in factor(nprime).items():
            e *= eps(p, d1, d2) ** k
        if e and n > 1:
            for q, k in factor(n).items():
                out[q] = out.get(q, 0) + e * k
    return out


def predict_J2(d1, d2):
    assert is_fundamental(d1) and is_fundamental(d2) and gcd(d1, d2) == 1, "need coprime fundamental discriminants"
    D = d1 * d2
    tot = {}
    x = D % 2
    while x * x < D:
        for xs in ((x,) if x == 0 else (x, -x)):
            m = (D - xs * xs) // 4
            for q, k in F(m, d1, d2).items():
                tot[q] = tot.get(q, 0) + k
        x += 2
    return {q: k for q, k in sorted(tot.items()) if k}


def fmt(f):
    return " * ".join(f"{p}^{k}" if k > 1 else f"{p}" for p, k in f.items()) or "1"


def main(argv):
    if argv and argv[0] == "--who":
        p = int(argv[1]); upto = int(argv[3]) if len(argv) > 3 else 200
        ds = [-d for d in range(3, upto + 1) if is_fundamental(-d)]
        hits = []
        for i, a in enumerate(ds):
            for b in ds[i + 1:]:
                if gcd(a, b) == 1 and a * b >= 4 * p:
                    f = predict_J2(a, b)
                    if p in f:
                        hits.append((a, b, f[p]))
        print(f"{p} divides J(d1,d2) for {len(hits)} coprime pairs with |d| <= {upto}")
        for a, b, k in hits[:25]:
            print(f"   ({a},{b})  exponent in J^2: {k}")
        return 0
    d1, d2 = int(argv[0]), int(argv[1])
    f = predict_J2(d1, d2)
    print(f"J({d1},{d2})^2 = +- {fmt(f)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
