// Rebuild runs of the Kaprekar Orbit Explorer from their seed, with the same engine, and print one CSV row per orbit.
// The first nine columns are the explorer's Orbits CSV; steps_to_0 counts every step to 0 (a value of 1 still takes
// the step 1 -> 0, as in the record's s(n)), and halving_steps is the least r with 2 f^r(n) <= n.
//
// usage: node rebuild.js MODE EXP WEIGHTS COUNT [SKIP] [SEED]
//   MODE     random (starts uniform in [10^EXP, 2*10^EXP)) or family4p (4P, P the least prime at or above 10^EXP + r)
//   WEIGHTS  primorial (capped at 29#) or binary
//   COUNT    number of starts generated; the first SKIP of them are generated but not followed (default 0)
//   SEED     default 1209
// example: node rebuild.js family4p 24 primorial 1000 > first-1000.csv
const E = require('./engine.js');
const [, , mode, exp, weights, count, skip = '0', seed = '1209'] = process.argv;
if (!mode || !exp || !weights || !count) { console.error('usage: node rebuild.js MODE EXP WEIGHTS COUNT [SKIP] [SEED]'); process.exit(2); }
const gen = E.makeGen({ mode, exp: Number(exp), seed: Number(seed) });
const opt = { maxSteps: 400, timeMs: 4000, capValue: 10n ** 60n };
const out = ['start,weights,steps_to_drop_below_start,steps_followed,peak,log10_peak_over_start,end,growth_steps,probable_prime_flag,steps_to_0,halving_steps'];
for (let j = 0; j < Number(count); j++) {
  const n = gen(); if (j < Number(skip)) continue;
  const o = E.orbit(n, weights, opt), st = o.steps, L = st.length;
  const s0 = o.end === '0' ? L + (L && st[L - 1].fx === '1' ? 1 : 0) : '';
  let h = ''; for (let i = 0; i < L; i++) if (2n * BigInt(st[i].fx) <= n) { h = i + 1; break; }
  out.push([o.start, weights, o.tDesc ?? '', L, o.peak, (o.lpeak - o.lstart).toFixed(3), o.end, st.filter(s => s.g).length, o.prp ? 1 : 0, s0, h].join(','));
  if (out.length >= 5000) { process.stdout.write(out.join('\n') + '\n'); out.length = 0; }
}
if (out.length) process.stdout.write(out.join('\n') + '\n');
