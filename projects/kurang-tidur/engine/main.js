// Peta Tubuh: "Kurang tidur 1 malam". Anatomy scene (BodyParts3D) + brand UI. window.renderAt(t), window.DURATION.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const W = 1080, H = 1920, DUR = 61.2;
const P = await (await fetch('models/points.json')).json();
const LINES = await (await fetch('lines.json')).json();
const WORDS = await (await fetch('words.json')).json();
// silence inserted in the mix: 0.6 s before line 1 (opener -> bab 01) and 0.6 s more before line 5 (Hitungan Sehat)
const shift = (i) => (i >= 1 ? .6 : 0) + (i >= 5 ? .6 : 0);
LINES.forEach(l => { l.start += shift(l.i); l.end = l.start + l.dur; });
WORDS.forEach(w => { w.s += shift(w.line); w.e += shift(w.line); });
const L = (i) => LINES[i];
const wordT = (line, re, nth = 0) => WORDS.filter(w => w.line === line && re.test(w.w))[nth].s;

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
const T = {
  b1: L(1).start - .3, b2: L(2).start - .3, b3: L(3).start - .3, b4: L(4).start - .3,
  calc: L(5).start - .4, calcEnd: L(6).end + .2, les: L(7).start - .2,
};
T.r1 = wordT(5, /^seratus/); T.r2 = wordT(5, /^tinggal/); T.tot = T.r2 + 1.1;
T.openEnd = WORDS.find(w => w.line === 0 && /^Ini$/.test(w.w)).s + 1.6;

// ------------------------------------------------------------------ renderer + scene
const canvas = document.getElementById('c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.setSize(W, H, false); renderer.setPixelRatio(1); renderer.setClearColor(0, 0);
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
const scene = new THREE.Scene();
scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), .04).texture;
scene.environmentIntensity = .55;
const key = new THREE.DirectionalLight(0xf5f2ea, 2.0); key.position.set(-2, 4, 3); scene.add(key);
const rim = new THREE.DirectionalLight(0xb9a4ff, 1.4); rim.position.set(3, 2, -3); scene.add(rim);
scene.add(new THREE.HemisphereLight(0xe8e4ff, 0x0b0f14, .5));
const camera = new THREE.PerspectiveCamera(30, W / H, .005, 60);
camera.setViewOffset(W, H, 0, 130, W, H);

const rimMat = (color, power, intensity) => new THREE.ShaderMaterial({
  uniforms: { uColor: { value: new THREE.Color(color) }, uPow: { value: power }, uI: { value: intensity } },
  vertexShader: `varying vec3 vN; varying vec3 vV; void main(){ vec4 mv = modelViewMatrix * vec4(position,1.); vN = normalize(normalMatrix * normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix * mv; }`,
  fragmentShader: `uniform vec3 uColor; uniform float uPow; uniform float uI; varying vec3 vN; varying vec3 vV;
    void main(){ float r = pow(1. - abs(dot(normalize(vN), normalize(vV))), uPow); gl_FragColor = vec4(uColor * r * uI, r * uI); }`,
  transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
});
const M = {
  skin: rimMat(0xcfc6ff, 2.3, .7),
  skeleton: new THREE.MeshStandardMaterial({ color: 0xd8d4cc, roughness: .55, transparent: true, opacity: .13, depthWrite: false }),
  brain: new THREE.MeshPhysicalMaterial({ color: 0xd9a6b0, roughness: .45, clearcoat: .5, emissive: 0xb9a4ff, emissiveIntensity: 0, transparent: true, opacity: 1 }),
  heart: new THREE.MeshPhysicalMaterial({ color: 0x9c1e22, roughness: .38, clearcoat: .8, emissive: 0xff2a20, emissiveIntensity: .1 }),
  lung: new THREE.MeshPhysicalMaterial({ color: 0xf0a2a6, roughness: .4, transparent: true, opacity: .22, depthWrite: false }),
  bronchi: new THREE.MeshStandardMaterial({ color: 0xf1e2d2, roughness: .45, transparent: true, opacity: .5 }),
  trachea: new THREE.MeshStandardMaterial({ color: 0xf1e2d2, roughness: .45 }),
  partery: new THREE.MeshStandardMaterial({ color: 0x4a74d6, roughness: .4 }),
  pvein: new THREE.MeshStandardMaterial({ color: 0xd2433f, roughness: .4 }),
  arteries: new THREE.MeshStandardMaterial({ color: 0xd23434, roughness: .4, transparent: true, opacity: .3, depthWrite: false, emissive: 0xff4a3a, emissiveIntensity: 0 }),
  veins: new THREE.MeshStandardMaterial({ color: 0x3d63c9, roughness: .45, transparent: true, opacity: .12, depthWrite: false }),
  legmuscle: new THREE.MeshStandardMaterial({ color: 0xa8332e, roughness: .5, transparent: true, opacity: .07, depthWrite: false, emissive: 0xb9a4ff, emissiveIntensity: 0 }),
};
const loader = new GLTFLoader();
const loadGeo = (name) => new Promise((res, rej) => loader.load(`models/${name}.glb`, g => {
  let geo = null; g.scene.traverse(o => { if (o.isMesh && !geo) geo = o.geometry; });
  geo.deleteAttribute('normal'); geo.computeVertexNormals(); res(geo);
}, undefined, rej));
const meshes = {};
const ORDER = { skeleton: 1, veins: 2, arteries: 3, legmuscle: 2, lungL: 4, lungR: 4, brain: 5, skin: 10 };
for (const [name, mat] of Object.entries({ skeleton: M.skeleton, brain: M.brain, heart: M.heart, lungL: M.lung, lungR: M.lung, bronchi: M.bronchi, trachea: M.trachea,
  partery: M.partery, pvein: M.pvein, arteries: M.arteries, veins: M.veins, legmuscle: M.legmuscle, skin: M.skin })) {
  const geo = await loadGeo(name), m = new THREE.Mesh(geo, mat); m.renderOrder = ORDER[name] || 0;
  if (name === 'heart' || name.startsWith('lung')) { geo.computeBoundingBox(); const c = geo.boundingBox.getCenter(new THREE.Vector3()); geo.translate(-c.x, -c.y, -c.z); m.position.copy(c); }
  scene.add(m); meshes[name] = m;
}

