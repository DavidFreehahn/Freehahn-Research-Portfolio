"""Build shift-perturbation-lab-fixed.html from the original page by exact text replacements (Open 60.7(1)).

Fixes the four faults of Correction 60.5.5:
  1. an orbit reaching 1 was labelled "Fixed: 1" (f(1) = 0);
  2. iterated mode stopped at 0 or 1 before applying the shift, so x -> f(x + c) was never followed through 0 and 1;
  3. orbits longer than 90 steps (or above 10^12) were labelled as fixed points;
  4. factorize() was exact only below 250000^2, and Number arithmetic only below 2^53, while shifted orbits reach 6.5e17.
The engine now runs in BigInt: trial division by the sieve primes, Miller-Rabin with the prime bases 2..41 (deterministic
below 3.3e24; larger values are flagged on the page) and Pollard-Brent. Every orbit is followed until a value repeats; a
step cap of 10,000 is reported as "Unresolved", never as a fixed point. The zeta engines evaluate Definition 60.1 exactly
(the double-precision weights taken as exact dyadic rationals, then rounded half up) instead of summing in floating point.
Usage: python3 make_fixed_lab.py ORIGINAL.html OUT.html
"""
import sys

src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f'expected {count} occurrence(s), found {n}: {old[:70]!r}'
    s = s.replace(old, new)


# ---- 4. exact factoring in BigInt --------------------------------------------------------------------------------
rep('''      function factorize(n) {
        let rem = Math.trunc(n);
        const factors = [];
        for (let i = 0; i < primes.length; i++) {
          const p = primes[i];
          if (p * p > rem) break;
          while (rem % p === 0) {
            factors.push(p);
            rem = Math.floor(rem / p);
          }
        }
        if (rem > 1) factors.push(rem);
        return factors;
      }''', '''      // Exact arithmetic (Correction 60.5.5(4)): BigInt throughout, Miller-Rabin + Pollard-Brent above the sieve.
      const MR_BASES = [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n, 41n];
      const MR_EXACT_BELOW = 3317044064679887385961981n; // bases 2..41 are deterministic below this bound
      let inexactSeen = false;                            // set if a value at or above the bound was tested
      function modPow(b, e, m) {
        let r = 1n; b %= m;
        while (e > 0n) { if (e & 1n) r = (r * b) % m; b = (b * b) % m; e >>= 1n; }
        return r;
      }
      function isPrimeBig(n) {
        if (n < 2n) return false;
        if (n <= BigInt(SIEVE_MAX)) return isComposite[Number(n)] === 0;
        for (const p of MR_BASES) if (n % p === 0n) return n === p;
        if (n >= MR_EXACT_BELOW) inexactSeen = true;
        let d = n - 1n, r = 0;
        while ((d & 1n) === 0n) { d >>= 1n; r++; }
        outer: for (const a of MR_BASES) {
          let x = modPow(a, d, n);
          if (x === 1n || x === n - 1n) continue;
          for (let i = 1; i < r; i++) { x = (x * x) % n; if (x === n - 1n) continue outer; }
          return false;
        }
        return true;
      }
      function gcdBig(a, b) { while (b) { [a, b] = [b, a % b]; } return a < 0n ? -a : a; }
      let rngState = 20261207n;                           // fixed seed: the page is deterministic
      function rnd(n) { rngState = (rngState * 6364136223846793005n + 1442695040888963407n) & ((1n << 64n) - 1n); return rngState % n; }
      function pollardBrent(n) {
        if ((n & 1n) === 0n) return 2n;
        for (;;) {
          let y = rnd(n - 1n) + 1n, c = rnd(n - 1n) + 1n, m = 128n, g = 1n, r = 1n, q = 1n, x = 0n, ys = 0n;
          while (g === 1n) {
            x = y;
            for (let i = 0n; i < r; i++) y = (y * y + c) % n;
            let k = 0n;
            while (k < r && g === 1n) {
              ys = y;
              const lim = m < r - k ? m : r - k;
              for (let i = 0n; i < lim; i++) { y = (y * y + c) % n; q = (q * (x > y ? x - y : y - x)) % n; }
              g = gcdBig(q, n); k += m;
            }
            r *= 2n;
          }
          if (g === n) {
            g = 1n;
            while (g === 1n) { ys = (ys * ys + c) % n; g = gcdBig(x > ys ? x - ys : ys - x, n); }
          }
          if (g !== n) return g;
        }
      }
      function factorize(n) {
        let rem = BigInt(n);
        const factors = [];
        for (let i = 0; i < primes.length; i++) {
          if (primes[i] > 1000) break;             // the rest goes to Miller-Rabin and Pollard-Brent
          const p = BigInt(primes[i]);
          if (p * p > rem) break;
          while (rem % p === 0n) { factors.push(p); rem /= p; }
        }
        const stack = rem > 1n ? [rem] : [];
        while (stack.length) {
          const v = stack.pop();
          if (isPrimeBig(v)) { factors.push(v); continue; }
          const d = pollardBrent(v);
          stack.push(d, v / d);
        }
        return factors.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
      }
      const bigMax = (arr) => arr.reduce((a, b) => (b > a ? b : a));
      const bigMin = (arr) => arr.reduce((a, b) => (b < a ? b : a));
      // A double w is an exact dyadic rational; w * 2^60 is an exact integer for every weight used here (w >= 1).
      const SCALE_BITS = 60n;
      const SCALE = 1n << SCALE_BITS;
      const scaled = (w) => BigInt(w * 1152921504606846976);''')

