#!/usr/bin/env python3
"""Geometric Sorting, rotated: the half-turn r -> -r of the GS classes (Supplement 25; GS+ = GS*, GS- = the original GS).

Standard library only, exact arithmetic for every class count. Exit code 0 means every check passed.

Definitions (mod 630 = 2 * 3^2 * 5 * 7):
  GS   = { r coprime to 630 : r mod 210 in S210, r mod 9 in {1,4,7,8} }        (Master 12, 24.1)
  GS*  = { -r mod 630 : r in GS } = { r mod 210 in -S210, r mod 9 in {1,2,5,8} }
  S210 = {13,19,37,53,67,79,97,109,127,139,157,169,187,199}

Statements checked:
  25.1  Lemma        r -> -r is an automorphism of (Z/630Z)^x, so |GS*| = |GS| = 40 and both have density 5/18.
  25.2  Lemma        13 of the 14 residues of S210 are 1 mod 3; 13 of the 14 residues of -S210 are 2 mod 3.
  25.3  Identity     -S210 = {11,23,41,53,71,83,101,113,131,143,157,173,191,197}: it contains 71 and 83,
                     and GS* contains the primes 11, 23, 41, 53, 71, 83.
  25.4  Lemma        A prime p > 7 with 2p+1 prime lies in one of the 45 classes r mod 630 with
                     gcd(2r+1, 630) = 1. GS contains 1 of them; GS* contains 30.
  25.5  Prediction   Under the Hardy-Littlewood (Bateman-Horn) heuristic, admissible classes carry equal
                     shares, so the Sophie Germain ratio GS*/rest is (30/40)/(15/104) = 26/5 = 5.2,
                     and GS/rest is (1/40)/(44/104) = 13/220. Lower twins: (18/40)/(27/104) = 26/15.
                     The share of all Sophie Germain primes that lie in GS* is 30/45 = 2/3.
  25.6  Computation  The observed ratios on primes 11 <= p < LIMIT match 25.5.
  25.7  Scope        -1 is the natural rotation but not the optimal one: the best of all 144 unit
                     multipliers captures 33 admissible classes (15 multipliers do; 21 tie with -1 at 30).
                     x71 (also an involution mod 630) gives 18.
  25.8  Lemma        Duality: 2(-r)+1 = -(2r-1), so -r is first-kind admissible (2p+1) iff r is
                     second-kind admissible (2p-1). The original GS holds 30 of the 45 classes
                     admissible for 2p-1: GS is the second-kind set, GS* the first-kind set.
  25.9  Lemma        Doubling depth mod 210. Under r -> 2r+1 the 48 units split 33/7/4/4 by the number
                     of terms that stay coprime to 210 (1, 2, 3, never fails). A first-kind Cunningham
                     chain of length >= 4 whose first term p > 7 has p in {89, 149, 179, 209} mod 210.
                     Neither GS nor GS* contains any of those classes.

  python3 gs_rotation.py           primes to 10^6
  python3 gs_rotation.py --full    primes to 10^7 (a few seconds)
"""
import sys
from fractions import Fraction
from math import gcd

M = 630
S210 = [13, 19, 37, 53, 67, 79, 97, 109, 127, 139, 157, 169, 187, 199]
DR = {1, 4, 7, 8}
UNITS = [r for r in range(M) if gcd(r, M) == 1]
GS = sorted(r for r in UNITS if r % 210 in S210 and r % 9 in DR)
GS_STAR = sorted((-r) % M for r in GS)
SG_ADM = sorted(r for r in UNITS if gcd(2 * r + 1, M) == 1)
TWIN_ADM = sorted(r for r in UNITS if gcd(r + 2, M) == 1)


def class_ratio(cls, adm):
    """(share of cls that is admissible) / (share of the other classes that is admissible), exact."""
    rest = [r for r in UNITS if r not in cls]
    a = sum(r in adm for r in cls)
    b = sum(r in adm for r in rest)
    return Fraction(a, len(cls)) / Fraction(b, len(rest)), a


