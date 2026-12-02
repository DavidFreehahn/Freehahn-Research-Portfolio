#!/usr/bin/env python3
"""code72_order5.py -- Supplement 32 (Master 12): an automorphism of order 5 of a putative [72,36,16] code.

An automorphism sigma of order 5 must have 14 five-cycles and 2 fixed points (type 5-(14,2); literature). Write
F = codewords fixed by sigma, pi(F) = F read on the 16 orbits, E = codewords with even weight on every cycle and 0 on
the fixed points; E is a Hermitian self-dual [14,7] code over P = (1+x)F2[x]/(x^5-1), a field of 16 elements.

32.1  pi(F) is a doubly-even self-dual [16,8] code in which no weight-4 word contains both fixed points. Of the two
      such codes (e8+e8, d16+) only e8+e8 qualifies, with the two fixed points in different components.
32.2  The sigma-fixed words of each weight, and Burnside: A_w = #fixed (mod 5) for the extremal enumerator, all w.
32.3  Design congruences: every weight class of an extremal code is a 5-design (Assmus-Mattson), so the number of
      weight-w words meeting a sigma-invariant set T (|T| <= 5) in j points is determined. Burnside forces it to agree
      with the fixed count mod 5 (T = a cycle, {p,q}, {p}); likewise mod 3 for an automorphism of order 3 (T = a
      3-cycle; fixed code = Golay (x) (1,1,1)). All hold: this route gives no contradiction.
32.4  Word-level filter on E: a vector of P^14 can lie in E only if it and its 255 translates by F-words have weight
      >= 16 and = 0 mod 4. Every admissible vector has >= 4 nonzero coordinates; the filter keeps 1/2 of all vectors
      of Hamming weight >= 10 (the mod-4 condition, automatic in a self-dual code). So it prunes almost nothing.
32.5  Size: the number of Hermitian self-dual [14,7] codes over F16 is prod_{i=0}^{6} (4^(2i+1) + 1) ~ 4.0e29; the
      group preserving the structure has order at most 2 * 168^2 * 5^14 * 4, so there are at least ~3e14 classes
      before extremality is imposed. A direct search is not feasible on modest hardware without a new idea.

Standard library only, exact. Exit 0 iff every check passes.
"""
import itertools
import math
import sys
from fractions import Fraction as F
from math import comb, prod

ok = True


def check(label, got, want=True):
    global ok
    good = got == want
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] {label}: {got}")


pc = lambda x: bin(x).count("1")
H7 = [0]
for g in (0b1101000, 0b0110100, 0b0011010, 0b0001101):        # cyclic Hamming [7,4,3]
    H7 += [x ^ g for x in H7]
check("Hamming [7,4,3]: 16 words, weights 0,3,4,7", (len(set(H7)), sorted({pc(x) for x in H7})), (16, [0, 3, 4, 7]))

# ---------------- 32.1 ----------------
E8 = [(x << 1) | (pc(x) & 1) for x in H7]                       # extended Hamming = e8; bit 0 is the extension point
w4 = [w for w in E8 if pc(w) == 4]
mult = {}
for w in w4:
    for a, b in itertools.combinations([i for i in range(8) if w >> i & 1], 2):
        mult[(a, b)] = mult.get((a, b), 0) + 1
check("32.1 e8: 14 weight-4 words; every pair of points lies in exactly 3", (len(w4), len(mult), set(mult.values())), (14, 28, {3}))
duads = [(2 * i, 2 * i + 1) for i in range(8)]
d4 = [set(a) | set(b) for a, b in itertools.combinations(duads, 2)]
check("32.1 d16+: every pair of coordinates lies in a weight-4 word (so d16+ is excluded)",
      all(any({a, b} <= w for w in d4) for a, b in itertools.combinations(range(16), 2)))
check("32.1 a weight-4 word of pi(F) through both fixed points would give a weight-12 word (5*2 + 2)", 5 * 2 + 2, 12)

# ---------------- 32.2 ----------------
EXT = {16: 249849, 20: 18106704, 24: 462962955, 28: 4397342400, 32: 16602715899, 36: 25756721120}
for w in list(EXT):
    EXT[72 - w] = EXT[w]
EXT[72] = 1
FIX = []                                                        # (weight, cycle support (14 bits), fixed points (p, q))
for a in H7:
    for b in H7:
        s = [(a >> (6 - i)) & 1 for i in range(7)] + [(b >> (6 - i)) & 1 for i in range(7)]
        fp = (pc(a) & 1, pc(b) & 1)
        w = 5 * sum(s) + sum(fp)
        if w:
            FIX.append((w, s, fp))
