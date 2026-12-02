/* Long-running jobs for the s-Structure Lab. Runs inside a Web Worker (or in the page if workers are unavailable). */
function makeHandler(C, BASES) {
  'use strict';
  const lat = {}, mins = {};
  let shells = null;
  const getLat = name => lat[name] || (lat[name] = C.prepLattice(BASES[name]));
  const getShells = () => shells || (shells = C.shells(12));
  const pause = () => new Promise(r => setTimeout(r, 0));
  const sMask = 0, sbMask = 127;
  const diag = (side, mask) => [0, 1, 2].map(() => ({ side, T: C.tFromMask(mask) }));

  function getMins(name, progress) {
    if (mins[name]) return Promise.resolve(mins[name]);
    return new Promise(resolve => {
      C.enumerate(getLat(name).G, 4,
        (n, frac, step) => { if (progress) progress({ stage: 'Enumerating minimal vectors', done: 2 * n, frac }); setTimeout(step, 0); },
        found => { mins[name] = found; resolve(found); });
    });
  }

  function quadAndHerm(M, G) {
    const M2 = C.matMul(M, M);
    const quad = M2.every((r, i) => r.every((v, j) => v + M[i][j] + 2 * (i === j) === 0));
    const MT = M[0].map((_, j) => M.map(r => r[j]));
    const H = C.matMul(C.matMul(M, G), MT);
    const herm = H.every((r, i) => r.every((v, j) => v === 2 * G[i][j]));
    return { quad, herm };
  }

  function span2(M) { return C.basis2(C.rowMasks(M)); }
  function interDim(A, B) { return A.length + B.length - C.basis2([...A, ...B]).length; }

  async function identify({ lattice, ops }, progress) {
    const L = getLat(lattice), r = C.opMatrix(L, ops);
    if (!r.M) return { preserves: false, den: r.den };
    const M = r.M, qh = quadAndHerm(M, L.G);
    const ms = await getMins(lattice, progress);
    if (progress) progress({ stage: 'Counting norm-6 vectors', frac: 1 });
    const lab = C.structureLabels(ms, M), n6 = C.norm6(lab);
    const Rs = C.opMatrix(L, diag('R', sMask)).M, Rsb = C.opMatrix(L, diag('R', sbMask)).M;
    const A = span2(M), out = { preserves: true, den: 1, quad: qh.quad, herm: qh.herm, ku: lab.ku, kv: lab.kv, dimA: A.length, nMins: 2 * ms.length };
    if (Rs) { out.dimRs = interDim(A, span2(Rs)); out.dimRsb = interDim(A, span2(Rsb)); }
    return Object.assign(out, n6, { rows: C.nebeRows(n6.total) });
  }

  async function scan({ lattice }, progress) {
    if (progress) progress({ stage: 'Scanning 256³ operators', frac: 0 });
    await pause();
    const found = C.scanOps(getLat(lattice));
    return { lattice, ops: found };
  }

  async function identifyAll({ lattice, list }, progress) {
    const L = getLat(lattice), ms = await getMins(lattice, progress), totals = [];
    for (let i = 0; i < list.length; i++) {
      const r = C.opMatrix(L, C.opsFromChoices(list[i]));
      totals.push(r.M ? C.norm6(C.structureLabels(ms, r.M)).total : null);
      if (i % 8 === 7) { if (progress) progress({ stage: 'Identifying structures', done: i + 1, of: list.length, frac: (i + 1) / list.length }); await pause(); }
    }
    return { lattice, totals };
  }

  async function minimal({ lattice }, progress) {
    const ms = await getMins(lattice, progress);
    // slot-norm shapes of the minimal vectors: (1/2)|x|^2 per slot, sorted
    const B = getLat(lattice).B, shapes = new Map(), dens = new Map(), v = new Int32Array(24);
    for (const x of ms) {
      v.fill(0);
      for (let a = 0; a < 24; a++) { const c = x[a]; if (c) { const Ba = B[a]; for (let k = 0; k < 24; k++) v[k] += c * Ba[k]; } }
      const sn = [0, 0, 0]; for (let k = 0; k < 24; k++) sn[k >> 3] += v[k] * v[k];
      const key = sn.map(q => q / 128).sort((a, b) => b - a).join(', ');
      shapes.set(key, (shapes.get(key) || 0) + 2);
      let den = 1; for (let k = 0; k < 24; k++) { const g = v[k] % 8 === 0 ? 1 : v[k] % 4 === 0 ? 2 : v[k] % 2 === 0 ? 4 : 8; if (g > den) den = g; }
      dens.set(den, (dens.get(den) || 0) + 2);
    }
    return { lattice, count: 2 * ms.length, shapes: [...shapes].sort((a, b) => b[1] - a[1]), dens: [...dens].sort((a, b) => a[0] - b[0]) };
  }

  async function codes({ n, maxNN, mask, side }, progress) {
    const SH = getShells(), T = C.tFromMask(mask);
    const bins = C.labelBins(SH, T, side);
    const list = C.allCodes(n), rows = [];
    for (let i = 0; i < list.length; i++) {
      const c = list[i], th = C.codeTheta(c.gens, n, bins, maxNN), rr = C.codeRoots(c.gens, n, SH, T, side);
      rows.push({ words: c.words, gens: c.gens, dual: th.dual, count: c.count, theta: th.theta, roots: rr.system.count, system: rr.system.label, parts: rr.system.parts });
      if (progress) progress({ stage: 'Codes of length ' + n, done: i + 1, of: list.length, frac: (i + 1) / list.length });
      await pause();
    }
    return { n, maxNN, mask, side, rows };
  }

  async function splitTheta({ mask, maxNN }) {
    // Lambda_O (Wilson's, built from s) meets V+(t)^3 and V-(t)^3
    const SH = getShells(), T = C.tFromMask(mask), eps = T.slice(1);
    const inVp = Y => { const c = Y[1] * eps[0]; for (let k = 2; k < 8; k++) if (Y[k] * eps[k - 1] !== c) return false; return true; };
    const inVm = Y => { if (Y[0]) return false; let s = 0; for (let k = 1; k < 8; k++) s += Y[k] * eps[k - 1]; return s === 0; };
    const filt = f => { const o = {}; for (const m in SH) { const A = SH[m], keep = [], Y = new Array(8); for (let i = 0; i < A.length; i += 8) { for (let k = 0; k < 8; k++) Y[k] = A[i + k]; if (f(Y)) keep.push(...Y); } o[m] = Int8Array.from(keep); } return o; };
    const S = C.tFromMask(sMask);
    const plus = C.codeTheta([7], 3, C.labelBins(filt(inVp), S, 'R'), maxNN).theta;
    const minus = C.codeTheta([7], 3, C.labelBins(filt(inVm), S, 'R'), maxNN).theta;
    return { plus, minus };
  }

  const CMDS = { identify, scan, identifyAll, minimal, codes, splitTheta };
  return {
    run(cmd, args, progress) {
      if (!CMDS[cmd]) return Promise.reject(new Error('unknown job ' + cmd));
      try { return Promise.resolve(CMDS[cmd](args || {}, progress)); } catch (e) { return Promise.reject(e); }
    },
  };
}
if (typeof module !== 'undefined') module.exports = makeHandler;
