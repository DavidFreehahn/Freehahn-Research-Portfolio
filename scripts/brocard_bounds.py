#!/usr/bin/env python3
"""brocard_bounds.py -- what would shrink the Brocard search (Master 12, Supplement 45).

Standard library only. `--selftest` runs every check below (about a minute) and exits 0 iff all pass.
`--kernel-test N` runs the kernel-unit test (45.4) on 4 <= n <= N and prints the classification.

What this program establishes, and what it does not. Propositions 45.1, 45.2 and 45.4 and Theorem 45.5 are proved in
the text; this program checks their ingredients and consequences on the printed ranges. The kernel-unit test of 45.4 is
exact (integers only): each n it excludes is excluded rigorously. The abc and heuristic sections (45.5-45.7) print the
numbers quoted in the text.

  45.1  local blindness: n!+1 is a square in Z_p for every p <= n (n >= 4); fixed moduli see only n!+1 = 1
  45.2  the conductor bound: a Brocard n has j in {1, 2} or 3 <= j <= (n+2)/4 (j the exponent of the norm +1 unit)
        - proof ingredients: rank halving for Q = 1, primitive divisors of U_k(2u, 1), U_k primitive part = +-1 mod 2k
        - consequence on 4 <= n <= 28: no Type C window survives (7.19 had n = 10, 14)
  45.4  the kernel-unit test: exact, polynomial in n; excludes every 8 <= n <= N with no sieve
  45.5  explicit abc: c < N^(7/4) for (1, n!, n!+1) forces n < e 4^14 = 7.3e8 (elementary), inside Computation 44.4
  45.6  the abc exponent each search bound buys; the quality of a fourth solution; the record triple
  45.7  the heuristic expected number of solutions beyond N
"""
import argparse
import hashlib
import math
import platform
import sys
import time
from math import gcd, isqrt, lgamma, log

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

ok = True


def check(label, got, want=True):
    global ok
    good = got == want
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] {label}" + ("" if good else f"\n       found:    {got!r}\n       expected: {want!r}"),
          flush=True)


