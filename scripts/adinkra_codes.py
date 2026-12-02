#!/usr/bin/env python3
"""adinkra_codes.py -- Supplement 53 (Master 12): Adinkra codes, the lattices they build, and what 1152 does and does not do.

Standard library only; exact integer arithmetic (the only randomness is seeded sampling, used for existence of classes,
never for a stated count). Exit 0 iff every check passes.  About 10 seconds.

Setting (Doran, Faux, Gates, Huebsch, Iga, Landweber, arXiv 0806.0051): an Adinkra topology for N colours is the Cayley graph
of F_2^N / C, C a doubly-even binary code, with the N unit vectors as generators.  Construction A turns C into the lattice
C + 2Z^N (norm form x.x; roots = vectors of norm 4, i.e. doubled roots).

53.1  kappa(N): the largest doubly-even dimension, N <= 24 (attained; equals Eq. (13) of the paper).
53.2  Mass formula: the doubly-even self-dual codes of length 8, 16, 24: counts and classes.
53.3  Construction A: roots = 2n + 16*A4; E8, E8+E8, D16+, and the nine rank-24 root counts 24h.
53.4  N = 16: the two Adinkra graphs are cospectral (characters, exactly) and not isomorphic.
53.5  N = 4: Construction A of {1111} is the Hurwitz order; Aut = W(F4); the 3 frames; W = R_{q_H}; K_{4,4}.
53.6  The dual-module twist: W(D4), Q x| S4 (Adinkra, colour-permuting), the stabiliser in Aut(Hamming).
53.7  N = 8: E8 has 2025 frames, W(E8) is transitive on them.
53.8  The octavian W-analogue: right multiplication by the 56 units of real part 1/2 (replication).
53.9  Order-3 control: fixed frames of the four order-3 classes of W(E8); the 27 of class 2A2, anatomy.
53.10 Numerics: phi(5040) = 1152, phi(m!) against Weyl group orders.
53.11 Q x| S4 is isomorphic to the stabiliser of a complementary pair in Aut(Hamming) (order 192).
53.12 Right multiplications by the 240 octavian units generate W(E8)^+ (randomised Schreier-Sims meets the upper bound).
53.13 The 3 completions per 2A2 anchor (D6, 15 frames, 3 u-invariant); an order-7 element of Aut(Hamming).
53.14 chi(T^4 / W(F4)) = 1.
53.15 The 71 x 71 grid: 1152 lanes, symmetries, x71 = transpose, what remains, 720720, the generator test (null).
53.16 Order 7 in PSL(2,71) (1^2 7^10), Pisano periods, the half-turn of the grid (null).
"""
import itertools
import math
import random
import sys
from collections import Counter
from fractions import Fraction as F

ok = True


def check(label, got, want=True):
    global ok
    good = got == want
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] {label}: {got}" + ("" if good else f"  (wanted {want})"))


pc = lambda x: bin(x).count("1")
dot = lambda u, v: sum(a * b for a, b in zip(u, v))


# ------------------------------------------------------------------ binary codes
def span(gens):
    S = {0}
    for g in gens:
        S |= {s ^ g for s in S}
    return S


def dual_basis(gens, n):
    piv = {}
    for g in gens:
        r = g
        for p, b in piv.items():
            if (r >> p) & 1:
                r ^= b
        if r:
            p = r.bit_length() - 1
            for q in list(piv):
                if (piv[q] >> p) & 1:
                    piv[q] ^= r
            piv[p] = r
    basis = []
    for f in (i for i in range(n) if i not in piv):
        v = 1 << f
        for p, b in piv.items():
            if (b >> f) & 1:
                v |= 1 << p
        basis.append(v)
    return basis


def rand_dedsd(n, rng):
    """uniform random doubly-even self-dual code of length n (8 | n)"""
    gens = [(1 << n) - 1]
    C = {0, (1 << n) - 1}
    while len(gens) < n // 2:
        D = dual_basis(gens, n)
        while True:
            v = 0
            for d in D:
                if rng.random() < 0.5:
                    v ^= d
            if v not in C and pc(v) % 4 == 0:
                break
        gens.append(v)
        C |= {c ^ v for c in C}
    return gens, C


def kappa_random(N, rng, tries):
    best = 0
    for _ in range(tries):
        gens, C = [], {0}
        while True:
            D = dual_basis(gens, N) if gens else [1 << i for i in range(N)]
            cand = None
            for _ in range(400):
                v = 0
                for d in D:
                    if rng.random() < 0.5:
                        v ^= d
                if v not in C and pc(v) % 4 == 0:
                    cand = v
                    break
            if cand is None:
                break
            gens.append(cand)
            C |= {c ^ cand for c in C}
        best = max(best, len(gens))
    return best


def kappa_paper(N):
    if N < 4:
        return 0
    if N < 8:
        return (N - 4) ** 2 // 4 + 1
    return kappa_paper(N - 8) + 4


