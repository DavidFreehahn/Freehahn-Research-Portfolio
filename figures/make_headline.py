#!/usr/bin/env python3
"""Figures for "Headline findings" on the landing page.

Every number drawn is recomputed here from definitions, by a route separate from the certificate that proves it,
and asserted against the record; exits 1 on any mismatch. Needs NumPy, SciPy, Matplotlib, Pillow, mpmath, SymPy.

    figures/headline/ring5040.png      the 32 square roots of 1 mod 5040; the order census of (Z/5040)^x against W(F4)
    figures/headline/gs_sophie.png     the share of Sophie Germain primes in GS, and the class-density ratio, up to 10^7
    figures/headline/e8_petrie.png     the 240 roots of E8 in its Coxeter plane
    figures/headline/golay_leech.png   the Golay weight enumerator; the 196560 Leech minimal vectors by shape
    figures/headline/gross_zagier.png  every prime in j(t1) - j(t2) against the Gross-Zagier bound d1 d2 / 4
    figures/headline/goldberg.png      the Goldberg polyhedron GP(12,6): 5040 vertices
    figures/headline/goldberg.gif      the same, turning

    python3 figures/make_headline.py        (about a minute)
"""
import itertools, math, os, sys, time
from collections import Counter
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection, PolyCollection
from matplotlib.lines import Line2D
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator

HERE = Path(__file__).resolve().parent
OUT = HERE / 'headline'
OUT.mkdir(exist_ok=True)
FAILS, FIGS = [], {}
T0 = time.time()


def check(name, ok, detail=''):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f'  ({detail})' if detail else ''), flush=True)
    if not ok:
        FAILS.append(name)


plt.rcParams.update({'font.size': 9, 'axes.titlesize': 9, 'axes.labelsize': 9, 'xtick.labelsize': 7, 'ytick.labelsize': 7,
                     'legend.fontsize': 8, 'legend.frameon': False, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.linewidth': 0.6, 'xtick.major.width': 0.6, 'ytick.major.width': 0.6, 'xtick.direction': 'out',
                     'ytick.direction': 'out', 'axes.titlelocation': 'left', 'axes.titleweight': 'normal',
                     'savefig.dpi': 400, 'savefig.bbox': 'tight', 'savefig.pad_inches': 0.1})
FOCAL, GREY, LIGHT, ORANGE = '#1f3a93', '#6b6b6b', '#b9bfcf', '#E69F00'


def letter(ax, s, dx=-0.16, dy=1.02):
    ax.text(dx, dy, s, transform=ax.transAxes, fontsize=10, fontweight='bold', va='bottom', ha='left')


# ================================================================ 1. the ring Z/5040
M = 5040
roots1 = [x for x in range(M) if x * x % M == 1]
units = [a for a in range(1, M) if math.gcd(a, M) == 1]


def mult_order(a):
    k, x = 1, a
    while x != 1:
        x = x * a % M; k += 1
    return k


uo = Counter(mult_order(a) for a in units)
check('mod 5040: 32 square roots of 1; the least above 1 is 71 and 71^2 = 1 + 5040', len(roots1) == 32 and roots1[1] == 71 and 71 * 71 == 5041)
check('(Z/5040)^x: 1152 units of orders 1, 2, 3, 4, 6, 12 counted 1, 31, 8, 96, 248, 768 (exponent 12)',
      len(units) == 1152 and uo == {1: 1, 2: 31, 3: 8, 4: 96, 6: 248, 12: 768}, f'{dict(sorted(uo.items()))}')
