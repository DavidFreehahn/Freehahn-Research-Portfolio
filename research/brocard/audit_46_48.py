#!/usr/bin/env python3
"""audit_46_48.py -- an independent recomputation of the numbers behind Supplements 46 and 48 (Review 48.6).

Written for the audit of 17 October 2026. None of the routines of scripts/brocard_j.py or scripts/brocard_ledger.py is
used (the optional --compare step only reads brocard_j's class sums to print the difference). Every method differs:

  46.3  the class sums C_q = sum of ln p/(p-1) over p <= 10^6, p = +-1 (mod q), are built by enumerating the even
        divisors q of p - 1 and p + 1 (not by slicing progressions), with mpmath logarithms enclosed at scale 10^-45;
        the inequalities are evaluated in mpmath at 60 digits and their margins printed.
  48.2  the parity scan of every n is done in fixed-point integers (ln p rounded to 2^-40), so the sums do not drift,
        the test is decided by integer comparisons, and the smallest margin is printed beside a rigorous bound on
        the rounding.
  48.2  the sign (K_n/p) is taken from the unit part u_p(n) = n!/p^nu_p(n!) mod p, kept as a running product over
        m <= n and vectorised over the primes with NumPy: since n! = S_n^2 K_n and p does not divide K_n when nu_p
        is even, (K_n/p) = (u_p(n)/p). No K_n, no digit formula.
  48.2.1 the Berend points, by Legendre's formula.

Requires mpmath and NumPy (outside the standard-library rule of scripts/, which is why it lives in research/).
  python3 research/brocard/audit_46_48.py            # the CI run, under a minute
  python3 research/brocard/audit_46_48.py --full     # parity scan to 10^7, sign scan to 3*10^4, points (about 4 min)
  --no-compare skips reading scripts/brocard_j.py's class sums for the side-by-side difference
Exit 0 iff every check passes.
"""
import pathlib
import sys
import time
from math import isqrt

import mpmath as mp
import numpy as np

FULL = "--full" in sys.argv
ROOT = pathlib.Path(__file__).resolve().parents[2]
ok = True


def check(label, got, want=True):
    global ok
    good = got == want
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] {label}" + ("" if good else f"\n       found:    {got!r}\n       expected: {want!r}"),
          flush=True)


def nu_fact(n, p):
    e, q = 0, p
    while q <= n:
        e += n // q
        q *= p
    return e


def spf_np(n):
    s = np.zeros(n + 1, dtype=np.int64)
    for i in range(2, isqrt(n) + 1):
        if s[i] == 0:
            blk = s[i * i::i]
            blk[blk == 0] = i
            s[i] = i
    idx = np.nonzero(s == 0)[0]
    s[idx] = idx                       # primes (and 0, 1) are their own smallest factor
    return s


def primes_np(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0].astype(np.int64)


