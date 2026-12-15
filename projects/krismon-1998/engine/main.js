// Krismon 1998 (Peta Cuan): 3D Jakarta + rupiah ticker. window.renderAt(t) draws one frame; window.DURATION is the length.
import * as THREE from 'three';

const DUR = 61.0;
const SHIFT = 1.8;                       // VO lines >= 1 start 1.8 s later (room for the chart sweep)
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
          float thr = uFlood > 0.02 ? max(uFlood + (fbm(vW.xz * 0.9) - 0.5) * 1.6, 0.03) : 0.03;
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
  const n = items.length, order = new Float32Array(n), sub = new Float32Array(n), tall = new Float32Array(n);
  const m = new THREE.ShaderMaterial({
    uniforms: { ...U, uCity: { value: 0 }, uColor: { value: new THREE.Color(...color) }, uEm: { value: emissive }, uPulse: { value: 0 }, uBoom: { value: 1 }, uHot: { value: 0 } },
    vertexShader: `uniform float uCity, uSub, uPulse, uBoom; attribute float aOrder, aSub, aTall; varying vec3 vN, vW; varying float vG, vTop, vTall;
      void main(){ float gr = smoothstep(aOrder, aOrder + 1.1, uCity); vG = gr; vec3 p = position; p.y *= max(gr, 0.0001) * (1.0 + uPulse * sin(aOrder * 13.0) * 0.4); p.xz *= mix(0.55, 1.0, gr); p.y *= mix(1.0, mix(0.45, 1.0, uBoom), aTall); vTall = aTall;
        vec4 w = modelMatrix * instanceMatrix * vec4(p, 1.0); w.y -= uSub * ${SUBK} * aSub; vW = w.xyz; vN = normal; vTop = position.y;
        gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform vec3 uColor, uSun, uGrade; uniform float uBright, uEm, uHot; ${FOG} varying vec3 vN, vW; varying float vG, vTop, vTall;
      void main(){ if (vG < 0.02) discard; float d = 0.55 + 0.5 * max(dot(vN, uSun), 0.0) + step(0.5, vN.y) * 0.12;
        vec3 c = uColor * mix(d * uBright, 1.0, uEm) * mix(vec3(1.0), uGrade, 1.0 - uEm); c *= mix(0.82, 1.0, vTop); c = mix(c, vec3(1.0, 0.30, 0.37) * (0.55 + 0.4 * vTop), uHot * vTall * 0.75);
        gl_FragColor = vec4(fogIt(c, vW), 1.0); }`,
  });
  const mesh = new THREE.InstancedMesh(g, m, n), M = new THREE.Matrix4();
  items.forEach((it, i) => { M.makeScale(it.w, it.h, it.d); M.setPosition(it.x, it.y, it.z); mesh.setMatrixAt(i, M); order[i] = it.order; sub[i] = subMask(it.x, it.z); tall[i] = it.tall || 0; });
  g.setAttribute('aOrder', new THREE.InstancedBufferAttribute(order, 1)); g.setAttribute('aSub', new THREE.InstancedBufferAttribute(sub, 1)); g.setAttribute('aTall', new THREE.InstancedBufferAttribute(tall, 1));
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
    let w = lerp(0.045, 0.10, R()), h = lerp(0.016, 0.042, R()), tall = 0;
    if (dc < 2.3 && R() < 0.55) { w = lerp(0.05, 0.09, R()); h = lerp(0.14, 0.45, R()) * (1 - dc / 3.2); tall = 1; }
    else if (R() < 0.04) h = lerp(0.07, 0.16, R());
    out.push({ x, z, y: yAt(x, z) - 0.01, w, d: w * lerp(0.7, 1.3, R()), h, tall, order: Math.hypot(x - KOTA[0], z - KOTA[1]) * 0.85 + R() * 2.2 });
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


