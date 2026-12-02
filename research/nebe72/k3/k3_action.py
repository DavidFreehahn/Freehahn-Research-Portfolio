#!/usr/bin/env python3
"""Open 50.6(4): the octonion index shift g is the K3 automorphism (exploration; numpy, and PARI through cypari).

Run from the repository root. Parts:
  A. Garbagnati-Sarti's symplectic automorphism of order 7 on Omega_7 (arXiv math/0603742v2, 4.6), rebuilt from their
     elliptic K3 surface: three I_7 fibres, a 7-torsion section t_1 meeting C^(1)_1, C^(2)_2, C^(3)_3, sigma* =
     translation by t_1. Their basis b_1..b_18 has Gram matrix M as printed once b_13 is read as C^(1)_6 - C^(2)_1 (the
     list prints C^(1)_1 - C^(2)_1, which changes seven entries of row 13), and b_14..b_18 as C^(2)_1 - C^(2)_2, ...,
     C^(2)_5 - C^(2)_6. Cross-check: their Hermitian model (Theorem 4.5, multiplication by w) gives the same action.
  B. Through the isometry of Theorem 50.2 (b_i -> the vectors IMAGES_X8 of scripts/k3_order7.py), sigma* becomes an
     isometry h of Lambda_-. A search over minimal vectors finds X in O(Lambda_-) with X g = h X, and counts all of them.
  C. With PARI (qfauto): O(Lambda_-) in full, its elements of order 7 by class, and the kernel of its action on the
     discriminant group (Z/7)^3, which a symplectic automorphism of a K3 surface must lie in.
Row convention: a map A sends the coordinate row vector v to v A.
"""
import contextlib
import io
import sys
import time
from fractions import Fraction as Fr

import numpy as np

ns = {"__name__": "k3_order7"}
try:
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(open("scripts/k3_order7.py").read(), "scripts/k3_order7.py", "exec"), ns)
except SystemExit:
    pass
M = ns["M_GS"]
IMG, dot, act, I8 = ns["IMG"], ns["dot"], ns["act"], ns["I8"]
I18 = np.eye(18, dtype=np.int64)


def solve(A, rhs):
    n = len(A)
    Mx = [[Fr(A[i][j]) for j in range(n)] + [Fr(rhs[i])] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if Mx[r][c] != 0)
        Mx[c], Mx[p] = Mx[p], Mx[c]
        for r in range(n):
            if r != c and Mx[r][c] != 0:
                f = Mx[r][c] / Mx[c][c]
                Mx[r] = [u - f * v for u, v in zip(Mx[r], Mx[c])]
    return [Mx[i][n] / Mx[i][i] for i in range(n)]


def as_int(co):
    assert all(c.denominator == 1 for c in co)
    return [int(c) for c in co]


# ---------------- A. the curves of Garbagnati-Sarti's elliptic K3 surface ----------------
def sec(k):
    return ('s',) if k % 7 == 0 else ('t', k % 7)


def C(j, i):
    return ('C', j, i % 7)


def ip(a, b):
    """intersection numbers: sections pairwise disjoint, (-2)-curves; t_k meets C^(j)_{kj}; fibre components form 7-gons"""
    if a[0] in 'st' and b[0] in 'st':
        return -2 if a == b else 0
    if 'F' in (a[0], b[0]):
        return 1 if (a[0] in 'st' or b[0] in 'st') else 0
    if a[0] in 'st':
        a, b = b, a
    if b[0] in 'st':
        k = 0 if b[0] == 's' else b[1]
        return 1 if a[2] == (k * a[1]) % 7 else 0
    if a[1] != b[1]:
        return 0
    d = (a[2] - b[2]) % 7
    return -2 if d == 0 else (1 if d in (1, 6) else 0)


def lin(*terms):
    out = {}
    for c, sym in terms:
        out[sym] = out.get(sym, 0) + c
    return {k: v for k, v in out.items() if v}


def form(x, y):
    return sum(cx * cy * ip(a, b) for a, cx in x.items() for b, cy in y.items())


def sig(sym):                                  # translation by t_1
    if sym[0] in 'st':
        return sec((0 if sym[0] == 's' else sym[1]) + 1)
    return sym if sym[0] == 'F' else C(sym[1], sym[2] + sym[1])


def apply(x):
    out = {}
    for s_, c in x.items():
        out[sig(s_)] = out.get(sig(s_), 0) + c
    return out


