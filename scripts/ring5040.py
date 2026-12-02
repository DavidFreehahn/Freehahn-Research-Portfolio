#!/usr/bin/env python3
"""The ring Z/5040Z and the prime 71 (Master 12, section 9).

Standard library only, exact integer arithmetic. Exit code 0 means every check passed.

  Identity 9.1      phi(5040) = 1152, lambda(5040) = 12, CRT 5040 = 16 * 9 * 5 * 7
  Comp. 9.1.2       lambda(n!) = 12 only at n = 6, 7 among n <= 12
  Corr. 9.1.3       lambda(720720) = 60, not 5! (Registry 157); lambda(9017) = 630 = 7!/8
  Comp. 9.1.5       orders of the 1152 units: 1, 31, 8, 96, 248, 768
  Identity 9.2-9.3  71^2 = 5041, so x -> 71x is an involution of Z/5040Z;
                    71 is the smallest unit of order 2 (the 31 involutions include -1 = 5039)
  Identity 9.4      sandwich primes of 5040 (p-1 and p+1 both divide 5040), largest 71
  Comp. 9.4.2       the 18 solutions of x^2 - y^2 = 5040; (71, 1) is the only prime/unit row
  Identity 9.14     71 = 12^2/2 - 1 and 5040 = 35 * 144; base 12: 71 = 5B, 5040 = 2B00
  Identity 9.21     GP(12, 6): T = 252, V = 5040, E = 7560, F = 2522
  Identity 9.10     196560 = 39 * 7!   (Leech lattice kissing number, cited)
  Correction 20.2   1152 = phi(16)phi(9)phi(5)phi(7) = 2*6*8*12 = |W(F4)|: integers, not groups

  python3 ring5040.py            report and checks
  python3 ring5040.py --orders   also print a unit of each order
"""
import sys
from collections import Counter
from math import factorial, gcd, isqrt, lcm

N = 5040


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def phi(n):
    r = n
    for p in factor(n):
        r -= r // p
    return r


def carmichael(n):
    """lambda(n): exponent of (Z/nZ)^x, from the prime-power formula."""
    out = 1
    for p, k in factor(n).items():
        lp = phi(p ** k)
        if p == 2 and k >= 3:
            lp //= 2
        out = lcm(out, lp)
    return out


def order(a, n):
    k, x = 1, a % n
    while x != 1:
        x = x * a % n
        k += 1
    return k


def to_base(n, b, digits="0123456789AB"):
    s = ""
    while n:
        n, r = divmod(n, b)
        s = digits[r] + s
    return s or "0"


def main(argv):
    ok = True

    def check(label, got, want):
        nonlocal ok
        good = got == want
        ok &= good
        print(f"[{'PASS' if good else 'FAIL'}] {label}: {got}")

    units = [a for a in range(N) if gcd(a, N) == 1]

    print("Units and exponent")
    check("5040 = 7!", factorial(7), N)
    check("factorization 2^4 3^2 5 7", factor(N), {2: 4, 3: 2, 5: 1, 7: 1})
    check("phi(5040)", len(units), 1152)
    check("lambda(5040) = lcm(4, 6, 4, 6)", carmichael(N), 12)
    check("a^12 = 1 for every unit", all(pow(a, 12, N) == 1 for a in units), True)
    check("n <= 12 with lambda(n!) = 12", [n for n in range(1, 13) if carmichael(factorial(n)) == 12], [6, 7])
    check("lambda(8!)", carmichael(factorial(8)), 96)
    check("lambda(720720) (Correction 9.1.3)", carmichael(720720), 60)
    check("lambda(9017) = 7!/8", (carmichael(9017), N // 8), (630, 630))

    census = Counter(order(a, N) for a in units)
    check("unit-order census", dict(sorted(census.items())), {1: 1, 2: 31, 3: 8, 4: 96, 6: 248, 12: 768})
    check("orders of 11, 13, 17, 19, 23, 29, 37, 43", {order(a, N) for a in (11, 13, 17, 19, 23, 29, 37, 43)}, {12})
    check("order of 127", order(127, N), 4)

    print("\nThe prime 71")
    check("71^2", 71 ** 2, N + 1)
    check("order of 71 in (Z/5040Z)^x", order(71, N), 2)
    check("smallest unit of order 2", min(a for a in units if order(a, N) == 2), 71)
    check("x -> 71x is an involution", all(71 * (71 * a % N) % N == a for a in range(N)), True)
    check("71 = 12^2/2 - 1 and 5040 = 35 * 144", (12 ** 2 // 2 - 1, 35 * 144), (71, N))
    check("base 12: 35, 71, 5040, 5041", [to_base(n, 12) for n in (35, 71, N, N + 1)], ["2B", "5B", "2B00", "2B01"])
    check("71 + sqrt(5040) = (6 + sqrt 35)^2: (36 + 35, 2*6) and 12^2 * 35", (36 + 35, 2 * 6, 12 ** 2 * 35), (71, 12, N))

    sandwich = [p for p in range(2, N + 2) if is_prime(p) and N % (p - 1) == 0 and N % (p + 1) == 0]
    check("sandwich primes S(5040)", sandwich, [2, 3, 5, 7, 11, 13, 17, 19, 29, 41, 71])
    supersingular = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 41, 47, 59, 71]
    check("S(5040) is inside the supersingular primes", set(sandwich) <= set(supersingular), True)

    sq = []
    for d in range(1, isqrt(N) + 1):
        e, r = divmod(N, d)
        if r == 0 and d < e and (d + e) % 2 == 0:
            sq.append(((d + e) // 2, (e - d) // 2))
    sq.sort()
    check("number of solutions of x^2 - y^2 = 5040", len(sq), 18)
    check("rows with x prime and y = 1", [(x, y) for x, y in sq if is_prime(x) and y == 1], [(71, 1)])
    check("prime-prime rows", [(x, y) for x, y in sq if is_prime(x) and is_prime(y)], [(73, 17), (83, 43), (149, 131)])

    print("\nGeometry and lattices (integer identities)")
    T = 12 * 12 + 12 * 6 + 6 * 6
    check("Goldberg GP(12,6): T, V, E, F", (T, 20 * T, 30 * T, 10 * T + 2), (252, N, 7560, 2522))
    check("Euler V - E + F", 20 * T - 30 * T + 10 * T + 2, 2)
    check("Leech kissing number 196560 / 7!", (196560 % N, 196560 // N), (0, 39))
    check("phi(16)phi(9)phi(5)phi(7)", phi(16) * phi(9) * phi(5) * phi(7), 1152)
    check("F4 degrees 2*6*8*12", 2 * 6 * 8 * 12, 1152)
    check("F4 exponents {1,5,7,11} = units mod 12", {a for a in range(12) if gcd(a, 12) == 1}, {1, 5, 7, 11})
    print("       (|W(F4)| = 1152 as an integer; the groups are not isomorphic: Correction 20.2)")

    if "--orders" in argv:
        print("\nOne unit of each order:", {k: min(a for a in units if order(a, N) == k) for k in sorted(census)})

    print("\nCERTIFIED: Z/5040Z identities" if ok else "\nNOT CERTIFIED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