// ---------- Krismon-only objects ----------
for (const o of [batavia, fort, boats, wells, seawall, masjid, flood1621, sheet, ...CANALS]) o.visible = false;
const CBDC = LL(-6.212, 106.822), BI = LL(-6.1826, 106.8226);
const contagion = (() => {                       // panic arriving from the north-west (Bangkok direction)
  const [cx, cz] = LL(-6.11, 106.80);
  const curve = new THREE.CatmullRomCurve3([new THREE.Vector3(-260, 0.8, -480), new THREE.Vector3(-110, 2.2, -190), new THREE.Vector3(-30, 1.6, -70), new THREE.Vector3(cx - 1, 0.6, cz - 6), new THREE.Vector3(cx, 0.3, cz + 2.5)]);
  const g = new THREE.TubeGeometry(curve, 400, 0.22, 8, false);
  const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { ...U, uRev: { value: 0 } },
    vertexShader: `varying vec2 vUv; varying vec3 vW; void main(){ vUv = uv; vec4 w = modelMatrix * vec4(position,1.0); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform float uRev; varying vec2 vUv; varying vec3 vW; void main(){ if (vUv.x > uRev) discard; float head = smoothstep(uRev - 0.04, uRev, vUv.x);
      gl_FragColor = vec4(mix(vec3(1.0, 0.30, 0.37), vec3(1.0, 0.85, 0.85), head), 0.95); }` });
  const mesh = new THREE.Mesh(g, m); mesh.renderOrder = 7; scene.add(mesh); return mesh;
})();

// ---------- labels ----------
const LBL = [];
function label(type, text, value, ll, dy, t0, t1, cls = '', stem = 60) {
  const el = document.createElement('div');
  if (type === 'place') { el.className = 'pc-place'; el.innerHTML = `<i></i>${text}`; }
  else { el.className = 'pc-tag'; el.innerHTML = `<div class="t"><div class="n">${text}</div><div class="v ${cls}">${value}</div></div><div class="stem" style="height:${stem}px"></div>`; }
  $('labels').appendChild(el);
  const [x, z] = Array.isArray(ll[0]) ? ll[0] : (ll.length === 3 ? [ll[0], ll[1]] : LL(...ll));
  LBL.push({ el, x, z, dy, t0, t1, absY: ll.length === 3 });
}
const W_ = (x, z, y) => [x, z, y];                // world-space anchor (absolute y)
label('place', 'Monas', '', [-6.1754, 106.8272], 0.4, 4.0, 10.1); label('place', 'Sudirman', '', [-6.214, 106.819], 0.45, 4.4, 10.1);
label('tag', 'Sudirman–Thamrin', 'gedung baru · dana utang US$', [-6.205, 106.822], 0.45, 13.6, 17.1, '', 70); label('place', 'Monas', '', [-6.1754, 106.8272], 0.4, 13.2, 17.1);
label('tag', 'dari Bangkok', '2 Jul 1997 · baht dilepas', W_(-30, -70, 2.2), 0, 19.6, 22.5, 'turun', 60); label('place', 'Teluk Jakarta', '', [-6.07, 106.83], 0.0, 18.2, 22.5);
label('tag', 'Bank Indonesia', '14 Agu 1997 · rupiah mengambang', [-6.1826, 106.8226], 0.12, 23.3, 29.4, 'turun', 80); label('place', 'Bundaran HI', '', [-6.1951, 106.8231], 0.05, 24.0, 29.4);
label('place', 'Kota', '', [-6.1376, 106.8146], 0.05, 30.2, 35.4); label('place', 'Glodok', '', [-6.1446, 106.8146], 0.05, 30.5, 35.4);
label('tag', 'Sudirman–Kuningan', 'proyek berhenti', [-6.216, 106.825], 0.45, 39.6, 43.7, 'turun', 70);