print("A. Garbagnati-Sarti's sigma* on Omega_7")
curves = [sec(k) for k in range(7)] + [('F',)] + [C(j, i) for j in (1, 2, 3) for i in range(7)]
fib_ok = all(form(lin(*[(1, C(j, i)) for i in range(7)]), {c: 1}) == ip(('F',), c) for j in (1, 2, 3) for c in curves)
height_ok = all(4 - sum(Fr((k * j % 7) * (7 - k * j % 7), 7) for j in (1, 2, 3)) == 0 for k in range(1, 7))
print("  each fibre's components sum to F; the torsion sections have height 0 and are disjoint from s:", fib_ok, height_ok)
b = [lin((1, sec(k)), (-1, sec(k + 1))) for k in range(6)] + [lin((1, ('F',)), (-7, C(2, 6)))]
b += [lin((1, C(1, i)), (-1, C(1, i + 1))) for i in range(1, 6)] + [lin((1, C(1, 6)), (-1, C(2, 1)))]
b += [lin((1, C(2, i)), (-1, C(2, i + 1))) for i in range(1, 6)]
inv_cls = [{('F',): 1}, lin(*[(1, sec(k)) for k in range(7)])]
print("  b_1..b_18 are orthogonal to F and s + t_1 + ... + t_6, and their Gram matrix is M as printed:",
      all(form(x, y) == 0 for x in b for y in inv_cls), [[form(x, y) for y in b] for x in b] == M)
P = np.array([as_int(solve(M, [form(apply(x), y) for y in b])) for x in b], dtype=np.int64)
Mn = np.array(M, dtype=np.int64)
Pk = [np.linalg.matrix_power(P, k) for k in range(8)]
print("  sigma*: integral isometry, order 7, 1 + sigma* + ... + sigma*^6 = 0:",
      (P @ Mn @ P.T == Mn).all(), (Pk[7] == I18).all(), (sum(Pk[:7]) == 0).all())

# cross-check against the Hermitian model (Theorem 4.5): Z[w] as length-7 coefficient vectors, Tr w^k = 6 or -1
def el(*cs):
    v = [0] * 7
    for k, c in enumerate(cs):
        v[k % 7] += c
    return v


def zm(x, y):
    v = [0] * 7
    for i, p in enumerate(x):
        if p:
            for j, q in enumerate(y):
                v[(i + j) % 7] += p * q
    return v


conj = lambda x: [x[(-k) % 7] for k in range(7)]
f1, f2 = el(3, 2, 1, 0, 0, 1, 2), el(2, 1, 0, 0, 0, 0, 1)
WT = [el(1), zm(f1, f1), zm(f2, f2)]


def bL(x, y):
    t = [0] * 7
    for i in range(3):
        t = [u + v for u, v in zip(t, zm(zm(x[i], conj(y[i])), WT[i]))]
    q = Fr(-(6 * t[0] - sum(t[1:])), 7)
    assert q.denominator == 1
    return int(q)


sm = lambda c, v: [zm(c, x) for x in v]
wp = lambda k: [int(i == k % 7) for i in range(7)]
o1 = el(1, -1)
o2 = zm(o1, o1)
l1 = [el(1), el(1, 3, 0, 0, 3, 1), el(-5, 1, -5, 0, -3, -3)]
Lh = ([sm(wp(i), l1) for i in range(6)] + [sm(o2, [el(0), el(2, 4, 6, 1, 3, 5), el(0)])]
      + [sm(wp(i), sm(o2, [el(1), el(0), el(0)])) for i in range(5)] + [sm(o1, [el(1), el(-1, 0, 0, 0, -1), el(0)])]
      + [sm(wp(i), sm(o2, [el(0), el(1), el(0)])) for i in range(5)])


def orbit(x, n):
    out = [x]
    for _ in range(n - 1):
        out.append(apply(out[-1]))
    return out


Bc = (orbit(b[0], 6) + [b[6]] + orbit(b[7], 5) + [lin((1, C(1, 1)), (-1, C(2, 1)))] + orbit(b[13], 5))
GH = [[bL(x, y) for y in Lh] for x in Lh]
GC = [[form(x, y) for y in Bc] for x in Bc]
same_action = ([solve(GC, [form(apply(x), y) for y in Bc]) for x in Bc]
               == [solve(GH, [bL(sm(wp(1), x), y) for y in Lh]) for x in Lh])
print("  Hermitian model: the curve classes matching l_1..l_18 have the same Gram matrix, and sigma* = multiplication by w:",
      GC == GH, same_action)

# ---------------- B. on Lambda_-: an isometry carrying g to sigma* ----------------
print("B. on Lambda_-")
Q = (-Mn).tolist()
Qn = -Mn


def on_W(fun):
    return np.array([as_int(solve(Q, [dot(fun(w), z) / 2 for z in IMG])) for w in IMG], dtype=np.int64)


