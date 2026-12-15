// Peta Tubuh: "Nasi vs es teh manis". Split screen: same anatomy rendered twice (left = nasi, right = es teh manis).
// window.renderAt(t), window.DURATION.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const W = 1080, H = 1920, HW = 540;
const P = await (await fetch('models/points.json')).json();
const LINES = await (await fetch('lines.json')).json();
const WORDS = await (await fetch('words.json')).json();
// silence inserted in the mix: 0.5 s before line 1 and 0.5 s more before line 4 (Hitungan Sehat)
const shift = (i) => (i >= 1 ? .5 : 0) + (i >= 4 ? .5 : 0);
LINES.forEach(l => { l.start += shift(l.i); l.end = l.start + l.dur; });
WORDS.forEach(w => { w.s += shift(w.line); w.e += shift(w.line); });
const L = (i) => LINES[i];
const wordT = (line, re, nth = 0) => WORDS.filter(w => w.line === line && re.test(w.w))[nth].s;
const DUR = +(L(8).end + 1.6).toFixed(2);

const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
const win = (t, a, b, f = .3) => Math.min(smooth(a, a + f, t), 1 - smooth(b - f, b, t));
const V = (a) => new THREE.Vector3(a[0], a[1], a[2]);
function hermite(keys) {
  const ts = keys.map(k => k[0]), ps = keys.map(k => V(k[1]));
  const ms = ps.map((p, i) => (i === 0 || i === ps.length - 1 || keys[i][2] === 'h') ? new THREE.Vector3() : ps[i + 1].clone().sub(ps[i - 1]).divideScalar(ts[i + 1] - ts[i - 1]));
  return (t) => {
    if (t <= ts[0]) return ps[0].clone();
    if (t >= ts[ts.length - 1]) return ps[ps.length - 1].clone();
    let i = 0; while (t > ts[i + 1]) i++;
    const h = ts[i + 1] - ts[i], u = (t - ts[i]) / h, u2 = u * u, u3 = u2 * u;
    return ps[i].clone().multiplyScalar(2 * u3 - 3 * u2 + 1).add(ms[i].clone().multiplyScalar((u3 - 2 * u2 + u) * h))
      .add(ps[i + 1].clone().multiplyScalar(-2 * u3 + 3 * u2)).add(ms[i + 1].clone().multiplyScalar((u3 - u2) * h));
  };
}

// ------------------------------------------------------------------ timeline (from the VO)
const T = { b1: L(1).start - .3, b2: L(2).start - .3, b3: L(3).start - .3, calc: L(4).start - .4, tips: L(5).start - .2, les: L(7).start - .1, share: L(8).start - .1 };
T.openEnd = L(0).end + .25;
T.r1 = wordT(4, /^Es$/); T.r2 = wordT(4, /^Nasi$/); T.r3 = wordT(4, /^Makan$/); T.tot = T.r3 + .9;
T.k1 = wordT(6, /^Makan$/); T.k2 = wordT(6, /^Jalan$/); T.k3 = wordT(6, /^Ganti$/);
// "minutes after eating" shown by the ticker: mouth 0-5, gut 5-20, blood 20-120
const minute = (t) => t < T.b2 ? 5 * smooth(T.b1, T.b2, t) : t < T.b3 ? 5 + 15 * clamp((t - T.b2) / (T.b3 - T.b2), 0, 1) : 20 + 100 * clamp((t - T.b3) / (T.calc - T.b3), 0, 1);
// illustrative blood-glucose curves (relative rise): es teh peaks early (~30 min) and falls fast; nasi carries more glucose, broader curve
const gam = (m, A, p, k) => m <= 0 ? 0 : A * Math.pow(m / p, k) * Math.exp(k * (1 - m / p));
const CURVE = [(m) => gam(m, 1.0, 45, 1.7), (m) => gam(m, .78, 28, 2.4) - .1 * smooth(70, 115, m)];

