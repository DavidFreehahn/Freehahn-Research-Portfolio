#!/usr/bin/env python3
"""lab_observations.py -- Supplement 30 (Master 12): what the Freehahn Lab showed, certified in exact arithmetic.

Wilson's octonions (real part first, then i_0..i_6; rule i_t i_{t+1} = i_{t+3}); L = E8 in Wilson's coordinates;
s = (-1 + i_0 + ... + i_6)/2; D8 = L meet Z^8 (integer vectors with even sum). Form on triples <x,y> = (1/2) sum x.y.

30.1  Products of sublattices.  L.L in L;  L.(L s-bar) in L s-bar;  L.D8 in L s-bar;  (L s-bar).L in 2L;  D8.L in D8.
30.2  Root products.  For roots a, b of L: ab is always in L; ab lies in L s-bar exactly when b lies in D8 (112 of the
      240 roots, for every a), and ab lies in L s for exactly 16 roots b, for every a. Hence 7/15 and 1/15 of all
      57,600 ordered products.
30.3  The two Leech lattices, side by side.  The 24 x 24 bases below span Lambda_O and Lambda' (Supplement 29); each
      has 196560 minimal vectors; they share 12240. Slot-norm shapes: 3 for Lambda_O, 23 for Lambda'.
30.4  Characters.  x -> (<x,y1>, <x,y2>) mod Z maps Lambda_O onto (Z/4)^2 with kernel M = Lambda_O meet Lambda'.
      Its minimal vectors are equidistributed off the kernel: 12240 in class 0, exactly 12288 in each other class.
30.5  How s acts.  On Lambda_O/M: x s = -2x and x s-bar = x, so Lambda_O s^2 lies in M. On Lambda'/M the roles swap:
      x s = x, x s-bar = -2x, so Lambda' s-bar^2 lies in M. (Correction 29.4.1: the quotient killed by s-bar^2 is
      Lambda'/M, not Lambda_O/M; the two lattices differ at both primes over 2, which duality pairs.)
30.6  Symmetric images.  Slot permutations, slot sign changes and the index cycle i_t -> i_{t+1} (336 maps) preserve
      Lambda_O and commute with x -> xs and with Wilson's rule. Only +-1 fixes Lambda', so they carry it to 168
      distinct Leech lattices, each of type no. 1, each giving an extremal W(.) in rank 72.

Standard library only; exact integer/rational arithmetic (floats only to steer the short-vector search; every
vector found is re-checked exactly). Exit code 0 iff every check passes.
"""
import itertools
import math
import sys
from fractions import Fraction as F

ok = True


def check(label, got, want=True):
    global ok
    good = got == want
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] {label}: {got}")


# ---------------- octonions in Wilson's coordinates ----------------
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
    r = [0] * 8
    for i in range(8):
        if u[i]:
            for j in range(8):
                if v[j]:
                    sg, k = T[(i, j)]
                    r[k] += sg * u[i] * v[j]
    return r


def inL(x):
    x = [F(c) for c in x]
    if all(c.denominator == 1 for c in x):
        return sum(x) % 2 == 0
    if all(c.denominator == 2 for c in x):
        return sum(x) % 2 == 1
    return False


h = F(1, 2)
s = [-h] + [h] * 7
sb = [-h] * 8
inLs = lambda v: inL([F(q) / 2 for q in om(v, sb)])     # v in L s     iff (v s-bar)/2 in L
inLsb = lambda v: inL([F(q) / 2 for q in om(v, s)])     # v in L s-bar iff (v s)/2 in L
inD8 = lambda v: all(F(c).denominator == 1 for c in v) and sum(v) % 2 == 0
in2L = lambda v: inL([F(c) / 2 for c in v])

ROOTS = []
for v in itertools.product(range(-1, 2), repeat=8):
    if sum(c * c for c in v) == 2 and sum(v) % 2 == 0:
        ROOTS.append([F(c) for c in v])
for v in itertools.product((-1, 1), repeat=8):
    w = [F(c, 2) for c in v]
    if sum(w) % 2 == 1:
        ROOTS.append(w)
check("L has 240 roots", len(ROOTS), 240)

# ---------------- 30.1 products of sublattices (bilinear: spanning sets suffice) ----------------
D8S = []
for i in range(7):
    v = [F(0)] * 8
    v[i], v[i + 1] = F(1), F(-1)
    D8S.append(v)
