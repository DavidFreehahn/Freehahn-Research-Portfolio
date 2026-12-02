#!/usr/bin/env python3
"""nebe72_extremal.py -- Nebe's extremal 72-dimensional lattice from Wilson's octonions (Master 12, Supplement 29).

Wilson's rule: for a lattice M of octonion triples stable under right multiplication by s = (-1 + i_0 + ... + i_6)/2,
    W(M) = {(a,b,c) in M^3 : a+b, b+c, c+a in M s ;  a+b+c in M s-bar},   form (1/2) sum N.
W(E8) is the Leech lattice (Wilson 2009). Here W is applied a second time, to a Leech lattice Lambda' of octonion
triples that differs from Wilson's Lambda_O by one explicit step:
    Lambda' = {x in Lambda_O : <x,y1>, <x,y2> in Z} + Z y1 + Z y2      (y1, y2 below; coordinates in (1/8)Z).

29.1  Lambda' is even unimodular of rank 24, stable under x -> x s, has no roots and exactly 196560 minimal vectors
      (the Leech lattice); with M = Lambda_O meet Lambda', both quotients are Z/4 x Z/4: Lambda'/M is killed by
      s-bar^2 and Lambda_O/M by s^2 (Correction 29.4.1, Supplement 30).
29.2  W(Lambda') has no vectors of norm 6. It is even unimodular (Quebbemann; Griess 2010, Prop. 2.8) with minimum
      at least 6 (Griess 2010, Cor. 3.2(iii)), hence minimum 8: an extremal even unimodular lattice of rank 72.
      By Hentschel's classification and Nebe's Table 1 (count 0 occurs only for structure no. 1) it is Nebe's Gamma.
29.3  Consistency with the obstruction of 29.4: negating one slot preserves Lambda_O but not Lambda'.

Exact integer/rational arithmetic, standard library only. Exit 0 iff every check passes.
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

# ---------------- short vectors of Lambda' (floating LLL for the basis, exact norms throughout) ----------------
GI = [[int(g) for g in r] for r in GP]


def lll_gram(G):
    n = len(G)
    G = [r[:] for r in G]
    T = [[int(i == j) for j in range(n)] for i in range(n)]

    def gso():
        mu = [[0.0] * n for _ in range(n)]
        bs = [0.0] * n
        for i in range(n):
            for j in range(i):
                mu[i][j] = (G[i][j] - sum(mu[j][k] * mu[i][k] * bs[k] for k in range(j))) / bs[j]
            bs[i] = G[i][i] - sum(mu[i][k] ** 2 * bs[k] for k in range(i))
        return mu, bs

    def sub(i, j, r):            # b_i -= r b_j
        T[i] = [a - r * b for a, b in zip(T[i], T[j])]
        Gj = G[j]
        for k in range(n):
            G[i][k] -= r * Gj[k]
        for k in range(n):
            G[k][i] = G[i][k]
        G[i][i] = sum(T[i][a] * sum(GI[a][b] * T[i][b] for b in range(n)) for a in range(n))

    k = 1
    mu, bs = gso()
    while k < n:
        for j in range(k - 1, -1, -1):
            r = round(mu[k][j])
            if r:
                sub(k, j, r)
                mu, bs = gso()
        if bs[k] >= (0.75 - mu[k][k - 1] ** 2) * bs[k - 1]:
            k += 1
        else:
            T[k], T[k - 1] = T[k - 1], T[k]
            G[k], G[k - 1] = G[k - 1], G[k]
            for row in G:
                row[k], row[k - 1] = row[k - 1], row[k]
            mu, bs = gso()
            k = max(k - 1, 1)
    return T, G


TR, GR = lll_gram(GI)
check("LLL transform is unimodular and preserves the form",
      (abs(det([[F(x) for x in r] for r in TR])), GR == [[sum(TR[i][a] * GI[a][b] * TR[j][b] for a in range(24) for b in range(24))
                                                         for j in range(24)] for i in range(24)]), (1, True))


def short_vectors(G, bound):
    """all x != 0 (up to sign) with x G x^T <= bound, by Fincke-Pohst on the Cholesky factor (exact final test)."""
    n = len(G)
    Q = [[0.0] * n for _ in range(n)]
    A = [[float(x) for x in r] for r in G]
    for i in range(n):                      # Q[i][i] = d_i, Q[i][j] = mu_ji style (upper-triangular Cholesky form)
        for j in range(i, n):
            Q[i][j] = A[i][j]
    for i in range(n):
        for j in range(i + 1, n):
            Q[j][i] = Q[i][j]
            Q[i][j] = Q[i][j] / Q[i][i]
        for k in range(i + 1, n):
            for l in range(k, n):
                Q[k][l] -= Q[k][i] * Q[i][l]
    out = []
    x = [0] * n
    eps = 1e-6

    def rec(i, rem):
        c = -sum(Q[i][j] * x[j] for j in range(i + 1, n))
        r = math.sqrt(max(rem, 0.0) / Q[i][i])
        lo, hi = math.ceil(c - r - eps), math.floor(c + r + eps)
        for xi in range(lo, hi + 1):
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
    exact = [v for v in out if sum(v[a] * G[a][b] * v[b] for a in range(n) for b in range(n) if v[a] and v[b]) <= bound]
    return exact


S4 = short_vectors(GR, 4)
norms = {}
for v in S4:
    nv = sum(v[a] * GR[a][b] * v[b] for a in range(24) for b in range(24) if v[a] and v[b])
    norms[nv] = norms.get(nv, 0) + 1
check("29.1 Lambda': vectors of norm 2 and 4 (Leech: none and 196560)", (norms.get(2, 0), norms.get(4, 0)), (0, 196560))
MINV = [[sum(v[a] * TR[a][j] for a in range(24)) for j in range(24)] for v in S4]   # back to the basis XP


def null_of_matrix(M):
    return nullspace2([[x % 2 for x in r] for r in M], 24)


def labels(M):
    P = null_of_matrix(M)
    return [sum(((sum(f[j] * v[j] for j in range(24)) % 2) << k) for k, f in enumerate(P)) for v in MINV], len(P)


ABARP = [[-int(i == j) - APR[i][j] for j in range(24)] for i in range(24)]
U, ku = labels(APR)
V, kv = labels(ABARP)
groups = {}
for u, v in zip(U, V):
    groups.setdefault(u, []).append(v)
check("29.2 Lambda'/Lambda's and Lambda'/Lambda's-bar have 2^12 classes; 4095 classes of 48 minimal vectors, zero class empty",
      (ku, kv, 0 in groups, len(groups), sorted({len(g) for g in groups.values()})), (12, 12, False, 4095, [48]))
total = 0
for vs in groups.values():
    cnt = {}
    for v in vs:
        cnt[v] = cnt.get(v, 0) + 1
    total += sum(cnt.get(a ^ b, 0) for a in vs for b in vs)
check("29.2 norm-6 vectors of W(Lambda') = Barnes (x) (Lambda', s)", total, 0)

# ---------------- 29.3 the slot sign change ----------------
def flips(Xbasis):
    """does negating slot 1 preserve the lattice spanned by Xbasis (rows, Lambda_O coordinates)?"""
    XL = matmulF([[F(x) for x in r] for r in Xbasis], [[F(x) for x in r] for r in BZ])          # L^3 coordinates
    E = [[F(-1 if (i == j and i < 8) else int(i == j)) for j in range(24)] for i in range(24)]
    img = matmulF(matmulF(XL, E), inverse(XL))
    return all(x.denominator == 1 for r in img for x in r)


ID = [[int(i == j) for j in range(24)] for i in range(24)]
check("29.3 negating one slot preserves Lambda_O, but not Lambda'", (flips(ID), flips(XP)), (True, False))

print("\nCERTIFIED: Supplement 29 (Nebe's extremal 72-dimensional lattice as Wilson's rule applied to Lambda')"
      if ok else "\nNOT CERTIFIED")
sys.exit(0 if ok else 1)
