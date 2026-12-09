#!/usr/bin/env python3
"""Certificate: the prime word in the modular group (Master 12, Supplement 58).

Standard library only. Exact integer / rational arithmetic for every promoted claim;
floating point only for the Hardy-Littlewood comparison (58.6) and the chi-square
statistics (58.5), which are recorded values, not promoted claims.
Run:   python3 prime_word_psl2z.py             (all checks; exit 0 iff all pass)
       PLANT=1|2|3 python3 prime_word_psl2z.py  (planted errors; must exit 1)

58.1  The visualizer engine: closed form of + mode, the return point, the mode-3 rule.
58.2  The prime word in PSL(2,Z): S at a prime step, T at any other step.
58.3  Reduction of the word and prime constellations; the twin-admissible box.
58.4  The boundary point xi and its continued fraction.
58.5  The word mod m on F_m^2 \\ 0; Brocard's three m.
58.6  Hardy-Littlewood with the box constants, to 10^8.
About 20 seconds. 22 checks.
"""
import os, sys, time, random
from fractions import Fraction as F
from math import gcd, isqrt, log, exp, factorial
from itertools import compress, combinations
from array import array
from collections import Counter

PLANT = os.environ.get('PLANT', '')
RESULTS = []


def check(label, ok, detail=''):
    RESULTS.append((label, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + label + (('   [' + str(detail) + ']') if detail != '' else ''))


def sieve(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, isqrt(n) + 1):
        if s[i]: s[i * i::i] = bytes(len(range(i * i, n + 1, i)))
    return s


t0 = time.time()
X8 = 10 ** 8
SV = sieve(X8)
P = array('I', compress(range(X8 + 1), SV))
G = array('I', (P[k + 1] - P[k] for k in range(len(P) - 1)))        # G[k] = gap after P[k]
isp = lambda n: SV[n] == 1


# ------------------------------------------------------------------ 58.1 the engine
def part_1():
    print('\n=== 58.1 the engine ===')
    B = 71
    d = -sum(F(p, B) + F(B, p) for p in P if p <= 24)
    check('58.1 + mode: flipping every prime step changes the result by -(sum p)/B - B(sum 1/p); B=71, N=24 gives -107.8343',
          d == -(F(100, 71) + 71 * sum(F(1, p) for p in (2, 3, 5, 7, 11, 13, 17, 19, 23))) and round(float(d), 4) == -107.8343, float(d))
    ok_mul = all(F(1) * F(n, B) == F(1) / F(B, n) for n in range(1, 501))
    check('58.1 x/÷ mode: dividing by B/n equals multiplying by n/B, so the flip changes nothing (n <= 500)', ok_mul)
    def ret(x0):
        v, neg = F(x0), False
        for n in range(1, 2000):
            v += -F(B, n) if isp(n) else F(n, B)
            if v < 0: neg = True
            elif neg: return n
    check('58.1 the flipped + path at B=71 returns to >= 0 at n = 154 from start 1 (155 from start 0)', (ret(1), ret(0)) == (154, 155), (ret(1), ret(0)))
    def count(Bv):              # #{1 <= n <= B : n/gcd(n,B) prime} = sum over d | B of #{primes q <= B/d, q not dividing B/d}
        tot = 0
        for d_ in range(1, isqrt(Bv) + 1):
            if Bv % d_ == 0:
                for dd in {d_, Bv // d_}:
                    m = Bv // dd
                    tot += sum(1 for q in range(2, m + 1) if isp(q) and m % q)
        return tot
    c5040 = count(5040)
    ratios = {Bv: count(Bv) / Bv for Bv in range(2, 12001)}
    rank = sorted(ratios, key=lambda b: (-ratios[b], b))
    check('58.1 the rule "n/gcd(n,B) prime" fires 3213 times per period at B = 5040 (not 3220); 5040 ranks 36th by rate among B <= 12000; 120 is first',
          c5040 == 3213 and rank.index(5040) + 1 == 36 and rank[0] == 120, (c5040, rank.index(5040) + 1, rank[:4]))


# ------------------------------------------------------------------ 58.2 the word
def mat(a, b, c, d): return (a, b, c, d)
def mmul(X, Y): return (X[0] * Y[0] + X[1] * Y[2], X[0] * Y[1] + X[1] * Y[3], X[2] * Y[0] + X[3] * Y[2], X[2] * Y[1] + X[3] * Y[3])
S = mat(0, -1, 1, 0); T = mat(1, 1, 0, 1); I2 = mat(1, 0, 0, 1); M_I = mat(-1, 0, 0, -1)
def Tp(k): return mat(1, k, 0, 1)
def pm_eq(X, Y): return X == Y or X == tuple(-x for x in Y)


def part_2():
    print('\n=== 58.2 the prime word in PSL(2,Z) ===')
    ST = mmul(S, T)
    check('58.2 S^2 = -I and (ST)^3 = -I: in PSL(2,Z), S has order 2 and ST order 3; S T^(g-1) has trace g-1 (hyperbolic for g >= 4)',
          mmul(S, S) == M_I and mmul(mmul(ST, ST), ST) == M_I and all(mmul(S, Tp(g - 1))[0] + mmul(S, Tp(g - 1))[3] == g - 1 for g in range(1, 40)))
    p, q, hit = 1, 1, None
    for n in range(1, 40):
        p, q = ((-q, p) if isp(n) else (p + q, q))
        if q == 0 and hit is None: hit = n
    if PLANT == '2':
        p, q, hit = 1, 1, None
        for n in range(1, 40):                       # planted: n = 1 treated as a prime step
            p, q = ((-q, p) if (isp(n) or n == 1) else (p + q, q))
            if q == 0 and hit is None: hit = n
    check('58.2 projective state (p:q) from 1, with n = 1 a T step: it first reaches infinity at n = 17; the steps n = 2, 3 cancel (S S = -I)',
          hit == 17 and mmul(S, S) == M_I, hit)
    ok = True
    for b in range(1, 10):
        for a in range(1, 10):
            lhs = mmul(mmul(mmul(S, Tp(b)), mmul(S, T)), mmul(S, Tp(a)))
            rhs = mmul(mmul(S, Tp(b - 1)), mmul(S, Tp(a - 1)))
            if PLANT == '1': rhs = mmul(mmul(S, Tp(b - 1)), mmul(S, Tp(a)))
            ok &= pm_eq(lhs, rhs)
    check('58.2 twin absorption: S T^b . S T . S T^a = +-S T^(b-1) . S T^(a-1) (from (ST)^3 = 1), all 1 <= a, b <= 9', ok)


# ------------------------------------------------------------------ 58.3 reduction and constellations
def phiH(H):
    out = 1
    for p, a in ((2, 4), (3, 2), (5, 1), (7, 1)):
        out *= p ** (a - 1) * (p - len({h % p for h in H}))
    return out


def windows(pat, lim):          # starting indices k >= 3 (prime >= 7) of the gap pattern, start prime <= lim
    L = len(pat); out = []
    g0 = pat[0]
    for k in range(3, len(G) - L + 1):
        if P[k] > lim: break
        if G[k] == g0 and all(G[k + j] == pat[j] for j in range(1, L)): out.append(k)
    return out


def reduce_word(entries):
    """Stack reduction of the minus continued fraction [[a_1, a_2, ...]] by
    [[b,1,c]] -> [[b-1,c-1]] and [[b,0,c]] -> [[b+c]]. Returns (reduced, absorbs, merge positions)."""
    st, ab, mz = [], 0, []
    for x in entries:
        st.append(x)
        while len(st) >= 3 and st[-2][0] in (0, 1):
            (b, kb), (m, km), (c, kc) = st[-3], st[-2], st[-1]
            if m == 1: st[-3:] = [(b - 1, kb), (c - 1, kc)]; ab += 1
            else: st[-3:] = [(b + c, kb)]; mz.append(km)
    return st, ab, mz


def part_3():
    print('\n=== 58.3 reduction of the word and prime constellations ===')
    pats = [((0, 1, 2), 0), ((0, 2), 360), ((0, 2, 4), 0), ((0, 2, 4, 6), 0), ((0, 2, 6, 8), 72),
            ((0, 2, 6, 8, 12), 48), ((0, 4, 6, 10, 12), 48), ((0, 4, 6, 10, 12, 16), 24)]
    check('58.3 box counts phi_H(5040): gaps 1,1 and 2,2 empty (a full mod-2 / mod-3 axis); twin 360, quadruplet 72, quintuplets 48, sextuplet 24',
          all(phiH(H) == v for H, v in pats), [phiH(H) for H, _ in pats])
    L7 = 10 ** 7
    k7 = next(k for k in range(len(P)) if P[k] > L7)
    gaps = G[:k7 - 1]
    c11 = sum(1 for k in range(len(gaps) - 1) if gaps[k] == 1 and gaps[k + 1] == 1)
    c22 = [P[k] for k in range(len(gaps) - 1) if gaps[k] == 2 and gaps[k + 1] == 2]
    check('58.3 below 10^7 the word never has two gap-1 letters in a row, and two twin letters in a row only at 3, 5, 7', c11 == 0 and c22 == [3], (c11, c22))
    ent = [(gaps[k] - 1, k) for k in range(3, len(gaps))]
    red, ab, mz = reduce_word(ent)
    tw = sum(1 for g in gaps[3:] if g == 2)
    W = {pat: len(windows(pat, L7)) for pat in [(2, 4, 2), (4, 2, 4, 2), (2, 4, 2, 4), (4, 2, 4, 2, 4)]}
    expect_mz = 18 if PLANT == '2' else 17
    check('58.3 below 10^7: 58978 twin gaps give 60178 absorptions; the 1200 extra = 898 quadruplets + 161 + 159 quintuplets - 18 sextuplets',
          tw == 58978 and ab == 60178 and ab - tw == W[(2, 4, 2)] + W[(4, 2, 4, 2)] + W[(2, 4, 2, 4)] - W[(4, 2, 4, 2, 4)] == 1200
          and (W[(2, 4, 2)], W[(4, 2, 4, 2)], W[(2, 4, 2, 4)], W[(4, 2, 4, 2, 4)]) == (898, 161, 159, 18), (tw, ab, W))
    check('58.3 the 17 zero entries (merges) are exactly the prime sextuplets (4,2,4,2,4) starting above 7; after reduction every interior entry is >= 2',
          len(mz) == expect_mz and all(tuple(gaps[k - 4:k + 1]) == (4, 2, 4, 2, 4) for k in mz)
          and len(mz) == sum(1 for k in windows((4, 2, 4, 2, 4), L7) if P[k] > 7) and min(x for x, _ in red[1:-1]) >= 2, len(mz))
    loc = [(x, P[k]) for x, k in red if 80 <= P[k] <= 140]
    check('58.3 the sextuplet 97..113 fuses the gaps 89 -> 97 and 113 -> 127 into one reduced entry 19 = 7 + 13 - 1',
          (19, 89) in loc and not any(P[k] == 113 for _, k in red), loc)
    return red


# ------------------------------------------------------------------ 58.4 xi
def rcf_(v, k):
    out = []
    for _ in range(k):
        t = v.numerator // v.denominator; out.append(t); v -= t
        if v == 0: break
        v = 1 / v
    return out


def part_4():
    print('\n=== 58.4 the boundary point xi ===')
    a = [G[k] - 1 for k in range(1, 3000)]                            # gaps from 3 -> 5 on
    def val(seq, K, tail):
        v = F(tail)
        for x in reversed(seq[:K]): v = x - 1 / v
        return v
    x200, x400, x400b = val(a, 200, 10 ** 6), val(a, 400, 10 ** 6), val(a, 400, F(-1, 3))
    digits = str((x400.numerator * 10 ** 20) // x400.denominator)
    check('58.4 xi = [[g_1 - 1, g_2 - 1, ...]] (gaps from 3 on) = 0.72954836537051...; 200 and 400 terms agree to 10^-25, independent of the tail',
          abs(x200 - x400) < F(1, 10 ** 25) and abs(x400 - x400b) < F(1, 10 ** 25) and digits.startswith('7295483653705'), '0.' + digits)
    head = [0, 1, 2, 1, 2, 3, 3, 1, 2, 1, 2, 2, 2, 1, 1, 1, 3, 1, 17]
    check('58.4 the regular continued fraction of xi begins [0; 1, 2, 1, 2, 3, 3, 1, 2, 1, 2, 2, 2, 1, 1, 1, 3, 1, 17, ...]',
          rcf_(x400, 19) == head, rcf_(x400, 19))
    def reduce_full(seq):
        s = list(seq)
        while True:
            i = next((i for i in range(1, len(s) - 1) if s[i] in (0, 1)), None)
            if i is None: return s
            s[i - 1:i + 2] = [s[i - 1] - 1, s[i + 1] - 1] if s[i] == 1 else [s[i - 1] + s[i + 1]]
    def regular(s):
        out = [s[0] - 1]
        for x in s[1:]: out += [1, x - 2]
        r = []
        for t in out:
            if len(r) >= 2 and r[-1] == 0: r.pop(); r[-1] += t
            else: r.append(t)
        return r
    def rcf(v, k):
        out = []
        for _ in range(k):
            t = v.numerator // v.denominator; out.append(t); v -= t
            if v == 0: break
            v = 1 / v
        return out
    ok = True
    for st in range(2, 80):
        ok &= regular(reduce_full(a[st:st + 600]))[1:35] == rcf(val(a[st:], 600, 10 ** 9), 40)[1:35]
    check('58.4 after full reduction [[c_1, c_2, ...]], the regular continued fraction is [c_1 - 1; 1, c_2 - 2, 1, c_3 - 2, ...] with zeros merged (78 tails)', ok)


# ------------------------------------------------------------------ 58.5 the word mod m
def part_5():
    print('\n=== 58.5 the word mod m ===')
    check('58.5 Brocard: n! + 1 = m^2 at (4,5), (5,11), (7,71) with m prime, so |F_m^2 \\ 0| = 4!, 5!, 7! and |SL_2(F_71)| = 71 * 7!',
          [(n, m) for n in range(1, 13) for m in [isqrt(factorial(n) + 1)] if m * m == factorial(n) + 1] == [(4, 5), (5, 11), (7, 71)]
          and all(isp(m) for m in (5, 11, 71)) and 71 * (71 ** 2 - 1) == 71 * 5040)
    L7 = 10 ** 7
    def walk(m, flag):
        p, q = 1, 1; cnt = {}
        for n in range(1, L7 + 1):
            if flag(n):
                p, q = (-q) % m, p
                cnt[(p, q)] = cnt.get((p, q), 0) + 1
            else:
                p = (p + q) % m
        K = sum(cnt.values()); Sn = m * m - 1; Ex = K / Sn
        chi = sum((cnt.get((x, y), 0) - Ex) ** 2 / Ex for x in range(m) for y in range(m) if (x, y) != (0, 0))
        return len(cnt), round(chi / (Sn - 1), 3)
    random.seed(1)
    cram = bytearray(L7 + 1); cram[2] = 1
    for n in range(3, L7 + 1): cram[n] = random.random() < 1 / log(n)
    rec_p = {5: 0.802, 7: 0.873, 11: 0.992, 13: 1.086, 67: 0.978, 71: 0.990, 73: 0.992, 79: 1.027}
    rec_c = {5: 1.013, 7: 0.755, 11: 1.000, 13: 1.046, 67: 0.994, 71: 0.976, 73: 0.984, 79: 1.022}
    if PLANT == '3': rec_p[71] = 2.000                                  # planted: 71 as an outlier
    got_p = {m: walk(m, lambda n: SV[n]) for m in rec_p}
    got_c = {m: walk(m, lambda n: cram[n]) for m in rec_c}
    check('58.5 the word mod m from (1,1), state after each of the 664579 prime steps below 10^7: every state visited; chi^2/dof as recorded (71 = 0.990)',
          all(got_p[m] == (m * m - 1, rec_p[m]) for m in rec_p), {m: v[1] for m, v in got_p.items()})
    check('58.5 the same with a seeded random model (n "prime" with probability 1/ln n, seed 1): chi^2/dof as recorded',
          all(got_c[m] == (m * m - 1, rec_c[m]) for m in rec_c), {m: v[1] for m, v in got_c.items()})


# ------------------------------------------------------------------ 58.6 Hardy-Littlewood
def part_6():
    print('\n=== 58.6 Hardy-Littlewood with the box constants ===')
    PATS = [(0, 2), (0, 2, 6, 8), (0, 2, 6, 8, 12), (0, 4, 6, 10, 12), (0, 4, 6, 10, 12, 16)]
    small = [p for p in P if p < 10 ** 6]
    def local(p, H):
        k = len(H); return (1 - len({h % p for h in H}) / p) / (1 - 1 / p) ** k
    def S_tr(H, ps):
        out = 1.0
        for p in ps: out *= local(p, H)
        return out
    SS = [S_tr(H, small) for H in PATS]
    check('58.6 singular series from the box local factors: 1.3203, 4.1512, 10.1318, 10.1318, 17.2986 (the published constants)',
          [round(s, 4) for s in SS] == [1.3203, 4.1512, 10.1318, 10.1318, 17.2986], [round(s, 4) for s in SS])
    def integral(a, b, k, N=200000):
        ua, ub = log(a), log(b); h = (ub - ua) / N
        f = lambda u: exp(u) / u ** k
        s = f(ua) + f(ub) + 4 * sum(f(ua + (2 * j - 1) * h) for j in range(1, N // 2 + 1)) + 2 * sum(f(ua + 2 * j * h) for j in range(1, N // 2))
        return s * h / 3
    def count(H, lo, hi):
        gaps = tuple(H[j + 1] - H[j] for j in range(len(H) - 1)); L = len(gaps); c = 0
        for k in range(3, len(G) - L + 1):
            p = P[k]
            if p > hi: break
            if p > lo and G[k] == gaps[0] and all(G[k + j] == gaps[j] for j in range(1, L)): c += 1
        return c
    lo, hi = 10 ** 7, 10 ** 8
    cnt = [count(H, lo, hi) for H in PATS]
    pred = [SS[i] * integral(lo, hi, len(H)) for i, H in enumerate(PATS)]
    rat = [round(c / p, 3) for c, p in zip(cnt, pred)]
    check('58.6 counts in (10^7, 10^8]: 381332, 3869, 537, 525, 64; actual / predicted = 0.999, 0.999, 0.999, 0.976, 1.223',
          cnt == [381332, 3869, 537, 525, 64] and rat == [0.999, 0.999, 0.999, 0.976, 1.223], (cnt, rat))
    ex = cnt[1] + cnt[2] + cnt[3] - cnt[4]; exp_ = pred[1] + pred[2] + pred[3] - pred[4]
    check('58.6 extra absorptions in (10^7, 10^8]: 4867 against 4895 predicted (ratio 0.994)', ex == 4867 and round(ex / exp_, 3) == 0.994, (ex, round(exp_)))
    ladder = {'5040': [2, 3, 5, 7], '55440': [2, 3, 5, 7, 11], '720720': [2, 3, 5, 7, 11, 13], '12252240': [2, 3, 5, 7, 11, 13, 17]}
    tab = {lab: [round(S_tr(H, ps) / SS[i], 3) for i, H in enumerate(PATS)] for lab, ps in ladder.items()}
    rec = {'5040': [1.035, 1.261, 1.507, 1.507, 1.930], '55440': [1.025, 1.175, 1.324, 1.324, 1.554],
           '720720': [1.018, 1.120, 1.215, 1.215, 1.353], '12252240': [1.014, 1.092, 1.162, 1.162, 1.260]}
    check('58.6 the box ladder: the truncated constant at 5040 overshoots by 3.5%, 26%, 51%, 51%, 93%, and shrinks slowly up the ladder',
          tab == rec, tab['5040'])


if __name__ == '__main__':
    print(f'sieve to 1e8: {len(P)} primes ({time.time() - t0:.0f} s)')
    part_1(); part_2(); part_3(); part_4(); part_5(); part_6()
    nf = sum(1 for _, ok in RESULTS if not ok)
    print(f'\n{len(RESULTS) - nf} passed, {nf} failed, {time.time() - t0:.0f} s')
    sys.exit(1 if nf else 0)
