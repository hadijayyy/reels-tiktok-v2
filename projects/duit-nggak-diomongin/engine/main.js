// Duit yang nggak diomongin: one take over a dotted paper mat on an oak desk, 1080x1920. Page contract: READY, render(t), DUR, EV, DBG.
// ?eps=eps1 picks the episode (eps1/film.js + ../eps1/audio/subs.json). ?n=4 sub-frames (anti-aliasing + light motion blur). ?nosub hides subtitles.
import * as THREE from 'three';
import { makeWorld } from './lib/world.js';
import { makePost } from './lib/post.js';
import { makeRig } from './lib/camera.js';
import { seg, eo } from './lib/lib.js';

const Q = new URLSearchParams(location.search), EPS = Q.get('eps') || 'eps1', FPS = 30, SHUTTER = .25;
await Promise.all(['500 20px PM', '600 20px PM', '500 40px IS', '600 40px IS', '700 40px IS'].map(f => document.fonts.load(f)));
const SUBS = await (await fetch(`../${EPS}/audio/subs.json`)).json();
const F = await import(`./${EPS}/film.js`);

const world = makeWorld({ mat: F.MAT, haze: '#e3e1dd' }), { renderer, scene, camera, sun, SUNDIR } = world;
const ev = [], ctx = { world, subj: {}, ev, camera, SUBS, viewY: F.VIEW_Y ?? 160 };
const update = F.build(ctx);
const rig = makeRig(ctx, camera, F.keys(ctx), F.shakes(ctx));
window.DUR = F.dur(ctx);

const post = makePost(renderer, scene, camera, 1080, 1920);
Object.assign(post.grade.uniforms, {}); post.grade.uniforms.amt.value = .14; post.grade.uniforms.warm.value = .05; post.grade.uniforms.lift.value.set(0, 0, 0);
post.grade.uniforms.contrast.value = .1; post.grade.uniforms.sat.value = 1.08;
post.bloom.strength = .1; post.bloom.threshold = 1.1;
post.dof.maxCoc = 0; post.dof.aper = 0;                 // "Standar" quality: no depth of field

function applyAt(t, jx, jy) {
  update(t);
  const { tg, d } = rig.apply(t, jx, jy);
  sun.target.position.copy(tg); sun.position.copy(tg).addScaledVector(SUNDIR, 4);
  const hs = Math.min(4, Math.max(.4, d * 1.25));
  Object.assign(sun.shadow.camera, { left: -hs, right: hs, top: hs, bottom: -hs, near: .1, far: 10 }); sun.shadow.camera.updateProjectionMatrix();
  renderer.toneMappingExposure = (ctx.fx?.expo ?? 1) * (1 + 1.4 * (ctx.fx?.flash ?? 0));
}
const halton = (i, b) => { let f = 1, r = 0; while (i > 0) { f /= b; r += f * (i % b); i = Math.floor(i / b); } return r; };
let TC = 0, SH = SHUTTER;
post.accum.N = +(Q.get('n') || 4);
const q0 = new THREE.Quaternion(), p0 = new THREE.Vector3();
function shutterAt(t) {   // a streak never exceeds ~8 px
  const h = .02; applyAt(t - h, 0, 0); q0.copy(camera.quaternion); p0.copy(camera.position); const d0 = rig.target(t - h).distanceTo(p0);
  applyAt(t + h, 0, 0); const ang = q0.angleTo(camera.quaternion) + camera.position.distanceTo(p0) / Math.max(.05, d0);
  const pxPerSec = ang / (2 * h) * 1920 / (camera.fov * Math.PI / 180);
  return Math.max(.02, Math.min(SHUTTER, 8 * FPS / Math.max(1, pxPerSec)));
}
post.accum.setSub = (i, n) => applyAt(TC + (n > 1 ? ((i + .5) / n - .5) * SH / FPS : 0), n > 1 ? halton(i + 1, 2) - .5 : 0, n > 1 ? halton(i + 1, 3) - .5 : 0);

// subtitles: one cue per spoken phrase, from the word timing
const sub = document.getElementById('sub'), disc = document.getElementById('disc'), clean = Q.has('nosub');
const CUES = SUBS.cues.map((c, i) => ({ ...c, a: c.t0 - .1, b: Math.min(c.t1 + .35, (SUBS.cues[i + 1]?.t0 ?? 1e9) - .12) }));
let cur = -1;
function caps(t) {
  if (clean) { sub.style.display = disc.style.display = 'none'; return; }
  const i = CUES.findIndex(c => t >= c.a && t < c.b);
  if (i !== cur) { cur = i; if (i >= 0) sub.innerHTML = F.subHTML ? F.subHTML(CUES[i].show) : CUES[i].show; }
  if (i >= 0) { const c = CUES[i], a = Math.min(eo(seg(t, c.a, c.a + .12)), 1 - seg(t, c.b - .1, c.b)); sub.style.opacity = a; sub.style.display = 'block'; }
  else sub.style.display = 'none';
  const dw = F.discWindow ? F.discWindow(t) : true; disc.style.display = dw ? 'block' : 'none';
}
window.render = t => { TC = t; SH = shutterAt(t); caps(t); post.composer.render(); };
window.EV = ev;
applyAt(0, 0, 0); renderer.compile(scene, camera);
window.READY = true;
window.CAM = camera;
window.DBG = (t, names = []) => { applyAt(t, 0, 0); const r = { cam: camera.position.toArray().map(v => +v.toFixed(3)), tg: rig.target(t).toArray().map(v => +v.toFixed(3)) }; for (const n of names) r[n] = ctx.subj[n](t).toArray().map(v => +v.toFixed(3)); return r; };
