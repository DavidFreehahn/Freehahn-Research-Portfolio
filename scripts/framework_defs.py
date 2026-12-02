#!/usr/bin/env python3
"""framework_defs.py -- canonical definitions of the Freehahn Framework (baseline, 1 October 2026).

Import this module instead of re-typing residue lists. Run it directly to self-check every
definition against its defining property (standard library only, exit 0 on success).

    from framework_defs import is_gs, GS, GS_MINUS, CHAIN_LANES_210

Definitions (docs/FREEHAHN-FRAMEWORK.md, section 3):
  GS        Geometric Sorting classes mod 630:  r mod 210 in T210 and r mod 9 in {1,2,5,8}.
            40 of the 144 unit classes. The first-kind (Sophie Germain, p -> 2p+1) set.
  GS_MINUS  -GS mod 630, the second-kind (p -> 2p-1) companion. (Before Supplement 25 this
            set was called "GS"; records dated earlier use that name.)
  CHAIN_LANES_210
            the four classes mod 210 in which r -> 2r+1 never meets a multiple of 2, 3, 5, 7.
"""
import sys
from math import gcd

MOD = 630
T210 = (11, 23, 41, 53, 71, 83, 101, 113, 131, 143, 157, 173, 191, 197)
DR9 = (1, 2, 5, 8)
UNITS_630 = tuple(r for r in range(MOD) if gcd(r, MOD) == 1)

GS = frozenset(r for r in UNITS_630 if r % 210 in T210 and r % 9 in DR9)
GS_MINUS = frozenset((-r) % MOD for r in GS)
SG_ADMISSIBLE = frozenset(r for r in UNITS_630 if gcd(2 * r + 1, MOD) == 1)      # (p, 2p+1)
SECOND_KIND_ADMISSIBLE = frozenset(r for r in UNITS_630 if gcd(2 * r - 1, MOD) == 1)  # (p, 2p-1)
CHAIN_LANES_210 = (89, 149, 179, 209)

EULER_CELL_OFFSETS = (0, 12, 30, 42)          # p, p+12, p+30, p+42 (Identity 9.5)
EULER_CELLS = ((11, 23, 41, 53), (17, 29, 47, 59), (29, 41, 59, 71), (41, 53, 71, 83))
CELL_31 = (3, 19, 43, 59)                     # offsets 0, 16, 40, 56; unique (Lemma 24.8)


def is_gs(p):
    """True if the integer p > 7 lies in a GS class mod 630."""
    return p % MOD in GS


def is_gs_minus(p):
    return p % MOD in GS_MINUS


def _is_prime(n):
    return n >= 2 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def _selfcheck():
    ok = True

    def check(label, got, want):
        nonlocal ok
        good = got == want
        ok &= good
        print(f"[{'PASS' if good else 'FAIL'}] {label}: {got}")

    check("|GS| = |GS_MINUS| = 40 of 144", (len(GS), len(GS_MINUS), len(UNITS_630)), (40, 40, 144))
    check("GS and GS_MINUS share exactly {53, 577} (a +/- pair)", sorted(GS & GS_MINUS), [53, 577])
    check("T210 = -S210 (pre-25 residue list)",
          sorted((-r) % 210 for r in (13, 19, 37, 53, 67, 79, 97, 109, 127, 139, 157, 169, 187, 199)), list(T210))
    check("GS holds 30 of 45 first-kind classes", (len(GS & SG_ADMISSIBLE), len(SG_ADMISSIBLE)), (30, 45))
    check("GS_MINUS holds 30 of 45 second-kind classes",
          (len(GS_MINUS & SECOND_KIND_ADMISSIBLE), len(SECOND_KIND_ADMISSIBLE)), (30, 45))
    check("primes < 100 in GS", [p for p in range(8, 100) if _is_prime(p) and is_gs(p)], [11, 23, 41, 53, 71, 83])
    lanes = []
    for r in range(210):
        x, k = r, 0
        while gcd(x, 210) == 1 and k < 50:
            x, k = (2 * x + 1) % 210, k + 1
        if k == 50:
            lanes.append(r)
    check("chain lanes mod 210", tuple(lanes), CHAIN_LANES_210)
    check("no lane class in GS or GS_MINUS",
          sum(r % 210 in CHAIN_LANES_210 for r in GS | GS_MINUS), 0)
    check("Euler cells all prime, offsets 0,12,30,42",
          all(_is_prime(p) for c in EULER_CELLS for p in c) and all(tuple(x - c[0] for x in c) == EULER_CELL_OFFSETS for c in EULER_CELLS), True)
    check("31-cell all prime", all(map(_is_prime, CELL_31)), True)
    print("\nDEFINITIONS CONSISTENT" if ok else "\nDEFINITIONS INCONSISTENT")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(_selfcheck())