// ------------------------------------------------------------------ renderer + scene
const canvas = document.getElementById('c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.setSize(W, H, false); renderer.setPixelRatio(1); renderer.setClearColor(0, 0); renderer.autoClear = false;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
const scene = new THREE.Scene();
scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), .04).texture;
scene.environmentIntensity = .55;
const key = new THREE.DirectionalLight(0xf5f2ea, 2.0); key.position.set(-2, 4, 3); scene.add(key);
const rim = new THREE.DirectionalLight(0xb9a4ff, 1.4); rim.position.set(3, 2, -3); scene.add(rim);
scene.add(new THREE.HemisphereLight(0xe8e4ff, 0x0b0f14, .5));
const camera = new THREE.PerspectiveCamera(30, HW / H, .005, 60);
camera.setViewOffset(HW, H, 0, 110, HW, H);

const rimMat = (color, power, intensity) => new THREE.ShaderMaterial({
  uniforms: { uColor: { value: new THREE.Color(color) }, uPow: { value: power }, uI: { value: intensity } },
  vertexShader: `varying vec3 vN; varying vec3 vV; void main(){ vec4 mv = modelViewMatrix * vec4(position,1.); vN = normalize(normalMatrix * normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix * mv; }`,
  fragmentShader: `uniform vec3 uColor; uniform float uPow; uniform float uI; varying vec3 vN; varying vec3 vV;
    void main(){ float r = pow(1. - abs(dot(normalize(vN), normalize(vV))), uPow); gl_FragColor = vec4(uColor * r * uI, r * uI); }`,
  transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
});
const M = {
  skin: rimMat(0xcfc6ff, 2.3, .7),
  skeleton: new THREE.MeshStandardMaterial({ color: 0xd8d4cc, roughness: .55, transparent: true, opacity: .12, depthWrite: false }),
  brain: new THREE.MeshPhysicalMaterial({ color: 0xd9a6b0, roughness: .45, clearcoat: .5 }),
  heart: new THREE.MeshPhysicalMaterial({ color: 0x9c1e22, roughness: .38, clearcoat: .8, emissive: 0xff2a20, emissiveIntensity: .1 }),
  lung: new THREE.MeshPhysicalMaterial({ color: 0xf0a2a6, roughness: .4, transparent: true, opacity: .12, depthWrite: false }),
  trachea: new THREE.MeshStandardMaterial({ color: 0xf1e2d2, roughness: .45, transparent: true, opacity: .35, depthWrite: false }),
  arteries: new THREE.MeshStandardMaterial({ color: 0xd23434, roughness: .4, transparent: true, opacity: .3, depthWrite: false, emissive: 0xf5f2ea, emissiveIntensity: 0 }),
  veins: new THREE.MeshStandardMaterial({ color: 0x3d63c9, roughness: .45, transparent: true, opacity: .1, depthWrite: false }),
  legmuscle: new THREE.MeshStandardMaterial({ color: 0xa8332e, roughness: .5, transparent: true, opacity: .06, depthWrite: false }),
  liver: new THREE.MeshPhysicalMaterial({ color: 0x8a3a35, roughness: .4, clearcoat: .6, transparent: true, opacity: .75, emissive: 0xb9a4ff, emissiveIntensity: 0 }),
};
const loader = new GLTFLoader();
const loadGeo = (name) => new Promise((res, rej) => loader.load(`models/${name}.glb`, g => {
  let geo = null; g.scene.traverse(o => { if (o.isMesh && !geo) geo = o.geometry; });
  geo.deleteAttribute('normal'); geo.computeVertexNormals(); res(geo);
}, undefined, rej));
const meshes = {}; const geos = {};
const ORDER = { skeleton: 1, veins: 2, arteries: 3, legmuscle: 2, lungL: 4, lungR: 4, skin: 10 };
for (const [name, mat] of Object.entries({ skeleton: M.skeleton, brain: M.brain, heart: M.heart, lungL: M.lung, lungR: M.lung, trachea: M.trachea,
  arteries: M.arteries, veins: M.veins, legmuscle: M.legmuscle, skin: M.skin })) {
  const geo = await loadGeo(name), m = new THREE.Mesh(geo, mat); m.renderOrder = ORDER[name] || 0;
  if (name === 'heart') { geo.computeBoundingBox(); const c = geo.boundingBox.getCenter(new THREE.Vector3()); geo.translate(-c.x, -c.y, -c.z); m.position.copy(c); }
  scene.add(m); meshes[name] = m; geos[name] = geo;
}
// liver: illustrative ellipsoid in the right upper abdomen (the BodyParts3D set here has no digestive organs)
const LIVER = [-.068, 1.172, .035];
{ const g = new THREE.SphereGeometry(1, 48, 32); const m = new THREE.Mesh(g, M.liver); m.scale.set(.092, .052, .066); m.rotation.z = -.28; m.position.copy(V(LIVER)); m.renderOrder = 5; scene.add(m); meshes.liver = m; }

