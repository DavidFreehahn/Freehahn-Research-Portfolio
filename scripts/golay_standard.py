#!/usr/bin/env python3
"""Freehahn Golay standard (Registry 32, Supplement 22).

Builds the systematic generator G = [I_12 | A] and certifies it with four gates.
Standard library only. Exit code 0 means every gate passed.

  A[0][0] = 0, rest of row 0 and column 0 = 1,
  A[i][j] = 1 for i,j >= 1 iff i == j or (j - i) mod 11 is a quadratic residue mod 11.

Gate 1  A A^T = I (mod 2)          -> the code is self-dual
Gate 2  every row of G has weight 0 mod 4  -> with Gate 1, every word has weight 0 mod 4
Gate 3  number of weight-8 words == 759    -> by Gleason, A8 = 759 - 4*A4, so A4 = 0 and
                                              minimum weight is 8; the [24,12,8] code is
                                              unique (Pless 1968), so this is the Golay code
Gate 4  coordinate map onto the cyclic Golay code (generator x^11+x^10+x^6+x^5+x^4+x^2+1,
        extended by parity) carries all 4096 words onto that code

Why 179 cannot pass: under Gates 1-2, A8 = 759 - 4*A4 and A4 <= 66 for every such code
(Pless-Sloane 1975), so A8 >= 495. A matrix that fails Gate 1 has no constraint; a random
12x12 matrix gives on average sum_k C(12,k)C(12,8-k)/2^12 = 179.44 weight-8 words.
"""
import sys
from itertools import product
from math import comb

QR11 = {1, 3, 4, 5, 9}
A = [[0] + [1] * 11] + [[1] + [1 if (i == j or (j - i) % 11 in QR11) else 0 for j in range(1, 12)]
                        for i in range(1, 12)]
G = [[1 if c == r else 0 for c in range(12)] + A[r] for r in range(12)]

# Coordinate i of the standard code goes to coordinate PERM_TO_CYCLIC[i] of the cyclic code.
PERM_TO_CYCLIC = [0, 1, 2, 3, 4, 5, 14, 18, 23, 16, 13, 9, 21, 7, 22, 10, 15, 19, 17, 11, 12, 20, 8, 6]


def span(rows):
    masks = [sum(b << k for k, b in enumerate(r)) for r in rows]
    words = []
    for m in product((0, 1), repeat=len(masks)):
        w = 0
        for bit, mk in zip(m, masks):
            if bit:
                w ^= mk
        words.append(w)
    return words


def main():
    ok = True
    gram = [[sum(A[i][k] * A[j][k] for k in range(12)) % 2 for j in range(12)] for i in range(12)]
    g1 = all(gram[i][j] == (1 if i == j else 0) for i in range(12) for j in range(12))
    print("Gate 1  A A^T = I (mod 2), self-dual:", g1)
    g2 = all(sum(r) % 4 == 0 for r in G)
    print("Gate 2  generator rows have weight 0 mod 4:", g2, sorted({sum(r) for r in G}))
    words = span(G)
    enum = {}
    for w in words:
        k = bin(w).count("1")
        enum[k] = enum.get(k, 0) + 1
    print("        weight enumerator:", dict(sorted(enum.items())))
    g3 = enum.get(8, 0) == 759 and enum.get(4, 0) == 0 and len(set(words)) == 4096
    print("Gate 3  759 octads, no weight-4 word, 4096 distinct words:", g3)
    gpoly = [1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1]
    cyc_rows = []
    for s in range(12):
        r = [0] * 23
        for i, c in enumerate(gpoly):
            r[i + s] ^= c
        cyc_rows.append(r + [sum(r) % 2])
    cyc = set(span(cyc_rows))
    mapped = set()
    for w in words:
        v = 0
        for i in range(24):
            if (w >> i) & 1:
                v |= 1 << PERM_TO_CYCLIC[i]
        mapped.add(v)
    g4 = mapped == cyc
    print("Gate 4  explicit map onto the cyclic Golay code:", g4)
    ok = g1 and g2 and g3 and g4
    if not g1:
        print("Gate 1 failed: weight-8 count is unconstrained (random-matrix mean",
              round(sum(comb(12, k) * comb(12, 8 - k) for k in range(1, 9)) / 4096, 2), ").")
    print("CERTIFIED GOLAY STANDARD" if ok else "NOT CERTIFIED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
