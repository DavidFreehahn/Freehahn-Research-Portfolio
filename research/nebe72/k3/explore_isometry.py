#!/usr/bin/env python3
"""explore_isometry.py -- how Theorem 50.2 (Lambda_- = Omega_7(-1)) was found (exploration; numpy and sympy).

1. Read the Gram matrix of Lambda_- from scripts/left_right_split.py (run from the repository root).
2. LLL-reduce it and Garbagnati-Sarti's Omega_7(-1) (gs_omega7.txt, their Prop. 4.6 as printed); count vectors of norm 4 and 6.
3. Backtracking search for an isometry over the norm-4 vectors (about 6 minutes).
4. Write the images of b_1..b_18 as vectors of Lambda_O (images_x8.json), which scripts/k3_order7.py hardcodes and checks.
"""
import pathlib
K = str(pathlib.Path(__file__).resolve().parent) + "/"

# ---- 1. the Gram matrix of Lambda_-
import sys, json, io, contextlib
sys.argv = ["left_right_split.py"]
ns = {"__name__": "__main__", "__file__": "scripts/left_right_split.py"}
src = open("scripts/left_right_split.py").read()
buf = io.StringIO()
try:
    with contextlib.redirect_stdout(buf):
        exec(compile(src, "scripts/left_right_split.py", "exec"), ns)
except SystemExit:
    pass
KM, KP = ns["KM"], ns["KP"]
G = ns["gram_of"](KM)
GP = ns["gram_of"](KP)
json.dump({"Lminus": [[int(x) for x in r] for r in G], "Lplus": [[int(x) for x in r] for r in GP]},
          open(K + "grams.json", "w"))
print(buf.getvalue().splitlines()[-1])

# ---- 2. reduction and counts (both signs counted: halve for the record's counts)
import json, sys, time, itertools
from fractions import Fraction as Fr
import numpy as np

D = json.load(open(K + "grams.json"))
LM = D["Lminus"]
OM = (-np.loadtxt(K + "gs_omega7.txt", dtype=int)).tolist()


def lll_gram(G, delta=Fr(99, 100)):
    """LLL on a Gram matrix; returns (T, G') with G' = T G T^t, T unimodular (rows = new basis in old coordinates)."""
    n = len(G)
    T = [[int(i == j) for j in range(n)] for i in range(n)]
    G = [[Fr(x) for x in r] for r in G]

    def gs():
        mu = [[Fr(0)] * n for _ in range(n)]
        B = [Fr(0)] * n
        for i in range(n):
            for j in range(i):
                mu[i][j] = (G[i][j] - sum(mu[j][k] * mu[i][k] * B[k] for k in range(j))) / B[j]
            B[i] = G[i][i] - sum(mu[i][k] ** 2 * B[k] for k in range(i))
        return mu, B

    def addrow(i, j, c):          # b_i <- b_i - c b_j
        for k in range(n):
            T[i][k] -= c * T[j][k]
        for k in range(n):
            G[i][k] -= c * G[j][k]
        for k in range(n):
            G[k][i] = G[i][k] if k != i else G[k][i]
        G[i][i] = G[i][i] - c * G[j][i] if False else G[i][i]

    def recompute():
        nonlocal G
        Gi = np.array(G0, dtype=object)
        Tm = np.array(T, dtype=object)
        G = [[Fr(int(x)) for x in r] for r in (Tm.dot(Gi).dot(Tm.T)).tolist()]

    G0 = [[int(x) for x in r] for r in G]
    k = 1
    mu, B = gs()
    while k < n:
        for j in range(k - 1, -1, -1):
            q = round(mu[k][j])
            if q:
                for c in range(n):
                    T[k][c] -= q * T[j][c]
                recompute()
                mu, B = gs()
        if B[k] >= (delta - mu[k][k - 1] ** 2) * B[k - 1]:
            k += 1
        else:
            T[k], T[k - 1] = T[k - 1], T[k]
            recompute()
            mu, B = gs()
            k = max(k - 1, 1)
    return T, [[int(x) for x in r] for r in G]


def enum(G, bound):
    """all nonzero x (up to sign) with x G x^t <= bound; returns list of (norm, x)"""
    n = len(G)
    A = np.array(G, dtype=float)
    # Cholesky-type decomposition q(x) = sum_i Q[i][i] (x_i + sum_{j>i} Q[i][j] x_j)^2
    Q = A.copy()
    for i in range(n):
        for j in range(i + 1, n):
            Q[j][i] = Q[i][j]
            Q[i][j] = Q[i][j] / Q[i][i]
        for k in range(i + 1, n):
            for l in range(k, n):
                Q[k][l] -= Q[k][i] * Q[i][l]
    out = []
    x = [0] * n
    Gi = np.array(G, dtype=np.int64)

    def rec(i, rem):
        c = -sum(Q[i][j] * x[j] for j in range(i + 1, n))
        r = (rem / Q[i][i]) ** 0.5 + 1e-9
        for v in range(int(np.ceil(c - r)), int(np.floor(c + r)) + 1):
            x[i] = v
            used = Q[i][i] * (v - c) ** 2
            if i == 0:
                if any(x):
                    xv = np.array(x, dtype=np.int64)
                    nn = int(xv @ Gi @ xv)
                    if 0 < nn <= bound:
                        out.append((nn, tuple(x)))
            else:
                rec(i - 1, rem - used + 1e-9)
        x[i] = 0

    rec(n - 1, bound + 1e-6)
    return out