// ------------------------------------------------------------------ anchors (brain box: x ±.069, y 1.543-1.709, z -.111 (back) to .069 (front))
const A = {
  pfc: [0, 1.655, .052], amyL: [.022, 1.585, .006], amyR: [-.022, 1.585, .006],
  hipR: [-.028, 1.585, -.026], thal: [0, 1.622, -.03], thigh: [.09, .72, .04], aorta: [.012, 1.1, .012],
};
const glowTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d');
  const g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.18, 'rgba(255,255,255,.9)'); g.addColorStop(.42, 'rgba(255,255,255,.28)'); g.addColorStop(1, 'rgba(255,255,255,0)');
  x.fillStyle = g; x.fillRect(0, 0, 128, 128); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const mkSprite = () => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, transparent: true, depthTest: false, depthWrite: false, blending: THREE.AdditiveBlending })); s.renderOrder = 20; s.material.opacity = 0; scene.add(s); return s; };
const LAV = new THREE.Color(0xb9a4ff), PAPER = new THREE.Color(0xf5f2ea), GREY = new THREE.Color(0x9a93b8);
let seed = 11; const rnd = () => (seed = (seed * 9301 + 49297) % 233280) / 233280, r2 = () => rnd() * 2 - 1;
// bab 01: sparks over the prefrontal cortex that slow down and dim
const pfcSparks = Array.from({ length: 34 }, () => ({ s: mkSprite(), p: new THREE.Vector3(r2() * .05, 1.655 + r2() * .03, .045 + rnd() * .022), ph: rnd() * 6.28, sp: 5 + rnd() * 6 }));
// bab 02: both amygdalae pulse
const amy = [mkSprite(), mkSprite(), mkSprite(), mkSprite()];
// bab 03: glucose dots ride the aorta down to the thigh and pile up outside the muscle
const GLU = hermite([[0, P.abdaorta_hi], [.5, P.abdaorta_lo], [.65, [.045, .97, .04]], [.8, [.07, .92, .07]], [1.05, [.075, .8, .045]], [1.3, A.thigh]]);
const glu = Array.from({ length: 44 }, (_, i) => ({ s: mkSprite(), t0: T.b3 + .3 + i * .12, off: new THREE.Vector3(r2() * .025, r2() * .03, r2() * .02) }));
// bab 04: beta-amyloid specks gather around hippocampus + thalamus
const amyl = Array.from({ length: 70 }, (_, i) => { const c = V(i % 3 ? A.hipR : A.thal); return { s: mkSprite(), p: c.add(new THREE.Vector3(r2() * .02, r2() * .014, r2() * .02)), t0: T.b4 + .8 + i * .085, ph: rnd() * 6.28 }; });

