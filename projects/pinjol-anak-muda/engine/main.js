// Peta Cuan · Pinjol anak muda. Frame-exact: window.renderAt(t). Timing follows the user's VO (subs.json from Whisper).
const $ = (id) => document.getElementById(id);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ss = (a, b, x) => { const u = clamp((x - a) / (b - a)); return u * u * (3 - 2 * u); };
const eo = (u) => 1 - Math.pow(1 - clamp(u), 3);
const idr = (n) => Math.round(n).toLocaleString('id-ID');
const DURATION = 67.2; window.DURATION = DURATION;

// scene windows [in, out] (VO-driven)
const S = { s0: [0, 9.2], s1: [9.25, 16.75], s2: [16.8, 21.95], s3: [22.0, 34.55], s4: [34.6, 54.3], s6: [54.35, 62.5], s7: [62.55, 99] };
const SRC = [
  [0, 'Ilustrasi utang kecil, bukan data.'],
  [9.25, 'Data: OJK, pendanaan macet pinjol menurut usia (diberitakan Disway, Nov 2026).'],
  [16.8, 'Data: OJK, RDK 5 Nov 2026 · outstanding pinjaman daring Sept 2026 Rp106,48 T, +17,02% yoy.'],
  [22.0, 'Data: OJK, RDK 5 Nov 2026 · TWP90 = dana telat bayar > 90 hari. Agu 4,73%, Sept 5,36%.'],
  [34.6, 'Batas cicilan 30% penghasilan: SEOJK 19/2025 · SLIK: Sistem Layanan Informasi Keuangan OJK.'],
  [54.35, ''],
];

// scene transition: enter from right, exit by sliding left ("tarik ke kiri")
function scene(el, [a, b], t) {
  const inn = ss(a, a + .45, t), out = ss(b - .35, b + .05, t);
  el.style.opacity = (inn * (1 - out)).toFixed(3);
  el.style.transform = `translateX(${((1 - eo((t - a) / .5)) * 80 - out * 160).toFixed(1)}px)`;
  return t >= a - .1 && t <= b + .1;
}
const pop = (el, at, t, dy = 24) => { const u = eo((t - at) / .4); el.style.opacity = u.toFixed(3); el.style.transform = `translateY(${((1 - u) * dy).toFixed(1)}px)`; };

// ---- S0: small debts stack up
const DEBTS = [['Paylater', 'baju', 89000], ['Pinjol', 'top up', 150000], ['Cicilan', 'HP', 420000],
  ['Pinjol', 'nombok', 300000], ['Cicilan', 'sepatu', 210000], ['Pinjol', 'tutup lubang', 250000]];
const dEls = DEBTS.map(([n, w, v], i) => {
  const d = document.createElement('div'); d.className = 'debt';
  d.innerHTML = `<div class="n"><i></i>${n}<small>${w.toUpperCase()}</small></div><div class="v">Rp${idr(v)}</div>`;
  $('debts').appendChild(d); return d;
});
const dAt = (i) => .5 + i * 1.3;
function s0(t) {
  pop($('h0a'), 2.3, t); pop($('h0b'), 4.7, t);
  let sum = 0;
  dEls.forEach((d, i) => {
    const at = dAt(i), u = clamp((t - at) / .45), land = 1066 - i * 80, rot = [-2.5, 2, -1.2, 3, -2, 1.4, -3, 2.2][i], dx = [0, 26, -18, 14, -26, 20, -10, 6][i];
    const y = land - (1 - eo(u)) * 420;
    d.style.opacity = u > 0 ? Math.min(1, u * 3) : 0;
    d.style.transform = `translate(${dx}px, ${y.toFixed(1)}px) rotate(${(rot * (1 + (1 - u) * 2)).toFixed(2)}deg)`;
    d.style.top = '0px'; d.style.zIndex = i;
    if (t >= at + .3) sum += DEBTS[i][2];
  });
  $('sumV').textContent = 'Rp' + idr(sum);
  $('sum').style.opacity = ss(.6, 1.0, t);
}