def disc_form(G):
    import sympy
    M = sympy.Matrix(G)
    Mi = M.inv()
    S, U, V = None, None, None
    # discriminant group: L^#/L; generators are rows of Mi in L-coordinates; compute q on a generating set
    vals = sorted(set((Mi[i, i]) % 2 for i in range(len(G))))
    return M.det(), vals


for name, G in (("Lambda_-", LM), ("Omega_7(-1)", OM)):
    t0 = time.time()
    T, R = lll_gram(G)
    vs = enum(R, 6)
    cnt = {}
    for nn, _ in vs:
        cnt[nn] = cnt.get(nn, 0) + 2
    print(f"{name}: det {disc_form(G)[0]}, LLL diagonal {[R[i][i] for i in range(18)]}, "
          f"vectors by norm (both signs) {dict(sorted(cnt.items()))} ({time.time() - t0:.0f} s)", flush=True)
    json.dump({"R": R, "T": T, "short": [list(v) for nn, v in vs if nn == 4]},
              open(K + f"{name[:3]}_red.json", "w"))

# ---- 3. the isometry search
import json, numpy as np, sys, time
L = json.load(open(K + "Lam_red.json")); O = json.load(open(K + "Ome_red.json"))
RL, RO = np.array(L["R"], dtype=np.int64), np.array(O["R"], dtype=np.int64)
V = np.array(L["short"], dtype=np.int64)
V = np.vstack([V, -V])                     # all norm-4 vectors of Lambda_- (reduced coordinates)
assert all(int(v @ RL @ v) == 4 for v in V[:50]) and len(V) == 10836
P = V @ RL                                   # P[k] = <v_k, . > as a row
n = 18
t0 = time.time()
sys.setrecursionlimit(10000)
img = [None] * n
def rec(i, cand):
    if i == n:
        return True
    for k in cand:
        img[i] = k
        # candidates for the next basis vector: inner products with images 0..i must match RO[i+1][0..i]
        if i + 1 < n:
            ok = np.ones(len(V), dtype=bool)
            for j in range(i + 1):
                ok &= (P[:, :] @ V[img[j]] == RO[i + 1][j])
            nxt = np.nonzero(ok)[0]
            if len(nxt) == 0:
                continue
            if rec(i + 1, nxt):
                return True
        else:
            return True
    return False
found = rec(0, range(len(V)))
print("isometry found:", found, f"({time.time() - t0:.0f} s)")
if found:
    M = V[img]                                # rows: images of Omega's reduced basis, in Lambda_-'s reduced coordinates
    np.save(K + "iso_M.npy", M)
    print("Gram of images equals Omega_7(-1) reduced Gram:", np.array_equal(M @ RL @ M.T, RO), "| det of change of basis:", round(np.linalg.det(M.astype(float))))

# ---- 4. the images in Lambda_O

import io, contextlib, sys, json
import numpy as np
from fractions import Fraction as F
sys.argv = ["left_right_split.py"]
ns = {"__name__": "__main__", "__file__": "scripts/left_right_split.py"}
try:
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(open("scripts/left_right_split.py").read(), "scripts/left_right_split.py", "exec"), ns)
except SystemExit:
    pass
KM, BZ, BASIS = ns["KM"], ns["BZ"], ns["BASIS"]
def wil(row_bz):            # BZ coordinates -> Wilson coordinates (24 Fractions)
    out = []
    for k in range(3):
        sl = [F(0)] * 8
        for a in range(8):
            c = sum(F(row_bz[r]) * F(BZ[r][8 * k + a]) for r in range(24))
            if c:
                sl = [x + c * y for x, y in zip(sl, BASIS[a])]
        out += sl
    return out
KMw = [wil(r) for r in KM]
L = json.load(open(K + "Lam_red.json")); O = json.load(open(K + "Ome_red.json"))
TL = np.array(L["T"], dtype=object); TO = np.array(O["T"], dtype=object)
M = np.load(K + "iso_M.npy").astype(object)
import sympy
TOi = sympy.Matrix(TO.tolist()).inv()
assert all(x.q == 1 for x in TOi)
C = sympy.Matrix(TOi) * sympy.Matrix(M.tolist()) * sympy.Matrix(TL.tolist())        # GS basis -> KM coordinates
W = [[sum(F(int(C[i, j])) * KMw[j][t] for j in range(18)) for t in range(24)] for i in range(18)]
MGS = np.loadtxt(K + "gs_omega7.txt", dtype=int).tolist()
dot = lambda u, v: sum(a * b for a, b in zip(u, v))
ok = all(dot(W[i], W[j]) / 2 == -MGS[i][j] for i in range(18) for j in range(18))
print("Gram of the 18 images = -M_GS:", ok)
den = max(x.denominator for r in W for x in r)
print("largest denominator:", den)
json.dump([[int(x * 8) for x in r] for r in W], open(K + "images_x8.json", "w"))
print(json.dumps([[int(x * 8) for x in r] for r in W]))
