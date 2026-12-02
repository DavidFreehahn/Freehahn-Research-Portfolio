#!/usr/bin/env python3
"""crosscheck_sympy.py -- Supplement 43 recomputed with independent software (SymPy), not with the certificate's helpers.

scripts/brocard_audit.py recomputes the record with its own continued fraction, Pell and rank routines. This program
uses none of them: square-free parts come from sympy.ntheory.factor_.core, periods from
sympy.ntheory.continued_fraction.continued_fraction_periodic, Pell units from
sympy.solvers.diophantine.diophantine.diop_DN, valuations from sympy.multiplicity, and Legendre symbols from
sympy.jacobi_symbol. Expected values are the numbers printed in the record (Master 12, sections 1-7, Supplement 43).

Requires sympy (CI pins 1.14.0). Exit 0 iff every check agrees. About 1.5 minutes.
"""
import platform
import sys
from math import factorial, isqrt

import sympy
from sympy import jacobi_symbol, multiplicity
from sympy.ntheory.continued_fraction import continued_fraction_periodic
from sympy.ntheory.factor_ import core
from sympy.solvers.diophantine.diophantine import diop_DN

sys.set_int_max_str_digits(0)
ok = True


def check(label, got, want):
    global ok
    good = got == want
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] {label}" + ("" if good else f"\n       found:    {got!r}\n       expected: {want!r}"))


def fundamental_unit(K):
    """(u, v, norm) of the fundamental unit of Z[sqrt K], from SymPy's Pell solver."""
    neg = diop_DN(K, -1)
    if neg:
        u, v = neg[0]
        return u, v, -1
    u, v = diop_DN(K, 1)[0]
    return u, v, 1


