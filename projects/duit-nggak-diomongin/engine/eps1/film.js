// Eps 1 · Paylater yang nggak ada yang tau. One take over the desk of "temen sebelah meja".
// Stations: the phone (m-banking → kalkulator → home screen → gelap → Mama memanggil), four receipts (the cicilan),
// the OJK card, the monitor with sticky note #1, and the closing card. The cast: four "tagihan" slips that pop out of the notifications.
// Every action is cued to a word of the voice-over (../eps1/audio/subs.json).
import * as THREE from 'three';
import { card, pill, rbox } from '../lib/world.js';
import { makeMonster } from '../lib/voxel.js';
import * as K from '../lib/cards.js';
import { clamp, lerp, seg, ss, eo, ei, eio, back, hash, V, arc, pop, beatBounce, squash, hops } from '../lib/anim.js';

const C = K.COL, TOP = .005, YAX = V(0, 1, 0);
export const MAT = [1.44, 1.92];
export const VIEW_Y = 170;

// ── the desk (world units; +z faces the camera at az 0) ──
export const CARDS = {
  phone: { c: V(-.08, 0, .40), w: .30, h: .58, yaw: -.03 },
  r0: { c: V(-.44, 0, -.24), w: .27, h: .14, yaw: .05 },
  r1: { c: V(-.46, 0, -.06), w: .27, h: .14, yaw: -.03 },
  r2: { c: V(-.43, 0, .12), w: .27, h: .14, yaw: .04 },
  r3: { c: V(-.45, 0, .30), w: .27, h: .14, yaw: -.05 },
  ojk: { c: V(.38, 0, -.10), w: .34, h: .42, yaw: -.04 },
  pad: { c: V(-.20, 0, -.46), w: .16, h: .16, yaw: .06 },
  end: { c: V(.16, 0, .80), w: .40, h: .28, yaw: -.05 },
};
export const at = (n, u, v, y = TOP) => { const d = CARDS[n]; return V(u / 1000 - d.w / 2, y, v / 1000 - d.h / 2).applyAxisAngle(YAX, d.yaw).add(d.c); };
const MON = { c: V(.02, 0, -.78), w: .86, h: .50, lift: .17 };

// ── words → seconds ──
let SUBS;
const cue = (line, k = 0) => SUBS.cues.filter(c => c.line === line)[k];
const word = (line, k, w) => { const c = cue(line, k); return w < 0 ? c.words[c.words.length + w][1] : c.words[w][1]; };
const lineT = id => SUBS.lines.find(l => l.id === id);

// ── pixel art: the "tagihan" slip (10 × 11), in four support hues ──
const SLIP = ['.XXXXXXXX.', 'XXXXXXXXXX', 'XXKXXXXKXX', 'XXKXXXXKXX', 'XXXXXXXXXX', 'XSSSSSSSSX', 'XXXXXXXXXX', 'XSSSSSXXXX', 'XXXXXXXXXX', 'XXXXXXXXXX', 'X.XX.XX.XX'];
const HUES = [['#2f8fb0', '#8cc6d9'], ['#8a5a9e', '#c7a6d4'], ['#d9a441', '#f1d58f'], ['#5a6f9e', '#a9b6d6']];
const toArt = (rows, pal) => { const cells = []; rows.forEach((r, j) => [...r].forEach((ch, i) => { if (ch !== '.') cells.push([i, j, pal[ch]]); })); return { w: rows[0].length, h: rows.length, cells }; };

const ITEMS = [
  { name: 'SEPATU', v: 'Rp189.000', k: 'CICILAN 4/6', used: false },
  { name: 'HP', v: 'Rp450.000', k: 'CICILAN 7/12', used: true },
  { name: 'TIKET KONSER', v: 'Rp276.000', k: 'CICILAN 2/3', used: false },
  { name: 'HEADPHONE', v: 'Rp312.000', k: 'CICILAN 3/6', used: true },
];