slotwise = ns["slotwise"]
G = on_W(slotwise(ns["g8"]))
D = on_W(slotwise(ns["d8"]))
SIG = on_W(lambda v: act(ns["CK"], ns["TAU"], v))
Gk = [np.linalg.matrix_power(G, k) for k in range(7)]
print("  g on Lambda_- (basis W_i = images of b_i): order 7, trace", int(np.trace(G)), "; sigma* trace", int(np.trace(P)))


def lll_gram(Gr, delta=Fr(99, 100)):
    n = len(Gr)
    T = [[int(i == j) for j in range(n)] for i in range(n)]
    G0 = np.array(Gr, dtype=object)

    def gs(Gm):
        mu = [[Fr(0)] * n for _ in range(n)]
        B = [Fr(0)] * n
        for i in range(n):
            for j in range(i):
                mu[i][j] = (Gm[i][j] - sum(mu[j][k] * mu[i][k] * B[k] for k in range(j))) / B[j]
            B[i] = Gm[i][i] - sum(mu[i][k] ** 2 * B[k] for k in range(i))
        return mu, B

    cur = lambda: [[Fr(int(x)) for x in r] for r in np.array(T, dtype=object).dot(G0).dot(np.array(T, dtype=object).T)]
    k, Gm = 1, cur()
    mu, B = gs(Gm)
    while k < n:
        for j in range(k - 1, -1, -1):
            q = round(mu[k][j])
            if q:
                T[k] = [a - q * c for a, c in zip(T[k], T[j])]
                Gm = cur()
                mu, B = gs(Gm)
        if B[k] >= (delta - mu[k][k - 1] ** 2) * B[k - 1]:
            k += 1
        else:
            T[k], T[k - 1] = T[k - 1], T[k]
            Gm = cur()
            mu, B = gs(Gm)
            k = max(k - 1, 1)
    return np.array(T, dtype=np.int64), [[int(x) for x in r] for r in Gm]


def short_vectors(Gr, bound):
    """all nonzero x with x G x^t <= bound (Fincke-Pohst, floating point, each norm checked exactly)."""
    n = len(Gr)
    A = np.array(Gr, dtype=float)
    q = A.copy()
    for i in range(n):
        for j in range(i + 1, n):
            q[j][i] = q[i][j]
            q[i][j] = q[i][j] / q[i][i]
        for kk in range(i + 1, n):
            for ll in range(kk, n):
                q[kk][ll] -= q[kk][i] * q[i][ll]
    out, x, Gi = [], [0] * n, np.array(Gr, dtype=np.int64)

    def rec(i, rem):
        c = -sum(q[i][j] * x[j] for j in range(i + 1, n))
        r = (rem / q[i][i]) ** 0.5 + 1e-9
        for v in range(int(np.ceil(c - r)), int(np.floor(c + r)) + 1):
            x[i] = v
            if i == 0:
                if any(x):
                    xv = np.array(x, dtype=np.int64)
                    if 0 < int(xv @ Gi @ xv) <= bound:
                        out.append(xv.copy())
            else:
                rec(i - 1, rem - q[i][i] * (v - c) ** 2 + 1e-9)
        x[i] = 0

    rec(n - 1, bound + 1e-6)
    return out


T, R = lll_gram(Q)
mins = np.unique(np.array([v @ T for v in short_vectors(R, 4)], dtype=np.int64), axis=0)
print(f"  minimal vectors: {len(mins)}, all of norm 4: {all(int(v @ Qn @ v) == 4 for v in mins)}")

vs = []
for v in mins:                                  # v_1, v_2, v_3 whose g-orbits (k < 6) give a basis
    trial = vs + [v]
    rows = np.array([u @ Gk[k] for u in trial for k in range(6)], dtype=float)
    if np.linalg.matrix_rank(rows) == 6 * len(trial):
        if len(trial) < 3 or round(abs(np.linalg.det(rows))) == 1:
            vs = trial
            if len(vs) == 3:
                break
V = np.array([vs[i] @ Gk[k] for i in range(3) for k in range(6)], dtype=np.int64)
Vi = np.round(np.linalg.inv(V.astype(float))).astype(np.int64)
assert (Vi @ V == I18).all()
target = {(i, j, k): int(vs[i] @ Gk[k] @ Qn @ vs[j]) for i in range(3) for j in range(3) for k in range(7)}