// ------------------------------------------------------------------ camera
const CAM = hermite([
  [0, [-1.0, 1.15, 3.3]], [T.b1 - .6, [-.6, 1.25, 2.9]],
  [T.b1 + 1.0, [-.26, 1.68, .98]], [T.b2 - .4, [-.16, 1.675, .9], 'h'],
  [T.b2 + 1.2, [.9, 1.63, .36]], [T.b3 - .4, [.95, 1.62, .24], 'h'],
  [T.b3 + 1.4, [.8, 1.02, 1.75]], [T.b4 - .4, [.62, .94, 1.55], 'h'],
  [T.b4 + 1.4, [-.9, 1.66, .32]], [T.calc - .2, [-.96, 1.65, .16], 'h'],
  [T.calc + 1.6, [-.9, 1.15, 3.1]], [T.les - .3, [-.55, 1.1, 3.0], 'h'],
  [DUR - 3, [.2, 1.15, 3.4]], [DUR, [.75, 1.1, 3.5]],
]);
const TGT = hermite([
  [0, [0, .93, 0]], [T.b1 - .6, [0, 1.0, 0]],
  [T.b1 + 1.0, [0, 1.62, 0]], [T.b2 - .4, [0, 1.62, 0], 'h'],
  [T.b2 + 1.2, [0, 1.6, -.02]], [T.b3 - .4, [0, 1.6, -.02], 'h'],
  [T.b3 + 1.4, [.05, .98, 0]], [T.b4 - .4, [.06, .92, 0], 'h'],
  [T.b4 + 1.4, [0, 1.61, -.03]], [T.calc - .2, [0, 1.61, -.03], 'h'],
  [T.calc + 1.6, [0, .95, 0]], [T.les - .3, [0, .95, 0], 'h'],
  [DUR - 3, [0, .93, 0]], [DUR, [0, .95, 0]],
]);

// ------------------------------------------------------------------ overlays
const $ = (id) => document.getElementById(id);
const v3 = new THREE.Vector3();
const toScreen = (p) => { v3.copy(p).project(camera); return [(v3.x + 1) / 2 * W, (1 - v3.y) / 2 * H, v3.z]; };
const BABS = [
  { a: T.b1, b: T.b2 - .15, n: 'BAB 01/04', t: 'Fokus melemah', sym: 'REFLEKS · SETARA ALKOHOL', span: '17–19 JAM MELEK', val: [0, .05, (v) => v.toFixed(2).replace('.', ',') + '%'], del: 'kadar alkohol darah',
    src: 'Williamson & Feyer, Occup Environ Med 2000' },
  { a: T.b2, b: T.b3 - .15, n: 'BAB 02/04', t: 'Emosi gampang meledak', sym: 'AMIGDALA · REAKTIVITAS', span: '±35 JAM MELEK', val: [0, 60, (v) => '+' + Math.round(v) + '%'], del: 'vs tidur normal',
    src: 'Yoo et al., Current Biology 2007 (n=26)' },
  { a: T.b3, b: T.b4 - .15, n: 'BAB 03/04', t: 'Gula susah masuk sel', sym: 'KEPEKAAN INSULIN', span: 'TIDUR 4 JAM · 1 MALAM', val: [0, 25, (v) => '−' + Math.round(v) + '%'], del: 'vs tidur normal',
    src: 'Donga et al., J Clin Endocrinol Metab 2010 (n=9)' },
  { a: T.b4, b: T.calc, n: 'BAB 04/04', t: 'Sampah otak menumpuk', sym: 'BETA-AMILOID · OTAK', span: '±31 JAM MELEK', val: [0, 5, (v) => '+' + Math.round(v) + '%'], del: 'hipokampus · talamus',
    src: 'Shokri-Kojori et al., PNAS 2018 (n=20)' },
];
const TAGS = [
  { a: T.b1 + 1.1, b: T.b2 - .2, at: A.pfc, n: 'Korteks prefrontal', v: 'fokus + rem', dx: 170, dy: 330 },
  { a: T.b2 + 1.3, b: T.b3 - .2, at: A.amyL, n: 'Amigdala', v: '>60% lebih reaktif', dx: 120, dy: 330 },
  { a: T.b2 + 2.4, b: T.b3 - .2, at: A.pfc, n: 'Korteks prefrontal', v: 'kontrol melemah', cls: 'paper', dx: -250, dy: 200, ring: 'dash' },
  { a: T.b3 + 1.6, b: T.b4 - .2, at: A.thigh, n: 'Sel otot paha', v: 'kurang peka insulin', dx: 150, dy: 230 },
  { a: T.b3 + 2.6, b: T.b4 - .2, at: A.aorta, n: 'Gula darah', v: 'lebih lama tertahan', cls: 'paper', dx: -240, dy: -120, ring: 'dash' },
  { a: T.b4 + 1.6, b: T.calc - .2, at: A.hipR, n: 'Hipokampus', v: 'β-amiloid +5%', dx: -210, dy: 320 },
  { a: T.b4 + 2.6, b: T.calc - .2, at: A.thal, n: 'Talamus', v: 'β-amiloid naik', dx: 230, dy: 230 },
];
const tagsEl = $('tags');
TAGS.forEach(g => { const d = document.createElement('div'); d.className = 'pc-tag'; d.style.opacity = 0;
  d.innerHTML = `<div class="t"><div class="n">${g.n}</div><div class="v ${g.cls || ''}">${g.v}</div></div>`; tagsEl.appendChild(d); g.el = d; });
