// Peta Cuan · Pinjol anak muda (3D). Frame-exact: window.renderAt(t), window.DURATION. Timing follows the user's VO (subs.json).
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

const W = 1080, H = 1920, DURATION = 67.2; window.DURATION = DURATION;
const $ = (id) => document.getElementById(id);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ss = (a, b, x) => { const u = clamp((x - a) / (b - a)); return u * u * (3 - 2 * u); };
const eo = (u) => 1 - Math.pow(1 - clamp(u), 3);
const back = (u) => { u = clamp(u); const c = 1.9; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); };
const lerp = (a, b, u) => a + (b - a) * u;
const L3 = (a, b, u) => new THREE.Vector3(lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u));
const idr = (n) => Math.round(n).toLocaleString('id-ID');
const rnd = (() => { let s = 7; return () => ((s = (s * 16807) % 2147483647) / 2147483647); })();
const LIME = 0xC8FF3D, RED = 0xFF4D5E, PAPER = 0xF5F2EA, INK = 0x0B0F14;

await Promise.all(['700 40px "PC Head"', '600 40px "PC Num"', '500 40px "PC Num"', '700 40px "PC Body"', '600 40px "PC Body"'].map((f) => document.fonts.load(f)));
const SUBS = await (await fetch('subs.json')).json();

// ------------------------------------------------------------------ renderer, light, bloom
const renderer = new THREE.WebGLRenderer({ canvas: $('c'), antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
const scene = new THREE.Scene(); scene.background = new THREE.Color(INK); scene.fog = new THREE.FogExp2(INK, .045);
scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), .04).texture; scene.environmentIntensity = .4;
const camera = new THREE.PerspectiveCamera(36, W / H, .05, 60);
scene.add(new THREE.HemisphereLight(0x9fb0c8, 0x0b0f14, .5));
const key = new THREE.DirectionalLight(0xffffff, 1.25); key.position.set(3, 6, 4); scene.add(key);
const rimL = new THREE.PointLight(LIME, 6, 9, 1.6); rimL.position.set(-2.5, 2.2, -1.5); scene.add(rimL);
const rimR = new THREE.PointLight(RED, 5, 9, 1.6); rimR.position.set(2.6, 1.6, -1.2); scene.add(rimR);
const rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 });
const composer = new EffectComposer(renderer, rt);
composer.addPass(new RenderPass(scene, camera));
const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), .5, .4, 1.6); composer.addPass(bloom);
composer.addPass(new OutputPass());

// floor + dust
const floor = new THREE.Mesh(new THREE.PlaneGeometry(40, 40), new THREE.MeshStandardMaterial({ color: 0x0d1319, metalness: .7, roughness: .38 }));
floor.rotation.x = -Math.PI / 2; scene.add(floor);
const grid = new THREE.GridHelper(40, 160, 0x1d2732, 0x151c25); grid.position.y = .001; scene.add(grid);
const DN = 520, dpos = new Float32Array(DN * 3), dseed = [];
for (let i = 0; i < DN; i++) dseed.push([rnd() * 12 - 6, rnd() * 4, rnd() * 10 - 7, rnd() * 6.28]);
const dust = new THREE.Points(new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(dpos, 3)),
  new THREE.PointsMaterial({ color: 0xdfe6d0, size: .018, transparent: true, opacity: .45, depthWrite: false }));
scene.add(dust);

// canvas textures
function tex(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }
const rr = (g, x, y, w, h, r) => { g.beginPath(); g.roundRect(x, y, w, h, r); };
const metal = (c, r = .3, m = .85) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m });
const glow = (c, k = 3) => new THREE.MeshStandardMaterial({ color: c, emissive: c, emissiveIntensity: k, roughness: .4, metalness: .1 });
const gold = metal(0xd8b25a, .26, 1);

