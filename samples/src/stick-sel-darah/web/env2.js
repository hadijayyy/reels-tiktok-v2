// ---------- props for "sel darah merah" ----------
const RED = '#e5342e', RED_D = '#a8161d', RED_L = '#ff7a6b';
const BONE = '#f6eedb', BONE_SH = '#dccfb2';
const O2C = '#5cc2ff';
const ME = { cols: ['#2fa39a', '#2fa39a'], hat: 'none', belt: false };

function cellFace(ctx, x, y, R, f = {}, t = 0, k = .5) {
  ctx.save(); ctx.translate(x, y); const s = R * k / .19; ctx.scale(s, s); drawFace(ctx, 0, 0, .19, f, { t }); ctx.restore();
}
function glowDot(ctx, x, y, r, col, a = 1) {
  if (a <= 0) return; ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = a;
  const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, col); g.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = g; ctx.fillRect(x - r, y - r, r * 2, r * 2); ctx.restore();
}
// red blood cell, front view (biconcave disc)
function drawRBC(ctx, x, y, R, o = {}) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(o.rot || 0); ctx.scale(o.sx || 1, o.sy || 1);
  if (o.alpha != null) ctx.globalAlpha = o.alpha;
  const col = o.old ? mix(RED, '#b9a19c', o.old) : (o.col || RED);
  if (o.shadow !== false) { ellipse(ctx, 0, R * 1.08, R * .8, R * .14); ctx.fillStyle = 'rgba(60,10,30,.18)'; ctx.fill(); }
  circle(ctx, 0, 0, R); fillStroke(ctx, col, Math.max(3, R * .06));
  ctx.save(); circle(ctx, 0, 0, R); ctx.clip();
  // dimple
  const g = ctx.createRadialGradient(-R * .08, -R * .05, R * .05, 0, 0, R * .62);
  g.addColorStop(0, 'rgba(120,0,20,.30)'); g.addColorStop(.75, 'rgba(120,0,20,.10)'); g.addColorStop(1, 'rgba(120,0,20,0)');
  ctx.fillStyle = g; ctx.fillRect(-R, -R, R * 2, R * 2);
  ctx.beginPath(); ctx.arc(0, 0, R * 1.02, 0, TAU); ctx.arc(R * .12, R * .12, R * .98, 0, TAU, true); ctx.fillStyle = 'rgba(90,0,20,.22)'; ctx.fill();
  ellipse(ctx, -R * .45, -R * .52, R * .28, R * .12, -.6); ctx.fillStyle = 'rgba(255,255,255,.45)'; ctx.fill();
  if (o.old) { ctx.globalAlpha = o.old; ctx.lineWidth = R * .02; ctx.strokeStyle = 'rgba(80,30,30,.45)'; for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.arc(R * (.35 - i * .02), R * (.4 + i * .1), R * .2, 3.6, 5.3); ctx.stroke(); } }
  ctx.restore();
  if (o.face) cellFace(ctx, 0, R * .02, R, o.face, o.t || 0, o.faceK || .5);
  if (o.cap) gradCap(ctx, 0, -R * .78, R * .75, o.t || 0);
  ctx.restore();
}
function gradCap(ctx, x, y, s, t) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(-.12);
  rrect(ctx, -s * .38, -s * .12, s * .76, s * .22, s * .04); fillStroke(ctx, '#26222c', s * .04);
  path(ctx, [[-s * .75, -s * .14], [0, -s * .42], [s * .75, -s * .14], [0, s * .1]]); fillStroke(ctx, '#2d2934', s * .04);
  const sw = Math.sin(t * 5) * .15;
  line(ctx, 0, -s * .14, s * .52, -s * .02, s * .025, '#f2c230');
  line(ctx, s * .52, -s * .02, s * .52 + sw * 40, s * .3, s * .03, '#f2c230');
  circle(ctx, 0, -s * .14, s * .05); fillStroke(ctx, '#f2c230', s * .02);
  ctx.restore();
}
// young cell (erythroblast): bluish, with a nucleus; p = how full of haemoglobin (0..1)
function drawYoung(ctx, x, y, R, o = {}) {
  const p = o.p || 0;
  ctx.save(); ctx.translate(x, y); ctx.scale(o.sx || 1, o.sy || 1);
  ellipse(ctx, 0, R * 1.08, R * .8, R * .14); ctx.fillStyle = 'rgba(60,10,30,.18)'; ctx.fill();
  circle(ctx, 0, 0, R); fillStroke(ctx, mix('#b9a6ea', '#ef5a4c', p), Math.max(3, R * .06));
  ctx.save(); circle(ctx, 0, 0, R); ctx.clip();
  ctx.beginPath(); ctx.arc(0, 0, R * 1.02, 0, TAU); ctx.arc(R * .12, R * .12, R * .98, 0, TAU, true); ctx.fillStyle = 'rgba(40,0,60,.2)'; ctx.fill();
  ellipse(ctx, -R * .45, -R * .52, R * .28, R * .12, -.6); ctx.fillStyle = 'rgba(255,255,255,.45)'; ctx.fill();
  // haemoglobin dots
  const r = rng(17); const n = Math.floor(p * 40);
  for (let i = 0; i < n; i++) { const a = r() * TAU, d = Math.sqrt(r()) * R * .85; circle(ctx, Math.cos(a) * d, Math.sin(a) * d, R * .07); ctx.fillStyle = '#c4161f'; ctx.fill(); }
  ctx.restore();
  if (o.nucleus !== false) drawNucleus(ctx, R * .42, -R * .32, R * .36, o.t || 0);
  if (o.face) cellFace(ctx, -R * .12, R * .12, R, o.face, o.t || 0, .46);
  if (o.cap) gradCap(ctx, -R * .1, -R * .8, R * .75, o.t || 0);
  ctx.restore();
}
function drawNucleus(ctx, x, y, r, t = 0, face) {
  ctx.save(); ctx.translate(x, y);
  ctx.beginPath(); for (let i = 0; i <= 24; i++) { const a = i / 24 * TAU; const rr = r * (1 + .06 * Math.sin(a * 5 + t * 2)); i ? ctx.lineTo(Math.cos(a) * rr, Math.sin(a) * rr) : ctx.moveTo(Math.cos(a) * rr, Math.sin(a) * rr); }
  ctx.closePath(); fillStroke(ctx, '#6a3fa6', Math.max(2.5, r * .1));
  ctx.lineWidth = r * .07; ctx.strokeStyle = 'rgba(40,10,70,.55)'; ctx.beginPath(); ctx.arc(-r * .15, 0, r * .4, .3, 2.6); ctx.stroke(); ctx.beginPath(); ctx.arc(r * .2, -r * .1, r * .3, 3.5, 5.6); ctx.stroke();
  ellipse(ctx, -r * .35, -r * .45, r * .25, r * .1, -.6); ctx.fillStyle = 'rgba(255,255,255,.35)'; ctx.fill();
  if (face) cellFace(ctx, 0, r * .05, r, face, t, .55);
  ctx.restore();
}
// stem cell with a hard hat; split 0..1 divides into two
function drawStem(ctx, x, y, R, split, t, face = {}) {
  const d = R * 1.05 * easeOut(split);
  const col = '#c7b4ff';
  for (const side of [-1, 1]) {
    if (split <= 0 && side > 0) break;
    const cx = x + side * d * (split > 0 ? 1 : 0);
    ellipse(ctx, cx, y + R * 1.05, R * .7, R * .12); ctx.fillStyle = 'rgba(60,10,30,.16)'; ctx.fill();
  }
  if (split > 0 && split < 1) { // bridge
    const w = R * .9 * (1 - split);
    rrect(ctx, x - d, y - w / 2, d * 2, w, w / 2); ctx.fillStyle = col; ctx.fill();
  }
  const cells = split > 0 ? [x - d, x + d] : [x];
  for (const cx of cells) {
    const sq = split > 0 ? 1 + .12 * Math.sin(split * Math.PI) : 1;
    ellipse(ctx, cx, y, R * sq, R / sq); fillStroke(ctx, col, R * .06);
    ctx.save(); ellipse(ctx, cx, y, R * sq, R / sq); ctx.clip(); ctx.beginPath(); ctx.arc(cx, y, R * 1.1, 0, TAU); ctx.arc(cx + R * .12, y + R * .12, R, 0, TAU, true); ctx.fillStyle = 'rgba(40,0,80,.18)'; ctx.fill();
    ellipse(ctx, cx - R * .45, y - R * .52, R * .28, R * .12, -.6); ctx.fillStyle = 'rgba(255,255,255,.5)'; ctx.fill(); ctx.restore();
    cellFace(ctx, cx, y + R * .1, R, face, t, .5);
    hardHat(ctx, cx, y - R * .62, R * .9);
  }
}
function hardHat(ctx, x, y, s) {
  ctx.beginPath(); ctx.arc(x, y + s * .05, s * .5, Math.PI, 0); ctx.closePath(); fillStroke(ctx, '#ffc928', s * .05);
  rrect(ctx, x - s * .66, y + s * .02, s * 1.32, s * .1, s * .05); fillStroke(ctx, '#ffb000', s * .045);
  rrect(ctx, x - s * .06, y - s * .45, s * .12, s * .46, s * .04); ctx.fillStyle = '#ffe27a'; ctx.fill();
}
function o2(ctx, x, y, r, a = 1, rot = 0) {
  if (a <= 0) return; ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y); ctx.rotate(rot);
  for (const s of [-1, 1]) { circle(ctx, s * r * .62, 0, r * .7); fillStroke(ctx, O2C, r * .16); }
  ellipse(ctx, -r * .8, -r * .3, r * .22, r * .1, -.5); ctx.fillStyle = 'rgba(255,255,255,.7)'; ctx.fill();
  ctx.restore();
}
function o2Label(ctx, x, y, size, fill = '#fff', sw = 0) {
  text(ctx, 'O', x - size * .14, y, size, fill, INK, sw); text(ctx, '2', x + size * .3, y + size * .25, size * .55, fill, INK, sw * .6);
}
function pill(ctx, str, x, y, size, a = 1, bg = '#fff', fg = INK, k = 1) {
  if (a <= 0) return; ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y); ctx.scale(k, k);
  ctx.font = `700 ${size}px Poppins`; const w = ctx.measureText(str).width + size * 1.1, h = size * 1.6;
  rrect(ctx, -w / 2, -h / 2, w, h, h / 2); fillStroke(ctx, bg, size * .12);
  text(ctx, str, 0, size * .04, size, fg); ctx.restore();
}
// ---------- backgrounds ----------
function bgRoom(ctx, cam, t) {
  applyCam(ctx, cam, .2);
  const g = ctx.createLinearGradient(0, 0, 0, 1700); g.addColorStop(0, '#ffe3a3'); g.addColorStop(1, '#ffc875'); ctx.fillStyle = g; ctx.fillRect(-1500, -1500, 4080, 4500);
  // window
  rrect(ctx, 560, 300, 380, 470, 18); fillStroke(ctx, '#7cc8f2', 10);
  ctx.save(); rrect(ctx, 560, 300, 380, 470, 18); ctx.clip(); drawCloud(ctx, 700 + t * 8, 460, 70, 2); drawCloud(ctx, 880 + t * 5, 620, 50, 4); ctx.restore();
  line(ctx, 750, 300, 750, 770, 10); line(ctx, 560, 535, 940, 535, 10);
  // shelf + frame
  rrect(ctx, 90, 520, 300, 22, 8); fillStroke(ctx, '#b96f3c', 6);
  rrect(ctx, 130, 400, 110, 120, 8); fillStroke(ctx, '#ff8f70', 6); rrect(ctx, 270, 440, 70, 80, 8); fillStroke(ctx, '#8fd18a', 6);
  applyCam(ctx, cam, .6);
  ctx.fillStyle = '#d9925a'; ctx.fillRect(-1500, 1450, 4080, 2000); line(ctx, -1500, 1450, 2580, 1450, 8);
  ctx.fillStyle = 'rgba(120,60,20,.15)'; for (let i = -6; i < 14; i++) { ctx.fillRect(i * 160, 1460, 6, 900); }
  // plant
  rrect(ctx, 880, 1300, 120, 150, 14); fillStroke(ctx, '#e06a4a', 6);
  for (let i = 0; i < 5; i++) { ctx.save(); ctx.translate(940, 1300); ctx.rotate(-.9 + i * .45 + Math.sin(t * 1.5 + i) * .04); ellipse(ctx, 0, -110, 34, 110); fillStroke(ctx, '#47b35c', 6); ctx.restore(); }
}
function bgLab(ctx, cam, t, top = '#c6f0f2', bot = '#f4fdff') {
  applyCam(ctx, cam, .15);
  const g = ctx.createLinearGradient(0, -200, 0, 2100); g.addColorStop(0, top); g.addColorStop(1, bot); ctx.fillStyle = g; ctx.fillRect(-1500, -1500, 4080, 5000);
  const r = rng(5); ctx.fillStyle = 'rgba(255,255,255,.55)';
  for (let i = 0; i < 40; i++) { circle(ctx, r() * 1400 - 160, r() * 2200 - 140, 6 + r() * 16); ctx.fill(); }
}
function bgMarrow(ctx, cam, t, depth = .25) {
  applyCam(ctx, cam, depth);
  const g = ctx.createRadialGradient(540, 900, 100, 540, 960, 1500); g.addColorStop(0, '#ffb3a8'); g.addColorStop(1, '#f07e78'); ctx.fillStyle = g; ctx.fillRect(-1500, -1500, 4080, 5000);
  // bone beams (trabeculae)
  const r = rng(23); const pts = []; for (let i = 0; i < 26; i++) pts.push([r() * 1500 - 210, r() * 2400 - 240]);
  ctx.lineCap = 'round';
  for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) {
    const d = Math.hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]); if (d > 430) continue;
    ctx.beginPath(); ctx.moveTo(...pts[i]); ctx.lineTo(...pts[j]); ctx.lineWidth = 46; ctx.strokeStyle = 'rgba(120,40,40,.35)'; ctx.stroke();
    ctx.lineWidth = 36; ctx.strokeStyle = '#f9e9d2'; ctx.stroke();
  }
  pts.forEach(p => { circle(ctx, p[0], p[1], 34); ctx.fillStyle = '#f9e9d2'; ctx.fill(); });
  // drifting little cells
  for (let i = 0; i < 18; i++) { const x = ((r() * 1300 + t * (20 + r() * 30)) % 1400) - 160, y = r() * 2200 - 140; circle(ctx, x, y, 14 + r() * 10); ctx.fillStyle = 'rgba(214,40,50,.55)'; ctx.fill(); }
}
function bgVessel(ctx, cam, t) {
  applyCam(ctx, cam, .15);
  const g = ctx.createLinearGradient(0, -200, 0, 2100); g.addColorStop(0, '#ffd3c4'); g.addColorStop(1, '#ffe9df'); ctx.fillStyle = g; ctx.fillRect(-1500, -1500, 4080, 5000);
  const r = rng(9);
  for (let i = 0; i < 16; i++) { const x = ((r() * 1500 - t * (40 + r() * 40)) % 1500 + 1500) % 1500 - 200, y = r() * 2100 - 100; drawRBC(ctx, x, y, 18 + r() * 14, { shadow: false, alpha: .35 }); }
}
// ---------- bones ----------
function boneShape(ctx, x0, x1, y, h) {
  // horizontal long bone with knobby ends
  const k = h * .62;
  ctx.beginPath();
  ctx.moveTo(x0 + k, y - h * .5);
  ctx.lineTo(x1 - k, y - h * .5);
  ctx.arc(x1 - k * .55, y - h * .55, k * .8, Math.PI * .85, Math.PI * .35, false);
  ctx.arc(x1 - k * .55, y + h * .55, k * .8, -Math.PI * .35, -Math.PI * .85 + TAU, false);
  ctx.lineTo(x0 + k, y + h * .5);
  ctx.arc(x0 + k * .55, y + h * .55, k * .8, -Math.PI * .15, Math.PI * .65 + 0, true);
  ctx.closePath();
}
function drawBoneLong(ctx, x0, x1, y, h) {
  const k = h * .62;
  ctx.beginPath();
  for (const [cx, cy] of [[x0 + k * .55, y - h * .5], [x0 + k * .55, y + h * .5], [x1 - k * .55, y - h * .5], [x1 - k * .55, y + h * .5]]) { ctx.moveTo(cx + k * .8, cy); ctx.arc(cx, cy, k * .8, 0, TAU); }
  ctx.rect(x0 + k * .5, y - h * .5, x1 - x0 - k, h);
}
function marrowFill(ctx, x0, y0, w, h, t, seed = 3) {
  ctx.fillStyle = '#d8323a'; ctx.fillRect(x0, y0, w, h);
  const r = rng(seed);
  for (let i = 0; i < w * h / 2600; i++) { const x = x0 + r() * w, y = y0 + r() * h; ellipse(ctx, x, y, 10 + r() * 22, 8 + r() * 16, r() * 3); ctx.fillStyle = r() < .5 ? '#f3d9c0' : '#a4141e'; ctx.fill(); }
  for (let i = 0; i < 14; i++) { const x = x0 + ((r() * w + t * 30) % w), y = y0 + r() * h; circle(ctx, x, y, 9); ctx.fillStyle = '#ff6f63'; ctx.fill(); }
}
function drawFactory(ctx, x, y, s, t, busy = 1) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  // smoke
  for (let i = 0; i < 4; i++) { const ph = ((t * (.6 + busy * .9) + i * .25) % 1); puff(ctx, 70 + ph * 40, -250 - ph * 260, 30 + ph * 50, t, '#fff4ee', 3 + i, (1 - ph) * .95); }
  rrect(ctx, 45, -260, 55, 140, 6); fillStroke(ctx, '#c9493f', 6); rrect(ctx, 38, -270, 69, 24, 6); fillStroke(ctx, '#a8352e', 6);
  ctx.beginPath(); ctx.moveTo(-150, -110); ctx.lineTo(-150, -170); ctx.lineTo(-90, -130); ctx.lineTo(-90, -170); ctx.lineTo(-30, -130); ctx.lineTo(-30, -170); ctx.lineTo(30, -130); ctx.lineTo(30, -110); ctx.closePath(); fillStroke(ctx, '#8b5bd1', 6);
  rrect(ctx, -160, -120, 300, 120, 8); fillStroke(ctx, '#f5f0ff', 6);
  for (let i = 0; i < 3; i++) { rrect(ctx, -135 + i * 62, -95, 40, 36, 5); fillStroke(ctx, (Math.sin(t * 6 + i) > 0 && busy > .5) ? '#ffe27a' : '#ffd24a', 4); }
  rrect(ctx, 60, -80, 52, 80, 6); fillStroke(ctx, '#5b3a8c', 5);
  ctx.restore();
}
// cartoon skeleton, feet at (x,y), height ~1.75*s. hl = {pelvis, sternum, spine, femur} glow 0..1
function drawSkeleton(ctx, x, y, s, hl = {}, t = 0) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  const lw = .012; const bone = p => mix(BONE, '#ff4a44', clamp(p || 0));
  const joint = (cx, cy, r, p) => { circle(ctx, cx, cy, r); fillStroke(ctx, bone(p), lw); };
  const rod = (x1, y1, x2, y2, w, p) => { const a = Math.atan2(y2 - y1, x2 - x1), L = Math.hypot(x2 - x1, y2 - y1); ctx.save(); ctx.translate(x1, y1); ctx.rotate(a); rrect(ctx, 0, -w / 2, L, w, w / 2); fillStroke(ctx, bone(p), lw); ctx.restore(); joint(x1, y1, w * .85, p); joint(x2, y2, w * .85, p); };
  // glow halos
  const glows = [['pelvis', 0, -.74, .3], ['sternum', 0, -1.2, .24], ['spine', 0, -1.05, .38], ['femur', 0, -.5, .3]];
  for (const [k, gx, gy, gr] of glows) if (hl[k]) glowDot(ctx, gx, gy, gr * (1 + .08 * Math.sin(t * 8)), 'rgba(255,60,60,.9)', hl[k] * .9);
  // legs
  for (const sd of [-1, 1]) { rod(sd * .1, -.7, sd * .12, -.38, .05, hl.femur); rod(sd * .12, -.38, sd * .12, -.05, .045); ellipse(ctx, sd * .15, -.03, .07, .03); fillStroke(ctx, BONE, lw); }
  // arms
  for (const sd of [-1, 1]) { rod(sd * .2, -1.33, sd * .25, -1.0, .04); rod(sd * .25, -1.0, sd * .27, -.72, .035); circle(ctx, sd * .275, -.68, .04); fillStroke(ctx, BONE, lw); }
  // spine
  for (let i = 0; i < 14; i++) { const vy = -1.42 + i * .05; rrect(ctx, -.035, vy, .07, .04, .015); fillStroke(ctx, bone(hl.spine), lw * .9); }
  // ribs
  for (let i = 0; i < 6; i++) {
    const ry = -1.3 + i * .055, rw = .17 + Math.sin((i + 1) / 7 * Math.PI) * .06;
    for (const sd of [-1, 1]) { ctx.beginPath(); ctx.moveTo(sd * .03, ry); ctx.quadraticCurveTo(sd * (rw + .04), ry - .02, sd * rw * .9, ry + .09); ctx.lineWidth = .028; ctx.strokeStyle = INK; ctx.lineCap = 'round'; ctx.stroke(); ctx.lineWidth = .016; ctx.strokeStyle = BONE; ctx.stroke(); }
  }
  // sternum
  rrect(ctx, -.03, -1.33, .06, .27, .02); fillStroke(ctx, bone(hl.sternum), lw);
  // clavicles
  rod(-.2, -1.35, -.03, -1.33, .03); rod(.2, -1.35, .03, -1.33, .03);
  // pelvis
  ctx.save(); for (const sd of [-1, 1]) { ctx.beginPath(); ctx.ellipse(sd * .1, -.78, .11, .08, sd * .35, 0, TAU); fillStroke(ctx, bone(hl.pelvis), lw); } ctx.restore();
  ctx.beginPath(); ctx.moveTo(-.06, -.82); ctx.lineTo(.06, -.82); ctx.lineTo(.03, -.68); ctx.lineTo(-.03, -.68); ctx.closePath(); fillStroke(ctx, bone(hl.pelvis), lw);
  ctx.beginPath(); ctx.ellipse(-.06, -.71, .035, .03, 0, 0, TAU); ctx.ellipse(.06, -.71, .035, .03, 0, 0, TAU); ctx.fillStyle = 'rgba(60,20,20,.25)'; ctx.fill();
  // skull
  circle(ctx, 0, -1.58, .14); fillStroke(ctx, BONE, lw); rrect(ctx, -.08, -1.49, .16, .08, .03); fillStroke(ctx, BONE, lw);
  for (const sd of [-1, 1]) { ellipse(ctx, sd * .05, -1.58, .032, .036); ctx.fillStyle = INK; ctx.fill(); }
  ctx.beginPath(); ctx.moveTo(0, -1.54); ctx.lineTo(-.015, -1.51); ctx.lineTo(.015, -1.51); ctx.closePath(); ctx.fillStyle = INK; ctx.fill();
  for (let i = -2; i <= 2; i++) line(ctx, i * .025, -1.48, i * .025, -1.43, .006);
  // cheeky smile
  ctx.restore();
}
// ---------- organs ----------
function beanPath(ctx, s) {
  ctx.beginPath(); ctx.moveTo(0, -.7 * s);
  ctx.bezierCurveTo(.48 * s, -.76 * s, .58 * s, -.3 * s, .3 * s, -.12 * s);
  ctx.bezierCurveTo(.16 * s, -.04 * s, .16 * s, .04 * s, .3 * s, .12 * s);
  ctx.bezierCurveTo(.58 * s, .3 * s, .48 * s, .76 * s, 0, .7 * s);
  ctx.bezierCurveTo(-.66 * s, .7 * s, -.66 * s, -.7 * s, 0, -.7 * s); ctx.closePath();
}
function drawKidney(ctx, x, y, s, face, t, o = {}) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(o.rot || 0); ctx.scale(o.flip || 1, 1);
  ellipse(ctx, 0, s * .82, s * .45, s * .07); ctx.fillStyle = 'rgba(60,10,30,.18)'; ctx.fill();
  beanPath(ctx, s); fillStroke(ctx, '#c9504a', s * .035);
  ctx.save(); beanPath(ctx, s); ctx.clip(); ctx.beginPath(); ctx.arc(0, 0, s, 0, TAU); beanPath(ctx, s * .93); ctx.save(); ctx.translate(s * .06, s * .05); ctx.restore(); ctx.fillStyle = 'rgba(90,10,20,.0)';
  ctx.fillStyle = 'rgba(90,10,30,.22)'; ctx.fillRect(s * .05, -s, s, s * 2); ellipse(ctx, -s * .25, -s * .42, s * .14, s * .06, -.5); ctx.fillStyle = 'rgba(255,255,255,.4)'; ctx.fill(); ctx.restore();
  // ureter stub
  ctx.beginPath(); ctx.moveTo(s * .2, s * .05); ctx.quadraticCurveTo(s * .45, s * .2, s * .38, s * .6); ctx.lineWidth = s * .07; ctx.strokeStyle = INK; ctx.lineCap = 'round'; ctx.stroke(); ctx.lineWidth = s * .04; ctx.strokeStyle = '#f2d36b'; ctx.stroke();
  ctx.scale(o.flip || 1, 1);
  cellFace(ctx, -s * .18 * (o.flip || 1), -s * .05, s * .6, face, t, .55);
  ctx.restore();
}
function drawSpleen(ctx, x, y, s, face, t) {
  ctx.save(); ctx.translate(x, y);
  ellipse(ctx, 0, s * .62, s * .6, s * .08); ctx.fillStyle = 'rgba(60,10,30,.18)'; ctx.fill();
  ctx.beginPath(); ctx.moveTo(-s * .7, -s * .2); ctx.bezierCurveTo(-s * .6, -s * .7, s * .5, -s * .75, s * .72, -s * .15); ctx.bezierCurveTo(s * .85, s * .25, s * .4, s * .55, 0, s * .5); ctx.bezierCurveTo(-s * .4, s * .45, -s * .3, s * .1, -s * .7, -s * .2); ctx.closePath();
  fillStroke(ctx, '#8a4fc0', s * .035);
  ctx.save(); ctx.clip(); ctx.fillStyle = 'rgba(40,0,60,.2)'; ctx.fillRect(s * .2, -s, s, s * 2); ellipse(ctx, -s * .2, -s * .38, s * .2, s * .07, -.2); ctx.fillStyle = 'rgba(255,255,255,.35)'; ctx.fill(); ctx.restore();
  cellFace(ctx, s * .05, -s * .08, s * .55, face, t, .6);
  ctx.restore();
}
function drawMegaphone(ctx, x, y, s, ang) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(ang);
  path(ctx, [[0, -s * .12], [s * .6, -s * .35], [s * .6, s * .35], [0, s * .12]]); fillStroke(ctx, '#ff8a3d', s * .05);
  ellipse(ctx, s * .6, 0, s * .08, s * .35); fillStroke(ctx, '#ffd0a8', s * .045);
  rrect(ctx, -s * .14, -s * .1, s * .16, s * .2, s * .04); fillStroke(ctx, '#3a3340', s * .04);
  ctx.restore();
}
function drawEnvelope(ctx, x, y, s, rot, label = 'EPO') {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot);
  rrect(ctx, -s * .5, -s * .33, s, s * .66, s * .05); fillStroke(ctx, '#fffaf0', s * .05);
  ctx.beginPath(); ctx.moveTo(-s * .5, -s * .33); ctx.lineTo(0, s * .05); ctx.lineTo(s * .5, -s * .33); ctx.lineWidth = s * .04; ctx.strokeStyle = INK; ctx.stroke();
  circle(ctx, 0, s * .02, s * .13); fillStroke(ctx, '#e0392f', s * .03);
  text(ctx, label, 0, s * .22, s * .2, INK);
  ctx.restore();
}
function drawGauge(ctx, x, y, r, v) {
  ctx.save(); ctx.translate(x, y);
  ctx.beginPath(); ctx.arc(0, 0, r, Math.PI, 0); ctx.closePath(); fillStroke(ctx, '#fff', r * .06);
  const segs = [['#ff4d4d', 0, .33], ['#ffc83d', .33, .66], ['#4cd07d', .66, 1]];
  for (const [c, a, b] of segs) { ctx.beginPath(); ctx.arc(0, 0, r * .8, Math.PI + a * Math.PI, Math.PI + b * Math.PI); ctx.lineWidth = r * .18; ctx.strokeStyle = c; ctx.stroke(); }
  const a = Math.PI + v * Math.PI;
  line(ctx, 0, 0, Math.cos(a) * r * .78, Math.sin(a) * r * .78, r * .07);
  circle(ctx, 0, 0, r * .1); fillStroke(ctx, INK, 0);
  o2Label(ctx, 0, -r * .35, r * .3, INK);
  ctx.restore();
}
function drawCalendar(ctx, x, y, s, top, big, flip = 0) {
  ctx.save(); ctx.translate(x, y);
  rrect(ctx, -s * .5, -s * .5, s, s * 1.05, s * .07); fillStroke(ctx, '#fff', s * .03);
  ctx.save(); rrect(ctx, -s * .5, -s * .5, s, s * 1.05, s * .07); ctx.clip(); ctx.fillStyle = '#e5342e'; ctx.fillRect(-s * .5, -s * .5, s, s * .28); ctx.restore();
  rrect(ctx, -s * .5, -s * .5, s, s * 1.05, s * .07); fillStroke(ctx, null, s * .03);
  text(ctx, top, 0, -s * .36, s * .14, '#fff');
  text(ctx, big, 0, s * .17, s * .36, INK);
  for (const sd of [-1, 1]) { rrect(ctx, sd * s * .25 - s * .03, -s * .6, s * .06, s * .18, s * .03); fillStroke(ctx, '#bbb', s * .02); }
  if (flip > 0 && flip < 1) { // page flying off
    ctx.save(); ctx.translate(0, -s * .5); ctx.rotate(-flip * 1.2); ctx.globalAlpha = 1 - flip; rrect(ctx, -s * .5, 0, s, s * 1.05, s * .07); fillStroke(ctx, '#fff', s * .03); ctx.restore();
  }
  ctx.restore();
}
function drawDonut(ctx, x, y, R) {
  ctx.save(); ctx.translate(x, y);
  ellipse(ctx, 0, R * 1.05, R * .8, R * .12); ctx.fillStyle = 'rgba(60,10,30,.18)'; ctx.fill();
  ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.arc(0, 0, R * .35, 0, TAU, true); fillStroke(ctx, '#e8a65a', R * .06);
  ctx.beginPath(); for (let i = 0; i <= 40; i++) { const a = i / 40 * TAU; const rr = R * (.86 + .06 * Math.sin(a * 7)); i ? ctx.lineTo(Math.cos(a) * rr, Math.sin(a) * rr) : ctx.moveTo(Math.cos(a) * rr, Math.sin(a) * rr); } ctx.closePath();
  ctx.arc(0, 0, R * .45, 0, TAU, true); fillStroke(ctx, '#ff8fb8', R * .04);
  const r = rng(4); const cs = ['#fff', '#ffe14d', '#5cc2ff', '#7ee08a'];
  for (let i = 0; i < 22; i++) { const a = r() * TAU, d = R * (.55 + r() * .25); ctx.save(); ctx.translate(Math.cos(a) * d, Math.sin(a) * d); ctx.rotate(r() * 3); rrect(ctx, -R * .05, -R * .015, R * .1, R * .03, R * .015); ctx.fillStyle = cs[i % 4]; ctx.fill(); ctx.restore(); }
  ctx.restore();
}
function drawPhone(ctx, x, y, s, rot = 0, glow = 1, prog = 0) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot);
  rrect(ctx, -s * .5, -s, s, s * 2, s * .14); fillStroke(ctx, '#2b2833', s * .06);
  rrect(ctx, -s * .42, -s * .88, s * .84, s * 1.76, s * .08); ctx.fillStyle = mix('#3a3550', '#ffefe0', glow * .9); ctx.fill();
  drawRBC(ctx, 0, -s * .15, s * .28, { shadow: false });
  rrect(ctx, -s * .34, s * .62, s * .68, s * .06, s * .03); ctx.fillStyle = '#ccc'; ctx.fill();
  rrect(ctx, -s * .34, s * .62, s * .68 * prog, s * .06, s * .03); ctx.fillStyle = '#e5342e'; ctx.fill();
  ctx.restore();
}
function drawTrophy(ctx, x, y, s) {
  ctx.save(); ctx.translate(x, y);
  ctx.beginPath(); ctx.moveTo(-s * .4, -s * .5); ctx.lineTo(s * .4, -s * .5); ctx.quadraticCurveTo(s * .38, s * .05, 0, s * .12); ctx.quadraticCurveTo(-s * .38, s * .05, -s * .4, -s * .5); fillStroke(ctx, '#ffc928', s * .05);
  for (const sd of [-1, 1]) { ctx.beginPath(); ctx.arc(sd * s * .42, -s * .3, s * .16, sd > 0 ? -1.4 : 1.7, sd > 0 ? 1.4 : 4.5); ctx.lineWidth = s * .07; ctx.strokeStyle = INK; ctx.stroke(); ctx.lineWidth = s * .035; ctx.strokeStyle = '#ffc928'; ctx.stroke(); }
  rrect(ctx, -s * .08, s * .1, s * .16, s * .2, s * .03); fillStroke(ctx, '#ffb000', s * .04);
  rrect(ctx, -s * .3, s * .3, s * .6, s * .14, s * .04); fillStroke(ctx, '#8a5a2c', s * .04);
  ellipse(ctx, -s * .18, -s * .32, s * .06, s * .12, .2); ctx.fillStyle = 'rgba(255,255,255,.55)'; ctx.fill();
  ctx.restore();
}
function confetti(ctx, t, t0, n = 60, seed = 8) {
  if (t < t0) return; const r = rng(seed); const cs = ['#ff4d4d', '#ffc928', '#5cc2ff', '#7ee08a', '#c7b4ff'];
  for (let i = 0; i < n; i++) {
    const x0 = r() * 1080, vy = 300 + r() * 400, dt = t - t0 - r() * .4; if (dt < 0) continue;
    const x = x0 + Math.sin(dt * 3 + i) * 40, y = -40 + dt * vy;
    ctx.save(); ctx.translate(x, y); ctx.rotate(dt * 6 + i); ctx.fillStyle = cs[i % 5]; ctx.fillRect(-12, -6, 24, 12); ctx.restore();
  }
}
// ---------- counter HUD (cells made since the video started: about 2 million per second) ----------
const fmtID = n => Math.floor(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.');
function drawHUD(ctx, t) {
  const to = toOld(t);
  const a = clamp((to - 4.6) / .25); if (a <= 0) return;
  let big = kf(to, [[49.9, 0], [50.5, 1], [54.5, 1], [54.9, 0]]);
  const x = 540, y = lerp(255, 760, big), k = lerp(1, 1.75, big) * (.8 + .2 * backOut(a));
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = a; ctx.translate(x, y); ctx.scale(k, k);
  ctx.shadowColor = 'rgba(0,0,0,.3)'; ctx.shadowBlur = 20; ctx.shadowOffsetY = 6;
  rrect(ctx, -270, -62, 540, 124, 30); ctx.fillStyle = 'rgba(255,255,255,.96)'; ctx.fill(); ctx.shadowColor = 'transparent';
  ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.stroke();
  drawRBC(ctx, -205, 0, 34, { shadow: false });
  text(ctx, 'sel baru sejak video mulai', 35, -26, 25, '#6a5f66');
  const v = 2e6 * t;
  text(ctx, fmtID(v), 35, 16, 50, '#d62a2a');
  ctx.restore();
}
