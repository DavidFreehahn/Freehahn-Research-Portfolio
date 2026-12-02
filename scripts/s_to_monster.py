#!/usr/bin/env python3
"""s_to_monster.py -- from Wilson's s to the Monster (Master 12, Supplement 37).

L is E8 in Wilson's octonion coordinates (i_t i_{t+1} = i_{t+3}), s = (-1 + i_0 + ... + i_6)/2, and
Lambda_O = {(x,y,z) in L^3 : x+y, y+z, z+x in Ls; x+y+z in L s-bar} is Wilson's Leech lattice.

37.1  w = i_0 + ... + i_6 = 2s + 1 satisfies w^2 = -7, so u = w / sqrt 7 is a unit imaginary octonion and
      s = (-1 + sqrt7 u)/2. L_w and R_w both square to -7; they agree on V+ = Q1 + Qs and are opposite on V-
      (w x = -x w). Also tan(arg s) = -sqrt 7.
37.2  The step x -> s x s^{-1} = s x s-bar / 2 fixes V+ and turns V- through the angle with cosine -3/4; on V- it is
      left multiplication by s/sqrt2, done twice. Since -3/4 is not 0, +-1/2 or +-1, Niven's theorem says the angle
      is not a rational multiple of pi: the step never returns (s^2/2 is not an algebraic integer).
37.3  The Z[a]-isometries of the Barnes lattice M = {a in Z[a]^3 : a mod a in rep, a mod a-bar in even} form
      +-PSL2(7), 336 elements; the isometries of L commuting with R_s form 2.A7, 5040 elements (27.8). Acting on the
      slots through right multiplication by Z[s], and diagonally, both preserve Lambda_O and commute, giving
      PSL2(7) x 2.A7 (order 846720) inside Co0 = Aut(Lambda_O).
37.4  Its elements have 54 distinct frame shapes on the 24-dimensional space. Each is the frame shape of a Co0 class
      in Duncan & Mack-Crane, arXiv:1409.3829, Table 1 (transcribed below). 39 are fixed-point-free; by the
      Conway-Norton correspondence (same paper, Table 2) they belong to 39 distinct classes of the Monster,
      2B to 84B, covering 675559 of the 846720 elements.
37.5  Cited arithmetic used in the discussion: 196883 = 47 * 59 * 71; 196884 = 300 + 196560 + 24; the shells of L are
      240 sigma_3(n); the Leech counts are 65520/691 (sigma_11(n) - tau(n)) for n = 1, 2, 3.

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
check("a Z-basis of L (rows in L)", all(inL(b) for b in BASIS))

# ======================================================================================================
print("\n37.1 the octonion i inside s")
w = [F(0)] + [F(1)] * 7
check("37.1 w = i_0 + ... + i_6 = 2s + 1, and w^2 = -7", (w == add(sc(2, s), ONE), om(w, w) == sc(-7, ONE)), (True, True))
check("37.1 L_w^2 = R_w^2 = -7 on a basis of L",
      all(om(w, om(w, b)) == sc(-7, b) and om(om(b, w), w) == sc(-7, b) for b in BASIS))
VP = [ONE, s]
VM = [[F(0)] + [F(int(k == j)) - F(int(k == j + 1)) for k in range(7)] for j in range(6)]   # i_j - i_{j+1}
check("37.1 on V+: w x = x w;  on V-: w x = -x w",
      (all(om(w, x) == om(x, w) for x in VP), all(om(w, x) == sc(-1, om(x, w)) for x in VM)), (True, True))
ims = sum(c * c for c in s[1:])
check("37.1 Re s = -1/2 and |Im s|^2 = 7/4, so tan^2(arg s) = 7 with Re s < 0: tan(arg s) = -sqrt 7",
      (s[0], ims, ims / s[0] ** 2), (F(-1, 2), F(7, 4), F(7)))

# ======================================================================================================
print("\n37.2 the step x -> s x s^{-1}")
step = lambda x: sc(h, om(om(s, x), sb))
check("37.2 well defined: s (x s-bar) = (s x) s-bar on a basis (flexible law)", all(om(s, om(b, sb)) == om(om(s, b), sb) for b in BASIS))
check("37.2 fixes V+", all(step(x) == x for x in VP))
pairs = VM + [add(a, b) for a, b in itertools.combinations(VM, 2)]
inVm = lambda x: x[0] == 0 and sum(x[1:]) == 0
check("37.2 on V-: maps V- to V-, keeps length, and <x, step x> = -3/4 |x|^2 (basis and pair sums, so for all x)",
      all(inVm(step(x)) and dot(step(x), step(x)) == dot(x, x) and dot(x, step(x)) == F(-3, 4) * dot(x, x) for x in pairs))
check("37.2 on V-: step = (left multiplication by s/sqrt 2) twice, i.e. s(s x)/2", all(step(x) == sc(h, om(s, om(s, x))) for x in VM))
s2 = om(s, s)
check("37.2 s^2 = -s - 2, so s^2/2 = -1 - s/2 is not in Z[s] (not an algebraic integer); cos = -3/4 is not in {0, +-1/2, +-1}",
      (s2 == add(sc(-1, s), sc(-2, ONE)), F(-3, 4) in (0, F(1, 2), F(-1, 2), 1, -1)), (True, False))
x0 = VM[0]
y, back = x0, None
for k in range(1, 61):
    y = step(y)
    if y == x0:
        back = k
        break
check("37.2 the orbit of i_0 - i_1 does not return within 60 steps", back, None)

# ======================================================================================================
print("\n37.3 PSL2(7) x 2.A7 inside Aut(Lambda_O)")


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
check("37.3 the Barnes lattice M(rep) has 42 vectors of norm 4 (its minimum)", len(MIN), 42)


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


cen = {}
for M in PS:
    o = zorder(M)
    cen[o] = cen.get(o, 0) + 1
check("37.3 Z[a]-isometries of M(rep): 336, with the element orders of +-PSL2(7)", (len(PS), sorted(cen.items())),
      (336, [(1, 1), (2, 43), (3, 56), (4, 84), (6, 56), (7, 48), (14, 48)]))

# 2.A7: two generators (doubled integer matrices, x -> x G in octonion coordinates)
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
check("37.3 the two generators are isometries of L commuting with R_s",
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


cen = {}
for M in A7:
    o = iorder(M)
    cen[o] = cen.get(o, 0) + 1
check("37.3 they generate 5040 elements with the element orders of 2.A7 (as in 27.8)", (len(A7), sorted(cen.items())),
      (5040, [(1, 1), (2, 1), (3, 350), (4, 210), (5, 504), (6, 350), (7, 720), (8, 1260), (10, 504), (12, 420), (14, 720)]))

# Lambda_O and the two actions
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
check("37.3 B_O spans Lambda_O (rows satisfy Wilson's rule; Gram even, integral, det 1)",
      (all(wilson(r) for r in LO), all(g.denominator == 1 for r in GO for g in r), all(GO[i][i] % 2 == 0 for i in range(24)), zdet(GO)),
      (True, True, True, 1))
zoct = lambda c: add(sc(c[0], ONE), sc(c[1], s))          # m + n a  ->  m + n s


def act_P(C, v):
    out = []
    for i in range(3):
        t = [F(0)] * 8
        for j in range(3):
            t = add(t, om(sl(v, j), zoct(C[j][i])))
        out += t
    return out


def act_A(g, v):
    G = asF(g)
    return [x for k in range(3) for x in mmF([sl(v, k)], G)[0]]


# a generating pair of the PSL side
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
for nm, gens_, act in (("PSL2(7) side", GP, act_P), ("2.A7 side", GA, act_A)):
    imgs_ok = all(all(wilson(act(g, r)) for r in LO) and gram([act(g, r) for r in LO]) == GO for g in gens_)
    check(f"37.3 generators of the {nm} map Lambda_O onto itself isometrically", imgs_ok)
check("37.3 the two sides commute (on the basis of Lambda_O)",
      all(act_P(p, act_A(g, r)) == act_A(g, act_P(p, r)) for p in GP for g in GA for r in LO))

# ======================================================================================================
print("\n37.4 frame shapes on the Leech lattice, and the Monster")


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


PSl = sorted(PS)
CP = classes(PSl, GP, lambda X, Y: tuple(tuple(r) for r in zmm(X, Y)), lambda X: tuple(tuple(r) for r in zmat_inv([list(r) for r in X])))
CA = classes(A7, GA, imm, lambda X: tuple(tuple(X[j][i] for j in range(8)) for i in range(8)))
check("37.4 conjugacy classes: 12 in +-PSL2(7), 16 in 2.A7", (len(CP), len(CA)), (12, 16))

# 2.A7 as 4x4 matrices over Q(a): basis f_1..f_4 of roots with f_i, f_i s independent
ROOTS = []
for v in itertools.product(range(-2, 3), repeat=8):
    if sum(c * c for c in v) == 2 and sum(v) % 2 == 0:
        ROOTS.append([F(c) for c in v])
for v in itertools.product((-1, 1), repeat=8):
    if sum(v) % 4 == 2:
        ROOTS.append([F(c, 2) for c in v])
check("37.4 240 roots of L", len(ROOTS), 240)
E4 = []
for r in ROOTS:
    cand = E4 + [r]
    rows = cand + [om(x, s) for x in cand]          # keep r if f_i, f_i s (i <= k) stay linearly independent
    M = [list(x) for x in rows]
    rk = 0
    for c in range(8):
        p = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c] / M[rk][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    if rk == len(rows):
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


def qa_matrix(g):
    """4x4 matrix over Q(a) of the Q(a)-linear map x -> x G (columns: images of f_j)."""
    G = asF(g)
    cols = []
    for j in range(4):
        img = mmF([E4[j]], G)[0]
        co = mmF([img], V8I)[0]                       # coordinates in f_1..f_4, f_1 s..f_4 s
        cols.append([(co[i], co[4 + i]) for i in range(4)])
    return [[cols[j][i] for j in range(4)] for i in range(4)]


def ztrace(M):
    t = Z0
    for i in range(len(M)):
        t = zadd(t, M[i][i])
    return t


check("37.4 Q(a)-trace check: Tr_{Q(a)/Q} of the 4x4 trace equals the trace on L (all 16 class representatives)",
      all(ztr(ztrace(qa_matrix(g))) == sum(F(g[i][i], 2) for i in range(8)) for g, _ in CA))
NMAX = 168


def trace_powers(M, n):
    out, P = [None], M
    for d in range(1, n + 1):
        out.append(ztrace(P))
        P = zmm(P, M)
    return out


TP = [trace_powers([list(r) for r in C], NMAX) for C, _ in CP]
TA = [trace_powers(qa_matrix(g), NMAX) for g, _ in CA]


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


# direct cross-check of the tensor formula on the 24-dimensional space for a few pairs
def full_trace(C, g):
    return sum(dot([F(int(k == i)) for k in range(24)], act_A(g, act_P(C, [F(int(k == i)) for k in range(24)]))) for i in range(24))


sample = [(a, b) for a in (0, 3, 7) for b in (0, 5, 11)]
check("37.4 the 24-dimensional trace equals Tr(tr(p) tr(g)) on sampled class pairs",
      all(full_trace(CP[a][0], CA[b][0]) == ztr(zmul(TP[a][1], TA[b][1])) for a, b in sample))
FR = {}
for a, (C, na) in enumerate(CP):
    for b, (g, nb) in enumerate(CA):
        tr = [None] + [ztr(zmul(TP[a][d], TA[b][d])) for d in range(1, NMAX + 1)]
        m = next(d for d in range(1, NMAX + 1) if tr[d] == 24)
        fr = {}
        for k in range(1, m + 1):
            if m % k == 0:
                v = sum(mobius(k // d) * tr[d] for d in range(1, k + 1) if k % d == 0)
                assert v % k == 0
                if v:
                    fr[k] = v // k
        key = tuple(sorted(fr.items()))
        e = FR.setdefault(key, [m, 0])
        e[1] += F(na * nb, 2)
check("37.4 the elements of PSL2(7) x 2.A7: 846720 in all, with 54 distinct frame shapes",
      (sum(e[1] for e in FR.values()), len(FR)), (846720, 54))

# Co0 frame shapes (Duncan & Mack-Crane 2014, Table 1) and the Monster classes of the fixed-point-free ones (Table 2)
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
check("37.4 transcribed Table 1: 160 entries, each of degree 24; fixed-point-free entries are exactly those in Table 2",
      (len(CO0), all(sum(k * v for k, v in f) == 24 for f in CO0), sorted(c for f, c in CO0.items() if sum(v for _, v in f) == 0) == sorted(MON)),
      (160, True, True))
missing = [f for f in FR if f not in CO0]
check("37.4 every one of the 54 frame shapes is a Co0 frame shape", missing, [])
fmt = lambda f: ' '.join(f'{k}^{v}' for k, v in f)
hits = {}
for f, (m, cnt) in sorted(FR.items(), key=lambda kv: (kv[1][0], fmt(kv[0]))):
    c0 = CO0.get(f, '?')
    mon = MON.get(c0)
    if mon:
        hits[mon] = hits.get(mon, 0) + cnt
    print(f"       order {m:>3}  {fmt(f):<44} {int(cnt):>7}  Co0 {c0:<6}{'  -> Monster ' + mon if mon else ''}")
check("37.4 fixed-point-free shapes: 39, giving 39 distinct Monster classes, 675559 elements",
      (sum(1 for f in FR if sum(v for _, v in f) == 0), len(hits), int(sum(hits.values()))), (39, 39, 675559))
check("37.4 Monster classes reached",
      sorted(hits, key=lambda c: (int(''.join(ch for ch in c if ch.isdigit())), c)),
      ['2B', '3B', '4C', '4D', '5B', '6B', '6C', '6D', '6E', '6F', '7B', '8F', '10C', '10D', '10E', '12B', '12E', '12F',
       '12G', '12H', '12J', '14B', '14C', '15D', '20C', '20F', '21B', '21D', '24J', '28C', '28D', '30E', '35B', '42B',
       '42C', '42D', '56BC', '70B', '84B'])

# ======================================================================================================
print("\n37.5 cited arithmetic")
sig = lambda k, n: sum(d ** k for d in range(1, n + 1) if n % d == 0)
check("37.5 196883 = 47 * 59 * 71 and 196884 = 300 + 196560 + 24 (300 = 24*25/2)", (47 * 59 * 71, 300 + 196560 + 24, 24 * 25 // 2), (196883, 196884, 300))
shell = {}
for v in itertools.product(range(-2, 3), repeat=8):
    n = sum(c * c for c in v)
    if n and n <= 8 and sum(v) % 2 == 0:
        shell[n] = shell.get(n, 0) + 1
for v in itertools.product((-5, -3, -1, 1, 3, 5), repeat=8):
    n4 = sum(c * c for c in v)
    if n4 <= 32 and sum(v) % 4 == 2:
        shell[n4 // 4] = shell.get(n4 // 4, 0) + 1
check("37.5 shells of L with |x|^2 = 2n, n = 1..4, equal 240 sigma_3(n)", [shell[2 * n] for n in range(1, 5)], [240 * sig(3, n) for n in range(1, 5)])
tau = {1: 1, 2: -24, 3: 252}
check("37.5 Leech counts 65520/691 (sigma_11(n) - tau(n)), n = 1, 2, 3", [F(65520, 691) * (sig(11, n) - tau[n]) for n in (1, 2, 3)], [0, 196560, 16773120])

print("\nCERTIFIED: Supplement 37" if ok else "\nNOT CERTIFIED")
sys.exit(0 if ok else 1)