# ---- the step: BigInt digits, exact sums ------------------------------------------------------------------------------
rep('''      function evalStep(m, engine) {
        if (m < 2) {
          return { input: m, factors: [m], isPrimeRegime: false, next: 0, formula: '0 (trivial)' };
        }
        const raw = factorize(m);
        const isPrimeRegime = raw.length === 1;
        const working = isPrimeRegime ? [raw[0], 1] : [...raw];
        const desc = [...working].sort((a, b) => b - a);
        const asc = [...working].sort((a, b) => a - b);
        const k = working.length;''', '''      function evalStep(m, engine) {
        m = BigInt(m);
        if (m < 2n) {
          return { input: m, factors: [m], isPrimeRegime: false, next: 0n, formula: `f(${m}) = 0 (Definition 60.1)` };
        }
        const raw = factorize(m);
        const isPrimeRegime = raw.length === 1;
        const working = isPrimeRegime ? [raw[0], 1n] : [...raw];
        const desc = [...working].sort((a, b) => (a < b ? 1 : a > b ? -1 : 0));
        const asc = [...working].sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
        const k = working.length;''')
rep('''          let sumBig = 0;
          let sumSmall = 0;
          for (let i = 0; i < k; i++) {
            const w = getPrimorial(k - 1 - i);
            sumBig += desc[i] * w;
            sumSmall += asc[i] * w;
          }
          const next = Math.abs(sumBig - sumSmall);''', '''          let sumBig = 0n;
          let sumSmall = 0n;
          for (let i = 0; i < k; i++) {
            const w = BigInt(getPrimorial(k - 1 - i));
            sumBig += desc[i] * w;
            sumSmall += asc[i] * w;
          }
          const next = sumBig >= sumSmall ? sumBig - sumSmall : sumSmall - sumBig;''')
rep('''          let sumBig = 0;
          let sumSmall = 0;
          for (let i = 0; i < k; i++) {
            const w = weights[i] || (weights[weights.length - 1] + i * 2.5);
            sumBig += desc[i] * w;
            sumSmall += asc[i] * w;
          }
          const rawDiff = Math.abs(sumBig - sumSmall);
          const next = Math.round(rawDiff);''', '''          let sumBigS = 0n;
          let sumSmallS = 0n;
          for (let i = 0; i < k; i++) {
            const w = scaled(weights[i] || (weights[weights.length - 1] + i * 2.5));
            sumBigS += desc[i] * w;
            sumSmallS += asc[i] * w;
          }
          const diffS = sumBigS >= sumSmallS ? sumBigS - sumSmallS : sumSmallS - sumBigS;
          const next = (2n * diffS + SCALE) / (2n * SCALE);   // exact, rounded half up
          const sumBig = Number(sumBigS) / 2 ** 60, sumSmall = Number(sumSmallS) / 2 ** 60;''')