// ---------- ticker data: RP/US$, months since 1 Jun 1997 (checkpoints with sources in storyboard.md) ----------
const KURS = [[0, 2380], [6.0, 5300], [7.5, 17000], [9.0, 8560], [12.0, 15100], [12.55, 16800]];
const kurs = (m) => { for (let i = 0; i < KURS.length - 1; i++) { const [a, va] = KURS[i], [b, vb] = KURS[i + 1]; if (m <= b) return lerp(va, vb, clamp((m - a) / (b - a))); } return KURS[KURS.length - 1][1]; };
const BULAN = ['JUN', 'JUL', 'AGU', 'SEP', 'OKT', 'NOV', 'DES', 'JAN', 'FEB', 'MAR', 'APR', 'MEI', 'JUN'];
const rp = (v) => Math.round(v).toLocaleString('id-ID');
function sparkSVG(m) {
  const w = 592, h = 58, X = (q) => 4 + q / 12.55 * (w - 12), Y = (v) => h - 6 - v / 17500 * (h - 12), pts = [];
  for (let q = 0; q <= m + 1e-6; q += 0.1) pts.push(`${X(q).toFixed(1)},${Y(kurs(q)).toFixed(1)}`);
  pts.push(`${X(m).toFixed(1)},${Y(kurs(m)).toFixed(1)}`);
  return `<defs><linearGradient id="gk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF4D5E" stop-opacity=".35"/><stop offset="1" stop-color="#FF4D5E" stop-opacity="0"/></linearGradient></defs>
    <line x1="4" x2="${w - 8}" y1="${h - 6}" y2="${h - 6}" stroke="#263040" stroke-width="1.5"/>
    <polygon points="${X(0)},${h - 6} ${pts.join(' ')} ${X(m).toFixed(1)},${h - 6}" fill="url(#gk)"/>
    <polyline points="${pts.join(' ')}" fill="none" stroke="#FF4D5E" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>
    <circle cx="${X(m).toFixed(1)}" cy="${Y(kurs(m)).toFixed(1)}" r="7" fill="#C8FF3D" stroke="#0B0F14" stroke-width="3"/>`;
}
// full-screen sweep line (same series, retracts right -> left)
const SW_PTS = (() => { const o = []; for (let q = 0; q <= 12.55; q += 0.1) o.push(`${(60 + q / 12.55 * 960).toFixed(1)},${(1420 - kurs(q) / 17500 * 640).toFixed(1)}`); return o.join(' '); })();
$('sweepSvg').innerHTML = `<polyline id="swl" points="${SW_PTS}" fill="none" stroke="#C8FF3D" stroke-width="9" stroke-linejoin="round" stroke-linecap="round" pathLength="1000"/>`;

// ---------- timeline ----------
const T = (line) => lines[line].start + (line >= 1 ? SHIFT : 0);
const TE = (line) => T(line) + lines[line].dur;
const CAPS = ['Juni 1997, satu dolar masih <b>Rp2.380</b>. Setahun kemudian, <b>Rp16.800</b>. Ini yang terjadi di Jakarta.',
  'Waktu itu Jakarta sedang membangun besar-besaran, dan banyak proyeknya dibiayai <b>utang dalam dolar</b>.',
  'Juli 1997, Thailand melepas mata uangnya, dan kepanikan menjalar ke seluruh Asia Tenggara.',
  '14 Agustus, Bank Indonesia berhenti menahan rupiah. Rupiah dilepas <b>mengambang bebas</b>, dan terus merosot.',
  '1 November, <b>16 bank</b> ditutup sekaligus. Nasabah panik dan ramai-ramai menarik tabungan.',
  'Januari 1998, rupiah sempat menyentuh <b>Rp17.000</b> per dolar. Utang dolar membengkak, proyek berhenti, pekerja dirumahkan.',
  'Mei 1998, krisis ekonomi berubah jadi krisis politik. Sepanjang tahun itu, ekonomi Indonesia menyusut sekitar <b>13%</b>.',
  'Pelajarannya: utang dalam mata uang yang tidak kamu hasilkan itu <b>risiko besar</b>.'];
