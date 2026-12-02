#!/usr/bin/env python3
"""octoleech_tensor.py -- the code-to-lattice map behind the octonionic Leech lattice (Master 12, Supplement 27).

L is the E8 lattice in Wilson's octonion coordinates (i_t i_{t+1} = i_{t+3}); s = (-1 + i_0 + ... + i_6)/2 (array slots 1..7 hold i_0..i_6).

27.1  s^2 + s + 2 = 0, s + s-bar = -1, s s-bar = 2. Right multiplication R_s maps L into L and
      satisfies R_s^2 + R_s + 2 = 0 as an integer 8x8 matrix, so L is a module over Z[a],
      a = (-1 + sqrt(-7))/2 (the A = 2 Rabinowitsch ring, discriminant -7, class number 1).
27.2  2 = s s-bar splits: Ls/2L and L s-bar/2L are complementary 4-dimensional subspaces of
      L/2L = F2^8, so L/Ls = L/L s-bar = F2^4 (16 classes each) and Ls meet L s-bar = 2L.
27.3  For a binary code C of length 3 put
          Lambda(C) = {(x,y,z) in L^3 : (x,y,z) mod s in C (x) F2^4,  (x,y,z) mod s-bar in C^perp (x) F2^4},
      N(x,y,z) = (|x|^2 + |y|^2 + |z|^2)/2. For all 16 codes C, Lambda(C) is even unimodular of rank 24
      (Gram matrix of an explicit Z-basis: integral, even diagonal, det 1).
27.4  Wilson's conditions (x+y, y+z, z+x in Ls; x+y+z in L s-bar) are exactly C = repetition code.
27.5  Roots (N = 2): 0 for C = repetition and C = even-weight; 720 for the other 14 codes, in three
      mutually orthogonal blocks of 240. By Conway's uniqueness theorem and Niemeier's classification
      these are the Leech lattice and E8 + E8 + E8. The two Leech codes are exactly the codes of
      length 3 that do not split as a direct sum over a partition of the coordinates.
27.8  R_s is a Hermitian Z[a]-structure on L (adjoint R_{s-bar}); the isometries of L commuting with
      R_s form a group of order 5040 whose element orders are exactly those of 2.A7.

Exact integer/rational arithmetic, standard library only, about a minute. Exit 0 iff every check passes.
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


# ---------------- octonions in Wilson's coordinates (as in octoleech_bars.py) ----------------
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
ONE = [F(1)] + [F(0)] * 7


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


ROOTS, NORM4 = gen(2), gen(4)
show = lambda v: [c.numerator if c.denominator == 1 else c for c in v]   # print exact values; never truncates
check("L has 240 vectors of |x|^2 = 2 and 2160 of |x|^2 = 4", (len(ROOTS), len(NORM4)), (240, 2160))

# ---------------- 27.1  the ring Z[s] ----------------
ss = om(s, s)
check("27.1 s^2 + s + 2 = 0", show([p + q + 2 * e for p, q, e in zip(ss, s, ONE)]), [0] * 8)
check("27.1 s + s-bar = -1 and s s-bar = 2", (show([p + q for p, q in zip(s, sb)]), show(om(s, sb))),
      ([-1] + [0] * 7, [2] + [0] * 7))


# A Z-basis of L: Hermite normal form of the 240 roots (doubled to integers).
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


B2 = hnf_rows([[int(2 * c) for c in r] for r in ROOTS])          # rows = 2 * basis vectors of L
BASIS = [[F(c, 2) for c in r] for r in B2]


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


check("27.1 Z-basis of L: 8 vectors, covolume 1, all in L",
      (len(BASIS), show([abs(det(BASIS))])[0], all(inL(b) for b in BASIS)), (8, 1, True))
BINV = inverse(BASIS)


def coords(x):
    """Integer coordinates of x in BASIS (x = sum c_i BASIS[i])."""
    c = [sum(x[k] * BINV[k][i] for k in range(8)) for i in range(8)]
    assert all(v.denominator == 1 for v in c), "not in L"
    return [int(v) for v in c]


RS = [coords(om(b, s)) for b in BASIS]       # row i = coordinates of BASIS[i] * s
RSB = [coords(om(b, sb)) for b in BASIS]
check("27.1 Ls and L s-bar lie in L (images of the basis)", (all(inL(om(b, s)) for b in BASIS),
                                                            all(inL(om(b, sb)) for b in BASIS)), (True, True))
R2 = [[sum(RS[i][k] * RS[k][j] for k in range(8)) for j in range(8)] for i in range(8)]
check("27.1 R_s^2 + R_s + 2 = 0 as an integer matrix (so L is a Z[a]-module)",
      all(R2[i][j] + RS[i][j] + 2 * (i == j) == 0 for i in range(8) for j in range(8)))
check("27.1 right alternative law on L: (x s) s = x s^2 for all 240 roots",
      all(om(om(x, s), s) == om(x, ss) for x in ROOTS))


# ---------------- 27.2  2 = s s-bar splits ----------------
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


Us = [[c % 2 for c in r] for r in RS]        # spans Ls/2L inside F2^8
Usb = [[c % 2 for c in r] for r in RSB]
rk = lambda rows: len(rref2(rows)[0])
check("27.2 dim Ls/2L = dim L s-bar/2L = 4; together they span L/2L", (rk(Us), rk(Usb), rk(Us + Usb)), (4, 4, 8))
check("27.2 2L lies in Ls and in L s-bar (2x = (x s-bar) s = (x s) s-bar)",
      all(om(om(b, sb), s) == [2 * c for c in b] and om(om(b, s), sb) == [2 * c for c in b] for b in BASIS))
# Functionals whose common kernel is Ls/2L (resp. L s-bar/2L): x in Ls iff Ps(x mod 2) = 0.
Ps, Psb = nullspace2(Us, 8), nullspace2(Usb, 8)


def cls(P, c):
    return sum(((sum(p * x for p, x in zip(row, c)) % 2) << k) for k, row in enumerate(P))


VEC = [[F(0)] * 8] + ROOTS + NORM4
CO = [coords(v) for v in VEC]
check("27.2 the class maps agree with membership (x in Ls iff class 0), on 2401 vectors",
      all((cls(Ps, c) == 0) == inL([q / 2 for q in om(v, sb)]) and
          (cls(Psb, c) == 0) == inL([q / 2 for q in om(v, s)]) for v, c in zip(VEC, CO)))
check("27.2 |L/Ls| = |L/L s-bar| = 16, |L/(Ls meet L s-bar)| = 256",
      (len({cls(Ps, c) for c in CO}), len({cls(Psb, c) for c in CO}),
       len({(cls(Ps, c), cls(Psb, c)) for c in CO})), (16, 16, 256))

# ---------------- 27.3  the 16 codes of length 3 ----------------
PTS = list(itertools.product((0, 1), repeat=3))


def span(gens):
    S = {(0, 0, 0)}
    for g in gens:
        S |= {tuple((a + b) % 2 for a, b in zip(x, g)) for x in S}
    return frozenset(S)


def perp(C):
    return frozenset(f for f in PTS if all(sum(a * b for a, b in zip(f, c)) % 2 == 0 for c in C))


CODES = sorted({span(g) for k in range(4) for g in itertools.combinations(PTS[1:], k)},
               key=lambda C: (len(C), sorted(C)))
REP, EVEN = span([(1, 1, 1)]), span([(1, 1, 0), (0, 1, 1)])
check("27.3 binary codes of length 3", len(CODES), 16)


def name(C):
    if C == REP:
        return "repetition"
    if C == EVEN:
        return "even-weight"
    return {1: "zero", 8: "F2^3"}.get(len(C), "<" + ",".join("".join(map(str, c)) for c in sorted(C) if any(c)) + ">")


def member(C, u):
    """u = (u_x, u_y, u_z), each a 4-bit class; True iff u lies in C (x) F2^4."""
    return all(not (f[0] * u[0] ^ f[1] * u[1] ^ f[2] * u[2]) for f in perp(C))


def lattice_basis(C):
    """Z-basis (in L^3 coordinates, 24 integers) of Lambda(C) = (2L)^3 + lifts of its image in L^3/(2L)^3."""
    D = perp(C)
    rows = []                                   # linear conditions on F2^24 = (L/2L)^3
    for f in perp(C):                           # mod s: sum_i f_i Ps(x_i) = 0
        for row in Ps:
            rows.append([f[i] * row[k] for i in range(3) for k in range(8)])
    for f in perp(D):                           # mod s-bar: code D = C^perp, conditions from D^perp = C
        for row in Psb:
            rows.append([f[i] * row[k] for i in range(3) for k in range(8)])
    lifts = nullspace2(rows, 24) if rows else [[int(i == j) for j in range(24)] for i in range(24)]
    gens = lifts + [[2 * int(i == j) for j in range(24)] for i in range(24)]
    return hnf_rows(gens), len(lifts)


G0 = [[sum(a * b for a, b in zip(BASIS[i], BASIS[j])) for j in range(8)] for i in range(8)]   # |.|^2 Gram of L


def gram(Bz):
    """N-Gram matrix: B(v,w) = (1/2) sum_slots <v_slot, w_slot>."""
    n = len(Bz)
    G = [[F(0)] * n for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            v, w = Bz[i], Bz[j]
            t = sum(v[8 * k + a] * G0[a][b] * w[8 * k + b] for k in range(3) for a in range(8) for b in range(8) if v[8 * k + a] and w[8 * k + b])
            G[i][j] = G[j][i] = F(t, 2)
    return G


IDX4 = [i for i, v in enumerate(VEC) if sum(c * c for c in v) == 4]
IDX2 = [i for i, v in enumerate(VEC) if sum(c * c for c in v) == 2]
CS = [cls(Ps, c) for c in CO]
CSB = [cls(Psb, c) for c in CO]
INT = [[int(2 * c) for c in v] for v in VEC]   # doubled coordinates, for integer inner products


def roots(C):
    D = perp(C)
    good = lambda t: member(C, [CS[i] for i in t]) and member(D, [CSB[i] for i in t])
    R = []
    for i in IDX4:
        for pos in range(3):
            t = [0, 0, 0]
            t[pos] = i
            if good(t):
                R.append(tuple(t))
    for i in IDX2:
        for j in IDX2:
            for p, q in ((0, 1), (1, 2), (0, 2)):
                t = [0, 0, 0]
                t[p], t[q] = i, j
                if good(t):
                    R.append(tuple(t))
    return R


def components(R):
    V = [sum((INT[k] for k in t), []) for t in R]
    par = list(range(len(V)))

    def f(i):
        while par[i] != i:
            par[i] = par[par[i]]
            i = par[i]
        return i
    for a in range(len(V)):
        for b in range(a + 1, len(V)):
            if sum(x * y for x, y in zip(V[a], V[b])):
                par[f(a)] = f(b)
    sizes = {}
    for i in range(len(V)):
        sizes[f(i)] = sizes.get(f(i), 0) + 1
    return sorted(sizes.values())


# 27.4  Wilson's conditions are the repetition code
def wilson(t):
    x, y, z = (VEC[i] for i in t)
    add = lambda a, b: [p + q for p, q in zip(a, b)]
    inLs = lambda v: inL([q / 2 for q in om(v, sb)])
    inLsb = lambda v: inL([q / 2 for q in om(v, s)])
    return inLs(add(x, y)) and inLs(add(y, z)) and inLs(add(z, x)) and inLsb(add(add(x, y), z))


sample = [(a, b, c) for a in range(0, 2401, 97) for b in range(0, 2401, 89) for c in range(0, 2401, 83)]
check(f"27.4 Wilson's conditions = code 'repetition' on {len(sample)} triples",
      all(wilson(t) == (member(REP, [CS[i] for i in t]) and member(EVEN, [CSB[i] for i in t])) for t in sample))

print("\n27.3 / 27.5  the map C -> Lambda(C):")
table = []
for C in CODES:
    Bz, dimimg = lattice_basis(C)
    G = gram(Bz)
    integral = all(g.denominator == 1 for r in G for g in r)
    even = all(G[i][i] % 2 == 0 for i in range(len(G)))
    d = det(G)
    R = roots(C)
    comp = components(R) if R else []
    table.append((name(C), len(C), len(Bz), integral, even, d, len(R), comp))
    print(f"   C = {name(C):12s} |C| = {len(C)}  rank {len(Bz)}  integral {integral}  even {even}  det {d}"
          f"  roots {len(R):3d}  blocks {comp}")

check("27.3 every Lambda(C) is even unimodular of rank 24",
      all(r[2] == 24 and r[3] and r[4] and r[5] == 1 for r in table))
leech = sorted(r[0] for r in table if r[6] == 0)
check("27.5 codes giving 0 roots (Leech)", leech, ["even-weight", "repetition"])
check("27.5 the other 14 codes give 720 roots in three orthogonal blocks of 240",
      all(r[6] == 720 and r[7] == [240, 240, 240] for r in table if r[6] != 0) and len(table) - len(leech) == 14)


def decomposable(C):
    """C = C|S (+) C|T for a split {0,1,2} = S u T into two non-empty parts."""
    for S in ({0}, {1}, {2}):
        proj = lambda c, P: tuple(c[i] if i in P else 0 for i in range(3))
        T = {0, 1, 2} - S
        prod = {tuple((a + b) % 2 for a, b in zip(proj(c, S), proj(d, T))) for c in C for d in C}
        if prod == set(C):
            return True
    return False


check("27.5 Leech occurs exactly for the indecomposable codes",
      sorted(name(C) for C in CODES if not decomposable(C)), leech)

# ---------------- 27.8  the Z[a]-automorphism group of (L, R_s) ----------------
# Hermitian structure: the adjoint of R_s is R_{s-bar} (<x s, y> = <x, y s-bar>).
ipq = lambda a, b: sum(x * y for x, y in zip(a, b))
check("27.8 <x s, y> = <x, y s-bar> on a basis (R_s is a Hermitian Z[a]-structure)",
      all(ipq(om(a, s), b) == ipq(a, om(b, sb)) for a in BASIS for b in BASIS))
RI = [[int(2 * c) for c in r] for r in ROOTS]                          # doubled roots
RSI = [[int(2 * c) for c in om(r, s)] for r in ROOTS]                  # doubled r s
IP = [[sum(a * b for a, b in zip(u, v)) for v in RI] for u in RI]      # 4 <r_i, r_j>
IPS = [[sum(a * b for a, b in zip(u, v)) for v in RSI] for u in RI]    # 4 <r_i, r_j s>
# four roots e_1..e_4 such that e_i, e_i s are linearly independent (they span an index-4 sublattice Q)
E4 = []
for i in range(240):
    cand = E4 + [i]
    rows = [RI[j] for j in cand] + [RSI[j] for j in cand]
    if len(hnf_rows(rows)) == 2 * len(cand):
        E4 = cand
    if len(E4) == 4:
        break
V8 = [ROOTS[j] for j in E4] + [om(ROOTS[j], s) for j in E4]
VINV = inverse(V8)
CB = [[sum(b[k] * VINV[k][i] for k in range(8)) for i in range(8)] for b in BASIS]   # BASIS in V8 coordinates
frames = []


def extend(f):
    k = len(f)
    if k == 4:
        frames.append(f)
        return
    e = E4[k]
    for j in range(240):
        if all(IP[j][f[i]] == IP[e][E4[i]] and IPS[f[i]][j] == IPS[E4[i]][e] and IPS[j][f[i]] == IPS[e][E4[i]]
               for i in range(k)):
            extend(f + [j])


extend([])
AUT = []
for f in frames:
    W = [ROOTS[j] for j in f] + [om(ROOTS[j], s) for j in f]
    imgs = [[sum(c[i] * W[i][k] for i in range(8)) for k in range(8)] for c in CB]   # images of BASIS
    if all(inL(v) for v in imgs):
        AUT.append([coords(v) for v in imgs])                                     # integer matrix on BASIS


def mat_order(M):
    P, n = M, 1
    ident = [[int(i == j) for j in range(8)] for i in range(8)]
    while P != ident:
        P = [[sum(P[i][k] * M[k][j] for k in range(8)) for j in range(8)] for i in range(8)]
        n += 1
    return n


census = {}
for M in AUT:
    o = mat_order(M)
    census[o] = census.get(o, 0) + 1
commute = all([[sum(M[i][k] * RS[k][j] for k in range(8)) for j in range(8)] for i in range(8)] ==
              [[sum(RS[i][k] * M[k][j] for k in range(8)) for j in range(8)] for i in range(8)] for M in AUT)
check("27.8 isometries of L commuting with R_s: count, and all commute", (len(AUT), commute), (5040, True))
check("27.8 element orders (those of 2.A7: lifts of the A7 classes)", sorted(census.items()),
      [(1, 1), (2, 1), (3, 350), (4, 210), (5, 504), (6, 350), (7, 720), (8, 1260), (10, 504), (12, 420), (14, 720)])


print("\nCERTIFIED: Supplement 27 (Z[a]-structure from s, Aut = 2.A7; 16 codes -> 2 Leech, 14 E8^3)" if ok else "\nNOT CERTIFIED")
sys.exit(0 if ok else 1)
