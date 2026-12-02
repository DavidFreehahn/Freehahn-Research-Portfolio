#!/usr/bin/env python3
"""explore_twists.py -- how Proposition 50.3 was found (exploration; numpy and sympy). Run from the repository root:
it loads scripts/s_twist.py, enumerates the twists of structure no. 7 on Lambda_O, sorts them into classes, and
computes their fixed lattices. Writes twist_data.pkl and the fixgram*.npy files in the current directory."""

import io, contextlib, sys, itertools, time
import numpy as np
from fractions import Fraction as F
sys.argv = ["s_twist.py"]
ns = {"__name__": "__main__", "__file__": "scripts/s_twist.py"}
buf = io.StringIO()
t0 = time.time()
try:
    with contextlib.redirect_stdout(buf):
        exec(compile(open("scripts/s_twist.py").read(), "scripts/s_twist.py", "exec"), ns)
except SystemExit:
    pass
print("s_twist loaded:", buf.getvalue().strip().splitlines()[-1], f"({time.time()-t0:.0f} s)")
G = ns
LO, act, sigma, TAU, om, s, sb, PS, CK, ZI = G["LO"], G["act"], G["sigma"], G["TAU"], G["om"], G["s"], G["sb"], G["PS"], G["CK"], G["ZI"]
mmF = G["mmF"]
# LO coordinates
import sympy
B = sympy.Matrix([[sympy.Rational(x.numerator, x.denominator) for x in r] for r in LO])
Binv = B.inv()
def coords_of(v):
    c = sympy.Matrix([[sympy.Rational(x.numerator, x.denominator) for x in v]]) * Binv
    assert all(x.q == 1 for x in c), "not in Lambda_O"
    return [int(x) for x in c]
def matrix_of(fun):            # row i = coordinates of fun(basis_i)
    return np.array([coords_of(fun(r)) for r in LO], dtype=np.int64)
I8 = [[F(int(i == j)) for j in range(8)] for i in range(8)]
def permidx(f):
    M = [[F(0)] * 8 for _ in range(8)]
    M[0][0] = F(1)
    for t in range(7):
        M[1 + t][1 + f(t) % 7] = F(1)        # row convention: e_{t} -> e_{f(t)}
    return M
g8, d8 = permidx(lambda t: t + 1), permidx(lambda t: 2 * t)
Mg = matrix_of(lambda v: act(ZI, g8, v))
Md = matrix_of(lambda v: act(ZI, d8, v))
Ms = matrix_of(sigma)
Ls = matrix_of(lambda v: [x for k in range(3) for x in om(s, v[8 * k:8 * k + 8])])
Lsb = matrix_of(lambda v: [x for k in range(3) for x in om(sb, v[8 * k:8 * k + 8])])
I24 = np.eye(24, dtype=np.int64)
mp = lambda *Ms_: __import__("functools").reduce(lambda a, b: a @ b, Ms_)
def mpow(M, k):
    R = I24
    for _ in range(k): R = R @ M
    return R
print("g^7 = 1, g commutes with L_s:", np.array_equal(mpow(Mg, 7), I24), np.array_equal(Mg @ Ls, Ls @ Mg))
print("trace of g on Lambda_O:", int(np.trace(Mg)), "-> frame shape 1^3 7^3" if int(np.trace(Mg)) == 3 else "")
print("sigma g sigma = g^-1:", np.array_equal(Ms @ Mg @ Ms, mpow(Mg, 6)), "| sigma d sigma = d:", np.array_equal(Ms @ Md @ Ms, Md))
print("sigma L_s sigma = L_sbar:", np.array_equal(Ms @ Ls @ Ms, Lsb))
# the group A = +-PSL2(7) (Barnes side) x F21 (octonion side)
t0 = time.time()
MP = [matrix_of(lambda v, P=P: act(P, I8, v)) for P in PS]
F21 = [mpow(Mg, a) @ mpow(Md, b) for a in range(7) for b in range(3)]
print(f"Barnes-side matrices built ({time.time()-t0:.0f} s); all commute with L_s:", all(np.array_equal(M @ Ls, Ls @ M) for M in MP))
twists = []
for i, P in enumerate(MP):
    for j, f in enumerate(F21):
        a = P @ f
        c = Ms @ a
        if np.array_equal(c @ c, I24):
            twists.append((i, j, c))