def sieve(n):
    b = bytearray([1]) * (n + 1)
    b[0] = b[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if b[i]:
            b[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
    return b


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def miller_rabin(n):
    """Deterministic for n < 3.3 * 10^24 (bases 2..41)."""
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    for q in small:
        if n % q == 0:
            return n == q
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def main(argv):
    limit = 10 ** 7 if "--full" in argv else 10 ** 6
    ok = True

    def check(label, got, want):
        nonlocal ok
        good = got == want
        ok &= good
        print(f"[{'PASS' if good else 'FAIL'}] {label}: {got}")

    print("Classes (exact)")
    check("25.1 |GS|, |GS*| (of 144 units)", (len(GS), len(GS_STAR)), (40, 40))
    check("25.1 density 40/144", Fraction(len(GS_STAR), len(UNITS)), Fraction(5, 18))
    check("25.1 -GS* = GS", sorted((-r) % M for r in GS_STAR), GS)
    check("25.2 S210 residues = 1 mod 3", sum(r % 3 == 1 for r in S210), 13)
    neg = sorted((-r) % 210 for r in S210)
    check("25.2 -S210 residues = 2 mod 3", sum(r % 3 == 2 for r in neg), 13)
    check("25.3 -S210", neg, [11, 23, 41, 53, 71, 83, 101, 113, 131, 143, 157, 173, 191, 197])
    check("25.3 primes <= 100 in GS*", [p for p in range(2, 101) if is_prime(p) and p % M in GS_STAR], [11, 23, 41, 53, 71, 83])
    check("25.3 71, 83 in GS (original)", (71 in GS, 83 in GS), (False, False))

    print("\nSophie Germain admissibility (exact)")
    check("25.4 SG-admissible classes mod 630", len(SG_ADM), 45)
    sg_gs, n_gs = class_ratio(GS, set(SG_ADM))
    sg_star, n_star = class_ratio(GS_STAR, set(SG_ADM))
    tw_star, _ = class_ratio(GS_STAR, set(TWIN_ADM))
    check("25.4 admissible classes in GS, GS*", (n_gs, n_star), (1, 30))
    check("25.5 predicted SG ratio GS*/rest", sg_star, Fraction(26, 5))
    check("25.5 predicted SG ratio GS/rest", sg_gs, Fraction(13, 220))
    check("25.5 predicted lower-twin ratio GS*/rest", tw_star, Fraction(26, 15))

    print(f"\nObserved on primes 11 <= p < {limit:,}")
    b = sieve(2 * limit + 3)
    P = [p for p in range(11, limit) if b[p]]
    gs, star = set(GS), set(GS_STAR)

    def observed(cls, test):
        a = [p for p in P if p % M in cls]
        c = [p for p in P if p % M not in cls]
        return (sum(map(test, a)) / len(a)) / (sum(map(test, c)) / len(c)), len(a) / len(P)

    sg = lambda p: b[2 * p + 1]
    tw = lambda p: b[p + 2]
    o_star, dens = observed(star, sg)
    o_gs, _ = observed(gs, sg)
    o_tw, _ = observed(star, tw)
    print(f"       density of GS*: {dens:.5f}  (5/18 = {5 / 18:.5f})")
    print(f"       SG ratio  GS*: {o_star:.3f} (predicted 5.200)   GS: {o_gs:.4f} (predicted {13 / 220:.4f})")
    print(f"       lower-twin ratio GS*: {o_tw:.3f} (predicted {26 / 15:.3f})")
    check("25.6 SG ratio GS* within 3% of 26/5", abs(o_star / 5.2 - 1) < 0.03, True)
    check("25.6 SG ratio GS within 10% of 13/220", abs(o_gs / (13 / 220) - 1) < 0.10, True)
    check("25.6 lower-twin ratio GS* within 3% of 26/15", abs(o_tw / (26 / 15) - 1) < 0.03, True)
    share = sum(1 for p in P if sg(p) and p % M in star) / sum(1 for p in P if sg(p))
    print(f"       share of Sophie Germain primes that lie in GS*: {share:.4f} (predicted 30/45 = 2/3)")
    check("25.6 share of SG primes in GS* within 1% of 2/3", abs(share * 1.5 - 1) < 0.01, True)

    print("\nScope: other rotations (exact)")
    counts = {u: len({u * r % M for r in GS} & set(SG_ADM)) for u in UNITS}
    check("25.7 best multiplier captures", max(counts.values()), 33)
    check("25.7 x(-1) captures", counts[M - 1], 30)
    check("25.7 x71 (71^2 = 1 mod 630) captures", (71 * 71 % M, counts[71]), (1, 18))

    print("\nDuality with the second kind (exact, then observed)")
    adm2 = set(r for r in UNITS if gcd(2 * r - 1, M) == 1)
    check("25.8 classes admissible for 2p-1", len(adm2), 45)
    check("25.8 -(first-kind admissible) = second-kind admissible", sorted((-r) % M for r in SG_ADM) == sorted(adm2), True)
    r2, n2 = class_ratio(GS, adm2)
    check("25.8 GS holds second-kind classes; predicted ratio", (n2, r2), (30, Fraction(26, 5)))
    o2, _ = observed(gs, lambda p: b[2 * p - 1])
    share2 = sum(1 for p in P if b[2 * p - 1] and p % M in gs) / sum(1 for p in P if b[2 * p - 1])
    print(f"       2p-1 ratio GS: {o2:.3f} (predicted 5.200); share of second-kind pairs in GS: {share2:.4f}")
    check("25.8 observed 2p-1 ratio GS within 3% of 26/5", abs(o2 / 5.2 - 1) < 0.03, True)
    check("25.8 share within 1% of 2/3", abs(share2 * 1.5 - 1) < 0.01, True)

    print("\nDoubling depth mod 210 and long chains")
    def depth(r):
        k = 0
        while gcd(r, 210) == 1 and k < 50:
            r = (2 * r + 1) % 210
            k += 1
        return k
    u210 = [r for r in range(210) if gcd(r, 210) == 1]
    dd = {}
    for r in u210:
        dd[depth(r)] = dd.get(depth(r), 0) + 1
    check("25.9 depth distribution (1,2,3,never)", (dd.get(1), dd.get(2), dd.get(3), dd.get(50)), (33, 7, 4, 4))
    lanes = sorted(r for r in u210 if depth(r) == 50)
    check("25.9 never-failing lanes", lanes, [89, 149, 179, 209])
    check("25.9 lanes in GS, GS*", (sum(r % 210 in lanes for r in GS), sum(r % 210 in lanes for r in GS_STAR)), (0, 0))
    def prime(n):
        # the sieve covers n <= 2*limit+3; 4p+3 and 8p+7 can exceed it, so test those exactly
        # (Correction 25.9.1: treating them as composite had given 319 instead of 890 below 10^7)
        return b[n] if n < len(b) else miller_rabin(n)

    def chain4(p):
        return prime(p) and prime(2 * p + 1) and prime(4 * p + 3) and prime(8 * p + 7)
    long_ = [p for p in P if chain4(p)]
    print(f"       primes 11 <= p < {limit:,} with p, 2p+1, 4p+3, 8p+7 all prime: {len(long_)}")
    check("25.9 every one lies in a lane", all(p % 210 in lanes for p in long_), True)
    want = {10 ** 6: 157, 10 ** 7: 890}.get(limit)
    if want is not None:
        check(f"25.9.1 count of such p below {limit:,}", len(long_), want)
        by_lane = [sum(1 for p in long_ if p % 210 == r) for r in lanes]
        print(f"       by lane {lanes}: {by_lane}")

    print("\nCERTIFIED: GS rotation" if ok else "\nNOT CERTIFIED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
