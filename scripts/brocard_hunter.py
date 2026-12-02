#!/usr/bin/env python3
"""brocard_hunter.py -- a hunter for n! + 1 = m^2 (Master 12, Supplement 44).

Standard library only (runs in Pydroid3). With no arguments it shows a menu.

THE TEST. If p > n is a prime and n! + 1 is a quadratic non-residue mod p, then n! + 1 is not a square. Such a p is a
WITNESS for n. Each n is tested against the odd primes just above it, in increasing order, until one is a witness.
The first witness is a definite object: "the least odd prime p > n with ((n!+1) | p) = -1".

THE ENGINE (Wilson reflection). For a prime p > n, Wilson's theorem (p-1)! = -1 (mod p) gives
        n! = (-1)^(n+1) / (p-1-n)!          (mod p),
so with c = (p-1-n)! mod p and s = (-1)^(n+1),
        ((n!+1) | p) = (c | p) (c+s | p) = (c (c+s) | p).
For the next prime above n, p-1-n is a prime gap (about ln n), so testing n costs a few multiplications and one
Legendre symbol, however large n is. A window at n = 10^15 or 10^20 costs about what a window at 10^6 costs. The engine
walks the primes upward; prime p tests every live n below it, building (p-1-n)! one factor at a time.
The prime p = n+1 (when it is prime) never witnesses: c = 1, s = -1, and n!+1 = 0 (mod p) is Wilson's theorem.

WHAT A RUN ESTABLISHES.
  * a witness for n:      n is not a solution (proved: a square is a residue mod every prime);
  * an exact identity:    a solution (isqrt(n!+1)^2 = n!+1, checked in integers);
  * every n of [a, b] has a witness or an exact identity: no other solution in [a, b]. Nothing outside [a, b].
  An n with no witness among the first K primes above it is a SURVIVOR. A survivor small enough is settled exactly;
  a large one is reported, never discarded. The witnesses rest on Wilson's theorem, on the primality of p (a sieve, and
  above 2^32 Miller-Rabin with the 13 prime bases up to 41, deterministic below 3.317e24 by Sorenson-Webster 2015),
  and on the Legendre symbol (Euler's criterion or the Jacobi algorithm).

INDEPENDENT ROUTES (used by --selftest and --verify-log).
  F  forward product: n! mod p for a fixed set of primes above the whole range, multiplied up from 1 (the method of
     Berndt-Galway 2000). Needs neither Wilson's theorem nor a prime near n.
  N  naive per-n search: its own prime scan, its own symbol algorithm, (p-1-n)! recomputed from scratch for every
     test. It recomputes exactly the witnesses of the engine, so a block's SHA-256 digest must match.
  D  direct check: n! mod p by forward product and the Jacobi symbol. Jacobi = -1 proves "not a square mod p" for any
     odd p, prime or not, so this check needs neither Wilson's theorem nor a primality test.

USAGE
  python3 brocard_hunter.py --selftest                       full self-test (CI); exit 0 iff every check passes
  python3 brocard_hunter.py --range A B [--cert FILE]        sieve [A, B], print the result, optional certificate
  python3 brocard_hunter.py --hunt A B --log hunt.jsonl      resumable hunt in blocks (--block, --workers)
  python3 brocard_hunter.py --report hunt.jsonl              totals, coverage, hardest n, witness census
  python3 brocard_hunter.py --verify-log hunt.jsonl          re-derive every block with route N (--sample k)
  python3 brocard_hunter.py --verify-cert FILE               check a certificate witness by witness
  python3 brocard_hunter.py --at N                           first witness for one n (any n < 3.3e24)
  python3 brocard_hunter.py --pell N                         Brocard-Pell dictionary row, 3 <= N <= 20
Numbers may be written 10**15, 1e15 or 1000000000000000.
"""
import argparse
import gzip
import hashlib
import heapq
import json
import math
import os
import platform
import random
import sys
from array import array
from collections import Counter, deque
from itertools import compress
from math import factorial, isqrt
from time import perf_counter

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)          # Pell units of n! have thousands of digits

VERSION = "44.2"
K_DEFAULT = 48            # primes tried per n before it is called a survivor (Berndt-Galway used 40, Epstein-Glickman 50)
EXACT_LIMIT = 50_000      # survivors up to this size are settled by computing n! exactly
MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
MR_LIMIT = 3317044064679887385961981      # psi_13 (Sorenson-Webster 2015): the 13 bases are deterministic below it
SMALL_LIMIT = 1 << 16
FRONTIER = 10**15 + 10**8 # first n not covered by the record: Epstein-Glickman to 10^15, then Computation 44.5
RANGE_MAX = 10**8         # a range sieved in one piece (--range) holds 5 bytes per n in memory
MENU_RANGE_MAX = 10**7    # the same, from the menu
HUNT_MAX = 10**13         # a single hunt command (it runs in blocks, but the block list must fit)


def _small_primes(limit):
    s = bytearray([1]) * limit
    s[0] = s[1] = 0
    for i in range(2, isqrt(limit - 1) + 1):
        if s[i]:
            s[i * i::i] = bytes(len(range(i * i, limit, i)))
    return list(compress(range(limit), s))


SMALL_PRIMES = _small_primes(SMALL_LIMIT)


