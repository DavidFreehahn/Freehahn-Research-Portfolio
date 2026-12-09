#!/usr/bin/env python3
"""Figures for "Latest results" on the landing page: Hurwitz frames, the N = 16 Adinkras, the prime word, the 71/127 lock.

Every number drawn is recomputed here by a route separate from the certificate that proves it and asserted
against the record; numbers that only a certificate can give are read from its recorded run in docs/verification/.
Exits 1 on any mismatch. Needs NumPy, Matplotlib and Pillow (for the GIF).

    figures/latest/hurwitz_frames.png   the 24 Hurwitz units (the 24-cell) in three frames, and how W cycles them
    figures/latest/hurwitz_frames.gif   W = right multiplication by (1+i+j+k)/2, applied continuously
    figures/latest/adinkra16.png        the two N = 16 Adinkra graphs: one spectrum, two distance profiles
    figures/latest/prime_word.png       the 1,200 extra absorptions, and constellation counts against Hardy-Littlewood
    figures/latest/lock127.png          how many of 8 <= n <= 55 each test excludes

    python3 figures/make_latest.py          (about a minute: a sieve to 10^8)
"""
import itertools, math, os, re, sys, time
from collections import Counter
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import animation
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch

HERE = Path(__file__).resolve().parent
OUT = HERE / 'latest'
OUT.mkdir(exist_ok=True)
LOGS = HERE.parent / 'docs' / 'verification'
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
FOCAL, GREY, LIGHT = '#1f3a93', '#6b6b6b', '#b9bfcf'
FRAME_COL = ['#0072B2', '#E69F00', '#009E73']


def letter(ax, s, dx=-0.16, dy=1.02):
    (ax.text2D if hasattr(ax, 'text2D') else ax.text)(dx, dy, s, transform=ax.transAxes, fontsize=10, fontweight='bold', va='bottom', ha='left')


# ================================================================ 1. Hurwitz units, three frames, W
def qmul(a, b):
    a1, b1, c1, d1 = a; a2, b2, c2, d2 = b
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


units = [tuple(float(s * (k == i)) for k in range(4)) for i in range(4) for s in (1, -1)]
units += [tuple(s / 2 for s in sg) for sg in itertools.product((1, -1), repeat=4)]
U = np.array(units)


def frame_of(u):
    if max(abs(x) for x in u) == 1:
        return 0
    return 1 if sum(x < 0 for x in u) % 2 == 0 else 2


frames = np.array([frame_of(u) for u in units])
qH = (0.5, 0.5, 0.5, 0.5)
img = [qmul(u, qH) for u in units]
key = {tuple(np.round(u, 9)): i for i, u in enumerate(units)}
perm = [key[tuple(np.round(v, 9))] for v in img]
frame_map = {f: {frames[perm[i]] for i in range(24) if frames[i] == f} for f in range(3)}
x = qH; order = 1
while tuple(np.round(x, 9)) != (1.0, 0.0, 0.0, 0.0):
    x = qmul(x, qH); order += 1
gram = U @ U.T
check('24 Hurwitz units of norm 1, in three frames of 8 (each frame 4 orthogonal pairs +-u)',
      len(U) == 24 and np.allclose((U * U).sum(1), 1) and Counter(frames.tolist()) == {0: 8, 1: 8, 2: 8} and
      all(np.allclose(gram[np.ix_(frames == f, frames == f)] ** 2, (np.abs(gram[np.ix_(frames == f, frames == f)]) == 1)) for f in range(3)))
check('W = right multiplication by (1+i+j+k)/2 has order 6, permutes the units, and moves frame 1 -> 2 -> 3 -> 1',
      order == 6 and sorted(perm) == list(range(24)) and all(len(frame_map[f]) == 1 for f in range(3)) and
      sorted(next(iter(frame_map[f])) for f in range(3)) == [0, 1, 2] and all(next(iter(frame_map[f])) != f for f in range(3)),
      f'order {order}, frames {dict((f, next(iter(frame_map[f]))) for f in range(3))}')
