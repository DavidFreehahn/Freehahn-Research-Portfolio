#!/usr/bin/env python3
"""twist_codes.py -- the twists of Supplements 38 and 39 are complex conjugation (Master 12, Supplement 40).

Theorem 40.1 (proved in the text). Let alpha = (-1 + sqrt-7)/2 and w = 1 + 2 alpha = sqrt-7. A Hermitian Z[alpha]-lattice
whose trace form is even unimodular, with an isometric involution c that is antilinear (c alpha = alpha-bar c), is
      Lambda(E, C) = E (x) Z[alpha] + w^{-1} E_C,
where E is the fixed lattice of c with half the form (a unimodular lattice), C is a self-dual code over F_7 = Z[alpha]/(w)
in E/7E, E_C its preimage, and c is complex conjugation. For a Leech lattice, E = D12+ (no vectors of norm 1).

40.2  Lambda' (Theorem 29.4) with sigma' (39.4) is Lambda(D12+, C1), C1 = [I | B1], B1 the bordered circulant with
      corner 0, border 2 and circulant row (-1, 1, -2, 3, -1). So sigma' is complex conjugation.
40.3  Wilson's Lambda_O with sigma (38.3) is Lambda(D12-, C8), C8 = [I | N8], N8 the negacirculant with first row
      (3, -1, -3, -3, -2, 3). So sigma is complex conjugation too.
40.4  C9 = [I | 2 S6] (S6 the Paley conference matrix of order 6) gives Nebe's structure no. 9. The three codes are
      self-dual [12, 6, 6] codes with one weight distribution, pairwise inequivalent; C1 is invariant under the binary
      icosahedral group acting on the 12 vertices of an icosahedron.

Exact arithmetic, standard library only, under a minute. Exit 0 iff every check passes.
"""
import itertools
import math
import sys
from fractions import Fraction as F

ok = True


def check(label, got, want=True):
    global ok
    good = got == want
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] {label}: {got}")


