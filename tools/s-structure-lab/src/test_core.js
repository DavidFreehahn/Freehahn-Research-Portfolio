// node tools/s-structure-lab/src/test_core.js  -- checks the page's arithmetic against Master 12 (about 40 s)
const C = require('./core.js'), BASES = require('./bases.json');
let fails = 0;
const ck = (lab, got, want) => { const g = JSON.stringify(got), w = JSON.stringify(want), ok = g === w; if (!ok) fails++; console.log((ok ? '[PASS] ' : '[FAIL] ') + lab + ': ' + g + (ok ? '' : '  want ' + w)); };
const O = C.O, s = C.S.s, S = C.tFromMask(0);
ck('s^2 + s + 2 = 0', O.isZero(O.add(O.add(O.mul(s, s), s), O.scale(O.unit(0), C.Q(2)))), true);
const SH = C.shells(12);
ck('shells of L', Object.keys(SH).map(n => SH[n].length / 8), [240, 2160, 6720, 17520, 30240, 60480]);
const bins = C.labelBins(SH, S, 'R');
ck('Lambda(repetition) theta to N = 6', C.codeTheta([7], 3, bins, 6).theta, [1, 0, 0, 0, 196560, 0, 16773120]);
ck('Lambda(0) roots', C.codeRoots([], 3, SH, S, 'R').system.label, 'E₈³');
const LO = C.prepLattice(BASES.LO), LP = C.prepLattice(BASES.LP);
const diag = (side, T) => [0, 1, 2].map(() => ({ side, T }));
ck('L_s on Lambda\' has denominator 4', C.opMatrix(LP, diag('L', S)).den, 4);
const enumAll = lat => new Promise(res => C.enumerate(lat.G, 4, (n, f, step) => setImmediate(step), res));
(async () => {
  const mO = await enumAll(LO), mP = await enumAll(LP);
  ck('minimal vectors', [2 * mO.length, 2 * mP.length], [196560, 196560]);
  const n6 = (m, lat, side) => C.norm6(C.structureLabels(m, C.opMatrix(lat, diag(side, S)).M)).total;
  ck('norm-6: R_s, L_s on Lambda_O; R_s on Lambda\'', [n6(mO, LO, 'R'), n6(mO, LO, 'L'), n6(mP, LP, 'R')], [1008000, 612864, 0]);
  const ops = C.scanOps(LO); const tally = {};
  for (const cs of ops) { const t = C.norm6(C.structureLabels(mO, C.opMatrix(LO, C.opsFromChoices(cs)).M)).total; tally[t] = (tally[t] || 0) + 1; }
  ck('slot-wise operators on Lambda_O and their structures', [ops.length, tally], [1026, { 612864: 1024, 1008000: 2 }]);
  ck('slot-wise operators on Lambda\'', C.scanOps(LP).length, 2);
  console.log(fails ? fails + ' FAILED' : 'ALL PASS'); process.exit(fails ? 1 : 0);
})();