D8S.append([F(0)] * 6 + [F(1), F(1)])
LSPAN = D8S + [next(r for r in ROOTS if r[0].denominator == 2)]          # D8 has index 2 in L
SPAN = {"L": LSPAN, "Ls": [om(x, s) for x in LSPAN], "Lsb": [om(x, sb) for x in LSPAN], "D8": D8S}
TEST = {"L": inL, "Ls": inLs, "Lsb": inLsb, "D8": inD8, "2L": in2L}
check("spanning sets lie in their lattices", all(TEST[k](v) for k in SPAN for v in SPAN[k]))


def prod_in(X, Y, Z):
    return all(TEST[Z](om(x, y)) for x in SPAN[X] for y in SPAN[Y])


check("30.1 L.L in L (Wilson's L is closed under multiplication; 1 is not in L)", (prod_in("L", "L", "L"), inL([1] + [0] * 7)), (True, False))
check("30.1 L.(L s-bar) in L s-bar and L.D8 in L s-bar", (prod_in("L", "Lsb", "Lsb"), prod_in("L", "D8", "Lsb")), (True, True))
check("30.1 (L s-bar).L in 2L and D8.L in D8", (prod_in("Lsb", "L", "2L"), prod_in("D8", "L", "D8")), (True, True))
check("30.1 L.L is not inside L s or L s-bar; L.(L s) is not inside L s", (prod_in("L", "L", "Ls"), prod_in("L", "L", "Lsb"), prod_in("L", "Ls", "Ls")), (False, False, False))

# ---------------- 30.2 root products ----------------
allL = sbD8 = True
per_a_ls, per_a_lsb = set(), set()
tot_ls = tot_lsb = 0
for a in ROOTS:
    n_ls = n_lsb = 0
    for b in ROOTS:
        p = om(a, b)
        allL &= inL(p)
        x_lsb = inLsb(p)
        sbD8 &= (x_lsb == inD8(b))
        n_lsb += x_lsb
        n_ls += inLs(p)
    per_a_ls.add(n_ls)
    per_a_lsb.add(n_lsb)
    tot_ls += n_ls
    tot_lsb += n_lsb
check("30.2 all 57600 products ab of roots lie in L", allL)
check("30.2 ab in L s-bar  <=>  b in D8 (every pair)", sbD8)
check("30.2 per root a: #b with ab in L s-bar, #b with ab in L s", (sorted(per_a_lsb), sorted(per_a_ls)), ([112], [16]))
check("30.2 totals (L s-bar, L s) = (7/15, 1/15) of 57600", (tot_lsb, tot_ls, F(tot_lsb, 57600), F(tot_ls, 57600)), (26880, 3840, F(7, 15), F(1, 15)))

