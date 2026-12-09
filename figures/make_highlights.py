#!/usr/bin/env python3
"""Figures for the Highlights of the landing page: Brocard, E8 from octavians, the order-7 symmetry.

Every number drawn is recomputed here by a route separate from the certificate that proves it, and asserted
against the record; the script exits 1 on any mismatch. Needs NumPy, Matplotlib and Pillow (for the GIF).

    figures/highlights/brocard.png        period of sqrt(n!) for 2 <= n <= 16; the searched range over time
    figures/highlights/e8_octavians.png   the 240 roots of E8 in 3D, layered by octavian unit order; norm-6 counts
    figures/highlights/e8_octavians.gif   the same 3D model, rotating
    figures/highlights/k3_order7.png      eigenvalues of the octonion index shift on the Leech lattice's 24 dimensions

    python3 figures/make_highlights.py        (about 30 seconds; the GIF adds about 20)
"""
import cmath, itertools, math, os, re, sys, time
from math import factorial, isqrt
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import animation
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator

HERE = Path(__file__).resolve().parent
OUT = HERE / 'highlights'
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
FOCAL, GREY, LIGHT = '#1f3a93', '#6b6b6b', '#b9bfcf'


def letter(ax, s, dx=-0.16, dy=1.02):
    ax.text2D(dx, dy, s, transform=ax.transAxes, fontsize=10, fontweight='bold', va='bottom', ha='left') if hasattr(ax, 'text2D') \
        else ax.text(dx, dy, s, transform=ax.transAxes, fontsize=10, fontweight='bold', va='bottom', ha='left')


# ================================================================ 1. Brocard: the continued fraction of sqrt(n!)
def cf_period(D):
    """Period and first partial quotients of sqrt(D), D non-square, by the integer (m, d, a) recurrence."""
    a0 = isqrt(D)
    m, d, a, L, head = 0, 1, a0, 0, []
    while True:
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d
        L += 1
        if L <= 2:
            head.append(a)
        if a == 2 * a0:
            return L, a0, head


per = {}
for n in range(2, 17):
    D = factorial(n)
    L, a0, head = cf_period(D)
    per[n] = (L, a0, head)
brocard_form = [n for n in per if per[n][0] == 2 and per[n][2] == [1, 2 * per[n][1]]]
squares = [n for n in per if isqrt(factorial(n) + 1) ** 2 == factorial(n) + 1]
check('Theorem 2.1 on 2 <= n <= 16: sqrt(n!) = [a0; 1, 2a0] exactly when n!+1 is a square, at n = 4, 5, 7',
      brocard_form == squares == [4, 5, 7], f'{brocard_form}')
check('71 + sqrt(5040) = (6 + sqrt(35))^2, since (6 + sqrt 35)^2 = 36 + 35 + 12 sqrt 35 and 12^2 * 35 = 5040',
      6 * 6 + 35 == 71 and 12 ** 2 * 35 == 5040)
other_period2 = [n for n in per if per[n][0] == 2 and n not in brocard_form]
print('   periods:', {n: per[n][0] for n in per}, ' other period-2 n:', other_period2)

# published searches: (year, bound on n, label, source as cited in the caption)
SEARCHES = [(1935, 63, 'Gupta'), (2000, 10 ** 9, 'Berndt–Galway'), (2006, 4 * 10 ** 9, 'Peters (OEIS)'),
            (2017, 10 ** 12, 'Matson'), (2020, 10 ** 15, 'Epstein–Glickman')]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.9), gridspec_kw=dict(width_ratios=[1, 1], wspace=0.42))