# ---------------- data (all integer) ----------------
# Wilson's Lambda_O and Lambda' (rows: octonion coordinates times 8), as in co1_maximal.py and lab_observations.py
B_O = [[-4,4,-4,-4,-4,-12,-4,4,-4,4,-4,-4,-4,-12,-4,4,0,0,0,0,0,0,0,0],[0,-8,8,0,0,8,0,-8,0,0,0,0,-8,8,0,0,0,0,0,0,8,-8,0,0],[12,-4,-4,-4,4,4,4,-4,4,-4,4,4,4,4,4,4,0,0,0,0,0,8,0,-8],[0,8,0,0,-8,0,-8,8,0,0,0,0,0,-8,0,8,0,0,0,0,0,8,0,-8],[-12,-4,4,4,-4,4,-4,4,4,4,-4,-4,-4,-4,-4,4,0,0,-8,0,8,0,0,0],[8,8,-8,-8,8,-8,8,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[-12,-4,4,4,4,-4,4,-4,-4,4,-4,-4,-4,-12,-4,4,0,0,0,0,0,0,0,0],[8,0,0,8,0,8,0,-8,8,0,0,0,8,0,0,0,0,0,-8,0,0,8,0,0],[-8,-8,8,8,8,8,-8,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[4,-4,4,4,-4,-12,-4,4,4,4,-4,-4,-4,-4,-4,4,0,0,-8,0,8,0,0,0],[0,0,0,0,-8,-8,8,8,-8,0,0,0,0,-8,0,0,0,0,8,0,-8,0,0,0],[-4,4,-4,12,-4,4,-4,4,4,-4,4,4,4,12,4,-4,0,0,0,0,0,0,0,0],[4,4,-4,-4,4,-4,-4,-4,-8,0,0,0,8,-8,0,-8,-4,-4,4,4,-4,4,4,4],[-4,-4,4,4,4,12,-4,-4,-4,-4,-4,4,4,4,4,4,0,0,0,0,8,0,0,-8],[0,0,-8,0,0,-8,8,8,0,0,0,0,0,0,0,0,0,0,-8,0,0,8,8,-8],[0,-8,0,0,8,8,0,-8,4,4,4,4,-4,4,4,4,-4,4,4,4,4,4,-4,-4],[0,0,8,8,0,8,0,8,0,8,0,0,0,0,0,-8,0,0,-8,0,8,0,0,0],[0,8,0,0,0,-8,-8,8,0,0,0,0,-8,0,0,8,0,-8,8,0,0,0,0,0],[-4,4,-4,4,4,4,4,-4,8,0,0,0,8,8,0,-8,4,-4,4,-4,-4,-4,-4,4],[-4,12,-4,4,-4,4,-4,4,-4,-4,-4,-4,4,-4,-4,-4,0,0,-8,0,0,8,0,0],[-4,4,-4,-4,-4,-4,-12,4,0,0,0,0,0,-8,8,0,-4,-4,4,4,-4,4,4,4],[4,-4,-4,4,12,-4,4,-4,0,0,8,0,8,0,0,0,4,4,4,-4,-4,4,4,-4],[0,0,-8,-8,0,-8,8,0,-4,-4,-4,4,4,-4,4,-4,4,-4,4,4,-4,4,4,-4],[-4,12,-4,-4,-4,-4,-4,4,4,4,-4,4,4,-4,-4,4,0,0,-8,-8,0,0,0,0]]
B_P = [[0,0,0,0,0,0,0,0,0,-8,0,0,-8,8,8,0,0,8,0,0,-8,8,-8,0],[0,0,0,0,0,0,0,0,-8,-8,-8,-8,-8,8,8,8,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,4,4,4,12,4,-4,-4,4,-4,-4,-4,4,-4,-12,4,-4],[0,-2,0,6,-4,0,-2,2,5,-1,1,3,-1,9,5,-7,5,1,1,-3,3,9,-9,7],[0,0,0,0,0,0,0,0,0,8,0,0,8,-8,-8,0,-8,0,-8,8,0,0,0,-8],[-1,3,7,3,-3,3,1,-3,0,6,-8,2,0,-4,-2,6,1,-5,-7,7,3,-7,5,-7],[1,-5,1,3,-1,-3,-3,-3,1,5,-3,-3,3,-7,-5,-1,-8,2,4,2,12,4,6,-6],[-1,5,7,5,1,3,3,3,7,3,3,3,5,-1,-3,-7,0,-10,4,-2,-4,-4,-6,6],[0,2,0,-6,4,8,2,6,7,-3,11,1,-3,3,-1,-5,-1,-5,3,-1,-7,3,-3,5],[0,-2,0,-2,-4,0,-2,-6,13,-1,1,3,-1,1,-3,1,-3,9,-7,5,3,9,-1,-1],[0,0,0,0,0,8,0,8,-4,-4,-4,-4,4,4,4,-4,4,-4,4,4,4,4,-12,4],[1,-3,1,5,3,-3,-1,3,-4,-10,-4,2,4,0,6,-2,-5,1,3,-3,1,11,-9,3],[1,3,1,-5,-1,5,5,-3,1,-11,5,5,-5,1,3,7,8,2,-4,2,-4,4,-2,-6],[-1,1,-1,-7,1,3,-1,-1,5,5,1,-3,-1,-3,3,-9,6,4,-6,4,-10,2,-4,-8],[-1,3,-1,-5,-3,3,1,-3,-4,-6,-4,6,-4,0,10,-6,5,7,-3,3,-9,-3,1,-3],[-1,1,-1,1,1,-5,-1,-1,-3,-11,-7,-3,-1,5,3,-1,-10,-4,2,4,6,2,-4,-8],[-1,7,7,-1,5,3,5,1,10,4,2,0,-2,6,0,-8,3,5,3,1,1,3,-5,7],[-3,5,-3,-3,-1,1,-1,3,2,0,2,4,6,-2,-4,4,-3,-13,5,-1,7,-3,-3,9],[1,1,-7,1,-5,-3,3,-1,2,8,2,4,6,-2,-4,-4,1,-1,1,11,11,1,1,-3],[0,0,0,8,0,0,8,0,4,4,-4,4,4,4,-4,-4,4,-4,-4,4,-4,-4,-12,-4],[2,-6,10,2,-2,-6,-2,-2,-4,0,-4,0,-4,-4,0,8,2,-2,2,-2,-2,-6,10,-6],[-3,-7,-3,1,-1,-7,-5,7,4,6,4,2,4,-8,-2,-2,-1,-3,7,1,-3,-9,3,-1],[1,3,1,3,-1,5,5,5,1,5,-3,-3,11,-7,-5,-9,0,2,4,-6,4,-4,-2,2],[-1,-1,-1,7,-3,-5,-3,1,-10,-8,-2,4,-6,2,4,4,-1,1,-9,5,5,-1,-1,-5]]
# sigma' on Lambda' in its basis coordinates (row convention), as certified in co1_maximal.py (39.4)
SIG_P = [[0,-2,0,-1,-1,2,-2,0,-1,0,0,1,0,-1,-1,1,0,-2,0,-1,-2,1,-1,-1],[-1,-2,-1,1,1,2,-2,-1,-1,-1,0,0,1,-2,0,2,0,-2,-1,-1,-2,2,-1,-2],[-1,4,0,3,4,-3,3,1,0,-1,-1,-1,2,0,2,-1,1,2,-1,1,1,0,0,0],[0,-2,-1,-1,-1,2,0,0,0,0,0,0,0,-1,0,0,0,-1,-1,0,-2,1,-1,0],[2,-2,0,-2,-2,0,-1,-1,1,1,1,0,-2,1,-1,0,-1,1,1,1,2,-2,1,1],[0,-1,-1,2,2,0,0,-2,1,-1,0,-1,0,-1,1,1,0,1,-1,1,1,0,0,-1],[3,-5,-1,-2,-3,3,-3,-3,1,0,1,0,-2,0,-2,1,-1,0,1,0,1,-1,1,0],[0,2,1,1,1,-2,2,2,0,0,0,-1,0,1,1,-1,0,1,0,0,1,-1,0,1],[-1,3,1,1,1,-2,2,2,-1,0,-1,0,1,1,1,-1,1,1,0,0,0,0,0,1],[0,-1,0,0,0,0,0,-2,0,0,0,0,0,0,0,0,1,1,-1,1,0,0,0,0],[-1,-2,-2,0,1,1,-1,0,0,0,0,-1,0,-2,1,1,0,-1,-1,0,-1,1,-1,0],[0,-1,-1,-1,0,1,-1,0,0,0,0,0,0,-1,0,0,0,-1,0,0,-1,1,-1,0],[-2,5,1,3,4,-3,3,0,0,-1,-2,0,2,0,2,-1,2,2,-1,1,0,1,0,0],[1,-1,1,-3,-4,1,-2,0,1,2,0,2,-3,2,-2,0,-1,0,2,0,1,-2,1,1],[-3,3,0,1,2,-1,0,1,0,0,-1,1,1,-1,1,0,1,-1,0,0,-1,1,-1,-1],[1,-3,-1,0,0,3,-3,-2,0,-1,0,0,0,-1,-1,2,0,-1,0,-1,-1,1,0,-1],[2,-4,0,-2,-3,2,-2,0,0,1,1,0,-2,0,-1,1,-1,-1,1,-1,0,-1,0,0],[-3,5,0,4,5,-4,4,1,0,-1,-1,-2,3,0,3,-1,2,2,-2,1,1,1,0,1],[1,-2,-1,-1,-1,1,0,-2,2,0,0,0,-1,0,0,0,0,1,0,1,1,-1,1,1],[1,-1,0,0,0,1,0,0,1,0,0,0,-1,0,0,0,-1,0,0,0,0,-1,0,0],[1,0,0,1,1,0,0,-1,0,-1,0,0,0,0,0,0,0,1,0,0,1,0,0,-1],[0,1,0,0,0,-1,1,1,0,0,0,0,0,1,0,-1,0,1,0,0,1,-1,0,1],[0,1,1,-1,-1,-2,1,2,0,1,1,-1,-1,1,0,-1,-1,0,1,0,1,-2,0,1],[0,-2,-2,0,1,2,-1,-1,0,-1,0,0,1,-2,0,1,0,-1,-1,0,-2,2,-1,-1]]
# the frames: 12 orthogonal vectors 2e_i (norm 8) of the fixed lattice of the twist, in basis coordinates, in code order
FRAME_P = [[2,-3,1,-1,-2,2,-2,1,-2,0,1,-1,0,-1,-2,2,-1,-3,0,-2,-3,0,0,-1],[8,-9,1,-7,-8,4,-6,-1,0,2,3,1,-6,3,-6,2,-3,-1,4,-2,3,-4,2,1],[2,-5,-1,-3,-4,4,-4,-1,0,0,1,1,-2,-1,-2,2,-1,-3,2,-2,-1,0,0,-1],[0,3,1,3,4,-2,2,1,0,-2,-1,-1,2,-1,2,0,1,1,0,0,1,0,0,-1],[0,-1,-1,3,2,2,0,-3,0,-2,-1,-1,2,-1,0,2,1,1,-2,0,-1,2,0,-1],[0,-1,-1,-1,0,0,0,1,0,0,1,-1,0,-1,0,0,-1,-1,0,0,-1,0,0,1],[-2,3,1,3,4,-4,2,1,-2,0,1,-3,2,-1,2,0,1,1,-2,0,1,0,0,-1],[2,-1,1,-1,-2,0,0,3,-2,0,1,-1,0,1,-2,0,-1,-1,0,-2,-1,0,0,1],[2,-7,-3,1,0,6,-2,-3,0,-2,1,-1,0,-5,0,2,-1,-3,-2,0,-3,2,-2,-3],[-2,1,-1,1,4,-2,0,1,-2,0,1,-1,2,-3,2,0,1,-1,-2,0,-1,2,-2,-1],[2,3,3,-1,-2,-2,2,1,0,0,-1,1,0,3,-2,-2,-1,1,2,0,1,-2,2,1],[2,-3,-1,-1,0,0,0,-1,0,0,1,-1,0,-1,0,0,1,1,0,0,1,0,0,1]]
FRAME_O = [[-2,1,0,0,-2,-1,0,-2,0,2,1,-2,-2,0,0,1,0,0,1,3,2,1,0,1],[0,1,0,2,-2,1,2,0,0,0,-1,0,0,0,2,-1,0,-2,1,-1,2,-1,-2,-1],[-4,-5,-2,2,2,-1,0,-2,-2,0,-3,0,2,0,0,-1,0,0,-1,-3,-2,-1,0,-1],[2,1,0,2,-2,1,2,0,0,0,-1,2,0,0,0,-1,0,-2,1,-1,0,-1,0,-1],[0,1,4,0,0,-1,2,-2,0,0,-1,2,0,-2,-2,-1,2,0,-1,1,0,1,2,1],[-2,-1,0,-2,2,-1,0,0,-2,0,1,0,0,0,0,1,0,2,-1,1,0,1,0,1],[2,-5,0,-4,2,-3,-2,0,-2,-2,-1,-2,-2,2,0,-1,2,2,-1,-1,0,1,0,-1],[2,-3,0,0,0,-1,0,0,0,-2,-3,0,0,0,0,-1,0,0,-1,-1,-2,-1,0,-1],[-2,-5,-4,0,0,-1,-2,0,-2,0,-1,-2,-2,2,0,1,0,0,-1,-1,0,1,0,-1],[0,3,0,0,0,1,0,0,0,0,1,0,0,0,0,1,0,0,1,1,2,1,0,1],[2,-3,-2,-2,0,-1,-2,2,-2,-2,-1,-2,-2,2,0,-1,2,2,-1,-1,0,1,0,-1],[2,-7,0,-2,0,-3,0,0,-2,-4,-5,0,-2,0,0,-3,2,2,-3,-3,-2,-1,0,-3]]
# LLL-reduced bases of Lambda(E, C) in coordinates 14 (a | b), x = a + b alpha; checked against the construction below
RED = {"C1":[[0,-2,2,0,0,0,0,0,10,-8,4,-6,0,-4,4,0,0,0,0,0,6,-2,-6,2],[0,-2,0,2,0,0,0,-6,10,2,-4,-2,0,-4,0,4,0,0,0,2,6,4,-8,-4],[0,-2,0,0,2,0,0,-2,4,2,6,-10,0,-4,0,0,4,0,0,-4,8,4,-2,-6],[0,-2,0,0,0,2,0,-10,8,-4,6,0,0,-4,0,0,0,4,0,-6,2,6,-2,0],[0,0,0,0,0,0,0,-14,14,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,-14,14,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,-14,14,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,-14,0,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,14,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0,0],[1,-1,1,-1,3,1,-1,1,1,-1,-1,-11,2,-2,2,-2,6,2,-2,2,2,-2,-2,6],[1,-1,1,3,1,-1,-1,1,9,-9,-7,-5,2,-2,2,6,2,-2,-2,2,4,-4,0,4],[1,1,-3,1,1,-3,1,-5,-7,7,-7,1,2,2,-6,2,2,-6,2,4,0,0,0,2],[-1,-1,-1,1,1,-3,1,5,-1,9,-7,5,-2,-2,-2,2,2,-6,2,-4,-2,4,0,-4],[1,-1,3,1,1,-1,-1,-7,9,-5,1,-9,2,-2,6,2,2,-2,-2,0,4,4,2,-4],[-1,-5,-1,1,1,1,1,-1,1,1,5,5,-2,4,-2,2,2,2,2,-2,2,2,10,-4],[1,-5,1,-1,1,7,-1,1,-7,-1,-3,-1,2,4,2,-2,2,0,-2,2,0,-2,8,-2],[0,-8,-2,2,2,2,6,0,-6,2,-8,-2,0,-2,-4,4,4,4,-2,0,2,4,-2,-4],[0,6,2,-2,-2,0,8,4,0,-6,0,2,0,-2,4,-4,-4,0,2,-6,0,2,0,4],[2,-2,4,2,6,2,-4,-2,-4,10,-2,4,-3,3,1,-3,5,-3,-1,3,-1,-1,3,1],[2,8,-2,0,0,2,2,0,-4,-8,2,2,4,2,-4,0,0,4,4,0,-8,-2,4,4],[-1,1,1,-1,1,1,-1,-1,7,-7,3,9,-2,2,2,-2,2,2,-2,-2,0,0,-8,4],[-1,-7,5,-1,1,-1,1,1,-1,7,1,3,-2,0,-4,-2,2,-2,2,2,-2,0,2,-8],[-2,4,-2,-6,0,-2,2,2,-2,0,-6,0,-4,8,-4,2,0,-4,4,4,-4,0,2,0],[-1,1,-1,3,-7,1,1,1,9,-5,5,1,-2,2,-2,6,0,2,2,2,4,4,-4,2]],"C8":[[0,-2,0,0,0,2,-6,0,-6,-4,0,-4,0,-4,0,0,0,4,2,0,2,6,0,6],[0,0,0,0,0,0,14,0,0,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,14,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,-14,0,0,-14,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,14,0,14,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,14,0,0,0,14,0,0,0,0,0,0,0,0,0,0,0,0],[1,1,1,-1,1,3,-9,9,-1,-7,1,-5,2,2,2,-2,2,6,-4,4,-2,0,2,4],[0,-2,0,-2,2,0,6,10,-2,8,0,8,0,-4,0,-4,4,0,-2,6,-4,2,0,2],[-1,-1,1,1,-1,-5,-3,-7,1,1,-1,-7,-2,-2,2,2,-2,4,8,0,2,2,-2,0],[-1,-1,-1,-1,1,-5,7,1,-9,5,-1,3,-2,-2,-2,-2,2,4,0,2,-4,-4,-2,6],[-1,-3,1,1,-1,1,9,-9,-7,5,1,1,-2,-6,2,2,-2,2,4,-4,0,-4,2,2],[-2,0,-2,-2,2,-8,-4,0,0,-6,0,-6,-4,0,-4,-4,4,-2,6,0,0,2,0,2],[-1,-1,-1,1,-1,1,-1,3,-15,1,1,3,-2,-2,-2,2,-2,2,-2,6,-2,2,2,6],[0,-2,0,-2,0,0,0,-10,-6,0,-6,10,0,-4,0,-4,0,0,0,-6,2,0,2,6],[0,0,0,-2,0,-2,6,4,0,-10,8,0,0,0,0,-4,0,-4,-2,-6,0,-6,2,0],[-1,-3,-1,1,3,-7,9,-1,-1,7,1,7,-2,-6,-2,2,6,0,4,-2,-2,0,2,0],[2,-2,0,0,2,-2,2,-8,8,4,0,2,4,-4,0,0,4,-4,4,-2,2,8,0,4],[-1,-1,-1,-1,-1,1,-7,-1,-9,9,3,-5,-2,-2,-2,-2,-2,2,0,-2,-4,4,6,4],[1,9,3,-1,-1,1,-9,1,1,-3,-1,-3,2,4,6,-2,-2,2,-4,2,2,-6,-2,-6],[0,0,-10,2,0,0,0,6,-8,2,0,-4,0,0,-6,4,0,0,0,-2,-2,4,0,6],[-2,6,-4,-4,-4,2,2,4,-2,10,-2,2,3,5,-1,-1,-1,-3,-3,1,3,-1,3,-3],[3,1,5,5,-5,3,5,3,-11,5,3,5,-1,-5,3,3,-3,-1,3,-1,-1,3,-1,3],[2,4,4,-2,4,-4,4,-6,-10,-6,-2,4,-3,1,1,3,1,-1,1,-5,1,-5,3,1],[-4,-4,-2,-4,-2,2,-6,4,10,-4,4,-6,-1,-1,3,-1,3,-3,-5,1,-1,-1,1,-5]],"C9":[[-1,1,-1,-1,-1,-1,1,-9,-5,1,1,-5,-2,2,-2,-2,-2,-2,2,-4,4,2,2,-10],[0,-2,0,0,2,0,0,10,6,-6,-10,0,0,-4,0,0,4,0,0,6,-2,2,-6,0],[0,0,0,0,-2,2,0,-6,0,6,4,-4,0,0,0,0,-4,4,0,2,0,-2,8,-8],[0,0,2,0,0,-2,0,0,4,-6,-8,10,0,0,4,0,0,-4,0,0,-6,2,-2,6],[0,-2,2,0,0,0,0,4,-4,-6,0,6,0,-4,4,0,0,0,0,8,-8,2,0,-2],[1,1,1,-1,-1,3,-1,-7,5,1,9,9,2,2,2,-2,-2,6,-2,0,-4,2,4,4],[-1,-1,-1,1,1,-3,1,-7,-5,-1,5,-9,-2,-2,-2,2,2,-6,2,0,4,-2,-4,-4],[1,-1,-1,1,1,3,-1,-5,1,5,7,9,2,-2,-2,2,2,6,-2,4,2,-4,0,4],[1,1,-1,1,-1,3,-1,-1,9,-3,3,9,2,2,-2,2,-2,6,-2,-2,4,-6,6,4],[-1,1,-1,1,-1,-3,1,-3,3,5,1,5,-2,2,-2,2,-2,-6,2,-6,6,-4,2,-4],[0,2,0,-2,2,-2,0,-4,0,4,2,-2,0,4,0,-4,4,-4,0,-8,0,8,4,-4],[1,-3,1,-1,-1,1,1,3,15,-1,-1,1,2,-6,2,-2,-2,2,2,6,2,-2,-2,2],[0,0,0,-2,0,2,0,-6,6,-4,0,4,0,0,0,-4,0,4,0,2,-2,-8,0,8],[-1,1,1,-1,3,-1,-1,1,-13,-1,-3,-1,-2,2,2,-2,6,-2,-2,2,2,-2,-6,-2],[1,-7,7,3,-1,1,-1,7,1,5,3,1,2,0,0,6,-2,2,-2,0,2,-4,6,2],[-2,0,-6,0,0,-2,-2,8,0,2,-10,8,-4,0,2,0,0,-4,-4,2,0,4,-6,2],[-1,-3,5,-3,-5,-3,3,11,-5,3,3,-1,5,1,3,1,-3,1,-1,1,-3,-1,-1,5],[1,-7,1,-1,-1,1,7,3,7,-7,-7,7,2,0,2,-2,-2,2,0,6,0,0,0,0],[-1,-1,1,-1,3,1,-1,5,7,-1,-9,9,-2,-2,2,-2,6,2,-2,-4,0,-2,-4,4],[-1,5,-1,1,1,-3,-1,7,7,1,-7,3,-2,-4,-2,2,2,-6,-2,0,0,2,0,6],[-2,4,-2,-2,-6,-2,-2,4,2,4,-2,0,3,1,3,3,-5,3,3,1,-3,1,3,7],[2,2,-4,-4,2,6,4,-2,-2,-2,-2,0,-3,-3,-1,-1,-3,5,1,3,3,3,3,-7],[1,-3,3,3,-3,5,3,-3,5,5,-3,-1,-5,1,-1,-1,1,3,-1,1,3,3,1,-9],[0,-2,6,2,0,-6,0,10,-2,0,-2,-6,0,-4,-2,4,0,2,0,6,-4,0,-4,2]]}
# generators of symmetry groups of the codes: (permutation, signs), x_i e_i -> s_i x_i e_p(i)
AUT = {"C1":{"order":120,"gens":[[[4,9,5,0,3,8,11,1,2,7,6,10],[1,1,-1,-1,1,-1,-1,1,-1,-1,1,1]],[[0,5,1,2,3,4,6,11,7,8,9,10],[1,1,1,1,1,1,1,1,1,1,1,1]]]},"C8":{"order":144,"gens":[[[2,10,4,6,0,8,11,5,7,1,9,3],[-1,1,-1,-1,1,-1,1,1,-1,-1,-1,-1]],[[8,3,6,1,10,5,9,4,7,2,11,0],[-1,-1,-1,-1,1,1,1,-1,1,-1,-1,-1]]]},"C9":{"order":480,"gens":[[[9,8,10,11,6,7,3,2,4,5,0,1],[-1,1,1,-1,1,-1,-1,1,1,-1,1,-1]],[[5,0,3,4,1,2,11,6,9,10,7,8],[-1,1,-1,1,1,-1,1,-1,1,-1,-1,1]]]}}


# ================= the three codes over F_7 =================
def circ(row, neg=False):
    out, r = [], list(row)
    for _ in range(len(row)):
        out.append(r[:])
        r = [(-r[-1] if neg else r[-1])] + r[:-1]
    return out


chi5 = lambda a: 0 if a % 5 == 0 else (1 if a % 5 in (1, 4) else -1)
B1 = [[0] + [2] * 5] + [[2] + r for r in circ([-1, 1, -2, 3, -1])]            # bordered circulant
N8 = circ([3, -1, -3, -3, -2, 3], neg=True)                                     # negacirculant
S9 = [[0] + [2] * 5] + [[2] + [2 * chi5(j - i) for j in range(5)] for i in range(5)]   # 2 x Paley conference matrix
gen = lambda M: [[int(i == j) for j in range(6)] + [x % 7 for x in M[i]] for i in range(6)]
CODES = {'C1': (gen(B1), +1), 'C8': (gen(N8), -1), 'C9': (gen(S9), +1)}     # (generator, glue sign of D12)

print("40.4 the three codes")


def words(G):
    """all 7^6 codewords"""
    out = [[0] * 12]
    for r in G:
        out = [[(w[i] + a * r[i]) % 7 for i in range(12)] for w in out for a in range(7)]
    return out


inv = {}
for name, (G, _) in CODES.items():
    W = words(G)
    wd = {}
    for w in W:
        k = sum(1 for x in w if x)
        wd[k] = wd.get(k, 0) + 1
    supp = {tuple(i for i in range(12) if w[i]) for w in W if sum(1 for x in w if x) == 6}
    pc = {}
    for b in supp:
        for p in itertools.combinations(b, 2):
            pc[p] = pc.get(p, 0) + 1
    hist = {}
    for v in pc.values():
        hist[v] = hist.get(v, 0) + 1
    selfdual = all(sum(a * b for a, b in zip(r, s)) % 7 == 0 for r in G for s in G)
    inv[name] = (selfdual, sorted(wd.items()), len(supp), sorted(hist.items()))
    if name == 'C1':
        PAIRS20 = sorted(p for p, v in pc.items() if v == 20)
check("40.4 all three are self-dual [12,6] codes with the same weight distribution, minimum distance 6",
      (all(v[0] for v in inv.values()), len({str(v[1]) for v in inv.values()}), inv['C1'][1][:3]),
      (True, 1, [(0, 1), (6, 432), (7, 2160)]))
check("40.4 weight-6 supports: 72 blocks each; pair counts (a monomial invariant) differ, so the codes are pairwise inequivalent",
      [inv[k][3] for k in ('C1', 'C8', 'C9')], [[(16, 60), (20, 6)], [(16, 54), (18, 12)], [(14, 30), (18, 30), (20, 6)]])
check("40.4 C1: the six pairs covered 20 times (coordinates 0-5 = A_inf, A_0..A_4; 6-11 = B_inf, B_0..B_4) are "
      "A_inf B_inf and A_i B_(i+1): the antipodal pairs of the icosahedron", PAIRS20, [(0, 6), (1, 8), (2, 9), (3, 10), (4, 11), (5, 7)])


def compose(a, b):
    (p, s), (q, t) = a, b
    return (tuple(q[p[i]] for i in range(12)), tuple(s[i] * t[p[i]] for i in range(12)))


def act(x, a):
    p, s = a
    y = [0] * 12
    for i in range(12):
        y[p[i]] = (s[i] * x[i]) % 7
    return y


def rank7(rows):
    M = [[x % 7 for x in r] for r in rows]
    rk = 0
    for c in range(12):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = pow(M[rk][c], 5, 7)
        M[rk] = [x * iv % 7 for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]
                M[i] = [(a - f * b) % 7 for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk


for name, (G, _) in CODES.items():
    gs = [(tuple(p), tuple(e)) for p, e in AUT[name]['gens']]
    idn = (tuple(range(12)), (1,) * 12)
    grp, fr = {idn}, [idn]
    while fr:
        nf = []
        for x in fr:
            for g in gs:
                y = compose(x, g)
                if y not in grp:
                    grp.add(y)
                    nf.append(y)
        fr = nf
    keep = all(rank7(G + [act(r, g) for r in G]) == 6 for g in gs)
    even = all(math.prod(e) == 1 for _, e in grp)
    invols = [(p, e) for p, e in grp if compose((p, e), (p, e)) == idn and (p, e) != idn]
    invol = len(invols) if name != 'C1' else (len(invols), invols == [(tuple(range(12)), (-1,) * 12)])
    perms = {p for p, _ in grp}
    orb = {p[0] for p in perms}
    stab = sum(1 for p in perms if p[0] == 0)
    info = (len(grp), keep, even, invol, len(perms), len(orb), stab)
    want = {'C1': (120, True, True, (1, True), 60, 12, 5), 'C8': (144, True, True, None, 72, None, None), 'C9': (480, True, True, None, 240, None, None)}[name]
    if name == 'C1':
        check("40.4 C1 is invariant under a group of signed permutations (even sign changes) of order 120 whose only involution is -1; "
              "its permutation image has order 60 and acts transitively with point stabilizer of order 5", info, want)
    else:
        check(f"40.4 {name} is invariant under a group of even signed permutations of order {want[0]} (permutation image {want[4]})",
              info[:3] + (info[4],), want[:3] + (want[4],))

# ================= the lattices Lambda(E, C) =================
print("\n40.2-40.3 Lambda(E, C) = E (x) Z[alpha] + w^{-1} E_C,  w = 1 + 2 alpha = sqrt(-7);  coordinates x = a + b alpha in Q^12 + Q^12 (times 14)")


def hnf(rows):
    A = [list(r) for r in rows if any(r)]
    n = len(A[0])
    out, r0 = [], 0
    for c in range(n):
        idx = [i for i in range(r0, len(A)) if A[i][c]]
        if not idx:
            continue
        while True:
            idx = [i for i in range(r0, len(A)) if A[i][c]]
            if len(idx) == 1:
                break
            m = min(idx, key=lambda i: abs(A[i][c]))
            for i in idx:
                if i != m:
                    q = A[i][c] // A[m][c]
                    A[i] = [a - q * b for a, b in zip(A[i], A[m])]
        i = idx[0]
        A[r0], A[i] = A[i], A[r0]
        if A[r0][c] < 0:
            A[r0] = [-a for a in A[r0]]
        for k in range(r0):
            q = A[k][c] // A[r0][c]
            A[k] = [a - q * b for a, b in zip(A[k], A[r0])]
        r0 += 1
    return [r for r in A[:r0]]


def d12(sign):
    B = []
    for i in range(11):
        r = [0] * 12
        r[i], r[i + 1] = 1, -1
        B.append(r)
    r = [0] * 12
    r[10] = r[11] = 1
    B.append(r)
    B.append([F(1, 2)] * 11 + [F(sign, 2)])
    return B


def model_gens(G, sign):
    gens = []
    for e in d12(sign):
        gens.append([F(x) * 14 for x in e] + [0] * 12)
        gens.append([0] * 12 + [F(x) * 14 for x in e])
    for c in G:
        u = list(c)
        if sum(u) % 2:
            u[0] += 7                                   # an even-sum lift: u lies in D12, u = c mod 7
        gens.append([-2 * x for x in u] + [-4 * x for x in u])    # 14 w^{-1} u = -2(1 + 2 alpha) u
    assert all(F(x).denominator == 1 for g in gens for x in g), "a model generator is not integral"
    return [[int(x) for x in g] for g in gens]


Q = [[0] * 24 for _ in range(24)]
for i in range(12):
    Q[i][i], Q[12 + i][12 + i], Q[i][12 + i], Q[12 + i][i] = 2, 4, -1, -1   # b(x, y) = Tr h(x, y) per coordinate
ALPHA = [[0] * 24 for _ in range(24)]
CONJ = [[0] * 24 for _ in range(24)]
for i in range(12):
    ALPHA[12 + i][i], ALPHA[i][12 + i], ALPHA[12 + i][12 + i] = -2, 1, -1     # (a, b) -> (-2b, a - b)
    CONJ[i][i], CONJ[12 + i][i], CONJ[12 + i][12 + i] = 1, -1, -1            # (a, b) -> (a - b, -b)
T_ = lambda M: [list(r) for r in zip(*M)]
dot = lambda a, b: sum(x * y for x, y in zip(a, b))


def mm(X, Y):
    Yt = T_(Y)
    return [[dot(r, c) for c in Yt] for r in X]


def finv(M):
    m = len(M)
    A = [[F(x) for x in M[i]] + [F(int(i == j)) for j in range(m)] for i in range(m)]
    for c in range(m):
        p = next(r for r in range(c, m) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        pv = A[c][c]
        A[c] = [x / pv for x in A[c]]
        for r in range(m):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [a - f * b for a, b in zip(A[r], A[c])]
    return [row[m:] for row in A]


def det_int(M):
    A = [list(r) for r in M]
    n, sgn, prev = len(A), 1, 1
    for k in range(n - 1):
        if A[k][k] == 0:
            p = next((i for i in range(k + 1, n) if A[i][k]), None)
            if p is None:
                return 0
            A[k], A[p] = A[p], A[k]
            sgn = -sgn
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sgn * A[-1][-1]


def short_vectors(G, bound):
    n = len(G)
    Qf = [[float(x) for x in r] for r in G]
    for i in range(n):
        for j in range(i + 1, n):
            Qf[j][i] = Qf[i][j]
            Qf[i][j] = Qf[i][j] / Qf[i][i]
        for k in range(i + 1, n):
            for l in range(k, n):
                Qf[k][l] -= Qf[k][i] * Qf[i][l]
    out, x, eps = [], [0] * n, 1e-6

    def rec(i, rem):
        c = -sum(Qf[i][j] * x[j] for j in range(i + 1, n))
        r = math.sqrt(max(rem, 0.0) / Qf[i][i])
        for xi in range(math.ceil(c - r - eps), math.floor(c + r + eps) + 1):
            x[i] = xi
            t = rem - Qf[i][i] * (xi - c) ** 2
            if t < -eps:
                continue
            if i == 0:
                if any(x):
                    out.append(x[:])
            else:
                rec(i - 1, t)
        x[i] = 0

    rec(n - 1, bound + eps)
    keep = []
    for v in out:
        nv = sum(v[a] * G[a][b] * v[b] for a in range(n) if v[a] for b in range(n) if v[b])
        if nv <= bound:
            keep.append((nv, v))
    return keep


def null2(rows):
    R_, piv = [], []
    for v in rows:
        for r, p in zip(R_, piv):
            if (v >> p) & 1:
                v ^= r
        if not v:
            continue
        p = v.bit_length() - 1
        for i in range(len(R_)):
            if (R_[i] >> p) & 1:
                R_[i] ^= v
        R_.append(v)
        piv.append(p)
    out = []
    for f in range(24):
        if f in piv:
            continue
        v = 1 << f
        for r, p in zip(R_, piv):
            if (r >> f) & 1:
                v |= 1 << p
        out.append(v)
    return out


def norm6(M, HALF):
    """norm-6 vectors of the Barnes product for the structure M (Lemma 28.1, as in lab_certify.py)"""
    rows = [sum(1 << j for j in range(24) if M[i][j] % 2) for i in range(24)]
    rowsb = [sum(1 << j for j in range(24) if (-(i == j) - M[i][j]) % 2) for i in range(24)]
    fu, fv = null2(rows), null2(rowsb)
    groups = {}
    for x in HALF:
        m = sum(1 << j for j in range(24) if x[j] % 2)
        u = sum((bin(m & f).count('1') & 1) << k for k, f in enumerate(fu))
        v = sum((bin(m & f).count('1') & 1) << k for k, f in enumerate(fv))
        groups.setdefault(u, []).append(v)
    total = 0
    for u in range(1, 1 << len(fu)):
        vs = groups.get(u, [])
        cnt = {}
        for v in vs:
            cnt[v] = cnt.get(v, 0) + 1
        total += 8 * sum(cnt.get(a ^ b, 0) for a in vs for b in vs)
    return total


NEBE = {0: 'no. 1 (extremal, SL2(25))', 1008000: 'no. 8 (PSL2(7) x 2.A7)', 2419200: 'no. 9 (2.J2.2)'}
MODEL = {}
for name, (G, sign) in CODES.items():
    Bm = RED[name]
    same = hnf(model_gens(G, sign)) == hnf(Bm)
    Gm = mm(mm(Bm, Q), T_(Bm))
    assert all(x % 196 == 0 for r in Gm for x in r)
    Gm = [[x // 196 for x in r] for r in Gm]
    Bi = finv(Bm)
    A = mm(mm(Bm, ALPHA), Bi)
    Cj = mm(mm(Bm, CONJ), Bi)
    integral = all(x.denominator == 1 for r in A + Cj for x in r)
    A = [[int(x) for x in r] for r in A]
    Cj = [[int(x) for x in r] for r in Cj]
    I24 = [[int(i == j) for j in range(24)] for i in range(24)]
    galois = mm(mm(Cj, A), Cj) == [[-(i == j) - A[i][j] for j in range(24)] for i in range(24)] and mm(Cj, Cj) == I24
    print(f"  {name} on D12 with glue (1,...,1,{sign:+d})/2:")
    check(f"40.{'2' if name == 'C1' else '3' if name == 'C8' else '4'} {name}: the embedded basis spans Lambda(E, C); Gram even, det 1; "
          "alpha and conjugation preserve it, conj alpha conj = alpha-bar",
          (same, all(Gm[i][i] % 2 == 0 for i in range(24)), det_int(Gm), integral, galois), (True, True, 1, True, True))
    sv = short_vectors(Gm, 4)
    cnt = {}
    for nv, _ in sv:
        cnt[nv] = cnt.get(nv, 0) + 1
    HALF = [v for nv, v in sv if nv == 4 and next(c for c in v if c) > 0]
    n6 = norm6(A, HALF)
    check(f"   {name}: no roots, 196560 minimal vectors (a Leech lattice); norm-6 count of the Barnes product {n6} -> Nebe {NEBE.get(n6)}",
          (cnt.get(2, 0), cnt.get(4, 0), n6), (0, 196560, {'C1': 0, 'C8': 1008000, 'C9': 2419200}[name]))
    MODEL[name] = (Bm, A, Cj)

# ================= the isometries from the octonionic lattices =================
print("\n40.2-40.3 the octonionic lattices with their twists")
Tm = {}
for i in range(8):
    Tm[(0, i)] = (1, i)
    Tm[(i, 0)] = (1, i)
for i in range(1, 8):
    Tm[(i, i)] = (-1, 0)
for t in range(7):
    a, b, c = [1 + (t + k) % 7 for k in (0, 1, 3)]
    for x, y, z in [(a, b, c), (b, c, a), (c, a, b)]:
        Tm[(x, y)] = (1, z)
        Tm[(y, x)] = (-1, z)


def om(u, v):
    r = [F(0)] * 8
    for i in range(8):
        if u[i]:
            for j in range(8):
                if v[j]:
                    sg, k = Tm[(i, j)]
                    r[k] += sg * u[i] * v[j]
    return r


h_ = F(1, 2)
s_ = [-h_] + [h_] * 7
e_ = lambda k: [F(int(i == k)) for i in range(8)]
Rs8 = [om(e_(k), s_) for k in range(8)]
tau = [[F(3, 4)] + [F(1, 4)] * 7]
for t in range(7):
    row = [F(1, 4)] + [F(-1, 4)] * 7
    row[1 + (-t) % 7] = F(3, 4)
    tau.append(row)
Z8 = [[F(0)] * 8 for _ in range(8)]
blocks = lambda Bl: [[Bl[i // 8][j // 8][i % 8][j % 8] for j in range(24)] for i in range(24)]
tRs = mm(tau, Rs8)
half = [[x / 2 for x in r] for r in tRs]
mhalf = [[-x for x in r] for r in half]
SIGMA = blocks([[tau, Z8, Z8], [Z8, half, half], [Z8, half, mhalf]])        # Proposition 38.3, row convention
RS24 = blocks([[Rs8, Z8, Z8], [Z8, Rs8, Z8], [Z8, Z8, Rs8]])


def in_basis(M, B):
    BF = [[F(c, 8) for c in r] for r in B]
    X = mm(mm(BF, M), finv(BF))
    assert all(x.denominator == 1 for r in X for x in r)
    return [[int(x) for x in r] for r in X]


def isometry(label, B, S, frame, model):
    Bm, A, Cj = model
    G = [[dot(u, v) // 128 for v in B] for u in B]
    R = in_basis(RS24, B)
    Rw = [[2 * R[i][j] + (i == j) for j in range(24)] for i in range(24)]
    Phi = []
    for j in range(24):
        x = [F(int(i == j)) for i in range(24)]
        xs = [F(v) for v in mm([x], S)[0]]
        g = [-v / 7 for v in mm([[a - b for a, b in zip(x, xs)]], Rw)[0]]       # x = f + g s,  g = -(x - cx) w / 7
        f = [a - b for a, b in zip(x, mm([g], R)[0])]
        coord = lambda y: [dot(mm([y], G)[0], fr) / 4 for fr in frame]          # x_i = <y, 2e_i> / 4
        Phi.append([14 * v for v in coord(f) + coord(g)])
    Tr = mm(Phi, finv(Bm))
    onto = all(x.denominator == 1 for r in Tr for x in r) and abs(det_int([[int(x) for x in r] for r in Tr])) == 1
    iso = mm(mm(Phi, Q), T_(Phi)) == [[196 * x for x in r] for r in G]
    lin = mm(R, Phi) == mm(Phi, ALPHA)
    tw = mm(S, Phi) == mm(Phi, CONJ)
    check(label, (onto, iso, lin, tw), (True, True, True, True))


SIG_O = in_basis(SIGMA, B_O)
I24 = [[int(i == j) for j in range(24)] for i in range(24)]
check("sigma (38.3) on Wilson's lattice: an involution in its basis", mm(SIG_O, SIG_O) == I24)
isometry("40.3 Lambda_O -> Lambda(D12-, C8): onto, isometric, R_s -> alpha, sigma -> complex conjugation", B_O, SIG_O, FRAME_O, MODEL['C8'])
check("sigma' (39.4) on Lambda': an involution in its basis", mm(SIG_P, SIG_P) == I24)
isometry("40.2 Lambda' -> Lambda(D12+, C1): onto, isometric, R_s -> alpha, sigma' -> complex conjugation", B_P, SIG_P, FRAME_P, MODEL['C1'])

print("\nCERTIFIED: Supplement 40 (twist_codes)" if ok else "\nNOT CERTIFIED")
sys.exit(0 if ok else 1)
