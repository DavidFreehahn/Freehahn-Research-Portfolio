#!/usr/bin/env python3
"""Independent census matching scripts/verify.gp (no PARI, no app kernel).

Mirrors: core, issquare, integer CF period, Pell via convergents,
Carmichael λ from prime-power formula, CRT, Legendre.
"""
from __future__ import annotations
import math
from math import gcd, lcm, factorial, isqrt

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

def primes_upto(n: int) -> list[int]:
    return [p for p in range(2, n + 1) if is_prime(p)]

def nu_p(n: int, p: int) -> int:
    s, q = 0, p
    while q <= n:
        s += n // q
        q *= p
    return s

def digit_sum(n: int, b: int) -> int:
    s, x = 0, n
    while x:
        s += x % b
        x //= b
    return s

def factor(n: int) -> list[tuple[int, int]]:
    out = []
    x = abs(n)
    p = 2
    while p * p <= x:
        e = 0
        while x % p == 0:
            x //= p
            e += 1
        if e:
            out.append((p, e))
        p += 1 if p == 2 else 2
    if x > 1:
        out.append((x, 1))
    return out

def core2(n: int) -> tuple[int, int]:
    """n = S^2 * K, K square-free. Same as PARI core(n, 1) = [K, S]."""
    K, S = 1, 1
    for p, e in factor(n):
        if e % 2:
            K *= p
        S *= p ** (e // 2)
    return K, S

def phi(n: int) -> int:
    r = n
    for p, _ in factor(n):
        r = r // p * (p - 1)
    return r

def lambda_carmichael(n: int) -> int:
    parts = []
    for p, e in factor(n):
        if p == 2 and e >= 3:
            parts.append(2 ** (e - 2))
        else:
            parts.append(phi(p ** e))
    e = 1
    for a in parts:
        e = lcm(e, a)
    return e

def cfperiod(N: int) -> int:
    a0 = isqrt(N)
    if a0 * a0 == N:
        return 0
    m, d, a = 0, 1, a0
    seen: dict[tuple[int, int, int], int] = {}
    period: list[int] = []
    while True:
        m = a * d - m
        d = (N - m * m) // d
        a = (a0 + m) // d
        key = (m, d, a)
        if key in seen:
            break
        seen[key] = len(period)
        period.append(a)
    return len(period)

def pell(N: int) -> tuple[int, int]:
    """+1 Pell unit of Z[sqrt(N)] by integer CF. Same as quadunit(4*N) then square if norm -1."""
    a0 = isqrt(N)
    if a0 * a0 == N:
        raise ValueError("square")
    pnm2, pnm1 = 1, a0
    qnm2, qnm1 = 0, 1
    if a0 * a0 - N == 1:
        return a0, 1
    m, d, a = 0, 1, a0
    seen: set[tuple[int, int, int]] = set()
    while True:
        m = a * d - m
        d = (N - m * m) // d
        a = (a0 + m) // d
        pn = a * pnm1 + pnm2
        qn = a * qnm1 + qnm2
        if pn * pn - N * qn * qn == 1:
            return pn, qn
        pnm2, pnm1 = pnm1, pn
        qnm2, qnm1 = qnm1, qn
        key = (m, d, a)
        if key in seen:
            raise RuntimeError("period closed without +1")
        seen.add(key)

def znorder(a: int, m: int) -> int:
    a %= m
    if gcd(a, m) != 1:
        raise ValueError("not a unit")
    n = lambda_carmichael(m)
    o = n
    for p, _ in factor(n):
        while o % p == 0 and pow(a, o // p, m) == 1:
            o //= p
    return o

def chinese(a1: int, m1: int, a2: int, m2: int) -> int:
    inv = pow(m1, -1, m2)
    k = ((a2 - a1) * inv) % m2
    return a1 + m1 * k

def main() -> None:
    fails = 0

    print("=== 1. Brocard ===")
    for n in range(4, 15):
        hit = math.isqrt(factorial(n) + 1) ** 2 == factorial(n) + 1
        per = cfperiod(factorial(n))
        print(f"n={n}  issquare={int(hit)}  period={per}")
        expect = n in (4, 5, 7)
        if hit != expect or (hit and per != 2) or (not hit and per == 2):
            fails += 1

    print("=== 2. Kernel ===")
    expect_ks = {
        4: (6, 2), 5: (30, 2), 6: (5, 12), 7: (35, 12), 8: (70, 24),
        9: (70, 72), 10: (7, 720), 11: (77, 720), 12: (231, 1440),
        13: (3003, 1440), 14: (858, 10080),
    }
    for n, (K, S) in expect_ks.items():
        k, s = core2(factorial(n))
        print(f"n={n}  K={k}  S={s}")
        if (k, s) != (K, S) or s * s * k != factorial(n):
            fails += 1

    print("=== 3. Legendre ===")
    for n in (7, 10, 12, 13, 16):
        K, _ = core2(factorial(n))
        for p in primes_upto(n):
            v = nu_p(n, p)
            if v * (p - 1) != n - digit_sum(n, p):
                fails += 1
            if (v % 2 == 1) != (K % p == 0):
                fails += 1

    print("=== 4. Pell 4..11 ===")
    for n in range(4, 12):
        x, y = pell(factorial(n))
        assert x * x - factorial(n) * y * y == 1
        print(f"n={n}  y_digits={len(str(y))}  y==1 {y == 1}")
        if (y == 1) != (n in (4, 5, 7)):
            fails += 1

    print("=== 5. n=13 ===")
    x, y = pell(factorial(13))
    print(f"y_digits={len(str(y))}")
    print(f"y%71={y % 71}  x%71={x % 71}  x%1440={x % 1440}")
    print(f"gcd(y,13!)={gcd(y, factorial(13))}")
    print(f"127|y {y % 127 == 0}  127|x {x % 127 == 0}")
    if y % 71 or x % 71 != 1 or x % 1440 != 1 or gcd(y, factorial(13)) != 1:
        fails += 1
    if len(str(y)) != 127:
        fails += 1

    print("=== 6. (6+sqrt(35))^2 ===")
    # (6+sqrt(35))^2 = 71 + 12 sqrt(35) = 71 + sqrt(5040)
    assert 6 * 6 + 35 == 71
    assert 2 * 6 * 1 == 12
    assert 12 * 12 * 35 == 5040

    print("=== 7. lambda ===")
    checks = {
        5040: 12, 720720: 60, 55440: 60, 9017: 630,
        1440: 24, 1080: 36, factorial(6): 12, factorial(7): 12, factorial(8): 96,
    }
    for n, want in checks.items():
        got = lambda_carmichael(n)
        print(f"lambda({n})={got}")
        if got != want:
            fails += 1
    print("phi(5040)=", phi(5040))
    if phi(5040) != 1152:
        fails += 1
    print("ord(71,5040)=", znorder(71, 5040), "ord(127,5040)=", znorder(127, 5040))
    if znorder(71, 5040) != 2 or znorder(127, 5040) != 4:
        fails += 1

    print("=== 8. order census ===")
    counts = {1: 0, 2: 0, 3: 0, 4: 0, 6: 0, 12: 0}
    for a in range(1, 5040):
        if gcd(a, 5040) == 1:
            counts[znorder(a, 5040)] += 1
    print(counts, "sum", sum(counts.values()))
    if counts != {1: 1, 2: 31, 3: 8, 4: 96, 6: 248, 12: 768}:
        fails += 1

    print("=== 9. CRT ===")
    x = chinese(8, 16, 0, 315)
    print(x)
    if x != 2520:
        fails += 1

    print("=== 10. 71^2 mod 5040 ===")
    if pow(71, 2, 5040) != 1:
        fails += 1

    print("=== 11. ord 16, 70 mod 71 ===")
    print(znorder(16, 71), pow(16, -1, 71), znorder(70, 71))
    if znorder(16, 71) != 35 or pow(16, -1, 71) != 40 or znorder(70, 71) != 2:
        fails += 1

    print("=== 12. F_13 ===")
    F = 7 * 11 * 13
    K, _ = core2(factorial(13))
    print("F_13", F, "leftover", K // F)
    if K // F != 3:
        fails += 1

    print("FAILS", fails)
    raise SystemExit(fails)

if __name__ == "__main__":
    main()
