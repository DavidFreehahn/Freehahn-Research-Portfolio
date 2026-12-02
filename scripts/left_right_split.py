#!/usr/bin/env python3
"""left_right_split.py -- left and right multiplication by Wilson's s (Master 12, Supplement 36).

L is the E8 lattice in Wilson's octonion coordinates (i_t i_{t+1} = i_{t+3}), s = (-1 + i_0 + ... + i_6)/2.

36.1  A hand proof that sL and Ls lie in L (it replaces the basis check in 35.6):
        2Z^8 lies in L;  4(s x) = (2s)(2x) is integral;  s i_a and i_a s are in L (five minus signs);
        7x = y + z with y = 7 x_inf + sigma (i_0 + ... + i_6) in Z.2 + Z.s and z in A6;
        so 7(sx) is in L, 8(sx) is in 2Z^8, and sx = 8(sx) - 7(sx) is in L. The same for xs.
      All 128 elements (-1 +- i_0 +- ... +- i_6)/2 multiply L into L on both sides.
36.2  L_s and R_s commute (flexible law). They agree on V+ = Q1 + Qs, where L meets V+ in Z.s + Z.2 (det 7),
      and L_s = R_{s-bar} on V- = (imaginary, coordinate sum 0), where L meets V- in A6 (det 7);
      7L lies in their sum, and the split is 7x = (7x + D^2 x) - D^2 x with D = L_s - R_s, D^3 = -7D. Modulo 2L: sL meets Ls in dimension 1
      and L s-bar in dimension 3.
36.3  Lambda_O meets V+^3 in a lattice of rank 6, det 7^3, with 42 vectors of norm 4, and V-^3 in a lattice
      of rank 18, det 7^3, with 5418 vectors of norm 4; together they have index 7^3 in Lambda_O.
      L_s = R_s on the first, L_s = R_{s-bar} on the second.
36.4  L_s preserves Lambda_O (35.6) but not the extremal model Lambda' of 29.4.

Exact integer/rational arithmetic, standard library only, about a minute. Exit 0 iff every check passes.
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
s = [-h] + [h] * 7
sb = [-h] + [-h] * 7


def gen(target):
    out = []
    for v in itertools.product(range(-2, 3), repeat=8):
        if sum(c * c for c in v) == target and sum(v) % 2 == 0:
            out.append([F(c) for c in v])
    for v in itertools.product((-5, -3, -1, 1, 3, 5), repeat=8):
        w = [F(c, 2) for c in v]
        if sum(c * c for c in w) == target and sum(w) % 2 == 1:
            out.append(w)
    return out


def hnf_rows(rows):
    """Row-style Hermite reduction over Z; returns a basis of the row lattice."""
    rows = [list(r) for r in rows if any(r)]
    basis, col, n = [], 0, len(rows[0]) if rows else 0
    while rows and col < n:
        piv = [r for r in rows if r[col]]
        if not piv:
            col += 1
            continue
        while len([r for r in rows if r[col]]) > 1:
            piv = sorted((r for r in rows if r[col]), key=lambda r: abs(r[col]))
            p = piv[0]
            for r in piv[1:]:
                q = r[col] // p[col]
                for k in range(n):
                    r[k] -= q * p[k]
            rows = [r for r in rows if any(r)]
        p = next(r for r in rows if r[col])
        if p[col] < 0:
            p[:] = [-c for c in p]
        basis.append(p)
        rows = [r for r in rows if r is not p]
        col += 1
    return basis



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


def inverse(M):
    n = len(M)
    A = [list(map(F, r)) + [F(int(i == j)) for j in range(n)] for i, r in enumerate(M)]
    for i in range(n):
        p = next(r for r in range(i, n) if A[r][i] != 0)
        A[i], A[p] = A[p], A[i]
        piv = A[i][i]
        A[i] = [c / piv for c in A[i]]
        for r in range(n):
            if r != i and A[r][i] != 0:
                f = A[r][i]
                A[r] = [a - f * b for a, b in zip(A[r], A[i])]
    return [r[n:] for r in A]


def coords(x):
    """Integer coordinates of x in BASIS (x = sum c_i BASIS[i])."""
    c = [sum(x[k] * BINV[k][i] for k in range(8)) for i in range(8)]
    assert all(v.denominator == 1 for v in c), "not in L"
    return [int(v) for v in c]


def rref2(rows):
    rows = [r[:] for r in rows]
    piv, rk = [], 0
    for c in range(len(rows[0])):
        p = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[rk], rows[p] = rows[p], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                rows[i] = [(a + b) % 2 for a, b in zip(rows[i], rows[rk])]
        piv.append(c)
        rk += 1
    return rows[:rk], piv


def nullspace2(rows, n):
    """Basis of {v in F2^n : r.v = 0 for every row r}."""
    R, piv = rref2(rows) if rows else ([], [])
    free = [c for c in range(n) if c not in piv]
    out = []
    for f in free:
        v = [0] * n
        v[f] = 1
        for r, p in zip(R, piv):
            v[p] = r[f]
        out.append(v)
    return out




# ---------------- E8 data ----------------
VEC = {2: gen(2)}
check("E8: 240 roots", len(VEC[2]), 240)
B2 = hnf_rows([[int(2 * c) for c in r] for r in VEC[2]])
BASIS = [[F(c, 2) for c in r] for r in B2]
check("Z-basis of L, covolume 1", abs(det(BASIS)), 1)
BINV = inverse(BASIS)
CO = {n: [coords(v) for v in VEC[n]] for n in VEC}
RS = [coords(om(b, s)) for b in BASIS]      # rows: BASIS[i] * s
LS = [coords(om(s, b)) for b in BASIS]      # rows: s * BASIS[i]
RSB = [coords(om(b, sb)) for b in BASIS]


def classes_mod(rows8):
    """Functionals (4 x 8 over F2) whose common kernel is the image (rows8 mod 2) in L/2L."""
    return nullspace2([[c % 2 for c in r] for r in rows8], 8)


def lab(P, c):
    return sum(((sum(p * x for p, x in zip(row, c)) % 2) << k) for k, row in enumerate(P))


Ps, Psb = classes_mod(RS), classes_mod(RSB)
U = {n: [lab(Ps, c) for c in CO[n]] for n in CO}
V = {n: [lab(Psb, c) for c in CO[n]] for n in CO}

# ---------------- 28.1 Lambda_O ----------------
rows = []
for f in ((1, 1, 0), (0, 1, 1)):                  # mod s: x = y = z   (repetition code; checks from its dual)
    for row in Ps:
        rows.append([f[i] * row[k] for i in range(3) for k in range(8)])
for row in Psb:                                   # mod s-bar: x + y + z = 0   (even-weight code)
    rows.append([row[k] for i in range(3) for k in range(8)])
lifts = nullspace2(rows, 24)
BZ = hnf_rows(lifts + [[2 * int(i == j) for j in range(24)] for i in range(24)])   # rows in L^3 coordinates
G0 = [[sum(a * b for a, b in zip(BASIS[i], BASIS[j])) for j in range(8)] for i in range(8)]


def nform(v, w):
    return F(sum(v[8 * k + a] * G0[a][b] * w[8 * k + b] for k in range(3) for a in range(8) for b in range(8)
                 if v[8 * k + a] and w[8 * k + b])) / 2


GRAM = [[nform(v, w) for w in BZ] for v in BZ]
check("28.1 Lambda_O: rank 24, Gram integral with even diagonal, det 1",
      (len(BZ), all(g.denominator == 1 for r in GRAM for g in r), all(GRAM[i][i] % 2 == 0 for i in range(24)),
       det(GRAM)), (24, True, True, 1))



BINVZ = inverse(BZ)
D = 2
BINVD = [[int(c * D) for c in r] for r in BINVZ]


def matmul(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(len(Y)) if X[i][k]) for j in range(len(Y[0]))] for i in range(len(X))]


def on_lambda(T8):
    """the slot-wise operator T8 (8x8 on BASIS coordinates) as an integer matrix on the basis BZ, or None"""
    blk = [[0] * 24 for _ in range(24)]
    for k in range(3):
        for i in range(8):
            for j in range(8):
                blk[8 * k + i][8 * k + j] = T8[i][j]
    M = matmul(matmul(BZ, blk), BINVD)
    if any(x % D for r in M for x in r):
        return None
    return [[x // D for x in r] for r in M]



# ---------------- the two generators (octonion coordinates: real part first, then i_0 .. i_6) ----------------
q = lambda *xs: [F(x) for x in xs]
Y1 = [q('-5/8', '5/8', '-5/8', '5/8', '-3/8', '-1/8', '-5/8', '-5/8'),
      q('-3/8', '-3/8', '-7/8', '5/8', '7/8', '-3/8', '-5/8', '7/8'),
      q('1/4', '0', '3/4', '0', '-3/4', '3/4', '0', '1/2')]
Y2 = [q('-1/4', '0', '-1/4', '0', '3/4', '-1/4', '1/2', '0'),
      q('3/8', '5/8', '7/8', '-7/8', '-7/8', '7/8', '7/8', '3/8'),
      q('-3/8', '-3/8', '-7/8', '-7/8', '3/8', '1/8', '-5/8', '3/8')]


def l3(y):
    """L^3 coordinates (BASIS of each slot) of a triple with entries in (1/4)L."""
    return [F(c, 4) for slot in y for c in coords([4 * x for x in slot])]


def lam_coords(w):
    """coordinates of an L^3-coordinate vector in the basis BZ of Lambda_O (rational)."""
    return [sum(w[k] * BINVZ[k][i] for k in range(24)) for i in range(24)]


y1, y2 = lam_coords(l3(Y1)), lam_coords(l3(Y2))
check("29.1 4*y1, 4*y2 lie in Lambda_O; y1, y2 do not",
      (all((4 * c).denominator == 1 for c in y1 + y2), all(c.denominator == 1 for c in y1), all(c.denominator == 1 for c in y2)),
      (True, False, False))

# K = {x in Lambda_O : B(x, y1), B(x, y2) in Z}, with B the N-bilinear form; then Lambda' = K + Z y1 + Z y2
gy = [[sum(GRAM[i][k] * y[k] for k in range(24)) for i in range(24)] for y in (y1, y2)]
Dm = [math.lcm(*[g.denominator for g in v]) for v in gy]
gens = [[int(gy[0][i] * Dm[0]) % Dm[0], int(gy[1][i] * Dm[1]) % Dm[1]] + [int(i == j) for j in range(24)] for i in range(24)]
gens += [[Dm[0], 0] + [0] * 24, [0, Dm[1]] + [0] * 24]
K = [r[2:] for r in hnf_rows(gens) if r[0] == 0 and r[1] == 0]
DEN = 4
XP = [[F(c, DEN) for c in r] for r in hnf_rows([[DEN * c for c in r] for r in K] + [[int(DEN * c) for c in y1], [int(DEN * c) for c in y2]])]
GP = [[sum(XP[i][a] * GRAM[a][b] * XP[j][b] for a in range(24) for b in range(24) if XP[i][a] and XP[j][b])
       for j in range(24)] for i in range(24)]
check("29.1 Lambda': rank 24, Gram integral, even, det 1",
      (len(XP), all(g.denominator == 1 for r in GP for g in r), all(GP[i][i] % 2 == 0 for i in range(24)), det(GP)),
      (24, True, True, 1))
check("29.1 index of Lambda_O meet Lambda' in Lambda_O", abs(det([[F(x) for x in r] for r in K])), 16)


def matmulF(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(len(Y)) if X[i][k]) for j in range(len(Y[0]))] for i in range(len(X))]


ALO = on_lambda(RS)                                   # R_s on Lambda_O (integer, basis BZ)
APR = matmulF(matmulF(XP, [[F(x) for x in r] for r in ALO]), inverse(XP))
check("29.1 Lambda' is stable under x -> x s", all(x.denominator == 1 for r in APR for x in r))
APR = [[int(x) for x in r] for r in APR]
ABAR = [[-int(i == j) - ALO[i][j] for j in range(24)] for i in range(24)]
Y2S = matmulF(matmulF(XP, [[F(x) for x in r] for r in matmulF(ABAR, ABAR)]), [[F(int(i == j)) for j in range(24)] for i in range(24)])
check("29.1 Lambda' s-bar^2 lies in Lambda_O", all(x.denominator == 1 for r in Y2S for x in r))


# ======================================================================================================
# 36.1  hand proof that sL and Ls lie in L
# ======================================================================================================
print("\n36.1 left and right multiplication preserve L (hand proof ingredients)")
ROOTS = VEC[2]
check("36.1 4(s r) is integral for every root r", all((4 * c).denominator == 1 for r in ROOTS for c in om(s, r)))
check("36.1 2Z^8 lies in L (even integers, even sum)", inL([F(2)] + [F(0)] * 7) and inL([F(2), F(-2)] + [F(0)] * 6))
UNIT = lambda a: [F(int(k == a)) for k in range(8)]
fives = []
for a in range(1, 8):
    for v in (om(UNIT(a), s), om(s, UNIT(a))):
        fives.append((all(abs(c) == F(1, 2) for c in v), sum(c < 0 for c in v), inL(v)))
check("36.1 i_a s and s i_a (a = 0..6): all coordinates +-1/2, five minus signs, in L",
      set(fives), {(True, 5, True)})
U_ = [F(0)] + [F(1)] * 7                                   # i_0 + ... + i_6 = 2s + 1
TWO = [F(2)] + [F(0)] * 7


def split7(x):
    """7x = y + z with y = 7 x_inf + sigma (i_0+...+i_6), z = 7x - y"""
    sigma = sum(x[1:])
    y = [7 * x[0] + 0 * sigma] + [sigma] * 7
    z = [7 * c - d for c, d in zip(x, y)]
    return y, z


def in_Z2_Zs(y):
    """y = 2p + q s with p, q integers?"""
    q = 2 * y[1]                                            # imaginary coefficient of q s is q/2
    p2 = y[0] + q / 2                                       # real part: 2p - q/2
    return y[1:] == [y[1]] * 7 and q.denominator == 1 and (p2 / 2).denominator == 1


in_A6 = lambda z: z[0] == 0 and sum(z) == 0 and all(c.denominator == 1 for c in z)
check("36.1 for every basis vector x of L: 7x = y + z with y in Z.2 + Z.s and z in A6",
      all(in_Z2_Zs(split7(x)[0]) and in_A6(split7(x)[1]) for x in BASIS))
Dx = lambda x: [a - b for a, b in zip(om(s, x), om(x, s))]
check("36.1 the split is z = -D^2 x, with D x = s x - x s (so y = 7x + D^2 x)",
      all(split7(x)[1] == [-c for c in Dx(Dx(x))] for x in BASIS))
check("36.1 s.y, y.s in L for y in {2, s}; s.z, z.s in L for z in A6 roots",
      all(inL(om(s, y)) and inL(om(y, s)) for y in (TWO, s)) and
      all(inL(om(s, z)) and inL(om(z, s)) for z in ROOTS if in_A6(z)))
check("36.1 hence sL and Ls lie in L (direct check on the basis)", all(inL(om(s, b)) and inL(om(b, s)) for b in BASIS))
scan = set()
for sg in itertools.product((1, -1), repeat=7):
    t = [F(-1, 2)] + [F(x, 2) for x in sg]
    scan.add((all(inL(om(t, b)) for b in BASIS), all(inL(om(b, t)) for b in BASIS)))
check("36.1 all 128 elements (-1 +- i_0 ... +- i_6)/2 multiply L into L on both sides", scan, {(True, True)})

# ======================================================================================================
# 36.2  the two structures commute; where they agree and where they are conjugate
# ======================================================================================================
print("\n36.2 left and right multiplication: agreement and Galois twist")
check("36.2 L_s R_s = R_s L_s on L (integer matrices)", matmul(LS, RS) == matmul(RS, LS))
check("36.2 flexible law s(r s) = (s r)s on all roots", all(om(s, om(r, s)) == om(om(s, r), s) for r in ROOTS))
A6R = [r for r in ROOTS if in_A6(r)]
check("36.2 roots of L in V- form A6 (42 roots)", len(A6R), 42)
check("36.2 on V+: s y = y s for y in {2, s};  on A6: s z = z s-bar", 
      (all(om(s, y) == om(y, s) for y in (TWO, s)), all(om(s, z) == om(z, sb) for z in A6R)), (True, True))
Gr = lambda vs: [[sum(a * b for a, b in zip(u, w)) for w in vs] for u in vs]
A6B = [[F(c) for c in r] for r in hnf_rows([[int(c) for c in r] for r in A6R])]
check("36.2 det of Z.s + Z.2 and of A6", (det(Gr([s, TWO])), det(Gr(A6B))), (7, 7))
DD = [[LS[i][j] - RS[i][j] for j in range(8)] for i in range(8)]
D3 = matmul(DD, matmul(DD, DD))
check("36.2 D = L_s - R_s satisfies D^3 = -7 D", D3 == [[-7 * x for x in r] for r in DD])
rk = lambda rows: len(rref2([[c % 2 for c in r] for r in rows])[0])
LSB = [coords(om(sb, b)) for b in BASIS]
check("36.2 mod 2L: sL, s-bar L, Ls, L s-bar each have dimension 4", (rk(LS), rk(LSB), rk(RS), rk(RSB)), (4, 4, 4, 4))
check("36.2 mod 2L: dim(sL), dim(sL meet Ls), dim(sL meet L s-bar)",
      (rk(LS), rk(LS) + rk(RS) - rk(LS + RS), rk(LS) + rk(RSB) - rk(LS + RSB)), (4, 1, 3))

# ======================================================================================================
# 36.3  Lambda_O = (part where L_s = R_s) + (part where L_s = R_{s-bar}), index 7^3
# ======================================================================================================
print("\n36.3 splitting Lambda_O")
VPB = [[F(1)] + [F(0)] * 7, U_]                            # basis of V+
A6P = [[F(0)] + [F(int(k == j)) - F(int(k == j + 1)) for k in range(7)] for j in range(6)]


def kernel(perp8):
    """Z-basis (rows, in BZ coordinates) of the vectors of Lambda_O orthogonal to perp8 in every slot"""
    cols = []
    for k in range(3):
        for w in perp8:
            cols.append([sum(BZ[r][8 * k + a] * sum(BASIS[a][j] * w[j] for j in range(8)) for a in range(8))
                         for r in range(24)])
    m = len(cols)
    den = math.lcm(*[x.denominator for col in cols for x in col])
    rows_ = [[int(cols[j][r] * den) for j in range(m)] + [int(r == i) for i in range(24)] for r in range(24)]
    return [r[m:] for r in hnf_rows(rows_) if not any(r[:m])]


KP, KM = kernel(A6P), kernel(VPB)
gram_of = lambda K: [[sum(K[i][a] * GRAM[a][b] * K[j][b] for a in range(24) for b in range(24) if K[i][a] and K[j][b])
                      for j in range(len(K))] for i in range(len(K))]
check("36.3 Lambda_O meet V+^3 and V-^3: ranks and determinants", (len(KP), det(gram_of(KP)), len(KM), det(gram_of(KM))),
      (6, 343, 18, 343))
check("36.3 index of their sum in Lambda_O", abs(det([[F(x) for x in r] for r in KP + KM])), 343)
ALS, ARS = on_lambda(LS), on_lambda(RS)
check("36.3 L_s and R_s preserve Lambda_O and commute there", ALS is not None and matmul(ALS, ARS) == matmul(ARS, ALS))
ARSB = [[-int(i == j) - ARS[i][j] for j in range(24)] for i in range(24)]
check("36.3 L_s = R_s on the V+ part; L_s = R_{s-bar} on the V- part",
      (matmul(KP, ALS) == matmul(KP, ARS), matmul(KM, ALS) == matmul(KM, ARSB)), (True, True))

# norm-4 vectors of the two parts, by enumeration of short slot vectors and the F2 labels of Wilson's rule
def short(vs):
    out = {}
    for v in vs:
        n = sum(c * c for c in v)
        if 0 < n <= 8:
            c_ = coords(v)
            out.setdefault(int(n), []).append((lab(Ps, c_), lab(Psb, c_)))
    return out


VPV = [[F(2 * p) + F(-q, 2)] + [F(q, 2)] * 7 for p in range(-6, 7) for q in range(-6, 7)]     # 2p + q s
A6V = [[F(0)] + [F(c) for c in z] for z in itertools.product(range(-2, 3), repeat=7) if sum(z) == 0]


def norm4_count(sh):
    """triples (a,b,c), |a|^2+|b|^2+|c|^2 = 8, a = b = c mod s and a+b+c = 0 mod s-bar (zero slot allowed)"""
    entries = [(0, (0, 0))] + [(n, l) for n, ls in sh.items() for l in ls]
    byn = {}
    for n, l in entries:
        byn.setdefault(n, []).append(l)
    total = 0
    for n1, n2, n3 in itertools.product(byn, repeat=3):
        if n1 + n2 + n3 != 8:
            continue
        for (u1, v1) in byn[n1]:
            for (u2, v2) in byn[n2]:
                if u2 != u1:
                    continue
                for (u3, v3) in byn[n3]:
                    if u3 == u1 and (v1 ^ v2 ^ v3) == 0:
                        total += 1
    return total


check("36.3 vectors of norm 4: 42 in the V+ part, 5418 in the V- part",
      (norm4_count(short(VPV)), norm4_count(short(A6V))), (42, 5418))

# ======================================================================================================
# 36.4  the extremal model Lambda' is not stable under L_s
# ======================================================================================================
print("\n36.4 left multiplication and Lambda'")
MLP = matmulF(matmulF(XP, [[F(x) for x in r] for r in ALS]), inverse(XP))
check("36.4 L_s preserves Lambda' (29.4)", all(x.denominator == 1 for r in MLP for x in r), False)

print("\nCERTIFIED: Supplement 36" if ok else "\nNOT CERTIFIED")
sys.exit(0 if ok else 1)