const lc = (A, B, u) => ({ pos: A.pos.clone().lerp(B.pos, u), look: A.look.clone().lerp(B.look, u) });
const orbit = (c, r, alt, a) => ({ pos: new THREE.Vector3(c[0] + Math.sin(a) * r, alt, c[1] - Math.cos(a) * r), look: new THREE.Vector3(c[0], 0.15, c[1]) });
const S0A = { pos: P(-6.09, 106.79, 5.2), look: P(-6.205, 106.822, 0) }, S0B = { pos: P(-6.105, 106.805, 4.6), look: P(-6.21, 106.823, 0) };
const S6B = { pos: P(-6.07, 106.845, 8.2), look: P(-6.215, 106.822, 0) }, S7B = { pos: P(-6.06, 106.80, 6.8), look: P(-6.205, 106.822, 0) };
const SHOTS = [
  { t0: 0, t1: 10.4, cam: (u) => lc(S0A, S0B, u) },
  { t0: 10.4, t1: 12.4, cam: (u) => lc(S0B, orbit(CBDC, 4.2, 2.0, 0.95), ease(u)) },
  { t0: 12.4, t1: 17.3, cam: (u) => orbit(CBDC, 4.2, 2.0, lerp(0.95, 0.35, u)) },
  { t0: 17.3, t1: 22.6, cam: (u) => lc({ pos: P(-6.27, 106.90, 13), look: P(-6.02, 106.74, 0) }, { pos: P(-6.25, 106.88, 11.5), look: P(-6.03, 106.75, 0) }, u) },
  { t0: 22.6, t1: 29.55, cam: (u) => orbit(BI, 2.7, 1.45, lerp(-0.55, 0.15, u)) },
  { t0: 29.55, t1: 35.55, cam: (u) => lc({ pos: P(-6.10, 106.835, 2.2), look: P(-6.142, 106.814, 0) }, { pos: P(-6.10, 106.800, 2.0), look: P(-6.142, 106.815, 0) }, u) },
  { t0: 35.55, t1: 43.8, cam: (u) => lc({ pos: P(-6.262, 106.800, 1.6), look: P(-6.212, 106.824, 0.1) }, { pos: P(-6.264, 106.846, 1.5), look: P(-6.214, 106.826, 0.1) }, u) },
  { t0: 43.8, t1: 52.0, cam: (u) => lc({ pos: P(-6.05, 106.865, 9.2), look: P(-6.22, 106.82, 0) }, S6B, u) },
  { t0: 52.0, t1: 61.0, cam: (u) => lc(S6B, S7B, ease(u)) },
];
const CUTS = [17.3, 22.6, 29.55, 35.55, 43.8];
const BABS = [[12.6, 17.15, 'SEBELUM KRISIS', 'Jakarta sedang membangun'], [17.5, 22.45, 'BAB 01/05', 'Baht jatuh, Asia panik'], [22.8, 29.4, 'BAB 02/05', 'Rupiah dilepas'],
  [29.75, 35.4, 'BAB 03/05', 'Bank ditutup'], [35.75, 43.65, 'BAB 04/05', 'Utang dolar meledak'], [44.0, 51.85, 'BAB 05/05', 'Dari krisis ekonomi<br>ke krisis politik'], [52.3, 56.0, 'PELAJARAN', '']];
const STATS = [[30.4, 35.4, 'LIKUIDASI · 1 NOV 1997', '16', 'bank ditutup sekaligus'], [45.6, 51.85, 'EKONOMI INDONESIA · 1998', '−13%', 'kira-kira, terburuk dalam sejarah']];

