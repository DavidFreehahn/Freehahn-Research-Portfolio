#!/usr/bin/env python3
"""Figures 1 and 2 of research/kaprekar: the base-free Kaprekar map on prime factors.

Recomputes, from scratch, the fate of every start 2 <= n < 2^22 under five weight systems (capped primorial,
geometric e and pi, unit-gap e and pi), checks the result against Tables 6.1, 6.3 and 8.2 of the master record
and against data/gap_spectrum_data.csv, and draws

    figures/fig1_survival_by_block.png   survival by doubling block; survival against growth-set share
    figures/fig2_feeders_and_gaps.png    last values before the cycle; survival of starts containing a prime pair

Needs NumPy and Matplotlib. About 80 seconds and 2 GB of memory. Exits 1 if any check fails.

    python3 research/kaprekar/make_figures.py
"""
import csv, math, random, re, sys, time
from collections import Counter
from decimal import Decimal, getcontext, ROUND_FLOOR
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import FixedFormatter, FixedLocator, FuncFormatter, NullLocator

HERE = Path(__file__).resolve().parent
RECORD = (HERE / 'Base-Free-Kaprekar-Master-Record.md').read_text(encoding='utf-8')
FAILS = []


def check(name, ok, detail=''):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f'  ({detail})' if detail else ''), flush=True)
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- factoring
N = 1 << 22
spf = np.arange(N, dtype=np.int64)
for i in range(2, math.isqrt(N) + 1):
    if spf[i] == i:
        seg = spf[i * i::i]
        seg[seg == np.arange(i * i, N, i)] = i
SPF = spf.tolist()
SMALL = [p for p in range(2, 2048) if SPF[p] == p]


def is_prime(n):
    if n < N:
        return n >= 2 and SPF[n] == n
    for p in SMALL[:13]:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):      # deterministic below 3.3e24
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    if n % 2 == 0:
        return 2
    rnd = random.Random(n)
    while True:
        y, c, m = rnd.randrange(1, n), rnd.randrange(1, n), 128
        g = r = q = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = math.gcd(q, n); k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
        if g != n:
            return g