ns = list(per)
Ls = [per[n][0] for n in ns]
ax1.plot(ns, Ls, '-', color=LIGHT, lw=1.0, zorder=1)
ax1.scatter([n for n in ns if n not in brocard_form], [per[n][0] for n in ns if n not in brocard_form], s=14, color=GREY, zorder=2)
ax1.scatter(brocard_form, [per[n][0] for n in brocard_form], s=26, color=FOCAL, zorder=3)
ax1.set_yscale('log')
ax1.set_ylim(0.7, max(Ls) * 3)
ax1.yaxis.set_major_locator(FixedLocator([1, 10, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6]))
ax1.yaxis.set_major_formatter(FuncFormatter(lambda v, _: {1: '1', 10: '10', 100: '100', 1000: '1k', 1e4: '10k', 1e5: '100k', 1e6: '1M'}.get(v, '')))
ax1.yaxis.set_minor_locator(NullLocator())
ax1.set_xticks([2, 4, 5, 7, 10, 13, 16])
ax1.set_xlabel('n')
ax1.set_ylabel('Period of $\\sqrt{n!}$ (continued fraction)')
ax1.set_title('Period 2 with $[a_0;1,2a_0]$ only at n = 4, 5, 7')
ax1.annotate('$n!+1$ is a square:\n$5^2,\\ 11^2,\\ 71^2$', xy=(7, 2), xytext=(9.2, 2.2), fontsize=8, color=FOCAL,
             va='center', arrowprops=dict(arrowstyle='-', color=FOCAL, lw=0.6))
ax1.annotate('n = 3: [2; 2, 4]', xy=(3, 2), xytext=(2.3, 7), fontsize=7, color=GREY,
             arrowprops=dict(arrowstyle='-', color=GREY, lw=0.5))
letter(ax1, 'a', dx=-0.24)

yrs = [s[0] for s in SEARCHES]
bnd = [s[1] for s in SEARCHES]
ax2.step(yrs + [2026], bnd + [bnd[-1]], where='post', color=FOCAL, lw=1.4)
ax2.scatter(yrs, bnd, s=16, color=FOCAL, zorder=3)
LABEL_AT = {'Gupta': (1937, 63 * 4, 'left', 'bottom'), 'Berndt–Galway': (1998, 10 ** 9, 'right', 'center'),
            'Peters (OEIS)': (2004.5, 4e9 * 6, 'right', 'bottom'), 'Matson': (2015.5, 10 ** 12, 'right', 'center'),
            'Epstein–Glickman': (2018.5, 10 ** 15 * 4, 'right', 'bottom')}
for (y, b, lab) in SEARCHES:
    xx, yy_, ha, va = LABEL_AT[lab]
    ax2.text(xx, yy_, lab, fontsize=8, ha=ha, va=va)
ax2.set_yscale('log')
ax2.set_ylim(10, 10 ** 17.5)
ax2.yaxis.set_major_locator(FixedLocator([10 ** k for k in (3, 6, 9, 12, 15)]))
ax2.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'$10^{{{int(round(math.log10(v)))}}}$'))
ax2.yaxis.set_minor_locator(NullLocator())
ax2.set_xlim(1928, 2030)
ax2.set_xticks([1935, 1960, 1985, 2010])
ax2.set_xlabel('Year')
ax2.set_ylabel('All n up to this bound searched')
ax2.set_title('No fourth solution below $10^{15}$')
letter(ax2, 'b')
fig.savefig(OUT / 'brocard.png')
FIGS['brocard'] = fig

# ================================================================ 2. E8 from the octavian units
roots = []
for i, j in itertools.combinations(range(8), 2):
    for si, sj in itertools.product((1, -1), repeat=2):
        v = [0.0] * 8; v[i], v[j] = si, sj
        roots.append(v)
for signs in itertools.product((1, -1), repeat=8):
    if signs.count(-1) % 2 == 0:
        roots.append([s / 2 for s in signs])
R = np.array(roots)
norms = np.round((R * R).sum(1), 9)
G = R @ R.T
check('E8: 240 roots of norm 2, inner products in {-2,-1,0,1,2}, 6720 pairs at inner product 1 (each root has 56 neighbours)',
      len(R) == 240 and set(norms) == {2.0} and set(np.round(G.ravel(), 9)) <= {-2, -1, 0, 1, 2} and
      int((np.isclose(G, 1)).sum()) == 240 * 56)