function state(t) {
  const s = {};
  // months since 1 Jun 1997 shown by the ticker
  s.m = t < 12.4 ? 0 : t < 17.3 ? lerp(0, 0.9, seg(t, 12.4, 17.3)) : t < 22.6 ? lerp(0.95, 1.5, seg(t, 17.3, 22.6)) : t < 29.55 ? lerp(2.45, 4.3, ss(23.0, 29.4, t))
    : t < 35.55 ? lerp(5.0, 6.0, ss(29.8, 35.4, t)) : t < 43.8 ? lerp(6.0, 7.5, ss(36.0, T(5) + 3.4, t)) : t < 52 ? lerp(8.0, 12.55, ss(44.2, 50.8, t)) : 12.55;
  s.g = ss(10.6, 12.2, t) * (1 - ss(52.0, 53.8, t)) * (t >= 35.55 && t < 52 ? 0.72 : 1);       // 1 = archival mono
  s.bright = t >= 43.8 && t < 52 ? 0.8 : t >= 35.55 && t < 43.8 ? 0.9 : 0.94;
  s.boom = t < 10.4 ? 1 : t < 12.4 ? lerp(1, 0.5, ss(10.6, 12.2, t)) : t < 17.3 ? lerp(0.5, 1, ss(12.8, 16.6, t)) : 1;
  s.hot = t < 35.55 ? 0 : t < 52 ? ss(T(5) + 4.6, T(5) + 6.2, t) : 1 - ss(52, 53.8, t);
  s.contagion = t >= 17.3 && t < 22.6 ? ss(17.7, 20.8, t) : 0;
  return s;
}

// ---------- UI ----------
function setUI(t, s) {
  // opener
  $('open').style.opacity = fade(t, 0.05, 10.25, 0.35); $('scrim').style.opacity = Math.max(fade(t, -1, 10.3, 0.5), 0.75 * fade(t, 10.3, 12.4, 0.3), 0.6 * fade(t, 56.0, 62, 0.4));
  const roll = ss(0.6, 2.2, t); $('openTo').textContent = 'Rp' + rp(lerp(2380, 16800, roll));
  $('openFrom').style.opacity = ss(0.15, 0.45, t); $('openHead').style.opacity = ss(2.3, 2.7, t); $('openHead').style.transform = `translateY(${(1 - ss(2.3, 2.8, t)) * 18}px)`;
  // sweep
  $('sweep').style.opacity = fade(t, 10.35, 12.45, 0.25); $('swl') && ($('swl').style.strokeDasharray = `${1000 * (1 - ss(10.6, 12.2, t))} 1000`);
  // ticker
  const tk = fade(t, 12.25, 62, 0.3); $('ticker').style.opacity = tk;
  if (tk > 0) {
    const v = kurs(s.m), exact = KURS.find(([q]) => Math.abs(q - s.m) < 0.12);
    $('tkVal').innerHTML = (exact ? '' : '±') + rp(exact ? exact[1] : Math.round(v / 50) * 50) + '<small>Rp</small>';
    const ch = Math.round((2380 / v - 1) * 100); $('tkDelta').textContent = ch === 0 ? '0%' : `▼ RUPIAH −${Math.abs(ch)}%`;
    const mi = Math.min(12, Math.floor(s.m)); $('tkSpan').textContent = `${BULAN[mi]} ${mi >= 7 ? 1998 : 1997}`;
    $('tkSpark').innerHTML = sparkSVG(s.m);
  }
  // chapters
  const b = BABS.find(([a, z]) => t >= a - 0.4 && t <= z + 0.4);
  if (b) { $('babChip').textContent = b[2]; $('babTitle').innerHTML = b[3]; $('babTitle').style.display = b[3] ? 'block' : 'none'; $('bab').style.opacity = fade(t, b[0], b[1], 0.3); $('bab').style.transform = `translateX(${(1 - ss(b[0], b[0] + 0.45, t)) * -24}px)`; }
  else $('bab').style.opacity = 0;
  // stat cards
  const st = STATS.find(([a, z]) => t >= a - 0.4 && t <= z + 0.4);
  if (st) { $('statK').textContent = st[2]; $('statN').textContent = st[3]; $('statS').textContent = st[4]; $('stat').style.opacity = fade(t, st[0], st[1], 0.3); $('stat').style.transform = `scale(${lerp(0.94, 1, ss(st[0], st[0] + 0.4, t))})`; }
  else $('stat').style.opacity = 0;
  // captions (line 8 is the big question)
  let cap = -1; for (let i = 0; i < CAPS.length; i++) { const a = T(i) - 0.05, z = Math.min(TE(i) + 0.45, T(i + 1) - 0.05); if (t >= a && t < z) cap = i; }
  if (cap >= 0) { $('cap').innerHTML = CAPS[cap]; $('cap').style.opacity = fade(t, T(cap) - 0.05, Math.min(TE(cap) + 0.45, T(cap + 1) - 0.05), 0.12); } else $('cap').style.opacity = 0;
  $('ask').style.opacity = fade(t, T(8) - 0.1, 62, 0.3); $('ask').style.transform = `translateY(${(1 - ss(T(8) - 0.1, T(8) + 0.4, t)) * 20}px)`;
  // cut dips
  let dip = 0; for (const c0 of CUTS) dip = Math.max(dip, 1 - Math.abs(t - c0) / 0.14); $('dip').style.opacity = clamp(dip) * 0.85;
  // map grade (present: cool + slightly desaturated, past: mono)
  renderer.domElement.style.filter = `saturate(${(0.72 * (1 - s.g)).toFixed(3)}) contrast(${(1.06 + 0.07 * s.g).toFixed(3)}) brightness(${s.bright})`;
}
function setLabels(t) {
  const v = new THREE.Vector3();
  for (const L of LBL) {
    const a = fade(t, L.t0, L.t1, 0.3);
    if (a <= 0) { L.el.style.display = 'none'; continue; }
    v.set(L.x, L.absY ? L.dy : yAt(L.x, L.z) + L.dy, L.z); v.project(camera);
    if (v.z > 1 || Math.abs(v.x) > 1.05 || Math.abs(v.y) > 1.05) { L.el.style.display = 'none'; continue; }
    L.el.style.display = 'block'; L.el.style.opacity = a;
    const hw = L.el.offsetWidth / 2; L.el.style.left = clamp((v.x + 1) / 2 * 1080, hw + 24, 1056 - hw) + 'px'; L.el.style.top = ((1 - v.y) / 2 * 1920) + 'px';
  }
}

