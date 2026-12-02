"""registry_logged_sweep.py -- Supplement 54 (Master 12): the Logged entries of the Master 11 registry, regenerated with controls.

Standard library only; exact integer arithmetic except where a line says "estimate" (a seeded sample, never used for a
stated count).  Exit 0 iff every check passes.  About 2 seconds.

Each section regenerates the facts behind one Logged registry entry (Master 11, Registry 36, 58, 80, 87, 97-101, 122-125, 135)
and then runs the control that Master 11 either did not run or ran against a base rate that does not fit.  A check passes when
the computed value equals the value stated in Supplement 54; it does not mean the entry is "true", only that the number is as recorded.

54.1  Registry 36   the 53 tell: supersingular primes and the base rate of 5-of-6 (Cited list).
54.2  Registry 58   911 -> 1823 -> 196884: the facts, and the base rate of the blind selection.
54.3  Registry 80   the lanes race, primes below 10^7 by residue mod 5040, anchors against all 1152 lanes.
54.4  Registry 87   the 7!+-1 sandwich, Brown numbers mod 6 (the "lands on 5 mod 6" inference is not forced), the Erdos sum.
54.5  Registry 97   n^2 - 5040 a square for n = 71..88: against all N in 4000..6000 and against divisor-rich N.
54.6  Registry 98   561 and the divisors of 5040; base rate among divisor-rich N.
54.7  Registry 99   the Carmichael numbers below 10^6 and the primes that divide them.
54.8  Registry 100  the Coxeter-number overlap: exact hypergeometric.
54.9  Registry 101  primes 17, 53, 71 = 8 mod 9: base rate over all class patterns.
54.10 Registry 122, 123  640320, and the remainder 24 mod 5040: reduced to 744 = 24 + 6! and a cubic residue mod 7.
54.11 Registry 124  Mills primes and w = 1361.
54.12 Registry 125  41 -> 83 -> 167 and the Wagstaff exponents.
54.13 Registry 135  definitional; nothing to test.
"""
import sys
import random
from math import comb, isqrt, gcd
from fractions import Fraction
from itertools import product
from collections import Counter, defaultdict

ok = True


def check(label, got, want=True):
    global ok
    good = got == want
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] {label}: {got}" + ("" if good else f"  (wanted {want})"))


