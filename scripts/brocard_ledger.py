#!/usr/bin/env python3
"""Supplement 48 of the research record (Part 2): the ledger for Open 46.6.

The refined test (Computation 46.6) excludes the exponent j in {2, 3, 6} at n when the weighted mass
    A*_j(n) = sum of floor(nu_p(n!)/2) ln p over primes p <= n/2, p not dividing 2 K_n, p = (K_n/p) mod 2j
is below the required size R_j(n).  Open 46.6 asks for this at every large n.  The ledger splits the
plain pool A_j(n) (all p <= n/2 with p = +-1 mod 2j) into the pieces that decide it:

    L_odd   p > sqrt(n) with k = floor(n/p) odd       removed: p divides K_n
    L_even  p > sqrt(n) with k even                   kept by parity
    S_odd   p <= sqrt(n) with nu_p(n!) odd            removed: p divides K_n
    S_even  p <= sqrt(n) with nu_p(n!) even           kept by parity
    sign    kept primes with p = -(K_n/p) mod 2j      removed by the sign

and reports, for each piece, its share of the pool, the share that must go (1 - R/A), and the part of
L_odd that an explicit prime number theorem in progressions (Bennett-Martin-O'Bryant-Rechnitzer 2018,
Corollary 1.7: |theta(x;q,a) - x/phi(q)| < 0.024 x/ln x for q <= 10^5, x >= 10^6) certifies.

Usage:
  python3 scripts/brocard_ledger.py --selftest            # the checks of Supplement 48 (a few seconds)
  python3 scripts/brocard_ledger.py --ledger N [--sign]   # the ledger at n = N (sign: about 1 min at 10^7)
  python3 scripts/brocard_ledger.py --scan N              # parity-only test at every n <= N
  python3 scripts/brocard_ledger.py --sign-scan A B       # refined test with the sign at every n in [A, B]
  python3 scripts/brocard_ledger.py --project             # certified share of the pool at n = 10^7 .. 10^100
Standard library only.
"""
from __future__ import annotations

import argparse
import hashlib
import math
import sys
import time
from array import array
from math import isqrt, lgamma, log

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

ok = True
JS = (2, 3, 6)
PHI = {4: 2, 6: 2, 12: 4}


def check(label, got, want=True):
    global ok
    good = got == want
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] {label}" + ("" if good else f"\n       found:    {got!r}\n       expected: {want!r}"),
          flush=True)


# ------------------------------------------------------------------ helpers
def primes_upto(n):
    if n < 2:
        return []
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytes(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if s[i]]


def nu_fact(n, p):
    e, q = 0, p
    while q <= n:
        e += n // q
        q *= p
    return e