# W(F4) from its 48 reflections
F4 = [np.array(v, float) for v in itertools.product((1, 0, -1), repeat=4) if sum(abs(t) for t in v) in (1, 2)]
F4 += [np.array(v, float) / 2 for v in itertools.product((1, -1), repeat=4)]
check('F4 has 48 roots (24 long, 24 short)', len(F4) == 48)
refl = [np.rint(2 * (np.eye(4) - 2 * np.outer(r, r) / (r @ r))).astype(int) for r in F4]   # entries in {0, +-1/2, +-1}, doubled
seen = {tuple((2 * np.eye(4, dtype=int)).ravel())}
group, frontier = [2 * np.eye(4, dtype=int)], [2 * np.eye(4, dtype=int)]
while frontier:
    nxt = []
    for A in frontier:
        for Rm in refl:
            B = (Rm @ A) // 2
            k_ = tuple(B.ravel())
            if k_ not in seen:
                seen.add(k_); group.append(B); nxt.append(B)
    frontier = nxt


def mat_order(A):
    I2, X, k = 2 * np.eye(4, dtype=int), A.copy(), 1
    while not np.array_equal(X, I2):
        X = (X @ A) // 2; k += 1
    return k


wo = Counter(mat_order(A) for A in group)
check('W(F4): 1152 elements of orders 1, 2, 3, 4, 6, 8, 12 counted 1, 139, 80, 228, 464, 144, 96 (20.2)',
      len(group) == 1152 and wo == {1: 1, 2: 139, 3: 80, 4: 228, 6: 464, 8: 144, 12: 96}, f'{dict(sorted(wo.items()))}')

fig = plt.figure(figsize=(7.2, 3.2))
a1 = fig.add_axes([0.0, 0.02, 0.42, 0.86])
th = np.linspace(0, 2 * math.pi, 600)
a1.plot(np.cos(th), np.sin(th), color=LIGHT, lw=0.8)
ang = lambda x: math.pi / 2 - 2 * math.pi * x / M
for x in roots1:
    special = x in (1, 71, M - 71, M - 1)
    a1.plot(math.cos(ang(x)), math.sin(ang(x)), 'o', ms=5 if special else 3.5, color=FOCAL if x == 71 else (GREY if special else '#7f8fc0'))
for x, lab, xy, ha in ((1, '1', (0.10, 1.27), 'left'), (71, '71', (0.42, 1.12), 'left'), (M - 71, '−71 = 4969', (-0.42, 1.12), 'right'),
                       (M - 1, '−1 = 5039', (-0.10, 1.27), 'right')):
    a1.annotate(lab, xy=(math.cos(ang(x)), math.sin(ang(x))), xytext=xy, ha=ha, va='center', fontsize=8,
                color=FOCAL if x == 71 else GREY, arrowprops=dict(arrowstyle='-', color=LIGHT, lw=0.6, shrinkA=0, shrinkB=3))
a1.text(0, 0, '32 square roots of 1\nmod 5040', ha='center', va='center', fontsize=8, color=GREY)
a1.set_xlim(-1.6, 1.6); a1.set_ylim(-1.15, 1.4); a1.set_aspect('equal'); a1.axis('off')
fig.text(0.0, 0.93, 'a', fontsize=10, fontweight='bold', va='bottom')
fig.text(0.035, 0.93, '71 is the least unit of order 2', fontsize=9, va='bottom')
a2 = fig.add_axes([0.53, 0.16, 0.46, 0.7])
orders = [1, 2, 3, 4, 6, 8, 12]
xx = np.arange(len(orders))
a2.bar(xx - 0.2, [uo.get(o, 0) for o in orders], 0.38, color=GREY, label='$(\\mathbb{Z}/5040)^\\times$')
a2.bar(xx + 0.2, [wo.get(o, 0) for o in orders], 0.38, color=FOCAL, label='$W(F_4)$')
for i, o in enumerate(orders):
    if uo.get(o, 0) == 0:
        a2.text(i - 0.2, 12, '–', ha='center', va='bottom', fontsize=8, color=GREY)
a2.set_xticks(xx); a2.set_xticklabels([str(o) for o in orders]); a2.set_xlabel('Order of the element')
a2.set_ylabel('Elements (of 1152)'); a2.set_ylim(0, 820)
a2.legend(loc='upper left')
fig.text(0.49, 0.93, 'b', fontsize=10, fontweight='bold', va='bottom')
fig.text(0.525, 0.93, '1152 elements twice, not the same group', fontsize=9, va='bottom')
fig.savefig(OUT / 'ring5040.png')
FIGS['ring5040'] = fig

