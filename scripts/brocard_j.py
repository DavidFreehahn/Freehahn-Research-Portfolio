#!/usr/bin/env python3
"""brocard_j.py -- the exponent of a Brocard solution is 1, 2, 3 or 6 (Master 12, Supplement 46).

Standard library only. `--selftest` runs every check (about 10 s) and exits 0 iff all pass.

Every inequality of 46.3 is evaluated in 40-digit decimal interval arithmetic with directed rounding, and the class sums
to 10^6 are certified upper bounds. The infinite ranges of 46.3 are covered by the monotonicity facts M1-M4 proved in
the text; the program certifies their anchor values. The cited inequalities (Bennett-Martin-O'Bryant-Rechnitzer
Cor. 1.7, Montgomery-Vaughan, Rosser-Schoenfeld Thm 15) are checked on finite ranges only, as a guard against
misquotation; they are not proved here.

Setting (Supplements 43-45). n! = S_n^2 K_n with K_n square-free; eta = u + v sqrt(K_n) is the fundamental unit of norm +1
of Z[sqrt K_n]. If n! + 1 = m^2 then m + S_n sqrt(K_n) = eta^j for some j >= 1, and S_n = v U_j, where U is the Lucas
sequence with P = 2u, Q = 1. Write Phi_j for its j-th cyclotomic factor, so that U_j = prod_{d | j, d > 1} Phi_d.

  46.1  the non-primitive part of Phi_j is 1 or the largest prime factor of j when j >= 4 (a power of 3 when j = 3);
        a primitive prime p of U_j satisfies p = (K/p) (mod 2j), does not divide K, and so has nu_p(n!) even
  46.2  the top-factor inequality: the primitive part of Phi_j, of size about phi(j)/j * ln(2 sqrt n!), must fit inside
        the S_n-mass of the primes p <= n/2 with p = +-1 (mod 2j)
  46.3  Theorem: for n >= 2 * 10^6, a solution has j in {1, 2, 3, 6}. Ingredients: certified sums to 10^6, Bennett-Martin-
        O'Bryant-Rechnitzer 2018 (Cor. 1.7) above 10^6 for 2j <= 10^5, Montgomery-Vaughan's Brun-Titchmarsh inequality
        and Rosser-Schoenfeld's bound for phi beyond; j = 4 needs the second-order term
  46.4  survivors of the test at sampled n (only j = 6 among j >= 4, from n ~ 10^4 on); the asymptotic constant
        2j / (phi(j) phi(2j)) is >= 1 exactly for j in {1, 2, 3, 4, 6}
  46.5  the refined test (nu_p(n!) even, p = (K/p) mod 2j) excludes j = 2, 3, 4, 6 at every sampled n: there only j = 1
        remains. Not proved for all n (Open 46.6)
"""
import argparse
import hashlib
import math
import platform
import sys
from math import exp, gcd, isqrt, lgamma, log

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

ok = True


def check(label, got, want=True):
    global ok
    good = got == want
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] {label}" + ("" if good else f"\n       found:    {got!r}\n       expected: {want!r}"),
          flush=True)