# Construction A of the N = 4 code {0000, 1111}: minimal vectors of {x in Z^4 : x mod 2 in C}, scaled by 1/sqrt 2
CA = [v for v in itertools.product(range(-2, 3), repeat=4) if sum(t * t for t in v) == 4 and len({t % 2 for t in v}) == 1]
CA_set = {tuple(np.round(np.array(v) / 2, 9)) for v in CA}
check('Construction A of {0000, 1111} has 24 minimal vectors, exactly the 24 Hurwitz units (scaled): the 24-cell, D4',
      len(CA) == 24 and CA_set == set(key))
# the Weyl group of F4 from its 48 reflections, and Aut(K_{4,4}), both of order 1152 (Correction 20.2: not isomorphic)
F4 = [u for u in U] + [np.array(v, float) / 1 for v in itertools.product((1, 0, -1), repeat=4) if sum(abs(t) for t in v) == 2]
refl = [np.eye(4) - 2 * np.outer(r, r) / (r @ r) for r in F4]
seen = {tuple(np.round(np.eye(4), 6).ravel())}
frontier = [np.eye(4)]
while frontier:
    nxt = []
    for M in frontier:
        for Rm in refl:
            P = Rm @ M
            k_ = tuple(np.round(P, 6).ravel())
            if k_ not in seen:
                seen.add(k_); nxt.append(P)
    frontier = nxt
check('the 48 reflections of F4 generate a group of order 1152 = |W(F4)| = |Aut(K_{4,4})| = 2 (4!)^2', len(seen) == 1152 == 2 * 24 * 24,
      f'{len(seen)}')

edges = [(i, j) for i in range(24) for j in range(i + 1, 24) if abs(gram[i, j] - 0.5) < 1e-9]
check('the 24-cell: 96 edges (unit pairs at inner product 1/2), 8 at each vertex', len(edges) == 96)
rng = np.random.default_rng(3)
Q4, _ = np.linalg.qr(rng.normal(size=(4, 4)))
BASIS = Q4[:, :3]


def q_pow(t):
    th = t * math.pi / 3                                                       # qH = cos(pi/3) + sin(pi/3) (i+j+k)/sqrt3
    s = math.sin(th) / math.sqrt(3)
    return (math.cos(th), s, s, s)


def positions(t):
    q = q_pow(t)
    return np.array([qmul(u, q) for u in units]) @ BASIS


check('q(t) at t = 1 is (1+i+j+k)/2, so the motion ends where W does', np.allclose(q_pow(1), qH))


def draw_cell(ax, P, elev=16, azim=-50, size=26, lw=0.6):
    ax.cla()
    for i, j in edges:
        ax.plot(*np.c_[P[i], P[j]], color=LIGHT, lw=lw, alpha=0.8)
    for f in range(3):
        ax.scatter(*P[frames == f].T, s=size, color=FRAME_COL[f], depthshade=False, edgecolors='white', linewidths=0.4)
    lim = 1.05
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_zlim(-lim, lim)
    ax.set_box_aspect((1, 1, 1)); ax.view_init(elev=elev, azim=azim); ax.set_axis_off()


fig = plt.figure(figsize=(7.2, 3.2))
a1 = fig.add_axes([0.0, 0.0, 0.48, 0.92], projection='3d')
draw_cell(a1, positions(0))
fig.text(0.0, 0.94, 'a', fontsize=10, fontweight='bold', va='bottom')
fig.text(0.035, 0.94, 'The 24 Hurwitz units: three frames of 8', fontsize=9, va='bottom')
a1.legend(handles=[Line2D([], [], marker='o', ls='', color=FRAME_COL[f], ms=5, label=lab) for f, lab in
                   enumerate(['frame 1: ±1, ±i, ±j, ±k', 'frame 2: ½(±1±i±j±k), even signs', 'frame 3: ½(±1±i±j±k), odd signs'])],
          loc='lower left', bbox_to_anchor=(0.0, -0.04), fontsize=7, handletextpad=0.2)
