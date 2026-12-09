"""Certificate for Supplement 60: base-free Kaprekar maps on prime factors, and when everything collapses to 0.

Standard library only. Every promoted claim is checked in exact integer or Fraction arithmetic. Figures that use
the Lab's double-precision zeta-zero weights are recorded, not promoted (marked [recorded]).

    python3 kaprekar_collapse.py            default checks
    FULL=1 python3 kaprekar_collapse.py     adds the recorded controls (mod 12, random weights, 1297, escapes)
    PLANT=1 | 2 | 3                         planted errors; each must make the run exit 1
        1: a prime p is read as the single digit p (the Lab's appended 1 dropped)
        2: the collapse condition uses 2^m instead of 2^(m-1)
        3: "0 is never absorbing under x -> f(x+c) for c >= 1" (the earlier report's claim)
"""
import math, os, random, sys, time
from fractions import Fraction

PLANT = int(os.environ.get('PLANT', '0'))
FULL = os.environ.get('FULL') == '1'
T0 = time.time()
FAILS = []
NCHECK = [0]


def check(name, ok, detail=''):
    NCHECK[0] += 1
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  ({detail})" if detail else ''), flush=True)
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- factorization (exact)
M = 10 ** 6
SPF = list(range(M + 1))
for i in range(2, int(M ** 0.5) + 1):
    if SPF[i] == i:
        for j in range(i * i, M + 1, i):
            if SPF[j] == j:
                SPF[j] = i
SMALL = [p for p in range(2, 1000) if SPF[p] == p]


def is_prime(n):
    if n < 2:
        return False
    if n <= M:
        return SPF[n] == n
    for p in SMALL[:13]:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):      # deterministic below 3.3e24
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    if n % 2 == 0:
        return 2
    rnd = random.Random(n)
    while True:
        y, c, m = rnd.randrange(1, n), rnd.randrange(1, n), 128
        g = r = q = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = math.gcd(q, n); k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
        if g != n:
            return g


_FC = {}


