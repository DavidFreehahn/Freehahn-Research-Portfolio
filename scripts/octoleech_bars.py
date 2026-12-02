#!/usr/bin/env python3
"""octoleech_bars.py -- the conjugation bar in the octonionic Leech construction (Master 12, 26.8).

Lambda(P, Q) = {(x,y,z) in L^3 : x+y, y+z, z+x in P ; x+y+z in Q},  norm N = (1/2)(|x|^2+|y|^2+|z|^2),
with L, s as in Supplement 23 (Wilson's coordinates, i_t i_{t+1} = i_{t+3}).

  P = Ls,  Q = L s-bar  ->  0 vectors of norm 2   (the Leech lattice)
  P = Q = Ls            -> 720 vectors of norm 2, three orthogonal blocks of 240, one per slot:
                           the lattice is Ls x Ls x Ls = E8 + E8 + E8.
Exact rational arithmetic, standard library only, about a minute. Exit 0 iff all checks pass.
"""
import itertools
import sys
from fractions import Fraction as F
from collections import Counter

T = {}
for i in range(8):
    T[(0, i)] = (1, i)
    T[(i, 0)] = (1, i)
for i in range(1, 8):
    T[(i, i)] = (-1, 0)
for t in range(7):
    a, b, c = [1 + (t + k) % 7 for k in (0, 1, 3)]
    for x, y, z in [(a, b, c), (b, c, a), (c, a, b)]:
        T[(x, y)] = (1, z)
        T[(y, x)] = (-1, z)


def om(u, v):
    r = [F(0)] * 8
    for i in range(8):
        if u[i]:
            for j in range(8):
                if v[j]:
                    sg, k = T[(i, j)]
                    r[k] += sg * u[i] * v[j]
    return r


def inL(x):
    if all(c.denominator == 1 for c in x):
        return sum(x) % 2 == 0
    if all(c.denominator == 2 for c in x):
        return sum(x) % 2 == 1
    return False


h = F(1, 2)
s = [F(-1, 2)] + [h] * 7
sb = [F(-1, 2)] + [-h] * 7
inLs = lambda y: inL([c / 2 for c in om(y, sb)])     # y in Ls    iff  (1/2) y s-bar in L
inLsb = lambda y: inL([c / 2 for c in om(y, s)])     # y in Ls-bar iff (1/2) y s in L


def gen(target):
    out = []
    for v in itertools.product(range(-2, 3), repeat=8):
        if sum(c * c for c in v) == target and sum(v) % 2 == 0:
            out.append([F(c) for c in v])
    for v in itertools.product((-3, -1, 1, 3), repeat=8):
        w = [F(c, 2) for c in v]
        if sum(c * c for c in w) == target and sum(w) % 2 == 1:
            out.append(w)
    return out


L2, L4, Z = gen(2), gen(4), [F(0)] * 8
add = lambda a, b: [p + q for p, q in zip(a, b)]
ok = True


def check(label, got, want):
    global ok
    good = got == want
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] {label}: {got}")


check("L has 240 vectors of |x|^2 = 2 and 2160 of |x|^2 = 4", (len(L2), len(L4)), (240, 2160))


def norm2(pair, trip):
    """All (x,y,z) with N = 2, i.e. |x|^2+|y|^2+|z|^2 = 4: one slot of |.|^2 = 4, or two of |.|^2 = 2."""
    good = lambda x, y, z: pair(add(x, y)) and pair(add(y, z)) and pair(add(z, x)) and trip(add(add(x, y), z))
    out = []
    for v in L4:
        for pos in range(3):
            t = [Z, Z, Z]
            t[pos] = v
            if good(*t):
                out.append(t)
    for a in L2:
        for b in L2:
            for p, q in ((0, 1), (1, 2), (0, 2)):
                t = [Z, Z, Z]
                t[p], t[q] = a, b
                if good(*t):
                    out.append(t)
    return out


leech = norm2(inLs, inLsb)
check("opposite bars (Ls, L s-bar): vectors of norm 2", len(leech), 0)
same = norm2(inLs, inLs)
check("same bar (Ls, Ls): vectors of norm 2", len(same), 720)
check("same bar: support of each root", sorted(Counter(tuple(any(c for c in part) for part in t) for t in same).items()),
      [((False, False, True), 240), ((False, True, False), 240), ((True, False, False), 240)])
vec = [sum(t, []) for t in same]
cross = sum(1 for i in range(len(vec)) for j in range(i + 1, len(vec))
            if same[i].index(next(p for p in same[i] if any(p))) != same[j].index(next(p for p in same[j] if any(p)))
            and sum(a * b for a, b in zip(vec[i], vec[j])) != 0)
check("same bar: roots in different slots are orthogonal", cross, 0)
check("same bar: every root slot lies in Ls (so Lambda = Ls x Ls x Ls)", all(inLs(p) for t in same for p in t), True)
print("\nCERTIFIED: same bar gives E8+E8+E8, opposite bars give Leech (no roots)" if ok else "\nNOT CERTIFIED")
sys.exit(0 if ok else 1)