// ------------------------------------------------------------------ particles: one shared sprite pool, filled per half
const glowTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d');
  const g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.18, 'rgba(255,255,255,.9)'); g.addColorStop(.42, 'rgba(255,255,255,.28)'); g.addColorStop(1, 'rgba(255,255,255,0)');
  x.fillStyle = g; x.fillRect(0, 0, 128, 128); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const POOL = Array.from({ length: 520 }, () => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, transparent: true, depthTest: false, depthWrite: false, blending: THREE.AdditiveBlending })); s.renderOrder = 20; s.visible = false; scene.add(s); return s; });
let pi = 0;
const put = (p, size, col, op) => { if (op <= .003 || pi >= POOL.length) return; const s = POOL[pi++]; s.visible = true; s.position.copy(p); s.scale.setScalar(size); s.material.color.copy(col); s.material.opacity = Math.min(1, op); };
const GLU = new THREE.Color(0xf5f2ea), FRU = new THREE.Color(0xb9a4ff);
let seed = 21; const rnd = () => (seed = (seed * 9301 + 49297) % 233280) / 233280, r2 = () => rnd() * 2 - 1;

const MOUTH = [0, 1.535, .085], STOMACH = [.058, 1.168, .045], GUT = [0, 1.03, .05];
const FOOD = hermite([[0, MOUTH], [.12, [0, 1.505, .01]], [.22, [0, 1.47, -.035]], [.45, [0, 1.38, -.042]], [.68, [.005, 1.28, -.03]], [.85, [.03, 1.205, .005]], [1, STOMACH]]);
const TOGUT = hermite([[0, STOMACH], [.35, [.04, 1.1, .06]], [.6, [-.02, 1.06, .07]], [.8, [.03, 1.02, .06]], [1, GUT]]);
const TOLIVER = hermite([[0, GUT], [.5, [-.045, 1.1, .05]], [1, LIVER]]);
const TOHEART = hermite([[0, LIVER], [.45, [-.02, 1.22, .0]], [1, P.heart]]);
// bab 01: nasi = chains of 6 bonded glucose (starch), slow; es teh = sucrose pairs (glucose + fructose), fast
const CH = Array.from({ length: 10 }, (_, i) => ({ t0: T.b1 + .6 + i * .55, j: [r2() * .006, r2() * .006] }));
const PR = Array.from({ length: 22 }, (_, i) => ({ t0: T.b1 + .4 + i * .3, j: [r2() * .006, r2() * .006] }));
// bab 02: the same units continue from stomach -> gut -> liver -> heart
const NG = Array.from({ length: 60 }, (_, i) => ({ t0: T.b2 + .5 + i * .09, j: new THREE.Vector3(r2() * .012, r2() * .01, r2() * .012) }));
const EG = Array.from({ length: 22 }, (_, i) => ({ t0: T.b2 + .5 + i * .24, j: new THREE.Vector3(r2() * .012, r2() * .01, r2() * .012), stay: new THREE.Vector3(r2() * .06, r2() * .03, r2() * .04) }));
// bab 03: glucose in the blood = sparkles on artery vertices, count follows the curve
const AV = (() => { const p = geos.arteries.attributes.position, out = []; const idx = Array.from({ length: p.count }, (_, i) => i);
  for (let k = 0; k < 380; k++) { const i = idx[Math.floor(rnd() * idx.length)]; out.push({ p: new THREE.Vector3().fromBufferAttribute(p, i), ph: rnd() * 6.28, sp: 2 + rnd() * 4, r: rnd() }); } return out; })();

