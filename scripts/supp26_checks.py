#!/usr/bin/env python3
"""supp26_checks.py -- certificates for Master 12 Supplement 26 (standard library only).

26.B  log_2 3 and log_7 2: continued fractions computed EXACTLY (integer/rational comparisons
      only, no floating point); the denominators 12, 41, 53, 306; the recurrence 53 = 41 + 12;
      the shared denominator 306 and its base rate over prime pairs (high-precision Decimal).
26.C  Rabinowitsch: n^2+n+A is prime for 0 <= n <= A-2 iff 1-4A is a fundamental discriminant
      of class number 1. Checked for every 2 <= A < 5000 against reduced-form class numbers;
      A = 7 (disc -27, a non-maximal order of class number 1) shows why "fundamental" is needed.
26.D  lcm(1..n) = 6! * prod(7 <= p <= n) exactly for 16 <= n <= 24; 1001 is the case n = 16;
      720720 - 17# = 7 * 13# = 210 * 1001; lambda(720720) = 60.
26.A  Registry 73: the modulus 63 already carries the order-6 double shift (w = 38).
Exit 0 iff every check passes.
"""
import sys
from fractions import Fraction as F
from math import gcd, isqrt
from decimal import Decimal, getcontext

ok = True


def check(label, got, want=True):
    global ok
    good = got == want
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] {label}: {got}")


def isp(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


# ---------- 26.B exact continued fractions of log_a b ----------
def cf_log_exact(a, b, n):
    """Partial quotients of log_a(b), a,b > 1 rational, using only exact comparisons:
    q = max{k : a^k <= b}, then log_a(b) = q + 1/log_{b/a^q}(a)."""
    A, B, out = F(a), F(b), []
    for _ in range(n):
        q, P = 0, F(1)
        while P * A <= B:
            P, q = P * A, q + 1
        out.append(q)
        if B == P:
            break
        A, B = B / P, A
    return out


def convergents(a):
    h0, h1, k0, k1 = 1, a[0], 0, 1
    res = [(a[0], 1)]
    for x in a[1:]:
        h0, h1, k0, k1 = h1, x * h1 + h0, k1, x * k1 + k0
        res.append((h1, k1))
    return res


c23 = cf_log_exact(2, 3, 9)
c72 = cf_log_exact(7, 2, 6)
check("26.B log_2 3 = [1;1,1,2,2,3,1,5,2,...] (exact)", c23, [1, 1, 1, 2, 2, 3, 1, 5, 2])
check("26.B log_7 2 = [0;2,1,4,5,4,...] (exact)", c72, [0, 2, 1, 4, 5, 4])
q23 = [k for _, k in convergents(c23)]
check("26.B denominators of log_2 3", q23, [1, 1, 2, 5, 12, 41, 53, 306, 665])
check("26.B convergent 485/306 of log_2 3 and 109/306 of log_7 2",
      (convergents(c23)[7], convergents(c72)[5]), ((485, 306), (109, 306)))
check("26.B 2^484 < 3^306 < 2^485 and 7^108 < 2^306 < 7^109 (both convergents lie above)",
      (2 ** 484 < 3 ** 306 < 2 ** 485, 7 ** 108 < 2 ** 306 < 7 ** 109), (True, True))
check("26.B recurrence: partial quotient 1 forces 53 = 41 + 12", (c23[6], 53 == 1 * 41 + 12), (1, True))
check("26.B 41 = 3*12 + 5 and 306 = 5*53 + 41", (41 == 3 * 12 + 5, 306 == 5 * 53 + 41), (True, True))

getcontext().prec = 80
PR = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]


def dens(x, n=25):
    out, k0, k1 = [], 0, 1
    for i in range(n):
        q = int(x)
        if i:
            k0, k1 = k1, q * k1 + k0
            out.append(k1)
        x = x - q
        if x == 0:
            break
        x = 1 / x
    return {k for k in out if 100 <= k <= 1000}