# ================================================================ 2. GS and Sophie Germain primes
N = 2 * 10 ** 7 + 2
isp = np.ones(N, dtype=bool); isp[:2] = False
for p in range(2, math.isqrt(N) + 1):
    if isp[p]:
        isp[p * p::p] = False
GS210 = {11, 23, 41, 53, 71, 83, 101, 113, 131, 143, 157, 173, 191, 197}
r = np.arange(630)
inGS = np.array([(x % 210 in GS210) and (x % 9 in (1, 2, 5, 8)) for x in range(630)])
unit630 = np.gcd(r, 630) == 1
sg_adm = unit630 & (np.gcd(2 * r + 1, 630) == 1)
check('GS: 40 of the 144 unit classes mod 630; Sophie Germain primes p > 7 can lie in 45 classes, 30 of them in GS',
      int(inGS.sum()) == 40 and int((inGS & unit630).sum()) == 40 and int(unit630.sum()) == 144 and int(sg_adm.sum()) == 45
      and int((sg_adm & inGS).sum()) == 30)
gs_small = [p for p in range(2, 100) if isp[p] and inGS[p % 630]]
check('the GS primes below 100 are 11, 23, 41, 53, 71, 83', gs_small == [11, 23, 41, 53, 71, 83], f'{gs_small}')
X = 10 ** 7
P = np.flatnonzero(isp[:X + 1])
SG = P[(P > 7) & isp[2 * P + 1]]
g = inGS[SG % 630]
share = g.mean()
ratio = (share / 40) / ((1 - share) / 104)
check('below 10^7: GS share of Sophie Germain primes 0.669 (prediction 2/3); density ratio 5.24 (prediction 26/5 = 5.2)',
      f'{share:.3f}' == '0.669' and f'{ratio:.2f}' == '5.24', f'share {share:.4f}, ratio {ratio:.3f}, n = {len(SG):,}')
cum = np.cumsum(g) / np.arange(1, len(g) + 1)
xs = SG.astype(float)
i0 = int(np.searchsorted(SG, 1000))
pick = np.unique(np.round(np.logspace(np.log10(i0), np.log10(len(SG) - 1), 400)).astype(int))
cratio = np.full_like(cum, np.nan)
ok_ = cum < 1
cratio[ok_] = (cum[ok_] / 40) / ((1 - cum[ok_]) / 104)

fig, (b1, b2) = plt.subplots(1, 2, figsize=(7.2, 2.8), gridspec_kw=dict(wspace=0.45))
b1.axhline(2 / 3, color=GREY, lw=0.8, ls='--')
b1.plot(xs[pick], cum[pick], color=FOCAL, lw=1.4)
b1.set_xscale('log'); b1.set_ylim(0.55, 0.8)
b1.xaxis.set_major_locator(FixedLocator([1e3, 1e4, 1e5, 1e6, 1e7]))
b1.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f'$10^{int(round(math.log10(v)))}$'))
b1.xaxis.set_minor_locator(NullLocator())
b1.set_xlabel('Sophie Germain primes $p\\leq x$'); b1.set_ylabel('Share in GS')
b1.text(1e7, 2 / 3 + 0.03, 'predicted: 30 of 45 classes = 2/3', fontsize=7, color=GREY, va='bottom', ha='right')
b1.set_title('Two thirds of them are GS primes')
letter(b1, 'a', dx=-0.22)
b2.axhline(26 / 5, color=GREY, lw=0.8, ls='--')
b2.plot(xs[pick], cratio[pick], color=FOCAL, lw=1.4)
b2.set_xscale('log'); b2.set_ylim(3, 8)
b2.xaxis.set_major_locator(FixedLocator([1e3, 1e4, 1e5, 1e6, 1e7]))
b2.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f'$10^{int(round(math.log10(v)))}$'))
b2.xaxis.set_minor_locator(NullLocator())
b2.set_xlabel('Sophie Germain primes $p\\leq x$'); b2.set_ylabel('Density per class, GS / other')
b2.text(1e7, 26 / 5 + 0.9, 'predicted: 26/5 = 5.2', fontsize=7, color=GREY, va='bottom', ha='right')
b2.set_title('Per class, GS holds 5.2 times as many')
letter(b2, 'b', dx=-0.22)
fig.savefig(OUT / 'gs_sophie.png')
FIGS['gs_sophie'] = fig

