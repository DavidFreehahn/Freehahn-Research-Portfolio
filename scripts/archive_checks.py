#!/usr/bin/env python3
"""archive_checks.py -- regenerates every numeric claim in Supplement 24.

Standard library only. Exit 0 iff every check reproduces the value recorded in
Supplement 24 of RECORD-PART-2-BROCARD-AND-LATTICES.md. Runtime: a few seconds (sieve to 10^7
with --full, 10^6 by default).
"""
import math, sys

FULL = "--full" in sys.argv
LIMIT = 10**7 if FULL else 10**6

def sieve(n):
    b = bytearray([1]) * (n + 1); b[0] = b[1] = 0
    for i in range(2, int(n**0.5) + 1):
        if b[i]: b[i*i::i] = bytearray(len(range(i*i, n + 1, i)))
    return b

IS = sieve(2 * LIMIT + 3)
isp = lambda n: n >= 2 and bool(IS[n] if n < len(IS) else all(n % d for d in range(2, int(n**0.5) + 1)))
ok = True
def check(label, got, want):
    global ok
    good = got == want if not isinstance(want, float) else abs(got - want) < 1e-9 * max(1, abs(want))
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] {label}: {got}")

S210 = {13,19,37,53,67,79,97,109,127,139,157,169,187,199}
gs = lambda p: p % 210 in S210 and p % 9 in (1,4,7,8)

# 24.1 GS density is a class count
cls = [r for r in range(630) if math.gcd(r,630) == 1 and r % 210 in S210 and r % 9 in (1,4,7,8)]
check("24.1 GS classes mod 630", len(cls), 40)
check("24.1 S210 residues = 1 mod 3", sum(r % 3 == 1 for r in S210), 13)
P = [p for p in range(11, LIMIT) if IS[p]]
dens = sum(map(gs, P)) / len(P)
print(f"       GS density among primes 11..{LIMIT}: {dens:.5f} (5/18 = {5/18:.5f})")

# 24.2 enrichment is depletion
def ratio(f):
    a = [p for p in P if gs(p)]; b = [p for p in P if not gs(p)]
    return (sum(map(f,a))/len(a)) / (sum(map(f,b))/len(b))
rt = ratio(lambda p: isp(p+2) or isp(p-2)); rs = ratio(lambda p: isp(2*p+1))
print(f"       twin ratio GS/non-GS = {rt:.3f}; SG ratio = {rs:.3f}")
check("24.2 twin depleted (<1)", rt < 1, True)
check("24.2 SG depleted (<0.1)", rs < 0.1, True)

# 24.3 membership of 71, 83
check("24.3 71 in GS", gs(71), False)
check("24.3 83 in GS", gs(83), False)
check("24.3 71 Sophie Germain", isp(143), False)

# 24.4 lattice runs
check("24.4 71+5040k prime, k=0..3", [isp(71+5040*k) for k in range(4)], [True, False, True, False])
check("24.4 83+5040k prime, k=0..3", [isp(83+5040*k) for k in range(4)], [True, False, True, False])

# 24.5 alpha
phi = (1 + 5**0.5) / 2
a = (84 + math.log(2)) * phi
check("24.5 (84+ln2)*phi (6 dp)", round(a, 6), 137.036391)
print(f"       offset from CODATA 2022 137.035999177: {(a-137.035999177)/137.035999177*1e6:.2f} ppm")

# 24.6 bridge
check("24.6 ln2/4 / (5/(18 phi)) - 1 (4 dp)", round((math.log(2)/4)/(5/(18*phi)) - 1, 4), 0.0094)

# 24.7 residues and identities
check("24.7 5040 mod 71, 83", (5040 % 71, 5040 % 83), (70, 60))
check("24.7 853 mod 71; 71*83-5040", (853 % 71, 71*83 - 5040), (1, 853))
N = 186**2 + 1
tot = list(range(N + 1))
for i in range(2, N + 1):
    if tot[i] == i:
        for j in range(i, N + 1, i): tot[j] -= tot[j] // i
check("24.7 m - phi(m) = 186 has no solution (m <= 186^2)", [m for m in range(2, N + 1) if m - tot[m] == 186], [])

# 24.8 31-cell uniqueness
check("24.8 p,p+16,p+40,p+56 all prime, p<10^5", [p for p in range(2, 10**5) if all(isp(p+k) for k in (0,16,40,56))], [3])
check("24.8 starts of 12-step 3-prime runs below 100", [p for p in range(3,100) if isp(p) and isp(p+12) and isp(p+24)], [5,7,17,19,29,47,59,89])

# 24.9 Mersenne exponents mod 9
M = [2,3,5,7,13,17,19,31,61,89,107,127,521,607,1279,2203,2281,3217,4253,4423,9689,9941,11213,19937,21701,23209,44497,86243,110503,132049,216091,756839,859433,1257787,1398269,2976221,3021377,6972593,13466917,20996011,24036583,25964951,30402457,32582657,37156667,42643801,43112609,57885161,74207281,77232917,82589933,136279841]
obs = [sum(1 for p in M if p % 9 == r) for r in (1,2,4,5,7,8)]
e = sum(obs) / 6
chi = sum((o - e)**2 / e for o in obs)
check("24.9 chi^2 over 6 classes (3 dp)", round(chi, 3), 4.412)
print("       df = 5: p = 0.49 (no signal)")

print("\nALL CHECKS PASS" if ok else "\nSOME CHECKS FAILED")
sys.exit(0 if ok else 1)
