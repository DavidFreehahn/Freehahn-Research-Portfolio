#!/usr/bin/env python3
"""Frame shapes of SL2(25) = Aut_Z[alpha](Lambda', R_s) and of its Galois-twisted coset (Master 12, Computation 39.5).

Exploration with numpy, not in CI. The generators, sigma' and the group order 15600 are certified by
scripts/co1_maximal.py (39.4); this script reads its embedded data, rebuilds the group, and prints the frame shape of
every element against the Co0 table of Duncan & Mack-Crane (arXiv:1409.3829, Tables 1 and 2, as transcribed in
scripts/s_to_monster.py). Exact integer matrices throughout; about 10 seconds.

    python3 research/nebe72/lambda_prime_frames.py
"""
import ast
import json
import pathlib
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
t0 = time.time()

# ---- data from the certificates ----
src = (ROOT / 'scripts' / 'co1_maximal.py').read_text()
DATA = json.loads(next(l for l in src.splitlines() if l.startswith('DATA = '))[len('DATA = '):])
tab = (ROOT / 'scripts' / 's_to_monster.py').read_text()


def literal(name):
    tree = ast.parse(tab)
    for node in tree.body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', None) == name:
            return ast.literal_eval(node.value)


def parse_frame(sv):
    num, _, den = sv.partition('/')
    d = {}
    for part, sg in ((num, 1), (den, -1)):
        for tok in part.split():
            k, _, e = tok.partition('^')
            d[int(k)] = d.get(int(k), 0) + sg * int(e or 1)
    return tuple(sorted((k, v) for k, v in d.items() if v))


CO0 = {}
for line in literal('T1').strip().splitlines():
    c0, c1, fr = line.split(None, 2)
    CO0[parse_frame(fr)] = (c0, c1)
MON = dict(x.split() for x in literal('T2').replace('\n', '').split(';'))
assert len(CO0) == 160

# Monster classes reached by H = (PSL2(7) x 2.A7):2 on Lambda_O (Computations 37.5 and 38.4)
H_MONSTER = set('2B 3B 4C 4D 5B 6B 6C 6D 6E 6F 7B 8F 10C 10D 10E 12B 12E 12F 12G 12H 12J 14B 14C 15D 20C 20F 21B 21D '
                '24J 28C 28D 30E 35B 42B 42C 42D 56BC 70B 84B 8D 20E 24F 24G 24H 40CD 60F'.split())
assert len(H_MONSTER) == 46

# ---- the group ----
gens = [np.array(g, dtype=np.int64) for g in DATA['LP_gens']]
sig = np.array(DATA['LP_sigma'], dtype=np.int64)
I = np.eye(24, dtype=np.int64)
key = lambda M: M.tobytes()
S = {key(I): I}
frontier = [I]
while frontier:
    nxt = []
    for x in frontier:
        for g in gens:
            y = x @ g
            k = key(y)
            if k not in S:
                S[k] = y
                nxt.append(y)
    frontier = nxt
G = list(S.values())
assert len(G) == 15600 and key(-I) in S
assert (sig @ sig == I).all() and all(key(sig @ g @ sig) in S for g in gens)
coset = [sig @ g for g in G]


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


def frame(M):
    """Order and frame shape: tr(M^d) = sum over k | d of k a_k, inverted by Moebius."""
    tr, P, proj = [None], I, None
    while True:
        P = P @ M
        tr.append(int(np.trace(P)))
        if proj is None and ((P == I).all() or (P == -I).all()):
            proj = len(tr) - 1                       # order of the image in Co1
        if (P == I).all():
            break
    n = len(tr) - 1
    a = {}
    for k in range(1, n + 1):
        if n % k == 0:
            s_ = sum(mobius(k // d) * tr[d] for d in range(1, k + 1) if k % d == 0)
            assert s_ % k == 0
            if s_:
                a[k] = s_ // k
    f = tuple(sorted(a.items()))
    assert sum(k * v for k, v in f) == 24
    return n, f, proj


fmt = lambda f: ' '.join(f'{k}^{v}' for k, v in f if v > 0) + ('/' + ' '.join(f'{k}^{-v}' for k, v in f if v < 0) if any(v < 0 for _, v in f) else '')
all_mon = set()
for name, elems in (("Aut_Z[alpha](Lambda', R_s) = SL2(25)", G), ("the coset sigma' SL2(25)", coset)):
    FS, orders, porders = {}, {}, {}
    for g in elems:
        n, f, pn = frame(g)
        FS.setdefault(f, [n, 0])[1] += 1
        orders[n] = orders.get(n, 0) + 1
        porders[pn] = porders.get(pn, 0) + 1
    print(f"\n{name}: {len(elems)} elements; orders {dict(sorted(orders.items()))}; {len(FS)} frame shapes")
    print(f"  image in Co1: {len(elems) // 2} elements, orders {dict(sorted((k, v // 2) for k, v in porders.items()))}")
    print(f"  {'order':>5}  {'frame shape':<34} {'elements':>8}  Co0    Co1    Monster")
    for f, (n, c) in sorted(FS.items(), key=lambda kv: (kv[1][0], fmt(kv[0]))):
        c0, c1 = CO0.get(f, ('MISSING', '-'))
        m = MON.get(c0, '')
        all_mon |= {m} - {''}
        new = ' (new)' if m and m not in H_MONSTER else ''
        print(f"  {n:>5}  {fmt(f):<34} {c:>8}  {c0:<6} {c1:<6} {m}{new}")

print("\nCompare research/nebe72/l2_25_cosets.py: the outer coset of PSigmaL2(25) has orders {2: 130, 4: 1950, 6: 2600, 10: 3120}.")
print(f"Monster classes reached here: {len(all_mon)}; not reached by H: {sorted(all_mon - H_MONSTER)}; "
      f"union with H: {len(all_mon | H_MONSTER)}  ({time.time() - t0:.0f} s)")