# ================================================================ 3. E8 in its Coxeter plane
E8 = []
for i, j in itertools.combinations(range(8), 2):
    for si, sj in itertools.product((1, -1), repeat=2):
        v = [0.0] * 8; v[i], v[j] = si, sj
        E8.append(v)
for signs in itertools.product((1, -1), repeat=8):
    if signs.count(-1) % 2 == 0:
        E8.append([s / 2 for s in signs])
R = np.array(E8)
w = np.random.default_rng(11).normal(size=8)
pos = R[R @ w > 0]
sums = {tuple(np.round(a + b, 6)) for a in pos for b in pos}
simple = np.array([a for a in pos if tuple(np.round(a, 6)) not in sums])
C = np.eye(8)
for a in simple:
    C = C @ (np.eye(8) - np.outer(a, a))
ev, V = np.linalg.eig(C)
k = int(np.argmin(np.abs(ev - np.exp(2j * math.pi / 30))))
u1, u2 = np.real(V[:, k]), np.imag(V[:, k])
u1 /= np.linalg.norm(u1); u2 -= (u2 @ u1) * u1; u2 /= np.linalg.norm(u2)
XY = np.c_[R @ u1, R @ u2]
rad = np.round(np.hypot(*XY.T), 6)
rings = Counter(rad.tolist())
check('E8: 120 positive roots, 8 simple; the Coxeter element has eigenvalue exp(2 pi i/30) (Coxeter number 30); '
      'the 240 roots fall on 8 rings of 30 in the Coxeter plane', len(pos) == 120 and len(simple) == 8 and abs(ev[k] - np.exp(2j * math.pi / 30)) < 1e-9
      and sorted(rings.values()) == [30] * 8, f'{sorted(rings.values())}')
G = R @ R.T
ei, ej = np.nonzero(np.triu(np.isclose(G, 1)))
check('the root polytope 4_21: 6720 edges (pairs at inner product 1)', len(ei) == 6720)
ring_rank = {r_: i for i, r_ in enumerate(sorted(rings))}
cmap = plt.get_cmap('viridis')
fig, c1 = plt.subplots(figsize=(3.6, 3.6))
segs = np.stack([XY[ei], XY[ej]], axis=1)
c1.add_collection(LineCollection(segs, colors=(0.55, 0.6, 0.75, 0.06), linewidths=0.3))
c1.scatter(*XY.T, s=7, c=[cmap(ring_rank[r_] / 7 * 0.9) for r_ in rad], zorder=3, linewidths=0)
c1.set_aspect('equal'); c1.axis('off')
c1.set_title('The 240 roots of $E_8$ in its Coxeter plane: 8 rings of 30', fontsize=9)
fig.savefig(OUT / 'e8_petrie.png')
FIGS['e8_petrie'] = fig