D = {(q, p): dens(Decimal(p).ln() / Decimal(q).ln()) for p in PR for q in PR if p != q}
keys = list(D)
tot = hit = 0
for i in range(len(keys)):
    for j in range(i + 1, len(keys)):
        if set(keys[i]) != set(keys[j]):
            tot += 1
            hit += bool(D[keys[i]] & D[keys[j]])
rate = hit / tot
mine = sum(1 for k, v in D.items() if set(k) != {2, 3} and D[(2, 3)] & v)
print(f"       base rate: {hit}/{tot} = {rate:.4f} of prime-pair couples share a denominator in [100,1000];")
print(f"       log_2 3 shares one with {mine} of {len(D) - 2} others (expected {rate * (len(D) - 2):.2f})")
check("26.B the 306 link is not rare (observed <= 2x expected)", mine <= 2 * rate * (len(D) - 2))


# ---------- 26.C Rabinowitsch ----------
def class_number(Dd):
    c, a = 0, 1
    while 3 * a * a <= -Dd:
        for b in range(-a + 1, a + 1):
            if (b * b - Dd) % (4 * a):
                continue
            cc = (b * b - Dd) // (4 * a)
            if cc < a or (b < 0 and a == cc) or gcd(gcd(a, abs(b)), cc) != 1:
                continue
            c += 1
        a += 1
    return c


def squarefree(n):
    return all(n % (i * i) for i in range(2, isqrt(n) + 1))


LIM = 5000
runs = [A for A in range(2, LIM) if all(isp(n * n + n + A) for n in range(A - 1))]
fund_h1 = [A for A in range(2, LIM) if squarefree(4 * A - 1) and class_number(1 - 4 * A) == 1]
order_h1 = [A for A in range(2, LIM) if class_number(1 - 4 * A) == 1]
check("26.C full prime runs n=0..A-2, A<5000", runs, [2, 3, 5, 11, 17, 41])
check("26.C equals {A : 1-4A fundamental, h = 1}", fund_h1 == runs)
check("26.C without 'fundamental' the list gains A = 7 (disc -27)", sorted(set(order_h1) - set(runs)), [7])
check("26.C A = 29: h(-115) = 2, first failure at n = 2 (35)", (class_number(-115), 2 * 2 + 2 + 29), (2, 35))

# ---------- 26.D the 1001 identities ----------
def lcm_upto(n):
    L = 1
    for k in range(1, n + 1):
        L = L * k // gcd(L, k)
    return L


def prod_primes(lo, hi):
    P = 1
    for p in range(lo, hi + 1):
        if isp(p):
            P *= p
    return P


check("26.D lcm(1..n) = 720 * prod(7<=p<=n) exactly for n in 16..24",
      [n for n in range(1, 40) if lcm_upto(n) == 720 * prod_primes(7, n)], list(range(16, 25)))
check("26.D 720720 = lcm(1..16) = 6! * 1001 = 7! * 143", (lcm_upto(16), 720 * 1001, 5040 * 143), (720720,) * 3)
check("26.D 720720 - 17# = 7 * 13# = 210 * 1001", (720720 - prod_primes(2, 17), 7 * prod_primes(2, 13), 210 * 1001), (210210,) * 3)


def carmichael(n):
    from math import lcm
    fac, m, p = {}, n, 2
    while p * p <= m:
        while m % p == 0:
            fac[p] = fac.get(p, 0) + 1
            m //= p
        p += 1
    if m > 1:
        fac[m] = fac.get(m, 0) + 1
    L = 1
    for p, e in fac.items():
        l = (2 ** (e - 2) if e >= 3 else (1 if e == 1 else 2)) if p == 2 else (p - 1) * p ** (e - 1)
        L = lcm(L, l)
    return L


check("26.D lambda(720720) = 60", carmichael(720720), 60)

# ---------- 26.A Registry 73 ----------
w63 = 38
check("26.A w = 38 mod 63: residues (2 mod 9, 3 mod 7), order 6",
      (w63 % 9, w63 % 7, next(k for k in range(1, 13) if pow(w63, k, 63) == 1)), (2, 3, 6))

print("\nCERTIFIED: Supplement 26" if ok else "\nNOT CERTIFIED")
sys.exit(0 if ok else 1)
