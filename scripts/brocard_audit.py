#!/usr/bin/env python3
"""brocard_audit.py -- the line-by-line audit of the Brocard-Pell reduction (Master 12, Supplement 43).

Standard library only, exact integer arithmetic, about 25 s (--full adds n = 21..23, about 20 s more).
Exit 0 iff every check passes; every failed check prints its input, the value found and the value expected.

What this program establishes, and what it does not. The general statements of Supplement 43 (Propositions 43.2,
6.1, 6.5, 43.7, 43.9) are proved in the text. This program checks them on the finite ranges printed with each line,
recomputes every table of sections 1-7, and confirms the counterexamples. A passing run is evidence for the general
statements and a regression test for the record; it is not their proof. Ranges:

  43.0  the helpers, each against an independent route (brute-force Pell, trial division, exact powers, a second rank
        computation), and the boundary cases n = 1, 2, 3, S = 1, norm -1, small radicands;
  43.1  every table of sections 1-7 that the audit recomputed (Censuses 2.2, 3.1, 4.2, 5.3, 6.2, 7.12, 7.19,
        Computations 2.4, 2.8, 2.9, 2.10 and Proposition 7.18(3));
  43.2  Proposition 43.2 on the 3640 orders Z[S sqrt K], K square-free <= 150, S <= 40, and on Z[sqrt n!], 3 <= n <= 20;
        Theorem 4.1 fails at n = 2 (a unit of norm -1);
  43.3  Proposition 6.1 on square-free K <= 3000 and k <= 64 (88896 cases); Proposition 6.5 with equality for 4 <= n <= 28;
  43.4  Lemma 5.1 on 4 <= n <= 20: (1) <=> (2) <=> (3) <=> (Brocard and k = 2); n = 4 and n = 5 refute (4) => (1);
  43.6  the rank of 71 at n = 13 is 12, not 48;
  43.7  Proposition 43.7 for p = 71, 127 and 13 <= n <= 20 (21..23 with --full): the divisibility p | y and, when the rank
        divides k, the residue of x;
  43.8  the smaller fixes: the +1 Pell index for odd periods, m = +-1 (mod 64), the Type C polynomials (both norms),
        the size bounds of 7.23, 7.24, 7.26, the 2-adic threshold of Remainder 7.9;
  43.9  Proposition 43.9 for every odd m < 20000.
"""
import hashlib
import platform
import sys
from math import factorial, isqrt

ok = True


def check(label, got, want=True):
    global ok
    good = got == want
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] {label}" + ("" if good else f"\n       found:    {got!r}\n       expected: {want!r}"))


# ---------------- helpers (the integer (m, d, a) continued fraction; no floating point) ----------------
def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, isqrt(p) + 1))]


def is_prime(p):
    return p >= 2 and all(p % q for q in range(2, isqrt(p) + 1))


def legendre(n, p):
    v, q = 0, p
    while q <= n:
        v += n // q
        q *= p
    return v


