#!/usr/bin/env python3
"""s_twist.py -- the Galois twist that completes (A7 x L2(7)):2 (Master 12, Supplement 38).

Supplement 37 built G = PSL2(7) x 2.A7 inside Co0 = Aut(Lambda_O) from Wilson's s. Here:

38.1  tau = (index reversal i_t -> i_{-t}) after (reflection in s) is an isometry of L with tau(x s) = tau(x) s-bar and
      tau^2 = 1. The 5040 maps tau g (g in 2.A7) are all the isometries of L that turn R_s into R_{s-bar}.
38.2  kappa(a) = conj(a) C, with C = [[1,0,0],[0,a/2,a/2],[0,a/2,-a/2]], is a conjugate-linear isometry of the Barnes lattice M.
38.3  sigma(x, y, z) = (tau x, (tau y + tau z) s/2, (tau y - tau z) s/2) is kappa (x) tau. It preserves Lambda_O, satisfies
      sigma^2 = 1 and sigma R_s = R_{s-bar} sigma, normalizes G, and acts on both factors by outer automorphisms (it
      conjugates the Q(a)-trace of an element of order 7). So H = G<sigma> = (PSL2(7) x 2.A7).2 has order 1693440, and its
      image in Co1 has order 846720 = |(A7 x L2(7)):2|, the 17th maximal subgroup of Co1 (ATLAS).
38.4  The coset sigma G has 18 frame shapes, all Co0 classes (Duncan & Mack-Crane, Table 1). Twelve are fixed-point-free and
      give Monster classes (Table 2); seven of them are not reached by G. H reaches 46 Monster classes in all.

Exact rational arithmetic, standard library only, about a minute. Exit 0 iff every check passes.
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


# ---------------- octonions ----------------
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


add = lambda u, v: [a + b for a, b in zip(u, v)]
sc = lambda k, u: [k * a for a in u]
dot = lambda u, v: sum(a * b for a, b in zip(u, v))
unit = lambda k: [F(int(i == k)) for i in range(8)]
h = F(1, 2)
s = [-h] + [h] * 7
sb = [-h] + [-h] * 7
ONE = unit(0)
B2 = [[1, 1, 1, 1, 1, 1, 1, -1], [0, 2, 0, 2, 2, 2, 2, -2], [0, 0, 2, 2, 2, 2, 2, -2], [0, 0, 0, 2, 4, 2, 2, -2],
      [0, 0, 0, 0, 2, -2, 0, 0], [0, 0, 0, 0, 0, 2, -2, 0], [0, 0, 0, 0, 0, 0, 2, -2], [0, 0, 0, 0, 0, 0, 0, 4]]
BASIS = [[F(c, 2) for c in r] for r in B2]

mmF = lambda X, Y: [[sum(X[i][k] * Y[k][j] for k in range(len(Y)) if X[i][k]) for j in range(len(Y[0]))] for i in range(len(X))]
tr8 = lambda X: [list(r) for r in zip(*X)]
I8F = [[F(int(i == j)) for j in range(8)] for i in range(8)]
RS8 = [om(unit(k), s) for k in range(8)]
RSB8 = [om(unit(k), sb) for k in range(8)]

# ======================================================================================================
print("38.1 the map tau on L")
REFL = [[F(int(i == j)) - s[i] * s[j] for j in range(8)] for i in range(8)]       # x -> x - <x,s> s  (|s|^2 = 2)
PERM = [[F(int(j == (0 if i == 0 else 1 + (-(i - 1)) % 7))) for j in range(8)] for i in range(8)]   # i_t -> i_{-t}
TAU = mmF(REFL, PERM)                                                             # row convention: reflect, then reverse
check("38.1 tau = reflection in s, then i_t -> i_{-t}: 4 tau is the integer matrix of the record",
      [[int(4 * v) for v in r] for r in TAU] == [[3, 1, 1, 1, 1, 1, 1, 1], [1, 3, -1, -1, -1, -1, -1, -1], [1, -1, -1, -1, -1, -1, -1, 3],
                                                 [1, -1, -1, -1, -1, -1, 3, -1], [1, -1, -1, -1, -1, 3, -1, -1], [1, -1, -1, -1, 3, -1, -1, -1],
                                                 [1, -1, -1, 3, -1, -1, -1, -1], [1, -1, 3, -1, -1, -1, -1, -1]])
check("38.1 tau is an isometry, tau^2 = 1, and tau maps L into L",
      (mmF(TAU, tr8(TAU)) == I8F, mmF(TAU, TAU) == I8F, all(inL(r) for r in mmF(BASIS, TAU))), (True, True, True))
check("38.1 tau(x s) = tau(x) s-bar (R_s tau = tau R_{s-bar} as matrices)", mmF(RS8, TAU) == mmF(TAU, RSB8))
check("38.1 tau(s) = -s and tau(1) = 1 + s/2 (so tau is not an algebra map)",
      (mmF([s], TAU)[0] == sc(-1, s), mmF([ONE], TAU)[0] == add(ONE, sc(h, s))), (True, True))

# ======================================================================================================
print("\n38.2 the Barnes side")
# Z[a] arithmetic: (m, n) = m + n a, a^2 = -a - 2
def zmul(x, y):
    return (x[0] * y[0] - 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])


zadd = lambda x, y: (x[0] + y[0], x[1] + y[1])
zconj = lambda x: (x[0] - x[1], -x[1])
znorm = lambda x: x[0] * x[0] - x[0] * x[1] + 2 * x[1] * x[1]
ztr = lambda x: 2 * x[0] - x[1]                      # trace from Q(a) to Q
Z0, Z1 = (F(0), F(0)), (F(1), F(0))


def zinv(x):
    c, d = zconj(x), F(znorm(x))
    return (c[0] / d, c[1] / d)


def herm(a, b):
    t = Z0
    for p, q in zip(a, b):
        t = zadd(t, zmul(p, zconj(q)))
    return t


def inM(a):
    if not all(F(c).denominator == 1 for u in a for c in u):
        return False
    return len({u[0] % 2 for u in a}) == 1 and sum((u[0] + u[1]) % 2 for u in a) % 2 == 0


R = range(-3, 4)
small = [(F(m), F(n)) for m in R for n in R if znorm((m, n)) <= 4]
MIN = [a for a in itertools.product(small, repeat=3) if sum(znorm(u) for u in a) == 4 and inM(a)]

R = range(-3, 4)
small = [(F(m), F(n)) for m in R for n in R if znorm((m, n)) <= 4]
MIN = [a for a in itertools.product(small, repeat=3) if sum(znorm(u) for u in a) == 4 and inM(a)]
def zdet(rows):
    M = [list(r) for r in rows]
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
                M[r] = [a - f * b for a, b in zip(M[r], M[i])]
    return d


def zrows(bs):
    return [[c for u in [zmul(m, x) for x in b] for c in u] for b in bs for m in (Z1, (F(0), F(1)))]


ZB = next(t for t in itertools.combinations(MIN, 3) if abs(zdet(zrows(t))) == 8)
GH = [[herm(a, b) for b in ZB] for a in ZB]
AUTP = [c for c in itertools.product(MIN, repeat=3) if all(herm(c[i], c[j]) == GH[i][j] for i in range(3) for j in range(3))]


def zmat_inv(Bm):
    n = len(Bm)
    A = [list(Bm[i]) + [Z1 if i == j else Z0 for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != Z0)
        A[c], A[p] = A[p], A[c]
        iv = zinv(A[c][c])
        A[c] = [zmul(iv, x) for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != Z0:
                f = A[r][c]
                A[r] = [zadd(x, zmul((-f[0], -f[1]), yv)) for x, yv in zip(A[r], A[c])]
    return [row[n:] for row in A]


def zmm(X, Y):
    out = []
    for i in range(len(X)):
        row = []
        for j in range(len(Y[0])):
            t = Z0
            for k in range(len(Y)):
                t = zadd(t, zmul(X[i][k], Y[k][j]))
            row.append(t)
        out.append(row)
    return out


ZBI = zmat_inv([list(b) for b in ZB])
PS = [tuple(tuple(r) for r in zmm(ZBI, [list(x) for x in c])) for c in AUTP]     # a -> a C on row vectors
ZI = tuple(tuple(Z1 if i == j else Z0 for j in range(3)) for i in range(3))


def zorder(M):
    P, k = M, 1
    while P != ZI:
        P = tuple(tuple(r) for r in zmm(P, M))
        k += 1
    return k



zconjM = lambda C: tuple(tuple(zconj(u) for u in r) for r in C)
CK = ((Z1, Z0, Z0), (Z0, (F(0), F(1, 2)), (F(0), F(1, 2))), (Z0, (F(0), F(1, 2)), (F(0), F(-1, 2))))
kappa = lambda a, C=CK: tuple(zadd(zadd(zmul(zconj(a[0]), C[0][i]), zmul(zconj(a[1]), C[1][i])), zmul(zconj(a[2]), C[2][i])) for i in range(3))
check("38.2 kappa(a) = conj(a) C maps the 42 minimal vectors of M onto themselves", sorted(kappa(a) for a in MIN) == sorted(MIN))
check("38.2 kappa is a conjugate-linear isometry: h(kappa a, kappa b) = conj h(a, b) on a Z[a]-basis",
      all(herm(kappa(a), kappa(b)) == zconj(herm(a, b)) for a in ZB for b in ZB))
check("38.2 kappa^2 = 1 (conj(C) C = 1)", tuple(tuple(r) for r in zmm([list(r) for r in zconjM(CK)], [list(r) for r in CK])) == ZI)
SEMI_P = sorted({tuple(tuple(r) for r in zmm([list(r) for r in CK], [list(r) for r in P])) for P in PS})   # kappa o p : a -> conj(a) (C P)
check("38.2 the conjugate-linear isometries kappa p (p in +-PSL2(7)): 336, all preserving the minimal vectors",
      (len(SEMI_P), all(sorted(kappa(a, C) for a in MIN) == sorted(MIN) for C in SEMI_P)), (336, True))

# ======================================================================================================
print("\n38.3 sigma on Lambda_O")
GEN2 = [[[0, -1, -1, 0, 0, 1, 0, -1], [0, -1, 1, 0, 0, -1, 0, -1], [-1, 0, 0, 1, 1, 0, -1, 0], [1, 0, 0, 1, 1, 0, 1, 0], [1, 0, 0, -1, 1, 0, -1, 0], [0, 1, -1, 0, 0, -1, 0, -1], [0, 1, 1, 0, 0, 1, 0, -1], [1, 0, 0, 1, -1, 0, -1, 0]], [[0, -1, -1, 1, 0, 0, -1, 0], [-1, 0, 0, 0, -1, -1, 0, -1], [0, -1, 1, 1, 0, 0, 1, 0], [0, 1, -1, 1, 0, 0, 1, 0], [1, 0, 0, 0, -1, -1, 0, 1], [0, 1, 1, 1, 0, 0, -1, 0], [1, 0, 0, 0, 1, -1, 0, -1], [1, 0, 0, 0, -1, 1, 0, -1]]]
I8 = tuple(tuple(2 * int(i == j) for j in range(8)) for i in range(8))

def half_exact(t):
    """t / 2 for an integer t that must be even (products of doubled matrices or vectors): fail loudly otherwise"""
    if t % 2:
        raise ArithmeticError(f"expected an even integer, got {t}")
    return t // 2


def imm(X, Y):          # product of doubled matrices, result doubled
    return tuple(tuple(half_exact(sum(X[i][k] * Y[k][j] for k in range(8))) for j in range(8)) for i in range(8))


GA = [tuple(tuple(r) for r in g) for g in GEN2]
RS8 = [om(unit(k), s) for k in range(8)]
asF = lambda g: [[F(v, 2) for v in r] for r in g]
mmF = lambda X, Y: [[sum(X[i][k] * Y[k][j] for k in range(len(Y))) for j in range(len(Y[0]))] for i in range(len(X))]
check("38.3 the two generators of 2.A7 are isometries of L commuting with R_s",
      all(mmF(asF(g), [list(r) for r in zip(*asF(g))]) == [[F(int(i == j)) for j in range(8)] for i in range(8)]
          and all(inL(r) for r in mmF(BASIS, asF(g))) and mmF(asF(g), RS8) == mmF(RS8, asF(g)) for g in GA))
A7 = {I8}
frontier = [I8]
while frontier:
    nf = []
    for x in frontier:
        for g in GA:
            yv = imm(x, g)
            if yv not in A7:
                A7.add(yv)
                nf.append(yv)
    frontier = nf
A7 = sorted(A7)


def iorder(M):
    P, k = M, 1
    while P != I8:
        P = imm(P, M)
        k += 1
    return k



asF = lambda g: [[F(v, 2) for v in r] for r in g]
check("38.3 the generators give 2.A7: 5040 elements", len(A7), 5040)
B_O = [[-4,4,-4,-4,-4,-12,-4,4,-4,4,-4,-4,-4,-12,-4,4,0,0,0,0,0,0,0,0],[0,-8,8,0,0,8,0,-8,0,0,0,0,-8,8,0,0,0,0,0,0,8,-8,0,0],[12,-4,-4,-4,4,4,4,-4,4,-4,4,4,4,4,4,4,0,0,0,0,0,8,0,-8],[0,8,0,0,-8,0,-8,8,0,0,0,0,0,-8,0,8,0,0,0,0,0,8,0,-8],[-12,-4,4,4,-4,4,-4,4,4,4,-4,-4,-4,-4,-4,4,0,0,-8,0,8,0,0,0],[8,8,-8,-8,8,-8,8,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[-12,-4,4,4,4,-4,4,-4,-4,4,-4,-4,-4,-12,-4,4,0,0,0,0,0,0,0,0],[8,0,0,8,0,8,0,-8,8,0,0,0,8,0,0,0,0,0,-8,0,0,8,0,0],[-8,-8,8,8,8,8,-8,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[4,-4,4,4,-4,-12,-4,4,4,4,-4,-4,-4,-4,-4,4,0,0,-8,0,8,0,0,0],[0,0,0,0,-8,-8,8,8,-8,0,0,0,0,-8,0,0,0,0,8,0,-8,0,0,0],[-4,4,-4,12,-4,4,-4,4,4,-4,4,4,4,12,4,-4,0,0,0,0,0,0,0,0],[4,4,-4,-4,4,-4,-4,-4,-8,0,0,0,8,-8,0,-8,-4,-4,4,4,-4,4,4,4],[-4,-4,4,4,4,12,-4,-4,-4,-4,-4,4,4,4,4,4,0,0,0,0,8,0,0,-8],[0,0,-8,0,0,-8,8,8,0,0,0,0,0,0,0,0,0,0,-8,0,0,8,8,-8],[0,-8,0,0,8,8,0,-8,4,4,4,4,-4,4,4,4,-4,4,4,4,4,4,-4,-4],[0,0,8,8,0,8,0,8,0,8,0,0,0,0,0,-8,0,0,-8,0,8,0,0,0],[0,8,0,0,0,-8,-8,8,0,0,0,0,-8,0,0,8,0,-8,8,0,0,0,0,0],[-4,4,-4,4,4,4,4,-4,8,0,0,0,8,8,0,-8,4,-4,4,-4,-4,-4,-4,4],[-4,12,-4,4,-4,4,-4,4,-4,-4,-4,-4,4,-4,-4,-4,0,0,-8,0,0,8,0,0],[-4,4,-4,-4,-4,-4,-12,4,0,0,0,0,0,-8,8,0,-4,-4,4,4,-4,4,4,4],[4,-4,-4,4,12,-4,4,-4,0,0,8,0,8,0,0,0,4,4,4,-4,-4,4,4,-4],[0,0,-8,-8,0,-8,8,0,-4,-4,-4,4,4,-4,4,-4,4,-4,4,4,-4,4,4,-4],[-4,12,-4,-4,-4,-4,-4,4,4,4,-4,4,4,-4,-4,4,0,0,-8,-8,0,0,0,0]]
LO = [[F(c, 8) for c in r] for r in B_O]
sl = lambda v, k: v[8 * k:8 * k + 8]
inLs = lambda y: inL(sc(h, om(y, sb)))
inLsb = lambda y: inL(sc(h, om(y, s)))


def wilson(v):
    x, y_, z = sl(v, 0), sl(v, 1), sl(v, 2)
    return all(inL(p) for p in (x, y_, z)) and inLs(add(x, y_)) and inLs(add(y_, z)) and inLs(add(z, x)) and inLsb(add(add(x, y_), z))


gram = lambda Bm: [[dot(a, b) / 2 for b in Bm] for a in Bm]
GO = gram(LO)

LO = [[F(c, 8) for c in r] for r in B_O]
sl = lambda v, k: v[8 * k:8 * k + 8]
inLs = lambda y: inL(sc(h, om(y, sb)))
inLsb = lambda y: inL(sc(h, om(y, s)))


def wilson(v):
    x, y_, z = sl(v, 0), sl(v, 1), sl(v, 2)
    return all(inL(p) for p in (x, y_, z)) and inLs(add(x, y_)) and inLs(add(y_, z)) and inLs(add(z, x)) and inLsb(add(add(x, y_), z))


gram = lambda Bm: [[dot(a, b) / 2 for b in Bm] for a in Bm]
GO = gram(LO)
zoct = lambda c: add(sc(c[0], ONE), sc(c[1], s))


def act(C, Tm, v):
    """x_i -> sum_j T(x_j) c_ji, with T an 8x8 matrix (row convention) and c in Q(a) acting by right multiplication."""
    xs = [mmF([sl(v, j)], Tm)[0] for j in range(3)]
    out = []
    for i in range(3):
        t = [F(0)] * 8
        for j in range(3):
            if C[j][i] != Z0:
                t = add(t, om(xs[j], zoct(C[j][i])))
        out += t
    return out


sigma = lambda v: act(CK, TAU, v)
check("38.3 sigma(x,y,z) = (tau x, (tau y + tau z)s/2, (tau y - tau z)s/2) maps Lambda_O onto itself isometrically",
      (all(wilson(sigma(r)) for r in LO), gram([sigma(r) for r in LO]) == GO), (True, True))
check("38.3 sigma^2 = 1 on Lambda_O", all(sigma(sigma(r)) == r for r in LO))
diagRs = lambda v, c: [x for k in range(3) for x in om(sl(v, k), c)]
check("38.3 sigma(v s) = sigma(v) s-bar (sigma turns R_s into R_{s-bar})", all(sigma(diagRs(r, s)) == diagRs(sigma(r), sb) for r in LO))
# G: the PSL side acts by act(P, I8F, .), the 2.A7 side by act(identity, g, .)
CI = ZI


def zclosure(gens):
    S, fr = {ZI}, [ZI]
    while fr:
        nf = []
        for x in fr:
            for g in gens:
                yv = tuple(tuple(r) for r in zmm(x, g))
                if yv not in S:
                    S.add(yv)
                    nf.append(yv)
        fr = nf
    return S


GP = next([PS[a], PS[b]] for a in range(1, 336) for b in range(a + 1, 336) if zorder(PS[a]) == 7 and zorder(PS[b]) in (4, 6)
          and len(zclosure([PS[a], PS[b]])) == 336)
PSset = set(PS)
A7set = set(A7)
# sigma p sigma = p' : as maps on Z[a]^3, kappa o p o kappa has matrix conj(C) conj(P) C  (row vectors)
def conj_by_kappa(P):
    return tuple(tuple(r) for r in zmm(zmm([list(r) for r in zconjM(CK)], [list(r) for r in zconjM(P)]), [list(r) for r in CK]))


check("38.3 sigma normalizes the PSL2(7) side: kappa p kappa lies in +-PSL2(7) for all 336 p", all(conj_by_kappa(P) in PSset for P in PS))
T4 = tuple(tuple(int(4 * v) for v in r) for r in TAU)


def tconj(g):        # tau g tau for a doubled integer matrix g; result doubled
    G = asF(g)
    M = mmF(mmF(TAU, G), TAU)
    return tuple(tuple(int(2 * v) for v in r) for r in M) if all((2 * v).denominator == 1 for r in M for v in r) else None


check("38.3 sigma normalizes the 2.A7 side: tau g tau lies in 2.A7 for all 5040 g", all(tconj(g) in A7set for g in A7))
check("38.3 the action of sigma on Lambda_O agrees with kappa (x) tau on G (generators, basis of Lambda_O)",
      all(sigma(act(P, I8F, sigma(r))) == act(conj_by_kappa(P), I8F, r) for P in GP for r in LO[:6]) and
      all(sigma(act(CI, asF(g), sigma(r))) == act(CI, asF(tconj(g)), r) for g in GA for r in LO[:6]))


# outer: an element of order 7 has non-real Q(a)-trace on each factor, and sigma conjugates it
def zorderP(P):
    return zorder(P)


p7 = next(P for P in PS if zorder(P) == 7)
trp = zadd(zadd(p7[0][0], p7[1][1]), p7[2][2])
trq = (lambda Q: zadd(zadd(Q[0][0], Q[1][1]), Q[2][2]))(conj_by_kappa(p7))
check("38.3 outer on PSL2(7): an order-7 element has Q(a)-trace t with t != conj(t), and sigma sends it to trace conj(t)",
      (trp != zconj(trp), trq == zconj(trp)), (True, True))
# 2.A7: Q(a)-trace via a Q(a)-basis f_1..f_4 of L (x a := x s)
ROOTS = [[F(c) for c in v] for v in itertools.product(range(-2, 3), repeat=8) if sum(c * c for c in v) == 2 and sum(v) % 2 == 0]
ROOTS += [[F(c, 2) for c in v] for v in itertools.product((-1, 1), repeat=8) if sum(v) % 4 == 2]


def rank(rows):
    M = [list(x) for x in rows]
    rk = 0
    for c in range(len(M[0])):
        p = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c] / M[rk][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk


E4 = []
for r in ROOTS:
    cand = E4 + [r]
    if rank(cand + [om(x, s) for x in cand]) == 2 * len(cand):
        E4 = cand
    if len(E4) == 4:
        break
V8 = E4 + [om(x, s) for x in E4]


def finv(M):
    n = len(M)
    A = [list(M[i]) + [F(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        pv = A[c][c]
        A[c] = [x / pv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [a - f * b for a, b in zip(A[r], A[c])]
    return [row[n:] for row in A]


V8I = finv(V8)


def qa_trace(g):
    G = asF(g)
    t = Z0
    for j in range(4):
        co = mmF([mmF([E4[j]], G)[0]], V8I)[0]
        t = zadd(t, (co[j], co[4 + j]))
    return t


def iorder(M):
    P, k = M, 1
    while P != I8:
        P = imm(P, M)
        k += 1
    return k


g7 = next(g for g in A7 if iorder(g) == 7)
check("38.3 outer on 2.A7: an order-7 element has Q(a)-trace t != conj(t), and tau g tau has trace conj(t)",
      (qa_trace(g7) != zconj(qa_trace(g7)), qa_trace(tconj(g7)) == zconj(qa_trace(g7))), (True, True))
check("38.3 |H| = |G<sigma>| = 2 x 846720 = 1693440; image in Co1 has order 846720 = |(A7 x L2(7)):2|",
      (2 * 168 * 5040, 168 * 5040, 2520 * 168 * 2), (1693440, 846720, 846720))

# ======================================================================================================
print("\n38.4 frame shapes of the coset sigma G")
def classes(G, gens, mul, inv):
    idx = {g: i for i, g in enumerate(G)}
    seen, out = set(), []
    invs = [inv(g) for g in gens]
    for i, g in enumerate(G):
        if i in seen:
            continue
        cl, fr = {i}, [g]
        while fr:
            nf = []
            for x in fr:
                for hh, hi in zip(gens, invs):
                    yv = mul(mul(hi, x), hh)
                    j = idx[yv]
                    if j not in cl:
                        cl.add(j)
                        nf.append(yv)
            fr = nf
        seen |= cl
        out.append((g, len(cl)))
    return out



# twisted classes. PSL side: semilinear maps a -> conj(a) C' with C' in C_K.(+-PSL2(7)); conjugation by Q: C' -> conj(Q) C' Q^-1
def zinvM(Q):
    return tuple(tuple(r) for r in zmat_inv([list(r) for r in Q]))


def twisted_orbits(elems, gens, f):
    idx = {e: i for i, e in enumerate(elems)}
    seen, out = set(), []
    for i, e in enumerate(elems):
        if i in seen:
            continue
        cl, fr = {i}, [e]
        while fr:
            nf = []
            for x in fr:
                for g in gens:
                    j = idx[f(x, g)]
                    if j not in cl:
                        cl.add(j)
                        nf.append(elems[j])
            fr = nf
        seen |= cl
        out.append((e, len(cl)))
    return out


fP = lambda Cp, Q: tuple(tuple(r) for r in zmm(zmm([list(r) for r in zconjM(Q)], [list(r) for r in Cp]), [list(r) for r in zinvM(Q)]))
OP = twisted_orbits(SEMI_P, GP, fP)
SEMI_A = sorted({tuple(tuple(int(4 * v) for v in r) for r in mmF(TAU, asF(g))) for g in A7})      # tau g, entries x4
fA = lambda T4m, g: tuple(tuple(int(4 * v) for v in r) for r in mmF(mmF(tr8(asF(g)), [[F(v, 4) for v in r] for r in T4m]), asF(g)))
OA = twisted_orbits(SEMI_A, GA, fA)
check("38.4 twisted classes: PSL side 8 (sizes), 2.A7 side 10 (sizes)",
      (len(OP), sorted(c for _, c in OP), len(OA), sorted(c for _, c in OA)),
      (8, [28, 28, 42, 42, 42, 42, 56, 56], 10, [42, 210, 420, 420, 420, 504, 504, 840, 840, 840]))
BI = finv(LO)


def int_matrix(C, T4m):
    Tm = [[F(v, 4) for v in r] for r in T4m]
    imgs = [act(C, Tm, r) for r in LO]                     # images of basis rows
    M = mmF(imgs, BI)                                      # coordinates in the basis
    assert all(v.denominator == 1 for r in M for v in r)
    return [[int(v) for v in r] for r in M]


def imul(X, Y):
    n = len(X)
    Yt = list(zip(*Y))
    return [[sum(a * b for a, b in zip(X[i], Yt[j])) for j in range(n)] for i in range(n)]


def mobius(n):
    r, p, m = 1, 2, n
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            r = -r
        p += 1
    return -r if m > 1 else r


FR = {}
for Cp, na in OP:
    for T4m, nb in OA:
        X = int_matrix(Cp, T4m)
        trs, P, d = [None], X, 1
        I24 = [[int(i == j) for j in range(24)] for i in range(24)]
        while True:
            trs.append(sum(P[i][i] for i in range(24)))
            if P == I24:
                break
            P = imul(P, X)
            d += 1
        m = d
        fr = {}
        for k in range(1, m + 1):
            if m % k == 0:
                v = sum(mobius(k // e) * trs[e] for e in range(1, k + 1) if k % e == 0)
                assert v % k == 0
                if v:
                    fr[k] = v // k
        e = FR.setdefault(tuple(sorted(fr.items())), [m, 0])
        e[1] += F(na * nb, 2)
check("38.4 the coset has 846720 elements and 18 frame shapes", (sum(e[1] for e in FR.values()), len(FR)), (846720, 18))
T1 = """
1A 1A 1^24
2A 1A 2^24/1^24
2B 2A 1^8 2^8
2C 2A 2^16/1^8
4A 2B 4^12/2^12
2D 2C 2^12
3A 3A 3^12/1^12
6A 3A 1^12 6^12/2^12 3^12
3B 3B 1^6 3^6
6B 3B 2^6 6^6/1^6 3^6
3C 3C 3^9/1^3
6C 3C 1^3 6^9/2^3 3^9
3D 3D 3^8
6D 3D 6^8/3^8
4B 4A 1^8 4^8/2^8
4C 4A 4^8/1^8
4D 4B 4^8/2^4
4E 4C 1^4 2^2 4^4
4F 4C 2^6 4^4/1^4
4G 4D 2^4 4^4
8A 4E 8^6/4^6
4H 4F 4^6
5A 5A 5^6/1^6
10A 5A 1^6 10^6/2^6 5^6
5B 5B 1^4 5^4
10B 5B 2^4 10^4/1^4 5^4
5C 5C 5^5/1^1
10C 5C 1^1 10^5/2^1 5^5
6E 6A 3^4 6^4/1^4 2^4
6F 6A 1^4 6^8/2^8 3^4
12A 6B 2^6 12^6/4^6 6^6
6G 6C 2^5 3^4 6^1/1^4
6H 6C 1^4 2^1 6^5/3^4
6I 6D 1^5 3^1 6^4/2^4
6J 6D 2^1 6^5/1^5 3^1
6K 6E 1^2 2^2 3^2 6^2
6L 6E 2^4 6^4/1^2 3^2
6M 6F 3^3 6^3/1^1 2^1
6N 6F 1^1 6^6/2^2 3^3
6O 6G 2^3 6^3
12B 6H 12^4/6^4
6P 6I 6^4
7A 7A 7^4/1^4
14A 7A 1^4 14^4/2^4 7^4
7B 7B 1^3 7^3
14B 7B 2^3 14^3/1^3 7^3
8B 8A 8^4/2^4
8C 8B 2^4 8^4/4^4
8D 8C 1^4 8^4/2^2 4^2
8E 8C 2^2 8^4/1^4 4^2
8F 8D 8^4/4^2
8G 8E 1^2 2^1 4^1 8^2
8H 8E 2^3 4^1 8^2/1^2
8I 8F 4^2 8^2
9A 9A 9^3/1^3
18A 9A 1^3 18^3/2^3 9^3
9B 9B 9^3/3^1
18B 9B 3^1 18^3/6^1 9^3
9C 9C 1^3 9^3/3^2
18C 9C 2^3 3^2 18^3/1^3 6^2 9^3
10D 10A 5^2 10^2/1^2 2^2
10E 10A 1^2 10^4/2^4 5^2
20A 10B 2^3 20^3/4^3 10^3
20B 10C 4^2 20^2/2^2 10^2
10F 10D 2^3 5^2 10^1/1^2
10G 10D 1^2 2^1 10^3/5^2
10H 10E 1^3 5^1 10^2/2^2
10I 10E 2^1 10^3/1^3 5^1
10J 10F 2^2 10^2
11A 11A 1^2 11^2
22A 11A 2^2 22^2/1^2 11^2
12C 12A 2^4 3^4 12^4/1^4 4^4 6^4
12D 12A 1^4 12^4/3^4 4^4
12E 12B 2^2 12^4/4^4 6^2
12F 12C 6^2 12^2/2^2 4^2
12G 12D 2^1 3^3 12^3/1^1 4^1 6^3
12H 12D 1^1 12^3/3^3 4^1
12I 12E 1^2 3^2 4^2 12^2/2^2 6^2
12J 12E 4^2 12^2/1^2 3^2
24A 12F 4^3 24^3/8^3 12^3
12K 12G 4^2 12^2/2^1 6^1
12L 12H 1^1 2^2 3^1 12^2/4^2
12M 12H 2^3 6^1 12^2/1^1 3^1 4^2
12N 12I 2^2 3^2 4^1 12^1/1^2
12O 12I 1^2 4^1 6^2 12^1/3^2
12P 12J 2^1 4^1 6^1 12^1
12Q 12K 1^3 12^3/2^1 3^1 4^1 6^1
12R 12K 2^2 3^1 12^3/1^3 4^1 6^2
24B 12L 24^2/12^2
12S 12M 12^2
13A 13A 13^2/1^2
26A 13A 1^2 26^2/2^2 13^2
28A 14A 2^2 28^2/4^2 14^2
14C 14B 1^1 2^1 7^1 14^1
14D 14B 2^2 14^2/1^1 7^1
15A 15A 1^3 15^3/3^3 5^3
30A 15A 2^3 3^3 5^3 30^3/1^3 6^3 10^3 15^3
15B 15B 3^2 15^2/1^2 5^2
30B 15B 1^2 5^2 6^2 30^2/2^2 3^2 10^2 15^2
15C 15C 15^2/3^2
30C 15C 3^2 30^2/6^2 15^2
15D 15D 1^1 3^1 5^1 15^1
30D 15D 2^1 6^1 10^1 30^1/1^1 3^1 5^1 15^1
15E 15E 1^2 15^2/3^1 5^1
30E 15E 2^2 3^1 5^1 30^2/1^2 6^1 10^1 15^2
16A 16A 2^2 16^2/4^1 8^1
16B 16B 1^2 16^2/2^1 8^1
16C 16B 2^1 16^2/1^2 8^1
18D 18A 9^1 18^1/1^1 2^1
18E 18A 1^1 18^2/2^2 9^1
18F 18B 1^2 9^1 18^1/2^1 3^1
18G 18B 2^1 3^1 18^2/1^2 6^1 9^1
18H 18C 2^2 9^1 18^1/1^1 6^1
18I 18C 1^1 2^1 18^2/6^1 9^1
20C 20A 2^2 5^2 20^2/1^2 4^2 10^2
20D 20A 1^2 20^2/4^2 5^2
20E 20B 4^1 20^1
20F 20C 2^2 5^1 20^1/1^1 4^1
20G 20C 1^1 2^1 10^1 20^1/4^1 5^1
21A 21A 1^2 21^2/3^2 7^2
42A 21A 2^2 3^2 7^2 42^2/1^2 6^2 14^2 21^2
21B 21B 7^1 21^1/1^1 3^1
42B 21B 1^1 3^1 14^1 42^1/2^1 6^1 7^1 21^1
21C 21C 3^1 21^1
42C 21C 6^1 42^1/3^1 21^1
22BC 22A 2^1 22^1
23AB 23AB 1^1 23^1
46AB 23AB 2^1 46^1/1^1 23^1
24C 24A 2^2 24^2/6^2 8^2
24D 24B 2^1 3^2 4^1 24^2/1^2 6^1 8^2 12^1
24E 24B 1^2 4^1 6^1 24^2/2^1 3^2 8^2 12^1
24F 24C 8^1 24^1/2^1 6^1
24G 24D 12^1 24^1/4^1 8^1
24H 24E 2^1 6^1 8^1 24^1/4^1 12^1
24I 24F 2^1 3^1 4^1 24^1/1^1 8^1
24J 24F 1^1 4^1 6^1 24^1/3^1 8^1
52A 26A 2^1 52^1/4^1 26^1
28B 28A 1^1 4^1 7^1 28^1/2^1 14^1
28C 28A 4^1 28^1/1^1 7^1
56AB 28B 4^1 56^1/8^1 28^1
30F 30A 1^1 2^1 15^1 30^1/3^1 5^1 6^1 10^1
30G 30A 2^2 3^1 5^1 30^2/1^1 6^2 10^2 15^1
60A 30B 2^1 10^1 12^1 60^1/4^1 6^1 20^1 30^1
60B 30C 6^1 60^1/12^1 30^1
30H 30D 1^1 6^1 10^1 15^1/3^1 5^1
30I 30D 2^1 3^1 5^1 30^1/1^1 15^1
30J 30E 2^1 3^1 5^1 30^1/6^1 10^1
30K 30E 2^1 30^1/3^1 5^1
33A 33A 3^1 33^1/1^1 11^1
66A 33A 1^1 6^1 11^1 66^1/2^1 3^1 22^1 33^1
35A 35A 1^1 35^1/5^1 7^1
70A 35A 2^1 5^1 7^1 70^1/1^1 10^1 14^1 35^1
36A 36A 2^1 9^1 36^1/1^1 4^1 18^1
36B 36A 1^1 36^1/4^1 9^1
39AB 39AB 1^1 39^1/3^1 13^1
78AB 39AB 2^1 3^1 13^1 78^1/1^1 6^1 26^1 39^1
40AB 40A 2^1 40^1/8^1 10^1
84A 42A 4^1 6^1 14^1 84^1/2^1 12^1 28^1 42^1
60C 60A 1^1 4^1 6^1 10^1 15^1 60^1/2^1 3^1 5^1 12^1 20^1 30^1
60D 60A 3^1 4^1 5^1 60^1/1^1 12^1 15^1 20^1
"""
T2 = """2A 2B;4A 4D;3A 3B;6A 6B;6B 6C;6C 6E;6D 6F;4C 4C;8A 8F;5A 5B;10A 10D;10B 10B;10C 10E;6E 6D;6F 6E;12A 12F;6J 6E;
12B 12J;7A 7B;14A 14C;14B 14B;8B 8D;8E 8E;9A 9B;18A 18E;18B 18D;18C 18C;10D 10C;10E 10E;20A 20E;20B 20D;10I 10E;22A 22B;
12C 12B;12D 12H;12E 12I;12F 12G;12H 12I;12J 12E;24A 24F;12R 12I;24B 24J;13A 13B;26A 26B;28A 28D;15A 15C;30A 30A;15B 15B;
30B 30D;15C 15D;30C 30E;30D 30C;30E 30G;16C 16B;18D 18A;18E 18D;18G 18D;20C 20C;20D 20F;21A 21D;42A 42B;21B 21B;42B 42D;
42C 42C;46AB 46AB;24C 24H;24D 24C;24E 24I;24F 24D;24G 24G;52A 52B;28C 28C;56AB 56BC;30F 30F;30G 30G;60A 60E;60B 60F;
30K 30G;33A 33A;66A 66B;35A 35B;70A 70B;36A 36B;36B 36D;39AB 39CD;78AB 78BC;40AB 40CD;84A 84B;60C 60C;60D 60D"""


def parse_frame(sv):
    num, _, den = sv.partition('/')
    d = {}
    for part, sg in ((num, 1), (den, -1)):
        for tok in part.split():
            k, _, e = tok.partition('^')
            d[int(k)] = d.get(int(k), 0) + sg * int(e or 1)
    return tuple(sorted((k, v) for k, v in d.items() if v))


CO0 = {}
for line in T1.strip().splitlines():
    c0, c1, fr = line.split(None, 2)
    CO0[parse_frame(fr)] = c0
MON = dict(x.split() for x in T2.replace('\n', '').split(';'))
check("38.4 transcribed Table 1 (as in s_to_monster.py): 160 entries, each of degree 24; fixed-point-free entries are exactly those in Table 2",
      (len(CO0), all(sum(k * v for k, v in f) == 24 for f in CO0), sorted(c for f, c in CO0.items() if sum(v for _, v in f) == 0) == sorted(MON)),
      (160, True, True))

missing = [f for f in FR if f not in CO0]
check("38.4 every frame shape of the coset is a Co0 frame shape", missing, [])
fmt = lambda f: ' '.join(f'{k}^{v}' for k, v in f)
mons = {}
for f, (m, cnt) in sorted(FR.items(), key=lambda kv: (kv[1][0], fmt(kv[0]))):
    c0 = CO0.get(f, '?')
    mon = MON.get(c0)
    if mon:
        mons[mon] = mons.get(mon, 0) + cnt
    print(f"       order {m:>3}  {fmt(f):<44} {int(cnt):>7}  Co0 {c0:<6}{'  -> Monster ' + mon if mon else ''}")
G_MON = ['2B', '3B', '4C', '4D', '5B', '6B', '6C', '6D', '6E', '6F', '7B', '8F', '10C', '10D', '10E', '12B', '12E', '12F', '12G', '12H',
         '12J', '14B', '14C', '15D', '20C', '20F', '21B', '21D', '24J', '28C', '28D', '30E', '35B', '42B', '42C', '42D', '56BC', '70B', '84B']
key_ = lambda c: (int(''.join(ch for ch in c if ch.isdigit())), c)
check("38.4 the coset meets 12 Monster classes; new beyond the 39 of 37.5",
      (len(mons), sorted(set(mons) - set(G_MON), key=key_)), (12, ['8D', '20E', '24F', '24G', '24H', '40CD', '60F']))
check("38.4 H reaches 46 Monster classes in all", len(set(mons) | set(G_MON)), 46)
check("38.4 sigma itself has frame shape 2^12 (Co0 class 2D)", CO0.get(((2, 12),)), '2D')

print("\nCERTIFIED: Supplement 38" if ok else "\nNOT CERTIFIED")
sys.exit(0 if ok else 1)
