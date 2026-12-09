#!/usr/bin/env python3
"""Supplement 47 of the research record (Part 2): the class groups behind Open 45.8.

For each n, K_n is the square-free part of n! (n! = S_n^2 K_n).  This program computes, exactly
and with the standard library only, the narrow class group data of the order Z[sqrt K_n]
(discriminant D = 4 K_n):

  * h+      the narrow class number = the number of cycles of reduced indefinite forms of
            discriminant D (Gauss); every reduced primitive form is enumerated;
  * mu      the number of genus characters; genus theory says Cl+(D)/Cl+(D)^2 has order 2^(mu-1);
  * g       the size of the principal genus, g = h+ / 2^(mu-1), read off by sorting every
            cycle into its genus with the assigned characters (each genus must hold g classes);
  * R+      the narrow regulator, from the continued fraction of sqrt K_n, and again as the
            distance sum around every single cycle (all of them must agree);
  * the class number formula  h+ R+ = sqrt(D) L(1, chi_D), checked numerically.

Open 45.8 asks for eps_{K_n} > 2 floor(sqrt n!) + 2 for every n >= 29.  For n >= 7 the unit has
norm +1, so by the class number formula this is the statement  g_n < G_n,
G_n = 2 sqrt(K_n) L(1,chi) / (2^(mu-1) T_n),  T_n = ln(2 floor(sqrt n!) + 2):
the principal genus must stay below an explicit ceiling.

Usage:
  python3 scripts/brocard_class.py --selftest        # the checks of Supplement 47 (about 5 s)
  python3 scripts/brocard_class.py --table 52        # the exact table for 4 <= n <= 52 (about 90 s)
"""
from __future__ import annotations

import argparse
import hashlib
import math
import sys
import time
from math import gcd, isqrt, log, sqrt, erfc

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

ok = True


def check(label, got, want=True):
    global ok
    good = got == want
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] {label}" + ("" if good else f"\n       found:    {got!r}\n       expected: {want!r}"),
          flush=True)


# ------------------------------------------------------------------ elementary helpers
def primes_upto(n):
    if n < 2:
        return []
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytes(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if s[i]]


def kernel(n):
    """(K_n, S_n) with n! = S_n^2 K_n and K_n square-free."""
    K = S = 1
    for p in primes_upto(n):
        e, q = 0, p
        while q <= n:
            e += n // q
            q *= p
        K *= p ** (e & 1)
        S *= p ** (e >> 1)
    return K, S


def least_unit(K):
    """Fundamental unit x + y sqrt(K) of Z[sqrt K] (K > 1 not a square), its norm, and the period of sqrt K."""
    a0 = isqrt(K)
    m, d, a = 0, 1, a0
    p0, p, q0, q = 1, a0, 0, 1
    period = 0
    while True:
        m = d * a - m
        d = (K - m * m) // d
        a = (a0 + m) // d
        period += 1
        if a == 2 * a0:
            break
        p0, p = p, a * p + p0
        q0, q = q, a * q + q0
    return p, q, p * p - K * q * q, period


def ln_unit(x, y, K):
    """ln(x + y sqrt K) for a unit with x, y > 0 (float; x + y sqrt K = 2x + O(1/x))."""
    if x < 10 ** 15:
        return log(x + y * sqrt(K))
    return log(2) + log(x)  # x + y sqrt K = 2x - 1/(x + y sqrt K); the relative error is below 1e-30


def jacobi(a, n):
    """Jacobi symbol (a/n), n odd positive."""
    a %= n
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0


def kronecker(d, m):
    """Kronecker symbol (d/m), d a discriminant (d = 0 or 1 mod 4), m >= 1."""
    r = 1
    while m % 2 == 0:
        m //= 2
        if d % 2 == 0:
            return 0
        if d % 8 in (3, 5):
            r = -r
    return r * jacobi(d, m) if m > 1 else r


