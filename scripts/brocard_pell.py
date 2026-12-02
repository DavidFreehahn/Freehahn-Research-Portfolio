#!/usr/bin/env python3
"""Brocard-Pell census (Master 12, sections 1-5; Theorems 2.1, 4.1; Prop 2.0, 2.5; Cor 4.3).

Standard library only, exact integer arithmetic throughout. Exit code 0 means every check passed.

For each n in the census range, write n! = S_n^2 K_n with K_n square-free (OEIS A055204) and check:

  Theorem 2.1   n!+1 is a square  <=>  sqrt(n!) = [a0; 1, 2a0]  <=>  +1 Pell unit of Z[sqrt(n!)] has y = 1
  Theorem 4.1   Brocard at n  <=>  V_k = S_n, where eps_K^k = U_k + V_k sqrt(K_n) and k is least with S_n | V_k
  Prop 2.5      odd p > n: p | y  <=>  x = +-1 (mod p), and then x = +-1 (mod p^2)
  Cor 4.3       no Brocard solution for 8 <= n <= 14

Continued fractions use the integer (m, d, a) recurrence, never floating point.

  python3 brocard_pell.py                 census 4 <= n <= 14
  python3 brocard_pell.py --upto 16       larger census (exact; still fast at n = 16)
  python3 brocard_pell.py --prop20 20000  also check Prop 2.0 on every non-square D <= 20000
"""
import sys
from math import factorial, isqrt


def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, isqrt(p) + 1))]


def legendre(n, p):
    """nu_p(n!) by Legendre's formula."""
    v, q = 0, p
    while q <= n:
        v += n // q
        q *= p
    return v


