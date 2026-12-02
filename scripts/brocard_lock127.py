#!/usr/bin/env python3
"""brocard_lock127.py -- Supplement 55 (Master 12): the 71/127 lock on the Brocard-Pell unit, tested for 4 <= n <= 55.

Standard library only, exact integer arithmetic.  Exit 0 iff every check passes.  About 5 seconds.

Setting (Master 12, Supplements 2, 4, 43).  n! = S^2 K with K square-free.  eps = u + v sqrt K is the least unit of Z[sqrt K]
(norm +1 or -1, from the integer continued fraction).  With eps^k = U_k + V_k sqrt K, k is the least k with S | V_k, and the Pell
unit of Z[sqrt(n!)] is x + y sqrt(n!) with x = U_k, y = V_k / S (Theorem 4.1, 43.2).  n!+1 is a square iff y = 1.  So for a
Brocard solution and any prime p > n, p does not divide y.  Proposition 43.7: for p > n, p does not divide v, p | y iff the
rank r of p (least r with p | V_r) divides k.  "The lock fires at (n, p)" means p | y; it excludes n from being a solution.

The conductor k is computed here exactly and fast, as the lcm of the ranks of the prime powers q^e || S (the set {k : q^e | V_k}
is the set of multiples of one number because it is the preimage of a subgroup of <eps>).  That fast method is then checked
against direct iteration of (U_j, V_j) modulo S*71*127 for 4 <= n <= 25 and n = 29, and against the exact Pell unit of n! for
4 <= n <= 16 (continued fraction of sqrt(n!), no modular shortcut).

55.1  The three Brown numbers pass the lock; x mod p equals m mod p.
55.2  Fast method = direct iteration = exact Pell unit.
55.3  The census 8 <= n <= 55: where the lock fires, for p = 71 and p = 127 (and the master's table 13 <= n <= 23).
55.4  Ranks divide p -+ 1; the numbers 70, 72, 126, 128 against 5040 and 8!.
55.5  Comparison: Proposition 45.2 (conductor bound) and the quadratic-residue sieve.
55.6  Local constraint mod 5040: m^2 = 1 has 32 solutions; they are Cerda's 32 classes lambda = m - 71.
"""
import sys
from math import factorial, isqrt, gcd

ok = True
nchecks = 0


def check(label, cond):
    global ok, nchecks
    nchecks += 1
    if not cond:
        ok = False
        print("  FAIL:", label)


def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, isqrt(p) + 1))]


def legendre(n, p):
    v, q = 0, p
    while q <= n:
        v += n // q
        q *= p
    return v


