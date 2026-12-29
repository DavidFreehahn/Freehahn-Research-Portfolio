"""Certificate for Supplement 63, sections 63.1-63.3 (Opens 60.7(2), 61.12(3)/62.5(2), 58.7(2)/59.7(3)).

Standard library only. Run:  python3 scripts/supp63_checks.py      (about 10 seconds)
Every line is [PASS] or [FAIL]; the exit status is 1 if any check fails.

A. Open 60.7(2) is refuted: under weights meeting (C) the shifted map x -> f(x+c) has end points other than 0.
B. Open 61.12(3): under binary weights h(n) <= 5 for every n >= 2 (finite steps of the proof, and the census).
C. Open 58.7(2): the regular continued fraction of xi against the Gauss-Kuzmin law.
"""
import math, sys
from fractions import Fraction
from collections import Counter

sys.set_int_max_str_digits(0)
FAILS = []


def check(name, ok, detail=''):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f': {detail}' if detail else ''), flush=True)
    if not ok:
        FAILS.append(name)


N = 1 << 22
spf = list(range(N))
for p in range(2, int(N ** 0.5) + 1):
    if spf[p] == p:
        for q in range(p * p, N, p):
            if spf[q] == q:
                spf[q] = p


def factor(n):
    """Prime factors with multiplicity, sorted; trial division above the sieve (only small values occur there)."""
    out = []
    while n >= N:
        d = next((d for d in range(2, math.isqrt(n) + 1) if n % d == 0), n)
        out.append(d)
        n //= d
    while n > 1:
        out.append(spf[n])
        n //= spf[n]
    return sorted(out)