// ── phone screens (300 × 580 canvas px; top of the screen away from the camera) ──
function frame(c, w, h, dark = false) {
  c.clearRect(0, 0, w, h);
  c.fillStyle = '#16191e'; K.rr(c, 0, 0, w, h, 38); c.fill();
  c.fillStyle = dark ? '#0d0f12' : '#f6f7f8'; K.rr(c, 11, 11, w - 22, h - 22, 28); c.fill();
  c.fillStyle = '#16191e'; K.rr(c, w / 2 - 34, 21, 68, 13, 7); c.fill();
  if (!dark) { K.txt(c, '17.02', 30, 30, { size: 16, wt: 600 }); c.fillStyle = C.ink; for (let i = 0; i < 4; i++) c.fillRect(214 + i * 7, 36 - (i + 1) * 4, 5, (i + 1) * 4); c.strokeStyle = C.ink; c.lineWidth = 2; K.rr(c, 246, 24, 26, 13, 3); c.stroke(); c.fillRect(249, 27, 15, 7); }
}
function screen(c, st) {
  const w = 300, h = 580;
  if (st.mode === 'bank') {
    frame(c, w, h);
    K.txt(c, 'BANK KITA', 30, 76, { size: 15, wt: 600, col: C.mute, ls: 3 });
    K.txt(c, 'Saldo', 30, 108, { size: 18, wt: 600, font: K.SANS, col: C.mute });
    K.txt(c, st.saldo, 30, 142, { size: 34, wt: 700, font: K.SANS });
    c.fillStyle = C.line; c.fillRect(24, 170, w - 48, 2);
    const notif = (y, a, b, col, k) => { c.save(); c.globalAlpha = k; c.fillStyle = '#ffffff'; K.rr(c, 20, y, w - 40, 64, 14); c.fill(); c.strokeStyle = C.line; c.lineWidth = 2; c.stroke();
      c.fillStyle = col; K.rr(c, 32, y + 14, 36, 36, 9); c.fill(); K.txt(c, a, 80, y + 22, { size: 13, wt: 600, col: C.mute, ls: 1 }); K.txt(c, b, 80, y + 44, { size: 19, wt: 700, font: K.SANS, col: col === C.red ? C.red : C.ink }); c.restore(); };
    if (st.inK > 0) notif(188, 'DANA MASUK', 'Rp8.000.000', C.green, st.inK);
    ITEMS.forEach((it, i) => { if (st.n > i) notif(262 + i * 74, 'TAGIHAN PAYLATER', `${it.v} · ${it.name === 'TIKET KONSER' ? 'TIKET' : it.name}`, C.red, 1); });
  } else if (st.mode === 'calc') {
    frame(c, w, h);
    K.txt(c, 'Kalkulator', 30, 78, { size: 24, wt: 700, font: K.SANS });
    c.fillStyle = C.line; c.fillRect(24, 100, w - 48, 2);
    const terms = ['189.000', '+ 450.000', '+ 276.000', '+ 312.000'];
    terms.forEach((s, i) => { if (st.k > i) K.txt(c, s, w - 30, 132 + i * 30, { size: 19, wt: 500, col: st.k > 6 ? '#b3b9c1' : C.mute, align: 'right' }); });
    if (st.k > 4) K.txt(c, '= 1.227.000', w - 26, 268, { size: st.k > 6 ? 22 : 34, wt: 700, font: K.SANS, col: C.red, align: 'right' });
    if (st.k > 5) K.txt(c, '× 12', w - 30, st.k > 6 ? 298 : 310, { size: 22, wt: 600, col: C.mute, align: 'right' });
    if (st.k > 6) K.txt(c, '14.724.000', w - 22, 350, { size: 46, wt: 700, font: K.SANS, col: C.red, align: 'right' });
    const keys = ['C', '÷', '×', '⌫', '7', '8', '9', '−', '4', '5', '6', '+', '1', '2', '3', '='];
    keys.forEach((kk, i) => { const x = 24 + (i % 4) * 64, y = 384 + Math.floor(i / 4) * 44; const hot = st.hot === kk;
      c.fillStyle = kk === '=' ? C.ink : hot ? '#dfe3e8' : '#eceef1'; K.rr(c, x, y, 56, 38, 12); c.fill();
      K.txt(c, kk, x + 28, y + 20, { size: 18, wt: 600, col: kk === '=' ? '#fff' : C.ink, align: 'center' }); });
  } else if (st.mode === 'home') {
    frame(c, w, h, st.dark > .99);
    if (st.dark < .99) {
      K.txt(c, 'Kamis, 25', w / 2, 92, { size: 18, wt: 600, font: K.SANS, col: C.mute, align: 'center' });
      const apps = [['Cicil', HUES[0][0]], ['Nanti', HUES[1][0]], ['Bayar', HUES[2][0]], ['Later', HUES[3][0]]];
      apps.forEach(([n, col], i) => { if (i < st.gone) return; const x = 40 + (i % 2) * 126, y = 140 + Math.floor(i / 2) * 140, j = st.wob === i ? Math.sin(st.t * 40) * 3 : 0;
        c.save(); c.translate(x + 45, y + 45); c.rotate(j * .02); c.fillStyle = col; K.rr(c, -45, -45, 90, 90, 22); c.fill();
        c.fillStyle = 'rgba(255,255,255,.9)'; c.font = `700 30px ${K.SANS}`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('Rp', 0, 2);
        if (st.wob === i) { c.fillStyle = C.ink; c.beginPath(); c.arc(-40, -40, 14, 0, 7); c.fill(); c.strokeStyle = '#fff'; c.lineWidth = 3; c.beginPath(); c.moveTo(-46, -40); c.lineTo(-34, -40); c.stroke(); }
        c.restore(); K.txt(c, n, x + 45, y + 108, { size: 16, wt: 600, font: K.SANS, align: 'center' }); });
      if (st.dark > 0) { c.fillStyle = `rgba(13,15,18,${st.dark})`; K.rr(c, 11, 11, w - 22, h - 22, 28); c.fill(); }
    } else {   // dark glass: the office lights reflected
      const g = c.createLinearGradient(0, 0, w, h); g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(.48, 'rgba(255,255,255,0)'); g.addColorStop(.5, 'rgba(255,255,255,.10)'); g.addColorStop(.56, 'rgba(255,255,255,0)');
      c.fillStyle = g; K.rr(c, 11, 11, w - 22, h - 22, 28); c.fill();
      c.fillStyle = 'rgba(255,248,230,.10)'; K.rr(c, 70, 60, 160, 26, 6); c.fill(); K.rr(c, 70, 104, 160, 26, 6); c.fill();
    }
  } else if (st.mode === 'call') {
    frame(c, w, h);
    c.fillStyle = '#2a2f37'; K.rr(c, 11, 11, w - 22, h - 22, 28); c.fill();
    K.txt(c, 'panggilan masuk', w / 2, 120, { size: 17, wt: 500, font: K.SANS, col: '#aab2bd', align: 'center' });
    c.fillStyle = C.cream; c.beginPath(); c.arc(w / 2, 210, 48, 0, 7); c.fill(); K.txt(c, 'M', w / 2, 212, { size: 44, wt: 700, font: K.SANS, col: '#7a5a2a', align: 'center' });
    K.txt(c, 'Mama', w / 2, 300, { size: 40, wt: 700, font: K.SANS, col: '#ffffff', align: 'center' });
    K.txt(c, 'memanggil…', w / 2, 340, { size: 19, wt: 500, font: K.SANS, col: '#c9d0d8', align: 'center' });
    c.fillStyle = C.red; c.beginPath(); c.arc(84, 482, 32, 0, 7); c.fill(); c.fillStyle = C.green; c.beginPath(); c.arc(216, 482, 32, 0, 7); c.fill();
  }
}

