#!/usr/bin/env python3
"""The three index-2 overgroups of L2(25) in PGammaL2(25), told apart by their outer cosets (Master 12, 39.5).

Prints the element orders in the outer coset of PGL2(25), PSigmaL2(25) and the third group L2(25).2_3. Compare with
the image in Co1 of the twisted coset sigma' SL2(25) from lambda_prime_frames.py: 130 involutions, 1950 elements of
order 4, 2600 of order 6, 3120 of order 10. Only PSigmaL2(25) (extension by the field automorphism) matches.
Standard library, about 5 seconds.
"""
import itertools
# F25 = F5[i]/(i^2 - 2)  (2 is a non-square mod 5)
def add(a, b): return ((a[0]+b[0]) % 5, (a[1]+b[1]) % 5)
def mul(a, b): return ((a[0]*b[0] + 2*a[1]*b[1]) % 5, (a[0]*b[1] + a[1]*b[0]) % 5)
def neg(a): return ((-a[0]) % 5, (-a[1]) % 5)
F = [(x, y) for x in range(5) for y in range(5)]
Z, O = (0, 0), (1, 0)
def frob(a):  # a^5
    r = O
    for _ in range(5): r = mul(r, a)
    return r
def mm(A, B):
    return (add(mul(A[0], B[0]), mul(A[1], B[2])), add(mul(A[0], B[1]), mul(A[1], B[3])),
            add(mul(A[2], B[0]), mul(A[3], B[2])), add(mul(A[2], B[1]), mul(A[3], B[3])))
det = lambda A: add(mul(A[0], A[3]), neg(mul(A[1], A[2])))
units = [a for a in F if a != Z]
def canon(A):  # projective normal form: scale so first nonzero entry is 1
    for e in A:
        if e != Z:
            inv = next(u for u in units if mul(u, e) == O)
            return tuple(mul(inv, x) for x in A)
GL = [A for A in itertools.product(F, repeat=4) if det(A) != Z]
PGL = sorted({canon(A) for A in GL})
sq = {mul(a, a) for a in units}
PSL = sorted({canon(A) for A in GL if det(A) in sq})
assert len(PGL) == 15600 and len(PSL) == 7800
I = canon((O, Z, Z, O))
fr = lambda A: canon(tuple(frob(x) for x in A))
# elements as pairs (matrix, e) with e in {0,1} meaning matrix * phi^e ; (A phi^a)(B phi^b) = A phi^a(B) phi^(a+b)
def gmul(x, y):
    (A, a), (B, b) = x, y
    Bp = fr(B) if a else B
    return (canon(mm(A, Bp)), (a + b) % 2)
def order(x):
    y, n = x, 1
    while y != (I, 0):
        y, n = gmul(y, x), n + 1
    return n
def stats(coset):
    d = {}
    for x in coset:
        o = order(x); d[o] = d.get(o, 0) + 1
    return dict(sorted(d.items()))
psl = set(PSL)
outer_diag = [(A, 0) for A in PGL if A not in psl]
print('PGL2(25) outer:', stats(outer_diag))
print('PSigmaL2(25) outer:', stats([(A, 1) for A in PSL]))
print('L2(25).2_3 outer:', stats([(A, 1) for A in PGL if A not in psl]))
