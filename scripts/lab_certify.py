#!/usr/bin/env python3
"""lab_certify.py -- certificates for the Lab observations logged in 37.8 (Master 12, Supplement 39).

39.6  Slot-wise operators. Each slot takes left or right multiplication by one of the 128 elements
      t = (-1 +- i_0 +- ... +- i_6)/2, so there are 256^3 operators. Exactly 1026 preserve Lambda_O: 2 use right
      multiplication in every slot (t = s, s-bar), and 1024 use left multiplication in every slot. This puts
      the count of Computation 28.4 in CI. Exactly 2 preserve Lambda': R_s and R_{s-bar}.
39.7  The same t in all three slots. Left multiplication preserves Lambda_O for exactly 16 values of t: those whose
      minus-sign pattern is a word of the [7,4] Hamming code (0, the 7 Fano lines, their 7 complements, all seven).
      Right multiplication preserves it only for t = s, s-bar.
39.8  Norm-6 vectors of the Barnes product, class by class (4095 non-zero classes of Lambda_O / Lambda_O A):
      R_s gives 2625 x 384 (1470 classes contribute 0); L_s gives 7 x 3072 + 196 x 768 + 1960 x 192 + 1344 x 48
      (588 contribute 0).
39.9  The code map of 27.3 at length 4. The 67 binary codes fall into 16 classes under coordinate permutations.
      Exactly 8 codes (3 classes) give lattices without roots, each with 146880 vectors of norm 4. Theta series by a
      character sum over L/Ls x L/L s-bar, from the shells of L up to |x|^2 = 8.
39.10 The hand-proved root criterion for the code map (any length) picks out exactly those 3 classes.

Exact integer arithmetic, standard library only, under a minute. Exit 0 iff every check passes.
"""
import functools
import itertools
import math
import random
import sys
from fractions import Fraction as F

ok = True


def check(label, got, want=True):
    global ok
    good = got == want
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] {label}: {got}")


# ---------------- octonions on doubled integer vectors ----------------
MS, MK = {}, {}
for i in range(8):
    MS[(0, i)], MK[(0, i)] = 1, i
    MS[(i, 0)], MK[(i, 0)] = 1, i
for i in range(1, 8):
    MS[(i, i)], MK[(i, i)] = -1, 0
for t in range(7):
    a, b, c = [1 + (t + k) % 7 for k in (0, 1, 3)]
    for x, y, z in [(a, b, c), (b, c, a), (c, a, b)]:
        MS[(x, y)], MK[(x, y)] = 1, z
        MS[(y, x)], MK[(y, x)] = -1, z


def mulI(u, v):
    r = [0] * 8
    for i in range(8):
        if u[i]:
            for j in range(8):
                if v[j]:
                    r[MK[(i, j)]] += MS[(i, j)] * u[i] * v[j]
    return r