def kernel(n):
    K = S = 1
    for p in primes_upto(n):
        v = legendre(n, p)
        K *= p ** (v % 2)
        S *= p ** (v // 2)
    return K, S


def least_unit(D):
    """First convergent p/q of sqrt(D) with p^2 - D q^2 = +-1 (integer recurrence); returns (p, q, norm)."""
    a0 = isqrt(D)
    m, d, a = 0, 1, a0
    pp, p, qq, q = 1, a0, 0, 1
    while p * p - D * q * q not in (1, -1):
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d
        pp, p = p, a * p + pp
        qq, q = q, a * q + qq
    return p, q, p * p - D * q * q


def pell_plus(D):
    x, y, norm = least_unit(D)
    return (x, y) if norm == 1 else (x * x + D * y * y, 2 * x * y)


def epow(u, v, K, j, m):
    """(u + v sqrt K)^j modulo m, as (U, V)."""
    ra, rb = 1 % m, 0
    a, b = u % m, v % m
    while j:
        if j & 1:
            ra, rb = (ra * a + K * rb * b) % m, (ra * b + rb * a) % m
        a, b = (a * a + K * b * b) % m, (2 * a * b) % m
        j >>= 1
    return ra, rb


def small_prime_factors(N):
    out, d = [], 2
    while d * d <= N:
        if N % d == 0:
            out.append(d)
            while N % d == 0:
                N //= d
        d += 1
    if N > 1:
        out.append(N)
    return out


def rank_mod(u, v, K, m, T):
    """Least r > 0 with V_r = 0 mod m, given that r divides T."""
    assert epow(u, v, K, T, m)[1] == 0
    r = T
    for f in small_prime_factors(T):
        while r % f == 0 and epow(u, v, K, r // f, m)[1] == 0:
            r //= f
    return r


def prime_powers(S):
    out = {}
    for p in primes_upto(200):
        e = 0
        while S % p == 0:
            S //= p
            e += 1
        if e:
            out[p] = e
    assert S == 1
    return out


def conductor(K, S, u, v):
    k = 1
    for q, e in prime_powers(S).items():
        m = q ** e
        T = q ** (2 * e) * (q * q - 1) * 6
        r = rank_mod(u, v, K, m, T)
        k = k * r // gcd(k, r)
    return k


def lock(n, primes=(71, 127)):
    K, S = kernel(n)
    u, v, norm = least_unit(K)
    k = conductor(K, S, u, v)
    out = {}
    for p in primes:
        U, V = epow(u, v, K, k, p)
        r = rank_mod(u, v, K, p, (p * p - 1) * 2)
        out[p] = dict(rank=r, divides=(V == 0), x=U, rank_divides_k=(k % r == 0))
    return dict(K=K, S=S, k=k, norm=norm, u=u, v=v, p=out)


def lock_slow(n, primes=(71, 127)):
    """Direct iteration of eps^j modulo S*71*127 until S | V_j."""
    K, S = kernel(n)
    u, v, _ = least_unit(K)
    M = S
    for p in primes:
        M *= p
    U, V, k = u % M, v % M, 1
    while V % S:
        U, V = (U * u + K * V * v) % M, (U * v + V * u) % M
        k += 1
    return k, {p: (V % p == 0, U % p) for p in primes}


def main():
    LO, HI = 8, 55
    res = {n: lock(n) for n in range(4, HI + 1)}

    # ---- 55.1 -------------------------------------------------------------------------------------------------------
    print("55.1 the Brown numbers pass the lock")
    for n, m in ((4, 5), (5, 11), (7, 71)):
        check(f"n={n}: n!+1 = {m}^2", factorial(n) + 1 == m * m)
        r = res[n]
        for p in (71, 127):
            check(f"n={n}, p={p}: p does not divide y", not r["p"][p]["divides"])
            check(f"n={n}, p={p}: x = m mod p", r["p"][p]["x"] == m % p)
    check("n=7: K=35, S=12, k=2 (71 + sqrt 5040 = (6 + sqrt 35)^2)", (res[7]["K"], res[7]["S"], res[7]["k"]) == (35, 12, 2))
    check("n=6 (not a solution): the lock also passes (so passing is not sufficient)", not res[6]["p"][71]["divides"] and not res[6]["p"][127]["divides"])

    # ---- 55.2 -------------------------------------------------------------------------------------------------------
    print("55.2 fast method = direct iteration = exact Pell unit")
    for n in list(range(4, 26)) + [29]:
        k, d = lock_slow(n)
        check(f"n={n}: conductor k (fast) = k (direct)", k == res[n]["k"])
        for p in (71, 127):
            check(f"n={n}, p={p}: divides and x mod p (fast) = (direct)", d[p] == (res[n]["p"][p]["divides"], res[n]["p"][p]["x"]))
    for n in range(4, 17):
        x, y = pell_plus(factorial(n))
        for p in (71, 127):
            check(f"n={n}, p={p}: exact Pell unit of n!: p | y and x mod p agree", (y % p == 0, x % p) == (res[n]["p"][p]["divides"], res[n]["p"][p]["x"]))
        check(f"n={n}: y = 1 iff Brown number", (y == 1) == (isqrt(factorial(n) + 1) ** 2 == factorial(n) + 1))

    # second route to the conductor, for every n up to 55: k is the least exponent with S | V_k iff S | V_k and S does not divide V_{k/l}
    # for every prime l | k (the set {k : S | V_k} is the set of multiples of one number)
    for n in range(4, HI + 1):
        r = res[n]
        K, S, u, v, k = r["K"], r["S"], r["u"], r["v"], r["k"]
        check(f"n={n}: S | V_k", epow(u, v, K, k, S)[1] == 0)
        check(f"n={n}: k is minimal (S does not divide V_(k/l) for any prime l | k)", all(epow(u, v, K, k // l, S)[1] != 0 for l in small_prime_factors(k)))
    # hypotheses of Proposition 43.7: p > n (true for n <= 55) and p does not divide v
    check("Prop 43.7 hypotheses: 71 and 127 exceed n and do not divide v, for 4 <= n <= 55", all(res[n]["v"] % p != 0 for n in range(4, HI + 1) for p in (71, 127)))

    # ---- 55.3 -------------------------------------------------------------------------------------------------------
    print("55.3 census 8 <= n <= 55")
    fire71 = {n for n in range(LO, HI + 1) if res[n]["p"][71]["divides"]}
    fire127 = {n for n in range(LO, HI + 1) if res[n]["p"][127]["divides"]}
    exp71 = {13} | set(range(17, 24)) | {25, 26, 27, 28} | set(range(30, 56))
    exp127 = {17, 18} | set(range(21, 56))
    check("p=71 fires exactly at 13, 17-23, 25-28, 30-55", fire71 == exp71)
    check("p=127 fires exactly at 17, 18, 21-55", fire127 == exp127)
    master_71 = {13, 17, 18, 19, 20, 21, 22, 23}
    master_127 = {17, 18, 21, 22, 23}
    check("Computation 2.9 (13 <= n <= 23), p = 71", {n for n in fire71 if n <= 23} == master_71)
    check("Computation 2.9 (13 <= n <= 23), p = 127", {n for n in fire127 if n <= 23} == master_127)
    fired = fire71 | fire127
    passes = [n for n in range(LO, HI + 1) if n not in fired]
    check("the lock excludes 40 of the 48 values of n in 8..55", len(fired) == 40)
    check("the values that pass are exactly 8-12 and 14-16", passes == [8, 9, 10, 11, 12, 14, 15, 16])
    check("from n = 30 on both primes fire at every n up to 55", all(n in fire71 and n in fire127 for n in range(30, 56)))
    print(f"     fires at p=71: {len(fire71)} values; at p=127: {len(fire127)} values; passes: {passes}")
    # sign of x when it fires (Prop 43.7): x = +-1 mod p
    check("whenever p | y, x = +-1 mod p (Prop 2.5)", all(res[n]["p"][p]["x"] in (1, p - 1) for n in range(LO, HI + 1) for p in (71, 127) if res[n]["p"][p]["divides"]))
    check("the only n in 8..55 with x = -1 mod 127 is n = 17", [n for n in range(LO, HI + 1) if res[n]["p"][127]["divides"] and res[n]["p"][127]["x"] == 126] == [17])
    check("Prop 43.7: p | y iff rank divides k, on every (n, p)", all(res[n]["p"][p]["divides"] == res[n]["p"][p]["rank_divides_k"] for n in range(4, HI + 1) for p in (71, 127)))

    # ---- 55.4 -------------------------------------------------------------------------------------------------------
    print("55.4 ranks divide p -+ 1; 5040 and 8!")
    check("rank of 71 divides 70 or 72, for every n", all(70 % res[n]["p"][71]["rank"] == 0 or 72 % res[n]["p"][71]["rank"] == 0 for n in range(4, HI + 1)))
    check("rank of 127 divides 126 or 128, for every n", all(126 % res[n]["p"][127]["rank"] == 0 or 128 % res[n]["p"][127]["rank"] == 0 for n in range(4, HI + 1)))
    check("70, 72, 126 divide 5040; 128 does not", all(5040 % d == 0 for d in (70, 72, 126)) and 5040 % 128 != 0)
    lcm = 1
    for d in (70, 72, 126, 128):
        lcm = lcm * d // gcd(lcm, d)
    check("lcm(70, 72, 126, 128) = 8! = 40320", lcm == factorial(8) == 40320)
    # when the lock does not fire (n >= 17) the rank is not a divisor of k: the missing factor is a prime power of the rank
    miss = []
    for n in range(17, HI + 1):
        for p in (71, 127):
            d = res[n]["p"][p]
            if not d["divides"]:
                r, k = d["rank"], res[n]["k"]
                g = gcd(r, k)
                miss.append((n, p, r, r // g))
    check("the non-firing cases with n >= 17 are n = 19, 20 (p=127) and n = 24, 29 (p=71)", sorted((n, p) for n, p, _, _ in miss) == [(19, 127), (20, 127), (24, 71), (29, 71)])
    check("in each, the part of the rank missing from k is 64/gcd, 21/gcd or 35/gcd as recorded", miss == [(19, 127, 64, 8), (20, 127, 21, 7), (24, 71, 35, 5), (29, 71, 35, 7)])

    # ---- 55.5 -------------------------------------------------------------------------------------------------------
    print("55.5 comparison with Proposition 45.2 and the quadratic-residue sieve")
    surv452 = []
    for n in range(LO, HI + 1):
        k, norm = res[n]["k"], res[n]["norm"]
        j = k if norm == 1 else k // 2          # conductor of the +1 unit eta (k is even when norm(eps) = -1)
        if norm == -1:
            check(f"n={n}: k even when norm(eps) = -1", k % 2 == 0)
        if j in (1, 2) or (3 <= j and 4 * j <= n + 2):
            surv452.append(n)
    check("Proposition 45.2 leaves only n = 11 among 8..55", surv452 == [11])
    check("every n excluded by the lock is excluded by 45.2", all(n not in surv452 for n in fired))
    check("n = 11 passes the lock and 45.2 but 11!+1 = 39916801 is not a square", 11 not in fired and isqrt(factorial(11) + 1) ** 2 != factorial(11) + 1)

    def jac(a, p):
        r = pow(a % p, (p - 1) // 2, p)
        return -1 if r == p - 1 else r

    killers = {}
    for n in range(LO, HI + 1):
        N1 = factorial(n) + 1
        killers[n] = next(q for q in primes_upto(2000) if q > n and jac(N1, q) == -1)
    check("quadratic-residue sieve: every n in 8..55 has a prime q > n with (n!+1 | q) = -1", len(killers) == 48)
    check("the smallest such q is at most 71 for every n in 8..55", max(killers.values()) <= 71)
    check("11!+1 is a non-residue mod 13", killers[11] == 13)
    qr71 = {n for n in range(LO, HI + 1) if n < 71 and jac(factorial(n) + 1, 71) == -1}
    qr127 = {n for n in range(LO, HI + 1) if jac(factorial(n) + 1, 127) == -1}
    check("the QR sieve at 71 and the lock at 71 exclude different sets of n", qr71 != fire71 and qr71 - fire71 and fire71 - qr71)
    check("the QR sieve at 127 and the lock at 127 exclude different sets of n", qr127 != fire127 and qr127 - fire127 and fire127 - qr127)
    print(f"     QR sieve at 71 excludes {len(qr71)} of 48, at 127 excludes {len(qr127)} of 48; lock: {len(fire71)} and {len(fire127)}")

    # ---- 55.6 -------------------------------------------------------------------------------------------------------
    print("55.6 the local constraint modulo 5040")
    roots = [x for x in range(5040) if x * x % 5040 == 1]
    check("x^2 = 1 mod 5040 has 32 solutions (1 + 31 elements of order 2)", len(roots) == 32)
    check("71 is one of them (71^2 = 5041)", 71 in roots)
    check("127 is not (127^2 = 1009 mod 5040, order 4)", 127 not in roots and 127 * 127 % 5040 == 1009 and pow(127, 4, 5040) == 1)
    cerda = [0, 378, 488, 560, 810, 938, 1008, 1370, 1440, 1568, 1818, 1890, 2000, 2378, 2448, 2450, 2520, 2898, 3008, 3080, 3330, 3458,
             3528, 3890, 3960, 4088, 4338, 4410, 4520, 4898, 4968, 4970]
    check("{m - 71 mod 5040 : m^2 = 1 mod 5040} = the 32 residues listed in Table 1 of arXiv:1504.06694", sorted((x - 71) % 5040 for x in roots) == cerda)
    check("n!+1 = m^2 iff n! = 8 T_b with b = (m-1)/2, on n = 4, 5, 7", all(factorial(n) == 8 * (b * (b + 1) // 2) for n, b in ((4, 2), (5, 5), (7, 35))))
    check("for n >= 8, every Brocard m must be among these classes mod 5040 (5040 | n!, so m^2 = 1)", all(factorial(n) % 5040 == 0 for n in range(7, 20)))

    print(f"\n{nchecks} checks")
    print("CERTIFIED: the 71/127 lock" if ok else "NOT CERTIFIED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