// ---------- frame ----------
const PAL_NOW = { top: [0.40, 0.46, 0.53], hor: [0.78, 0.80, 0.82] };
function renderAt(t) {
  const s = state(t);
  U.uTop.value.setRGB(...PAL_NOW.top); U.uFog.value.setRGB(...PAL_NOW.hor); U.uGrade.value.set(1, 1, 1); U.uBright.value = 1; U.uFogD.value = 0.014;
  U.uSub.value = 0; U.uUrban.value = 0; U.uSwamp.value = 0; U.uT.value = t; U.uFlood.value = 0; U.uLevel.value = 0;
  city.material.uniforms.uCity.value = 40; city.material.uniforms.uBoom.value = s.boom; city.material.uniforms.uHot.value = s.hot;
  monas.visible = true;
  for (const r of RIVERS) { r.material.uniforms.uRev.value = 1; r.material.uniforms.uGlow.value = 0.5; }
  BKB.material.uniforms.uRev.value = 1; BKB.material.uniforms.uGlow.value = 0.45; BKB.visible = true;
  contagion.material.uniforms.uRev.value = s.contagion; contagion.visible = s.contagion > 0.001;
  const sh = SHOTS.find((q) => t < q.t1) || SHOTS[SHOTS.length - 1];
  const cam = sh.cam(clamp((t - sh.t0) / (sh.t1 - sh.t0)));
  camera.position.copy(cam.pos); camera.lookAt(cam.look); camera.updateMatrixWorld(); sky.position.copy(camera.position);
  renderer.render(scene, camera);
  setUI(t, s); setLabels(t);
}
window.renderAt = renderAt; window.DURATION = DUR; window.__three = { camera, renderer, scene, P, sky };
await document.fonts.ready;
renderAt(0.5); renderAt(0);
window.ready = true;