# ---- 1-3. follow every orbit to a repeat ------------------------------------------------------------------------------
rep('''        const seen = new Map();
        const traceSteps = [];
        let cur = shiftMode === 'initial' ? baseN + c : baseN;
        const MAX_ITERS = 90;

        while (cur >= 2 && cur <= 1e12 && !seen.has(cur) && traceSteps.length < MAX_ITERS) {
          seen.set(cur, traceSteps.length);
          const effectiveInput = shiftMode === 'iterated' ? cur + c : cur;''', '''        // Corrections 60.5.5(1)-(3): no stop at 0 or 1 and no value cap; follow the orbit until a value repeats.
        // In iterated mode 0 and 1 are ordinary states (x -> f(x + c)); in initial mode 1 -> 0 -> 0.
        const seen = new Map();
        const traceSteps = [];
        const cB = BigInt(c);
        let cur = BigInt(shiftMode === 'initial' ? baseN + c : baseN);
        const MAX_ITERS = 10000;

        while (!seen.has(cur) && traceSteps.length < MAX_ITERS) {
          seen.set(cur, traceSteps.length);
          const effectiveInput = shiftMode === 'iterated' ? cur + cB : cur;''')
rep('''        let lockStep = traceSteps.length;
        let cycle = [];
        if (cur === 0) {
          cycle = [0];
        } else if (seen.has(cur)) {
          lockStep = seen.get(cur);
          for (let i = lockStep; i < traceSteps.length; i++) {
            cycle.push(traceSteps[i].stateVal);
          }
        } else {
          cycle = [cur];
        }''', '''        let lockStep = traceSteps.length;
        let cycle = null;                      // null: step cap reached, no cycle found (never shown as a fixed point)
        if (seen.has(cur)) {
          lockStep = seen.get(cur);
          cycle = [];
          for (let i = lockStep; i < traceSteps.length; i++) {
            cycle.push(traceSteps[i].stateVal);
          }
        }''')
rep('''        const peak = Math.max(
          startEffective,
          ...traceSteps.map((s) => Math.max(s.stateVal, s.shiftedVal, s.next))
        );''', '''        const peak = bigMax([BigInt(startEffective), ...traceSteps.map((s) => bigMax([s.stateVal, s.shiftedVal, s.next]))]);''')

rep('''      function formatAttractor(cycle) {
        if (cycle.length === 1 && cycle[0] === 0) {
          return { label: '0 Drain', isZero: true, cls: 'text-slate-400' };
        }
        if (cycle.length === 1) {''', '''      function formatAttractor(cycle) {
        if (cycle === null) {
          return { label: 'Unresolved (10,000-step cap)', isZero: false, cls: 'text-rose-400' };
        }
        if (cycle.length === 1 && cycle[0] === 0n) {
          return { label: '0 Drain', isZero: true, cls: 'text-slate-400' };
        }
        if (cycle.length === 1) {''')
rep('''          label: `${cycle.length}-Cycle (min ${Math.min(...cycle)}, peak ${Math.max(...cycle).toLocaleString()})`,''',
    '''          label: `${cycle.length}-Cycle (min ${bigMin(cycle)}, peak ${bigMax(cycle).toLocaleString()})${cycle.includes(0n) ? ' through 0' : ''}`,''')
rep('''        if (cycle.length <= 4) {
          return { label: `${cycle.length}-Cycle (${cycle.join(', ')})`, isZero: false, cls: 'text-amber-300' };''',
    '''        if (cycle.length <= 4) {
          return { label: `${cycle.length}-Cycle (${[...cycle].sort((a, b) => (a < b ? -1 : 1)).join(', ')})${cycle.includes(0n) ? ' through 0' : ''}`, isZero: false, cls: 'text-amber-300' };''')

# ---- renderers: BigInt-safe -----------------------------------------------------------------------------------------
rep('''        const logs = vals.map((v) => (v <= 0 ? 0 : Math.log10(v + 1)));''',
    '''        const logs = vals.map((v) => (v <= 0n ? 0 : Math.log10(Number(v) + 1)));''')