def f(n, W):
    """Definition 60.1 / 61.1 with integer weights W(i); a prime p is read as the digits (1, p)."""
    if n < 2:
        return 0
    a = factor(n)
    if len(a) == 1:
        a = [1, a[0]]
    k = len(a)
    return abs(sum((a[k - j] - a[j - 1]) * (W(k - j) - W(j - 1)) for j in range(1, k // 2 + 1)))


binary = lambda i: 1 << i
arith = lambda i: i          # W_i = i: first gap 1, spread m-1 <= 2^(m-1), so (C) holds
fb = lambda n: f(n, binary)

# ---------------------------------------------------------------- A. Open 60.7(2)
for name, W in (('binary', binary), ('arithmetic W_i = i', arith)):
    fx = lambda x, c: f(x + c, W)
    ok1 = all(fx(p - 1, 1) == p - 1 for p in range(3, 10000) if spf[p] == p)
    check(f'A1 {name}, c = 1: x = p - 1 is a fixed point of x -> f(x+1) for every prime 3 <= p < 10^4', ok1)
    check(f'A2 {name}, c = 4: (3, 6) is a 2-cycle of x -> f(x+4)', fx(3, 4) == 6 and fx(6, 4) == 3)
    fam = [c for c in range(4, 400, 2) if spf[3 * c - 5] == 3 * c - 5 and spf[2 * c - 3] == 2 * c - 3]
    okf = all(fx(2 * c - 5, c) == 3 * c - 6 and fx(3 * c - 6, c) == 2 * c - 5 for c in fam)
    check(f'A3 {name}, even c with 3c-5 and 2c-3 prime: (2c-5, 3c-6) is a 2-cycle of x -> f(x+c)', okf,
          f'{len(fam)} values of c below 400, prime powers among them: {[c for c in fam if len(set(factor(c))) == 1]}')


def shifted_cycles(W, c, X):
    status, found = {}, {}
    for x0 in range(X):
        path, seen, x = [], {}, x0
        while x not in status and x not in seen:
            seen[x] = len(path); path.append(x); x = f(x + c, W)
        r = status[x] if x in status else min(path[seen[x]:])
        if x not in status:
            found[r] = len(path) - seen[x]
        for v in path:
            status[v] = r
    return found


bad = [c for c in (1, 4, 8, 9, 16, 25, 27, 32, 49, 64, 81, 121, 125, 128) if len(shifted_cycles(binary, c, 20000)) < 2]
check('A4 binary weights: for each c in {1, 4, 8, 9, 16, 25, 27, 32, 49, 64, 81, 121, 125, 128} the shifted map has a cycle '
      'other than {0} among starts below 20,000', not bad, f'without one: {bad}')

# ---------------------------------------------------------------- B. Open 61.12(3)
def C(k):
    return sum((1 << (k - j)) - (1 << (j - 1)) for j in range(1, k // 2 + 1))


check('B1 C_k <= 3^(k-2) for 2 <= k <= 200 (odd composites: f(N) < N/3)', all(C(k) <= 3 ** (k - 2) for k in range(2, 201)))
U = {3: [3], 5: [5], 7: [7], 9: [3, 3], 15: [3, 5], 27: [3, 3, 3]}
Uc = [u for u in range(1, 2000, 2) if (lambda a: u < 4 * 2 ** len(a) if u > 1 else False)(factor(u))]
check('B2 the odd u > 1 with u / 2^Omega(u) < 4 are exactly 3, 5, 7, 9, 15, 27', Uc == sorted(U), f'{Uc}')
primes = [p for p in range(2, 1001) if spf[p] == p]
worst = (0, None)
for u, uf in U.items():
    for P in primes:
        if P < max(uf):
            continue
        for b in range(1, 41):
            x = (1 << b) * u * P
            if x > 1 << 14:
                r = Fraction(fb(x), x)
                if r > worst[0]:
                    worst = (r, x)
check('B3 for x = 2^b u P > 2^14 with u in U, P <= 1000 prime, b <= 40: f(x)/x < 0.6714',
      worst[0] < Fraction(6714, 10000), f'largest {float(worst[0]):.6f} at x = {worst[1]}')


def limit(u, P):  # b -> infinity: sum over the top factors t_j (P, then u's primes descending) of (t_j - 2) 2^(Omega+1-j) / (uP)
    t = [P] + sorted(U[u], reverse=True)
    om = len(U[u])
    return Fraction(sum((tj - 2) * 2 ** (om + 1 - j) for j, tj in enumerate(t, 1)), u * P)


okL = all(limit(u, P) < Fraction(2, 3) for u in U for P in primes if P >= max(U[u]))
okM = all(Fraction(fb((1 << b) * u * P), (1 << b) * u * P) <= Fraction(fb((1 << (b + 1)) * u * P), (1 << (b + 1)) * u * P)
          for u in U for P in primes[:40] if P >= max(U[u]) for b in range(len(U[u]) + 1, 40))
check('B4 the limits as b -> infinity are below 2/3, and f(x)/x increases with b once b >= Omega(u)+1', okL and okM)
check('B5 for P > 1000 the bound (2^Omega(u)/u)(1 + 7/P) <= (2/3)(1.007) < 0.6714 and 0.6714^2 < 1/2',
      Fraction(2, 3) * Fraction(1007, 1000) < Fraction(6714, 10000) and Fraction(6714, 10000) ** 2 < Fraction(1, 2))

fv = [0, 0] + [fb(n) for n in range(2, N)]
hc = Counter()
first5 = None
for n in range(2, N):
    x, r = n, 0
    while 2 * x > n:
        x = fv[x]; r += 1
    hc[r] += 1
    if r == 5 and first5 is None:
        first5 = n
hsmall = Counter()
for n in range(2, 1 << 15):
    x, r = n, 0
    while 2 * x > n:
        x = fv[x]; r += 1
    hsmall[r] += 1
check('B6 h(n) <= 4 for 2 <= n < 2^15 (exact)', max(hsmall) == 4, f'{sorted(hsmall.items())}')
check('B7 h(n) <= 5 for 2 <= n < 2^22, with 46 values of 5 above 2^15, the least 36,997 (exact)',
      max(hc) == 5 and hc[5] == 46 and first5 == 36997, f'{sorted(hc.items())}')

# ---------------------------------------------------------------- C. Open 58.7(2)
pl = [p for p in range(3, 600000) if spf[p] == p]
a = [pl[i + 1] - pl[i] - 1 for i in range(len(pl) - 1)]


def mcf(K):
    A, B, Cc, D = 1, 0, 0, 1
    for ak in a[:K]:
        A, B, Cc, D = A * ak + B, -A, Cc * ak + D, -Cc
    return A, Cc


def regcf(p, q):
    out = []
    while q:
        t = p // q; out.append(t); p, q = q, p - t * q
    return out


c1, c2 = regcf(*mcf(40000)), regcf(*mcf(41000))
L = next(i for i in range(min(len(c1), len(c2))) if c1[i] != c2[i])
q = c1[1:L - 5]
n = len(q)
check('C1 xi = 0.72954836537051... (58.4.1) from 40,000 gaps', f'{c1[0]}' == '0' and
      str(Fraction(*mcf(40000)) * 10 ** 14 // 1) == '72954836537051', f'{n:,} stable partial quotients')
cnt = Counter(q)
gk = lambda k: -math.log2(1 - 1 / (k + 1) ** 2)
chi2 = sum((cnt[k] - n * gk(k)) ** 2 / (n * gk(k)) for k in range(1, 11))
tail = n - sum(cnt[k] for k in range(1, 11)); pt = 1 - sum(gk(k) for k in range(1, 11))
chi2 += (tail - n * pt) ** 2 / (n * pt)
print(f'      shares k = 1..6: ' + ', '.join(f'{k}: {cnt[k] / n:.4f} (GK {gk(k):.4f})' for k in range(1, 7)))
odd1 = sum(1 for x in q[0::2] if x == 1) / len(q[0::2])
check('C2 the partial quotients are far from Gauss-Kuzmin: chi^2 > 10,000 on 10 degrees of freedom; '
      'more than 95% of odd-indexed quotients are 1; 2, 4 and 10 together under 4%',
      chi2 > 10000 and odd1 > 0.95 and (cnt[2] + cnt[4] + cnt[10]) / n < 0.04,
      f'chi^2 = {chi2:,.0f}; ones {cnt[1] / n:.4f} against 0.4150; odd-index ones {odd1:.4f}')

print(f"\n{'all checks hold' if not FAILS else f'{len(FAILS)} checks fail'}")
sys.exit(1 if FAILS else 0)