# ------------------------------------------------------------------ primes (engine route)
def is_prime(n):
    """Deterministic for n < MR_LIMIT: trial division by primes < 2^16, then strong tests to the 13 bases <= 41."""
    if n < 2:
        return False
    for q in SMALL_PRIMES[:54]:            # primes below 256
        if n % q == 0:
            return n == q
    if n < 65536:
        return True
    if n >= MR_LIMIT:
        raise ValueError(f"{n} is above the deterministic Miller-Rabin bound 3.317e24")
    d, r = n - 1, 0
    while not d & 1:
        d >>= 1
        r += 1
    for a in MR_BASES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def primes_between(lo, hi):
    """Odd primes in [lo, hi]: a segmented sieve by the primes below 2^16, then Miller-Rabin when hi > 2^32."""
    lo = max(lo, 3)
    if hi < lo:
        return []
    if hi >= MR_LIMIT:
        raise ValueError("range above the deterministic Miller-Rabin bound 3.317e24")
    size = hi - lo + 1
    seg = bytearray([1]) * size
    lim = min(isqrt(hi), SMALL_LIMIT - 1)
    for q in SMALL_PRIMES:
        if q > lim:
            break
        st = max(q * q, -(-lo // q) * q)
        if st <= hi:
            seg[st - lo::q] = bytes(len(range(st - lo, size, q)))
    cand = compress(range(lo, hi + 1), seg)
    if isqrt(hi) >= SMALL_LIMIT:
        return [x for x in cand if x > 2 and is_prime(x)]
    return [x for x in cand if x > 2]


# ------------------------------------------------------------------ Legendre / Jacobi symbols
def jacobi(a, n):
    """Jacobi symbol (a | n) for odd n > 0, binary algorithm. (a | n) = -1 implies a is not a square mod n."""
    a %= n
    t = 1
    while a:
        z = (a & -a).bit_length() - 1
        if z:
            a >>= z
            if z & 1 and n & 7 in (3, 5):
                t = -t
        if a & n & 2:
            t = -t
        a, n = n % a, a
    return t if n == 1 else 0


def gap_allowance(b, K):
    return int(3 * K * math.log(b + 3)) + 2000


# ------------------------------------------------------------------ the engine (route W)
def wilson_engine(a, b, K=K_DEFAULT):
    """For every n in [a, b]: the first odd prime p > n with ((n!+1) | p) = -1 among the first K odd primes above n.
    Returns (off, tst, left, primes_used): off[i] = p - n for n = a + i (0 if none), tst[i] = primes tried,
    left = the n with no witness among K primes (survivors), wilson = number of odd primes p in [a+1, b+1]."""
    if not (1 <= a <= b) or not (2 <= K <= 255):
        raise ValueError("need 1 <= a <= b and 2 <= K <= 255")
    L = b - a + 1
    off = array("I", bytes(4 * L))
    tst = bytearray(L)
    hi = b + gap_allowance(b, K)
    primes = primes_between(a + 1, hi)
    wilson = sum(1 for p in primes if p <= b + 1)
    active, left, nxt = [], [], a
    small = 1 << 31
    for p in primes:
        while nxt < p and nxt <= b:
            active.append(nxt)
            nxt += 1
        if not active:
            if nxt > b:
                break
            continue
        pm1 = p - 1
        half = pm1 >> 1
        use_pow = p < small
        f, m, keep = 1, 0, []
        for n in reversed(active):                    # largest n first: (p-1-n)! grows one factor at a time
            t = pm1 - n
            while m < t:
                m += 1
                f = f * m % p
            x = f * (f + 1 if n & 1 else f - 1) % p   # c (c + s), s = (-1)^(n+1)
            i = n - a
            c = tst[i] + 1
            tst[i] = c
            if x and (pow(x, half, p) == pm1 if use_pow else jacobi(x, p) == -1):
                off[i] = p - n
            elif c >= K:
                left.append(n)
            else:
                keep.append(n)
        keep.reverse()
        active = keep
    if nxt <= b:
        raise RuntimeError("no prime found above part of the range: widen gap_allowance")
    for n in active:                                  # primes ran out (only if gap_allowance were too small)
        i = n - a
        p = hi
        while tst[i] < K:
            p += 1
            if not (p & 1 and is_prime(p)):
                continue
            tst[i] += 1
            if _witness_direct(n, p):
                off[i] = p - n
                break
        else:
            left.append(n)
    left.sort()
    return off, tst, left, wilson


def _witness_direct(n, p):
    """((n!+1) | p) = -1 for a prime p > n, by the reflection with (p-1-n)! computed from scratch."""
    c = 1
    for i in range(2, p - n):
        c = c * i % p
    return jacobi(c * (c + (1 if n & 1 else -1)) % p, p) == -1


def first_witness(n, K=255, start=None):
    """(p, tests) for a single n, any n < 3.3e24; (None, K) if no witness among K primes."""
    p = n if start is None else start
    t = 0
    while t < K:
        p += 1
        if p < 3 or not (p & 1) or not is_prime(p):
            continue
        t += 1
        if _witness_direct(n, p):
            return p, t
    return None, t


# ------------------------------------------------------------------ route N: naive, independent re-derivation
def _is_prime_b(n):
    """A second primality routine: odd trial division to 211, then the same deterministic strong-test bases, written
    differently (exponent loop over the bits of n-1)."""
    if n < 2:
        return False
    if n < 4:
        return True
    if not n & 1:
        return False
    q = 3
    while q <= 211:
        if n % q == 0:
            return n == q
        q += 2
    if n < 211 * 211:
        return True
    s = (n - 1) & -(n - 1)
    d = (n - 1) // s
    for a in MR_BASES:
        y = pow(a, d, n)
        if y in (1, n - 1):
            continue
        k = s
        while k > 2:
            y = y * y % n
            if y == n - 1:
                break
            k >>= 1
        else:
            return False
    return True


def naive_engine(a, b, K=K_DEFAULT):
    """Route N. Same output as wilson_engine (off, tst), computed independently: its own prime scan, (p-1-n)! from
    scratch for every test, and the symbol by the other algorithm (Jacobi below 2^31, Euler above)."""
    L = b - a + 1
    off = array("I", bytes(4 * L))
    tst = bytearray(L)
    ahead, scan = deque(), a + 1
    for n in range(a, b + 1):
        while ahead and ahead[0] <= n:
            ahead.popleft()
        scan = max(scan, n + 1)
        j, found = 0, 0
        while j < K:
            while len(ahead) <= j:
                q = scan
                scan += 1
                if q >= 3 and _is_prime_b(q):
                    ahead.append(q)
            p = ahead[j]
            j += 1
            c = 1
            for i in range(2, p - n):
                c = c * i % p
            x = c * (c + (1 if n & 1 else -1)) % p
            if x and (jacobi(x, p) == -1 if p < (1 << 31) else pow(x, (p - 1) >> 1, p) == p - 1):
                found = p - n
                break
        off[n - a] = found
        tst[n - a] = j
    return off, tst


# ------------------------------------------------------------------ route F: forward product (Berndt-Galway)
def _is_prime_td(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def forward_engine(N, count=40):
    """Route F on [1, N]: primes above N found by trial division, n! mod p multiplied up from 1, Jacobi symbol.
    Returns the set of n with a witness among the `count` primes."""
    P, q = [], N + 1
    while len(P) < count:
        if q > 2 and _is_prime_td(q):
            P.append(q)
        q += 1
    res = [1] * count
    killed = set()
    for n in range(1, N + 1):
        for j in range(count):
            res[j] = res[j] * n % P[j]
        for j in range(count):
            if jacobi(res[j] + 1, P[j]) == -1:
                killed.add(n)
                break
    return killed, P


# ------------------------------------------------------------------ exact check
def exact_square(n):
    t = factorial(n) + 1
    m = isqrt(t)
    return m * m == t, m


# ------------------------------------------------------------------ blocks, digests, certificates
def digest(off):
    a = array("I", off)
    if sys.byteorder == "big":
        a.byteswap()
    return hashlib.sha256(a.tobytes()).hexdigest()


def settle(left, K, exact_limit):
    out = []
    for n in left:
        if n <= exact_limit:
            sq, m = exact_square(n)
            out.append({"n": n, "status": "solution" if sq else "exact: not a square", "m": m if sq else None})
        else:
            p, t = first_witness(n, K=255)
            if p is None:
                out.append({"n": n, "status": "UNRESOLVED", "tests": t})
            elif t <= K:
                out.append({"n": n, "status": "INCONSISTENT: the engine missed this witness", "p": p})
            else:
                out.append({"n": n, "status": f"witness at prime {t}", "p": p})
    return out


def run_block(a, b, K=K_DEFAULT, exact_limit=EXACT_LIMIT):
    t0 = perf_counter()
    off, tst, left, wilson = wilson_engine(a, b, K)
    secs = perf_counter() - t0
    hist = Counter(tst)
    for n in left:
        hist[tst[n - a]] -= 1
    hist = {int(j): c for j, c in sorted(hist.items()) if c}
    top = max(tst)
    hardest = []
    for v in range(top, max(top - 2, 0), -1):
        i = tst.find(v)
        while i != -1 and len(hardest) < 8:
            hardest.append([a + i, v])
            i = tst.find(v, i + 1)
    return {"a": a, "b": b, "K": K, "count": b - a + 1, "eliminated": b - a + 1 - len(left),
            "survivors": settle(left, K, exact_limit), "tests_hist": hist, "wilson": wilson,
            "hardest": hardest, "digest": digest(off), "seconds": round(secs, 3), "version": VERSION}, off


def write_cert(path, a, b, K, off, survivors):
    head = {"format": "brocard-witness-cert-1", "a": a, "b": b, "K": K, "version": VERSION,
            "survivors": survivors, "digest": digest(off),
            "body": "uint32 little-endian, one per n = a..b: p - n for the witness prime p (0: survivor)"}
    data = array("I", off)
    if sys.byteorder == "big":
        data.byteswap()
    with gzip.open(path, "wb") as fh:
        fh.write(json.dumps(head).encode() + b"\n")
        fh.write(data.tobytes())


def verify_cert(path, exact_limit=EXACT_LIMIT, quiet=False):
    """Check a certificate witness by witness: p prime, ((n!+1)|p) = -1 by the reflection with (p-1-n)! computed from
    scratch and the Jacobi symbol; every n without a witness must be an exact solution. Returns (ok, message)."""
    with gzip.open(path, "rb") as fh:
        raw = fh.read()
    nl = raw.index(b"\n")
    head = json.loads(raw[:nl])
    body = array("I")
    body.frombytes(raw[nl + 1:])
    if sys.byteorder == "big":
        body.byteswap()
    a, b = head["a"], head["b"]
    if len(body) != b - a + 1:
        return False, f"body has {len(body)} entries, expected {b - a + 1}"
    cache, sols = {}, []
    for i, d in enumerate(body):
        n = a + i
        if d == 0:
            if n > exact_limit:
                return False, f"n = {n}: no witness and too large for an exact check"
            sq, m = exact_square(n)
            if not sq:
                return False, f"n = {n}: no witness and n!+1 is not a square"
            sols.append((n, m))
            continue
        p = n + d
        pr = cache.get(p)
        if pr is None:
            pr = cache[p] = (p & 1 == 1) and _is_prime_b(p)
        if not pr:
            return False, f"n = {n}: claimed witness {p} is not an odd prime"
        if not _witness_direct(n, p):
            return False, f"n = {n}: {p} is not a witness ((n!+1)|p) != -1"
    return True, f"certificate verified: every n in [{a}, {b}] has a witness, except the solutions {sols}"


# ------------------------------------------------------------------ hunt log
def parse_num(s):
    """An integer written with digits, _, commas, e-notation (1e15) and the operators + - * ** ( ): 10**15-10**6."""
    import ast
    s = str(s).strip().replace("_", "").replace(",", "").replace(" ", "").replace("^", "**")
    if not s:
        raise ValueError("no number given")
    s = __import__("re").sub(r"(\d+)[eE](\d+)", r"(\1*10**\2)", s)

    def ev(node):
        if isinstance(node, ast.Expression):
            return ev(node.body)
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return node.value
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            v = ev(node.operand)
            return -v if isinstance(node.op, ast.USub) else v
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Pow)):
            x, y = ev(node.left), ev(node.right)
            if isinstance(node.op, ast.Pow):
                if not 0 <= y <= 200:
                    raise ValueError("exponent out of range")
                return x ** y
            return x + y if isinstance(node.op, ast.Add) else x - y if isinstance(node.op, ast.Sub) else x * y
        raise ValueError(f"cannot read the number {s!r}")
    try:
        tree = ast.parse(s, mode="eval")
    except SyntaxError:
        raise ValueError(f"cannot read the number {s!r}; write it like 1000000, 10**15, 10^15 or 1e15")
    return ev(tree)


def check_range(a, b, max_len=None, what="range"):
    """Raise ValueError with a plain explanation unless 1 <= a <= b, b is inside the proven primality range, and the
    range is not longer than max_len."""
    if a < 1:
        raise ValueError("the start must be at least 1")
    if b < a:
        raise ValueError(f"the end ({b:,}) is below the start ({a:,})")
    if b + gap_allowance(b, K_DEFAULT) >= MR_LIMIT:
        raise ValueError("n must stay below about 3.3 x 10^24: above that the primality test is no longer proven "
                         "(Sorenson-Webster). Choose an end below 3 * 10**24.")
    if max_len is not None and b - a + 1 > max_len:
        raise ValueError(f"that {what} has {b - a + 1:,} values of n; the most allowed here is {max_len:,}. "
                         f"A range is the values from start to end, not an exponent: 10**8 to 10**99 would be "
                         f"about 10^99 values. Use 'extend the search' or a hunt for long stretches.")
    return True


def measure_rate(at=FRONTIER, size=20000):
    """Values of n per second on this machine, timed on a short block at height `at` (one worker)."""
    t0 = perf_counter()
    run_block(at, at + size - 1)
    return size / max(perf_counter() - t0, 1e-6)


def duration(seconds):
    if seconds < 90:
        return f"{seconds:.0f} s"
    if seconds < 5400:
        return f"{seconds / 60:.0f} min"
    if seconds < 172800:
        return f"{seconds / 3600:.1f} h"
    return f"{seconds / 86400:.1f} days"


def read_log(path):
    rows = []
    if os.path.exists(path):
        with open(path) as fh:
            for line in fh:
                line = line.strip()
                if line:
                    rows.append(json.loads(line))
    return rows


def _block_job(args):
    a, b, K, exact_limit = args
    return run_block(a, b, K, exact_limit)[0]


def hunt(a, b, log, block=1_000_000, K=K_DEFAULT, workers=1, exact_limit=EXACT_LIMIT):
    check_range(a, b, HUNT_MAX, "hunt")
    if block < 1:
        raise ValueError("the block size must be at least 1")
    done = {(r["a"], r["b"]) for r in read_log(log)}
    jobs = [(x, min(x + block - 1, b), K, exact_limit) for x in range(a, b + 1, block)]
    todo = [j for j in jobs if (j[0], j[1]) not in done]
    print(f"hunt [{a}, {b}] in {len(jobs)} blocks of {block}: {len(jobs) - len(todo)} already in {log}, "
          f"{len(todo)} to run, {workers} worker(s)")
    t0 = perf_counter()
    if workers > 1:
        import multiprocessing as mp
        pool = mp.Pool(workers)
        results = pool.imap(_block_job, todo)
    else:
        pool, results = None, map(_block_job, todo)
    count = 0
    total = sum(j[1] - j[0] + 1 for j in todo)
    try:
        for r in results:
            with open(log, "a") as fh:
                fh.write(json.dumps(r) + "\n")
            count += r["count"]
            sv = [s for s in r["survivors"] if s["status"] != "solution"]
            sol = [(s["n"], s["m"]) for s in r["survivors"] if s["status"] == "solution"]
            rate = count / (perf_counter() - t0)
            left = (total - count) / rate if rate > 0 else 0
            print(f"  [{r['a']}, {r['b']}]  eliminated {r['eliminated']}/{r['count']}  hardest n={r['hardest'][0][0]} "
                  f"({r['hardest'][0][1]} primes)  {r['seconds']}s  {rate:,.0f} n/s  {100 * count / total:.0f}% done, "
                  f"about {duration(left)} left"
                  + (f"  SOLUTIONS {sol}" if sol else "") + (f"  ** SURVIVORS {sv} **" if sv else ""), flush=True)
    except KeyboardInterrupt:
        print(f"\nStopped. {count:,} values were finished and are saved in {log}. "
              f"Run the same hunt again (or 'extend the search' with the same log) to continue.")
    finally:
        if pool:
            pool.terminate()
            pool.join()
    return report(log)


def chi2_sf(x, k):
    """P(chi^2_k > x), regularized upper incomplete gamma Q(k/2, x/2)."""
    a, z = k / 2.0, x / 2.0
    if z <= 0:
        return 1.0
    lg = math.lgamma(a)
    if z < a + 1:
        s, term, ap = 1.0 / a, 1.0 / a, a
        for _ in range(10000):
            ap += 1
            term *= z / ap
            s += term
            if abs(term) < abs(s) * 1e-15:
                break
        return max(0.0, 1.0 - s * math.exp(-z + a * math.log(z) - lg))
    b, c, d = z + 1 - a, 1e300, 1 / (z + 1 - a)
    h = d
    for i in range(1, 10000):
        an = -i * (i - a)
        b += 2
        d = an * d + b
        d = 1e-300 if abs(d) < 1e-300 else d
        c = b + an / c
        c = 1e-300 if abs(c) < 1e-300 else c
        d = 1 / d
        h *= d * c
        if abs(d * c - 1) < 1e-15:
            break
    return math.exp(-z + a * math.log(z) - lg) * h


def census(hist, n_total, wilson):
    """Compare the number of primes needed per n with the coin-flip model: each prime above n is a witness with
    probability 1/2, except p = n+1 (Wilson), which never is. Returns (rows, chi2, dof, pvalue)."""
    norm = n_total - wilson
    exp_ = {}
    kmax = max(hist) if hist else 1
    for k in range(1, kmax + 1):
        exp_[k] = norm * 0.5 ** k + (wilson * 0.5 ** (k - 1) if k >= 2 else 0.0)
    rows, chi, dof, pool_o, pool_e = [], 0.0, 0, 0, 0.0
    for k in range(1, kmax + 1):
        o, e = hist.get(k, 0), exp_[k]
        rows.append((k, o, e))
        pool_o += o
        pool_e += e
        if pool_e >= 20 or k == kmax:
            if pool_e > 0:
                chi += (pool_o - pool_e) ** 2 / pool_e
                dof += 1
            pool_o, pool_e = 0, 0.0
    dof = max(dof - 1, 1)
    return rows, chi, dof, chi2_sf(chi, dof)


def report(log):
    if not os.path.exists(log):
        print(f"no log file called {log} here (the log is written in the folder the hunter runs from)")
        return None
    rows = read_log(log)
    if not rows:
        print("empty log")
        return None
    rows.sort(key=lambda r: r["a"])
    spans, cur = [], [rows[0]["a"], rows[0]["b"]]
    for r in rows[1:]:
        if r["a"] <= cur[1] + 1:
            cur[1] = max(cur[1], r["b"])
        else:
            spans.append(tuple(cur))
            cur = [r["a"], r["b"]]
    spans.append(tuple(cur))
    total = sum(r["count"] for r in rows)
    hist, wilson = Counter(), 0
    for r in rows:
        hist.update({int(k): v for k, v in r["tests_hist"].items()})
        wilson += r["wilson"]
    sols = sorted({(s["n"], s["m"]) for r in rows for s in r["survivors"] if s["status"] == "solution"})
    unres = [s for r in rows for s in r["survivors"] if s["status"] != "solution"]
    hardest = heapq.nlargest(5, (h for r in rows for h in r["hardest"]), key=lambda h: h[1])
    secs = sum(r["seconds"] for r in rows)
    eliminated = sum(r["eliminated"] for r in rows)
    print(f"\nREPORT {log}")
    print(f"  coverage: {', '.join(f'[{x}, {y}]' for x, y in spans)}  ({total:,} values of n, {len(rows)} blocks)")
    print(f"  eliminated by a witness: {eliminated:,}")
    print(f"  solutions (exact identity): {sols if sols else 'none'}")
    print(f"  other survivors: {unres if unres else 'none'}")
    print(f"  hardest n (most primes before a witness): {hardest}")
    tests = sum(k * v for k, v in hist.items())
    print(f"  primes tried per eliminated n: {tests / max(eliminated, 1):.4f}   engine time {secs:,.1f} s "
          f"({total / max(secs, 1e-9):,.0f} n/s per worker)")
    rws, chi, dof, pv = census(dict(hist), eliminated, wilson)
    print(f"  witness census vs coin-flip model (n+1 prime: {wilson:,} of {total:,}): chi^2 = {chi:.2f} on {dof} dof, "
          f"p = {pv:.3f}")
    for k, o, e in rws[:12]:
        print(f"    needed {k:2d} prime(s): {o:>12,}   model {e:>14,.1f}")
    if not unres:
        print(f"  CONCLUSION: no solution of n!+1 = m^2 in {', '.join(f'[{x}, {y}]' for x, y in spans)}"
              + (f" other than {sols}" if sols else "") + ". Nothing is claimed outside these intervals.")
    else:
        print("  CONCLUSION: unresolved survivors present; see above.")
    return {"spans": spans, "total": total, "solutions": sols, "unresolved": unres, "hist": dict(hist),
            "wilson": wilson, "chi2": chi, "dof": dof, "p": pv, "hardest": hardest}


def _verify_job(r):
    t0 = perf_counter()
    off, _ = naive_engine(r["a"], r["b"], r["K"])
    return r["a"], r["b"], digest(off) == r["digest"], perf_counter() - t0


def verify_log(log, sample=None, seed=2026, workers=1):
    """Re-derive blocks of a hunt log with route N and compare digests (all blocks, or a random sample)."""
    rows = sorted(read_log(log), key=lambda r: r["a"])
    if sample is not None and sample < len(rows):
        rows = sorted(random.Random(seed).sample(rows, sample), key=lambda r: r["a"])
    pool = None
    if workers > 1:
        import multiprocessing as mp
        pool = mp.Pool(workers)
        results = pool.imap(_verify_job, rows)
    else:
        results = map(_verify_job, rows)
    bad = 0
    try:
        for a, b, ok, secs in results:
            bad += not ok
            print(f"  [{a}, {b}]  route N digest {'matches' if ok else 'DIFFERS'}  ({secs:.1f}s)", flush=True)
    finally:
        if pool:
            pool.close()
            pool.join()
    print(f"verify-log: {len(rows) - bad}/{len(rows)} blocks re-derived identically by route N")
    return bad == 0


# ------------------------------------------------------------------ Pell diagnostic (small n)
def kernel(n):
    K = S = 1
    for p in SMALL_PRIMES:
        if p > n:
            break
        e, q = 0, p
        while q <= n:
            e += n // q
            q *= p
        K *= p ** (e % 2)
        S *= p ** (e // 2)
    return K, S


def least_unit(D):
    a0 = isqrt(D)
    m, d, a = 0, 1, a0
    p0, p, q0, q = 1, a0, 0, 1
    while p * p - D * q * q not in (1, -1):
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d
        p0, p = p, a * p + p0
        q0, q = q, a * q + q0
    return p, q, p * p - D * q * q


def pell_row(n, quiet=False):
    """The Brocard-Pell dictionary for one n (3 <= n <= 20) beside the sieve witness. Lemma 44.3: if p > n is a witness,
    then the Pell unit X + Y sqrt(n!) has Y != +-1 (mod p) (else X^2 = n!+1 mod p). Returns the row as a dict."""
    if not 3 <= n <= 20:
        raise ValueError("--pell needs 3 <= n <= 20 (the Pell unit of n! is computed exactly)")
    N = factorial(n)
    K, S = kernel(n)
    u, v, nrm = least_unit(K)
    U, V, k = u, v, 1
    while V % S:
        U, V, k = U * u + K * V * v, U * v + V * u, k + 1
    X, Y = U, V // S
    x2, y2, n2 = least_unit(N)
    if n2 == -1:
        x2, y2 = x2 * x2 + N * y2 * y2, 2 * x2 * y2
    p, t = first_witness(n, K=64)
    row = {"n": n, "K": K, "S": S, "eps": (u, v, nrm), "k": k, "Y_digits": len(str(Y)), "brocard": Y == 1,
           "unit_matches_cf": (X, Y) == (x2, y2), "witness": p, "witness_index": t,
           "Y_mod_p": None if p is None else Y % p}
    row["lemma_44_3"] = (p is None) or (Y % p not in (1, p - 1))
    if not quiet:
        print(f"n = {n}:  n! = S^2 K with S = {S}, K = {K};  eps_K = {u} + {v} sqrt({K}), norm {nrm:+d}")
        print(f"  conductor index k = {k};  Pell unit of n! = eps_K^k (checked against the continued fraction: "
              f"{row['unit_matches_cf']});  Y has {row['Y_digits']} digit(s)")
        if row["brocard"]:
            print(f"  Y = 1: Brocard solution, m = {X}  (Theorem 2.1(3); no witness among 64 primes: {p is None})")
        else:
            print(f"  Y > 1: not Brocard.  Sieve witness p = {p} (prime no. {t} above n);  Y mod p = {Y % p}, "
                  f"not +-1 as Lemma 44.3 requires: {row['lemma_44_3']}")
    return row


# ------------------------------------------------------------------ self-test
def selftest(quick=False):
    ok = True

    def check(label, got, want=True):
        nonlocal ok
        good = got == want
        ok &= good
        print(f"[{'PASS' if good else 'FAIL'}] {label}" + ("" if good else f"\n       found:    {got!r}\n       expected: {want!r}"),
              flush=True)

    with open(__file__, "rb") as fh:
        sha = hashlib.sha256(fh.read()).hexdigest()
    print(f"brocard_hunter.py {VERSION}  python {platform.python_version()}  {platform.system()}  sha256 {sha[:16]}\n")

    print("44.0 the tools")
    lim = 200_000
    check(f"is_prime and _is_prime_b agree with trial division for every n < {lim}",
          [n for n in range(lim) if not (is_prime(n) == _is_prime_b(n) == _is_prime_td(n))], [])
    spsp = [2047, 1373653, 25326001, 3215031751, 2152302898747, 3474749660383, 341550071728321,
            3825123056546413051, 318665857834031151167461, 561, 41041, 825265, 321197185]
    check("strong pseudoprimes to the first 1..12 prime bases and Carmichael numbers are rejected by both routes",
          [x for x in spsp if is_prime(x) or _is_prime_b(x)], [])
    check("known primes accepted: 2^31-1, 2^61-1, 10^15+37, 10^20+39, 10^24+7",
          [is_prime(x) and _is_prime_b(x) for x in (2**31 - 1, 2**61 - 1, 10**15 + 37, 10**20 + 39, 10**24 + 7)], [True] * 5)
    try:
        is_prime(MR_LIMIT)
        refused = False
    except ValueError:
        refused = True
    check("is_prime refuses n >= psi_13 = 3317044064679887385961981 (a strong pseudoprime to all 13 bases)", refused)
    seg = primes_between(10**12, 10**12 + 20000)
    check("primes_between agrees with is_prime on [10^12, 10^12+20000] and [10^15, 10^15+5000]",
          (seg == [x for x in range(10**12, 10**12 + 20001) if is_prime(x)],
           primes_between(10**15, 10**15 + 5000) == [x for x in range(10**15, 10**15 + 5001) if is_prime(x)]), (True, True))
    rng = random.Random(44)
    bad = 0
    for p in [x for x in range(3, 3000) if is_prime(x)] + [10**9 + 7, 10**15 + 37, 2**61 - 1, 10**20 + 39]:
        for _ in range(60):
            x = rng.randrange(p)
            e = pow(x, (p - 1) // 2, p)
            bad += jacobi(x, p) != (0 if x == 0 else (1 if e == 1 else -1))
    check("Jacobi symbol equals Euler's criterion on 25,000+ random residues, primes 3 .. 2^61-1 and 10^20+39", bad, 0)
    check("Jacobi symbol at composite moduli: (2|15) = 1 though 2 is not a square mod 15; (7|15) = -1",
          (jacobi(2, 15), jacobi(7, 15)), (1, -1))
    bad = []
    for p in [x for x in range(3, 1500) if is_prime(x)]:
        fwd, f = [1] * p, 1
        for n in range(1, p):
            f = f * n % p
            fwd[n] = f
        g = 1
        for m in range(p):
            g = g * m % p if m else 1
            n = p - 1 - m
            if fwd[n] != (-1) ** (n + 1) * pow(g, -1, p) % p:
                bad.append((p, n))
    check("Wilson reflection n! = (-1)^(n+1) / (p-1-n)! (mod p) for every odd prime p < 1500 and every 0 <= n < p", bad, [])
    A = [factorial(m) * (factorial(m) - (-1) ** m) for m in range(60)]
    bad = []
    for p in [x for x in range(3, 3000) if is_prime(x)]:
        f = [1] * p
        for n in range(1, p):
            f[n] = f[n - 1] * n % p
        for m in range(min(p, 60)):
            n = p - 1 - m
            if jacobi(f[n] + 1, p) != jacobi(A[m], p):
                bad.append((p, m))
    check("Remark 44.6.2: ((n!+1) | p) = (A_m | p) with m = p-1-n and A_m = m!(m! - (-1)^m), for every odd prime "
          "p < 3000 and m < 60 (n! computed directly)", bad, [])

    print("\n44.1 the engine against three independent routes")
    N1 = 20000
    off, tst, left, wil = wilson_engine(1, N1)
    sv = settle(left, K_DEFAULT, EXACT_LIMIT)
    check(f"route W on [1, {N1}]: survivors after {K_DEFAULT} primes are exactly 4, 5, 7, and each is an exact solution",
          [(s["n"], s["status"], s["m"]) for s in sv], [(4, "solution", 5), (5, "solution", 11), (7, "solution", 71)])
    killed, P = forward_engine(N1)
    check(f"route F (forward product, 40 primes above {N1}, as Berndt-Galway): kills exactly the same n",
          (set(range(1, N1 + 1)) - killed, killed == {n for n in range(1, N1 + 1) if off[n - 1]}), ({4, 5, 7}, True))
    D = 3000
    bad = []
    f = 1
    for n in range(1, D + 1):
        f *= n
        if off[n - 1]:
            p = n + off[n - 1]
            if jacobi(f % p + 1, p) != -1:
                bad.append(n)
    check(f"route D: every witness for n <= {D} re-checked from n! itself (no Wilson, no primality test needed)", bad, [])
    heights = [1, 10**6, 10**9 + 7, 10**12, 10**15 - 1000, 10**18, 10**20, 10**24]
    spans = [3000, 2000, 2000, 2000, 2000, 1500, 1000, 500] if not quick else [500] * 8
    bad = []
    for h, s in zip(heights, spans):
        o1, t1, l1, _ = wilson_engine(h, h + s - 1)
        o2, t2 = naive_engine(h, h + s - 1)
        if o1 != o2 or t1 != t2:
            bad.append(h)
    check("route N reproduces every witness and every count of primes tried, windows at 1, 10^6, 10^9, 10^12, "
          "10^15, 10^18, 10^20, 10^24", bad, [])
    o1, _, _, _ = wilson_engine(10**15 - 1000, 10**15 + 999, K=6)
    o2, _ = naive_engine(10**15 - 1000, 10**15 + 999, K=6)
    check("with K = 6 the survivors appear (2^-6 of the window) and both routes agree on them",
          (o1 == o2, 10 < sum(1 for d in o1 if d == 0) < 80), (True, True))
    bad = []
    for n in rng.sample(range(10**15, 10**15 + 10**6), 40) + [10**20 + 1, 2**64, 10**24 + 5]:
        p, t = first_witness(n)
        q, _ = first_witness(n, K=t)
        bad += [] if (p == q and p is not None) else [n]
    check("first_witness (one n at a time) is consistent at random n near 10^15 and at 10^20, 2^64, 10^24", bad, [])

    print("\n44.2 certificates, digests, and the failure path")
    import tempfile
    fd, tmp = tempfile.mkstemp(suffix=".cert.gz")
    os.close(fd)
    r, off = run_block(1, 5000)
    write_cert(tmp, 1, 5000, K_DEFAULT, off, r["survivors"])
    check("certificate for [1, 5000] verifies (every witness re-checked; 4, 5, 7 exact)", verify_cert(tmp)[0])
    off2 = array("I", off)
    off2[999] = off2[999] + 2 if off2[999] != 2 else 4        # n = 1000: point at another integer
    write_cert(tmp, 1, 5000, K_DEFAULT, off2, r["survivors"])
    res = verify_cert(tmp)
    check("a certificate with one altered witness (n = 1000) is rejected, naming n = 1000",
          (res[0], "n = 1000" in res[1]), (False, True))
    r2, off3 = run_block(10**15 - 2000, 10**15 + 2000)
    write_cert(tmp, 10**15 - 2000, 10**15 + 2000, K_DEFAULT, off3, r2["survivors"])
    check("certificate for [10^15 - 2000, 10^15 + 2000] verifies", verify_cert(tmp)[0])
    off3[17] = 0
    write_cert(tmp, 10**15 - 2000, 10**15 + 2000, K_DEFAULT, off3, r2["survivors"])
    check("a removed witness at n near 10^15 is rejected (too large for an exact check)", verify_cert(tmp)[0], False)
    os.remove(tmp)
    check("block digest of route W equals the digest of route N, [10^15, 10^15 + 3000]",
          run_block(10**15, 10**15 + 3000)[0]["digest"] == digest(naive_engine(10**15, 10**15 + 3000)[0]))

    print("\n44.3 the Pell layer: a witness p gives Y != +-1 (mod p) for the Pell unit X + Y sqrt(n!)")
    rows = [pell_row(n, quiet=True) for n in range(3, 21)]
    check("3 <= n <= 20: eps_K^k equals the continued-fraction unit of n!; Brocard exactly at 4, 5, 7; "
          "Lemma 44.3 holds at every other n",
          ([r["n"] for r in rows if not r["unit_matches_cf"]], [r["n"] for r in rows if r["brocard"]],
           [r["n"] for r in rows if not r["lemma_44_3"]]), ([], [4, 5, 7], []))
    check("the Brocard n have no witness among 64 primes; every other n has one",
          ([r["n"] for r in rows if r["witness"] is None]), [4, 5, 7])

    print("\ninput handling (44.2)")
    check("numbers can be written 10**15, 10^15, 1e15, 1,000,000,000,000,000 or 10**15+10**8",
          [parse_num(x) for x in ("10**15", "10^15", "1e15", "1,000,000,000,000,000", "10**15+10**8")],
          [10**15] * 4 + [FRONTIER])

    def refused(a, b, m):
        try:
            check_range(a, b, m)
            return None
        except ValueError as e:
            return str(e)[:40]
    check("a range from 10**8 to 10**99 is refused with an explanation (it is far above 3 x 10^24), and so is a "
          "menu range longer than 10^7; a sensible range is accepted",
          (refused(10**8, 10**99, MENU_RANGE_MAX) is not None, refused(1, 10**8, MENU_RANGE_MAX) is not None,
           refused(FRONTIER, FRONTIER + 10**6, MENU_RANGE_MAX)), (True, True, None))
    check("the record's frontier is 10^15 + 10^8 (Computation 44.5 ends at 10^15 + 10^8 - 1)", FRONTIER, 10**15 + 10**8)

    print("\nCERTIFIED: brocard_hunter self-test" if ok else "\nNOT CERTIFIED")
    return ok


# ------------------------------------------------------------------ interface
def range_cmd(a, b, K, cert, max_len=RANGE_MAX):
    check_range(a, b, max_len)
    t0 = perf_counter()
    r, off = run_block(a, b, K)
    dt = perf_counter() - t0
    sols = [(s["n"], s["m"]) for s in r["survivors"] if s["status"] == "solution"]
    other = [s for s in r["survivors"] if s["status"] != "solution"]
    print(f"[{a}, {b}]: {r['count']:,} values of n, {r['eliminated']:,} eliminated by a witness, {dt:.2f}s "
          f"({r['count'] / dt:,.0f} n/s)")
    print(f"  solutions: {sols if sols else 'none'}   other survivors: {other if other else 'none'}")
    print(f"  hardest n: {r['hardest'][:3]}   primes tried per n: {r['tests_hist']}")
    print(f"  digest {r['digest']}")
    if cert:
        write_cert(cert, a, b, K, off, r["survivors"])
        print(f"  certificate written to {cert}")
    return r


MENU = """
Brocard hunter: n! + 1 = m^2      (version {v})

Already searched: every n up to 10^15 (Epstein-Glickman 2020), and on to 10^15 + 10^8 (this record).
Nothing found except n = 4, 5, 7.

  1  extend the search      picks up where the search stops; you only choose how many values
  2  check a small range    up to 10 million values, from a start to an end
  3  check one n            any n up to 3 x 10^24
  4  hunt a range you pick  saved as it goes; stop and resume any time
  5  report on a log        coverage, hardest n, survivors
  6  self-test              about a minute; checks the engine against three other methods
  7  Pell row               for 3 <= n <= 20
  0  help                   how to write numbers and choose ranges
  q  quit
"""

HELP = """
WRITING NUMBERS. Any of: 1000000, 1,000,000, 1_000_000, 10**6, 10^6, 1e6. Sums work too: 10**15+10**8.

RANGES ARE START AND END, NOT EXPONENTS. 'from 10**8 to 10**99' asks for every n between them, about 10^99 values:
no computer can do that. A range of a million values takes seconds; a billion takes hours on a phone.

WHERE TO SEARCH. Everything up to 10^15 + 10^8 has already been checked. Searching there only re-checks it
(fine for testing). New ground starts at 10^15 + 10^8 = 1000000100000000; option 1 starts there for you.

SIZES. n can go up to about 3 x 10^24; above that the primality test is no longer proven. The cost per n hardly
depends on how big n is, so a window at 10^20 takes about as long as one at 10^15.

WHAT A RESULT MEANS. 'eliminated' means a prime was found that proves n!+1 is not a square. A 'survivor' is an n
with no such prime among the first 48 above it: it is reported, never discarded (none has ever appeared).

LOGS. Options 1 and 4 write a log file (one line per block) in the folder the hunter runs from. Keep it: it is the
proof of what was searched, and it can be re-checked independently (--verify-log on a computer).
"""


def ask(prompt, default=None):
    s = input(prompt + (f" [{default}]" if default is not None else "") + ": ").strip()
    return s if s else ("" if default is None else str(default))


def ask_num(prompt, default=None):
    while True:
        try:
            return parse_num(ask(prompt, default))
        except ValueError as e:
            print(f"  {e}")


def ask_range(max_len, what="range"):
    while True:
        a = ask_num("from n =")
        b = ask_num("to n =")
        try:
            check_range(a, b, max_len, what)
            if b < FRONTIER:
                print("  (this range is already searched; the run re-checks it)")
            return a, b
        except ValueError as e:
            print(f"  {e}\n  Try again.")


def coverage_end(log):
    """The first n after the stretch of the log that starts at or before FRONTIER, or FRONTIER if there is none."""
    rows = sorted(read_log(log), key=lambda r: r["a"])
    nxt = FRONTIER
    for r in rows:
        if r["a"] <= nxt <= r["b"] + 1:
            nxt = max(nxt, r["b"] + 1)
    return nxt


def extend_cmd():
    log = ask("log file", "extend.jsonl")
    start = coverage_end(log)
    if start > FRONTIER:
        print(f"  {log} already reaches n = {start - 1:,}. Continuing from n = {start:,}.")
    else:
        print(f"  Starting at the end of the recorded search, n = {start:,} (10^15 + 10^8).")
    print("  Measuring this device's speed ...", end=" ", flush=True)
    rate = measure_rate(start)
    print(f"about {rate:,.0f} values per second.")
    print("  How many values? For example:")
    for v in (10**6, 10**7, 10**8):
        print(f"    {v:>11,}  about {duration(v / rate)}")
    count = ask_num("values", "1e6")
    if count < 1:
        print("  nothing to do")
        return
    b = start + count - 1
    try:
        check_range(start, b, HUNT_MAX, "extension")
    except ValueError as e:
        print(f"  {e}")
        return
    block = 10**6 if rate >= 50_000 else 10**5
    print(f"  Searching [{start:,}, {b:,}] in blocks of {block:,}. Stop any time (the stop button, or Ctrl+C);"
          f" finished blocks are kept, and choosing 1 again with the same log continues.")
    hunt(start, b, log, block=block)
    print(f"\n  Saved in {log}. Send that file to have it checked and added to the record.")


def hunt_cmd():
    a, b = ask_range(HUNT_MAX, "hunt")
    log = ask("log file", "hunt.jsonl")
    rate = measure_rate(min(max(a, 10**6), b))
    print(f"  {b - a + 1:,} values at about {rate:,.0f} per second: about {duration((b - a + 1) / rate)}.")
    if ask("start? y/n", "y").lower().startswith("y"):
        block = parse_num(ask("block size", "1e6" if rate >= 50_000 else "1e5"))
        hunt(a, b, log, block=block)


def menu():
    while True:
        print(MENU.format(v=VERSION))
        try:
            c = input("choose: ").strip().lower()
        except EOFError:
            return
        try:
            if c in ("q", "quit", "exit", ""):
                return
            elif c == "0":
                print(HELP)
            elif c == "1":
                extend_cmd()
            elif c == "2":
                a, b = ask_range(MENU_RANGE_MAX)
                range_cmd(a, b, K_DEFAULT, None, max_len=MENU_RANGE_MAX)
            elif c == "3":
                while True:
                    n = ask_num("n =")
                    if 1 <= n < MR_LIMIT // 2:
                        break
                    print("  n must be between 1 and about 1.6 x 10^24")
                p, t = first_witness(n)
                print(f"n = {n}: " + (f"witness p = {p} (prime no. {t} above n, p - n = {p - n}): n!+1 is not a square"
                                      if p else f"no witness among {t} primes"
                                      + (f"; exact: {exact_square(n)}" if n <= EXACT_LIMIT else "")))
            elif c == "4":
                hunt_cmd()
            elif c == "5":
                report(ask("log file", "extend.jsonl"))
            elif c == "6":
                selftest()
            elif c == "7":
                n = ask_num("n =")
                if 3 <= n <= 20:
                    pell_row(n)
                else:
                    print("  the Pell row needs 3 <= n <= 20")
            else:
                print("  choose one of 0-7, or q to quit")
        except KeyboardInterrupt:
            print("\n  stopped")
        except ValueError as e:
            print(f"  {e}")
        except EOFError:
            return


def main():
    if len(sys.argv) == 1:
        return menu()
    ap = argparse.ArgumentParser(description="Brocard hunter: n! + 1 = m^2", formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--quick", action="store_true", help="smaller windows in --selftest")
    ap.add_argument("--range", nargs=2, metavar=("A", "B"))
    ap.add_argument("--cert", metavar="FILE")
    ap.add_argument("--hunt", nargs=2, metavar=("A", "B"))
    ap.add_argument("--log", default="hunt.jsonl")
    ap.add_argument("--block", default="1000000")
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--K", type=int, default=K_DEFAULT)
    ap.add_argument("--report", metavar="LOG")
    ap.add_argument("--verify-log", metavar="LOG")
    ap.add_argument("--sample", type=int)
    ap.add_argument("--verify-cert", metavar="FILE")
    ap.add_argument("--at", metavar="N")
    ap.add_argument("--pell", type=int, metavar="N")
    g = ap.parse_args()
    if g.selftest:
        sys.exit(0 if selftest(g.quick) else 1)
    try:
        if g.range:
            range_cmd(parse_num(g.range[0]), parse_num(g.range[1]), g.K, g.cert)
        if g.hunt:
            hunt(parse_num(g.hunt[0]), parse_num(g.hunt[1]), g.log, parse_num(g.block), g.K, g.workers)
    except ValueError as e:
        print(f"error: {e}")
        sys.exit(2)
    if g.report:
        report(g.report)
    if g.verify_log:
        sys.exit(0 if verify_log(g.verify_log, g.sample, workers=g.workers) else 1)
    if g.verify_cert:
        ok, msg = verify_cert(g.verify_cert)
        print(msg)
        sys.exit(0 if ok else 1)
    if g.at:
        n = parse_num(g.at)
        t0 = perf_counter()
        p, t = first_witness(n)
        print(f"n = {n}: " + (f"witness p = {p} (prime no. {t} above n, p - n = {p - n})" if p else f"no witness among {t} primes")
              + f"  [{perf_counter() - t0:.3f}s]")
    if g.pell is not None:
        pell_row(g.pell)


if __name__ == "__main__":
    main()
