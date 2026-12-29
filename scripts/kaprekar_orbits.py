"""Certificate for Supplements 61 and 62: the base-free Kaprekar map continued (growth set, census of orbits,
geometric weights, prime gaps, parity, descent to 2^25 and the runs at 25 digits).

Standard library only. Nothing is imported from the programs that produced the recorded numbers: factoring, the map,
the census and the run generator are written again here, and the tables are read from the supplements themselves
(docs/part-2/chapter-18.md and chapter-19.md) and from research/kaprekar/data/.

    python3 kaprekar_orbits.py             default checks: every start below 2^22, proofs' finite steps, data files
    FULL=1 python3 kaprekar_orbits.py      adds every start below 2^25, binary weights to 2^24, geometric weights to 2^22
    RUNS=1 python3 kaprekar_orbits.py      adds the 25-digit runs, replayed from their seed by the explorer's engine (Node.js)
    PLANT=1 | 2 | 3                        planted errors; each must make the run exit 1
        1: a prime p is read as the single digit p
        2: the primorial weights are capped at 23# instead of 29#
        3: the growth set is taken as f(n) > n + 1 instead of f(n) >= n

Lines marked [PASS] / [FAIL] compare a recorded statement with a recomputation. A line marked [DIFF] is a recorded
figure that does NOT reproduce: the line states the recorded and the recomputed value, the check asserts the
recomputed one, and the figure stays listed at the end until the record is corrected. [data] marks a check of the
text against a stored data file, not a recomputation. The claims no program here can check are printed at the end.
"""
import bisect, csv, json, math, multiprocessing, os, random, re, statistics, subprocess, sys, time
from array import array
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

PLANT = int(os.environ.get('PLANT', '0'))
FULL = os.environ.get('FULL') == '1'
RUNS = os.environ.get('RUNS') == '1'
CPUS = os.cpu_count() or 1
T0 = time.time()
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'research' / 'kaprekar' / 'data'
EXPLORER = ROOT / 'research' / 'kaprekar' / 'explorer'
FAILS, DIFFS = [], []
NCHECK = [0]


def check(name, ok, detail=''):
    NCHECK[0] += 1
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f'  ({detail})' if detail else ''), flush=True)
    if not ok:
        FAILS.append(name)


def differs(where, recorded, recomputed, ok):
    """A recorded figure that does not reproduce. ok asserts the recomputed value, so a later change is noticed."""
    NCHECK[0] += 1
    print(f"[{'DIFF' if ok else 'FAIL'}] {where}: recorded {recorded}; recomputed {recomputed}", flush=True)
    DIFFS.append((where, recorded, recomputed))
    if not ok:
        FAILS.append(where)


def head(s):
    print(f'== {s}  [{time.time() - T0:.0f}s]', flush=True)


# ---------------------------------------------------------------- the record's own tables
CH = {61: (ROOT / 'docs/part-2/chapter-18.md').read_text(encoding='utf-8'),
      62: (ROOT / 'docs/part-2/chapter-19.md').read_text(encoding='utf-8')}


def table(num):
    """Body rows of Table num ('61.9'), every Markdown table under the caption up to the next text line."""
    text = CH[int(num.split('.')[0])]
    text = text[text.index(f'*Table {num}.'):]
    rows, blk = [], []
    for line in text.split('\n')[1:] + ['x']:
        if line.startswith('|'):
            blk.append([c.strip().replace('$', '').replace('`', '').replace('−', '-') for c in line.strip('|').split('|')])
        else:
            rows += blk[2:] if not blk or blk[0][0] != 'b' or len(blk) != 4 else [blk[0]] + blk[2:]
            blk = []
            if line.strip():
                break
    return rows


def num(s):
    return int(re.sub(r'[^\d-]', '', s))


# ---------------------------------------------------------------- factorization (exact)
N = 1 << (25 if FULL else 22)           # every start below N is followed
N22 = 1 << 22


def sieve(n):
    """Smallest prime factor of every integer below n (0 and 1 map to themselves)."""
    root = math.isqrt(n)
    small = bytearray([1]) * (root + 1)
    primes = []
    for p in range(2, root + 1):
        if small[p]:
            primes.append(p); small[p * p::p] = bytes(len(range(p * p, root + 1, p)))
    spf = array('i', range(n))
    for p in reversed(primes):          # the smallest prime writes last
        spf[p * p::p] = array('i', [p]) * len(range(p * p, n, p))
    return spf


SPF = sieve(N)
SMALL = [p for p in range(2, 1000) if SPF[p] == p]
MR_EXACT = 3317044064679887385961981    # Miller-Rabin with the bases below is a proof of primality under this bound
PROBABLE = [0]


def is_prime(n):
    if n < N:
        return n >= 2 and SPF[n] == n
    for p in SMALL[:13]:
        if n % p == 0:
            return False
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in SMALL[:13]:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    if n >= MR_EXACT:
        PROBABLE[0] += 1
    return True


def split(n):
    """A proper divisor of a composite n without small factors: Pollard's rho, Brent's cycle, products of 128."""
    for c in range(1, 100):
        y = g = r = q = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = math.gcd(q, n); k += 128
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = math.gcd(x - ys, n)
        if g != n:
            return g
    raise RuntimeError(f'no divisor found for {n}')


