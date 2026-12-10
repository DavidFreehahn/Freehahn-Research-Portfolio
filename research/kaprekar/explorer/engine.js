// Exact engine for the base-free Kaprekar map (runs in a Web Worker; also loadable in Node for tests).
// Arithmetic is BigInt throughout. Primality: Miller-Rabin with bases 2..41, deterministic below 3.317e24;
// above that it is a strong probable-prime test, and such steps are flagged.
const SMALL = (() => { const s = []; for (let p = 2; p < 1000; p++) { let ok = true; for (const q of s) { if (q * q > p) break; if (p % q === 0) { ok = false; break; } } if (ok) s.push(p); } return s; })();
const SMALLB = SMALL.map(BigInt);
const MR_BASES = [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n, 41n];
const MR_EXACT = 3317044064679887385961981n;
const PRIM = [1n, 2n, 6n, 30n, 210n, 2310n, 30030n, 510510n, 9699690n, 223092870n, 6469693230n];
const WEIGHTS = {
  primorial: i => PRIM[Math.min(i, 10)],
  binary: i => 1n << BigInt(i)
};
let deadline = Infinity, probable = false;

function modpow(b, e, m) { let r = 1n; b %= m; while (e > 0n) { if (e & 1n) r = r * b % m; b = b * b % m; e >>= 1n; } return r; }
function gcd(a, b) { while (b) { [a, b] = [b, a % b]; } return a; }
function isPrime(n) {
  if (n < 2n) return false;
  for (const p of SMALLB) { if (n === p) return true; if (n % p === 0n) return false; }
  if (n < 1000000n) return true;
  let d = n - 1n, s = 0; while ((d & 1n) === 0n) { d >>= 1n; s++; }
  outer: for (const a of MR_BASES) {
    let x = modpow(a, d, n);
    if (x === 1n || x === n - 1n) continue;
    for (let i = 1; i < s; i++) { x = x * x % n; if (x === n - 1n) continue outer; }
    return false;
  }
  if (n >= MR_EXACT) probable = true;
  return true;
}
function rho(n) {                                   // Pollard-Brent
  if ((n & 1n) === 0n) return 2n;
  for (let c = 1n; ; c++) {
    const F = v => (v * v + c) % n;
    let y = 2n, x = 2n, ys = 2n, g = 1n, q = 1n, r = 1, m = 64;
    while (g === 1n) {
      x = y; for (let i = 0; i < r; i++) y = F(y);
      for (let k = 0; k < r && g === 1n; k += m) {
        ys = y; const lim = Math.min(m, r - k);
        for (let i = 0; i < lim; i++) { y = F(y); q = q * (x > y ? x - y : y - x) % n; }
        g = gcd(q, n);
        if (performance.now() > deadline) throw new Error('time');
      }
      r *= 2;
    }
    if (g === n) { do { ys = F(ys); g = gcd(x > ys ? x - ys : ys - x, n); } while (g === 1n); }
    if (g !== n) return g;
  }
}
const CACHE = new Map();
function factor(n) {                                // prime factors with multiplicity, ascending
  const hit = CACHE.get(n); if (hit) return hit;
  const out = []; let m = n;
  for (const p of SMALLB) { if (p * p > m) break; while (m % p === 0n) { out.push(p); m /= p; } }
  const stack = m > 1n ? [m] : [];
  while (stack.length) {
    const x = stack.pop();
    if (x < 1000000n || isPrime(x)) {
      if (x < 1000000n && x > 1n) {                // finish small leftovers by trial division
        let y = x; for (let p = 2n; p * p <= y; p++) while (y % p === 0n) { out.push(p); y /= p; }
        if (y > 1n) out.push(y);
      } else out.push(x);
    } else { const d = rho(x); stack.push(d, x / d); }
  }
  out.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
  if (CACHE.size > 200000) CACHE.clear();
  CACHE.set(n, out);
  return out;
}
function digits(n) { const a = factor(n); return a.length === 1 ? [1n, a[0]] : a; }   // a prime p is read as [1, p]
function fmap(n, W) {
  if (n < 2n) return 0n;
  const a = digits(n), k = a.length; let s = 0n;
  for (let j = 1; j <= (k >> 1); j++) s += (a[k - j] - a[j - 1]) * (W(k - j) - W(j - 1));
  return s < 0n ? -s : s;
}
function lg10(x) { const s = x.toString(); const h = Number(s.slice(0, 15)); return Math.log10(h) + s.length - Math.min(15, s.length); }

// one orbit, followed to 0 or a cycle (or a cap); every step is recorded
function orbit(start, wname, opt) {
  const W = WEIGHTS[wname]; const steps = []; const seen = new Map();
  let x = start, tDesc = null, end = null, peak = start; probable = false;
  deadline = performance.now() + opt.timeMs;
  try {
    for (let i = 0; i < opt.maxSteps; i++) {
      if (x < 2n) { end = '0'; break; }
      if (seen.has(x)) { const cyc = steps.slice(seen.get(x)).map(s => BigInt(s.x)); let v = cyc[0]; for (const c of cyc) if (c < v) v = c; end = 'Z(' + v + ')'; break; }
      seen.set(x, i);
      const a = digits(x), k = a.length, P = a[k - 1], fx = fmap(x, W);
      const g = fx >= x;
      steps.push({ x: x.toString(), fx: fx.toString(), k: (a[0] === 1n ? 1 : k), P: P.toString(), m: (x / P).toString(),
                   odd: (x & 1n) === 1n, g, lx: lg10(x), lfx: fx > 0n ? lg10(fx) : null, prp: probable });
      if (tDesc === null && fx < start) tDesc = i + 1;
      if (fx > peak) peak = fx;
      if (fx > opt.capValue) { end = 'cap'; break; }
      x = fx;
    }
    if (end === null) end = 'cap';
  } catch (e) { end = 'time'; }
  return { start: start.toString(), steps, tDesc, end, peak: peak.toString(), lstart: lg10(start), lpeak: lg10(peak), prp: probable };
}

// seeded random starts (mulberry32), so a run can be repeated
function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function randDigits(r, e) { let s = ''; for (let i = 0; i < e; i++) s += Math.floor(r() * 10); return BigInt(s); }
function nextPrime(n) { if (n <= 2n) return 2n; let p = n | 1n; while (!isPrime(p)) p += 2n; return p; }
let gen = null;
function makeGen(cfg) {
  const r = rng(cfg.seed); const e = cfg.exp; const base = 10n ** BigInt(e);
  let cur = cfg.from ? BigInt(cfg.from) : 2n;
  return () => {
    if (cfg.mode === 'random') return base + randDigits(r, e);
    if (cfg.mode === 'range') return cur++;
    if (cfg.mode === 'family4p') { let P; do { P = nextPrime(base + randDigits(r, e)); } while (P < 11n); return 4n * P; }
    return BigInt(cfg.from);
  };
}
if (typeof self !== 'undefined' && typeof window === 'undefined' && typeof self.postMessage === 'function') {
  self.onmessage = ev => {
    const msg = ev.data;
    if (msg.type === 'config') { gen = makeGen(msg.cfg); return; }
    if (msg.type === 'next') {
      const out = [];
      for (let i = 0; i < msg.count; i++) out.push(orbit(gen(), msg.cfg.weights, msg.cfg));
      self.postMessage({ type: 'orbits', orbits: out });
    }
  };
}
if (typeof module !== 'undefined') module.exports = { fmap, factor, isPrime, orbit, WEIGHTS, makeGen };