# ------------------------------------------------------------------ arithmetic helpers
def sieve(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytes(len(range(i * i, n + 1, i)))
    return s


def phi_table(n):
    ph = list(range(n + 1))
    for p in range(2, n + 1):
        if ph[p] == p:
            for k in range(p, n + 1, p):
                ph[k] -= ph[k] // p
    return ph


def largest_prime_factor(n):
    best, p = 1, 2
    while p * p <= n:
        while n % p == 0:
            best, n = p, n // p
        p += 1
    return max(best, n) if n > 1 else best


def mobius(n):
    r, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            r = -r
        p += 1
    return -r if n > 1 else r


def strip(R, X):
    g = gcd(R, X)
    while g > 1:
        R //= g
        g = gcd(R, X)
    return R


def lucas_U(P, Q, kmax):
    U = [0, 1]
    for _ in range(kmax - 1):
        U.append(P * U[-1] - Q * U[-2])
    return U


def nu_fact(n, p):
    e, q = 0, p
    while q <= n:
        e += n // q
        q *= p
    return e


# ------------------------------------------------------------------ 46.1
def section_46_1():
    print("46.1 the cyclotomic factors of U_j(2u, 1)")
    bad, worst3 = [], 1
    for u in range(2, 401):
        P = 2 * u
        U = lucas_U(P, 1, 48)
        D = P * P - 4
        for j in range(3, 49):
            num = den = 1
            for d in range(1, j + 1):
                if j % d == 0:
                    mu = mobius(j // d)
                    if mu == 1:
                        num *= U[d]
                    elif mu == -1:
                        den *= U[d]
            Phi = num // den
            prim = strip(Phi, D)
            for d in range(1, j):
                prim = strip(prim, U[d])
            lam = Phi // prim
            if j == 3:
                t = lam
                while t % 3 == 0:
                    t //= 3
                if t != 1:
                    bad.append((u, 3, lam))
                worst3 = max(worst3, lam)
            elif lam not in (1, largest_prime_factor(j)):
                bad.append((u, j, lam))
            if prim == 1 or prim % (2 * j) not in (1, 2 * j - 1):
                bad.append(("prim", u, j))
    check("Lemma 46.1, 2 <= u <= 400, 3 <= j <= 48: the non-primitive part of Phi_j is 1 or P(j) for j >= 4, a power of 3 "
          "for j = 3; the primitive part is > 1 and = +-1 (mod 2j)", bad, [])
    for u in range(401, 1201):
        Phi3, D = 4 * u * u - 1, 4 * u * u - 4
        prim = strip(strip(Phi3, D), 2 * u)
        worst3 = max(worst3, Phi3 // prim)
    check(f"j = 3 is a genuine exception: the non-primitive part of Phi_3 = 4u^2 - 1 (a power of 3 when 3 | D) reaches "
          f"{worst3} = 3^{round(log(worst3, 3))} for u <= 1200", worst3, 2187)
    bad, cnt = [], 0
    sv = sieve(2000)
    small = [x for x in range(3, 2000) if sv[x]]
    for u in range(2, 60):
        P, D = 2 * u, 4 * u * u - 4
        for p in small:
            if D % p == 0:
                continue
            U0, U1, r = 0, 1, 1
            while U1 % p:
                U0, U1, r = U1, (P * U1 - U0) % p, r + 1
            leg = pow(D % p, (p - 1) // 2, p)
            sgn = 1 if leg == 1 else -1
            cnt += 1
            if (p - sgn) % (2 * r):
                bad.append((u, p, r))
    check(f"signed rank halving: p = (D/p) (mod 2 r(p)) for every odd prime p < 2000 not dividing D, 2 <= u < 60 "
          f"({cnt} pairs)", bad, [])


# ------------------------------------------------------------------ 46.3 the explicit theorem (certified arithmetic)
# Every inequality of 46.3 is evaluated in interval arithmetic on decimal.Decimal at 40 digits with directed rounding
# (ROUND_FLOOR for lower ends, ROUND_CEILING for upper ends). Decimal.ln and Decimal.exp are correctly rounded
# (half-even) by the decimal specification, so ln(x) lies in [ln(x).next_minus(), ln(x).next_plus()].
from decimal import Context, Decimal as Dec, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_EVEN

PREC = 40
CF, CC, CN = (Context(prec=PREC, rounding=ROUND_FLOOR), Context(prec=PREC, rounding=ROUND_CEILING),
              Context(prec=PREC, rounding=ROUND_HALF_EVEN))


class Iv:
    """Closed interval [lo, hi] of Decimals; every operation returns an enclosure of the exact result."""
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo = lo if isinstance(lo, Dec) else Dec(lo)
        self.hi = self.lo if hi is None else (hi if isinstance(hi, Dec) else Dec(hi))
        assert self.lo <= self.hi

    @staticmethod
    def of(x):
        if isinstance(x, Iv):
            return x
        if isinstance(x, str):                       # a decimal literal: exact if short, else enclose it
            return Iv(CF.create_decimal(x), CC.create_decimal(x))
        return Iv(Dec(x))                            # int: exact

    def __add__(a, b):
        b = Iv.of(b)
        return Iv(CF.add(a.lo, b.lo), CC.add(a.hi, b.hi))

    __radd__ = __add__

    def __sub__(a, b):
        b = Iv.of(b)
        return Iv(CF.subtract(a.lo, b.hi), CC.subtract(a.hi, b.lo))

    def __rsub__(a, b):
        return Iv.of(b) - a

    def __neg__(a):
        return Iv(-a.hi, -a.lo)

    def __mul__(a, b):
        b = Iv.of(b)
        ps = [(x, y) for x in (a.lo, a.hi) for y in (b.lo, b.hi)]
        return Iv(min(CF.multiply(x, y) for x, y in ps), max(CC.multiply(x, y) for x, y in ps))

    __rmul__ = __mul__

    def __truediv__(a, b):
        b = Iv.of(b)
        assert b.lo > 0 or b.hi < 0, "division by an interval containing 0"
        ps = [(x, y) for x in (a.lo, a.hi) for y in (b.lo, b.hi)]
        return Iv(min(CF.divide(x, y) for x, y in ps), max(CC.divide(x, y) for x, y in ps))

    def __rtruediv__(a, b):
        return Iv.of(b) / a


def iln(x):
    x = Iv.of(x)
    assert x.lo > 0
    return Iv(CN.ln(x.lo).next_minus(CN), CN.ln(x.hi).next_plus(CN))


def iexp(x):
    x = Iv.of(x)
    return Iv(CN.exp(x.lo).next_minus(CN), CN.exp(x.hi).next_plus(CN))


GAMMA = Iv(Dec("0.5772156649015328606065120900"), Dec("0.5772156649015328606065120901"))   # Euler's constant
Y0 = 10 ** 6
C_BMOR = Iv.of("0.024")       # Bennett-Martin-O'Bryant-Rechnitzer 2018, Cor. 1.7: 1 <= q <= 10^5, x >= 10^6
RS_C = Iv.of("2.50637")       # Rosser-Schoenfeld 1962, Thm 15
TAIL_P = Iv.of("0.000015")    # sum_{m > 10^6} ln m / (m(m-1)) < 1.5e-5 (checked below)
JMID = 50000                  # 2j <= 10^5
N0 = 2 * 10 ** 6              # n/2 >= 10^6
SCALE = 25


def certified_class_sums(jmax):
    """C_up[j] (an Iv) with C_up[j].hi >= sum over primes p <= 10^6, p = +-1 (mod 2j), of ln p/(p-1).
    Each term is bounded above in Decimal (ln rounded up by one ulp, then division rounded up) and then rounded up to an
    integer multiple of 10^-25; the class sums are exact integer sums of those bounds."""
    s = sieve(Y0 + 1)
    ints = [0] * (Y0 + 2)
    for p in range(2, Y0 + 1):
        if s[p]:
            t = CC.divide(CN.ln(Dec(p)).next_plus(CN), Dec(p - 1))
            ints[p] = int(t.scaleb(SCALE).to_integral_value(rounding=ROUND_CEILING))
    C = [None] * (jmax + 1)
    for j in range(2, jmax + 1):
        q = 2 * j
        tot = sum(ints[q - 1::q]) + sum(ints[q + 1::q])
        C[j] = Iv(Dec(tot).scaleb(-SCALE))           # exact: the integer has at most ~27 digits
    return C


def ratio(a, b):
    return Iv(CF.divide(Dec(a), Dec(b)), CC.divide(Dec(a), Dec(b)))


def dn(x, k):
    """A lower bound printed to k decimals: rounded down, so that the printed number is itself a lower bound."""
    return str(x.quantize(Dec(1).scaleb(-k), rounding=ROUND_FLOOR))


def up(x, k):
    """An upper bound printed to k decimals: rounded up."""
    return str(x.quantize(Dec(1).scaleb(-k), rounding=ROUND_CEILING))


def section_46_3(ph, C):
    print("\n46.3 Theorem: for n >= 2*10^6 a solution has j in {1, 2, 3, 6} (interval arithmetic, 40 digits)")
    LN2, L6, LN0 = iln(2), iln(Y0), iln(N0)
    LL6 = iln(L6)
    # the tail constant for ln p/(p-1) - ln p/p beyond 10^6: sum_{m>10^6} ln m/(m(m-1)) <= int_{10^6}^oo ln t/(t-1)^2 dt
    #   <= (ln(10^6 - 1) + 1)/(10^6 - 1)  (antiderivative of ln t/t^2 bound, t/(t-1) <= 1 + 10^-6)
    tailc = (iln(Y0 - 1) + 1) / (Y0 - 1) * Iv.of("1.000002")
    check("constant: sum_{m > 10^6} ln m / (m(m-1)) <= (ln(10^6 - 1) + 1)/(10^6 - 1) * 1.000002 < 1.5e-5",
          tailc.hi < TAIL_P.lo)
    # (a)  h_j(n0) >= (phi(j)/j)(ln n0 - 1) - [C_j + 2c * 2/ln 10^6 + 1.5e-5] - 2(ln P(j) + 1)/(n0 - 1), at n0 = 2*10^6,
    #      where x0 = n0/2 = 10^6 makes the BMOR increments (2/phi(q)) ln(x0/10^6) and ln ln x0 - ln ln 10^6 vanish.
    K0 = C_BMOR * 2 * (Iv.of(2) / L6) + TAIL_P
    eps_n0 = Iv.of(2) / (N0 - 1)
    lnP = {}
    skip = {1, 2, 3, 4, 6}
    worst, bad, slope_bad = None, [], []
    slope_eps = C_BMOR * 2 / (LN0 - LN2)                      # 2c/(ln n0 - ln 2) bounds the BMOR slope term for n >= n0
    for j in range(5, JMID + 1):
        if j in skip:
            continue
        P = largest_prime_factor(j)
        if P not in lnP:
            lnP[P] = iln(P)
        h = ratio(ph[j], j) * (LN0 - 1) - (C[j] + K0) - eps_n0 * (lnP[P] + 1)
        if h.lo <= 0:
            bad.append(j)
        if worst is None or h.lo < worst[0]:
            worst = (h.lo, j)
        sl = ratio(ph[j], j) - ratio(2, ph[2 * j]) - slope_eps
        if sl.lo <= 0:
            slope_bad.append(j)
    check(f"(a) 5 <= j <= 5*10^4, j != 6: certified lower bound positive at n = 2*10^6 (least >= {dn(worst[0], 6)}, at j = {worst[1]})",
          (bad, worst[1]), ([], 12))
    check("(a) certified slope phi(j)/j - 2/phi(2j) - 2c/(ln n - ln 2) > 0 at n = 2*10^6 for every such j; the subtracted term "
          "decreases in n, so the lower bound increases for all n >= 2*10^6 (proof in 46.3(a))", slope_bad, [])
    # (b) j = 4
    base4 = (LN2 + L6 - 1) / 2 - C[4] - TAIL_P
    bad4 = lambda L: C_BMOR * 2 * (iln(L - LN2) - LL6 + Iv.of(1) / (L - LN2) + Iv.of(1) / L6)
    L10 = Iv.of(10 ** 10)
    e4 = base4 - bad4(L10) - eps_n0 * (LN2 + 1)
    check(f"(b) j = 4, ln n <= 10^10: base constant >= {dn(base4.lo, 6)}; minus the BMOR term at ln n = 10^10 (<= {up(bad4(L10).hi, 6)}, "
          f"increasing in ln n) and 2(ln 2 + 1)/(n0 - 1): certified >= {dn(e4.lo, 6)} > 0", e4.lo > 0)
    k1 = 10 ** 5
    K1 = Iv.of(k1)
    S_low = iln(K1) / 4 - LN2 / 2 + GAMMA / 4 - Iv.of(1) / (8 * k1 + 4)
    E = (base4
         - C_BMOR * 2 * (iln(K1 + 1) * 2 - LL6 + Iv.of(1) / (Iv.of(k1 * k1) - LN2) + Iv.of(1) / L6)
         + S_low
         - Iv.of("0.0960001") * K1 / (Iv.of(k1 * k1) - iln(2 * k1 + 2))
         - Iv.of("1e-30"))
    check(f"(b) j = 4, ln n > 10^10: E(k1) = base - 0.048(2 ln(k1+1) - ln ln 10^6 + ...) + S(k1) - 0.096 k1/(k1^2 - ln(2k1+2)) "
          f"is >= {dn(E.lo, 6)} > 0 at k1 = 10^5, and E increases with k1 (proof in 46.3(b))", E.lo > 0)
    # the harmonic-sum lower bound S(k1) >= S_low, checked exactly for small k1 (the proof uses H_m bounds)
    from fractions import Fraction
    ok_s = True
    acc = Fraction(0)
    for k in range(1, 2001):
        acc += Fraction(k, (2 * k + 1) * (2 * k + 2))
        if k in (1, 2, 5, 10, 100, 1000, 2000):
            low = math.log(k) / 4 - math.log(2) / 2 + 0.5772156649015329 / 4 - 1 / (8 * k + 4)
            ok_s &= float(acc) > low + 1e-9
    check("(b) S(k1) = sum_{k<=k1} k/((2k+1)(2k+2)) exceeds (1/4) ln k1 - (1/2) ln 2 + gamma/4 - 1/(8k1+4) (exact sums, "
          "k1 <= 2000; the general case is the H_m bounds of the proof)", ok_s)
    # (c) j > 5*10^4
    EG = iexp(GAMMA)

    def r_of(lnj):                       # lower end is a certified lower bound for phi(j)/j (Rosser-Schoenfeld)
        ll = iln(lnj)
        return Iv.of(1) / (EG * ll + RS_C / ll)

    def G(q):                            # T1(q) <= G(q) = (3 ln^2 q + 2 ln q + 0.002)/(q - 2) for q >= 10^5
        lq = iln(q)
        return (lq * lq * 3 + lq * 2 + Iv.of("0.002")) / (q - 2)

    G5 = G(2 * JMID)
    lj_a, lj_b = iln(JMID), iln(N0 // 4)
    rA = r_of(lj_b)                      # r is decreasing in j, so r(j) >= r(5*10^5) on (5*10^4, 5*10^5]
    HA = rA * (LN0 - 1) - G5 - Iv.of(8) * (LN0 + Iv.of("1.0001")) / (Iv.of(JMID + 1) * rA) - eps_n0 * (iln(N0 // 4) + 1)
    psi = (lj_b - 1) * rA                # (ln j - 1) r(j) at j = 5*10^5; increasing beyond
    third = Iv.of(8) * (lj_b + Iv.of("1.0001")) / (Iv.of(N0 // 4) * rA)
    HB = psi - G5 - third - Iv.of(2) * (lj_b + 1) / (4 * (N0 // 4) - 3)
    jr2 = Iv.of(JMID) * r_of(lj_a) * r_of(lj_a)
    check(f"(c) 5*10^4 < j <= 5*10^5, n >= 2*10^6: certified lower bound >= {dn(HA.lo, 4)} > 0; j > 5*10^5 (n >= 4j - 2): "
          f">= {dn(HB.lo, 4)} > 0 at ln j = ln(5*10^5), increasing in j (proof in 46.3(c)); slope: j r(j)^2 >= {dn(jr2.lo, 1)} > 8; "
          f"T1(10^5) <= G(10^5) <= {up(G5.hi, 6)}", (HA.lo > 0, HB.lo > 0, jr2.lo > 8), (True, True, True))
    # the analytic majorant T1 <= G at q = 10^5 (T1 computed directly)
    q = 2 * JMID
    f = lambda t: iln(t) / (t - 1)
    T1 = f(q - 1) + f(q + 1) + Iv.of(q - 1) / (q * (q - 2)) * (iln(q) * iln(q) * 4 - iln(q - 1) * iln(q - 1))
    check("(c) T1(10^5) computed directly lies below its majorant G(10^5)", T1.hi < G5.lo)
    # T1(q) <= G(q) for every q >= 10^5 (Review 48.6): (q-2) T1(q) < ln(q-1) + ln(q+1) + 4 ln^2 q - ln^2(q-1)
    #   < 2 ln q + 3 ln^2 q + 2 ln q/(q-1), and 2 ln q/(q-1) decreases for q >= 3, so it suffices that it is < 0.002 at 10^5
    slack = Iv.of(2) * iln(q) / (q - 1)
    check(f"(c) T1(q) <= G(q) for every q >= 10^5: the slack 2 ln q/(q-1) is <= {up(slack.hi, 6)} < 0.002 at q = 10^5 "
          "and decreases (proof in Review 48.6)", slack.hi < Dec("0.002"))
    return base4


def section_cited():
    """Consistency checks of the three cited analytic inequalities on finite ranges. These do not prove them."""
    print("\n46.3 cited inputs, consistency checks on finite ranges (not proofs)")
    X = 10 ** 7
    s = sieve(X)
    qs = [8, 10, 12, 24, 30, 210, 1000, 99990]
    pts = [10 ** 6, 2 * 10 ** 6, 5 * 10 ** 6, 10 ** 7]
    bad = []
    for q in qs:
        for a in (1, q - 1):
            th, k = 0.0, 0
            vals = {}
            for p in range(a, X + 1, q):
                if s[p]:
                    th += log(p)
                if k < len(pts) and p + q > pts[k]:
                    vals[pts[k]] = th
                    k += 1
            for x in pts:
                th_x = vals.get(x, th)
                phq = phi_table(q)[q] if q < 1000 else sum(1 for t in range(1, q + 1) if gcd(t, q) == 1)
                if abs(th_x - x / phq) >= 0.024 * x / log(x):
                    bad.append((q, a, x))
    check("Bennett-Martin-O'Bryant-Rechnitzer Cor. 1.7: |theta(x;q,a) - x/phi(q)| < 0.024 x/ln x at x = 10^6..10^7, "
          "q in {8, 10, 12, 24, 30, 210, 1000, 99990}, a = +-1", bad, [])
    bad = []
    for q in (3, 4, 8, 10, 12, 24, 30):
        ph_q = sum(1 for t in range(1, q + 1) if gcd(t, q) == 1)
        for a in (1, q - 1):
            cnt = 0
            for x in range(q + 1, 200001):
                if s[x] and x % q == a:
                    cnt += 1
                if x % 997 == 0 and cnt >= 2 * x / (ph_q * log(x / q)):
                    bad.append((q, a, x))
    check("Montgomery-Vaughan: pi(x;q,a) < 2x/(phi(q) ln(x/q)) for q <= 30 (sampled x <= 2*10^5)", bad, [])
    ph = phi_table(10 ** 6)
    eg = math.exp(0.5772156649015329)
    worst = max((n / ph[n]) - (eg * log(log(n)) + 2.50637 / log(log(n))) for n in range(3, 10 ** 6 + 1))
    n9 = 223092870
    phi9 = n9
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23):
        phi9 = phi9 // p * (p - 1)
    v9 = n9 / phi9 - (eg * log(log(n9)) + 2.50637 / log(log(n9)))
    check("Rosser-Schoenfeld Thm 15: n/phi(n) < e^gamma ln ln n + 2.50637/ln ln n for 3 <= n <= 10^6 and at n = 223092870 "
          "(the extremal case, margin small but negative)", (worst < 0, v9 < 0), (True, True))


# ------------------------------------------------------------------ 46.4 survivors, and the asymptotic constant
def class_weights(n, refined=False):
    """For primes p <= n/2: weight floor(nu_p(n!)/2) log p; with refined=True also nu_p parity and (K_n/p)."""
    x = n // 2
    s = sieve(x)
    W = [0.0] * (x + 2)
    info = {}
    for p in range(2, x + 1):
        if s[p]:
            e = nu_fact(n, p)
            W[p] = (e // 2) * log(p)
            if refined and p > 2 and e % 2 == 0:
                # (K/p) = ((n!/p^e)/p); n!/p^e = (-1)^e * prod of factorials of base-p digits of n (mod p)
                prod, t = 1, n
                while t:
                    a = t % p
                    f = 1
                    for i in range(2, a + 1):
                        f = f * i % p
                    prod = prod * f % p
                    t //= p
                info[p] = 1 if pow(prod, (p - 1) // 2, p) == 1 else -1
    return W, info


def survivors(n, ph, jmax):
    W, _ = class_weights(n)
    T = 0.5 * lgamma(n + 1) + log(2)
    out = []
    for j in range(4, min((n + 2) // 4, jmax) + 1):
        q = 2 * j
        A = math.fsum(W[q - 1::q]) + math.fsum(W[q + 1::q])
        need = ph[j] * (T / j) - log(largest_prime_factor(j))
        if need <= A:
            out.append(j)
    return out


def section_46_4(ph):
    print("\n46.4 survivors of the test at sampled n, and the asymptotic constant")
    lim = [j for j in range(1, 10001) if 2 * j >= ph[j] * ph[2 * j]]
    check("2j >= phi(j) phi(2j) exactly for j in {1, 2, 3, 4, 6} (j <= 10^4; equality at j = 4)", lim, [1, 2, 3, 4, 6])
    rows = {n: survivors(n, ph, 3000) for n in (1000, 3000, 10 ** 4, 10 ** 5, 10 ** 6)}
    check("survivors j >= 4 (j <= min((n+2)/4, 3000)): none at n = 10^3, 3*10^3; only j = 6 at n = 10^4, 10^5, 10^6",
          rows, {1000: [], 3000: [], 10 ** 4: [6], 10 ** 5: [6], 10 ** 6: [6]})


# ------------------------------------------------------------------ 46.5 the refined test
def refined_ratios(n):
    W, leg = class_weights(n, refined=True)
    T = 0.5 * lgamma(n + 1) + log(2)
    e2, e3 = nu_fact(n, 2), nu_fact(n, 3)
    need = {2: T / 2 - (e2 // 2) * log(2), 3: 2 * T / 3 - (e3 // 2) * log(3), 4: T / 2 - log(2), 6: T / 3 - log(3)}
    out = {}
    for j, nd in need.items():
        q = 2 * j
        avail = math.fsum(W[p] for p, sg in leg.items() if (p % q == 1 and sg == 1) or (p % q == q - 1 and sg == -1))
        out[j] = round(avail / nd, 3)
    return out


def section_46_5():
    print("\n46.5 the refined test: primitive primes have nu_p(n!) even and p = (K_n/p) (mod 2j)")
    # (K/p) by the digit formula, against a direct computation of K_n mod p
    bad = []
    for n in (20, 37, 50):
        W, leg = class_weights(n, refined=True)
        K = S = 1
        for p in range(2, n + 1):
            if all(p % d for d in range(2, isqrt(p) + 1)):
                e = nu_fact(n, p)
                K *= p ** (e % 2)
                S *= p ** (e // 2)
        for p, sg in leg.items():
            direct = 1 if pow(K % p, (p - 1) // 2, p) == 1 else -1
            if direct != sg:
                bad.append((n, p))
    check("(K_n/p) from the digit formula equals (K_n mod p / p) computed directly, n = 20, 37, 50", bad, [])
    rows = {n: refined_ratios(n) for n in (1000, 3000, 10 ** 4, 3 * 10 ** 4)}
    worst = max(v for r in rows.values() for v in r.values())
    print("  available / required for j = 2, 3, 4, 6:", rows)
    check(f"at n = 10^3, 3*10^3, 10^4, 3*10^4 the refined test excludes j = 2, 3, 4 and 6 (largest ratio {worst} < 1)",
          worst < 1)


def main():
    ap = argparse.ArgumentParser(description="Supplement 46: the exponent of a Brocard solution")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--survivors", type=int, metavar="N", help="survivors j >= 4 of the plain test at n = N")
    ap.add_argument("--refined", type=int, metavar="N", help="refined ratios for j = 2, 3, 4, 6 at n = N")
    g = ap.parse_args()
    if g.survivors:
        ph = phi_table(2 * 5000)
        print(f"n = {g.survivors}: survivors j >= 4 (j <= 5000): {survivors(g.survivors, ph, 5000)}")
        return
    if g.refined:
        print(f"n = {g.refined}: available/required, refined test: {refined_ratios(g.refined)}")
        return
    with open(__file__, "rb") as fh:
        sha = hashlib.sha256(fh.read()).hexdigest()
    print(f"brocard_j.py  python {platform.python_version()}  {platform.system()}  sha256 {sha[:16]}\n")
    section_46_1()
    ph = phi_table(2 * JMID)
    C = certified_class_sums(JMID)
    section_46_3(ph, C)
    section_cited()
    section_46_4(ph)
    section_46_5()
    print("\nCERTIFIED: Supplement 46 (the exponent j)" if ok else "\nNOT CERTIFIED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
