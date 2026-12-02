#!/usr/bin/env python3
"""Supplement 47 (research data, not in CI): class groups of Z[sqrt K_n] for n beyond the exact range.

Needs cypari2 (PARI/GP 2.17.2 was used).  For each n in [n0, n1] it calls quadclassunit(4*K_n), which
returns the ordinary class group and regulator of the order of discriminant 4K_n by Buchmann's
sub-exponential algorithm.  The result is conditional (GRH, and PARI's default parameters); it agrees
with the exact enumeration of scripts/brocard_class.py on 4 <= n <= 52.

Fields written per n (JSON list, rewritten after every n):
  h, cyc, sign    ordinary class number, invariants, norm of the fundamental unit
  hplus           narrow class number (2h if the unit has norm +1)
  Rplus, lnRplus  narrow regulator ln(eta), eta the fundamental unit of norm +1
  mu, g, odd      genus characters, principal genus h+/2^(mu-1), odd part of h
  hfield          class number of Q(sqrt K_n) when K_n = 1 mod 4 (the order then has conductor 2)
  T               ln(2 sqrt(n!)) in floating point;  L1  =  h+ R+ / (2 sqrt K_n)  =  L(1, chi_{4K_n})

Usage: python3 research/brocard/class_pari_scan.py 4 170     (writes pari_4_170.json in the current directory)
The run of 15 October 2026 to n = 170 is research/brocard/class_pari_4_170.json (keys as above;
about 2 minutes per n near n = 170).
"""
import json
import math
import sys
import time
from math import isqrt

import cypari2

sys.set_int_max_str_digits(0)
pari = cypari2.Pari()
pari.allocatemem(6 * 10 ** 9)
P = [p for p in range(2, 5000) if all(p % q for q in range(2, isqrt(p) + 1))]


def kernel(n):
    K = S = 1
    for p in P:
        if p > n:
            break
        e, q = 0, p
        while q <= n:
            e += n // q
            q *= p
        K *= p ** (e & 1)
        S *= p ** (e >> 1)
    return K, S


def main():
    n0, n1 = int(sys.argv[1]), int(sys.argv[2])
    out = []
    lnf = sum(math.log(k) for k in range(2, n0))
    for n in range(n0, n1 + 1):
        lnf += math.log(n)
        K, S = kernel(n)
        D = 4 * K
        t0 = time.time()
        r = pari.quadclassunit(D)
        dt = time.time() - t0
        h = int(r[0]); cyc = [int(c) for c in r[1]]; R = float(r[3]); sg = int(r[4])
        hp = h * (2 if sg == 1 else 1)
        Rp = R * (1 if sg == 1 else 2)
        om = sum(1 for p in P if p <= n and K % p == 0)
        mu = om if (K % 2 == 0 or K % 4 == 1) else om + 1
        g = hp // 2 ** (mu - 1)
        assert g * 2 ** (mu - 1) == hp
        T = math.log(2) + 0.5 * lnf
        odd = h
        while odd % 2 == 0:
            odd //= 2
        hf = int(pari.quadclassunit(K)[0]) if K % 4 == 1 else None
        L1 = math.exp(math.log(hp) + math.log(Rp) - math.log(2) - 0.5 * math.log(K))
        out.append(dict(n=n, Kmod8=K % 8, omega=om, mu=mu, h=h, cyc=cyc, sign=sg, hplus=hp, lnRplus=math.log(Rp),
                        Rplus=Rp, g=g, odd=odd, hfield=hf, T=T, lnK=math.log(K), L1=L1, dt=dt))
        print(f"{n:4d} mu={mu:2d} h+={hp} g={g} odd={odd} R+={Rp:.6g} R+/T={Rp / T:.4g} ({dt:.1f}s)", flush=True)
        json.dump(out, open(f"pari_{n0}_{n1}.json", "w"))


if __name__ == "__main__":
    main()