# ---------------------------------------------------------------------------------------------------- 46.3
def audit_46_3():
    print("46.3 the constants of Theorem 46.3, recomputed (mpmath, 60 digits; class sums by divisor enumeration)")
    mp.mp.dps = 60
    t0 = time.time()
    Y0, JMAX, SC = 10 ** 6, 50000, 10 ** 45
    N = Y0 + 2
    spf = spf_np(N).tolist()

    def factor(m):
        f = {}
        while m > 1:
            p = spf[m]
            f[p] = f.get(p, 0) + 1
            m //= p
        return f

    def divisors(m):
        ds = [1]
        for p, e in factor(m).items():
            ds = [d * p ** k for d in ds for k in range(e + 1)]
        return ds

    hi = [0] * (JMAX + 1)
    for p in range(3, Y0 + 1):
        if spf[p] != p:
            continue
        s = mp.log(p) / (p - 1) * SC
        wh = int(mp.ceil(s))
        for m in (p - 1, p + 1):
            for d in divisors(m):
                if d % 2 == 0 and 4 <= d <= 2 * JMAX:
                    hi[d // 2] += wh
    C = lambda j: mp.mpf(hi[j]) / SC
    if "--no-compare" not in sys.argv:
        sys.path.insert(0, str(ROOT / "scripts"))
        import brocard_j
        Cb = brocard_j.certified_class_sums(JMAX)
        d = max(abs(mp.mpf(str(Cb[j].hi)) - C(j)) for j in range(2, JMAX + 1))
        check(f"C_q agrees with brocard_j's certified sums for every q = 2j <= 10^5 (largest difference {mp.nstr(d, 3)})",
              d < mp.mpf("1e-18"))

    def phi(n):
        r = n
        for p in factor(n):
            r = r // p * (p - 1)
        return r

    ln = mp.log
    L6, LN0, LN2 = ln(Y0), ln(2 * Y0), ln(2)
    TAIL = mp.mpf("1.5e-5")
    K0 = mp.mpf("0.048") * 2 / L6 + TAIL
    eps = mp.mpf(2) / (2 * Y0 - 1)
    hmin = slmin = None
    for j in range(5, JMAX + 1):
        if j == 6:
            continue
        ph = phi(j)
        h = mp.mpf(ph) / j * (LN0 - 1) - (C(j) + K0) - eps * (ln(max(factor(j))) + 1)
        sl = mp.mpf(ph) / j - mp.mpf(2) / phi(2 * j) - mp.mpf("0.048") / (LN0 - LN2)
        if hmin is None or h < hmin[0]:
            hmin = (h, j)
        if slmin is None or sl < slmin[0]:
            slmin = (sl, j)
    check(f"(a) least lower bound for h_j(2*10^6), 5 <= j <= 5*10^4, j != 6: {mp.nstr(hmin[0], 10)} at j = {hmin[1]} "
          f"(record, corrected: >= 1.954821 at j = 12)", (hmin[0] >= mp.mpf("1.954821"), hmin[1]), (True, 12))
    check(f"(a) least slope: {mp.nstr(slmin[0], 8)} at j = {slmin[1]} (> 0)", (slmin[0] > 0, slmin[1]), (True, 12))
    base4 = (LN2 + L6 - 1) / 2 - C(4) - TAIL
    B10 = mp.mpf("0.048") * (ln(mp.mpf(10) ** 10 - LN2) - ln(L6) + 1 / (mp.mpf(10) ** 10 - LN2) + 1 / L6)
    e4 = base4 - B10 - eps * (LN2 + 1)
    check(f"(b) base constant {mp.nstr(base4, 10)}: >= 1.063903 and < 1.063904 (the record printed >= 1.063904)",
          (base4 >= mp.mpf("1.063903"), base4 < mp.mpf("1.063904")), (True, True))
    check(f"(b) B(10^10) = {mp.nstr(B10, 10)}: <= 0.982678 and > 0.982677 (the record printed <= 0.982677)",
          (B10 <= mp.mpf("0.982678"), B10 > mp.mpf("0.982677")), (True, True))
    check(f"(b) certified bound for ln n <= 10^10: {mp.nstr(e4, 10)} >= 0.081224 (the record printed >= 0.081225)",
          (e4 >= mp.mpf("0.081224"), e4 < mp.mpf("0.081225")), (True, True))
    g = mp.euler

    def E(k):
        k = mp.mpf(k)
        return (base4 - mp.mpf("0.048") * (2 * ln(k + 1) - ln(L6) + 1 / (k ** 2 - LN2) + 1 / L6)
                + ln(k) / 4 - LN2 / 2 + g / 4 - 1 / (8 * k + 4) - mp.mpf("0.0960001") * k / (k ** 2 - ln(2 * k + 2))
                - mp.mpf("1e-30"))
    Es = [E(10 ** e) for e in range(5, 16)]
    check(f"(b) E(10^5) = {mp.nstr(Es[0], 10)} >= 2.757185, and E increases on k1 = 10^5, ..., 10^15",
          (Es[0] >= mp.mpf("2.757185"), all(a < b for a, b in zip(Es, Es[1:]))), (True, True))
    bad = []
    for k in (1, 2, 10, 1000, 10 ** 5, 10 ** 9, 10 ** 15):
        k = mp.mpf(k)
        S = (mp.harmonic(k + 1) + mp.harmonic(k) / 2 - mp.harmonic(2 * k + 1)) / 2
        if not S > ln(k) / 4 - LN2 / 2 + g / 4 - 1 / (8 * k + 4):
            bad.append(k)
    check("(b) S(k1) exceeds its lower bound at k1 = 1, 2, 10, 10^3, 10^5, 10^9, 10^15 (mpmath harmonic numbers)", bad, [])
    EG = mp.exp(g)
    F = lambda y: EG * y + mp.mpf("2.50637") / y
    r = lambda j: 1 / F(ln(ln(j)))
    G = lambda q: (3 * ln(q) ** 2 + 2 * ln(q) + mp.mpf("0.002")) / (q - 2)
    f = lambda t: ln(t) / (t - 1)
    T1 = lambda q: f(q - 1) + f(q + 1) + mp.mpf(q - 1) / (q * (q - 2)) * (4 * ln(q) ** 2 - ln(q - 1) ** 2)
    qq = 100002
    direct = mp.fsum(f(m) for k in range(1, qq + 1) for m in (k * qq - 1, k * qq + 1) if m <= qq * qq)
    check(f"(c) at q = {qq}: the sum of ln m/(m-1) over m = +-1 (mod q), m <= q^2, is {mp.nstr(direct, 8)} <= T1(q) <= G(q)",
          direct <= T1(qq) <= G(qq))
    check("(c) T1(q) <= G(q) at q = 10^5, 10^6, ..., 10^15", all(T1(mp.mpf(10) ** e) <= G(mp.mpf(10) ** e) for e in range(5, 16)))
    rA = r(5 * 10 ** 5)
    HA = rA * (LN0 - 1) - G(10 ** 5) - 8 * (LN0 + mp.mpf("1.0001")) / ((JMAX + 1) * rA) - eps * (ln(5 * 10 ** 5) + 1)
    lb = ln(5 * 10 ** 5)
    HB = (lb - 1) * rA - G(10 ** 5) - 8 * (lb + mp.mpf("1.0001")) / (5 * 10 ** 5 * rA) - 2 * (lb + 1) / (4 * 5 * 10 ** 5 - 3)
    jr2 = JMAX * r(JMAX) ** 2
    check(f"(c) HA = {mp.nstr(HA, 9)} >= 2.4121 (the record printed >= 2.4122); HB = {mp.nstr(HB, 8)} >= 2.1753; "
          f"j r(j)^2 = {mp.nstr(jr2, 8)} >= 1784.1 at 5*10^4; G(10^5) = {mp.nstr(G(10 ** 5), 8)} <= 0.004207",
          (HA >= mp.mpf("2.4121"), HA < mp.mpf("2.4122"), HB >= mp.mpf("2.1753"), jr2 >= mp.mpf("1784.1"),
           G(10 ** 5) <= mp.mpf("0.004207")), (True, True, True, True, True))
    ells = [lb + mp.mpf(k) / 4 for k in range(400)] + [mp.mpf(200), mp.mpf(10) ** 3, mp.mpf(10) ** 4]
    psi = lambda l: (l - 1) / F(ln(l))
    third = lambda l: 8 * (l + mp.mpf("1.0001")) * F(ln(l)) / mp.exp(l)
    check("(c) M4 on a grid of ln j from ln(5*10^5) to 10^4: psi increases, the third term decreases",
          all(psi(a) < psi(b) and third(a) > third(b) for a, b in zip(ells, ells[1:])))
    top = 10 ** 6 if FULL else 2 * 10 ** 5
    viol = [j for j in range(JMAX + 1, top + 1) if mp.mpf(phi(j)) / j <= r(j)] if top <= N else ["range"]
    check(f"(I3) phi(j)/j > 1/F(ln ln j) for every 5*10^4 < j <= {top:,}", viol, [])
    n = 223092870
    ph = n
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23):
        ph = ph // p * (p - 1)
    y = ln(ln(n))
    m1, m2 = EG * y + mp.mpf("2.50637") / y - mp.mpf(n) / ph, EG * y + mp.mpf("2.5") / y - mp.mpf(n) / ph
    check(f"(I3) at n = 223092870 the constant 2.50637 holds (margin {mp.nstr(m1, 4)}) and 2.5 fails ({mp.nstr(m2, 4)})",
          (m1 > 0, m2 < 0), (True, True))
    print(f"({time.time() - t0:.0f} s)\n")