def conjugators(Hk, limit):
    MQ = mins @ Qn
    img = [mins @ Hk[k] for k in range(7)]
    diag = [np.all([np.einsum("ij,ij->i", img[k], MQ) == target[(i, i, k)] for k in range(7)], axis=0) for i in range(3)]
    found = []
    for a in np.nonzero(diag[0])[0]:
        c2 = diag[1] & np.all([MQ @ img[k][a] == target[(0, 1, k)] for k in range(7)], axis=0)
        for b_ in np.nonzero(c2)[0]:
            c3 = diag[2] & np.all([(MQ @ img[k][a] == target[(0, 2, k)]) & (MQ @ img[k][b_] == target[(1, 2, k)])
                                   for k in range(7)], axis=0)
            for c_ in np.nonzero(c3)[0]:
                ws = (mins[a], mins[b_], mins[c_])
                X = Vi @ np.array([ws[i] @ Hk[k] for i in range(3) for k in range(6)], dtype=np.int64)
                assert (X @ Qn @ X.T == Qn).all() and (Gk[1] @ X == X @ Hk[1]).all()
                found.append(X)
                if limit and len(found) >= limit:
                    return found
    return found


t0 = time.time()
X = conjugators(Pk, 1)[0]
print(f"  an isometry X of Lambda_- with X g = sigma* X (as maps: X o g = sigma* o X): found ({time.time() - t0:.0f} s); "
      f"checks {(X @ Qn @ X.T == Qn).all()}, {(G @ X == X @ P).all()}")
print("  X =", X.tolist())
nC = len(conjugators(Gk, 0))
print(f"  all isometries commuting with g: {nC} (the centralizer of g in O(Lambda_-))")

# ---------------- C. with PARI: O(Lambda_-), its elements of order 7, and the discriminant kernel ----------------
try:
    import cypari
except ImportError:
    print("C. skipped (pip install cypari)")
    sys.exit(0)
print("C. O(Lambda_-) with PARI (qfauto)")
pari = cypari.pari
aut = pari.qfauto(pari.matrix(18, 18, [int(x) for r in Q for x in r]))
order = int(aut[0])
gens = [np.array([[int(gm[j, i]) for j in range(18)] for i in range(18)], dtype=np.int64) for gm in aut[1]]
key = lambda A: A.tobytes()
E, fr = {key(I18): I18}, [I18]
while fr:
    nx = []
    for A in fr:
        for B in gens:
            Cm = A @ B
            if key(Cm) not in E:
                E[key(Cm)] = Cm
                nx.append(Cm)
    fr = nx
print(f"  |O(Lambda_-)| = {order} = {pari.factor(order)}; the closure of the {len(gens)} generators has {len(E)} elements")
cols = lambda A: pari.matrix(18, 18, [int(A[j][i]) for i in range(18) for j in range(18)])     # columns are images
Xc, Gc, Pc, Qp = cols(X), cols(G), cols(P), pari.matrix(18, 18, [int(x) for r in Q for x in r])
print("  in PARI's column convention: X preserves Q", Xc.mattranspose() * Qp * Xc == Qp, "; X g X^-1 = sigma*",
      Xc * Gc * Xc ** -1 == Pc, "; the certificate's X51 is this X:", X.tolist() == [[int(v) for v in r] for r in ns["X51"]])
GP = [on_W(lambda v, Pm=Pm: act(Pm, I8, v)) for Pm in ns["GP"]]
H, fr = {key(I18): I18}, [I18]
while fr:
    nx = []
    for A in fr:
        for B in GP + [G, D, SIG]:
            Cm = A @ B
            if key(Cm) not in H:
                H[key(Cm)] = Cm
                nx.append(Cm)
    fr = nx
print(f"  generated by +-PSL2(7) (Barnes side), g, d and the twist sigma, restricted to Lambda_-: {len(H)} elements, "
      f"all of O(Lambda_-): {set(H) == set(E)}")
Qi343 = np.round(np.linalg.inv(Qn.astype(float)) * 343).astype(np.int64)
assert (Qi343 @ Qn == 343 * I18).all()
disc_trivial = lambda A: ((Qi343 @ (A - I18)) % 343 == 0).all()
ker = {k for k, A in E.items() if disc_trivial(A)}
GD = {key(Gk[a] @ np.linalg.matrix_power(D, c)) for a in range(7) for c in range(3)}
print(f"  isometries acting trivially on the discriminant group (Z/7)^3: {len(ker)}; exactly <g, d> = 7:3: {ker == GD}")
inv = {k: np.round(np.linalg.inv(A.astype(float))).astype(np.int64) for k, A in E.items()}
ord7 = [A for A in E.values() if not (A == I18).all() and (np.linalg.matrix_power(A, 7) == I18).all()]
seen = set()
print(f"  elements of order 7: {len(ord7)}, in these classes (size, trace, trivial on the discriminant group):")
for A in ord7:
    if key(A) in seen:
        continue
    cl = {key(inv[k] @ A @ B) for k, B in E.items()}
    seen |= cl
    names = [nm for nm, Z in (("g", G), ("sigma*", P)) if key(Z) in cl]
    print(f"    {len(cl):4d}  {int(np.trace(A)):3d}  {disc_trivial(A)}  {' '.join(names)}")