function particles(side, t) {
  pi = 0; POOL.forEach(s => { s.visible = false; });
  const camD = (p) => camera.position.distanceTo(p);
  const sz = (p, k) => Math.max(.0025, camD(p) * k);
  const on1 = win(t, T.b1 + .2, T.b2 + .2, .4), on2 = win(t, T.b2, T.b3 + .3, .4);
  if (on1 > 0) {
    if (side === 0) CH.forEach(c => { const u = (t - c.t0) / 4.2; if (u <= 0) return;
      const sp = .006 + .012 * smooth(.35, 1, u);                        // the chain gets cut as it moves
      for (let k = 0; k < 6; k++) { const p = FOOD(clamp(u - k * sp / .5, 0, 1)); p.x += c.j[0]; p.z += c.j[1]; if (u >= 1) p.add(new THREE.Vector3(Math.sin(c.t0 * 7 + k) * .015, Math.cos(c.t0 * 5 + k) * .01, 0)); put(p, sz(p, .013), GLU, on1 * Math.min(1, u * 5)); } });
    else PR.forEach(c => { const u = (t - c.t0) / 1.9; if (u <= 0) return;
      for (let k = 0; k < 2; k++) { const p = FOOD(clamp(u - k * .012, 0, 1)); p.x += c.j[0] + (k ? .004 : 0); p.z += c.j[1]; if (u >= 1) p.add(new THREE.Vector3(Math.sin(c.t0 * 7 + k) * .015, Math.cos(c.t0 * 5 + k) * .01, 0)); put(p, sz(p, .013), k ? FRU : GLU, on1 * Math.min(1, u * 5)); } });
  }
  if (on2 > 0) {
    const route = (u, j) => { const p = u < 1 ? TOGUT(u) : u < 2 ? TOLIVER(u - 1) : TOHEART(Math.min(1, u - 2)); return p.add(j.clone().multiplyScalar(u < 2.6 ? 1 : 0)); };
    if (side === 0) NG.forEach(g => { const u = (t - g.t0) / 1.1; if (u <= 0) return; const p = route(u, g.j); put(p, sz(p, .012), GLU, on2 * Math.min(1, u * 4) * (1 - smooth(2.7, 3, u))); });
    else EG.forEach(g => { const u = (t - g.t0) / 1.1; if (u <= 0) return;
      const pg = route(u, g.j); put(pg, sz(pg, .012), GLU, on2 * Math.min(1, u * 4) * (1 - smooth(2.7, 3, u)));
      const pf = u < 2 ? route(u, g.j).add(new THREE.Vector3(.005, 0, 0)) : V(LIVER).add(g.stay.clone().multiplyScalar(smooth(2, 2.6, u)));
      put(pf, sz(pf, .012), FRU, on2 * Math.min(1, u * 4)); });
  }
  const lv = bloodLevel(side, t);
  if (lv > 0) AV.forEach(a => { if (a.r > lv) return; put(a.p, sz(a.p, .006), GLU, .85 * Math.max(0, Math.sin(t * a.sp + a.ph)) ** 2 + .15); });
}
const bloodLevel = (side, t) => win(t, T.b3, T.tips + 1.2, .5) * clamp(CURVE[side](minute(t)) * 1.0, 0, 1);