# ---------------------------------------------------------------------------------------------------- 48.2 parity
def audit_parity(N):
    print(f"48.2 parity-only test at every n in [1000, {N:,}], fixed-point integers")
    mp.mp.dps = 30
    t0 = time.time()
    SH = 40
    spf = spf_np(N).tolist()
    Lfix = {}

    def L(p):
        v = Lfix.get(p)
        if v is None:
            v = Lfix[p] = int(mp.nint(mp.log(p) * 2 ** SH))
        return v

    L2, L3 = L(2), L(3)
    nu, E, LF = {}, {2: 0, 3: 0, 6: 0}, 0
    POOL = {}
    worst = {j: (0.0, 0) for j in (2, 3, 6)}
    fails = {j: 0 for j in (2, 3, 6)}
    tail5 = {j: (0.0, 0) for j in (2, 3, 6)}
    margin = (float("inf"), 0, 0)
    for n in range(2, N + 1):
        m = n
        while m > 1:
            p = spf[m]
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            old = nu.get(p, 0)
            new = nu[p] = old + e
            lp = L(p)
            LF += e * lp
            if 2 * p <= n:
                pl = POOL.get(p)
                if pl is None:
                    pl = POOL[p] = (2,) * (p % 2) + (3,) * (p % 6 in (1, 5)) + (6,) * (p % 12 in (1, 11))
                d = (new * lp if new % 2 == 0 else 0) - (old * lp if (old % 2 == 0 and 2 * p < n) else 0)
                if d:
                    for j in pl:
                        E[j] += d
        if n < 1000:
            continue
        a2, a3 = nu.get(2, 0) // 2, nu.get(3, 0) // 2
        # kept = E_j/2 against R_j (Computation 46.6), with T = LF/2 + ln 2, multiplied out
        lhs = (2 * E[2], 3 * E[3], 3 * E[6])
        rhs = (LF + 2 * L2 - 4 * a2 * L2, 2 * LF + 4 * L2 - 6 * a3 * L3, LF + 2 * L2 - 6 * L3)
        for j, a, b in zip((2, 3, 6), lhs, rhs):
            rr = a / b
            if rr > worst[j][0]:
                worst[j] = (rr, n)
            if n >= 10 ** 5 and rr > tail5[j][0]:
                tail5[j] = (rr, n)
            if a >= b:
                fails[j] += 1
            mg = abs(a - b) / 2 ** SH
            if mg < margin[0]:
                margin = (mg, n, j)
    bound = (4 * sum(nu.values()) + 20) / 2 ** SH
    print(f"  ({time.time() - t0:.0f} s) smallest margin {margin[0]:.3e} (n = {margin[1]}, j = {margin[2]}); "
          f"rounding bound {bound:.3e}")
    check("every n is decided with room to spare: smallest margin > 10 x the rounding bound", margin[0] > 10 * bound)
    check(f"j = 3 never fails; worst {worst[3][0]:.4f} at n = {worst[3][1]}", (fails[3], round(worst[3][0], 4), worst[3][1]),
          (0, 0.9483, 4128))
    check(f"j = 6 never fails; worst {worst[6][0]:.4f} at n = {worst[6][1]}", (fails[6], round(worst[6][0], 4), worst[6][1]),
          (0, 0.8141, 10058))
    check(f"j = 2: worst {worst[2][0]:.4f} at n = {worst[2][1]}; fails at {fails[2]:,} n", (round(worst[2][0], 4), worst[2][1]),
          (1.6273, 1040))
    if N == 10 ** 7:
        check("to 10^7: j = 2 fails at exactly 6,533,490 n; for n >= 10^5 the worst are 1.3811 (115205), 0.8998 (1571906), "
              "0.8065 (4742650)",
              (fails[2], tuple((round(tail5[j][0], 4), tail5[j][1]) for j in (2, 3, 6))),
              (6533490, ((1.3811, 115205), (0.8998, 1571906), (0.8065, 4742650))))
    print()