tmask = lambda m: [-1] + [(-1 if (m >> a) & 1 else 1) for a in range(7)]       # 2t, minus signs on the bits of m
B_O = [[-4,4,-4,-4,-4,-12,-4,4,-4,4,-4,-4,-4,-12,-4,4,0,0,0,0,0,0,0,0],[0,-8,8,0,0,8,0,-8,0,0,0,0,-8,8,0,0,0,0,0,0,8,-8,0,0],[12,-4,-4,-4,4,4,4,-4,4,-4,4,4,4,4,4,4,0,0,0,0,0,8,0,-8],[0,8,0,0,-8,0,-8,8,0,0,0,0,0,-8,0,8,0,0,0,0,0,8,0,-8],[-12,-4,4,4,-4,4,-4,4,4,4,-4,-4,-4,-4,-4,4,0,0,-8,0,8,0,0,0],[8,8,-8,-8,8,-8,8,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[-12,-4,4,4,4,-4,4,-4,-4,4,-4,-4,-4,-12,-4,4,0,0,0,0,0,0,0,0],[8,0,0,8,0,8,0,-8,8,0,0,0,8,0,0,0,0,0,-8,0,0,8,0,0],[-8,-8,8,8,8,8,-8,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[4,-4,4,4,-4,-12,-4,4,4,4,-4,-4,-4,-4,-4,4,0,0,-8,0,8,0,0,0],[0,0,0,0,-8,-8,8,8,-8,0,0,0,0,-8,0,0,0,0,8,0,-8,0,0,0],[-4,4,-4,12,-4,4,-4,4,4,-4,4,4,4,12,4,-4,0,0,0,0,0,0,0,0],[4,4,-4,-4,4,-4,-4,-4,-8,0,0,0,8,-8,0,-8,-4,-4,4,4,-4,4,4,4],[-4,-4,4,4,4,12,-4,-4,-4,-4,-4,4,4,4,4,4,0,0,0,0,8,0,0,-8],[0,0,-8,0,0,-8,8,8,0,0,0,0,0,0,0,0,0,0,-8,0,0,8,8,-8],[0,-8,0,0,8,8,0,-8,4,4,4,4,-4,4,4,4,-4,4,4,4,4,4,-4,-4],[0,0,8,8,0,8,0,8,0,8,0,0,0,0,0,-8,0,0,-8,0,8,0,0,0],[0,8,0,0,0,-8,-8,8,0,0,0,0,-8,0,0,8,0,-8,8,0,0,0,0,0],[-4,4,-4,4,4,4,4,-4,8,0,0,0,8,8,0,-8,4,-4,4,-4,-4,-4,-4,4],[-4,12,-4,4,-4,4,-4,4,-4,-4,-4,-4,4,-4,-4,-4,0,0,-8,0,0,8,0,0],[-4,4,-4,-4,-4,-4,-12,4,0,0,0,0,0,-8,8,0,-4,-4,4,4,-4,4,4,4],[4,-4,-4,4,12,-4,4,-4,0,0,8,0,8,0,0,0,4,4,4,-4,-4,4,4,-4],[0,0,-8,-8,0,-8,8,0,-4,-4,-4,4,4,-4,4,-4,4,-4,4,4,-4,4,4,-4],[-4,12,-4,-4,-4,-4,-4,4,4,4,-4,4,4,-4,-4,4,0,0,-8,-8,0,0,0,0]]
B_P = [[0,0,0,0,0,0,0,0,0,-8,0,0,-8,8,8,0,0,8,0,0,-8,8,-8,0],[0,0,0,0,0,0,0,0,-8,-8,-8,-8,-8,8,8,8,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,4,4,4,12,4,-4,-4,4,-4,-4,-4,4,-4,-12,4,-4],[0,-2,0,6,-4,0,-2,2,5,-1,1,3,-1,9,5,-7,5,1,1,-3,3,9,-9,7],[0,0,0,0,0,0,0,0,0,8,0,0,8,-8,-8,0,-8,0,-8,8,0,0,0,-8],[-1,3,7,3,-3,3,1,-3,0,6,-8,2,0,-4,-2,6,1,-5,-7,7,3,-7,5,-7],[1,-5,1,3,-1,-3,-3,-3,1,5,-3,-3,3,-7,-5,-1,-8,2,4,2,12,4,6,-6],[-1,5,7,5,1,3,3,3,7,3,3,3,5,-1,-3,-7,0,-10,4,-2,-4,-4,-6,6],[0,2,0,-6,4,8,2,6,7,-3,11,1,-3,3,-1,-5,-1,-5,3,-1,-7,3,-3,5],[0,-2,0,-2,-4,0,-2,-6,13,-1,1,3,-1,1,-3,1,-3,9,-7,5,3,9,-1,-1],[0,0,0,0,0,8,0,8,-4,-4,-4,-4,4,4,4,-4,4,-4,4,4,4,4,-12,4],[1,-3,1,5,3,-3,-1,3,-4,-10,-4,2,4,0,6,-2,-5,1,3,-3,1,11,-9,3],[1,3,1,-5,-1,5,5,-3,1,-11,5,5,-5,1,3,7,8,2,-4,2,-4,4,-2,-6],[-1,1,-1,-7,1,3,-1,-1,5,5,1,-3,-1,-3,3,-9,6,4,-6,4,-10,2,-4,-8],[-1,3,-1,-5,-3,3,1,-3,-4,-6,-4,6,-4,0,10,-6,5,7,-3,3,-9,-3,1,-3],[-1,1,-1,1,1,-5,-1,-1,-3,-11,-7,-3,-1,5,3,-1,-10,-4,2,4,6,2,-4,-8],[-1,7,7,-1,5,3,5,1,10,4,2,0,-2,6,0,-8,3,5,3,1,1,3,-5,7],[-3,5,-3,-3,-1,1,-1,3,2,0,2,4,6,-2,-4,4,-3,-13,5,-1,7,-3,-3,9],[1,1,-7,1,-5,-3,3,-1,2,8,2,4,6,-2,-4,-4,1,-1,1,11,11,1,1,-3],[0,0,0,8,0,0,8,0,4,4,-4,4,4,4,-4,-4,4,-4,-4,4,-4,-4,-12,-4],[2,-6,10,2,-2,-6,-2,-2,-4,0,-4,0,-4,-4,0,8,2,-2,2,-2,-2,-6,10,-6],[-3,-7,-3,1,-1,-7,-5,7,4,6,4,2,4,-8,-2,-2,-1,-3,7,1,-3,-9,3,-1],[1,3,1,3,-1,5,5,5,1,5,-3,-3,11,-7,-5,-9,0,2,4,-6,4,-4,-2,2],[-1,-1,-1,7,-3,-5,-3,1,-10,-8,-2,4,-6,2,4,4,-1,1,-9,5,5,-1,-1,-5]]
n = 24
dot = lambda a, b: sum(map(int.__mul__, a, b))
gram = lambda B: [[dot(u, v) // 128 for v in B] for u in B]


def finv(M):
    m = len(M)
    A = [[F(x) for x in M[i]] + [F(int(i == j)) for j in range(m)] for i in range(m)]
    for c in range(m):
        p = next(r for r in range(c, m) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        pv = A[c][c]
        A[c] = [x / pv for x in A[c]]
        for r in range(m):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [a - f * b for a, b in zip(A[r], A[c])]
    return [row[m:] for row in A]


def prep(B):
    G = gram(B)
    Gi = finv(G)
    assert all(x.denominator == 1 for r in Gi for x in r)
    return G, [[int(x) for x in r] for r in Gi]


def slot_raw(B, Gi, k, side, T):
    """256 x (coordinates of the images of the basis rows) under multiplication in slot k only (other slots -> 0)."""
    out = []
    for i in range(24):
        bk = B[i][8 * k:8 * k + 8]
        P = mulI(bk, T) if side == 'R' else mulI(T, bk)                 # 16 (b t) or 16 (t b)
        S = [dot(P, B[j][8 * k:8 * k + 8]) for j in range(24)]          # 256 <image, b_j>
        out.extend(dot(Gi[l], S) for l in range(24))
    return out


choice = lambda c: ('L' if c & 128 else 'R', c & 127)


def scan(B, Gi):
    mats = [[[x % 256 for x in slot_raw(B, Gi, k, *(lambda sd, m: (sd, tmask(m)))(*choice(c)))] for c in range(256)] for k in range(3)]
    rng = random.Random(20261009)
    R = [[rng.randrange(256) for _ in range(576)] for _ in range(8)]
    hsh = lambda m: tuple(dot(r, m) % 256 for r in R)
    hs = [[hsh(m) for m in row] for row in mats]
    idx = {}
    for c3, h3 in enumerate(hs[2]):
        idx.setdefault(h3, []).append(c3)
    found = []
    for c1 in range(256):
        h1, m1 = hs[0][c1], mats[0][c1]
        for c2 in range(256):
            h2 = hs[1][c2]
            tgt = tuple((-a - b) % 256 for a, b in zip(h1, h2))
            for c3 in idx.get(tgt, ()):
                m2, m3 = mats[1][c2], mats[2][c3]
                if all((x + y + z) % 256 == 0 for x, y, z in zip(m1, m2, m3)):
                    found.append((c1, c2, c3))
    return found, mats


GO, GiO = prep(B_O)
GP, GiP = prep(B_P)
check("Lambda_O and Lambda' bases: Gram even unimodular (inverse integral)", (all(GO[i][i] % 2 == 0 for i in range(24)), all(GP[i][i] % 2 == 0 for i in range(24))), (True, True))
print("39.6 slot-wise operators")
FO, MO = scan(B_O, GiO)
sides = {}
for t3 in FO:
    k_ = ''.join(choice(c)[0] for c in t3)
    sides[k_] = sides.get(k_, 0) + 1
rrr = sorted(tuple(choice(c)[1] for c in t3) for t3 in FO if all(choice(c)[0] == 'R' for c in t3))
check("39.6 Lambda_O: 1026 of 256^3 slot-wise operators preserve it; by sides", (len(FO), sorted(sides.items())), (1026, [('LLL', 1024), ('RRR', 2)]))
check("39.6 Lambda_O: the right-handed ones are R_s and R_{s-bar} (masks 0 and 127 in every slot)", rrr, [(0, 0, 0), (127, 127, 127)])
FP, _ = scan(B_P, GiP)
check("39.6 Lambda': exactly two, R_s and R_{s-bar}", sorted(tuple(choice(c) for c in t3) for t3 in FP), [(('R', 0),) * 3, (('R', 127),) * 3])
print("\n39.7 the same t in every slot")
diag_ok = lambda side: sorted(m for m in range(128) if all(sum(MO[k][(128 if side == 'L' else 0) + m][e] for k in range(3)) % 256 == 0 for e in range(576)))
lines = [sum(1 << a for a in ((t, (t + 1) % 7, (t + 3) % 7))) for t in range(7)]
hamming = sorted({0, 127} | set(lines) | {127 ^ l for l in lines})
check("39.7 diagonal L_t preserves Lambda_O exactly for the 16 Hamming-code sign patterns", diag_ok('L'), hamming)
check("39.7 diagonal R_t preserves Lambda_O only for t = s, s-bar", diag_ok('R'), [0, 127])
codewords = set()
for bits in itertools.product((0, 1), repeat=4):
    w = 0
    for b_, gen in zip(bits, [lines[0], lines[1], lines[2], lines[3]]):
        if b_:
            w ^= gen
    codewords.add(w)
check("39.7 those 16 patterns form a linear code (the [7,4] Hamming code, spanned by four Fano lines) with weights 0, 3, 4, 7",
      (sorted(codewords) == hamming, sorted({bin(w).count('1') for w in hamming})), (True, [0, 3, 4, 7]))

# ======================================================================================================
print("\n39.8 the norm-6 counts class by class")
import math as _m
def short_vectors(G, bound):
    """x != 0 up to sign with x G x^T <= bound (Fincke-Pohst; exact test at the end)."""
    n = len(G)
    Q = [[float(x) for x in r] for r in G]
    for i in range(n):
        for j in range(i + 1, n):
            Q[j][i] = Q[i][j]
            Q[i][j] = Q[i][j] / Q[i][i]
        for k in range(i + 1, n):
            for l in range(k, n):
                Q[k][l] -= Q[k][i] * Q[i][l]
    out, x, eps = [], [0] * n, 1e-6

    def rec(i, rem):
        c = -sum(Q[i][j] * x[j] for j in range(i + 1, n))
        r = _m.sqrt(max(rem, 0.0) / Q[i][i])
        for xi in range(_m.ceil(c - r - eps), _m.floor(c + r + eps) + 1):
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
    Gi = [[int(g) for g in r] for r in G]
    keep = []
    for v in out:
        if sum(v[a] * Gi[a][b] * v[b] for a in range(n) if v[a] for b in range(n) if v[b]) <= bound:
            keep.append(v)
    # half of each +-pair: keep the one whose first nonzero coefficient is positive
    return [v for v in keep if next(c for c in v if c) > 0]




HALF = short_vectors(GO, 4)
check("Lambda_O: 196560 minimal vectors", 2 * len(HALF), 196560)
op_matrix = lambda c: [[sum(MO[k][c][24 * i + l] for k in range(3)) // 256 for l in range(24)] for i in range(24)]
# MO holds the slot matrices mod 256; rebuild the full integer matrices from unreduced slot matrices
def full_op(side, m):
    raw = [0] * 576
    for k in range(3):
        for e, v in enumerate(slot_raw(B_O, GiO, k, side, tmask(m))):
            raw[e] += v
    assert all(v % 256 == 0 for v in raw)
    return [[raw[24 * i + l] // 256 for l in range(24)] for i in range(24)]


def null2(rows):
    R_, piv = [], []
    for v in rows:
        for r, p in zip(R_, piv):
            if (v >> p) & 1:
                v ^= r
        if not v:
            continue
        p = v.bit_length() - 1
        for i in range(len(R_)):
            if (R_[i] >> p) & 1:
                R_[i] ^= v
        R_.append(v)
        piv.append(p)
    out = []
    for f in range(24):
        if f in piv:
            continue
        v = 1 << f
        for r, p in zip(R_, piv):
            if (r >> f) & 1:
                v |= 1 << p
        out.append(v)
    return out


def class_counts(M):
    rows = [sum(1 << j for j in range(24) if M[i][j] % 2) for i in range(24)]
    Mb = [[-(i == j) - M[i][j] for j in range(24)] for i in range(24)]
    rowsb = [sum(1 << j for j in range(24) if Mb[i][j] % 2) for i in range(24)]
    fu, fv = null2(rows), null2(rowsb)
    groups = {}
    for x in HALF:
        m = sum(1 << j for j in range(24) if x[j] % 2)
        u = sum((bin(m & f).count('1') & 1) << k for k, f in enumerate(fu))
        v = sum((bin(m & f).count('1') & 1) << k for k, f in enumerate(fv))
        groups.setdefault(u, []).append(v)
    hist = {}
    total = 0
    for u in range(1, 1 << len(fu)):
        vs = groups.get(u, [])
        cnt = {}
        for v in vs:
            cnt[v] = cnt.get(v, 0) + 1
        t = 8 * sum(cnt.get(a ^ b, 0) for a in vs for b in vs)
        hist[t] = hist.get(t, 0) + 1
        total += t
    return (len(fu), len(fv), 0 in groups, sorted({2 * len(v) for v in groups.values()})), total, sorted(hist.items())


for side, want_total, want_hist in (('R', 1008000, [(0, 1470), (384, 2625)]), ('L', 612864, [(0, 588), (48, 1344), (192, 1960), (768, 196), (3072, 7)])):
    info, total, hist = class_counts(full_op(side, 0))
    check(f"39.8 {side}_s: 12 + 12 functionals, zero class empty, 48 per class; total {want_total}", (info, total), ((12, 12, False, [48]), want_total))
    check(f"39.8 {side}_s: classes by contribution", hist, want_hist)

# ======================================================================================================
print("\n39.9 the code map at length 4")
shells = {2: [], 4: [], 6: [], 8: []}
Y = [0] * 8


def rec(k, ss, sm, vals, minsq, need):
    if k == 8:
        if ss and sm % 4 == need and ss // 4 in shells:
            shells[ss // 4].append(Y[:])
        return
    for v in vals:
        ns = ss + v * v
        if ns + (7 - k) * minsq > 32:
            continue
        Y[k] = v
        rec(k + 1, ns, sm + v, vals, minsq, need)


rec(0, 0, 0, [-4, -2, 0, 2, 4], 0, 0)
rec(0, 0, 0, [-5, -3, -1, 1, 3, 5], 1, 2)
check("shells of L (doubled vectors): 240, 2160, 6720, 17520", [len(shells[k]) for k in (2, 4, 6, 8)], [240, 2160, 6720, 17520])
B2 = [[1, 1, 1, 1, 1, 1, 1, -1], [0, 2, 0, 2, 2, 2, 2, -2], [0, 0, 2, 2, 2, 2, 2, -2], [0, 0, 0, 2, 4, 2, 2, -2],
      [0, 0, 0, 0, 2, -2, 0, 0], [0, 0, 0, 0, 0, 2, -2, 0], [0, 0, 0, 0, 0, 0, 2, -2], [0, 0, 0, 0, 0, 0, 0, 4]]
KL = finv(B2)


def mask2(Yv):                                     # coordinates of the doubled vector Yv in the basis B2 of 2L, mod 2
    c = [sum(Yv[kk] * KL[kk][i] for kk in range(8)) for i in range(8)]
    assert all(x.denominator == 1 for x in c)
    return sum(1 << i for i in range(8) if int(c[i]) % 2)


S2, SB2 = tmask(0), [-1] + [-1] * 7
# x s-bar mod 2L determines x mod Ls, and x s mod 2L determines x mod L s-bar  (s s-bar = 2, s + s-bar = -1)
def half_exact(t):
    """t / 2 for an integer t that must be even (products of doubled matrices or vectors): fail loudly otherwise"""
    if t % 2:
        raise ArithmeticError(f"expected an even integer, got {t}")
    return t // 2


lab = lambda Yv: (mask2([half_exact(x) for x in mulI(Yv, SB2)]), mask2([half_exact(x) for x in mulI(Yv, S2)]))
bins = {0: {(0, 0): 1}}
for k_, vs in shells.items():
    b_ = {}
    for Yv in vs:
        l_ = lab(Yv)
        b_[l_] = b_.get(l_, 0) + 1
    bins[k_] = b_
check("the label (x mod s, x mod s-bar) separates L/2L: 255 non-zero pairs on the shells 2, 4", len(set(bins[2]) | set(bins[4])), 255)
# evenness of every code lattice (39.9, proof in the text): |x|^2/2 mod 2 depends only on x mod 2L, and it is 0 on
# Ls and on L s-bar (x = ys gives |x|^2 = 2|y|^2). Seen on the shells: such labels occur only where 4 divides |x|^2.
par = {}
for k_, b_ in bins.items():
    for l_ in b_:
        par.setdefault(l_, set()).add((k_ // 2) % 2)
check("|x|^2/2 mod 2 is a function of the label, and vanishes when x is 0 mod s or 0 mod s-bar",
      (all(len(p_) == 1 for p_ in par.values()), {p_.pop() for l_, p_ in par.items() if 0 in l_}), (True, {0}))


def coords(vals):                                  # an F_2-basis of the span of the masks, and each mask's coordinates
    span, dim = {0: 0}, 0
    for v in sorted(vals):
        if v not in span:
            span.update({m ^ v: c | (1 << dim) for m, c in list(span.items())})
            dim += 1
    return span, dim


cu, du = coords({l_[0] for b_ in bins.values() for l_ in b_})
cv, dv = coords({l_[1] for b_ in bins.values() for l_ in b_})
check("L/Ls and L/L s-bar each have order 16", (du, dv), (4, 4))
# F[a][b][n]: sum over x in L with |x|^2 = 2n of chi_a(x mod s) chi_b(x mod s-bar), n = 0..4
sgn = lambda m: -1 if bin(m).count('1') % 2 else 1
Fc = [[[sum(sgn(a & cu[u]) * sgn(b & cv[v]) * c for (u, v), c in bins[2 * n].items()) for n in range(5)] for b in range(16)] for a in range(16)]


def codewords4(gens):
    W = {0}
    for g in gens:
        W |= {w ^ g for w in W}
    return sorted(W)


def basis4(W):
    span, B = {0}, []
    for w in W:
        if w not in span:
            B.append(w)
            span |= {x ^ w for x in span}
    return B


subs = set()
for r in range(0, 5):
    for gens in itertools.combinations(range(1, 16), r):
        subs.add(tuple(codewords4(gens)))
perm_img = lambda w, p: sum(1 << p[i] for i in range(4) if (w >> i) & 1)
classes = {}
for W in subs:
    canon = min(tuple(sorted(perm_img(w, p) for w in W)) for p in itertools.permutations(range(4)))
    classes.setdefault(canon, []).append(W)
check("39.9 binary codes of length 4: 67, in 16 permutation classes", (len(subs), len(classes)), (67, 16))
dual = lambda W: [x for x in range(16) if all(bin(x & w).count('1') % 2 == 0 for w in W)]


def theta(W):
    """Vectors of the code lattice {x in L^4 : (x mod s) in W (x) L/Ls, (x mod s-bar) in W-perp (x) L/L s-bar}, rescaled
    by 1/sqrt 2, of norm 0..4. Character sum: the annihilators are W-perp (x) dual(L/Ls) and W (x) dual(L/L s-bar),
    of total order 16^4."""
    H, G = basis4(dual(W)), basis4(W)
    phis = []
    for a_ in itertools.product(range(16), repeat=len(H)):
        phis.append([functools.reduce(lambda acc, j: acc ^ (a_[j] if (H[j] >> i) & 1 else 0), range(len(H)), 0) for i in range(4)])
    psis = []
    for b_ in itertools.product(range(16), repeat=len(G)):
        psis.append([functools.reduce(lambda acc, j: acc ^ (b_[j] if (G[j] >> i) & 1 else 0), range(len(G)), 0) for i in range(4)])
    tot = [0] * 5
    for ph in phis:
        rows = [Fc[ph[i]] for i in range(4)]
        for ps in psis:
            p = rows[0][ps[0]]
            for i in (1, 2, 3):
                q = rows[i][ps[i]]
                p = [sum(p[j] * q[n - j] for j in range(n + 1)) for n in range(5)]
            for n in range(5):
                tot[n] += p[n]
    assert all(t % 16 ** 4 == 0 for t in tot)
    return [t // 16 ** 4 for t in tot]          # index n: |x|^2 = 2n, i.e. norm n after rescaling


rootless, table, norm4, odd = 0, [], set(), []
for canon, members in sorted(classes.items()):
    th = theta(list(canon))
    odd.append((th[0], th[1], th[3]))
    table.append((canon, len(members), th[2]))
    if th[2] == 0:
        rootless += len(members)
        norm4.add(th[4])
check("39.9 all 16 lattices are even (one zero vector, none of norm 1 or 3)", set(odd), {(1, 0, 0)})
check("39.9 root counts by class (number of codes, roots)", sorted((len(c), m, r) for c, m, r in table),
      sorted([(1, 1, 960), (2, 4, 960), (2, 1, 0), (2, 6, 960), (2, 4, 240), (4, 4, 240), (4, 6, 960), (4, 12, 960), (4, 3, 960),
              (4, 6, 0), (4, 4, 240), (8, 6, 960), (8, 4, 960), (8, 4, 240), (8, 1, 0), (16, 1, 960)]))
check("39.9 codes giving rootless lattices: 8 of 67", rootless, 8)
wt = lambda w: bin(w).count('1')
crit = lambda W: not any(wt(w) == 1 for w in W) and not any(wt(w) == 1 for w in dual(W)) and not any(wt(w) == 2 for w in set(W) & set(dual(W)))
check("39.10 root criterion (no weight-1 word in C or C-perp, no weight-2 word in C meet C-perp) picks out exactly the rootless classes",
      sorted(c for c, m, r in table if crit(list(c))) == sorted(c for c, m, r in table if r == 0))
check("39.9 each rootless one has 146880 vectors of norm 4", sorted(norm4), [146880])

print("\nCERTIFIED: Supplement 39 (lab_certify)" if ok else "\nNOT CERTIFIED")
sys.exit(0 if ok else 1)