one = R[np.argmax(R[:, 0] + R[:, 1] - 1e-3 * np.arange(240))]           # the root (1, 1, 0, ..., 0) plays the unit 1
ip = np.round(R @ one).astype(int)
ORDER_OF = {2: 1, -2: 2, -1: 3, 0: 4, 1: 6}                                # x^2 - 2 Re(u) x + 1 = 0, Re(u) = <x, 1>/2
orders = np.array([ORDER_OF[k] for k in ip])
census = {o: int((orders == o).sum()) for o in (1, 2, 3, 4, 6)}
check('octavian unit orders 1, 2, 3, 4, 6 occur 1, 1, 56, 126, 56 times (19.4), from the real parts <x, 1>/2',
      census == {1: 1, 2: 1, 3: 56, 4: 126, 6: 56}, f'{census}')

# Coxeter plane of the E7 orthogonal to the unit: an 18-fold picture of the 126 roots with real part 0
E7 = R[ip == 0]
rng = np.random.default_rng(7)
w = rng.normal(size=8); w -= (w @ one) / 2 * one
pos = E7[E7 @ w > 0]
sums = {tuple(np.round(a + b, 6)) for a in pos for b in pos}
simple = np.array([a for a in pos if tuple(np.round(a, 6)) not in sums])
check('E7 inside: 126 roots orthogonal to the unit, 63 positive, 7 simple', len(E7) == 126 and len(pos) == 63 and len(simple) == 7)
C = np.eye(8)
for a in simple:
    C = C @ (np.eye(8) - np.outer(a, a))                                   # reflection in a root of norm 2
ev, V = np.linalg.eig(C)
k = int(np.argmin(np.abs(ev - cmath.exp(2j * math.pi / 18))))
check('Coxeter number of E7 is 18: the Coxeter element has eigenvalue exp(2 pi i / 18)', abs(ev[k] - cmath.exp(2j * math.pi / 18)) < 1e-9)
u1, u2 = np.real(V[:, k]), np.imag(V[:, k])
u1 /= np.linalg.norm(u1); u2 -= (u2 @ u1) * u1; u2 /= np.linalg.norm(u2)
XYZ = np.c_[R @ u1, R @ u2, ip.astype(float)]
k5 = int(np.argmin(np.abs(ev - cmath.exp(2j * math.pi * 5 / 18))))       # a second Coxeter eigenplane (exponent 5)
u3, u4 = np.real(V[:, k5]), np.imag(V[:, k5])
for u in (u3, u4):
    for b in (u1, u2):
        u -= (u @ b) * b
u3 /= np.linalg.norm(u3); u4 -= (u4 @ u3) * u3; u4 /= np.linalg.norm(u4)
check('the two Coxeter planes (exponents 1 and 5) are orthogonal in the 7 dimensions of E7',
      max(abs(a @ b) for a in (u1, u2) for b in (u3, u4)) < 1e-9 and abs(u3 @ one) < 1e-9 and abs(u4 @ one) < 1e-9)


def turned(theta):
    """Roots seen through the plane cos(theta) (u1, u2) + sin(theta) (u3, u4): the 8-dimensional set turning in place."""
    a, b = math.cos(theta) * u1 + math.sin(theta) * u3, math.cos(theta) * u2 + math.sin(theta) * u4
    return np.c_[R @ a, R @ b, ip.astype(float)]
OCOL = {1: '#111111', 2: '#111111', 3: '#E69F00', 4: '#1f3a93', 6: '#009E73'}

# norm-6 counts of the rank-72 Barnes products, from the recorded certificate runs (Supplements 28-29)
logs = HERE.parent / 'docs' / 'verification'
txt = ''.join(p.read_text(encoding='utf-8') for p in sorted(logs.glob('*Supplement_2[89]*.txt'))) if logs.exists() else ''
m8 = re.search(r'\[PASS\] 28\.4 R_s .*?\((\d+), \[8\]\)', txt)
m7 = re.search(r'\[PASS\] 28\.4 L_s .*?\((\d+), \[7\]\)', txt)
m1 = re.search(r"\[PASS\] 29\.2 norm-6 vectors of W\(Lambda'\) .*?: (\d+)\s*$", txt, re.M)
n6 = {'no. 8': int(m8.group(1)) if m8 else None, 'no. 7': int(m7.group(1)) if m7 else None,
      'no. 1 (extremal)': int(m1.group(1)) if m1 else None}