a2 = fig.add_axes([0.56, 0.08, 0.42, 0.8])
a2.set_xlim(-1.6, 1.6); a2.set_ylim(-1.45, 1.55); a2.set_aspect('equal'); a2.axis('off')
pts = [(math.cos(math.pi / 2 + 2 * math.pi * f / 3), math.sin(math.pi / 2 + 2 * math.pi * f / 3)) for f in range(3)]
for f in range(3):
    a2.add_patch(plt.Circle(pts[f], 0.3, color=FRAME_COL[f]))
    a2.text(*pts[f], f'frame {f + 1}', ha='center', va='center', fontsize=8, color='white', fontweight='bold')
for f in range(3):
    g = next(iter(frame_map[f]))
    p0, p1 = np.array(pts[f]), np.array(pts[g])
    d = (p1 - p0) / np.linalg.norm(p1 - p0)
    a2.add_patch(FancyArrowPatch(p0 + 0.36 * d, p1 - 0.36 * d, arrowstyle='-|>', mutation_scale=10, color=GREY, lw=1.0,
                                 connectionstyle='arc3,rad=-0.25'))
a2.text(0, -0.05, 'W', ha='center', va='center', fontsize=11, color=GREY, style='italic')
a2.text(0, -1.42, 'W: right multiplication by ½(1+i+j+k), order 6\n|Aut| = 1152 = |W(F₄)|', ha='center', va='bottom', fontsize=8)
fig.text(0.56, 0.94, 'b', fontsize=10, fontweight='bold', va='bottom')
fig.text(0.595, 0.94, 'W moves each frame onto the next', fontsize=9, va='bottom')
fig.savefig(OUT / 'hurwitz_frames.png')
FIGS['hurwitz_frames'] = fig

if os.environ.get('NO_GIF') != '1':
    gfig = plt.figure(figsize=(4.0, 4.0), dpi=100)
    gax = gfig.add_axes([0, 0, 1, 1], projection='3d')
    nfr = 90

    def frame(i):
        draw_cell(gax, positions(3 * i / nfr), size=40, lw=0.8)                # t from 0 to 3: W^3 = -1 returns every frame
        return []
    anim = animation.FuncAnimation(gfig, frame, frames=nfr, interval=70)
    anim.save(OUT / 'hurwitz_frames.gif', writer=animation.PillowWriter(fps=15), dpi=100)
    plt.close(gfig)
    print(f'   GIF: {(OUT / "hurwitz_frames.gif").stat().st_size / 1e6:.2f} MB')


# ================================================================ 2. the two N = 16 Adinkras
def span(gens, n):
    words = {0}
    for g in gens:
        words |= {w ^ g for w in words}
    return words


def bits(s):
    return int(s.replace(' ', '')[::-1], 2)


e8 = [bits('11110000'), bits('00111100'), bits('00001111'), bits('01010101')]
e8e8 = span(e8 + [g << 8 for g in e8], 16)
d16 = span([0b1111 << (2 * i) for i in range(7)] + [int('01' * 8, 2)], 16)
wt = lambda w: bin(w).count('1')


def code_ok(C):
    return len(C) == 256 and all(wt(c) % 4 == 0 for c in C) and all(wt(a & b) % 2 == 0 for a in C for b in C)


check('e8+e8 and d16+ are doubly-even self-dual [16, 8] codes with the same weight enumerator 1 + 28 y^4 + 198 y^8 + 28 y^12 + y^16',
      code_ok(e8e8) and code_ok(d16) and Counter(map(wt, e8e8)) == Counter(map(wt, d16)) == {0: 1, 4: 28, 8: 198, 12: 28, 16: 1})