# ================================================================ 4. Golay and Leech
A_ROWS = """0 1 1 1 1 1 1 1 1 1 1 1
1 1 1 0 1 1 1 0 0 0 1 0
1 0 1 1 0 1 1 1 0 0 0 1
1 1 0 1 1 0 1 1 1 0 0 0
1 0 1 0 1 1 0 1 1 1 0 0
1 0 0 1 0 1 1 0 1 1 1 0
1 0 0 0 1 0 1 1 0 1 1 1
1 1 0 0 0 1 0 1 1 0 1 1
1 1 1 0 0 0 1 0 1 1 0 1
1 1 1 1 0 0 0 1 0 1 1 0
1 0 1 1 1 0 0 0 1 0 1 1
1 1 0 1 1 1 0 0 0 1 0 1"""                                    # the matrix A printed under Headline finding 7
A = np.array([[int(t) for t in row.split()] for row in A_ROWS.split('\n')])
Gm = np.hstack([np.eye(12, dtype=int), A])
check('the printed generator [I | A]: A A^T = I (mod 2), rows of weight 0 mod 4', np.array_equal(A @ A.T % 2, np.eye(12, dtype=int))
      and all(r_.sum() % 4 == 0 for r_ in Gm))
msgs = np.array(list(itertools.product((0, 1), repeat=12)))
code = msgs @ Gm % 2
wts = Counter(code.sum(1).tolist())
check('Golay code: 4096 words, weight enumerator 1 + 759 x^8 + 2576 x^12 + 759 x^16 + x^24', wts == {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1})
octads = code[code.sum(1) == 8]
vecs = []
for o in octads:
    idx = np.flatnonzero(o)
    for signs in itertools.product((1, -1), repeat=7):
        s = list(signs) + [int(np.prod(signs))]                     # an even number of minus signs
        v = np.zeros(24, dtype=np.int8); v[idx] = 2 * np.array(s); vecs.append(v)
n2 = len(vecs)
for c in code:
    for i in range(24):
        v = (1 - 2 * c).astype(np.int8)                                  # +-1 by the codeword
        v[i] = -3 * v[i]
        vecs.append(v)
n3 = len(vecs) - n2
for i, j in itertools.combinations(range(24), 2):
    for si, sj in itertools.product((4, -4), repeat=2):
        v = np.zeros(24, dtype=np.int8); v[i], v[j] = si, sj; vecs.append(v)
n4 = len(vecs) - n2 - n3
L = np.array(vecs, dtype=np.int32)
norms = (L * L).sum(1)
uniq = len({row.tobytes() for row in L.astype(np.int8)})
rng = np.random.default_rng(1)
sample = L[rng.choice(len(L), 1500, replace=False)]
ips = set()
for k0 in range(0, 1500, 100):
    ips |= set(np.unique(sample[k0:k0 + 100] @ L.T).tolist())
check('Leech minimal vectors from this code: 97152 of shape (+-2^8, 0^16), 98304 of shape (-+3, +-1^23), 1104 of shape (+-4^2, 0^22), '
      'all distinct, all of norm 32 (scale sqrt 8), total 196560 = 39 * 7!', (n2, n3, n4) == (97152, 98304, 1104) and uniq == 196560
      and set(norms.tolist()) == {32} and 196560 == 39 * math.factorial(7))
check('inner products of 1500 sampled minimal vectors with all 196560 lie in {0, +-8, +-16, +-32} (a kissing configuration)',
      ips <= {0, 8, -8, 16, -16, 32, -32}, f'{sorted(ips)}')

fig, (d1, d2) = plt.subplots(1, 2, figsize=(7.2, 2.6), gridspec_kw=dict(width_ratios=[1, 1.0], wspace=0.85))
ws = [0, 8, 12, 16, 24]
d1.bar(range(5), [wts[x] for x in ws], color=FOCAL, width=0.6)
for i, x in enumerate(ws):
    d1.text(i, wts[x] + 40, f'{wts[x]:,}', ha='center', va='bottom', fontsize=7)
d1.set_xticks(range(5)); d1.set_xticklabels([str(x) for x in ws]); d1.set_xlabel('Weight')
d1.set_ylabel('Codewords (of 4096)'); d1.set_ylim(0, 2900)
d1.set_title('The printed Golay code')
letter(d1, 'a')
parts = [('$(\\pm2^8,0^{16})$, octads', n2), ('$(\\mp3,\\pm1^{23})$, codewords', n3), ('$(\\pm4^2,0^{22})$', n4)]
yy = np.arange(3)[::-1]
d2.barh(yy, [v for _, v in parts], color=FOCAL, height=0.55)
for y_, (lab, v) in zip(yy, parts):
    d2.text(v + 2000, y_, f'{v:,}', va='center', fontsize=8)
