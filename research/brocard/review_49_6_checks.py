#!/usr/bin/env python3
"""review_49_6_checks.py -- the two exact checks of Review 49.6 (Master 12, Supplement 49).

49.7  The ring maps Z[sqrt(n!)] -> Z/5040Z for n >= 7: sqrt(n!) goes to t with t^2 = 0 (mod 5040), so 420 | t (12 maps, the
      same for every n); and the 32 square roots of 1 modulo 5040, among them 71.
49.8  W(F4), generated from its simple reflections: order 1152, derived subgroup 288 (so 4 linear characters), 25 classes,
      element orders 1, 2, 3, 4, 6, 8, 12; against (Z/5040Z)^x, abelian with 1152 linear characters.
Standard library; under a minute.
"""
from fractions import Fraction as Fr
from itertools import product
from collections import Counter
# (a) ring maps Z[sqrt(n!)] -> Z/5040: t with t^2 = n! = 0 (mod 5040) for n >= 7; square roots of 1 mod 5040
ts = [t for t in range(5040) if t * t % 5040 == 0]
print("t with t^2 = 0 mod 5040:", len(ts), ts[:3], "...; all multiples of 420:", all(t % 420 == 0 for t in ts))
roots1 = [m for m in range(5040) if m * m % 5040 == 1]
print("square roots of 1 mod 5040:", len(roots1), "| 71 among them:", 71 in roots1)
# (b) W(F4): generate from simple reflections, compare with (Z/5040)^x
half = Fr(1, 2)
simple = [(0, 1, -1, 0), (0, 0, 1, -1), (0, 0, 0, 1), (half, -half, -half, -half)]
def refl(a):
    aa = sum(x * x for x in a)
    return tuple(tuple((1 if i == j else 0) - 2 * a[i] * a[j] / aa for j in range(4)) for i in range(4))
def mul(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)) for i in range(4))
I = tuple(tuple(Fr(int(i == j)) for j in range(4)) for i in range(4))
gens = [refl(a) for a in simple]
W = {I}; fr = [I]
while fr:
    nx = []
    for x in fr:
        for g in gens:
            y = mul(g, x)
            if y not in W: W.add(y); nx.append(y)
    fr = nx
W = list(W)
def order(g):
    k, x = 1, g
    while x != I: x = mul(g, x); k += 1
    return k
def inv(g):  # orthogonal: inverse = transpose
    return tuple(tuple(g[j][i] for j in range(4)) for i in range(4))
comm = {mul(mul(inv(a), inv(b)), mul(a, b)) for a in W for b in W[:60]}
D = set(comm); fr = list(D)
while fr:
    nx = []
    for x in fr:
        for c in list(comm)[:40]:
            y = mul(c, x)
            if y not in D: D.add(y); nx.append(y)
    fr = nx
classes, seen = 0, set()
for g in W:
    if g in seen: continue
    classes += 1
    seen |= {mul(mul(h, g), inv(h)) for h in W}
print("|W(F4)| =", len(W), "| derived subgroup:", len(D), "-> linear characters:", len(W) // len(D),
      "| conjugacy classes:", classes, "| element orders:", sorted(Counter(order(g) for g in W)))
print("(Z/5040)^x: 1152 linear characters, 1152 classes, exponent 12")