print("twists of no. 7 found:", len(twists))
print("every twist inverts g:", all(np.array_equal(c @ Mg @ c, mpow(Mg, 6)) for _, _, c in twists))
print("octonion-side components j that occur:", sorted({j for _, j, _ in twists}), "| Barnes-side count:", len({i for i, _, _ in twists}))
# conjugacy classes under A
key = lambda M: M.tobytes()
tw = {key(c): c for _, _, c in twists}
gensA = [MP[k] for k in range(len(MP))][:0]
# generators: two PSL generators + -1 on Barnes side, g, d
import random
gens = [Mg, Md] + [MP[i] for i in random.Random(1).sample(range(len(MP)), 6)]
def inv(M):
    return np.rint(np.linalg.inv(M.astype(float))).astype(np.int64)
seen, classes = set(), []
for k0, c0 in tw.items():
    if k0 in seen: continue
    orb = {k0: c0}; fr = [c0]
    while fr:
        nf = []
        for c in fr:
            for b in gens:
                c2 = b @ c @ inv(b)
                k2 = key(c2)
                if k2 not in orb:
                    orb[k2] = c2; nf.append(c2)
        fr = nf
    seen |= set(orb)
    classes.append(orb)
print("classes under conjugation:", [len(o) for o in classes], "| sigma in class", [i for i, o in enumerate(classes) if key(Ms) in o])
# fixed lattices of class representatives: rank, det, and a Gram for later
GOs = sympy.Matrix(24, 24, lambda i, j: sympy.Rational(G["GO"][i][j].numerator, G["GO"][i][j].denominator))
import pickle
pickle.dump({"Mg": Mg, "Md": Md, "Ms": Ms, "Ls": Ls, "Lsb": Lsb, "GO": [[int(x) for x in r] for r in G["GO"]],
             "MP": MP, "PS": PS, "twists": [(i, j) for i, j, _ in twists],
             "classes": [[k for k in o] for o in classes]},
            open("twist_data.pkl", "wb"))
cls_of = {}
for ci, o in enumerate(classes):
    for k in o: cls_of[k] = ci
byP = {}
for i, j, c in twists:
    byP.setdefault(i, set()).add(cls_of[key(c)])
print("each Barnes-side component lies in one class:", all(len(v) == 1 for v in byP.values()),
      "| Barnes components per class:", [sum(1 for v in byP.values() if ci in v) for ci in range(len(classes))])
def fixed(c, extra=None):
    M = sympy.Matrix((c - I24).tolist())
    if extra is not None:
        M = M.row_join(sympy.Matrix(extra.tolist()))
    ns_ = M.T.nullspace() if extra is None else None
    return ns_
from sympy.matrices.normalforms import hermite_normal_form
def sat_basis(vectors):
    V = sympy.Matrix.hstack(*vectors).T
    den = sympy.ilcm(*[x.q for x in V]) if any(x.q != 1 for x in V) else 1
    V = V * den
    # saturation: lattice = (Q-span) cap Z^24 ; via HNF of the kernel complement
    from sympy import Matrix
    K = V.T.nullspace()                       # vectors orthogonal (standard dot) to the span
    if not K:
        return sympy.eye(24)
    Kint = sympy.Matrix.hstack(*K).T
    Kint = Kint * sympy.ilcm(*[x.q for x in Kint])
    N = Kint.T.nullspace()                    # rational basis of span again
    # integer kernel of Kint: use Smith-normal-form-free approach via HNF of (Kint^T | I)
    A = Kint.T.row_join(sympy.eye(24))
    H = hermite_normal_form(A.T).T
    return None