// ------------------------------------------------------------------ camera (both halves share it: same body, two stories)
const CAM = hermite([
  [0, [-.55, 1.0, 4.4]], [T.b1 - .5, [-.35, 1.02, 4.3]],
  [T.b1 + 1.2, [-.55, 1.36, 1.95]], [T.b2 - .4, [-.45, 1.35, 1.9], 'h'],
  [T.b2 + 1.2, [-.65, 1.12, 1.75]], [T.b3 - .4, [-.55, 1.1, 1.7], 'h'],
  [T.b3 + 1.4, [-.45, 1.0, 4.4]], [T.calc, [.1, 1.0, 4.45], 'h'],
  [DUR, [.5, 1.0, 4.4]],
]);
const TGT = hermite([
  [0, [0, .92, 0]], [T.b1 - .5, [0, .93, 0]],
  [T.b1 + 1.2, [.01, 1.33, 0]], [T.b2 - .4, [.01, 1.33, 0], 'h'],
  [T.b2 + 1.2, [-.008, 1.1, .02]], [T.b3 - .4, [-.008, 1.1, .02], 'h'],
  [T.b3 + 1.4, [0, .92, 0]], [T.calc, [0, .92, 0], 'h'],
  [DUR, [0, .93, 0]],
]);

// ------------------------------------------------------------------ overlays
const $ = (id) => document.getElementById(id);
const v3 = new THREE.Vector3();
const toScreen = (p, side) => { v3.copy(p).project(camera); return [side * HW + (v3.x + 1) / 2 * HW, (1 - v3.y) / 2 * H, v3.z]; };
const BABS = [
  { a: T.b1, b: T.b2 - .15, n: 'BAB 01/03', t: 'Di mulut' },
  { a: T.b2, b: T.b3 - .15, n: 'BAB 02/03', t: 'Di usus dan hati' },
  { a: T.b3, b: T.calc, n: 'BAB 03/03', t: 'Masuk ke darah' },
];
const TAGS = [
  { side: 0, a: T.b1 + 1.6, b: T.b2 - .2, at: [0, 1.42, -.04], n: 'Pati nasi', v: 'rantai glukosa', cls: 'paper', dx: 0, dy: 260 },
  { side: 1, a: T.b1 + 1.2, b: T.b2 - .2, at: [0, 1.42, -.04], n: 'Gula es teh', v: 'glukosa + fruktosa', dx: 0, dy: 260 },
  { side: 0, a: T.b2 + 1.6, b: T.b3 - .2, at: GUT, n: 'Usus', v: 'pati → glukosa', cls: 'paper', dx: 0, dy: 240 },
  { side: 1, a: T.b2 + 3.0, b: T.b3 - .2, at: LIVER, n: 'Hati', v: 'fruktosa diolah', dx: 40, dy: 300 },
  { side: 0, a: T.b3 + 1.6, b: T.calc - .1, at: P.heart, n: 'Glukosa', v: '±42 g', cls: 'paper', dx: 0, dy: -260 },
  { side: 1, a: T.b3 + 1.6, b: T.calc - .1, at: P.heart, n: 'Glukosa', v: '±15 g', dx: 0, dy: -260 },
];
const tagsEl = $('tags');
TAGS.forEach(g => { const d = document.createElement('div'); d.className = 'pc-tag'; d.style.opacity = 0;
  d.innerHTML = `<div class="t"><div class="n">${g.n}</div><div class="v ${g.cls || ''}">${g.v}</div></div>`; tagsEl.appendChild(d); g.el = d; });
const CAPS = [
  [0, 0, 'Segelas es teh manis isinya sekitar <b>30 gram gula</b>.'],
  [0, 1, 'Tapi sepiring nasi bawa glukosa ke darahmu <b>hampir 3 kali lebih banyak</b>.'],
  [1, 0, 'Mulai dari mulut. Gula di es teh sudah <b>siap diserap</b>, jadi cepat lewat.'],
  [1, 2, 'Nasi itu pati, <b>rantai panjang glukosa</b> yang harus dipotong dulu.'],
  [2, 0, 'Di usus, gula es teh pecah dua. Separuhnya <b>fruktosa</b>, diolah hati, dan tidak banyak menaikkan gula darah.'],
  [2, 2, 'Pati nasi, <b>hampir semuanya jadi glukosa</b>.'],
  [3, 0, 'Es teh naik lebih cepat, <b>puncaknya ±30 menit</b>.'],
  [3, 1, 'Nasi membawa <b>glukosa lebih banyak</b> ke darah.'],
  [5, 0, 'Jadi yang penting <b>cara makannya</b>. Simpan 3 trik ini.'],
  [8, 0, 'Bagikan ke keluarga yang tiap makan <b>selalu pesan es teh manis</b>.'],
];
const sentStart = (line, k) => { const ws = WORDS.filter(w => w.line === line), tx = L(line).text.split(/\s+/); let n = 0;
  for (let i = 0; i < ws.length; i++) { if (n === k) return ws[i].s; if (/[.?!]$/.test(tx[i])) n++; } return ws[0].s; };
