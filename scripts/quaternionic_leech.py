#!/usr/bin/env python3
"""Certificate: the framework's W on the quaternionic and octonionic Leech lattices.

Standard library only; exact integer / rational arithmetic throughout.
Run:   python3 quaternionic_leech.py            (all checks; exit 0 iff all pass)
       PLANT=1|2|3|4|5|6|7 python3 quaternionic_leech.py (planted errors; must exit 1)

Part A  Wilson's quaternionic Leech lattice Lambda_H in H^6 (Hurwitz order H),
        from the congruences printed in Basak, arXiv:math/0511650, Sec. 2.3
        (after Wilson, J. Algebra 77 (1982) 449-466).          [Supplement 56.1-56.4]
Part B  Wilson's octonionic Leech lattice Lambda_O in the record's convention
        (Master 12, Supplement 23), and the Z[s]-linear symmetries of L. [56.5]
Part C  The line/triangle rule (56.6), the Hurwitz order inside 2.A7 and E8 over
        H (x) Z[s] (56.7), and the explicit isometry Lambda_H -> Lambda_O (56.8).
Part D  Monomial automorphisms of Lambda_H (57.1), the 35 Hurwitz orders and the 56/14
        theorem (57.2), the trace form of E8 over H (x) Z[s] (57.3), and the
        bi-equivariant dictionary with s as an Eisenstein block matrix (57.4).
About 3 to 4 minutes. 46 checks.

Quaternions are stored doubled: x = a+bi+cj+dk as X = (2a,2b,2c,2d).
Octonions likewise: x = x_1*1 + sum x_t i_t as X = (2x_1, 2x_{i0}, ..., 2x_{i6}).
"""
import os, sys, time, random
from fractions import Fraction
from itertools import product, permutations, combinations
from collections import Counter, defaultdict
from math import gcd

PLANT = os.environ.get('PLANT', '')
RESULTS = []