def nu(n, p):
    """p-adic valuation of a NONZERO integer. Zero is rejected: a residue that vanishes modulo the working modulus
    has an unknown valuation, and must not be compared as if it were known."""
    if n == 0:
        raise ValueError("nu(0): valuation undefined (a residue vanished modulo the working modulus)")
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def kernel(n):
    """(K_n, S_n) with n! = S_n^2 K_n: p | K_n iff nu_p(n!) is odd (Legendre)."""
    K = S = 1
    for p in primes_upto(n):
        e = legendre(n, p)
        K *= p ** (e % 2)
        S *= p ** (e // 2)
    return K, S


def squarefree(K):
    return all(K % (q * q) for q in range(2, isqrt(K) + 1))


def core_by_division(N):
    """(K, S) with N = S^2 K, K square-free, by trial division of N itself (independent of Legendre)."""
    K, S, q = N, 1, 2
    while q * q <= K:
        while K % (q * q) == 0:
            K //= q * q
            S *= q
        q += 1
    return K, S


def period_of(D):
    a0 = isqrt(D)
    m, d, a, k = 0, 1, a0, 0
    while a != 2 * a0:
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d
        k += 1
    return k


def convergents(D, count):
    """p_i, q_i for i = 0 .. count-1 (p_0 = a0)."""
    a0 = isqrt(D)
    m, d, a = 0, 1, a0
    p0, p1, q0, q1 = 1, a0, 0, 1
    out = [(p1, q1)]
    for _ in range(count - 1):
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d
        p0, p1 = p1, a * p1 + p0
        q0, q1 = q1, a * q1 + q0
        out.append((p1, q1))
    return out


def least_unit(D):
    """first convergent with p^2 - D q^2 = +-1: the fundamental unit of Z[sqrt D] (u, v, norm)."""
    a0 = isqrt(D)
    m, d, a = 0, 1, a0
    p0, p, q0, q = 1, a0, 0, 1
    while p * p - D * q * q not in (1, -1):
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d
        p0, p = p, a * p + p0
        q0, q = q, a * q + q0
    return p, q, p * p - D * q * q


def least_unit_brute(D, ymax):
    """the same by search over y = 1, 2, ...: least y with D y^2 +- 1 a square (least y gives least x); None past ymax."""
    for y in range(1, ymax + 1):
        for s in (1, -1):
            t = D * y * y + s
            if t > 0 and isqrt(t) ** 2 == t:
                return isqrt(t), y, s
    return None


def pell_plus(D):
    x, y, norm = least_unit(D)
    return (x, y) if norm == 1 else (x * x + D * y * y, 2 * x * y)


def unit_exponent(K, S, need_norm=True):
    """least k with S | V_k (and N(eps)^k = 1 if need_norm), with the exact (U_k, V_k)."""
    u, v, N = least_unit(K)
    U, V, k = u, v, 1
    while True:
        if (V % S == 0) and (not need_norm or N ** k == 1):
            return k, U, V
        U, V = U * u + K * V * v, U * v + V * u
        k += 1


def cond_k_mod(K, S):
    """least k with S | V_k, computed modulo S (fast for large k)."""
    u, v, _ = least_unit(K)
    U, V, k = u % S, v % S, 1
    while V:
        U, V = (U * u + K * V * v) % S, (U * v + V * u) % S
        k += 1
    return k


def rank(p, u, N):
    """rank of appearance of p in the Lucas sequence L (P = 2u, Q = N = +-1): least r >= 1 with p | L_r.
    Exists for every prime p not dividing Q, and r <= p + 1 (r divides p - (D/p), or r = p when p | D). Anything else
    is rejected rather than searched for indefinitely."""
    if not is_prime(p) or N not in (1, -1):
        raise ValueError(f"rank: unsupported input p = {p}, Q = {N}")
    L0, L1, r = 0, 1, 1
    while L1 % p:
        L0, L1 = L1, (2 * u * L1 - N * L0) % p
        r += 1
        if r > p + 1:
            raise ValueError(f"rank: no r <= p + 1 for p = {p}")
    return r


def rank_by_powers(p, K, u, v):
    """the same rank, as the least r with p | V_r / v, from exact powers of eps (a second route)."""
    U, V, r = u, v, 1
    while (V // v) % p:
        U, V, r = U * u + K * V * v, U * v + V * u, r + 1
        if r > p + 1:
            raise ValueError("rank_by_powers: no r <= p + 1")
    return r


def unit_pow_mod(K, u, v, e, p):
    ra, rb, ba, bb = 1, 0, u % p, v % p
    while e:
        if e & 1:
            ra, rb = (ra * ba + K * rb * bb) % p, (ra * bb + rb * ba) % p
        ba, bb = (ba * ba + K * bb * bb) % p, (2 * ba * bb) % p
        e >>= 1
    return ra, rb


def exact_pow(K, u, v, e):
    ra, rb, ba, bb = 1, 0, u, v
    while e:
        if e & 1:
            ra, rb = ra * ba + K * rb * bb, ra * bb + rb * ba
        ba, bb = ba * ba + K * bb * bb, 2 * ba * bb
        e >>= 1
    return ra, rb


def is_square(N):
    return N >= 0 and isqrt(N) ** 2 == N


FULL = "--full" in sys.argv
with open(__file__, "rb") as fh:
    SHA = hashlib.sha256(fh.read()).hexdigest()
print(f"brocard_audit.py  python {platform.python_version()}  {platform.system()}  sha256 {SHA[:16]}  args {sys.argv[1:]}\n")

# ================= 43.0 the helpers, against independent routes; boundary cases =================
print("43.0 the helpers against independent routes; boundary cases")
check("kernel(n) by Legendre equals the square-free decomposition of n! by trial division, 1 <= n <= 30",
      [n for n in range(1, 31) if kernel(n) != core_by_division(factorial(n))], [])
mism, big = [], 0
for D in range(2, 201):
    if is_square(D):
        continue
    u, v, N = least_unit(D)
    b = least_unit_brute(D, 20000)
    if b is None:
        big += 1
        if v <= 20000:
            mism.append(D)
    elif b != (u, v, N):
        mism.append(D)
check(f"least_unit (continued fraction) equals the least solution of x^2 - D y^2 = +-1 found by search over y, "
      f"non-square D <= 200 ({big} with y > 20000, confirmed beyond the search)", mism, [])
bad = []
for D in range(2, 2001):
    if is_square(D):
        continue
    ell = period_of(D)
    cv = convergents(D, ell)
    first = next(i for i, (p, q) in enumerate(cv) if p * p - D * q * q in (1, -1))
    if first != ell - 1 or cv[ell - 1][0] ** 2 - D * cv[ell - 1][1] ** 2 != (-1) ** ell:
        bad.append(D)
check("period_of(D) = 1 + index of the first convergent of norm +-1, and that norm is (-1)^period, non-square D <= 2000",
      bad, [])
bad = []
for n in range(3, 17):
    K, S = kernel(n)
    k_exact = unit_exponent(K, S, need_norm=False)[0]
    if cond_k_mod(K, S) != k_exact:
        bad.append(n)
check("cond_k_mod (modulo S_n) equals the least k with S_n | V_k from exact powers, 3 <= n <= 16", bad, [])
bad = []
for n in range(13, 18):
    K, S = kernel(n)
    u, v, N = least_unit(K)
    for p in (71, 127, 47, 239):
        if v % p and rank(p, u, N) != rank_by_powers(p, K, u, v):
            bad.append((n, p))
check("rank (Lucas recurrence mod p) equals the least r with p | V_r / v from exact powers, n = 13..17, p = 47, 71, 127, 239",
      bad, [])
try:
    rank(91, 1, 1)
    rejected = False
except ValueError:
    rejected = True
try:
    nu(0, 2)
    zero_rejected = False
except ValueError:
    zero_rejected = True
check("guards: rank rejects a composite modulus, and the valuation of 0 is rejected instead of returning a sentinel",
      (rejected, zero_rejected), (True, True))
check("boundary: n = 1 (1! = 1 a square), n = 2 (K = 2, S = 1, eps = 1 + sqrt 2 of norm -1), n = 3 (K = 6, S = 1, "
      "eps = 5 + 2 sqrt 6, k = 1, V_1 = 2 != S_3, and 3! + 1 = 7 is not a square)",
      (is_square(factorial(1)), kernel(2), least_unit(2), kernel(3), least_unit(6), cond_k_mod(6, 1),
       least_unit(6)[1] == kernel(3)[1], is_square(7)),
      (True, (2, 1), (1, 1, -1), (6, 1), (5, 2, 1), 1, False, False))
check("boundary: S = 1 makes k = 1 (or 2 under norm -1); small radicands K = 2, 3, 5 have units 1 + sqrt 2 (-1), 2 + sqrt 3 (+1), "
      "2 + sqrt 5 (-1)",
      ([unit_exponent(K, 1)[0] for K in (2, 3, 5, 6, 7)], least_unit(2), least_unit(3), least_unit(5)),
      ([2, 1, 2, 1, 1], (1, 1, -1), (2, 1, 1), (2, 1, -1)))

# ================= 43.1 the tables of sections 1-7, recomputed =================
print("\n43.1 the tables of sections 1-7, recomputed")
TABLE_1_1 = {4: (2, 6), 5: (2, 30), 6: (12, 5), 7: (12, 35), 8: (24, 70), 9: (72, 70), 10: (720, 7), 11: (720, 77),
             12: (1440, 231), 13: (1440, 3003), 14: (10080, 858)}
CENSUS_2_2 = {4: (4, 2), 5: (10, 2), 6: (26, 4), 7: (70, 2), 8: (200, 16), 9: (602, 48), 10: (1904, 8), 11: (6317, 4),
              12: (21886, 56), 13: (78911, 180), 14: (295259, 44)}
PELL_SMALL = {4: (5, 1), 5: (11, 1), 6: (161, 6), 7: (71, 1), 8: (31752504001, 158131255), 10: (8193151, 4301), 11: (246401, 39)}
Y_DIGITS = {9: 30, 12: 48, 13: 127, 14: 33}
TABLE_3_1 = {4: (5, 2, 1, 1), 5: (11, 2, 1, 1), 6: (2, 1, -1, 4), 7: (6, 1, 1, 2), 8: (251, 30, 1, 4), 9: (251, 30, 1, 12),
             10: (8, 3, 1, 6), 11: (351, 40, 1, 2), 12: (76, 5, 1, 24), 13: (274, 5, 1, 48), 14: (703, 24, 1, 12)}
CENSUS_6_2 = {4: (1, 1, 1, 1), 5: (1, 1, 1, 1), 6: (2, 2, 2, 4), 7: (2, 2, 2, 2), 8: (1, 1, 4, 4), 9: (1, 1, 4, 12), 10: (2, 4, 2, 6),
              11: (1, 3, 2, 2), 12: (2, 3, 8, 24), 13: (2, 2, 16, 48), 14: (1, 3, 4, 12)}       # tau, nu2(V_tau), adic, cond
COND_7_12 = {15: 30, 16: 60, 17: 1440, 18: 2880, 19: 1080, 20: 144}
PELL = {}
f11, f22, f31, f42, f62 = [], [], [], [], []
k2_rows, nondiv_v = [], []
for n in range(4, 21):
    N = factorial(n)
    K, S = kernel(n)
    u, v, Nn = least_unit(K)
    x, y = pell_plus(N)
    PELL[n] = (x, y)
    k = cond_k_mod(K, S)
    if n <= 14:
        if (S, K) != TABLE_1_1[n] or S * S * K != N:
            f11.append((n, (S, K)))
        if (isqrt(N), period_of(N)) != CENSUS_2_2[n] or (n in PELL_SMALL and (x, y) != PELL_SMALL[n]) \
                or (n in Y_DIGITS and len(str(y)) != Y_DIGITS[n]):
            f22.append(n)
        if (u, v, Nn, k) != TABLE_3_1[n]:
            f31.append((n, (u, v, Nn, k)))
        R = y
        for q in range(2, n + 1):
            while R % q == 0:
                R //= q
        if not ((R > 1) == (n >= 8) and (n != 6 or y == 6) and (n != 11 or R == 13)):
            f42.append(n)
        mu = nu(S, 2)
        tau = 1 if v % 2 == 0 else 2
        Vt = v if tau == 1 else 2 * u * v
        U_, V_, j = u, v, 1
        while nu(V_, 2) < mu:                 # exact integers, never zero
            U_, V_, j = U_ * u + K * V_ * v, U_ * v + V_ * u, j + 1
        if (tau, nu(Vt, 2), j, k) != CENSUS_6_2[n]:
            f62.append((n, (tau, nu(Vt, 2), j, k)))
    elif k != COND_7_12[n]:
        f62.append((n, k))
    if k == 2:
        k2_rows.append((n, 2 * u * v))
    if S % v:
        nondiv_v.append(n)
check("Table 1.1: (S_n, K_n) for 4 <= n <= 14 (rows that differ)", f11, [])
check("Census 2.2: a0, period, Pell units (and digit counts of y) for 4 <= n <= 14 (rows that differ)", f22, [])
check("Table 3.1: eps_K, its norm, and the conductor index k for 4 <= n <= 14 (rows that differ)", f31, [])
check("Census 4.2: Y = 6 at n = 6, a prime > n in Y for 8 <= n <= 14, leftover 13 at n = 11 (rows that differ)", f42, [])
check("Census 5.3: k = 2 only at n = 7 (V_2 = 12 = S_7) and n = 11 (V_2 = 28080), for 4 <= n <= 20", k2_rows, [(7, 12), (11, 28080)])
check("Census 6.2 (4 <= n <= 14) and the conductors of Computation 7.12 (15 <= n <= 20) (rows that differ)", f62, [])
check("Proposition 7.18(3): v does not divide S_n exactly at n = 8, 9, 15, 16, 19, 20 (8 <= n <= 20)",
      [n for n in nondiv_v if n >= 8], [8, 9, 15, 16, 19, 20])
surv = [n for n in range(8, 21) if n not in nondiv_v and 3 <= cond_k_mod(*kernel(n)) <= n + 1]
check("Computation 7.19: v | S_n and 3 <= k <= n+1 only at n = 10, 14 (8 <= n <= 20)", surv, [10, 14])

x13, y13 = PELL[13]
check("Computation 2.4: n = 13, a0 = 7 * 11273, y has 127 digits, v_71(y) = 1, x = 1 mod 71^2 and mod 1440, 127 divides "
      "neither x nor y, no prime <= 13 divides y",
      (isqrt(factorial(13)), len(str(y13)), nu(y13, 71), x13 % 5041, x13 % 1440, x13 % 127 != 0, y13 % 127 != 0,
       [p for p in (2, 3, 5, 7, 11, 13) if y13 % p == 0]),
      (7 * 11273, 127, 1, 1, 1, True, True, []))
TABLE_2_9 = {13: (180, True, 1, False, 63), 14: (44, False, 26, False, 119), 15: (156, False, 26, False, 8),
             16: (300, False, 2, False, 0), 17: (7936, True, 1, True, 126), 18: (10388, True, 1, True, 1),
             19: (11516, True, 1, False, 21), 20: (9104, True, 1, False, 33)}
rows = {n: (period_of(factorial(n)), PELL[n][1] % 71 == 0, PELL[n][0] % 71, PELL[n][1] % 127 == 0, PELL[n][0] % 127)
        for n in range(13, 21)}
check("Computation 2.9: period, 71 | y, x mod 71, 127 | y, x mod 127 for 13 <= n <= 20 (127 | y with x = -1 at n = 17)",
      rows, TABLE_2_9)
check("Computation 2.9: x = 1 (mod 71^2) on every row with 71 | y (rows that differ)",
      [n for n in rows if rows[n][1] and PELL[n][0] % 5041 != 1], [])
N17 = factorial(17)
K17, S17 = kernel(17)
u17, v17, _ = least_unit(K17)
a0 = isqrt(N17)
check("Computation 2.10: n = 17, a0, delta, a1 = 3, K = 24310, S = 84 * 1440, sqrt K = [155; 1, 10, 1, 310], "
      "eps = 1871 + 12 sqrt K, k = 1440",
      (a0, N17 - a0 * a0, (2 * a0) // (N17 - a0 * a0), K17, S17, convergents(K17, 1)[0][0], period_of(K17), (u17, v17), cond_k_mod(K17, S17)),
      (18859677, 11551671, 3, 24310, 84 * 1440, 155, 4, (1871, 12), 1440))
N21 = factorial(21)
K21, S21 = kernel(21)
u21, v21, n21 = least_unit(K21)
a0 = isqrt(N21)
check("Computation 2.8: n = 21, a0, delta, a1 = 5, K = 969969, S = 7! S_13, period of sqrt K = 36, N(eps) = +1, "
      "v has 17 digits, k = 9! = 362880",
      (a0, N21 - a0 * a0, (2 * a0) // (N21 - a0 * a0), K21, S21, period_of(K21), n21, len(str(v21)), cond_k_mod(K21, S21)),
      (7147792818, 2657058876, 5, 969969, 5040 * 1440, 36, 1, 17, factorial(9)))

# ================= 43.2 the unit of the order =================
print("\n43.2 Proposition 43.2 (proved in the text), checked: the Pell unit of Z[S sqrt K] is eps_K^k")
bad, tested = [], 0
for K in range(2, 151):
    if not squarefree(K):
        continue
    for S in range(1, 41):
        k, U, V = unit_exponent(K, S)
        x, y = pell_plus(S * S * K)
        tested += 1
        if (U, V) != (x, y * S):
            bad.append((K, S))
check(f"orders Z[S sqrt K], K square-free <= 150, S <= 40 ({tested} orders): orders that differ", bad, [])
PELL[3] = pell_plus(6)
bad = []
for n in range(3, 21):
    K, S = kernel(n)
    u, v, N = least_unit(K)
    if exact_pow(K, u, v, cond_k_mod(K, S)) != (PELL[n][0], PELL[n][1] * S):
        bad.append(n)
check("Z[sqrt n!], 3 <= n <= 20: eps_K^k is the Pell unit, k the least index with S_n | V_k, no norm condition needed "
      "(n that differ)", bad, [])
k2, U2, V2 = unit_exponent(2, 1, need_norm=False)
check("Theorem 4.1 needs n >= 3: at n = 2, V_1 = 1 = S_2 although 2! + 1 = 3 is not a square (1 + sqrt 2 has norm -1)",
      (k2, V2, least_unit(2)[2], is_square(3)), (1, 1, -1, False))

# ================= 43.3 Propositions 6.1 and 6.5 =================
print("\n43.3 Propositions 6.1 and 6.5 (proved in the text), checked on the stated ranges")
bad, cnt, M = [], 0, 2 ** 40
for K in range(2, 3001):
    if not squarefree(K):
        continue
    u, v, N = least_unit(K)
    tau = 1 if v % 2 == 0 else 2
    U, V = u, v
    vals = []
    for k in range(1, 65):
        vals.append(V)
        U, V = (U * u + K * V * v) % M, (U * v + V * u) % M
    if any(r == 0 for r in vals):        # a vanishing residue would have an unknown valuation: count it as a failure
        bad.append((K, "residue 0 mod 2^40"))
        continue
    for k in range(1, 65):
        Vk = vals[k - 1]
        if k % tau == 0:
            cnt += 1
            if nu(Vk, 2) != nu(vals[tau - 1], 2) + nu(k, 2) - nu(tau, 2):
                bad.append((K, k))
        elif Vk % 2 == 0:
            bad.append((K, k))
check(f"Prop 6.1: nu2(V_k) = nu2(V_tau) + nu2(k) - nu2(tau) for tau | k, V_k odd otherwise; square-free K <= 3000, k <= 64, "
      f"every residue nonzero mod 2^40 ({cnt} cases): failures", bad, [])
bad = []
for n in range(4, 29):
    K, S = kernel(n)
    u, v, N = least_unit(K)
    mu = nu(S, 2)
    tau = 1 if v % 2 == 0 else 2
    Vt = v if tau == 1 else 2 * u * v
    U, V, j, Mn = u, v, 1, 2 ** mu
    while V % Mn:                            # least j with 2^mu | V_j, tested by divisibility, no valuation of residues
        U, V, j = (U * u + K * V * v) % Mn, (U * v + V * u) % Mn, j + 1
    if j != tau * 2 ** max(0, mu - nu(Vt, 2)):
        bad.append((n, j))
check("Prop 6.5 with equality, k_2 = tau 2^max(0, mu - nu2(V_tau)), for 4 <= n <= 28 (n that differ)", bad, [])

# ================= 43.4 Lemma 5.1 =================
print("\n43.4 Lemma 5.1: (1) <=> (2) <=> (3) <=> (Brocard and k = 2); (4) alone does not imply (1)")
lemma = {}
for n in range(4, 21):
    K, S = kernel(n)
    u, v, N = least_unit(K)
    k = cond_k_mod(K, S)
    Z = 2 * K * v * v
    s1 = k == 2 and 2 * u * v == S
    s2 = 2 * u * v == S and u * u - K * v * v == 1
    s3 = Z * Z + 2 * Z == factorial(n)
    s4 = is_square(factorial(n) + 1)
    lemma[n] = (N, s1, s2, s3, s4, k)
check("(1), (2), (3) agree with each other and with (Brocard and k = 2), 4 <= n <= 20 with N(eps) = +1 (n that differ)",
      [n for n, (N, s1, s2, s3, s4, k) in lemma.items() if N == 1 and not (s1 == s2 == s3 == (s4 and k == 2))], [])
check("counterexamples to (4) => (1): n = 4 and n = 5 have N(eps) = +1, Brocard, k = 1, and (1)-(3) false",
      [n for n, (N, s1, s2, s3, s4, k) in lemma.items() if N == 1 and s4 and not (s1 or s2 or s3)], [4, 5])

# ================= 43.6 the rank of 71 at n = 13 =================
print("\n43.6 the rank of 71 at n = 13")
u13, v13, n13 = least_unit(3003)
D13 = 4 * 3003 * v13 * v13
leg = pow(D13 % 71, 35, 71)
check("rank of 71 in the Lucas sequence of 274 + 5 sqrt 3003 is 12 (two routes); (D/71) = -1, so the rank divides 72, "
      "and 48 does not", (rank(71, u13, n13), rank_by_powers(71, 3003, u13, v13), leg, 72 % 48 != 0), (12, 12, 70, True))

# ================= 43.7 when p | y =================
print("\n43.7 Proposition 43.7 (proved in the text): for p > n with p not dividing v, p | y iff rank(p) | k, "
      "and then x = U_r^(k/r) (mod p)")
EXPECT = {n: (r[1], r[2], r[3], r[4]) for n, r in TABLE_2_9.items()}
EXPECT.update({21: (True, 1, True, 1), 22: (True, 1, True, 1), 23: (True, 1, True, 1)})
div_bad, res_bad, cf_bad, hyp_bad, n_div = [], [], [], [], 0
for n in sorted(EXPECT):
    if n > 20 and not FULL:
        continue
    K, S = kernel(n)
    u, v, N = least_unit(K)
    k = cond_k_mod(K, S)
    if n > 20:     # the table's own values, from the Pell unit modulo 71^2 127^2 (continued fraction)
        Mn, D = 71 ** 2 * 127 ** 2, factorial(n)
        a0 = isqrt(D)
        m, d, a, p0, p1, q0, q1 = 0, 1, a0, 1, a0 % Mn, 0, 1
        while True:
            m = d * a - m
            d = (D - m * m) // d
            a = (a0 + m) // d
            if a == 2 * a0:
                break
            p0, p1 = p1, (a * p1 + p0) % Mn
            q0, q1 = q1, (a * q1 + q0) % Mn
        if (q1 % 71 == 0, p1 % 71, q1 % 127 == 0, p1 % 127, p1 % 5041) != EXPECT[n] + (1,):
            cf_bad.append(n)
    for i, p in enumerate((71, 127)):
        if not (p > n and v % p):                  # the hypotheses of 43.7
            hyp_bad.append((n, p))
            continue
        r = rank(p, u, N)
        y_div, x_res = EXPECT[n][2 * i], EXPECT[n][2 * i + 1]
        if (k % r == 0) != y_div:
            div_bad.append((n, p))
        if k % r == 0:
            n_div += 1
            if pow(unit_pow_mod(K, u, v, r, p)[0], k // r, p) != x_res:
                res_bad.append((n, p))
        elif unit_pow_mod(K, u, v, k, p)[0] != x_res:   # not a prediction of 43.7: eps^k mod p against the Pell unit
            res_bad.append((n, p, "eps^k"))
rng = "13 <= n <= 23" if FULL else "13 <= n <= 20 (--full adds 21..23)"
check(f"hypotheses p > n and p not dividing v hold for p = 71, 127, {rng}", hyp_bad, [])
check(f"divisibility: 71 | y and 127 | y exactly when the rank divides k, {rng} (entries that differ)", div_bad, [])
check(f"residues: x = U_r^(k/r) on the {n_div} entries with r | k, and x = (eps^k mod p) on the others (Prop 3.1 mod p), "
      f"{rng} (entries that differ)", res_bad, [])
if FULL:
    check("n = 21..23: the table's entries recomputed from the Pell unit modulo 71^2 127^2 (rows that differ)", cf_bad, [])
check("n = 13: rank 12 divides k = 48 and 48/12 = 4 is even, so 71 | y and x = 1 (mod 71)",
      (48 % 12, (48 // 12) % 2, pow(unit_pow_mod(3003, u13, v13, 12, 71)[0], 4, 71)), (0, 0, 1))

# ================= 43.8 the smaller fixes =================
print("\n43.8 the smaller fixes")
bad = []
for D in range(2, 2001):
    if is_square(D):
        continue
    ell = period_of(D)
    if ell % 2:
        cv = convergents(D, 2 * ell)
        p, q = cv[2 * ell - 1]
        if p * p - D * q * q != 1 or cv[ell - 1][0] ** 2 - D * cv[ell - 1][1] ** 2 != -1:
            bad.append(D)
check("Prop 2.0.1(4): for odd period, the -1 unit is p_(l-1)/q_(l-1) and the +1 unit p_(2l-1)/q_(2l-1), non-square D <= 2000 "
      "(D that differ)", bad, [])
check("Theorem 2.1 needs n >= 2: 1! = 1 is a square", is_square(factorial(1)))
check("Prop 7.7(2): m^2 = 1 (mod 128) forces m = +-1 (mod 64), so m = +-7 (mod 16) never occurs once nu2(n!) >= 7 (n >= 8)",
      (sorted({m % 64 for m in range(128) if m * m % 128 == 1}), min(n for n in range(2, 50) if legendre(n, 2) >= 7)), ([1, 63], 8))
check("Remainder 7.9: nu2(n!) >= 8 exactly from n = 10 (nu2(8!) = nu2(9!) = 7)",
      (min(n for n in range(2, 50) if legendre(n, 2) >= 8), legendre(8, 2), legendre(9, 2)), (10, 7, 7))


def coeff_w(u, k, sign):
    """(a, b) with (u + w)^k = a + b w, where w^2 = u^2 - sign (sign = N(eps))."""
    a, b, w2 = 1, 0, u * u - sign
    for _ in range(k):
        a, b = a * u + b * w2, a + b * u
    return a, b


polys_plus = {3: lambda u: 4 * u * u - 1, 4: lambda u: 4 * u * (2 * u * u - 1), 5: lambda u: 16 * u ** 4 - 12 * u * u + 1,
              6: lambda u: 2 * u * (16 * u ** 4 - 16 * u * u + 3)}
polys_minus = {2: lambda u: 2 * u, 4: lambda u: 4 * u * (2 * u * u + 1)}
check("Remark 7.10 / 7.13: V_k / v = Q_k(u) for k = 3..6 (norm +1) and k = 2, 4 (norm -1), u = 2..300 (cases that differ)",
      [(k, u) for k, f in polys_plus.items() for u in range(2, 301) if coeff_w(u, k, 1)[1] != f(u)] +
      [(k, u, -1) for k, f in polys_minus.items() for u in range(1, 301) if coeff_w(u, k, -1)[1] != f(u)], [])
check("Remark 7.10: with norm -1 the conductor index is even (an odd power has norm -1); in 4 <= n <= 28 the only norm -1 "
      "kernel is n = 6, with k = 4", [(n, cond_k_mod(*kernel(n))) for n in range(4, 29) if least_unit(kernel(n)[0])[2] == -1], [(6, 4)])
w5 = lambda u: 16 * u ** 4 - 12 * u * u + 1
w6 = lambda u: 16 * u ** 4 - 16 * u * u + 3
check("Prop 7.26: (u^2-1) w^2 < w^(5/2)/4 (k = 5) and 4u^2(u^2-1) w^2 < w^3/4 (k = 6), as 16(u^2-1)^2 < w_5 and "
      "16u^2(u^2-1) < w_6 (both reduce to polynomial inequalities true for all u; checked u = 1..10^4)",
      [u for u in range(1, 10 ** 4) if not (16 * (u * u - 1) ** 2 < w5(u) and 16 * u * u * (u * u - 1) < w6(u))], [])
check("Prop 7.23-7.24 size envelopes: 16 floor((n-1)/2)^6 <= n! and 4 n^2 (n+1)^2 <= n! for 8 <= n <= 1000 (n that fail)",
      [n for n in range(8, 1001) if not (16 * ((n - 1) // 2) ** 6 <= factorial(n) and 4 * n * n * (n + 1) ** 2 <= factorial(n))], [])

# ================= 43.9 parity of k =================
print("\n43.9 Proposition 43.9 (proved in the text), checked: m + S sqrt K is an even power of eps_K iff (m+1)/2 or "
      "(m-1)/2 is a square")
bad, cnt = [], 0
for m in range(3, 20000, 2):
    K, S = core_by_division(m * m - 1)
    u, v, N = least_unit(K)
    U, V, k = u, v, 1
    while (U, V) != (m, S):
        U, V, k = U * u + K * V * v, U * v + V * u, k + 1
        if U > m:
            raise AssertionError(f"m = {m}: m + S sqrt K is not a power of eps_K")
    cnt += 1
    if (k % 2 == 0) != (is_square((m + 1) // 2) or is_square((m - 1) // 2)):
        bad.append(m)
check(f"every odd m < 20000 ({cnt} values): m that differ", bad, [])
check("the Brocard solutions: n!/4 = d(d+1) with d = 2, 5, 35; only n = 7 has d or d+1 a square (36), and only n = 7 has k even",
      [(n, (m - 1) // 2, is_square((m - 1) // 2) or is_square((m + 1) // 2), cond_k_mod(*kernel(n)) % 2 == 0)
       for n, m in ((4, 5), (5, 11), (7, 71))],
      [(4, 2, False, False), (5, 5, False, False), (7, 35, True, True)])

print("\nCERTIFIED: Supplement 43 (Brocard-Pell audit)" if ok else "\nNOT CERTIFIED")
sys.exit(0 if ok else 1)