def factor(n):
    """Prime factors of n >= 2, sorted, with multiplicity."""
    out = []
    if n < N:
        while n > 1:
            p = SPF[n]; out.append(p); n //= p
        return out
    m = n
    for p in SMALL:
        if p * p > m:
            break
        while m % p == 0:
            out.append(p); m //= p
    stack = [m] if m > 1 else []
    while stack:
        x = stack.pop()
        if x < N:
            while x > 1:
                p = SPF[x]; out.append(p); x //= p
        elif is_prime(x):
            out.append(x)
        else:
            d = rho(x); stack += [d, x // d]
    out.sort()
    return out


def digits(n):
    a = factor(n)
    return [1, a[0]] if len(a) == 1 else a          # a prime p is read as (1, p)


# ---------------------------------------------------------------- weight systems
PRIM = [1, 2, 6, 30, 210, 2310, 30030, 510510, 9699690, 223092870, 6469693230]
WP = PRIM + [PRIM[-1]] * 100                        # capped at 29#


def f_prim(n):
    if n < 2:
        return 0
    a = digits(n); k = len(a)
    return abs(sum((a[k - j] - a[j - 1]) * (WP[k - j] - WP[j - 1]) for j in range(1, k // 2 + 1)))


getcontext().prec = 90


def dec_e():
    s, t, k = Decimal(1), Decimal(1), 1
    while True:
        t /= k; k += 1
        if t < Decimal(10) ** -88:
            return s
        s += t


def dec_atan_inv(x):
    x = Decimal(x); s = t = 1 / x; x2 = x * x; k = 1; sign = -1
    while True:
        t /= x2; term = t / (2 * k + 1)
        if term < Decimal(10) ** -88:
            return s
        s += sign * term; sign = -sign; k += 1


DPI = 16 * dec_atan_inv(5) - 4 * dec_atan_inv(239)   # Machin
DE = dec_e()


def make_geo(cd, unit):
    """W_i = c^i, or c^i/(c-1) when unit. Float evaluation, recomputed at 90 digits near a half-integer or above 1e13."""
    cf = float(cd)
    PF = [cf ** i for i in range(120)]
    PD = [cd ** i for i in range(120)]
    den_f = (cf - 1) if unit else 1.0
    den_d = (cd - 1) if unit else Decimal(1)

    def F(n):
        if n < 2:
            return 0
        a = digits(n); k = len(a)
        coef = {}
        for j in range(1, k // 2 + 1):
            d = a[k - j] - a[j - 1]
            if d:
                coef[k - j] = coef.get(k - j, 0) + d
                coef[j - 1] = coef.get(j - 1, 0) - d
        if not coef:
            return 0
        v = sum(c * PF[i] for i, c in coef.items()) / den_f
        if v < 1e13 and abs(v - math.floor(v) - 0.5) > 1e-2:
            return math.floor(abs(v) + 0.5)
        vd = abs(sum(c * PD[i] for i, c in coef.items()) / den_d)
        return int((vd + Decimal('0.5')).to_integral_value(rounding=ROUND_FLOOR))
    return F


def census(F):
    """Fate of every 2 <= n < N: 1 reaches 0, 2 ends in another cycle. Returns fate, f on [0, N), f above N, cycles."""
    fate = bytearray(N); fate[0] = fate[1] = 1
    fx = [0] * N
    for n in range(2, N):
        fx[n] = F(n)
    big_f, big_fate, cycles = {}, {}, []
    for n in range(2, N):
        if fate[n]:
            continue
        path, pos, x = [], {}, n
        while True:
            r = fate[x] if x < N else big_fate.get(x, 0)
            if r:
                break
            if x in pos:
                cyc = path[pos[x]:]
                r = 1 if cyc == [0] else 2
                if r == 2:
                    cycles.append(tuple(cyc))
                break
            pos[x] = len(path); path.append(x)
            if x < N:
                x = fx[x]
            else:
                if x not in big_f:
                    big_f[x] = F(x)
                x = big_f[x]
        for v in path:
            if v < N:
                fate[v] = r
            else:
                big_fate[v] = r
    return fate, fx, big_f, cycles


def table(caption):
    """Rows of the record's table whose caption starts with the given text."""
    blk = RECORD[RECORD.index(caption):]
    blk = blk[blk.index('\n|'):]
    rows = []
    for line in blk.split('\n')[1:]:
        if not line.startswith('|'):
            if rows:
                break
            continue
        rows.append([c.strip() for c in line.strip('|').split('|')])
    return [r for r in rows if not set(r[0]) <= set('-')][1:]


T0 = time.time()
check('anchors: f(1296) = 543021, f(44) = 45, f(24) = 29, f(80) = 627, f(627) = 80',
      [f_prim(x) for x in (1296, 44, 24, 80, 627)] == [543021, 45, 29, 627, 80])
SYSTEMS = {'Capped primorial': f_prim, 'Geometric e': make_geo(DE, False), 'Geometric π': make_geo(DPI, False),
           'Unit-gap e': make_geo(DE, True), 'Unit-gap π': make_geo(DPI, True)}
by_block, keep = {}, {}
for name, F in SYSTEMS.items():
    fate, fx, big_f, cycles = census(F)
    by_block[name] = {b: sum(fate[n] == 2 for n in range(1 << b, 1 << (b + 1))) / (1 << b) for b in range(6, 22)}
    print(f'   {name}: {len(cycles)} cycles, {time.time() - T0:.0f}s', flush=True)
    if name == 'Capped primorial':
        keep = dict(fate=fate, fx=fx, big_f=big_f, cycles=cycles)
    else:
        del fate, fx, big_f

# ---------------------------------------------------------------- checks against the record
t82 = table('*Table 8.2.')
cols82 = ['Geometric e', 'Geometric π', 'Unit-gap e', 'Unit-gap π', 'Capped primorial']
bad = [(r[0], nm) for r in t82 for nm, c in zip(cols82, r[1:]) if f'{100 * by_block[nm][int(r[0])]:.3f}%' != c]
check('survival by block, 10 <= b <= 21, five systems = Table 8.2', len(t82) == 12 and not bad, f'{bad[:4]}' if bad else '')
t61 = table('*Table 6.1.')
check('capped primorial survival by block, 6 <= b <= 21 = Table 6.1',
      [r[2] for r in t61] == [f'{100 * by_block["Capped primorial"][b]:.3f}%' for b in range(6, 22)])
fate, fx, big_f, cycles = keep['fate'], keep['fx'], keep['big_f'], keep['cycles']
check('capped primorial: the only cycles other than {0} are Z(80) and Z(1900)', sorted(min(c) for c in cycles) == [80, 1900])
members = set().union(*cycles)


def fP(x):
    return fx[x] if x < N else big_f[x]


last = {}
for n in range(2, N):
    if fate[n] != 2 or n in members or n in last:
        continue
    path, x = [], n
    while x not in last and fP(x) not in members:
        path.append(x); x = fP(x)
    v = last.get(x, x)
    last[x] = v
    for y in path:
        last[y] = v
feed = Counter(last[n] for n in range(2, N) if fate[n] == 2 and n not in members)
nsurv = sum(feed.values())
top16 = feed.most_common(16)
t63 = table('*Table 6.3.')
check(f'the sixteen most frequent last values before the cycle, among {nsurv:,} survivors = Table 6.3',
      [(r[0], r[2], r[3]) for r in t63] == [(str(v), str(fP(v)), f'{100 * c / nsurv:.2f}%') for v, c in top16])
G_by_block = {b: sum(fx[n] >= n for n in range(1 << b, 1 << (b + 1))) / (1 << b) for b in range(6, 22)}

lo, hi = 1 << 20, N
cnt, sv = Counter(), Counter()
for n in range(lo, hi):
    ps, m = [], n
    while m > 1:
        p = SPF[m]
        if not ps or ps[-1] != p:
            ps.append(p)
        m //= p
    s = fate[n] == 2
    for g in {q - p for i, p in enumerate(ps) for q in ps[i + 1:] if q - p <= 63}:
        cnt[g] += 1; sv[g] += s
overall = sum(fate[n] == 2 for n in range(lo, hi)) / (hi - lo)
rows = list(csv.DictReader(open(HERE / 'data' / 'gap_spectrum_data.csv', newline='')))
gl = sorted(int(r['gap']) for r in rows)
check('gap spectrum: the 48 gaps with >= 200 starts, their counts and survival = data/gap_spectrum_data.csv',
      gl == sorted(g for g in range(1, 64) if cnt[g] >= 200) and
      all(cnt[int(r['gap'])] == int(r['starts_with_pair']) and
          abs(100 * sv[int(r['gap'])] / cnt[int(r['gap'])] - float(r['survive_pct'])) < 5e-4 for r in rows))
zs = [(sv[g] / cnt[g] - overall) / math.sqrt(overall * (1 - overall) / cnt[g]) for g in gl]
check('no gap has |z| >= 3 against the overall rate', max(map(abs, zs)) < 3, f'max |z| = {max(map(abs, zs)):.2f}')

# ---------------------------------------------------------------- drawing
plt.rcParams.update({'font.size': 9, 'axes.titlesize': 9, 'axes.labelsize': 9, 'xtick.labelsize': 7, 'ytick.labelsize': 7,
                     'legend.fontsize': 8, 'legend.frameon': False, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.linewidth': 0.6, 'xtick.major.width': 0.6, 'ytick.major.width': 0.6, 'xtick.direction': 'out',
                     'ytick.direction': 'out', 'axes.titlelocation': 'left', 'axes.titleweight': 'normal',
                     'savefig.dpi': 400, 'savefig.bbox': 'tight', 'savefig.pad_inches': 0.1})


def letter(ax, s, dx=-0.18):
    ax.text(dx, 1.02, s, transform=ax.transAxes, fontsize=10, fontweight='bold', va='bottom', ha='left')


(HERE / 'figures').mkdir(exist_ok=True)
NAMES = ['Geometric π', 'Geometric e', 'Unit-gap e', 'Unit-gap π', 'Capped primorial']
COLS = ['#567183', '#a98261', '#476a47', '#855050', '#1f3a93']
FOCAL, GREY = '#1f3a93', '#6b6b6b'

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.9), gridspec_kw=dict(width_ratios=[1.2, 1], wspace=0.95))
bs = list(range(10, 22))
for name, c in zip(NAMES, COLS):
    foc = name == 'Capped primorial'
    y = [100 * by_block[name][b] for b in bs]
    ax1.plot(bs, y, '-o', color=c, lw=1.8 if foc else 1.1, ms=3 if foc else 2.4, zorder=3 if foc else 2)
    ax1.text(bs[-1] + 0.12, y[-1], name, color=c, fontsize=9, va='center', ha='left')
ax1.set_yscale('log'); ax1.set_ylim(2.6, 45)
ticks = [3, 5, 10, 20, 40]
ax1.yaxis.set_major_locator(FixedLocator(ticks)); ax1.yaxis.set_major_formatter(FixedFormatter([f'{t}%' for t in ticks]))
ax1.yaxis.set_minor_locator(NullLocator())
ax1.set_xticks([10, 13, 16, 19, 21]); ax1.set_xlim(9.5, 21.5)
ax1.set_xlabel('Doubling block b (starts in $[2^b, 2^{b+1})$)')
ax1.set_ylabel('Survival (share of block)')
ax1.set_title('Survival holds steady across scales')
letter(ax1, 'a')
bb = list(range(6, 22))
ax2.plot(bb, [100 * G_by_block[b] for b in bb], '-s', color=GREY, lw=1.4, ms=3)
ax2.plot(bb, [100 * by_block['Capped primorial'][b] for b in bb], '-o', color=FOCAL, lw=1.8, ms=3)
ax2.set_ylim(0, 32); ax2.set_xlim(5.5, 21.5); ax2.set_xticks([6, 9, 12, 15, 18, 21])
ax2.set_yticks([0, 10, 20, 30]); ax2.set_yticklabels(['0%', '10%', '20%', '30%'])
ax2.set_xlabel('Doubling block b')
ax2.set_ylabel('Share of block (capped primorial)')
ax2.set_title('Growth-set share falls; survival does not')
ax2.text(21.3, 25.0, 'in growth set\n$f(n)\\geq n$', color=GREY, ha='right', va='bottom', fontsize=8)
ax2.text(21.3, 100 * by_block['Capped primorial'][21] + 1.6, 'survives', color=FOCAL, ha='right', va='bottom', fontsize=8)
letter(ax2, 'b')
for ax in (ax1, ax2):
    ax.margins(x=0.04)
fig.savefig(HERE / 'figures' / 'fig1_survival_by_block.png')
plt.close(fig)

TCOL = {80: '#0072B2', 627: '#E69F00', 1900: '#009E73', 3637: '#CC79A7'}
labels, shares, colors = [], [], []
for v, c in top16:
    fs = factor(v)
    labels.append(f'{v:,} = ' + '·'.join(map(str, fs)) if len(fs) > 1 else f'{v:,} (prime)')
    shares.append(100 * c / nsurv); colors.append(TCOL[fP(v)])


def wilson(k, n, z=1.959963984540054):
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


fig, (axa, axb) = plt.subplots(1, 2, figsize=(7.2, 3.4), gridspec_kw=dict(width_ratios=[0.8, 1.2]))
fig.subplots_adjust(left=0.235, right=0.985, wspace=0.38, bottom=0.14, top=0.9)
yy = np.arange(len(top16))[::-1]
axa.barh(yy, shares, color=colors, height=0.72)
axa.set_yticks(yy); axa.set_yticklabels(labels); axa.tick_params(axis='y', length=0)
axa.set_xlim(0, 28); axa.set_xticks([0, 10, 20]); axa.set_xticklabels(['0%', '10%', '20%'])
axa.set_ylim(-0.7, len(top16) - 0.3)
axa.set_xlabel('Share of surviving starts')
axa.set_title(f'Sixteen values carry {sum(shares):.1f}% of survivors', loc='right')
axa.legend(handles=[Patch(color=TCOL[t], label=f'maps to {t:,}') for t in TCOL], loc='lower right', handlelength=1.0)
letter(axa, 'a', dx=-0.9)
ps_ = [100 * sv[g] / cnt[g] for g in gl]
ci = [wilson(sv[g], cnt[g]) for g in gl]
err = [[p - 100 * a for p, (a, b) in zip(ps_, ci)], [100 * b - p for p, (a, b) in zip(ps_, ci)]]
axb.axhline(100 * overall, color=GREY, lw=0.9, ls='--', zorder=1)
axb.errorbar(gl, ps_, yerr=err, fmt='o', ms=2.8, color=FOCAL, ecolor='#9aa6c8', elinewidth=0.8, capsize=0, zorder=2)
axb.set_xlim(-1, 65); axb.set_xticks([1, 10, 20, 30, 40, 50, 60])
axb.set_ylim(min(p - e for p, e in zip(ps_, err[0])) - 0.08, max(p + e for p, e in zip(ps_, err[1])) + 0.22)
axb.set_yticks([2.8, 3.0, 3.2, 3.4, 3.6]); axb.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v:.1f}%'))
axb.set_xlabel('Gap g between two distinct prime factors')
axb.set_ylabel('Survival of starts with a gap-g pair')
axb.set_title('No gap moves survival by 3 standard errors')
axb.legend(handles=[Line2D([], [], color=GREY, lw=0.9, ls='--', label=f'all starts in range, {100 * overall:.2f}%')], loc='upper left')
letter(axb, 'b')
fig.savefig(HERE / 'figures' / 'fig2_feeders_and_gaps.png')
plt.close(fig)

print(f'\n{len(FAILS) == 0 and "all checks pass" or f"{len(FAILS)} checks fail"}; figures written to {HERE.name}/figures ({time.time() - T0:.0f}s)')
sys.exit(1 if FAILS else 0)
