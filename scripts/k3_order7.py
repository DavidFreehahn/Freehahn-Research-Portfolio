#!/usr/bin/env python3
"""k3_order7.py -- structure no. 7 and the K3 surfaces with a symplectic automorphism of order 7 (Master 12, Supplement 50).

Wilson's octonions, coordinates (1; i_0..i_6) with i_t i_{t+1} = i_{t+3}; L = E8, s = (-1 + i_0 + ... + i_6)/2, and Wilson's
Leech lattice Lambda_O of octonion triples. Structures no. 7 and no. 8 are left and right multiplication by s (28).

50.1  The index shift g: i_t -> i_{t+1} and the doubling d: i_t -> i_{2t} are algebra automorphisms fixing s and preserving
      L; <g, d> = 7:3. On V_- = {x_inf = 0, sum x_t = 0} (the A6 of 36.3): R_s = g^3 + g^5 + g^6 and L_s = g + g^2 + g^4.
      Slotwise, g preserves Lambda_O and commutes with L_s and R_s. Its trace is 3, so its frame shape is 1^3 7^3. Its fixed
      lattice is Lambda_+ (rank 6, det 7^3) and the lattice it moves is Lambda_- (rank 18, det 7^3) of 36.5.
50.2  Lambda_- is isometric to Omega_7(-1), the coinvariant lattice of a symplectic automorphism of order 7 of a K3 surface
      (Garbagnati-Sarti 2007, Prop. 4.6; Gram matrix as printed, Cited): 18 explicit vectors of Lambda_- have Gram matrix
      -M_GS, and det M_GS = 343 = det Lambda_-, so they are a basis. This closes the first half of Open 36.8.
50.3  tau (38.1) inverts g, commutes with d, and turns L_s into L_{s-bar} as well as R_s into R_{s-bar}. So sigma = kappa (x) tau
      (38.3) is a twist of no. 7 as well as of no. 8, and sigma g sigma = g^-1. Every twist of no. 7 is sigma a with a in
      Aut(no. 7) = +-PSL2(7) (Barnes side) x <g, d>; there are exactly 392 (56 x 7), in two classes of 196, as in 41.4;
      every one inverts g. The part of Lambda_O fixed by g and the twist has rank 3, with determinant 392 in sigma's class
      and 56 in the other.
50.4  The order-7 elements of the PSL2(7) side have trace -4 (frame shape 1^-4 7^4): they fix nothing.
50.5  The Klein quartic K3 surface x^3y + y^3z + z^3x + w^4 = 0 carries the same configuration: phi = diag(z, z^4, z^2, 1)
      (z = e^{2 pi i/7}) and the cyclic permutation psi of x, y, z are symplectic and generate 7:3; complex conjugation c and
      c e (e: w -> iw) are antiholomorphic involutions that invert phi and commute with psi. Exponent arithmetic only.
51.0  Garbagnati-Sarti's symplectic automorphism sigma* of order 7, rebuilt from their elliptic K3 surface (three I_7
      fibres, a 7-torsion section t_1 meeting C(1)_1, C(2)_2, C(3)_3; sigma = translation by t_1): their basis b_1..b_18
      (with b_13 = C(1)_6 - C(2)_1, note 51.4) has Gram matrix M_GS, and sigma* is an integral isometry of order 7,
      trace -3, acting trivially on the discriminant group.
51.1  An explicit isometry X of Lambda_- with X o g = sigma* o X: the isometry of 50.2 can be chosen to carry g to sigma*.
51.2  g and d act trivially on the discriminant group of Lambda_-; the twist sigma, -1 and an order-7 element of the
      Barnes-side PSL2(7) (trace -3 on Lambda_-) do not.
52    The two twist classes of no. 7 are the two glues of 41.4: for each, a D12 frame of the fixed lattice, its code over
      F_7, a signed permutation onto C_39 (odd for sigma's class, even for the other), and the explicit isometry of
      pairs onto Lambda(D12-, C_39), resp. Lambda(D12+, C_39), with L_s -> alpha and the twist -> complex conjugation.

Exact rational arithmetic, standard library only, under a minute. Exit 0 iff every check passes.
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
    print(f"[{'PASS' if good else 'FAIL'}] {label}" + ("" if good else f"\n       found:    {got!r}\n       expected: {want!r}"),
          flush=True)


# ---------------- octonions (as in scripts/s_twist.py) ----------------
T = {}
for i in range(8):
    T[(0, i)] = (1, i)
    T[(i, 0)] = (1, i)
for i in range(1, 8):
    T[(i, i)] = (-1, 0)
for t in range(7):
    a_, b_, c_ = [1 + (t + k) % 7 for k in (0, 1, 3)]
    for x, y, z in [(a_, b_, c_), (b_, c_, a_), (c_, a_, b_)]:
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
I8 = [[F(int(i == j)) for j in range(8)] for i in range(8)]
B2 = [[1, 1, 1, 1, 1, 1, 1, -1], [0, 2, 0, 2, 2, 2, 2, -2], [0, 0, 2, 2, 2, 2, 2, -2], [0, 0, 0, 2, 4, 2, 2, -2],
      [0, 0, 0, 0, 2, -2, 0, 0], [0, 0, 0, 0, 0, 2, -2, 0], [0, 0, 0, 0, 0, 0, 2, -2], [0, 0, 0, 0, 0, 0, 0, 4]]
BASIS = [[F(c, 2) for c in r] for r in B2]
mm = lambda X, Y: [[sum(X[i][k] * Y[k][j] for k in range(len(Y)) if X[i][k]) for j in range(len(Y[0]))] for i in range(len(X))]
app = lambda v, M: [sum(v[k] * M[k][j] for k in range(len(M)) if v[k]) for j in range(len(M[0]))]     # row vector times matrix


def mpow(M, k):
    R = [[F(int(i == j)) if isinstance(M[0][0], F) else int(i == j) for j in range(len(M))] for i in range(len(M))]
    for _ in range(k):
        R = mm(R, M)
    return R


def lmat(fun):                       # 8x8, row convention: row k = fun(e_k)
    return [fun(unit(k)) for k in range(8)]


def perm_index(f):
    return lmat(lambda x: [x[0]] + [x[1 + next(t for t in range(7) if f(t) % 7 == j)] for j in range(7)])


g8 = perm_index(lambda t: t + 1)
d8 = perm_index(lambda t: 2 * t)
LS8, RS8 = lmat(lambda x: om(s, x)), lmat(lambda x: om(x, s))
LSB8, RSB8 = lmat(lambda x: om(sb, x)), lmat(lambda x: om(x, sb))
REFL = [[F(int(i == j)) - s[i] * s[j] for j in range(8)] for i in range(8)]
PERM = [[F(int(j == (0 if i == 0 else 1 + (-(i - 1)) % 7))) for j in range(8)] for i in range(8)]
TAU = mm(REFL, PERM)                 # 38.1: reflect in s, then i_t -> i_{-t}


def is_automorphism(M):
    return all(app(om(unit(i), unit(j)), M) == om(app(unit(i), M), app(unit(j), M)) for i in range(8) for j in range(8))


print("50.1 the order-7 symmetry on the octonions")
check("g (i_t -> i_{t+1}) and d (i_t -> i_{2t}) are algebra automorphisms that fix s and map L onto L",
      (is_automorphism(g8), is_automorphism(d8), app(s, g8) == s, app(s, d8) == s,
       all(inL(app(r, g8)) for r in BASIS), all(inL(app(r, d8)) for r in BASIS)), (True,) * 6)
check("g^7 = 1, d^3 = 1, d^-1 g d = g^2: <g, d> = 7:3",
      (mpow(g8, 7) == I8, mpow(d8, 3) == I8, mm(mm(mpow(d8, 2), g8), d8) == mpow(g8, 2)), (True, True, True))
VM = [[F(0)] + [F(int(k == j)) - F(int(k == j + 1)) for k in range(7)] for j in range(6)]          # basis of V_-
P1 = [[a + b + c for a, b, c in zip(*rows)] for rows in zip(g8, mpow(g8, 2), mpow(g8, 4))]
P3 = [[a + b + c for a, b, c in zip(*rows)] for rows in zip(mpow(g8, 3), mpow(g8, 5), mpow(g8, 6))]
check("on V_- (the A6): R_s = g^3 + g^5 + g^6 and L_s = g + g^2 + g^4 (the two Gauss periods of g)",
      (all(app(v, RS8) == app(v, P3) for v in VM), all(app(v, LS8) == app(v, P1) for v in VM)), (True, True))
check("tau^2 = 1, tau g tau = g^-1, tau d tau = d",
      (mm(TAU, TAU) == I8, mm(mm(TAU, g8), TAU) == mpow(g8, 6), mm(mm(TAU, d8), TAU) == d8), (True, True, True))
check("tau turns L_s into L_s-bar and R_s into R_s-bar; L_s-bar commutes with R_s",
      (mm(mm(TAU, LS8), TAU) == LSB8, mm(mm(TAU, RS8), TAU) == RSB8, mm(LSB8, RS8) == mm(RS8, LSB8)), (True, True, True))

# ---------------- Wilson's Leech lattice (basis as in scripts/s_twist.py) ----------------
B_O = [[-4,4,-4,-4,-4,-12,-4,4,-4,4,-4,-4,-4,-12,-4,4,0,0,0,0,0,0,0,0],[0,-8,8,0,0,8,0,-8,0,0,0,0,-8,8,0,0,0,0,0,0,8,-8,0,0],[12,-4,-4,-4,4,4,4,-4,4,-4,4,4,4,4,4,4,0,0,0,0,0,8,0,-8],[0,8,0,0,-8,0,-8,8,0,0,0,0,0,-8,0,8,0,0,0,0,0,8,0,-8],[-12,-4,4,4,-4,4,-4,4,4,4,-4,-4,-4,-4,-4,4,0,0,-8,0,8,0,0,0],[8,8,-8,-8,8,-8,8,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[-12,-4,4,4,4,-4,4,-4,-4,4,-4,-4,-4,-12,-4,4,0,0,0,0,0,0,0,0],[8,0,0,8,0,8,0,-8,8,0,0,0,8,0,0,0,0,0,-8,0,0,8,0,0],[-8,-8,8,8,8,8,-8,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[4,-4,4,4,-4,-12,-4,4,4,4,-4,-4,-4,-4,-4,4,0,0,-8,0,8,0,0,0],[0,0,0,0,-8,-8,8,8,-8,0,0,0,0,-8,0,0,0,0,8,0,-8,0,0,0],[-4,4,-4,12,-4,4,-4,4,4,-4,4,4,4,12,4,-4,0,0,0,0,0,0,0,0],[4,4,-4,-4,4,-4,-4,-4,-8,0,0,0,8,-8,0,-8,-4,-4,4,4,-4,4,4,4],[-4,-4,4,4,4,12,-4,-4,-4,-4,-4,4,4,4,4,4,0,0,0,0,8,0,0,-8],[0,0,-8,0,0,-8,8,8,0,0,0,0,0,0,0,0,0,0,-8,0,0,8,8,-8],[0,-8,0,0,8,8,0,-8,4,4,4,4,-4,4,4,4,-4,4,4,4,4,4,-4,-4],[0,0,8,8,0,8,0,8,0,8,0,0,0,0,0,-8,0,0,-8,0,8,0,0,0],[0,8,0,0,0,-8,-8,8,0,0,0,0,-8,0,0,8,0,-8,8,0,0,0,0,0],[-4,4,-4,4,4,4,4,-4,8,0,0,0,8,8,0,-8,4,-4,4,-4,-4,-4,-4,4],[-4,12,-4,4,-4,4,-4,4,-4,-4,-4,-4,4,-4,-4,-4,0,0,-8,0,0,8,0,0],[-4,4,-4,-4,-4,-4,-12,4,0,0,0,0,0,-8,8,0,-4,-4,4,4,-4,4,4,4],[4,-4,-4,4,12,-4,4,-4,0,0,8,0,8,0,0,0,4,4,4,-4,-4,4,4,-4],[0,0,-8,-8,0,-8,8,0,-4,-4,-4,4,4,-4,4,-4,4,-4,4,4,-4,4,4,-4],[-4,12,-4,-4,-4,-4,-4,4,4,4,-4,4,4,-4,-4,4,0,0,-8,-8,0,0,0,0]]
LO = [[F(c, 8) for c in r] for r in B_O]
sl = lambda v, k: v[8 * k:8 * k + 8]
inLs = lambda y: inL(sc(h, om(y, sb)))
inLsb = lambda y: inL(sc(h, om(y, s)))


def wilson(v):
    x, y_, z = sl(v, 0), sl(v, 1), sl(v, 2)
    return all(inL(p) for p in (x, y_, z)) and inLs(add(x, y_)) and inLs(add(y_, z)) and inLs(add(z, x)) and inLsb(add(add(x, y_), z))


GO_EXACT = [[dot(a, b) / 2 for b in LO] for a in LO]
GO = [[int(x) for x in r] for r in GO_EXACT]          # converted only after the check below


def inverse(M):
    n = len(M)
    A = [[F(x) for x in M[i]] + [F(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        iv = 1 / A[c][c]
        A[c] = [x * iv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [row[n:] for row in A]


LOI = inverse(LO)


def coords(v):
    c = app(v, LOI)
    assert all(x.denominator == 1 for x in c), "not in Lambda_O"
    return [int(x) for x in c]


def mat(fun):                       # 24x24 integer matrix in the basis LO, row convention
    return [coords(fun(r)) for r in LO]


def det(M):
    A = [[F(x) for x in r] for r in M]
    n, d = len(A), F(1)
    for i in range(n):
        p = next((r for r in range(i, n) if A[r][i] != 0), None)
        if p is None:
            return 0
        if p != i:
            A[i], A[p] = A[p], A[i]
            d = -d
        d *= A[i][i]
        for r in range(i + 1, n):
            f = A[r][i] / A[i][i]
            if f:
                A[r] = [a - f * b for a, b in zip(A[r], A[i])]
    return d


def int_kernel(Mt):
    """Z-basis of {x in Z^n : x Mt = 0}, Mt an integer n x m matrix (unimodular row reduction)."""
    n, m = len(Mt), len(Mt[0])
    rows = [list(Mt[i]) + [int(i == k) for k in range(n)] for i in range(n)]
    r = 0
    for col in range(m):
        while True:
            nz = [i for i in range(r, n) if rows[i][col] != 0]
            if not nz:
                break
            i0 = min(nz, key=lambda i: abs(rows[i][col]))
            rows[r], rows[i0] = rows[i0], rows[r]
            for i in range(r + 1, n):
                if rows[i][col]:
                    q = rows[i][col] // rows[r][col]
                    rows[i] = [a - q * b for a, b in zip(rows[i], rows[r])]
            if all(rows[i][col] == 0 for i in range(r + 1, n)):
                r += 1
                break
    return [row[m:] for row in rows if not any(row[:m])]


imm = lambda X, Y: [[sum(X[i][k] * Y[k][j] for k in range(24) if X[i][k]) for j in range(24)] for i in range(24)]
I24 = [[int(i == j) for j in range(24)] for i in range(24)]
sub = lambda X, Y: [[a - b for a, b in zip(r, q)] for r, q in zip(X, Y)]
gram_of = lambda K: [[sum(K[i][a] * GO[a][b] * K[j][b] for a in range(24) if K[i][a] for b in range(24) if K[j][b])
                      for j in range(len(K))] for i in range(len(K))]


def slotwise(M8):
    return lambda v: app(sl(v, 0), M8) + app(sl(v, 1), M8) + app(sl(v, 2), M8)


print("\n50.1 the order-7 symmetry on Lambda_O")
check("every half dot product of the basis is an integer, so the integer Gram matrix GO is exact (Review 51.5)",
      all(x.denominator == 1 for r in GO_EXACT for x in r))
check("the basis is in Lambda_O, and its Gram matrix (half the dot product) has determinant 1",
      (all(wilson(r) for r in LO), det(GO)), (True, 1))
G = mat(slotwise(g8))
D = mat(slotwise(d8))
LS, RS = mat(slotwise(LS8)), mat(slotwise(RS8))
LSB, RSB = mat(slotwise(LSB8)), mat(slotwise(RSB8))
check("g and d map Lambda_O onto itself, isometrically (slotwise)",
      (gram_of(G) == GO, gram_of(D) == GO), (True, True))
check("g and d commute with L_s and with R_s on Lambda_O",
      all(imm(X, Y) == imm(Y, X) for X in (G, D) for Y in (LS, RS)))
G7 = [mpow(G, k) for k in range(8)]
check("g has order 7 on Lambda_O, and tr g^k = 3 for k = 1..6: characteristic polynomial (x-1)^6 Phi_7^3, frame shape 1^3 7^3",
      (G7[7] == I24, [sum(G7[k][i][i] for i in range(24)) for k in range(1, 7)]), (True, [3] * 6))
KP = int_kernel(sub(G, I24))
NS = [[sum(G7[k][i][j] for k in range(7)) for j in range(24)] for i in range(24)]
KM = int_kernel(NS)
check("fixed lattice of g: rank 6, det 7^3 (Lambda_+); lattice moved by g (kernel of 1 + g + ... + g^6): rank 18, det 7^3 (Lambda_-)",
      (len(KP), det(gram_of(KP)), len(KM), det(gram_of(KM))), (6, 343, 18, 343))
check("Lambda_- lies in V_-^3 (zero real part and zero coordinate sum in every slot), Lambda_+ in V_+^3",
      (all(all(sl(app([F(c) for c in k], LO), j)[0] == 0 and sum(sl(app([F(c) for c in k], LO), j)) == 0 for j in range(3)) for k in KM),
       all(all(len(set(sl(app([F(c) for c in k], LO), j)[1:])) == 1 for j in range(3)) for k in KP)), (True, True))

print("\n50.2 Lambda_- is Omega_7(-1)")
M_GS = [   # Garbagnati-Sarti, Prop. 4.6: the form on Omega_7 in their basis b_1..b_18 (Cited, as printed)
    [-4, 2, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 1, -1, 0, 0, 0], [2, -4, 2, 0, 0, 0, 0, 2, -1, 0, 0, 0, 0, -1, 1, 1, -1, 0],
    [0, 2, -4, 2, 0, 0, 7, -1, 2, -1, 0, 0, 0, 0, 0, -1, 1, 1], [0, 0, 2, -4, 2, 0, -7, 0, -1, 2, -1, 0, 1, -1, 0, 0, 0, -1],
    [0, 0, 0, 2, -4, 2, 0, 0, 0, -1, 2, -1, -1, 1, 1, -1, 0, 0], [0, 0, 0, 0, 2, -4, 0, 0, 0, 0, -1, 2, -1, 0, -1, 1, 1, -1],
    [0, 0, 7, -7, 0, 0, -98, 0, 0, 0, 0, 0, 0, 0, 0, 0, 7, -21], [-1, 2, -1, 0, 0, 0, 0, -6, 4, -1, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, -1, 2, -1, 0, 0, 0, 4, -6, 4, -1, 0, 0, 0, 0, 0, 0, 0], [0, 0, -1, 2, -1, 0, 0, -1, 4, -6, 4, -1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, -1, 2, -1, 0, 0, -1, 4, -6, 4, -1, 0, 0, 0, 0, 0], [0, 0, 0, 0, -1, 2, 0, 0, 0, -1, 4, -6, 3, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, -1, -1, 0, 0, 0, 0, -1, 3, -4, 3, -1, 0, 0, 0], [1, -1, 0, -1, 1, 0, 0, 0, 0, 0, 0, 0, 3, -6, 4, -1, 0, 0],
    [-1, 1, 0, 0, 1, -1, 0, 0, 0, 0, 0, 0, -1, 4, -6, 4, -1, 0], [0, 1, -1, 0, -1, 1, 0, 0, 0, 0, 0, 0, 0, -1, 4, -6, 4, -1],
    [0, -1, 1, 0, 0, 1, 7, 0, 0, 0, 0, 0, 0, 0, -1, 4, -6, 4], [0, 0, 1, -1, 0, -1, -21, 0, 0, 0, 0, 0, 0, 0, 0, -1, 4, -6]]
IMAGES_X8 = [   # the images of Garbagnati-Sarti's b_1..b_18 in Lambda_-, Wilson coordinates, times 8
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -16, 16, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -16, 16, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 16, 0, 0, 0, 0, 0, -16],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -16, 16],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -16, 16, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -16, 16, 0, 0],
    [0, -24, -24, 32, 32, 32, -24, -24, 0, 16, 16, 16, -40, 16, -40, 16, 0, -8, -8, -8, -8, -8, -8, 48],
    [0, -8, 8, -8, 8, -8, 0, 8, 0, 0, -8, 8, 0, 0, -8, 8, 0, 8, -8, 0, 0, 0, 0, 0],
    [0, 8, -8, 8, -8, 0, 8, -8, 0, -8, 8, 0, 0, -8, 8, 0, 0, -8, 0, 0, 0, 0, 0, 8],
    [0, -8, 8, -8, 0, 8, -8, 8, 0, 8, 0, 0, -8, 8, 0, -8, 0, 0, 0, 0, 0, 0, 8, -8],
    [0, 8, -8, 0, 8, -8, 8, -8, 0, 0, 0, -8, 8, 0, -8, 8, 0, 0, 0, 0, 0, 8, -8, 0],
    [0, -8, 0, 8, -8, 8, -8, 8, 0, 0, -8, 8, 0, -8, 8, 0, 0, 0, 0, 0, 8, -8, 0, 0],
    [0, 0, 8, 0, 8, -8, 0, -8, 0, 0, 8, -8, 0, 0, 0, 0, 0, 0, 0, 0, -8, 0, 8, 0],
    [0, 0, -8, -8, -8, 8, 8, 8, 0, -8, 0, 8, 0, 8, -8, 0, 0, 0, 8, 0, 0, 0, -8, 0],
    [0, 8, 8, 8, 0, -8, -8, -8, 0, 8, -8, 0, -8, 0, 8, 0, 0, 0, -8, 0, 0, 8, 0, 0],
    [0, -8, -8, -8, 8, 8, 8, 0, 0, 0, 8, 0, 8, -8, 0, -8, 0, 8, 0, 0, 0, -8, 0, 0],
    [0, 8, 8, 0, -8, -8, -8, 8, 0, -8, 0, -8, 0, 8, 0, 8, 0, -8, 0, 0, 8, 0, 0, 0],
    [0, -8, -8, 8, 8, 8, 0, -8, 0, 8, 0, 8, -8, 0, -8, 0, 0, 0, 0, 0, -8, 0, 0, 8],
]
IMG = [[F(c, 8) for c in r] for r in IMAGES_X8]
minors = [det([r[:k] for r in M_GS[:k]]) for k in range(1, 19)]
check("M_GS is symmetric with determinant 7^3 and negative definite (leading minors alternate in sign)",
      (all(M_GS[i][j] == M_GS[j][i] for i in range(18) for j in range(18)), det(M_GS), all((-1) ** k * m > 0 for k, m in enumerate(minors, 1))),
      (True, 343, True))
check("the 18 vectors lie in Lambda_O and are moved by g: (1 + g + ... + g^6) v = 0",
      (all(wilson(v) for v in IMG), all(not any(app([F(c) for c in coords(v)], [[F(x) for x in r] for r in NS])) for v in IMG)), (True, True))
check("their Gram matrix is -M_GS; since det M_GS = 343 = det Lambda_-, they are a basis of Lambda_-, and Lambda_- = Omega_7(-1)",
      all(dot(IMG[i], IMG[j]) / 2 == -M_GS[i][j] for i in range(18) for j in range(18)))

print("\n50.3 the twists of no. 7")
# the Barnes side, as in scripts/s_twist.py: Z[a] = {m + n a}, a^2 = -a - 2, acting by right multiplication by m + n s
def zmul(x, y):
    return (x[0] * y[0] - 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])


zadd = lambda x, y: (x[0] + y[0], x[1] + y[1])
Z0, Z1 = (F(0), F(0)), (F(1), F(0))
ZI = tuple(tuple(Z1 if i == j else Z0 for j in range(3)) for i in range(3))
zoct = lambda c: add(sc(c[0], ONE), sc(c[1], s))


def zmm(X, Y):
    return tuple(tuple(zadd(zadd(zmul(X[i][0], Y[0][j]), zmul(X[i][1], Y[1][j])), zmul(X[i][2], Y[2][j])) for j in range(3)) for i in range(3))


def act(C, Tm, v):
    """x_i -> sum_j T(x_j) c_ji, T an 8x8 matrix (row convention), c in Q(a) acting by right multiplication (as in 38.3)."""
    xs = [app(sl(v, j), Tm) for j in range(3)]
    out = []
    for i in range(3):
        t = [F(0)] * 8
        for j in range(3):
            if C[j][i] != Z0:
                t = add(t, om(xs[j], zoct(C[j][i])))
        out += t
    return out


GP = [(((F(1, 2), F(1, 2)), (F(1, 2), F(0)), (F(1, 2), F(0))), ((F(0), F(0)), (F(0), F(1, 2)), (F(0), F(-1, 2))),
       ((F(1, 2), F(1, 2)), (F(-1, 2), F(0)), (F(-1, 2), F(0)))),
      (((F(1, 2), F(1, 2)), (F(1, 2), F(0)), (F(1, 2), F(0))), ((F(1, 2), F(1, 2)), (F(-1, 2), F(0)), (F(-1, 2), F(0))),
       ((F(0), F(0)), (F(0), F(1, 2)), (F(0), F(-1, 2))))]
CK = ((Z1, Z0, Z0), (Z0, (F(0), F(1, 2)), (F(0), F(1, 2))), (Z0, (F(0), F(1, 2)), (F(0), F(-1, 2))))
PSL, fr = {ZI}, [ZI]
while fr:
    nf = []
    for x in fr:
        for gq in GP:
            y = zmm(x, gq)
            if y not in PSL:
                PSL.add(y)
                nf.append(y)
    fr = nf
PSL = sorted(PSL)
check("the two Barnes-side generators (orders 7 and 6) generate +-PSL2(7): 336 elements, -1 among them",
      (len(PSL), tuple(tuple((-u[0], -u[1]) for u in r) for r in ZI) in PSL), (336, True))
SIG = mat(lambda v: act(CK, TAU, v))
check("sigma = kappa (x) tau (38.3) preserves Lambda_O with sigma^2 = 1, and sigma L_s sigma = L_s-bar, sigma R_s sigma = R_s-bar",
      (gram_of(SIG) == GO, imm(SIG, SIG) == I24, imm(imm(SIG, LS), SIG) == LSB, imm(imm(SIG, RS), SIG) == RSB), (True,) * 4)
check("sigma g sigma = g^-1 and sigma d sigma = d on Lambda_O", (imm(imm(SIG, G), SIG) == G7[6], imm(imm(SIG, D), SIG) == D), (True, True))
PM = [mat(lambda v, P=P: act(P, I8, v)) for P in PSL]
GPM = [mat(lambda v, P=P: act(P, I8, v)) for P in GP]
check("the Barnes side acts faithfully (336 distinct matrices); its generators commute with L_s, R_s, g and d",
      (len({tuple(map(tuple, X)) for X in PM}), all(imm(X, Y) == imm(Y, X) for X in GPM for Y in (LS, RS, G, D))), (336, True))
F21 = [imm(G7[a], mpow(D, b)) for a in range(7) for b in range(3)]
check("so A = +-PSL2(7) x <g, d> has 336 x 21 = 7056 elements, the order of Aut(no. 7) in Nebe's table (Cited): A = Aut(no. 7)",
      len({tuple(map(tuple, imm(X, Y))) for X in PM for Y in F21}), 7056)
# a twist is sigma a (a in A) with (sigma a)^2 = 1. Since a = p f with p Barnes-side and f octonion-side, and the two sides
# commute and meet only in 1, (sigma p f)^2 = (sigma p sigma p)(sigma f sigma f) = 1 iff both factors are 1.
SP = [P for P in PM if imm(imm(imm(SIG, P), SIG), P) == I24]
SF = [k for k, f in enumerate(F21) if imm(imm(imm(SIG, f), SIG), f) == I24]
check("Barnes side: 56 elements p with (sigma p)^2 = 1; octonion side: exactly the 7 powers of g",
      (len(SP), SF), (56, [3 * a for a in range(7)]))
TW = [imm(imm(F21[k], P), SIG) for P in SP for k in SF]          # the operator sigma . p . f
check("the 392 twists sigma p f are involutions, all distinct (41.4 counts 196 + 196 = 392 by codes)",
      (all(imm(c, c) == I24 for c in TW), len({tuple(map(tuple, c)) for c in TW})), (True, 392))
check("every twist inverts g: c g c = g^-1 (all 392)", all(imm(imm(c, G), c) == G7[6] for c in TW))
check("every twist of no. 7 is also a twist of no. 8 (it turns R_s into R_s-bar)", all(imm(imm(c, RS), c) == RSB for c in TW))
# conjugacy classes under A, by orbits of the generators
GENS = GPM + [G, D]
GENS_INV = [mpow(X, o - 1) for X, o in zip(GENS, (7, 6, 7, 3))]
key = lambda M: tuple(map(tuple, M))
TWK = {key(c): c for c in TW}
classes, seen = [], set()
for k0, c0 in TWK.items():
    if k0 in seen:
        continue
    orb, frn = {k0}, [c0]
    while frn:
        nxt = []
        for c in frn:
            for X, Xi in zip(GENS, GENS_INV):
                c2 = imm(imm(Xi, c), X)
                k2 = key(c2)
                if k2 not in orb:
                    orb.add(k2)
                    nxt.append(c2)
        frn = nxt
    seen |= orb
    classes.append(orb)
sigma_class = next(i for i, o in enumerate(classes) if key(SIG) in o)
check("the twists fall into two conjugacy classes of 196 under Aut(no. 7); sigma is in one of them",
      (sorted(len(o) for o in classes), len(classes)), ([196, 196], 2))
def common_fixed(X, Y):
    """Lambda^X cap Lambda^Y, as the kernel of the 24 x 48 matrix [X - 1 | Y - 1]: each row is the CONCATENATION of the
    two rows (Python list +), so x [X - 1 | Y - 1] = 0 says x X = x and x Y = x. (For isometries of a positive definite
    lattice the entrywise sum would give the same kernel anyway: x X + x Y = 2x forces x X = x Y = x.)"""
    M48 = [rx + ry for rx, ry in zip(sub(X, I24), sub(Y, I24))]
    assert all(len(r) == 48 for r in M48)
    return int_kernel(M48)


def fixed_inside(B, X):
    """the vectors of the lattice with basis B (rows) fixed by X: a second route to a common fixed lattice"""
    Yk = int_kernel([[sum(r[a] * (X[a][b] - (a == b)) for a in range(24) if r[a]) for b in range(24)] for r in B])
    return [[sum(y[k] * B[k][j] for k in range(len(B))) for j in range(24)] for y in Yk]


inv_, second = [], []
for i, o in enumerate(classes):
    c = TWK[next(iter(o))]
    K12 = int_kernel(sub(c, I24))
    K3 = common_fixed(c, G)
    inv_.append((len(K12), det(gram_of(K12)), len(K3), det(gram_of(K3))))
    K3b = fixed_inside(KP, c)                                   # (Lambda^g)^c, inside Lambda_+ = Lambda^g
    fixed_by_both = lambda B: all(app(v, c) == v and app(v, G) == v for v in B)
    second.append((fixed_by_both(K3), fixed_by_both(K3b), len(K3b), det(gram_of(K3b))))
want = {sigma_class: (12, 4096, 3, 392), 1 - sigma_class: (12, 4096, 3, 56)}
check("each twist fixes a rank-12 lattice of det 2^12 (sqrt2 D12+, 40.1(5)); the part also fixed by g has rank 3, "
      "det 392 in sigma's class and det 56 in the other: the two classes differ on Lambda_+ only",
      inv_, [want[0], want[1]])
check("the common fixed lattice a second way, as the part of Lambda_+ = Lambda^g fixed by the twist: both bases consist of "
      "vectors fixed by c and by g, and the second has the same rank and det; the first is all integer vectors of that "
      "subspace (a kernel), so the second has index 1 in it: the same lattice",
      second, [(True, True, 3, want[k][3]) for k in range(2)])


def gcd_minors3(B):
    """gcd of all 3 x 3 minors of a 3 x 24 integer matrix: 1 exactly when its rows span a primitive sublattice of Z^24"""
    g_ = 0
    for a, b, c_ in itertools.combinations(range(24), 3):
        m = [[r[a], r[b], r[c_]] for r in B]
        d3 = (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
              + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
        g_ = math.gcd(g_, d3)
    return g_


third = []
for i, o in enumerate(classes):
    c = TWK[next(iter(o))]
    K3 = common_fixed(c, G)
    tr = lambda X: sum(X[t][t] for t in range(24))
    dim = F(sum(tr(G7[k]) + tr(imm(c, G7[k])) for k in range(7)), 14)      # <c, g> is dihedral of order 14
    third.append((dim, gcd_minors3(K3)))
check("and with no integer-kernel routine: the space fixed by <c, g> (dihedral of order 14) has dimension "
      "(1/14) sum of traces = 3, and the three basis vectors span a primitive sublattice (gcd of 3 x 3 minors 1); "
      "being fixed by c and g, they span all of Lambda^c cap Lambda^g",
      third, [(3, 1), (3, 1)])

print("\n50.4 the order-7 elements on the Barnes side")
P7 = next(P for P in PM if mpow(P, 7) == I24 and P != I24)
check("an element of order 7 of PSL2(7) (Barnes side) has trace -4 on Lambda_O: frame shape 1^-4 7^4, no fixed vectors",
      (sum(P7[i][i] for i in range(24)), len(int_kernel(sub(P7, I24)))), (-4, 0))

print("\n50.5 the Klein quartic K3 surface x^3 y + y^3 z + z^3 x + w^4 = 0")
MONO = [(3, 1, 0, 0), (0, 3, 1, 0), (1, 0, 3, 0), (0, 0, 0, 4)]     # exponents of x, y, z, w
PHI = (1, 4, 2, 0)                                                  # phi = diag(z^1, z^4, z^2, z^0), z = e^(2 pi i/7)
wt = lambda m, e, n: sum(a * b for a, b in zip(m, e)) % n
check("phi preserves each monomial (weights 0 mod 7) and has determinant z^7 = 1: a symplectic automorphism of order 7",
      ([wt(m, PHI, 7) for m in MONO], sum(PHI) % 7), ([0, 0, 0, 0], 0))
psi = lambda e: (e[2], e[0], e[1], e[3])                            # x -> y -> z -> x on exponents
check("psi = cyclic permutation of x, y, z permutes the monomials (determinant +1), and psi phi psi^-1 = phi^2 or phi^4",
      (sorted(psi(m) for m in MONO[:3]) == sorted(MONO[:3]), tuple(PHI[(i + 2) % 3] for i in range(3)) in
       (tuple(2 * c % 7 for c in PHI[:3]), tuple(4 * c % 7 for c in PHI[:3]))), (True, True))
# complex conjugation c: the coefficients are real, so c preserves the surface; c phi c multiplies coordinates by conj(z^k)
check("complex conjugation c preserves the surface and c phi c = phi^6 = phi^-1 (exponents negated mod 7)",
      tuple((-e) % 7 for e in PHI[:3]) == tuple(6 * e % 7 for e in PHI[:3]))
EPS = (0, 0, 0, 1)                                                  # e: w -> i w, weight in Z/4
check("e: w -> iw preserves the surface (i^4 = 1) and has determinant i (non-symplectic of order 4)",
      ([wt(m, EPS, 4) for m in MONO], sum(EPS) % 4), ([0, 0, 0, 0], 1))
check("(c e)^2 = 1: on w it is w -> i conj(w) -> i conj(i conj(w)) = i (-i) w = w; on x, y, z it is conj twice",
      complex(0, 1) * complex(0, 1).conjugate(), 1 + 0j)
print("      (c e)(x, y, z, w) = (conj x, conj y, conj z, i conj w): its real points are those of x^3y + y^3z + z^3x - t^4 = 0,")
print("      against x^3y + y^3z + z^3x + t^4 = 0 for c.  Both invert phi and commute with psi.")

print("\n51.0 Garbagnati-Sarti's automorphism, rebuilt from their elliptic K3 surface")
# Three I_7 fibres, three I_1, zero section s, a section t_1 of order 7 meeting C(1)_1, C(2)_2, C(3)_3 (GS 3.1, 4.6, Cited);
# t_k = k t_1 meets C(j)_{kj}. Symbols: ('s',), ('t', k), ('F',), ('C', j, i) with i in Z/7.
SEC = lambda k: ('s',) if k % 7 == 0 else ('t', k % 7)
CMP = lambda j, i: ('C', j, i % 7)


def cip(a, b):
    """intersection numbers: sections are (-2)-curves, pairwise disjoint, meeting F once; fibre components form 7-gons"""
    if a[0] in 'st' and b[0] in 'st':
        return -2 if a == b else 0
    if 'F' in (a[0], b[0]):
        return 1 if (a[0] in 'st' or b[0] in 'st') else 0
    if a[0] in 'st':
        a, b = b, a
    if b[0] in 'st':
        return 1 if a[2] == ((0 if b[0] == 's' else b[1]) * a[1]) % 7 else 0
    if a[1] != b[1]:
        return 0
    return {0: -2, 1: 1, 6: 1}.get((a[2] - b[2]) % 7, 0)


def cls(*terms):
    out = {}
    for c, sym in terms:
        out[sym] = out.get(sym, 0) + c
    return {k: v for k, v in out.items() if v}


cform = lambda x, y: sum(cx * cy * cip(a, b) for a, cx in x.items() for b, cy in y.items())
tsig = lambda sym: (SEC((0 if sym[0] == 's' else sym[1]) + 1) if sym[0] in 'st' else
                    sym if sym[0] == 'F' else CMP(sym[1], sym[2] + sym[1]))       # translation by t_1


def tapply(x):
    out = {}
    for sym, c in x.items():
        out[tsig(sym)] = out.get(tsig(sym), 0) + c
    return out


CURVES = [SEC(k) for k in range(7)] + [('F',)] + [CMP(j, i) for j in (1, 2, 3) for i in range(7)]
check("each I_7 fibre's components add up to F (same intersection with every curve); each torsion section t_k has height "
      "4 + 2 t_k.s - sum a(7-a)/7 = 0 with t_k.s = 0, so the sections are pairwise disjoint (translation)",
      (all(cform(cls(*[(1, CMP(j, i)) for i in range(7)]), {c: 1}) == cip(('F',), c) for j in (1, 2, 3) for c in CURVES),
       [4 - sum(F((k * j % 7) * (7 - k * j % 7), 7) for j in (1, 2, 3)) for k in range(1, 7)]), (True, [0] * 6))
BGS = ([cls((1, SEC(k)), (-1, SEC(k + 1))) for k in range(6)] + [cls((1, ('F',)), (-7, CMP(2, 6)))]
       + [cls((1, CMP(1, i)), (-1, CMP(1, i + 1))) for i in range(1, 6)] + [cls((1, CMP(1, 6)), (-1, CMP(2, 1)))]
       + [cls((1, CMP(2, i)), (-1, CMP(2, i + 1))) for i in range(1, 6)])
INVC = [{('F',): 1}, cls(*[(1, SEC(k)) for k in range(7)])]
check("b_1..b_6 = s-t_1, ..., t_5-t_6; b_7 = F - 7C(2)_6; b_8..b_12 = C(1)_i - C(1)_i+1; b_13 = C(1)_6 - C(2)_1; "
      "b_14..b_18 = C(2)_i - C(2)_i+1 are orthogonal to F and s + t_1 + ... + t_6, with Gram matrix M_GS (note 51.4)",
      (all(cform(x, y) == 0 for x in BGS for y in INVC), [[cform(x, y) for y in BGS] for x in BGS] == M_GS), (True, True))
MI = inverse(M_GS)
SGS = [app([F(cform(tapply(x), y)) for y in BGS], MI) for x in BGS]      # row i: sigma*(b_i) in the basis b
I18 = [[F(int(i == j)) for j in range(18)] for i in range(18)]
tr18 = lambda A: [list(r) for r in zip(*A)]
S7 = [mpow(SGS, k) for k in range(8)]
check("sigma* (translation by t_1) has an integral matrix, is an isometry of Omega_7 of order 7 with "
      "1 + sigma* + ... + sigma*^6 = 0, and has trace -3",
      (all(c.denominator == 1 for r in SGS for c in r), mm(mm(SGS, M_GS), tr18(SGS)) == M_GS, S7[7] == I18,
       all(sum(S7[k][i][j] for k in range(7)) == 0 for i in range(18) for j in range(18)), sum(SGS[i][i] for i in range(18))),
      (True, True, True, True, -3))
disc_trivial = lambda A, GI: all(c.denominator == 1 for r in mm(GI, [[a - b for a, b in zip(r1, r2)] for r1, r2 in zip(A, I18)]) for c in r)
check("sigma* acts trivially on the discriminant group Omega_7^# / Omega_7 (as Garbagnati-Sarti state)", disc_trivial(SGS, MI))

print("\n51.1 an isometry of Lambda_- carrying g to sigma*")
QW = [[-x for x in r] for r in M_GS]           # Gram of the basis W_i = IMG_i of Lambda_- (Theorem 50.2)
QWI = inverse(QW)
on_W = lambda fun: [app([dot(fun(w), z) / 2 for z in IMG], QWI) for w in IMG]   # row i: fun(W_i) in the basis W
GW = on_W(slotwise(g8))
X51 = [   # X(W_i) = sum_j X51[i][j] W_j; found by research/nebe72/k3/k3_action.py
    [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 2, 2, 2, 2, 2, 1, 0], [0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 2, 2, 2, 2, 1, 0, 0, 0],
    [0, 0, 0, 1, 0, 0, -1, 0, 1, 2, 2, 2, 2, 2, 3, 4, 5, 6], [0, 0, 1, 0, 0, 0, 0, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [0, 1, 0, 0, 0, 0, 1, 0, -1, -2, -3, -4, -5, -5, -5, -6, -7, -7], [1, 0, 0, 0, 0, 0, 1, -1, -2, -3, -4, -5, -5, -6, -7, -7, -7, -7],
    [0, 0, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 0, -7, -14, -21, -28, -35], [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 1, -2, -3, -4, -5, -6, -7, -7, -7, -7, -7, -7],
    [0, 0, 0, 0, 0, 0, -1, 1, 2, 3, 4, 5, 7, 7, 7, 7, 7, 7], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, -1, -1, -1, -1, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, -2, -3, -4, -5, -6]]
check("g on Lambda_- in the basis W has an integral matrix of trace -3 and acts trivially on the discriminant group",
      (all(c.denominator == 1 for r in GW for c in r), sum(GW[i][i] for i in range(18)), disc_trivial(GW, QWI)), (True, -3, True))
check("X is an isometry of Lambda_- (X Q X^t = Q, det -1), and g X = X sigma* as matrices, i.e. X o g = sigma* o X; so "
      "b_i -> W_i composed with X is an isometry Lambda_- -> Omega_7(-1) carrying g to sigma*",
      (mm(mm(X51, QW), tr18(X51)) == QW, det(X51), mm(GW, X51) == mm(X51, SGS)), (True, -1, True))

print("\n51.2 the discriminant group of Lambda_- (the parts that need no group computation)")
DW = on_W(slotwise(d8))
SW = on_W(lambda v: act(CK, TAU, v))
PW = on_W(lambda v: act(GP[0], I8, v))
check("d acts trivially on the discriminant group and has trace 0 on Lambda_- (an element of order 3 fixing rank 6 there)",
      (disc_trivial(DW, QWI), sum(DW[i][i] for i in range(18))), (True, 0))
check("the twist sigma, -1, and the Barnes-side generator p of order 7 do not act trivially; p has trace -3 on Lambda_- "
      "and order 7, so it too fixes no vector of Lambda_-",
      (disc_trivial(SW, QWI), disc_trivial([[-x for x in r] for r in I18], QWI), disc_trivial(PW, QWI),
       sum(PW[i][i] for i in range(18)), mpow(PW, 7) == I18), (False, False, False, -3, True))

print("\n52 the two twist classes of no. 7 are the two glues of 41.4 (Open 50.6(3))")
# The code of no. 7 in scripts/twisted_structures.py (code 39 of its 64; 41.4 certifies that its automorphism group has
# no signed permutation with an odd number of sign changes), and the model lattices Lambda(D12+-, C_39) as built there.
C39_STR = "100020043225 010010066611 001000035365 000110002423 000001026010 000000121544"
C39 = [[int(ch) for ch in row] for row in C39_STR.split()]
FRAME52 = {   # for each class representative: 12 vectors 2e_i of the D12 frame of its fixed lattice (LO coordinates),
             # and a signed permutation y[perm[t]] = sign[t] x[t] carrying its code onto C_39 (found by
             # research/nebe72/k3/twist_rows.py)
    "sigma": {"frame": [
        [-2, 1, 0, 0, -2, -1, 0, -2, 0, 2, 1, -2, -2, 0, 0, 1, 0, 0, 1, 3, 2, 1, 0, 1],
        [2, -7, 0, -2, 0, -3, 0, 0, -2, -4, -5, 0, -2, 0, 0, -3, 2, 2, -3, -3, -2, -1, 0, -3],
        [4, 5, 2, -2, -2, 1, 0, 2, 2, 0, 3, 0, -2, 0, 0, 1, 0, 0, 1, 3, 2, 1, 0, 1],
        [-2, -5, -4, 0, 0, -1, -2, 0, -2, 0, -1, -2, -2, 2, 0, 1, 0, 0, -1, -1, 0, 1, 0, -1],
        [2, -5, 0, -4, 2, -3, -2, 0, -2, -2, -1, -2, -2, 2, 0, -1, 2, 2, -1, -1, 0, 1, 0, -1],
        [2, -3, -2, -2, 0, -1, -2, 2, -2, -2, -1, -2, -2, 2, 0, -1, 2, 2, -1, -1, 0, 1, 0, -1],
        [0, 1, 4, 0, 0, -1, 2, -2, 0, 0, -1, 2, 0, -2, -2, -1, 2, 0, -1, 1, 0, 1, 2, 1],
        [-2, -1, 0, -2, 2, -1, 0, 0, -2, 0, 1, 0, 0, 0, 0, 1, 0, 2, -1, 1, 0, 1, 0, 1],
        [-2, -1, 0, -2, 2, -1, -2, 0, 0, 0, 1, -2, 0, 0, 0, 1, 0, 2, -1, 1, 0, 1, 0, 1],
        [-2, 3, 0, 0, 0, 1, 0, 0, 0, 2, 3, 0, 0, 0, 0, 1, 0, 0, 1, 1, 2, 1, 0, 1],
        [0, -1, 0, -2, 2, -1, -2, 0, 0, 0, 1, 0, 0, 0, -2, 1, 0, 2, -1, 1, -2, 1, 2, 1],
        [0, -3, 0, 0, 0, -1, 0, 0, 0, 0, -1, 0, 0, 0, 0, -1, 0, 0, -1, -1, -2, -1, 0, -1],
    ],
              "perm": [1, 2, 8, 6, 7, 0, 9, 5, 4, 3, 11, 10], "signs": [1, 1, 1, 1, 1, -1, -1, 1, 1, -1, -1, -1]},
    "other": {"frame": [
        [0, 5, -6, 2, 0, 1, -4, 4, 2, 0, 3, -2, 0, 0, 2, 3, -2, 0, 1, 1, 0, 1, 2, 1],
        [0, -7, 0, -4, -2, -5, -2, -2, -2, 0, -1, -4, -2, 2, 2, 1, 2, 2, 1, 1, 0, -1, -2, -1],
        [-2, 3, -6, 2, -2, 1, -2, 2, 2, 2, 1, -2, 0, 0, 2, 3, -2, 0, 1, 1, 0, 1, 2, 1],
        [2, 1, 0, -2, 0, -1, -2, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, -1, 1, 0, 1, 0, 1],
        [-2, -3, -2, -2, 2, -1, -2, 0, -2, 0, 1, -2, 0, 2, 0, 1, 0, 2, -1, 1, 0, 1, 0, -1],
        [2, 1, 0, 0, 2, 1, -2, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, -1],
        [-4, 3, -2, 0, 2, 1, -2, 0, 0, 2, 3, -2, 0, 0, 0, 1, -2, 0, 1, 3, 2, 3, 0, 1],
        [2, -1, 0, 0, -2, -1, 0, 0, 0, 0, -1, 0, 0, 2, 2, -1, 0, 0, 1, -1, 0, -1, -2, -1],
        [2, -1, 0, 2, 0, -1, 0, 0, 0, -2, -1, 0, 2, 0, 2, -1, 0, 0, 1, -3, -2, -1, -2, -1],
        [4, 1, 2, -2, 0, 1, 0, 2, 2, -2, 1, 2, 0, 0, 0, -1, 0, 0, -1, -1, 0, -1, 0, 1],
        [-2, -3, 0, 0, 0, -1, 0, -2, -2, 0, -1, -2, 0, 2, 2, -1, 0, 0, 1, -1, 0, -1, -2, -1],
        [-2, 1, -2, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, -1, 1, 0, 1, 0, 1],
    ],
              "perm": [1, 8, 9, 6, 7, 2, 5, 11, 10, 3, 4, 0], "signs": [1, -1, -1, 1, 1, 1, -1, 1, 1, -1, 1, 1]},
}
REP52 = {"sigma": SIG, "other": next(t for t in TW if key(t) in classes[1 - sigma_class])}


def hnf(rows):
    """Hermite normal form of an integer matrix (rows), zero rows dropped"""
    A = [list(r) for r in rows if any(r)]
    n, r0 = len(A[0]), 0
    for col in range(n):
        while True:
            idx = [i for i in range(r0, len(A)) if A[i][col]]
            if len(idx) <= 1:
                break
            m = min(idx, key=lambda i: abs(A[i][col]))
            for i in idx:
                if i != m:
                    q = A[i][col] // A[m][col]
                    A[i] = [a - q * b for a, b in zip(A[i], A[m])]
        idx = [i for i in range(r0, len(A)) if A[i][col]]
        if not idx:
            continue
        A[r0], A[idx[0]] = A[idx[0]], A[r0]
        if A[r0][col] < 0:
            A[r0] = [-a for a in A[r0]]
        for k in range(r0):
            q = A[k][col] // A[r0][col]
            A[k] = [a - q * b for a, b in zip(A[k], A[r0])]
        r0 += 1
    return A[:r0]


def model_basis(sign):
    """Lambda(D12^sign, C_39) in coordinates (a_1..a_12, b_1..b_12) <-> sum (a_i + b_i alpha) e_i, scaled by 14:
    D12 and its glue (1/2)^11 (sign/2), in both parts, and 14 w^-1 u = -2(1 + 2 alpha) u for even-sum lifts u of C_39"""
    gens = []
    d12 = [[F(int(j == i)) - F(int(j == i + 1)) for j in range(12)] for i in range(11)]
    d12 += [[F(int(j >= 10)) for j in range(12)], [F(1, 2)] * 11 + [F(sign, 2)]]
    for e in d12:
        gens.append([14 * x for x in e] + [0] * 12)
        gens.append([0] * 12 + [14 * x for x in e])
    for cw in C39:
        u = list(cw)
        if sum(u) % 2:
            u[0] += 7
        gens.append([-2 * x for x in u] + [-4 * x for x in u])
    assert all(F(x).denominator == 1 for g_ in gens for x in g_), "a model generator is not integral"
    return hnf([[int(x) for x in g_] for g_ in gens])


QM = [[0] * 24 for _ in range(24)]
ALPHA_M = [[0] * 24 for _ in range(24)]
CONJ_M = [[0] * 24 for _ in range(24)]
for i in range(12):
    QM[i][i], QM[12 + i][12 + i], QM[i][12 + i], QM[12 + i][i] = 2, 4, -1, -1      # b = Tr h, per coordinate
    ALPHA_M[12 + i][i], ALPHA_M[i][12 + i], ALPHA_M[12 + i][12 + i] = -2, 1, -1     # (a, b) -> (-2b, a - b)
    CONJ_M[i][i], CONJ_M[12 + i][i], CONJ_M[12 + i][12 + i] = 1, -1, -1             # (a, b) -> (a - b, -b)
W52 = [[int(i == j) + 2 * LS[i][j] for j in range(24)] for i in range(24)]       # w = 1 + 2 alpha, alpha = L_s
bf = lambda u, v: sum(u[a] * GO[a][b] * v[b] for a in range(24) if u[a] for b in range(24) if v[b])
rowv = lambda v, M: [sum(v[a] * M[a][b] for a in range(24) if v[a]) for b in range(24)]
res52 = {}
for name in ("sigma", "other"):
    c, dat = REP52[name], FRAME52[name]
    fr, pm, sg = dat["frame"], dat["perm"], dat["signs"]
    # 1. the frame: 12 lattice vectors fixed by c with b(a_i, a_j) = 8 delta_ij
    frame_ok = (all(rowv(a, c) == a for a in fr) and
                all(bf(fr[i], fr[j]) == 8 * (i == j) for i in range(12) for j in range(12)))
    # 2. x_i = b(., a_i)/4 maps the fixed lattice F onto D12+ (glue (1/2)^12), isometrically for b/2
    Fb = int_kernel(sub(c, I24))
    X = [[F(bf(f, a), 4) for a in fr] for f in Fb]
    in_d12p = all(len({q.denominator for q in x}) == 1 and max(q.denominator for q in x) <= 2 and sum(x) % 2 == 0 for x in X)
    iso_F = all(sum(p * q for p, q in zip(X[k], X[l])) == F(bf(Fb[k], Fb[l]), 2) for k in range(12) for l in range(12))
    unimod = det([[F(bf(a, b_), 2) for b_ in Fb] for a in Fb]) == 1
    # 3. the code C = {x(u) mod 7 : u in F, w^-1 u in Lambda_O}, i.e. u w = 0 mod 7
    rows7 = [[x % 7 for x in rowv(f, W52)] + [int(k == j) for j in range(12)] for k, f in enumerate(Fb)]
    r0 = 0
    for col in range(24):
        piv = next((i for i in range(r0, 12) if rows7[i][col] % 7), None)
        if piv is None:
            continue
        rows7[r0], rows7[piv] = rows7[piv], rows7[r0]
        iv = pow(rows7[r0][col], 5, 7)
        rows7[r0] = [x * iv % 7 for x in rows7[r0]]
        for i in range(12):
            if i != r0 and rows7[i][col] % 7:
                f_ = rows7[i][col]
                rows7[i] = [(x - f_ * y) % 7 for x, y in zip(rows7[i], rows7[r0])]
        r0 += 1
    to7 = lambda q: q.numerator * pow(q.denominator, 5, 7) % 7
    CODE = [[to7(sum(a * X[k][i] for k, a in enumerate(r[24:]))) for i in range(12)] for r in rows7[r0:]]
    selfdual = len(CODE) == 6 and all(sum(a * b for a, b in zip(r, q)) % 7 == 0 for r in CODE for q in CODE)
    # 4. the signed permutation carries C onto C_39; its parity
    def rank7(rows):
        M_ = [list(r) for r in rows]
        rk = 0
        for col in range(12):
            piv = next((i for i in range(rk, len(M_)) if M_[i][col] % 7), None)
            if piv is None:
                continue
            M_[rk], M_[piv] = M_[piv], M_[rk]
            iv = pow(M_[rk][col], 5, 7)
            M_[rk] = [x * iv % 7 for x in M_[rk]]
            for i in range(len(M_)):
                if i != rk and M_[i][col] % 7:
                    f_ = M_[i][col]
                    M_[i] = [(x - f_ * y) % 7 for x, y in zip(M_[i], M_[rk])]
            rk += 1
        return rk
    def perm_apply(x):
        y = [0] * 12
        for t in range(12):
            y[pm[t]] = sg[t] * x[t]
        return y
    onto_code = sorted(pm) == list(range(12)) and rank7(C39 + [[v % 7 for v in perm_apply(r)] for r in CODE]) == 6
    parity = math.prod(sg)
    # 5. the explicit isometry of pairs (Theorem 40.1(4)): v = f + alpha g, g = w^-1 (v - c v); v -> 14 (y(f), y(g))
    Phi = []
    for k in range(24):
        v = [F(int(k == j)) for j in range(24)]
        gv = [-x / 7 for x in rowv([a - b for a, b in zip(v, rowv(v, c))], W52)]       # w^-1 = -w/7
        fv = [a - b for a, b in zip(v, rowv(gv, LS))]
        Phi.append([14 * q for part in (fv, gv) for q in perm_apply([F(bf(part, a), 4) for a in fr])])
    BM = model_basis(parity)
    coef = mm(Phi, inverse(BM))
    onto_model = len(BM) == 24 and all(q.denominator == 1 for r in coef for q in r) and abs(det(coef)) == 1
    tr24 = lambda A: [list(r) for r in zip(*A)]
    isometric = [[q / 196 for q in r] for r in mm(mm(Phi, QM), tr24(Phi))] == [[F(x) for x in r] for r in GO]
    linear = mm(LS, Phi) == mm(Phi, ALPHA_M)
    conjugation = mm(c, Phi) == mm(Phi, CONJ_M)
    res52[name] = (frame_ok, in_d12p and iso_F and unimod, selfdual, onto_code, parity,
                   onto_model and isometric and linear and conjugation, det(gram_of(common_fixed(c, G))))
check("52 sigma's class: the frame of its fixed lattice F gives F (b/2) = D12+ (glue (1/2)^12); its code is self-dual and "
      "an ODD signed permutation carries it onto C_39; the explicit map v = f + alpha g -> 14 (y(f), y(g)) is an "
      "isometry of Lambda_O onto Lambda(D12-, C_39) with L_s -> alpha and sigma -> complex conjugation; det of "
      "Lambda^c cap Lambda^g is 392", res52["sigma"], (True, True, True, True, -1, True, 392))
check("52 the other class: the same with an EVEN signed permutation, onto Lambda(D12+, C_39); det 56",
      res52["other"], (True, True, True, True, 1, True, 56))

print("\nCERTIFIED: Supplements 50, 51 and 52 (structure no. 7 and the K3 order-7 symmetry)" if ok else "\nNOT CERTIFIED")
sys.exit(0 if ok else 1)
