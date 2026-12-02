(function () {
  'use strict';
  const C = Core, O = C.O;
  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => [...(r || document).querySelectorAll(s)];
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const fmtN = n => (n === null || n === undefined ? '–' : Number(n).toLocaleString('en-US'));
  const store = {
    get(k, d) { try { const v = localStorage.getItem('sslab:' + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem('sslab:' + k, JSON.stringify(v)); } catch (e) { /* storage unavailable */ } },
  };
  let toastTimer = null;
  function toast(msg) { const t = $('#toast'); t.textContent = msg; t.classList.add('on'); clearTimeout(toastTimer); toastTimer = setTimeout(() => t.classList.remove('on'), 1800); }
  const pill = (ok, yes, no) => `<span class="pill ${ok ? 'ok' : 'no'}">${ok ? '✓' : '✗'} ${esc(ok ? yes : (no === undefined ? yes : no))}</span>`;
  const npill = s => `<span class="pill n">${s}</span>`;
  const lazy = f => { let v; return () => (v === undefined ? (v = f()) : v); };

  // ---------------- copy as Markdown ----------------
  const MD = {};
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-copy]'); if (!b) return;
    const text = MD[b.dataset.copy]; if (!text) { toast('Nothing to copy yet'); return; }
    const fallback = () => {
      const ta = document.createElement('textarea'); ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select(); let ok = false; try { ok = document.execCommand('copy'); } catch (err) { ok = false; }
      ta.remove(); toast(ok ? 'Copied as Markdown' : 'Copying is blocked in this view');
    };
    try { navigator.clipboard.writeText(text).then(() => toast('Copied as Markdown'), fallback); } catch (err) { fallback(); }
  });
  const mdTable = (head, rows) => '| ' + head.join(' | ') + ' |\n|' + head.map(() => '---').join('|') + '|\n' + rows.map(r => '| ' + r.join(' | ') + ' |').join('\n');
  const plain = s => String(s).replace(/<sub>(.*?)<\/sub>/g, '_$1').replace(/<sup>(.*?)<\/sup>/g, '^$1').replace(/<[^>]+>/g, '');

  // ---------------- background jobs ----------------
  const LOCAL = makeHandler(C, BASES);
  const JOBS = (function () {
    let w = null, seq = 0; const pending = new Map();
    try {
      const src = $('#core-src').textContent + '\n' + $('#handler-src').textContent + '\nconst BASES = ' + JSON.stringify(BASES) + ';\n' +
        'const H = makeHandler(Core, BASES);\nonmessage = e => { const { id, cmd, args } = e.data; H.run(cmd, args, d => postMessage({ id, type: "progress", data: d })).then(r => postMessage({ id, type: "done", data: r }), err => postMessage({ id, type: "error", error: String((err && err.message) || err) })); };';
      w = new Worker(URL.createObjectURL(new Blob([src], { type: 'text/javascript' })));
      w.onmessage = e => {
        const m = e.data, p = pending.get(m.id); if (!p) return;
        if (m.type === 'progress') { if (p.onProgress) p.onProgress(m.data); return; }
        pending.delete(m.id); if (m.type === 'error') p.reject(new Error(m.error)); else p.resolve(m.data);
      };
      w.onerror = () => { w = null; for (const [id, p] of pending) { pending.delete(id); LOCAL.run(p.cmd, p.args, p.onProgress).then(p.resolve, p.reject); } };
    } catch (e) { w = null; }
    return {
      run(cmd, args, onProgress) {
        if (!w) return LOCAL.run(cmd, args, onProgress);
        return new Promise((resolve, reject) => { const id = ++seq; pending.set(id, { resolve, reject, onProgress, cmd, args }); w.postMessage({ id, cmd, args }); });
      },
    };
  })();
  function progressTo(bar, status) {
    return d => {
      if (bar) bar.style.width = Math.max(2, Math.min(100, 100 * (d.frac || 0))) + '%';
      if (status) status.textContent = d.stage + (d.of ? ` · ${fmtN(d.done)} of ${fmtN(d.of)}` : d.done ? ` · ${fmtN(d.done)}` : '') + '…';
    };
  }

  // ---------------- the multiplier t ----------------
  const okMask = n => (Number.isInteger(n) && n >= 0 && n < 128 ? n : 0);
  const ST = { mask: okMask(store.get('mask', 0)) };
  const tInts = () => C.tFromMask(ST.mask);
  const tRat = () => C.tQ(ST.mask);
  const tSym = m => (m === 0 ? 's' : m === 127 ? 's̄' : 't');
  const tbSym = m => (m === 0 ? 's̄' : m === 127 ? 's' : 't̄');
  const LINESETS = C.LINES.map(l => l.reduce((m, a) => m | (1 << a), 0));
  function maskKind(m) {
    if (m === 0) return 'no minus signs (t = s)';
    if (m === 127) return 'seven minus signs (t = s̄)';
    if (LINESETS.includes(m)) return 'minus signs on a Fano line';
    if (LINESETS.includes(127 ^ m)) return 'minus signs off a Fano line';
    return (C.popc(m) % 2 ? 'odd' : 'even') + ' number of minus signs, other';
  }
  const signStr = m => Array.from({ length: 7 }, (_, a) => ((m >> a) & 1 ? '−' : '+')).join('');
  const multName = m => (m === 0 ? 's' : m === 127 ? 's̄' : 't(' + signStr(m) + ')');

  // Fano plane: i_a at the 7 points, lines {t, t+1, t+3} with arrows a -> b meaning i_a i_b = i_c
  const H = 138.564, Y0 = 18, CY = Y0 + 2 * H / 3, CR = Y0 + H - CY;
  const FP = { 3: [100, Y0], 5: [20, Y0 + H], 6: [180, Y0 + H], 2: [60, Y0 + H / 2], 4: [140, Y0 + H / 2], 1: [100, Y0 + H], 0: [100, CY] };
  function arrow(x, y, dx, dy) {
    const l = Math.hypot(dx, dy), ux = dx / l, uy = dy / l, nx = -uy, ny = ux;
    const p = (a, b) => (x + a * ux + b * nx).toFixed(1) + ',' + (y + a * uy + b * ny).toFixed(1);
    return `<path class="ar" d="M${p(5, 0)} L${p(-4, 3.6)} L${p(-4, -3.6)} Z"/>`;
  }
  const FANO_LINES = (function () {
    let s = '';
    for (const ln of C.LINES) {
      const set = new Set(ln);
      if (set.has(1) && set.has(2) && set.has(4) && !set.has(0)) {
        s += `<circle class="ln" cx="100" cy="${CY.toFixed(2)}" r="${CR.toFixed(2)}"/>`;
        const ang = a => Math.atan2(FP[a][1] - CY, FP[a][0] - 100), mod = v => ((v % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI);
        for (let k = 0; k < 3; k++) {
          const p = ln[k], q = ln[(k + 1) % 3], r = ln[(k + 2) % 3];
          const dq = mod(ang(q) - ang(p)), dr = mod(ang(r) - ang(p));
          const dir = dq < dr ? 1 : -1, span = dir > 0 ? dq : mod(ang(p) - ang(q)), th = ang(p) + dir * span / 2;
          s += arrow(100 + CR * Math.cos(th), CY + CR * Math.sin(th), -dir * Math.sin(th), dir * Math.cos(th));
        }
      } else {
        const mid = set.has(0) ? 0 : ln.find(v => v === 1 || v === 2 || v === 4);
        const [e1, e2] = ln.filter(v => v !== mid);
        s += `<line class="ln" x1="${FP[e1][0]}" y1="${FP[e1][1].toFixed(2)}" x2="${FP[e2][0]}" y2="${FP[e2][1].toFixed(2)}"/>`;
        const rots = [ln, [ln[1], ln[2], ln[0]], [ln[2], ln[0], ln[1]]];
        const fwd = rots.some(r => r[0] === e1 && r[1] === mid && r[2] === e2);
        const [a, b] = fwd ? [e1, e2] : [e2, e1];
        for (const [u, v] of [[a, mid], [mid, b]]) {
          const x = (FP[u][0] + FP[v][0]) / 2, y = (FP[u][1] + FP[v][1]) / 2;
          s += arrow(x, y, FP[v][0] - FP[u][0], FP[v][1] - FP[u][1]);
        }
      }
    }
    return s;
  })();
  const FANOS = [];
  function mountFano(el) {
    el.innerHTML = `<div class="fano"><svg viewBox="0 0 200 176" role="group" aria-label="Fano plane: tap a point to flip the sign of that unit in t"></svg>
      <div class="expr"></div><div class="meta"></div>
      <div class="key"><span><i style="background:var(--accent)"></i>+½</span><span><i style="background:var(--warm)"></i>−½</span><span>arrows: i<sub>a</sub>i<sub>b</sub> = i<sub>c</sub></span></div>
      <div class="row" style="justify-content:center"><button class="btn small" data-set="s">t = s</button><button class="btn small" data-set="sb">t = s̄</button><button class="btn small" data-set="rand">Random t</button></div></div>`;
    const svg = $('svg', el);
    const render = () => {
      let pts = '';
      for (let a = 0; a < 7; a++) {
        const [x, y] = FP[a], minus = (ST.mask >> a) & 1;
        pts += `<g class="pt ${minus ? 'minus' : 'plus'}" data-a="${a}" tabindex="0" role="button" aria-label="i${a}, coefficient ${minus ? 'minus' : 'plus'} one half"><circle cx="${x}" cy="${y.toFixed(2)}" r="13"/><text x="${x - 1}" y="${(y + 4).toFixed(2)}" text-anchor="middle">i<tspan font-size="9" dy="2.5">${a}</tspan></text></g>`;
      }
      svg.innerHTML = FANO_LINES + pts;
      $('.expr', el).textContent = (ST.mask === 0 ? 's = ' : ST.mask === 127 ? 's̄ = ' : 't = ') + C.fmtExpr(tRat());
      $('.meta', el).innerHTML = `<span>${esc(maskKind(ST.mask))}</span><span>·</span><span>index ${ST.mask} of 128</span>`;
    };
    const flip = a => setMask(ST.mask ^ (1 << a));
    svg.addEventListener('click', e => { const g = e.target.closest('.pt'); if (g) flip(+g.dataset.a); });
    svg.addEventListener('keydown', e => { const g = e.target.closest('.pt'); if (g && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); flip(+g.dataset.a); const again = $(`.pt[data-a="${g.dataset.a}"]`, svg); if (again) again.focus(); } });
    el.addEventListener('click', e => { const b = e.target.closest('[data-set]'); if (!b) return; setMask(b.dataset.set === 's' ? 0 : b.dataset.set === 'sb' ? 127 : Math.floor(Math.random() * 128)); });
    FANOS.push(render); render();
  }
  function setMask(m) {
    ST.mask = okMask(m); store.set('mask', ST.mask);
    FANOS.forEach(r => r());
    const p = PANES[ST.tab]; if (p && p.onT) p.onT();
    for (const k in PANES) if (k !== ST.tab && PANES[k].stale) PANES[k].stale();
  }

  // ---------------- L data (main thread) ----------------
  const SH8 = lazy(() => C.shells(8));
  const shellList = n => { const A = SH8()[n], out = []; for (let i = 0; i < A.length; i += 8) out.push(Array.from(A.subarray(i, i + 8))); return out; };
  const ROOTS = lazy(() => shellList(2));
  const N4 = lazy(() => shellList(4));
  const pick = a => a[Math.floor(Math.random() * a.length)];
  const fromY = Y => O.fromInts(Y, 2);
  const LAT_MAIN = { LO: lazy(() => C.prepLattice(BASES.LO)), LP: lazy(() => C.prepLattice(BASES.LP)) };

  function memberRow(x, t) {
    const m = C.member(x, t);
    return [m.L, m.twoL, m.D8, m.Lt, m.Ltb, m.tL, m.tbL];
  }
  const memberHead = mask => ['L', '2L', 'D₈', 'L' + tSym(mask), 'L' + tbSym(mask), tSym(mask) + 'L', tbSym(mask) + 'L'];
  const vcell = x => `<div class="v">${esc(C.fmtExpr(x))}<span class="alt">${esc(C.fmtVec(x))}</span></div>`;

  // ======================================================== MULTIPLY
  const MUL = {
    init() {
      $('#mx').value = store.get('mx', $('#mx').value); $('#my').value = store.get('my', $('#my').value);
      const chipsX = [['s', 's'], ['s̄', 'sb'], ['t', 't'], ['i₀', 'i0'], ['1', '1'], ['random root', '@root'], ['random norm 4', '@n4']];
      const chipsY = [['s', 's'], ['s̄', 'sb'], ['t', 't'], ['t̄', 'tb'], ['i₁', 'i1'], ['x', 'x'], ['random root', '@root']];
      for (const [id, list] of [['mx', chipsX], ['my', chipsY]]) {
        const box = $(`.chips[data-for="${id}"]`);
        box.innerHTML = list.map(([l, v]) => `<button type="button" data-v="${esc(v)}">${esc(l)}</button>`).join('');
        box.addEventListener('click', e => {
          const b = e.target.closest('button'); if (!b) return; let v = b.dataset.v;
          if (v === '@root') v = C.fmtExpr(fromY(pick(ROOTS()))); else if (v === '@n4') v = C.fmtExpr(fromY(pick(N4())));
          $('#' + id).value = v; this.update();
        });
        $('#' + id).addEventListener('input', () => this.update());
      }
      const units = ['1', 'i₀', 'i₁', 'i₂', 'i₃', 'i₄', 'i₅', 'i₆'];
      let h = '<tr><th></th>' + units.map(u => `<th>${u}</th>`).join('') + '</tr>';
      for (let i = 0; i < 8; i++) {
        h += `<tr><th>${units[i]}</th>`;
        for (let j = 0; j < 8; j++) { const k = i * 8 + j, sg = C.MS[k]; h += `<td class="${sg < 0 ? 'neg' : ''}">${sg < 0 ? '−' : ''}${units[C.MK[k]]}</td>`; }
        h += '</tr>';
      }
      $('#mtab').innerHTML = h;
    },
    show() { this.update(); },
    onT() { this.update(); },
    read() {
      const t = tRat(), env = { t, tb: O.bar(t) };
      let x = null, y = null;
      try { x = C.parseOct($('#mx').value, env); $('#mxErr').textContent = ''; } catch (e) { $('#mxErr').textContent = e.message; }
      if (x) { try { y = C.parseOct($('#my').value, Object.assign({ x }, env)); $('#myErr').textContent = ''; } catch (e) { $('#myErr').textContent = e.message; } }
      return { x, y, t };
    },
    update() {
      const { x, y, t } = this.read(); if (!x || !y) return;
      store.set('mx', $('#mx').value); store.set('my', $('#my').value);
      const ts = tSym(ST.mask);
      const xy = O.mul(x, y), yx = O.mul(y, x), com = O.sub(xy, yx), asc = O.sub(O.mul(xy, t), O.mul(x, O.mul(y, t)));
      const rows = [['x', x], ['y', y], ['x·y', xy], ['y·x', yx], ['xy − yx', com], [`(xy)${ts} − x(y${ts})`, asc]];
      const nx = O.norm(x), ny = O.norm(y), nxy = O.norm(xy);
      let h = rows.map(([k, v]) => `<div class="k">${esc(k)}</div>${vcell(v)}`).join('');
      h += `<div class="k">norms</div><div class="v">|x|² = ${C.qstr(nx)}, |y|² = ${C.qstr(ny)}, |xy|² = ${C.qstr(nxy)} ${pill(C.qeq(nxy, C.qmul(nx, ny)), '|xy|² = |x|²|y|²')}</div>`;
      $('#mulKv').innerHTML = h;
      MD.mulOut = '**Products** (t = ' + C.fmtExpr(t) + ')\n\n' + mdTable(['', 'value', 'coordinates'], rows.map(([k, v]) => [k, '`' + C.fmtExpr(v) + '`', '`' + C.fmtVec(v) + '`'])) + `\n\n|x|² = ${C.qstr(nx)}, |y|² = ${C.qstr(ny)}, |xy|² = ${C.qstr(nxy)}`;
      const head = memberHead(ST.mask), items = [['x', x], ['y', y], ['x·y', xy], ['y·x', yx], [ts, t]];
      const mrows = items.map(([k, v]) => [k, memberRow(v, t)]);
      $('#mulTable').innerHTML = '<tr><th></th>' + head.map(c => `<th class="c mr">${esc(c)}</th>`).join('') + '</tr>' +
        mrows.map(([k, r]) => `<tr><td class="mr">${esc(k)}</td>${r.map(b => `<td class="c">${b ? '<span class="yes">✓</span>' : '<span class="nop">·</span>'}</td>`).join('')}</tr>`).join('');
      MD.mulMem = '**Where they lie**\n\n' + mdTable(['', ...head], mrows.map(([k, r]) => [k, ...r.map(b => (b ? '✓' : '·'))]));
    },
  };

  // ======================================================== LEFT & RIGHT
  const LR = {
    cache: {},
    init() {
      $('#lx').value = store.get('lx', $('#lx').value);
      const chips = [['random root', '@root'], ['random norm 4', '@n4'], ['A₆ root i₀ − i₁', 'i0 - i1'], ['2', '2'], ['s', 's'], ['i₀', 'i0'], ['x from Multiply', '@mul']];
      $('#lxChips').innerHTML = chips.map(([l, v]) => `<button type="button" data-v="${esc(v)}">${esc(l)}</button>`).join('');
      $('#lxChips').addEventListener('click', e => {
        const b = e.target.closest('button'); if (!b) return; let v = b.dataset.v;
        if (v === '@root') v = C.fmtExpr(fromY(pick(ROOTS()))); else if (v === '@n4') v = C.fmtExpr(fromY(pick(N4()))); else if (v === '@mul') v = $('#mx').value;
        $('#lx').value = v; this.update();
      });
      $('#lx').addEventListener('input', () => this.update());
      $('#lr128Run').addEventListener('click', () => this.run128());
    },
    show() { this.update(); this.lattice(); },
    onT() { this.update(); this.lattice(); },
    update() {
      const t = tRat(), tb = O.bar(t), ts = tSym(ST.mask), tbs = tbSym(ST.mask);
      let x; try { x = C.parseOct($('#lx').value, { t, tb }); $('#lxErr').textContent = ''; } catch (e) { $('#lxErr').textContent = e.message; return; }
      store.set('lx', $('#lx').value);
      const inL = C.inLQ(x);
      const tx = O.mul(t, x), xt = O.mul(x, t), tbx = O.mul(tb, x), xtb = O.mul(x, tb);
      const prods = [[ts + '·x', tx], ['x·' + ts, xt], [tbs + '·x', tbx], ['x·' + tbs, xtb]];
      let h = `<div class="k">x</div><div class="v">${esc(C.fmtExpr(x))} ${inL ? npill('x ∈ L') : '<span class="pill no">x ∉ L</span>'}<span class="alt">${esc(C.fmtVec(x))}</span></div>`;
      h += prods.map(([k, v]) => `<div class="k">${esc(k)}</div><div class="v">${esc(C.fmtExpr(v))} ${C.inLQ(v) ? '<span class="pill ok">∈ L</span>' : '<span class="pill n">∉ L</span>'}<span class="alt">${esc(C.fmtVec(v))}</span></div>`).join('');
      const flex = O.eq(O.mul(t, xt), O.mul(tx, t));
      h += `<div class="k">laws</div><div class="v">${pill(flex, `${ts}(x${ts}) = (${ts}x)${ts}`)} ${pill(O.eq(tx, xt), `${ts}x = x${ts}`, `${ts}x ≠ x${ts}`)}</div>`;
      $('#lrProdKv').innerHTML = h;
      MD.lrProd = `**Left and right products** (t = ${C.fmtExpr(t)})\n\n` + mdTable(['', 'value', 'in L'], [['x', '`' + C.fmtExpr(x) + '`', inL ? 'yes' : 'no'], ...prods.map(([k, v]) => [k, '`' + C.fmtExpr(v) + '`', C.inLQ(v) ? 'yes' : 'no'])]);

      const D = v => O.sub(O.mul(t, v), O.mul(v, t));
      const Dx = D(x), D2 = D(Dx), D3 = D(D2), cubic = O.eq(D3, O.scale(Dx, C.Q(-7)));
      const y = O.add(O.scale(x, C.Q(7)), D2), z = O.neg(D2);
      const q = C.qdiv(y[1], t[1]);
      const yLine = y.slice(1).every((c, k) => C.qeq(c, C.qmul(q, t[k + 1])));
      const p = C.qdiv(C.qsub(y[0], C.qmul(q, t[0])), C.Q(2));
      const yInt = yLine && p.d === 1n && q.d === 1n;
      const sumEps = z.slice(1).reduce((s, c, k) => C.qadd(s, C.qmul(c, C.qmul(t[k + 1], C.Q(2)))), C.q0);
      const zA6 = C.qzero(z[0]) && C.qzero(sumEps) && C.inLQ(z);
      const ty = O.eq(O.mul(t, y), O.mul(y, t)), tz = O.eq(O.mul(t, z), O.mul(z, tb));
      const xp = O.scale(y, C.Q(1, 7)), xm = O.scale(z, C.Q(1, 7));
      let k = '';
      k += `<div class="k">Dx</div>${vcell(Dx)}<div class="k">D²x</div>${vcell(D2)}`;
      k += `<div class="k">D³x</div><div class="v">${esc(C.fmtExpr(D3))} ${pill(cubic, 'D³x = −7·Dx')}</div>`;
      k += `<div class="k">y = 7x + D²x</div><div class="v">${esc(C.fmtExpr(y))}<span class="alt">${yLine ? `= 2·(${esc(C.qstr(p))}) + (${esc(C.qstr(q))})·${ts}` : 'not on the line ℚ1 + ℚt'} ${pill(yInt, `y ∈ ℤ·2 + ℤ·${ts}`, `y ∉ ℤ·2 + ℤ·${ts}`)}</span></div>`;
      k += `<div class="k">z = −D²x</div><div class="v">${esc(C.fmtExpr(z))}<span class="alt">${pill(C.qzero(z[0]), 'z∞ = 0')} ${pill(C.qzero(sumEps), 'orthogonal to Im ' + ts)} ${pill(C.inLQ(z), 'z ∈ L')}${zA6 ? ' ' + npill('z ∈ A₆') : ''}</span></div>`;
      k += `<div class="k">x₊ = y/7</div>${vcell(xp)}<div class="k">x₋ = z/7</div>${vcell(xm)}`;
      k += `<div class="k">on the parts</div><div class="v">${pill(ty, `${ts}y = y${ts}`)} ${pill(tz, `${ts}z = z${tbs}`)}</div>`;
      if (!inL) k += `<div class="k"></div><div class="v"><span class="alt">x is not in L, so the identities hold over ℚ but the integrality statements of 36.1 need not.</span></div>`;
      $('#lrSplitKv').innerHTML = k;
      MD.lrSplit = `**The split 7x = y + z** (t = ${C.fmtExpr(t)}, x = ${C.fmtExpr(x)})\n\n` + mdTable(['', 'value'], [['Dx', '`' + C.fmtExpr(Dx) + '`'], ['D²x', '`' + C.fmtExpr(D2) + '`'], ['D³x = −7Dx', cubic ? 'yes' : 'no'], ['y = 7x + D²x', '`' + C.fmtExpr(y) + '`' + (yLine ? ` = 2·(${C.qstr(p)}) + (${C.qstr(q)})·${ts}` : '')], ['y ∈ ℤ2 + ℤt', yInt ? 'yes' : 'no'], ['z = −D²x', '`' + C.fmtExpr(z) + '`'], ['z ∈ A₆', zA6 ? 'yes' : 'no'], ['ty = yt; tz = z t̄', (ty ? 'yes' : 'no') + '; ' + (tz ? 'yes' : 'no')]]);
      this.roots(); this.mod2();
    },
    roots() {
      const mask = ST.mask, T = C.tFromMask(mask), Tb = C.barI(T), ts = tSym(mask), tbs = tbSym(mask), R = ROOTS();
      const prods = [[ts + 'r', r => C.lmul(T, r)], ['r' + ts, r => C.rmul(r, T)], [tbs + 'r', r => C.lmul(Tb, r)], ['r' + tbs, r => C.rmul(r, Tb)]];
      const tests = [['L', Y => C.inL2(Y)], ['L' + ts, Y => C.inLt2(Y, T)], ['L' + tbs, Y => C.inLt2(Y, Tb)], [ts + 'L', Y => C.intL2(Y, T)], [tbs + 'L', Y => C.intL2(Y, Tb)], ['2L', Y => C.inL2(Y.map(c => c / 2))]];
      const rows = prods.map(([nm, f]) => { const imgs = R.map(f); return [nm, tests.map(([, g]) => imgs.filter(g).length)]; });
      $('#lrRootTable').innerHTML = '<tr><th>product</th>' + tests.map(([n]) => `<th class="n mr">${esc(n)}</th>`).join('') + '</tr>' +
        rows.map(([nm, cs]) => `<tr><td class="mr">${esc(nm)}</td>${cs.map(c => `<td class="n">${c}</td>`).join('')}</tr>`).join('');
      const same = R.filter(r => { const a = C.lmul(T, r), b = C.rmul(r, T); return a.every((v, i) => v === b[i]); }).length;
      const twist = R.filter(r => { const a = C.lmul(T, r), b = C.rmul(r, Tb); return a.every((v, i) => v === b[i]); }).length;
      $('#lrRootEq').innerHTML = `${npill(`${ts}r = r${ts}: ${same} roots`)} ${npill(`${ts}r = r${tbs}: ${twist} roots (the A₆)`)}`;
      MD.lrRoots = `**Products over the 240 roots** (t = ${C.fmtExpr(tRat())})\n\n` + mdTable(['product', ...tests.map(([n]) => n)], rows.map(([n, cs]) => [n, ...cs])) + `\n\n${ts}r = r${ts} for ${same} roots; ${ts}r = r${tbs} for ${twist} roots.`;
    },
    mod2() {
      const mask = ST.mask, T = C.tFromMask(mask), Tb = C.barI(T), ts = tSym(mask), tbs = tbSym(mask);
      const im = f => C.basis2(C.B2.map(b => C.mask2(f(b))));
      const subs = [[ts + 'L', im(b => C.lmul(T, b))], [tbs + 'L', im(b => C.lmul(Tb, b))], ['L' + ts, im(b => C.rmul(b, T))], ['L' + tbs, im(b => C.rmul(b, Tb))]];
      const inter = (A, B) => A.length + B.length - C.basis2([...A, ...B]).length;
      const M = subs.map(([, A]) => subs.map(([, B]) => inter(A, B)));
      $('#lrMod2Table').innerHTML = '<tr><th></th>' + subs.map(([n]) => `<th class="n mr">${esc(n)}</th>`).join('') + '</tr>' +
        subs.map(([n], i) => `<tr><td class="mr">${esc(n)}</td>${M[i].map((d, j) => `<td class="n">${i === j ? `<b>${d}</b>` : d}</td>`).join('')}</tr>`).join('');
      MD.lrMod2 = `**Intersections modulo 2L** (t = ${C.fmtExpr(tRat())})\n\n` + mdTable(['', ...subs.map(([n]) => n)], subs.map(([n], i) => [n, ...M[i]]));
    },
    lattice() {
      const mask = ST.mask, st = $('#lrSplitSt');
      const render = r => {
        const NN = r.plus.length - 1, cols = [...Array(NN).keys()].map(i => i + 1).filter(n => n % 2 === 0);
        $('#lrSplitTable').innerHTML = '<tr><th></th>' + cols.map(n => `<th class="n">N = ${n}</th>`).join('') + '</tr>' +
          [['Λ₊ (on V₊)', r.plus], ['Λ₋ (on V₋)', r.minus]].map(([nm, th]) => `<tr><td class="mr">${nm}</td>${cols.map(n => `<td class="n">${fmtN(th[n])}</td>`).join('')}</tr>`).join('');
        st.textContent = mask === 0 ? 'With t = s these are the lattices of Computation 36.5.' : 'V± are taken for this t; the lattice is still Wilson’s.';
        MD.lrSplitL = `**Λ_O ∩ V±³** (V± for t = ${C.fmtExpr(tRat())})\n\n` + mdTable(['', ...cols.map(n => 'N = ' + n)], [['Λ₊', ...cols.map(n => r.plus[n])], ['Λ₋', ...cols.map(n => r.minus[n])]]);
      };
      if (this.cache[mask]) { render(this.cache[mask]); return; }
      st.textContent = 'Counting…';
      JOBS.run('splitTheta', { mask, maxNN: 6 }).then(r => { this.cache[mask] = r; if (ST.mask === mask) render(r); }, e => { st.textContent = 'Failed: ' + e.message; });
    },
    run128() {
      const LO = LAT_MAIN.LO(), R = ROOTS(), groups = new Map();
      const im = f => C.basis2(C.B2.map(b => C.mask2(f(b))));
      const inter = (A, B) => A.length + B.length - C.basis2([...A, ...B]).length;
      for (let m = 0; m < 128; m++) {
        const T = C.tFromMask(m), Tb = C.barI(T);
        const both = C.B2.every(b => C.inL2(C.lmul(T, b)) && C.inL2(C.rmul(b, T)));
        const tL = im(b => C.lmul(T, b)), Lt = im(b => C.rmul(b, T)), Ltb = im(b => C.rmul(b, Tb));
        const same = R.filter(r => { const a = C.lmul(T, r), b = C.rmul(r, T); return a.every((v, i) => v === b[i]); }).length;
        const tw = R.filter(r => { const a = C.lmul(T, r), b = C.rmul(r, Tb); return a.every((v, i) => v === b[i]); }).length;
        const Rp = !!C.opMatrix(LO, [0, 1, 2].map(() => ({ side: 'R', T }))).M, Lp = !!C.opMatrix(LO, [0, 1, 2].map(() => ({ side: 'L', T }))).M;
        const row = [maskKind(m).replace(/ \(t = s̄?\)/, ''), both, inter(tL, Lt), inter(tL, Ltb), same, tw, Rp, Lp];
        const key = JSON.stringify(row);
        if (!groups.has(key)) groups.set(key, { row, masks: [] });
        groups.get(key).masks.push(m);
      }
      const G = [...groups.values()].sort((a, b) => a.masks[0] - b.masks[0]);
      const yn = b => (b ? '<span class="yes">yes</span>' : '<span class="nop">no</span>');
      $('#lr128Out').innerHTML = `<table><tr><th class="n">t's</th><th>sign pattern</th><th class="c">tL, Lt ⊆ L</th><th class="n">dim tL∩Lt</th><th class="n">dim tL∩Lt̄</th><th class="n">tr = rt</th><th class="n">tr = rt̄</th><th class="c">R<sub>t</sub> on Λ<sub>O</sub></th><th class="c">L<sub>t</sub> on Λ<sub>O</sub></th><th>examples (click to use)</th></tr>` +
        G.map(g => `<tr><td class="n">${g.masks.length}</td><td>${esc(g.row[0])}</td><td class="c">${yn(g.row[1])}</td><td class="n">${g.row[2]}</td><td class="n">${g.row[3]}</td><td class="n">${g.row[4]}</td><td class="n">${g.row[5]}</td><td class="c">${yn(g.row[6])}</td><td class="c">${yn(g.row[7])}</td><td>${g.masks.slice(0, 4).map(m => `<button class="btn small ghost mono" data-mask="${m}">${esc(signStr(m))}</button>`).join(' ')}${g.masks.length > 4 ? ' …' : ''}</td></tr>`).join('') + '</table>';
      $$('#lr128Out [data-mask]').forEach(b => b.addEventListener('click', () => setMask(+b.dataset.mask)));
      MD.lr128 = '**All 128 multipliers t = ½(−1 ± i₀ ± … ± i₆)**\n\n' + mdTable(['count', 'sign pattern', 'tL, Lt ⊆ L', 'dim tL∩Lt', 'dim tL∩Lt̄', 'tr = rt', 'tr = rt̄', 'R_t on Λ_O', 'L_t on Λ_O'],
        G.map(g => [g.masks.length, g.row[0], g.row[1] ? 'yes' : 'no', g.row[2], g.row[3], g.row[4], g.row[5], g.row[6] ? 'yes' : 'no', g.row[7] ? 'yes' : 'no']));
    },
  };

  // ======================================================== CODE MAP
  const CODES = {
    n: 3, side: 'R', maxNN: 6, sel: null, result: null, list: null, dirty: true, running: false,
    init() {
      const seg = (id, key, after) => {
        $('#' + id).addEventListener('click', e => {
          const b = e.target.closest('button'); if (!b) return;
          $$('#' + id + ' button').forEach(x => x.setAttribute('aria-pressed', x === b ? 'true' : 'false'));
          this[key] = key === 'side' ? b.dataset.v : +b.dataset.v; after();
        });
      };
      seg('cN', 'n', () => this.setN(this.n));
      seg('cSide', 'side', () => { this.markDirty(); this.check(); });
      seg('cMax', 'maxNN', () => this.markDirty());
      $('#cRun').addEventListener('click', () => this.run());
      $('#cWilson').addEventListener('click', () => this.pickCode(3, [7]));
      $('#cSame').addEventListener('click', () => this.pickCode(3, []));
      $('#cRand').addEventListener('click', () => this.random(8));
      $('#cRand2').addEventListener('click', () => this.random(4));
      this.list = C.allCodes(3);
      this.sel = this.list.findIndex(c => c.words.join(',') === '0,7');
      this.inputs(true);
    },
    setN(n) {
      this.n = n; this.sel = null; this.list = C.allCodes(n);
      $$('#cN button').forEach(x => x.setAttribute('aria-pressed', +x.dataset.v === n ? 'true' : 'false'));
      if (n === 4 && this.maxNN > 4) this.setMax(4);
      if (n === 3) this.sel = this.list.findIndex(c => c.words.join(',') === '0,7');
      this.result = null; this.dirty = true; $('#cSt').textContent = ''; $('#cProg').style.width = '0';
      $('#cNLab').textContent = n;
      $('#cTable').innerHTML = `<p class="sub">${n === 4 ? 'Press Run. Length 4 takes a few seconds.' : 'Running…'}</p>`;
      this.inputs();
      if (n <= 3) this.run();
    },
    setMax(v) { this.maxNN = v; $$('#cMax button').forEach(x => x.setAttribute('aria-pressed', +x.dataset.v === v ? 'true' : 'false')); },
    show() { if (this.dirty && this.n <= 3) this.run(); else this.check(); },
    onT() { this.markDirty(); if (this.n <= 3) this.run(); this.check(); },
    stale() { this.markDirty(); },
    markDirty() { this.dirty = true; if (!this.running) $('#cSt').textContent = this.result ? 'Settings changed; press Run.' : ''; },
    run() {
      if (this.running) { this.again = true; return; }
      this.running = true; $('#cRun').disabled = true; $('#cProg').style.width = '2%'; $('#cSt').textContent = 'Running…';
      const args = { n: this.n, maxNN: this.n === 4 ? Math.min(this.maxNN, 6) : this.maxNN, mask: ST.mask, side: this.side };
      const t0 = performance.now();
      JOBS.run('codes', args, progressTo($('#cProg'), $('#cSt'))).then(r => {
        this.running = false; $('#cRun').disabled = false;
        if (this.again || r.n !== this.n) { this.again = false; this.run(); return; }
        this.result = r; this.dirty = false;
        $('#cSt').textContent = `Done in ${((performance.now() - t0) / 1000).toFixed(1)} s.`; $('#cProg').style.width = '100%';
        this.render();
      }, e => { this.running = false; $('#cRun').disabled = false; $('#cSt').textContent = 'Failed: ' + e.message; });
    },
    lattName(r, n) {
      if (r.roots === 0) return n === 3 ? 'Leech' : n === 4 ? 'rootless: extremal, minimum N = 4' : 'rootless';
      if (n === 3 && r.system === 'E₈³') return 'E₈³ (Niemeier)';
      if (n === 2 && r.system === 'D₁₆') return 'D₁₆⁺';
      return r.system + (r.parts.reduce((a, p) => a + p.rank, 0) === 8 * n ? '' : ' + rootless part');
    },
    render() {
      const r = this.result, n = r.n, NN = r.maxNN;
      $('#cNLab').textContent = n;
      const evens = [...Array(NN).keys()].map(i => i + 1).filter(k => k % 2 === 0);
      const odds = [...Array(NN).keys()].map(i => i + 1).filter(k => k % 2 === 1);
      const wordsOf = c => (c.words.length <= 8 ? c.words : c.gens).map(w => C.wordStr(w, n)).join(' ');
      let h = `<table><tr><th>code C</th><th class="n">codes</th><th class="n">dim</th>${evens.map(k => `<th class="n">N = ${k}</th>`).join('')}<th class="c">odd N</th><th>roots</th><th>lattice</th></tr>`;
      r.rows.forEach((row, i) => {
        const oddOk = odds.every(k => row.theta[k] === 0);
        h += `<tr class="click${i === this.sel ? ' sel' : ''}${row.roots === 0 ? ' hit' : ''}" data-i="${i}"><td class="mono">${esc(wordsOf(row))}</td><td class="n">${row.count}</td><td class="n">${row.gens.length}</td>${evens.map(k => `<td class="n">${fmtN(row.theta[k])}</td>`).join('')}<td class="c">${oddOk ? '<span class="yes">0</span>' : '<span class="no">≠ 0</span>'}</td><td class="mr">${row.roots ? fmtN(row.roots) + ' · ' + esc(row.system) : '0'}</td><td>${esc(this.lattName(row, n))}</td></tr>`;
      });
      h += '</table>';
      const tot = r.rows.reduce((a, x) => a + x.count, 0), rootless = r.rows.filter(x => x.roots === 0).reduce((a, x) => a + x.count, 0);
      h += `<p class="note">${tot} codes in ${r.rows.length} permutation classes; ${rootless} of them give a rootless lattice. Structure: ${r.side === 'R' ? 'right' : 'left'} multiplication by ${esc(multName(r.mask))}.</p>`;
      $('#cTable').innerHTML = h;
      $$('#cTable tr.click').forEach(tr => tr.addEventListener('click', () => { this.sel = +tr.dataset.i; $$('#cTable tr.click').forEach(x => x.classList.toggle('sel', x === tr)); this.inputs(); }));
      MD.cTableCard = `**Code map Λ(C), length ${n}** (${r.side === 'R' ? 'right' : 'left'} multiplication by ${multName(r.mask)})\n\n` +
        mdTable(['C', 'codes', 'dim', ...evens.map(k => 'N = ' + k), 'roots', 'lattice'], r.rows.map(x => [wordsOf(x), x.count, x.gens.length, ...evens.map(k => x.theta[k]), x.roots ? x.roots + ' ' + x.system : 0, this.lattName(x, n)]));
    },
    pickCode(n, gens) {
      if (this.n !== n) this.setN(n);
      const words = C.codewords(gens).join(',');
      this.sel = this.list.findIndex(c => c.words.join(',') === words);
      if (this.result && this.result.n === n) $$('#cTable tr.click').forEach(x => x.classList.toggle('sel', +x.dataset.i === this.sel));
      this.inputs();
    },
    code() { return this.list[this.sel] || this.list[0]; },
    inputs(initial) {
      const n = this.n, prev = store.get('cvec' + n, null);
      const defaults = n === 3 ? ['2i0 + 2i1', '0', '0'] : Array.from({ length: n }, (_, i) => (i ? '0' : '2i0 + 2i1'));
      const vals = (initial && prev && prev.length === n) ? prev : defaults;
      $('#cInputs').innerHTML = Array.from({ length: n }, (_, i) => `<label class="f" for="cv${i}">slot ${i + 1}</label><input type="text" id="cv${i}" spellcheck="false" autocomplete="off" value="${esc(vals[i])}">`).join('');
      $$('#cInputs input').forEach(inp => inp.addEventListener('input', () => this.check()));
      this.check();
    },
    labelBases() {
      const T = tInts(), side = this.side;
      const bu = C.basis2(C.B2.map(b => C.labelU(b, T, side))), bv = C.basis2(C.B2.map(b => C.labelV(b, T, side)));
      const coords = (m, B) => B.map(b => { const hb = 31 - Math.clz32(b); if ((m >>> hb) & 1) { m ^= b; return 1; } return 0; }).join('');
      return { u: m => coords(m, bu), v: m => coords(m, bv) };
    },
    check() {
      const n = this.n, code = this.code(), t = tRat(), tb = O.bar(t), ts = tSym(ST.mask), tbs = tbSym(ST.mask);
      const dual = C.dual(code.gens, n);
      const sideTxt = this.side === 'R' ? `right multiplication: x mod ${ts} means x in L/L${ts}` : `left multiplication: x mod ${ts} means x in L/${ts}L`;
      $('#cCodeLab').innerHTML = `Code <span class="mono">${esc(code.words.map(w => C.wordStr(w, n)).join(' '))}</span> (dimension ${code.gens.length}); ${esc(sideTxt)}.`;
      const xs = [];
      for (let i = 0; i < n; i++) {
        const el = $('#cv' + i); if (!el) return;
        try { xs.push(C.parseOct(el.value, { t, tb })); } catch (e) { $('#cVecOut').innerHTML = `<p class="err">slot ${i + 1}: ${esc(e.message)}</p>`; return; }
      }
      store.set('cvec' + n, $$('#cInputs input').map(i => i.value));
      const allL = xs.every(C.inLQ);
      if (!allL) { $('#cVecOut').innerHTML = `<p class="err">Every slot must lie in L. Not in L: ${xs.map((x, i) => (C.inLQ(x) ? null : 'slot ' + (i + 1))).filter(Boolean).join(', ')}.</p>`; MD.cVec = ''; return; }
      const T = tInts(), lb = this.labelBases();
      const Ys = xs.map(x => x.map(c => Number(C.qmul(c, C.Q(2)).n)));
      const U = Ys.map(Y => C.labelU(Y, T, this.side)), V = Ys.map(Y => C.labelV(Y, T, this.side));
      const conds = [];
      for (const h of dual) { let x = 0; const pos = []; for (let i = 0; i < n; i++) if ((h >> i) & 1) { x ^= U[i]; pos.push(i + 1); } conds.push({ txt: pos.length === 1 ? `slot ${pos[0]} ≡ 0 mod ${ts}` : `mod ${ts}: slots ${pos.join(' + ')} sum to 0`, ok: x === 0 }); }
      for (const g of code.gens) { let x = 0; const pos = []; for (let i = 0; i < n; i++) if ((g >> i) & 1) { x ^= V[i]; pos.push(i + 1); } conds.push({ txt: pos.length === 1 ? `slot ${pos[0]} ≡ 0 mod ${tbs}` : `mod ${tbs}: slots ${pos.join(' + ')} sum to 0`, ok: x === 0 }); }
      const inside = conds.every(c => c.ok);
      const NN = xs.reduce((s, x) => C.qadd(s, O.norm(x)), C.q0); const Nv = C.qdiv(NN, C.Q(2));
      let h = '<div class="tw"><table><tr><th>slot</th><th>x<sub>i</sub></th><th class="n">|x<sub>i</sub>|²</th><th class="c">mod ' + ts + '</th><th class="c">mod ' + tbs + '</th></tr>' +
        xs.map((x, i) => `<tr><td class="n">${i + 1}</td><td class="mono">${esc(C.fmtExpr(x))}</td><td class="n">${C.qstr(O.norm(x))}</td><td class="c mono">${lb.u(U[i])}</td><td class="c mono">${lb.v(V[i])}</td></tr>`).join('') + '</table></div>';
      h += '<div class="chips" style="margin-top:8px">' + (conds.length ? conds.map(c => pill(c.ok, c.txt)).join(' ') : npill('no conditions')) + '</div>';
      let wil = '';
      if (n === 3 && this.side === 'R' && (code.words.join(',') === '0,7' || code.words.join(',') === '0')) {
        const [a, b, c] = xs, sum = O.add(O.add(a, b), c);
        const P = [O.add(a, b), O.add(b, c), O.add(c, a)].map(v => C.member(v, t).Lt);
        const tri = code.words.join(',') === '0,7' ? C.member(sum, t).Ltb : C.member(sum, t).Lt;
        wil = `<p class="sub" style="margin-top:8px">${code.words.join(',') === '0,7' ? "Wilson's rule" : 'Same bar'}: ${pill(P[0], `x+y ∈ L${ts}`)} ${pill(P[1], `y+z ∈ L${ts}`)} ${pill(P[2], `z+x ∈ L${ts}`)} ${pill(tri, `x+y+z ∈ L${code.words.join(',') === '0,7' ? tbs : ts}`)}</p>`;
      }
      h += wil + `<div class="verdict" style="margin-top:10px"><span class="big">${inside ? 'in' : 'not in'} Λ(C)</span><span class="mr">N = ½Σ|x<sub>i</sub>|² = ${C.qstr(Nv)}</span></div>`;
      $('#cVecOut').innerHTML = h;
      MD.cVec = `**Vector checker**: code ${code.words.map(w => C.wordStr(w, n)).join(' ')}, ${this.side === 'R' ? 'right' : 'left'} multiplication by ${multName(ST.mask)}\n\n` +
        mdTable(['slot', 'x_i', '|x_i|²', 'mod t', 'mod t̄'], xs.map((x, i) => [i + 1, '`' + C.fmtExpr(x) + '`', C.qstr(O.norm(x)), lb.u(U[i]), lb.v(V[i])])) +
        '\n\n' + conds.map(c => (c.ok ? '✓ ' : '✗ ') + c.txt).join('\n') + `\n\nResult: ${inside ? 'in' : 'not in'} Λ(C), N = ${C.qstr(Nv)}`;
    },
    random(total) {
      const n = this.n, code = this.code(), T = tInts(), side = this.side, dual = C.dual(code.gens, n);
      const sh = SH8(), parts = [0, 2, 4, 6, 8].filter(k => k <= total);
      const comps = []; (function rec(k, rem, cur) { if (k === n) { if (rem === 0) comps.push(cur.slice()); return; } for (const a of parts) if (a <= rem) { cur.push(a); rec(k + 1, rem - a, cur); cur.pop(); } })(0, total, []);
      const vecOf = (k, i) => (k === 0 ? [0, 0, 0, 0, 0, 0, 0, 0] : Array.from(sh[k].subarray(8 * i, 8 * i + 8)));
      const ok = (U, V) => dual.every(h => { let x = 0; for (let i = 0; i < n; i++) if ((h >> i) & 1) x ^= U[i]; return x === 0; }) && code.gens.every(g => { let x = 0; for (let i = 0; i < n; i++) if ((g >> i) & 1) x ^= V[i]; return x === 0; });
      for (let tries = 0; tries < 400; tries++) {
        const comp = pick(comps), Ys = [], U = [], V = [];
        for (let i = 0; i < n - 1; i++) { const k = comp[i]; const Y = vecOf(k, k ? Math.floor(Math.random() * (sh[k].length / 8)) : 0); Ys.push(Y); U.push(C.labelU(Y, T, side)); V.push(C.labelV(Y, T, side)); }
        const k = comp[n - 1], cnt = k ? sh[k].length / 8 : 1, start = Math.floor(Math.random() * cnt);
        for (let j = 0; j < cnt; j++) {
          const Y = vecOf(k, (start + j) % cnt), u = C.labelU(Y, T, side), v = C.labelV(Y, T, side);
          if (ok([...U, u], [...V, v])) {
            if (Ys.concat([Y]).every(y => y.every(c => c === 0))) continue;
            [...Ys, Y].forEach((y, i) => { $('#cv' + i).value = C.fmtExpr(fromY(y)); });
            this.check(); return;
          }
        }
      }
      toast(total === 4 ? 'This lattice has no roots' : 'No vector found; try again');
    },
  };

  // ======================================================== STRUCTURES
  const STRUCT = {
    lat: 'LO', slots: [{ side: 'R', mask: 0 }, { side: 'R', mask: 0 }, { side: 'R', mask: 0 }], last: null, scan: null, totals: null, busy: false,
    init() {
      $('#sLat').addEventListener('click', e => {
        const b = e.target.closest('button'); if (!b) return;
        $$('#sLat button').forEach(x => x.setAttribute('aria-pressed', x === b ? 'true' : 'false'));
        this.lat = b.dataset.v; this.last = null; this.scan = null; this.totals = null; $('#sScanOut').innerHTML = ''; $('#sScanSt').textContent = ''; $('#sIdAll').disabled = true;
        this.latNote(); this.update(); this.renderResult();
      });
      const presets = [['R<sub>s</sub>', 'R', 0], ['L<sub>s</sub>', 'L', 0], ['R<sub>s̄</sub>', 'R', 127], ['L<sub>s̄</sub>', 'L', 127], ['R<sub>t</sub> from the picker', 'R', -1], ['L<sub>t</sub> from the picker', 'L', -1]];
      $('#sPresets').innerHTML = presets.map(([l], i) => `<button type="button" data-i="${i}">${l}</button>`).join('');
      $('#sPresets').addEventListener('click', e => {
        const b = e.target.closest('button'); if (!b) return; const [, s, m] = presets[+b.dataset.i];
        const mask = m < 0 ? ST.mask : m; this.slots = [0, 1, 2].map(() => ({ side: s, mask })); this.renderSlots(); this.update();
      });
      $('#sSlots').addEventListener('click', e => {
        const b = e.target.closest('button'); if (!b) return; const k = +b.closest('[data-slot]').dataset.slot;
        if (b.dataset.side) this.slots[k].side = b.dataset.side; else if (b.dataset.bit) this.slots[k].mask ^= 1 << +b.dataset.bit;
        this.renderSlots(); this.update();
      });
      $('#sIdentify').addEventListener('click', () => this.identify());
      $('#sScanRun').addEventListener('click', () => this.runScan());
      $('#sIdAll').addEventListener('click', () => this.identifyAll());
      this.latNote(); this.renderSlots(); this.renderNebe([]);
    },
    show() { this.update(); },
    latNote() {
      $('#sLatNote').innerHTML = this.lat === 'LO' ? "Wilson's Λ<sub>O</sub> = {(x,y,z) ∈ L³ : x+y, y+z, z+x ∈ Ls; x+y+z ∈ Ls̄}." : 'Λ′ = {x ∈ Λ<sub>O</sub> : ⟨x,y<sub>1</sub>⟩, ⟨x,y<sub>2</sub>⟩ ∈ ℤ} + ℤy<sub>1</sub> + ℤy<sub>2</sub>, the Leech lattice of Theorem 29.4 whose right structure gives Nebe’s extremal lattice.';
    },
    opLabel(o) { return o.side === 'R' ? 'x·' + multName(o.mask) : multName(o.mask) + '·x'; },
    renderSlots() {
      const names = ['x', 'y', 'z'];
      $('#sSlots').innerHTML = this.slots.map((o, k) => `<div class="slot" data-slot="${k}"><span class="nm">${names[k]} ↦</span><div>
        <div class="row"><span class="seg"><button data-side="R" aria-pressed="${o.side === 'R'}">right</button><button data-side="L" aria-pressed="${o.side === 'L'}">left</button></span><span class="mono" style="color:var(--muted)">${esc(this.opLabel(o).replace('x', names[k]))}</span></div>
        <div class="signs" style="margin-top:6px">${Array.from({ length: 7 }, (_, a) => `<button data-bit="${a}" class="${(o.mask >> a) & 1 ? 'minus' : ''}" aria-label="i${a} sign ${(o.mask >> a) & 1 ? 'minus' : 'plus'}">${(o.mask >> a) & 1 ? '−' : '+'}i<sub>${a}</sub></button>`).join('')}</div></div></div>`).join('');
    },
    ops() { return this.slots.map(o => ({ side: o.side, T: C.tFromMask(o.mask) })); },
    update() {
      const L = LAT_MAIN[this.lat](), r = C.opMatrix(L, this.ops());
      let h = `<div class="k">A</div><div class="v">${esc(this.slots.map((o, k) => this.opLabel(o).replace('x', 'xyz'[k])).join(', '))}</div>`;
      if (!r.M) {
        h += `<div class="k">verdict</div><div class="v"><span class="pill no">✗ does not preserve ${this.lat === 'LO' ? 'Λ_O' : 'Λ′'}</span><span class="alt">its matrix on a basis has denominators up to ${r.den}</span></div>`;
        $('#sIdentify').disabled = true;
      } else {
        const M = r.M, M2 = C.matMul(M, M), quad = M2.every((row, i) => row.every((v, j) => v + M[i][j] + 2 * (i === j) === 0));
        const MT = M[0].map((_, j) => M.map(rw => rw[j])), Hm = C.matMul(C.matMul(M, L.G), MT), herm = Hm.every((row, i) => row.every((v, j) => v === 2 * L.G[i][j]));
        h += `<div class="k">verdict</div><div class="v">${pill(true, 'preserves ' + (this.lat === 'LO' ? 'Λ_O' : 'Λ′'))} ${pill(quad, 'A² + A + 2 = 0')} ${pill(herm, '⟨Ax, Ay⟩ = 2⟨x, y⟩')}</div>`;
        h += `<div class="k">matrix</div><div class="v">integral on a ℤ-basis (24 × 24); rank of ΛA/2Λ: ${C.basis2(C.rowMasks(M)).length}</div>`;
        $('#sIdentify').disabled = false;
      }
      $('#sOpKv').innerHTML = h;
      MD.sOp = `**Operator** on ${this.lat === 'LO' ? 'Λ_O' : 'Λ′'}: ${this.slots.map((o, k) => this.opLabel(o).replace('x', 'xyz'[k])).join(', ')} — ${r.M ? 'preserves the lattice' : 'does not preserve the lattice (denominators ' + r.den + ')'}`;
      if (this.last && JSON.stringify(this.last.key) !== JSON.stringify(this.key())) { this.last = null; this.renderResult(); $('#sSt').textContent = ''; $('#sProg').style.width = '0'; }
    },
    key() { return [this.lat, this.slots]; },
    identify() {
      if (this.busy) return; this.busy = true; $('#sIdentify').disabled = true; $('#sSt').textContent = 'Running…'; $('#sProg').style.width = '2%';
      const key = JSON.parse(JSON.stringify(this.key())), t0 = performance.now();
      JOBS.run('identify', { lattice: this.lat, ops: this.ops() }, progressTo($('#sProg'), $('#sSt'))).then(r => {
        this.busy = false; $('#sIdentify').disabled = false; $('#sProg').style.width = '100%';
        $('#sSt').textContent = `Done in ${((performance.now() - t0) / 1000).toFixed(1)} s.`;
        this.last = { key, r }; this.renderResult();
      }, e => { this.busy = false; $('#sIdentify').disabled = false; $('#sSt').textContent = 'Failed: ' + e.message; });
    },
    renderResult() {
      if (!this.last) { $('#sResOut').innerHTML = '<p class="sub">Press “Identify the structure”. The first run enumerates the 196560 minimal vectors (a second or two).</p>'; this.renderNebe([]); MD.sRes = ''; return; }
      const r = this.last.r;
      if (!r.preserves) { $('#sResOut').innerHTML = '<p class="sub">This operator does not preserve the lattice, so it is not a structure on it.</p>'; return; }
      const rows = r.rows, row = rows.length ? C.NEBE.find(x => x[0] === rows[0]) : null;
      const maxCount = Math.max(...r.hist.map(([, c]) => c));
      let h = `<div class="verdict"><span class="big">${fmtN(r.total)}</span><span>vectors of norm 6 in Γ(A)</span>${rows.length ? `<span class="pill a">Nebe row ${rows.join(' or ')}: ${esc(row[1])}${row[0] === 1 ? ', the extremal lattice' : ''}</span>` : '<span class="pill no">matches no row of Table 1</span>'}</div>`;
      h += `<div class="kv" style="margin-top:12px"><div class="k">minimal vectors</div><div class="v">${fmtN(r.nMins)} of norm 4 in Λ</div>`;
      h += `<div class="k">Λ / ΛA</div><div class="v">𝔽₂^${r.ku} (and Λ/ΛĀ = 𝔽₂^${r.kv}); zero class holds ${r.zeroClass} minimal vectors; ${r.sizes.filter(([s]) => s > 0).map(([s, c]) => `${fmtN(c)} classes of ${s}`).join(', ')}</div>`;
      if (r.dimRs !== undefined) h += `<div class="k">against R<sub>s</sub></div><div class="v">dim (ΛA ∩ ΛR<sub>s</sub>)/2Λ = ${r.dimRs}; dim (ΛA ∩ ΛR<sub>s̄</sub>)/2Λ = ${r.dimRsb} (each of ΛA/2Λ, ΛR<sub>s</sub>/2Λ has dimension ${r.dimA})</div>`;
      h += '</div><h3>Contribution of each non-zero class</h3><p class="sub">For a class u, the number of norm-6 triples (a, b, c) with all three in u. The bars count classes.</p><div class="bars">' +
        r.hist.map(([v, c]) => `<span class="mono">${fmtN(v)}</span><span class="b" style="width:${(100 * c / maxCount).toFixed(1)}%"></span><span>${fmtN(c)} classes</span>`).join('') + '</div>';
      h += `<p class="note">Check: ${r.hist.map(([v, c]) => `${fmtN(c)} × ${fmtN(v)}`).join(' + ')} = ${fmtN(r.hist.reduce((a, [v, c]) => a + v * c, 0))}.</p>`;
      $('#sResOut').innerHTML = h; this.renderNebe(rows);
      const L = this.last.key;
      MD.sRes = `**Γ(A) = P_b ⊗ (Λ, A)** on ${L[0] === 'LO' ? 'Λ_O' : 'Λ′'}, A = ${L[1].map((o, k) => this.opLabel(o).replace('x', 'xyz'[k])).join(', ')}\n\n` +
        `- norm-6 vectors: ${r.total}${rows.length ? ` → Nebe row ${rows.join('/')} (${row[1]})` : ' (no row matches)'}\n- Λ/ΛA = F2^${r.ku}; zero class ${r.zeroClass}; ${r.sizes.filter(([s]) => s > 0).map(([s, c]) => `${c} classes of ${s}`).join(', ')}\n` +
        (r.dimRs !== undefined ? `- dim(ΛA ∩ ΛR_s)/2Λ = ${r.dimRs}, dim(ΛA ∩ ΛR_s̄)/2Λ = ${r.dimRsb}\n` : '') +
        `- per-class contributions: ${r.hist.map(([v, c]) => `${c} × ${v}`).join(' + ')}`;
    },
    renderNebe(hits) {
      $('#sNebeTable').innerHTML = '<tr><th class="n">no.</th><th>Aut<sub>ℤ[α]</sub></th><th class="n">norm-6 vectors of Γ</th></tr>' +
        C.NEBE.map(([no, g, c]) => `<tr class="${hits.includes(no) ? 'hit' : ''}"><td class="n">${no}</td><td class="mr">${esc(g)}</td><td class="n">${c ? '2 · ' + fmtN(c / 2) : '0 (extremal)'}</td></tr>`).join('');
    },
    runScan() {
      if (this.busy) return; this.busy = true; $('#sScanRun').disabled = true;
      const lat = this.lat, t0 = performance.now();
      JOBS.run('scan', { lattice: lat }, progressTo($('#sScanProg'), $('#sScanSt'))).then(r => {
        this.busy = false; $('#sScanRun').disabled = false; $('#sScanProg').style.width = '100%';
        $('#sScanSt').textContent = `${fmtN(r.ops.length)} of 16,777,216 operators preserve ${lat === 'LO' ? 'Λ_O' : 'Λ′'} (${((performance.now() - t0) / 1000).toFixed(1)} s).`;
        this.scan = r; this.totals = null; $('#sIdAll').disabled = !r.ops.length; this.renderScan();
      }, e => { this.busy = false; $('#sScanRun').disabled = false; $('#sScanSt').textContent = 'Failed: ' + e.message; });
    },
    identifyAll() {
      if (this.busy || !this.scan) return; this.busy = true; $('#sIdAll').disabled = true; $('#sScanRun').disabled = true;
      const t0 = performance.now();
      JOBS.run('identifyAll', { lattice: this.scan.lattice, list: this.scan.ops }, progressTo($('#sScanProg'), $('#sScanSt'))).then(r => {
        this.busy = false; $('#sIdAll').disabled = false; $('#sScanRun').disabled = false; $('#sScanProg').style.width = '100%';
        this.totals = r.totals; $('#sScanSt').textContent = `Identified ${fmtN(r.totals.length)} structures in ${((performance.now() - t0) / 1000).toFixed(1)} s.`; this.renderScan();
      }, e => { this.busy = false; $('#sIdAll').disabled = false; $('#sScanRun').disabled = false; $('#sScanSt').textContent = 'Failed: ' + e.message; });
    },
    renderScan() {
      const r = this.scan; if (!r) { $('#sScanOut').innerHTML = ''; return; }
      const lab = (c, k) => { const o = C.choice(c), v = 'xyz'[k]; return o.side === 'R' ? v + '·' + multName(o.mask) : multName(o.mask) + '·' + v; };
      const groups = new Map();
      r.ops.forEach((cs, i) => { const sides = cs.map(c => C.choice(c).side).join(''); const tot = this.totals ? this.totals[i] : null; const k = sides + '|' + tot; if (!groups.has(k)) groups.set(k, { sides, tot, n: 0 }); groups.get(k).n++; });
      let h = '<h3>Summary</h3><div class="tw"><table><tr><th>sides (x, y, z)</th><th class="n">operators</th><th class="n">norm-6 count</th><th>Nebe row</th></tr>' +
        [...groups.values()].map(g => `<tr><td class="mono">${g.sides.split('').map(s => (s === 'R' ? 'right' : 'left')).join(', ')}</td><td class="n">${fmtN(g.n)}</td><td class="n">${g.tot === null ? '–' : fmtN(g.tot)}</td><td>${g.tot === null ? '–' : C.nebeRows(g.tot).join(', ') || 'none'}</td></tr>`).join('') + '</table></div>';
      h += `<h3>Operators</h3><p class="sub">Click a row to load it into the builder.</p><div class="tw scroll"><table><tr><th class="n">#</th><th>x ↦</th><th>y ↦</th><th>z ↦</th><th class="n">norm-6</th></tr>` +
        r.ops.map((cs, i) => `<tr class="click" data-i="${i}"><td class="n">${i + 1}</td>${cs.map((c, k) => `<td class="mono">${esc(lab(c, k))}</td>`).join('')}<td class="n">${this.totals ? fmtN(this.totals[i]) : '–'}</td></tr>`).join('') + '</table></div>';
      $('#sScanOut').innerHTML = h;
      $$('#sScanOut tr.click').forEach(tr => tr.addEventListener('click', () => {
        const cs = r.ops[+tr.dataset.i]; this.slots = cs.map(c => { const o = C.choice(c); return { side: o.side, mask: o.mask }; });
        this.renderSlots(); this.update(); toast('Loaded operator ' + (+tr.dataset.i + 1));
      }));
      MD.sScan = `**Slot-wise operators preserving ${r.lattice === 'LO' ? 'Λ_O' : 'Λ′'}**: ${r.ops.length} of 256³\n\n` + mdTable(['sides', 'operators', 'norm-6', 'Nebe row'], [...groups.values()].map(g => [g.sides, g.n, g.tot === null ? '–' : g.tot, g.tot === null ? '–' : C.nebeRows(g.tot).join(', ')])) +
        '\n\nOperators (x ↦, y ↦, z ↦):\n' + r.ops.slice(0, 60).map(cs => '- ' + cs.map((c, k) => lab(c, k)).join(', ')).join('\n') + (r.ops.length > 60 ? `\n- … ${r.ops.length - 60} more` : '');
    },
  };

  // ======================================================== CHECKS
  const CHECKS = {
    list: null,
    init() {
      const S = C.tFromMask(0), Sb = C.barI(S);
      const eqv = (a, b) => a.every((v, i) => v === b[i]);
      const job = (cmd, args) => JOBS.run(cmd, args);
      this.list = [
        { ref: '§23', label: "Wilson's table: i_t i_{t+1} = i_{t+3}; alternative, Moufang and |xy|² = |x|²|y|² on 200 random triples", quick: true, run() {
          const u = k => O.unit(1 + k); let ok = [...Array(7).keys()].every(t => O.eq(O.mul(u(t), u((t + 1) % 7)), u((t + 3) % 7)));
          const rnd = () => Array.from({ length: 8 }, () => C.Q(Math.floor(Math.random() * 9) - 4, 1 + Math.floor(Math.random() * 4)));
          let nonassoc = false;
          for (let k = 0; k < 200 && ok; k++) { const a = rnd(), b = rnd(), c = rnd();
            ok = O.eq(O.mul(O.mul(a, a), b), O.mul(a, O.mul(a, b))) && O.eq(O.mul(O.mul(a, b), b), O.mul(a, O.mul(b, b))) && O.eq(O.mul(O.mul(a, b), O.mul(c, a)), O.mul(O.mul(a, O.mul(b, c)), a)) && C.qeq(O.norm(O.mul(a, b)), C.qmul(O.norm(a), O.norm(b)));
            if (!O.eq(O.mul(O.mul(a, b), c), O.mul(a, O.mul(b, c)))) nonassoc = true; }
          return { ok: ok && nonassoc, detail: nonassoc ? 'and not associative' : '' }; } },
        { ref: '27.1', label: 's² + s + 2 = 0 and s s̄ = 2', quick: true, run() { const s = C.S.s; return { ok: O.isZero(O.add(O.add(O.mul(s, s), s), O.scale(O.unit(0), C.Q(2)))) && C.fmtExpr(O.mul(s, C.S.sb)) === '2' }; } },
        { ref: '§23', label: 'Shells of L: 240, 2160, 6720, 17520 vectors with |x|² = 2, 4, 6, 8', quick: true, run() { const sh = SH8(); const c = [2, 4, 6, 8].map(n => sh[n].length / 8); return { ok: c.join() === '240,2160,6720,17520', detail: c.join(', ') }; } },
        { ref: '36.1', label: 'sL ⊆ L and Ls ⊆ L on a basis; s·i_a and i_a·s have all coordinates ±½ with five minus signs', quick: true, run() {
          const basis = C.B2.every(b => C.inL2(C.lmul(S, b)) && C.inL2(C.rmul(b, S)));
          let five = true; for (let a = 1; a < 8; a++) { const e = [0, 0, 0, 0, 0, 0, 0, 0]; e[a] = 2; for (const v of [C.lmul(S, e), C.rmul(e, S)]) { if (!v.every(c => Math.abs(c) === 1) || v.filter(c => c < 0).length !== 5 || !C.inL2(v)) five = false; } }
          return { ok: basis && five }; } },
        { ref: '36.2', label: 'All 128 elements t = ½(−1 ± i₀ ± ⋯ ± i₆) multiply L into L on both sides', quick: true, run() { let ok = true; for (let m = 0; m < 128; m++) { const T = C.tFromMask(m); if (!C.B2.every(b => C.inL2(C.lmul(T, b)) && C.inL2(C.rmul(b, T)))) ok = false; } return { ok }; } },
        { ref: '36.3', label: 'L_s and R_s commute, and D = L_s − R_s satisfies D³ = −7D, on a basis of L', quick: true, run() {
          const D = Y => { const a = C.lmul(S, Y), b = C.rmul(Y, S); return a.map((v, i) => v - b[i]); };
          const ok = C.B2.every(b => eqv(C.lmul(S, C.rmul(b, S)), C.rmul(C.lmul(S, b), S)) && eqv(D(D(D(b))), D(b).map(v => -7 * v)));
          return { ok }; } },
        { ref: '36.3', label: 'Exactly 42 roots satisfy s r = r s̄ (they form the A₆ of V₋), and 2 satisfy s r = r s', quick: true, run() {
          const R = ROOTS(); const tw = R.filter(r => eqv(C.lmul(S, r), C.rmul(r, Sb))).length, same = R.filter(r => eqv(C.lmul(S, r), C.rmul(r, S))).length;
          const inVm = R.filter(r => r[0] === 0 && r.slice(1).reduce((a, b) => a + b, 0) === 0).length;
          return { ok: tw === 42 && same === 2 && inVm === 42, detail: `${tw}, ${same}` }; } },
        { ref: '36.3', label: 'Modulo 2L: sL meets Ls in dimension 1 and Ls̄ in dimension 3', quick: true, run() {
          const im = f => C.basis2(C.B2.map(b => C.mask2(f(b)))), inter = (A, B) => A.length + B.length - C.basis2([...A, ...B]).length;
          const sL = im(b => C.lmul(S, b)), Ls = im(b => C.rmul(b, S)), Lsb = im(b => C.rmul(b, Sb));
          const d = [sL.length, inter(sL, Ls), inter(sL, Lsb)]; return { ok: d.join() === '4,1,3', detail: d.join(', ') }; } },
        { ref: '27.4', label: "Λ(repetition) = Λ_O: no roots, 196560 vectors of N = 4, 16773120 of N = 6", async run() {
          const r = await job('codes', { n: 3, maxNN: 6, mask: 0, side: 'R' }); const row = r.rows.find(x => x.words.join(',') === '0,7');
          return { ok: row.theta[2] === 0 && row.theta[4] === 196560 && row.theta[6] === 16773120, detail: `${row.theta[2]}, ${row.theta[4]}, ${row.theta[6]}`, cache: r }; } },
        { ref: '26.8', label: 'Same bar (zero code): 720 roots, root system E₈³', async run() {
          const r = await job('codes', { n: 3, maxNN: 6, mask: 0, side: 'R' }); const row = r.rows.find(x => x.words.join(',') === '0');
          return { ok: row.roots === 720 && row.system === 'E₈³', detail: `${row.roots}, ${row.system}` }; } },
        { ref: '27.5', label: 'All 16 codes of length 3: 2 give Leech (no roots), 14 give 720 roots', async run() {
          const r = await job('codes', { n: 3, maxNN: 4, mask: 0, side: 'R' });
          const leech = r.rows.filter(x => x.roots === 0).reduce((a, x) => a + x.count, 0), e8 = r.rows.filter(x => x.roots === 720).reduce((a, x) => a + x.count, 0);
          return { ok: leech === 2 && e8 === 14, detail: `${leech} + ${e8}` }; } },
        { ref: '36.5', label: 'Λ₊ = Λ_O ∩ V₊³ has 42 vectors of norm 4; Λ₋ = Λ_O ∩ V₋³ has 5418', async run() {
          const r = await job('splitTheta', { mask: 0, maxNN: 4 }); return { ok: r.plus[4] === 42 && r.minus[4] === 5418, detail: `${r.plus[4]}, ${r.minus[4]}` }; } },
        { ref: '30.3', label: 'The bases of Λ_O and Λ′ are even and unimodular', quick: true, run() { const a = LAT_MAIN.LO(), b = LAT_MAIN.LP(); return { ok: a.unimod && a.even && b.unimod && b.even }; } },
        { ref: '35.6, 36.7', label: 'R_s and L_s preserve Λ_O; R_s preserves Λ′ but L_s does not (denominator 4)', quick: true, run() {
          const d = (lat, side) => C.opMatrix(LAT_MAIN[lat](), [0, 1, 2].map(() => ({ side, T: S }))).den;
          const v = [d('LO', 'R'), d('LO', 'L'), d('LP', 'R'), d('LP', 'L')]; return { ok: v.join() === '1,1,1,4', detail: 'denominators ' + v.join(', ') }; } },
        { ref: '28.1', label: 'Λ_O and Λ′ each have 196560 minimal vectors', async run() {
          const a = await job('minimal', { lattice: 'LO' }), b = await job('minimal', { lattice: 'LP' });
          return { ok: a.count === 196560 && b.count === 196560, detail: `${a.count}, ${b.count}; shapes of Λ_O: ${a.shapes.map(([k, c]) => `(${k}) ${c}`).join(', ')}` }; } },
        { ref: '28.3', label: 'Γ(R_s) on Λ_O has 1008000 vectors of norm 6: Nebe row 8', async run() { const r = await job('identify', { lattice: 'LO', ops: [0, 1, 2].map(() => ({ side: 'R', T: S })) }); return { ok: r.total === 1008000 && r.rows.join() === '8', detail: fmtN(r.total) }; } },
        { ref: '28.3', label: 'Γ(L_s) on Λ_O has 612864 vectors of norm 6: Nebe row 7', async run() { const r = await job('identify', { lattice: 'LO', ops: [0, 1, 2].map(() => ({ side: 'L', T: S })) }); return { ok: r.total === 612864 && r.rows.join() === '7', detail: fmtN(r.total) }; } },
        { ref: '29.2', label: 'Γ(R_s) on Λ′ has no vectors of norm 6: Nebe row 1, the extremal lattice', async run() { const r = await job('identify', { lattice: 'LP', ops: [0, 1, 2].map(() => ({ side: 'R', T: S })) }); return { ok: r.total === 0 && r.rows.join() === '1', detail: fmtN(r.total) }; } },
        { ref: '28.4', label: 'Exactly 1026 slot-wise operators preserve Λ_O', async run() { const r = await job('scan', { lattice: 'LO' }); this._scan = r; return { ok: r.ops.length === 1026, detail: fmtN(r.ops.length) }; } },
        { ref: '28.4', label: 'Of the 1026, two give Nebe row 8 and 1024 give row 7', slow: true, async run() {
          const sc = this._scan || await job('scan', { lattice: 'LO' }); const r = await job('identifyAll', { lattice: 'LO', list: sc.ops });
          const c8 = r.totals.filter(x => x === 1008000).length, c7 = r.totals.filter(x => x === 612864).length; return { ok: c8 === 2 && c7 === 1024, detail: `${c8} + ${c7}` }; } },
      ];
      this.render();
      $('#kRun').addEventListener('click', () => this.runAll(false));
      $('#kQuick').addEventListener('click', () => this.runAll(true));
    },
    show() { if (!this.ran) this.runAll(true); },
    render() {
      $('#kList').innerHTML = this.list.map((c, i) => `<div class="check" id="k${i}"><span class="st" aria-label="${c.state || 'not run'}">${c.state === 'pass' ? '<span class="ok">✓</span>' : c.state === 'fail' ? '<span class="no">✗</span>' : c.state === 'run' ? '…' : '<span class="nop">·</span>'}</span><div>${esc(c.label)}${c.detail ? `<div class="d">${esc(c.detail)}</div>` : ''}</div><span class="r">${esc(c.ref)}${c.ms !== undefined ? ' · ' + (c.ms < 1000 ? Math.round(c.ms) + ' ms' : (c.ms / 1000).toFixed(1) + ' s') : ''}</span></div>`).join('');
      const done = this.list.filter(c => c.state === 'pass' || c.state === 'fail');
      MD.kCard = '**s-Structure Lab self-checks**\n\n' + this.list.map(c => `- ${c.state === 'pass' ? '✓' : c.state === 'fail' ? '✗' : '·'} ${c.label} (${c.ref})${c.detail ? ': ' + c.detail : ''}`).join('\n') + (done.length ? `\n\n${done.filter(c => c.state === 'pass').length} of ${done.length} run checks pass.` : '');
    },
    async runAll(quick) {
      if (this.running) return; this.running = true; this.ran = true; $('#kRun').disabled = true; $('#kQuick').disabled = true;
      const todo = this.list.filter(c => (quick ? c.quick : true));
      let k = 0;
      for (const c of todo) {
        c.state = 'run'; c.detail = ''; this.render(); $('#kSt').textContent = 'Running: ' + c.label;
        await new Promise(r => setTimeout(r, 10));
        const t0 = performance.now();
        try { const r = await c.run.call(this); c.state = r.ok ? 'pass' : 'fail'; c.detail = r.detail || ''; } catch (e) { c.state = 'fail'; c.detail = 'error: ' + e.message; }
        c.ms = performance.now() - t0; k++; $('#kProg').style.width = (100 * k / todo.length) + '%'; this.render();
      }
      const pass = todo.filter(c => c.state === 'pass').length;
      $('#kSt').textContent = `${pass} of ${todo.length} checks pass${quick ? ' (quick set)' : ''}.`;
      this.running = false; $('#kRun').disabled = false; $('#kQuick').disabled = false;
    },
  };

  // ---------------- tabs and start ----------------
  const PANES = { mul: MUL, lr: LR, codes: CODES, struct: STRUCT, checks: CHECKS };
  function showTab(k) {
    if (!PANES[k]) k = 'mul';
    ST.tab = k; store.set('tab', k);
    $$('nav.tabs button').forEach(b => b.setAttribute('aria-selected', b.dataset.tab === k ? 'true' : 'false'));
    $$('.pane').forEach(p => p.classList.toggle('on', p.id === 'tab-' + k));
    if (PANES[k].show) PANES[k].show();
  }
  $$('nav.tabs button').forEach(b => b.addEventListener('click', () => showTab(b.dataset.tab)));
  $$('.fanoMount').forEach(mountFano);
  for (const k in PANES) PANES[k].init();
  const hash = (location.hash || '').slice(1);
  showTab(PANES[hash] ? hash : store.get('tab', 'mul'));
})();