rep('''          const isZero = vals[i] === 0;''', '''          const isZero = vals[i] === 0n;''')

# ---- benchmark: the three outcomes of the record's census (0 fixed / cycle through 0 / avoids 0) ----------------------
rep('''              <th class="py-2.5 px-3">0-Drain %</th>
              <th class="py-2.5 px-3">Non-Zero Cycle %</th>''', '''              <th class="py-2.5 px-3">0 Fixed %</th>
              <th class="py-2.5 px-3">Cycle Through 0 %</th>
              <th class="py-2.5 px-3">Avoids 0 %</th>
              <th class="py-2.5 px-3">Unresolved</th>''')
rep('''          let zeroCount = 0;
          let primeStep1Count = 0;
          let maxPeak = 0;

          for (let n = N_START; n <= N_END; n++) {
            const tr = traceChannel(n, c, eng, sMode);
            if (tr.firstStep.isPrimeRegime) primeStep1Count++;
            if (tr.cycle.length === 1 && tr.cycle[0] === 0) zeroCount++;
            if (tr.peak > maxPeak) maxPeak = tr.peak;
          }

          const zeroPct = ((zeroCount / N_COUNT) * 100).toFixed(2);
          const nonZeroPct = (((N_COUNT - zeroCount) / N_COUNT) * 100).toFixed(2);''', '''          let zeroCount = 0, throughZero = 0, unresolved = 0;
          let primeStep1Count = 0;
          let maxPeak = 0n;

          for (let n = N_START; n <= N_END; n++) {
            const tr = traceChannel(n, c, eng, sMode);
            if (tr.firstStep.isPrimeRegime) primeStep1Count++;
            if (tr.cycle === null) unresolved++;
            else if (tr.cycle.length === 1 && tr.cycle[0] === 0n) zeroCount++;
            else if (tr.cycle.includes(0n)) throughZero++;
            if (tr.peak > maxPeak) maxPeak = tr.peak;
          }

          const zeroPct = ((zeroCount / N_COUNT) * 100).toFixed(2);
          const throughPct = ((throughZero / N_COUNT) * 100).toFixed(2);
          const nonZeroPct = (((N_COUNT - zeroCount - throughZero - unresolved) / N_COUNT) * 100).toFixed(2);''')
rep('''            `<td class="py-2 px-3 text-slate-300">${zeroPct}%</td>` +
            `<td class="py-2 px-3 text-emerald-300">${nonZeroPct}%</td>` +''', '''            `<td class="py-2 px-3 text-slate-300">${zeroPct}%</td>` +
            `<td class="py-2 px-3 text-slate-300">${throughPct}%</td>` +
            `<td class="py-2 px-3 text-emerald-300">${nonZeroPct}%</td>` +
            `<td class="py-2 px-3 ${unresolved ? 'text-rose-400' : 'text-slate-500'}">${unresolved}</td>` +''')
rep('''            statusEl.textContent = `Completed 13-shift benchmark across ${N_COUNT.toLocaleString()} integers [2..2,000] (${(13 * N_COUNT).toLocaleString()} total orbits).`;''',
    '''            statusEl.textContent = `Completed 13-shift benchmark across ${N_COUNT.toLocaleString()} integers [2..2,000] (${(13 * N_COUNT).toLocaleString()} total orbits), exact arithmetic` + (inexactSeen ? '; some values passed 3.3e24, where the prime test is not proven exact.' : '.');''')

# ---- a visible note on what changed ------------------------------------------------------------------------------------
rep('''            +1 to +12 Additive Shift Perturbation Lab
          </h1>''', '''            +1 to +12 Additive Shift Perturbation Lab
          </h1>
          <p class="text-xs text-amber-300/90 mt-1 max-w-3xl font-mono">
            Fixed 27 Dec 2026 (Correction 60.5.5, Open 60.7(1)): exact BigInt arithmetic; iterated mode follows x ↦ f(x + c) through 0 and 1; every orbit is followed to a repeated value, and a step cap is shown as Unresolved.
          </p>''')

open(out, 'w', encoding='utf-8').write(s)
print('written', out)