def mul(K, a, b):
    return a[0] * b[0] + K * a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def sq_free_split(N):
    K = int(core(N))
    return K, isqrt(N // K)


print(f"crosscheck_sympy.py  python {platform.python_version()}  sympy {sympy.__version__}\n")

# record values (Master 12, sections 1-7)
TABLE_1_1 = {4: (2, 6), 5: (2, 30), 6: (12, 5), 7: (12, 35), 8: (24, 70), 9: (72, 70), 10: (720, 7), 11: (720, 77),
             12: (1440, 231), 13: (1440, 3003), 14: (10080, 858)}
A064025 = [1, 2, 2, 2, 4, 2, 16, 48, 8, 4, 56, 180, 44, 156, 300, 7936, 10388, 11516, 9104]   # n = 2..20
PELL_SMALL = {4: (5, 1), 5: (11, 1), 6: (161, 6), 7: (71, 1), 8: (31752504001, 158131255), 10: (8193151, 4301), 11: (246401, 39)}
Y_DIGITS = {9: 30, 12: 48, 13: 127, 14: 33}
TABLE_3_1 = {4: (5, 2, 1, 1), 5: (11, 2, 1, 1), 6: (2, 1, -1, 4), 7: (6, 1, 1, 2), 8: (251, 30, 1, 4), 9: (251, 30, 1, 12),
             10: (8, 3, 1, 6), 11: (351, 40, 1, 2), 12: (76, 5, 1, 24), 13: (274, 5, 1, 48), 14: (703, 24, 1, 12)}
TABLE_2_9 = {13: (True, 1, False, 63), 14: (False, 26, False, 119), 15: (False, 26, False, 8), 16: (False, 2, False, 0),
             17: (True, 1, True, 126), 18: (True, 1, True, 1), 19: (True, 1, False, 21), 20: (True, 1, False, 33)}

check("Table 1.1: (S_n, K_n), 4 <= n <= 14, from sympy core(n!)",
      {n: tuple(reversed(sq_free_split(factorial(n)))) for n in range(4, 15)}, TABLE_1_1)
check("periods of sqrt(n!), 2 <= n <= 20 (OEIS A064025), from continued_fraction_periodic",
      [len(continued_fraction_periodic(0, 1, factorial(n))[1]) for n in range(2, 21)], A064025)

pell = {n: diop_DN(factorial(n), 1)[0] for n in range(3, 21)}
check("Pell units of n!, from diop_DN: the small ones, and the digit counts of y at n = 9, 12, 13, 14",
      ({n: pell[n] for n in PELL_SMALL}, {n: len(str(pell[n][1])) for n in Y_DIGITS}), (PELL_SMALL, Y_DIGITS))

rows, ks = {}, {}
for n in range(4, 15):
    K, S = sq_free_split(factorial(n))
    u, v, N = fundamental_unit(K)
    e, k = (u, v), 1
    while e[1] % S:
        e, k = mul(K, e, (u, v)), k + 1
    rows[n] = (u, v, N, k)
    ks[n] = (k, e == (pell[n][0], pell[n][1] * S))
check("Table 3.1: eps_K, its norm and the conductor index k, 4 <= n <= 14 (fundamental units from diop_DN)", rows, TABLE_3_1)
check("Proposition 3.1 / 43.2 on n!, 4 <= n <= 14: eps_K^k equals the Pell unit of n! from diop_DN",
      [n for n, (k, same) in ks.items() if not same], [])

bad, tested = [], 0
for K in range(2, 61):
    if core(K) != K:
        continue
    u, v, N = fundamental_unit(K)
    for S in range(1, 21):
        e, k = (u, v), 1
        while e[1] % S or N ** k != 1:
            e, k = mul(K, e, (u, v)), k + 1
        tested += 1
        x, y = diop_DN(S * S * K, 1)[0]          # y is the coefficient of sqrt(S^2 K), so V = S y
        if e != (x, S * y):
            bad.append((K, S))
check(f"Proposition 43.2 on {tested} orders Z[S sqrt K], K square-free <= 60, S <= 20: orders that differ", bad, [])

check("Theorem 4.1 fails at n = 2: the fundamental unit 1 + sqrt 2 has norm -1, and the Pell unit of 2 is (3, 2)",
      (fundamental_unit(2), diop_DN(2, 1)[0]), ((1, 1, -1), (3, 2)))

res = {}
for n in range(13, 21):
    x, y = pell[n]
    res[n] = (y % 71 == 0, x % 71, y % 127 == 0, x % 127)
check("Computation 2.9, 13 <= n <= 20, from diop_DN", res, TABLE_2_9)

u, v, N = fundamental_unit(3003)
e, r = (u, v), 1
while e[1] % 71:
    e, r = mul(3003, e, (u, v)), r + 1
check("Correction 43.6: the rank of 71 at n = 13 is 12, and (D/71) = -1 for D = 4 * 3003 * 5^2",
      (r, int(jacobi_symbol(4 * 3003 * v * v, 71))), (12, -1))

lemma = []
for n in (4, 5, 7):
    K, S = sq_free_split(factorial(n))
    u, v, N = fundamental_unit(K)
    e, k = (u, v), 1
    while e[1] % S:
        e, k = mul(K, e, (u, v)), k + 1
    lemma.append((n, N, k))
check("Correction 43.4: the Brocard solutions n = 4, 5 have k = 1 and n = 7 has k = 2 (all norm +1)", lemma,
      [(4, 1, 1), (5, 1, 1), (7, 1, 2)])

bad, cnt = [], 0
for K in range(2, 501):
    if core(K) != K:
        continue
    u, v, N = fundamental_unit(K)
    tau = 1 if v % 2 == 0 else 2
    e, vals = (u, v), []
    for k in range(1, 33):
        vals.append(e[1])
        e = mul(K, e, (u, v))
    for k in range(1, 33):
        if k % tau == 0:
            cnt += 1
            if multiplicity(2, vals[k - 1]) != multiplicity(2, vals[tau - 1]) + multiplicity(2, k) - multiplicity(2, tau):
                bad.append((K, k))
        elif vals[k - 1] % 2 == 0:
            bad.append((K, k))
check(f"Proposition 6.1 with exact valuations (sympy multiplicity), square-free K <= 500, k <= 32 ({cnt} cases): failures", bad, [])

bad = []
for m in range(3, 2000, 2):
    K, S = sq_free_split(m * m - 1)
    u, v, N = fundamental_unit(K)
    e, k = (u, v), 1
    while e != (m, S):
        e, k = mul(K, e, (u, v)), k + 1
    if (k % 2 == 0) != (sympy.ntheory.primetest.is_square((m + 1) // 2) or sympy.ntheory.primetest.is_square((m - 1) // 2)):
        bad.append(m)
check("Proposition 43.9 for every odd m < 2000 (units and squares from SymPy): m that differ", bad, [])

print("\nCROSS-CHECK AGREES (SymPy)" if ok else "\nCROSS-CHECK DISAGREES")
sys.exit(0 if ok else 1)