def sieve(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return s


def spf_table(n):
    spf = list(range(n + 1))
    for i in range(2, isqrt(n) + 1):
        if spf[i] == i:
            for j in range(i * i, n + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf


SPF = spf_table(100001)


def factor(n):
    f = {}
    while n > 1:
        p = SPF[n] if n <= 100000 else None
        if p is None:
            d = 2
            while d * d <= n:
                while n % d == 0:
                    f[d] = f.get(d, 0) + 1
                    n //= d
                d += 1
            if n > 1:
                f[n] = f.get(n, 0) + 1
            return f
        f[p] = f.get(p, 0) + 1
        n //= p
    return f


def factor_big(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return sorted(ds)


def probable_prime(n):
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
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


S = sieve(10 ** 7)
ANCH = [11, 17, 29, 41, 53, 71, 83]
M = 5040


def main():
    rng = random.Random(54)

    # ---------------------------------------------------------------- 54.1  Registry 36
    print("54.1 Registry 36: the 53 tell")
    ss = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 41, 47, 59, 71]   # supersingular primes = primes dividing |Monster| (Ogg; Cited)
    pr71 = [p for p in range(2, 72) if S[p]]
    check("the 15 supersingular primes are among the 20 primes up to 71 (Cited list; every prime above 71 is not supersingular)",
          (len(pr71), len([p for p in pr71 if p in ss]), [p for p in pr71 if p not in ss]), (20, 15, [37, 43, 53, 61, 67]))
    check("anchors {11,17,29,41,53,71,83}: five of the six at most 71 are supersingular (53 is not; 83 is above 71)",
          [a in ss for a in ANCH], [True, True, True, True, False, True, False])
    pval = Fraction(sum(comb(15, k) * comb(5, 6 - k) for k in (5, 6)), comb(20, 6))
    check("base rate: six primes drawn from the 20 primes up to 71 give at least five supersingular with probability 1001/1938 = {:.3f}; expected 4.5, so the 53 tell does not discriminate".format(float(pval)),
          pval, Fraction(comb(15, 5) * 5 + comb(15, 6), comb(20, 6)))

    # ---------------------------------------------------------------- 54.2  Registry 58
    print("54.2 Registry 58: the 911 -> 1823 -> 196884 chain")
    check("196884 = 4 * 27 * 1823 = 108 * 1823; 1823 = 2*911 + 1 with both prime; 911 = 71 mod 210 and 1823 = 143 mod 210",
          (factor(196884), 196884 == 108 * 1823, S[911] and S[1823] and 1823 == 2 * 911 + 1, 911 % 210, 1823 % 210), ({2: 2, 3: 3, 1823: 1}, True, True, 71, 143))
    sg = [p for p in range(2, 4000) if S[p] and S[2 * p + 1]]
    check("Sophie Germain primes below 4000 that are 71 mod 210: 281, 491, 911, 3851; only 911 has its safe prime dividing 196884",
          ([p for p in sg if p % 210 == 71], [p for p in sg if 196884 % (2 * p + 1) == 0]), ([281, 491, 911, 3851], [911]))
    hit = anyhit = 0
    for N in range(190000, 200001):
        fs = factor_big(N)
        anyhit += any(q > 5 and S[(q - 1) // 2] for q in fs)
        hit += any(q > 5 and S[(q - 1) // 2] and ((q - 1) // 2) % 210 == 71 for q in fs)
    check("control, N = 190000..200000: a safe-prime factor with Germain prime = 71 mod 210 occurs for 47 of 10001 numbers (0.47%); any safe-prime factor for 3644 (36.4%). The rule that picks 911 is chosen after seeing 196884, as Master 11 said: the chain is retrodictive",
          (hit, anyhit), (47, 3644))

    # ---------------------------------------------------------------- 54.3  Registry 80
    print("54.3 Registry 80: the lanes race")
    cnt = [0] * M
    for p in range(2, 10 ** 7 + 1):
        if S[p]:
            cnt[p % M] += 1
    lanes = [r for r in range(M) if gcd(r, M) == 1]
    vals = [cnt[r] for r in lanes]
    tot = sum(vals)
    mean = tot / 1152
    sd = (sum((v - mean) ** 2 for v in vals) / 1152) ** 0.5
    check("primes below 10^7: 664579 in all, 664575 in the 1152 lanes (the other four are 2, 3, 5, 7); mean 576.9 per lane, range 537..616, standard deviation 12.2 (a Poisson count would give 24: each lane has only about ten candidates per prime, so the counts are under-dispersed)",
          (sum(S), tot, round(mean, 1), min(vals), max(vals), round(sd, 1)), (664579, 664575, 576.9, 537, 616, 12.2))
    pos = {r: i + 1 for i, r in enumerate(sorted(lanes, key=lambda r: -cnt[r]))}
    check("anchor lanes 11, 17, 29, 41, 53, 71, 83: counts, and rank among 1152 (11, 71, 83 above the mean, 17, 29, 41, 53 below, as recorded; 17 and 53 sit near the bottom)",
          ([cnt[a] for a in ANCH], [pos[a] for a in ANCH]), ([603, 552, 567, 572, 556, 590, 584], [21, 1130, 890, 736, 1098, 162, 310]))
    sq = Counter(x * x % M for x in range(M))
    by = defaultdict(list)
    for r in lanes:
        by[sq[r]].append(cnt[r])
    check("direction of the Chebyshev bias, exactly computed: the 36 lanes with 32 square roots mod 5040 average 569.8 primes, the other 1116 (non-squares) average 577.1; every anchor is a non-square lane, so the anchors are not singled out",
          (len(by[32]), round(sum(by[32]) / 36, 1), len(by[0]), round(sum(by[0]) / 1116, 1), [sq[a] for a in ANCH]), (36, 569.8, 1116, 577.1, [0] * 7))
    am = sum(cnt[a] for a in ANCH) / 7
    sims = [sum(cnt[r] for r in rng.sample(lanes, 7)) / 7 for _ in range(20000)]
    pa = sum(1 for x in sims if x >= am) / 20000
    check("estimate (seeded, 20000 draws): seven random lanes average at least the anchors' {:.1f} with probability {:.2f}, so the anchors are an ordinary sample of the lanes".format(am, pa),
          0.55 < pa < 0.80, True)

    def first_prime(r):
        for p in range(r, 10 ** 7 + 1, M):
            if p > 1 and S[p]:
                return p
    check("first prime in each lane: the anchors open at themselves; the latest lane to open does so at 75539 (about 75,000, as recorded)",
          ([first_prime(a) for a in ANCH], max(first_prime(r) for r in lanes)), (ANCH, 75539))

    # ---------------------------------------------------------------- 54.4  Registry 87
    print("54.4 Registry 87: the 7! +- 1 sandwich")
    import math
    check("7!-1 = 5039 and 4!-1 = 23 are prime; 5!-1 = 119 = 7*17 is not, because 11^2 = 2 mod 7 (so 7 divides 11^2 - 2); 7!+1 = 71^2, 4!+1 = 5^2, 5!+1 = 11^2",
          (S[5039], S[23], 119 == 7 * 17, 11 * 11 % 7, math.factorial(7) + 1 == 71 ** 2, math.factorial(4) + 1 == 25, math.factorial(5) + 1 == 121), (1, 1, True, 2, True, True, True))
    check("Brown numbers m = 5, 11, 71 are all 5 mod 6. What is forced is m = +-1 mod 6 (m odd, 3 not dividing m): both 1 and 5 are allowed. Three of three on 5 has probability 1/8 if the two classes were equally likely, so 'lands on 5 mod 6' is an observation, not a consequence",
          ([m % 6 for m in (5, 11, 71)], [(m * m - 1) % 6 for m in (5, 7, 11, 13, 71)], Fraction(1, 2) ** 3), ([5, 5, 5], [0] * 5, Fraction(1, 8)))
    es = sum(1 / math.sqrt(math.factorial(n)) for n in range(8, 40))
    check("Erdos heuristic: the sum of 1/sqrt(n!) over n >= 8 is 7.4e-3 (as recorded)", round(es, 4), 0.0074)

    # ---------------------------------------------------------------- 54.5  Registry 97
    print("54.5 Registry 97: 73^2 - 5040 = 17^2")
    is_sq = lambda t: t >= 0 and isqrt(t) ** 2 == t

    def window(N):
        a = isqrt(N) + (isqrt(N) ** 2 < N)
        return sum(1 for n in range(a, a + 18) if is_sq(n * n - N))
    check("n^2 - 5040 is a square for n = 71, 72, 73, 81, 83, 88 (six of the 18 values n = 71..88), exactly as recorded",
          [n for n in range(71, 89) if is_sq(n * n - 5040)], [71, 72, 73, 81, 83, 88])
    dist = Counter(window(N) for N in range(4000, 6001))
    check("control, all N in 4000..6000: the same count for the 18 values from the integer part of sqrt(N) is 0, 1, 2, 3, 4, 5, 6 for 1487, 381, 89, 33, 6, 4, 1 of them; 5040 is the single N with six. So '6 of 18 is not rare' is wrong for a random N",
          sorted(dist.items()), [(0, 1487), (1, 381), (2, 89), (3, 33), (4, 6), (5, 4), (6, 1)])
    rich = [N for N in range(4000, 6001) if len(divisors(N)) >= 48]
    check("among the 12 numbers N in 4000..6000 with at least 48 divisors the counts are 3, 5, 2, 3, 6, 5, 3, 2, 3, 5, 3, 2 (4200 to 5940): 5040 is the extreme of a divisor-rich family, so the cause is the many divisor pairs near sqrt(5040), not the nearness of 71^2 (Master 11's explanation)",
          [(N, window(N)) for N in rich], [(4200, 3), (4320, 5), (4620, 2), (4680, 3), (5040, 6), (5280, 5), (5400, 3), (5460, 2), (5544, 3), (5760, 5), (5880, 3), (5940, 2)])

    # ---------------------------------------------------------------- 54.6/54.7  Registry 98, 99
    print("54.6 Registry 98 and 54.7 Registry 99: Carmichael numbers")
    spf6 = spf_table(10 ** 6)

    def carm6(n):
        f, m = {}, n
        while m > 1:
            p = spf6[m]
            f[p] = f.get(p, 0) + 1
            m //= p
        return len(f) >= 3 and all(e == 1 for e in f.values()) and all((n - 1) % (p - 1) == 0 for p in f)
    C6 = [n for n in range(3, 10 ** 6, 2) if spf6[n] != n and carm6(n)]
    Cset = set(C6)
    check("Carmichael numbers below 5041 are 561, 1105, 1729, 2465, 2821; of the 60 divisors of 5040 only 560 has d+1 Carmichael",
          ([n for n in C6 if n <= 5041], [d for d in divisors(5040) if d + 1 in Cset], len(divisors(5040))), ([561, 1105, 1729, 2465, 2821], [560], 60))
    rows = [N for N in range(1000, 100001) if len(divisors(N)) >= 48]
    rich2 = [N for N in rows if 3000 <= N <= 8000]
    hits = lambda N: any(d + 1 in Cset for d in divisors(N))
    check("control: of the 33 numbers N in 3000..8000 with at least 48 divisors, 5 have a divisor d with d+1 Carmichael (3360, 5040, 6600, 6720, 7392); over 1000..100000 it is 316 of 2652 (11.9%). The Poisson 5.8% in Master 11 ignored that C-1 is divisible by lcm(p-1) and so is rich in small divisors; 5040 is not unusual",
          (len(rich2), [N for N in rich2 if hits(N)], len(rows), sum(1 for N in rows if hits(N))), (33, [3360, 5040, 6600, 6720, 7392], 2652, 316))
    cc = Counter()
    for n in C6:
        m = n
        while m > 1:
            p = spf6[m]
            cc[p] += 1
            while m % p == 0:
                m //= p
    check("Carmichael numbers below 10^6: there are 43; the prime 13 divides 22 (51.2%), 7 divides 17, 17 and 19 divide 10 each: 13 leads, as recorded; 31 divides 7",
          (len(C6), cc[13], cc[7], cc[17], cc[19], cc[31], max(cc, key=cc.get)), (43, 22, 17, 10, 10, 7, 13))

    # ---------------------------------------------------------------- 54.8  Registry 100
    print("54.8 Registry 100: Coxeter-number overlap")
    coxeter, gaps = {6, 12, 18, 30}, {12, 18, 30, 42}
    p3 = Fraction(comb(4, 3) * comb(3, 1), comb(7, 4))
    check("the gap set {12,18,30,42} shares {12,18,30} with the exceptional Coxeter numbers {6,12,18,30}; both lie among the 7 multiples of 6 up to 42; the probability of exactly 3 shared is 12/35 = 34% and of at least 3 is 13/35 = 37%; not significant (the gap set itself is taken from Master 11, not regenerated here)",
          (sorted(coxeter & gaps), p3, p3 + Fraction(1, 35)), ([12, 18, 30], Fraction(12, 35), Fraction(13, 35)))

    # ---------------------------------------------------------------- 54.9  Registry 101
    print("54.9 Registry 101: 17, 53, 71 = 8 mod 9")
    check("anchor primes mod 9: 11, 29, 83 are 2; 17, 53, 71 are 8; 41 is 5", [p % 9 for p in ANCH], [2, 8, 2, 5, 8, 8, 2])
    good = sum(1 for t in product(range(6), repeat=7) if max(Counter(t).values()) >= 3)
    check("base rate: seven primes spread over the six unit classes mod 9 put at least three in one class with probability 701/1296 = 54%, so three of seven in class 8 is ordinary (classes 2 and 8 both hold three)",
          Fraction(good, 6 ** 7), Fraction(701, 1296))

    # ---------------------------------------------------------------- 54.10  Registry 122, 123
    print("54.10 Registry 122 and 123: 640320 and the remainder 24")
    check("640320 = 960 * 23 * 29 = 2^6 * 3 * 5 * 23 * 29; 23 = 2*11 + 1", (640320 == 960 * 23 * 29, factor_big(640320), 23 == 2 * 11 + 1), (True, {2: 6, 3: 1, 5: 1, 23: 1, 29: 1}, True))
    heeg = [(-3, 0), (-4, 12), (-7, 15), (-8, 20), (-11, 32), (-19, 96), (-43, 960), (-67, 5280), (-163, 640320)]   # c = |j|^(1/3), Cited
    cands = [d for d, c in heeg if (c ** 3 + 744) % M == 24]
    mult240 = [d for d, c in heeg if c and c % 240 == 0]
    check("c^3 + 744 mod 5040 is 24 for d = -43, -67, -163 and for no other of the nine Heegner values; the nonzero c divisible by 240 are exactly these three (960 = 240*4, 5280 = 240*22, 640320 = 240*2668)",
          (cands, mult240, [c // 240 for d, c in heeg if c and c % 240 == 0]), ([-43, -67, -163], [-43, -67, -163], [4, 22, 2668]))
    check("explanation: 744 = 24 + 720, and if 240 divides c then c^3 is divisible by 16, 9 and 5, so c^3 + 744 = 24 mod 720 for every such c; only the factor 7 is left, where c = 240k gives c^3 = k^3 mod 7 and k^3 = 1 for k = 4, 22, 2668 (k = 4, 1, 1 mod 7). Given k not 0 mod 7 the chance that all three have k^3 = 1 is 1/8, and why 240 divides c for these three is not explained here",
          (744 == 24 + 720, all(c ** 3 % q == 0 for c in (240, 960, 5280, 640320) for q in (16, 9, 5)), [k % 7 for k in (4, 22, 2668)], [pow(k, 3, 7) for k in (4, 22, 2668)], Fraction(1, 2) ** 3),
          (True, True, [4, 1, 1], [1, 1, 1], Fraction(1, 8)))

    # ---------------------------------------------------------------- 54.11  Registry 124
    print("54.11 Registry 124: Mills primes and w")
    def next_prime(n):
        n += 1
        while not probable_prime(n):
            n += 1
        return n
    mp = [2]
    for _ in range(3):
        mp.append(next_prime(mp[-1] ** 3))
    check("Mills primes P_1..P_4 = 2, 11, 1361, 2521008887 (each the least prime above the cube of the one before)", mp, [2, 11, 1361, 2521008887])
    check("w = 1361 is the CRT solution of w = 1 mod 16, 2 mod 9, 1 mod 5, 3 mod 7 (unique mod 5040), and 1361 = 80*17 + 1; the arithmetic is exact and there is no mechanism in either direction",
          ([w for w in range(M) if w % 16 == 1 and w % 9 == 2 and w % 5 == 1 and w % 7 == 3], 80 * 17 + 1), ([1361], 1361))

    # ---------------------------------------------------------------- 54.12  Registry 125
    print("54.12 Registry 125: 41 -> 83 -> 167 and Wagstaff exponents")
    wag = [p for p in range(3, 200) if probable_prime(p) and probable_prime((2 ** p + 1) // 3)]
    odd_primes = [p for p in range(3, 200) if probable_prime(p)]
    check("41, 83, 167 are prime and each is twice the last plus 1; the Wagstaff exponents below 200 (probable primes, 12 bases, matching the published list) are 3, 5, 7, 11, 13, 17, 19, 23, 31, 43, 61, 79, 101, 127, 167, 191, 199",
          (all(probable_prime(p) for p in (41, 83, 167)), 83 == 2 * 41 + 1, 167 == 2 * 83 + 1, wag), (True, True, True, [3, 5, 7, 11, 13, 17, 19, 23, 31, 43, 61, 79, 101, 127, 167, 191, 199]))
    check("base rate: 17 of the 45 odd primes below 200 (37.8%) are Wagstaff exponents, so a prime near 167 being one is ordinary", (len(wag), len(odd_primes)), (17, 45))

    # ---------------------------------------------------------------- 54.13  Registry 135
    print("54.13 Registry 135: Chaitin and Liouville")
    check("nothing to test: the Chaitin entry is refuted as a geometric map, and Liouville's L has a 1 at every position n! by definition (1, 2, 6, 24, 120, 720, 5040, 40320)",
          [math.factorial(n) for n in range(1, 9)], [1, 2, 6, 24, 120, 720, 5040, 40320])

    print("\nALL PASSED" if ok else "\nSOME FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