fixw = {}
for w, _, _ in FIX:
    fixw[w] = fixw.get(w, 0) + 1
check("32.2 all sigma-fixed words have weight >= 16 and = 0 mod 4", all(w >= 16 and w % 4 == 0 for w, _, _ in FIX))
check("32.2 fixed words by weight", {w: fixw.get(w, 0) for w in (16, 20, 24, 28, 32, 36)}, {16: 14, 20: 14, 24: 0, 28: 0, 32: 49, 36: 100})
check("32.2 Burnside: A_w = #fixed (mod 5) for every weight", all((EXT[w] - fixw.get(w, 0)) % 5 == 0 for w in EXT))

# ---------------- 32.3 ----------------
def N(w, s, j):
    return F(EXT[w] * comb(w, j) * comb(72 - w, s - j), comb(72, s))


def congr(p, s, fixed_fn):
    return all(N(w, s, j).denominator == 1 and (N(w, s, j) - fixed_fn(w, j)) % p == 0 for w in EXT for j in range(s + 1))


check("32.3 order 5, T = a 5-cycle", congr(5, 5, lambda w, j: sum(1 for ww, s, fp in FIX if ww == w and 5 * s[0] == j)))
check("32.3 order 5, T = {p, q}", congr(5, 2, lambda w, j: sum(1 for ww, s, fp in FIX if ww == w and sum(fp) == j)))
check("32.3 order 5, T = {p}", congr(5, 1, lambda w, j: sum(1 for ww, s, fp in FIX if ww == w and fp[0] == j)))
G24 = {8: 759, 12: 2576, 16: 759, 24: 1}


