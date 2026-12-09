#!/usr/bin/env python3
"""master11_checks.py -- regenerates the Master 11 theorems whose statements can be read from
their registry titles (Master 12, section R). Standard library only, exit 0 on success.

Registry rows checked: 3, 5, 8, 9, 14, 15, 67, 75, 90, 92, 107. Statements are given in
docs/CURRENT-RESULTS.md, section 8, and in full in docs/part-1/ (the research record, Part 1).
"""
import sys
from math import gcd

ok = True


def check(label, got, want=True):
    global ok
    good = got == want
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] {label}: {got}")


def isp(n):
    return n >= 2 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def sieve(n):
    b = bytearray([1]) * (n + 1)
    b[0] = b[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if b[i]:
            b[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
    return b


# R3 core-cell corner identity
check("R3  2*41+1 = 83 = 41+42", 2 * 41 + 1 == 83 == 41 + 42)

# R5 cell family: 2p+1 = p+k for k in {12,30,42} gives p = k-1, all prime and Sophie Germain
fam = [k - 1 for k in (12, 30, 42)]
check("R5  p = k-1 for k in {12,30,42}", fam, [11, 29, 41])
check("R5  each prime with 2p+1 prime", all(isp(p) and isp(2 * p + 1) for p in fam))

# R8 mod-5 obstruction: for p > 5 with p != 4 mod 5, at most 3 consecutive chain terms avoid 5
def chain_len(p):
    k = 0
    while isp(p):
        k, p = k + 1, 2 * p + 1
    return k
LIM = 200000
S = sieve(LIM + 2)
bad = [p for p in range(7, LIM) if S[p] and p % 5 != 4 and chain_len(p) > 3]
check(f"R8  chains from p>5, p!=4 mod 5, longer than 3 (p<{LIM})", bad, [])
orb, x = [], 1
for _ in range(4):
    orb.append(x); x = (2 * x + 1) % 5
check("R8  orbit of r->2r+1 mod 5 from 1", orb, [1, 3, 2, 0])
check("R8  bound is sharp: 41 -> 83 -> 167 (length 3)", chain_len(41), 3)

# R9 unique fixed point of r -> 2r+1 mod odd p is r = -1
check("R9  fixed points mod p, p odd prime < 200", all([r for r in range(p) if (2 * r + 1) % p == r] == [p - 1] for p in range(3, 200) if isp(p)))

# R14, R15 twin-admissible counts multiply over coprime moduli
def A(N):
    return sum(1 for x in range(N) if gcd(x, N) == 1 and gcd(x + 2, N) == 1)
check("R14 A(5040) = A(16)A(9)A(5)A(7) = 8*3*3*5", (A(5040), A(16) * A(9) * A(5) * A(7)), (360, 360))
check("R15 A(mn) = A(m)A(n) for coprime m,n <= 40", all(A(m * n) == A(m) * A(n) for m in range(1, 41) for n in range(1, 41) if gcd(m, n) == 1))

# R67 period spectrum: {ord_p(b)} = divisors of p-1
def order(b, p):
    k, x = 1, b % p
    while x != 1:
        x, k = x * b % p, k + 1
    return k
check("R67 orders = divisors of p-1, p < 300", all({order(b, p) for b in range(1, p)} == {d for d in range(1, p) if (p - 1) % d == 0} for p in range(3, 300) if isp(p)))

# R75 multiplication by 71 is the transpose of the 71x71 Brocard grid r = a + 71 b
N = 5040
ok75 = all((71 * (a + 71 * b)) % N == (b + 71 * a) % N for a in range(71) for b in range(71))
check("R75 71*(a+71b) = b+71a mod 5040 on the whole 71x71 grid", ok75)
check("R75 -1 is (a,b)->(70-a,70-b)", all((-(a + 71 * b)) % N == ((70 - a) + 71 * (70 - b)) % N for a in range(71) for b in range(71)))
check("R75 Klein four {1,71,-1,-71}", sorted({71 * 71 % N, 71 * (N - 1) % N, (N - 71) ** 2 % N}), [1, 4969])
units = [r for r in range(N) if gcd(r, N) == 1]
check("R75 no unit fixed by 71, -71, -1", sum(1 for r in units for m in (71, N - 71, N - 1) if m * r % N == r), 0)
check("R75 fixed points of 71 = multiples of 72; of -71 = multiples of 70",
      ([r for r in range(N) if 71 * r % N == r] == list(range(0, N, 72)),
       [r for r in range(N) if (N - 71) * r % N == r] == list(range(0, N, 70))), (True, True))

# R92 fiber-involution uniqueness: N = 63 M, w = (g9, g7, 1); among t = (1,1,x), x^2=1, x != 1,
# exactly one has -1 in <w,t>, namely x = -1. At M = 80, t0 = 4159.
def crt(rs, ms):
    x, m = 0, 1
    for r, mi in zip(rs, ms):
        while x % mi != r % mi:
            x += m
        m *= mi
    return x
def r92(M):
    Nm = 63 * M
    w = crt([2, 3, 1], [9, 7, M])          # 2 generates (Z/9)^x, 3 generates (Z/7)^x
    hits = []
    for x in range(2, M):
        if x * x % M == 1:
            t = crt([1, 1, x], [9, 7, M])
            grp = {pow(w, a, Nm) * pow(t, b, Nm) % Nm for a in range(6) for b in range(2)}
            if Nm - 1 in grp:
                hits.append((x, t))
    return hits
res = {M: r92(M) for M in (4, 5, 8, 10, 11, 13, 16, 20, 25, 32, 40, 50, 64, 80, 121)}
check("R92 exactly one hit, x = -1, for 15 moduli M", all(len(h) == 1 and h[0][0] == M - 1 for M, h in res.items()))
check("R92 M = 80 gives t0 = 4159", res[80][0][1], 4159)

# R90 twin splitting law: for twins (p, p+2) with p > 3, p is inert and p+2 split in Z[omega];
# in Z[i] exactly one of the two splits.
tw = [p for p in range(5, LIM) if S[p] and S[p + 2]]
check("R90 Z[omega]: p = 2 mod 3, p+2 = 1 mod 3", all(p % 3 == 2 and (p + 2) % 3 == 1 for p in tw))
check("R90 Z[i]: exactly one of p, p+2 is 1 mod 4", all((p % 4 == 1) != ((p + 2) % 4 == 1) for p in tw))

# R107 71-walk: 71 steps of stride 71 land on 71^2 = 1 mod 5040
check("R107 71*71 mod 5040", 71 * 71 % 5040, 1)

print("\nCERTIFIED: Master 11 theorems" if ok else "\nNOT CERTIFIED")
sys.exit(0 if ok else 1)