CAPS.forEach(c => { c.s = sentStart(c[0], c[1]) - .1; });
CAPS.forEach((c, i) => { const nx = CAPS[i + 1]; c.e = nx && nx[0] === c[0] ? nx.s : Math.min(L(c[0]).end + .5, nx ? nx.s : DUR); });
CAPS[CAPS.length - 1].e = DUR;
function spark(m) {
  const w = 592, h = 58, X = (mm) => 4 + mm / 120 * (w - 12), Y = (v) => h - 6 - v * (h - 12);
  let s = `<line x1="4" x2="${w - 8}" y1="${h - 6}" y2="${h - 6}" stroke="#263040" stroke-width="1.5"/>`;
  [['#F5F2EA', 0], ['#B9A4FF', 1]].forEach(([c, k]) => { const pts = []; for (let mm = 0; mm <= m + .01; mm += 2) pts.push(`${X(mm).toFixed(1)},${Y(Math.max(0, CURVE[k](mm))).toFixed(1)}`);
    if (pts.length < 2) pts.push(`${X(m)},${Y(0)}`);
    s += `<polyline points="${pts.join(' ')}" fill="none" stroke="${c}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="${X(m)}" cy="${Y(Math.max(0, CURVE[k](m)))}" r="6" fill="${c}" stroke="#0B0F14" stroke-width="3"/>`; });
  $('spark').innerHTML = s;
}
const show = (el, a, dy = 18) => { el.style.opacity = a; el.style.transform = a > 0 ? `translateY(${dy * (1 - a)}px)` : ''; };
const SRC = [
  [0, T.b1, 'Es teh ±30 g gula/gelas: uji sampel Menkes 2026 (iNews) · Nasi ±28 g karbo/100 g (Alodokter, Halodoc), porsi 150 g (Isi Piringku)'],
  [T.b1, T.b3, 'Gula pasir (sukrosa) = 50% glukosa + 50% fruktosa · Fruktosa diolah terutama di hati'],
  [T.b3, T.calc, 'Minuman 29 g sukrosa: puncak gula darah di menit 30 (studi 2020, PubMed 32416157) · Kurva: ilustrasi, beda tiap orang'],
  [T.calc, T.tips, 'Hitungan dari: es teh ±30 g sukrosa → ±15 g glukosa · nasi 150 g × ±28 g karbo/100 g ≈ 42 g'],
  [T.tips, DUR + 1, 'Shukla et al., Diabetes Care 2015 · Reynolds et al., Diabetologia 2016'],
];