// ---- S1: donut > half
const R = 250, CIRC = 2 * Math.PI * R;
function s1(t) {
  const f = .5069 * eo((t - 10.8) / 1.7);
  $('dnArc').setAttribute('stroke-dasharray', `${(f * CIRC).toFixed(1)} ${CIRC.toFixed(1)}`);
  $('dnC').style.transform = `scale(${(.85 + .15 * eo((t - 10.6) / .6)).toFixed(3)})`;
  pop($('s1m'), 14.3, t);
}

// ---- S2: total outstanding
const BMAX = 470;
function s2(t) {
  const u = eo((t - 18.85) / 1.4);
  $('s2n').textContent = (106.48 * u).toFixed(2).replace('.', ',');
  const g1 = eo((t - 17.3) / .9), g2 = eo((t - 18.85) / 1.4);
  $('b1').style.height = (BMAX * 91 / 106.48 * g1).toFixed(1) + 'px'; $('b1').style.opacity = g1 > 0 ? 1 : 0;
  $('b2').style.height = (BMAX * g2).toFixed(1) + 'px'; $('b2').style.opacity = g2 > 0 ? 1 : 0;
  $('b1').querySelector('.l').style.opacity = ss(17.9, 18.3, t); $('b2').querySelector('.l').style.opacity = ss(20.0, 20.4, t);
  pop($('s2d'), 20.3, t, 12);
}

// ---- S3: TWP90 line crossing the 5% line
const X0 = 210, X1 = 800, Y = (v) => 560 - (v - 4.0) / 2.0 * 480;       // 4%..6% -> y 560..80 (svg coords)
const ns = 'http://www.w3.org/2000/svg', ch = $('chart');
const mk = (tag, at) => { const e = document.createElementNS(ns, tag); for (const k in at) e.setAttribute(k, at[k]); ch.appendChild(e); return e; };
[4.0, 4.5, 5.5, 6.0].forEach((v) => { mk('line', { x1: 110, x2: 1000, y1: Y(v), y2: Y(v), class: 'pc-grid' }); const l = mk('text', { x: 96, y: Y(v) + 8, 'text-anchor': 'end', fill: '#8B95A3', 'font-family': 'PC Num', 'font-size': 22 }); l.textContent = v.toFixed(1).replace('.', ',') + '%'; });
const lim = mk('line', { x1: 110, x2: 1000, y1: Y(5), y2: Y(5), stroke: '#FF4D5E', 'stroke-width': 4, 'stroke-dasharray': '14 10' });
const limL = mk('text', { x: 1000, y: Y(5) + 44, 'text-anchor': 'end', fill: '#FF4D5E', 'font-family': 'PC Num', 'font-size': 26, 'font-weight': 600, 'letter-spacing': 1.5 }); limL.textContent = 'BATAS AMAN OJK · 5%';
const ax = [['AGU 2026', X0], ['SEPT 2026', X1]].map(([s, x]) => { const e = mk('text', { x, y: 640, 'text-anchor': 'middle', fill: '#8B95A3', 'font-family': 'PC Num', 'font-size': 24, 'letter-spacing': 2 }); e.textContent = s; return e; });
const seg = mk('path', { fill: 'none', stroke: '#F5F2EA', 'stroke-width': 8, 'stroke-linecap': 'round' });
const segR = mk('path', { fill: 'none', stroke: '#FF4D5E', 'stroke-width': 10, 'stroke-linecap': 'round' });
const d0 = mk('circle', { r: 13, fill: '#F5F2EA' }), d1 = mk('circle', { r: 16, fill: '#C8FF3D', stroke: '#0B0F14', 'stroke-width': 4 });
const v0 = mk('text', { 'text-anchor': 'middle', fill: '#F5F2EA', 'font-family': 'PC Num', 'font-size': 34, 'font-weight': 600 }); v0.textContent = '4,73%';
const CROSS = (5 - 4.73) / (5.36 - 4.73);
function s3(t) {
  $('s3k').style.opacity = 1;
  const show0 = ss(22.6, 23.0, t), p = eo((t - 24.3) / 4.1);
  lim.style.opacity = limL.style.opacity = ss(23.0, 23.5, t); ax.forEach((e) => (e.style.opacity = show0));
  d0.setAttribute('cx', X0); d0.setAttribute('cy', Y(4.73)); d0.style.opacity = show0;
  v0.setAttribute('x', X0); v0.setAttribute('y', Y(4.73) + 56); v0.style.opacity = show0;
  const xe = X0 + (X1 - X0) * p, ve = 4.73 + (5.36 - 4.73) * p;
  seg.setAttribute('d', `M${X0},${Y(4.73)} L${xe},${Y(ve)}`); seg.style.opacity = p > 0 ? 1 : 0;
  // red part above the limit, turns on at "Melewati"
  const red = ss(29.9, 30.4, t), xc = X0 + (X1 - X0) * CROSS;
  segR.setAttribute('d', `M${xc},${Y(5)} L${X1},${Y(5.36)}`); segR.style.opacity = red;
  d1.setAttribute('cx', xe); d1.setAttribute('cy', Y(ve)); d1.style.opacity = p > 0 ? 1 : 0; d1.setAttribute('fill', red > .5 ? '#FF4D5E' : '#C8FF3D');
  $('s3v').textContent = (t < 24.3 ? 4.73 * show0 : ve).toFixed(2).replace('.', ',') + '%';
  $('s3v').style.color = red > .5 ? '#FF4D5E' : '#F5F2EA';
  const o = eo((t - 30.0) / .4); $('over').style.opacity = o; $('over').style.transform = `scale(${(.8 + .2 * o).toFixed(3)})`;
  const pulse = t > 30 ? 1 + .04 * Math.sin((t - 30) * 9) * Math.exp(-(t - 30) * .8) : 1;
  lim.setAttribute('stroke-width', (4 * pulse + red * 2).toFixed(2));
}