d2.set_yticks(yy); d2.set_yticklabels([l for l, _ in parts]); d2.tick_params(axis='y', length=0)
d2.set_xlim(0, 1.25e5); d2.set_xticks([0, 50000, 100000]); d2.set_xticklabels(['0', '50k', '100k'])
d2.set_xlabel('Minimal vectors of the Leech lattice, by shape')
d2.set_title('196,560 = 39 · 7!, built from this code', x=-0.55)
letter(d2, 'b', dx=-0.75)
fig.savefig(OUT / 'golay_leech.png')
FIGS['golay_leech'] = fig

# ================================================================ 5. Gross-Zagier
import mpmath
from sympy import factorint
mpmath.mp.dps = 60
DISC = [3, 4, 7, 8, 11, 19, 43, 67, 163]


def jval(d):
    tau = mpmath.mpc(0, mpmath.sqrt(d) / 2) if d % 4 == 0 else mpmath.mpc(0.5, mpmath.sqrt(d) / 2)
    q = mpmath.exp(2j * mpmath.pi * tau)
    e4 = 1 + 240 * mpmath.nsum(lambda n: n ** 3 * q ** n / (1 - q ** n), [1, mpmath.inf])
    delta = q * mpmath.qp(q) ** 24
    return e4 ** 3 / delta


J = {}
for d in DISC:
    v = jval(d)
    J[d] = int(mpmath.nint(v.real))
    assert abs(v.real - J[d]) < 1e-20 and abs(v.imag) < 1e-20
check('j at the class-number-1 points: 0, 1728, -15^3, 20^3, -32^3, -96^3, -960^3, -5280^3, -640320^3',
      [J[d] for d in DISC] == [0, 1728, -15 ** 3, 20 ** 3, -32 ** 3, -96 ** 3, -960 ** 3, -5280 ** 3, -640320 ** 3])
pairs = [(a, b) for a, b in itertools.combinations(DISC, 2) if math.gcd(a, b) == 1]
pts, worst = [], 0
for a, b in pairs:
    f = factorint(abs(J[a] - J[b]))
    for p_ in f:
        pts.append((a * b / 4, p_))
        worst = max(worst, p_ / (a * b / 4))
f43 = factorint((J[43] - J[163]) ** 2)
check('J(-43,-163)^2 = 2^38 3^12 5^6 7^6 37^2 433^2 (the CI line for gross_zagier.py)', f43 == {2: 38, 3: 12, 5: 6, 7: 6, 37: 2, 433: 2}, f'{f43}')
check(f'Gross-Zagier: every prime dividing j(t1) - j(t2) is at most d1 d2 / 4, for all {len(pairs)} coprime pairs of the nine '
      'class-number-1 discriminants', worst <= 1, f'largest ratio p / (d1 d2/4) = {worst:.3f}')

fig, e1 = plt.subplots(figsize=(7.2, 2.9))
bx = np.array([t[0] for t in pts]); py = np.array([t[1] for t in pts])
lim = (1, 1e4)
e1.plot(lim, lim, color=GREY, lw=0.8, ls='--')
e1.fill_between(lim, lim, [1e5, 1e5], color='#f3d6d6', alpha=0.5, lw=0)
e1.scatter(bx, py, s=14, color=FOCAL, zorder=3)
e1.set_xscale('log'); e1.set_yscale('log'); e1.set_xlim(*lim); e1.set_ylim(1, 1e4)
for ax_ in (e1.xaxis, e1.yaxis):
    ax_.set_major_locator(FixedLocator([1, 10, 100, 1000, 1e4]))
    ax_.set_major_formatter(FuncFormatter(lambda v, _: {1: '1', 10: '10', 100: '100', 1000: '1k', 1e4: '10k'}.get(v, '')))
    ax_.set_minor_locator(NullLocator())