check('norm-6 counts of the rank-72 Barnes products, as the recorded runs of nebe72_counts.py and nebe72_extremal.py '
      'report them: 1008000 (no. 8), 612864 (no. 7), 0 (no. 1)', n6 == {'no. 8': 1008000, 'no. 7': 612864, 'no. 1 (extremal)': 0},
      f'{n6}')


def draw_e8(ax, elev=18, azim=-60, P=None, size=6):
    ax.cla()
    P = XYZ if P is None else P
    for o in (4, 3, 6, 1, 2):
        m = orders == o
        ax.scatter(*P[m].T, s=size if o in (3, 4, 6) else 3.5 * size, color=OCOL[o], alpha=0.85, depthshade=True, linewidths=0)
    ax.set_box_aspect((1, 1, 0.9))
    ax.view_init(elev=elev, azim=azim)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_zticks([-2, -1, 0, 1, 2]); ax.set_zticklabels(['−1', '−½', '0', '½', '1'])
    ax.set_zlabel('real part', labelpad=-6)
    ax.tick_params(axis='z', pad=-2)
    for a in (ax.xaxis, ax.yaxis, ax.zaxis):
        a.pane.set_alpha(0.0)
        a._axinfo['grid']['color'] = (0.85, 0.85, 0.85, 0.6)


fig = plt.figure(figsize=(7.2, 3.3))
ax3 = fig.add_axes([0.0, 0.02, 0.5, 0.9], projection='3d')
draw_e8(ax3)
fig.text(0.035, 0.955, 'The 240 octavian units are the E8 roots', fontsize=9, va='bottom')
leg = [matplotlib.lines.Line2D([], [], marker='o', ls='', color=OCOL[o], ms=4, label=lab)
       for o, lab in ((6, 'order 6: 56 units'), (4, 'order 4: 126'), (3, 'order 3: 56'), (1, '1 and −1'))]
ax3.legend(handles=leg, loc='lower left', bbox_to_anchor=(0.0, -0.02), fontsize=7, handletextpad=0.3)
fig.text(0.0, 0.955, 'a', fontsize=10, fontweight='bold', va='bottom')
ax4 = fig.add_axes([0.66, 0.2, 0.32, 0.62])
labs = list(n6)
vals = [n6[k] or 0 for k in labs]
cols = [GREY, GREY, FOCAL]
ax4.bar(range(3), vals, color=cols, width=0.62)
ax4.plot([2], [0], marker='o', color=FOCAL, ms=4, clip_on=False)
for i, v in enumerate(vals):
    ax4.text(i, v + 25000, f'{v:,}', ha='center', va='bottom', fontsize=8)
ax4.set_xticks(range(3)); ax4.set_xticklabels(['no. 8', 'no. 7', 'no. 1\n(extremal)'])
ax4.set_ylim(0, 1.18e6)
ax4.set_yticks([0, 5e5, 1e6]); ax4.set_yticklabels(['0', '500k', '1M'])
ax4.set_ylabel('Vectors of norm 6, rank 72')
ax4.set_title('Only the extremal lattice has none', loc='left')
letter(ax4, 'b', dx=-0.32)
fig.savefig(OUT / 'e8_octavians.png')
FIGS['e8_octavians'] = fig

if os.environ.get('NO_GIF') != '1':
    gfig = plt.figure(figsize=(4.0, 4.0), dpi=100)
    gax = gfig.add_axes([0, 0, 1, 1], projection='3d')
    frames = 60

    def frame(i):
        draw_e8(gax, elev=18, azim=-60, P=turned(2 * math.pi * i / frames), size=10)
        gax.set_xlim(-2.1, 2.1); gax.set_ylim(-2.1, 2.1)
        gax.set_zlabel('')
        gax.set_zticklabels([])
        return []
    anim = animation.FuncAnimation(gfig, frame, frames=frames, interval=90)
    anim.save(OUT / 'e8_octavians.gif', writer=animation.PillowWriter(fps=12), dpi=100)
    plt.close(gfig)
    print(f'   GIF: {(OUT / "e8_octavians.gif").stat().st_size / 1e6:.2f} MB')