# ------------------------------------------------------------------ square roots of K modulo a
def spf_table(N):
    spf = list(range(N + 1))
    for i in range(2, isqrt(N) + 1):
        if spf[i] == i:
            for j in range(i * i, N + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf


def sqrt_mod_prime(K, p):
    """All x mod p with x^2 = K (p prime)."""
    K %= p
    if p == 2:
        return [K & 1]
    if K == 0:
        return [0]
    if pow(K, (p - 1) // 2, p) != 1:
        return []
    if p % 4 == 3:
        r = pow(K, (p + 1) // 4, p)
    else:  # Tonelli-Shanks
        q, s = p - 1, 0
        while q % 2 == 0:
            q //= 2
            s += 1
        z = 2
        while pow(z, (p - 1) // 2, p) != p - 1:
            z += 1
        mm, c, t, r = s, pow(z, q, p), pow(K, q, p), pow(K, (q + 1) // 2, p)
        while t != 1:
            i, t2 = 0, t
            while t2 != 1:
                t2 = t2 * t2 % p
                i += 1
            b = pow(c, 1 << (mm - i - 1), p)
            mm, c, t, r = i, b * b % p, t * b * b % p, r * b % p
    return sorted({r, p - r})


def sqrt_mod_pp(K, p, e, cache):
    """All x mod p^e with x^2 = K (K square-free)."""
    key = (p, e)
    if key in cache:
        return cache[key]
    q = p ** e
    if p == 2:
        roots = [x for x in range(q) if (x * x - K) % q == 0]
    elif K % p == 0:
        roots = [0] if e == 1 else []
    else:
        roots = sqrt_mod_prime(K, p)
        pe = p
        for _ in range(e - 1):
            pe2 = pe * p
            new = []
            for r in roots:
                inv = pow(2 * r, -1, pe2)
                new.append((r - (r * r - K) * inv) % pe2)
            roots, pe = new, pe2
        roots = sorted(set(roots))
    cache[key] = roots
    return roots


# ------------------------------------------------------------------ reduced forms and their cycles
def reduced_forms(K):
    """Every reduced primitive form (a, b, c) of discriminant D = 4K, K > 1 square-free.
    Reduced (Gauss): 0 < b < sqrt D and sqrt D - b < 2|a| < sqrt D + b.  With b = 2 beta this reads
    0 < beta < sqrt K and |sqrt K - |a|| < beta, and |a| divides K - beta^2."""
    r = isqrt(K)
    amax = 2 * r + 1
    spf = spf_table(amax)
    cache = {}
    out = []
    for a in range(1, amax + 1):
        # factor a and combine the square roots of K modulo its prime-power parts by CRT
        x, roots, mod = a, [0], 1
        while x > 1:
            p = spf[x]
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            rp = sqrt_mod_pp(K, p, e, cache)
            if not rp:
                roots = []
                break
            q = p ** e
            inv = pow(mod, -1, q)
            roots = [r0 + mod * (((s - r0) * inv) % q) for r0 in roots for s in rp]
            mod *= q
        for r0 in roots:
            # beta = r0 (mod a), beta <= r, and beta > |sqrt K - a|
            beta = r0
            if beta == 0:
                beta = a
            while beta <= r:
                if (beta + a) ** 2 > K and (a - beta <= 0 or (a - beta) ** 2 < K):
                    c = (beta * beta - K) // a
                    if gcd(gcd(a, 2 * beta), c) == 1:
                        out.append((a, 2 * beta, c))
                        out.append((-a, 2 * beta, -c))
                beta += a
    return out


def rho(f, D, fs):
    """The reduction operator on reduced indefinite forms: (a, b, c) -> (c, b', (b'^2 - D)/(4c)),
    b' = -b mod 2|c| with sqrt D - 2|c| < b' < sqrt D."""
    a, b, c = f
    m = 2 * abs(c)
    b2 = fs - ((fs + b) % m)
    return (c, b2, (b2 * b2 - D) // (4 * c))


def genus_vector(f, oddp, extra, K):
    """The assigned characters of the form f, evaluated at a represented value coprime to 2K.
    For D = 4K, K square-free: the Legendre symbols (m/p) for the odd p | K, and one 2-adic character:
    none if K = 1 mod 4, delta(m) = (-1)^((m-1)/2) if K = 3 mod 4, epsilon(m) = (-1)^((m^2-1)/8) if
    K = 2 mod 8, delta*epsilon if K = 6 mod 8 (Cox, Primes of the form x^2+ny^2, Thm 3.15, with n = -K)."""
    a, b, c = f
    for s in range(1, 200):
        for x in range(0, s + 1):
            y = s - x
            for (u, v) in ((x, y), (x, -y)):
                if gcd(u, v) != 1:
                    continue
                m = a * u * u + b * u * v + c * v * v
                if m % 2 and gcd(m, K) == 1:
                    vec = [1 if pow(m % p, (p - 1) // 2, p) == 1 else -1 for p in oddp]
                    dl = 1 if m % 4 == 1 else -1
                    ep = 1 if m % 8 in (1, 7) else -1
                    if extra == "delta":
                        vec.append(dl)
                    elif extra == "eps":
                        vec.append(ep)
                    elif extra == "deltaeps":
                        vec.append(dl * ep)
                    return tuple(vec)
    raise RuntimeError("no represented value coprime to 2K found")


def class_data(n, want_cycles_check=True):
    K, S = kernel(n)
    D = 4 * K
    fs = isqrt(D)
    sD = sqrt(D)
    forms = reduced_forms(K)
    fset = set(forms)
    seen = set()
    cycles = []
    for f in forms:
        if f in seen:
            continue
        cyc = [f]
        seen.add(f)
        g = rho(f, D, fs)
        while g != f:
            if g not in fset:
                raise RuntimeError(f"rho left the reduced set at n={n}: {g}")
            cyc.append(g)
            seen.add(g)
            g = rho(g, D, fs)
        cycles.append(cyc)
    hplus = len(cycles)
    # regulator: continued fraction, and distance sum around each cycle
    x, y, N, period = least_unit(K)
    lneps = ln_unit(x, y, K)
    Rplus = lneps if N == 1 else 2 * lneps
    dist = [sum(log((b + sD) / (2 * abs(a))) for (a, b, c) in cyc) for cyc in cycles]
    maxdev = max(abs(d - Rplus) / Rplus for d in dist)
    # genus theory
    oddp = [p for p in primes_upto(n) if p > 2 and K % p == 0]
    extra = {1: None, 3: "delta"}.get(K % 4) if K % 2 else ("eps" if K % 8 == 2 else "deltaeps")
    mu = len(oddp) + (1 if extra else 0)
    counts = {}
    for cyc in cycles:
        v = genus_vector(cyc[0], oddp, extra, K)
        counts[v] = counts.get(v, 0) + 1
    prods_ok = all(math.prod(v) == 1 for v in counts)
    g_values = sorted(set(counts.values()))
    g = hplus // 2 ** (mu - 1)
    odd = hplus
    while odd % 2 == 0:
        odd //= 2
    B = 2 * isqrt(math.factorial(n)) + 2
    big = (B - x < 0) or (y * y * K > (B - x) ** 2)  # exact: eps = x + y sqrt K > B
    T = log(B)
    return dict(n=n, K=K, S=S, D=D, nforms=len(forms), hplus=hplus, mu=mu, ngenera=len(counts),
                genus_sizes=g_values, chars_ok=prods_ok, g=g, odd=odd, norm=N, period=period,
                Rplus=Rplus, cycle_dev=maxdev, cyclens=sorted(len(c) for c in cycles),
                T=T, big=big, ratio=Rplus / T, ceiling=g * Rplus / T, eps=(x, y))


# ------------------------------------------------------------------ the class number formula, numerically
def E1(x):
    """Exponential integral E1(x), x > 0 (series for x <= 1, continued fraction otherwise)."""
    if x <= 1.0:
        s, term, k = 0.0, 1.0, 1
        while True:
            term *= -x / k
            add = -term / k
            s += add
            if abs(add) < 1e-18 * max(1.0, abs(s)):
                break
            k += 1
        return -0.57721566490153286061 - log(x) + s
    b = x + 1.0
    c = 1e300
    d = 1.0 / b
    h = d
    i = 1
    while True:
        an = -i * i
        b += 2.0
        d = 1.0 / (an * d + b)
        c = b + an / c
        de = c * d
        h *= de
        if abs(de - 1.0) < 1e-16:
            break
        i += 1
    return h * math.exp(-x)


def L1_fundamental(d):
    """L(1, chi_d) for a fundamental discriminant d > 0, from the theta functional equation:
    sqrt(d) L(1,chi_d) = sum_m chi_d(m) [ (sqrt d / m) erfc(m sqrt(pi/d)) + E1(pi m^2 / d) ]."""
    sd = sqrt(d)
    c = sqrt(math.pi / d)
    M = int(7.0 / c) + 10
    tot = 0.0
    for m in range(1, M + 1):
        ch = kronecker(d, m)
        if ch:
            tot += ch * ((sd / m) * erfc(m * c) + E1(math.pi * m * m / d))
    return tot / sd


def L1_order(K):
    """L(1, chi_{4K}) for K square-free: chi_{4K} is primitive unless K = 1 mod 4, when it is chi_K
    with the Euler factor at 2 removed."""
    if K % 4 == 1:
        return L1_fundamental(K) * (1 - kronecker(K, 2) / 2)
    return L1_fundamental(4 * K)


# ------------------------------------------------------------------ data
# h+(4 K_n), 4 <= n <= 52: PARI/GP 2.17.2, quadclassunit(4*K_n), narrow = wide * (2 if N(eps) = +1 else 1).
PARI_HPLUS = {4: 2, 5: 4, 6: 1, 7: 4, 8: 4, 9: 4, 10: 2, 11: 2, 12: 8, 13: 16, 14: 8, 15: 8, 16: 8, 17: 48,
              18: 16, 19: 48, 20: 8, 21: 64, 22: 64, 23: 320, 24: 32, 25: 32, 26: 96, 27: 96, 28: 16, 29: 32,
              30: 16, 31: 256, 32: 64, 33: 1536, 34: 384, 35: 64, 36: 64, 37: 384, 38: 128, 39: 128, 40: 1536,
              41: 5376, 42: 512, 43: 9216, 44: 1024, 45: 256, 46: 128, 47: 128, 48: 256, 49: 256, 50: 256,
              51: 512, 52: 256}
# narrow class numbers of small orders Z[sqrt K] (classical tables): Q(sqrt 3), Q(sqrt 6), Q(sqrt 10),
# Q(sqrt 34), Q(sqrt 79), Q(sqrt 82) have h = 1, 1, 2, 2, 3, 4; Z[sqrt 5] has h = 1 with N(2+sqrt 5) = -1.
TEXTBOOK = {3: 2, 5: 1, 6: 2, 10: 2, 34: 4, 79: 6, 82: 4}
FAIL_458 = [4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 22, 23, 26, 27, 28]


def narrow_h(K):
    D = 4 * K
    fs = isqrt(D)
    forms = reduced_forms(K)
    seen, h = set(), 0
    for f in forms:
        if f in seen:
            continue
        h += 1
        seen.add(f)
        g = rho(f, D, fs)
        while g != f:
            seen.add(g)
            g = rho(g, D, fs)
    return h


def table(nmax, rows=None):
    rows = rows if rows is not None else {}
    hdr = (f"{'n':>3} {'K mod 8':>7} {'mu':>3} {'h+':>6} {'2^(mu-1)':>8} {'g':>4} {'odd':>4} {'N(e)':>4} "
           f"{'R+':>12} {'T_n':>7} {'R+/T':>8} {'ceiling G':>10}  45.8   PARI")
    print(hdr)
    t0 = time.time()
    for n in range(4, nmax + 1):
        if n not in rows:
            rows[n] = class_data(n)
        r = rows[n]
        print(f"{n:>3} {r['K'] % 8:>7} {r['mu']:>3} {r['hplus']:>6} {2 ** (r['mu'] - 1):>8} {r['g']:>4} {r['odd']:>4} "
              f"{r['norm']:>+4d} {r['Rplus']:>12.4f} {r['T']:>7.2f} {r['ratio']:>8.3f} {r['ceiling']:>10.2f}  "
              f"{'holds' if r['big'] else 'fails'}  "
              f"{'' if n not in PARI_HPLUS else ('agrees' if PARI_HPLUS[n] == r['hplus'] else 'DIFFERS')}", flush=True)
        if r['ngenera'] != 2 ** (r['mu'] - 1) or r['genus_sizes'] != [r['g']] or r['cycle_dev'] > 1e-9:
            print(f"  ** consistency failure at n = {n}")
    bad = [n for n in rows if n in PARI_HPLUS and PARI_HPLUS[n] != rows[n]['hplus']]
    print(f"h+ agrees with PARI at every tabulated n: {not bad}; genus equidistribution and cycle "
          f"distances checked at every n ({time.time() - t0:.0f} s)")
    return rows


def selftest(nmax=40):
    t0 = time.time()
    print("47.0 the method on small orders")
    check("narrow class numbers of Z[sqrt K], K in {3,5,6,10,34,79,82}, by cycles of reduced forms",
          {K: narrow_h(K) for K in TEXTBOOK}, TEXTBOOK)
    check("L(1, chi_5) = 2 ln((1+sqrt 5)/2)/sqrt 5 to 1e-12",
          abs(L1_fundamental(5) - 2 * log((1 + sqrt(5)) / 2) / sqrt(5)) < 1e-12)

    print(f"\n47.1 exact narrow class groups of Z[sqrt K_n], 4 <= n <= {nmax}")
    rows = {}
    for n in range(4, nmax + 1):
        rows[n] = class_data(n)
    check(f"h+ by cycles equals PARI quadclassunit for every 4 <= n <= {nmax}",
          {n: rows[n]['hplus'] for n in rows}, {n: PARI_HPLUS[n] for n in rows})
    check("every cycle has distance sum R+ (the continued-fraction regulator), relative error < 1e-9",
          max(r['cycle_dev'] for r in rows.values()) < 1e-9)
    check("genus theory: exactly 2^(mu-1) genera occur, each holding the same number g of classes",
          [n for n, r in rows.items() if r['ngenera'] != 2 ** (r['mu'] - 1) or r['genus_sizes'] != [r['g']]], [])
    check("the assigned characters multiply to 1 on every class", all(r['chars_ok'] for r in rows.values()))
    check("N(eps_{K_n}) = -1 only at n = 6", [n for n, r in rows.items() if r['norm'] == -1], [6])
    # N(eps) = +1 for every n >= 7: some prime p = 3 mod 4 has nu_p(n!) odd, and then x^2 - K y^2 = -1
    # is impossible mod p.  For 7 <= n <= 13 take p = 7 (nu_7 = 1); for n >= 14 a prime p = 3 mod 4 in
    # (n/2, n] has nu_p = 1 (Breusch 1932: such a prime exists in (x, 2x) for x >= 7).  Checked to 10^6:
    P = primes_upto(10 ** 6)
    last3, bad, idx = 0, [], 0
    for n in range(14, 10 ** 6 + 1):
        while idx < len(P) and P[idx] <= n:
            if P[idx] % 4 == 3:
                last3 = P[idx]
            idx += 1
        if 2 * last3 <= n:
            bad.append(n)
    check("a prime p = 3 mod 4 lies in (n/2, n] for every 14 <= n <= 10^6 (Breusch: for all n >= 14)", bad, [])
    gs = {n: rows[n]['g'] for n in rows}
    check("principal genus g_n <= 12 for n <= 40, largest at n = 40 (g = 12)",
          (max(gs.values()), max(gs, key=lambda k: (gs[k], k))), (12, 40))
    check("the odd part of h+ exceeds 1 at exactly n = 17, 19, 23, 26, 27, 33, 34, 37, 40 (9 of 37)",
          [n for n, r in rows.items() if r['odd'] > 1], [n for n in (17, 19, 23, 26, 27, 33, 34, 37, 40) if n <= nmax])

    print("\n47.2 the class number formula h+ R+ = 2 sqrt(K) L(1, chi_4K), numerically")
    worst = 0.0
    for n in range(4, min(nmax, 32) + 1):
        r = rows[n]
        L = L1_order(r['K'])
        worst = max(worst, abs(r['hplus'] * r['Rplus'] / (2 * sqrt(r['K']) * L) - 1))
    check("4 <= n <= 32: relative error < 1e-9", worst < 1e-9)

    print("\n47.3 Open 45.8 as a ceiling on the principal genus")
    fails = [n for n, r in rows.items() if not r['big']]
    check("eps_{K_n} > 2 floor(sqrt n!) + 2 fails exactly at these 20 values of n <= 40 (n = 8 holds)",
          fails, [n for n in FAIL_458 if n <= nmax])
    check("n = 8: eps = 251 + 30 sqrt 70 > 402 = 2 floor(sqrt 8!) + 2, exactly",
          (rows[8]['eps'], rows[8]['big'], 2 * isqrt(math.factorial(8)) + 2), ((251, 30), True, 402))
    tight = min((r['ratio'], n) for n, r in rows.items() if n >= 29)
    check("29 <= n <= 40: tightest margin at n = 33, R+/T = 1.139 (g = 6 against a ceiling of 6.83)",
          (tight[1], round(tight[0], 3), rows[33]['g'], round(rows[33]['ceiling'], 2)), (33, 1.139, 6, 6.83))
    # Review 47.6: why n = 33 is thin.  3 and 11 have even exponent in 32!, so 33 = 3*11 puts both into K_33
    # at once and the genus factor 2^(mu-1) quadruples.  Powers of two play no role: n! and (n+1)! have the
    # same kernel whenever n+1 is a square (e.g. 63! and 64!).
    check("K_33 = 33 K_32 and mu rises from 7 to 9 at n = 33 (the genus factor quadruples)",
          (rows[33]['K'] == 33 * rows[32]['K'], rows[32]['mu'], rows[33]['mu']), (True, 7, 9))
    check("K_n = K_{n+1} exactly when n+1 is a square, 4 <= n <= 200 (so K_63 = K_64)",
          [n for n in range(4, 200) if (kernel(n)[0] == kernel(n + 1)[0]) != (isqrt(n + 1) ** 2 == n + 1)], [])

    print("\n47.7 the window n = 209, 210, 211")
    K208, K209, K210, K211 = (kernel(n)[0] for n in (208, 209, 210, 211))
    omega = lambda K: sum(1 for p in primes_upto(211) if K % p == 0)
    check("209 swaps 11 for 19; 210 removes 2, 3, 7 and adds 5 (K_210 = 5 K_209 / 42, = 1 mod 8); 211 enters",
          (K209 * 11 == K208 * 19, K210 * 42 == K209 * 5, K210 % 8, K211 == 211 * K210,
           [omega(K) for K in (K208, K209, K210, K211)]), (True, True, 1, True, [32, 32, 30, 31]))
    f209 = math.factorial(209)
    check("Wilson at 211: 209!+1 = 2 (mod 211), a non-residue (211 = 3 mod 8); 211 divides 210!+1 exactly once",
          ((f209 + 1) % 211, pow(2, 105, 211), (210 * f209 + 1) % 211, (210 * f209 + 1) % 211 ** 2 == 0),
          (2, 210, 0, False))
    wil, P = [], primes_upto(10 ** 4)
    for p in P:
        f, q = 1, p * p
        for k in range(2, p):
            f = f * k % q
        if f == q - 1:
            wil.append(p)
    check("the Wilson primes below 10^4 are 5, 13, 563 (so n = p-1 is excluded by p alone for every other p)",
          wil, [5, 13, 563])

    def nu(x, p):
        e = 0
        while x % p == 0:
            x //= p
            e += 1
        return e, x
    rows_w = []
    for p in wil:
        e, cof = nu(math.factorial(p - 1) + 1, p)
        rows_w.append((p, e, isqrt(cof) ** 2 == cof))
    check("at the Wilson primes, p^2 exactly divides (p-1)!+1, and the cofactor is a square only at p = 5 (4!+1 = 5^2)",
          rows_w, [(5, 2, True), (13, 2, False), (563, 2, False)])
    prim7 = 2 * 3 * 5 * 7
    check("211 = 2*3*5*7 + 1 (a Euclid prime) and 211 = 3 mod 8, so it settles both n = 209 and n = 210;"
          " 563 = 3 mod 8 settles n = 561 = 3*11*17",
          (prim7 + 1, 211 % 8, 563 % 8, (math.factorial(561) + 1) % 563), (211, 3, 3, 2))

    # Review 47.8: the Euclid primes p#+1, p <= 400, proved prime by Pocklington-Lehmer (N-1 = p# is factored),
    # and the rule p#+1 = 3 mod 8 iff the number c(p) of primes q = 3 mod 4 with q <= p is even.
    Ps, prim, euclid, rule = primes_upto(400), 1, [], True
    for i, p in enumerate(Ps):
        prim *= p
        N = prim + 1
        c = sum(1 for q in Ps[:i + 1] if q % 4 == 3)
        rule &= (N % 8 == 3) == (c % 2 == 0)
        if p > 2 and pow(2, N - 1, N) != 1:
            continue
        proved = all(any(pow(a, N - 1, N) == 1 and gcd(pow(a, (N - 1) // q, N) - 1, N) == 1
                         for a in (2, 3, 5, 7, 11, 13)) for q in Ps[:i + 1]) if p > 2 else True
        if proved:
            euclid.append((p, N % 8))
    check("Euclid primes p#+1 for p <= 400, proved by Pocklington: p = 2, 3, 5, 7, 11, 31, 379 with residues "
          "3, 7, 7, 3, 7, 3, 7 mod 8; and p#+1 = 3 mod 8 iff #{q <= p prime, q = 3 mod 4} is even",
          (euclid, rule), ([(2, 3), (3, 7), (5, 7), (7, 3), (11, 7), (31, 3), (379, 7)], True))

    # Remark 47.9: the factorial analogue.  n!+1 = C_n n# + 1 with C_n the product of the composites <= n
    # (7!+1 = 24*210 + 1).  Factorial primes m!+1 (N-1 = m! is factored, so Pocklington applies) are
    # = 1 mod 8 for m >= 4, so the n = q-2 test never fires for them.
    Pb, f, fact = primes_upto(400)[:60], 1, []
    for m in range(1, 161):
        f *= m
        N = f + 1
        if N < 4:
            fact.append(m)
            continue
        if pow(2, N - 1, N) != 1:
            continue
        if all(any(pow(a, N - 1, N) == 1 and gcd(pow(a, (N - 1) // q, N) - 1, N) == 1 for a in Pb)
               for q in primes_upto(m)):
            fact.append(m)
    check("7!+1 = 24*7# + 1 (24 = 4*6); factorial primes m!+1, m <= 160, proved: m = 1, 2, 3, 11, 27, 37, 41, 73,"
          " 77, 116, 154, all = 1 mod 8 from m = 4 on",
          (math.factorial(7) == 24 * 210, fact, all((math.factorial(m) + 1) % 8 == 1 for m in fact if m >= 4)),
          (True, [1, 2, 3, 11, 27, 37, 41, 73, 77, 116, 154], True))
    print(f"\n({time.time() - t0:.1f} s)")
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--table", type=int, metavar="N", help="exact table for 4 <= n <= N")
    args = ap.parse_args()
    src = open(__file__, "rb").read()
    print(f"brocard_class.py  sha256 {hashlib.sha256(src).hexdigest()[:16]}")
    if args.table:
        table(args.table)
    if args.selftest or not args.table:
        selftest()
        print("\nCERTIFIED: Supplement 47 (class groups)" if ok else "\nNOT CERTIFIED")
        sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
