// Replay the family-4P run of 9 December 2026 (Computations 62.3.2, 62.3.6-62.3.8) from its seed, with the same engine,
// and print its counts. Used by `RUNS=1 python3 scripts/kaprekar_orbits.py`.
//
// usage: node run_stats.js FROM TO [steps]
//   follows the starts numbered FROM..TO-1 of the run: 4P, P the least prime at or above 10^24 + r, seed 1209.
//   Prints one JSON line of counts; with `steps`, first one CSV row per step: orbit, x, f(x), Omega(x), P(x), n/P(n).
// Each start uses exactly 24 random digits, so a block can begin anywhere without generating the starts before it.
const E = require('./engine.js');
const [, , A, B, mode] = process.argv;
if (!A || !B) { console.error('usage: node run_stats.js FROM TO [steps]'); process.exit(2); }
const from = Number(A), to = Number(B), DIG = 24, BASE = 10n ** 24n, FLOOR = 1000000n;
let a = 1209 >>> 0;                                 // mulberry32, as in engine.js
const rnd = () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
for (let i = 0; i < from * DIG; i++) rnd();
const inc = (o, k) => { o[k] = (o[k] || 0) + 1; };
const S = { orbits: 0, steps: 0, ends: {}, drop: {}, firstGrows: 0, probable: 0, late: [], transitions: [[0, 0], [0, 0]],
            even: [0, 0], odd: [0, 0], cofactors: {}, climb: [0, '', '', 0] };
for (let j = from; j < to; j++) {
  let s = ''; for (let i = 0; i < DIG; i++) s += Math.floor(rnd() * 10);
  let P = (BASE + BigInt(s)) | 1n; while (!E.isPrime(P)) P += 2n;
  const o = E.orbit(4n * P, 'primorial', { maxSteps: 400, timeMs: 60000, capValue: 10n ** 60n }), st = o.steps;
  S.orbits++; S.steps += st.length; inc(S.ends, o.end); inc(S.drop, o.tDesc);
  if (st[0].g) S.firstGrows++;
  if (o.prp) S.probable++;
  if (o.tDesc === null || o.tDesc > 2) { const q = E.factor(P - 2n); S.late.push([j, q.length, ((P - 2n) / q[q.length - 1]).toString()]); }
  if (o.lpeak - o.lstart > S.climb[0]) S.climb = [o.lpeak - o.lstart, o.start, o.peak, st.length];
  for (let i = 0; i < st.length; i++) {             // statistics from 10^6, as the explorer counts them
    const q = st[i]; if (BigInt(q.x) < FLOOR) continue;
    if (q.g && q.odd) inc(S.cofactors, q.k + ':' + q.m);
    if (i + 1 < st.length && BigInt(st[i + 1].x) >= FLOOR) {
      const g = st[i + 1].g ? 1 : 0; S.transitions[q.g ? 1 : 0][g]++;
      if (q.g) { const h = q.odd ? S.odd : S.even; h[0]++; h[1] += g; }
    }
  }
  if (mode === 'steps') process.stdout.write(st.map(q => [j, q.x, q.fx, q.k, q.P, q.m].join(',')).join('\n') + '\n');
}
console.log(JSON.stringify(S));