# ---------------------------------------------------------------------------------------------------- 48.2 sign
def legendre_vec(u, P):
    res = np.ones_like(u)
    b = u % P
    e = (P - 1) // 2
    while np.any(e):
        res = np.where((e & 1) == 1, res * b % P, res)
        b = b * b % P
        e >>= 1
    return np.where(res == 1, 1, np.where(res == 0, 0, -1))


def required(n, nu2, nu3):
    T = mp.loggamma(n + 1) / 2 + mp.log(2)
    return {2: T / 2 - (nu2 // 2) * mp.log(2), 3: 2 * T / 3 - (nu3 // 2) * mp.log(3), 6: T / 3 - mp.log(3)}


def masks(P, j, leg):
    q = 2 * j
    pool = (P % 2 == 1) & ((P % q == 1) | (P % q == q - 1))
    sgn = ((P % q == 1) & (leg == 1)) | ((P % q == q - 1) & (leg == -1))
    return pool, sgn


def audit_sign(A, B):
    print(f"48.2 the refined test (parity and sign) at every n in [{A}, {B}], sign from the unit parts u_p(n)")
    mp.mp.dps = 30
    t0 = time.time()
    P = primes_np(B // 2)
    idx = {int(p): i for i, p in enumerate(P)}
    spf = spf_np(B).tolist()
    nu = np.zeros(len(P), dtype=np.int64)
    u = np.ones(len(P), dtype=np.int64)
    lnP = np.log(P.astype(float))
    fails = {2: [], 3: [], 6: []}
    worst = {j: (0.0, 0) for j in (2, 3, 6)}
    close = 9.0
    for n in range(2, B + 1):
        r = n % P
        m = n
        while m > 1:
            p = spf[m]
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            i = idx.get(p)
            if i is not None:
                nu[i] += e
                r[i] = (n // p ** e) % p
        u = u * r % P
        if n < A:
            continue
        R = required(n, int(nu[0]), int(nu[1]))
        live = (2 * P <= n) & (nu % 2 == 0) & (P > 2)
        leg = legendre_vec(u, P)
        w = (nu // 2) * lnP
        for j in (2, 3, 6):
            pool, sgn = masks(P, j, leg)
            v = float(np.sum(w[live & pool & sgn])) / float(R[j])
            close = min(close, abs(v - 1))
            if v >= 1:
                fails[j].append(n)
            if v > worst[j][0]:
                worst[j] = (v, n)
    print(f"  ({time.time() - t0:.0f} s) closest refined ratio to 1: |r - 1| = {close:.2e}")
    check(f"j = 2 fails at exactly the 17 n of Computation 48.2 (worst {worst[2][0]:.4f} at n = {worst[2][1]})",
          (fails[2], round(worst[2][0], 3), worst[2][1]),
          ([1041, 1162, 1440, 1612, 1683, 1920, 1998, 2044, 2436, 3166, 3329, 4554, 6419, 6587, 6691, 9046, 10540],
           1.095, 1920))
    check(f"j = 3 and 6 never fail (worst {worst[3][0]:.4f} at {worst[3][1]}, {worst[6][0]:.4f} at {worst[6][1]})",
          (fails[3], fails[6], round(worst[3][0], 3), worst[3][1], round(worst[6][0], 3), worst[6][1]),
          ([], [], 0.597, 1922, 0.551, 1530))
    print()


def refined_at(n):
    P = primes_np(n // 2)
    idx = {int(p): i for i, p in enumerate(P)}
    spf = spf_np(n).tolist()
    u = np.ones(len(P), dtype=np.int64)
    for m in range(2, n + 1):
        r = m % P
        mm = m
        while mm > 1:
            p = spf[mm]
            e = 0
            while mm % p == 0:
                mm //= p
                e += 1
            i = idx.get(p)
            if i is not None:
                r[i] = (m // p ** e) % p
        u = u * r % P
    nus = np.array([nu_fact(n, int(p)) for p in P], dtype=np.int64)
    leg = legendre_vec(u, P)
    R = required(n, nu_fact(n, 2), nu_fact(n, 3))
    w = (nus // 2) * np.log(P.astype(float))
    live = (nus % 2 == 0) & (P > 2)
    out = {}
    for j in (2, 3, 6):
        pool, sgn = masks(P, j, leg)
        out[j] = (float(np.sum(w[live & pool & sgn])) / float(R[j]), float(np.sum(w[live & pool])) / float(R[j]))
    return out


def audit_points():
    print("48.2 refined ratios at the closest n beyond 3*10^4, and Remark 48.2.1 (Berend points)")
    mp.mp.dps = 30
    want = {131041: (0.957, 1.351), 128837: (0.898, None), 419328: (0.885, None)}
    for n, (ref, par) in want.items():
        if n > 200000 and not FULL:
            continue
        d = refined_at(n)[2]
        got = (round(d[0], 3),) + ((round(d[1], 3),) if par else ())
        check(f"n = {n}: j = 2 refined ratio {d[0]:.4f}, parity {d[1]:.4f}", got, (ref,) + ((par,) if par else ()))
    odd_first = lambda n, cond: next(p for p in range(3, 10 ** 4) if all(p % d for d in range(2, isqrt(p) + 1))
                                     and cond(p) and nu_fact(n, p) % 2 == 1)
    allp = lambda p: True
    check("Berend points: the first odd prime with odd exponent is 31 at n = 4128 (then 67), 53 at 1571906, 59 at 72910, "
          "41 at 1920, 31 at 131041; the first of the j = 6 pool (+-1 mod 12) is 131 at 4742650",
          (odd_first(4128, allp), odd_first(4128, lambda p: p != 31), odd_first(1571906, allp), odd_first(72910, allp),
           odd_first(1920, allp), odd_first(131041, allp), odd_first(4742650, lambda p: p % 12 in (1, 11))),
          (31, 67, 53, 59, 41, 31, 131))
    n = 1000
    while any(nu_fact(n, p) % 2 for p in (3, 5, 7, 11, 13)):
        n += 1
    check("n = 1040 is the first n >= 1000 with even exponent at 3, 5, 7, 11, 13", n, 1040)
    print()


if __name__ == "__main__":
    t = time.time()
    print(f"audit_46_48.py  ({'full' if FULL else 'CI'} run; mpmath {mp.__version__}, NumPy {np.__version__})\n")
    audit_46_3()
    audit_parity(10 ** 7 if FULL else 2 * 10 ** 5)
    audit_sign(1000, 30000 if FULL else 11000)
    audit_points()
    print(f"({time.time() - t:.0f} s)")
    print("AUDIT PASSED: Supplements 46 and 48, independent recomputation" if ok else "AUDIT FAILED")
    sys.exit(0 if ok else 1)