export function build(ctx) {
  SUBS = ctx.SUBS; const { world, ev, subj } = ctx, { scene } = world;
  ctx.fx = { flash: 0, expo: 1 };

  // ── timeline from the words ──
  const T = {
    inMoney: cue('hook', 1).t0 - .05,                                   // "Gaji masuk."
    tagihan: [0, 1, 2, 3].map(i => cue('hook', 2).t0 + .15 + i * .2),   // four dings piling up
    tent: cue('hook', 2).t0 + .1,
    items: [1, 2, 3, 4].map(k => cue('pengalaman', k).t0 + .05),        // Sepatu / HP / Tiket / Headphone
    tentDown: cue('pengalaman', 0).t0 + .2,
    calc: cue('twist', 0).t0 - .25,
    calcK: [0, 1, 2, 3].map(i => cue('twist', 0).t0 + .2 + i * .28),
    sum: cue('twist', 1).t0, times: cue('twist', 3).t0 + .05, year: word('twist', 3, 2) - .05,
    rise: word('twist', 3, 2) + .05, unused: cue('twist', 4).t0 + .25,
    ojk: cue('konteks', 1).t0 - .1, grid: cue('konteks', 2).t0 + .1, avg: cue('konteks', 3).t0, meToo: cue('konteks', 4).t0 + .3,
    home: cue('peak', 0).t0 - .2, del: [0, 1, 2, 3].map(i => cue('peak', 1).t0 + .1 + i * .55), dark: cue('peak', 2).t0 + .6,
    pad: cue('solusi', 0).t0 - .1, write: [cue('solusi', 1).t0 + .2, cue('solusi', 3).t0 + .1, cue('solusi', 4).t0 + .2],
    stick: cue('solusi', 5).t1 + .15,
    call: cue('ending', 2).t0 + .1, endCard: cue('ending', 2).t1 + .45,
  };
  ctx.T = T;
  const DUR = T.endCard + 3.0;
  ctx.DUR = DUR;

  // ── phone ──
  const P = CARDS.phone, [pcv, pc] = K.canvas(300, 580, 3);
  const phone = card(world, pcv, P.w, P.h, .012); phone.position.copy(P.c); phone.rotation.y = P.yaw; scene.add(phone);
  let pKey = '';
  const setScreen = st => { const k = JSON.stringify(st); if (k === pKey) return; pKey = k; screen(pc, st); phone.userData.redraw(); };

  // tent card for the hook question (stands behind the phone, faces the camera)
  const [tcv, tc] = K.canvas(360, 130, 3);
  tc.fillStyle = C.card; K.rr(tc, 0, 0, 360, 130, 14); tc.fill(); K.grain(tc, 360, 130, 3);
  tc.fillStyle = C.accent; K.rr(tc, 22, 20, 110, 26, 13); tc.fill(); K.txt(tc, 'EPS 01', 77, 34, { size: 15, wt: 600, col: '#fff', align: 'center', ls: 2 });
  K.txt(tc, 'Total paylater', 22, 72, { size: 30, wt: 700, font: K.SANS }); K.txt(tc, 'lu berapa?', 22, 106, { size: 30, wt: 700, font: K.SANS, col: C.red });
  const tent = new THREE.Group(), tentFace = new THREE.Mesh(new THREE.PlaneGeometry(.36, .13), new THREE.MeshStandardMaterial({ map: world.tex(tcv), roughness: .8 }));
  const tentBack = new THREE.Mesh(rbox(.36, .13, .004, .002), new THREE.MeshStandardMaterial({ color: C.card, roughness: .8 }));
  tentBack.position.z = -.0025; tentFace.position.y = tentBack.position.y = .065; tent.add(tentBack, tentFace);
  tentFace.castShadow = tentBack.castShadow = true; tent.position.set(-.06, 0, .07); scene.add(tent);

  // ── receipts ──
  const rc = ITEMS.map((it, i) => {
    const d = CARDS['r' + i], [cv, c] = K.canvas(270, 140, 3);
    const draw = (gray) => { K.cardBase(c, 270, 140); K.txt(c, it.name, 20, 30, { size: 14, wt: 600, col: C.mute, ls: 2 });
      K.txt(c, it.v, 20, 74, { size: 34, wt: 700, font: K.SANS, col: gray ? '#a7adb5' : C.ink }); K.txt(c, '/ BULAN · ' + it.k, 20, 112, { size: 12, wt: 500, col: C.mute, ls: 1 });
      if (gray) { c.save(); c.translate(196, 66); c.rotate(-.16); c.strokeStyle = C.mute; c.lineWidth = 3; K.rr(c, -64, -18, 128, 36, 6); c.stroke(); K.txt(c, 'JARANG DIPAKE', 0, 1, { size: 12, wt: 600, col: C.mute, align: 'center', ls: 1 }); c.restore(); } };
    draw(false);
    const g = card(world, cv, d.w, d.h, .006); g.position.copy(d.c); g.rotation.y = d.yaw; scene.add(g);
    return { g, draw, gray: false };
  });

  // ── OJK card: 33 cells (1 cell = 1 juta rekening) that pop into blocks ──
  const O = CARDS.ojk, [ocv, oc] = K.canvas(340, 420, 3);
  const drawOJK = (avg) => {
    K.cardBase(oc, 340, 420, 'Paylater di bank', null, { tagCol: C.accent, headH: 56 });
    K.txt(oc, 'OJK · JUNI 2026', 24, 82, { size: 13, wt: 600, col: C.mute, ls: 2 });
    K.txt(oc, '32,8 juta', 24, 126, { size: 44, wt: 700, font: K.SANS });
    K.txt(oc, 'rekening', 24, 160, { size: 16, wt: 600, font: K.SANS, col: C.mute });
    for (let i = 0; i < 33; i++) { const x = 34 + (i % 11) * 26, y = 196 + Math.floor(i / 11) * 26; oc.fillStyle = '#e3e6ea'; K.rr(oc, x - 9, y - 9, 18, 18, 4); oc.fill(); }
    K.txt(oc, '1 kotak = 1 juta rekening', 24, 290, { size: 12, wt: 500, col: C.mute, ls: .5 });
    if (avg) { oc.fillStyle = C.line; oc.fillRect(20, 314, 300, 2); K.txt(oc, 'RATA-RATA UTANG', 24, 342, { size: 13, wt: 600, col: C.mute, ls: 2 }); K.txt(oc, 'Rp940 ribu', 24, 384, { size: 36, wt: 700, font: K.SANS, col: C.accent }); }
  };
  drawOJK(false);
  const ojk = card(world, ocv, O.w, O.h, .006); ojk.position.copy(O.c); ojk.rotation.y = O.yaw; scene.add(ojk);
  let ojkAvg = false;
  const blocks = new THREE.InstancedMesh(rbox(.016, 1, .016, .003), new THREE.MeshStandardMaterial({ color: '#c9cfd6', roughness: .6 }), 33);
  blocks.castShadow = blocks.receiveShadow = true; scene.add(blocks);
  const bpos = [...Array(33)].map((_, i) => at('ojk', 34 + (i % 11) * 26, 196 + Math.floor(i / 11) * 26, .006));

  // ── monitor (screen off, matte) with sticky note #1 ──
  const mon = new THREE.Group(); scene.add(mon); mon.position.copy(MON.c);
  const mbody = new THREE.Mesh(rbox(MON.w, MON.h, .03, .012), new THREE.MeshStandardMaterial({ color: '#2b2e33', roughness: .55 })); mbody.position.y = MON.lift + MON.h / 2; mbody.castShadow = true; mon.add(mbody);
  const glass = new THREE.Mesh(new THREE.PlaneGeometry(MON.w - .04, MON.h - .06), new THREE.MeshStandardMaterial({ color: '#17191c', roughness: .28, metalness: .1 })); glass.position.set(0, MON.lift + MON.h / 2 + .01, .0155); mon.add(glass);
  const neck = new THREE.Mesh(rbox(.06, MON.lift + .05, .03, .008), new THREE.MeshStandardMaterial({ color: '#a3a8ae', metalness: .5, roughness: .38 })); neck.position.set(0, (MON.lift + .05) / 2, -.03); neck.castShadow = true; mon.add(neck);
  const foot = new THREE.Mesh(rbox(.28, .012, .18, .006), new THREE.MeshStandardMaterial({ color: '#a3a8ae', metalness: .5, roughness: .38 })); foot.position.set(0, .006, -.02); foot.castShadow = true; mon.add(foot);

  // sticky note: written on the pad, then slapped onto the monitor
  const S = CARDS.pad, [scv, sc] = K.canvas(160, 160, 4);
  const drawNote = (n, typed) => {
    sc.clearRect(0, 0, 160, 160); sc.fillStyle = C.lemon; sc.fillRect(0, 0, 160, 160); K.grain(sc, 160, 160, 9, null, 'rgba(90,70,0,.05)', 'rgba(255,255,255,.25)');
    sc.fillStyle = 'rgba(0,0,0,.06)'; sc.fillRect(0, 0, 160, 22);
    K.txt(sc, '#1 · MALAM INI', 12, 36, { size: 10, wt: 600, col: 'rgba(32,37,43,.6)', ls: 1.5 });
    const L = ['iDebKu OJK', 'Jumlahin', 'Max 30% gaji'];
    L.forEach((s, i) => { if (i >= n) return; const sh = i === n - 1 ? s.slice(0, Math.ceil(s.length * typed)) : s; K.txt(sc, `${i + 1}. ${sh}`, 12, 66 + i * 32, { size: 19, wt: 700, font: K.SANS }); });
  };
  drawNote(0, 1);
  const noteTex = world.tex(scv);
  const note = new THREE.Mesh(new THREE.PlaneGeometry(S.w, S.h, 6, 6), new THREE.MeshStandardMaterial({ map: noteTex, roughness: .9, side: THREE.DoubleSide }));
  note.castShadow = true; scene.add(note);
  const padUnder = new THREE.Mesh(rbox(S.w, .014, S.h, .002), new THREE.MeshStandardMaterial({ color: '#efcf45', roughness: .9 }));
  padUnder.position.copy(S.c).setY(.007); padUnder.rotation.y = S.yaw; padUnder.castShadow = padUnder.receiveShadow = true; scene.add(padUnder);
  let noteKey = '';
  const notePadPos = V(S.c.x, .0145, S.c.z), noteMonPos = V(MON.c.x - MON.w / 2 + .12, MON.lift + .12, MON.c.z + .018);

  // closing card
  const E = CARDS.end, [ecv, ec] = K.canvas(400, 280, 3);
  K.cardBase(ec, 400, 280); ec.fillStyle = C.accent; K.rr(ec, 24, 26, 128, 34, 17); ec.fill(); K.txt(ec, 'EPS 02', 88, 44, { size: 18, wt: 600, col: '#fff', align: 'center', ls: 3 });
  ['Setengah gaji', 'yang udah ada', 'pemiliknya'].forEach((s, i) => K.txt(ec, s, 26, 112 + i * 52, { size: 42, wt: 700, font: K.SANS }));
  const endc = card(world, ecv, E.w, E.h, .008); endc.rotation.y = E.yaw; scene.add(endc);

  // props: mug, pen, earbuds, a plant pot
  const mug = new THREE.Mesh(new THREE.CylinderGeometry(.05, .046, .11, 40), new THREE.MeshStandardMaterial({ color: '#c9d6df', roughness: .45 })); mug.position.set(.52, .055, -.52); mug.castShadow = true; scene.add(mug);
  const pen = new THREE.Mesh(new THREE.CylinderGeometry(.006, .006, .3, 14), new THREE.MeshStandardMaterial({ color: C.ink, roughness: .4 })); pen.rotation.z = Math.PI / 2; pen.rotation.y = .7; pen.position.set(-.05, .006, -.46); pen.castShadow = true; scene.add(pen);
  const buds = new THREE.Mesh(rbox(.09, .035, .07, .016), new THREE.MeshStandardMaterial({ color: '#f4f4f2', roughness: .35 })); buds.position.set(.42, .0175, .22); buds.castShadow = true; scene.add(buds);

  // ── cast: four tagihan slips ──
  const cast = HUES.map(([a, b], i) => makeMonster(toArt(SLIP, { X: a, S: b, K: '#0d0d0d' }), .0068, 'slip' + i));
  cast.forEach(m => scene.add(m.root));
  const slipRest = i => at('phone', 300, 294 + i * 74, .013);
  const onReceipt = i => at('r' + i, 262, 70, .007);
  const onGrid = at('ojk', 300, 248, .006);

  // ── sound + cue events ──
  ev.push({ t: T.inMoney, type: 'ding', v: 1 }, ...T.tagihan.map((t, i) => ({ t, type: 'ding', v: .8, k: i + 1 })), { t: T.tent, type: 'pop', k: 0 });
  T.items.forEach((t, i) => ev.push({ t, type: 'cring', k: i }, { t: t + .32, type: 'land', v: .5 }));
  ev.push({ t: T.calc, type: 'whoosh' }, ...T.calcK.map((t, i) => ({ t, type: 'key', k: i })), { t: T.sum, type: 'key', k: 9 }, { t: T.times, type: 'key', k: 10 },
    { t: T.year, type: 'musicStop' }, { t: T.rise, type: 'big', v: 1 }, { t: T.unused, type: 'stamp' }, { t: T.unused + .35, type: 'stamp' },
    { t: T.ojk, type: 'whoosh' }, { t: T.ojk + .2, type: 'drone' }, ...[...Array(33)].map((_, i) => ({ t: T.grid + i * .045, type: 'tik', k: i })), { t: T.avg, type: 'pop', k: 2 }, { t: T.meToo, type: 'hop' },
    { t: T.home, type: 'heartIn' }, ...T.del.map((t, i) => ({ t: t + .35, type: 'pluck', k: i })), { t: T.dark, type: 'lock' },
    { t: T.pad, type: 'warmIn' }, ...T.write.map((t, i) => ({ t, type: 'pop', k: 3 + i })), { t: T.stick + .45, type: 'slap' },
    { t: T.call, type: 'vibrate' }, { t: T.endCard, type: 'slam' }, { t: T.endCard + .1, type: 'resolve' });

  // ── live subjects for the camera ──
  Object.assign(subj, {
    phone: () => at('phone', 150, 300, 0), phoneTop: () => at('phone', 150, 200, 0), tent: () => V(-.06, .07, .07),
    rcpt: () => V(-.44, 0, .03), calcNum: () => at('phone', 160, 290, 0), ojk: () => at('ojk', 170, 200, 0),
    pad: () => V(S.c.x, 0, S.c.z), monNote: () => noteMonPos.clone().setY(MON.lift + .08), wide: () => V(0, 0, -.06), endc: () => V(-.02, 0, .2),
  });

  // big red number that rises out of the calculator
  const [bcv, bc] = K.canvas(420, 110, 3); bc.clearRect(0, 0, 420, 110); K.txt(bc, '14.724.000', 210, 58, { size: 84, wt: 700, font: K.SANS, col: C.red, align: 'center' });
  const big = new THREE.Mesh(new THREE.PlaneGeometry(.30, .0786), new THREE.MeshStandardMaterial({ map: world.tex(bcv), transparent: true, alphaTest: .2, side: THREE.DoubleSide, roughness: .5 }));
  big.castShadow = true; scene.add(big);
  const [ycv, yc] = K.canvas(300, 70, 3); yc.clearRect(0, 0, 300, 70); yc.fillStyle = C.ink; K.rr(yc, 0, 6, 300, 58, 29); yc.fill(); K.txt(yc, 'RUPIAH · SETAHUN', 150, 36, { size: 22, wt: 600, col: '#fff', align: 'center', ls: 3 });
  const yr = new THREE.Mesh(new THREE.PlaneGeometry(.15, .035), new THREE.MeshStandardMaterial({ map: world.tex(ycv), transparent: true, alphaTest: .2, side: THREE.DoubleSide })); scene.add(yr);

  const M4 = new THREE.Matrix4(), Qn = new THREE.Quaternion(), Sv = new THREE.Vector3();
  return t => {
    // ── phone screen state ──
    if (t < T.calc) setScreen({ mode: 'bank', saldo: t < T.inMoney ? 'Rp1.240.512' : 'Rp9.240.512', inK: clamp((t - T.inMoney) / .2), n: T.tagihan.filter(x => t >= x).length });
    else if (t < T.home) {
      let k = T.calcK.filter(x => t >= x).length; if (t >= T.sum) k = 5; if (t >= T.times) k = 6; if (t >= T.year) k = 7;
      const hot = k > 0 && k < 5 && t - T.calcK[k - 1] < .15 ? '+' : (t >= T.sum && t - T.sum < .15) || (t >= T.year && t - T.year < .15) ? '=' : (t >= T.times && t - T.times < .15) ? '×' : '';
      setScreen({ mode: 'calc', k, hot });
    } else if (t < T.call) {
      const gone = T.del.filter(x => t >= x + .35).length, wob = T.del.findIndex(x => t >= x && t < x + .35);
      setScreen({ mode: 'home', gone, wob, t: wob >= 0 ? Math.round(t * 30) / 30 : 0, dark: Math.round(ss(seg(t, T.dark, T.dark + .5)) * 20) / 20 });
    } else setScreen({ mode: 'call' });
    // phone vibrates on the call
    const vib = t >= T.call && t < T.endCard + .5 ? Math.sin(t * 95) * .003 * (Math.sin(t * 7) > -.3 ? 1 : 0) : 0;
    phone.position.set(P.c.x + vib, 0, P.c.z); phone.rotation.y = P.yaw + vib * 2;

    // ── tent card: pops up with the question, lies down when the story starts ──
    const tu = pop(t, T.tent, .45, .02), td = seg(t, T.tentDown, T.tentDown + .35);
    tent.visible = t >= T.tent - .01; tent.rotation.x = -Math.PI / 2 * (1 - tu.hinge) - Math.PI / 2 * eio(td) * 0; tent.position.y = tu.y;
    tent.scale.set(1, td > 0 ? 1 - ei(td) : 1, 1); if (td >= 1) tent.visible = false;

    // ── receipts slam in on their words; two get stamped "jarang dipake" ──
    rc.forEach((r, i) => {
      const d = CARDS['r' + i], ti = T.items[i], p = seg(t, ti, ti + .32);
      r.g.visible = t >= ti; r.g.position.set(d.c.x, (1 - ei(p)) * .22, d.c.z); r.g.rotation.z = (1 - p) * .25 * (i % 2 ? 1 : -1);
      const gray = ITEMS[i].used && t >= T.unused + (i === 3 ? .35 : 0); if (gray !== r.gray) { r.gray = gray; r.draw(gray); r.g.userData.redraw(); }
    });

    // ── OJK blocks rise in a wave; the card prints the average ──
    ojk.visible = t >= T.ojk - .8;
    bpos.forEach((p0, i) => { const ti = T.grid + i * .045, e = back(seg(t, ti, ti + .25), 2), h = .004 + .028 * e * (t >= ti ? 1 : 0);
      M4.compose(V(p0.x, p0.y + h / 2, p0.z), Qn, Sv.set(1, Math.max(.001, h), 1)); blocks.setMatrixAt(i, M4); });
    blocks.instanceMatrix.needsUpdate = true; blocks.visible = t >= T.grid - .1;
    if ((t >= T.avg) !== ojkAvg) { ojkAvg = t >= T.avg; drawOJK(ojkAvg); ojk.userData.redraw(); }

    // ── sticky note: written on the pad, then slapped onto the monitor ──
    const n = T.write.filter(x => t >= x).length, typed = n ? clamp((t - T.write[n - 1]) / .5) : 1;
    const key = n + ':' + Math.round(typed * 12); if (key !== noteKey) { noteKey = key; drawNote(n, typed); noteTex.needsUpdate = true; }
    const fly = seg(t, T.stick, T.stick + .45), fe = eio(fly);
    if (t < T.stick) { note.position.copy(notePadPos); note.rotation.set(-Math.PI / 2, 0, -S.yaw); }
    else { note.position.copy(notePadPos).lerp(noteMonPos, fe); note.position.y += arc(fly) * .14; note.rotation.set(lerp(-Math.PI / 2, -.04, fe), 0, lerp(-S.yaw, .05, fe)); }
    note.visible = t >= T.pad - 1.5;
    padUnder.visible = note.visible;

    // ── the big number ──
    const br = pop(t, T.rise, .55, .03), bu = seg(t, T.rise, T.rise + .5), bfall = seg(t, T.ojk - .6, T.ojk - .2);
    big.visible = yr.visible = t >= T.rise && bfall < 1;
    if (big.visible) { const base = at('phone', 150, 300, .02); big.position.copy(base).add(V(0, .09 + .07 * eo(bu) + br.y, -.2)); big.quaternion.copy(ctx.camera.quaternion); const s = (.55 + .35 * back(bu, 2.4)) * (1 - ei(bfall)); big.scale.setScalar(Math.max(.001, s));
      yr.position.copy(big.position).add(V(0, -.062 * s, 0)); yr.quaternion.copy(ctx.camera.quaternion); yr.scale.setScalar(Math.max(.001, s * eo(seg(t, T.rise + .25, T.rise + .5)))); }

    // ── the four slips ──
    cast.forEach((m, i) => {
      const t0 = T.tagihan[i], pp = pop(t, t0, .4, .03);
      let pos = slipRest(i), yaw = 0, e = pp.e, hinge = pp.hinge, sq = pp.sq, scale = 1, vis = t >= t0 - .05;
      // hop from the phone to its receipt when the item is named
      const ti = T.items[i], hp = hops(t, [{ t0: ti - .05, t1: ti + .45, from: slipRest(i), to: onReceipt(i), h: .09 }], slipRest(i));
      pos = hp.pos; if (hp.air !== null) sq = squash(t, [ti + .45], [ti - .05], hp.air);
      if (t >= ti + .45) { const bb = beatBounce(t, ti + .45, T.calc - .3, .008, i * .12); pos.y += bb.y; sq *= bb.sq; }
      // into the calculator: all four hop back onto the phone and get squashed by the sum
      const tc = T.calcK[i], hp2 = hops(t, [{ t0: tc - .1, t1: tc + .3, from: onReceipt(i), to: at('phone', 60 + i * 60, 470, .013), h: .1 }], onReceipt(i));
      if (t >= tc - .1) { pos = hp2.pos; if (hp2.air !== null) sq = squash(t, [tc + .3], [tc - .1], hp2.air); }
      if (t >= T.year) { const s2 = seg(t, T.year, T.year + .2); sq *= 1 - .35 * Math.sin(Math.PI * s2); }
      // the context: slip 1 hops onto the OJK grid ("persis kayak gua"); the rest stay on the phone
      if (i === 1) { const hp3 = hops(t, [{ t0: T.meToo, t1: T.meToo + .5, from: at('phone', 120, 470, .013), to: onGrid, h: .16 }], at('phone', 120, 470, .013)); if (t >= T.meToo) { pos = hp3.pos; if (hp3.air !== null) sq = squash(t, [T.meToo + .5], [T.meToo], hp3.air); } }
      // the peak: each slip flattens back into a sticker and fades as its app is deleted
      const td = T.del[i] + .35; if (t >= td) { const rp = seg(t, td, td + .3); hinge = 1 - ss(rp); e = 1 - ss(rp); scale = 1 - ei(seg(t, td + .2, td + .5)); }
      yaw = i === 1 && t >= T.meToo ? -.3 : 0;
      m.set({ pos, yaw, e, hinge, sq, scale, vis: vis && scale > .01 });
      const blink = hash(Math.floor(t * 2.3) + i * 13) < .08; m.blink(blink);
    });

    // ── closing card drops ──
    const ep = seg(t, T.endCard, T.endCard + .35);
    endc.visible = t >= T.endCard; endc.position.set(E.c.x, (1 - ei(ep)) * .35, E.c.z);
    // exposure: the peak goes a little darker
    ctx.fx.expo = 1 - .22 * ss(seg(t, T.dark - .2, T.dark + .6)) + .22 * ss(seg(t, T.pad - .6, T.pad + .2));
  };
}

