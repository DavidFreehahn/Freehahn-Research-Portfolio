const E = require('./engine.js');
const cases = require('./cases.json');
let bad = 0, t0 = Date.now();
for (const [n, fp, fb] of cases) {
  const N = BigInt(n);
  if (E.fmap(N, E.WEIGHTS.primorial).toString() !== fp) { bad++; if (bad < 5) console.log('primorial mismatch', n); }
  if (E.fmap(N, E.WEIGHTS.binary).toString() !== fb) { bad++; if (bad < 5) console.log('binary mismatch', n); }
}
const o = E.orbit(1900n, 'primorial', { maxSteps: 200, timeMs: 5000, capValue: 10n ** 60n });
const o2 = E.orbit(20275029n, 'primorial', { maxSteps: 400, timeMs: 20000, capValue: 10n ** 60n });
console.log(`${cases.length} values x 2 weight systems: ${bad} mismatches (${Date.now() - t0} ms)`);
if (o.end !== 'Z(1900)' || o2.end !== '0') bad++;
console.log('orbit(1900) ends', o.end, '| orbit(20275029) ends', o2.end, 'tDesc', o2.tDesc, 'steps', o2.steps.length, 'peak ~1e' + o2.lpeak.toFixed(1));
process.exit(bad ? 1 : 0);