def check(label, ok, detail=''):
    RESULTS.append((label, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + label + (('   [' + str(detail) + ']') if detail != '' else ''))


# ----------------------------------------------------------------- exact linear algebra
def frac_det(M):
    M = [[Fraction(x) for x in row] for row in M]
    n, det = len(M), Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return Fraction(0)
        if p != c:
            M[c], M[p] = M[p], M[c]; det = -det
        det *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            if f:
                M[r] = [a - f * b for a, b in zip(M[r], M[c])]
    return det


def frac_inv(M):
    n = len(M)
    A = [[Fraction(x) for x in row] + [Fraction(int(i == j)) for j in range(n)] for i, row in enumerate(M)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        piv = A[c][c]; A[c] = [a / piv for a in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]; A[r] = [a - f * b for a, b in zip(A[r], A[c])]
    return [row[n:] for row in A]


def int_kernel(rows, ncols):
    """Z-basis of {x in Z^ncols : rows.x = 0}, by unimodular column operations."""
    m = len(rows)
    cols = [[rows[r][j] for r in range(m)] + [int(t == j) for t in range(ncols)] for j in range(ncols)]
    piv = 0
    for r in range(m):
        while True:
            nz = [j for j in range(piv, ncols) if cols[j][r] != 0]
            if not nz:
                break
            jm = min(nz, key=lambda j: abs(cols[j][r]))
            cols[piv], cols[jm] = cols[jm], cols[piv]
            clean = True
            for j in range(piv + 1, ncols):
                if cols[j][r]:
                    q = cols[j][r] // cols[piv][r]
                    cols[j] = [a - q * b for a, b in zip(cols[j], cols[piv])]
                    clean = clean and cols[j][r] == 0
            if clean:
                piv += 1
                break
    return [c[m:] for c in cols[piv:]]


def hnf_basis(gens, n):
    rows = [list(g) for g in gens if any(g)]
    basis, col = [], 0
    while rows and col < n:
        if not any(r[col] for r in rows):
            col += 1; continue
        while len([r for r in rows if r[col]]) > 1:
            nz = [r for r in rows if r[col]]
            p = min(nz, key=lambda r: abs(r[col]))
            for r in nz:
                if r is not p:
                    q = r[col] // p[col]
                    for k in range(n):
                        r[k] -= q * p[k]
            rows = [r for r in rows if any(r)]
        p = next(r for r in rows if r[col])
        if p[col] < 0:
            p[:] = [-a for a in p]
        basis.append(p); rows = [r for r in rows if r is not p]; col += 1
    return basis


def lattice_from_rational_maps(n, maps):
    """{c in Z^n : f(c) integral for every rational linear f in maps}; each map is a
    function c -> list of Fractions, Z-linear in c."""
    rows = []
    for f in maps:
        cols = [f([int(t == k) for t in range(n)]) for k in range(n)]
        for r in range(len(cols[0])):
            rows.append([Fraction(cols[k][r]) for k in range(n)])
    D = 1
    for row in rows:
        for x in row:
            D = D * x.denominator // gcd(D, x.denominator)
    irows = [[int(x * D) for x in row] for row in rows]
    R = len(irows)
    big = [row + [(-D if j == i else 0) for j in range(R)] for i, row in enumerate(irows)]
    return hnf_basis([k[:n] for k in int_kernel(big, n + R)], n)


def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


# =============================================================== Part A: quaternions
def qraw(X, Y):
    a1, b1, c1, d1 = X; a2, b2, c2, d2 = Y
    return (a1*a2 - b1*b2 - c1*c2 - d1*d2, a1*b2 + b1*a2 + c1*d2 - d1*c2,
            a1*c2 - b1*d2 + c1*a2 + d1*b2, a1*d2 + b1*c2 - c1*b2 + d1*a2)


def qmul(X, Y):
    Z = qraw(X, Y)
    assert all(z % 2 == 0 for z in Z)
    return tuple(z // 2 for z in Z)


vadd = lambda X, Y: tuple(a + b for a, b in zip(X, Y))
vsub = lambda X, Y: tuple(a - b for a, b in zip(X, Y))
qconj = lambda X: (X[0], -X[1], -X[2], -X[3])
in_H = lambda X: len({a % 2 for a in X}) == 1
ONE, I_, J_, K_ = (2, 0, 0, 0), (0, 2, 0, 0), (0, 0, 2, 0), (0, 0, 0, 2)
OMEGA, OMEGA_BAR = (-1, 1, 1, 1), (-1, -1, -1, -1)
Q_H = (1, 1, 1, 1)                    # q_H = (1+i+j+k)/2 : the framework's W = R_{q_H}
IJK, ONE_MINUS_I = (0, 2, 2, 2), (2, -2, 0, 0)
HB = [(1, 1, 1, 1), (0, 2, 0, 0), (0, 0, 2, 0), (0, 0, 0, 2)]      # Z-basis of H
UNITS = [tuple(s if t == k else 0 for t in range(4)) for k in range(4) for s in (2, -2)] + \
        [tuple(sg) for sg in product((1, -1), repeat=4)]


def from_h(c):
    return tuple(sum(ci * b[t] for ci, b in zip(c, HB)) for t in range(4))


def to_h(X):
    return [X[0]] + [(X[t] - X[0]) // 2 for t in (1, 2, 3)]


def y_in_H(T, m):
    """T = m * doubled(y): y in H ?"""
    if any(t % m for t in T):
        return False
    return in_H(tuple(t // m for t in T))


def ideal_class_maps(T_of_c, m):
    """rational maps whose integrality expresses y in H, with T = m*doubled(y)."""
    return [lambda c: [Fraction(T_of_c(c)[0], m)] + [Fraction(T_of_c(c)[t] - T_of_c(c)[0], 2 * m) for t in (1, 2, 3)]]


def H_terms(v, side):
    M = (lambda X, C: qraw(X, C)) if side == 'right' else (lambda X, C: qraw(C, X))
    t1 = qraw(vsub(v[3], v[4]), ONE_MINUS_I)                                  # 4*doubled((v2-v3)(1-i)/2)
    t2 = qraw(vsub(v[4], v[5]), ONE_MINUS_I)
    t3 = vadd(M(vadd(v[2], v[5]), OMEGA_BAR), M(vadd(v[3], v[4]), OMEGA))      # 4*doubled(expr/2)
    t4 = vadd(M(vadd(v[1], v[2]), OMEGA), M(vadd(v[3], v[5]), OMEGA_BAR))
    S = tuple(-a for a in M(v[0], IJK))
    for t in range(1, 6):
        S = vadd(S, tuple(2 * a for a in v[t]))
    t5 = qraw(S, ONE_MINUS_I)                                                  # 16*doubled(e(1-i)/4)
    if PLANT == '1':
        t5 = tuple(4 * a for a in S)          # planted: replace "mod 2+2i" by a weaker condition
        return [(t1, 4), (t2, 4), (t3, 4), (t4, 4), (t5, 16)]
    return [(t1, 4), (t2, 4), (t3, 4), (t4, 4), (t5, 16)]


def H_slots(c):
    return [from_h(c[4*s:4*s+4]) for s in range(6)]


def H_member(v, side):
    return all(in_H(x) for x in v) and all(y_in_H(T, m) for T, m in H_terms(v, side))


def H_build(side):
    maps = []
    for k in range(5):
        def T(c, k=k):
            return H_terms(H_slots(c), side)[k][0]
        m = H_terms([ONE] * 6, side)[k][1]
        maps += ideal_class_maps(T, m)
    return lattice_from_rational_maps(24, maps)


def H_gram_half(B):
    vs = [H_slots(b) for b in B]
    return [[Fraction(sum(sum(a * b for a, b in zip(x, y)) for x, y in zip(u, w)), 8) for w in vs] for u in vs]


def H_state_fn(side):
    """additive residue state of a vector: zero iff member (given slots in H)."""
    def st(v):
        out = []
        for T, m in H_terms(v, side):
            out += [T[0] % m] + [(T[t] - T[0]) % (2 * m) for t in (1, 2, 3)]
        return tuple(out)
    mods = []
    for T, m in H_terms([ONE] * 6, side):
        mods += [m, 2 * m, 2 * m, 2 * m]
    return st, mods


def H_shell_counts(side, nmax=8):
    st, mods = H_state_fn(side)
    r = int((4 * nmax) ** 0.5) + 1
    elems = defaultdict(list)
    for X in product(range(-r, r + 1), repeat=4):
        n4 = sum(a * a for a in X)
        if in_H(X) and n4 <= 4 * nmax:
            elems[n4 // 4].append(X)
    Z = (0, 0, 0, 0)
    slotd = []
    for s in range(6):
        d = defaultdict(int)
        for n, xs in elems.items():
            for X in xs:
                v = [Z] * 6; v[s] = X
                d[(st(v), n)] += 1
        slotd.append(d)
    addst = lambda a, b: tuple((x + y) % m for x, y, m in zip(a, b, mods))
    def conv(d1, d2):
        out = defaultdict(int)
        for (s1, n1), a in d1.items():
            for (s2, n2), b in d2.items():
                if n1 + n2 <= nmax:
                    out[(addst(s1, s2), n1 + n2)] += a * b
        return out
    A = conv(conv(slotd[0], slotd[1]), slotd[2])
    Bd = conv(conv(slotd[3], slotd[4]), slotd[5])
    counts = defaultdict(int)
    for (sa, na), a in A.items():
        need = tuple((-x) % m for x, m in zip(sa, mods))
        for nb in range(nmax - na + 1):
            b = Bd.get((need, nb))
            if b:
                counts[na + nb] += a * b
    return dict(sorted(counts.items())), st, mods


def part_A():
    print('\n=== Part A: the quaternionic Leech lattice ===')
    side = 'right'
    for sd in ('right', 'left'):
        B = H_build(sd)
        G = H_gram_half(B)
        check(f'A1 [{sd}] rank 24, form (1/2)Re sum xbar y integral, even, det 1',
              len(B) == 24 and all(x.denominator == 1 for r in G for x in r)
              and all(G[i][i] % 2 == 0 for i in range(24)) and frac_det(G) == 1, f'det {frac_det(G)}')
        counts, st, mods = H_shell_counts(sd)
        expect = 196561 if PLANT == '2' else 196560
        check(f'A2 [{sd}] vectors by sum N(v_i) up to 8: only 0 and 8, with 196560 at 8 (lattice norm 4)',
              counts == {0: 1, 8: expect}, counts)
        rnd = random.Random(7); agree = 0
        for t in range(1500):
            co = [rnd.randint(-2, 2) for _ in B]
            c = [sum(k * b[i] for k, b in zip(co, B)) for i in range(24)]
            if t % 2:
                c[rnd.randrange(24)] += rnd.choice((1, -1))
            v = H_slots(c)
            agree += ((st(v) == tuple(0 for _ in mods)) == H_member(v, sd))
        check(f'A2 [{sd}] residue-state test agrees with direct membership (1500 vectors)', agree == 1500, agree)
    B = H_build(side)
    def pres(f):
        return all(H_member([f(x) for x in H_slots(b)], side) for b in B)
    nl = sum(pres(lambda x, u=u: qmul(u, x)) for u in UNITS)
    nr = sum(pres(lambda x, u=u: qmul(x, u)) for u in UNITS)
    check('A3 all 24 left and all 24 right unit multiplications preserve Lambda_H', nl == 24 and nr == 24, (nl, nr))
    conj_ok = pres(qconj)
    check('A3 slotwise conjugation x -> xbar does NOT preserve Lambda_H',
          (not conj_ok) if PLANT != '3' else conj_ok, conj_ok)
    # W as an integer matrix in the lattice basis
    piv = [next(i for i, a in enumerate(b) if a) for b in B]
    def coords(vec):
        x, r = [], list(map(Fraction, vec))
        for b, p in zip(B, piv):
            t = r[p] / b[p]; x.append(t); r = [ri - t * bi for ri, bi in zip(r, b)]
        assert all(v == 0 for v in r)
        return x
    def slot_matrix(f):
        rows = []
        for b in B:
            img = []
            for x in H_slots(b):
                img += to_h(f(x))
            co = coords(img)
            assert all(v.denominator == 1 for v in co)
            rows.append([int(v) for v in co])
        return rows
    W = slot_matrix(lambda x: qmul(x, Q_H))
    P, trs = identity(24), []
    for n in range(1, 7):
        P = mat_mul(P, W); trs.append(sum(P[i][i] for i in range(24)))
    W3 = mat_mul(mat_mul(W, W), W)
    G = H_gram_half(B)
    check('A4 W = R_{q_H} slotwise: W^3 = -I, W^6 = I, isometry of the Gram matrix',
          W3 == [[-int(i == j) for j in range(24)] for i in range(24)] and P == identity(24)
          and mat_mul(mat_mul(W, G), [list(c) for c in zip(*W)]) == G)
    check('A4 traces of W^n, n = 1..6', trs == [12, -12, -24, -12, 12, 24], trs)
    a = {}
    for m in (1, 2, 3, 6):
        a[m] = Fraction(trs[m - 1] - sum(k * a[k] for k in a if m % k == 0), m)
    check('A4 frame shape of W is 1^12 6^12 / 2^12 3^12', a == {1: 12, 2: -12, 3: -12, 6: 12},
          {k: int(v) for k, v in a.items()})
    W2 = mat_mul(W, W)
    check('A4 W^2 (= R_omega) has no nonzero fixed vector: det(W^2 - I) != 0',
          frac_det([[W2[i][j] - int(i == j) for j in range(24)] for i in range(24)]) != 0)
    # the 1152 automorphisms of the Hurwitz order, and which act slotwise
    gB = [[sum(a * b for a, b in zip(x, y)) for y in HB] for x in HB]
    sols = []
    def rec(im):
        k = len(im)
        if k == 4:
            sols.append(tuple(im)); return
        for u in UNITS:
            if all(sum(p * q for p, q in zip(u, im[t])) == gB[k][t] for t in range(k)):
                rec(im + [u])
    rec([])
    def as_map(im):
        return lambda X: tuple(sum(ci * v[t] for ci, v in zip(to_h(X), im)) for t in range(4))
    stab = {im for im in sols if pres(as_map(im))}
    two_sided = {tuple(qmul(qmul(a, b0), b) for b0 in HB) for a in UNITS for b in UNITS}
    check('A5 |Aut(Hurwitz order)| = 1152; slotwise stabilizer = {x -> a x b : a,b units}, order 288',
          len(sols) == 1152 and stab == two_sided and len(stab) == 288, (len(sols), len(stab)))
    # filtration by powers of p = (1+i)H
    names = ['0', '1', 'w', 'wb']; reps = dict(zip(names, ((0,) * 4, ONE, OMEGA, OMEGA_BAR)))
    def f4(X):
        for nm in names:
            if y_in_H(qraw(vsub(X, reps[nm]), ONE_MINUS_I), 4):
                return nm
    ADD = {(x, y): f4(vadd(reps[x], reps[y])) for x in names for y in names}
    MUL = {(x, y): f4(qmul(reps[x], reps[y])) for x in names for y in names}
    def layer(k):
        maps = []
        for kk in range(5):
            def T(c, kk=kk):
                return H_terms(H_slots(c), side)[kk][0]
            maps += ideal_class_maps(T, H_terms([ONE] * 6, side)[kk][1])
        for s in range(6):
            if k >= 1:
                maps += ideal_class_maps(lambda c, s=s: qraw(H_slots(c)[s], ONE_MINUS_I), 4)
            if k >= 2:
                maps += ideal_class_maps(lambda c, s=s: H_slots(c)[s], 2)
        Bk = lattice_from_rational_maps(24, maps)
        words = []
        for b in Bk:
            row = []
            for X in H_slots(b):
                Y = X if k == 0 else (tuple(z // 4 for z in qraw(X, ONE_MINUS_I)) if k == 1 else tuple(z // 2 for z in X))
                row.append(f4(Y))
            words.append(tuple(row))
        span = {('0',) * 6}
        for g in words:
            span |= {tuple(ADD[(p, q)] for p, q in zip(v, g)) for v in span}
        return span
    C = [layer(k) for k in range(3)]
    wts = [dict(sorted(Counter(sum(x != '0' for x in v) for v in c).items())) for c in C]
    check('A6 layers of Lambda_H mod p: [6,1,6] repetition, [6,3,4], [6,5,2] sum-zero codes over F4',
          wts == [{0: 1, 6: 3}, {0: 1, 4: 45, 6: 18}, {0: 1, 2: 45, 3: 120, 4: 315, 5: 360, 6: 183}], wts)
    ev = lambda a_, b_, c_, t: ADD[(ADD[(MUL[(a_, MUL[(t, t)])], MUL[(b_, t)])], c_)]
    hexa = {(a_, b_, c_, ev(a_, b_, c_, '1'), ev(a_, b_, c_, 'w'), ev(a_, b_, c_, 'wb'))
            for a_ in names for b_ in names for c_ in names}
    perm, sc = (0, 1, 2, 3, 5, 4), ('1', 'wb', '1', 'wb', 'wb', '1')
    image = {tuple(MUL[(s, v[perm[i]])] for i, s in enumerate(sc)) for v in hexa}
    check('A6 layer 1 = Registry-45 hexacode under (swap coords 5,6; scale by 1,wb,1,wb,wb,1)', image == C[1])


# =============================================================== Part B: octonions
LINES = [tuple((t + d) % 7 for d in (0, 1, 3)) for t in range(7)]      # i_t i_{t+1} = i_{t+3}
OTAB = {}
for (a, b, c) in LINES:
    for (p, q, r) in ((a, b, c), (b, c, a), (c, a, b)):
        OTAB[(p, q)] = (1, r); OTAB[(q, p)] = (-1, r)


def oraw(X, Y):
    out = [0] * 8
    for p in range(8):
        if X[p]:
            for q in range(8):
                if Y[q]:
                    v = X[p] * Y[q]
                    if p == 0: out[q] += v
                    elif q == 0: out[p] += v
                    elif p == q: out[0] -= v
                    else:
                        sg, r = OTAB[(p - 1, q - 1)]; out[r + 1] += sg * v
    return tuple(out)


def omul(X, Y):
    Z = oraw(X, Y); assert all(z % 2 == 0 for z in Z)
    return tuple(z // 2 for z in Z)


def in_L(X):
    par = {a % 2 for a in X}
    return len(par) == 1 and sum(X) % 4 == (0 if par == {0} else 2)


S_ = (-1, 1, 1, 1, 1, 1, 1, 1)
SBAR = (-1, -1, -1, -1, -1, -1, -1, -1)
_g = [[2 * (t == i) + 2 * sg * (t == j) for t in range(8)] for i in range(8) for j in range(i + 1, 8) for sg in (1, -1)]
LB = hnf_basis(_g + [[1] * 7 + [-1]], 8)
LB_INV = frac_inv(LB)


def lco(X):
    return [sum(Fraction(X[k]) * LB_INV[k][j] for k in range(8)) for j in range(8)]


def from_l(c):
    return tuple(sum(c[k] * LB[k][t] for k in range(8)) for t in range(8))


def in_Ls(Y):
    Z = oraw(Y, SBAR); return all(z % 4 == 0 for z in Z) and in_L(tuple(z // 4 for z in Z))


def in_Lsbar(Y):
    Z = oraw(Y, S_); return all(z % 4 == 0 for z in Z) and in_L(tuple(z // 4 for z in Z))


def O_member(v):
    x, y, z = v
    sm = lambda a, b: tuple(p + q for p, q in zip(a, b))
    return all(in_L(w) for w in v) and in_Ls(sm(x, y)) and in_Ls(sm(y, z)) and in_Ls(sm(z, x)) \
        and in_Lsbar(sm(sm(x, y), z))


def O_slots(c):
    return [from_l(c[8*k:8*k+8]) for k in range(3)]


def O_build():
    sm = lambda a, b: tuple(p + q for p, q in zip(a, b))
    def mk(fun, mult):
        return lambda c: lco([Fraction(z, 4) for z in oraw(fun(c), mult)])
    v = O_slots
    maps = [mk(lambda c: sm(v(c)[0], v(c)[1]), SBAR), mk(lambda c: sm(v(c)[1], v(c)[2]), SBAR),
            mk(lambda c: sm(v(c)[2], v(c)[0]), SBAR), mk(lambda c: sm(sm(v(c)[0], v(c)[1]), v(c)[2]), S_)]
    return lattice_from_rational_maps(24, maps)


def part_B():
    print('\n=== Part B: the octonionic Leech lattice (record convention) ===')
    check('B1 s in L; Ls in L; 2L in Ls and in Lsbar (on a basis)',
          in_L(S_) and all(in_L(omul(tuple(b), S_)) for b in LB)
          and all(in_Ls(tuple(2 * a for a in b)) and in_Lsbar(tuple(2 * a for a in b)) for b in LB))
    B = O_build()
    vs = [O_slots(b) for b in B]
    G = [[Fraction(sum(sum(a * b for a, b in zip(x, y)) for x, y in zip(u, w)), 8) for w in vs] for u in vs]
    check('B1 Lambda_O: rank 24, form (1/2)sum N even, det 1',
          len(B) == 24 and all(x.denominator == 1 for r in G for x in r)
          and all(G[i][i] % 2 == 0 for i in range(24)) and frac_det(G) == 1)
    shell = lambda n4: [X for X in product(range(-4, 5), repeat=8) if sum(a * a for a in X) == n4 and in_L(X)]
    R2, R4 = shell(8), shell(16)
    Z = (0,) * 8
    roots = sum(O_member([X if p == k else Z for p in range(3)]) for X in R4 for k in range(3))
    roots += sum(O_member([X if p == i else (Y if p == j else Z) for p in range(3)])
                 for X in R2 for Y in R2 for (i, j) in ((0, 1), (1, 2), (0, 2)))
    check('B1 Lambda_O has no vectors of norm 2 (so it is the Leech lattice)', len(R2) == 240 and len(R4) == 2160
          and roots == 0, (len(R2), len(R4), roots))
    pres = lambda f: all(O_member([f(x) for x in O_slots(b)]) for b in B)
    check('B2 reproduces Supplement 36: R_s and L_s preserve Lambda_O',
          pres(lambda X: omul(X, S_)) and pres(lambda X: omul(S_, X)))
    # Z[s]-linear automorphisms of L: backtrack on images of four roots
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    Rs = lambda X: omul(X, S_)
    def rank(vecs):
        M = [[Fraction(x) for x in v] for v in vecs]; r = 0
        for c in range(8):
            p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
            if p is None: continue
            M[r], M[p] = M[p], M[r]
            for i in range(len(M)):
                if i != r and M[i][c] != 0:
                    f = M[i][c] / M[r][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
            r += 1
        return r
    F = []
    for r_ in R2:
        if rank([w for f in F + [r_] for w in (f, Rs(f))]) == 2 * (len(F) + 1):
            F.append(r_)
        if len(F) == 4: break
    SRC_INV = frac_inv([w for f in F for w in (f, Rs(f))])
    def mat(imgs):
        T = [w for g in imgs for w in (g, Rs(g))]
        return [[sum(SRC_INV[i][k] * T[k][j] for k in range(8)) for j in range(8)] for i in range(8)]
    def app(M, X):
        Y = [sum(Fraction(X[i]) * M[i][j] for i in range(8)) for j in range(8)]
        return tuple(int(y) for y in Y) if all(y.denominator == 1 for y in Y) else None
    sols = []
    def rec(imgs):
        k = len(imgs)
        if k == 4:
            M = mat(imgs)
            if all((lambda Y: Y is not None and in_L(Y))(app(M, tuple(b))) for b in LB):
                sols.append(M)
            return
        for r_ in R2:
            if dot(r_, Rs(r_)) == dot(F[k], Rs(F[k])) and all(
                    dot(r_, imgs[j]) == dot(F[k], F[j]) and dot(r_, Rs(imgs[j])) == dot(F[k], Rs(F[j]))
                    and dot(imgs[j], Rs(r_)) == dot(F[j], Rs(F[k])) for j in range(k)):
                rec(imgs + [r_])
    rec([])
    I8 = [[Fraction(int(i == j)) for j in range(8)] for i in range(8)]
    def order(M):
        P = M
        for n in range(1, 61):
            if P == I8: return n
            P = mat_mul(P, M)
    tr = lambda M: sum(M[i][i] for i in range(8))
    census = Counter((order(M), int(tr(M))) for M in sols)
    check('B3 |Aut_{Z[s]}(L)| = 5040 (= |2.A7|, Bachoc-Nebe), order/trace census',
          len(sols) == 5040 and census[(3, -4)] == 70 and census[(3, 2)] == 280 and census[(6, 4)] == 70,
          dict(sorted(census.items())))
    Wt = [M for M in sols if order(M) == 6 and tr(M) == 4]
    phi6 = all(all(mat_mul(M, M)[i][j] - M[i][j] + I8[i][j] == 0 for i in range(8) for j in range(8)) for M in Wt)
    diag_ok = sum(pres(lambda X, M=M: app(M, X)) for M in Wt)
    check('B4 the 70 elements with min. poly Phi_6 (W\'s polynomial) all act diagonally on Lambda_O',
          phi6 and diag_ok == 70, diag_ok)
    M0 = Wt[0]; P = I8; trs = []
    for n in range(1, 7):
        P = mat_mul(P, M0); trs.append(3 * int(tr(P)))
    check('B4 traces of the diagonal action, n=1..6, equal those of W on Lambda_H', trs == [12, -12, -24, -12, 12, 24], trs)
    E = [tuple(2 * int(i == j) for j in range(8)) for i in range(8)]
    kinds = Counter()
    for M in Wt:
        inv = [l for l in LINES if all(all(app(M, E[i])[j] == 0 for j in range(8) if j not in [0] + [a + 1 for a in l])
                                        for i in [0] + [a + 1 for a in l])]
        u = app(M, E[0])
        idx = [0] + [a + 1 for a in inv[0]] if len(inv) == 1 else []
        left = bool(idx) and all(app(M, E[k]) == omul(u, E[k]) for k in idx)
        right = bool(idx) and all(app(M, E[k]) == omul(E[k], u) for k in idx)
        glob = all(app(M, E[k]) == omul(u, E[k]) for k in range(8)) or all(app(M, E[k]) == omul(E[k], u) for k in range(8))
        kinds[(len(inv), left, right, glob, Fraction(u[0], 2))] += 1
    check('B4 each preserves exactly one subalgebra <1,i_a,i_b,i_c> (Fano line) and acts on it as u*x (56) or x*u (14), '
          'u = image of 1, Re u = 1/2; none is a single product on all of O',
          kinds == {(1, True, False, False, Fraction(1, 2)): 56, (1, False, True, False, Fraction(1, 2)): 14}, dict(kinds))
    return sols, B


# =============================================================== Part C: the open questions
# Six minimal vectors v_m of Lambda_H (doubled, slots v_inf,v0..v4) and their images w_m in
# Lambda_O (doubled, slots x,y,z); rho(i), rho(j) doubled (row convention X -> X.M).
VS = [[-4, -4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
      [-4, 0, 0, 0, -4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
      [-4, 0, 0, 0, 0, 0, 0, 0, -4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
      [-2, -2, 0, 0, -2, -2, 0, 0, -2, 0, 0, -2, 0, 0, 0, 0, 0, 0, 0, 0, -2, 0, 0, -2],
      [-3, -1, -1, -1, -1, -1, -1, 1, -1, -1, -1, 1, -1, 1, -1, -1, -1, 1, 1, 1, -1, 1, -1, -1],
      [-3, -1, -1, -1, -1, -1, 1, -1, -1, -1, -1, 1, -1, 1, 1, 1, -1, -1, -1, 1, -1, -1, 1, -1]]
WS = [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -4, -4, 0, 0, 0, 0, 0, 0],
      [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -2, -2, -2, -2, -2, -2, -2, 2],
      [-1, -1, 1, -1, -1, 1, 1, -1, -1, -1, 1, -1, -1, 1, 1, -1, -2, -2, -2, 0, -2, 0, 0, 0],
      [0, 0, 0, 0, 0, 0, 0, 0, -2, -2, 0, 0, 0, 2, 0, -2, -2, -2, 0, 0, 0, -2, 0, 2],
      [-1, 1, 1, -1, 1, -1, 1, 1, 0, 0, 0, -2, 0, 2, 0, 0, -1, -3, -1, 1, -1, -1, -1, 1],
      [1, -1, 1, -1, -1, -1, -1, 1, -2, 0, 0, -2, 0, 0, 0, 0, -1, -3, -1, -1, -1, -1, 1, 1]]
RI2 = [[0, 0, 0, 0, -2, 0, 0, 0], [0, 0, -2, 0, 0, 0, 0, 0], [0, 2, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 2, 0, 0],
       [2, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, -2, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, -2], [0, 0, 0, 0, 0, 0, 2, 0]]
RJ2 = [[0, 2, 0, 0, 0, 0, 0, 0], [-2, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 2, 0, 0, 0], [0, 0, 0, 0, 0, 0, 2, 0],
       [0, 0, -2, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 2], [0, 0, 0, -2, 0, 0, 0, 0], [0, 0, 0, 0, 0, -2, 0, 0]]


def part_C(sols, BO):
    print('\n=== Part C: the line/triangle rule, Hurwitz order in 2.A7, and the dictionary ===')
    I8 = [[Fraction(int(i == j)) for j in range(8)] for i in range(8)]
    mm = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(8)) for j in range(8)] for i in range(8)]
    neg = lambda A: [[-x for x in r] for r in A]
    key = lambda M: tuple(tuple(r) for r in M)
    tr = lambda M: sum(M[i][i] for i in range(8))
    def order(M, pm=False):
        P = M
        for n in range(1, 61):
            if P == I8 or (pm and P == neg(I8)): return n
            P = mm(P, M)
    E = [tuple(2 * int(i == j) for j in range(8)) for i in range(8)]
    def app(M, X):
        Y = [sum(Fraction(X[i]) * M[i][j] for i in range(8)) for j in range(8)]
        return tuple(int(y) for y in Y) if all(y.denominator == 1 for y in Y) else None
    LSETS = [frozenset(l) for l in LINES]
    # ---------- C1: 35 W-type cyclic groups, the seven letters, the rule
    Wt = [M for M in sols if order(M) == 6 and tr(M) == 4]
    subs, seen = [], set()
    for M in Wt:
        if key(M) in seen: continue
        M5 = mm(mm(mm(mm(M, M), M), M), M); seen |= {key(M), key(M5)}; subs.append(M)
    T = [mm(M, M) for M in subs]
    n = len(T)
    comm = [[mm(T[a], T[b]) == mm(T[b], T[a]) for b in range(n)] for a in range(n)]
    nonc = {a: {b for b in range(n) if b != a and not comm[a][b]} for a in range(n)}
    fams = set()
    def grow(cl, cand):
        if len(cl) == 15:
            fams.add(frozenset(cl)); return
        for c in sorted(cand):
            if c > max(cl): grow(cl + [c], cand & nonc[c])
    for a in range(n): grow([a], nonc[a])
    fams = list(fams)
    check('C1 35 W-type cyclic groups; commuting graph 4-regular; exactly 7 non-commuting families of 15, each group in 3',
          n == 35 and all(sum(comm[a][b] for b in range(n) if b != a) == 4 for a in range(n))
          and len(fams) == 7 and all(sum(a in f for f in fams) == 3 for a in range(n)), (n, len(fams)))
    def pm(f):
        G = [[Fraction(0)] * 8 for _ in range(8)]; G[0][0] = Fraction(1)
        for t in range(7): G[1 + t][1 + f(t)] = Fraction(1)
        return G
    g, gi = pm(lambda t: (t + 1) % 7), pm(lambda t: (t - 1) % 7)
    d, di = pm(lambda t: (2 * t) % 7), pm(lambda t: (4 * t) % 7)
    idx = {}
    for a in range(n):
        idx[key(T[a])] = a; idx[key(mm(T[a], T[a]))] = a
    actf = lambda G, Gi, f: frozenset(idx[key(mm(mm(Gi, T[a]), G))] for a in f)
    dfix = [f for f in fams if actf(d, di, f) == f]
    letter, cur = {}, dfix[0] if len(dfix) == 1 else None
    for t in range(7):
        letter[cur] = t; cur = actf(g, gi, cur)
    ok_label = len(dfix) == 1 and len(letter) == 7 and all(letter[actf(d, di, f)] == (2 * letter[f]) % 7 for f in fams)
    three = {a: frozenset(letter[f] for f in fams if a in f) for a in range(n)}
    po = Counter((len(three[a] & three[b]), order(mm(T[a], T[b]), pm=True)) for a in range(n) for b in range(a + 1, n))
    check('C1 letters = i_0..i_6 (g: t->t+1, d: t->2t); commute iff disjoint; meet in 1 letter -> order 5, in 2 -> order 2 or 3',
          ok_label and all(comm[a][b] == (not (three[a] & three[b])) for a in range(n) for b in range(n) if a != b)
          and set(po) == {(0, 3), (1, 5), (2, 2), (2, 3)}, dict(sorted(po.items())))
    tally = Counter()
    for a in range(n):
        M = subs[a]
        inv = [l for l in LSETS if all(all(app(M, E[i])[j] == 0 for j in range(8) if j not in [0] + [x + 1 for x in l])
                                        for i in [0] + [x + 1 for x in l])]
        l = inv[0]; ix = [0] + [x + 1 for x in l]; u = app(M, E[0])
        kind = 'left' if all(app(M, E[k]) == omul(u, E[k]) for k in ix) else \
               ('right' if all(app(M, E[k]) == omul(E[k], u) for k in ix) else '?')
        S3 = three[a]
        pred = S3 if S3 in LSETS else next(m for m in LSETS if not (m & S3))
        tally[(kind, 'line' if S3 in LSETS else 'triangle', len(inv) == 1 and l == pred)] += 1
    check('C1 rule: a Fano line acts on its own subalgebra as x*u (7 groups); a triangle acts as u*x on the line disjoint from it (28)',
          tally == {('right', 'line', True): 7, ('left', 'triangle', True): 28}, dict(tally))
    # ---------- C2: the Hurwitz order on the oval {2,4,5,6}
    a013 = next(a for a in range(n) if three[a] == frozenset({0, 1, 3}))
    tau = T[a013]
    C = [M for M in sols if mm(M, tau) == mm(tau, M)]
    gens = [T[a] for a in range(n) if three[a] <= frozenset({2, 4, 5, 6})]
    grp = {key(I8): I8}; fr = [I8]
    while fr:
        nf = []
        for X in fr:
            for G in gens:
                Y = mm(X, G)
                if key(Y) not in grp: grp[key(Y)] = Y; nf.append(Y)
        fr = nf
    A4 = list(grp.values())
    rI = [[Fraction(x, 2) for x in r] for r in RI2]; rJ = [[Fraction(x, 2) for x in r] for r in RJ2]
    rK = mm(rI, rJ)
    rQ = [[(I8[i][j] + rI[i][j] + rJ[i][j] + rK[i][j]) / 2 for j in range(8)] for i in range(8)]
    quat = (mm(rI, rI) == neg(I8) and mm(rJ, rJ) == neg(I8) and mm(rI, rJ) == neg(mm(rJ, rI))
            and all(key(M) in grp for M in (rI, rJ, rK, rQ)))
    basis = [I8, rI, rJ, rQ]
    flat = lambda A: [A[i][j] for i in range(8) for j in range(8)]
    Bf = [flat(b) for b in basis]
    cols = next(cs for cs in __import__('itertools').combinations(range(64), 4)
                if frac_det([[Bf[k][c] for k in range(4)] for c in cs]) != 0)
    Binv = frac_inv([[Bf[k][c] for k in range(4)] for c in cols])
    def coords(M):
        m = flat(M); x = [sum(Binv[r][c] * m[cols[c]] for c in range(4)) for r in range(4)]
        return x if [sum(x[k] * Bf[k][t] for k in range(4)) for t in range(64)] == m else None
    integral = lambda x: x is not None and all(v.denominator == 1 for v in x)
    ring = all(integral(coords(M)) for M in A4) and all(integral(coords(mm(a_, b_))) for a_ in basis for b_ in basis)
    Rs = [[Fraction(c, 2) for c in omul(E[i], S_)] for i in range(8)]
    check('C2 |C(tau)| = 72 for tau on the line {0,1,3}; the 3-cycles on the oval {2,4,5,6} generate a group of order 24',
          len(C) == 72 and len(A4) == 24 and all(mm(M, tau) == mm(tau, M) for M in A4), (len(C), len(A4)))
    check('C2 its integral span is the Hurwitz order: basis 1, I, J, (1+I+J+K)/2 with I^2=J^2=-1, IJ=-JI=K; units = the group',
          quat and ring)
    check('C2 that Hurwitz order commutes with R_s', all(mm(b_, Rs) == mm(Rs, b_) for b_ in basis))
    roots = [X for X in product(range(-2, 3), repeat=8) if sum(x * x for x in X) == 8 and in_L(X)]
    vm = lambda X, M: [sum(Fraction(X[i]) * M[i][j] for i in range(8)) for j in range(8)]
    detLB = abs(frac_det(LB))
    gring = basis + [mm(b_, Rs) for b_ in basis]
    nfree = sum(abs(frac_det([vm(v, M) for M in gring])) == detLB for v in roots)
    check('C2 L is free of rank 1 over H (x) Z[s]: 144 of the 240 roots generate it', nfree == 144, nfree)
    OK = [I8, tau, Rs, mm(tau, Rs)]
    v0, w0 = (-2, -2, 0, 0, 0, 0, 0, 0), (-2, 0, 0, 0, 0, -2, 0, 0)
    check('C2 L is free of rank 2 over Z[tau, R_s] (= integers of Q(sqrt-3, sqrt-7)), generators v0, w0',
          mm(tau, Rs) == mm(Rs, tau) and abs(frac_det([vm(v0, M) for M in OK] + [vm(w0, M) for M in OK])) == detLB)
    # ---------- C3: the dictionary phi : Lambda_H -> Lambda_O
    WSu = [list(w) for w in WS]
    if PLANT == '4':
        WSu[5][0] += 2
    RHO = {'1': I8, 'i': rI, 'j': rJ, 'k': rK}
    QU = {'1': ONE, 'i': I_, 'j': J_, 'k': K_}
    def oact(v, M):
        out = []
        for s in range(3):
            Y = vm(v[8*s:8*s+8], M)
            if not all(y.denominator == 1 for y in Y): return None
            out += [int(y) for y in Y]
        return out
    hact = lambda v, h: sum((list(qmul(tuple(v[4*s:4*s+4]), h)) for s in range(6)), [])
    SRC = [hact(v, QU[b]) for v in VS for b in '1ijk']
    TGT = [oact(w, RHO[b]) for w in WSu for b in '1ijk']
    ok = all(t is not None for t in TGT) and frac_det(SRC) != 0
    if ok:
        SI = frac_inv(SRC)
        PHI = [[sum(SI[i][k] * TGT[k][j] for k in range(24)) for j in range(24)] for i in range(24)]
        def phi(x):
            y = [sum(Fraction(x[i]) * PHI[i][j] for i in range(24)) for j in range(24)]
            return [int(t) for t in y] if all(t.denominator == 1 for t in y) else None
        BH = H_build('right'); HV = [sum((list(x) for x in H_slots(b)), []) for b in BH]
        img = [phi(v) for v in HV]
        ok = all(y is not None and O_member([tuple(y[0:8]), tuple(y[8:16]), tuple(y[16:24])]) for y in img)
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    if ok:
        OV = [sum((list(x) for x in O_slots(b)), []) for b in BO]
        ok = all(dot(img[a], img[b]) == dot(HV[a], HV[b]) for a in range(24) for b in range(24)) \
            and abs(frac_det(img)) == abs(frac_det(OV))
    check('C3 phi (defined by v_m b -> w_m rho(b)) maps Lambda_H isometrically onto Lambda_O', ok)
    if ok:
        eq = all(phi(hact(v, I_)) == oact(phi(v), rI) and phi(hact(v, J_)) == oact(phi(v), rJ) for v in HV)
        eqW = all(phi(hact(v, Q_H)) == oact(phi(v), rQ) for v in HV)
        aW = [a for a in range(n) if key(subs[a]) == key(rQ) or key(mm(mm(mm(mm(subs[a], subs[a]), subs[a]), subs[a]), subs[a])) == key(rQ)]
        check('C3 phi(x h) = phi(x) rho(h) for h = i, j; phi o W = rho(q_H) o phi; rho(q_H) is the W-type element of the triangle {4,5,6}',
              eq and eqW and len(aW) == 1 and three[aW[0]] == frozenset({4, 5, 6}),
              sorted(three[aW[0]]) if aW else None)
    return dict(subs=subs, T=T, three=three, n=n, tau=tau, A4=A4, rI=rI, rJ=rJ, rK=rK, Rs=Rs, sols=sols,
                PHI=(PHI if ok else None), HV=(HV if ok else None), LSETS=LSETS)


# =============================================================== Part D: Supplement 57
def _psl_pgl_5():
    """Permutations of the slots (inf,0,1,2,3,4) = P^1(F_5) induced by PGL_2(5); new slot f(x) <- old slot x."""
    idx = lambda x: 0 if x is None else x + 1
    def f(m, x):
        a, b, c, d = m
        if x is None: return None if c == 0 else (a * pow(c, -1, 5)) % 5
        den = (c * x + d) % 5
        return None if den == 0 else ((a * x + b) * pow(den, -1, 5)) % 5
    sq, nsq = set(), set()
    for m in product(range(5), repeat=4):
        det = (m[0] * m[3] - m[1] * m[2]) % 5
        if det == 0: continue
        p = [None] * 6
        for x in [None, 0, 1, 2, 3, 4]: p[idx(f(m, x))] = idx(x)
        (sq if det in (1, 4) else nsq).add(tuple(p))
    return sq, nsq


def part_D(ctx):
    print('\n=== Part D: monomial automorphisms, the 56/14 theorem, E8 over H (x) Z[alpha], the bi-equivariant dictionary ===')
    I8 = [[Fraction(int(i == j)) for j in range(8)] for i in range(8)]
    mm = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
    key = lambda M: tuple(tuple(r) for r in M)
    tp = lambda A: [list(r) for r in zip(*A)]
    add = lambda *Ms: [[sum(M[i][j] for M in Ms) for j in range(len(Ms[0][0]))] for i in range(len(Ms[0]))]
    sc = lambda c, A: [[c * x for x in r] for r in A]
    neg4 = lambda X: tuple(-a for a in X)
    E = [tuple(2 * int(i == j) for j in range(8)) for i in range(8)]
    def app(M, X):
        Y = [sum(Fraction(X[i]) * M[i][j] for i in range(8)) for j in range(8)]
        return tuple(int(y) for y in Y) if all(y.denominator == 1 for y in Y) else None
    HS = [H_slots(b) for b in H_build('right')]
    # ---------- D1: signed slot permutations with a uniform automorphism of H (57.1)
    conjq = lambda X: (X[0], -X[1], -X[2], -X[3])
    def sig(X):
        Y = qmul(qmul((2, 2, 0, 0), X), (2, -2, 0, 0)); assert all(y % 2 == 0 for y in Y)
        return tuple(y // 2 for y in Y)
    thetas = {'id': lambda X: X, 'conj': conjq, 'sigma': sig, 'sigma.conj': lambda X: sig(conjq(X))}
    def mono(v, p, e, th):
        return [th(v[p[a]]) if e[a] > 0 else neg4(th(v[p[a]])) for a in range(6)]
    PSL5, PGLm = _psl_pgl_5()
    res = {}
    for nm, th in thetas.items():
        TH = [[th(x) for x in v] for v in HS]
        good = []
        for p in permutations(range(6)):
            for e in product((1, -1), repeat=5):
                e6 = (1,) + e
                if all(H_member([t[p[a]] if e6[a] > 0 else neg4(t[p[a]]) for a in range(6)], 'right') for t in TH):
                    good.append((p, e6))
        res[nm] = good
    perms = {nm: {p for p, _ in g} for nm, g in res.items()}
    per = {nm: set(Counter(p for p, _ in g).values()) for nm, g in res.items()}
    check('D1 for each theta in {id, conj, sigma, sigma.conj}: exactly 1920 signed slot permutations P make v -> P(theta(v)) an automorphism',
          all(2 * len(g) == 1920 for g in res.values()) and all(s == {16} for s in per.values()), {k: 2 * len(g) for k, g in res.items()})
    check('D1 slots = P^1(F_5): the permutations are PSL_2(5) for id and conj, PGL_2(5) minus PSL_2(5) for sigma and sigma.conj',
          perms['id'] == PSL5 and perms['conj'] == PSL5 and perms['sigma'] == PGLm and perms['sigma.conj'] == PGLm)
    ident = (0, 1, 2, 3, 4, 5); e_last = (1, 1, 1, 1, 1, -1)
    conj_ok = all(H_member(mono(v, ident, e_last, conjq), 'right') for v in HS)
    if PLANT == '5':
        conj_ok = not conj_ok                      # planted: the old reading "conjugation fails" in any sign pattern
    pg = (0, 1, 4, 2, 5, 3)                        # x -> 2x on P^1(F_5)
    gmap = lambda v: mono(v, pg, e_last, sig)
    g_ok = all(H_member(gmap(v), 'right') for v in HS)
    semi = all(gmap([qmul(x, h) for x in v]) == [qmul(y, sig(h)) for y in gmap(v)] for v in HS for h in (I_, J_))
    check('D1 (v_inf,..,v_4) -> (vb_inf, vb_0, vb_1, vb_2, vb_3, -vb_4) is an automorphism of Lambda_H', conj_ok)
    check('D1 g(v) = (s v_inf, s v_0, s v_3, s v_1, s v_4, -s v_2), s(x) = (1+i)x(1+i)^-1, is an automorphism with g(xh) = g(x)s(h)',
          g_ok and semi and pg in PGLm and sig(I_) == I_ and sig(J_) == K_)
    # ---------- D2: the 35 Hurwitz orders and the 56/14 theorem (57.2)
    sols, T, three, n, tau = ctx['sols'], ctx['T'], ctx['three'], ctx['n'], ctx['tau']
    S2 = [tuple(tuple(int(2 * x) for x in r) for r in M) for M in sols]
    m2 = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(8)) // 2 for j in range(8)) for i in range(8))
    I2 = tuple(tuple(2 * int(i == j) for j in range(8)) for i in range(8))
    ng = lambda A: tuple(tuple(-x for x in r) for r in A)
    def ord2(A):
        P = A
        for k in range(1, 61):
            if P == I2: return k
            P = m2(P, A)
    tr2 = lambda A: sum(A[i][i] for i in range(8)) // 2
    od = [ord2(A) for A in S2]
    o4 = [A for A, o in zip(S2, od) if o == 4]
    fpf3 = [A for A, o in zip(S2, od) if o == 3 and tr2(A) == -4]
    def closure(gens):
        seen = {I2}; fr = [I2]
        while fr:
            nf = []
            for X in fr:
                for g_ in gens:
                    Y = m2(X, g_)
                    if Y not in seen: seen.add(Y); nf.append(Y)
            fr = nf
        return frozenset(seen)
    SL = set()
    for t in fpf3:
        ti = m2(t, t)
        for a_ in o4:
            b_ = m2(m2(t, a_), ti)
            if b_ != a_ and b_ != ng(a_) and m2(a_, b_) == ng(m2(b_, a_)):
                if not any(t in G_ and a_ in G_ for G_ in SL):
                    G_ = closure([t, a_])
                    if len(G_) == 24: SL.add(G_)
    T2 = [tuple(tuple(int(2 * x) for x in r) for r in M) for M in T]
    GC = {frozenset(C): closure([T2[a] for a in range(n) if three[a] <= frozenset(C)]) for C in combinations(range(7), 4)}
    gx, gy = S2[100], S2[2000]
    def power(A, k):
        P = I2
        for _ in range(k): P = m2(P, A)
        return P
    gxi, gyi = power(gx, ord2(gx) - 1), power(gy, ord2(gy) - 1)
    start = next(iter(GC.values())); orb = {start}; fr = [start]
    while fr:
        nf = []
        for G_ in fr:
            for g_, gi in ((gx, gxi), (gy, gyi)):
                H_ = frozenset(m2(m2(gi, X), g_) for X in G_)
                if H_ not in orb: orb.add(H_); nf.append(H_)
        fr = nf
    check('D2 exactly 35 SL_2(3) subgroups of 2.A7 have fixed-point-free elements of order 3; they are the 35 groups G_C of the 4-sets C, one orbit',
          len(SL) == 35 and SL == set(GC.values()) and orb == SL, (len(SL), len(orb)))
    LS = ctx['LSETS']
    def rank8(vs):
        M = [[Fraction(x) for x in r] for r in vs]; rk = 0
        for c_ in range(8):
            piv = next((i for i in range(rk, len(M)) if M[i][c_] != 0), None)
            if piv is None: continue
            M[rk], M[piv] = M[piv], M[rk]
            for i in range(len(M)):
                if i != rk and M[i][c_] != 0:
                    f_ = M[i][c_] / M[rk][c_]; M[i] = [x - f_ * y for x, y in zip(M[i], M[rk])]
            rk += 1
        return rk
    tally = Counter(); anti_ok = True
    for C in combinations(range(7), 4):
        C = frozenset(C); comp = frozenset(range(7)) - C
        G_ = [[[Fraction(x, 2) for x in r] for r in A] for A in GC[C]]
        ones = [app(h, E[0]) for h in G_]
        supp = {j for u_ in ones for j in range(8) if u_[j]}
        is_oval = comp in LS
        dim4 = rank8(ones) == 4
        coord = supp == {0} | {x + 1 for x in comp}
        left = all(app(h, u_) == omul(app(h, E[0]), u_) for h in G_ for u_ in ones)
        closed = rank8(ones + [omul(a_, b_) for a_ in ones[:8] for b_ in ones[:8]]) == rank8(ones)
        if is_oval:
            anti_ok &= all(app(mm(g_, h), E[0]) == omul(app(h, E[0]), app(g_, E[0])) for g_ in G_ for h in G_)
        tally[(is_oval, dim4, coord, left, closed)] += 1
    check('D2 ovals (7): 1.H_C is the subalgebra Q_l of the complementary line, h -> h(1) is an anti-isomorphism, h acts by left multiplication; '
          'line-plus-point sets (28): the span is 4-dimensional but not a subalgebra, and the action is not left multiplication',
          anti_ok and tally == {(True, True, True, True, True): 7, (False, True, False, False, False): 28}, dict(tally))
    line_ok = True
    for a in range(n):
        if three[a] in LS:
            l = three[a]; ix = [0] + [x + 1 for x in l]; u = app(T[a], E[0])
            O_ = [[[Fraction(x, 2) for x in r] for r in A] for A in GC[frozenset(range(7)) - l]]
            line_ok &= all(u[j] == 0 for j in range(8) if j not in ix) and all(app(T[a], E[k]) == omul(E[k], u) for k in ix) \
                and all(mm(T[a], h) == mm(h, T[a]) for h in O_)
    check('D2 each line 3-cycle commutes with the Hurwitz order of its oval, maps 1 into Q_l and acts on Q_l as x -> x tau(1)', line_ok)
    # ---------- D3: E8 over A = H (x) Z[s], the trace form (57.3)
    rI, rJ, rK, Rs = ctx['rI'], ctx['rJ'], ctx['rK'], ctx['Rs']
    rQ = [[(I8[i][j] + rI[i][j] + rJ[i][j] + rK[i][j]) / 2 for j in range(8)] for i in range(8)]
    Ab = [I8, rI, rJ, rQ] + [mm(b_, Rs) for b_ in (I8, rI, rJ, rQ)]
    Tr = lambda M: sum(M[i][i] for i in range(8)) / 2
    vm = lambda X, M: [sum(Fraction(X[i]) * M[i][j] for i in range(8)) for j in range(8)]
    bil = lambda x, y: sum(p * q for p, q in zip(x, y)) / 4
    v = (-2, 0, 0, -2, 0, 0, 0, 0)
    free = abs(frac_det([vm(v, M) for M in Ab])) == abs(frac_det(LB))
    lam = [bil(v, vm(v, a_)) for a_ in Ab]
    cm = frac_inv([[Tr(mm(Ab[m], Ab[k])) for m in range(8)] for k in range(8)])
    coef = [sum(cm[m][k] * lam[k] for k in range(8)) for m in range(8)]
    Cc = add(*[sc(coef[m], Ab[m]) for m in range(8)])
    r7 = add(sc(2, Rs), I8)
    r = Tr(Cc) / 4
    Wc = mm(add(Cc, sc(-r, I8)), frac_inv(r7))
    w = [Tr(mm(Wc, tp(X))) / 4 for X in (I8, rI, rJ, rK)]
    w_expect = [0, 0, Fraction(-1, 7), Fraction(-1, 14)] if PLANT != '6' else [0, 0, Fraction(-2, 7), Fraction(1, 14)]
    ident_ok = all(bil(vm(v, x), vm(v, y)) == Tr(mm(mm(Cc, x), tp(y))) for x in Ab for y in Ab)
    check('D3 at the free generator v = (-1,0,0,-1,0,0,0,0): b(v x, v y) = Tr_K/Q trd(c x y*) with c = 1/2 + sqrt(-7) w, w = -(2 rho(j) + rho(k))/14',
          free and ident_ok and tp(Cc) == Cc and r == Fraction(1, 2) and w == w_expect and add(*[sc(w[m], X) for m, X in enumerate((I8, rI, rJ, rK))]) == Wc,
          (str(r), [str(x) for x in w]))
    nrd_w = mm(Wc, tp(Wc))[0][0]
    check('D3 c is Hermitian, not central, T(c) = 2, nrd(c) = 1/14; det of T(x y*) on A is 4^2 7^4 = 38416 and of T(c x y*) is 1',
          tp(Cc) == Cc and mm(Cc, rI) != mm(rI, Cc) and Tr(Cc) == 2 and r * r - 7 * nrd_w == Fraction(1, 14)
          and frac_det([[Tr(mm(x, tp(y))) for y in Ab] for x in Ab]) == 38416
          and frac_det([[Tr(mm(mm(Cc, x), tp(y))) for y in Ab] for x in Ab]) == 1)
    A4k = {key(M) for M in ctx['A4']}
    cent = [M for M in sols if all(mm(M, h) == mm(h, M) for h in ctx['A4'][:6])]
    cent = [M for M in cent if all(mm(M, h) == mm(h, M) for h in ctx['A4'])]
    tau2 = mm(tau, tau)
    expect_c = {key(X) for X in (I8, sc(-1, I8), tau, sc(-1, tau), tau2, sc(-1, tau2))}
    check('D3 the Hermitian group: the centralizer of that 2.A4 in Aut_Z[s](L) is {+-1, +-tau, +-tau^2}, cyclic of order 6',
          {key(M) for M in cent} == expect_c, len(cent))
    # ---------- D4: the bi-equivariant dictionary (57.4)
    PHI, HV = ctx['PHI'], ctx['HV']
    if PHI is None:
        check('D4 phi^-1 tau phi is diag(i w i^-1, i w i^-1, w, j w j^-1, j w j^-1, w) as left multiplication', False)
        check("D4 D = diag(L_i, L_i, 1, L_j, L_j, 1) is an automorphism; phi' = phi o D satisfies phi'(w x) = tau phi'(x), phi'(x h) = phi'(x) rho(h)", False)
        check("D4 phi'^-1 R_s phi' is left multiplication by the Eisenstein block matrix of 57.4; S^2 + S + 2 = 0", False)
        return
    def lmat(Mq):            # row-convention 24x24 matrix of x -> M x, M a 6x6 matrix of doubled quaternions
        out = [[Fraction(0)] * 24 for _ in range(24)]
        for a in range(6):
            for b in range(6):
                if Mq[a][b] is None: continue
                for k in range(4):
                    e = [0, 0, 0, 0]; e[k] = 2
                    img = qmul(Mq[a][b], tuple(e))
                    for j in range(4): out[4 * b + k][4 * a + j] = Fraction(img[j], 2)
        return out
    def diagq(us): return [[us[a] if a == b else None for b in range(6)] for a in range(6)]
    def blk(M8):
        out = [[Fraction(0)] * 24 for _ in range(24)]
        for s in range(3):
            for i in range(8):
                for j in range(8): out[8 * s + i][8 * s + j] = M8[i][j]
        return out
    conjby = lambda g_, x: qmul(qmul(g_, x), (g_[0], -g_[1], -g_[2], -g_[3]))
    W_ = OMEGA
    u = [conjby(I_, W_), conjby(I_, W_), W_, conjby(J_, W_), conjby(J_, W_), W_]
    PI = frac_inv(PHI)
    T24 = mm(mm(PHI, blk(tau)), PI)
    check('D4 phi^-1 tau phi is diag(i w i^-1, i w i^-1, w, j w j^-1, j w j^-1, w) as left multiplication (w = omega)',
          T24 == lmat(diagq(u)))
    gs = [I_, I_, ONE, J_, J_, ONE] if PLANT != '7' else [I_, I_, ONE, K_, K_, ONE]
    D24 = lmat(diagq(gs))
    autD = all(H_member([qmul(gs[a], v[a]) for a in range(6)], 'right') for v in HS)
    P2 = mm(D24, PHI)
    biq = mm(lmat(diagq([W_] * 6)), P2) == mm(P2, blk(tau))
    def rmat(h):
        out = [[Fraction(0)] * 24 for _ in range(24)]
        for s in range(6):
            for k in range(4):
                e = [0, 0, 0, 0]; e[k] = 2
                img = qmul(tuple(e), h)
                for j in range(4): out[4 * s + k][4 * s + j] = Fraction(img[j], 2)
        return out
    rIj = all(mm(rmat(h), P2) == mm(P2, blk(rh)) for h, rh in ((I_, rI), (J_, rJ)))
    choices = [[g_ for g_ in UNITS if conjby(g_, W_) == u[a]] for a in range(6)]
    ndiag = sum(1 for gg in product(*choices) if all(H_member([qmul(gg[a], v[a]) for a in range(6)], 'right') for v in HS))
    check("D4 D = diag(L_i, L_i, 1, L_j, L_j, 1) is an automorphism (96 diagonal choices); phi' = phi o D: phi'(w x) = tau phi'(x), phi'(x h) = phi'(x) rho(h)",
          autD and biq and rIj and ndiag == 96, ndiag)
    WB = OMEGA_BAR; mW = neg4(W_)
    Sq = [[None] * 6 for _ in range(6)]
    for (a, b), q in {(0, 0): WB, (0, 1): mW, (1, 0): WB, (1, 1): W_, (2, 2): W_, (2, 4): WB, (4, 2): mW, (4, 4): WB,
                      (3, 3): WB, (3, 5): mW, (5, 3): WB, (5, 5): W_}.items():
        Sq[a][b] = q
    S24 = mm(mm(P2, blk(Rs)), frac_inv(P2))
    S2_ = mm(S24, S24)
    check("D4 phi'^-1 R_s phi' is left multiplication by the Eisenstein block matrix on slot pairs (inf,0), (1,3), (2,4); S^2 + S + 2 = 0",
          S24 == lmat(Sq) and all(S2_[i][j] + S24[i][j] + 2 * (i == j) == 0 for i in range(24) for j in range(24)))


if __name__ == '__main__':
    t0 = time.time()
    part_A()
    sols, BO = part_B()
    ctx = part_C(sols, BO)
    part_D(ctx)
    nf = sum(1 for _, ok in RESULTS if not ok)
    print(f'\n{len(RESULTS) - nf} passed, {nf} failed, {time.time() - t0:.0f} s')
    sys.exit(1 if nf else 0)
