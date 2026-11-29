// Jakarta Tenggelam: 3D terrain time-machine reel. window.renderAt(t) draws one frame; window.DURATION is the length.
import * as THREE from 'three';

const DUR = 68.0;
const SHIFT = 2.0;                       // VO lines >= 2 start 2 s later (room for the rewind card)
const $ = (id) => document.getElementById(id);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, u) => a + (b - a) * u;
const ss = (a, b, x) => { const u = clamp((x - a) / (b - a)); return u * u * (3 - 2 * u); };
const ease = (u) => u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
const easeOut = (u) => 1 - Math.pow(1 - u, 3);
const easeIn = (u) => u * u * u;
const seg = (t, a, b) => clamp((t - a) / (b - a));
const fade = (t, a, b, f = 0.3) => clamp(Math.min((t - a) / f, (b - t) / f));
function rng(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

// ---------- data ----------
const meta = await (await fetch('../data/meta.json')).json();
const HG0 = new Float32Array(await (await fetch('../data/height.f32')).arrayBuffer());
// DEM noise (roofs, trees) is louder than Jakarta's real relief: blur the lowlands, keep the mountains sharp
const HG = (() => { const w = meta.nw, h = meta.nh; let a = HG0.slice(), b = new Float32Array(a.length);
  for (let pass = 0; pass < 3; pass++) for (const dir of [0, 1]) { for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { let s = 0, n = 0;
    for (let k = -2; k <= 2; k++) { const xx = dir ? x : x + k, yy = dir ? y + k : y; if (xx < 0 || yy < 0 || xx >= w || yy >= h) continue; s += a[yy * w + xx]; n++; } b[y * w + x] = s / n; } [a, b] = [b, a]; }
  const out = new Float32Array(a.length); for (let i = 0; i < a.length; i++) { const u = Math.min(1, Math.max(0, (HG0[i] - 40) / 140)); out[i] = HG0[i] < -2 ? HG0[i] : a[i] * (1 - u) + HG0[i] * u; } return out; })();
const lines = await (await fetch('../audio/lines.json')).json();
const words = await (await fetch('../audio/words.json')).json();
const loadImg = (src) => new Promise((ok, err) => { const i = new Image(); i.onload = () => ok(i); i.onerror = err; i.src = src; });
const satImg = await loadImg('../data/sat.jpg');
const coastImg = await loadImg('../data/coast.png');
const pix = (img, w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.drawImage(img, 0, 0, w, h); return g.getImageData(0, 0, w, h).data; };
const CW = coastImg.width, CH = coastImg.height, COAST = pix(coastImg, CW, CH);
const SPW = 640, SPH = Math.round(640 * meta.sat[1] / meta.sat[0]), SATP = pix(satImg, SPW, SPH);

const W = meta.km_x, H = meta.km_z, NW = meta.nw, NH = meta.nh;
const toXZ = (lat, lon) => [(lon - meta.lon0) / (meta.lon1 - meta.lon0) * W - W / 2, (meta.lat0 - lat) / (meta.lat0 - meta.lat1) * H - H / 2];
const h2y = (h) => h < 0 ? h * 0.02 : Math.min(h, 40) * 0.005 + Math.max(h - 40, 0) * 0.0024;
function bil(arr, w, h, fx, fy, stride = 1, off = 0) {
  fx = clamp(fx, 0, w - 1.001); fy = clamp(fy, 0, h - 1.001);
  const x = Math.floor(fx), y = Math.floor(fy), u = fx - x, v = fy - y, g = (xx, yy) => arr[(yy * w + xx) * stride + off];
  return lerp(lerp(g(x, y), g(x + 1, y), u), lerp(g(x, y + 1), g(x + 1, y + 1), u), v);
}
const gx = (x) => (x + W / 2) / W, gz = (z) => (z + H / 2) / H;           // 0..1 west->east, north->south
const hAt = (x, z) => bil(HG, NW, NH, gx(x) * (NW - 1), gz(z) * (NH - 1));
const yAt = (x, z) => h2y(hAt(x, z));
const coastAt = (x, z) => bil(COAST, CW, CH, gx(x) * (CW - 1), gz(z) * (CH - 1), 4, 0) / 20;   // km inland, 0 = sea
const satAt = (x, z) => [0, 1, 2].map((k) => bil(SATP, SPW, SPH, gx(x) * (SPW - 1), gz(z) * (SPH - 1), 4, k) / 255);
const LL = (lat, lon) => toXZ(lat, lon);
const P = (lat, lon, alt) => { const [x, z] = toXZ(lat, lon); return new THREE.Vector3(x, alt, z); };
const PLUIT = LL(-6.115, 106.795);
function subMask(x, z) {
  const cd = coastAt(x, z); if (cd < 0.02) return 0;
  const lon = meta.lon0 + gx(x) * (meta.lon1 - meta.lon0);
  const lonW = ss(106.70, 106.745, lon) * (1 - ss(106.95, 106.99, lon));
  const d2 = (x - PLUIT[0]) ** 2 + (z - PLUIT[1]) ** 2;
  const m = lonW * Math.exp(-((cd / 4.2) ** 2)) * 0.85 + 0.5 * Math.exp(-d2 / (2.6 ** 2));
  return clamp(m) * ss(0.12, 0.45, cd);
}
const SUBK = 0.22;                                                          // max drop (world units) at uSub = 1

// ---------- renderer / scene ----------
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(1080, 1920);
renderer.outputColorSpace = THREE.SRGBColorSpace;
$('stage').appendChild(renderer.domElement);
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(42, 1080 / 1920, 0.05, 1500);

const U = {                                                                  // shared uniforms
  uSun: { value: new THREE.Vector3(-0.35, 0.62, -0.70).normalize() },
  uFog: { value: new THREE.Color() }, uFogD: { value: 0.017 }, uTop: { value: new THREE.Color() },
  uGrade: { value: new THREE.Vector3(1, 1, 1) }, uBright: { value: 1 },
  uSub: { value: 0 }, uUrban: { value: 0 }, uSwamp: { value: 0 }, uT: { value: 0 },
  uFlood: { value: 0 }, uLevel: { value: 0 },
};
const FOG = `uniform vec3 uFog; uniform float uFogD; vec3 fogIt(vec3 c, vec3 w){ float d = length(w - cameraPosition); float f = 1.0 - exp(-pow(d * uFogD, 2.0)); return mix(c, uFog, clamp(f, 0.0, 1.0)); }`;
const NOISE = `float hsh(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float vn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.0-2.0*f); return mix(mix(hsh(i), hsh(i+vec2(1,0)), f.x), mix(hsh(i+vec2(0,1)), hsh(i+vec2(1,1)), f.x), f.y); }
float fbm(vec2 p){ return vn(p)*0.55 + vn(p*2.1)*0.3 + vn(p*4.3)*0.15; }`;

// sky dome
const sky = new THREE.Mesh(new THREE.SphereGeometry(1200, 32, 16), new THREE.ShaderMaterial({
  side: THREE.BackSide, depthWrite: false, uniforms: { uTop: U.uTop, uHor: U.uFog },
  vertexShader: `varying vec3 vD; void main(){ vD = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
  fragmentShader: `uniform vec3 uTop, uHor; varying vec3 vD; void main(){ float h = vD.y; vec3 c = mix(uHor, uTop, smoothstep(0.0, 0.32, h)); c = mix(c, uHor * 0.92, smoothstep(0.0, -0.08, h)); gl_FragColor = vec4(c, 1.0); }`,
}));
sky.renderOrder = -10; scene.add(sky);

// terrain
const satTex = new THREE.Texture(satImg); satTex.colorSpace = THREE.SRGBColorSpace; satTex.anisotropy = 8; satTex.needsUpdate = true;
const coastTex = new THREE.Texture(coastImg); coastTex.needsUpdate = true;
{
  const n = NW * NH, pos = new Float32Array(n * 3), uv = new Float32Array(n * 2), sub = new Float32Array(n);
  for (let r = 0; r < NH; r++) for (let c = 0; c < NW; c++) {
    const i = r * NW + c, x = c / (NW - 1) * W - W / 2, z = r / (NH - 1) * H - H / 2;
    let y = h2y(HG[i]); const cd = coastAt(x, z); if (cd > 0.05 && y < 0.004) y = 0.004; if (cd < 0.02) y = Math.min(y, -0.04);
    pos[i * 3] = x; pos[i * 3 + 1] = y; pos[i * 3 + 2] = z; uv[i * 2] = c / (NW - 1); uv[i * 2 + 1] = 1 - r / (NH - 1); sub[i] = subMask(x, z);
  }
  const idx = new Uint32Array((NW - 1) * (NH - 1) * 6); let k = 0;
  for (let r = 0; r < NH - 1; r++) for (let c = 0; c < NW - 1; c++) { const a = r * NW + c, b = a + 1, d = a + NW, e = d + 1; idx.set([a, d, b, b, d, e], k); k += 6; }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setAttribute('aSub', new THREE.BufferAttribute(sub, 1));
  g.setIndex(new THREE.BufferAttribute(idx, 1)); g.computeVertexNormals();
  const m = new THREE.ShaderMaterial({
    uniforms: { ...U, tSat: { value: satTex }, tCoast: { value: coastTex } },
    vertexShader: `uniform float uSub; attribute float aSub; varying vec2 vUv; varying vec3 vN, vW; varying float vH, vS;
      void main(){ vec3 p = position; p.y -= uSub * ${SUBK} * aSub; vUv = uv; vN = normal; vH = position.y; vS = aSub;
        vec4 w = modelMatrix * vec4(p, 1.0); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform sampler2D tSat, tCoast; uniform vec3 uSun, uGrade; uniform float uBright, uUrban, uSwamp, uSub; ${FOG} ${NOISE}
      varying vec2 vUv; varying vec3 vN, vW; varying float vH, vS;
      void main(){
        vec3 c = texture2D(tSat, vUv).rgb;
        float lum = dot(c, vec3(.299, .587, .114));
        c = mix(vec3(lum), c, 1.18); c = (c - 0.5) * 1.08 + 0.5;
        float low = 1.0 - smoothstep(0.25, 0.9, vH);
        vec3 veg = vec3(0.07, 0.15, 0.06) + lum * vec3(0.30, 0.44, 0.18) + (fbm(vW.xz * 1.7) - 0.5) * 0.06;
        c = mix(c, veg, uUrban * low);
        float cd = texture2D(tCoast, vUv).r * 12.75;
        float sw = (1.0 - smoothstep(0.8, 4.5, cd)) * low;
        vec3 swamp = vec3(0.06, 0.13, 0.11) + lum * vec3(0.16, 0.26, 0.20) + step(0.62, fbm(vW.xz * 3.0)) * vec3(0.03, 0.08, 0.09);
        c = mix(c, swamp, uSwamp * sw * 0.9);
        c *= 1.0 - 0.35 * uSub * vS;                          // wet, sunken ground reads darker
        float dif = 0.40 + 0.78 * max(dot(normalize(vN), uSun), 0.0);
        c *= dif * uBright * uGrade;
        gl_FragColor = vec4(fogIt(c, vW), 1.0);
      }`,
  });
  const terrain = new THREE.Mesh(g, m); scene.add(terrain);
}
// ground skirt outside the map so wide shots don't show a void
{
  const m = new THREE.ShaderMaterial({ uniforms: U, vertexShader: `varying vec3 vW; void main(){ vec4 w = modelMatrix * vec4(position,1.0); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform vec3 uGrade; uniform float uBright; ${FOG} varying vec3 vW; void main(){ gl_FragColor = vec4(fogIt(vec3(0.20,0.25,0.14) * uGrade * uBright, vW), 1.0); }` });
  for (const [x0, x1, z0, z1] of [[-400, -W / 2, -H / 2 + 6, 400], [W / 2, 400, -H / 2 + 6, 400], [-W / 2, W / 2, H / 2, 400]]) {
    const g = new THREE.PlaneGeometry(x1 - x0, z1 - z0); g.rotateX(-Math.PI / 2); g.translate((x0 + x1) / 2, 0.12, (z0 + z1) / 2); scene.add(new THREE.Mesh(g, m));
  }
}

// water (sea + floods): one plane at y = uLevel, cut away inland where coast distance > uFlood
const water = (() => {
  const g = new THREE.PlaneGeometry(800, 600, 1, 1); g.rotateX(-Math.PI / 2); g.translate(0, 0, -300 + 0);
  const m = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false,
    uniforms: { ...U, tCoast: { value: coastTex }, uMapW: { value: W }, uMapH: { value: H } },
    vertexShader: `uniform float uLevel; varying vec3 vW; void main(){ vec4 w = modelMatrix * vec4(position, 1.0); w.y = uLevel; vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform sampler2D tCoast; uniform float uMapW, uMapH, uFlood, uT; uniform vec3 uTop, uGrade, uSun; uniform float uBright; ${FOG} ${NOISE}
      varying vec3 vW;
      void main(){
        vec2 uv = vec2((vW.x + uMapW * 0.5) / uMapW, 1.0 - (vW.z + uMapH * 0.5) / uMapH);
        bool inside = uv.x > 0.0 && uv.x < 1.0 && uv.y > 0.0 && uv.y < 1.0;
        float cd = 0.0;
        if (inside) {
          cd = texture2D(tCoast, uv).r * 12.75;
          float thr = uFlood > 0.02 ? uFlood + (fbm(vW.xz * 0.9) - 0.5) * 1.6 : 0.03;
          if (cd > thr) discard;
        } else if (vW.z > -uMapH * 0.5 + 6.0) discard;
        vec3 v = normalize(cameraPosition - vW);
        float fres = pow(1.0 - clamp(v.y, 0.0, 1.0), 3.0);
        float rip = fbm(vW.xz * 7.0 + vec2(uT * 0.35, uT * 0.22));
        vec3 deep = vec3(0.07, 0.22, 0.30) + (rip - 0.5) * 0.035;
        vec3 c = mix(deep, uFog * 0.95, fres * 0.6);
        c = mix(c, vec3(0.30, 0.29, 0.24), smoothstep(0.05, 0.8, cd) * 0.55);     // murky flood water
        c += pow(rip, 7.0) * 0.5 * (1.0 - fres) * max(uSun.y, 0.0);
        c *= uGrade * mix(1.0, uBright, 0.6);
        gl_FragColor = vec4(fogIt(c, vW), 0.93);
      }`,
  });
  const w = new THREE.Mesh(g, m); w.renderOrder = 2; scene.add(w); return w;
})();

// local 1621 flood around old Batavia (sits above the terrain there)
const KOTA = LL(-6.1345, 106.8125);
const flood1621 = (() => {
  const g = new THREE.CircleGeometry(2.2, 96); g.rotateX(-Math.PI / 2);
  const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { ...U, uR: { value: 0 }, uC: { value: new THREE.Vector2(KOTA[0], KOTA[1]) } },
    vertexShader: `varying vec3 vW; void main(){ vec4 w = modelMatrix * vec4(position,1.0); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform float uR, uT; uniform vec2 uC; uniform vec3 uGrade; ${FOG} ${NOISE} varying vec3 vW;
      void main(){ float d = length(vW.xz - uC) + (fbm(vW.xz * 2.4) - 0.5) * 0.9; if (d > uR) discard;
        float rip = fbm(vW.xz * 9.0 + uT * 0.4); vec3 c = vec3(0.33, 0.31, 0.24) + (rip - 0.5) * 0.06;
        float a = smoothstep(uR, uR - 0.25, d) * 0.82; gl_FragColor = vec4(fogIt(c * uGrade, vW), a); }` });
  const mesh = new THREE.Mesh(g, m); mesh.position.set(KOTA[0], 0.06, KOTA[1]); mesh.renderOrder = 3; scene.add(mesh); return mesh;
})();

// ---------- blocks (city, Batavia) ----------
function makeBlocks(items, color, emissive = 0) {
  const g = new THREE.BoxGeometry(1, 1, 1); g.translate(0, 0.5, 0);
  const n = items.length, order = new Float32Array(n), sub = new Float32Array(n);
  const m = new THREE.ShaderMaterial({
    uniforms: { ...U, uCity: { value: 0 }, uColor: { value: new THREE.Color(...color) }, uEm: { value: emissive }, uPulse: { value: 0 } },
    vertexShader: `uniform float uCity, uSub, uPulse; attribute float aOrder, aSub; varying vec3 vN, vW; varying float vG, vTop;
      void main(){ float gr = smoothstep(aOrder, aOrder + 1.1, uCity); vG = gr; vec3 p = position; p.y *= max(gr, 0.0001) * (1.0 + uPulse * sin(aOrder * 13.0) * 0.4); p.xz *= mix(0.55, 1.0, gr);
        vec4 w = modelMatrix * instanceMatrix * vec4(p, 1.0); w.y -= uSub * ${SUBK} * aSub; vW = w.xyz; vN = normal; vTop = position.y;
        gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform vec3 uColor, uSun, uGrade; uniform float uBright, uEm; ${FOG} varying vec3 vN, vW; varying float vG, vTop;
      void main(){ if (vG < 0.02) discard; float d = 0.55 + 0.5 * max(dot(vN, uSun), 0.0) + step(0.5, vN.y) * 0.12;
        vec3 c = uColor * mix(d * uBright, 1.0, uEm) * mix(vec3(1.0), uGrade, 1.0 - uEm); c *= mix(0.82, 1.0, vTop);
        gl_FragColor = vec4(fogIt(c, vW), 1.0); }`,
  });
  const mesh = new THREE.InstancedMesh(g, m, n), M = new THREE.Matrix4();
  items.forEach((it, i) => { M.makeScale(it.w, it.h, it.d); M.setPosition(it.x, it.y, it.z); mesh.setMatrixAt(i, M); order[i] = it.order; sub[i] = subMask(it.x, it.z); });
  g.setAttribute('aOrder', new THREE.InstancedBufferAttribute(order, 1)); g.setAttribute('aSub', new THREE.InstancedBufferAttribute(sub, 1));
  mesh.frustumCulled = false; scene.add(mesh); return mesh;
}
const MONAS = LL(-6.1754, 106.8272), CBD = [LL(-6.205, 106.822), LL(-6.226, 106.830), LL(-6.195, 106.823)];
const city = (() => {
  const R = rng(7), out = [], [xa, za] = LL(-6.085, 106.68), [xb, zb] = LL(-6.37, 106.98);
  let tries = 0;
  while (out.length < 11000 && tries++ < 300000) {
    const x = lerp(xa, xb, R()), z = lerp(za, zb, R());
    const cd = coastAt(x, z); if (cd < 0.5 || hAt(x, z) > 70) continue;
    if (Math.hypot(x - MONAS[0], z - MONAS[1]) < 0.6) continue;
    const [r, g, b] = satAt(x, z), mx = Math.max(r, g, b), mn = Math.min(r, g, b), sat = (mx - mn) / (mx + 0.01), lum = (r + g + b) / 3;
    const urban = sat < 0.32 && lum > 0.28;
    if (!urban && R() > 0.12) continue;
    const dc = Math.min(...CBD.map(([cx, cz]) => Math.hypot(x - cx, z - cz)));
    let w = lerp(0.045, 0.10, R()), h = lerp(0.016, 0.042, R());
    if (dc < 2.3 && R() < 0.55) { w = lerp(0.05, 0.09, R()); h = lerp(0.14, 0.45, R()) * (1 - dc / 3.2); }
    else if (R() < 0.04) h = lerp(0.07, 0.16, R());
    out.push({ x, z, y: yAt(x, z) - 0.01, w, d: w * lerp(0.7, 1.3, R()), h, order: Math.hypot(x - KOTA[0], z - KOTA[1]) * 0.85 + R() * 2.2 });
  }
  return makeBlocks(out, [0.93, 0.93, 0.95]);
})();
const batavia = (() => {
  const R = rng(11), out = [];
  while (out.length < 340) {
    const a = R() * Math.PI * 2, r = Math.sqrt(R()) * 1.0, x = KOTA[0] + Math.cos(a) * r * 0.8, z = KOTA[1] + Math.sin(a) * r;
    if (coastAt(x, z) < 0.15) continue;
    const w = lerp(0.022, 0.045, R()); out.push({ x, z, y: yAt(x, z) - 0.003, w, d: w * lerp(0.8, 1.6, R()), h: lerp(0.008, 0.018, R()), order: R() * 4 });
  }
  return makeBlocks(out, [0.70, 0.38, 0.25]);
})();
const wells = (() => {
  const R = rng(23), out = [];
  while (out.length < 220) {
    const [x, z] = [lerp(-4.5, 6, R()) + PLUIT[0], lerp(-1.0, 9, R()) + PLUIT[1]];
    if (coastAt(x, z) < 0.4) continue;
    out.push({ x, z, y: yAt(x, z), w: 0.01, d: 0.01, h: lerp(0.07, 0.15, R()), order: R() * 3 });
  }
  return makeBlocks(out, [0.45, 0.95, 1.0], 1);
})();
const fort = (() => {
  const [cx, cz] = LL(-6.1268, 106.8128), s = 0.24, out = [], y = yAt(cx, cz);
  for (const [x, z, w, d] of [[0, -s / 2, s, 0.018], [0, s / 2, s, 0.018], [-s / 2, 0, 0.018, s], [s / 2, 0, 0.018, s]]) out.push({ x: cx + x, z: cz + z, y, w, d, h: 0.025, order: 0 });
  for (const [x, z] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) out.push({ x: cx + x * s / 2, z: cz + z * s / 2, y, w: 0.045, d: 0.045, h: 0.035, order: 0 });
  return makeBlocks(out, [0.88, 0.86, 0.80]);
})();
const boats = (() => {
  const R = rng(5), out = [];
  while (out.length < 14) { const [x, z] = LL(lerp(-6.098, -6.116, R()), lerp(106.795, 106.83, R())); if (coastAt(x, z) > 0.01) continue; out.push({ x, z, y: -0.006, w: 0.05, d: 0.018, h: 0.016, order: 0 }); out.push({ x: x + 0.004, z, y: 0.01, w: 0.004, d: 0.03, h: 0.045, order: 0 }); }
  return makeBlocks(out, [0.62, 0.44, 0.30]);
})();
// sea wall along the North Jakarta shore (cells 0.25 km apart)
const seawall = (() => {
  const out = [], seen = new Set();
  for (let py = 0; py < CH * 0.25; py++) for (let px = 0; px < CW; px++) {
    const v = COAST[(py * CW + px) * 4] / 20; if (v < 0.10 || v > 0.17) continue;
    const x = px / (CW - 1) * W - W / 2, z = py / (CH - 1) * H - H / 2, lon = meta.lon0 + px / (CW - 1) * (meta.lon1 - meta.lon0);
    if (lon < 106.745 || lon > 106.93) continue;
    const key = Math.round(x / 0.06) + ',' + Math.round(z / 0.06); if (seen.has(key)) continue; seen.add(key);
    out.push({ x, z, y: -0.4, w: 0.065, d: 0.065, h: 0.448, order: 0 });
  }
  const m = makeBlocks(out, [0.58, 0.58, 0.56]); m.material.uniforms.uSub = { value: 0 }; return m;   // the wall itself does not sink
})();
// ghost sea-level sheet: shows where sunken land now lies below the sea
const sheet = (() => {
  const g = new THREE.PlaneGeometry(W, H * 0.3, 1, 1); g.rotateX(-Math.PI / 2); g.translate(0, 0.001, -H / 2 + H * 0.15);
  const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { ...U, tCoast: { value: coastTex }, uA: { value: 0 }, uMapW: { value: W }, uMapH: { value: H } },
    vertexShader: `varying vec3 vW; void main(){ vec4 w = modelMatrix * vec4(position,1.0); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform sampler2D tCoast; uniform float uA, uMapW, uMapH, uT; ${FOG} varying vec3 vW;
      void main(){ vec2 uv = vec2((vW.x + uMapW * 0.5) / uMapW, 1.0 - (vW.z + uMapH * 0.5) / uMapH); float cd = texture2D(tCoast, uv).r * 12.75;
        if (cd < 0.12 || cd > 7.0) discard;
        vec2 gq = abs(fract(vW.xz / 0.3) - 0.5); float line = smoothstep(0.47, 0.5, max(gq.x, gq.y));
        float a = uA * (0.26 + line * 0.5) * (1.0 - smoothstep(4.5, 7.0, cd));
        gl_FragColor = vec4(fogIt(mix(vec3(0.25, 0.75, 1.0), vec3(0.75, 0.95, 1.0), line), vW), a); }` });
  const mesh = new THREE.Mesh(g, m); mesh.renderOrder = 6; scene.add(mesh); return mesh;
})();
// landmarks: Monas, the drowned mosque
function lambert(color, em = 0) { return new THREE.ShaderMaterial({ uniforms: { ...U, uColor: { value: new THREE.Color(...color) }, uEm: { value: em } },
  vertexShader: `varying vec3 vN, vW; void main(){ vec4 w = modelMatrix * vec4(position,1.0); vW = w.xyz; vN = normalize(mat3(modelMatrix) * normal); gl_Position = projectionMatrix * viewMatrix * w; }`,
  fragmentShader: `uniform vec3 uColor, uSun, uGrade; uniform float uBright, uEm; ${FOG} varying vec3 vN, vW; void main(){ float d = 0.58 + 0.55 * max(dot(normalize(vN), uSun), 0.0); vec3 c = uColor * mix(d * uBright, 1.0, uEm) * mix(uGrade, vec3(1.0), uEm); gl_FragColor = vec4(fogIt(c, vW), 1.0); }` }); }
const monas = (() => {
  const grp = new THREE.Group(), white = lambert([0.97, 0.97, 0.98]), gold = lambert([1.0, 0.78, 0.30], 0.5);
  const base = new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.045, 0.34), white); base.position.y = 0.0225;
  const cup = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.13, 0.05, 4), white); cup.rotation.y = Math.PI / 4; cup.position.y = 0.07;
  const ob = new THREE.Mesh(new THREE.CylinderGeometry(0.022, 0.05, 0.6, 4), white); ob.rotation.y = Math.PI / 4; ob.position.y = 0.39;
  const fl = new THREE.Mesh(new THREE.ConeGeometry(0.03, 0.08, 8), gold); fl.position.y = 0.73;
  grp.add(base, cup, ob, fl); grp.scale.setScalar(0.7); grp.position.set(MONAS[0], yAt(...MONAS), MONAS[1]); scene.add(grp); return grp;
})();
const MASJID = (() => {                                       // first open-water point north of the Muara Baru wall
  let [x, z] = LL(-6.1045, 106.8050); for (let i = 0; i < 80 && coastAt(x, z) > 0.0; i++) z -= 0.03; return [x, z - 0.09];
})();
const masjid = (() => {
  const grp = new THREE.Group(), cream = lambert([0.93, 0.91, 0.84]), dome = lambert([0.82, 0.86, 0.80]);
  const b = new THREE.Mesh(new THREE.BoxGeometry(0.13, 0.10, 0.13), cream); b.position.y = 0.0;
  const d = new THREE.Mesh(new THREE.SphereGeometry(0.052, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), dome); d.position.y = 0.05;
  const mi = new THREE.Mesh(new THREE.CylinderGeometry(0.01, 0.012, 0.17, 8), cream); mi.position.set(0.075, 0.035, 0.05);
  const mc = new THREE.Mesh(new THREE.ConeGeometry(0.016, 0.035, 8), dome); mc.position.set(0.075, 0.137, 0.05);
  grp.add(b, d, mi, mc); grp.position.set(MASJID[0], -0.02, MASJID[1]); scene.add(grp); return grp;
})();

// ---------- rivers / canals ----------
function river(llPts, radius, color, k = 0.18) {
  const pts = llPts.map(([la, lo]) => { const [x, z] = LL(la, lo); return new THREE.Vector3(x, 0, z); });
  const c0 = new THREE.CatmullRomCurve3(pts, false, 'centripetal'), len = c0.getLength(), N = Math.max(8, Math.round(len / k));
  const dense = c0.getSpacedPoints(N).map((p) => { let y = -1; for (const [dx, dz] of [[0, 0], [0.12, 0], [-0.12, 0], [0, 0.12], [0, -0.12]]) y = Math.max(y, yAt(p.x + dx, p.z + dz)); p.y = Math.max(y, 0.0) + 0.008; return p; });
  const g = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(dense), N * 3, radius, 6, false);
  const pos = g.attributes.position, sub = new Float32Array(pos.count); for (let i = 0; i < pos.count; i++) sub[i] = subMask(pos.getX(i), pos.getZ(i)); g.setAttribute('aSub', new THREE.BufferAttribute(sub, 1));
  const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false,
    uniforms: { ...U, uRev: { value: 1 }, uGlow: { value: 1 }, uColor: { value: new THREE.Color(...color) } },
    vertexShader: `uniform float uSub; attribute float aSub; varying vec2 vUv; varying vec3 vW; void main(){ vUv = uv; vec4 w = modelMatrix * vec4(position,1.0); w.y -= uSub * ${SUBK} * aSub; vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform float uRev, uGlow; uniform vec3 uColor; ${FOG} varying vec2 vUv; varying vec3 vW; void main(){ if (vUv.x > uRev) discard; float head = smoothstep(uRev - 0.03, uRev, vUv.x) * step(uRev, 0.999);
      vec3 c = mix(uColor * uGlow, vec3(1.0), head * 0.8); vec3 f = fogIt(c, vW); gl_FragColor = vec4(mix(c, f, 0.55), clamp(uGlow, 0.0, 1.0) * 0.95); }` });
  const mesh = new THREE.Mesh(g, m); mesh.renderOrder = 4; scene.add(mesh); return mesh;
}
const BLUE = [0.38, 0.78, 1.0], TEAL = [0.30, 0.95, 0.88];
const R_UP = river([[-6.37, 106.833], [-6.33, 106.840], [-6.30, 106.852], [-6.275, 106.858], [-6.25, 106.862], [-6.228, 106.858], [-6.2097, 106.850]], 0.024, BLUE);
const R_DN = river([[-6.2097, 106.850], [-6.195, 106.845], [-6.182, 106.840], [-6.168, 106.834], [-6.155, 106.828], [-6.145, 106.820], [-6.136, 106.8135], [-6.126, 106.811], [-6.113, 106.810]], 0.024, BLUE);
const R_AN = river([[-6.33, 106.70], [-6.25, 106.722], [-6.20, 106.742], [-6.16, 106.756], [-6.13, 106.766], [-6.103, 106.772]], 0.018, BLUE);
const R_SU = river([[-6.32, 106.897], [-6.25, 106.893], [-6.20, 106.886], [-6.16, 106.881], [-6.13, 106.876], [-6.104, 106.871]], 0.018, BLUE);
const R_CA = river([[-6.29, 106.952], [-6.22, 106.946], [-6.17, 106.941], [-6.13, 106.936], [-6.098, 106.930]], 0.018, BLUE);
const BKB = river([[-6.2097, 106.850], [-6.2055, 106.838], [-6.2015, 106.826], [-6.2005, 106.815], [-6.196, 106.806], [-6.186, 106.798], [-6.172, 106.792], [-6.158, 106.789], [-6.142, 106.785], [-6.128, 106.780], [-6.111, 106.775]], 0.034, TEAL);
const CANALS = [
  [[-6.1285, 106.8085], [-6.1415, 106.8085]], [[-6.1265, 106.8115], [-6.1425, 106.8115]], [[-6.1285, 106.8150], [-6.1415, 106.8150]],
  [[-6.1310, 106.8060], [-6.1310, 106.8180]], [[-6.1350, 106.8060], [-6.1350, 106.8180]], [[-6.1390, 106.8060], [-6.1390, 106.8180]],
].map((ps) => river([ps[0], [(ps[0][0] + ps[1][0]) / 2, (ps[0][1] + ps[1][1]) / 2], ps[1]], 0.0065, [0.45, 0.85, 1.0], 0.05));
const RIVERS = [R_UP, R_DN, R_AN, R_SU, R_CA];

// ---------- labels ----------
const LBL = [];
function label(type, text, ll, dy, t0, t1, cls = '', stem = 60) {
  const el = document.createElement('div'); el.className = 'abs ' + (type === 'pill' ? 'pill' : 'call ' + cls);
  el.innerHTML = type === 'pill' ? `<i></i>${text}` : `<div class="box">${text}</div><div class="stem" style="height:${stem}px"></div>`;
  $('labels').appendChild(el);
  const [x, z] = typeof ll === 'function' ? ll() : LL(...ll);
  LBL.push({ el, x, z, dy, t0, t1, sub: subMask(x, z), absY: cls.includes('absy') });
}
const MJ = () => MASJID, MON = [-6.1754, 106.8272];
// S0 cold open (2050)
label('call', 'TANGGUL PANTAI', [-6.1035, 106.787], 0.16, 0.6, 4.7, 'teal', 50);
label('pill', 'Pluit', [-6.123, 106.792], 0.05, 0.9, 4.7); label('pill', 'Muara Baru', [-6.108, 106.810], 0.05, 1.1, 4.7);
label('pill', 'Ancol', [-6.124, 106.842], 0.05, 1.2, 4.7); label('pill', 'Monas', MON, 0.56, 1.4, 4.7);
// S1 prolog
label('call', 'MONAS', MON, 0.56, 5.2, 10.4, '', 70);
label('pill', 'Kota Tua', [-6.1352, 106.8133], 0.06, 5.5, 10.4); label('pill', 'Pluit', [-6.117, 106.790], 0.06, 5.7, 10.4);
label('pill', 'Manggarai', [-6.2097, 106.850], 0.06, 5.9, 10.4); label('pill', 'Ancol', [-6.123, 106.840], 0.06, 6.1, 10.4);
// S3 1527
label('call', 'SUNDA KELAPA → JAYAKARTA · 1527', [-6.1235, 106.8105], 0.05, 14.4, 18.6, '', 90);
label('pill', 'Ciliwung', [-6.148, 106.823], 0.05, 15.4, 18.6); label('pill', 'Teluk Jakarta', [-6.095, 106.83], 0.0, 15.8, 18.6);
// S4 1619-1621
label('call', 'KASTEEL BATAVIA', [-6.1268, 106.8128], 0.07, 21.0, 26.5, '', 70);
label('call', 'BANJIR BESAR · 1621', [-6.138, 106.816], 0.12, 25.1, 26.5, 'orange', 120);
label('pill', 'Kota Tua', [-6.1352, 106.8133], 0.05, 21.6, 26.5);
// S5 1900s
label('call', 'BANJIR KANAL BARAT', [-6.186, 106.798], 0.08, 29.2, 32.4, 'teal', 70);
label('pill', 'Manggarai', [-6.2097, 106.850], 0.06, 27.4, 32.4); label('pill', 'Muara Angke', [-6.111, 106.775], 0.06, 30.4, 32.4);
label('pill', 'Tanah Abang', [-6.186, 106.814], 0.06, 28.3, 32.4);
// S6
label('pill', 'Sudirman', [-6.214, 106.819], 0.75, 33.4, 35.1); label('pill', 'Monas', MON, 0.56, 33.2, 35.1);
label('call', 'AMBLES S.D. 4 M · 40 TAHUN', [-6.121, 106.789], 0.06, 37.3, 39.5, 'orange', 80);
label('pill', 'Pluit', [-6.128, 106.784], 0.04, 35.6, 39.5); label('call', 'MUKA LAUT', [-6.112, 106.787], 0.0, 38.0, 39.5, 'teal absy', 46); label('call', 'MUKA LAUT', [-6.108, 106.793], 0.0, 42.3, 44.9, 'teal absy', 46); label('pill', 'Muara Baru', [-6.113, 106.808], 0.04, 35.9, 39.5);
// S7
label('call', 'TANGGUL PANTAI', [-6.1015, 106.792], 0.16, 40.2, 44.9, 'teal', 60);
label('pill', 'Muara Baru', [-6.112, 106.806], 0.04, 40.5, 44.9);
label('call', 'MASJID WAL ADHUNA · 1996', MJ, 0.2, 45.6, 51.2, '', 80);
// S8 2050
label('call', 'SKENARIO ITB · 90-95% JAKUT', [-6.128, 106.80], 0.06, 53.2, 57.0, 'dash', 90);
label('pill', 'Penjaringan', [-6.125, 106.784], 0.04, 52.4, 57.0); label('pill', 'Kelapa Gading', [-6.158, 106.905], 0.04, 52.8, 57.0);
label('pill', 'Monas', MON, 0.56, 53.0, 57.0);

// ---------- HUD ----------
const NODES = [['1527', 'Jayakarta'], ['1619', 'Batavia'], ['1920an', 'Kanal'], ['1970an', 'Sumur'], ['2026 M', 'Hari ini'], ['2050', 'Skenario']];
const NODEY = [1527, 1619, 1920, 1975, 2026, 2050];
NODES.forEach(([a, b], i) => { const d = document.createElement('div'); d.className = 'node abs' + (i === 0 ? ' first' : i === 5 ? ' last' : ''); d.style.left = (26 + i / 5 * 948) + 'px'; d.innerHTML = `<b>${a}</b>${b}`; $('nodes').appendChild(d); });
const nodeEls = [...document.querySelectorAll('.node')];
function yearToP(y) { for (let i = 0; i < 5; i++) if (y <= NODEY[i + 1]) return (i + clamp((y - NODEY[i]) / (NODEY[i + 1] - NODEY[i]))) / 5; return 1; }

// ---------- timeline ----------
const T = (line) => lines[line].start + (line >= 2 ? SHIFT : 0);
const TE = (line) => T(line) + lines[line].dur;
const CAPS = ['Tahukah kamu, sekitar 40% daratan Jakarta sekarang sudah lebih rendah dari permukaan laut?',
  'Hari ini, lebih dari 10 juta orang tinggal di kota yang tenggelam pelan-pelan. Begini kisahnya.',
  'Tahun 1527, Sunda Kelapa menjadi Jayakarta, pelabuhan kecil di tengah rawa dan muara sungai.',
  'Tahun 1619, VOC membangun Batavia dengan kanal ala Belanda. Dua tahun kemudian, banjir besar pertama tercatat.',
  'Awal 1900-an, Belanda menggali Banjir Kanal Barat dari Manggarai, membelokkan air langsung ke laut.',
  'Lalu kota meledak. Jutaan orang dan gedung menyedot air tanah, dan Jakarta Utara ambles sampai 4 meter dalam 4 dekade.',
  'Hari ini, laut naik sekitar 0,5 cm per tahun, tapi tanah di pesisir turun jauh lebih cepat.',
  'Masjid di Muara Baru ini dulu tempat salat pekerja pelabuhan. Sekarang ditinggalkan, terendam di balik tanggul.',
  'Kalau tidak berubah, peneliti ITB memperkirakan sebagian besar Jakarta Utara bisa terendam pada 2050.',
  'Tokyo pernah ambles 4,5 meter, lalu melambat drastis setelah sedot air tanah dibatasi. Jakarta baru mulai tahun 2023.'];

const PAL = {
  storm: { top: [0.30, 0.34, 0.38], hor: [0.58, 0.62, 0.65], grade: [0.86, 0.92, 0.98], bright: 0.86, fogD: 0.014 },
  sepia: { top: [0.52, 0.45, 0.38], hor: [0.87, 0.78, 0.65], grade: [1.08, 1.0, 0.88], bright: 1.0, fogD: 0.013 },
  dawn: { top: [0.40, 0.50, 0.60], hor: [0.80, 0.84, 0.86], grade: [0.95, 1.0, 1.02], bright: 0.98, fogD: 0.018 },
  cream: { top: [0.60, 0.58, 0.53], hor: [0.90, 0.87, 0.80], grade: [1.04, 1.0, 0.92], bright: 1.0, fogD: 0.018 },
  yellow: { top: [0.58, 0.53, 0.40], hor: [0.90, 0.83, 0.62], grade: [1.08, 1.0, 0.80], bright: 1.0, fogD: 0.018 },
  haze: { top: [0.44, 0.33, 0.27], hor: [0.80, 0.61, 0.45], grade: [1.10, 0.95, 0.80], bright: 0.95, fogD: 0.021 },
};
function mixPal(a, b, u) { const A = PAL[a], B = PAL[b], m = (x, y) => x.map((v, i) => lerp(v, y[i], u)); return { top: m(A.top, B.top), hor: m(A.hor, B.hor), grade: m(A.grade, B.grade), bright: lerp(A.bright, B.bright, u), fogD: lerp(A.fogD, B.fogD, u) }; }

const CAM0 = { pos: P(-6.018, 106.786, 2.9), look: P(-6.150, 106.810, 0) };
const CAM0b = { pos: P(-6.042, 106.796, 2.35), look: P(-6.156, 106.813, 0) };
const MJV = () => new THREE.Vector3(MASJID[0], 0.03, MASJID[1]);
const S7B0 = { pos: MJV().add(new THREE.Vector3(-1.5, 1.35, -3.3)), look: MJV().add(new THREE.Vector3(0.2, 0, 0.4)) }, S7B1 = { pos: MJV().add(new THREE.Vector3(-0.7, 0.62, -1.8)), look: MJV().add(new THREE.Vector3(0.1, 0.03, 0.25)) };
const S1o = (u) => { const a = lerp(-0.42, 0.40, u), r = 7.2; return { pos: new THREE.Vector3(MONAS[0] + Math.sin(a) * r, 2.7, MONAS[1] - Math.cos(a) * r), look: new THREE.Vector3(MONAS[0], 0.25, MONAS[1]) }; };
const HIGH = { pos: P(-6.03, 106.81, 13), look: P(-6.22, 106.82, 0) };
const S3E = { pos: P(-6.078, 106.800, 1.6), look: P(-6.128, 106.812, 0) };
const S8E = CAM0, S9E = { pos: P(-6.026, 106.799, 2.65), look: P(-6.152, 106.815, 0) };
const lc = (A, B, u) => ({ pos: A.pos.clone().lerp(B.pos, u), look: A.look.clone().lerp(B.look, u) });

const SHOTS = [
  { t0: 0, t1: 4.8, cam: (u) => lc(CAM0, CAM0b, u) },
  { t0: 4.8, t1: 10.6, cam: (u) => S1o(u) },
  { t0: 10.6, t1: 12.7, cam: (u) => lc(S1o(1), HIGH, ease(u)) },
  { t0: 12.7, t1: 18.75, cam: (u) => lc(HIGH, S3E, easeOut(u)) },
  { t0: 18.75, t1: 26.7, cam: (u) => lc({ pos: P(-6.104, 106.790, 1.5), look: P(-6.137, 106.807, 0) }, { pos: P(-6.102, 106.830, 1.4), look: P(-6.138, 106.817, 0) }, u) },
  { t0: 26.7, t1: 32.6, cam: (u) => lc({ pos: P(-6.255, 106.870, 3.2), look: P(-6.205, 106.845, 0) }, { pos: P(-6.238, 106.838, 3.7), look: P(-6.135, 106.786, 0) }, ease(u)) },
  { t0: 32.6, t1: 35.2, cam: (u) => lc({ pos: P(-6.03, 106.84, 8.5), look: P(-6.21, 106.822, 0) }, { pos: P(-6.05, 106.835, 7.0), look: P(-6.215, 106.822, 0) }, u) },
  { t0: 35.2, t1: 39.6, cam: (u) => lc({ pos: P(-6.086, 106.768, 0.62), look: P(-6.132, 106.786, -0.15) }, { pos: P(-6.089, 106.798, 0.55), look: P(-6.134, 106.806, -0.15) }, u) },
  { t0: 39.6, t1: 45.1, cam: (u) => lc({ pos: P(-6.079, 106.834, 0.72), look: P(-6.116, 106.800, -0.1) }, { pos: P(-6.081, 106.812, 0.72), look: P(-6.119, 106.786, -0.1) }, u) },
  { t0: 45.1, t1: 51.4, cam: (u) => lc(S7B0, S7B1, easeOut(u)) },
  { t0: 51.4, t1: 57.2, cam: (u) => lc(S7B1, S8E, ease(u)) },
  { t0: 57.2, t1: 65.1, cam: (u) => lc(S8E, S9E, ease(u)) },
  { t0: 65.1, t1: 68.0, cam: (u) => lc(S9E, CAM0, ease(u)) },
];
const CUTS = [4.8, 18.75, 26.7, 32.6, 35.2, 39.6, 45.1];

function state(t) {
  const s = {};
  // palette
  const pal = t < 4.8 ? mixPal('storm', 'storm', 0) : t < 10.6 ? mixPal('sepia', 'sepia', 0) : t < 12.7 ? mixPal('sepia', 'dawn', ease(seg(t, 10.6, 12.6)))
    : t < 18.75 ? mixPal('dawn', 'dawn', 0) : t < 26.7 ? mixPal('cream', 'cream', 0) : t < 32.6 ? mixPal('yellow', 'yellow', 0) : t < 39.6 ? mixPal('haze', 'haze', 0)
    : t < 51.4 ? mixPal('sepia', 'sepia', 0) : t < 57.2 ? mixPal('sepia', 'storm', ss(51.6, 54.5, t)) : t < 65.1 ? mixPal('storm', 'sepia', 0.45 * ss(58.8, 63.5, t)) : mixPal('sepia', 'storm', lerp(0.55, 1, ss(65.1, 67.8, t)));
  s.pal = pal;
  // city & era layers
  s.city = t < 10.6 ? 40 : t < 12.7 ? lerp(40, -1.5, easeIn(seg(t, 10.6, 12.5))) : t < 26.7 ? -1.5 : t < 32.6 ? lerp(-1.5, 5.0, ss(27.0, 31.8, t)) : t < 35.2 ? lerp(5.0, 40, ss(32.8, 35.1, t)) : 40;
  s.urban = t < 10.6 ? 0 : t < 12.7 ? ss(10.8, 12.5, t) : t < 26.7 ? 1 : t < 32.6 ? lerp(1, 0.55, ss(27, 31, t)) : t < 35.2 ? lerp(0.55, 0, ss(32.6, 35.0, t)) : 0;
  s.swamp = t < 10.6 ? 0 : t < 12.7 ? ss(11.4, 12.6, t) : t < 18.75 ? 1 : t < 26.7 ? 0.7 : t < 32.6 ? 0.3 : 0;
  s.batavia = (t >= 18.75 && t < 32.6) ? lerp(-1.2, 5.5, ss(20.6, 23.0, t)) : -2;
  s.fort = (t >= 18.75 && t < 32.6) ? lerp(-1.2, 1.5, ss(20.8, 22.0, t)) : -2;
  s.canal = (t >= 18.75 && t < 32.6) ? ss(20.8, 22.9, t) : 0;
  s.boats = (t >= 12.7 && t < 26.7) ? 2 : -2;
  s.wells = (t >= 35.2 && t < 39.6) ? lerp(-1.2, 4.5, ss(35.3, 36.6, t)) : -2;
  s.flood1621 = (t >= 18.75 && t < 26.7) ? 2.0 * ss(24.8, 26.2, t) : 0;
  // rivers
  s.rivRev = t < 10.6 ? 1 : t < 12.7 ? 1 - ss(10.7, 12.3, t) : t < 18.75 ? ss(13.0, 16.0, t) : 1;
  s.rivGlow = t < 4.8 ? 0.55 : t < 12.7 ? 0.8 : t < 18.75 ? 1.15 : t < 26.7 ? 1.0 : t < 39.6 ? 0.8 : 0.6;
  s.dnGlow = s.rivGlow * (t >= 26.7 ? lerp(1, 0.35, ss(29.5, 31.5, t)) : 1);
  s.bkbRev = t < 26.7 ? 0 : ss(27.2, 31.2, t);
  s.bkbGlow = t < 26.7 ? 0 : t < 32.6 ? 1.2 : 0.7;
  // subsidence, water
  s.sub = t < 35.2 ? (t < 10.6 ? (t < 4.8 ? 1.25 : 1) : 0) : t < 39.6 ? ss(36.4, 39.3, t) : t < 51.4 ? 1 : lerp(1, 1.25, ss(52, 56, t));
  s.flood = t < 4.8 ? 7.5 : t < 12.7 ? 0 : t < 18.75 ? 0.7 : t < 51.4 ? 0 : t < 57.2 ? 7.5 * ss(52.4, 56.8, t) : t < 65.1 ? lerp(7.5, 0.25, ss(59.2, 63.6, t)) : lerp(0.25, 6.0, ss(65.3, 68.0, t));
  s.level = t < 4.8 ? 0.05 : (t >= 12.7 && t < 18.75) ? 0.045 : t >= 51.4 ? lerp(0.0, 0.05, clamp(s.flood / 7.5)) : 0;
  s.wall = (t < 10.6 || t >= 39.6) ? 1 : 0;
  s.sheet = (t >= 35.2 && t < 39.6) ? ss(37.2, 38.4, t) : (t >= 39.6 && t < 45.1) ? fade(t, 39.6, 45.1, 0.3) * (t < 41.5 ? 0.5 : 1) : 0;
  s.masjid = (t < 4.8 || t >= 39.6);
  s.monas = (t < 10.6 || t >= 32.6);
  s.rain = t < 4.8 ? 1 : t < 51.4 ? 0 : t < 57.2 ? ss(52.5, 55.5, t) : t < 65.1 ? lerp(1, 0.25, ss(59.2, 63.0, t)) : lerp(0.25, 0.85, ss(65.3, 67.8, t));
  // HUD
  const kicks = [[4.8, 'FAKTANYA · 40% DI BAWAH LAUT'], [10.6, 'HARI INI · DKI JAKARTA'], [12.7, 'PUTAR BALIK WAKTU'], [18.75, 'BABAK I · LINIMASA'], [26.7, 'BABAK II · LINIMASA'], [32.6, 'BABAK III · LINIMASA'],
    [39.6, 'BABAK IV · LINIMASA'], [51.4, 'BABAK V · HARI INI'], [57.2, 'BABAK VI · SKENARIO'], [65.1, 'BELAJAR DARI TOKYO'], [99, 'PILIHANNYA SEKARANG']];
  s.kick = kicks.find(([b]) => t < b)[1];
  let y;
  if (t < 4.8) y = 2050; else if (t < 10.6) y = 2026; else if (t < 12.7) y = lerp(2026, 1527, easeIn(seg(t, 10.7, 12.5)));
  else if (t < 18.75) y = lerp(1527, 1600, seg(t, 12.7, 18.7)); else if (t < 26.7) y = lerp(1619, 1621, ss(23.7, 24.4, t));
  else if (t < 32.6) y = lerp(1900, 1930, seg(t, 26.7, 32.6)); else if (t < 39.6) y = lerp(1970, 2020, seg(t, 32.6, 39.5));
  else if (t < 51.4) y = 2026; else if (t < 57.2) y = lerp(2026, 2050, ss(52.4, 56.8, t)); else if (t < 65.1) y = lerp(2050, 2026, ss(59.2, 63.6, t));
  else y = (Math.floor((t - 65.1) / 0.55) % 2) ? 2050 : 2026;
  s.year = y;
  return s;
}

// ---------- UI ----------
function setUI(t, s) {
  // cold open
  const co = fade(t, 0.12, 4.6, 0.35); $('co').style.opacity = co; $('co').style.transform = `translateY(${(1 - ss(0.12, 0.6, t)) * 24}px)`;
  // chapters
  const CH = [[5.1, 10.35, 'PROLOG     2026 MASEHI', 'Jakarta Hari Ini'], [13.2, 18.6, 'BABAK I     1527 MASEHI', 'Pelabuhan di Muara'], [19.0, 26.5, 'BABAK II    1619 – 1621 MASEHI', 'Batavia & Banjir Pertama'],
    [26.9, 32.4, 'BABAK III   AWAL 1900-AN', 'Membelokkan Sungai'], [32.8, 39.4, 'BABAK IV    1970-AN – 2020-AN', 'Kota yang Haus'], [39.8, 51.2, 'BABAK V     2026 MASEHI', 'Lebih Rendah dari Laut'],
    [51.6, 57.0, 'BABAK VI    SKENARIO 2050', 'Jika Tak Berubah']];
  const c = CH.find(([a, b]) => t >= a - 0.4 && t <= b + 0.4);
  if (c) { $('chapKick').textContent = c[2]; $('chapTitle').textContent = c[3]; $('chap').style.opacity = fade(t, c[0], c[1], 0.35); $('chap').style.transform = `translateX(${(1 - ss(c[0], c[0] + 0.5, t)) * -30}px)`; $('chapBadge').style.display = c[0] === 51.6 ? 'inline-block' : 'none'; }
  else $('chap').style.opacity = 0;
  // rewind
  $('rw').style.opacity = fade(t, 10.75, 12.65, 0.3); $('rw').style.transform = `scale(${lerp(1.06, 1.0, ss(10.75, 11.4, t))})`;
  $('chipSea').style.opacity = fade(t, T(6) + 1.0, 44.95, 0.3); $('chipLand').style.opacity = fade(t, T(6) + 2.3, 44.95, 0.3);
  $('tok').style.opacity = fade(t, 57.6, 64.95, 0.35);
  $('big').style.opacity = fade(t, 65.2, 68.6, 0.3); $('big').style.transform = `scale(${lerp(0.94, 1, ss(65.2, 65.8, t))})`;
  // captions
  let cap = -1; for (let i = 0; i < CAPS.length; i++) { const a = T(i) - 0.05, b = Math.min(TE(i) + 0.45, i + 1 < lines.length ? T(i + 1) - 0.05 : 99); if (t >= a && t < b) cap = i; }
  if (cap >= 0) { $('capBox').textContent = CAPS[cap]; $('cap').style.opacity = fade(t, T(cap) - 0.05, Math.min(TE(cap) + 0.45, T(cap + 1) - 0.05), 0.12); } else $('cap').style.opacity = 0;
  // HUD
  $('hudKick').textContent = s.kick;
  $('hudCount').textContent = Math.round(s.year) + (s.year > 2026.5 ? ' ?' : ' M');
  const p = yearToP(s.year); $('knob').style.left = (p * 948) + 'px'; $('trackLit').style.width = (p * 948) + 'px';
  nodeEls.forEach((e, i) => e.classList.toggle('on', Math.abs(p - i / 5) < 0.035));
  // dip between shots
  let dip = 0; for (const c0 of CUTS) dip = Math.max(dip, 1 - Math.abs(t - c0) / 0.16);
  $('dip').style.opacity = clamp(dip) * 0.85; $('dip').style.background = `rgb(${s.pal.hor.map((v) => Math.round(v * 255)).join(',')})`;
}
function setLabels(t) {
  const v = new THREE.Vector3();
  for (const L of LBL) {
    const a = fade(t, L.t0, L.t1, 0.3);
    if (a <= 0) { L.el.style.display = 'none'; continue; }
    v.set(L.x, L.absY ? L.dy : yAt(L.x, L.z) - U.uSub.value * SUBK * L.sub + L.dy, L.z);
    if (L.el.classList.contains('call') && L.dy > 0.1 && L.el.textContent.includes('MASJID')) v.y = 0.2;
    v.project(camera);
    if (v.z > 1 || Math.abs(v.x) > 1.05 || Math.abs(v.y) > 1.05) { L.el.style.display = 'none'; continue; }
    L.el.style.display = 'block'; L.el.style.opacity = a;
    const hw = L.el.offsetWidth / 2; L.el.style.left = clamp((v.x + 1) / 2 * 1080, hw + 24, 1056 - hw) + 'px'; L.el.style.top = ((1 - v.y) / 2 * 1920) + 'px';
  }
}
const rainCtx = $('rain').getContext('2d');
function drawRain(t, k) {
  rainCtx.clearRect(0, 0, 1080, 1920); if (k <= 0.01) return;
  const R = rng(99), n = Math.round(520 * k);
  rainCtx.strokeStyle = 'rgba(220,230,240,0.32)'; rainCtx.lineWidth = 1.6;
  rainCtx.beginPath();
  for (let i = 0; i < n; i++) { const x0 = R() * 1300 - 110, sp = 1700 + R() * 900, ph = R(), len = 26 + R() * 34; const y = ((ph * 2200 + t * sp) % 2200) - 140, x = x0 - y * 0.12;
    rainCtx.moveTo(x, y); rainCtx.lineTo(x - len * 0.12, y + len); }
  rainCtx.stroke();
}

// ---------- frame ----------
function renderAt(t) {
  const s = state(t);
  U.uTop.value.setRGB(...s.pal.top); U.uFog.value.setRGB(...s.pal.hor); U.uGrade.value.set(...s.pal.grade); U.uBright.value = s.pal.bright; U.uFogD.value = s.pal.fogD;
  U.uSub.value = s.sub; U.uUrban.value = s.urban; U.uSwamp.value = s.swamp; U.uT.value = t; U.uFlood.value = s.flood; U.uLevel.value = s.level;
  city.material.uniforms.uCity.value = s.city; batavia.material.uniforms.uCity.value = s.batavia; fort.material.uniforms.uCity.value = s.fort;
  boats.material.uniforms.uCity.value = s.boats; wells.material.uniforms.uCity.value = s.wells; wells.material.uniforms.uPulse.value = Math.sin(t * 6) * 0.5 + 0.5;
  seawall.material.uniforms.uCity.value = s.wall ? 2 : -2; seawall.visible = !!s.wall;
  masjid.visible = s.masjid; monas.visible = s.monas; sheet.material.uniforms.uA.value = s.sheet; sheet.visible = s.sheet > 0.01;
  flood1621.material.uniforms.uR.value = s.flood1621; flood1621.visible = s.flood1621 > 0.01;
  for (const r of RIVERS) { r.material.uniforms.uRev.value = s.rivRev; r.material.uniforms.uGlow.value = s.rivGlow; }
  R_DN.material.uniforms.uGlow.value = s.dnGlow;
  BKB.material.uniforms.uRev.value = s.bkbRev; BKB.material.uniforms.uGlow.value = s.bkbGlow; BKB.visible = s.bkbRev > 0.001;
  for (const c of CANALS) { c.material.uniforms.uRev.value = s.canal; c.visible = s.canal > 0.001; }
  const sh = SHOTS.find((q) => t < q.t1) || SHOTS[SHOTS.length - 1];
  const cam = sh.cam(clamp((t - sh.t0) / (sh.t1 - sh.t0)));
  camera.position.copy(cam.pos); camera.lookAt(cam.look); camera.updateMatrixWorld();
  sky.position.copy(camera.position);
  renderer.render(scene, camera);
  setUI(t, s); setLabels(t); drawRain(t, s.rain);
}
window.renderAt = renderAt; window.DURATION = DUR;
await document.fonts.ready;
renderAt(0.5); renderAt(0);
window.ready = true;