// ------------------------------------------------------------------ S0: phone + small bills + coins
const g0 = new THREE.Group(); scene.add(g0);
const phone = new THREE.Group(); g0.add(phone);
phone.add(new THREE.Mesh(new RoundedBoxGeometry(.8, 1.62, .09, 5, .09), metal(0x20262f, .28, .9)));
const screenTex = tex(400, 820, (g, w, h) => {
  g.fillStyle = '#0f141b'; g.fillRect(0, 0, w, h);
  g.fillStyle = '#8B95A3'; g.font = '500 20px "PC Num"'; g.fillText('KERANJANG · 3 BARANG', 30, 70);
  [['Sepatu lari', '420.000'], ['Kemeja', '210.000'], ['Earbuds', '300.000']].forEach(([n, v], i) => {
    const y = 110 + i * 120; rr(g, 24, y, w - 48, 100, 18); g.fillStyle = '#1a212b'; g.fill();
    rr(g, 40, y + 18, 64, 64, 12); g.fillStyle = '#2b3542'; g.fill();
    g.fillStyle = '#F5F2EA'; g.font = '700 26px "PC Body"'; g.fillText(n, 122, y + 46); g.fillStyle = '#8B95A3'; g.font = '500 22px "PC Num"'; g.fillText('Rp' + v, 122, y + 78);
  });
  g.fillStyle = '#8B95A3'; g.font = '500 20px "PC Num"'; g.fillText('TOTAL', 30, 520);
  g.fillStyle = '#F5F2EA'; g.font = '600 52px "PC Num"'; g.fillText('Rp930.000', 30, 580);
  rr(g, 24, 640, w - 48, 92, 20); g.fillStyle = '#C8FF3D'; g.fill();
  g.fillStyle = '#0B0F14'; g.font = '700 34px "PC Head"'; g.textAlign = 'center'; g.fillText('Bayar nanti', w / 2, 698);
  g.fillStyle = '#8B95A3'; g.font = '500 18px "PC Num"'; g.fillText('cicil 3x · tanpa ribet', w / 2, 770);
});
const screen = new THREE.Mesh(new THREE.PlaneGeometry(.72, 1.476), new THREE.MeshBasicMaterial({ map: screenTex, toneMapped: false }));
screen.position.z = .047; phone.add(screen);
const tap = new THREE.Mesh(new THREE.RingGeometry(.03, .045, 40), new THREE.MeshBasicMaterial({ color: PAPER, transparent: true, toneMapped: false }));
tap.position.set(0, -.52, .05); phone.add(tap);
const DEBTS = [['Paylater', 'baju', 89000], ['Pinjol', 'top up', 150000], ['Cicilan', 'HP', 420000], ['Pinjol', 'nombok', 300000], ['Cicilan', 'sepatu', 210000], ['Pinjol', 'tutup lubang', 250000]];
const bills = DEBTS.map(([n, w, v]) => {
  const t = tex(640, 150, (g, cw, ch) => {
    rr(g, 0, 0, cw, ch, 26); g.fillStyle = '#F5F2EA'; g.fill(); g.fillStyle = '#FF4D5E'; g.fillRect(0, 0, 16, ch);
    g.fillStyle = '#0B0F14'; g.font = '700 46px "PC Body"'; g.fillText(n, 44, 70); g.fillStyle = '#6b7380'; g.font = '500 26px "PC Num"'; g.fillText(w.toUpperCase(), 44, 115);
    g.fillStyle = '#D93445'; g.font = '600 50px "PC Num"'; g.textAlign = 'right'; g.fillText('Rp' + idr(v), cw - 34, 92);
  });
  const m = new THREE.Group();
  m.add(new THREE.Mesh(new RoundedBoxGeometry(.96, .225, .025, 3, .02), new THREE.MeshStandardMaterial({ color: 0xe9e5dc, roughness: .6 })));
  const f = new THREE.Mesh(new THREE.PlaneGeometry(.94, .22), new THREE.MeshStandardMaterial({ map: t, roughness: .55 })); f.position.z = .014; m.add(f);
  g0.add(m); return m;
});
const dAt = (i) => 1.0 + i * 1.2;
const NC = 46, coins0 = new THREE.InstancedMesh(new THREE.CylinderGeometry(.075, .075, .016, 40), gold, NC); g0.add(coins0);
const cSeed = [...Array(NC)].map(() => [rnd() * 2.4 - .9, rnd() * 1.4 - .9, 6.0 + rnd() * 2.8, rnd() * 6.28, rnd() * 6.28]);
const M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), P3 = new THREE.Vector3(), S3 = new THREE.Vector3();
function s0(t) {
  pop($('h0a'), 2.3, t); pop($('h0b'), 4.7, t);
  phone.position.set(-.62, 1.02 + .03 * Math.sin(t * 1.6), 0); phone.rotation.set(-.05, .38 + .04 * Math.sin(t * .7), .03);
  const tp = (t - .7) % 1.2; tap.material.opacity = t > .7 && t < 8 ? (1 - clamp(tp / .6)) * .9 : 0; tap.scale.setScalar(1 + clamp(tp / .6) * 1.6);
  let sum = 0;
  bills.forEach((b, i) => {
    const a = dAt(i), u = clamp((t - a) / .75), e = eo(u);
    const from = new THREE.Vector3(-.62, .7, .2), to = new THREE.Vector3(.62 + [0, .05, -.04, .03, -.05, .02][i], .14 + i * .2, .05);
    const p = from.clone().lerp(to, e); p.y += Math.sin(u * Math.PI) * .45; p.z += Math.sin(u * Math.PI) * .5;
    b.position.copy(p); b.rotation.set(0, -.25 + (1 - e) * 1.2, [-.03, .04, -.02, .05, -.04, .03][i] + (1 - e) * .9);
    b.scale.setScalar(t < a ? 0 : .4 + .6 * e); b.visible = t >= a;
    if (t >= a + .6) sum += DEBTS[i][2];
  });
  $('sumV').textContent = 'Rp' + idr(sum);
  coins0.visible = t > 5.9;
  cSeed.forEach(([x, z, t0, r1, r2], i) => {
    const dt = t - t0; let y = 3.2 - 4.9 * dt * dt * .5, spin = dt * 7;
    if (y < .008) { y = .008 + Math.abs(Math.sin(dt * 9)) * .05 * Math.exp(-dt * 3); spin = 0; }
    E.set(r1 + spin, r2, y <= .06 ? Math.PI / 2 * 0 : spin * .6); if (y <= .06) E.set(0, r2, 0);
    M4.compose(P3.set(x + .4, dt < 0 ? -5 : y, z), Q.setFromEuler(E), S3.set(1, 1, 1)); coins0.setMatrixAt(i, M4);
  });
  coins0.instanceMatrix.needsUpdate = true;
  const u = ss(0, 9.2, t);
  camera.position.copy(L3([-.15, 1.9, 9.4], [.2, 1.75, 8.4], u)); camera.lookAt(.1, 1.12, 0);
}