def kernel(n):
    """(K_n, S_n) with n! = S_n^2 K_n, K_n square-free. p | K_n iff nu_p(n!) is odd (Prop 1.8)."""
    K = S = 1
    for p in primes_upto(n):
        v = legendre(n, p)
        K *= p ** (v % 2)
        S *= p ** (v // 2)
    return K, S


def period_of(D):
    """Period length of the continued fraction of sqrt(D), D > 0 non-square."""
    a0 = isqrt(D)
    m, d, a, k = 0, 1, a0, 0
    while a != 2 * a0:
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d
        k += 1
    return k


def least_unit(D):
    """First convergent p/q of sqrt(D) with p^2 - D q^2 = +-1; returns (p, q, norm)."""
    a0 = isqrt(D)
    m, d, a = 0, 1, a0
    p_prev, p, q_prev, q = 1, a0, 0, 1
    while p * p - D * q * q not in (1, -1):
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d
        p_prev, p = p, a * p + p_prev
        q_prev, q = q, a * q + q_prev
    return p, q, p * p - D * q * q


def pell_plus(D):
    """Fundamental solution of x^2 - D y^2 = +1 (squares the -1 unit when there is one)."""
    x, y, norm = least_unit(D)
    return (x, y) if norm == 1 else (x * x + D * y * y, 2 * x * y)


def cf_head(D, terms):
    a0 = isqrt(D)
    m, d, a, out = 0, 1, a0, [a0]
    for _ in range(terms):
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d
        out.append(a)
    return out


def conductor_k(K, S):
    """Least k with S | V_k for eps_K^k = U_k + V_k sqrt(K); returns (k, U_k, V_k)."""
    u, v, _ = least_unit(K)
    U, V, k = u, v, 1
    while V % S:
        U, V = U * u + K * V * v, U * v + V * u
        k += 1
    return k, U, V


def is_square(N):
    r = isqrt(N)
    return r * r == N


def check_prop_2_0(limit):
    """period(sqrt D) = 2  iff  delta >= 2 and delta | 2 a0, for every non-square D <= limit."""
    bad = 0
    for D in range(2, limit + 1):
        a0 = isqrt(D)
        if a0 * a0 == D:
            continue
        delta = D - a0 * a0
        if (period_of(D) == 2) != (delta >= 2 and (2 * a0) % delta == 0):
            bad += 1
    return bad


def main(argv):
    upto = int(argv[argv.index("--upto") + 1]) if "--upto" in argv else 14
    ok = True

    def check(label, cond):
        nonlocal ok
        ok &= bool(cond)
        if not cond:
            print(f"  FAIL: {label}")

    print(f"{'n':>3} {'K_n':>8} {'S_n':>8} {'period':>6} {'digits(y)':>9} {'k':>3}  {'V_k=S_n':<7} Brocard")
    rows = {}
    for n in range(4, upto + 1):
        N = factorial(n)
        K, S = kernel(n)
        check(f"n={n}: S^2 K = n!", S * S * K == N)
        per = period_of(N)
        x, y = pell_plus(N)
        k, U, V = conductor_k(K, S)
        brocard = is_square(N + 1)
        a0 = isqrt(N)
        cf_brocard = per == 2 and cf_head(N, 2)[1:] == [1, 2 * a0]
        # Theorem 2.1: three equivalent statements
        check(f"n={n}: Thm 2.1 (square <=> CF)", brocard == cf_brocard)
        check(f"n={n}: Thm 2.1 (square <=> y=1)", brocard == (y == 1))
        # Theorem 4.1: the power of eps_K is the +1 unit of Z[sqrt(n!)]
        check(f"n={n}: eps_K^k = Pell unit", (U, V) == (x, y * S))
        check(f"n={n}: Thm 4.1", brocard == (V == S))
        # Prop 2.5 on every odd prime n < p < 200
        for p in primes_upto(200):
            if p > n and p > 2:
                check(f"n={n}, p={p}: Prop 2.5 (i)", (y % p == 0) == (x % p in (1, p - 1)))
                if y % p == 0:
                    check(f"n={n}, p={p}: Prop 2.5 (ii)", x % (p * p) in (1, p * p - 1))
        rows[n] = (K, S, x, y)
        print(f"{n:>3} {K:>8} {S:>8} {per:>6} {len(str(y)):>9} {k:>3}  {str(V == S):<7} {brocard}")

    sols = [n for n in rows if is_square(factorial(n) + 1)]
    check("Cor 4.3: Brocard only at n = 4, 5, 7", sols == [n for n in (4, 5, 7) if n <= upto])
    print(f"\nBrocard solutions in range: {[(n, isqrt(factorial(n) + 1)) for n in sols]}")

    # n = 7: 71 + sqrt(5040) = (6 + sqrt(35))^2  (Section 3)
    K7, S7, x7, y7 = rows[7]
    u, v, _ = least_unit(35)
    check("n=7: K=35, S=12, eps_35 = 6 + sqrt 35", (K7, S7, u, v) == (35, 12, 6, 1))
    check("n=7: (6+sqrt35)^2 = 71 + 12 sqrt35 = 71 + sqrt5040", (u * u + 35 * v * v, 2 * u * v, x7, y7) == (71, 12, 71, 1))
    print("71 + sqrt(5040) = (6 + sqrt(35))^2:", (x7, y7) == (71, 1))

    # n = 13 (Prop 2.5 instance, Appendix P expected output)
    if upto >= 13:
        K13, S13, x13, y13 = rows[13]
        check("core(13!) = [3003, 1440]", (K13, S13) == (3003, 1440))
        check("n=13: 71 | y, x = 1 mod 71^2", y13 % 71 == 0 and x13 % 71 ** 2 == 1)
        check("n=13: y has 127 digits", len(str(y13)) == 127)
        print(f"n=13: 71 | y: {y13 % 71 == 0}; x mod 71^2 = {x13 % 71 ** 2}; y has {len(str(y13))} digits")

    if "--prop20" in argv:
        lim = int(argv[argv.index("--prop20") + 1])
        bad = check_prop_2_0(lim)
        check("Prop 2.0", bad == 0)
        print(f"Prop 2.0 (Correction 22.2) on non-square D <= {lim}: {bad} failures")

    print("\nCERTIFIED: Brocard-Pell dictionary" if ok else "\nNOT CERTIFIED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