def factor(n):
    """Prime factors of n >= 2, ascending, with multiplicity."""
    out = []
    if n >= N:
        for p in SMALL:
            while n % p == 0:
                out.append(p); n //= p
            if n < N:
                break
    if n < N:
        while n > 1:
            p = SPF[n]; out.append(p); n //= p
        return out
    stack = [n]
    while stack:
        x = stack.pop()
        if x < N:
            while x > 1:
                p = SPF[x]; out.append(p); x //= p
        elif is_prime(x):
            out.append(x)
        else:
            d = split(x); stack += [d, x // d]
    out.sort()
    return out


# ---------------------------------------------------------------- weights and the map
PRIM = [1]
for _p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
    PRIM.append(PRIM[-1] * _p)
if PLANT == 2:
    WP = PRIM[:10] + [PRIM[9]] * 400
else:
    WP = PRIM + [PRIM[-1]] * 400        # capped at 29#
WB = [1 << i for i in range(400)]
GAPS = {}


def gaps(k, W=None):
    """Weight gaps D_1, ..., D_[k/2] of Definition 61.1.2."""
    W = W or WP
    return [W[k - j] - W[j - 1] for j in range(1, k // 2 + 1)]


for _k in range(2, 60):
    GAPS[_k] = gaps(_k)


def f_of(a):
    """The map from the sorted factor list, capped primorial weights."""
    k = len(a)
    if k == 1:
        return 0 if PLANT == 1 else a[0] - 1
    if k == 2:
        return a[1] - a[0]
    if k == 3:
        return 5 * (a[2] - a[0])
    s, i = 0, 0
    for d in GAPS[k] if k < 60 else gaps(k):
        i += 1
        s += (a[k - i] - a[i - 1]) * d
    return s


def f(n):
    return f_of(factor(n)) if n > 1 else 0


def f_bin(n):
    if n < 2:
        return 0
    a = factor(n); k = len(a)
    if k == 1:
        return a[0] - 1
    return sum((a[k - j] - a[j - 1]) * ((1 << (k - j)) - (1 << (j - 1))) for j in range(1, k // 2 + 1))


def in_G(n, fn):
    return fn > n + 1 if PLANT == 3 else fn >= n


# geometric weights: 100-digit integers for e and pi, exact arithmetic in Z[sqrt 5] for phi
SC = 10 ** 100


def _e():
    s, t, k = 0, SC * 10 ** 10, 1
    while t:
        s += t; t //= k; k += 1
    return s // 10 ** 10


def _atan_inv(x):
    t = SC * 10 ** 10 // x; s, k, sg = t, 1, -1
    while t:
        t //= x * x; s += sg * (t // (2 * k + 1)); sg = -sg; k += 1
    return s


CONST = {'e': _e(), 'pi': (16 * _atan_inv(5) - 4 * _atan_inv(239)) // 10 ** 10}


def make_geo(name, unit):
    """Table 61.1's geometric weights: c^i, or c^i/(c-1) if unit. Floating point decides the rounding only when the
    value is under 10^12 and at least 0.01 away from a half-integer; otherwise the 100-digit value does."""
    c = CONST[name]
    W = [SC]
    for _ in range(140):
        W.append(W[-1] * c // SC)
    if unit:
        W = [w * SC // (c - SC) for w in W]
    WF = [w / SC for w in W]

    def F(n):
        if n < 2:
            return 0
        a = factor(n); k = len(a)
        if k == 1:
            a = [1, a[0]]; k = 2
        v = 0.0
        for j in range(k // 2):
            v += (a[k - 1 - j] - a[j]) * (WF[k - 1 - j] - WF[j])
        if v < 1e12 and abs(v % 1 - 0.5) > 0.01:
            return int(v + 0.5)
        V = sum((a[k - 1 - j] - a[j]) * (W[k - 1 - j] - W[j]) for j in range(k // 2))
        assert abs(V % SC - SC // 2) > 10 ** 60, 'rounding undecided'
        return (2 * V + SC) // (2 * SC)
    return F


FIB = [0, 1]
for _ in range(80):
    FIB.append(FIB[-1] + FIB[-2])
LUC = [2, 1]
for _ in range(80):
    LUC.append(LUC[-1] + LUC[-2])


def make_phi(unit):
    """Ratio phi, exact: phi^i = (L_i + F_i sqrt 5)/2, and 1/(phi - 1) = phi."""
    sh = 1 if unit else 0

    def F(n):
        if n < 2:
            return 0
        a = factor(n); k = len(a)
        if k == 1:
            a = [1, a[0]]; k = 2
        A = B = 0
        for j in range(k // 2):
            d = a[k - 1 - j] - a[j]
            A += d * (LUC[k - 1 - j + sh] - LUC[j + sh]); B += d * (FIB[k - 1 - j + sh] - FIB[j + sh])
        return (A + 1 + math.isqrt(5 * B * B)) // 2       # floor((A + B sqrt 5)/2 + 1/2), B >= 0
    return F


GEO = {'Geometric e': make_geo('e', False), 'Geometric \\pi': make_geo('pi', False),
       'Unit-gap e': make_geo('e', True), 'Unit-gap \\pi': make_geo('pi', True)}

# ---------------------------------------------------------------- following orbits
MEMBERS = {80, 627, 1900, 3637, 3636, 20719, 20718, 33321}
FNOW = [f]


def follow(x, F=f, cap=10 ** 4):
    """Values from x to 0 or once round the cycle: (path, least member of the cycle or 0)."""
    path, pos = [], {}
    while x not in pos:
        if len(path) > cap:
            raise RuntimeError('step cap')
        pos[x] = len(path); path.append(x); x = F(x)
    return path, min(path[pos[x]:])


def _pair_mask(a):
    """Bit g-1 is set when two distinct prime factors differ by g, 1 <= g <= 63."""
    ps = sorted(set(a)); m = 0
    for i, p in enumerate(ps):
        for q in ps[i + 1:]:
            if q - p > 63:
                break
            m |= 1 << (q - p - 1)
    return m


def _census(job):
    """Follow every n in [lo, hi) until the orbit is below n (or back at n: n is the least member of a cycle;
    or in a cycle lying above n, whose least member is then recorded).
    Kinds: for Computation 61.8.8, what each value >= 4096 outside the cycles is, on the way down."""
    lo, hi, kinds = job
    F = FNOW[0]; own = F is f
    img, land = array('q'), array('i')
    omega, steps = bytearray(), bytearray()
    mine, seg, twin, other = array('Q'), array('Q'), bytearray(), bytearray()
    cache, peaks, top = {}, [], 0
    for n in range(lo, hi):
        x, s, peak, m, tw, ot, anchor = n, 0, n, 0, 0, 0, 0
        while True:
            hit = cache.get(x) if x >= N22 else None
            if hit is None:
                if own:
                    a = factor(x); y = f_of(a)
                    mk = kd = 0
                    if kinds:
                        mk = _pair_mask(a)
                        if len(a) == 1:
                            kd = 1 if is_prime(x - 2) or is_prime(x + 2) else 2
                    hit = (y, mk, kd, len(a))
                else:
                    hit = (F(x), 0, 0, 0)
                if x >= N22 and len(cache) < 3000000:
                    cache[x] = hit
            y, mk, kd, k = hit
            if s == 0:
                img.append(y if y < 1 << 62 else 1 << 62); omega.append(k)
                if kinds:
                    mine.append(mk)
            if kinds and x >= 4096 and x not in MEMBERS:
                m |= mk; tw += kd == 1; ot += kd == 2
            s += 1
            if y > peak:
                peak = y
            if y <= n:
                break
            x = y
            if x == anchor:             # in a cycle that stays above n: land on its least member
                y = x
                while True:
                    x = F(x)
                    if x == anchor:
                        break
                    y = min(y, x)
                break
            if s in (32, 64, 128, 256, 512, 1024):
                anchor = x
            if s > 3000:
                raise RuntimeError(f'{n}: neither a value below the start nor a cycle in 3,000 steps')
        land.append(y); steps.append(min(s, 255))
        if kinds:
            seg.append(m); twin.append(tw); other.append(ot)
        if peak > top:
            top = peak
        if peak > n * 10 ** 9:
            peaks.append((Fraction(peak, n), n))
    peaks.sort(reverse=True)
    return img, land, omega, steps, mine, seg, twin, other, peaks[:5], top


def pool_map(fn, jobs):
    if CPUS == 1:
        return [fn(j) for j in jobs]
    with multiprocessing.get_context('fork').Pool(CPUS) as p:
        return p.map(fn, jobs, chunksize=1)


def run_census(F, lo, hi, kinds=False, size=1 << 16):
    FNOW[0] = F
    parts = pool_map(_census, [(max(a, 2), min(a + size, hi), kinds) for a in range(lo, hi, size)])
    out = [array('q'), array('i'), bytearray(), bytearray(), array('Q'), array('Q'), bytearray(), bytearray()]
    if lo < 2:
        out[0].extend([0, 0]); out[1].extend([0, 0]); out[2].extend(b'\0\0'); out[3].extend(b'\0\1')
        if kinds:
            out[4].extend([0, 0]); out[5].extend([0, 0]); out[6].extend(b'\0\0'); out[7].extend(b'\0\0')
    peaks, top = [], 0
    for p in parts:
        for o, q in zip(out, p):
            o.extend(q)
        peaks += p[8]; top = max(top, p[9])
    peaks.sort(reverse=True)
    FNOW[0] = f
    return out, peaks[:5], top


def fates(land):
    """Id of the ending of every start (1 for 0, then 2, 3, ... for the other cycles) and the cycles' least members."""
    fate, cyc = bytearray(len(land)), {}
    fate[0] = fate[1] = 1
    for n in range(2, len(land)):
        y = land[n]
        fate[n] = fate[y] if y < n else cyc.setdefault(y, len(cyc) + 2)
    return fate, list(cyc)


def pct(a, b, d=3):
    return f'{100 * a / b:.{d}f}%'


def block(b):
    return 1 << b, 1 << (b + 1)


# ---------------------------------------------------------------- the explorer's starts (mulberry32)
def mulberry(seed):
    a = seed & 0xFFFFFFFF
    while True:
        a = (a + 0x6D2B79F5) & 0xFFFFFFFF
        t = (a ^ a >> 15) * (1 | a) & 0xFFFFFFFF
        t = (t + ((t ^ t >> 7) * (61 | t) & 0xFFFFFFFF)) & 0xFFFFFFFF ^ t
        yield (t ^ t >> 14) / 4294967296


def explorer_starts(e, count, seed=1209):
    g = mulberry(seed)
    return [10 ** e + int(''.join(str(int(next(g) * 10)) for _ in range(e))) for _ in range(count)]


def orbit_row(n):
    """(first step below the start or None, least member of the ending, growth steps, a value reaches the start again)."""
    path, end = follow(n)
    vals = path + [f(path[-1])]
    drop = next((i for i in range(1, len(vals)) if vals[i] < n), None)
    live = [x for x in path if x > 0]
    return drop, end, sum(vals[i + 1] >= vals[i] for i in range(len(live))), any(v >= n for v in vals[1:]), len(live)


def bin_row(n):
    """(steps to 0, halving steps) under binary weights."""
    s, h, x = 0, 0, n
    while x:
        x = f_bin(x); s += 1
        if not h and 2 * x <= n:
            h = s
    return s, h


def step_row(x):
    a = factor(x); y = f_of(a); k = max(len(a), 2)
    return math.log(a[-1]) / math.log(x), (math.log(y) / math.log(x) if y > 1 else None), math.log(WP[k - 1] - 1 or 1) / math.log(x), y >= x


def orbit_pairs(n):
    """(x, f(x)) along the whole orbit; it can climb back above 10^6 after falling below."""
    path, _ = follow(n)
    return [(x, f(x)) for x in path if x]


def tail_from_million(x):
    out = []
    while x >= 10 ** 6:
        y = f(x); out.append((x, y)); x = y
    return out


# ================================================================ 61.1
def s61_1():
    head('61.1 anchors')
    check('anchors: f(1296) = 543,021, f(44) = 45, f(24) = 29, f(80) = 627, f(627) = 80',
          [f(n) for n in (1296, 44, 24, 80, 627)] == [543021, 45, 29, 627, 80])
    c = Counter(FATE[2:2001])
    check('2 <= n <= 2,000: 1,941 reach 0, 52 end in Z(80), 6 in Z(1900)', (c[1], c[2], c[3]) == (1941, 52, 6), f'{dict(c)}')
    check('Table 61.1: capped primorial weights 1, 2, 6, ..., 29#', WP[:11] == [1, 2, 6, 30, 210, 2310, 30030, 510510, 9699690, 223092870, 6469693230]
          and set(WP[10:60]) == {6469693230})


# ================================================================ 61.2
CSTAR = 64463596641


def s61_2():
    head('61.2 the growth set')
    bad = lem = slope = 0
    for n in range(2, 1 << 18):
        a = factor(n); k = len(a)
        if k < 2:
            lem += in_G(n, f(n)); continue
        D = GAPS[k]; P = a[-1]; m = n // P; fn = IMG[n]
        R = sum((a[k - j] - a[j - 1]) * D[j - 1] for j in range(2, k // 2 + 1)) - a[0] * D[0]
        bad += fn - n != P * (D[0] - m) + R
        g = in_G(n, fn)
        lem += g and m >= sum(D)
        if m < D[0]:
            slope += g != (P * (D[0] - m) >= -R)
        elif m > D[0]:
            slope += g != (P * (m - D[0]) <= R)
        else:
            slope += g != (R >= 0)
    check('61.2.1 cofactor identity f(n) - n = P(D_1 - m) + R(m), n < 2^18', bad == 0, f'{bad} failures')
    check('61.2.2 slope criterion decides membership in G, n < 2^18', slope == 0, f'{slope} failures')
    check('61.2.3 every n in G has cofactor m < C_k, and no prime is in G, n < 2^18', lem == 0, f'{lem} failures')

    ok = True
    for row in table('61.2'):
        k = num(row[0]); D1 = GAPS[k][0]; a = factor(D1)
        ok &= num(row[1]) == D1 and [int(t) for t in re.findall(r'\d+', row[2])] == a and int(row[3]) == len(a)
    check('61.2.4 Table 61.2: the outer gaps factor as listed', ok)
    check('61.2.4 for 3 <= k <= 36 the outer gap does not have k - 1 prime factors', all(len(factor(GAPS[k][0])) != k - 1 for k in range(3, 37)))

    def cofactors(k, lo, hi):
        return [m for m in range(lo, hi) if len(factor(m)) == k - 1]
    cof = {k: cofactors(k, 2, GAPS[k][0]) for k in (3, 4, 5)}
    t3 = table('61.3')
    check('Table 61.3: D_1, C_k and the cofactors below the outer gap (1, 6 and 26 values)',
          all(int(r[1]) == GAPS[int(r[0])][0] and int(r[2]) == sum(GAPS[int(r[0])]) and
              [int(t) for t in re.findall(r'\d+', r[3].split('(')[0])] == cof[int(r[0])] for r in t3) and [len(cof[k]) for k in (3, 4, 5)] == [1, 6, 26])
    t4 = [(k, m) for k in (3, 4, 5) for m in cofactors(k, GAPS[k][0] + 1, sum(GAPS[k]))]
    ok = [(int(r[0]), int(r[1])) for r in table('61.4')] == t4
    for r in table('61.4'):
        k, m = int(r[0]), int(r[1]); R, D1 = rem(k, m)
        ok &= num(r[3]) == R and int(r[5]) == factor(m)[-1] and (r[4] == 'negative' if R < 0 else abs(float(r[4]) - R / (m - D1)) < 0.051) and R < (m - D1) * factor(m)[-1]
    check('Table 61.4: the cofactors between the outer gap and C_k; none admits a prime', ok, f'{len(t4)} cofactors')
    bad = 0
    for n in range(2, N22):
        k = OMEGA[n]
        if 3 <= k <= 5:
            a = factor(n); P = a[-1]; m = n // P; R, D1 = rem(k, m)
            bad += in_G(n, IMG[n]) != (m < D1 and P * (D1 - m) >= -R)
            if k == 3:
                bad += in_G(n, IMG[n]) != (m == 4 and P >= 11)
    check('61.2.5 the growth set at 3, 4 and 5 factors is as described, n < 2^22', bad == 0, f'{bad} failures')

    E, rows6 = {}, []
    for k in (6, 7, 8):
        D1, C = GAPS[k][0], sum(GAPS[k]); cnt = cofs = big = below = 0
        for m in range(D1 + 1, C):
            a = factor(m)
            if len(a) != k - 1:
                continue
            R, _ = rem(k, m); hi = R // (m - D1)
            if hi < a[-1]:
                continue
            assert hi < PRIMES[-1]
            i, j = bisect.bisect_left(PRIMES, a[-1]), bisect.bisect_right(PRIMES, hi)
            if j > i:
                cofs += 1; cnt += j - i; big = max(big, m * PRIMES[j - 1])
                below += bisect.bisect_left(PRIMES, -(-(1 << 24) // m)) - i if m * PRIMES[j - 1] >= 1 << 24 and m * PRIMES[i] < 1 << 24 else (j - i) * (m * PRIMES[j - 1] < 1 << 24)
                if k == 6:
                    rows6.append((m, a, R, PRIMES[i], PRIMES[j - 1], j - i, m * PRIMES[j - 1]))
        E[k] = (D1, C, cofs, cnt, big, below)
    t5 = table('61.5')
    ok = all(tuple(num(c) for c in r[1:6]) == E[int(r[0])][:5] for r in t5[:2]) and tuple(num(c) for c in t5[2][1:5]) == E[8][:4]
    check('61.2.7 Table 61.5: |E_6| = 247, |E_7| = 13,449, |E_8| = 795,783 with their cofactors and largest elements', ok and f'{E[8][4]:.1e}' == '9.5e+11', f'{E}')
    check('61.2.7 elements below 2^24: 247 and 1,874', (E[6][5], E[7][5]) == (247, 1874), f'{E[6][5]}, {E[7][5]}')
    want = [(num(r[0]), [int(t) for t in re.findall(r'\d+', r[1])], num(r[2]), *[int(t) for t in re.findall(r'\d+', r[3])], int(r[4]), num(r[5])) for r in table('61.6')[:-1]]
    check('Table 61.6: E_6 row by row; D^(6) = (2309, 208, 24)', want == rows6 and GAPS[6] == [2309, 208, 24])
    M = 1 << 24 if FULL else N22
    got = Counter(OMEGA[n] for n in range(2, M) if 6 <= OMEGA[n] <= 7 and in_G(n, IMG[n]) and n // factor(n)[-1] > GAPS[OMEGA[n]][0])
    if FULL:
        check('61.2.7 the counts below 2^24 agree with direct iteration (61.3)', (got[6], got[7]) == (247, 1874), f'{dict(got)}')
    else:
        check('61.2.7 direct iteration below 2^22 finds the 247 elements of E_6', got[6] == 247, f'{dict(got)}')

    C = {k: sum(gaps(k)) for k in range(2, 60)}
    check('61.2.8 C* = 10 W_10 - (W_0 + ... + W_9) = 64,463,596,641 = C_k for 20 <= k < 60, and C_k < C* below 20',
          10 * WP[10] - sum(WP[:10]) == CSTAR and all(C[k] == CSTAR for k in range(20, 60)) and all(C[k] < CSTAR for k in range(2, 20)))
    H = math.log(CSTAR - 1) + 0.5772156649015329 + 0.5 / (CSTAR - 1)
    check('61.2.8 H = sum of 1/m over m < C* = 25.47', f'{H:.2f}' == '25.47', f'{H:.4f}')
    check('61.2.8 the count bound: at most sum over m of pi(x/m) members of G up to x, at x = 2^16 and 2^20',
          all(sum(in_G(n, IMG[n]) for n in range(2, x)) <= sum(bisect.bisect_right(PRIMES, x // m) for m in range(1, x)) for x in (1 << 16, 1 << 20)))
    check('61.2.9 2^35 = 34,359,738,368 < C* < 2^36 = 68,719,476,736', 2 ** 35 == 34359738368 < CSTAR < 2 ** 36 == 68719476736)
    check('61.2.10 both nonzero cycles meet G', all(any(in_G(v, f(v)) for v in follow(z)[0]) for z in (80, 1900)))


def rem(k, m):
    """R(m) of Theorem 61.2.1 and D_1. The largest prime P is above all factors of m and does not enter."""
    a = factor(m) + [0]; D = GAPS[k]
    return sum((a[k - j] - a[j - 1]) * D[j - 1] for j in range(2, k // 2 + 1)) - a[0] * D[0], D[0]


# ================================================================ 61.3
def s61_3():
    head('61.3 census of orbits')
    top = 24 if FULL else 22
    M = 1 << top
    c = Counter(FATE[2:M]); surv = M - 2 - c[1]
    check(f'61.3.1 below 2^{top} the only nonzero cycles are Z(80) and Z(1900)', CYC == [80, 1900], f'{CYC}')
    check('61.3.1 Z(80) = (80, 627), Z(1900) = (1900, 3637, 3636, 20719, 20718, 33321)',
          follow(80)[0] == [80, 627] and follow(1900)[0] == [1900, 3637, 3636, 20719, 20718, 33321])
    c22 = Counter(FATE[2:N22]); s22 = N22 - 2 - c22[1]
    check('61.3.2 to 2^22: 3.205% survive, split 73.05% / 26.95%', (pct(s22, N22 - 2), pct(c22[2], s22, 2), pct(c22[3], s22, 2)) == ('3.205%', '73.05%', '26.95%'))
    rate = {b: pct(sum(x > 1 for x in FATE[1 << b:2 << b]), 1 << b, 2) for b in range(10, top)}
    rows = {int(r['block']): r for r in csv.DictReader(open(DATA / 'kaprekar_dyadic_blocks.csv', newline=''))}
    bl = [b for b in rows if b < top]
    sh = {b: sum(x > 1 for x in FATE[1 << b:2 << b]) / (1 << b) for b in bl}
    gr = {b: sum(in_G(n, IMG[n]) for n in range(1 << b, 2 << b)) / (1 << b) for b in bl}
    bad = [b for b in bl if abs(100 * sh[b] - float(rows[b]['survive_pct'])) > 1e-9 or abs(100 * gr[b] - float(rows[b]['growth_pct'])) > 1e-9 or int(rows[b]['start']) != 1 << b]
    check(f'kaprekar_dyadic_blocks.csv: survival and growth share of blocks 1 to {top - 1}, to the last digit', not bad and sorted(rows) == list(range(1, 24)), f'{bad}' if bad else '')
    g = {b: float(r['growth_pct']) for b, r in rows.items()}; sv = {b: float(r['survive_pct']) for b, r in rows.items()}
    src = '' if FULL else '[data] '
    check(src + '61.3.2 blocks 20 to 23 survive at 3.20%, 3.21%, 3.23%, 3.19%', [f'{sv[b]:.2f}' for b in range(20, 24)] == ['3.20', '3.21', '3.23', '3.19'])
    check(src + '61.3.4 the share in G peaks at b = 10 (27.9%) and is 18.1% in block 23', max(g, key=g.get) == 10 and f'{g[10]:.1f}, {g[23]:.1f}' == '27.9, 18.1')

    def ls(lo):
        xs = list(range(lo, 24)); mx = statistics.mean(xs); my = statistics.mean(g[b] for b in xs)
        return sum((b - mx) * (g[b] - my) for b in xs) / sum((b - mx) ** 2 for b in xs)
    check(src + '61.3.4 least-squares slope of the share: -0.7545 over 10 <= b <= 23, -0.727 over 16 <= b <= 23', (f'{ls(10):.4f}', f'{ls(16):.3f}') == ('-0.7545', '-0.727'), f'{ls(10):.4f}, {ls(16):.3f}')
    check(src + '61.12(2) blocks 12 to 21 lie in [3.094%, 3.247%]', (f'{min(sv[b] for b in range(12, 22)):.3f}', f'{max(sv[b] for b in range(12, 22)):.3f}') == ('3.094', '3.247'))

    def om(b):
        tot, ing = Counter(OMEGA[1 << b:2 << b]), Counter(OMEGA[n] for n in range(1 << b, 2 << b) if in_G(n, IMG[n]))
        return tot, ing
    t8 = {int(r[0]): r[1:] for r in table('61.8')}
    tot, ing = om(12)
    check('61.3.4 block 12: 62.7% have three or more factors; Table 61.8, first column at 3, 5 and 6 factors', pct(sum(v for k, v in tot.items() if k > 2), 1 << 12, 1) == '62.7%' and all(pct(ing[k], tot[k], 1) == t8[k][0] for k in (3, 5, 6)))
    differs('Table 61.8, 4 factors, block 12 (last digit)', t8[4][0], f'{ing[4]} of {tot[4]} = {pct(ing[4], tot[4])}', (ing[4], tot[4]) == (255, 736))
    if not FULL:
        return
    check('61.3.1 the largest value visited below 2^24 is about 4.6e20', f'{TOP24:.1e}' == '4.6e+20', f'{TOP24:,}')
    check('61.3.2 to 2^24: 3.2033% survive; 73.13% of them in Z(80), 26.87% in Z(1900)',
          (pct(surv, M - 2, 4), pct(c[2], surv, 2), pct(c[3], surv, 2)) == ('3.2033%', '73.13%', '26.87%'), f'{pct(surv, M - 2, 4)}, {pct(c[2], surv, 2)}')
    lw = math.fsum(1 / n for n in range(2, M) if FATE[n] > 1) / math.fsum(1 / n for n in range(2, M))
    check('61.3.2, 61.11.2 survival weighted by 1/n is 2.35%', f'{100 * lw:.2f}' == '2.35', f'{100 * lw:.4f}%')
    tot, ing = om(23)
    check('61.3.4 block 23: 75.7% have three or more factors; Table 61.8, second column at 4, 5 and 6 factors', pct(sum(v for k, v in tot.items() if k > 2), 1 << 23, 1) == '75.7%' and all(pct(ing[k], tot[k], 1) == t8[k][1] for k in (4, 5, 6)))
    differs('Table 61.8, 3 factors, block 23 (last digit)', t8[3][1], f'{ing[3]:,} of {tot[3]:,} = {pct(ing[3], tot[3])}', pct(ing[3], tot[3], 1) == '6.9%')
    odd = sum(in_G(n, IMG[n]) for n in range(3, M, 2))
    check('61.3.4 2.2% of odd n < 2^24 are in G', pct(odd, M // 2, 1) == '2.2%', pct(odd, M // 2))
    tot, s = Counter(OMEGA[2:M]), Counter(OMEGA[n] for n in range(2, M) if FATE[n] > 1)
    r = [100 * s[k] / tot[k] for k in range(1, 14)]
    check('Table 61.7: survival for 1 to 13 prime factors runs from 3.16% to 3.28%', (f'{min(r):.2f}', f'{max(r):.2f}') == ('3.16', '3.28'), ', '.join(f'{x:.3f}' for x in r))
    so = sum(x > 1 for x in FATE[3:M:2])
    check('Table 61.7: odd 3.18%, even 3.22%', (pct(so, M // 2, 2), pct(surv - so, M // 2, 2)) == ('3.18%', '3.22%'))
    check('Table 61.7: 6.41% of survivors and 6.42% of starts are prime', (pct(s[1], surv, 2), pct(tot[1], M - 2, 2)) == ('6.41%', '6.42%'), f'{pct(s[1], surv)}, {pct(tot[1], M - 2)}')
    out = []
    for b in (16, 20, 23):
        a = [0, 0, 0, 0]
        for n in range(1 << b, 2 << b):
            i = 0 if in_G(n, IMG[n]) else 2
            a[i] += 1; a[i + 1] += FATE[n] > 1
        out.append((pct(a[1], a[0], 2), pct(a[3], a[2], 2)))
    check('Table 61.7: start in G 3.20%, 3.24%, 3.21%; not in G 3.16%, 3.19%, 3.19% (blocks 16, 20, 23)', out == [('3.20%', '3.16%'), ('3.24%', '3.19%'), ('3.21%', '3.19%')], f'{out}')


# ================================================================ 61.4
def _bin(job):
    return array('i', [f_bin(n) for n in range(*job)])


def s61_4():
    head('61.4 binary weights')
    top = 24 if FULL else 22
    M = 1 << top
    img = array('i')
    for p in pool_map(_bin, [(a, a + (1 << 17)) for a in range(0, M, 1 << 17)]):
        img.extend(p)
    s, h = bytearray(M), bytearray(M)
    s[1] = 1; refuted, first = 0, None
    for n in range(2, M):
        x = img[n]; s[n] = s[x] + 1; r = 1
        while 2 * x > n:
            x = img[x]; r += 1
        h[n] = r
        if r > 2:
            refuted += 1; first = first or n
    rows = {int(r['block']): r for r in csv.DictReader(open(DATA / 'kaprekar_dyadic_blocks.csv', newline=''))}
    bad, mean = [], {}
    for b in range(1, top):
        S, Hb = s[1 << b:2 << b], h[1 << b:2 << b]; r = rows[b]; mx = max(S)
        mean[b] = sum(S) / len(S)
        if (mx, (1 << b) + S.index(mx), max(Hb)) != (int(r['binary_max_steps']), int(r['binary_argmax']), int(r['halve_max'])) or abs(100 * sum(x > 2 for x in Hb) / len(Hb) - float(r['halve_3plus_pct'])) > 1e-9:
            bad.append(b)
    check(f'kaprekar_dyadic_blocks.csv: binary columns, blocks 1 to {top - 1}', not bad, f'{bad}' if bad else '')
    check(f'60.4.1 again: f(n) < n for 2 <= n < 2^{top}', all(img[n] < n for n in range(2, M)))
    ex = max((s[n] - math.log2(n), n) for n in range(2, M))
    check(f'61.4.1 s(n) <= log2(n) + 1.68 below 2^{top}, the largest excess at n = 641 (s = 11)', ex[1] == 641 and s[641] == 11 and f'{ex[0]:.2f}' == '1.68', f'{ex}')
    mxs = {b: int(rows[b]['binary_max_steps']) for b in rows}
    src = '' if FULL else '[data] '
    check(src + '61.4.1 the largest s in each block is at most b + 2, with equality for 8 <= b <= 13 and not above; overall 22 at n = 13,707,758',
          all(v <= b + 2 for b, v in mxs.items()) and [b for b, v in mxs.items() if v == b + 2 and b >= 8] == list(range(8, 14)) and max((v, int(rows[b]['binary_argmax'])) for b, v in mxs.items()) == (22, 13707758),
          f'equality at b = {[b for b, v in mxs.items() if v == b + 2]}')
    check('61.4.1 block means 5.11 (b = 8), 7.59 (b = 16)', (f'{mean[8]:.2f}', f'{mean[16]:.2f}') == ('5.11', '7.59'))
    check(src + '61.4.2 h(n) <= 5 in blocks 15 to 23; 0.65% of block 23 has h >= 3', all(int(rows[b]['halve_max']) <= 5 for b in range(15, 24)) and f"{float(rows[23]['halve_3plus_pct']):.2f}" == '0.65')
    check('61.4.3 2 f(f(n)) <= n fails first at 29 -> 28 -> 15', first == 29 and (img[29], img[28]) == (28, 15), f'{refuted:,} failures below 2^{top}')
    if FULL:
        check('61.4.1 block mean 8.72 (b = 23)', f'{mean[23]:.2f}' == '8.72', f'{mean[23]:.4f}')
        check('61.4.3 it fails for 123,083 values below 2^24', refuted == 123083, f'{refuted:,}')


# ================================================================ 61.5
def s61_5():
    head('61.5 basins')
    cells = [r for r in table('61.9')]
    ok = True
    for i in (0, 3):
        for b, n_, r in zip(cells[i][1:], cells[i + 1][1:], cells[i + 2][1:]):
            b = int(b); s = sum(x > 1 for x in FATE[1 << b:2 << b])
            ok &= (s, pct(s, 1 << b)) == (num(n_), r)
    check('Table 61.9: survivors in blocks 6 to 21', ok and len(cells) == 6)
    want = [int(t) for t in re.search(r'30 smallest survivors are ([\d, ]+)\.', CH[61]).group(1).split(',')]
    got = [n for n in range(2, 5000) if FATE[n] > 1][:30]
    check('the 30 smallest survivors', want == got)
    check('61.5.1 f = 5(a_3 - a_1) at three factors and 209(a_5 - a_1) + 28(a_4 - a_2) at five, n < 2^20',
          GAPS[3] == [5] and GAPS[5] == [209, 28] and all(IMG[n] == (5 * (a[2] - a[0]) if len(a) == 3 else 209 * (a[4] - a[0]) + 28 * (a[3] - a[1]))
                                                         for n in range(8, 1 << 20) if OMEGA[n] in (3, 5) for a in [factor(n)]))
    check('61.5.2 the eight identities', (80, 1900, 270, 285, 590, 760, 627, 3637) == (5 * 16, 5 * 380, 5 * 54, 5 * 57, 5 * 118, 5 * 152, 209 * 3 + 28 * 0, 209 * 17 + 28 * 3))
    info = {}

    def trace(x):
        path = []
        while x not in info:
            y = f(x) if x >= N22 else IMG[x]
            if y in MEMBERS:
                info[x] = (y, x, 1); break
            path.append(x); x = y
        e, l, d = info[x]
        for x in reversed(path):
            d += 1; info[x] = (e, l, d)
    starts = [n for n in range(2, N22) if FATE[n] > 1 and n not in MEMBERS]
    for n in starts:
        trace(n)
    ent, last, st = Counter(info[n][0] for n in starts), Counter(info[n][1] for n in starts), [info[n][2] for n in starts]
    T = len(starts)
    check('61.5.3 134,403 survivors below 2^22 are not cycle members', T == 134403, f'{T:,}')
    want = {80: '50.02', 627: '23.03', 1900: '15.89', 3637: '10.42', 3636: '0.34', 20719: '0.14', 33321: '0.11', 20718: '0.04'}
    check('61.5.3 first cycle member reached', all(pct(ent[v], T, 2) == w + '%' for v, w in want.items()), f'{ {v: pct(ent[v], T, 2) for v in want} }')
    check('61.5.3 steps to the cycle: median 7, mean 8.27, maximum 43', (statistics.median(st), f'{statistics.mean(st):.2f}', max(st)) == (7, '8.27', 43), f'{statistics.median(st)}, {statistics.mean(st):.3f}, {max(st)}')
    top = last.most_common(16)
    check('61.5.3 645 distinct last values; the ten most frequent take 88.2%', len(last) == 645 and pct(sum(c for _, c in top[:10]), T, 1) == '88.2%', f'{len(last)}, {pct(sum(c for _, c in top[:10]), T)}')
    t10 = table('61.10')
    check('Table 61.10: the sixteen most frequent last values', [(int(r[0]), int(r[2]), r[3]) for r in t10] == [(v, f(v), pct(c, T, 2)) for v, c in top] and
          all([int(t) for t in re.findall(r'\d+', r[1].split('(')[0])] == factor(int(r[0])) for r in t10))
    t11, ok = table('61.11'), True
    forms = [lambda a: len(a) == 3 and a[2] - a[0] == 16, lambda a: len(a) == 5 and a[0] == 2 and a[4] == 5 and a[3] == a[1],
             lambda a: len(a) == 3 and a[2] - a[0] == 380, lambda a: len(a) == 5 and a[0] == 2 and a[4] == 19 and a[3] - a[1] == 3, lambda a: len(a) == 1]
    for r, fm in zip(t11, forms):
        vs = [int(t) for t in r[2].split(',')]
        ok &= vs == [v for v, _ in top if fm(factor(v))] and all(f(v) == int(r[1]) for v in vs)
        ok &= fm is forms[0] or pct(sum(last[v] for v in vs), T, 2) == r[3]
    check('Table 61.11: the five forms, their values, and the shares of the last four', ok and len(t11) == 6)
    s7 = sum(last[int(t)] for t in t11[0][2].split(','))
    differs('Table 61.11, first form (the record adds the rounded shares of Table 61.10)', t11[0][3], f'{s7:,} of {T:,} = {pct(s7, T)}', pct(s7, T) == '47.478%')
    s16 = sum(c for _, c in top)
    differs('Table 61.11, total (the record adds the rounded rows)', t11[-1][3], f'{s16:,} of {T:,} = {pct(s16, T)}', s16 == 127293)
    check('61.5.3 the members 627 and 33321 are of the first and third forms', factor(627) == [3, 11, 19] and factor(33321) == [3, 29, 383])
    d = array('i', bytes(4 << 21))
    for n in range(2, N22):
        if IMG[n] < 1 << 21:
            d[IMG[n]] += 1
    bad = []
    for r in table('61.12'):
        b = int(r[0]); s = [d[v] for v in range(1 << b, 2 << b) if FATE[v] > 1]; o = [d[v] for v in range(1 << b, 2 << b) if FATE[v] == 1]
        g = (pct(len(s), 1 << b), pct(sum(s), sum(s) + sum(o)), f'{sum(s) / len(s):.3f} / {sum(o) / len(o):.3f}')
        if g != tuple(r[1:]):
            bad.append((b, g))
    check('Table 61.12: images landing in the basins', not bad, f'{bad}' if bad else '')
    lo, bad = 1 << 20, []
    base = pct(sum(x > 1 for x in FATE[lo:N22]), N22 - lo)
    for q, w in {2: '3.244 / 3.164', 3: '3.171 / 3.220', 4: '3.196 / 3.207', 5: '3.240 / 3.195', 7: '3.220 / 3.201', 29: '3.178 / 3.205', 209: '3.315 / 3.203'}.items():
        z = FATE[lo + -lo % q:N22:q]; sz = sum(x > 1 for x in z); al = sum(x > 1 for x in FATE[lo:N22])
        g = f'{100 * sz / len(z):.3f} / {100 * (al - sz) / (N22 - lo - len(z)):.3f}'
        if g != w:
            bad.append((q, g))
    check('61.5.5 survival 3.204% on [2^20, 2^22), and by residue class mod 2, 3, 4, 5, 7, 29, 209', base == '3.204%' and not bad, f'{bad}' if bad else '')


# ================================================================ 61.6
SYS6 = [('Capped primorial', 'primorial (held)', f), ('Unit-gap \\pi', 'pi^i/(pi-1)', GEO['Unit-gap \\pi']), ('Unit-gap e', 'e^i/(e-1)', GEO['Unit-gap e']),
        ('Geometric e', 'e^i', GEO['Geometric e']), ('Geometric \\pi', 'pi^i', GEO['Geometric \\pi'])]


def _coarse(v):
    return -1 if v < 0 else v.bit_length()                 # {0}, {1}, [2, 4), ..., [2048, 4096); -1: never below 4,096


def _fine(v):
    return -1 if v < 0 else v // 64


def tv(A, B, na, nb):
    return sum(abs(A[k] / na - B[k] / nb) for k in A.keys() | B.keys()) / 2


def _entry(job):
    i, b, sample = job
    F = SYS6[i][2]; ent, end = {}, {}
    out = []
    for n in sample:
        path, x = [], n
        while x >= 4096 and x not in ent:
            if x in path:
                ent[x] = -1; break
            path.append(x); x = F(x)
        e = ent[x] if x >= 4096 else x
        for y in path:
            ent[y] = e
        out.append(e)
    return out


def _null(job):
    A, B, bins, seed, rounds = job
    pool = [bins(v) for v in A + B]; r = random.Random(seed); tot = Counter(pool); na, out = len(A), []
    for _ in range(rounds):
        c = Counter(r.sample(pool, na)); out.append(tv(c, Counter({k: tot[k] - c[k] for k in tot}), na, len(B)))
    return out


def s61_6():
    head('61.6 entry values below 4,096 (the samples are redrawn from seed 20261208)')
    J = json.loads((DATA / 'funnel_by_constant.json').read_text())
    rng = random.Random(20261208)
    smp = {b: rng.sample(range(1 << b, 2 << b), min(60000, 1 << b)) for b in (14, 17, 20, 23)}
    jobs = [(i, b, smp[b]) for i in range(5) for b in smp]
    E = {(j[0], j[1]): e for j, e in zip(jobs, pool_map(_entry, jobs))}
    t13, t14, t15 = ({r[0]: r[1:] for r in table(t)} for t in ('61.13', '61.14', '61.15'))
    bad13, badtv, bad15, badj, gapmax, nulls = [], [], [], [], [0, 0], []
    for i, (name, key, F) in enumerate(SYS6):
        j = J[key]; small = {v: follow(v, F)[1] > 0 for v in range(4096)}
        alive = {b: sum(e < 0 or small[e] for e in E[i, b]) for b in smp}
        got = [pct(alive[b], len(smp[b])) for b in smp]
        if got != t13[name] or [f"{j['survive_by_block'][str(b)]:.3f}%" for b in smp] != got:
            bad13.append((name, got))
        vals = {}
        for kind, bins in (('coarse', _coarse), ('fine', _fine)):
            C = {b: Counter(map(bins, E[i, b])) for b in smp}
            for a, b in ((17, 20), (20, 23)):
                vals[kind, a] = tv(C[a], C[b], len(smp[a]), len(smp[b]))
                nulls.append((name, kind, a, vals[kind, a], (E[i, a], E[i, b], bins, 1, 300)))
        cells = t14[name]
        for c, (kind, a, jk) in zip(cells, (('coarse', 17, 'coarse_17v20'), ('coarse', 20, 'coarse_20v23'), ('fine', 17, 'fine_17v20'), ('fine', 20, 'fine_20v23'))):
            p = [x.strip() for x in c.split(';')]
            if abs(vals[kind, a] - float(p[0])) > 0.00005 + 1e-12:       # 0.01755 exactly occurs, recorded as 0.0176
                badtv.append((name, kind, a, p[0], f'{vals[kind, a]:.4f}'))
            q = j[jk]; pv = float(re.search(r'[\d.]+$', p[3]).group())
            if [f'{x:.4f}' for x in q[:3]] != p[:3] or (q[3] != pv if '=' in p[3] else not (q[3] == 0 and pv == 0.004)):
                badj.append((name, jk))
        pool = E[i, 20] + E[i, 23]; act = 100 * (alive[20] + alive[23]) / len(pool); dens = 100 * sum(small[v] for v in range(2, 4096)) / 4094
        typ = {}
        for kind, bins in (('coarse', _coarse), ('fine', _fine)):
            sh = defaultdict(lambda: [0, 0])
            for v in range(4096):
                sh[bins(v)][0] += 1; sh[bins(v)][1] += small[v]
            typ[kind] = sum(sh[bins(e)][1] / sh[bins(e)][0] if e >= 0 else 1 for e in pool) / len(pool) * 100
        r = t15[name]; row = [f'{act:.3f}%', f'{dens:.3f}%', f"{typ['coarse']:.3f}%"]
        z = (act - typ['coarse']) / math.sqrt(act * (100 - act) / len(pool))
        if row != r[:3] or f'{z:.1f}' != r[3]:
            bad15.append((name, r, row, f'{z:.2f}', f"fine {typ['fine']:.3f}"))
        gapmax = [max(gapmax[0], abs(act - dens)), max(gapmax[1], abs(act - typ['coarse']))]
        if name == 'Capped primorial':
            t = tv(Counter(map(_coarse, E[i, 14])), Counter(map(_coarse, E[i, 17])), 1 << 14, 60000)
            check('61.6.1 capped primorial, coarse TV between blocks 14 and 17 is 0.0542', f'{t:.4f}' == '0.0542', f'{t:.4f}')
        if name == 'Geometric \\pi':
            check('61.6.1 geometric pi: 0.007% of the pooled sample enters a cycle lying wholly above 4,096', pct(sum(e < 0 for e in pool), len(pool)) == '0.007%', pct(sum(e < 0 for e in pool), len(pool), 4))
    check('Table 61.13 and funnel_by_constant.json: survival of the sampled starts, 20 values', not bad13, f'{bad13}' if bad13 else '')
    check('Table 61.14: the 20 TV distances', not badtv, f'{badtv}' if badtv else '')
    check('[data] Table 61.14 agrees with funnel_by_constant.json (null means, percentiles, p)', not badj, f'{badj}' if badj else '')
    check('Table 61.15: survival, survivor share below 4,096, bin-weighted value and z', not bad15, f'{bad15}' if bad15 else '')
    check('61.6.1 the largest differences are 0.26 and 0.38 points', [f'{x:.2f}' for x in gapmax] == ['0.26', '0.38'], f'{gapmax}')
    if FULL:                                     # 300 fresh shuffles: the recorded shuffles' generator is not known
        dist = pool_map(_null, [x[4] for x in nulls]); bad = []
        for (name, kind, a, obs, _), d in zip(nulls, dist):
            j = J[next(k for n_, k, _ in SYS6 if n_ == name)][f'{kind}_{a}v{a + 3}']; d.sort(); p = sum(x >= obs for x in d) / 300
            se = math.sqrt(max(j[3], 1 / 300) * (1 - j[3]) * 2 / 300)
            if abs(statistics.mean(d) - j[1]) > 0.0006 or abs(d[284] - j[2]) > 0.0012 or abs(p - j[3]) > 4 * se:
                bad.append((name, kind, a, f'{statistics.mean(d):.4f}', f'{d[284]:.4f}', p, j))
        check('Table 61.14: permutation nulls and p-values, 300 fresh shuffles, within sampling error of the recorded ones', not bad, f'{bad}' if bad else '20 comparisons')


# ================================================================ 61.7
def s61_7():
    head('61.7 geometric weights')
    ok = True
    for unit in (False, True):
        F = make_phi(unit)
        ok &= all(F(n) < n for n in range(2, 1 << 18))
    check('61.7.1, 61.7.3 ratio phi, both systems, exact: f(n) < n for 2 <= n < 2^18', ok)
    ph = (1 + math.sqrt(5)) / 2
    check('61.7.1 both phi systems satisfy (C) for m <= 60', ph - 1 < 1 and all(ph ** (m - 1) - 1 <= 2 ** (m - 1) and sum(ph ** t for t in range(m - 1)) <= 2 ** (m - 1) - 1 + 1e-9 for m in range(3, 61)))
    e, p = CONST['e'] / SC, CONST['pi'] / SC
    check('61.7.2 where (C) fails: 1.718, 2.142, 11.107 > 8, 4.142 > 4, 5 > 4', (f'{e - 1:.3f}', f'{p - 1:.3f}', f'{(e ** 3 - 1) / (e - 1):.3f}', f'{(p * p - 1) / (p - 1):.3f}') == ('1.718', '2.142', '11.107', '4.142') and
          (e * e - 1) / (e - 1) <= 4 and WP[2] - WP[0] == 5)
    U = GEO['Unit-gap e']; V = GEO['Unit-gap \\pi']; G = GEO['Geometric e']
    check('61.7.4 the prime steps and fixed points', (V(157), V(269), U(787), f(3637), f(20719), G(2), G(3), U(56)) == (156, 268, 786, 3636, 20718, 2, 3, 56) and f'{5 * (e * e + e + 1):.2f}' == '55.54')
    t16, t17, t18 = {r[0]: r[1:] for r in table('61.16')}, table('61.17'), table('61.18')
    order = ['Geometric e', 'Geometric \\pi', 'Unit-gap e', 'Unit-gap \\pi', 'Capped primorial']
    res = {}
    for name in order:
        if name == 'Capped primorial':
            img, land, top = IMG[:N22], None, TOP22; fate, cyc = FATE[:N22], CYC
        else:
            (img, land, *_), _, top = run_census(GEO[name], 0, N22)
            fate, cyc = fates(land)
        n = N22 - 2; s = n - (fate.count(1) - 2); c = Counter(fate[2:])
        res[name] = (pct(s, n), pct(sum(img[x] >= x for x in range(2, N22)), n, 2), str(len(cyc)), f'{top:.2e}', [pct(sum(x > 1 for x in fate[1 << b:2 << b]), 1 << b) for b in range(10, 22)],
                     {v: (c[i + 2], pct(c[i + 2], s, 2)) for i, v in enumerate(cyc)}, s)
        head(f'  {name}: {res[name][:4]}')
    bad = []
    for name in order:
        r = t16[name]; m = re.match(r'([\d.]+)\\times10\^\{(\d+)\}', r[3])
        if (r[0], r[1], r[2], f'{m.group(1)}e+{int(m.group(2)):02d}') != res[name][:4]:
            bad.append((name, r, res[name][:4]))
    check('Table 61.16: survival, share in G, cycles, largest value, five systems, n < 2^22', not bad, f'{bad}' if bad else '')
    bad = [(r[0], name) for r in t17 for name, c in zip(order, r[1:]) if res[name][4][int(r[0]) - 10] != c]
    check('Table 61.17: survival by block, 60 values', len(t17) == 12 and not bad, f'{bad}' if bad else '')
    bad, cur, small = [], None, {}
    for r in t18:
        cur = r[0] or cur; mem = [int(t) for t in re.findall(r'\d+', r[1])]; cy = res[cur][5]
        if 'further' in r[1]:
            rest = sum(c for v, (c, _) in cy.items() if v not in small[cur]); n_ = len(cy) - len(small[cur])
            if n_ != mem[0]:
                bad.append((cur, r, n_))
            differs('Table 61.18, the 19 further cycles of geometric pi (the record takes 100% less the rounded rows)', r[2], f'{rest} of {res[cur][6]:,} = {pct(rest, res[cur][6])}', rest == 295)
            continue
        F = f if cur == 'Capped primorial' else GEO[cur]
        small.setdefault(cur, set()).add(min(mem)); v = min(mem)
        if follow(mem[0], F)[0] != mem or v not in cy or (cy[v][1] != r[2] if 'below' not in r[2] else cy[v][0] / res[cur][6] >= 1e-4):
            bad.append((cur, r, cy.get(v)))
    check('Table 61.18: every listed cycle and its share', not bad and all(len(small[k]) == len(res[k][5]) for k in small if k != 'Geometric \\pi'), f'{bad}' if bad else '')
    P = GEO['Geometric \\pi']
    check('61.7.3 geometric pi has (230058, 383450), (228078, 380150) and the fixed point 224430 above 4,096',
          follow(230058, P)[0] == [230058, 383450] and follow(228078, P)[0] == [228078, 380150] and P(224430) == 224430 and {230058, 228078, 224430} <= set(res['Geometric \\pi'][5]),
          f"cycles above 4,096: {[v for v in res['Geometric \\pi'][5] if v > 4096]}")


# ================================================================ 61.8
def _pattern(g):
    """Surviving patterns (k, r) of gap g, with the image fate shared by equal images."""
    out, seen = [], {}
    for k in range(2, 37):
        D = GAPS[k]
        for r in range(1, k):
            v = g * sum(D[:min(r, k - r)])
            if v not in seen:
                x = v
                for _ in range(1000):
                    if x < N22:
                        break
                    x = f(x)
                seen[v] = FATE[x] > 1
            if seen[v]:
                out.append((k, r))
    return out


def s61_8():
    head('61.8 prime pairs and prime gaps')
    r = random.Random(618); ok = True
    for _ in range(3000):
        k = r.randrange(2, 45); a = r.randrange(1, k); p = r.choice(PRIMES[:3000]); q = r.choice(PRIMES[:3000]); p, q = min(p, q), max(p, q)
        ok &= f_of([p] * a + [q] * (k - a)) == (q - p) * sum(gaps(k)[:min(a, k - a)])
        if k >= 20:
            ok &= sum(gaps(k)[:min(a, k - a)]) == sum(WP[10] - WP[j - 1] for j in range(1, min(a, k - a, 10) + 1))
    check('61.8.1 f(p^r q^s) = (q - p)(D_1 + ... + D_min(r,s)), 3,000 random cases to 44 factors, and the form for k >= 20', ok)
    pat = dict(zip(range(1, 201), pool_map(_pattern, list(range(1, 201)))))
    three = {g: FATE[5 * g] > 1 for g in pat}
    rows, bad = list(csv.DictReader(open(DATA / 'gap_spectrum_exact.csv', newline=''))), []
    for x in rows:
        g = int(x['gap']); P = pat[g]
        small = ';'.join(f'{k}f/m{m}' for k, m in sorted({(k, min(a, k - a)) for k, a in P if k <= 6}))
        got = (str(three[g]), str(len(P)), str(min((k for k, _ in P), default='')), small)
        if got != (x['three_factor_survives'], x['patterns_surviving'], x['fewest_factors'], x['up_to_6_factors']):
            bad.append((g, got))
    check('61.8.2 gap_spectrum_exact.csv: all 200 gaps, 630 patterns each', not bad and len(rows) == 200 and sum(k - 1 for k in range(2, 37)) == 630, f'{bad[:3]}' if bad else '')
    check('Table 61.19: selected gaps', all((r[2] == 'yes', int(r[3]), int(r[4])) == (three[int(r[0])], len(pat[int(r[0])]), min(k for k, _ in pat[int(r[0])])) for r in table('61.19')))
    want = sorted([(9, 4), (9, 5)] + [(k, a) for k in range(12, 37) for a in (2, k - 2)])
    check('61.8.3 twin pairs: exactly p^4 q^5, p^5 q^4 and p^2 q^(k-2), p^(k-2) q^2 for 12 <= k <= 36 survive', pat[2] == want, f'{len(pat[2])} patterns')
    check('61.8.3 images 20,485,002 (k = 9) and 25,878,772,914 (k >= 12)', 2 * sum(GAPS[9][:4]) == 20485002 and all(2 * sum(GAPS[k][:2]) == 25878772914 for k in range(12, 37)))
    dc = {3 ** 5 * 5 ** 4: 151875, 3 ** 4 * 5 ** 5: 253125, 3 ** 10 * 5 ** 2: 1476225, 3 ** 2 * 5 ** 10: 87890625}
    check('61.8.3 151,875, 253,125, 1,476,225 and 87,890,625 survive', all(k == v and follow(k)[1] > 0 for k, v in dc.items()))
    real = lambda g: g % 2 == 0 or is_prime(g + 2)
    check('61.8.4 realized gaps <= 200 whose three-factor numbers survive: 16, 54, 57, 118, 152', [g for g in pat if real(g) and three[g]] == [16, 54, 57, 118, 152], f'{[g for g in pat if real(g) and three[g]]}')
    a, b = sum(FATE[5 * g] > 1 for g in range(1, 800001)), sum(FATE[5 * g] > 1 for g in range(2, 800001, 2))
    check('61.8.4 3.258% of g <= 800,000 and 3.202% of the even ones', (pct(a, 800000), pct(b, 400000)) == ('3.258%', '3.202%'), f'{pct(a, 800000)}, {pct(b, 400000)}')
    none = [g for g in pat if real(g) and not pat[g]]
    check('61.8.5 the 16 realized gaps <= 200 with no surviving pattern', none == sorted([56, 62, 88, 94, 96, 126, 130, 132, 146, 158, 162, 178, 190, 65, 125, 191]), f'{none}')

    lo, T = 1 << 20, N22 - (1 << 20)
    S = [n for n in range(lo, N22) if FATE[n] > 1]; tot = len(S); p0 = tot / T
    pas = array('Q', SEG[:N22]); tw, ot = bytearray(TWIN[:N22]), bytearray(OTHER[:N22])
    for n in range(2, N22):
        y = LAND[n]
        if y < n:
            pas[n] |= pas[y]; tw[n] += tw[y]; ot[n] += ot[y]

    def bits(arr, it):
        c = Counter(arr[n] for n in it); out = [0] * 64
        for m, v in c.items():
            while m:
                i = (m & -m).bit_length(); out[i] += v; m &= m - 1
        return out
    have, hs, thru, ts = bits(MASK, range(lo, N22)), bits(MASK, S), bits(pas, range(lo, N22)), bits(pas, S)
    gs = [g for g in range(1, 64) if have[g] >= 200]
    z = {g: (hs[g] / have[g] - p0) / math.sqrt(p0 * (1 - p0) / have[g]) for g in gs}
    zp = {g: (ts[g] / thru[g] - (tot - ts[g]) / (T - thru[g])) / math.sqrt(p0 * (1 - p0) * (1 / thru[g] + 1 / (T - thru[g]))) for g in gs}
    rows = {int(x['gap']): x for x in csv.DictReader(open(DATA / 'gap_spectrum_data.csv', newline=''))}
    own = [g for g in gs if g not in rows or (int(rows[g]['starts_with_pair']), f"{float(rows[g]['survive_pct']):.3f}", f"{float(rows[g]['z_vs_all']):.1f}") != (have[g], f'{100 * hs[g] / have[g]:.3f}', f'{z[g] + 0.0:.1f}'.replace('-0.0', '0.0'))
           and abs(float(rows[g]['z_vs_all']) - z[g]) > 0.0501]
    check('61.8.6 gap_spectrum_data.csv: starts containing a pair, survival, z (48 gaps)', gs == sorted(rows) and len(gs) == 48 and not own, f'{own}' if own else '')
    via = [(g, thru[g], int(rows[g]['orbits_passing_pair']), round(zp[g], 1), rows[g]['z_passed']) for g in gs if (int(rows[g]['orbits_passing_pair']), f"{float(rows[g]['survive_if_passed_pct']):.3f}", f"{float(rows[g]['survive_if_not_pct']):.3f}") !=
           (thru[g], f'{100 * ts[g] / thru[g]:.3f}', f'{100 * (tot - ts[g]) / (T - thru[g]):.3f}') or abs(float(rows[g]['z_passed']) - zp[g]) > 0.1]
    check('61.8.8 gap_spectrum_data.csv: orbits passing a pair, survival, z (48 gaps)', not via, f'{len(via)} differ: {via[:3]}' if via else '')
    check('61.8.6 no |z| >= 3; the 48 values have standard deviation 1.22', max(map(abs, z.values())) < 3 and f'{statistics.pstdev(z.values()):.2f}' in ('1.22',) or f'{statistics.stdev(z.values()):.2f}' == '1.22', f'max {max(map(abs, z.values())):.2f}, sd {statistics.pstdev(z.values()):.3f} / {statistics.stdev(z.values()):.3f}')
    check('Table 61.20', all((num(r[1]), r[2]) == (have[int(r[0])], pct(hs[int(r[0])], have[int(r[0])])) and abs(float(r[3]) - z[int(r[0])]) <= 0.0501 for r in table('61.20')))
    out, own, seen = [], [], bytearray(N22)
    pairs = [(p, p + 2) for p in PRIMES if p + 2 < N22 and is_prime(p + 2)]
    big = []
    for p, q in pairs:
        if p * q >= N22:
            break
        hits = range(lo + -lo % (p * q), N22, p * q); new = [n for n in hits if not seen[n]]
        for n in new:
            seen[n] = 1
        if p <= 11:
            out.append(len(hits)); own.append((len(new), pct(sum(FATE[n] > 1 for n in new), len(new))))
        else:
            big += new
    own.append((len(big), pct(sum(FATE[n] > 1 for n in big), len(big))))
    want = [(209715, '3.175%'), (59919, '3.283%'), (20112, '3.038%'), (16391, '3.093%')]
    check('61.8.6 by twin pair, each start counted once, at its smallest pair: (3, 5), (5, 7), (11, 13), larger', own == want, f'{own}')
    differs('61.8.6 "by twin pair": starts containing (5, 7) and (11, 13); the recorded counts leave out starts with a smaller pair, which the text does not say',
            '59,919 and 20,112', f'{out[1]:,} and {out[2]:,}', out == [209715, 89878, 21998])
    pr = [p for p in PRIMES if p >= 4096]; tws = [p for p in pr if is_prime(p - 2) or is_prime(p + 2)]; ts_ = set(tws)

    def rate(L):
        L = list(L); return len(L), pct(sum(FATE[p] > 1 for p in L), len(L))
    got = [rate(p for p in tws if p >= lo), rate(p for p in pr if p >= lo and p not in ts_), rate(tws), rate(p for p in pr if p not in ts_), rate(p for p in tws if is_prime(p - 2))[1], rate(p for p in tws if is_prime(p + 2))[1]]
    want = [(38920, '3.160%'), (175002, '3.128%'), (55776, '3.166%'), (239607, '3.168%'), '3.216%', '3.116%']
    check('61.8.7 twin primes and other primes, both ranges; upper and lower twins', got == want, f'{got}')
    check('61.8.7 20719 is the only twin prime in the cycles, with 20717', [v for v in MEMBERS if is_prime(v) and (is_prime(v - 2) or is_prime(v + 2))] == [20719] and is_prime(20717))
    sets = [(sum(tw[n] > 0 for n in range(lo, N22)), sum(tw[n] > 0 for n in S)), (sum(ot[n] > 0 for n in range(lo, N22)), sum(ot[n] > 0 for n in S)), (thru[2], ts[2]), (thru[4], ts[4]), (thru[6], ts[6])]
    got = [(pct(a, T, 2), pct(b, a), pct(tot - b, T - a)) for a, b in sets]; want = [tuple(r[1:]) for r in table('61.21')]
    check('Table 61.21: survival by kind of value passed', got == want, '; '.join(f'{r[0]}: {w} / {g}' for r, w, g in zip(table('61.21'), want, got) if w != g))
    zs = list(zp.values())
    check('61.8.8 |z| >= 3 for 44 of 48 gaps, both signs, standard deviation 41.4', sum(abs(x) >= 3 for x in zs) == 44 and min(zs) < -3 and '41.4' in (f'{statistics.pstdev(zs):.1f}', f'{statistics.stdev(zs):.1f}'), f'{sum(abs(x) >= 3 for x in zs)}, sd {statistics.pstdev(zs):.2f}')
    ctw, cot = bytearray(TWIN[:N22]), bytearray(OTHER[:N22])      # passages before the orbit first falls below 4,096
    for n in range(4096, N22):
        if 4096 <= LAND[n] < n:
            ctw[n] += ctw[LAND[n]]; cot[n] += cot[LAND[n]]
    at, cut = Counter(), Counter()
    for n in S:
        x, low = n, False
        while x not in MEMBERS:
            low |= x < 4096
            if x >= 4096 and is_prime(x) and (is_prime(x - 2) or is_prime(x + 2)):
                at[x] += 1; cut[x] += not low
            if x >= N22 and x not in BIG:
                BIG[x] = f(x)
            x = IMG[x] if x < N22 else BIG[x]
    a, b = sum(ctw[lo:]), sum(cot[lo:]); top = cut.most_common(5); ps = sum(cut.values())
    check('61.8.8 passages before the orbit first falls below 4,096: 261,059 through twin primes, 788,987 through other primes', (a, b) == (261059, 788987), f'{a:,}, {b:,}')
    check('61.8.8 the same on surviving orbits: 10,332, of which 3,560 (34.5%) at 29,641,879 and 45.8% at the five values', ps == 10332 and top[0] == (29641879, 3560) and [v for v, _ in top] == [29641879, 344249, 12919, 6089, 37547] and
          (pct(3560, ps, 1), pct(sum(c for _, c in top), ps, 1)) == ('34.5%', '45.8%'), f'{ps:,}, {top}')
    a, b = sum(tw[lo:]), sum(ot[lo:]); full = sum(at.values())
    differs('61.8.8 passages through twin / other primes: the recorded counts stop where the orbit first falls below 4,096, which the text does not say (Table 61.21 follows whole orbits)',
            '261,059 / 788,987', f'{a:,} / {b:,} on whole orbits', (a, b) == (394496, 1033500))
    differs('61.8.8 twin-prime passages on surviving orbits, same cause', '10,332, of which 3,560 at 29,641,879', f'{full:,}, of which {at[29641879]:,} on whole orbits', (full, at[29641879]) == (16125, 6116))


BIG = {}


# ================================================================ 61.9, 61.10
def s61_9():
    head('61.9-61.10 Golay control, OEIS terms')
    QR = {1, 3, 4, 5, 9}
    B = [[0] + [1] * 11] + [[1] + [int(i == j or (j - i) % 11 in QR) for j in range(1, 12)] for i in range(1, 12)]
    gen = [1 << i | sum(b << 12 + j for j, b in enumerate(B[i])) for i in range(12)]
    words = [0]
    for g in gen:
        words += [w ^ g for w in words]
    check('61.9.1 weight enumerator 1, 759, 2576, 759, 1', Counter(w.bit_count() for w in words) == {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1})
    W = [w for w in words if w]; r = random.Random(20261207); ctl = [r.randrange(1, 1 << 24) for _ in range(4096)]

    def stats(L):
        s = [bin_row(n)[0] for n in L]; e = Counter(follow(n)[1] for n in L)
        return s, e
    (sg, eg), (sc, ec) = stats(W), stats(ctl)
    check('61.9.1 binary weights: mean 8.611 against 8.575, maximum 17 against 19 (control redrawn from seed 20261207)', (f'{statistics.mean(sg):.3f}', f'{statistics.mean(sc):.3f}', max(sg), max(sc)) == ('8.611', '8.575', 17, 19), f'{statistics.mean(sg):.4f}, {statistics.mean(sc):.4f}, {max(sg)}, {max(sc)}')
    n1, n2 = len(W), len(ctl); a, b = n1 - eg[0], n2 - ec[0]
    check('61.9.1 capped primorial: 3.49% against 3.12%; the 143 Golay survivors end in Z(80) (103) and Z(1900) (40)', (pct(a, n1, 2), pct(b, n2, 2), eg[80], eg[1900], a) == ('3.49%', '3.12%', 103, 40, 143), f'{pct(a, n1)}, {pct(b, n2)}, {dict(eg)}')
    two = lambda z: math.erfc(abs(z) / math.sqrt(2))

    def welch(x, y):
        return two((statistics.mean(x) - statistics.mean(y)) / math.sqrt(statistics.variance(x) / len(x) + statistics.variance(y) / len(y)))

    def prop(a, n1, b, n2):
        p = (a + b) / (n1 + n2); return two((a / n1 - b / n2) / math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2)))
    check('61.9.1 Welch p = 0.45, two-proportion p = 0.35', (f'{welch(sg, sc):.2f}', f'{prop(a, n1, b, n2):.2f}') == ('0.45', '0.35'), f'{welch(sg, sc):.4f}, {prop(a, n1, b, n2):.4f}')
    sr, er = stats([int(f'{w:024b}'[::-1], 2) for w in W])
    pr = welch(sr, sc), prop(n1 - er[0], n1, b, n2)
    check('61.9.1 the reversed bit reading gives no difference at p < 0.01', min(pr) >= 0.01, f'p = {pr[0]:.3f}, {pr[1]:.3f}')

    want = [1, 2, 0, 4, 1, 6, 0, 0, 3, 10, 5, 12, 5, 2, 0, 16, 5, 18, 15, 4]
    check('61.10.2 f(2), ..., f(21)', [f(n) for n in range(2, 22)] == want)

    def ranges(n, least):                        # ranges of the factorizations of n into factors >= least
        yield n, n
        for d in range(least, math.isqrt(n) + 1):
            if n % d == 0:
                for lo, hi in ranges(n // d, d):
                    yield d, hi
    A = {n: min([hi - lo for lo, hi in ranges(n, 2) if (lo, hi) != (n, n)] or [n - 1]) for n in range(2, 22)}
    check('61.10.2 the sequence described as A243981 agrees for 2 <= n <= 11 and gives 1 against 5 at n = 12', all(A[n] == f(n) for n in range(2, 12)) and (A[12], f(12)) == (1, 5))
    check('61.10.2 largest minus smallest prime divisor (A046665) agrees on products of two distinct primes, differs on primes; n < 10^5',
          all(IMG[n] == a[1] - a[0] for n in range(6, 10 ** 5) if OMEGA[n] == 2 for a in [factor(n)]) and all(IMG[p] != 0 for p in PRIMES[:9000]))


# ================================================================ 62.1, 62.2
def _parity(L):
    bad = 0
    for n in L:
        a = factor(n); lo = 1 if len(a) == 1 else a[0]
        bad += (f_of(a) - (a[-1] - lo)) % 2 != 0
    return bad


def s62_1():
    head('62.1-62.2 parity, cycles, 4P, odd growth points')
    bad = _parity(range(2, 10 ** 6 + 1))
    r = random.Random(20261209); L = [r.randrange(10 ** 12, 10 ** 18) for _ in range(20000)]
    bad2 = sum(pool_map(_parity, [L[i::16] for i in range(16)]))
    check('62.1.1 f(n) = a_k - a_1 mod 2, n <= 10^6 and 20,000 random n in [10^12, 10^18)', bad == bad2 == 0, f'{bad}, {bad2} failures')
    check('62.1.1 consequences below 2^22: odd to even, even to odd except powers of 2, f(2) = 1, f(2^e) = 0',
          all(IMG[n] % 2 == 0 for n in range(3, N22, 2)) and all(IMG[n] % 2 == 1 or n & (n - 1) == 0 for n in range(2, N22, 2)) and f(2) == 1 and all(f(1 << e) == 0 for e in range(2, 300)))
    check('62.1.1 binary weights too, n < 2^18', all((f_bin(n) - (a[-1] - (a[0] if len(a) > 1 else 1))) % 2 == 0 for n in range(2, 1 << 18) for a in [factor(n)]))
    ok = True
    for z in (80, 1900):
        c = follow(z)[0]; ok &= len(c) % 2 == 0 and all((c[i] + c[i - 1]) % 2 for i in range(len(c))) and in_G(min(c), f(min(c)))
    check('62.1.2, 62.1.3 both cycles alternate parity, have lengths 2 and 6, and their least members are in G', ok and (len(follow(80)[0]), len(follow(1900)[0])) == (2, 6))
    bad = late = case = 0
    for P in PRIMES[4:]:
        n = 4 * P; y = f(n); a = factor(P - 2); z = f(y)
        bad += y != 5 * (P - 2) or y <= n
        if len(a) <= 3:
            late += z >= n
        if a[:3] == [3, 3, 3] and len(a) == 4 and a[3] >= 7 or a[:3] == [3, 3, 5] and len(a) == 4 and a[3] >= 23:
            case += 1; bad += not (z == 209 * a[3] - 571 > n)
    check(f'62.1.4 all {len(PRIMES) - 4:,} primes 11 <= P < 2^{N.bit_length() - 1}: f(4P) = 5(P - 2) > 4P; f(f(4P)) < 4P if Omega(P - 2) <= 3; 209q - 571 in the two families', bad == late == 0, f'{case:,} primes in the families')
    P = 270191
    check('62.1.4 example P = 270,191: 1,350,945 then 2,090,892', P == 27 * 10007 + 2 and is_prime(P) and is_prime(10007) and (f(4 * P), f(f(4 * P))) == (1350945, 2090892) and 209 * 10007 - 571 == 2090892)
    check('62.2.1 3^22 = 31,381,059,609 < C* < 3^23 = 94,143,178,827; every odd member of G below 2^22 has 2 to 23 factors',
          3 ** 22 == 31381059609 < CSTAR < 3 ** 23 == 94143178827 and all(2 <= OMEGA[n] <= 23 for n in range(3, N22, 2) if in_G(n, IMG[n])))

    def count(r, i, lim):                        # products of r odd primes, the least at index >= i, that are <= lim
        if r == 1:
            return max(0, bisect.bisect_right(PRIMES, lim) - i)
        s = 0
        while PRIMES[i] ** r <= lim:
            s += count(r - 1, i, lim // PRIMES[i]); i += 1
        return s
    t, got = {}, {}
    for r in table('62.1'):
        for c in (r[:3], r[3:]):
            if len(c) == 3 and c[0] and ',' not in c[0]:
                t[int(c[0])] = (num(c[1]), num(c[2].split('(')[0]))
    for k in range(4, 24):
        got[k] = (WP[k - 1] - 1, count(k - 1, 1, WP[k - 1] - 2))
    check('Table 62.1: odd cofactors below the outer gap, 4 <= k <= 21; none for k = 22, 23', len(t) == 18 and all(got[k] == t[k] for k in t) and got[22][1] == got[23][1] == 0 and 3 ** 21 > WP[21] - 1, f'{[k for k in t if got[k] != t[k]]}' if any(got[k] != t[k] for k in t) else '')
    odd = lambda k: [m for m in range(3, WP[k - 1] - 1, 2) if len(factor(m)) == k - 1]
    check('62.2.2 the cofactors are 27 for k = 4 and 81, 135, 189 for k = 5; 1,125 and 1,875 (k = 6) and 15,625 (k = 7) occur', odd(4) == [27] and odd(5) == [81, 135, 189] and {1125, 1875} <= set(odd(6)) and 15625 in odd(7))


# ================================================================ 62.3
def dickman():
    """rho on a grid of step 1/2000 up to 20, from u rho(u) = integral of rho over [u-1, u] (trapezoid rule)."""
    K = 2000; h = 1 / K; rho = [1.0] * (K + 1); acc = K * h
    for i in range(K + 1, 20 * K + 1):           # acc: trapezoid integral over [u-1, u] without the last half-cell
        u = i * h
        part = acc - h * (rho[i - 1 - K] + rho[i - K]) / 2 + h * rho[i - 1] / 2
        rho.append(part / (u - h / 2)); acc = part + h * rho[-1] / 2
    simpson = lambda g: h / 3 * sum((1 if i in (0, len(g) - 1) else 4 if i % 2 else 2) * v for i, v in enumerate(g))
    lam = sum(simpson([rho[i] / (i * h + 1) ** 2 for i in range(j * K, (j + 1) * K + 1)]) for j in range(20))
    ln = sum(simpson([rho[i] / (i * h) for i in range(j * K, (j + 1) * K + 1)]) for j in range(1, 20))
    return lam, ln


def s62_3():
    head('62.3 orbits at large heights')
    J = json.loads((DATA / 'descent_2p24_2p25.json').read_text()); H = {int(k): v for k, v in J['steps_hist'].items()}; T = 1 << 24
    check('[data] 62.3.1 descent file: 16,777,216 starts, none unresolved; first step 13,847,677 (82.54%); within 9 steps 99.961%',
          sum(H.values()) == T and J['n_unresolved'] == 0 and H[1] == 13847677 and pct(H[1], T, 2) == '82.54%' and pct(sum(v for k, v in H.items() if k <= 9), T) == '99.961%')
    check('[data] 62.3.1 longest descents 23, 21, 20 steps; largest climb 4.77e16 at 20,275,029; largest value 967,145,114,607,083,321,472,451 < 3.3e24',
          J['longest'][:3] == [[23, 22876224], [21, 19481067], [20, 25726224]] and f"{J['highest_ratio'][0][0]:.2e}" == '4.77e+16' and J['highest_ratio'][0][1] == 20275029 and int(J['max_orbit_value']) == 967145114607083321472451 < MR_EXACT)
    want = [(s, n) for s, n in J['longest']] + [(None, n) for _, n in J['highest_ratio']]; ok = True
    for s, n in want:
        path, _ = follow(n); drop = next(i for i, x in enumerate(path) if x < n)
        ok &= s in (None, drop)
    for q, n in J['highest_ratio']:
        ok &= max(follow(n)[0]) // n == q
    check('62.3.1 the ten longest descents and five largest climbs of the file, followed again', ok)
    if FULL:
        st = Counter(STEPS[1 << 24:]); lon = sorted(((STEPS[n], n) for n in range(1 << 24, 1 << 25) if STEPS[n] >= 18), reverse=True)
        check('62.3.1 every start in [2^24, 2^25) falls below itself; the whole histogram, the ten longest and five largest climbs', dict(st) == H and [list(x) for x in lon[:10]] == J['longest'] and
              [[int(q), n] for q, n in PEAKS25] == J['highest_ratio'], f'{dict(st) == H}')
        check('62.3.1 largest value reached 967,145,114,607,083,321,472,451', TOP25 == 967145114607083321472451, f'{TOP25:,}')
        check('62.3.1 every start below 2^25 ends in 0, Z(80) or Z(1900)', CYC == [80, 1900] and len(FATE) == 1 << 25 and max(FATE) == 3)

    # the 4P run
    R = json.loads((DATA / 'explorer_run_4p_summary.json').read_text())
    pre = pool_map(orbit_row, explorer_starts(12, 3577))
    drop, end = Counter(r[0] for r in pre), Counter(r[1] for r in pre)
    check('62.3.2 the 3,577 random starts near 10^12 that precede the 4P starts, redrawn from seed 1209 (their endings and descents)', sum(drop.values()) == 3577, f'{dict(end)}')
    d4 = {int(k): v - drop[int(k)] for k, v in R['stepsToDropBelowStart'].items()}; n4 = R['orbits'] - 3577
    e4 = [R['ends']['0'] - end[0], R['ends']['Z(80)'] - end[80], R['ends']['Z(1900)'] - end[1900]]
    check('62.3.2 run totals less those starts: 381,155 starts; below 4P at step 2 376,061 (98.66%), then 4,416, 613, 50, 14, 1; never at step 1',
          n4 == 381155 and [d4.get(i, 0) for i in range(1, 9)] == [0, 376061, 4416, 613, 50, 14, 1, 0] and pct(376061, n4, 2) == '98.66%', f'{d4}')
    check('62.3.2 12,197 survive (3.200%): 8,938 in Z(80) (73.28%), 3,259 in Z(1900)', e4[1:] == [8938, 3259] and pct(12197, n4) == '3.200%' and pct(8938, 12197, 2) == '73.28%', f'{e4}')
    rows = list(csv.DictReader(open(DATA / 'random_1e24_primorial.csv', newline='')))
    B = [r for r in csv.DictReader(open(DATA / 'binary_collapse_samples.csv', newline=''))]
    b24 = {r['start']: int(r['steps_to_0']) for r in B if r['size_exp'] == '24'}
    en = Counter(r['end'] for r in rows); z0 = [r for r in rows if r['end'] == '0']; s0 = [int(r['steps_to_0']) for r in z0]
    zz = (87 / 3000 - 0.032033) / math.sqrt(0.032033 * (1 - 0.032033) / 3000)
    check('[data] 62.3.3 random starts: 3,000, of which 87 survive (2.90%; 66 and 21), z = -0.94', len(rows) == 3000 and (en['Z(80)'], en['Z(1900)']) == (66, 21) and f'{zz:.2f}' == '-0.94', f'{dict(en)}')
    g1, rs = sum(int(r['growth_steps']) > 0 for r in rows), sum(int(r['reaches_start']) for r in rows)
    check('[data] 62.3.3 2,826 (94.2%) grow at least once, 160 (5.33%) reach their start again; 21.2 steps on average, at most 66', (g1, rs) == (2826, 160) and (f'{statistics.mean(s0):.1f}', max(s0)) == ('21.2', 66), f'{g1}, {rs}, {statistics.mean(s0):.2f}, {max(s0)}')
    mb = statistics.mean(b24[r['start']] for r in z0)
    check('[data] 62.3.3 the same 2,913 starts take 11.87 steps under binary weights', len(z0) == 2913 and f'{mb:.2f}' == '11.87', f'{mb:.4f}')
    st = explorer_starts(24, 3000)
    check('62.3.3 the 3,000 starts are the explorer generator, seed 1209', [int(r['start']) for r in rows] == st)
    L = rows[:8]; got = pool_map(orbit_row, st[:8])
    check('62.3.3 the first 8 rows, followed again here (all 3,000 with RUNS=1)', all((r['steps_to_0'] or '', r['end'], int(r['growth_steps']), r['reaches_start']) ==
          (str(g[4]) if g[1] == 0 else '', '0' if g[1] == 0 else f'Z({g[1]})', g[2], str(int(g[3]))) for r, g in zip(L, got)), f'{got[:2]}')

    lam, ln = dickman()
    check('62.3.4 Golomb-Dickman constant 0.624330, median 0.606531, E[-ln U] = 0.52191 from the integrals of rho', (f'{lam:.6f}', f'{math.exp(-0.5):.6f}', f'{ln:.5f}') == ('0.624330', '0.606531', '0.52191'), f'{lam:.7f}, {ln:.7f}')
    check('62.3.4 ln(29# - 1) = 22.59', f'{math.log(PRIM[10] - 1):.2f}' == '22.59')

    # Table 62.2: one generator, seed 20261209, sizes drawn in turn. The unlisted sizes 10^9, 10^15 and 10^21 were
    # inferred: with 3,000, 2,000 and 1,200 starts drawn for them, every listed row is reproduced.
    r = random.Random(20261209); smp = {e: [r.randrange(10 ** e, 2 * 10 ** e) for _ in range(c)] for e, c in ((6, 3000), (9, 3000), (12, 3000), (15, 2000), (18, 2000), (21, 1200), (24, 600))}
    ok = []
    for row, e in zip(table('62.2'), (6, 12, 18, 24)):
        if e == 24 and not RUNS:
            continue
        V = [v for v in pool_map(step_row, smp[e]) if v[1] is not None]; m = [statistics.mean(v[i] for v in V) for i in range(3)]
        got = [f'{x:.3f}' for x in m] + [f'{m[1] - m[0] - m[2]:.3f}'.replace('-0.000', '0.000')]
        ok.append(got == row[2:6] and num(row[1]) == len(smp[e]))
        if not ok[-1]:
            print('     ', row, got)
    check('62.3.5 Table 62.2: mean step sizes' + ('' if RUNS else ' near 10^6, 10^12 and 10^18 (10^24 with RUNS=1)'), all(ok))
    r = random.Random(1210); S = [r.randrange(10 ** e, 2 * 10 ** e) for e in (9, 12, 15, 18) for _ in range(1500)]
    O = defaultdict(list)
    for t in pool_map(tail_from_million, S):
        for x, y in t:
            O[(len(str(x)) - 1) // 3 * 3].append((y >= x, math.log(y) / math.log(x) if y > 1 else None))
    bad = []
    for row, e in zip(table('62.3'), (6, 9, 12, 15, 18)):
        rnd = pool_map(step_row, [r.randrange(10 ** e, 10 ** (e + 3)) for _ in range(1500)]); o = O[e]
        got = [f'{len(o):,}', f'{pct(sum(g for g, _ in o), len(o), 1)} / {pct(sum(v[3] for v in rnd), 1500, 1)}',
               f'{statistics.mean(t for _, t in o if t is not None):.3f} / {statistics.mean(v[1] for v in rnd if v[1] is not None):.3f}']
        if got != row[1:]:
            bad.append((row, got))
    check('62.3.5 Table 62.3: orbits against random integers, five ranges; all 6,000 orbits fell below 10^6', not bad, f'{bad}' if bad else '')

    head('62.3.6-62.3.8 growth after growth')
    tr, gp = R['transitions'], R['growthPoints']; ag, ao = tr['afterGrowth'], tr['afterOrdinary']
    a, b = ag['growth'] + ag['ordinary'], ao['growth'] + ao['ordinary']
    check('[data] 62.3.6 17,447 of 749,242 (2.33%) after growth, 344,831 of 2,057,614 (16.76%) after an ordinary step', (ag['growth'], a, pct(ag['growth'], a, 2), ao['growth'], b, pct(ao['growth'], b, 2)) == (17447, 749242, '2.33%', 344831, 2057614, '16.76%'))
    check('[data] 62.3.6 718,133 (95.85%) of the growth points are even; the next step grows after 1.40% of even, 23.71% of odd ones',
          gp['even']['count'] + gp['odd']['count'] == a and (gp['even']['count'], pct(gp['even']['count'], a, 2), pct(gp['even']['nextGrows'], gp['even']['count'], 2), pct(gp['odd']['nextGrows'], gp['odd']['count'], 2)) == (718133, '95.85%', '1.40%', '23.71%'))
    cof = [tuple(map(int, k.split(':'))) for k in R['oddGrowthCofactors']]; below = [(k, m) for k, m in cof if m < WP[k - 1] - 1]; above = sorted(set(cof) - set(below))
    per = Counter(k for k, _ in below)
    check('62.3.6 every recorded odd cofactor is odd with k - 1 prime factors and can grow (61.2.2)', all(m % 2 and len(factor(m)) == k - 1 and (m < D or 0 <= Rm and factor(m)[-1] * (m - D) <= Rm) for k, m in cof for Rm, D in [rem(k, m)]))
    check('62.3.6 3,092 pairs (k, m), 3,084 below the outer gap: all 1, 3, 19, 133 for k = 4 to 7 and 771 of 1,111 for k = 8; largest k 15', (len(cof), len(below), [per[k] for k in range(4, 9)], max(k for k, _ in cof)) == (3092, 3084, [1, 3, 19, 133, 771], 15), f'{len(cof)}, {len(below)}, {dict(per)}')
    check('62.3.6 the eight cofactors above the outer gap', above == [(7, 30051), (8, 511029), (8, 511515), (8, 514431), (8, 520425), (10, 224784315), (13, 6682043025), (14, 7694992305)], f'{above}')
    n = 92347148855408618792448; a = factor(n); y = f(n); q = factor(y); w = f(y)
    check('62.3.7 counterexample: Omega = 12, m = 4,608, f(n) = 7Q, f(f(n)) = Q - 7 = 18,522,374,865,677,462,828,650,751,712 > n', len(a) == 12 and n // a[-1] == 4608 and len(q) == 2 and q[0] == 7 and w == q[1] - 7 == 18522374865677462828650751712 > n, f'{y} = 7 * {q[-1]}')
    n = 4649201287203330463337548; path, e = follow(n); top = max(path); ra = [path[i + 1] / path[i] for i in range(5)]
    live = [x for x in path if x]
    cofs = [x // factor(x)[-1] for x in path[:5]]
    check('62.3.8 the start 4,649,201,287,203,330,463,337,548 = 4P climbs to 15,410,761,735,271,767,716,103,505,241,076,867 in 5 steps, 3.3e9 times the start, and reaches 0 after 21',
          factor(n)[:2] == [2, 2] and len(factor(n)) == 3 and top == path[5] == 15410761735271767716103505241076867 and f'{top / n:.1e}' == '3.3e+09' and e == 0 and len(live) == 21, f'peak {top} at step {path.index(top)}, {len(live)} steps')
    check('62.3.8 step ratios 1.25, 1/63, 1.40e6, 1/7, 8.32e5; cofactors 4,608 = 2^9 3^2 and 7,776 = 2^5 3^5 (Omega 12 and 11)',
          (f'{ra[0]:.2f}', f'{1 / ra[1]:.0f}', f'{ra[2]:.2e}', f'{1 / ra[3]:.0f}', f'{ra[4]:.2e}') == ('1.25', '63', '1.40e+06', '7', '8.32e+05') and (cofs[2], cofs[4]) == (4608, 7776) == (2 ** 9 * 9, 2 ** 5 * 3 ** 5)
          and (len(factor(path[2])), len(factor(path[4]))) == (12, 11) and factor(path[3])[0] == 7 and path[4] == path[3] // 7 - 7, f'{[f"{x:.4g}" for x in ra]}, {cofs}')


# ================================================================ 62.4
def s62_4():
    head('62.4 binary weights at large n')
    B = defaultdict(list)
    for r in csv.DictReader(open(DATA / 'binary_collapse_samples.csv', newline='')):
        B[int(r['size_exp'])].append((int(r['start']), int(r['steps_to_0']), int(r['halving_steps'])))
    sizes = (6, 9, 12, 16, 20, 24); got = []
    for e in sizes:
        s = [x[1] for x in B[e]]; got.append((f'{len(s):,}', f'{statistics.mean(s):.2f}', str(max(s))))
    check('[data] Table 62.4: starts, mean and largest steps to 0, six sizes', got == [tuple(r[1:]) for r in table('62.4')], f'{got}')
    check('62.4.1 the starts of all six samples are the explorer generator, seed 1209', all([x[0] for x in B[e]] == explorer_starts(e, len(B[e])) for e in sizes))
    bad = 0; tests = [(e, c) for e, c in ((6, 2000), (9, 2000), (12, 2000), (16, 1000), (20, 100), (24, 8))]
    for e, c in tests:
        bad += sum(g != x[1:] for g, x in zip(pool_map(bin_row, [x[0] for x in B[e][:c]]), B[e]))
    check('62.4.1 steps to 0 and halving steps recomputed: all starts to 10^12, then 1,000, 100 and 8 (all with RUNS=1)', bad == 0, f'{bad} differ')
    X, Y = [statistics.mean(math.log(math.log(x[0])) for x in B[e]) for e in sizes[1:]], [statistics.mean(x[1] for x in B[e]) for e in sizes[1:]]
    mx, my = statistics.mean(X), statistics.mean(Y); sl = sum((x - mx) * (y - my) for x, y in zip(X, Y)) / sum((x - mx) ** 2 for x in X); ic = my - sl * mx
    res = max(abs(y - ic - sl * x) for x, y in zip(X, Y))
    check('62.4.1 the means from 10^9 to 10^24 fit 2.03 + 2.45 ln ln n, residuals at most 0.06', (f'{ic:.2f}', f'{sl:.2f}') == ('2.03', '2.45') and round(res, 2) <= 0.06, f'{ic:.3f} + {sl:.3f} ln ln n, residual {res:.3f}')
    line = [2.03 + 2.45 * math.log(b * math.log(2) + 2 * math.log(2) - 1) for b in (16, 23)]
    check('62.4.1 the line gives 8.01 and 8.87 for blocks 16 and 23', [f'{x:.2f}' for x in line] == ['8.01', '8.87'], f'{line}')
    top = max(B[24], key=lambda x: x[1])
    check('62.4.1 the largest s near 10^24 is 23 at 1,320,862,233,863,294,998,632,759, followed again', top[:2] == (1320862233863294998632759, 23) and bin_row(top[0])[0] == 23)
    check('[data] 62.4.1 s(n) <= log2(n) + 1.68 (81 to 82 near 10^24) and s <= b + 2 for every sampled start', all(s <= math.log2(n) + 1.68 and s <= n.bit_length() + 1 for v in B.values() for n, s, _ in v) and [int(math.log2(10 ** 24 * c) + 1.68) for c in (1, 2)] == [81, 82])
    check('62.4.1 1/0.3889 = 2.57 and 1/0.52191 = 1.916', (f'{1 / 0.3889:.2f}', f'{1 / 0.52191:.3f}') == ('2.57', '1.916'))
    h = Counter(x[2] for x in B[24])
    check('[data] 62.4.2 halving near 10^24: 49,506, 1,517 and 24 starts need 1, 2 and 3 steps (0.047%); at most 3 in every sample, 61,047 starts', h == {1: 49506, 2: 1517, 3: 24} and pct(24, 51047) == '0.047%' and max(x[2] for v in B.values() for x in v) == 3 and sum(map(len, B.values())) == 61047, f'{dict(h)}')


# ================================================================ RUNS: the 25-digit runs, replayed
def node(args):
    return subprocess.run(['node'] + [str(a) for a in args], capture_output=True, text=True, check=True, cwd=EXPLORER).stdout


def _run4p(job):
    return node([EXPLORER / 'run_stats.js', *job]).rstrip('\n').split('\n')


def _rebuild(job):
    return node([EXPLORER / 'rebuild.js', *job]).rstrip('\n').split('\n')[1:]


def s_runs():
    head('RUNS: the 25-digit runs, replayed by the explorer engine')
    R = json.loads((DATA / 'explorer_run_4p_summary.json').read_text())
    cuts = list(range(0, 24000, 2000)) + [24000] + list(range(28423, 196423, 4000)) + [196423] + list(range(200155, 381155, 4000)) + [381155]
    parts = pool_map(_run4p, [(a, b) + (('steps',) if b <= 24000 else ()) for a, b in zip(cuts, cuts[1:])])
    S = [json.loads(p[-1]) for p in parts]
    add = lambda key: sum((Counter(s[key]) for s in S), Counter())
    ends, drop, cof = add('ends'), add('drop'), add('cofactors')
    check('62.3.2 all 381,155 starts: descents and endings', sum(s['orbits'] for s in S) == 381155 and [drop[str(i)] for i in range(1, 9)] == [0, 376061, 4416, 613, 50, 14, 1, 0] and dict(ends) == {'0': 368958, 'Z(80)': 8938, 'Z(1900)': 3259}, f'{dict(drop)}, {dict(ends)}')
    check('62.3.2 f(4P) > 4P for every start', sum(s['firstGrows'] for s in S) == 381155)
    pre = [r.split(',') for r in _rebuild(('random', 12, 'primorial', 3577))]
    check('the run has 8,260,529 steps in all', sum(s['steps'] for s in S) + sum(int(r[3]) for r in pre) == R['steps'], f"{sum(s['steps'] for s in S)} + {sum(int(r[3]) for r in pre)}")
    exp = [s for s, b in zip(S, cuts[1:]) if b <= 196423]; late = [x for s in exp for x in s['late']]
    om, cp = Counter(x[1] for x in late), Counter(x[2] for x in late)
    check('62.3.2 the first 196,423: 2,619 need 3 or more steps, by Omega(P - 2) 661, 679, 499, 347, 223, 130, 62, 12, 3, 1, 2', len(late) == 2619 and [om[k] for k in range(4, 15)] == [661, 679, 499, 347, 223, 130, 62, 12, 3, 1, 2] and min(om) == 4, f'{sorted(om.items())}')
    check('62.3.2 most frequent cofactors of P - 2: 27 (355), 45 (306), 81 (131), 135 (97), 189 (84), 225 (65)', [(int(m), c) for m, c in cp.most_common(6)] == [(27, 355), (45, 306), (81, 131), (135, 97), (189, 84), (225, 65)], f'{cp.most_common(7)}')
    check('62.3.2 210 of the 196,423 orbits used a probable-prime test', sum(s['probable'] for s in exp) == 210, f"{sum(s['probable'] for s in exp)}")
    T = [[sum(s['transitions'][i][j] for s in S) for j in (0, 1)] for i in (0, 1)]
    top = max((s['climb'] for s in S), key=lambda c: c[0])
    check('62.3.8 the largest climb of the 4P starts', top[1:] == ['4649201287203330463337548', '15410761735271767716103505241076867', 21], f'{top}')
    small = pool_map(orbit_pairs, explorer_starts(12, 3577)); odd = Counter(); gp = [[0, 0], [0, 0]]
    for t in small:
        for i, (x, y) in enumerate(t):
            if x < 10 ** 6:
                continue
            if x % 2 and y >= x:
                a = factor(x); odd[f'{len(a)}:{x // a[-1]}'] += 1
            if i + 1 < len(t) and y >= 10 ** 6:
                g = t[i + 1][1] >= y; T[y >= x][g] += 1
                if y >= x:
                    gp[x % 2][0] += 1; gp[x % 2][1] += g
    tr, G = R['transitions'], R['growthPoints']
    check('62.3.6 growth after growth, whole run: transitions, parity of growth points, 3,092 odd cofactors with their counts',
          T == [[tr['afterOrdinary']['ordinary'], tr['afterOrdinary']['growth']], [tr['afterGrowth']['ordinary'], tr['afterGrowth']['growth']]] and cof + odd == Counter(R['oddGrowthCofactors']) and
          [[gp[i][j] + sum(s[k][j] for s in S) for j in (0, 1)] for i, k in enumerate(('even', 'odd'))] == [[G[k]['count'], G[k]['nextGrows']] for k in ('even', 'odd')], f'{T}')

    orb = defaultdict(list)
    for p, b in zip(parts, cuts[1:]):
        if b <= 24000:
            for line in p[:-1]:
                j, *v = map(int, line.split(',')); orb[j].append(v)          # x, f(x), k, P, m
    F = 10 ** 6; pairs = sum(len(o) - 1 for o in orb.values())
    check('62.1.1 parity on the 491,134 consecutive pairs of the first 24,000 orbits', len(orb) == 24000 and pairs == 491134 and all((y - (P - (1 if k == 1 else factor_least(x, k, P)))) % 2 == 0 for o in orb.values() for x, y, k, P, m in o), f'{pairs:,}')
    o = [v for w in orb.values() for v in w if v[0] >= F and v[1] < v[0] and v[1] > 1]; lg = math.log
    c = [v for v in o if v[2] > 1]
    lp, ld = (statistics.fmean(t) for t in ([lg(v[3]) / lg(v[0]) for v in c], [lg(WP[v[2] - 1] - 1 or 1) / lg(v[0]) for v in c])); lf = statistics.fmean(lg(v[1]) / lg(v[0]) for v in c); al = statistics.fmean(lg(v[1]) / lg(v[0]) for v in o)
    check('62.3.5 163,034 ordinary steps from 10^6 (f > 1); 3.52% at primes; mean 0.7737; composite 0.6038 + 0.1619 = 0.7656 against 0.7655', (len(o), pct(len(o) - len(c), len(o), 2), f'{al:.4f}', f'{lp:.4f}', f'{ld:.4f}', f'{lp + ld:.4f}', f'{lf:.4f}') == (163034, '3.52%', '0.7737', '0.6038', '0.1619', '0.7656', '0.7655'),
          f'{len(o):,}, {al:.5f}, {lp:.5f}, {ld:.5f}, {lf:.5f}')
    gr, od = [0, 0], [0, 0]; aft = {(p, q): [0, 0] for p in (0, 1) for q in (0, 1)}; dg = defaultdict(lambda: [0, 0]); im = []; base = {0: [0, 0], 1: [0, 0]}
    for w in orb.values():
        for i, v in enumerate(w):
            if v[0] < F:
                continue
            ff = w[i + 1][1] if i + 1 < len(w) else 0; g = v[1] >= v[0]; t = gr if g else od; t[0] += 1; t[1] += ff >= v[0]
            if i:
                u = w[i - 1]; grew = u[1] >= u[0]; par = v[0] % 2
                if grew:
                    im.append(v)
                else:
                    d = dg[par, len(str(v[0]))]; d[0] += 1; d[1] += g
                    if u[0] >= F:
                        base[par][0] += 1; base[par][1] += g
    check('62.3.7 5,811 of 46,769 growth points (12.42%) have f(f(n)) >= n, against 4.65% of ordinary values', gr == [46769, 5811] and (pct(5811, 46769, 2), pct(od[1], od[0], 2)) == ('12.42%', '4.65%'), f'{gr}, {od}')
    check('62.3.6 after an ordinary step 2.13% of odd and 25.92% of even values grow', (pct(*base[1][::-1], 2), pct(*base[0][::-1], 2)) == ('2.13%', '25.92%'), f'{base}')
    out = {}
    for par in (1, 0):
        L = [v for v in im if v[0] % 2 == par]; q = [dg[par, len(str(v[0]))] for v in L]; q = [d[1] / d[0] for d in q if d[0]]
        out[par] = (len(L), pct(sum(v[1] >= v[0] for v in L), len(L), 2), f'{100 * statistics.fmean(q):.2f}%', len(q))
    check('62.3.6 images of growth steps: odd 1.52% of 55,129 (predicted 1.36%), even 26.87% of 2,166 (predicted 29.37%)', (out[1][:3], out[0][:3]) == ((55129, '1.52%', '1.36%'), (2166, '26.87%', '29.37%')), f'{out}')

    rows = list(csv.DictReader(open(DATA / 'random_1e24_primorial.csv', newline='')))
    got = [r.split(',') for p in pool_map(_rebuild, [('random', 24, 'primorial', a + 250, a) for a in range(0, 3000, 250)]) for r in p]
    check('62.3.3 random_1e24_primorial.csv, all 3,000 rows', [(r['start'], r['steps_to_0'], r['end'], r['growth_steps']) for r in rows] == [(g[0], g[9], g[6], g[7]) for g in got])
    want = [(r['size_exp'], r['start'], r['steps_to_0'], r['halving_steps']) for r in csv.DictReader(open(DATA / 'binary_collapse_samples.csv', newline=''))]
    jobs = [('random', e, 'binary', 2000) for e in (6, 9, 12, 16, 20)] + [('random', 24, 'binary', min(a + 2000, 51047), a) for a in range(0, 51047, 2000)]
    got = [(str(j[1]), g[0], g[9], g[10]) for j, p in zip(jobs, pool_map(_rebuild, jobs)) for g in (r.split(',') for r in p)]
    check('62.4 binary_collapse_samples.csv, all 61,047 rows', got == want)


def factor_least(x, k, P):
    """Least prime factor modulo 2 is all the parity rule needs: 2 if x is even, else an odd number."""
    return 2 if x % 2 == 0 else 1


# ================================================================ what no program here checks
NOT_CHECKED = [
    'Proofs. The script checks finite steps, tables and instances of 61.2.1-61.2.10, 61.7.1, 61.8.1, 62.1.1-62.1.4 and 62.2.1; the general statements rest on the written proofs.',
    '61.2.8 density: the asymptotic (H + o(1)) x / log x and "natural density 0" (prime number theorem). Only C*, H and the count bound are computed.',
    '61.8.3 (2)-(3) and 61.8.5 for every k: the 630 patterns with k <= 36 are computed; the extension to all k is the proof of 61.8.1.',
    '61.13 and the summary of 61.3: that the recorded runs were done twice, with sympy.factorint and with independent code.',
    '61.10.1 the literature search; 61.10.2 that A243981 and A046665 are the OEIS entries described (no network access here).',
    '61.11.1 the superseded noise floor 0.006-0.007 of the session of 8 December.',
    '61.6 permutation nulls to the last digit: the shuffles\' generator is not recorded. FULL=1 repeats them with fresh shuffles.',
    '62.3.4 the Dickman law as the limit for random n (a cited theorem); only its two constants are computed.',
    '62.4.1 theta over the 55,944 exported steps (0.6998 and 0.3889): the exported step file is not in the repository.',
    '62.3.1 and 61.13 running times; 62.3.2 that 196,423 was the number of exported rows.',
    '61.12 and 62.5: the open statements themselves.',
]

# ================================================================ run
if __name__ == '__main__':
    print(f'every start below 2^{N.bit_length() - 1}, {CPUS} processes' + (', FULL' if FULL else '') + (', RUNS' if RUNS else ''), flush=True)
    PRIMES = [p for p in range(2, N22) if SPF[p] == p]
    (IMG, LAND, OMEGA, STEPS, MASK, SEG, TWIN, OTHER), _, TOP22 = run_census(f, 0, N22, kinds=True)
    if FULL:
        for lo_ in (N22, 1 << 24):
            part, PEAKS25, top_ = run_census(f, lo_, 4 * N22 if lo_ == N22 else N, size=1 << 17)
            for o_, p_ in zip((IMG, LAND, OMEGA, STEPS), part):
                o_.extend(p_)
            if lo_ == N22:
                TOP24 = max(TOP22, top_)
            else:
                TOP25 = top_
            del part
            head(f'  census to 2^{len(IMG).bit_length() - 1}')
    FATE, CYC = fates(LAND)
    only = os.environ.get('ONLY', '')
    for fn in (s61_1, s61_2, s61_3, s61_4, s61_5, s61_6, s61_7, s61_8, s61_9, s62_1, s62_3, s62_4) + ((s_runs,) if RUNS else ()):
        if re.match(only, fn.__name__):
            fn()
    print('\nNot checked by this program:')
    for s_ in NOT_CHECKED:
        print('  -', s_)
    if DIFFS:
        print(f'\nRecorded figures that do not reproduce ({len(DIFFS)}):')
        for w_, a_, b_ in DIFFS:
            print(f'  - {w_}: recorded {a_}; recomputed {b_}')
    print(f'\n{NCHECK[0] - len(FAILS)} of {NCHECK[0]} checks hold' + (f', {len(DIFFS)} of them recording a difference from the text' if DIFFS else '') + f' ({time.time() - T0:.0f}s)' + (f'; PLANT={PLANT}' if PLANT else ''))
    sys.exit(1 if FAILS else 0)