// ------------------------------------------------------------------ S1: 100 coin stacks, 51 light up
const g1 = new THREE.Group(); scene.add(g1);
const STK = [], coinG = new THREE.CylinderGeometry(.085, .085, .03, 36);
for (let i = 0; i < 100; i++) STK.push({ x: (i % 10 - 4.5) * .27, z: (Math.floor(i / 10) - 4.5) * .27, n: 3 + Math.floor(rnd() * 7), r: rnd() });
const order = STK.map((s, i) => i).sort((a, b) => STK[a].r - STK[b].r), lit = new Set(order.slice(0, 51));
const litAt = {}; order.slice(0, 51).forEach((k, j) => (litAt[k] = 10.8 + j * (1.75 / 51)));
const NCo = STK.reduce((a, s) => a + s.n, 0);
const coinsG = new THREE.InstancedMesh(coinG, metal(0x9c8656, .32, .95), NCo), coinsL = new THREE.InstancedMesh(coinG, glow(LIME, .55), NCo);
g1.add(coinsG, coinsL);
function s1(t) {
  let k = 0;
  STK.forEach((s, i) => {
    const on = lit.has(i) && t >= litAt[i], pop = on ? back((t - litAt[i]) / .45) : 0;
    for (let c = 0; c < s.n; c++, k++) {
      const y = .016 + c * .032 + (on ? pop * .06 * c / s.n + Math.max(0, Math.sin(clamp((t - litAt[i]) / .45) * Math.PI)) * .12 : 0);
      M4.compose(P3.set(s.x + (c % 2) * .004, y, s.z), Q.identity(), S3.set(1, 1, 1));
      coinsL.setMatrixAt(k, on ? M4 : M4.clone().scale(S3.set(0, 0, 0))); coinsG.setMatrixAt(k, on ? M4.clone().scale(S3.set(0, 0, 0)) : M4);
    }
  });
  coinsG.instanceMatrix.needsUpdate = coinsL.instanceMatrix.needsUpdate = true;
  const u = ss(9.25, 16.75, t), a = lerp(.55, 1.05, u);
  camera.position.set(Math.sin(a) * 6.0, lerp(5.0, 4.4, u), Math.cos(a) * 6.0); camera.lookAt(0, 1.0, 0);
  $('s1big').style.opacity = ss(10.6, 11.0, t); pop($('s1m'), 14.3, t);
}