# ------------------------------------------------------------------ helpers
def sieve(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytes(len(range(i * i, n + 1, i)))
    return s


_PRIMES = None


def primes_upto(n):
    global _PRIMES
    if _PRIMES is None or _PRIMES[-1] < n:
        s = sieve(max(n, 1000))
        _PRIMES = [i for i in range(len(s)) if s[i]]
    return [p for p in _PRIMES if p <= n]


def legendre_val(n, p):
    e, q = 0, p
    while q <= n:
        e += n // q
        q *= p
    return e


def kernel(n):
    """(K_n, S_n) with n! = S_n^2 K_n, K_n square-free."""
    K = S = 1
    for p in primes_upto(n):
        e = legendre_val(n, p)
        K *= p ** (e & 1)
        S *= p ** (e >> 1)
    return K, S


def least_unit(D):
    """fundamental unit u + v sqrt(D) of Z[sqrt D] (first convergent of norm +-1), with its norm."""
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


def unit_mul(K, x, y):
    return x[0] * y[0] + K * x[1] * y[1], x[0] * y[1] + x[1] * y[0]


def least_index_mod(K, u, v, M):
    """least j >= 1 with M | V_j, where (U_j, V_j) = (u + v sqrt K)^j; arithmetic mod M."""
    U, V, j = u % M, v % M, 1
    while V % M:
        U, V = (U * u + K * V * v) % M, (U * v + V * u) % M
        j += 1
        if j > 50 * M + 100:
            raise RuntimeError("no index found")
    return j


def conductor(n):
    """the conductor index k of Table 3.1: least k with S_n | V_k. Computed as the lcm over prime powers q^e || S_n of
    the least j with q^e | V_j (V_j = v U_j with U a strong divisibility sequence, so each set of such j is jZ)."""
    K, S = kernel(n)
    u, v, N = least_unit(K)
    k = 1
    for q in primes_upto(n):
        e = 0
        t = S
        while t % q == 0:
            t //= q
            e += 1
        if e:
            j = least_index_mod(K, u, v, q ** e)
            k = k * j // gcd(k, j)
    return k


def conductor_direct(n):
    """the same, by iterating eps^k modulo S_n (the audit's route)."""
    K, S = kernel(n)
    u, v, _ = least_unit(K)
    return least_index_mod(K, u, v, S)


def unit_pow_mod(K, u, v, e, M):
    ra, rb, ba, bb = 1 % M, 0, u % M, v % M
    while e:
        if e & 1:
            ra, rb = (ra * ba + K * rb * bb) % M, (ra * bb + rb * ba) % M
        ba, bb = (ba * ba + K * bb * bb) % M, (2 * ba * bb) % M
        e >>= 1
    return ra, rb


def lucas_U(P, Q, kmax):
    U = [0, 1]
    for _ in range(kmax - 1):
        U.append(P * U[-1] - Q * U[-2])
    return U


def strip(R, X):
    g = gcd(R, X)
    while g > 1:
        R //= g
        g = gcd(R, X)
    return R


# ------------------------------------------------------------------ 45.4 the kernel-unit test (exact)
def kernel_unit_test(nmax, report_every=0):
    """For every 4 <= n <= nmax: decide exactly whether n!+1 is a square through the unit of Z[sqrt K_n] alone.
    'big':   a convergent p_j of sqrt(K_n), before the end of the period, exceeds 2 isqrt(n!) + 2; then the
             fundamental unit eps > p_j > m + sqrt(n!) for any m with m^2 = n!+1, so no solution (Prop 45.4(1)).
    'power': the period ends first; the powers eps^j are computed exactly until V_j > S_n, and a solution is a power
             with V_j = S_n and U_j^2 = n!+1 (Theorem 4.1). Returns {n: (verdict, detail)}."""
    out = {}
    F = 1
    expo = {}
    P = primes_upto(max(nmax, 2))
    t0 = time.time()
    for n in range(2, nmax + 1):
        F *= n
        x = n
        for p in P:
            if p * p > x:
                break
            while x % p == 0:
                expo[p] = expo.get(p, 0) + 1
                x //= p
        if x > 1:
            expo[x] = expo.get(x, 0) + 1
        if n < 4:
            continue
        K = 1
        for p in P:
            if p > n:
                break
            if expo[p] & 1:
                K *= p
        bound = 2 * isqrt(F) + 2
        a0 = isqrt(K)
        m, d, a = 0, 1, a0
        p0, p, q0, q = 1, a0, 0, 1
        steps, verdict = 0, None
        while True:
            if p > bound:
                verdict = ("big", steps)
                break
            m = d * a - m
            d = (K - m * m) // d
            a = (a0 + m) // d
            steps += 1
            if a == 2 * a0:
                break
            p0, p = p, a * p + p0
            q0, q = q, a * q + q0
        if verdict is None:
            S = isqrt(F // K)
            u, v = p, q
            N = u * u - K * v * v
            U, V, j, hits = u, v, 1, []
            while V <= S:
                if V == S and U * U == F + 1:
                    hits.append(j)
                U, V = U * u + K * V * v, U * v + V * u
                j += 1
            verdict = ("power", {"norm": N, "powers_checked": j - 1, "solution_exponents": hits,
                                 "unit_digits": len(str(u))})
        out[n] = verdict
        if report_every and n % report_every == 0:
            print(f"  n = {n}: {time.time() - t0:.1f}s", flush=True)
    return out


# ------------------------------------------------------------------ the checks
def section_45_1():
    print("45.1 local blindness")
    bad = []
    for n in range(4, 301):
        f = math.factorial(n)
        if (f + 1) % 8 != 1:
            bad.append((n, 2))
        for p in primes_upto(n):
            if p > 2 and (f + 1) % p ** legendre_val(n, p) != 1:
                bad.append((n, p))
    check("4 <= n <= 300: n!+1 = 1 (mod 8) and n!+1 = 1 (mod p^nu_p(n!)) for every odd p <= n, so n!+1 is a square in "
          "Z_p for every p <= n (Hensel)", bad, [])
    rows = []
    for M in (5040, 71 ** 2, 630, 210, 720720):
        n0 = next(n for n in range(1, 1000) if math.factorial(n) % M == 0)
        rows.append((M, n0, all((math.factorial(n) + 1) % M == 1 for n in range(n0, n0 + 200))))
    check("fixed moduli: n!+1 = 1 (mod M) for every n >= n0(M), the least n with M | n!: "
          "(M, n0) = (5040, 7), (71^2, 142), (630, 7), (210, 7), (720720, 13)",
          rows, [(5040, 7, True), (5041, 142, True), (630, 7, True), (210, 7, True), (720720, 13, True)])


def section_45_2():
    print("\n45.2 the conductor bound: j in {1, 2} or 3 <= j <= (n+2)/4")
    # (a) rank halving for Q = 1
    bad, cnt = [], 0
    for n in range(7, 21):
        K, S = kernel(n)
        u, v, N = least_unit(K)
        if N != 1:
            continue
        for p in primes_upto(3000):
            if p == 2 or (2 * K * v) % p == 0:
                continue
            U0, U1, r = 0, 1, 1
            while U1 % p:
                U0, U1 = U1, (2 * u * U1 - U0) % p
                r += 1
            leg = pow(K % p, (p - 1) // 2, p)
            eps = 1 if leg == 1 else -1
            cnt += 1
            if ((p - eps) // 2) % r:
                bad.append((n, p, r))
    check(f"rank halving: for Q = 1 the rank r(p) divides (p - (K/p))/2; n = 7..20, odd primes p < 3000 not dividing 2Kv "
          f"({cnt} pairs)", bad, [])
    # (b) primitive divisors of U_k(2u, 1) exist for k >= 3 and their product is +-1 mod 2k
    bad, cnt = [], 0
    for u in range(2, 301):
        P = 2 * u
        U = lucas_U(P, 1, 40)
        D = P * P - 4
        for k in range(3, 41):
            R = strip(U[k], D)
            for j in range(1, k):
                R = strip(R, U[j])
            cnt += 1
            if R == 1 or R % (2 * k) not in (1, 2 * k - 1):
                bad.append((u, k))
    check(f"U_k(2u, 1), 2 <= u <= 300, 3 <= k <= 40 ({cnt} cases): the primitive part is > 1 and is +-1 mod 2k "
          f"(every primitive prime is +-1 mod 2k)", bad, [])
    bad = []
    for u in range(2, 10 ** 4 + 1):
        U = lucas_U(2 * u, 1, 6)
        D = 4 * u * u - 4
        for k in range(3, 7):
            R = strip(U[k], D)
            for j in range(1, k):
                R = strip(R, U[j])
            if R == 1:
                bad.append((u, k))
    check("k = 3, 4, 5, 6 (the cases proved by hand in 45.2): U_k(2u, 1) has a primitive prime for every 2 <= u <= 10^4",
          bad, [])
    check("n = 13 example: the rank of 71 is 12 (Correction 43.6), and 71 = -1 (mod 24), as rank halving requires",
          (71 % 24, (71 + 1) // 2 % 12), (23, 0))
    # (c) the conductor table, 4 <= n <= 28
    known = {4: 1, 5: 1, 6: 4, 7: 2, 8: 4, 9: 12, 10: 6, 11: 2, 12: 24, 13: 48, 14: 12, 15: 30, 16: 60, 17: 1440, 18: 2880,
             19: 1080, 20: 144, 21: 362880}
    table = {}
    for n in range(4, 29):
        K, S = kernel(n)
        u, v, N = least_unit(K)
        k = conductor(n)
        table[n] = (N, k, S % v == 0)
    check("conductor k by prime-power ranks equals Table 3.1 / Computation 7.12 / 2.8 for 4 <= n <= 21",
          {n: table[n][1] for n in known}, known)
    check("conductor k by prime-power ranks equals k by iteration modulo S_n for 4 <= n <= 20",
          [n for n in range(4, 21) if table[n][1] != conductor_direct(n)], [])
    bad = []
    for n in range(4, 29):
        K, S = kernel(n)
        u, v, _ = least_unit(K)
        k = table[n][1]
        qs = [q for q in primes_upto(k) if k % q == 0] if k > 1 else []
        if unit_pow_mod(K, u, v, k, S)[1] % S or any(unit_pow_mod(K, u, v, k // q, S)[1] % S == 0 for q in qs):
            bad.append(n)
    check("minimality, 4 <= n <= 28: S_n | V_k and S_n does not divide V_(k/q) for any prime q | k (fast powers mod S_n)",
          bad, [])
    old = [n for n in range(8, 29) if table[n][2] and 3 <= table[n][1] <= n + 1]
    new = [n for n in range(8, 29) if table[n][2] and table[n][0] == 1 and 3 <= table[n][1] <= (n + 2) / 4]
    k12 = [(n, table[n][1]) for n in range(8, 29) if table[n][1] in (1, 2)]
    check("Type C windows on 8 <= n <= 28 with v | S_n: under 7.13 (3 <= k <= n+1) they are n = 10, 14; under 45.2 "
          "(3 <= k <= (n+2)/4) none", (old, new), ([10, 14], []))
    check("k in {1, 2} on 8 <= n <= 28 only at n = 11 (k = 2, and 2uv != S_11: Census 5.3)", k12, [(11, 2)])
    norms = [n for n in range(4, 29) if table[n][0] == -1]
    check("norm -1 kernels on 4 <= n <= 28: only n = 6 (Remark 7.10)", norms, [6])
    print("  n : k  (bound (n+2)/4)  v|S")
    for n in range(4, 29):
        N, k, vs = table[n]
        print(f"  {n:2d}: {k:>7}  ({(n + 2) / 4:5.2f})  {'v|S' if vs else 'v∤S'}" + ("  norm -1" if N == -1 else ""))
    return table


def section_45_4(nmax):
    print(f"\n45.4 the kernel-unit test, 4 <= n <= {nmax} (exact)")
    t0 = time.time()
    res = kernel_unit_test(nmax)
    dt = time.time() - t0
    sols = [(n, r[1]["solution_exponents"]) for n, r in res.items() if r[0] == "power" and r[1]["solution_exponents"]]
    power = [n for n, r in res.items() if r[0] == "power"]
    big = [n for n, r in res.items() if r[0] == "big"]
    check(f"solutions: exactly n = 4, 5, 7, with m + sqrt(n!) = eps, eps, eps^2", sols, [(4, [1]), (5, [1]), (7, [2])])
    check("the period ends before 2 sqrt(n!) + 2 (exact powers needed) exactly at n = 4..19, 22, 23, 26, 27, 28",
          power, list(range(4, 20)) + [22, 23, 26, 27, 28])
    check(f"every other n in [4, {nmax}] has a convergent of sqrt(K_n) above 2 sqrt(n!) + 2 before the period ends: "
          f"20, 21, 24, 25 and all 29 <= n <= {nmax}", big, [20, 21, 24, 25] + list(range(29, nmax + 1)))
    print(f"  ({dt:.1f}s)")
    return res


def section_45_5():
    print("\n45.5 explicit abc (Baker 2004; Laishram-Shorey 2012: c < N^(7/4))")
    # the elementary threshold: n(ln n - 1) >= 14 n ln 4  <=>  n >= e 4^14
    n_el = math.e * 4 ** 14
    n_rs = math.exp(1 + 14 * 1.01624)
    check("thresholds: e 4^14 = 7.297e8 (primorial < 4^n) and e^(1 + 14 * 1.01624) = 4.104e6 (Rosser-Schoenfeld)",
          (round(n_el / 1e8, 3), round(n_rs / 1e6, 3)), (7.297, 4.104))
    check("both thresholds are below 10^9, the end of Computation 44.4", (n_el < 1e9, n_rs < 1e9), (True, True))
    pr, bad = 1, []
    for n in range(2, 5001):
        if all(n % q for q in range(2, isqrt(n) + 1)):
            pr *= n
        if pr >= 4 ** n:
            bad.append(n)
    check("primorial(n) < 4^n for 2 <= n <= 5000 (exact integers; the lemma is classical)", bad, [])
    check("ln n! >= n ln n - n + 1 for 1 <= n <= 10^5 (lgamma)", [n for n in range(1, 10 ** 5 + 1)
                                                               if lgamma(n + 1) < n * log(n) - n + 1 - 1e-9], [])
    # the actual crossing, informational
    N = 4_300_000
    s = sieve(N)
    theta, last = 0.0, 0
    cross = None
    for n in range(2, N + 1):
        if s[n]:
            theta += log(n)
        if lgamma(n + 1) < 14 * theta:
            last = n
    check("largest n <= 4.3e6 with ln n! < 14 theta(n) (floating point, informational): between 3.2e6 and 3.3e6",
          3_200_000 <= last <= 3_300_000)
    print(f"  largest such n: {last}")
    q = lambda c, rad: log(c) / log(rad)
    qs = (q(25, 30), q(121, 330), q(5041, 14910))
    check("quality of the known solutions (1, n!, m^2): 0.946, 0.827, 0.887 (all below 1)",
          tuple(round(x, 3) for x in qs), (0.946, 0.827, 0.887))
    return last


def eps_bound(B):
    r = (log(B) - 1) / 1.01624
    return (r - 2) / (r + 2)


def section_45_6():
    print("\n45.6 what each search bound buys in abc terms")
    rows = {B: round(eps_bound(B), 4) for B in (10 ** 9, 10 ** 15, 10 ** 16, 10 ** 18)}
    check("eps_B = (r-2)/(r+2), r = (ln B - 1)/1.01624: 10^9 -> 0.8132, 10^15 -> 0.8857, 10^16 -> 0.8927, 10^18 -> 0.9043",
          rows, {10 ** 9: 0.8132, 10 ** 15: 0.8857, 10 ** 16: 0.8927, 10 ** 18: 0.9043})
    check("Reyssat's triple 2 + 3^10 * 109 = 23^5 has quality 1.6299 (the largest known)",
          (2 + 3 ** 10 * 109 == 23 ** 5, round(log(23 ** 5) / log(2 * 3 * 109 * 23), 4)), (True, 1.6299))


def section_45_7():
    print("\n45.7 heuristic expected number of solutions with n >= N: sum of 2^pi(n) / sqrt(n!)")
    P = primes_upto(2000)
    pi = lambda n: sum(1 for p in P if p <= n)
    def tail(N):
        terms = [pi(n) * log(2) - lgamma(n + 1) / 2 for n in range(N, N + 400)]
        mx = max(terms)
        return mx + log(sum(math.exp(t - mx) for t in terms))
    vals = {N: tail(N) / log(10) for N in (8, 15, 21, 30)}
    check("log10 of the expected count: N = 8 -> -0.9, N = 15 -> -4.1, N = 21 -> -7.3, N = 30 -> -13.0",
          {N: round(x, 1) for N, x in vals.items()}, {8: -0.9, 15: -4.1, 21: -7.3, 30: -13.0})
    pi9 = 50847534
    lg = (pi9 * log(2) - lgamma(10 ** 9 + 1) / 2) / log(10)
    check("at N = 10^9 the first term alone is 10^(-4.27e9) (pi(10^9) = 50847534)", round(lg / 1e9, 2), -4.27)


def main():
    ap = argparse.ArgumentParser(description="Supplement 45: what would shrink the Brocard search")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--kernel-test", type=int, metavar="N")
    g = ap.parse_args()
    if g.kernel_test:
        t0 = time.time()
        res = kernel_unit_test(g.kernel_test, report_every=1000)
        power = [n for n, r in res.items() if r[0] == "power"]
        sols = [(n, r[1]["solution_exponents"]) for n, r in res.items() if r[0] == "power" and r[1]["solution_exponents"]]
        print(f"kernel-unit test, 4 <= n <= {g.kernel_test}: solutions {sols}; exact powers needed at {power}; "
              f"every other n has a convergent above 2 sqrt(n!) + 2. {time.time() - t0:.1f}s")
        return
    with open(__file__, "rb") as fh:
        sha = hashlib.sha256(fh.read()).hexdigest()
    print(f"brocard_bounds.py  python {platform.python_version()}  {platform.system()}  sha256 {sha[:16]}\n")
    section_45_1()
    section_45_2()
    section_45_4(600)
    section_45_5()
    section_45_6()
    section_45_7()
    print("\nCERTIFIED: Supplement 45 (bounds)" if ok else "\nNOT CERTIFIED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