// captions: one card per sentence (digits instead of spelled numbers); [line, first sentence index, html]
const CAPS = [
  [0, 0, 'Melek 17 jam saja, di sebagian tes refleksmu setara orang dengan <b>kadar alkohol darah 0,05%</b>.'],
  [0, 1, 'Ini yang terjadi di tubuhmu setelah <b>satu malam kurang tidur</b>.'],
  [1, 0, 'Mulai dari otak bagian depan, <b>pusat fokus dan rem</b>.'],
  [1, 1, 'Makin lama melek, reaksimu <b>makin lambat</b> dan salahmu makin sering.'],
  [2, 0, 'Begadang semalaman, lalu lihat <b>amigdala</b>, pusat emosi.'],
  [2, 1, 'Di satu studi, reaksinya <b>lebih dari 60% lebih kuat</b> dibanding setelah tidur normal.'],
  [3, 0, 'Turun ke darah.'],
  [3, 1, 'Gula butuh <b>insulin</b> untuk masuk ke sel otot, dan kurang tidur bikin sel <b>lebih cuek</b> pada insulin.'],
  [4, 0, 'Balik ke otak. Tidur membantu otak <b>membuang sisa kerjanya</b>.'],
  [4, 2, 'Setelah semalam tidak tidur, protein <b>beta-amiloid</b> di otak naik sekitar <b>5%</b>.'],
  [6, 0, 'Angka ini dari studi kecil (9 orang), jadi anggap <b>gambaran, bukan patokan</b>.'],
  [8, 0, 'Kamu paling sering begadang karena apa? <b>Tulis di komentar.</b>'],
];
const sentStart = (line, k) => { const ws = WORDS.filter(w => w.line === line), tx = L(line).text.split(/\s+/); let n = 0;
  for (let i = 0; i < ws.length; i++) { if (n === k) return ws[i].s; if (/[.?!]$/.test(tx[i])) n++; } return ws[0].s; };
CAPS.forEach((c, i) => { c.s = sentStart(c[0], c[1]) - .1; });
CAPS.forEach((c, i) => { const nx = CAPS[i + 1]; c.e = nx && nx[0] === c[0] ? nx.s : Math.min(L(c[0]).end + .5, nx ? nx.s : DUR); });
CAPS[CAPS.length - 1].e = DUR;
// sparkline: the ticker's line draws itself across the four chapters
const SER = Array.from({ length: 64 }, (_, i) => { const u = i / 63; return Math.pow(u, 1.35) + .05 * Math.sin(i * 1.7) * u; });
function spark(upto) {
  const w = 592, h = 58, mn = Math.min(...SER), mx = Math.max(...SER), X = (i) => i / 63 * (w - 12) + 4, Y = (v) => h - 6 - (v - mn) / (mx - mn) * (h - 12);
  const k = Math.max(1, Math.round(upto * 63)), pts = SER.slice(0, k + 1).map((v, i) => `${X(i).toFixed(1)},${Y(v).toFixed(1)}`);
  $('spark').innerHTML = `<line x1="4" x2="${w - 8}" y1="${h - 6}" y2="${h - 6}" stroke="#263040" stroke-width="1.5"/>
    <polygon points="${X(0)},${h - 6} ${pts.join(' ')} ${X(k)},${h - 6}" fill="rgba(185,164,255,.18)"/>
    <polyline points="${pts.join(' ')}" fill="none" stroke="#B9A4FF" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>
    <circle cx="${X(k)}" cy="${Y(SER[k])}" r="7" fill="#B9A4FF" stroke="#0B0F14" stroke-width="3"/>`;
}
const show = (el, a, dy = 18) => { el.style.opacity = a; el.style.transform = a > 0 ? `translateY(${dy * (1 - a)}px)` : ''; };

