// The Kaprekar Lab page (kaprekar-lab.html) against scripts/kaprekar_collapse.py. This runs the page's own engine,
// the code between its [engine begin] and [engine end] marks, not a copy of it. Exits non-zero on any mismatch.
const fs = require('fs'), path = require('path');
const html = fs.readFileSync(path.join(__dirname, 'kaprekar-lab.html'), 'utf8');
const from = html.indexOf('[engine begin]'), to = html.indexOf('// [engine end]');
if (from < 0 || to < from) { console.error('engine marks not found in kaprekar-lab.html'); process.exit(1); }
const L = new Function(html.slice(html.indexOf('\n', from), to) + '\nreturn { traceFullOrbit, kaprekarStep, canon };')();
const cases = require('./cases.json'), ref = require('./lab-cases.json');
let bad = 0;
const check = (name, ok, detail = '') => { if (!ok) bad++; console.log(`[${ok ? 'PASS' : 'FAIL'}] ${name}${detail && !ok ? `  (${detail})` : ''}`); };

// single steps, exact to 10^24
const wrong = cases.filter(([n, fp]) => String(L.kaprekarStep(L.canon(BigInt(n)), 'standard').next) !== fp);
check(`f(n) on ${cases.length} values up to 10^24`, !wrong.length, `first at n = ${wrong[0]}`);

// every end cycle with its number of starts, and the number of distinct values, for n = 2..2000 and c = 0..12
const [lo, hi] = ref.range;
const table = {};
for (const rule of ['iterated', 'initial']) for (let c = 0; c <= 12; c++) {
  const ends = new Map(); let total = 0, zero = 0, through = 0, unresolved = 0;
  for (let n = lo; n <= hi; n++) {
    const t = L.traceFullOrbit(n, 'standard', rule, c), v = t.cycleValues;
    if (t.end !== 'CYCLE') { unresolved++; continue; }
    const least = v.reduce((a, b) => (b < a ? b : a)), at = v.indexOf(least);
    const key = v.slice(at).concat(v.slice(0, at)).join();
    ends.set(key, (ends.get(key) || 0) + 1); total += t.values.length;
    if (least === 0) v.length === 1 ? zero++ : through++;
  }
  if (rule === 'iterated') table[c] = [zero, through, hi - lo + 1 - zero - through - unresolved];
  const want = ref[rule][c];
  const same = !unresolved && total === want.total && ends.size === want.ends.length && want.ends.every(([cyc, k]) => ends.get(cyc.join()) === k);
  check(`${rule} shift, c = ${c}: ${want.ends.length} end cycles and ${want.total} values`, same, `${ends.size} cycles, ${total} values, ${unresolved} unresolved`);
}

// the table of Refuted 60.5.3: stuck at 0, in a cycle through 0, in a cycle without 0
const T = { 0: [1941, 0, 58], 1: [206, 0, 1793], 2: [0, 1978, 21], 3: [0, 1069, 930], 4: [1859, 0, 140], 5: [0, 560, 1439], 6: [0, 1972, 27],
  7: [0, 1415, 584], 8: [1462, 0, 537], 9: [989, 0, 1010], 10: [0, 0, 1999], 11: [0, 0, 1999], 12: [0, 1411, 588] };
check('the table of Refuted 60.5.3, all 13 rows', Object.keys(T).every(c => T[c].join() === table[c].join()), JSON.stringify(table));

// the four points of Correction 60.5.5
const cyc = (n, rule, c) => L.traceFullOrbit(n, 'standard', rule, c).cycleValues.join();
check('60.5.5(1): an orbit through 1 goes on to 0 (n = 2: 2, 1, 0)', L.traceFullOrbit(2, 'standard').values.join() === '2,1,0' && cyc(2, 'none', 0) === '0');
check('60.5.5(2): the shift is applied at 0; 0 is a trap for exactly c = 1, 4, 8, 9 (Corollary 60.3.2)',
  [...Array(12).keys()].map(i => i + 1).filter(c => cyc(0, 'iterated', c) === '0').join() === '1,4,8,9' && cyc(0, 'iterated', 2) === '0,1,2');
const big = L.traceFullOrbit(269, 'standard', 'iterated', 3).cycleValues;
check('60.5.5(3, 4): from 269 at c = 3, a 52-cycle with maximum 654,081,136,751,462,713',
  big.length === 52 && big.some(v => v === 654081136751462713n) && big.every(v => v <= 654081136751462713n));

// Mode 2: the two cycles the page describes
check('Mode 2: 4 and 5 form a 2-cycle, and so do 27 and 58',
  L.traceFullOrbit(4, 'superprime').cycleValues.join() === '4,5' && L.traceFullOrbit(27, 'superprime').cycleValues.join() === '27,58');
console.log(bad ? `${bad} checks fail` : 'all checks pass');
process.exit(bad ? 1 : 0);