// ---- S4: save card
function s4(t) { pop($('tips'), 34.7, t, 40); pop($('k1'), 38.3, t); pop($('k2'), 41.75, t); pop($('k3'), 46.3, t); pop($('ktot'), 50.3, t); }

// ---- S6: years light up
const yrs = [...$('yrs').children];
function s6(t) { pop($('s6h'), 54.4, t); yrs.forEach((y, i) => { pop(y, 55.4 + i * .12, t, 30); y.classList.toggle('on', t >= 59.0 + i * .55); }); }

// ---- S7: CTA
function s7(t) { pop($('plane'), 62.6, t); $('plane').style.transform += ` translateX(${(eo((t - 62.6) / .8) * 20).toFixed(1)}px)`; pop($('cta'), 62.75, t); }

// ---- subtitles: chunk on screen, current word highlighted
let SUBS = [];
function subs(t) {
  const c = SUBS.find((c) => t >= c.s - .05 && t < c.hold) || null, el = $('sub');
  el.style.opacity = c ? 1 : 0; if (!c) return;
  const key = c.s; if (el.dataset.k != key) { el.dataset.k = key; el.innerHTML = c.w.map((w) => `<span>${w.w}</span>`).join(''); }
  [...el.children].forEach((sp, i) => { const w = c.w[i]; sp.className = t >= w.s - .03 && t < (c.w[i + 1] ? c.w[i + 1].s - .03 : c.hold) ? 'on' : t < w.s - .03 ? 'fut' : ''; });
}

function renderAt(t) {
  const fns = { s0, s1, s2, s3, s4, s6, s7 };
  for (const k in S) if (scene($(k), S[k], t)) fns[k](t);
  subs(t);
  let src = ''; for (const [a, s] of SRC) if (t >= a) src = s; $('src').textContent = src;
  $('src').style.opacity = 1 - ss(54.2, 54.5, t) * 0;
}
window.renderAt = renderAt;
Promise.all([fetch('subs.json').then((r) => r.json()), ...['700 40px "PC Head"', '600 40px "PC Num"', '500 40px "PC Num"', '700 40px "PC Body"', '600 40px "PC Body"'].map((f) => document.fonts.load(f))]).then(([s]) => { SUBS = s; renderAt(0); window.ready = true; });