# ---------------- 30.3 the two Leech lattices ----------------
# LLL-reduced bases (rows; coordinates times 8; slots x | y | z, each real part first).
B_O = [[-4,4,-4,-4,-4,-12,-4,4,-4,4,-4,-4,-4,-12,-4,4,0,0,0,0,0,0,0,0],[0,-8,8,0,0,8,0,-8,0,0,0,0,-8,8,0,0,0,0,0,0,8,-8,0,0],[12,-4,-4,-4,4,4,4,-4,4,-4,4,4,4,4,4,4,0,0,0,0,0,8,0,-8],[0,8,0,0,-8,0,-8,8,0,0,0,0,0,-8,0,8,0,0,0,0,0,8,0,-8],[-12,-4,4,4,-4,4,-4,4,4,4,-4,-4,-4,-4,-4,4,0,0,-8,0,8,0,0,0],[8,8,-8,-8,8,-8,8,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[-12,-4,4,4,4,-4,4,-4,-4,4,-4,-4,-4,-12,-4,4,0,0,0,0,0,0,0,0],[8,0,0,8,0,8,0,-8,8,0,0,0,8,0,0,0,0,0,-8,0,0,8,0,0],[-8,-8,8,8,8,8,-8,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[4,-4,4,4,-4,-12,-4,4,4,4,-4,-4,-4,-4,-4,4,0,0,-8,0,8,0,0,0],[0,0,0,0,-8,-8,8,8,-8,0,0,0,0,-8,0,0,0,0,8,0,-8,0,0,0],[-4,4,-4,12,-4,4,-4,4,4,-4,4,4,4,12,4,-4,0,0,0,0,0,0,0,0],[4,4,-4,-4,4,-4,-4,-4,-8,0,0,0,8,-8,0,-8,-4,-4,4,4,-4,4,4,4],[-4,-4,4,4,4,12,-4,-4,-4,-4,-4,4,4,4,4,4,0,0,0,0,8,0,0,-8],[0,0,-8,0,0,-8,8,8,0,0,0,0,0,0,0,0,0,0,-8,0,0,8,8,-8],[0,-8,0,0,8,8,0,-8,4,4,4,4,-4,4,4,4,-4,4,4,4,4,4,-4,-4],[0,0,8,8,0,8,0,8,0,8,0,0,0,0,0,-8,0,0,-8,0,8,0,0,0],[0,8,0,0,0,-8,-8,8,0,0,0,0,-8,0,0,8,0,-8,8,0,0,0,0,0],[-4,4,-4,4,4,4,4,-4,8,0,0,0,8,8,0,-8,4,-4,4,-4,-4,-4,-4,4],[-4,12,-4,4,-4,4,-4,4,-4,-4,-4,-4,4,-4,-4,-4,0,0,-8,0,0,8,0,0],[-4,4,-4,-4,-4,-4,-12,4,0,0,0,0,0,-8,8,0,-4,-4,4,4,-4,4,4,4],[4,-4,-4,4,12,-4,4,-4,0,0,8,0,8,0,0,0,4,4,4,-4,-4,4,4,-4],[0,0,-8,-8,0,-8,8,0,-4,-4,-4,4,4,-4,4,-4,4,-4,4,4,-4,4,4,-4],[-4,12,-4,-4,-4,-4,-4,4,4,4,-4,4,4,-4,-4,4,0,0,-8,-8,0,0,0,0]]
B_P = [[0,0,0,0,0,0,0,0,0,-8,0,0,-8,8,8,0,0,8,0,0,-8,8,-8,0],[0,0,0,0,0,0,0,0,-8,-8,-8,-8,-8,8,8,8,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,4,4,4,12,4,-4,-4,4,-4,-4,-4,4,-4,-12,4,-4],[0,-2,0,6,-4,0,-2,2,5,-1,1,3,-1,9,5,-7,5,1,1,-3,3,9,-9,7],[0,0,0,0,0,0,0,0,0,8,0,0,8,-8,-8,0,-8,0,-8,8,0,0,0,-8],[-1,3,7,3,-3,3,1,-3,0,6,-8,2,0,-4,-2,6,1,-5,-7,7,3,-7,5,-7],[1,-5,1,3,-1,-3,-3,-3,1,5,-3,-3,3,-7,-5,-1,-8,2,4,2,12,4,6,-6],[-1,5,7,5,1,3,3,3,7,3,3,3,5,-1,-3,-7,0,-10,4,-2,-4,-4,-6,6],[0,2,0,-6,4,8,2,6,7,-3,11,1,-3,3,-1,-5,-1,-5,3,-1,-7,3,-3,5],[0,-2,0,-2,-4,0,-2,-6,13,-1,1,3,-1,1,-3,1,-3,9,-7,5,3,9,-1,-1],[0,0,0,0,0,8,0,8,-4,-4,-4,-4,4,4,4,-4,4,-4,4,4,4,4,-12,4],[1,-3,1,5,3,-3,-1,3,-4,-10,-4,2,4,0,6,-2,-5,1,3,-3,1,11,-9,3],[1,3,1,-5,-1,5,5,-3,1,-11,5,5,-5,1,3,7,8,2,-4,2,-4,4,-2,-6],[-1,1,-1,-7,1,3,-1,-1,5,5,1,-3,-1,-3,3,-9,6,4,-6,4,-10,2,-4,-8],[-1,3,-1,-5,-3,3,1,-3,-4,-6,-4,6,-4,0,10,-6,5,7,-3,3,-9,-3,1,-3],[-1,1,-1,1,1,-5,-1,-1,-3,-11,-7,-3,-1,5,3,-1,-10,-4,2,4,6,2,-4,-8],[-1,7,7,-1,5,3,5,1,10,4,2,0,-2,6,0,-8,3,5,3,1,1,3,-5,7],[-3,5,-3,-3,-1,1,-1,3,2,0,2,4,6,-2,-4,4,-3,-13,5,-1,7,-3,-3,9],[1,1,-7,1,-5,-3,3,-1,2,8,2,4,6,-2,-4,-4,1,-1,1,11,11,1,1,-3],[0,0,0,8,0,0,8,0,4,4,-4,4,4,4,-4,-4,4,-4,-4,4,-4,-4,-12,-4],[2,-6,10,2,-2,-6,-2,-2,-4,0,-4,0,-4,-4,0,8,2,-2,2,-2,-2,-6,10,-6],[-3,-7,-3,1,-1,-7,-5,7,4,6,4,2,4,-8,-2,-2,-1,-3,7,1,-3,-9,3,-1],[1,3,1,3,-1,5,5,5,1,5,-3,-3,11,-7,-5,-9,0,2,4,-6,4,-4,-2,2],[-1,-1,-1,7,-3,-5,-3,1,-10,-8,-2,4,-6,2,4,4,-1,1,-9,5,5,-1,-1,-5]]
Q1 = lambda *xs: [F(x) for x in xs]
Y1 = Q1('-5/8', '5/8', '-5/8', '5/8', '-3/8', '-1/8', '-5/8', '-5/8', '-3/8', '-3/8', '-7/8', '5/8', '7/8', '-3/8', '-5/8', '7/8',
        '1/4', '0', '3/4', '0', '-3/4', '3/4', '0', '1/2')
Y2 = Q1('-1/4', '0', '-1/4', '0', '3/4', '-1/4', '1/2', '0', '3/8', '5/8', '7/8', '-7/8', '-7/8', '7/8', '7/8', '3/8',
        '-3/8', '-3/8', '-7/8', '-7/8', '3/8', '1/8', '-5/8', '3/8')
Y1_8 = [int(8 * c) for c in Y1]
Y2_8 = [int(8 * c) for c in Y2]


def ip8(u, v):
    """<u,v> for integer vectors holding 8x the coordinates."""
    return F(sum(a * b for a, b in zip(u, v)), 128)


def det(M):
    M = [list(map(F, r)) for r in M]
    n, d = len(M), F(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None:
            return F(0)
        if p != i:
            M[i], M[p] = M[p], M[i]
            d = -d
        d *= M[i][i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            if f:
                for k in range(i, n):
                    M[r][k] -= f * M[i][k]
    return d


def gram(B):
    return [[ip8(x, y) for y in B] for x in B]


def wilson(v8):
    """Wilson's conditions for Lambda_O on an integer 8x-coordinate triple."""
    x, y, z = ([F(c, 8) for c in v8[8 * k:8 * k + 8]] for k in range(3))
    add = lambda p, q: [a + b for a, b in zip(p, q)]
    return (inL(x) and inL(y) and inL(z) and inLs(add(x, y)) and inLs(add(y, z)) and inLs(add(z, x))
            and inLsb(add(add(x, y), z)))


def in_P(v8):
    """membership in Lambda' = M + Z y1 + Z y2, M = {x in Lambda_O : <x,y1>, <x,y2> in Z}; 4 y_i lie in M."""
    for a in range(4):
        for b in range(4):
            w = [c - a * p - b * q for c, p, q in zip(v8, Y1_8, Y2_8)]
            if wilson(w) and ip8(w, Y1_8).denominator == 1 and ip8(w, Y2_8).denominator == 1:
                return True
    return False


GO = gram(B_O)
check("30.3 basis B_O: rows satisfy Wilson's conditions; Gram even, integral, det 1 (so B_O spans Lambda_O)",
      (all(wilson(r) for r in B_O), all(g.denominator == 1 for r in GO for g in r), all(GO[i][i] % 2 == 0 for i in range(24)), det(GO)),
      (True, True, True, 1))


GP = gram(B_P)
check("30.3 basis B_P: every row lies in Lambda' (built from Lambda_O, y1, y2); Gram even, integral, det 1 (so B_P spans Lambda')",
      (all(in_P(r) for r in B_P), all(g.denominator == 1 for r in GP for g in r), all(GP[i][i] % 2 == 0 for i in range(24)), det(GP)), (True, True, True, 1))


def short_vectors(G, bound):
    """x != 0 up to sign with x G x^T <= bound (Fincke-Pohst; exact test at the end)."""
    n = len(G)
    Q = [[float(x) for x in r] for r in G]
    for i in range(n):
        for j in range(i + 1, n):
            Q[j][i] = Q[i][j]
            Q[i][j] = Q[i][j] / Q[i][i]
        for k in range(i + 1, n):
            for l in range(k, n):
                Q[k][l] -= Q[k][i] * Q[i][l]
    out, x, eps = [], [0] * n, 1e-6

    def rec(i, rem):
        c = -sum(Q[i][j] * x[j] for j in range(i + 1, n))
        r = math.sqrt(max(rem, 0.0) / Q[i][i])
        for xi in range(math.ceil(c - r - eps), math.floor(c + r + eps) + 1):
            x[i] = xi
            t = rem - Q[i][i] * (xi - c) ** 2
            if t < -eps:
                continue
            if i == 0:
                if any(x):
                    out.append(x[:])
            else:
                rec(i - 1, t)
        x[i] = 0

    rec(n - 1, bound + eps)
    Gi = [[int(g) for g in r] for r in G]
    keep = []
    for v in out:
        if sum(v[a] * Gi[a][b] * v[b] for a in range(n) if v[a] for b in range(n) if v[b]) <= bound:
            keep.append(v)
    # half of each +-pair: keep the one whose first nonzero coefficient is positive
    return [v for v in keep if next(c for c in v if c) > 0]


def minimal_vectors(B, G):
    S = short_vectors(G, 4)
    return [[sum(v[i] * B[i][c] for i in range(24) if v[i]) for c in range(24)] for v in S]


MIN_O = minimal_vectors(B_O, GO)
MIN_P = minimal_vectors(B_P, GP)
check("30.3 minimal vectors (Lambda_O, Lambda'), counted with sign", (2 * len(MIN_O), 2 * len(MIN_P)), (196560, 196560))
check("30.3 all have norm 4", all(ip8(v, v) == 4 for v in MIN_O + MIN_P))


def member(B):
    return lambda v: all(ip8(v, b).denominator == 1 for b in B)     # self-dual lattices


inO, inP = member(B_O), member(B_P)
shared_O = sum(1 for v in MIN_O if inP(v))
shared_P = sum(1 for v in MIN_P if inO(v))
check("30.3 minimal vectors shared by Lambda_O and Lambda' (from either side)", (2 * shared_O, 2 * shared_P), (12240, 12240))


def shape(v):
    sl = sorted((F(sum(c * c for c in v[8 * k:8 * k + 8]), 128) for k in range(3)), reverse=True)
    return tuple(sl)


def tally(vs):
    t = {}
    for v in vs:
        k = shape(v)
        t[k] = t.get(k, 0) + 2
    return dict(sorted(t.items(), key=lambda kv: -kv[1]))


SH_O, SH_P = tally(MIN_O), tally(MIN_P)
fmt = lambda k: "(" + ", ".join(str(c) for c in k) + ")"
check("30.3 Lambda_O slot shapes", {fmt(k): c for k, c in SH_O.items()}, {"(2, 1, 1)": 184320, "(2, 2, 0)": 11520, "(4, 0, 0)": 720})
check("30.3 Lambda' has 23 slot shapes; (4,0,0) occurs 36 times, (2,2,0) 748 times", (len(SH_P), SH_P.get((4, 0, 0)), SH_P.get((2, 2, 0))), (23, 36, 748))
print("       Lambda' shapes:", "; ".join(f"{fmt(k)}: {c}" for k, c in SH_P.items()))
den = lambda v: max((8 // math.gcd(c, 8)) for c in v)
dO, dP = {}, {}
for v in MIN_O:
    dO[den(v)] = dO.get(den(v), 0) + 2
for v in MIN_P:
    dP[den(v)] = dP.get(den(v), 0) + 2
check("30.3 coordinate denominators of minimal vectors (Lambda_O; Lambda')", (dict(sorted(dO.items())), dict(sorted(dP.items()))),
      ({1: 49104, 2: 147456}, {1: 3004, 2: 9236, 4: 36864, 8: 147456}))

# ---------------- 30.4 characters ----------------
chi = lambda v: ((ip8(v, Y1_8) * 4) % 4, (ip8(v, Y2_8) * 4) % 4)
check("30.4 <Lambda_O, y_i> lies in (1/4)Z", all(c.denominator == 1 for r in B_O for c in chi(r)))
img = {chi(r) for r in B_O}


def span4(gens):
    S = {(0, 0)}
    while True:
        new = {((a + c) % 4, (b + d) % 4) for (a, b) in S for (c, d) in gens} | S
        if new == S:
            return S
        S = new


check("30.4 the character map Lambda_O -> (Z/4)^2 is onto", len(span4(img)), 16)
CT = {}
for v in MIN_O:
    for w in (v, [-c for c in v]):
        k = tuple(int(c) for c in chi(w))
        CT[k] = CT.get(k, 0) + 1
check("30.4 class 0 (= Lambda_O meet Lambda') holds 12240 minimal vectors", CT.get((0, 0)), 12240)
print("       minimal vectors of Lambda_O by (4<x,y1>, 4<x,y2>) mod 4:")
for a in range(4):
    print("         " + "  ".join(f"{CT.get((a, b), 0):6d}" for b in range(4)))
check("30.4 each of the 15 nonzero classes holds exactly 12288 = (196560 - 12240)/15 minimal vectors",
      sorted({c for k, c in CT.items() if k != (0, 0)}) + [len(CT)], [12288, 16])

# ---------------- 30.5 how s acts on the quotients ----------------
def times(v8, o):
    out = []
    for k in range(3):
        out += om(v8[8 * k:8 * k + 8], o)
    return [int(c) if F(c).denominator == 1 else c for c in out]


S2 = [-1] + [1] * 7          # 2s and 2 s-bar, to stay integral
SB2 = [-1] * 8
xs = lambda v: [F(c, 2) for c in times(v, S2)]
xsb = lambda v: [F(c, 2) for c in times(v, SB2)]
as8 = lambda w: [int(c) for c in w]
okO_s = all(chi(as8(xs(r))) == tuple((-2 * c) % 4 for c in chi(r)) for r in B_O)
okO_sb = all(chi(as8(xsb(r))) == chi(r) for r in B_O)
check("30.5 on Lambda_O/M: x s = -2x and x s-bar = x (so Lambda_O s^2 lies in M)", (okO_s, okO_sb), (True, True))
inM = lambda v: inO(v) and chi(v) == (0, 0)
check("30.5 Lambda_O s^2 in M, Lambda_O s-bar^2 not in M", (all(inM(as8(xs(as8(xs(r))))) for r in B_O), all(inM(as8(xsb(as8(xsb(r))))) for r in B_O)), (True, False))
Z = [r for r in B_O if chi(r) != (0, 0)]
pair = lambda v: tuple(((ip8(v, z) * 4) % 4) for z in Z)
okP_s = all(pair(as8(xs(r))) == pair(r) for r in B_P)
okP_sb = all(pair(as8(xsb(r))) == tuple((-2 * c) % 4 for c in pair(r)) for r in B_P)
check("30.5 on Lambda'/M: x s = x and x s-bar = -2x", (okP_s, okP_sb), (True, True))
check("30.5 Lambda' s-bar^2 in M, Lambda' s^2 not in Lambda_O", (all(inO(as8(xsb(as8(xsb(r))))) for r in B_P), all(inO(as8(xs(as8(xs(r))))) for r in B_P)), (True, False))

# ---------------- 30.6 symmetric images of Lambda' ----------------
def act(g, v8):
    perm, signs, shift = g
    slots = [v8[8 * k:8 * k + 8] for k in range(3)]
    out = []
    for k in range(3):
        w = slots[perm[k]]
        w = [w[0]] + [w[1 + ((j - shift) % 7)] for j in range(7)]      # i_t -> i_{t+shift}
        out += [signs[k] * c for c in w]
    return out


G = [(p, sg, sh) for p in itertools.permutations(range(3)) for sg in itertools.product((1, -1), repeat=3) for sh in range(7)]
check("30.6 the 336 maps preserve Lambda_O", all(inO(act(g, r)) for g in G for r in B_O))
check("30.6 the 336 maps commute with x -> xs (on the basis of Lambda_O)",
      all(act(g, as8(xs(r))) == as8(xs(act(g, r))) for g in G for r in B_O))
stab = [g for g in G if all(inP(act(g, r)) for r in B_P)]
images = len(G) // len(stab)
check("30.6 stabiliser of Lambda' in the 336 maps, and the number of distinct images", (len(stab), images), (2, 168))
check("30.6 the stabiliser is {+1, -1}", sorted((g[1] for g in stab)), [(-1, -1, -1), (1, 1, 1)])

print("\nCERTIFIED: Supplement 30 (lab observations)" if ok else "\nNOT CERTIFIED")
sys.exit(0 if ok else 1)