def layers(C):
    """Distance from 0 in the Cayley graph of F_2^16/C with the 16 unit vectors: the least weight in each coset."""
    best = {}
    Cl = sorted(C)
    label = np.full(1 << 16, -1, dtype=np.int64)
    weights = np.array([wt(v) for v in range(1 << 16)])
    Carr = np.array(Cl, dtype=np.int64)
    for x in range(1 << 16):
        if label[x] < 0:
            members = x ^ Carr
            label[members] = x
            best[x] = int(weights[members].min())
    return Counter(best.values())


def spectrum(C, n=16):
    """Eigenvalues of the Cayley graph: one character for each c in C-perp = C, value sum_i (-1)^{c_i} = n - 2 wt(c)."""
    return Counter(n - 2 * wt(c) for c in C)


L1, L2 = layers(e8e8), layers(d16)
S1, S2 = spectrum(e8e8), spectrum(d16)
check('cospectral: both graphs have eigenvalues 16, 8, 0, -8, -16 with multiplicities 1, 28, 198, 28, 1', S1 == S2 == {16: 1, 8: 28, 0: 198, -8: 28, -16: 1})
check('not isomorphic: distance layers 1, 16, 78, 112, 49 (e8+e8) and 1, 16, 57, 112, 70 (d16+)',
      [L1[d] for d in range(5)] == [1, 16, 78, 112, 49] and [L2[d] for d in range(5)] == [1, 16, 57, 112, 70], f'{dict(L1)}, {dict(L2)}')

fig, (b1, b2) = plt.subplots(1, 2, figsize=(7.2, 2.7), gridspec_kw=dict(wspace=0.38))
ev = [16, 8, 0, -8, -16]
xx = np.arange(5)
b1.bar(xx - 0.19, [S1[e] for e in ev], 0.36, color=GREY, label='$e_8\\oplus e_8$')
b1.bar(xx + 0.19, [S2[e] for e in ev], 0.36, color=FOCAL, label='$d_{16}^+$')
b1.set_xticks(xx); b1.set_xticklabels([str(e) for e in ev]); b1.set_xlabel('Eigenvalue')
b1.set_ylabel('Multiplicity'); b1.set_title('The same spectrum'); b1.legend(loc='upper right')
for i, e in enumerate(ev):
    b1.text(i, S1[e] + 5, str(S1[e]), ha='center', va='bottom', fontsize=7)
b1.set_ylim(0, 225)
letter(b1, 'a')
dd = np.arange(5)
b2.bar(dd - 0.19, [L1[d] for d in dd], 0.36, color=GREY, label='$e_8\\oplus e_8$')
b2.bar(dd + 0.19, [L2[d] for d in dd], 0.36, color=FOCAL, label='$d_{16}^+$')
b2.set_xticks(dd); b2.set_xlabel('Distance from a vertex'); b2.set_ylabel('Vertices (of 256)')
b2.set_title('Different distance profiles: not isomorphic')
for d in (2, 4):
    b2.text(d - 0.19, L1[d] + 3, str(L1[d]), ha='center', va='bottom', fontsize=7, color=GREY)
    b2.text(d + 0.19, L2[d] + 3, str(L2[d]), ha='center', va='bottom', fontsize=7, color=FOCAL)
b2.set_ylim(0, 130)
letter(b2, 'b')
fig.savefig(OUT / 'adinkra16.png')
FIGS['adinkra16'] = fig

# ================================================================ 3. the prime word: absorptions and constellations
N = 10 ** 8 + 64
isp = np.ones(N, dtype=bool); isp[:2] = False
for p in range(2, math.isqrt(N) + 1):
    if isp[p]:
        isp[p * p::p] = False
P = np.flatnonzero(isp)
Gp = np.diff(P)


def count_pattern(pat, lo, hi):
    """Primes p = P[k], k >= 3 (p >= 7), lo < p <= hi, whose following gaps are pat."""
    L = len(pat)
    ok = np.ones(len(Gp) - L + 1, dtype=bool)
    for j, g in enumerate(pat):
        ok &= Gp[j:len(Gp) - L + 1 + j] == g
    idx = np.flatnonzero(ok)
    idx = idx[idx >= 3]
    p = P[idx]
    return int(((p > lo) & (p <= hi)).sum())


