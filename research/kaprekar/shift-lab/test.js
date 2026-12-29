// Checks the fixed Shift Perturbation Lab (Supplement 63.5) by running the page's own engine under Node.js:
//   1. iterated mode x -> f(x + c), primorial engine, n = 2..2000, c = 0..12: the census of the Supplement 60
//      certificate (FULL=1 python3 scripts/kaprekar_collapse.py, Refuted 60.5.3 and Correction 60.6.4), row by row:
//      the counts of the three outcomes and the three largest basins;
//   2. Standard Zeta, exact: the [recorded] figures of the same certificate (1297's 10-cycle, the cycles through 41
//      and 134, and the 250,191 numbers n <= 10^6 that grow).
// Usage: node test.js [PAGE.html]  (default shift-perturbation-lab-fixed.html; the original page fails check 1)
// Exit status 1 if any check fails. About 5 seconds.
const fs = require('fs');
const path = require('path');
const page = process.argv[2] || path.join(__dirname, 'shift-perturbation-lab-fixed.html');
const html = fs.readFileSync(page, 'utf8');
const engine = html.slice(html.indexOf("'use strict';"), html.indexOf('// 3. STATE & RENDERERS'));
const EXPECTED = [
  "+ 0  [0 fixed 1941 | cycle through 0    0 | avoids 0   58]  (0): 1941; (80, 627): 52; (1900, 3636, 3637, 20718, 20719, 33321): 6",
  "+ 1  [0 fixed  206 | cycle through 0    0 | avoids 0 1793]  (1): 753; (0): 206; 14-cycle 23055..26532493: 112",
  "+ 2  [0 fixed    0 | cycle through 0 1978 | avoids 0   21]  (0, 1, 2): 1978; (87, 88): 21",
  "+ 3  [0 fixed    0 | cycle through 0 1069 | avoids 0  930]  (0, 2, 4, 6): 1069; 52-cycle 269..654081136751462713: 716; (87): 87",
  "+ 4  [0 fixed 1859 | cycle through 0    0 | avoids 0  140]  (0): 1859; (3, 6): 140",
  "+ 5  [0 fixed    0 | cycle through 0  560 | avoids 0 1439]  (0, 4): 560; 23-cycle 443..6558521905: 508; (2, 6, 10): 464",
  "+ 6  [0 fixed    0 | cycle through 0 1972 | avoids 0   27]  (0, 1, 5, 6, 10): 1972; (170, 1881): 21; (1421, 1426, 2840, 5133): 6",
  "+ 7  [0 fixed    0 | cycle through 0 1415 | avoids 0  584]  (0, 6, 12, 18): 1415; (29, 33, 45, 55, 87): 400; (861): 141",
  "+ 8  [0 fixed 1462 | cycle through 0    0 | avoids 0  537]  (0): 1462; (15, 22): 446; 10-cycle 520..25607: 35",
  "+ 9  [0 fixed  989 | cycle through 0    0 | avoids 0 1010]  (0): 989; (11, 15, 17, 29): 750; 7-cycle 535..83669: 176",
  "+10  [0 fixed    0 | cycle through 0    0 | avoids 0 1999]  (2, 5): 1996; (513, 522): 2; (2090, 4865, 12217, 12226): 1",
  "+11  [0 fixed    0 | cycle through 0    0 | avoids 0 1999]  8-cycle 2..28: 1015; (745, 895, 1075, 2505, 5019, 11753): 810; (9, 11, 15): 165",
  "+12  [0 fixed    0 | cycle through 0 1411 | avoids 0  588]  7-cycle 0..209: 1411; (55, 66): 588"
];
let fails = 0;
const check = (name, ok, detail) => { console.log(`[${ok ? 'PASS' : 'FAIL'}] ${name}${detail ? ': ' + detail : ''}`); if (!ok) fails++; };
const run = new Function('EXPECTED', 'check', engine + `
const big = (x) => BigInt(x);
for (let c = 0; c <= 12; c++) {
  const cnt = new Map(); let fixed0 = 0, thru0 = 0, unres = 0;
  for (let n = 2; n <= 2000; n++) {
    const cyc = traceChannel(n, c, 'primorial', 'iterated').cycle;
    let key;
    if (cyc === null || cyc === undefined) { unres++; key = 'unresolved'; }
    else {
      const s = [...cyc].map(String).sort((x, y) => (big(x) < big(y) ? -1 : 1));
      key = s.length <= 6 ? '(' + s.join(', ') + ')' : s.length + '-cycle ' + s[0] + '..' + s[s.length - 1];
      if (s.length === 1 && s[0] === '0') fixed0++; else if (s.includes('0')) thru0++;
    }
    cnt.set(key, (cnt.get(key) || 0) + 1);
  }
  const top = [...cnt.entries()].sort((x, y) => y[1] - x[1]).slice(0, 3).map(([k, v]) => k + ': ' + v).join('; ');
  const line = '+' + String(c).padStart(2) + '  [0 fixed ' + String(fixed0).padStart(4) + ' | cycle through 0 ' + String(thru0).padStart(4) +
               ' | avoids 0 ' + String(1999 - fixed0 - thru0 - unres).padStart(4) + (unres ? ' | unresolved ' + unres : '') + ']  ' + top;
  check('iterated census, c = ' + c, line === EXPECTED[c], line === EXPECTED[c] ? '' : 'got ' + line);
}
const f = (n) => evalStep(n, 'zeta-std').next;
function cyc(x) { const pos = new Map(), p = []; x = big(x); while (!pos.has(x)) { pos.set(x, p.length); p.push(x); x = f(x); } return p.slice(pos.get(x)); }
const c1297 = cyc(1297);
check('Standard Zeta: 1297 lies on a 10-cycle with maximum 46,977,821', c1297.length === 10 && c1297.reduce((a, b) => (b > a ? b : a)) === 46977821n);
check('Standard Zeta: (41, 275, 65, 55) and (134, 448) are cycles', cyc(41).join(',') === '41,275,65,55' && cyc(134).join(',') === '134,448');
let g = 0; const first = [];
for (let n = 2; n <= 1000000; n++) if (f(n) >= big(n)) { g++; if (first.length < 4) first.push(n); }
check('Standard Zeta: 250,191 numbers n <= 10^6 grow; the first are 2, 3, 5, 6', g === 250191 && first.join(',') === '2,3,5,6', g + '; ' + first.join(','));
`);
try { run(EXPECTED, check); } catch (e) { check('the page engine runs', false, e.message); }
console.log(fails ? `\n${fails} checks fail` : '\nall checks hold');
process.exit(fails ? 1 : 0);