def factor(n):
    """Prime factors of n >= 2, sorted, with multiplicity."""
    if n in _FC:
        return _FC[n]
    out, m = [], n
    if m <= M:
        while m > 1:
            out.append(SPF[m]); m //= SPF[m]
    else:
        for p in SMALL:
            while m % p == 0:
                out.append(p); m //= p
        stack = [m] if m > 1 else []
        while stack:
            x = stack.pop()
            if x <= M:
                while x > 1:
                    out.append(SPF[x]); x //= SPF[x]
            elif is_prime(x):
                out.append(x)
            else:
                d = rho(x); stack += [d, x // d]
    out.sort()
    _FC[n] = out
    return out


def digits(n):
    """The Lab's digit list: the prime factors of n; a prime p is read as [1, p]."""
    a = factor(n)
    if len(a) == 1:
        return a if PLANT == 1 else [1, a[0]]
    return a


# ---------------------------------------------------------------- weights
PRIM = [1, 2, 6, 30, 210, 2310, 30030, 510510, 9699690, 223092870, 6469693230]
ZETA = [14.134725141734693, 21.022039638771555, 25.010857580145688, 30.424876125859513,
        32.935061587739189, 37.586178158825671, 40.918719012147495, 43.327073280914999,
        48.005150881167159, 49.773832477672302, 52.970321477714460, 56.446247697063394,
        59.347044002602353, 60.831778524609809, 65.112544048081606, 67.079810529494173,
        69.546401711173979, 72.067157674481907, 75.704690699083933, 77.144840068874805,
        79.337375020249367, 82.910380854086030, 84.735492980517050, 87.425274613125229,
        88.809111207634465]
ZETA_PF = [v for i, v in enumerate(ZETA) if i + 1 in (2, 3, 5, 7, 11, 13, 17, 19, 23)] + \
          [v for i, v in enumerate(ZETA) if i + 1 not in (2, 3, 5, 7, 11, 13, 17, 19, 23)]


def w_prim(i):
    return PRIM[min(i, len(PRIM) - 1)]            # the Lab clamps at the last primorial


def w_zeta(table):
    return lambda i: table[i] if i < len(table) else table[-1] + i * 2.5     # the Lab's fallback


def w_bin(i):
    return 2 ** i


def w_arith(d):
    return lambda i: i * d


def js_round(x):
    return math.floor(x + Fraction(1, 2)) if isinstance(x, Fraction) else math.floor(x + 0.5)


def finish(s):
    s = abs(s)
    return s if isinstance(s, int) else js_round(s)


def f_direct(n, W, top_heavy=True):
    """The Lab's evalStep: sorted digits, descending minus ascending, weighted by place."""
    if n < 2:
        return 0
    a = digits(n); k = len(a)
    desc, asc = sorted(a, reverse=True), sorted(a)
    big = small = 0
    for i in range(k):
        w = W(k - 1 - i) if top_heavy else W(i)
        big += desc[i] * w; small += asc[i] * w
    return finish(big - small)


def f(n, W):
    """Closed form (Theorem 60.2.1): mirror gaps times weight gaps."""
    if n < 2:
        return 0
    a = digits(n); k = len(a)
    return finish(sum((a[k - j] - a[j - 1]) * (W(k - j) - W(j - 1)) for j in range(1, k // 2 + 1)))


def prime_power(n):
    a = factor(n)
    return len(a) >= 2 and a[0] == a[-1]


def orbit(x, step, cap_steps=10 ** 5):
    """Iterate x -> step(x) to a cycle; returns (cycle tuple rotated to start at its minimum, path length)."""
    pos, path = {}, []
    while x not in pos:
        if len(path) > cap_steps:
            raise RuntimeError('no cycle within step cap')
        pos[x] = len(path); path.append(x); x = step(x)
    cyc = path[pos[x]:]
    i = cyc.index(min(cyc))
    return tuple(cyc[i:] + cyc[:i]), len(path)


# ================================================================ 60.2 closed form
print('== 60.2 closed form')
N1 = 10 ** 5
for name, W, top, lim in [('primorial', w_prim, True, N1), ('binary', w_bin, True, N1),
                          ('arithmetic d=101/100', w_arith(Fraction(101, 100)), True, N1),
                          ('Standard Zeta [recorded]', w_zeta(ZETA), False, N1),
                          ('Prime-First Zeta [recorded]', w_zeta(ZETA_PF), False, N1)]:
    bad = [n for n in range(1, lim + 1) if f(n, W) != f_direct(n, W, top)]
    check(f'closed form = Lab definition, {name}, 1 <= n <= {lim:,}', not bad, f'first mismatch {bad[:3]}' if bad else '')

check('middle factor drops out: f(7*m*17) = 5*(17-7) = 50 for every prime 7 <= m <= 17 (primorial)',
      all(f(7 * m * 17, w_prim) == 50 for m in (7, 11, 13, 17)))
check('prime and two-prime steps (primorial): f(p) = p - 1, f(pq) = q - p, for all p, pq <= 10^5',
      all(f(p, w_prim) == p - 1 for p in range(2, N1 + 1) if is_prime(p)) and
      all(f(n, w_prim) == factor(n)[1] - factor(n)[0] for n in range(6, N1 + 1)
          if len(factor(n)) == 2 and factor(n)[0] != factor(n)[1]))

# ================================================================ 60.3 zero set and 0-traps
print('== 60.3 zero set and 0-traps')
pp = {n for n in range(2, N1 + 1) if prime_power(n)}
for name, W in [('primorial', w_prim), ('binary', w_bin), ('Standard Zeta [recorded]', w_zeta(ZETA)),
                ('Prime-First Zeta [recorded]', w_zeta(ZETA_PF))]:
    z = {n for n in range(2, N1 + 1) if f(n, W) == 0}
    check(f'f(n) = 0 exactly at prime powers p^m, m >= 2 ({len(pp)} of them), 2 <= n <= 10^5, {name}', z == pp,
          f'{len(z)} zeros')
traps = {c for c in range(1, 13) if f(0 + c, w_prim) == 0}
claimed = set() if PLANT == 3 else {1, 4, 8, 9}
check('0 is a fixed point of x -> f(x + c), 1 <= c <= 12, exactly for c in {1, 4, 8, 9}', traps == claimed, f'{sorted(traps)}')

# ================================================================ 60.4 collapse
print('== 60.4 collapse')


def condition(W, top):
    if PLANT == 2:
        return W(1) - W(0) <= 1 and all(W(m - 1) - W(0) <= 2 ** m for m in range(3, top + 1))
    return W(1) - W(0) <= 1 and all(W(m - 1) - W(0) <= 2 ** (m - 1) for m in range(3, top + 1))


t = time.time()
grow_bin = [n for n in range(2, M + 1) if f(n, w_bin) >= n]
check('binary weights 1, 2, 4, ...: f(n) < n for every 2 <= n <= 10^6 (Theorem 60.4.1 proves it for all n)', not grow_bin,
      f'{time.time() - t:.0f}s')
rng = random.Random(60)
fam_ok = True
for trial in range(20):
    gaps = [Fraction(rng.randint(1, 100), 100)]            # W1 - W0 in (0, 1]
    W = [Fraction(rng.randint(0, 2000), 100)]
    W.append(W[0] + gaps[0])
    for m in range(3, 26):
        cap = W[0] + 2 ** (m - 1) if PLANT != 2 else W[0] + 2 ** m
        W.append(W[-1] + (cap - W[-1]) * Fraction(rng.randint(1, 100), 100))
    Wf = (lambda T: (lambda i: T[i] if i < len(T) else T[-1] + (i - len(T) + 1) * 0))(W)
    if condition(Wf, 25):
        if any(f(n, Wf) >= n for n in range(2, 20001)):
            fam_ok = False
check('20 random exact weight sets meeting the condition: f(n) < n for all n <= 20,000', fam_ok)
# necessity witnesses (Theorem 60.4.1, the 'only if' direction)
d = Fraction(101, 100)
p_w = next((p for p in range(2, 10 ** 4) if is_prime(p) and f(p, w_arith(d)) >= p), None)
check('necessity, first gap 101/100 > 1: the first prime that grows is p = 53 (f(53) = round(52*1.01) = 53)', p_w == 53, f'p = {p_w}')
check('necessity, primorial weights: spread 5 > 4 at three factors gives f(44) = 45; spread 29 > 8 at four gives f(24) = 29',
      f(44, w_prim) == 45 and f(24, w_prim) == 29)
grow_prim = [n for n in range(2, M + 1) if f(n, w_prim) >= n]
check('primorial weights: 216,226 numbers n <= 10^6 grow; the first are 24, 40, 44, 48',
      len(grow_prim) == 216226 and grow_prim[:4] == [24, 40, 44, 48], f'{len(grow_prim)}, {grow_prim[:4]}')


def census(step, lo, hi):
    from collections import Counter
    return Counter(orbit(n, step)[0] for n in range(lo, hi + 1))


# arithmetic weights: the threshold at gap 1, exact
for dd, expect_drain in [(Fraction(1), 19999)]:
    C = census(lambda x, W=w_arith(dd): f(x, W), 2, 20000)
    check('arithmetic weights, gap exactly 1: every n <= 20,000 reaches 0', C.get((0,), 0) == expect_drain and len(C) == 1)
C101 = census(lambda x, W=w_arith(Fraction(101, 100)): f(x, W), 2, 20000)
n_cyc = len([c for c in C101 if c != (0,)])
check('arithmetic weights, gap 101/100: cycles appear (exact count recorded below)', n_cyc > 0,
      f'{C101.get((0,), 0)} of 19,999 reach 0 ({100 * C101.get((0,), 0) / 19999:.2f}%), {n_cyc} other cycles')

# ================================================================ 60.5 the earlier report, audited
print('== 60.5 audit of the shift report')
want = {1296: 543021, 1298: 285, 1300: 2383, 1302: 857, 1304: 4669, 1308: 3107, 1309: 50, 1299: 430, 1305: 762, 1306: 651}
check('primorial first steps near 1297 (report had 1296->335, 1298->272, 1300->311, 1302->740, 1304->966, 1308->638, 1309->52)',
      all(f(n, w_prim) == v for n, v in want.items()))
zw = {1300: 235, 1302: 488, 1305: 432, 1306: 4484, 1308: 1747, 1297: 8926, 1301: 8954, 1303: 8967, 1307: 8995}
check('[recorded] Standard Zeta first steps near 1297 (report had 179, 563, 424, 4483, 1164 for the first five)',
      all(f(n, w_zeta(ZETA)) == v for n, v in zw.items()))
cyc1297, _ = orbit(1297, lambda x: f(x, w_zeta(ZETA)))
check('[recorded] Standard Zeta: 1297 lies on a 10-cycle with maximum 46,977,821',
      len(cyc1297) == 10 and 1297 in cyc1297 and max(cyc1297) == 46977821, f'{cyc1297}')
check('[recorded] Standard Zeta: (41, 275, 65, 55) and (134, 448) are cycles',
      orbit(41, lambda x: f(x, w_zeta(ZETA)))[0] == (41, 275, 65, 55) and orbit(134, lambda x: f(x, w_zeta(ZETA)))[0] == (134, 448))
basin_0 = census(lambda x: f(x, w_prim), 2, 2000)
gz = [n for n in range(2, M + 1) if f(n, w_zeta(ZETA)) >= n]
check('[recorded] Standard Zeta: 250,191 numbers n <= 10^6 grow; the first are 2, 3, 5, 6', len(gz) == 250191 and gz[:4] == [2, 3, 5, 6],
      f'{len(gz)}, {gz[:4]}')
route = {}
for c in range(13):
    cy = orbit(1297 + c, lambda x: f(x, w_zeta(ZETA)))[0]
    route[c] = 'drain' if cy == (0,) else ('1297-cycle' if 1297 in cy else f'{len(cy)}-cycle min {min(cy)} max {max(cy)}')
check('[recorded] Standard Zeta from 1297 + c: c = 0 is the 10-cycle; c = 3, 5, 10 drain; the other nine end in the 24-cycle (min 97, max 107,718)',
      route[0] == '1297-cycle' and {c for c in route if route[c] == 'drain'} == {3, 5, 10} and
      all(route[c] == '24-cycle min 97 max 107718' for c in (1, 2, 4, 6, 7, 8, 9, 11, 12)), f'{route}')
B0 = {frozenset(k): v for k, v in basin_0.items()}
check('plain primorial iteration, n = 2..2000: 1,941 reach 0, 52 end in (80, 627), 6 in one 6-cycle (1900 ... 33321)',
      B0 == {frozenset({0}): 1941, frozenset({80, 627}): 52, frozenset({1900, 3636, 3637, 20718, 20719, 33321}): 6},
      f"0: {basin_0[(0,)]}, others: {[(c if len(c) < 7 else (len(c), min(c), max(c)), v) for c, v in basin_0.items() if c != (0,)]}")
print('   iterated shift x -> f(x + c), primorial, n = 2..2000, run through 0 and 1:')
iter_rows = {}
for c in range(0, 13):
    if c in (3, 9, 11) and not FULL:
        continue
    C = census(lambda x, c=c: f(x + c, w_prim), 2, 2000)
    iter_rows[c] = {frozenset(k): v for k, v in C.items()}
    top = sorted(C.items(), key=lambda kv: -kv[1])[:3]
    z_fix = C.get((0,), 0); z_cyc = sum(v for k, v in C.items() if 0 in k and len(k) > 1)
    print(f'     +{c:2}  [0 fixed {z_fix:4} | cycle through 0 {z_cyc:4} | avoids 0 {1999 - z_fix - z_cyc:4}]  ' + '; '.join(f"{(tuple(sorted(c_)) if len(c_) <= 6 else f'{len(c_)}-cycle {min(c_)}..{max(c_):,}')}: {v}" for c_, v in top))
Z0 = frozenset({0})
check('iterated shift: 0 still traps at c = 1, 4, 8 (206, 1,859, 1,462 of 1,999 orbits)',
      iter_rows[1].get(Z0, 0) == 206 and iter_rows[4].get(Z0, 0) == 1859 and iter_rows[8].get(Z0, 0) == 1462,
      f'{iter_rows[1].get(Z0, 0)}, {iter_rows[4].get(Z0, 0)}, {iter_rows[8].get(Z0, 0)}')
check('iterated shift: at c = 2 and c = 6 almost every orbit ends in a cycle through 0: (0, 1, 2) and (0, 1, 5, 6, 10)',
      iter_rows[2].get(frozenset({0, 1, 2}), 0) == 1978 and iter_rows[6].get(frozenset({0, 1, 5, 6, 10}), 0) == 1972,
      f"{iter_rows[2].get(frozenset({0, 1, 2}), 0)}, {iter_rows[6].get(frozenset({0, 1, 5, 6, 10}), 0)}")
check('iterated shift: at c = 10 the 2-cycle (2, 5) takes 1,996 of 1,999 and 0 is never reached',
      iter_rows[10].get(frozenset({2, 5}), 0) == 1996 and not any(0 in c_ for c_ in iter_rows[10]), f"{iter_rows[10].get(frozenset({2, 5}), 0)}")

# ================================================================ FULL: recorded controls
if FULL:
    print('== FULL: recorded controls')
    check('[recorded] iterated shift at c = 9: 0 traps 989 of 1,999 orbits', iter_rows[9].get(frozenset({0}), 0) == 989, f"{iter_rows[9].get(frozenset({0}), 0)}")
    c3 = orbit(269, lambda x: f(x + 3, w_prim))[0]
    check('escapes return: under x -> f(x + 3) the orbit of 269 is a 52-cycle with maximum 654,081,136,751,462,713',
          len(c3) == 52 and max(c3) == 654081136751462713, f'{len(c3)}, {max(c3):,}')
    Z = w_zeta(ZETA)
    from collections import Counter
    basin = {0: 'drain'}; cycles = []
    for m in range(2, 20001):
        path, pos, x = [], {}, m
        while x not in basin and x not in pos:
            pos[x] = len(path); path.append(x); x = f(x, Z)
        b = basin[x] if x in basin else (cycles.append(path[pos[x]:]) or len(cycles) - 1)
        for v in path:
            basin[v] = b
    per = sorted(v for cy in cycles for v in cy if v <= 20000)
    check('[recorded] Standard Zeta: 31 periodic points <= 20,000, 1297 among them', len(per) == 31 and 1297 in per, f'{per}')
    lab = [basin[m] for m in range(2, 20001)]
    cnt = Counter(lab)
    print('     basins:', {str(k): round(100 * v / len(lab), 1) for k, v in cnt.items()})

    def cramer(labels, k):
        ms = range(2, 20001); n = len(labels)
        tab = Counter((b, m % k) for b, m in zip(labels, ms)); rows = Counter(labels); cols = Counter(m % k for m in ms)
        chi = sum((tab[(b, r)] - rows[b] * cols[r] / n) ** 2 / (rows[b] * cols[r] / n) for b in rows for r in cols)
        return math.sqrt(chi / (n * (min(len(rows), len(cols)) - 1)))
    V = {k: cramer(lab, k) for k in (6, 10, 12, 14, 16, 20, 24)}
    sh = lab[:]; random.Random(1).shuffle(sh)
    Vs = {k: cramer(sh, k) for k in (12,)}
    print('     Cramer V, basin vs m mod k:', {k: round(v, 3) for k, v in V.items()}, ' shuffled at 12:', round(Vs[12], 3))
    check('[recorded] no mod-12 routing: V(12) is below 0.05 and not above V(16), V(20) or V(24)',
          V[12] < 0.05 and V[12] <= max(V[16], V[20], V[24]))
    rngc = random.Random(2026)
    meets = []
    for i in range(10):
        Wr = sorted(rngc.uniform(ZETA[0], ZETA[-1]) for _ in range(25))
        Wl = w_zeta(Wr)
        ok = Wl(1) - Wl(0) <= 1 and all(Wl(m - 1) - Wl(0) <= 2 ** (m - 1) for m in range(3, 26))
        meets.append(ok)
    check('[recorded] of the 10 random weight sets (seed 2026), only random6 meets the condition', meets == [i == 6 for i in range(10)], f'{meets}')
    rngc = random.Random(2026)
    sets = [sorted(rngc.uniform(ZETA[0], ZETA[-1]) for _ in range(25)) for _ in range(10)]
    sets += [[g + rngc.uniform(-0.05, 0.05) for g in ZETA] for _ in range(5)]
    drains, keeps = [], []
    for Wr in sets:
        Wl = w_zeta(Wr); bs = {0: 'drain'}; cys = []
        for m in range(2, 20001):
            path, pos, x = [], {}, m
            while x not in bs and x not in pos:
                pos[x] = len(path); path.append(x); x = f(x, Wl)
            b = bs[x] if x in bs else (cys.append(path[pos[x]:]) or len(cys) - 1)
            for v in path:
                bs[v] = b
        drains.append(sum(bs[m] == 'drain' for m in range(2, 20001)) / 19999)
        keeps.append(any(1297 in cy for cy in cys))
    print('     reach 0, random sets:', [f'{100 * d:.1f}%' for d in drains[:10]], ' nudged sets:', [f'{100 * d:.1f}%' for d in drains[10:]])
    check('[recorded] random and nudged weights: reaching 0 ranges from 6.5% to 100%; random6 100%, random0 99.9%, random8 99.2%; '
          "1297's cycle survives in 0 of 10 random and 1 of 5 nudged sets",
          f'{100 * min(drains):.1f}' == '6.5' and drains[6] == 1 and f'{100 * drains[0]:.1f}' == '99.9' and f'{100 * drains[8]:.1f}' == '99.2'
          and sum(keeps[:10]) == 0 and sum(keeps[10:]) == 1, f'{[round(100 * d, 1) for d in drains]}, {keeps}')
    dens = {(lo, hi): sum(lo <= v < hi for v in per) for lo, hi in [(2, 100), (100, 1000), (1000, 10000), (10000, 20001)]}
    print('     periodic points by range:', dens)
    fw = [7, 12, 24, 31, 37, 41, 53, 71, 83, 96, 111, 120, 154, 210, 217, 240, 306, 360, 720, 1001, 1152, 1296, 1297, 2310, 5040, 5041, 7777]
    hits = [n for n in fw if n in set(per)]
    lam = sum(dens[(lo, hi)] / (hi - lo) for n in fw for (lo, hi) in dens if lo <= n < hi)
    pval = 1 - math.exp(-lam) * (1 + lam)
    check('[recorded] of 27 framework numbers, 41 and 1297 are periodic; expected about 0.55, P(at least 2) about 0.11',
          hits == [41, 1297] and abs(lam - 0.55) < 0.02 and abs(pval - 0.106) < 0.01, f'hits {hits}, expected {lam:.3f}, P {pval:.3f}')

# ================================================================
print(f'\n{NCHECK[0] - len(FAILS)} of {NCHECK[0]} checks pass ({time.time() - T0:.0f}s)' + (f'; PLANT={PLANT}' if PLANT else ''))
sys.exit(1 if FAILS else 0)