def gol(w, j):
    if w % 3 or (w // 3) not in G24:
        return 0
    u = w // 3
    through = G24[u] * u // 24
    return through if j == 3 else (G24[u] - through if j == 0 else 0)


check("32.3 order 3, T = a 3-cycle (fixed code Golay (x) (1,1,1))", congr(3, 3, gol))

# ---------------- 32.4 ----------------
# Weight profile of e in P^14: w_i in {0,2,4} (P has 10 nonzero elements of weight 2 and 5 of weight 4).
# Translate by f in F with cycle support (a | b) in H7 x H7: cycle i in the support contributes 5 - w_i.
def half_values(prof7):
    """v(a) = sum_{i in a} (5 - 2 w_i) + parity(a) for every a in H7 (parity bit = the fixed point of that half)."""
    return [sum(5 - 2 * prof7[i] for i in range(7) if (a >> (6 - i)) & 1) + (pc(a) & 1) for a in H7]


HALF = []
for prof7 in itertools.product((0, 2, 4), repeat=7):
    v = half_values(prof7)
    HALF.append((sum(prof7), sum(1 for x in prof7 if x), prod(10 if x == 2 else 5 if x == 4 else 1 for x in prof7),
                 min(v[1:]), all(x % 4 == 0 for x in v)))
by_h = {}
for W1, h1, m1, mn1, md1 in HALF:
    for W2, h2, m2, mn2, md2 in HALF:
        h = h1 + h2
        if not h:
            continue
        W = W1 + W2
        tot = by_h.setdefault(h, [0, 0])
        tot[0] += m1 * m2
        if W % 4 == 0 and md1 and md2 and W >= 16 and W + min(mn1 + min(0, mn2), min(0, mn1) + mn2) >= 16:
            tot[1] += m1 * m2
check("32.4 all 16^14 - 1 nonzero vectors accounted for", sum(t[0] for t in by_h.values()), 16 ** 14 - 1)
check("32.4 no admissible vector has fewer than 4 nonzero coordinates", [by_h[h][1] for h in (1, 2, 3)], [0, 0, 0])
check("32.4 admissible share at Hamming weight 4 (exact)", F(by_h[4][1], by_h[4][0]), F(7, 1287))
print("       admissible share by Hamming weight:", ", ".join(f"{h}: {float(F(by_h[h][1], by_h[h][0])):.4f}" for h in range(4, 15)))
check("32.4 share is 1/2 to within 1e-3 from Hamming weight 9 on", all(abs(F(by_h[h][1], by_h[h][0]) - F(1, 2)) < F(1, 1000) for h in range(9, 15)))

# ---------------- 32.5 ----------------
total = prod(4 ** (2 * i + 1) + 1 for i in range(7))
group = 2 * 168 ** 2 * 5 ** 14 * 4
check("32.5 Hermitian self-dual [14,7] codes over F16 (mass formula), and classes >= total/|group|",
      (total, total // group), (402749632331680654432389453125, 292244631170380))
print(f"       total = {total:.3e}; |group| <= {group:.3e}; classes >= {total / group:.2e}")

# ---------------- 32.7 the split Jacobi test on T = (a 5-cycle) + {p} + {q} ----------------
# Unknowns per weight w (6 <= w <= 66): u1 = #words containing Omega+p, u2 = Omega+q, u3 = (Omega minus a point)+p+q
# (equal for the 5 choices, by sigma), u4 = #words containing all of T. Smaller containments are 5-design numbers.
# Impose MacWilliams self-duality on the enumerator split by (Omega, p, q, rest); then integrality, nonnegativity,
# and Burnside mod 5 for every sigma-invariant count.
WTS = sorted(EXT) if 0 in EXT else [0] + sorted(EXT)
EXT0 = dict(EXT); EXT0[0] = 1
UW = [w for w in WTS if 6 <= w <= 66]
uidx = {(w, t): i for i, (w, t) in enumerate((w, t) for w in UW for t in range(4))}
NV = len(uidx) + 1
TT = list(range(7))                                   # 0..4 = Omega, 5 = p, 6 = q
SUBS = [frozenset(c) for r in range(8) for c in itertools.combinations(TT, r)]


def lam(w, k):
    v = F(EXT0[w] * comb(w, k), comb(72, k))
    assert v.denominator == 1
    return v


def mvec(w, A):
    vec = [F(0)] * NV
    if w == 0:
        vec[-1] = F(int(not A))
        return vec
    if w == 72 or len(A) <= 5:
        vec[-1] = F(1) if w == 72 else lam(w, len(A))
        return vec
    om = A & set(range(5))
    t = 3 if len(A) == 7 else 0 if (len(om) == 5 and 5 in A) else 1 if len(om) == 5 else 2
    vec[uidx[(w, t)]] = F(1)
    return vec


addv = lambda u, v, c=1: [a + c * b for a, b in zip(u, v)]
Mtab = {(w, A): mvec(w, A) for w in WTS for A in SUBS}
COEF = {}
for w in WTS:
    for B in SUBS:
        e = [F(0)] * NV
        for A in SUBS:
            if B <= A:
                e = addv(e, Mtab[(w, A)], (-1) ** (len(A) - len(B)))
        j, ep, eq = len(B & set(range(5))), int(5 in B), int(6 in B)
        k = w - j - ep - eq
        if 0 <= k <= 65:
            COEF[(j, ep, eq, k)] = addv(COEF.get((j, ep, eq, k), [F(0)] * NV), e)
        else:
            assert not any(e)


def kraw(m, i, n):
    return sum((-1) ** t * comb(i, t) * comb(n - i, m - t) for t in range(m + 1))


KEYS = [(j, ep, eq, k) for j in range(6) for ep in (0, 1) for eq in (0, 1) for k in range(66)]
ZV = [F(0)] * NV
CUR = {kk: COEF.get(kk, ZV) for kk in KEYS}
for axis, size, n in ((3, 66, 65), (0, 6, 5), (1, 2, 1), (2, 2, 1)):
    Kt = [[kraw(a, b, n) for b in range(size)] for a in range(size)]
    NEW = {}
    for kk in KEYS:
        acc = [F(0)] * NV
        for i in range(size):
            src = list(kk); src[axis] = i
            c = Kt[kk[axis]][i]
            if c and any(CUR[tuple(src)]):
                acc = addv(acc, CUR[tuple(src)], c)
        NEW[kk] = acc
    CUR = NEW
ROWS = [addv([x / 2 ** 36 for x in CUR[kk]], COEF.get(kk, ZV), -1) for kk in KEYS]
ROWS = [r[:-1] + [-r[-1]] for r in ROWS if any(r)]
piv, rk = [], 0
for c in range(NV - 1):
    pr = next((i for i in range(rk, len(ROWS)) if ROWS[i][c] != 0), None)
    if pr is None:
        continue
    ROWS[rk], ROWS[pr] = ROWS[pr], ROWS[rk]
    pv = ROWS[rk][c]
    ROWS[rk] = [x / pv for x in ROWS[rk]]
    for i in range(len(ROWS)):
        if i != rk and ROWS[i][c] != 0:
            fct = ROWS[i][c]
            ROWS[i] = [a - fct * b for a, b in zip(ROWS[i], ROWS[rk])]
    piv.append(c)
    rk += 1
consistent = not any(not any(r[:-1]) and r[-1] != 0 for r in ROWS[rk:])
freec = [c for c in range(NV - 1) if c not in piv]
inv = {v: k for k, v in uidx.items()}
check("32.7 MacWilliams on the split enumerator: consistent, rank 41, free = u2, u3, u4 at weight 56",
      (consistent, rk, [inv[c] for c in freec]), (True, 41, [(56, 1), (56, 2), (56, 3)]))
EXPR = {c: [ROWS[i][-1]] + [-ROWS[i][f] for f in freec] for i, c in enumerate(piv)}
for i, f in enumerate(freec):
    EXPR[f] = [F(0)] * 4
    EXPR[f][1 + i] = F(1)


def aff(vec):
    out = [vec[-1], F(0), F(0), F(0)]
    for c in range(NV - 1):
        if vec[c]:
            out = addv(out, EXPR[c], vec[c])
    return out


FIXP = {(0, 0, 0, 0): 1}                              # the zero word is fixed too
for w, sup, fp in FIX:
    key = (w, 5 * sup[0], fp[0], fp[1])
    FIXP[key] = FIXP.get(key, 0) + 1
INTS, NONNEG = [], []
for (j, ep, eq, k), vec in COEF.items():
    a = aff(vec)
    INTS.append(a)
    NONNEG.append(a)
    fx = FIXP.get((k + j + ep + eq, j, ep, eq), 0)
    INTS.append([(a[0] - fx) / 5] + [x / 5 for x in a[1:]])
for (w, t), c in uidx.items():
    INTS.append(EXPR[c])
    NONNEG.append(EXPR[c])
    if t != 2:                                          # Omega+p, Omega+q, T are sigma-invariant sets
        fx = sum(1 for ww, sup, fp in FIX if ww == w and sup[0] and (fp[0] if t == 0 else fp[1] if t == 1 else fp[0] and fp[1]))
        INTS.append([(EXPR[c][0] - fx) / 5] + [x / 5 for x in EXPR[c][1:]])
check("32.7 all congruence denominators divide 25", all(25 % x.denominator == 0 for a in INTS for x in a))
RES = [r for r in itertools.product(range(25), repeat=3) if all((a[0] + a[1] * r[0] + a[2] * r[1] + a[3] * r[2]).denominator == 1 for a in INTS)]
SC = [[int(25 * x) for x in a] for a in NONNEG]
RESS = set(RES)
# Bounding box, rigorously: the nonnegativity constraints that involve a single free value bound it on each side.
lo, hi = [None] * 3, [None] * 3
for a in NONNEG:
    nz = [i for i in range(3) if a[1 + i] != 0]
    if len(nz) == 1:
        i = nz[0]
        bnd = -a[0] / a[1 + i]
        if a[1 + i] > 0:
            lo[i] = bnd if lo[i] is None else max(lo[i], bnd)
        else:
            hi[i] = bnd if hi[i] is None else min(hi[i], bnd)
lo = [math.ceil(x) for x in lo]
hi = [math.floor(x) for x in hi]
check("32.7 the free values lie in a finite box (single-variable constraints)", (lo, hi), ([51909, 51909, 39325], [52371, 52371, 39675]))
SC.sort(key=lambda a: -abs(a[1]) - abs(a[2]) - abs(a[3]))          # most selective first
SURV = []
for r in RES:
    for f0 in range(lo[0] + (r[0] - lo[0]) % 25, hi[0] + 1, 25):
        for f1 in range(lo[1] + (r[1] - lo[1]) % 25, hi[1] + 1, 25):
            for f2 in range(lo[2] + (r[2] - lo[2]) % 25, hi[2] + 1, 25):
                if all(a[0] + a[1] * f0 + a[2] * f1 + a[3] * f2 >= 0 for a in SC):
                    SURV.append((f0, f1, f2))
check("32.7 residue classes mod 25 allowed, and integer solutions surviving everything", (len(RES), len(SURV)), (125, 815))
print("\nCERTIFIED: Supplement 32 (order 5: structure, congruences, search size)" if ok else "\nNOT CERTIFIED")
sys.exit(0 if ok else 1)