// ------------------------------------------------------------------ frame
let lastCap = -2, lastBab = -2;
function renderAt(t) {
  camera.position.copy(CAM(t)); camera.lookAt(TGT(t)); camera.updateMatrixWorld();
  meshes.heart.scale.setScalar(1 + .022 * Math.exp(-((t % .9) * 8)));
  const blur = Math.max(win(t, T.calc, T.tips + .3, .5), win(t, T.tips, DUR + 1, .5));
  canvas.style.filter = blur > 0 ? `blur(${10 * blur}px) brightness(${1 - .55 * blur})` : '';
  renderer.setScissorTest(true); renderer.setViewport(0, 0, W, H); renderer.setScissor(0, 0, W, H); renderer.clear();
  for (const side of [0, 1]) {
    const lv = bloodLevel(side, t);
    M.arteries.emissiveIntensity = .55 * lv; M.arteries.opacity = .18 + .37 * lv;
    const fru = side === 1 ? smooth(T.b2 + 2.5, T.b2 + 7, t) * win(t, T.b2, T.calc, .6) : 0;
    M.liver.emissiveIntensity = .9 * fru; M.liver.opacity = .55 + .25 * win(t, T.b2, T.b3 + .3, .5);
    particles(side, t);
    renderer.setViewport(side * HW, 0, HW, H); renderer.setScissor(side * HW, 0, HW, H);
    renderer.render(scene, camera);
  }
  renderer.setScissorTest(false);

  const op = win(t, .15, T.openEnd, .4);
  $('scrim').style.opacity = op;
  show($('open'), op);
  $('openN').textContent = (2.8 * smooth(.3, 1.8, t)).toFixed(1).replace('.', ',') + '×';
  const sd = win(t, T.openEnd - .3, T.calc, .4);
  $('sideL').style.opacity = sd; $('sideR').style.opacity = sd;

  const bi = BABS.findIndex(b => t >= b.a && t < b.b);
  $('tick').style.opacity = win(t, T.b1, T.calc, .4);
  if (bi !== lastBab && bi >= 0) { $('babN').textContent = BABS[bi].n; $('babT').textContent = BABS[bi].t; lastBab = bi; }
  show($('bab'), bi >= 0 ? win(t, BABS[bi].a, BABS[bi].b, .35) : 0);
  const m = minute(t); $('tVal').innerHTML = `${Math.round(m)}<small>menit</small>`; $('tSpan').textContent = 'SETELAH MAKAN';
  spark(m);
  $('src').textContent = (SRC.find(s => t >= s[0] && t < s[1]) || SRC[0])[2];

  show($('calc'), win(t, T.calc, T.tips, .45), 40);
  [['r1', T.r1], ['r2', T.r2], ['r3', T.r3], ['tot', T.tot]].forEach(([id, a]) => { $(id).style.opacity = smooth(a - .1, a + .25, t); });
  show($('tips'), win(t, T.tips, DUR + 1, .45), 40);
  [['k1', T.k1], ['k2', T.k2], ['k3', T.k3], ['ktot', T.les]].forEach(([id, a]) => { $(id).style.opacity = smooth(a - .15, a + .25, t); });

  let svg = '';
  TAGS.forEach(g => {
    const a = win(t, g.a, g.b, .3);
    if (a <= 0) { g.el.style.opacity = 0; return; }
    const [x, y, z] = toScreen(V(g.at), g.side), w = g.el.offsetWidth, h = g.el.offsetHeight;
    const x0 = g.side * HW;
    const bx = clamp(x + g.dx - w / 2, x0 + 24, x0 + HW - 24 - w), by = clamp(y + g.dy, 470, 1040);
    g.el.style.opacity = z < 1 ? a : 0; g.el.style.transform = `translate(${bx}px,${by + 20 * (1 - a)}px)`;
    const ex = clamp(x, bx + 20, bx + w - 20), ey = by + (by > y ? 0 : h);
    const c = g.cls ? '#F5F2EA' : '#B9A4FF';
    svg += `<g opacity="${a}"><polyline points="${x.toFixed(1)},${y.toFixed(1)} ${ex.toFixed(1)},${ey.toFixed(1)}" fill="none" stroke="${c}" stroke-width="2.5"/>` +
      `<circle cx="${x}" cy="${y}" r="${16 + 3 * Math.sin(t * 6)}" fill="none" stroke="${c}" stroke-width="3.5"/></g>`;
  });
  $('ov').innerHTML = svg;

  const ci = CAPS.findIndex(c => t >= c.s && t < c.e);
  if (ci !== lastCap) { $('cap').innerHTML = ci >= 0 ? CAPS[ci][2] : ''; lastCap = ci; }
  show($('cap'), ci >= 0 ? win(t, CAPS[ci].s, CAPS[ci].e, .18) : 0, 12);
  $('cap').style.top = (t >= T.tips ? 1330 : 1210) + 'px';
}
await document.fonts.ready;
window.renderAt = renderAt; window.DURATION = DUR; window.T = T;
renderAt(+(new URLSearchParams(location.search).get('t') || 0));
window.ready = true;