// ------------------------------------------------------------------ S2: money pyramid (140 bundles)
const g2 = new THREE.Group(); scene.add(g2);
const noteTex = tex(512, 256, (g, w, h) => {
  g.fillStyle = '#dfe9c9'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(60,90,40,.25)'; g.lineWidth = 2;
  for (let i = 0; i < 26; i++) { g.beginPath(); g.ellipse(w * .7, h / 2, 30 + i * 9, 16 + i * 5, 0, 0, 6.3); g.stroke(); }
  g.fillStyle = '#4f6b3a'; g.font = '600 64px "PC Num"'; g.fillText('100', 30, 90); g.fillStyle = '#C8FF3D'; g.fillRect(w * .42, 0, 46, h);
  g.fillStyle = '#0B0F14'; g.font = '600 20px "PC Num"'; g.save(); g.translate(w * .42 + 31, h - 20); g.rotate(-Math.PI / 2); g.fillText('PETA CUAN', 0, 0); g.restore();
});
const BUN = []; for (let L = 0; L < 7; L++) { const n = 7 - L; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) BUN.push([(i - (n - 1) / 2) * .36, .04 + L * .08, (j - (n - 1) / 2) * .19]); }
const bundles = new THREE.InstancedMesh(new THREE.BoxGeometry(.34, .075, .17), new THREE.MeshStandardMaterial({ map: noteTex, roughness: .7 }), BUN.length); g2.add(bundles);
const bAt = (k) => 17.25 + k * (3.0 / BUN.length);
function s2(t) {
  BUN.forEach(([x, y, z], k) => {
    const u = clamp((t - bAt(k)) / .38), yy = y + (1 - u * u) * 2.2;
    E.set(0, (1 - u) * 1.2 * (k % 2 ? 1 : -1), (1 - u) * .4); M4.compose(P3.set(x, t < bAt(k) ? -5 : yy, z), Q.setFromEuler(E), S3.set(1, 1, 1)); bundles.setMatrixAt(k, M4);
  });
  bundles.instanceMatrix.needsUpdate = true;
  const landed = clamp((t - 17.25 - .38) / 3.0);
  $('s2n').textContent = (106.48 * eo(landed)).toFixed(2).replace('.', ',');
  pop($('s2d'), 20.3, t, 12);
  const u = ss(16.8, 21.95, t);
  camera.position.copy(L3([4.4, 1.3, 5.4], [2.9, 3.5, 5.6], u)); camera.lookAt(0, lerp(.45, .35, u), 0);
}

// ------------------------------------------------------------------ S3: neon line through the 5% laser sheet
const g3 = new THREE.Group(); scene.add(g3);
const Yv = (v) => (v - 4.5) * 1.6, A = new THREE.Vector3(-.62, Yv(4.73), 0), B = new THREE.Vector3(.62, Yv(5.36), 0), CR = (5 - 4.73) / (5.36 - 4.73);
const C = A.clone().lerp(B, CR);
const sheet = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 1.6), new THREE.MeshBasicMaterial({ color: RED, transparent: true, opacity: .14, side: THREE.DoubleSide, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false }));
sheet.rotation.x = -Math.PI / 2; sheet.position.y = Yv(5); g3.add(sheet);
const sheetGrid = new THREE.GridHelper(2.6, 13, RED, RED); sheetGrid.scale.z = 1.6 / 2.6; sheetGrid.position.y = Yv(5);
sheetGrid.material.transparent = true; sheetGrid.material.opacity = .35; sheetGrid.material.toneMapped = false; g3.add(sheetGrid);
const edge = new THREE.Mesh(new THREE.BoxGeometry(2.6, .012, .012), new THREE.MeshBasicMaterial({ color: RED, toneMapped: false })); edge.position.set(0, Yv(5), .8); g3.add(edge);
const tubeM = glow(LIME, 2.2), tubeR = glow(RED, 2.4);
const tube = new THREE.Mesh(new THREE.CylinderGeometry(.016, .016, 1, 16), tubeM), tubeHi = new THREE.Mesh(new THREE.CylinderGeometry(.02, .02, 1, 16), tubeR); g3.add(tube, tubeHi);
const dotA = new THREE.Mesh(new THREE.SphereGeometry(.05, 24, 16), metal(PAPER, .3, .2)), tip = new THREE.Mesh(new THREE.SphereGeometry(.06, 24, 16), glow(LIME, 2.6)); g3.add(dotA, tip);
const drop = (p) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(.006, .006, 1, 8), new THREE.MeshBasicMaterial({ color: 0x46505e })); g3.add(m); return m; };
const dropA = drop(), dropB = drop();
const SPN = 160, spPos = new Float32Array(SPN * 3), spV = [...Array(SPN)].map(() => { const th = rnd() * 6.28, ph = rnd() * 3.14; return [Math.sin(ph) * Math.cos(th), Math.abs(Math.cos(ph)) * 1.2 + .3, Math.sin(ph) * Math.sin(th)].map((v) => v * (1 + rnd() * 1.6)); });
const sparks = new THREE.Points(new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(spPos, 3)), new THREE.PointsMaterial({ color: 0xffb0b8, size: .035, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false }));
g3.add(sparks);
function seg(m, a, b) { const d = b.clone().sub(a), len = Math.max(1e-4, d.length()); m.position.copy(a).addScaledVector(d, .5); m.scale.set(1, len, 1); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); m.visible = len > .002; }
function s3(t) {
  const p = eo((t - 24.3) / 4.1), P = A.clone().lerp(B, p), red = ss(29.9, 30.3, t);
  const show = ss(22.4, 23.0, t); dotA.scale.setScalar(show); dotA.position.copy(A);
  seg(tube, A, P); tube.visible = p > 0;
  seg(tubeHi, C, B); tubeHi.visible = red > 0; tubeHi.scale.x = tubeHi.scale.z = red;
  tip.position.copy(P); tip.visible = p > 0; tip.material.color.setHex(red > .5 ? RED : LIME); tip.material.emissive.setHex(red > .5 ? RED : LIME);
  seg(dropA, new THREE.Vector3(A.x, 0, 0), A); dropA.scale.x = dropA.scale.z = show;
  seg(dropB, new THREE.Vector3(P.x, 0, 0), P); dropB.visible = p > .02;
  const lsh = ss(23.0, 23.6, t), puls = t > 30 ? Math.exp(-(t - 30) * 1.5) : 0;
  sheet.material.opacity = .1 * lsh + .22 * puls; sheetGrid.material.opacity = .35 * lsh; edge.scale.y = edge.scale.z = lsh * (1 + puls * 2); edge.visible = lsh > 0;
  const st = t - 30; sparks.visible = st > 0 && st < 2.2;
  for (let i = 0; i < SPN; i++) { const v = spV[i], k = st * .9; spPos.set([C.x + v[0] * k, C.y + v[1] * k - 2.2 * k * k, C.z + v[2] * k], i * 3); }
  sparks.geometry.attributes.position.needsUpdate = true; sparks.material.opacity = 1 - clamp(st / 2.2);
  $('s3v').textContent = (t < 24.3 ? 4.73 * show : 4.73 + .63 * p).toFixed(2).replace('.', ',') + '%'; $('s3v').style.color = red > .5 ? '#FF4D5E' : '#F5F2EA';
  const u = ss(22.0, 34.55, t);
  camera.position.copy(L3([-.5, 1.85, 6.4], [.45, 2.0, 5.8], u)); camera.lookAt(0, .8, 0);
  camera.updateMatrixWorld(); place($('lA'), A, -60, -74, show); place($('lB'), B, -300, -70, ss(28.2, 28.6, t)); place($('lL'), new THREE.Vector3(-.98, Yv(5), .8), 0, 16, lsh);
  place($('lX'), B, -300, -140, eo((t - 30.0) / .35));
}