// ------------------------------------------------------------------ frame
function sprite(s, p, size, col, op) { s.position.copy(p); s.scale.setScalar(size); s.material.color.copy(col); s.material.opacity = op; }
let lastCap = -2, lastBab = -2;
function renderAt(t) {
  camera.position.copy(CAM(t)); camera.lookAt(TGT(t)); camera.updateMatrixWorld();
  const camD = (p) => camera.position.distanceTo(p);
  const beat = Math.exp(-((t % .92) * 8));
  meshes.heart.scale.setScalar(1 + .022 * beat);
  const br = 1 + .02 * Math.sin(t * 2 * Math.PI / 3.6); meshes.lungL.scale.setScalar(br); meshes.lungR.scale.setScalar(br);

  // brain: glow for the brain chapters, see-through when we look inside
  const inB1 = win(t, T.b1 + .6, T.b2, .5), inB2 = win(t, T.b2 + .4, T.b3, .5), inB4 = win(t, T.b4 + .6, T.calc, .5);
  M.brain.opacity = 1 - .62 * Math.max(inB2, inB4);
  M.brain.depthWrite = M.brain.opacity > .99;
  M.brain.emissiveIntensity = .22 * inB1 * (1 - .6 * smooth(T.b1 + 2, T.b2 - .5, t)) + .12 * Math.max(inB2, inB4) + .25 * win(t, T.les, DUR, .6);
  const inB3 = win(t, T.b3 + .6, T.b4, .5);
  M.arteries.emissiveIntensity = .5 * inB3; M.arteries.opacity = .3 + .25 * inB3;
  M.legmuscle.emissiveIntensity = .35 * inB3 * (1 + .3 * Math.sin(t * 5)); M.legmuscle.opacity = .07 + .2 * inB3;
  M.skin.uniforms.uI.value = .7 + .25 * win(t, T.les, DUR, .6);

  // bab 01 sparks slow down and fade as "hours awake" grow
  const fade = 1 - .75 * smooth(T.b1 + 2, T.b2 - .4, t);
  pfcSparks.forEach(s => sprite(s.s, s.p, Math.max(.003, camD(s.p) * .012), LAV, inB1 * fade * Math.max(0, Math.sin(t * s.sp * (.4 + .6 * fade) + s.ph)) ** 3));
  // bab 02 amygdalae
  const ap = .6 + .4 * Math.max(0, Math.sin(t * 7.5)) ** 2;
  [A.amyL, A.amyR].forEach((a, i) => { const p = V(a); sprite(amy[i], p, camD(p) * .05 * ap, LAV, inB2 * .95); sprite(amy[i + 2], p, camD(p) * .13, LAV, inB2 * .25 * ap); });
  // bab 03 glucose
  glu.forEach(g => { const u = t - g.t0; let vis = 0, p;
    if (u > 0) { const k = Math.min(1.3, u / 1.25 * 1.3); p = GLU(k); if (k >= 1.3) p.add(g.off.clone().multiplyScalar(smooth(0, .5, u - 1.25))); vis = Math.min(1, u * 4) * inB3; }
    if (p) sprite(g.s, p, Math.max(.004, camD(p) * .011), PAPER, vis * .9); else g.s.material.opacity = 0; });
  // bab 04 beta-amyloid
  amyl.forEach(q => { const u = t - q.t0; const vis = u > 0 ? Math.min(1, u * 2) * inB4 : 0;
    const p = q.p.clone(); p.y += .002 * Math.sin(t * 2 + q.ph); sprite(q.s, p, Math.max(.003, camD(p) * .011), GREY, vis * .8); });

  // grade: blur the body behind the Hitungan card
  const cb = win(t, T.calc, T.calcEnd, .5);
  canvas.style.filter = cb > 0 ? `blur(${10 * cb}px) brightness(${1 - .55 * cb})` : '';
  renderer.render(scene, camera);

  // opener + lesson scrims
  const op = win(t, .15, T.openEnd, .4), les = win(t, T.les, DUR + 1, .5);
  $('scrim').style.opacity = Math.max(op, les * .85);
  show($('open'), op);
  $('openN').textContent = (.05 * smooth(.3, 1.6, t)).toFixed(2).replace('.', ',') + '%';
  show($('les'), les);

  // ticker + bab
  const bi = BABS.findIndex(b => t >= b.a && t < b.b), tk = win(t, T.b1, T.calc, .4);
  $('tick').style.opacity = tk;
  if (bi !== lastBab && bi >= 0) { const b = BABS[bi]; $('tSym').textContent = b.sym; $('tSpan').textContent = b.span; $('tDel').textContent = b.del; $('babN').textContent = b.n; $('babT').textContent = b.t; $('src').textContent = b.src; lastBab = bi; }
  if (bi >= 0) { const b = BABS[bi], [v0, v1, fmt] = b.val; $('tVal').textContent = fmt(v0 + (v1 - v0) * smooth(b.a + .3, b.a + 1.6, t)); show($('bab'), win(t, b.a, b.b, .35)); }
  else $('bab').style.opacity = 0;
  spark(clamp((t - T.b1) / (T.calc - T.b1), 0, 1));
  if (t < T.b1) $('src').textContent = BABS[0].src;
  else if (t >= T.calc - .1 && t < T.les) $('src').textContent = BABS[2].src;
  else if (t >= T.les) $('src').textContent = '';

  // Hitungan Sehat
  show($('calc'), cb, 40);
  $('r1').style.opacity = smooth(T.r1 - .1, T.r1 + .25, t);
  $('r1v').textContent = Math.round(100 * smooth(T.r1, T.r1 + .7, t)) + '%';
  $('r2').style.opacity = smooth(T.r2 - .1, T.r2 + .25, t);
  $('r2v').textContent = '±' + Math.round(100 - 25 * smooth(T.r2 + .1, T.r2 + 1.0, t)) + '%';
  $('tot').style.opacity = smooth(T.tot, T.tot + .35, t);

  // tags with leader lines to the anatomy
  let svg = '';
  TAGS.forEach(g => {
    const a = win(t, g.a, g.b, .3);
    if (a <= 0) { g.el.style.opacity = 0; return; }
    const [x, y, z] = toScreen(V(g.at)), w = g.el.offsetWidth, h = g.el.offsetHeight;
    const bx = clamp(x + g.dx - w / 2, 50, W - 50 - w), by = clamp(y + g.dy, 560, 1080);
    g.el.style.opacity = z < 1 ? a : 0; g.el.style.transform = `translate(${bx}px,${by + 20 * (1 - a)}px)`;
    const ex = clamp(x, bx + 20, bx + w - 20), ey = by + (by > y ? 0 : h);
    svg += `<g opacity="${a}"><polyline points="${x.toFixed(1)},${y.toFixed(1)} ${ex.toFixed(1)},${ey.toFixed(1)}" fill="none" stroke="${g.cls ? '#F5F2EA' : '#B9A4FF'}" stroke-width="2.5"/>` +
      (g.ring ? `<circle cx="${x}" cy="${y}" r="24" fill="none" stroke="#F5F2EA" stroke-width="3" stroke-dasharray="6 6"/>`
        : `<circle cx="${x}" cy="${y}" r="${18 + 4 * Math.sin(t * 6)}" fill="none" stroke="#B9A4FF" stroke-width="4"/><circle cx="${x}" cy="${y}" r="36" fill="none" stroke="#B9A4FF" stroke-width="2" opacity=".45"/>`) + '</g>';
  });
  $('ov').innerHTML = svg;

  // caption card
  const ci = CAPS.findIndex(c => t >= c.s && t < c.e);
  if (ci !== lastCap) { $('cap').innerHTML = ci >= 0 ? CAPS[ci][2] : ''; lastCap = ci; }
  show($('cap'), ci >= 0 ? win(t, CAPS[ci].s, CAPS[ci].e, .18) : 0, 12);
  $('cap').style.top = (cb > 0 ? 1290 : 1210) + 'px';
}
await document.fonts.ready;
window.renderAt = renderAt; window.DURATION = DUR; window.T = T;
renderAt(+(new URLSearchParams(location.search).get('t') || 0));
window.ready = true;
