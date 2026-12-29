"""Computation 63.4.1 (Open 62.5(1)): descent under capped primorial weights, one doubling range at a time.

By Lemma 62.1.3 it is enough to show that every v in G = {n : f(n) >= n} in the range has an iterate below v; this
program follows every start in the range (members of G and the rest) until an iterate falls below the start.
Standard library plus numpy for the sieve. Caps: 3,000 steps and 10^40, as in 62.6; reaching either is reported.
Usage: python3 scripts/kaprekar_descent.py LO_EXP HI_EXP   (default 25 26); compares the result with research/kaprekar/data/descent_2p{LO}_2p{HI}.json if that file exists
(exit 1 on any difference), and otherwise writes it to the current folder. Run 24 25 reproduces Computation 62.3.1 (13,847,677 starts descend at the first step). Times on one core:
about 80 s for 24 25, 160 s for 25 26, 330 s for 26 27, 670 s for 27 28 (the last needs about 1 GB for the sieve).
"""
import math, random, sys, time, json
from pathlib import Path
from array import array
import numpy as np

LO = 1 << int(sys.argv[1]) if len(sys.argv) > 1 else 1 << 25
HI = 1 << int(sys.argv[2]) if len(sys.argv) > 2 else 1 << 26
W = [1, 2, 6, 30, 210, 2310, 30030, 510510, 9699690, 223092870, 6469693230]
Wt = lambda i: W[i] if i < 10 else W[10]

t0 = time.time()
s = np.zeros(HI, dtype=np.int32)
for p in range(2, math.isqrt(HI) + 1):
    if s[p] == 0:
        v = s[p * p::p]; v[v == 0] = p; s[p * p::p] = v
z = np.nonzero(s == 0)[0]; s[z] = z
spf = array('i', s.tobytes()); del s, z
print(f'sieve {time.time() - t0:.0f}s', flush=True)

BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)


def is_prime(n):
    if n < HI:
        return spf[n] == n
    for p in BASES:
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2; r += 1
    for a in BASES:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True   # exact below 3.3e24; values above that are flagged (cap check)


def rho(n):
    if n % 2 == 0:
        return 2
    while True:
        y, c, m, g, r, q = random.randrange(1, n), random.randrange(1, n), 128, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n; q = q * abs(x - y) % n
                g = math.gcd(q, n); k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n; g = math.gcd(abs(x - ys), n)
        if g != n:
            return g


def factor(n):
    out, st = [], [n]
    while st:
        n = st.pop()
        if n == 1:
            continue
        if n < HI:
            while n > 1:
                p = spf[n]; out.append(p); n //= p
        elif is_prime(n):
            out.append(n)
        else:
            d = rho(n); st += [d, n // d]
    out.sort()
    return out


def f(n):
    if n < 2:
        return 0
    a = factor(n)
    if len(a) == 1:
        a = [1, a[0]]
    k = len(a)
    return sum((a[k - j] - a[j - 1]) * (Wt(k - j) - Wt(j - 1)) for j in range(1, k // 2 + 1))


random.seed(2026)
assert (f(1296), f(44), f(24), f(80), f(627)) == (543021, 45, 29, 627, 80)
first_step = 0; gcount = 0; maxsteps = (0, None); maxval = (0, None); capped = []
hist = {}
for n in range(LO, HI):
    x = f(n); r = 1
    if x >= n:
        gcount += 1
    while x >= n:
        x = f(x); r += 1
        if r > 3000 or x > 10 ** 40:
            capped.append(n); break
        if x > maxval[0]:
            maxval = (x, n)
    hist[r] = hist.get(r, 0) + 1
    if r > maxsteps[0]:
        maxsteps = (r, n)
    if (n - LO) % (1 << 22) == 0 and n > LO:
        print(f'{n - LO:,} done, {time.time() - t0:.0f}s', flush=True)
res = dict(range=[LO, HI], starts=HI - LO, growth_set=gcount, steps_to_first_lower=dict(sorted(hist.items())),
           max_steps=maxsteps, largest_value=[str(maxval[0]), maxval[1]], capped=capped, seconds=round(time.time() - t0))
print(json.dumps(res, indent=1))
name = f'descent_2p{LO.bit_length() - 1}_2p{HI.bit_length() - 1}.json'
stored = Path(__file__).resolve().parents[1] / 'research' / 'kaprekar' / 'data' / name
ok = not capped
if stored.exists():   # compare with the recorded run (62.3.1 stores the histogram as steps_hist)
    rec = json.loads(stored.read_text())
    want = rec.get('steps_to_first_lower', rec.get('steps_hist'))
    got = {str(k): v for k, v in sorted(hist.items())}
    same = want == got
    print(f"[{'PASS' if same else 'FAIL'}] steps to the first lower iterate agree with research/kaprekar/data/{name}")
    ok &= same
else:
    json.dump(res, open(name, 'w'), indent=1)
    print(f'wrote {name}')
print(f"[{'PASS' if ok else 'FAIL'}] every start in [2^{LO.bit_length() - 1}, 2^{HI.bit_length() - 1}) has an iterate below itself, no cap reached")
sys.exit(0 if ok else 1)