// ------------------------------------------------------------------ S4: save card + 3D icons
const g4 = new THREE.Group(); scene.add(g4);
const shieldShape = new THREE.Shape(); shieldShape.moveTo(0, .12); shieldShape.quadraticCurveTo(.06, .1, .11, .1); shieldShape.lineTo(.1, -.02); shieldShape.quadraticCurveTo(.08, -.1, 0, -.14); shieldShape.quadraticCurveTo(-.08, -.1, -.1, -.02); shieldShape.lineTo(-.11, .1); shieldShape.quadraticCurveTo(-.06, .1, 0, .12);
const ext = (sh, d) => new THREE.ExtrudeGeometry(sh, { depth: d, bevelEnabled: true, bevelSize: .008, bevelThickness: .008, bevelSegments: 3 });
const icon1 = new THREE.Group(); icon1.add(new THREE.Mesh(ext(shieldShape, .03), glow(LIME, 1.2)));
const chk = new THREE.Shape(); chk.moveTo(-.05, 0); chk.lineTo(-.015, -.04); chk.lineTo(.055, .04); chk.lineTo(.04, .055); chk.lineTo(-.015, -.012); chk.lineTo(-.035, .015);
const chkM = new THREE.Mesh(ext(chk, .02), metal(INK, .4, .3)); chkM.position.z = .03; icon1.add(chkM);
const icon2 = new THREE.Group();
const pie = (a0, a1, mat) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(.12, .12, .045, 48, 1, false, a0, a1), mat); m.rotation.x = Math.PI / 2; return m; };
const slice = pie(0, Math.PI * 2 * .3, glow(LIME, 1.2)); slice.position.set(.018, .018, .01); icon2.add(slice, pie(Math.PI * 2 * .3, Math.PI * 2 * .7, metal(0x56606e, .35, .6)));
const icon3 = new THREE.Group(); icon3.add(new THREE.Mesh(new RoundedBoxGeometry(.24, .24, .05, 3, .02), metal(0xe9e5dc, .5, .1)));
const calT = tex(256, 256, (g, w, h) => { g.fillStyle = '#F5F2EA'; g.fillRect(0, 0, w, h); g.fillStyle = '#FF4D5E'; g.fillRect(0, 0, w, 70); g.fillStyle = '#F5F2EA'; g.font = '600 36px "PC Num"'; g.textAlign = 'center'; g.fillText('HARI', w / 2, 50); g.fillStyle = '#0B0F14'; g.font = '600 120px "PC Num"'; g.fillText('90', w / 2, 200); });
const calF = new THREE.Mesh(new THREE.PlaneGeometry(.22, .22), new THREE.MeshStandardMaterial({ map: calT, roughness: .6 })); calF.position.z = .026; icon3.add(calF);
const icon4 = new THREE.Group(); const hb = new THREE.Mesh(new THREE.BoxGeometry(.18, .13, .14), metal(0xe9e5dc, .5, .1)); hb.position.y = -.04; icon4.add(hb);
const roof = new THREE.Mesh(new THREE.ConeGeometry(.15, .1, 4), metal(0x56606e, .35, .6)); roof.rotation.y = Math.PI / 4; roof.position.y = .075; icon4.add(roof);
const badge = new THREE.Mesh(new THREE.SphereGeometry(.04, 20, 14), glow(RED, 2)); badge.position.set(.09, .1, .08); icon4.add(badge);
const ICONS = [[icon1, 'k1', 38.3], [icon2, 'k2', 41.75], [icon3, 'k3', 46.3], [icon4, 'ktot', 50.3]]; ICONS.forEach(([m]) => g4.add(m));
const NF = 26, floatC = new THREE.InstancedMesh(new THREE.CylinderGeometry(.075, .075, .016, 36), gold, NF); g4.add(floatC);
const fSeed = [...Array(NF)].map(() => [rnd() * 4 - 2, rnd() * 3.4 - 1.2, -1.5 - rnd() * 3, rnd() * 6.28, .2 + rnd() * .5]);
function s4(t) {
  pop($('tips'), 34.7, t, 40); pop($('k1'), 38.3, t); pop($('k2'), 41.75, t); pop($('k3'), 46.3, t); pop($('ktot'), 50.3, t);
  camera.position.set(0, 0, 5); camera.lookAt(0, 0, 0); camera.updateMatrixWorld();
  const hh = Math.tan(THREE.MathUtils.degToRad(16)) * 5, hw = hh * W / H;
  ICONS.forEach(([m, id, at]) => {
    const r = $(id).getBoundingClientRect(), py = r.top + Math.min(r.height, 120) / 2;
    m.position.set((910 - 540) / 540 * hw, (960 - py) / 960 * hh, 0); const u = back((t - at) / .55);
    m.scale.setScalar(Math.max(0, u) * .95); m.visible = t >= at; m.rotation.set(.15 * Math.sin(t * 1.3 + at), -.5 + (1 - clamp((t - at) / .6)) * 3 + .35 * Math.sin(t * .9 + at), 0);
  });
  fSeed.forEach(([x, y, z, r, s], i) => { E.set(r + t * s, r * 2 + t * s * .7, 0); M4.compose(P3.set(x, y + Math.sin(t * s + r) * .15, z), Q.setFromEuler(E), S3.set(1, 1, 1)); floatC.setMatrixAt(i, M4); });
  floatC.instanceMatrix.needsUpdate = true;
}