L7 = 10 ** 7
k7 = int(np.searchsorted(P, L7, side='right'))
tw = int((Gp[3:k7 - 1] == 2).sum())
W = {pat: count_pattern(pat, 0, L7) for pat in [(2, 4, 2), (4, 2, 4, 2), (2, 4, 2, 4), (4, 2, 4, 2, 4)]}
extra = W[(2, 4, 2)] + W[(4, 2, 4, 2)] + W[(2, 4, 2, 4)] - W[(4, 2, 4, 2, 4)]
check('below 10^7: 58978 twin gaps, and 898 + 161 + 159 - 18 = 1200 extra, so 60178 absorptions (Theorem 59.2.1)',
      tw == 58978 and (W[(2, 4, 2)], W[(4, 2, 4, 2)], W[(2, 4, 2, 4)], W[(4, 2, 4, 2, 4)]) == (898, 161, 159, 18) and tw + extra == 60178,
      f'{tw}, {list(W.values())}')


def singular(H, plim=200000):
    S = 1.0
    small = np.flatnonzero(isp[:plim])
    k = len(H)
    for p in small:
        nu = len({h % p for h in H})
        S *= (1 - nu / p) / (1 - 1 / p) ** k
    return S


def li_k(a, b, k, n=400000):
    t = np.linspace(a, b, n + 1)
    f = 1 / np.log(t) ** k
    return float((f[:-1] + f[1:]).sum() * (b - a) / n / 2)


PATS = [('twins', (2,), (0, 2)), ('quadruplets', (2, 4, 2), (0, 2, 6, 8)), ('quintuplets 2,4,2,4', (2, 4, 2, 4), (0, 2, 6, 8, 12)),
        ('quintuplets 4,2,4,2', (4, 2, 4, 2), (0, 4, 6, 10, 12)), ('sextuplets', (4, 2, 4, 2, 4), (0, 4, 6, 10, 12, 16))]
HL = []
for name, pat, H in PATS:
    obs = count_pattern(pat, L7, 10 ** 8)
    pred = singular(H) * li_k(L7, 10 ** 8, len(H))
    HL.append((name, obs, pred))
    print(f'   {name:22s} observed {obs:7d}  Hardy-Littlewood {pred:9.1f}  ratio {obs / pred:.4f}')
zs = [(o - p_) / math.sqrt(p_) for _, o, p_ in HL]
check('in (10^7, 10^8] every constellation count is within 3 standard errors (Poisson) of its Hardy-Littlewood prediction, '
      'computed here from the singular series', all(abs(z) < 3 for z in zs), f'z = {[round(z, 2) for z in zs]}')

fig, (c1, c2) = plt.subplots(1, 2, figsize=(7.2, 2.8))
fig.subplots_adjust(left=0.2, right=0.9, wspace=0.95, bottom=0.17, top=0.88)
parts = [('quadruplets (2,4,2)', W[(2, 4, 2)]), ('quintuplets (4,2,4,2)', W[(4, 2, 4, 2)]),
         ('quintuplets (2,4,2,4)', W[(2, 4, 2, 4)]), ('sextuplets (4,2,4,2,4)', -W[(4, 2, 4, 2, 4)]), ('total beyond twins', extra)]
yy = np.arange(len(parts))[::-1]
for y_, (lab, v) in zip(yy, parts):
    col = GREY if lab.startswith('total') else (FOCAL if v > 0 else '#c0392b')
    c1.barh(y_, v, color=col, height=0.6)
    c1.text(max(v, 0) + 20, y_, f'{v:+,}' if not lab.startswith('total') else f'{v:,}', va='center', fontsize=7)
