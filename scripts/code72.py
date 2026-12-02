#!/usr/bin/env python3
"""code72.py -- Supplement 31 (Master 12): the [72,36,16] question, the quadratic residue family, and the lattice side.

31.1  For p = 7, 23, 31, 47, 71 (all p = 7 mod 8) the extended binary quadratic residue code of length n = p+1 is
      doubly even and self-dual. Its minimum distance is exactly 4, 8, 8, 12, 12, against the Type II bound
      4*floor(n/24) + 4 = 4, 8, 8, 12, 16. So the family is extremal at 8, 24, 32, 48 and falls short at 72.
31.2  Gleason: a doubly-even self-dual code of length 72 has weight enumerator fixed by A4, A8, A12. With A4 = A8 = 0
      the family is one line in A12. A12 = 0 (the putative [72,36,16] code) forces A16 = 249849; for the QR code
      of length 72 the exact count is A12 = 2982, and then A16 = 214065, A20 = 18303516.
31.3  Construction A never gives an extremal lattice: (1/sqrt2)(C + 2Z^n) always contains the norm-2 vectors
      (1/sqrt2)(2 e_i). So Nebe's extremal lattice (and its octonionic construction, Supplement 29) is not the image
      of a code under Construction A, and neither existence question settles the other through it.

Minimum distances are proved, not sampled: a self-dual code of length 2k has two disjoint information sets (the
complement of an information set of C is one for C-perp = C), and a word of weight w has weight <= floor(w/2) on one
of them. Standard library only. Exit 0 iff every check passes.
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


pc = lambda x: bin(x).count("1")


def rank_basis(rows):
    """Row-reduce GF(2) row vectors (ints); return a basis."""
    basis = []
    for r in rows:
        for b in basis:
            r = min(r, r ^ b)
        if r:
            basis.append(r)
    return basis


def systematic(basis, n, cols):
    """Rows g_j (one per column in cols) with g_j restricted to cols = unit vector e_j; None if cols is not an info set."""
    rows = list(basis)
    out = []
    for c in cols:
        bit = 1 << (n - 1 - c)
        piv = next((r for r in rows if r & bit), None)
        if piv is None:
            return None
        rows.remove(piv)
        rows = [r ^ piv if r & bit else r for r in rows]
        out = [r ^ piv if r & bit else r for r in out]
        out.append(piv)
    return out


def qr_code(p):
    """Extended binary QR code of length p+1 (p = 7 mod 8), found among spans of cyclic shifts; returns a basis."""
    Q = {(i * i) % p for i in range(1, p)}
    N = set(range(1, p)) - Q
    k = (p + 1) // 2
    for S, add1 in ((Q, False), (N, False), (Q, True), (N, True)):
        v = [int(i in S) ^ int(add1 and i == 0) for i in range(p)]
        shifts = []
        for t in range(p):
            w = v[-t:] + v[:-t] if t else v[:]
            w = w + [sum(w) % 2]                         # extend by overall parity
            shifts.append(int("".join(map(str, w)), 2))
        B = rank_basis(shifts)
        if len(B) == k:
            return B
    raise RuntimeError("no QR code found")


def self_dual_doubly_even(B, n):
    return (len(B) * 2 == n and all(pc(a & b) % 2 == 0 for a in B for b in B) and all(pc(b) % 4 == 0 for b in B))


def low_weight_words(B, n, tmax):
    """All codewords whose restriction to I or to its complement has weight <= tmax (two disjoint info sets)."""
    k = len(B)
    # find an information set greedily
    rows = list(B)
    piv_cols = []
    for c in range(n):
        bit = 1 << (n - 1 - c)
        piv = next((r for r in rows if r & bit), None)
        if piv is None:
            continue
        rows.remove(piv)
        rows = [r ^ piv if r & bit else r for r in rows]
        piv_cols.append(c)
    I = piv_cols
    J = [c for c in range(n) if c not in I]
    words = set()
    for cols in (I, J):
        G = systematic(B, n, cols)
        assert G is not None, "complement of an information set must be one (self-dual)"
        for t in range(1, tmax + 1):
            for comb in itertools.combinations(G, t):
                x = 0
                for g in comb:
                    x ^= g
                words.add(x)
    return words


def min_distance(B, n, d_claim):
    """Prove min weight = d_claim: no nonzero word of weight < d_claim, and one of weight d_claim."""
    tmax = (d_claim - 1) // 2
    W = low_weight_words(B, n, max(tmax, d_claim // 2))
    low = [w for w in W if 0 < pc(w) < d_claim]
    hit = any(pc(w) == d_claim for w in W)
    return not low and hit


# ---------------- 31.1 the QR family ----------------
FAMILY = {7: 4, 23: 8, 31: 8, 47: 12, 71: 12}
CODES = {}
for p, d in FAMILY.items():
    n = p + 1
    B = qr_code(p)
    CODES[p] = B
    bound = 4 * (n // 24) + 4
    check(f"31.1 QR code, length {n}: doubly even, self-dual, d = {d} (bound {bound}){' extremal' if d == bound else ' short of the bound'}",
          (self_dual_doubly_even(B, n), min_distance(B, n, d)), (True, True))

# ---------------- 31.2 Gleason ----------------
def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] += x * y
    return out


def poly_pow(a, e):
    r = [1]
    for _ in range(e):
        r = poly_mul(r, a)
    return r


# polynomials in y (x = 1), degree = weight
phi8 = [0] * 9
phi8[0], phi8[4], phi8[8] = 1, 14, 1                      # x^8 + 14 x^4 y^4 + y^8
xi24 = poly_mul([0, 0, 0, 0, 1], poly_pow([1, 0, 0, 0, -1], 4))  # x^4 y^4 (x^4 - y^4)^4
pad = lambda a, L: a + [0] * (L - len(a))
BASIS72 = [pad(poly_mul(poly_pow(phi8, 9 - 3 * j), poly_pow(xi24, j)), 73) for j in range(4)]


def enumerator72(A12):
    """Weight enumerator of a doubly-even self-dual [72,36] code with A4 = A8 = 0 and the given A12."""
    # solve c0..c3 with W[0]=1, W[4]=0, W[8]=0, W[12]=A12 (exact)
    M = [[F(BASIS72[j][w]) for j in range(4)] for w in (0, 4, 8, 12)]
    rhs = [F(1), F(0), F(0), F(A12)]
    A = [M[i] + [rhs[i]] for i in range(4)]
    for i in range(4):
        piv = next(r for r in range(i, 4) if A[r][i] != 0)
        A[i], A[piv] = A[piv], A[i]
        A[i] = [v / A[i][i] for v in A[i]]
        for r in range(4):
            if r != i and A[r][i] != 0:
                A[r] = [a - A[r][i] * b for a, b in zip(A[r], A[i])]
    c = [A[i][4] for i in range(4)]
    return [sum(c[j] * BASIS72[j][w] for j in range(4)) for w in range(73)]


EXT = enumerator72(0)
check("31.2 Gleason, A12 = 0: integral, nonnegative, total 2^36", (all(v.denominator == 1 and v >= 0 for v in EXT), sum(EXT)), (True, 2 ** 36))
check("31.2 the putative [72,36,16] code has A16 = 249849, A20 = 18106704", (EXT[16], EXT[20]), (249849, 18106704))
print("       extremal enumerator, weights 16..36:", ", ".join(f"A{w}={int(EXT[w])}" for w in range(16, 37, 4)))

# Gleason at length 48 as a cross-check on the method: an extremal [48,24,12] code has A12 = 17296.
B48 = CODES[47]
W48 = low_weight_words(B48, 48, 6)
A12_48 = sum(1 for w in W48 if pc(w) == 12)
check("31.2 cross-check: the QR [48,24,12] code has exactly 17296 words of weight 12 (Gleason's extremal value)", A12_48, 17296)

B72 = CODES[71]
W72 = low_weight_words(B72, 72, 6)
A12_72 = sum(1 for w in W72 if pc(w) == 12)
QRE = enumerator72(A12_72)
check("31.2 QR [72,36,12]: A12 counted exactly; its Gleason enumerator is integral, nonnegative, total 2^36",
      (A12_72 > 0, all(v.denominator == 1 and v >= 0 for v in QRE), sum(QRE)), (True, True, 2 ** 36))
print(f"       QR code of length 72: A12 = {A12_72}, A16 = {int(QRE[16])}, A20 = {int(QRE[20])}")
per_coord = {sum(1 for w in W72 if pc(w) == 12 and w >> (71 - c) & 1) for c in range(72)}
check("31.2 QR code: every coordinate lies in the same number of weight-12 words, 12*A12/72 = 497 (PSL2(71) is transitive)",
      (sorted(per_coord), F(12 * A12_72, 72)), ([497], 497))

# ---------------- 31.3 Construction A ----------------
check("31.3 Construction A: (1/sqrt2) * 2 e_i has norm 2 for every n, so the lattice is never extremal (minimum <= 2)", F(2 * 2, 2), 2)

print("\nCERTIFIED: Supplement 31 (QR family, Gleason at 72, Construction A)" if ok else "\nNOT CERTIFIED")
sys.exit(0 if ok else 1)