// ------------------------------------------------------------------ S6: bag chained to a weight, calendar flips 2026 -> 2030
const g6 = new THREE.Group(); scene.add(g6);
const bagT = tex(256, 280, (g, w, h) => { g.fillStyle = '#F5F2EA'; g.fillRect(0, 0, w, h); g.fillStyle = '#C8FF3D'; g.fillRect(0, 150, w, 70); g.fillStyle = '#0B0F14'; g.font = '700 34px "PC Head"'; g.textAlign = 'center'; g.fillText('BELI HARI INI', w / 2, 197); });
const bag = new THREE.Group(); g6.add(bag);
const bagBody = new THREE.Mesh(new THREE.BoxGeometry(.56, .62, .26), [0, 0, 0, 0, 1, 1].map((k) => new THREE.MeshStandardMaterial(k ? { map: bagT, roughness: .8 } : { color: 0xe6e1d6, roughness: .85 })));
bagBody.position.y = .31; bag.add(bagBody);
[-.12, .12].forEach((x) => { const h = new THREE.Mesh(new THREE.TorusGeometry(.085, .012, 10, 30, Math.PI), metal(0x2a313b, .4, .5)); h.position.set(x, .62, 0); bag.add(h); });
bag.position.set(-.6, 0, .2);
const ball = new THREE.Mesh(new THREE.SphereGeometry(.3, 48, 32), metal(0x2c323a, .22, 1)); ball.position.set(.85, .3, .1); g6.add(ball);
const ballT = tex(256, 128, (g, w, h) => { g.fillStyle = '#FF4D5E'; g.font = '600 64px "PC Num"'; g.textAlign = 'center'; g.fillText('CICILAN', w / 2, 84); });
const ballL = new THREE.Mesh(new THREE.PlaneGeometry(.5, .25), new THREE.MeshBasicMaterial({ map: ballT, transparent: true, toneMapped: false })); ballL.position.set(.85, .3, .42); g6.add(ballL);
const links = []; const LN = 11;
for (let i = 0; i < LN; i++) { const l = new THREE.Mesh(new THREE.TorusGeometry(.045, .012, 10, 24), metal(0x8e97a3, .25, 1)); l.scale.y = 1.5; g6.add(l); links.push(l); }
const YRS = [2026, 2027, 2028, 2029, 2030].map((y, i) => tex(320, 320, (g, w, h) => {
  g.fillStyle = '#F5F2EA'; g.fillRect(0, 0, w, h); g.fillStyle = i ? '#FF4D5E' : '#C8FF3D'; g.fillRect(0, 0, w, 84);
  g.fillStyle = i ? '#F5F2EA' : '#0B0F14'; g.font = '600 40px "PC Num"'; g.textAlign = 'center'; g.fillText(i ? 'CICIL' : 'BELI', w / 2, 58);
  g.fillStyle = '#0B0F14'; g.font = '600 104px "PC Num"'; g.fillText(String(y), w / 2, 230);
}));
const cal = new THREE.Group(); cal.position.set(.05, .85, -1.0); cal.scale.setScalar(.85); g6.add(cal);
cal.add(new THREE.Mesh(new THREE.BoxGeometry(.92, .92, .12), metal(0x1b222b, .4, .6)));
const calFront = new THREE.Mesh(new THREE.PlaneGeometry(.84, .84), new THREE.MeshStandardMaterial({ roughness: .7 })); calFront.position.z = .062; cal.add(calFront);
const pageHinge = new THREE.Group(); pageHinge.position.set(0, .42, .07); cal.add(pageHinge);
const page = new THREE.Mesh(new THREE.PlaneGeometry(.84, .84), new THREE.MeshStandardMaterial({ roughness: .7, side: THREE.DoubleSide, transparent: true })); page.position.y = -.42; pageHinge.add(page);
const flipAt = (i) => 58.95 + i * .6;
function s6(t) {
  pop($('s6h'), 54.4, t);
  const tug = Math.sin(t * 2.2) * .03, drag = eo((t - 55.0) / 1.4);
  bag.position.x = -.6 + tug * drag; bag.rotation.z = -tug * 1.2 * drag;
  const a = new THREE.Vector3(bag.position.x + .26, .18, .2), b = new THREE.Vector3(.58, .26, .1);
  links.forEach((l, i) => { const u = i / (LN - 1); l.position.copy(a.clone().lerp(b, u)); l.position.y -= Math.sin(u * Math.PI) * .12 * (1 - drag * .5); l.rotation.set(0, 0, Math.PI / 2); l.rotateX(i % 2 ? Math.PI / 2 : 0); l.visible = t > 54.8 + i * .05; });
  let k = 0; for (let i = 1; i < 5; i++) if (t >= flipAt(i)) k = i;
  calFront.material.map = YRS[k]; calFront.material.needsUpdate = true;
  const f = k > 0 ? clamp((t - flipAt(k)) / .45) : 1;
  page.material.map = YRS[Math.max(0, k - 1)]; page.material.needsUpdate = true; page.visible = k > 0 && f < 1; pageHinge.rotation.x = -eo(f) * Math.PI * .95; page.material.opacity = 1 - f * .5;
  const u = ss(54.35, 62.5, t);
  camera.position.copy(L3([-1.0, 1.55, 6.8], [.35, 1.35, 6.0], u)); camera.lookAt(.1, .5, -.3);
}