c1.axvline(0, color=GREY, lw=0.6)
c1.set_yticks(yy); c1.set_yticklabels([p_[0] for p_ in parts]); c1.tick_params(axis='y', length=0)
c1.set_xlim(-60, 1450); c1.set_xticks([0, 400, 800, 1200])
c1.set_xlabel('Absorptions below $10^7$ beyond the 58,978 twins')
c1.set_title('60,178 = 58,978 twins + 1,200', x=-0.25)
letter(c1, 'a', dx=-0.78)
names = ['twins', 'quadruplets', 'quintuplets (2,4,2,4)', 'quintuplets (4,2,4,2)', 'sextuplets']
ratios = [o / p_ for _, o, p_ in HL]
errs = [2 * math.sqrt(p_) / p_ for _, o, p_ in HL]
yy = np.arange(len(HL))[::-1]
c2.axvline(1, color=GREY, lw=0.8, ls='--')
c2.errorbar(ratios, yy, xerr=errs, fmt='o', color=FOCAL, ecolor='#9aa6c8', ms=4, capsize=0)
for y_, (nm, o, p_) in zip(yy, HL):
    c2.text(1.02, y_, f'n = {o:,}', va='center', fontsize=7, color=GREY, transform=c2.get_yaxis_transform())
c2.set_yticks(yy); c2.set_yticklabels(names); c2.set_xlim(0.6, 1.5)
c2.set_xticks([0.75, 1.0, 1.25]); c2.set_xlabel('Observed / Hardy–Littlewood, $10^7<p\\leq10^8$')
c2.set_title('Constellations follow Hardy–Littlewood', x=-0.25)
c2.tick_params(axis='y', length=0)
letter(c2, 'b', dx=-0.78)
fig.savefig(OUT / 'prime_word.png')
FIGS['prime_word'] = fig

# ================================================================ 3b. the twin variance law (59.6.3), ten moduli at 10^8
X8 = 10 ** 8
TWp = P[(P > 7) & (P <= X8)]
TWp = TWp[isp[TWp + 2]]
w8 = np.log(TWp.astype(float)) * np.log(TWp.astype(float) + 2)
D8 = float((w8 * w8).sum())
tv = ''.join(p_.read_text(encoding='utf-8') for p_ in LOGS.glob('*twin_variance*.txt')) if LOGS.exists() else ''
m = re.search(r'59\.6\.3 .*?\[\[(.*?)\]\]', tv)
rec = [tuple(float(t) for t in grp.split(',')) for grp in re.findall(r'\(([^()]*)\)', m.group(1))] if m else []
spread = []
for q, obs_rec, pred_rec, z_rec in rec:
    q = int(q)
    r = np.arange(q)
    adm = (np.gcd(r, q) == 1) & (np.gcd(r + 2, q) == 1)
    cls = TWp % q
    keep = adm[cls]
    sums = np.bincount(cls[keep], weights=w8[keep], minlength=q)[adm]
    ph = int(adm.sum())
    V = float(((sums - sums.mean()) ** 2).sum())
    spread.append((q, V / (D8 * (1 - 1 / ph)), obs_rec, pred_rec, z_rec))
check('twin variance (59.6.3): the observed spread, recomputed here for all 10 moduli, equals the recorded value to 3 decimals; '
      'the recorded prediction is within |z| < 2.5', len(spread) == 10 and all(abs(round(o, 3) - orc) < 6e-4 and abs(z) < 2.5
                                                                                 for _, o, orc, _, z in spread),
      f'{[(q, round(o, 3), orc) for q, o, orc, _, _ in spread]}' if spread else 'log missing')