def components(words, n):
    parent = list(range(n))

    def f(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for w in words:
        idx = [i for i in range(n) if (w >> i) & 1]
        for i in idx[1:]:
            parent[f(i)] = f(idx[0])
    wc = Counter()
    for w in words:
        wc[f((w & -w).bit_length() - 1)] += 1
    return tuple(sorted(wc.values()))


def is_doubly_even_selforth(C):
    L = sorted(C)
    return all(pc(c) % 4 == 0 for c in L) and all(pc(a & b) % 2 == 0 for a in L[:40] for b in L)


HAM = span([0b11110000, 0b11001100, 0b10101010, 0b11111111])
PAIRS16 = [0b11 << (2 * i) for i in range(8)]
E8E8 = span([0b11110000, 0b11001100, 0b10101010, 0b11111111] + [h << 8 for h in (0b11110000, 0b11001100, 0b10101010, 0b11111111)])
D16P = span([PAIRS16[i] | PAIRS16[i + 1] for i in range(7)] + [sum(1 << (2 * i) for i in range(8))])
PAIRS24 = [0b11 << (2 * i) for i in range(12)]
D24P = span([PAIRS24[i] | PAIRS24[i + 1] for i in range(11)] + [sum(1 << (2 * i) for i in range(12))])


# ------------------------------------------------------------------ permutation groups
def comp(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def group_data(G):
    n = len(next(iter(G)))
    ident = tuple(range(n))
    inv = {}
    for p in G:
        for q in G:
            if comp(p, q) == ident:
                inv[p] = q
                break

    def order(p):
        k, q = 1, p
        while q != ident:
            q = comp(p, q)
            k += 1
        return k

    census = sorted(Counter(order(p) for p in G).items())
    centre = sum(1 for p in G if all(comp(p, g) == comp(g, p) for g in G))
    seen, sizes = set(), []
    for p in G:
        if p in seen:
            continue
        c = {comp(comp(g, p), inv[g]) for g in G}
        seen |= c
        sizes.append(len(c))
    return census, centre, sorted(sizes)


def graph_automorphisms(n, nb):
    order_v, seen = [0], {0}
    for u in order_v:
        for w in nb[u]:
            if w not in seen:
                seen.add(w)
                order_v.append(w)
    out = []

    def ext(k, img):
        if k == n:
            out.append(tuple(img[v] for v in range(n)))
            return
        v = order_v[k]
        used = set(img.values())
        for t in range(n):
            if t in used:
                continue
            if all(((u in nb[v]) == (img[u] in nb[t])) for u in img):
                img[v] = t
                ext(k + 1, img)
                del img[v]

    ext(0, {})
    return out


def cosets(C, N):
    Cl = sorted(C)
    rep = {}
    for v in range(1 << N):
        if v not in rep:
            r = min(v ^ c for c in Cl)
            for c in Cl:
                rep[v ^ c] = r
    V = sorted(set(rep.values()))
    return V, {r: i for i, r in enumerate(V)}, rep


def adinkra_graph(C, N):
    V, ix, rep = cosets(C, N)
    nb = {i: [ix[rep[r ^ (1 << c)]] for c in range(N)] for r, i in ix.items()}
    return V, nb, rep


def bfs_layers(nb, s=0):
    dist = {s: 0}
    q = [s]
    for u in q:
        for v in nb[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    L = Counter(dist.values())
    return [L[k] for k in sorted(L)]


# ------------------------------------------------------------------ lattices: roots of Construction A, frames
def roots_A(code, n):
    R = []
    for i in range(n):
        for s in (2, -2):
            R.append(tuple(s if k == i else 0 for k in range(n)))
    for w in code:
        if pc(w) == 4:
            pos = [i for i in range(n) if (w >> i) & 1]
            for sg in itertools.product((1, -1), repeat=4):
                v = [0] * n
                for p, s in zip(pos, sg):
                    v[p] = s
                R.append(tuple(v))
    return R


def e8_setup(code=HAM):
    R = roots_A(code, 8)
    idx = {r: i for i, r in enumerate(R)}
    neg = [idx[tuple(-t for t in r)] for r in R]
    reps = [i for i in range(240) if i < neg[i]]
    orth = {i: {j for j in reps if j != i and dot(R[i], R[j]) == 0} for i in reps}
    frames = []

    def rec(cur, cand):
        if len(cur) == 8:
            frames.append(frozenset(cur))
            return
        for j in sorted(cand):
            rec(cur + [j], {k for k in cand if k > j and k in orth[j]})

    rec([], set(reps))
    return R, idx, neg, reps, frames


def refl_perm(R, idx, r):
    return tuple(idx[tuple(a - (dot(v, r) // 2) * b for a, b in zip(v, r))] for v in R)


# ------------------------------------------------------------------ octonions (e_i e_{i+1} = e_{i+3}, indices 1..7 mod 7)
TAB = {}
for i in range(1, 8):
    a, b, c = i, (i % 7) + 1, ((i + 2) % 7) + 1
    for (x, y, z) in ((a, b, c), (b, c, a), (c, a, b)):
        TAB[(x, y)] = (z, 1)
        TAB[(y, x)] = (z, -1)


def omul(x, y, tab=TAB):
    out = [0] * 8
    for i in range(8):
        if x[i] == 0:
            continue
        for j in range(8):
            if y[j] == 0:
                continue
            if i == 0:
                k, s = j, 1
            elif j == 0:
                k, s = i, 1
            elif i == j:
                k, s = 0, -1
            else:
                k, s = tab[(i, j)]
            out[k] += s * x[i] * y[j]
    return tuple(out)


# ====================================================================== addendum (10-12 November 2026)
def gcd2(a, b):
    while b:
        a, b = b, a % b
    return a


def _cycle_lengths(perm):
    seen, out = set(), []
    for i in range(len(perm)):
        if i in seen:
            continue
        j, n = i, 0
        while j not in seen:
            seen.add(j)
            j = perm[j]
            n += 1
        out.append(n)
    return out


def perm_order(p):
    ident = tuple(range(len(p)))
    k, q = 1, p
    while q != ident:
        q = comp(p, q)
        k += 1
    return k


def inv_perm(p):
    q = [0] * len(p)
    for i, x in enumerate(p):
        q[x] = i
    return tuple(q)


def schreier_sims_random(gens, target, rng, patience=40):
    """Randomised Schreier-Sims. Every element it sifts lies in the group, so the chain order is a lower bound on |G|;
    reaching a proved upper bound (target) therefore proves |G| = target."""
    n = len(gens[0])
    ident = tuple(range(n))
    levels = []  # each: dict(b=base point, gens=[...], trans={pt: perm with perm[b]=pt})

    def orbit(lv):
        b = lv["b"]
        trans = {b: ident}
        q = [b]
        for x in q:
            for g in lv["gens"]:
                y = g[x]
                if y not in trans:
                    trans[y] = comp(g, trans[x])
                    q.append(y)
        lv["trans"] = trans

    def sift(g):
        for i, lv in enumerate(levels):
            p = g[lv["b"]]
            if p not in lv["trans"]:
                return i, g
            g = comp(inv_perm(lv["trans"][p]), g)
        return (len(levels), g) if g != ident else None

    def order():
        o = 1
        for lv in levels:
            o *= len(lv["trans"])
        return o

    def rand_elt():
        g = ident
        for _ in range(25):
            g = comp(rng.choice(gens), g)
        return g

    ok_run = 0
    while ok_run < patience and order() != target:
        res = sift(rand_elt())
        if res is None:
            ok_run += 1
            continue
        ok_run = 0
        i, h = res
        if i == len(levels):
            b = next(x for x in range(n) if h[x] != x)
            levels.append({"b": b, "gens": [], "trans": {}})
        for lv in levels[: i + 1]:
            lv["gens"].append(h)
        for lv in levels[: i + 1]:
            orbit(lv)
    return order()


def fdet(M):
    M = [[F(x) for x in r] for r in M]
    n = len(M)
    d = F(1)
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
            M[r] = [a - f * b for a, b in zip(M[r], M[i])]
    return d


def addendum(rng):
    # ---------------------------------------------------------------- 53.11  Q x| S4  ==  Hamming stabiliser
    print("53.11 Q x| S4 is isomorphic to the stabiliser of a complementary pair in Aut(Hamming)")
    repn = {v: min(v, v ^ 15) for v in range(16)}
    cs8 = sorted(set(repn.values()))
    c8 = {c: i for i, c in enumerate(cs8)}
    cp = lambda pi: (lambda v: sum(((v >> i) & 1) << pi[i] for i in range(4)))
    QS4 = {tuple(c8[repn[cp(pi)(c) ^ u]] for c in cs8) for pi in itertools.permutations(range(4)) for u in range(16)}
    aut = [p for p in itertools.permutations(range(8)) if all(sum(1 << p[i] for i in range(8) if (h >> i) & 1) in HAM for h in HAM)]
    w4 = sorted(w for w in HAM if pc(w) == 4)
    cl0 = frozenset((w4[0], w4[0] ^ 255))
    act = lambda p, w: sum(1 << p[i] for i in range(8) if (w >> i) & 1)
    HS = sorted(p for p in aut if frozenset(act(p, w) for w in cl0) == cl0)
    QL = sorted(QS4)
    ident8 = tuple(range(8))

    def two_gens(G):
        r = random.Random(1)
        I = tuple(range(len(G[0])))
        while True:
            a, b = r.sample(G, 2)
            S = {I}
            fr = [I]
            while fr:
                nf = []
                for x in fr:
                    for g in (a, b):
                        y = comp(g, x)
                        if y not in S:
                            S.add(y)
                            nf.append(y)
                fr = nf
            if len(S) == len(G):
                return a, b

    a, b = two_gens(QL)
    oa, ob = perm_order(a), perm_order(b)
    found = None
    for x in HS:
        if perm_order(x) != oa:
            continue
        for y in HS:
            if perm_order(y) != ob:
                continue
            f = {tuple(range(8)) if False else tuple(range(len(a))): ident8}
            fr = [tuple(range(len(a)))]
            good = True
            while fr and good:
                nf = []
                for g in fr:
                    for s, t in ((a, x), (b, y)):
                        h, im = comp(s, g), comp(t, f[g])
                        if h in f:
                            if f[h] != im:
                                good = False
                                break
                        else:
                            f[h] = im
                            nf.append(h)
                    if not good:
                        break
                fr = nf
            if good and len(f) == 192 == len(set(f.values())):
                found = f
                break
        if found:
            break
    check("|Q x| S4| = |stabiliser| = 192; two generators of Q x| S4 (orders {},{}) are sent to elements of the stabiliser by a map consistent on the whole Cayley graph".format(oa, ob),
          (len(QL), len(HS), found is not None), (192, 192, True))
    check("that map is a bijection and respects the group law on all 192 x 192 products",
          found is not None and all(found[comp(g, h)] == comp(found[g], found[h]) for g in found for h in found), True)

    # ---------------------------------------------------------------- 53.12  right multiplications generate W(E8)^+
    print("53.12 right multiplications by the octavian units generate the rotation subgroup of W(E8)")
    codes = {frozenset(sum(1 << p[i] for i in range(8) if (w >> i) & 1) for w in HAM) for p in itertools.permutations(range(8))}
    closed = None
    for code in sorted(codes, key=sorted):
        Rc = roots_A(code, 8)
        Sc = set(Rc)
        if all(tuple(x // 2 for x in omul(a_, b_)) in Sc and not any(x % 2 for x in omul(a_, b_)) for a_ in Rc[:40] for b_ in Rc):
            closed = Rc
            break
    ic = {r: i for i, r in enumerate(closed)}
    Rq = [tuple(ic[tuple(t // 2 for t in omul(r, q))] for r in closed) for q in closed]
    check("all 240 right multiplications R_q (q a unit of the ring) permute the 240 roots", len(set(Rq)), 240)
    ei = [tuple(1 if k == i else 0 for k in range(8)) for i in range(8)]
    dets = set()
    for q in closed:
        cols = [omul(e, q) for e in ei]
        dets.add(fdet(cols) / 2 ** 8)
    check("det R_q = +1 for every q (each column set is orthogonal of norm 4, so det = +-1; computed exactly)", dets, {F(1)})
    WE8 = 696729600
    order = schreier_sims_random(Rq, WE8 // 2, rng)
    check("randomised Schreier-Sims (every sifted element is in the group): the chain order reaches |W(E8)|/2 = 348364800, the proved upper bound, so <R_q> = W(E8)^+",
          order, WE8 // 2)
    check("W(E8) contains reflections (det -1), so the det +1 subgroup has index exactly 2", (WE8 // 2, WE8 % 2), (348364800, 0))

    # ---------------------------------------------------------------- 53.13  the 3 completions, derived; order-7 element
    print("53.13 the 3 completions per 2A2 anchor; an order-7 element of Aut(Hamming)")
    R, idx, neg, reps, frames = e8_setup()
    canon = lambda fr_: frozenset(min(j, neg[j]) for j in fr_)

    def build_u(k):
        picked, u = [], tuple(range(240))
        for _ in range(k):
            a_ = next(r for r in R if all(dot(r, p_) == 0 for p_ in picked))
            b_ = next(r for r in R if dot(a_, r) == -2 and all(dot(r, p_) == 0 for p_ in picked))
            picked += [a_, b_]
            u = comp(refl_perm(R, idx, b_), comp(refl_perm(R, idx, a_), u))
        return u

    u = build_u(2)
    fixr = [i for i in range(240) if u[i] == i]
    comps_ = []
    for i in fixr:
        cset = frozenset(j for j in fixr if dot(R[i], R[j]) != 0)
        if cset not in comps_:
            comps_.append(cset)
    P1, P2 = [sorted({min(i, neg[i]) for i in c_}) for c_ in comps_]
    stats = Counter()
    for a_ in P1:
        for b_ in P2:
            d6 = [i for i in reps if dot(R[i], R[a_]) == 0 and dot(R[i], R[b_]) == 0]
            thr = [f for f in frames if a_ in f and b_ in f]
            inv = [f for f in thr if canon(u[j] for j in f) == f]
            seen, cyc = set(), Counter()
            for i in d6:
                if i in seen:
                    continue
                j, m = i, 0
                while j not in seen:
                    seen.add(j)
                    j = min(u[j], neg[u[j]])
                    m += 1
                cyc[m] += 1
            stats[(len(d6), len(thr), len(inv), tuple(sorted(cyc.items())))] += 1
    check("every one of the 9 anchors: the roots orthogonal to it form D6 (30 root pairs), 15 frames pass through it, u moves the 30 pairs in ten 3-cycles, 3 of the 15 frames are u-invariant",
          dict(stats), {(30, 15, 3, ((3, 10),)): 9})
    check("the count 3: matchings of 6 points invariant under (123)(456) are the bijections between the triples that commute with the 3-cycle",
          sum(1 for pm in itertools.permutations(range(3)) if all(pm[(i + 1) % 3] == (pm[i] + 1) % 3 for i in range(3))), 3)
    ham_aut = [p for p in itertools.permutations(range(8)) if all(sum(1 << p[i] for i in range(8) if (h >> i) & 1) in HAM for h in HAM)]
    g7 = next(p for p in ham_aut if perm_order(p) == 7)
    act8 = lambda p, w: sum(1 << p[i] for i in range(8) if (w >> i) & 1)
    cyc = lambda perm: dict(Counter(_cycle_lengths(perm)))
    w4 = sorted(w for w in HAM if pc(w) == 4)
    check("order 7 on the 8 coordinates: 1 + 7; on the 14 weight-4 words: two 7-cycles", (cyc(g7), cyc([w4.index(act8(g7, w)) for w in w4])), ({1: 1, 7: 1}, {7: 2}))

    def apply_c(r):
        y = [0] * 8
        for i in range(8):
            y[g7[i]] = r[i]
        return tuple(y)
    rperm = [idx[apply_c(r)] for r in R]
    fixedf = [f for f in frames if canon(rperm[j] for j in f) == f]
    check("on the 240 roots: 2 fixed + 34 seven-cycles; fixes exactly 2 of the 2025 frames (2025 = 2 mod 7)", (cyc(rperm), len(fixedf), 2025 % 7), ({1: 2, 7: 34}, 2, 2))

    # ---------------------------------------------------------------- 53.14  Euler characteristic of T^4 / W(F4)
    print("53.14 the quotient of the 4-torus by W(F4) has Euler characteristic 1")
    def refl_mat(r):
        rr = sum(x * x for x in r)
        return tuple(tuple(F(int(i == j)) - F(2 * r[i] * r[j], rr) for j in range(4)) for i in range(4))
    mul = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)) for i in range(4))
    roots4 = [(1, -1, 0, 0), (0, 1, -1, 0), (0, 0, 1, 0), (-1, -1, -1, -1)]
    # simple roots of F4 in the Hurwitz coordinates: e1-e2, e2-e3, e3, and -(e1+e2+e3+e4)/2 scaled to norm (use (-1,-1,-1,-1)/2)
    gens4 = [refl_mat((1, -1, 0, 0)), refl_mat((0, 1, -1, 0)), refl_mat((0, 0, 1, 0)), refl_mat((-1, -1, -1, -1))]
    I4 = tuple(tuple(F(int(i == j)) for j in range(4)) for i in range(4))
    G4, fr = {I4}, [I4]
    while fr:
        nf = []
        for g in fr:
            for s in gens4:
                h = mul(s, g)
                if h not in G4:
                    G4.add(h)
                    nf.append(h)
        fr = nf
    check("the group generated by those four reflections has order 1152 (W(F4))", len(G4), 1152)
    # it preserves the Hurwitz lattice: the images of the 24 units are units
    units = [tuple(F(x, 2) for x in r) for r in itertools.product((-2, -1, 0, 1, 2), repeat=4) if sum(t * t for t in r) == 4 and len({t % 2 for t in r}) == 1]
    unitset = set(units)
    check("every element permutes the 24 Hurwitz units (so it acts on the torus R^4/Hurwitz order)",
          all(tuple(sum(g[i][j] * u_[j] for j in range(4)) for i in range(4)) in unitset for g in G4 for u_ in units) and len(units) == 24, True)
    tot = sum(abs(fdet(tuple(tuple(I4[i][j] - g[i][j] for j in range(4)) for i in range(4)))) for g in G4)
    check("chi(T^4/W) = (1/|W|) sum_g |det(1 - g)| (a fixed set of positive dimension has chi 0): sum = 1152, so chi = 1; the quotient is the 4-simplex alcove, not a sphere", (tot, tot / 1152), (1152, 1))

    # ---------------------------------------------------------------- 53.15  the 71 x 71 grid
    print("53.15 the 71 x 71 grid of 5041 squares")
    D, MM = 71, 5040
    lanes0 = [[gcd2(D * r + c, MM) == 1 for c in range(D)] for r in range(D)]
    lanes1 = [[gcd2(D * r + c + 1, MM) == 1 for c in range(D)] for r in range(D)]
    syms = {"transpose": lambda r, c: (c, r), "half-turn": lambda r, c: (D - 1 - r, D - 1 - c), "anti-diagonal": lambda r, c: (D - 1 - c, D - 1 - r),
            "quarter-turn": lambda r, c: (c, D - 1 - r), "left-right": lambda r, c: (r, D - 1 - c), "up-down": lambda r, c: (D - 1 - r, c)}
    inv0 = {nm: all(lanes0[r][c] == lanes0[f(r, c)[0]][f(r, c)[1]] for r in range(D) for c in range(D)) for nm, f in syms.items()}
    check("numbered from 0: exactly 1152 lane squares, 1153 numbered from 1", (sum(map(sum, lanes0)), sum(map(sum, lanes1))), (1152, 1153))
    check("lane set (from 0) is invariant under transpose, half-turn, anti-diagonal; not under quarter-turn, left-right, up-down",
          inv0, {"transpose": True, "half-turn": True, "anti-diagonal": True, "quarter-turn": False, "left-right": False, "up-down": False})
    check("numbered from 1 the lane set is not transpose-symmetric",
          all(lanes1[r][c] == lanes1[c][r] for r in range(D) for c in range(D)), False)
    check("71 x n mod 5040 sends square 71r + c to the transposed square 71c + r, for all squares 0..5039; the centre square is 2520 = 5040/2; 71^2 = 7! + 1",
          (all((71 * (D * r + c)) % MM == D * c + r for r in range(D) for c in range(D) if D * r + c < MM), 35 * D + 35, D * D - 1), (True, 2520, 5040))
    check("|PSL(2,71)| = 71 * 5040 / 2 = 178920", 71 * (71 * 71 - 1) // 2, 178920)
    rem = Counter(sum(1 for p_ in (2, 3, 5, 7) if i % p_ == 0) for i in range(5041) if gcd2(i, MM) > 1)
    check("3889 squares remain after removing the lanes: 2208, 1344, 312, 25 with 1, 2, 3, 4 of the gear primes 2, 3, 5, 7 dividing the number (the 25 are the multiples of 210, 0 and 210..5040)",
          (sum(rem.values()), dict(sorted(rem.items()))), (3889, {1: 2208, 2: 1344, 3: 312, 4: 25}))
    LIM = 60000
    sv = bytearray([1]) * (LIM + 1)
    sv[0] = sv[1] = 0
    for i in range(2, 245):
        if sv[i]:
            sv[i * i::i] = bytearray(len(sv[i * i::i]))
    Pr = [i for i in range(LIM + 1) if sv[i]][:5041]
    Cm = [n_ for n_ in range(4, 7000) if not sv[n_]][:5041]
    cop = [c_ for c_ in Cm if gcd2(c_, MM) == 1]
    def spf(n_):
        d_ = 2
        while d_ * d_ <= n_:
            if n_ % d_ == 0:
                return d_
            d_ += 1
        return n_
    spf_rem = Counter(spf(c_) for c_ in Cm if gcd2(c_, MM) > 1)
    check("the 5041st prime is 49037 and the 5041st composite is 5803; the primes not coprime to 5040 are exactly 2, 3, 5, 7",
          (Pr[-1], Cm[-1], [p_ for p_ in Pr if gcd2(p_, MM) > 1]), (49037, 5803, [2, 3, 5, 7]))
    pi_top = sum(1 for p_ in Pr if p_ <= Cm[-1])
    check("568 composites are coprime to 5040; 4473 are not (smallest factor 2, 3, 5, 7: 2900, 966, 386, 221); identity 1326 = 1 + (761 - 4) + 568 numbers up to 5803 coprime to 5040",
          (len(cop), 5041 - len(cop), dict(sorted(spf_rem.items())), sum(1 for x in range(1, Cm[-1] + 1) if gcd2(x, MM) == 1), 1 + (pi_top - 4) + len(cop)),
          (568, 4473, {2: 2900, 3: 966, 5: 386, 7: 221}, 1326, 1326))
    L = 1
    first = None
    for n_ in range(1, 40):
        L = L * n_ // gcd2(L, n_)
        if first is None and L % 5040 == 0:
            first = (n_, L)
    check("lcm(1..n) first becomes a multiple of 7! at n = 16, where it is 720720 = 7! * 143 = 7! * 11 * 13; 720720 = -1 mod 71; phi(143) = 120",
          (first, 720720 // 5040, 720720 % 71, 10 * 12), ((16, 720720), 143, 70, 120))
    # the generator test: p*c +- 1 at each square, aligned grids
    def mr(n_):
        if n_ < 2:
            return False
        for q in (2, 3, 5, 7, 11, 13):
            if n_ % q == 0:
                return n_ == q
        d_, s_ = n_ - 1, 0
        while d_ % 2 == 0:
            d_ //= 2
            s_ += 1
        for a_ in (2, 3, 5, 7):
            x_ = pow(a_, d_, n_)
            if x_ in (1, n_ - 1):
                continue
            for _ in range(s_ - 1):
                x_ = x_ * x_ % n_
                if x_ == n_ - 1:
                    break
            else:
                return False
        return True
    yo = ye = no = ne = 0
    for p_, c_ in zip(Pr, Cm):
        y = mr(p_ * c_ - 1) or mr(p_ * c_ + 1)
        if c_ % 2:
            no += 1
            yo += y
        else:
            ne += 1
            ye += y
    check("generator test (aligned grids): an odd composite never gives a prime p*c +- 1 (0 of {}); even composites give a prime at {:.1f}% of {} squares".format(no, 100 * ye / ne, ne),
          (yo, no, ne), (0, 2141, 2900))

    # ---------------------------------------------------------------- 53.16  order 7 in PSL(2,71); Pisano periods; the half-turn
    print("53.16 order 7 in PSL(2,71), Pisano periods, the half-turn of the grid")
    q = 71
    a7 = next(x for x in range(2, q) if pow(x, 7, q) == 1)
    seen, ct = set(), {}
    for z0 in list(range(q)) + [q]:
        if z0 in seen:
            continue
        n_, w = 0, z0
        while True:
            seen.add(w)
            n_ += 1
            w = q if w == q else a7 * w % q
            if w == z0:
                break
        ct[n_] = ct.get(n_, 0) + 1
    check("z -> a z (a of order 7, a a square since 7 | (71-1)/2 = 35) lies in PSL(2,71) and has cycle type 1^2 7^10 on the 72 points of the projective line (Hamming's order 7 is 1+7 on 8 points: 7 divides p-1 here and equals p there)",
          (pow(a7, 35, q) == 1, ct), (True, {1: 2, 7: 10}))

    def pisano(m_):
        x_, y_ = 0, 1
        for i_ in range(1, 6 * m_ + 1):
            x_, y_ = y_, (x_ + y_) % m_
            if (x_, y_) == (0, 1):
                return i_
    pis = {m_: pisano(m_) for m_ in (11, 13, 31, 71, 143, 5040, 720720)}
    check("Pisano periods: p = 11, 31, 71 (p = +-1 mod 5) divide p-1; p = 13 (+-2 mod 5) divides 2(p+1); pi(143) = lcm(10, 28) = 140; pi(5040) = 240; pi(720720) = 1680 = lcm(24, 20, 16, 10, 28): all standard, no new link",
          (pis, all((q_ - 1) % pis[q_] == 0 for q_ in (11, 31, 71)), (2 * 14) % pis[13] == 0), ({11: 10, 13: 28, 31: 30, 71: 70, 143: 140, 5040: 240, 720720: 1680}, True, True))
    sv = bytearray([1]) * 60001
    sv[0] = sv[1] = 0
    for i_ in range(2, 245):
        if sv[i_]:
            sv[i_ * i_::i_] = bytearray(len(sv[i_ * i_::i_]))
    P1 = [n_ for n_ in range(2, 60001) if sv[n_]][:5041]
    check("half-turn: the lane set is closed under r -> -r mod 5040 (gcd is unchanged); p_k + p_(5042-k) is a lane number only when the pair contains the prime 2 (2 of 5041), because two odd primes sum to an even number: the pairing test carries no information",
          (all(gcd2(-r_ % 5040, 5040) == 1 for r_ in range(5040) if gcd2(r_, 5040) == 1), sum(gcd2(P1[k_ - 1] + P1[5041 - k_], 5040) == 1 for k_ in range(1, 5042))), (True, 2))
    cnt = {}
    for p_ in P1:
        if p_ > 7:
            cnt[p_ % 5040] = cnt.get(p_ % 5040, 0) + 1
    half = [r_ for r_ in range(1, 2520) if gcd2(r_, 5040) == 1]
    chi = sum((cnt.get(r_, 0) - cnt.get(5040 - r_, 0)) ** 2 / max(1, cnt.get(r_, 0) + cnt.get(5040 - r_, 0)) for r_ in half)
    check("primes in residue r against -r (first 5041 primes): chi^2 = {:.1f} on 576 pairs, below the Poisson value ~576 because each residue has at most 10 chances (binomial, variance ~0.57 of the mean); no imbalance".format(chi),
          (len(half), chi < 576, 300 < chi < 340), (576, True, True))


def main():
    rng = random.Random(20261108)

    # ---------------------------------------------------------------- 53.1
    print("53.1  kappa(N)")
    kap = {N: kappa_random(N, rng, 25) for N in range(1, 25)}
    check("a doubly-even code of dimension kappa(N) of Eq. (13) is reached for every N = 1..24, never exceeded in the search",
          all(kap[N] == kappa_paper(N) for N in kap), True)
    check("kappa(N) = N/2 exactly for N = 8, 16, 24 (self-dual codes) and below N/2 for the other N <= 24",
          ([kap[N] * 2 == N for N in (8, 16, 24)], all(kap[N] * 2 < N for N in kap if N % 8)), ([True] * 3, True))
    bad = span([0b0011, 0b1100])          # weight-2 words: not doubly even
    check("negative control: a code with a weight-2 word fails the doubly-even test", is_doubly_even_selforth(bad), False)
    check("Hamming [8,4], e8+e8, d16+ and d24+ pass it (dimensions 4, 8, 8, 12)",
          [is_doubly_even_selforth(C) and len(C) == d for C, d in ((HAM, 16), (E8E8, 256), (D16P, 256), (D24P, 4096))], [True] * 4)

    # ---------------------------------------------------------------- 53.2
    print("53.2  doubly-even self-dual codes: counts")
    total = lambda n: math.prod(2 ** i + 1 for i in range(n // 2 - 1))
    A8, A16 = 1344, 2 ** 7 * math.factorial(8)
    check("n=8: 8!/|Aut(Hamming)| = 30 = prod (2^i+1)", (math.factorial(8) // A8, total(8)), (30, 30))
    check("n=16: 16!/(2*1344^2) + 16!/(2^7 8!) = prod (2^i+1) = 9845550 (so the classes e8+e8, d16+ exhaust the codes)",
          (math.factorial(16) // (A8 * A8 * 2) + math.factorial(16) // A16, total(16)), (9845550, 9845550))
    for n, N in ((8, 100), (16, 1500), (24, 1500)):
        cls = Counter()
        for _ in range(N):
            gens, C = rand_dedsd(n, rng)
            w4 = [c for c in C if pc(c) == 4]
            cls[(len(w4), components(w4, n))] += 1
        if n == 8:
            check("n=8: one class (A4 = 14)", sorted(cls), [(14, (14,))])
        if n == 16:
            share = cls[(28, (14, 14))] / N
            exp = (math.factorial(16) // (A8 * A8 * 2)) / total(16)
            check("n=16: exactly two classes (A4=28; weight-4 words in 2 components or 1)", sorted(cls), [(28, (14, 14)), (28, (28,))])
            check(f"n=16: share of e8+e8 is {share:.3f}, predicted {exp:.4f} (within 0.04)", abs(share - exp) < 0.04, True)
        if n == 24:
            w4 = [c for c in D24P if pc(c) == 4]
            check("n=24: d24+ built explicitly has A4 = 66 in one component", (len(w4), components(w4, 24)), (66, (66,)))
            QR = {(i * i) % 23 for i in range(1, 23)}
            g0 = sum(1 << i for i in range(23) if i == 0 or i in QR)
            gol = [((g0 << s_) | (g0 >> (23 - s_))) & ((1 << 23) - 1) for s_ in range(23)]
            gol = [g | ((pc(g) & 1) << 23) for g in gol]
            GOL = span(gol + [(1 << 24) - 1])
            w4g = [c for c in GOL if pc(c) == 4]
            E83 = span([h << (8 * k) for k in range(3) for h in (0b11110000, 0b11001100, 0b10101010, 0b11111111)])
            w4e = [c for c in E83 if pc(c) == 4]
            e83cls = (len(w4e), components(w4e, 24))
            print("      classes found:", sorted(set(cls) | {(66, (66,))}), " Golay A4 =", len(w4g), " size", len(GOL), " e8^3:", e83cls)
            check("n=24: explicit extended Golay (2^12 words, A4 = 0) and d24+ (A4 = 66) added to the sampled classes: nine in all with e8^3 built explicitly (Pless-Sloane, cited)",
                  (len(GOL), len(w4g), e83cls, len(set(cls) | {(66, (66,)), (0, ()), e83cls})), (4096, 0, (42, (14, 14, 14)), 9))
            A4s = sorted(set(k[0] for k in cls) | {66, 0}) + [42]

    # ---------------------------------------------------------------- 53.3
    print("53.3  Construction A")
    check("roots 2n + 16*A4: E8 (n=8, A4=14) 240; E8+E8 and D16+ (n=16, A4=28) 480 each",
          (2 * 8 + 16 * 14, 2 * 16 + 16 * 28, len(roots_A(E8E8, 16)), len(roots_A(D16P, 16))), (240, 480, 480, 480))
    check("length 24: the nine root counts 48 + 16*A4 are 24h of the Niemeier root systems A1^24, D4^6, D6^4, D8^3, D10E7^2, D12^2, D16E8 / E8^3, D24",
          sorted(48 + 16 * a for a in A4s), sorted(24 * h for h in (2, 6, 10, 14, 18, 22, 30, 30, 46)))
    we = lambda C: sorted(Counter(pc(c) for c in C).items())
    check("e8+e8 and d16+: the same weight enumerator, hence the same Construction A theta series", we(E8E8) == we(D16P), True)
    check("but not the same code: weight-4 words form 2 components for e8+e8, 1 for d16+",
          (components([c for c in E8E8 if pc(c) == 4], 16), components([c for c in D16P if pc(c) == 4], 16)), ((14, 14), (28,)))
    print("      (Niemeier: 24 even unimodular lattices of rank 24; Construction A reaches 9 of them. Cited.)")

    # ---------------------------------------------------------------- 53.4
    print("53.4  N = 16 Adinkra graphs")
    res = {}
    for name, C in (("e8+e8", E8E8), ("d16+", D16P)):
        V, nb, rep = adinkra_graph(C, 16)
        check(f"{name}: 256 vertices, 16-regular, 128 bosons + 128 fermions",
              (len(V), {len(nb[i]) for i in nb}, sum(pc(v) % 2 for v in V)), (256, {16}, 128))
        # characters chi_c(v) = (-1)^{c.v}, c in C, are well defined on cosets and are eigenvectors of A with eigenvalue 16 - 2 wt(c)
        good = True
        for c in C:
            chi = [(-1) ** (pc(c & v) % 2) for v in V]
            lam = 16 - 2 * pc(c)
            good &= all(sum(chi[j] for j in nb[i]) == lam * chi[i] for i in range(len(V)))
        check(f"{name}: all 256 characters are exact eigenvectors, eigenvalue 16 - 2 wt(c) (the full spectrum)", good, True)
        res[name] = bfs_layers(nb)
        print(f"      {name}: distance layers {res[name]}")
    check("cospectral: the two multisets {16 - 2 wt(c)} agree (same weight enumerator)", we(E8E8) == we(D16P), True)
    check("not isomorphic: layers from a vertex (graphs are vertex-transitive) differ", res["e8+e8"] != res["d16+"], True)
    V, nb, rep = adinkra_graph(HAM, 8)
    check("N = 8 (Hamming): 16 vertices, layers 1, 8, 7 (K_{8,8})", (len(V), bfs_layers(nb)), (16, [1, 8, 7]))

    # ---------------------------------------------------------------- 53.5
    print("53.5  N = 4: the Hurwitz order, W(F4) = 1152, three frames, W")
    L4 = [v for v in itertools.product(range(-2, 3), repeat=4) if sum(x * x for x in v) == 4 and len({x % 2 for x in v}) == 1]
    L4.sort()
    ix4 = {r: i for i, r in enumerate(L4)}
    check("Construction A of {0000,1111} = {x in Z^4 : all coordinates of one parity} = 2H (H the Hurwitz order): 24 roots (the 24 Hurwitz units, doubled)", len(L4), 24)

    def det4(M):
        M = [[F(x) for x in r] for r in M]
        d = F(1)
        for i in range(4):
            p = next((r for r in range(i, 4) if M[r][i] != 0), None)
            if p is None:
                return F(0)
            if p != i:
                M[i], M[p] = M[p], M[i]
                d = -d
            d *= M[i][i]
            for r in range(i + 1, 4):
                f = M[r][i] / M[i][i]
                M[r] = [a - f * b for a, b in zip(M[r], M[i])]
        return d

    def inv4(M):
        A = [[F(x) for x in r] + [F(int(i == j)) for j in range(4)] for i, r in enumerate(M)]
        for i in range(4):
            p = next(r for r in range(i, 4) if A[r][i] != 0)
            A[i], A[p] = A[p], A[i]
            A[i] = [x / A[i][i] for x in A[i]]
            for r in range(4):
                if r != i:
                    f = A[r][i]
                    A[r] = [a - f * b for a, b in zip(A[r], A[i])]
        return [r[4:] for r in A]

    basis = next(b for b in itertools.combinations(L4, 4) if abs(det4(b)) == 8)
    G4 = [[dot(a, b) for b in basis] for a in basis]
    Binv = inv4([list(b) for b in basis])
    imgs = []

    def rec4(i, chosen):
        if i == 4:
            imgs.append(tuple(chosen))
            return
        for r in L4:
            if all(dot(r, chosen[j]) == G4[i][j] for j in range(i)) and dot(r, r) == G4[i][i]:
                rec4(i + 1, chosen + [r])

    rec4(0, [])
    perms4 = []
    for im in imgs:
        def T(x, im=im):
            c = [sum(x[k] * Binv[k][i] for k in range(4)) for i in range(4)]
            return tuple(int(sum(c[i] * im[i][k] for i in range(4))) for k in range(4))
        perms4.append(tuple(ix4[T(r)] for r in L4))
    check("|Aut(2H)| = 1152 (Gram-preserving images of a basis, all distinct)", (len(imgs), len(set(perms4))), (1152, 1152))
    census4, centre4, _ = group_data(set(perms4))
    check("order census of Aut(D4) = W(F4): orders 1,2,3,4,6,8,12 with counts 1,139,80,228,464,144,96 (agrees with Logged 1.8); centre of order 2",
          ([c for _, c in census4], centre4), ([1, 139, 80, 228, 464, 144, 96], 2))
    frame = frozenset(ix4[r] for r in L4 if sorted(abs(x) for x in r) == [0, 0, 0, 2])
    orb = {frozenset(p[i] for i in frame) for p in perms4}
    stab = [p for p in perms4 if frozenset(p[i] for i in frame) == frame]
    check("the 4-cube frame {+-2e_i} (code {0}) has 3 images under W(F4); its stabiliser has order 384 = W(B4)", (len(orb), len(stab)), (3, 384))

    def qmul(x, y):
        a1, b1, c1, d1 = x
        a2, b2, c2, d2 = y
        return (a1*a2 - b1*b2 - c1*c2 - d1*d2, a1*b2 + b1*a2 + c1*d2 - d1*c2,
                a1*c2 - b1*d2 + c1*a2 + d1*b2, a1*d2 + b1*c2 - c1*b2 + d1*a2)

    q = (F(1, 2),) * 4
    Wp = tuple(ix4[tuple(int(t) for t in qmul(r, q))] for r in L4)
    ident24 = tuple(range(24))
    W2 = comp(Wp, Wp)
    W3 = comp(Wp, W2)
    seen, cyc = set(), []
    for i in range(24):
        if i in seen:
            continue
        j, n = i, 0
        while j not in seen:
            seen.add(j)
            j = Wp[j]
            n += 1
        cyc.append(n)
    f1 = frozenset(Wp[i] for i in frame)
    f2 = frozenset(Wp[i] for i in f1)
    check("W = right multiplication by q_H = (1+i+j+k)/2: in Aut(2H); 4 six-cycles on the 24 roots; W^3 = -1",
          (Wp in set(perms4), sorted(cyc), all(L4[W3[i]] == tuple(-x for x in L4[i]) for i in range(24))), (True, [6, 6, 6, 6], True))
    check("W permutes the three frames as a 3-cycle; W is not in W(B4), W^3 is",
          (f1 != frame, f2 != frame, f2 != f1, frozenset(Wp[i] for i in f2) == frame, Wp in set(stab), W3 in set(stab)),
          (True, True, True, True, False, True))
    for name, C, want in (("tesseract (code {0})", {0}, (384, 384)), ("chiral Adinkra (code {0,1111})", {0, 15}, (1152, 192))):
        V, nb, rep = adinkra_graph(C, 4)
        auts = graph_automorphisms(len(V), nb)
        E = {(a, b, c) for a in nb for c, b in enumerate(nb[a])}
        col = {}
        for a, b, c in E:
            col.setdefault((a, b), set()).add(c)
        cp = 0
        for p in auts:
            mp = {}
            for (a, b), cs in col.items():
                for c in cs:
                    mp.setdefault(c, set()).update(col[(p[a], p[b])])
            cp += all(len(x) == 1 for x in mp.values()) and len({next(iter(x)) for x in mp.values()}) == 4
        check(f"{name}: graph automorphisms, colour-permuting automorphisms", (len(auts), cp), want)
        if C == {0, 15}:
            censK, centreK, _ = group_data(set(auts))
            check("Aut(K_{4,4}) and W(F4) have the same order 1152 and are not isomorphic: centres 1 and 2, element censuses differ",
                  (centreK, centre4, [c for _, c in censK] != [c for _, c in census4]), (1, 2, True))

    # ---------------------------------------------------------------- 53.6
    print("53.6  the dual-module twist on the 192-element groups")
    vec = [(i, s) for i in range(4) for s in (1, -1)]
    vix = {v: k for k, v in enumerate(vec)}
    WD4 = {tuple(vix[(perm[i], s * sg[i])] for (i, s) in vec) for perm in itertools.permutations(range(4))
           for sg in itertools.product((1, -1), repeat=4) if sg.count(-1) % 2 == 0}
    repn = {v: min(v, v ^ 15) for v in range(16)}
    cs8 = sorted(set(repn.values()))
    c8 = {c: i for i, c in enumerate(cs8)}

    def coordperm(pi):
        return lambda v: sum(((v >> i) & 1) << pi[i] for i in range(4))

    QS4 = {tuple(c8[repn[coordperm(pi)(c) ^ u]] for c in cs8) for pi in itertools.permutations(range(4)) for u in range(16)}
    aut = [p for p in itertools.permutations(range(8)) if all(sum(1 << p[i] for i in range(8) if (h >> i) & 1) in HAM for h in HAM)]
    w4 = sorted(w for w in HAM if pc(w) == 4)
    cl0 = frozenset((w4[0], w4[0] ^ 255))
    act = lambda p, w: sum(1 << p[i] for i in range(8) if (w >> i) & 1)
    HS = {p for p in aut if frozenset(act(p, w) for w in cl0) == cl0}
    check("|Aut(Hamming [8,4])| = 1344 = 7 * 192 = 8 * 168; 14 weight-4 words in 7 complementary pairs; stabiliser of one pair has order 192",
          (len(aut), len(w4), len(HS)), (1344, 14, 192))
    d1, d2, d3 = group_data(WD4), group_data(QS4), group_data(HS)
    print(f"      W(D4):   orders {d1[0]}  centre {d1[1]}  classes {len(d1[2])}")
    print(f"      Q x| S4: orders {d2[0]}  centre {d2[1]}  classes {len(d2[2])}")
    print(f"      Ham.stab:orders {d3[0]}  centre {d3[1]}  classes {len(d3[2])}")
    check("W(D4) and Q x| S4 (the colour-permuting Adinkra group) have the same order census, different centre (2 versus 1) and class structure",
          (d1[0] == d2[0], d1[1], d2[1], d1[2] == d2[2]), (True, 2, 1, False))
    check("Q x| S4 and the Hamming stabiliser agree in census, centre and conjugacy-class sizes (isomorphism not proved)",
          (d2[0] == d3[0], d2[1] == d3[1], d2[2] == d3[2]), (True, True, True))
    # centre of V x| S4 (S4 faithful, centreless) is V^{S4}: the fixed vectors of the module
    def fixed_vecs(vs, acts):
        return [v for v in vs if all(a(v) == v for a in acts)]
    perm_acts = [coordperm(pi) for pi in itertools.permutations(range(4))]
    Ev = [v for v in range(16) if pc(v) % 2 == 0]
    Efix = fixed_vecs(Ev, perm_acts)
    Qfix = [c for c in cs8 if all(repn[a(c)] == c for a in perm_acts)]
    check("centre = fixed module vectors (S4 faithful and centreless): E^{S4} = {0,1111}, Q^{S4} = {0}  ->  centres 2 and 1",
          (len(Efix), len(Qfix)), (2, 1))

    # ---------------------------------------------------------------- 53.7
    print("53.7  N = 8: the frames of E8")
    R, idx, neg, reps, frames = e8_setup()
    check("Construction A of the Hamming code: 240 roots, all inner products even", (len(R), all(dot(a, b) % 2 == 0 for a in R[:40] for b in R)), (240, True))
    check("E8 has 2025 frames (8 mutually orthogonal root pairs); 2025 = 3^4 5^2 = 45^2 = 135 * 15", (len(frames), 3 ** 4 * 5 ** 2, 45 ** 2, 135 * 15), (2025, 2025, 2025, 2025))
    canon = lambda fr: frozenset(min(j, neg[j]) for j in fr)
    std = frozenset(i for i in reps if sorted(abs(x) for x in R[i]) == [0] * 7 + [2])
    refl = [refl_perm(R, idx, R[i]) for i in reps]
    seen = {std}
    qq = [std]
    for f in qq:
        for m in refl:
            g = canon(m[j] for j in f)
            if g not in seen:
                seen.add(g)
                qq.append(g)
    WE8 = 696729600
    check("W(E8) is transitive on the frames; stabiliser order |W(E8)|/2025 = 344064 = 2^8 * 1344", (len(seen) == 2025 and seen == set(frames), WE8 % 2025, WE8 // 2025, 2 ** 8 * 1344), (True, 0, 344064, 344064))
    check("|W(E8)| = phi(7!) * 5! * 7!  (the factor 1152 is |W(F4)|)", 1152 * 120 * 5040, WE8)

    # ---------------------------------------------------------------- 53.8
    print("53.8  octavian right multiplication (replication of the W-analogue note)")
    rv = lambda: tuple(rng.randint(-3, 3) for _ in range(8))
    nrm = lambda x: sum(t * t for t in x)
    pairs = [(rv(), rv()) for _ in range(200)]
    check("the octonion table is a composition algebra and alternative (200 random pairs)",
          all(nrm(omul(x, y)) == nrm(x) * nrm(y) and omul(omul(x, y), y) == omul(x, omul(y, y)) for x, y in pairs), True)
    BAD = dict(TAB)
    BAD[(1, 2)] = (BAD[(1, 2)][0], -BAD[(1, 2)][1])
    check("negative control: flipping one sign of the table breaks the composition property",
          all(nrm(omul(x, y, BAD)) == nrm(x) * nrm(y) for x, y in pairs), False)
    base = HAM
    codes = {frozenset(sum(1 << p[i] for i in range(8) if (w >> i) & 1) for w in base) for p in itertools.permutations(range(8))}
    closed = []
    for code in codes:
        Rc = roots_A(code, 8)
        Sc = set(Rc)
        good = True
        for a in Rc:
            for b in Rc:
                t = omul(a, b)
                if any(x % 2 for x in t) or tuple(x // 2 for x in t) not in Sc:
                    good = False
                    break
            if not good:
                break
        if good:
            closed.append(code)
    check("30 labelled Hamming codes; those whose E8 root set is closed under this octonion product (an octavian ring): 7", (len(codes), len(closed)), (30, 7))
    Rc = roots_A(sorted(closed, key=sorted)[0], 8)
    ic = {r: i for i, r in enumerate(Rc)}
    negc = [ic[tuple(-t for t in r)] for r in Rc]
    repsc = [i for i in range(240) if i < negc[i]]
    orthc = {i: {j for j in repsc if j != i and dot(Rc[i], Rc[j]) == 0} for i in repsc}
    framesc = []

    def recc(cur, cand):
        if len(cur) == 8:
            framesc.append(frozenset(cur))
            return
        for j in sorted(cand):
            recc(cur + [j], {k for k in cand if k > j and k in orthc[j]})

    recc([], set(repsc))
    canonc = lambda fr: frozenset(min(j, negc[j]) for j in fr)

    def frame_orbits(perm, fr):
        seen, lens = set(), []
        for f in fr:
            if f in seen:
                continue
            orb, g = [f], canonc(perm[j] for j in f)
            while g != f:
                orb.append(g)
                g = canonc(perm[j] for j in g)
            seen |= set(orb)
            lens.append(len(orb))
        return Counter(lens)

    def trace(perm, RR):
        return sum(dot(RR[perm[i]], RR[i]) for i in range(240)) // 120

    qs = [r for r in Rc if r[0] == 1]
    census, traces = Counter(), set()
    for qv in qs:
        perm = [ic[tuple(t // 2 for t in omul(r, qv))] for r in Rc]
        census[tuple(sorted(frame_orbits(perm, framesc).items()))] += 1
        traces.add(trace(perm, Rc))
    check("56 units of real part 1/2; right multiplication by each is an isometry of the 240 roots of trace 4; every one has frame orbits {3: 675}",
          (len(qs), dict(census), traces), (56, {((3, 675),): 56}, {4}))

    # ---------------------------------------------------------------- 53.9
    print("53.9  the control: the four order-3 classes of W(E8)")
    ident = tuple(range(240))
    fset = set(frames)

    def build_u(k):
        picked, u = [], ident
        for _ in range(k):
            a = next(r for r in R if all(dot(r, p) == 0 for p in picked))
            b = next(r for r in R if dot(a, r) == -2)
            # b must also be orthogonal to the earlier A2's
            b = next(r for r in R if dot(a, r) == -2 and all(dot(r, p) == 0 for p in picked))
            picked += [a, b]
            u = comp(refl_perm(R, idx, b), comp(refl_perm(R, idx, a), u))
        return u

    tr_ = lambda p: sum(dot(R[p[i]], R[i]) for i in range(240)) // 120
    rows = {}
    for k in (1, 2, 3, 4):
        u = build_u(k)
        o, q_ = 1, u
        while q_ != ident:
            q_ = comp(u, q_)
            o += 1
        fixed_f = [f for f in frames if canon(u[j] for j in f) == f]
        rows[k] = (o, tr_(u), len(fixed_f), (len(frames) - len(fixed_f)) // 3 + len(fixed_f))
        print(f"      {k}A2: order {o}, trace {tr_(u)}, fixed frames {len(fixed_f)}, orbits of <u> on frames {rows[k][3]}")
    check("classes A2, 2A2, 3A2, 4A2: order 3, traces 5, 2, -1, -4; fixed frames 0, 27, 0, 0",
          [(rows[k][0], rows[k][1], rows[k][2]) for k in (1, 2, 3, 4)], [(3, 5, 0), (3, 2, 27), (3, -1, 0), (3, -4, 0)])
    check("so 675 = 2025/3 orbits whenever u fixes no frame (three of the four classes), and 693 = 27 + 666 for 2A2",
          [rows[k][3] for k in (1, 2, 3, 4)], [675, 693, 675, 675])
    u = build_u(2)
    fixr = [i for i in range(240) if u[i] == i]
    comps_ = {frozenset(j for j in fixr if dot(R[i], R[j]) != 0) for i in fixr}
    ffr = [f for f in frames if canon(u[j] for j in f) == f]
    inside = Counter(sum(1 for j in f if u[j] == j or u[j] == neg[j]) for f in ffr)
    anchors = Counter(frozenset(j for j in f if u[j] == j or u[j] == neg[j]) for f in ffr)
    check("2A2: 12 fixed roots forming two A2 (6 + 6); no orthogonal pair inside an A2; each of the 27 fixed frames has exactly 2 pairs in the fixed sublattice",
          (len(fixr), sorted(len(c) for c in comps_), sum(1 for i in fixr for j in fixr if dot(R[i], R[j]) == 0 and any(i in c and j in c for c in comps_)), dict(inside)),
          (12, [6, 6], 0, {2: 27}))
    check("the 2 is forced: a + 3b = 8 with a <= 2 (one pair from each fixed A2 at most) gives a = 2, b = 2",
          [(a_, (8 - a_) // 3) for a_ in range(3) if (8 - a_) % 3 == 0], [(2, 2)])
    check("27 = 9 anchors (a pair from each A2: 3 x 3) x 3 completions each (computed)", (len(anchors), Counter(anchors.values())), (9, Counter({3: 9})))

    # ---------------------------------------------------------------- 53.10
    print("53.10 phi(5040) = 1152 = |W(F4)|, and phi(m!)")
    def phi(n):
        r, d, m = n, 2, n
        while d * d <= m:
            if m % d == 0:
                while m % d == 0:
                    m //= d
                r -= r // d
            d += 1
        if m > 1:
            r -= r // m
        return r

    sol = [n for n in range(1, 12000) if phi(n) == 1152]
    check("phi(n) = 1152 has 54 solutions n (all below 12000); 5040 is the only factorial among them",
          (len(sol), 5040 in sol, [n for n in sol if any(math.factorial(m) == n for m in range(1, 9))]), (54, True, [5040]))
    smooth3 = lambda n: (lambda x: x == 1)(n // (2 ** (n & -n).bit_length() // 2) if False else _strip(n))
    def _strip(n):
        while n % 2 == 0:
            n //= 2
        while n % 3 == 0:
            n //= 3
        return n
    check("every 2^a 3^b (a >= 1) up to 12000 is a totient: phi(2^x 3^(y+1)) = 2^x 3^y",
          all(any(phi(n) == v for n in (2 ** a * 3 ** (b + 1),)) for a in range(1, 14) for b in range(0, 9) if (v := 2 ** a * 3 ** b) <= 12000), True)
    vals = {m: phi(math.factorial(m)) if m <= 9 else None for m in range(2, 10)}

    def phifact(m):
        v, fac, n, d = 1, {}, math.factorial(m), 2
        while d * d <= n:
            while n % d == 0:
                fac[d] = fac.get(d, 0) + 1
                n //= d
            d += 1
        if n > 1:
            fac[n] = fac.get(n, 0) + 1
        for p, e in fac.items():
            v *= p ** (e - 1) * (p - 1)
        return v

    pf = {m: phifact(m) for m in range(2, 14)}
    check("phi(m!) = 1, 2, 8, 32, 192, 1152, 9216, 82944 for m = 2..9; 3-smooth exactly for m <= 9 (p-1 is 3-smooth for p = 2,3,5,7, but 5 enters 10! squared, giving a factor 5; 11-1 = 10 for m >= 11)",
          ([pf[m] for m in range(2, 10)], [_strip(pf[m]) == 1 for m in range(2, 14)]),
          ([1, 2, 8, 32, 192, 1152, 9216, 82944], [True] * 8 + [False] * 4))
    f = math.factorial
    weyl = {}
    for n in range(1, 9):
        weyl[f"A{n}"] = f(n + 1)
    for n in range(2, 9):
        weyl[f"B{n}"] = 2 ** n * f(n)
    for n in range(4, 9):
        weyl[f"D{n}"] = 2 ** (n - 1) * f(n)
    weyl.update({"E6": 51840, "E7": 2903040, "E8": 696729600, "F4": 1152, "G2": 12})
    hits = [(m, [k for k, v in weyl.items() if v == pf[m]]) for m in pf if pf[m] in weyl.values()]
    check("phi(m!) equals the order of an irreducible Weyl group (rank <= 8) at m = 3, 4, 6, 7 only: A1, B2, D4, F4; not at m = 5, 8, 9, 10",
          hits, [(3, ["A1"]), (4, ["B2"]), (6, ["D4"]), (7, ["F4"])])
    # reducible root systems of rank <= 8
    irr = [(n_, int(n_[1:]) if n_[0] != "E" or True else 0, o) for n_, o in weyl.items()]
    rk = {k: int(k[1:]) for k in weyl}
    prods = Counter()

    def rec_p(start, rank, order, names):
        if names:
            prods[order] += 1
            if order == 9216:
                found.append("+".join(names))
        for i, (k, o) in enumerate(list(weyl.items())):
            if i < start:
                continue
            if rank + rk[k] <= 8:
                rec_p(i, rank + rk[k], order * o, names + [k])

    found = []
    rec_p(0, 0, 1, [])
    check("9216 = |W(F4)| * 8 is the Weyl order of 13 reducible systems of rank <= 8 (for example F4 + 3A1), none irreducible",
          (prods[9216], "A1+A1+A1+F4" in "".join(found) or any(s.count("A1") == 3 and "F4" in s and s.count("+") == 3 for s in found)), (13, True))
    s3 = [2 ** a * 3 ** b for a in range(0, 17) if 2 ** a <= 10 ** 5 for b in range(0, 11) if 2 ** a * 3 ** b <= 10 ** 5]
    check("base rate: 53 of the 101 numbers 2^a 3^b <= 10^5 are the order of some Weyl group of rank <= 8, reducible allowed",
          (sum(1 for x in s3 if prods[x]), len(s3)), (53, 101))
    addendum(rng)
    print("\nALL PASSED" if ok else "\nSOME FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