// ------------------------------------------------------------------ S7: paper plane with a light trail
const g7 = new THREE.Group(); scene.add(g7);
const pg = new THREE.BufferGeometry(); const N0 = [0, 0, .5], Lw = [-.36, .02, -.3], Rw = [.36, .02, -.3], Cc = [0, 0, -.3], Kk = [0, -.12, -.3];
pg.setAttribute('position', new THREE.Float32BufferAttribute([...N0, ...Lw, ...Cc, ...N0, ...Cc, ...Rw, ...N0, ...Kk, ...Cc], 3)); pg.computeVertexNormals();
const plane = new THREE.Mesh(pg, new THREE.MeshStandardMaterial({ color: PAPER, roughness: .55, side: THREE.DoubleSide, flatShading: true })); g7.add(plane);
const TN = 44, trail = new THREE.InstancedMesh(new THREE.SphereGeometry(.03, 12, 8), new THREE.MeshBasicMaterial({ color: LIME, toneMapped: false }), TN); g7.add(trail);
const fly = (s) => new THREE.Vector3(lerp(-1.7, 1.6, s), .55 + Math.sin(s * Math.PI) * .55 + s * .5, Math.sin(s * 5) * .25);
function s7(t) {
  pop($('cta'), 62.75, t);
  const s = clamp((t - 62.6) / 4.2) * .92;
  const p = fly(s), q = fly(Math.min(1, s + .01)); plane.position.copy(p); plane.lookAt(q); plane.rotateZ(Math.sin(s * 9) * .35); plane.scale.setScalar(.75);
  for (let i = 0; i < TN; i++) { const ss_ = s - i * .006; M4.compose(fly(Math.max(0, ss_)), Q.identity(), S3.setScalar(ss_ > 0 ? (1 - i / TN) : 0)); trail.setMatrixAt(i, M4); }
  trail.instanceMatrix.needsUpdate = true;
  camera.position.set(0, 1.1, 5.6); camera.lookAt(0, .95, 0);
}