def required(n, nu2, nu3):
    """R_j(n) as in Computation 46.6: T = ln(2 sqrt(n!)) <= ln(m + sqrt(n!)); j = 2 removes Phi_2 = 2u's power of 2,
    j = 3 allows lambda_3 <= 3^floor(nu_3/2), j = 6 allows P(6) = 3.  (The term phi(j) ln(1 - eta^-2) is negligible.)"""
    T = 0.5 * lgamma(n + 1) + log(2)
    return {2: T / 2 - (nu2 // 2) * log(2), 3: 2 * T / 3 - (nu3 // 2) * log(3), 6: T / 3 - log(3)}


def in_pool(p, j):
    q = 2 * j
    return p % 2 == 1 and (p % q == 1 or p % q == q - 1)


def sign_ok(p, j, leg):
    """p = (K/p) mod 2j."""
    q = 2 * j
    return (p % q == 1 and leg == 1) or (p % q == q - 1 and leg == -1)


def prod_tree(xs):
    xs = list(xs)
    if not xs:
        return 1
    while len(xs) > 1:
        xs = [xs[i] * xs[i + 1] if i + 1 < len(xs) else xs[i] for i in range(0, len(xs), 2)]
    return xs[0]


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def sign_by_digits(n, p):
    """(K_n/p) for p with nu_p(n!) even: n!/p^nu = (-1)^nu * prod of factorials of the base-p digits of n (mod p)."""
    prod, t = 1, n
    while t:
        a = t % p
        f = 1
        for i in range(2, a + 1):
            f = f * i % p
        prod = prod * f % p
        t //= p
    return legendre(prod, p)


# ------------------------------------------------------------------ the ledger at one n
def ledger(n, sign=False, P=None):
    P = P if P is not None else primes_upto(n)
    r = isqrt(n)
    nu = {p: (n // p if p > r else nu_fact(n, p)) for p in P}
    K = prod_tree(p for p in P if nu[p] & 1) if sign else None
    R = required(n, nu.get(2, 0), nu.get(3, 0))
    out = {}
    legs = {}
    if sign:
        for p in P:
            if 2 * p > n:
                break
            if p > 2 and nu[p] % 2 == 0:
                legs[p] = legendre(K % p, p)
    for j in JS:
        pieces = {"L_odd": [], "L_even": [], "S_odd": [], "S_even": [], "sign": []}
        for p in P:
            if 2 * p > n:
                break
            if not in_pool(p, j):
                continue
            w = (nu[p] // 2) * log(p)
            big = p > r
            odd = nu[p] & 1
            key = ("L_" if big else "S_") + ("odd" if odd else "even")
            pieces[key].append(w)
            if sign and not odd and not sign_ok(p, j, legs[p]):
                pieces["sign"].append(w)
        s = {k: math.fsum(v) for k, v in pieces.items()}
        A = math.fsum(s[k] for k in ("L_odd", "L_even", "S_odd", "S_even"))
        par = s["L_even"] + s["S_even"]
        d = dict(n=n, j=j, R=R[j], A=A, **s, parity=par, plain_ratio=A / R[j], parity_ratio=par / R[j],
                 need_share=1 - R[j] / A)
        if sign:
            d["refined"] = par - s["sign"]
            d["refined_ratio"] = (par - s["sign"]) / R[j]
        q = 2 * j
        d["certified_L_odd"], d["k_cert"] = bmor_removal(n, q)
        d["pnt_L_odd"], d["pnt_L"] = pnt_large(n, q)
        out[j] = d
    return out, nu, legs


# ------------------------------------------------------------------ explicit and predicted large-prime mass
def bmor_removal(n, q):
    """Certified lower bound for L_odd from (I1), interval by interval: for odd k >= 3 with
    Y = n/(k+1) >= max(10^6, sqrt n), the classes +-1 mod q carry theta(X) - theta(Y) >= 2(X-Y)/phi(q)
    - 0.048 (X/ln X + Y/ln Y) on (Y, X] = (n/(k+1), n/k], each with weight (k-1)/2.  Floating point."""
    tot, kc, k = 0.0, 0, 3
    rt = math.sqrt(n)
    while True:
        X, Y = n / k, n / (k + 1)
        if Y < 1e6 or Y < rt:
            break
        lo = 2 * (X - Y) / PHI[q] - 0.048 * (X / math.log(X) + Y / math.log(Y))
        if lo <= 0:
            break      # X - Y shrinks like 1/k^2 and the error like 1/k, so every later bound is negative too
        tot += (k - 1) / 2 * lo
        kc = k
        k += 2
    return tot, kc


def pnt_large(n, q):
    """The large-prime mass the prime number theorem in progressions predicts: (2/phi(q)) sum_k w_k (n/k - n/(k+1))
    over k >= 2 with n/(k+1) >= sqrt n; returns (odd-k part, all k)."""
    odd = tot = 0.0
    k = 2
    rt = math.sqrt(n)
    while n / (k + 1) >= rt:
        m = 2 / PHI[q] * (n / k - n / (k + 1)) * (k // 2)
        tot += m
        if k % 2:
            odd += m
        k += 1
    return odd, tot


# ------------------------------------------------------------------ every n, incrementally
class Scanner:
    """Parity-only pieces (and optionally the sign) maintained as n runs up by one: going from (n-1)! to n!
    changes nu_p only for the p dividing n; a prime enters the pool at n = 2p and moves from large to small
    at n = p^2, and both of those n are divisible by p."""

    def __init__(self, N, sign=False):
        self.N = N
        self.spf = array('i', [0]) * (N + 1)
        for i in range(2, isqrt(N) + 1):
            if self.spf[i] == 0:
                for m in range(i * i, N + 1, i):
                    if self.spf[m] == 0:
                        self.spf[m] = i
        self.nu = {}
        self.cat = {j: [0.0, 0.0, 0.0, 0.0] for j in JS}     # L_odd, L_even, S_odd, S_even
        self.where = {}
        self.n = 1
        self.lnfact = 0.0
        self.sign = sign
        self.K = 1

    def _contrib(self, p):
        n = self.n
        if 2 * p > n:
            return None
        v = self.nu[p]
        w = (v // 2) * log(p)
        big = p * p > n
        c = (0 if v & 1 else 1) if big else (2 if v & 1 else 3)
        return c, w

    def _update(self, p):
        old = self.where.get(p)
        new = self._contrib(p)
        for j in JS:
            if in_pool(p, j):
                if old is not None:
                    self.cat[j][old[0]] -= old[1]
                if new is not None:
                    self.cat[j][new[0]] += new[1]
        self.where[p] = new

    def step(self):
        self.n += 1
        n = self.n
        self.lnfact += log(n)
        m = n
        while m > 1:
            p = self.spf[m] or m
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            was = self.nu.get(p, 0)
            self.nu[p] = was + e
            if self.sign and e & 1:
                self.K = self.K // p if was & 1 else self.K * p
            self._update(p)

    def ratios(self):
        R = required(self.n, self.nu.get(2, 0), self.nu.get(3, 0))
        out = {}
        for j in JS:
            c = self.cat[j]
            par = c[1] + c[3]
            out[j] = par / R[j]
        if self.sign:
            bad = {j: 0.0 for j in JS}
            K = self.K
            for p, wc in self.where.items():
                if wc is None or wc[0] in (0, 2) or p == 2:
                    continue
                lg = legendre(K % p, p)
                for j in JS:
                    if in_pool(p, j) and not sign_ok(p, j, lg):
                        bad[j] += wc[1]
            for j in JS:
                c = self.cat[j]
                out[(j, "sign")] = (c[1] + c[3] - bad[j]) / R[j]
        return out


def scan(N, N0=1000, sign=False, report=True):
    S = Scanner(N, sign=sign)
    worst = {j: (0.0, 0) for j in JS}
    worst_sign = {j: (0.0, 0) for j in JS}
    fails = {j: 0 for j in JS}
    fails_sign = {j: [] for j in JS}
    tails = {}
    last_fail = {j: 0 for j in JS}
    for _ in range(N - 1):
        S.step()
        if S.n < N0:
            continue
        rr = S.ratios()
        for j in JS:
            if rr[j] > worst[j][0]:
                worst[j] = (rr[j], S.n)
            if rr[j] >= 1:
                fails[j] += 1
                last_fail[j] = S.n
            if sign:
                v = rr[(j, "sign")]
                if v > worst_sign[j][0]:
                    worst_sign[j] = (v, S.n)
                if v >= 1:
                    fails_sign[j].append(S.n)
        for t in (10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7):
            if S.n >= t:
                for j in JS:
                    key = (t, j)
                    if rr[j] > tails.get(key, (0, 0))[0]:
                        tails[key] = (rr[j], S.n)
    return dict(worst=worst, fails=fails, last_fail=last_fail, tails=tails, worst_sign=worst_sign,
                fails_sign=fails_sign, scanner=S)


def sign_candidates(N, W, top, N0=30000):
    """Beyond the full sign scan: in each window of width W in [N0, N], take the `top` values of n with the largest
    parity-only ratio for j = 2 (a failure of the refined test needs a large one), and decide them with the sign."""
    S = Scanner(N)
    cands = []
    window = []
    for _ in range(N - 1):
        S.step()
        if S.n < N0:
            continue
        window.append((S.ratios()[2], S.n))
        if (S.n - N0 + 1) % W == 0 or S.n == N:
            window.sort(reverse=True)
            cands += window[:top]
            window = []
    P = primes_upto(N)
    rows = []
    for par, n in sorted(cands, key=lambda t: t[1]):
        Pn = P[:_count_le(P, n)]
        d = ledger(n, sign=True, P=Pn)[0]
        rows.append((n, round(par, 4), round(d[2]["refined_ratio"], 4), round(d[3]["refined_ratio"], 4),
                     round(d[6]["refined_ratio"], 4)))
    return rows


def _count_le(P, n):
    lo, hi = 0, len(P)
    while lo < hi:
        mid = (lo + hi) // 2
        if P[mid] <= n:
            lo = mid + 1
        else:
            hi = mid
    return lo


# ------------------------------------------------------------------ printing
def print_ledger(n, sign):
    t0 = time.time()
    L, nu, legs = ledger(n, sign=sign)
    print(f"ledger at n = {n} ({time.time() - t0:.1f} s); shares of the pool A_j(n)")
    hdr = (f"{'j':>2} {'A/R':>6} {'need':>6} {'L_odd':>6} {'L_even':>6} {'S_odd':>6} {'S_even':>6} "
           f"{'sign':>6} {'parity A/R':>10} {'refined A*/R':>12} {'certified L_odd':>16} {'k_cert':>6} {'PNT L_odd':>9}")
    print(hdr)
    for j in JS:
        d = L[j]
        A = d["A"]
        sg = f"{d['sign'] / A:6.3f}" if sign else f"{'-':>6}"
        rf = f"{d['refined_ratio']:12.3f}" if sign else f"{'-':>12}"
        print(f"{j:>2} {d['plain_ratio']:6.3f} {d['need_share']:6.3f} {d['L_odd'] / A:6.3f} {d['L_even'] / A:6.3f} "
              f"{d['S_odd'] / A:6.3f} {d['S_even'] / A:6.3f} {sg} {d['parity_ratio']:10.3f} {rf} "
              f"{d['certified_L_odd'] / A:16.4f} {d['k_cert']:>6} {d['pnt_L_odd'] / A:9.3f}")
    return L


def project():
    print("certified (explicit Dirichlet) share of the pool, against the share that must be removed")
    print(f"{'n':>8} {'j':>2} {'certified/A_lead':>17} {'k_cert':>7} {'need (limit)':>13}")
    rows = {}
    for e in (7, 8, 9, 12, 15, 20, 30, 50, 100):
        n = 10.0 ** e
        for j in (3, 6, 2):
            q = 2 * j
            c, kc = bmor_removal(n, q)
            lead = n * math.log(n) / PHI[q]
            need = {2: 0.5, 3: 1 / 3, 6: 1 / 3}[j]
            rows[(e, j)] = (c / lead, kc)
            print(f"{'1e' + str(e):>8} {j:>2} {c / lead:17.5f} {kc:>7} {need:13.3f}")
    return rows


# ------------------------------------------------------------------ the checks
def selftest():
    t0 = time.time()
    print("48.1 the ledger agrees with Computation 46.6")
    rows = {n: ledger(n, sign=True)[0] for n in (1000, 3000, 10 ** 4)}
    got = {n: tuple(round(rows[n][j]["refined_ratio"], 3) for j in JS) for n in rows}
    check("refined ratios A*/R for j = 2, 3, 6 at n = 10^3, 3*10^3, 10^4 equal the table of Computation 46.6",
          got, {1000: (0.519, 0.284, 0.271), 3000: (0.637, 0.182, 0.149), 10 ** 4: (0.735, 0.259, 0.307)})
    bad = []
    for n in (1000, 3000):
        _, nu, legs = ledger(n, sign=True)
        bad += [(n, p) for p, s in legs.items() if s != sign_by_digits(n, p)]
    check("(K_n/p) from K_n mod p equals the digit-factorial formula of 46.6, every kept p, n = 10^3, 3*10^3", bad, [])
    d = rows[10 ** 4]
    check("the four parity pieces add up to the pool, j = 2, 3, 6 at n = 10^4 (relative error < 1e-12)",
          all(abs(d[j]["L_odd"] + d[j]["L_even"] + d[j]["S_odd"] + d[j]["S_even"] - d[j]["A"]) < 1e-12 * d[j]["A"]
              for j in JS))
    # the j = 2 pool is the whole square part of n!, less its power of 2: A_2 = ln S_n - floor(nu_2/2) ln 2
    viol = []
    for n in (1000, 3000, 10 ** 4):
        P = primes_upto(n)
        lnS = math.fsum((nu_fact(n, p) // 2) * log(p) for p in P)
        if abs(rows[n][2]["A"] - (lnS - (nu_fact(n, 2) // 2) * log(2))) > 1e-9 * lnS:
            viol.append(n)
    check("j = 2: the pool is ln S_n - floor(nu_2(n!)/2) ln 2 (the square part of n!, odd primes)", viol, [])

    print("\n48.2 every n, incrementally")
    res = scan(200000, N0=1000)
    S = res["scanner"]
    direct = ledger(S.n)[0]
    check("the incremental scan equals the direct ledger at n = 200000 (parity ratios, relative 1e-9)",
          all(abs(S.ratios()[j] - direct[j]["parity_ratio"]) < 1e-9 * direct[j]["parity_ratio"] for j in JS))
    w = res["worst"]
    check("parity alone excludes j = 3 and j = 6 at every n in [10^3, 2*10^5]: worst 0.948 at n = 4128 (j = 3), "
          "0.814 at n = 10058 (j = 6)",
          (res["fails"][3], res["fails"][6], round(w[3][0], 3), w[3][1], round(w[6][0], 3), w[6][1]),
          (0, 0, 0.948, 4128, 0.814, 10058))
    check("parity alone does not exclude j = 2: it fails at most n in [10^3, 2*10^5] (worst 1.627 at n = 1040)",
          (res["fails"][2] > 100000, round(w[2][0], 3), w[2][1]), (True, 1.627, 1040))
    ev = [p for p in primes_upto(59) if nu_fact(4128, p) % 2 == 1]
    first = next(n for n in range(1000, 10 ** 6) if all(nu_fact(n, p) % 2 == 0 for p in (3, 5, 7, 11, 13)))
    check("the worst cases are Berend points: at n = 4128 every p <= 59 except 31 has nu_p(n!) even; n = 1040 is the "
          "first n >= 1000 with nu_p even for p = 3, 5, 7, 11, 13", (ev, first), ([31], 1040))
    sres = scan(4000, N0=1000, sign=True)
    check("with the sign, the refined test excludes j = 3 and 6 at every n in [10^3, 4000], but fails for j = 2 at "
          "exactly 11 of them",
          (sres["fails_sign"][3], sres["fails_sign"][6], sres["fails_sign"][2]),
          ([], [], [1041, 1162, 1440, 1612, 1683, 1920, 1998, 2044, 2436, 3166, 3329]))
    d1920 = ledger(1920, sign=True)[0][2]
    check("n = 1920 (direct ledger): refined ratio 1.095 for j = 2, so the refined test does not exclude j = 2 there",
          round(d1920["refined_ratio"], 3), 1.095)

    # Proposition 48.1: for j = 2 the parity test is a balance.  With L = ln n! and F = sum of nu_p ln p over odd p
    # with nu_p(n!) odd, the kept mass is (L - nu_2 ln 2 - F)/2, so parity excludes j = 2 iff
    # F > L/2 - (1 + (nu_2 mod 2)) ln 2: the odd-exponent primes must carry more than half of ln n!.
    bad = []
    for n in (1040, 1041, 1920, 4128, 10 ** 4, 31416, 10 ** 5):
        P = primes_upto(n)
        nus = {p: nu_fact(n, p) for p in P}
        L = math.fsum(e * log(p) for p, e in nus.items())
        F = math.fsum(e * log(p) for p, e in nus.items() if p > 2 and e % 2)
        d = ledger(n, P=P)[0][2]
        ident = abs(d["parity"] - (L - nus[2] * log(2) - F) / 2) < 1e-9 * L
        crit = (d["parity_ratio"] < 1) == (F > L / 2 - (1 + nus[2] % 2) * log(2))
        if not (ident and crit):
            bad.append(n)
    check("Proposition 48.1 at n = 1040, 1041, 1920, 4128, 10^4, 31416, 10^5: kept mass = (ln n! - nu_2 ln 2 - F)/2, "
          "and parity excludes j = 2 iff F > ln(n!)/2 - (1 + nu_2 mod 2) ln 2", bad, [])

    print("\n48.3 what an explicit prime number theorem certifies")
    check("below n = 4*10^6 it certifies nothing (the third interval needs n/4 >= 10^6)",
          [bmor_removal(n, 6)[0] for n in (10 ** 5, 10 ** 6, 3999999)], [0.0, 0.0, 0.0])
    pr = {e: bmor_removal(10.0 ** e, 6) for e in (8, 20, 100)}
    share = {e: pr[e][0] / (10.0 ** e * math.log(10.0 ** e) / 2) for e in pr}
    check("j = 3: certified share of the leading-order pool is below 0.12 at n = 10^8, 10^20, 10^100 and falls, "
          "against a needed share of 1/3",
          (share[8] < 0.12, share[20] < share[8], share[100] < share[20]), (True, True, True))
    print(f"\n({time.time() - t0:.1f} s)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--ledger", type=int, metavar="N")
    ap.add_argument("--sign", action="store_true")
    ap.add_argument("--scan", type=int, metavar="N")
    ap.add_argument("--sign-scan", type=int, nargs=2, metavar=("A", "B"))
    ap.add_argument("--project", action="store_true")
    ap.add_argument("--candidates", type=int, nargs=3, metavar=("N", "W", "TOP"))
    g = ap.parse_args()
    print(f"brocard_ledger.py  sha256 {hashlib.sha256(open(__file__, 'rb').read()).hexdigest()[:16]}")
    if g.ledger:
        print_ledger(g.ledger, g.sign)
    if g.scan:
        t0 = time.time()
        res = scan(g.scan, N0=1000)
        print(f"parity-only scan of every n in [1000, {g.scan}] ({time.time() - t0:.0f} s)")
        for j in JS:
            print(f"  j = {j}: worst ratio {res['worst'][j][0]:.4f} at n = {res['worst'][j][1]}; "
                  f"failures {res['fails'][j]}; last failure {res['last_fail'][j]}")
        for (t, j), (v, n) in sorted(res["tails"].items()):
            print(f"  n >= {t}: j = {j} worst {v:.4f} at n = {n}")
    if g.sign_scan:
        a, b = g.sign_scan
        t0 = time.time()
        res = scan(b, N0=a, sign=True)
        print(f"refined (sign) scan of every n in [{a}, {b}] ({time.time() - t0:.0f} s)")
        for j in JS:
            print(f"  j = {j}: worst refined ratio {res['worst_sign'][j][0]:.4f} at n = {res['worst_sign'][j][1]}; "
                  f"failures {len(res['fails_sign'][j])} {res['fails_sign'][j][:60]}")
    if g.project:
        project()
    if g.candidates:
        N, W, top = g.candidates
        t0 = time.time()
        rows = sign_candidates(N, W, top)
        print(f"sign check at the {top} largest j = 2 parity ratios in each window of {W} in [30000, {N}] "
              f"({time.time() - t0:.0f} s)")
        print(f"{'n':>9} {'parity j=2':>10} {'refined j=2':>11} {'j=3':>7} {'j=6':>7}")
        for r in rows:
            print(f"{r[0]:>9} {r[1]:>10} {r[2]:>11} {r[3]:>7} {r[4]:>7}")
        fails = [r for r in rows if r[2] >= 1 or r[3] >= 1 or r[4] >= 1]
        print(f"refined test fails at {len(fails)} of {len(rows)} candidates: {fails[:20]}")
    if g.selftest or not (g.ledger or g.scan or g.sign_scan or g.project or g.candidates):
        selftest()
        print("\nCERTIFIED: Supplement 48 (the ledger)" if ok else "\nNOT CERTIFIED")
        sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