e1.text(2.2, 2500, 'no prime may lie here', fontsize=8, color='#9a4a4a')
e1.set_xlabel('Bound $d_1d_2/4$ for the pair')
e1.set_ylabel('Prime dividing $j(\\tau_1)-j(\\tau_2)$')
e1.set_title(f'Every prime in the {len(pairs)} singular-moduli differences is below the Gross–Zagier bound')
fig.savefig(OUT / 'gross_zagier.png')
FIGS['gross_zagier'] = fig

# ================================================================ 6. the Goldberg polyhedron GP(12,6)
from scipy.spatial import ConvexHull
m_, n_ = 12, 6
T = m_ * m_ + m_ * n_ + n_ * n_
sols = [(a, b) for a in range(0, 64) for b in range(0, a + 1) if 20 * (a * a + a * b + b * b) == 5040]
check('GP(m,n) has 20(m^2+mn+n^2) vertices; 5040 needs m^2+mn+n^2 = 252, and (12,6) is the only solution with m >= n >= 0',
      T == 252 and sols == [(12, 6)], f'{sols}')
phi = (1 + 5 ** 0.5) / 2
ico = np.array([(-1, phi, 0), (1, phi, 0), (-1, -phi, 0), (1, -phi, 0), (0, -1, phi), (0, 1, phi), (0, -1, -phi), (0, 1, -phi),
                (phi, 0, -1), (phi, 0, 1), (-phi, 0, -1), (-phi, 0, 1)], float)
ico /= np.linalg.norm(ico[0])
faces = ConvexHull(ico).simplices
e1v, e2v = np.array([1.0, 0.0]), np.array([0.5, math.sqrt(3) / 2])
P0, P1, P2 = np.zeros(2), m_ * e1v + n_ * e2v, -n_ * e1v + (m_ + n_) * e2v
Tri = np.array([P1 - P0, P2 - P0]).T
pts3 = []
for f in faces:
    a_, b_, c_ = ico[f]
    if np.dot(np.cross(b_ - a_, c_ - a_), a_) < 0:
        b_, c_ = c_, b_
    for i in range(-n_ - 1, m_ + 1):
        for j in range(0, m_ + n_ + 1):
            p = i * e1v + j * e2v
            l1, l2 = np.linalg.solve(Tri, p)
            l0 = 1 - l1 - l2
            if min(l0, l1, l2) >= -1e-9:
                x = l0 * a_ + l1 * b_ + l2 * c_
                pts3.append(x / np.linalg.norm(x))
pts3 = np.unique(np.round(np.array(pts3), 9), axis=0)
hull = ConvexHull(pts3)
tri = hull.simplices
cent = pts3[tri].mean(1)
cent /= np.linalg.norm(cent, axis=1, keepdims=True)
deg = Counter(tri.ravel().tolist())
check('geodesic dual: 10T+2 = 2522 points, 20T = 5040 triangles; so GP(12,6) has V = 5040, E = 7560, F = 2522 '
      '(12 pentagons, 2510 hexagons)', len(pts3) == 2522 and len(tri) == 5040 and Counter(deg.values()) == {5: 12, 6: 2510},
      f'{len(pts3)} points, {len(tri)} triangles, face sizes {dict(Counter(deg.values()))}')
faces_of = {}
for t_i, t in enumerate(tri):
    for v in t:
        faces_of.setdefault(int(v), []).append(t_i)
polys, is_pent, normals = [], [], []
for v, ts in faces_of.items():
    c0 = pts3[v]
    ref = np.cross(c0, [0.3, 0.5, 0.8]); ref /= np.linalg.norm(ref); ref2 = np.cross(c0, ref)
    ring = sorted(ts, key=lambda t_: math.atan2(cent[t_] @ ref2, cent[t_] @ ref))
    polys.append(cent[ring]); is_pent.append(len(ts) == 5); normals.append(c0)