// ── the one take: [t, target, dist, az, el, fov, offset?, {ease}?] ──
export function keys(ctx) {
  const T = ctx.T, R = { ease: 1 };
  return [
    [0, 'phone', 1.22, .16, 1.0, 40],
    [T.inMoney, 'phone', 1.18, .12, 1.02, 40],
    [T.tent + .2, 'phoneTop', 1.3, .1, .92, 40],
    [T.items[0] - .45, 'phoneTop', 1.32, .08, .92, 40, null, R],
    [T.items[0] + .1, 'rcpt', 1.3, .12, 1.08, 40],
    [T.items[3] + .6, 'rcpt', 1.24, .1, 1.1, 40, null, R],
    [T.calc + .15, 'calcNum', 1.0, -.03, 1.1, 40],
    [T.rise - .2, 'calcNum', .96, -.02, 1.12, 40, null, R],
    [T.rise + .4, 'calcNum', 1.08, .0, .98, 40],
    [T.unused - .2, 'calcNum', 1.1, .03, .96, 40, null, R],
    [T.unused + .3, 'rcpt', 1.3, .14, 1.06, 40],
    [T.ojk - .35, 'rcpt', 1.26, .12, 1.06, 40, null, R],
    [T.ojk + .2, 'ojk', 1.12, -.08, 1.1, 40],
    [T.meToo + .8, 'ojk', 1.08, -.06, 1.12, 40, null, R],
    [T.home + .1, 'phone', 1.22, .05, .98, 40],
    [T.dark + .8, 'phone', 1.14, .03, .92, 38, null, R],
    [T.pad + .1, 'pad', .86, .2, .86, 40],
    [T.write[2] + .7, 'pad', .8, .18, .9, 40, null, R],
    [T.stick + .55, 'monNote', 1.0, .1, .42, 40],
    [T.call - .4, 'monNote', .96, .08, .4, 40, null, R],
    [T.call + .3, 'phone', 1.05, -.06, 1.02, 40],
    [T.endCard - .3, 'phone', 1.1, -.05, 1.04, 40, null, R],
    [T.endCard + .4, 'endc', 2.95, .04, 1.05, 40],
    [ctx.DUR, 'endc', 3.05, .06, 1.06, 40],
  ];
}
export const shakes = ctx => [[ctx.T.rise, .003, 9], [ctx.T.stick + .45, .004, 9], [ctx.T.endCard + .35, .005, 8]];
export const dur = ctx => ctx.DUR;
export const discWindow = t => true;
export const subHTML = s => s.replace(/(14\.724\.000|Empat belas juta|1\.227\.000|Satu juta dua ratus ribu lebih)/g, '<b>$1</b>');
