#!/usr/bin/env python3
"""nebe72_counts.py -- Wilson's octonionic Leech lattice inside the Hentschel-Nebe classification (Master 12, Supplement 28).

Lambda_O = {(x,y,z) in L^3 : x+y, y+z, z+x in Ls ; x+y+z in L s-bar}, N = (|x|^2+|y|^2+|z|^2)/2 (Wilson 2009).
Each of R_s : x -> x s and L_s : x -> s x, applied in every slot, is a Hermitian Z[a]-structure on Lambda_O,
a = (-1+sqrt(-7))/2. For such a structure A, Nebe (2010, Def. 2.6 and Remark 2.7) gives the even unimodular
72-dimensional lattice
    Gamma(A) = {(a,b,c) in Lambda_O^3 : a = b = c mod Lambda_O A,  a+b+c = 0 mod Lambda_O A-bar},  form (1/2) sum N,
which is the Hermitian tensor product of the Barnes lattice with (Lambda_O, A). Its norm-6 vectors are exactly the
triples of minimal vectors of Lambda_O (norm 4) satisfying the two congruences, so they are counted by classes.

28.1  Lambda_O: Z-basis, Gram determinant 1, exactly 196560 vectors of norm 4.
28.2  R_s and L_s preserve Lambda_O, satisfy A^2 + A + 2 = 0 and A G A^T = 2G (Hermitian structures).
28.3  Lambda_O / Lambda_O A = F2^12; the 4095 non-zero classes hold exactly 48 minimal vectors each, the zero class none.
28.4  Norm-6 vectors of Gamma(A):  R_s -> 1008000 = 2*504000,  L_s -> 612864 = 2*306432.
      These are Nebe's Table 1 entries for Hermitian Leech structures no. 8 (PSL2(7) x 2.A7) and no. 7
      (+-PSL2(7) x (C7:C3)); the nine entries are pairwise distinct except nos. 4 and 5, so the counts identify the
      structures. Neither is the extremal structure no. 1 (count 0).

Exact integer/rational arithmetic, standard library only, a few minutes. Exit 0 iff every check passes.
"""
import itertools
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
VEC = {n: gen(n) for n in (2, 4, 6, 8)}
check("E8 vectors of |x|^2 = 2, 4, 6, 8", [len(VEC[n]) for n in (2, 4, 6, 8)], [240, 2160, 6720, 17520])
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

# minimal vectors: |x|^2 + |y|^2 + |z|^2 = 8 with x = y = z mod s and x + y + z = 0 mod s-bar
idx = {n: {} for n in VEC}
for n in VEC:
    for i in range(len(VEC[n])):
        idx[n].setdefault((U[n][i], V[n][i]), []).append(i)
MIN = []                                          # entries: ((n1,i1),(n2,i2),(n3,i3)), n = 0 for the zero slot
for pos in range(3):
    for i in idx[8].get((0, 0), []):
        t = [(0, 0)] * 3
        t[pos] = (8, i)
        MIN.append(tuple(t))
for p, q in ((0, 1), (0, 2), (1, 2)):
    for a, b in ((6, 2), (2, 6), (4, 4)):
        for v in range(16):
            for i in idx[a].get((0, v), []):
                for j in idx[b].get((0, v), []):
                    t = [(0, 0)] * 3
                    t[p], t[q] = (a, i), (b, j)
                    MIN.append(tuple(t))
for norms in sorted(set(itertools.permutations((4, 2, 2)))):
    for u in range(16):
        for v1 in range(16):
            for v2 in range(16):
                for i in idx[norms[0]].get((u, v1), []):
                    for j in idx[norms[1]].get((u, v2), []):
                        for k in idx[norms[2]].get((u, v1 ^ v2), []):
                            MIN.append(((norms[0], i), (norms[1], j), (norms[2], k)))
check("28.1 vectors of norm 4 in Lambda_O (Leech kissing number)", len(MIN), 196560)

# ---------------- 28.2 the two structures ----------------
BINVZ = inverse(BZ)
D = 2
BINVD = [[int(c * D) for c in r] for r in BINVZ]
check("28.2 2 * (basis of Lambda_O)^-1 is integral (so 2 L^3 lies in Lambda_O)",
      all((c * D).denominator == 1 for r in BINVZ for c in r))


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