// ------------------------------------------------------------------ DOM helpers, subtitles, timeline
function pop(el, at, t, dy = 24) { const u = eo((t - at) / .4); el.style.opacity = u.toFixed(3); el.style.transform = `translateY(${((1 - u) * dy).toFixed(1)}px)`; }
const PV = new THREE.Vector3();
function place(el, v, dx, dy, o) { PV.copy(v).project(camera); el.style.transform = `translate(${((PV.x + 1) / 2 * W + dx).toFixed(1)}px, ${((1 - PV.y) / 2 * H + dy).toFixed(1)}px)`; el.style.opacity = o.toFixed(3); }
let lastK = null;
function subs(t) {
  const c = SUBS.find((c) => t >= c.s - .05 && t < c.hold) || null, el = $('sub');
  el.style.opacity = c ? 1 : 0; if (!c) return;
  if (lastK !== c.s) { lastK = c.s; el.innerHTML = c.w.map((w) => `<span>${w.w}</span>`).join(''); }
  [...el.children].forEach((sp, i) => { const w = c.w[i], n = c.w[i + 1]; sp.className = t >= w.s - .03 && t < (n ? n.s - .03 : c.hold) ? 'on' : t < w.s - .03 ? 'fut' : ''; });
}
const S = { s0: [0, 9.2, g0, s0], s1: [9.25, 16.75, g1, s1], s2: [16.8, 21.95, g2, s2], s3: [22.0, 34.55, g3, s3], s4: [34.6, 54.3, g4, s4], s6: [54.35, 62.5, g6, s6], s7: [62.55, 99, g7, s7] };
const SRC = [[0, 'Ilustrasi utang kecil, bukan data.'], [9.25, 'Data: OJK, pendanaan macet pinjol menurut usia (diberitakan Disway, Nov 2026). Ilustrasi 100 tumpukan.'],
  [16.8, 'Data: OJK, RDK 5 Nov 2026 · outstanding pinjaman daring Sept 2026 Rp106,48 T, +17,02% yoy.'], [22.0, 'Data: OJK, RDK 5 Nov 2026 · TWP90 Agu 2026 4,73%, Sept 2026 5,36%.'],
  [34.6, 'Batas cicilan 30% penghasilan: SEOJK 19/2025 · SLIK: Sistem Layanan Informasi Keuangan OJK.'], [54.35, '']];
const CUTS = [9.225, 16.775, 21.975, 34.575, 54.325, 62.525];

function renderAt(t) {
  for (const k in S) {
    const [a, b, grp, fn] = S[k], on = t >= a && t < b + (k === 's7' ? 99 : 0);
    grp.visible = on; const el = $(k), inn = ss(a, a + .45, t), out = ss(b - .35, b + .02, t);
    el.style.opacity = (inn * (1 - out)).toFixed(3); el.style.transform = `translateX(${((1 - eo((t - a) / .5)) * 80 - out * 160).toFixed(1)}px)`;
    if (on) fn(t);
  }
  floor.visible = grid.visible = !g4.visible && !g7.visible || g7.visible;
  rimL.intensity = g3.visible ? 2 : 6; rimR.intensity = g3.visible || g6.visible ? 7 : 4;
  for (let i = 0; i < DN; i++) { const [x, y, z, ph] = dseed[i]; dpos.set([x + Math.sin(t * .2 + ph) * .3 + camera.position.x * .0, (y + t * .05 + ph) % 4, z + Math.cos(t * .15 + ph) * .3], i * 3); }
  dust.geometry.attributes.position.needsUpdate = true;
  let f = 0; for (const c of CUTS) f = Math.max(f, 1 - Math.abs(t - c) / .22); $('fade').style.opacity = clamp(f).toFixed(3);
  $('c').style.filter = g4.visible ? 'none' : 'none';
  subs(t);
  let src = ''; for (const [a, s] of SRC) if (t >= a) src = s; $('src').textContent = src;
  composer.render();
}
window.renderAt = renderAt;
renderAt(0); window.ready = true;