if spread:
    fig, e1 = plt.subplots(figsize=(7.2, 3.1))
    fig.subplots_adjust(left=0.13, right=0.88)
    rows = sorted(spread, key=lambda t: t[3])
    yy = np.arange(len(rows))
    for y_, (q, o, _, pr, z) in zip(yy, rows):
        e1.plot([pr, o], [y_, y_], color=LIGHT, lw=1.2, zorder=1)
        e1.plot(pr, y_, 'D', mfc='white', mec=GREY, ms=5, zorder=2)
        e1.plot(o, y_, 'o', color=FOCAL, ms=5, zorder=3)
        e1.text(1.01, y_, f'z = {z:+.2f}', transform=e1.get_yaxis_transform(), va='center', fontsize=7, color=GREY)
    e1.set_yticks(yy); e1.set_yticklabels([f'q = {q:,}' for q, *_ in rows]); e1.tick_params(axis='y', length=0)
    e1.set_xlim(0.48, 0.9); e1.set_xlabel('Spread of twin counts over the admissible classes mod q (1 = random)')
    e1.legend(handles=[Line2D([], [], marker='o', ls='', color=FOCAL, ms=5, label='observed, twins below $10^8$ (recomputed)'),
                       Line2D([], [], marker='D', ls='', mfc='white', mec=GREY, ms=5, label='Hardy–Littlewood, no free parameters')],
              loc='lower right')
    e1.set_title('The twin variance law: prediction and count agree for all ten moduli')
    fig.savefig(OUT / 'twin_variance.png')
    FIGS['twin_variance'] = fig

# ================================================================ 4. the 71/127 lock against other tests, 8 <= n <= 55
lock = ''.join(p.read_text(encoding='utf-8') for p in LOGS.glob('*71_127*.txt')) if LOGS.exists() else ''
m1 = re.search(r'fires at p=71: (\d+) values; at p=127: (\d+) values; passes: \[([\d, ]+)\]', lock)
m2 = re.search(r'QR sieve at 71 excludes (\d+) of 48, at 127 excludes (\d+) of 48', lock)
ok = bool(m1 and m2)
if ok:
    f71, f127, passes = int(m1.group(1)), int(m1.group(2)), [int(t) for t in m1.group(3).split(',')]
    q71, q127 = int(m2.group(1)), int(m2.group(2))
    either = 48 - len(passes)
check('71/127 lock, from the recorded run of brocard_lock127.py: fires at 38 (p=71) and 37 (p=127) of 48 values, 40 excluded '
      'by either; the QR sieve excludes 23 and 28', ok and (f71, f127, either, q71, q127) == (38, 37, 40, 23, 28),
      f'{(f71, f127, either, q71, q127)}' if ok else 'log missing')
if ok:
    fig, d1 = plt.subplots(figsize=(7.2, 2.4))
    rows = [('QR sieve at 71', q71, LIGHT), ('QR sieve at 127', q127, LIGHT), ('lock at 127', f127, GREY), ('lock at 71', f71, GREY),
            ('lock at 71 or 127', either, GREY), ('Proposition 45.2', 48, FOCAL)]
    yy = np.arange(len(rows))[::-1]
    d1.barh(yy, [r[1] for r in rows], color=[r[2] for r in rows], height=0.6)
    for y_, (lab, v, _) in zip(yy, rows):
        d1.text(v + 0.5, y_, f'{v}', va='center', fontsize=8)
    d1.set_yticks(yy); d1.set_yticklabels([r[0] for r in rows]); d1.tick_params(axis='y', length=0)
    d1.set_xlim(0, 52); d1.set_xticks([0, 12, 24, 36, 48])
    d1.set_xlabel('Values of n in 8 ≤ n ≤ 55 excluded (of 48)')
    d1.set_title('The lock beats the residue sieve; Proposition 45.2 excludes every n')
    fig.savefig(OUT / 'lock127.png')
    FIGS['lock127'] = fig

if os.environ.get('KEEP_FIGS') != '1':
    plt.close('all')
print(f"\n{'all checks pass' if not FAILS else f'{len(FAILS)} checks fail'}; figures in {OUT.relative_to(HERE.parent)} ({time.time() - T0:.0f}s)")
if __name__ == '__main__':
    sys.exit(1 if FAILS else 0)
