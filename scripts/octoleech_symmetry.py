#!/usr/bin/env python3
"""Native symmetries of the octonionic Leech lattice (Registry 66, Supplement 23).

Standard library only. Exit code 0 means every check passed.

Setup (Wilson's conventions). Basis 1 = i_inf, i_0..i_6 with i_t i_{t+1} = i_{t+3}.
L = { x in Z^8 : sum even }  u  { x in (Z+1/2)^8 : sum odd }   (an E8 lattice; its 240
roots are the norm-2 vectors). s = 1/2(-1 + i_0 + ... + i_6).
Lambda_O = { (x,y,z) in L^3 : x+y, y+z, z+x in Ls ; x+y+z in L s-bar }.

Claim. The maps g = G1/2 and g = G2/2 below are orthogonal, fix L, Ls and L s-bar, and so
(by linearity of the three conditions) (x,y,z) -> (g x, g y, g z) fixes Lambda_O. They
generate a group H of order 40320 with centre {+1,-1}: H = 2.A8, acting on Ls/2L as GL4(2).
Run with --order to regenerate H by closure (about a minute).
"""
import sys
from fractions import Fraction as Fr
from itertools import combinations, product

T = {}
for i in range(8):
    T[(0, i)] = (1, i); T[(i, 0)] = (1, i)
for i in range(1, 8):
    T[(i, i)] = (-1, 0)
for t in range(7):
    a, b, c = [1 + (t + k) % 7 for k in (0, 1, 3)]
    for x, y, z in ((a, b, c), (b, c, a), (c, a, b)):
        T[(x, y)] = (1, z); T[(y, x)] = (-1, z)


def mul(u, v):
    r = [Fr(0)] * 8
    for i in range(8):
        if u[i]:
            for j in range(8):
                if v[j]:
                    sg, k = T[(i, j)]
                    r[k] += sg * u[i] * v[j]
    return r


def conj(u):
    return [u[0]] + [-c for c in u[1:]]


def in_L(x):
    if all(c.denominator == 1 for c in x):
        return sum(x) % 2 == 0
    if all(c.denominator == 2 for c in x):
        return sum(x) % 2 == 1
    return False


s = [Fr(-1, 2)] + [Fr(1, 2)] * 7
sb = conj(s)
in_Ls = lambda y: in_L([c / 2 for c in mul(y, sb)])     # y in Ls  iff  y s-bar / 2 in L  (s s-bar = 2)
in_Lsb = lambda y: in_L([c / 2 for c in mul(y, s)])

roots = []
for i, j in combinations(range(8), 2):
    for a, b in product((1, -1), repeat=2):
        v = [Fr(0)] * 8; v[i] = Fr(a); v[j] = Fr(b); roots.append(v)
for sg in product((1, -1), repeat=8):
    v = [Fr(x, 2) for x in sg]
    if in_L(v):
        roots.append(v)

G1 = [[1, 1, 0, -1, 0, 0, 0, -1], [1, -1, 0, -1, 0, 0, 0, 1], [0, 0, 1, 0, 1, -1, 1, 0], [0, 0, -1, 0, 1, -1, -1, 0],
      [0, 0, -1, 0, 1, 1, 1, 0], [-1, 1, 0, -1, 0, 0, 0, 1], [1, 1, 0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 1, 1, -1, 0]]
G2 = [[1, 0, 0, -1, 1, 0, 1, 0], [1, 0, 0, -1, -1, 0, -1, 0], [0, -1, -1, 0, 0, -1, 0, -1], [-1, 0, 0, -1, -1, 0, 1, 0],
      [0, -1, 1, 0, 0, 1, 0, -1], [0, 1, 1, 0, 0, -1, 0, -1], [0, -1, 1, 0, 0, -1, 0, 1], [-1, 0, 0, -1, 1, 0, -1, 0]]


def apply(G, v):
    return [sum(Fr(G[i][j], 2) * v[j] for j in range(8)) for i in range(8)]


def check(G, name):
    orth = all(sum(G[k][i] * G[k][j] for k in range(8)) == (4 if i == j else 0) for i in range(8) for j in range(8))
    fixL = all(in_L(apply(G, r)) for r in roots)
    fixLs = all(in_Ls(apply(G, mul(r, s))) for r in roots)
    fixLsb = all(in_Lsb(apply(G, mul(r, sb))) for r in roots)
    print(f"{name}: orthogonal {orth} | fixes L {fixL} | fixes Ls {fixLs} | fixes L s-bar {fixLsb}")
    return orth and fixL and fixLs and fixLsb


def order_of_group(gens):
    def mm(A, B):  # A, B are 2g as integer matrices; returns 2(gh)
        out = []
        for i in range(8):
            row = []
            for j in range(8):
                t = sum(A[i][k] * B[k][j] for k in range(8))
                if t % 2:
                    raise ArithmeticError(f"product of doubled matrices is not doubled-integral: {t}")
                row.append(t // 2)
            out.append(tuple(row))
        return tuple(out)
    I = tuple(tuple(2 if i == j else 0 for j in range(8)) for i in range(8))
    gs = [tuple(map(tuple, g)) for g in gens]
    seen = {I}; frontier = [I]
    while frontier:
        nxt = []
        for g in frontier:
            for h in gs:
                x = mm(g, h)
                if x not in seen:
                    seen.add(x); nxt.append(x)
        frontier = nxt
    neg = tuple(tuple(-2 if i == j else 0 for j in range(8)) for i in range(8))
    centre = [g for g in seen if all(mm(g, h) == mm(h, g) for h in gs)]
    return len(seen), len(centre), neg in seen


def main():
    print("roots of L:", len(roots), "| s in L:", in_L(s), "| s-bar in R (not in L), as in Wilson:", not in_L(sb))
    ok = check(G1, "G1/2") and check(G2, "G2/2")
    if "--order" in sys.argv:
        n, z, neg = order_of_group([G1, G2])
        print("|H| =", n, "| centre size", z, "| -1 in H:", neg)
        ok = ok and n == 40320 and z == 2
    print("CERTIFIED: diagonal action fixes Lambda_O" if ok else "NOT CERTIFIED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