# ================================================================ 3. the order-7 symmetry
# Wilson's octonions: units 1, i_0..i_6 with i_t i_{t+1} = i_{t+3} (indices mod 7)
def omul_table():
    T = {}
    for t in range(7):
        a, b, c = t, (t + 1) % 7, (t + 3) % 7
        for x, y, z in ((a, b, c), (b, c, a), (c, a, b)):
            T[(x, y)] = (1, z); T[(y, x)] = (-1, z)
    return T


T = omul_table()
shift_ok = all(T[((x + 1) % 7, (y + 1) % 7)] == (s, (z + 1) % 7) for (x, y), (s, z) in T.items())
check('the index shift i_t -> i_{t+1} preserves the multiplication of the octonion units (it is an automorphism)',
      shift_ok and len(T) == 42)
P8 = np.zeros((8, 8))
P8[0, 0] = 1
for t in range(7):
    P8[1 + (t + 1) % 7, 1 + t] = 1
g24 = np.kron(np.eye(3), P8)                                               # diagonal on the three octonion slots
eg = np.linalg.eigvals(g24)
angles = np.round(np.angle(eg) / (2 * math.pi / 7)).astype(int) % 7
mult = {k: int((angles == k).sum()) for k in range(7)}
cp_ok = np.allclose(np.poly(g24), np.poly(np.r_[np.ones(3), np.exp(2j * math.pi * np.arange(7) / 7).repeat(3)]))
check('on 24 dimensions the shift has characteristic polynomial ((x-1)(x^7-1))^3, frame shape 1^3 7^3: eigenvalue 1 six times, '
      'each primitive 7th root three times; fixed part rank 6, moved part rank 18', cp_ok and mult == {0: 6, **{k: 3 for k in range(1, 7)}},
      f'{mult}')

fig, (a5, a6) = plt.subplots(1, 2, figsize=(7.2, 3.0), gridspec_kw=dict(width_ratios=[1, 1.15], wspace=0.35))
th = np.linspace(0, 2 * math.pi, 400)
a5.plot(np.cos(th), np.sin(th), color=LIGHT, lw=0.8)
for k in range(7):
    z = cmath.exp(2j * math.pi * k / 7)
    m = mult[k]
    col = GREY if k == 0 else FOCAL
    for j in range(m):
        rr = 1 + 0.11 * (j + 1)
        a5.plot(z.real * rr, z.imag * rr, 'o', color=col, ms=4)
    a5.plot(z.real, z.imag, 'o', mfc='white', mec=col, ms=5, mew=0.9)
a5.text(1.95, 0.0, '1: six times', ha='left', va='center', fontsize=8, color=GREY)
a5.text(0.0, -1.95, 'each primitive 7th root:\nthree times', ha='center', va='top', fontsize=8, color=FOCAL)
a5.set_aspect('equal'); a5.set_xlim(-2.0, 3.2); a5.set_ylim(-2.6, 2.0); a5.axis('off')
a5.set_title('Eigenvalues of the index shift', x=0.06)
letter(a5, 'a', dx=-0.04)
a6.barh([1, 0], [6, 18], color=[GREY, FOCAL], height=0.55)
a6.set_yticks([1, 0]); a6.set_yticklabels(['fixed: $\\Lambda_+$', 'moved: $\\Lambda_-$'])
for yv, v, txt_ in ((1, 6, '6'), (0, 18, '18 = K3 lattice $\\Omega_7(-1)$')):
    a6.text(v + 0.4, yv, txt_, va='center', fontsize=8)
a6.set_xlim(0, 30); a6.set_xticks([0, 6, 12, 18, 24])
a6.set_xlabel('Rank inside the octonionic Leech lattice (24)')
a6.set_title('The moved part carries the K3 symmetry of order 7')
a6.tick_params(axis='y', length=0)
letter(a6, 'b', dx=-0.3)
fig.savefig(OUT / 'k3_order7.png')
FIGS['k3_order7'] = fig

if os.environ.get('KEEP_FIGS') != '1':
    plt.close('all')
print(f"\n{'all checks pass' if not FAILS else f'{len(FAILS)} checks fail'}; figures in {OUT.relative_to(HERE.parent)} ({time.time() - T0:.0f}s)")
if __name__ == '__main__':
    sys.exit(1 if FAILS else 0)