GRAMI = [[int(g) for g in r] for r in GRAM]
STRUCT = {}
for name, T8 in (("R_s (x -> x s)", RS), ("L_s (x -> s x)", LS)):
    A = on_lambda(T8)
    if A is None:
        check(f"28.2 {name} preserves Lambda_O", False)
        continue
    A2 = matmul(A, A)
    quad = all(A2[i][j] + A[i][j] + 2 * (i == j) == 0 for i in range(24) for j in range(24))
    AT = [list(r) for r in zip(*A)]
    herm = matmul(matmul(A, GRAMI), AT) == [[2 * g for g in r] for r in GRAMI]
    check(f"28.2 {name}: preserves Lambda_O, A^2+A+2 = 0, A G A^T = 2G", (quad, herm), (True, True))
    STRUCT[name] = A


# ---------------- 28.3 / 28.4 counting ----------------
def null_of_matrix(M):
    """functionals f (rows) with M f = 0 mod 2, i.e. annihilating the row space of M mod 2"""
    return nullspace2([[x % 2 for x in r] for r in M], 24)


def labeller(M):
    """class of a vector of Lambda_O in Lambda_O / Lambda_O M, from its L^3 coordinates.
    Lambda-coordinates c = w * BINVD / 2, so bit_k = ((w . g_k) mod 4) / 2 with g_k = BINVD f_k."""
    P = null_of_matrix(M)
    g = [[sum(BINVD[i][j] * f[j] for j in range(24)) for i in range(24)] for f in P]
    table = {}                                    # (n, i, slot) -> per-functional values mod 4
    for n in VEC:
        for i, c in enumerate(CO[n]):
            for slot in range(3):
                table[(n, i, slot)] = [sum(c[a] * gk[8 * slot + a] for a in range(8)) % 4 for gk in g]
    zero = [0] * len(g)

    def label(t):
        parts = [table[(n, i, slot)] if n else zero for slot, (n, i) in enumerate(t)]
        tot = [sum(p[k] for p in parts) % 4 for k in range(len(g))]
        assert all(x % 2 == 0 for x in tot)
        return sum((x // 2) << k for k, x in enumerate(tot))
    return label, len(P)


NEBE = {1: 0, 2: 2 * 20160, 3: 2 * 52416, 4: 2 * 100800, 5: 2 * 100800, 6: 2 * 177408,
        7: 2 * 306432, 8: 2 * 504000, 9: 2 * 1209600}
WANT = {"R_s (x -> x s)": (8, 1008000), "L_s (x -> s x)": (7, 612864)}
for name, A in STRUCT.items():
    Abar = [[-int(i == j) - A[i][j] for j in range(24)] for i in range(24)]
    lu, ku = labeller(A)
    lv, kv = labeller(Abar)
    groups = {}
    for t in MIN:
        groups.setdefault(lu(t), []).append(lv(t))
    sizes = sorted({len(v) for k, v in groups.items()})
    check(f"28.3 {name}: |Lambda/Lambda A| = |Lambda/Lambda A-bar| = 2^12; zero class empty; "
          f"4095 classes of 48", (ku, kv, 0 in groups, len(groups), sizes), (12, 12, False, 4095, [48]))
    total = 0
    for vs in groups.values():
        cnt = {}
        for v in vs:
            cnt[v] = cnt.get(v, 0) + 1
        total += sum(cnt.get(a ^ b, 0) for a in vs for b in vs)
    row = [r for r, c in NEBE.items() if c == total]
    check(f"28.4 {name}: norm-6 vectors of Barnes (x) Lambda_O, and Nebe's Table 1 row(s) with that count",
          (total, row), (WANT[name][1], [WANT[name][0]]))

print("\nCERTIFIED: Supplement 28 (R_s -> Hermitian Leech structure no. 8, L_s -> no. 7; Nebe Table 1 rows 8, 7)"
      if ok else "\nNOT CERTIFIED")
sys.exit(0 if ok else 1)