def int_kernel(Mt):
    """Z-basis of {x in Z^24 : x Mt = 0} for an integer 24 x m matrix Mt (rows of the identity carried along)."""
    rows = [list(Mt.row(i)) + [int(i == k) for k in range(24)] for i in range(24)]
    m = Mt.cols
    # integer row reduction (Hermite) on the first m columns
    import math
    r = 0
    for col in range(m):
        piv = None
        while True:
            nz = [i for i in range(r, 24) if rows[i][col] != 0]
            if not nz: break
            i0 = min(nz, key=lambda i: abs(rows[i][col]))
            rows[r], rows[i0] = rows[i0], rows[r]
            done = True
            for i in range(r + 1, 24):
                if rows[i][col]:
                    q = rows[i][col] // rows[r][col]
                    rows[i] = [a - q * b for a, b in zip(rows[i], rows[r])]
                    if rows[i][col]: done = False
            if done:
                piv = r; break
        if piv is not None:
            r += 1
    return [row[m:] for row in rows if not any(row[:m])]
for ci, o in enumerate(classes):
    c = next(iter(o.values()))
    K = int_kernel(sympy.Matrix((c - I24).tolist()))
    Km = sympy.Matrix(K)
    Gm = Km * GOs * Km.T
    # parts in Lambda_+ (g-fixed) and Lambda_- (coinvariant)
    Kp = int_kernel(sympy.Matrix(np.hstack([c - I24, Mg - I24]).tolist()))
    print(f"class {ci} ({len(o)} twists): fixed lattice rank {len(K)}, det {Gm.det()}, rank of the part also fixed by g: {len(Kp)}")
    np.save(f"fixgram{ci}.npy", np.array(Gm.tolist(), dtype=np.int64))

# ---- the two classes on the part fixed by g
import pickle, itertools
D = pickle.load(open("twist_data.pkl", "rb"))
Mg, Md, Ms, Ls, Lsb, GO, MP = D["Mg"], D["Md"], D["Ms"], D["Ls"], D["Lsb"], np.array(D["GO"], dtype=object), D["MP"]
I24 = np.eye(24, dtype=np.int64)
def mpow(M, k):
    R = I24
    for _ in range(k): R = R @ M
    return R
F21 = [mpow(Mg, a) @ mpow(Md, b) for a in range(7) for b in range(3)]
tw = [(i, j, Ms @ MP[i] @ F21[j]) for i, j in D["twists"]]
key = lambda M: M.tobytes()
cls = {}
for ci, ks in enumerate(D["classes"]):
    for k in ks: cls[k] = ci
def int_kernel(Mt):
    Mt = [list(map(int, r)) for r in Mt]
    m = len(Mt[0])
    rows = [Mt[i] + [int(i == k) for k in range(24)] for i in range(24)]
    r = 0
    for col in range(m):
        while True:
            nz = [i for i in range(r, 24) if rows[i][col] != 0]
            if not nz: break
            i0 = min(nz, key=lambda i: abs(rows[i][col]))
            rows[r], rows[i0] = rows[i0], rows[r]
            for i in range(r + 1, 24):
                if rows[i][col]:
                    q = rows[i][col] // rows[r][col]
                    rows[i] = [a - q * b for a, b in zip(rows[i], rows[r])]
            if all(rows[i][col] == 0 for i in range(r + 1, 24)):
                r += 1; break
    return [row[m:] for row in rows if not any(row[:m])]
GOs = sympy.Matrix(GO.tolist())
# twist commuting also with R_s-antilinearity: all are twists of no. 8 too?
Rs = None
print("Barnes-side classes:")
res = {}
for i, j, c in tw:
    ci = cls[key(c)]
    if (ci, ) in res: continue
    K = int_kernel(np.hstack([c - I24, Mg - I24]))
    Km = sympy.Matrix(K)
    Gm = Km * GOs * Km.T
    # LLL-free invariants: det, and number of vectors of norm 4 and 6 by brute force on small coefficients
    G3 = np.array(Gm.tolist(), dtype=np.int64)
    cnt = {}
    for v in itertools.product(range(-4, 5), repeat=3):
        if any(v):
            vv = np.array(v); n = int(vv @ G3 @ vv)
            if n <= 12: cnt[n] = cnt.get(n, 0) + 1
    res[(ci,)] = (Gm.det(), dict(sorted(cnt.items())), Gm.tolist())
    print(f"  class {ci}: the part fixed by g and the twist: rank {len(K)}, det {Gm.det()}, vectors by norm {dict(sorted(cnt.items()))}")
    print("     Gram:", Gm.tolist())
sig_cls = cls[key(Ms)]
print("sigma's class:", sig_cls)
