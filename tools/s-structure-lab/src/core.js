/* s-Structure Lab core: exact arithmetic for Wilson's octonions, E8 = L, the code map and Hermitian structures.
   No DOM. Runs in the page and in its worker. Conventions (Master 12, Supplements 23-36):
   index 0 is the real part, 1..7 are i_0..i_6, i_t i_{t+1} = i_{t+3};
   L = {x in Z^8, sum even} u {x in (Z+1/2)^8, sum odd};  s = (-1 + i_0 + ... + i_6)/2.
   Bulk code stores L vectors doubled (Y = 2x, integers) and multipliers t doubled (T = 2t, entries +-1). */
var Core = (function () {
  'use strict';
  const C = {};

  // ---------------- multiplication table ----------------
  const MS = new Int8Array(64), MK = new Int8Array(64);
  for (let i = 0; i < 8; i++) { MS[i] = 1; MK[i] = i; MS[i * 8] = 1; MK[i * 8] = i; }
  for (let i = 1; i < 8; i++) { MS[i * 9] = -1; MK[i * 9] = 0; }
  const LINES = [];
  for (let t = 0; t < 7; t++) {
    const a = 1 + t, b = 1 + (t + 1) % 7, c = 1 + (t + 3) % 7;
    LINES.push([t, (t + 1) % 7, (t + 3) % 7]);
    for (const [x, y, z] of [[a, b, c], [b, c, a], [c, a, b]]) {
      MS[x * 8 + y] = 1; MK[x * 8 + y] = z; MS[y * 8 + x] = -1; MK[y * 8 + x] = z;
    }
  }
  C.MS = MS; C.MK = MK; C.LINES = LINES;

  function mulI(u, v) {
    const r = [0, 0, 0, 0, 0, 0, 0, 0];
    for (let i = 0; i < 8; i++) {
      const a = u[i]; if (!a) continue;
      for (let j = 0; j < 8; j++) { const b = v[j]; if (!b) continue; const k = i * 8 + j; r[MK[k]] += MS[k] * a * b; }
    }
    return r;
  }
  C.mulI = mulI;
  C.barI = u => [u[0], -u[1], -u[2], -u[3], -u[4], -u[5], -u[6], -u[7]];

  // ---------------- exact rationals (BigInt) for the calculator ----------------
  const babs = a => (a < 0n ? -a : a);
  function bgcd(a, b) { a = babs(a); b = babs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
  function Q(n, d) {
    n = BigInt(n); d = d === undefined ? 1n : BigInt(d);
    if (d === 0n) throw new Error('division by zero');
    if (d < 0n) { n = -n; d = -d; }
    const g = bgcd(n, d) || 1n; return { n: n / g, d: d / g };
  }
  const q0 = Q(0), q1 = Q(1);
  const qadd = (a, b) => Q(a.n * b.d + b.n * a.d, a.d * b.d);
  const qsub = (a, b) => Q(a.n * b.d - b.n * a.d, a.d * b.d);
  const qmul = (a, b) => Q(a.n * b.n, a.d * b.d);
  const qdiv = (a, b) => Q(a.n * b.d, a.d * b.n);
  const qneg = a => ({ n: -a.n, d: a.d });
  const qeq = (a, b) => a.n === b.n && a.d === b.d;
  const qzero = a => a.n === 0n;
  function qstr(a) { return a.d === 1n ? a.n.toString() : a.n.toString() + '/' + a.d.toString(); }
  Object.assign(C, { Q, q0, q1, qadd, qsub, qmul, qdiv, qneg, qeq, qzero, qstr, bgcd });

  const O = {
    zero: () => Array.from({ length: 8 }, () => q0),
    unit: k => Array.from({ length: 8 }, (_, i) => (i === k ? q1 : q0)),
    add: (x, y) => x.map((c, i) => qadd(c, y[i])),
    sub: (x, y) => x.map((c, i) => qsub(c, y[i])),
    scale: (x, a) => x.map(c => qmul(c, a)),
    neg: x => x.map(qneg),
    bar: x => x.map((c, i) => (i ? qneg(c) : c)),
    eq: (x, y) => x.every((c, i) => qeq(c, y[i])),
    isZero: x => x.every(qzero),
    dot: (x, y) => x.reduce((s, c, i) => qadd(s, qmul(c, y[i])), q0),
    mul(x, y) {
      const r = O.zero();
      for (let i = 0; i < 8; i++) {
        if (qzero(x[i])) continue;
        for (let j = 0; j < 8; j++) {
          if (qzero(y[j])) continue;
          const k = i * 8 + j, p = qmul(x[i], y[j]);
          r[MK[k]] = MS[k] > 0 ? qadd(r[MK[k]], p) : qsub(r[MK[k]], p);
        }
      }
      return r;
    },
    fromInts: (v, d) => v.map(c => Q(c, d === undefined ? 1 : d)),
  };
  O.norm = x => O.dot(x, x);
  O.real = x => x[0];
  // denominator lcm and doubled integer form
  O.den = x => x.reduce((m, c) => m / bgcd(m, c.d) * c.d, 1n);
  O.half = x => O.scale(x, Q(1, 2));
  C.O = O;

  // x in L ?  (BigInt rational form)
  function inLQ(x) {
    const Y = [];
    for (const c of x) { const v = qmul(c, Q(2)); if (v.d !== 1n) return false; Y.push(v.n); }
    let ev = true, od = true, s = 0n;
    for (const c of Y) { if (c % 2n === 0n) od = false; else ev = false; s += c; }
    const m = ((s % 4n) + 4n) % 4n;
    return (ev && m === 0n) || (od && m === 2n);
  }
  C.inLQ = inLQ;

  // membership in the sublattices Lt, tL, 2L, D8, for a rational octonion x and t with t tbar = 2
  C.member = function (x, t) {
    const tb = O.bar(t), h = Q(1, 2);
    return {
      L: inLQ(x),
      twoL: inLQ(O.scale(x, h)),
      D8: x.every(c => c.d === 1n) && inLQ(x),
      Lt: inLQ(O.scale(O.mul(x, tb), h)),      // x in L t     iff  (1/2) x tbar in L
      Ltb: inLQ(O.scale(O.mul(x, t), h)),      // x in L tbar  iff  (1/2) x t in L
      tL: inLQ(O.scale(O.mul(tb, x), h)),      // x in t L     iff  (1/2) tbar x in L
      tbL: inLQ(O.scale(O.mul(t, x), h)),
    };
  };

  // ---------------- parsing and formatting ----------------
  // Accepts 8 numbers ("-1/2, 1/2, ...") or an expression in 1, i0..i6, s, sb (s-bar), t, tb, x, y,
  // with +, -, numbers (3, -1/2, 0.25, ½), parentheses and products (* or juxtaposition, left to right).
  function parseOct(str, env) {
    env = env || {};
    const src = String(str).trim().replace(/[₀₁₂₃₄₅₆₇₈₉]/g, d => String('₀₁₂₃₄₅₆₇₈₉'.indexOf(d))).replace(/½/g, '(1/2)').replace(/[−–]/g, '-').replace(/[·×]/g, '*').replace(/s̄/g, 'sb').replace(/t̄/g, 'tb');
    if (!src) throw new Error('empty');
    const parts = src.replace(/^[\[(]\s*|\s*[\])]$/g, '').split(/[\s,;]+/).filter(Boolean);
    if (parts.length === 8 && parts.every(p => /^[+-]?\d+(\/\d+)?$|^[+-]?\d*\.\d+$/.test(p))) return parts.map(parseNum);
    const s = src.replace(/\s+/g, '');
    let pos = 0;
    const peek = () => s[pos];
    const toOct = v => (v.scalar ? O.scale(O.unit(0), v.scalar) : v);
    const add = (a, b) => (a.scalar && b.scalar ? { scalar: qadd(a.scalar, b.scalar) } : O.add(toOct(a), toOct(b)));
    const sub = (a, b) => (a.scalar && b.scalar ? { scalar: qsub(a.scalar, b.scalar) } : O.sub(toOct(a), toOct(b)));
    const neg = a => (a.scalar ? { scalar: qneg(a.scalar) } : O.neg(a));
    const mul = (a, b) => {
      if (a.scalar && b.scalar) return { scalar: qmul(a.scalar, b.scalar) };
      if (a.scalar) return O.scale(b, a.scalar);
      if (b.scalar) return O.scale(a, b.scalar);
      return O.mul(a, b);
    };
    function expr() {
      let v = term();
      while (peek() === '+' || peek() === '-') { const op = s[pos++]; const w = term(); v = op === '+' ? add(v, w) : sub(v, w); }
      return v;
    }
    function term() {
      let sign = 1;
      while (peek() === '+' || peek() === '-') { if (s[pos++] === '-') sign = -sign; }
      let v = factor();
      while (pos < s.length && peek() !== '+' && peek() !== '-' && peek() !== ')') {
        if (peek() === '*') pos++;
        v = mul(v, factor());
      }
      return sign < 0 ? neg(v) : v;
    }
    function factor() {
      if (pos >= s.length) throw new Error('expression ends too early');
      if (peek() === '(') { pos++; const v = expr(); if (s[pos++] !== ')') throw new Error('missing )'); return v; }
      let m = /^(\d+\.\d*|\.\d+|\d+)(\/\d+)?/.exec(s.slice(pos));
      if (m) { pos += m[0].length; return { scalar: parseNum(m[0]) }; }
      m = /^(i[0-6]|sb|tb|s|t|x|y)/.exec(s.slice(pos));
      if (m) {
        pos += m[0].length; const k = m[0];
        if (k[0] === 'i') return O.unit(1 + +k[1]);
        if (k === 's') return S.s;
        if (k === 'sb') return S.sb;
        if (env[k]) return env[k];
        throw new Error(k + ' is not defined here');
      }
      throw new Error('cannot read "' + s.slice(pos, pos + 6) + '"');
    }
    const v = expr();
    if (pos !== s.length) throw new Error('unexpected "' + s.slice(pos, pos + 6) + '"');
    return toOct(v);
  }
  function parseNum(p) {
    if (/^[+-]?\d*\.\d+$|^[+-]?\d+\.\d*$/.test(p)) {
      const neg = p[0] === '-'; p = p.replace(/^[+-]/, '');
      const [a, b = ''] = p.split('.'); return Q((neg ? -1n : 1n) * BigInt((a || '0') + b), 10n ** BigInt(b.length));
    }
    const [a, b] = p.split('/'); return Q(BigInt(a), b ? BigInt(b) : 1n);
  }
  C.parseOct = parseOct; C.parseNum = parseNum;

  const SUB = '₀₁₂₃₄₅₆';
  C.unitName = k => (k === 0 ? '1' : 'i' + SUB[k - 1]);
  // "(1/2)(-1, 1, 1, 1, 1, 1, 1, 1)" style
  C.fmtVec = function (x) {
    const d = O.den(x);
    const ints = x.map(c => c.n * (d / c.d));
    const body = ints.map(v => (v < 0n ? '−' + (-v) : '' + v)).join(', ');
    return d === 1n ? '(' + body + ')' : '(1/' + d + ')·(' + body + ')';
  };
  // "½(−1 + i₀ + … )" style
  C.fmtExpr = function (x) {
    if (O.isZero(x)) return '0';
    const d = O.den(x);
    const ints = x.map(c => c.n * (d / c.d));
    let g = 0n; for (const v of ints) g = bgcd(g, v);
    const terms = [];
    ints.forEach((v, k) => {
      if (!v) return; const w = v / g, a = w < 0n ? -w : w;
      const coef = a === 1n && k ? '' : a.toString();
      terms.push({ neg: w < 0n, k, s: coef + (k ? C.unitName(k) : '') });
    });
    const body = terms.map((t, i) => (i ? (t.neg ? ' − ' : ' + ') : (t.neg ? '−' : '')) + t.s).join('');
    const pre = Q(g, d);
    if (pre.n === 1n && pre.d === 1n) return body;
    const ps = pre.d === 1n ? pre.n.toString() : (pre.n === 1n && pre.d === 2n ? '½' : qstr(pre));
    if (terms.length === 1 && !terms[0].neg) return terms[0].k === 0 ? ps : ps + terms[0].s;
    return ps + '(' + body + ')';
  };

  // ---------------- named elements ----------------
  const S = {};
  S.s = parseOct('-1/2,1/2,1/2,1/2,1/2,1/2,1/2,1/2');
  S.sb = O.bar(S.s);
  C.S = S;
  // the 128 elements t = (-1 +- i_0 +- ... +- i_6)/2, indexed by a 7-bit mask of minus signs (bit a set: coefficient of i_a is -1/2)
  C.tFromMask = m => [-1, ...Array.from({ length: 7 }, (_, a) => ((m >> a) & 1 ? -1 : 1))];   // doubled
  C.tQ = m => C.tFromMask(m).map(c => Q(c, 2));
  C.maskOfT = T => T.slice(1).reduce((m, c, a) => m | (c < 0 ? 1 << a : 0), 0);
  C.barMask = m => m ^ 127;

  // ---------------- L: basis, coordinates, labels (doubled integers) ----------------
  // B2: rows are 2 * basis vectors (HNF of the doubled roots); coords(x) = (2x) K / 4
  const B2 = [[1, 1, 1, 1, 1, 1, 1, -1], [0, 2, 0, 2, 2, 2, 2, -2], [0, 0, 2, 2, 2, 2, 2, -2], [0, 0, 0, 2, 4, 2, 2, -2], [0, 0, 0, 0, 2, -2, 0, 0], [0, 0, 0, 0, 0, 2, -2, 0], [0, 0, 0, 0, 0, 0, 2, -2], [0, 0, 0, 0, 0, 0, 0, 4]];
  const KL = [[4, -2, -2, 2, -2, -2, -2, -1], [0, 2, 0, -2, 2, 2, 2, 1], [0, 0, 2, -2, 2, 2, 2, 1], [0, 0, 0, 2, -4, -6, -8, -3], [0, 0, 0, 0, 2, 2, 2, 1], [0, 0, 0, 0, 0, 2, 2, 1], [0, 0, 0, 0, 0, 0, 2, 1], [0, 0, 0, 0, 0, 0, 0, 1]];
  C.B2 = B2;
  function inL2(Y) {
    let ev = true, od = true, s = 0;
    for (const c of Y) {
      if (!Number.isInteger(c)) return false;
      if (c % 2 === 0) od = false; else ev = false; s += c;
    }
    const m = ((s % 4) + 4) % 4;
    return (ev && m === 0) || (od && m === 2);
  }
  C.inL2 = inL2;
  function coordsL(Y) {
    const c = [0, 0, 0, 0, 0, 0, 0, 0];
    for (let k = 0; k < 8; k++) { const y = Y[k]; if (y) for (let i = 0; i < 8; i++) c[i] += y * KL[k][i]; }
    for (let i = 0; i < 8; i++) c[i] /= 4;
    return c;
  }
  C.coordsL = coordsL;
  function mask2(Y) { const c = coordsL(Y); let m = 0; for (let i = 0; i < 8; i++) if (((c[i] % 2) + 2) % 2 === 1) m |= 1 << i; return m; }
  C.mask2 = mask2;
  const half = v => v.map(c => c / 2), quarter = v => v.map(c => c / 4);
  // products of doubled L vectors by doubled t: 2(x t) = (2x)(2t)/2
  C.rmul = (Y, T) => half(mulI(Y, T));
  C.lmul = (T, Y) => half(mulI(T, Y));
  // label of x in L / (structure image): right: x -> x tbar mod 2L (kernel L t); left: x -> tbar x mod 2L (kernel t L)
  C.labelU = (Y, T, side) => mask2(side === 'L' ? half(mulI(C.barI(T), Y)) : half(mulI(Y, C.barI(T))));
  C.labelV = (Y, T, side) => mask2(side === 'L' ? half(mulI(T, Y)) : half(mulI(Y, T)));
  C.inLt2 = (Y, T) => inL2(quarter(mulI(Y, C.barI(T))));
  C.intL2 = (Y, T) => inL2(quarter(mulI(C.barI(T), Y)));
  C.basisL2 = () => B2.map(r => r.slice());

  // F2 helpers on bitmasks
  function basis2(rows) {
    const B = [];
    for (let v of rows) {
      for (const b of B) { const hb = 31 - Math.clz32(b); if ((v >>> hb) & 1) v ^= b; }
      if (v) { B.push(v); B.sort((a, b) => b - a); }
    }
    return B;
  }
  C.basis2 = basis2;
  C.rank2 = rows => basis2(rows).length;
  C.popParity = function (x) { x ^= x >>> 16; x ^= x >>> 8; x ^= x >>> 4; x ^= x >>> 2; x ^= x >>> 1; return x & 1; };
  // nullspace (functionals) of rows given as bitmasks over nbits: f with parity(row & f) = 0 for all rows
  C.null2 = function (rows, nbits) {
    // row reduce to RREF
    const R = []; const pivs = [];
    for (let v of rows) {
      for (let i = 0; i < R.length; i++) if ((v >>> pivs[i]) & 1) v ^= R[i];
      if (!v) continue;
      const p = 31 - Math.clz32(v);
      for (let i = 0; i < R.length; i++) if ((R[i] >>> p) & 1) R[i] ^= v;
      R.push(v); pivs.push(p);
    }
    const isPiv = new Set(pivs), out = [];
    for (let f = 0; f < nbits; f++) {
      if (isPiv.has(f)) continue;
      let v = 1 << f;
      for (let i = 0; i < R.length; i++) if ((R[i] >>> f) & 1) v |= 1 << pivs[i];
      out.push(v >>> 0);
    }
    return out;
  };

  // ---------------- shells of L ----------------
  // all doubled vectors Y in L with |x|^2 = n for even n <= maxN; returned as {n: Int8Array(count*8)}
  C.shells = function (maxN) {
    const lim = 4 * maxN, out = {}, buf = {};
    for (let n = 2; n <= maxN; n += 2) buf[n] = [];
    const Y = new Int8Array(8);
    function rec(k, ss, sum, vals, minsq, needMod) {
      if (k === 8) {
        if (ss === 0 || ((sum % 4) + 4) % 4 !== needMod) return;
        const n = ss / 4; if (buf[n]) buf[n].push(...Y);
        return;
      }
      for (const v of vals) {
        const ns = ss + v * v;
        if (ns + (7 - k) * minsq > lim) continue;
        Y[k] = v; rec(k + 1, ns, sum + v, vals, minsq, needMod);
      }
    }
    let m = 0; while ((2 * m + 2) * (2 * m + 2) <= lim) m++;
    const ev = []; for (let v = -2 * m; v <= 2 * m; v += 2) ev.push(v);
    let o = 0; while ((2 * o + 3) * (2 * o + 3) + 7 <= lim) o++;
    const od = []; for (let v = -(2 * o + 1); v <= 2 * o + 1; v += 2) od.push(v);
    rec(0, 0, 0, ev, 0, 0);
    rec(0, 0, 0, od, 1, 2);
    for (const n in buf) out[n] = Int8Array.from(buf[n]);
    return out;
  };

  // ---------------- binary codes ----------------
  const popc = x => { let c = 0; while (x) { x &= x - 1; c++; } return c; };
  C.popc = popc;
  C.codewords = gens => { let W = [0]; for (const g of gens) { if (W.includes(g)) continue; W = W.concat(W.map(w => w ^ g)); } return W.sort((a, b) => a - b); };
  C.dual = (gens, n) => C.null2(gens, n);
  // all subspaces of F2^n, as sorted codeword lists, grouped by coordinate permutation
  C.allCodes = function (n) {
    const N = 1 << n, subs = new Map();
    (function rec(start, gens) {
      const W = C.codewords(gens), k = W.join(',');
      if (!subs.has(k)) subs.set(k, W);
      for (let v = start; v < N; v++) if (!W.includes(v)) rec(v + 1, gens.concat(v));
    })(1, []);
    const perms = permutations(n), seen = new Map();
    for (const W of subs.values()) {
      let best = null;
      for (const p of perms) { const img = W.map(w => applyPerm(w, p)).sort((a, b) => a - b).join(','); if (best === null || img < best) best = img; }
      if (!seen.has(best)) seen.set(best, { words: W, count: 0 });
      seen.get(best).count++;
    }
    return [...seen.values()].map(o => ({ words: o.words, gens: basis2(o.words.filter(Boolean)), count: o.count, n }))
      .sort((a, b) => a.gens.length - b.gens.length || a.words.join(',').localeCompare(b.words.join(',')));
  };
  function permutations(n) { const out = []; const a = [...Array(n).keys()]; (function rec(k) { if (k === n) { out.push(a.slice()); return; } for (let i = k; i < n; i++) { [a[k], a[i]] = [a[i], a[k]]; rec(k + 1); [a[k], a[i]] = [a[i], a[k]]; } })(0); return out; }
  function applyPerm(w, p) { let r = 0; for (let i = 0; i < p.length; i++) if ((w >> i) & 1) r |= 1 << p[i]; return r; }
  C.wordStr = (w, n) => Array.from({ length: n }, (_, i) => (w >> i) & 1).join('');

  // ---------------- the code map Lambda(C) ----------------
  // label bins: for each shell n, counts by (u << 8 | v); zero vector included as shell 0
  C.labelBins = function (shells, T, side) {
    const bins = { 0: new Int32Array(65536) }; bins[0][0] = 1;
    const Ys = new Array(8);
    for (const n in shells) {
      const A = shells[n], b = new Int32Array(65536);
      for (let i = 0; i < A.length; i += 8) {
        for (let k = 0; k < 8; k++) Ys[k] = A[i + k];
        b[(C.labelU(Ys, T, side) << 8) | C.labelV(Ys, T, side)]++;
      }
      bins[n] = b;
    }
    return bins;
  };
  function tuples(vals, n) { let out = [[]]; for (let i = 0; i < n; i++) { const nx = []; for (const t of out) for (const v of vals) nx.push(t.concat(v)); out = nx; } return out; }
  // (u_1..u_n) allowed iff XOR over each check word vanishes
  function allowed(vals, n, checks) { return tuples(vals, n).filter(t => checks.every(h => { let x = 0; for (let i = 0; i < n; i++) if ((h >> i) & 1) x ^= t[i]; return x === 0; })); }
  function compositions(total, parts, allowedParts) {
    const out = []; const cur = [];
    (function rec(k, rem) { if (k === parts) { if (rem === 0) out.push(cur.slice()); return; } for (const a of allowedParts) if (a <= rem) { cur.push(a); rec(k + 1, rem - a); cur.pop(); } })(0, total);
    return out;
  }
  // theta coefficients N = 1..maxNN of Lambda(C) (N = (1/2) sum |x_i|^2), from label bins
  C.codeTheta = function (gens, n, bins, maxNN) {
    const dualGens = C.dual(gens, n);
    const used = new Set(); for (const k in bins) { const b = bins[k]; for (let i = 0; i < 65536; i++) if (b[i]) used.add(i); }
    const Uvals = [...new Set([...used].map(i => i >> 8))], Vvals = [...new Set([...used].map(i => i & 255))];
    const VU = allowed(Uvals, n, dualGens), VV = allowed(Vvals, n, gens);
    const parts = Object.keys(bins).map(Number);
    const theta = [1];
    for (let NN = 1; NN <= maxNN; NN++) {
      let tot = 0;
      for (const comp of compositions(2 * NN, n, parts)) {
        const bs = comp.map(m => bins[m]);
        for (const u of VU) for (const v of VV) {
          let p = 1;
          for (let i = 0; i < n && p; i++) p *= bs[i][(u[i] << 8) | v[i]];
          tot += p;
        }
      }
      theta.push(tot);
    }
    return { theta, sizeU: VU.length, sizeV: VV.length, dual: dualGens };
  };
  // explicit vectors of N = 2 (roots) of Lambda(C), and their root system
  C.codeRoots = function (gens, n, shells, T, side) {
    const dualGens = C.dual(gens, n);
    const okTuple = (U, V) => dualGens.every(h => { let x = 0; for (let i = 0; i < n; i++) if ((h >> i) & 1) x ^= U[i]; return x === 0; }) &&
      gens.every(g => { let x = 0; for (let i = 0; i < n; i++) if ((g >> i) & 1) x ^= V[i]; return x === 0; });
    const lab = A => { const out = []; const Y = new Array(8); for (let i = 0; i < A.length; i += 8) { for (let k = 0; k < 8; k++) Y[k] = A[i + k]; out.push([C.labelU(Y, T, side), C.labelV(Y, T, side), i]); } return out; };
    const L4 = lab(shells[4]), L2 = lab(shells[2]);
    const roots = [];
    for (let p = 0; p < n; p++) for (const [u, v, i] of L4) {
      const U = new Array(n).fill(0), V = new Array(n).fill(0); U[p] = u; V[p] = v;
      if (okTuple(U, V)) { const r = new Int8Array(8 * n); r.set(shells[4].subarray(i, i + 8), 8 * p); roots.push(r); }
    }
    for (let p = 0; p < n; p++) for (let q = p + 1; q < n; q++) for (const [u1, v1, i] of L2) for (const [u2, v2, j] of L2) {
      const U = new Array(n).fill(0), V = new Array(n).fill(0); U[p] = u1; V[p] = v1; U[q] = u2; V[q] = v2;
      if (okTuple(U, V)) { const r = new Int8Array(8 * n); r.set(shells[2].subarray(i, i + 8), 8 * p); r.set(shells[2].subarray(j, j + 8), 8 * q); roots.push(r); }
    }
    return { roots, system: C.rootSystem(roots) };
  };
  // components of a root set under non-orthogonality, each identified by (count, rank)
  C.rootSystem = function (roots) {
    const R = roots.length, par = Int32Array.from({ length: R }, (_, i) => i);
    const find = i => { while (par[i] !== i) { par[i] = par[par[i]]; i = par[i]; } return i; };
    const dim = R ? roots[0].length : 0;
    for (let i = 0; i < R; i++) for (let j = i + 1; j < R; j++) {
      const a = roots[i], b = roots[j]; let s = 0; for (let k = 0; k < dim; k++) s += a[k] * b[k];
      if (s) { const x = find(i), y = find(j); if (x !== y) par[x] = y; }
    }
    const comp = new Map(); for (let i = 0; i < R; i++) { const r = find(i); if (!comp.has(r)) comp.set(r, []); comp.get(r).push(roots[i]); }
    const parts = [...comp.values()].map(vs => { const k = rankModP(vs); return { count: vs.length, rank: k, name: rootName(vs.length, k) }; });
    parts.sort((a, b) => b.count - a.count);
    const names = new Map(); for (const p of parts) names.set(p.name, (names.get(p.name) || 0) + 1);
    const label = parts.length ? [...names.entries()].map(([nm, c]) => nm + (c > 1 ? sup(c) : '')).join(' + ') : '∅';
    return { parts, label, count: R };
  };
  const SUP = '⁰¹²³⁴⁵⁶⁷⁸⁹';
  function sup(n) { return String(n).split('').map(d => SUP[+d]).join(''); }
  function rootName(r, k) {
    if (r === 72 && k === 6) return 'E₆'; if (r === 126 && k === 7) return 'E₇'; if (r === 240 && k === 8) return 'E₈';
    if (r === k * (k + 1)) return 'A' + subn(k);
    if (k >= 4 && r === 2 * k * (k - 1)) return 'D' + subn(k);
    return '?' + r + '/' + k;
  }
  function subn(n) { return String(n).split('').map(d => '₀₁₂₃₄₅₆₇₈₉'[+d]).join(''); }
  function rankModP(vs) {
    const P = 32749, rows = vs.map(v => Array.from(v, x => ((x % P) + P) % P));
    let r = 0; const m = rows.length ? rows[0].length : 0;
    for (let c = 0; c < m && r < rows.length; c++) {
      let p = -1; for (let i = r; i < rows.length; i++) if (rows[i][c]) { p = i; break; }
      if (p < 0) continue;[rows[r], rows[p]] = [rows[p], rows[r]];
      const inv = modInv(rows[r][c], P);
      for (let i = 0; i < rows.length; i++) if (i !== r && rows[i][c]) { const f = rows[i][c] * inv % P; for (let k = c; k < m; k++) rows[i][k] = ((rows[i][k] - f * rows[r][k]) % P + P) % P; }
      r++;
    }
    return r;
  }
  function modInv(a, p) { let [o, r] = [a, p], [x, y] = [1, 0]; while (r) { const q = Math.floor(o / r);[o, r] = [r, o - q * r];[x, y] = [y, x - q * y]; } return ((x % p) + p) % p; }

  // ---------------- Leech lattices ----------------
  // bases are 24 x 24 integers, vectors = rows / 8; form <x,y> = (1/2) sum x.y, so G = B B^T / 128
  C.prepLattice = function (B) {
    const n = 24, G = B.map(x => B.map(y => { let s = 0; for (let k = 0; k < 24; k++) s += x[k] * y[k]; return s / 128; }));
    const M = G.map((r, i) => [...r, ...r.map((_, j) => +(i === j))]);
    for (let c = 0; c < n; c++) {
      let p = c; for (let r = c + 1; r < n; r++) if (Math.abs(M[r][c]) > Math.abs(M[p][c])) p = r;
      [M[c], M[p]] = [M[p], M[c]]; const pv = M[c][c];
      for (let k = 0; k < 2 * n; k++) M[c][k] /= pv;
      for (let r = 0; r < n; r++) if (r !== c) { const f = M[r][c]; if (f) for (let k = 0; k < 2 * n; k++) M[r][k] -= f * M[c][k]; }
    }
    const Gi = M.map(r => r.slice(n).map(Math.round));
    const unimod = G.every((r, i) => r.every((_, j) => r.reduce((s, v, k) => s + v * Gi[k][j], 0) === +(i === j)));
    const even = G.every((r, i) => r.every(Number.isInteger) && G[i][i] % 2 === 0);
    return { B, G, Gi, unimod, even };
  };
  // matrix (scaled by 256) of a slot-wise operator restricted to slot k: rows = coords of (0,..,A_k b_ik,..,0)
  C.slotMatrix = function (lat, k, side, T) {
    const { B, Gi } = lat, out = new Int32Array(576);
    const S = new Array(24);
    for (let i = 0; i < 24; i++) {
      const b = B[i].slice(8 * k, 8 * k + 8);
      const P = side === 'L' ? mulI(T, b) : mulI(b, T);          // = 16 * (t b) or 16 * (b t)
      for (let j = 0; j < 24; j++) { const bj = B[j]; let s = 0; for (let a = 0; a < 8; a++) s += P[a] * bj[8 * k + a]; S[j] = s; }   // 256 <a_i, b_j>
      for (let l = 0; l < 24; l++) { const g = Gi[l]; let s = 0; for (let j = 0; j < 24; j++) if (g[j]) s += g[j] * S[j]; out[i * 24 + l] = s; }
    }
    return out;
  };
  // full matrix of a slot-wise operator ops = [{side, T} x 3]; returns {M (integers) | null if not integral, raw}
  C.opMatrix = function (lat, ops) {
    const raw = new Int32Array(576);
    ops.forEach((o, k) => { const m = C.slotMatrix(lat, k, o.side, o.T); for (let e = 0; e < 576; e++) raw[e] += m[e]; });
    let integral = true; for (let e = 0; e < 576; e++) if (raw[e] % 256 !== 0) { integral = false; break; }
    if (!integral) {
      let den = 1; for (let e = 0; e < 576; e++) { let d = 256 / gcdN(Math.abs(raw[e]) % 256 || 256, 256); if (d > den) den = d; }
      return { M: null, den };
    }
    const M = []; for (let i = 0; i < 24; i++) M.push(Array.from(raw.subarray(i * 24, i * 24 + 24), x => x / 256));
    return { M, den: 1 };
  };
  function gcdN(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
  C.matMul = (X, Y) => X.map(r => Y[0].map((_, j) => r.reduce((s, v, k) => s + v * Y[k][j], 0)));
  C.rowMasks = M => M.map(r => r.reduce((m, v, j) => (Math.abs(v) % 2 ? m | (1 << j) : m), 0) >>> 0);

  // Fincke-Pohst: all x with x^T G x = target (one of each +-pair), as Int8Array rows; chunked through a callback
  C.enumerate = function (G, target, onChunk, onDone, opts) {
    opts = opts || {};
    const n = G.length, qm = G.map(r => Float64Array.from(r));
    for (let i = 0; i < n; i++) { for (let j = i + 1; j < n; j++) { qm[j][i] = qm[i][j]; qm[i][j] = qm[i][j] / qm[i][i]; } for (let k = i + 1; k < n; k++) for (let l = k; l < n; l++) qm[k][l] -= qm[k][i] * qm[i][l]; }
    const Cb = target + 1e-6, x = new Int32Array(n), T = new Float64Array(n), U = new Float64Array(n), UB = new Int32Array(n);
    let i = n - 1, state = 2; T[i] = Cb; U[i] = 0;
    const found = []; let startTop = null;
    const step = () => {
      const tEnd = Date.now() + (opts.slice || 40); let ops = 0;
      for (;;) {
        if (state === 2) { const Z = Math.sqrt(Math.max(0, T[i] / qm[i][i])); UB[i] = Math.floor(Z - U[i]); x[i] = Math.ceil(-Z - U[i]) - 1; if (i === n - 1 && startTop === null) startTop = x[i] + 1; state = 3; }
        x[i]++;
        if (x[i] > UB[i]) { i++; if (i >= n) { onDone(found); return; } continue; }
        if (i > 0) { let s = 0; for (let j = i; j < n; j++) s += qm[i - 1][j] * x[j]; U[i - 1] = s; T[i - 1] = T[i] - qm[i][i] * (x[i] + U[i]) ** 2; i--; state = 2; continue; }
        let zero = true; for (let a = 0; a < n; a++) if (x[a]) { zero = false; break; }
        if (zero) { onDone(found); return; }
        let Qx = 0; for (let a = 0; a < n; a++) { if (!x[a]) continue; let s = 0; for (let b = 0; b < n; b++) if (x[b]) s += G[a][b] * x[b]; Qx += x[a] * s; }
        if (Qx === target) found.push(Int8Array.from(x));
        if ((++ops & 255) === 0 && Date.now() > tEnd) break;
      }
      const frac = startTop === null ? 0 : (x[n - 1] - startTop) / Math.max(1, -startTop);
      onChunk(found.length, frac, step);
    };
    step();
  };

  // labels of minimal vectors (coefficient rows, one per +-pair) for a structure with integer matrix M
  C.structureLabels = function (mins, M) {
    const fu = C.null2(C.rowMasks(M), 24);
    const Mb = M.map((r, i) => r.map((v, j) => -(i === j ? 1 : 0) - v));
    const fv = C.null2(C.rowMasks(Mb), 24);
    const N = mins.length, lu = new Uint16Array(N), lv = new Uint16Array(N);
    for (let a = 0; a < N; a++) {
      const x = mins[a]; let m = 0; for (let j = 0; j < 24; j++) if (x[j] & 1) m |= 1 << j;
      let u = 0, v = 0;
      for (let k = 0; k < fu.length; k++) u |= C.popParity(m & fu[k]) << k;
      for (let k = 0; k < fv.length; k++) v |= C.popParity(m & fv[k]) << k;
      lu[a] = u; lv[a] = v;
    }
    return { lu, lv, ku: fu.length, kv: fv.length };
  };
  // norm-6 vectors of the Barnes tensor product Gamma(A): triples of minimal vectors, a = b = c mod Lambda A, a+b+c = 0 mod Lambda Abar.
  // mins hold one vector of each +-pair; both signs carry the same labels, so the total is 8 x the count over representatives.
  C.norm6 = function (lab) {
    const { lu, lv, ku } = lab, nCls = 1 << ku;
    const start = new Int32Array(nCls + 1); for (let a = 0; a < lu.length; a++) start[lu[a] + 1]++;
    for (let c = 0; c < nCls; c++) start[c + 1] += start[c];
    const ord = new Int32Array(lu.length), fill = start.slice(0, nCls);
    for (let a = 0; a < lu.length; a++) ord[fill[lu[a]]++] = a;
    const cnt = new Int32Array(1 << lab.kv);
    let total = 0; const perClass = new Float64Array(nCls), sizes = new Map();
    for (let c = 0; c < nCls; c++) {
      const a0 = start[c], a1 = start[c + 1]; const sz = 2 * (a1 - a0);
      sizes.set(sz, (sizes.get(sz) || 0) + 1);
      if (a1 === a0) continue;
      for (let a = a0; a < a1; a++) cnt[lv[ord[a]]]++;
      let t = 0;
      for (let a = a0; a < a1; a++) { const va = lv[ord[a]]; for (let b = a0; b < a1; b++) t += cnt[va ^ lv[ord[b]]]; }
      for (let a = a0; a < a1; a++) cnt[lv[ord[a]]] = 0;
      perClass[c] = 8 * t; total += 8 * t;
    }
    const hist = new Map(); for (let c = 1; c < nCls; c++) hist.set(perClass[c], (hist.get(perClass[c]) || 0) + 1);
    return { total, zeroClass: start[1] - start[0], sizes: [...sizes.entries()].sort((a, b) => a[0] - b[0]), hist: [...hist.entries()].sort((a, b) => a[0] - b[0]) };
  };
  // all slot-wise operators x -> (A_1 x_1, A_2 x_2, A_3 x_3), A_k = left or right multiplication by one of the 128 t,
  // that preserve the lattice: 256^3 candidates, found by hashing the slot matrices mod 256 and verified exactly.
  C.choice = c => ({ side: c & 128 ? 'L' : 'R', T: C.tFromMask(c & 127), mask: c & 127 });
  C.scanOps = function (lat) {
    const mats = [0, 1, 2].map(k => Array.from({ length: 256 }, (_, c) => { const o = C.choice(c); const m = C.slotMatrix(lat, k, o.side, o.T); const u = new Uint8Array(576); for (let e = 0; e < 576; e++) u[e] = ((m[e] % 256) + 256) % 256; return u; }));
    let seed = 12345; const rnd = () => (seed = (seed * 1103515245 + 12345) >>> 0) >>> 24;
    const H = 8, R = Array.from({ length: H }, () => Uint8Array.from({ length: 576 }, rnd));
    const hash = m => { const h = new Uint8Array(H); for (let j = 0; j < H; j++) { let s = 0; const r = R[j]; for (let e = 0; e < 576; e++) s += r[e] * m[e]; h[j] = s & 255; } return h; };
    const hs = mats.map(row => row.map(hash));
    const key = h => String.fromCharCode.apply(null, h);
    const idx = new Map(); hs[2].forEach((h, c) => { const k = key(h); if (!idx.has(k)) idx.set(k, []); idx.get(k).push(c); });
    const out = [], tgt = new Uint8Array(H);
    for (let c1 = 0; c1 < 256; c1++) for (let c2 = 0; c2 < 256; c2++) {
      const a = hs[0][c1], b = hs[1][c2];
      for (let j = 0; j < H; j++) tgt[j] = (512 - a[j] - b[j]) & 255;
      const cand = idx.get(key(tgt)); if (!cand) continue;
      const m1 = mats[0][c1], m2 = mats[1][c2];
      for (const c3 of cand) { const m3 = mats[2][c3]; let ok = true; for (let e = 0; e < 576; e++) if ((m1[e] + m2[e] + m3[e]) & 255) { ok = false; break; } if (ok) out.push([c1, c2, c3]); }
    }
    return out;
  };
  C.opsFromChoices = cs => cs.map(c => { const o = C.choice(c); return { side: o.side, T: o.T }; });
  C.NEBE = [[1, 'SL₂(25)', 0], [2, '2.A₆ × D₈', 40320], [3, 'SL₂(13).2', 104832], [4, '(SL₂(5) × A₅).2', 201600], [5, '(SL₂(5) × A₅).2', 201600], [6, 'soluble', 354816], [7, '±PSL₂(7) × (C₇:C₃)', 612864], [8, 'PSL₂(7) × 2.A₇', 1008000], [9, '2.J₂.2', 2419200]];
  C.nebeRows = total => C.NEBE.filter(r => r[2] === total).map(r => r[0]);

  return C;
})();
if (typeof module !== 'undefined') module.exports = Core;