normals = np.array(normals)
LIGHTDIR = np.array([-0.4, 0.5, 0.75]); LIGHTDIR /= np.linalg.norm(LIGHTDIR)


def render_goldberg(ax, Rot, ring_size=70):
    ax.cla()
    vis, cols = [], []
    for poly, pent, nrm in zip(polys, is_pent, normals):
        n2_ = Rot @ nrm
        if n2_[2] <= 0:
            continue
        P = (Rot @ poly.T).T
        shade = 0.45 + 0.55 * max(0.0, float(n2_ @ LIGHTDIR))
        base = np.array([0.90, 0.62, 0.0]) if pent else np.array([0.55, 0.62, 0.82])
        vis.append(P[:, :2]); cols.append(np.clip(base * shade + 0.08, 0, 1))
    ax.add_collection(PolyCollection(vis, facecolors=cols, edgecolors=(0.15, 0.17, 0.3, 0.55), linewidths=0.15))
    pc = [(Rot @ nrm) for nrm, pent in zip(normals, is_pent) if pent and (Rot @ nrm)[2] > 0]
    if pc:
        pc = np.array(pc)
        ax.scatter(pc[:, 0], pc[:, 1], s=ring_size, facecolors='none', edgecolors='#E69F00', linewidths=1.6, zorder=5)
    ax.set_xlim(-1.03, 1.03); ax.set_ylim(-1.03, 1.03); ax.set_aspect('equal'); ax.axis('off')


def rod(axis, a):
    k_ = axis / np.linalg.norm(axis)
    K = np.array([[0, -k_[2], k_[1]], [k_[2], 0, -k_[0]], [-k_[1], k_[0], 0]])
    return np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K


def rot(ax_, a):
    c, s = math.cos(a), math.sin(a)
    if ax_ == 'y':
        return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


R0 = rot('x', 0.35) @ rot('y', 0.6)
PENT_AXIS = pts3[[v for v, d_ in deg.items() if d_ == 5][0]]
Rtest = rod(PENT_AXIS, 2 * math.pi / 5)
from scipy.spatial import cKDTree
dist, _ = cKDTree(pts3).query(pts3 @ Rtest.T)
check('a fifth of a turn about a pentagon centre maps GP(12,6) onto itself (so the animation loops)', float(dist.max()) < 1e-7,
      f'largest displacement {dist.max():.1e}')
fig, g1 = plt.subplots(figsize=(3.6, 3.6))
render_goldberg(g1, R0)
g1.set_title('GP(12,6): 5,040 vertices, 12 pentagons', fontsize=9)
fig.savefig(OUT / 'goldberg.png')
FIGS['goldberg'] = fig

if os.environ.get('NO_GIF') != '1':
    from matplotlib import animation
    gfig = plt.figure(figsize=(3.2, 3.2), dpi=100)
    gax = gfig.add_axes([0, 0, 1, 1])
    nfr = 48

    def frame(i):
        render_goldberg(gax, R0 @ rod(PENT_AXIS, 2 * math.pi * i / nfr / 5), ring_size=60)   # a fifth of a turn about a pentagon: the loop closes by symmetry
        return []
    anim = animation.FuncAnimation(gfig, frame, frames=nfr, interval=60)
    anim.save(OUT / 'goldberg.gif', writer=animation.PillowWriter(fps=12), dpi=100)
    plt.close(gfig)
    print(f'   GIF: {(OUT / "goldberg.gif").stat().st_size / 1e6:.2f} MB')

if os.environ.get('KEEP_FIGS') != '1':
    plt.close('all')
print(f"\n{'all checks pass' if not FAILS else f'{len(FAILS)} checks fail'}; figures in {OUT.relative_to(HERE.parent)} ({time.time() - T0:.0f}s)")
if __name__ == '__main__':
    sys.exit(1 if FAILS else 0)
