// ---------- shots: "2 juta sel darah merah per detik" (times = voiceover seconds) ----------
const SHOTS = [];
const handheld = (t, a = 4) => shake(t * .35, a, 1, 2);
const C = (base, extra) => Object.assign({}, base, extra);
const camOf = (t, x, y, z, r = 0, a = 3) => { const h = handheld(t, a); return { x: x + h[0], y: y + h[1], z, r }; };
function shakeCam(cam, t, t0, amp = 14, dur = .35) { const k = clamp(1 - (t - t0) / dur); if (t < t0 || k <= 0) return cam; const s = shake(t * 3, amp * k, 3, 5); return { ...cam, x: cam.x + s[0], y: cam.y + s[1] }; }
function flash(ctx, t, t0, a = .7, dur = .25) { const k = t < t0 ? 0 : clamp(1 - (t - t0) / dur); if (k <= 0) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = k * a; ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, W, H); ctx.restore(); }
// burst of little red cells from a point
function cellSpray(ctx, t, t0, n, ox, oy, spread, seed = 1, rate = .03, life = 1.6, sp = [600, 1100], grav = 900) {
  const r = rng(seed);
  for (let i = 0; i < n; i++) {
    const tb = t0 + i * rate, a = -Math.PI / 2 + (r() - .5) * 2 * spread, v = sp[0] + r() * (sp[1] - sp[0]), R = 16 + r() * 16, x0 = ox + (r() - .5) * 120, y0 = oy + (r() - .5) * 120, rot = r() * 3;
    const age = t - tb; if (age < 0 || age > life) continue;
    const x = x0 + Math.cos(a) * v * age, y = y0 + Math.sin(a) * v * age + grav * age * age * .5;
    drawRBC(ctx, x, y, R * Math.min(1, age * 8), { shadow: false, rot: rot + age * 4, sy: .85 + .15 * Math.cos(age * 9 + i), alpha: clamp((life - age) * 3) });
  }
}
const ME_FACE = (o = {}) => Object.assign({ eyes: 'normal', mouth: 'smile' }, o);

// A — hook: your body makes 2 million red cells every second
SHOTS.push({ start: 0, end: 3.62, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, 540, 1000 - lt * 12, 1 + lt * .03);
  bgRoom(ctx, cam, t); applyCam(ctx, cam, 1);
  const surprised = lt > 1.0, wow = lt > 1.95;
  const face = wow ? { eyes: 'wide', mouth: 'grin', browUp: 1, look: [0, -.2] } : surprised ? { eyes: 'wide', mouth: 'o', look: [0, .8], browUp: 1 } : { eyes: 'normal', mouth: 'smile', look: [0, .7] };
  const jump = wow ? Math.max(0, Math.sin(clamp((lt - 1.95) / .35) * Math.PI)) * 40 : 0;
  const x = 540, y = 1560 - jump, s = 900;
  drawStick(ctx, C(ME, { x, y, s, face, bob: Math.sin(t * 3) * .004, headTilt: surprised && !wow ? .08 : 0,
    arms: wow ? { L: [2.4, .3], R: [2.4, .3] } : { L: { ik: [-.03, -.5], bend: -1 }, R: { ik: [.03, -.5], bend: 1 } },
    legs: wow ? { L: [.3, -.2], R: [.3, -.2] } : undefined }));
  if (!wow) drawPhone(ctx, x, y - .5 * s, 62, .05, 1, t / 58);
  else { const pa = lt - 1.95; drawPhone(ctx, x + 220 + pa * 300, y - .5 * s - 420 * pa + 900 * pa * pa, 62, pa * 9, 1, t / 58); }
  // cells bursting out of the body
  cellSpray(ctx, lt, 1.95, 70, 540, 1250, 1.3, 3, .022, 1.5, [700, 1300], 1100);
  for (let i = 0; i < 6; i++) sparkle(ctx, 540 + Math.cos(i) * 330, 900 + Math.sin(i * 2) * 260, 26, clamp(1 - Math.abs(lt - 2.2 - i * .1) * 4));
  applyCam(ctx, { x: 540, y: 960, z: 1 }, 1);
  const pk = clamp((lt - 1.95) / .3); const pulse = 1 + .08 * Math.max(0, Math.sin(clamp((lt - 3.08) / .3) * Math.PI));
  pill(ctx, '2 juta / detik', 540, 470, 66, pk, '#e5342e', '#fff', (.6 + .4 * backOut(pk)) * pulse);
} });

// B — while you watch this video, new cells keep coming
SHOTS.push({ start: 3.62, end: 8.18, tr: 'cut', draw(ctx, lt, t) {
  const cam = camOf(t, 540, 960, 1.15 + lt * .02);
  ctx.save(); ctx.filter = 'blur(7px)'; bgRoom(ctx, cam, t); ctx.restore();
  applyCam(ctx, { x: 540, y: 960 + handheld(t, 4)[1], z: 1 + lt * .02 }, 1);
  // hands holding the phone
  const px = 540, py = 950, ps = 300, tilt = Math.sin(t * .8) * .02;
  for (const sd of [-1, 1]) { line(ctx, px + sd * 420, 2100, px + sd * 165, py + 330, 42); line(ctx, px + sd * 420, 2100, px + sd * 165, py + 330, 28, '#2fa39a'); circle(ctx, px + sd * 160, py + 320, 34); fillStroke(ctx, INK, 0); }
  drawPhone(ctx, px, py, ps, tilt, 1, t / 58);
  // the clip on the phone: a happy cell bouncing
  ctx.save(); ctx.translate(px, py); ctx.rotate(tilt);
  drawRBC(ctx, 0, -ps * .15 - Math.abs(Math.sin(t * 4)) * 30, ps * .28, { shadow: false, face: { eyes: 'happy', mouth: 'grin' }, t });
  ctx.restore();
  // cells popping out of the screen once "ratusan juta" is said
  cellSpray(ctx, lt, 3.0, 60, px, py - 80, 1.1, 7, .035, 1.6, [500, 1000], 1300);
  // a little pile collecting at the bottom
  const r = rng(12); const pile = Math.floor(clamp((lt - 3.6) / 1.0) * 26);
  for (let i = 0; i < pile; i++) drawRBC(ctx, 200 + r() * 680, 1560 + r() * 60 - (i % 3) * 20, 26 + r() * 10, { shadow: false, rot: r() * 3, sy: .75 });
} });

// C — "begini kisahnya": dive into the hip bone through an x-ray lens
SHOTS.push({ start: 8.18, end: 9.3, tr: 'whip', draw(ctx, lt, t) {
  const z = kf(lt, [[0, 1], [1.12, 3.2, easeIn]]);
  const cam = { x: 540, y: kf(lt, [[0, 1100], [1.12, 1180]]), z, r: lt * .05 };
  bgRoom(ctx, cam, t); applyCam(ctx, cam, 1);
  const x = 540, y = 1520, s = 780;
  drawStick(ctx, C(ME, { x, y, s, face: { eyes: 'wide', mouth: 'grin', look: [0, .6] }, arms: { L: [.5, -.3], R: [.5, -.3] } }));
  const lens = kf(lt, [[.1, 0], [.5, 300, backOut]]);
  if (lens > 1) {
    ctx.save(); circle(ctx, 540, 1180, lens); ctx.clip();
    ctx.fillStyle = '#1b2a4d'; ctx.fillRect(0, 600, 1080, 1200);
    drawSkeleton(ctx, 540, 1520, 445, { pelvis: 1, femur: .6 }, t);
    ctx.restore();
    circle(ctx, 540, 1180, lens); ctx.lineWidth = 16; ctx.strokeStyle = INK; ctx.stroke(); circle(ctx, 540, 1180, lens - 8); ctx.lineWidth = 6; ctx.strokeStyle = '#9ee6ff'; ctx.stroke();
  }
} });

// D1 — the factory is inside your bones: red bone marrow
SHOTS.push({ start: 9.3, end: 12.0, tr: 'whip', draw(ctx, lt, t) {
  let cam = camOf(t, 540, 960 + lt * 10, 1.02 + lt * .025);
  bgLab(ctx, cam, t, '#ffe1d4', '#fff7f0'); applyCam(ctx, cam, 1);
  const by = 980, bh = 230, x0 = 80, x1 = 1000;
  const open = kf(lt, [[.55, 0], [1.05, 1, backOut]]);
  // bottom half
  ctx.save(); ctx.beginPath(); ctx.rect(-500, by, 2000, 1000); ctx.clip(); drawBoneLong(ctx, x0, x1, by, bh); fillStroke(ctx, BONE, 7);
  ctx.save(); drawBoneLong(ctx, x0, x1, by, bh); ctx.clip(); ctx.fillStyle = 'rgba(120,90,40,.16)'; ctx.fillRect(-500, by + bh * .25, 2000, 400); ctx.restore(); ctx.restore();
  // cut face (marrow) seen from above
  if (open > 0) {
    const fh = bh * .9 * Math.min(1, open);
    ctx.save(); rrect(ctx, x0 + 70, by - fh / 2, x1 - x0 - 140, fh, fh / 2); ctx.fillStyle = BONE; ctx.fill(); ctx.lineWidth = 7; ctx.strokeStyle = INK; ctx.stroke();
    rrect(ctx, x0 + 100, by - fh / 2 + 18, x1 - x0 - 200, fh - 36, (fh - 36) / 2); ctx.save(); ctx.clip(); marrowFill(ctx, x0, by - fh, x1 - x0, fh * 2, t, 4); ctx.restore(); ctx.lineWidth = 5; ctx.strokeStyle = INK; ctx.stroke(); ctx.restore();
  }
  // lid (top half) hinged at the left end
  ctx.save(); ctx.translate(540, by - open * 430); ctx.rotate(-open * .08); ctx.translate(-540, -by);
  ctx.save(); ctx.beginPath(); ctx.rect(-500, by - 1000, 2000, 1000); ctx.clip(); drawBoneLong(ctx, x0, x1, by, bh); fillStroke(ctx, BONE, 7);
  ctx.save(); drawBoneLong(ctx, x0, x1, by, bh); ctx.clip(); ctx.fillStyle = 'rgba(255,255,255,.4)'; ctx.fillRect(-500, by - bh * .45, 2000, 30); ctx.restore(); ctx.restore();
  if (open > .05) { rrect(ctx, x0 + 70, by - 14, x1 - x0 - 140, 28, 14); fillStroke(ctx, BONE_SH, 6); }
  ctx.restore();
  // factory pops up on the marrow
  const fp = kf(lt, [[1.0, 0], [1.35, 1, backOut]]);
  if (fp > 0) { drawFactory(ctx, 520, by + 40, .95 * fp, t, 1); }
  // cells leaving the factory door
  if (fp > .9) for (let i = 0; i < 6; i++) { const ph = ((lt * .9 + i / 6) % 1); drawRBC(ctx, 590 + ph * 330, by + 10 - Math.sin(ph * Math.PI) * 60, 20, { shadow: false, rot: ph * 6, alpha: clamp(ph * 6) * clamp((1 - ph) * 6) }); }
  const la = clamp((lt - 1.7) / .25);
  pill(ctx, 'sumsum tulang merah', 540, 1200, 46, la, '#e5342e', '#fff', .7 + .3 * backOut(la));
  if (la > 0) { line(ctx, 540, 1160, 600, by + 70, 6); }
} });

// D2 — where: hip, breastbone, spine
SHOTS.push({ start: 12.0, end: 15.13, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, 540, 1000, 1.0 + lt * .03);
  applyCam(ctx, cam, .2);
  const g = ctx.createLinearGradient(0, 0, 0, 1920); g.addColorStop(0, '#263d6e'); g.addColorStop(1, '#122041'); ctx.fillStyle = g; ctx.fillRect(-1000, -1000, 3080, 4000);
  ctx.strokeStyle = 'rgba(150,210,255,.08)'; ctx.lineWidth = 2; for (let i = -10; i < 30; i++) { line(ctx, i * 80, -1000, i * 80, 3000, 2, 'rgba(150,210,255,.08)'); line(ctx, -1000, i * 80, 3000, i * 80, 2, 'rgba(150,210,255,.08)'); }
  applyCam(ctx, cam, 1);
  const T0 = [.55, 1.48, 2.59]; // pinggul, dada, belakang (shot time)
  const on = i => clamp((lt - T0[i]) / .2);
  const act = i => (lt >= T0[i] && (i === 2 || lt < T0[i + 1])) ? 1 : .55;
  const hl = { pelvis: on(0) * act(0), sternum: on(1) * act(1), spine: on(2) * act(2) };
  const fx = 540, fy = 1650, s = 590;
  drawSkeleton(ctx, fx, fy, s, hl, t);
  const spots = [[fx, fy - .76 * s, 'tulang pinggul', 830, fy - .76 * s], [fx, fy - 1.2 * s, 'tulang dada', 830, fy - 1.25 * s], [fx, fy - .98 * s, 'tulang belakang', 270, fy - 1.0 * s]];
  spots.forEach(([sx, sy, lab, lx, ly], i) => {
    const a = on(i); if (a <= 0) return;
    line(ctx, sx + (lx > sx ? 60 : -60), sy, lx + (lx > sx ? -120 : 120), ly, 5, '#ffd0d0');
    pill(ctx, lab, lx, ly, 34, a, '#e5342e', '#fff', .7 + .3 * backOut(a));
  });
} });

// E — stem cells keep dividing, day and night
SHOTS.push({ start: 15.13, end: 19.3, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, 540, 960, 1.02 + lt * .02);
  bgMarrow(ctx, cam, t); applyCam(ctx, cam, 1);
  // porthole: day/night
  const wx = 540, wy = 470, wr = 125;
  const dn = lt < 2.35 ? 0 : (lt - 2.35) * 3.2; const night = (Math.sin(dn * Math.PI - Math.PI / 2) + 1) / 2;
  circle(ctx, wx, wy, wr + 18); fillStroke(ctx, '#9aa3b5', 8);
  ctx.save(); circle(ctx, wx, wy, wr); ctx.clip(); ctx.fillStyle = mix('#7fd0ff', '#1d2050', night); ctx.fillRect(wx - wr, wy - wr, wr * 2, wr * 2);
  const ang = dn * Math.PI; circle(ctx, wx + Math.cos(ang + Math.PI) * 70, wy + 40 - Math.sin(ang) * 70 * 0 - 20, 34); ctx.fillStyle = night > .5 ? '#f3f0d8' : '#ffd23a'; ctx.fill();
  if (night > .5) for (let i = 0; i < 6; i++) { circle(ctx, wx - 90 + i * 35, wy - 70 + (i % 2) * 40, 4); ctx.fillStyle = '#fff'; ctx.fill(); }
  ctx.restore(); circle(ctx, wx, wy, wr); fillStroke(ctx, null, 8);
  for (let i = 0; i < 8; i++) { const a = i / 8 * TAU; circle(ctx, wx + Math.cos(a) * (wr + 9), wy + Math.sin(a) * (wr + 9), 6); ctx.fillStyle = '#5f6878'; ctx.fill(); }
  // dividing stem cell
  const x = 540, y = 950, R = 150, P = 1.05;
  const c = lt < .35 ? -1 : Math.floor((lt - .35) / P), ph = lt < .35 ? 0 : ((lt - .35) % P) / P;
  const face = { eyes: 'normal', mouth: 'grin', browAng: .25, look: [0, 0] };
  // previous daughters drifting away
  const r = rng(31);
  for (let k = 0; k <= c; k++) {
    const dir = k % 2 ? -1 : 1; const age = lt - (.35 + k * P + .55 * P); if (age < 0) continue;
    const dx = x + dir * (R * 1.05 + age * 420), dy = y + 150 + age * 160 - k * 10;
    if (age < 1.6) drawYoung(ctx, dx, dy, R * .55 * Math.max(.4, 1 - age * .3), { p: .1, face: { eyes: 'happy', mouth: 'smile' }, t });
  }
  if (c < 0 || ph < .55) drawStem(ctx, x, y, R, c < 0 ? 0 : ease(ph / .55), t, face);
  else { const k = ease((ph - .55) / .45); const dir = c % 2 ? -1 : 1; drawStem(ctx, x - dir * R * 1.05 * (1 - k), y, R, 0, t, face); }
  // open 24 hours
  const sa = clamp((lt - 3.45) / .2);
  if (sa > 0) { ctx.save(); ctx.translate(540, 1185); ctx.rotate(-.05 + Math.sin(t * 4) * .03); pill(ctx, 'BUKA 24 JAM', 0, 0, 50, sa, '#ffc928', INK, .7 + .3 * backOut(sa)); ctx.restore(); }
} });

// F1 — oxygen drops, the kidney sends a signal
SHOTS.push({ start: 19.3, end: 22.35, tr: 'cut', draw(ctx, lt, t) {
  let cam = camOf(t, 540, 960, 1.02 + lt * .03);
  const alarm = lt > 1.05;
  bgLab(ctx, cam, t, alarm ? mix('#d9f2ff', '#ffd0d0', .5 + .5 * Math.sin(t * 12)) : '#d9f2ff', '#f7fcff'); applyCam(ctx, cam, 1);
  const v = kf(lt, [[.35, .85], [1.2, .12, easeOut]]) + (alarm ? Math.sin(t * 30) * .01 : 0);
  drawGauge(ctx, 540, 650, 180, v);
  if (alarm) { const a = .5 + .5 * Math.sin(t * 14); text(ctx, '!', 790, 520, 120, `rgba(229,52,46,${a})`, INK, 10); text(ctx, '!', 290, 520, 120, `rgba(229,52,46,${a})`, INK, 10); }
  const shout = lt > 2.1;
  const kf_ = lt > 1.74 ? { eyes: 'wide', mouth: shout ? 'grin' : 'teeth', browAng: shout ? .35 : -.3, browUp: 1 } : alarm ? { eyes: 'wide', mouth: 'teeth', browAng: -.3, browUp: 1 } : { eyes: 'normal', mouth: 'smile', look: [0, -.8] };
  const kp = 1 + (lt > 1.74 ? .06 * Math.max(0, Math.sin(clamp((lt - 1.74) / .3) * Math.PI)) : 0);
  drawKidney(ctx, 470, 1030, 360 * kp, kf_, t, { rot: -.05 });
  if (alarm && !shout) sweat(ctx, 640, 860, 34, 1);
  pill(ctx, 'ginjal', 300, 760, 36, clamp((lt - 1.74) / .2), '#fff', INK);
  if (lt > 2.05) {
    const ma = clamp((lt - 2.05) / .15);
    drawMegaphone(ctx, 600, 980, 230 * backOut(ma), -.5);
    for (let i = 0; i < 3; i++) { const ph = ((lt * 2.5 + i / 3) % 1); ctx.beginPath(); ctx.arc(640, 960, 210 + ph * 160, -1.0, -.1); ctx.lineWidth = 9; ctx.strokeStyle = `rgba(34,28,34,${(1 - ph) * ma})`; ctx.stroke(); }
    const ep = clamp((lt - 2.4) / .6);
    if (ep > 0) drawEnvelope(ctx, lerp(820, 1250, easeIn(ep)), lerp(800, 380, ep) - Math.sin(ep * Math.PI) * 80, 150, -.4 + ep * .6);
  }
} });

// F2 — "produksi lebih banyak!": factory goes into overdrive
SHOTS.push({ start: 22.35, end: 23.6, tr: 'whip', draw(ctx, lt, t) {
  let cam = camOf(t, 540, 960, 1.05 + lt * .05); cam = shakeCam(cam, lt, .22, 16, .4);
  bgMarrow(ctx, cam, t * 3); applyCam(ctx, cam, 1);
  const ep = clamp(lt / .22);
  if (ep < 1) drawEnvelope(ctx, lerp(-100, 540, ep), lerp(500, 900, ep), 140, .5 - ep * .5);
  if (lt > .2 && lt < .5) burst(ctx, 540, 900, 160 * clamp((lt - .2) / .1), 12, '#ffe14d', 5);
  const sq = 1 + .05 * Math.sin(t * 40) * (lt > .2 ? 1 : 0);
  drawFactory(ctx, 520, 1180, 1.85 * sq, t * 2.2, 1);
  const r = rng(77);
  for (let i = 0; i < 26; i++) { const tb = .25 + i * .035, age = lt - tb; if (age < 0) continue; const a = -.9 + r() * .9; const v = 900 + r() * 500; drawRBC(ctx, 700 + Math.cos(a) * v * age, 1060 + Math.sin(a) * v * age + 700 * age * age, 30 + r() * 10, { shadow: false, rot: age * 5, face: i % 4 === 0 ? { eyes: 'happy', mouth: 'grin' } : null, t }); }
  pill(ctx, 'LEBIH BANYAK!', 540, 560, 58, clamp((lt - .25) / .15), '#e5342e', '#fff', 1 + .05 * Math.sin(t * 20));
  flash(ctx, lt, .22, .5);
} });

// G — a week of filling up with haemoglobin
SHOTS.push({ start: 23.6, end: 28.5, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, 540, 960, 1.02 + lt * .02);
  bgLab(ctx, cam, t, '#fde3f0', '#fff6fb'); applyCam(ctx, cam, 1);
  // calendar flips Hari 1..7
  const cp = clamp((lt - .1) / 1.15); const day = Math.min(7, 1 + Math.floor(cp * 7)); const fl = (cp * 7) % 1;
  const ca = kf(lt, [[0, 1], [1.45, 1], [1.7, 0]]);
  const camove = kf(lt, [[1.3, 0], [1.7, 1]]);
  if (ca > 0) { ctx.save(); ctx.globalAlpha = ca; drawCalendar(ctx, lerp(540, 250, camove), lerp(700, 560, camove), lerp(360, 200, camove), 'HARI', String(day), day < 7 ? fl : 0); ctx.restore(); }
  if (lt > .3 && lt < 1.6) pill(ctx, '±1 minggu', 540, 1000, 44, clamp((lt - .6) / .2) * ca, '#fff', INK);
  // cell + funnel
  const ce = clamp((lt - 1.3) / .4);
  if (ce > 0) {
    const p = kf(lt, [[2.1, 0], [3.7, 1]]);
    const cx = 560, cy = 1020, R = 200 * backOut(ce);
    // funnel
    const fy = 560; path(ctx, [[cx - 140, fy - 90], [cx + 140, fy - 90], [cx + 30, fy + 40], [cx + 30, fy + 90], [cx - 30, fy + 90], [cx - 30, fy + 40]]); fillStroke(ctx, '#dfe7f1', 7);
    ctx.save(); ellipse(ctx, cx, fy - 90, 140, 26); fillStroke(ctx, '#c4161f', 6); ctx.restore();
    if (p > 0 && p < 1) { const r = rng(3); for (let i = 0; i < 18; i++) { const ph = ((lt * 2.2 + r()) % 1); circle(ctx, cx + (r() - .5) * 40, fy + 100 + ph * 240, 13); fillStroke(ctx, '#c4161f', 3); } }
    drawYoung(ctx, cx, cy, R, { p, face: p > .5 ? { eyes: 'happy', mouth: 'grin' } : { eyes: 'normal', mouth: 'o', look: [0, -1] }, t });
    pill(ctx, 'hemoglobin', 820, 650, 40, clamp((lt - 2.85) / .2), '#c4161f', '#fff');
    // oxygen hooks on
    const oa = clamp((lt - 3.9) / .3);
    if (oa > 0) for (let i = 0; i < 10; i++) { const a = i / 10 * TAU + t * .8; const d = R * (1.35 - .25 * oa); o2(ctx, cx + Math.cos(a) * d, cy + Math.sin(a) * d * .85, 22, oa, a); }
    if (oa > 0) { pill(ctx, 'pengangkut oksigen', 540, 1210, 38, oa, O2C, '#fff'); }
  }
} });

// H — graduation day: it throws out its own nucleus
SHOTS.push({ start: 28.5, end: 32.95, tr: 'whip', draw(ctx, lt, t) {
  let cam = camOf(t, 540, 960, 1.04 + lt * .03); cam = shakeCam(cam, lt, 3.55, 22, .5);
  bgMarrow(ctx, cam, t); applyCam(ctx, cam, 1);
  const cx = 540, cy = 990, R = 210;
  const pop = 3.55; // nucleus pops out
  const capDrop = kf(lt, [[1.1, -700], [1.45, 0, backOut]]);
  const squeeze = lt > 3.2 && lt < pop ? Math.sin((lt - 3.2) / (pop - 3.2) * Math.PI) * .12 : 0;
  const after = lt > pop;
  const face = after ? { eyes: lt > pop + .5 ? 'happy' : 'wide', mouth: lt > pop + .5 ? 'grin' : 'o', browUp: 1 } : lt > 2.5 ? { eyes: 'squint', mouth: 'teeth', browAng: .4 } : lt > 1.45 ? { eyes: 'happy', mouth: 'grin' } : { eyes: 'normal', mouth: 'smile' };
  if (after) drawRBC(ctx, cx, cy, R, { face, t, sx: 1 + .08 * Math.sin((lt - pop) * 18) * Math.exp(-(lt - pop) * 5), sy: 1 - .08 * Math.sin((lt - pop) * 18) * Math.exp(-(lt - pop) * 5) });
  else drawYoung(ctx, cx, cy, R, { p: 1, face, t, sx: 1 - squeeze, sy: 1 + squeeze, nucleus: true });
  // cap
  if (lt > 1.1) gradCap(ctx, cx - 10 + (after ? Math.sin((lt - pop) * 10) * 10 * Math.exp(-(lt - pop) * 4) : 0), cy - R * .82 + capDrop - (after ? 30 * Math.exp(-(lt - pop) * 6) : 0), R * .75, t);
  if (lt > 2.5 && !after) { sweat(ctx, cx + 230, cy - 120 + (lt - 2.5) * 40, 36, 1); }
  if (after) {
    const a = lt - pop; const nx = cx + R * .42 + a * 650, ny = cy - R * .32 - a * 900 + a * a * 1100;
    drawNucleus(ctx, nx, ny, R * .36, t, { eyes: 'spiral', mouth: 'o' });
    if (a < .3) burst(ctx, cx + R * .5, cy - R * .35, 150 * clamp(a / .08), 11, '#ffe14d', 4);
    for (let i = 0; i < 5; i++) line(ctx, nx - 60 - i * 30, ny + 40 + i * 25, nx - 140 - i * 30, ny + 70 + i * 25, 6, `rgba(34,28,34,${clamp(1 - a * 2)})`);
  }
  pill(ctx, 'LULUS!', 540, 560, 54, clamp((lt - 1.2) / .2) * (after ? 0 : 1), '#ffc928', INK, 1);
  pill(ctx, 'inti sel: dibuang!', 540, 560, 48, after ? clamp((lt - pop) / .2) : 0, '#6a3fa6', '#fff');
  flash(ctx, lt, pop, .45);
} });

// I — more room: about 1 billion oxygen molecules
SHOTS.push({ start: 32.95, end: 36.75, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, 540, 960, 1.04 + lt * .04);
  bgLab(ctx, cam, t, '#d4f1ff', '#f6fcff'); applyCam(ctx, cam, 1);
  const cx = 540, cy = 1000, R = 220;
  const stretch = kf(lt, [[0, 0], [.4, 1], [1.1, 0]]);
  drawRBC(ctx, cx, cy, R, { face: lt < 1.2 ? { eyes: 'happy', mouth: 'grin' } : { eyes: 'wide', mouth: 'grin', browUp: 1 }, t, sx: 1 + stretch * .12, sy: 1 - stretch * .08 });
  // oxygen pouring in from both sides
  const r = rng(41);
  for (let i = 0; i < 46; i++) {
    const tb = 1.3 + i * .045, age = lt - tb; if (age < 0) continue;
    const side = i % 2 ? 1 : -1, sy = 400 + r() * 1100; const k = clamp(age / .6);
    const tx = cx + (r() - .5) * R * 1.2, ty = cy + (r() - .5) * R * 1.1;
    const x = lerp(cx + side * 700, tx, easeOut(k)), y = lerp(sy, ty, easeOut(k));
    o2(ctx, x, y, 20 * (1 - .4 * k), 1, age * 3 + i);
  }
  const ba = clamp((lt - 2.4) / .2);
  pill(ctx, '±1 miliar', 540, 610, 76, ba, O2C, '#fff', .7 + .3 * backOut(ba));
  if (ba > 0) { ctx.save(); ctx.globalAlpha = ba; text(ctx, 'molekul oksigen', 540, 715, 40, INK, '#fff', 10); ctx.restore(); }
} });

// J — flat donut shape, flexible, squeezes through narrow vessels
const tubeHalf = x => 230 - 130 * Math.exp(-Math.pow((x - 540) / 150, 2));
SHOTS.push({ start: 36.75, end: 41.4, tr: 'whip', draw(ctx, lt, t) {
  const phase2 = lt > 2.35;
  if (!phase2) {
    const cam = camOf(t, 540, 960, 1.02 + lt * .02);
    bgLab(ctx, cam, t, '#ffe9d6', '#fff8f0'); applyCam(ctx, cam, 1);
    const da = clamp((lt - .7) / .25); const jig = lt > 1.75 ? Math.sin((lt - 1.75) * 16) * Math.exp(-(lt - 1.75) * 2.5) : 0;
    if (da > 0) drawDonut(ctx, 290, 960, 170 * backOut(da));
    if (da > 0) text(ctx, '=', 540, 960, 120 * da, '#fff', INK, 12);
    drawRBC(ctx, lerp(540, 790, clamp(lt / .5)), 960, 170, { face: { eyes: lt > 1.75 ? 'happy' : 'normal', mouth: 'grin', look: [-.8, 0] }, t, sx: 1 + jig * .25, sy: 1 - jig * .25 });
    pill(ctx, 'donat pipih', 540, 640, 46, da, '#ff8fb8', '#fff');
    pill(ctx, 'lentur!', 790, 1210, 44, clamp((lt - 1.75) / .2), '#ffc928', INK);
    return;
  }
  const lt2 = lt - 2.35;
  const cellX = kf(lt2, [[0, -150], [.6, 300], [1.6, 780, x => x], [2.3, 1250]]);
  const cam = camOf(t, lerp(540, 540, 0), 960, 1.05);
  bgVessel(ctx, cam, t); applyCam(ctx, cam, 1);
  const cy = 980;
  // vessel walls
  for (const sd of [-1, 1]) {
    ctx.beginPath(); for (let x = -200; x <= 1280; x += 20) { const y = cy + sd * tubeHalf(x); x === -200 ? ctx.moveTo(x, y) : ctx.lineTo(x, y); }
    ctx.lineTo(1280, cy + sd * 900); ctx.lineTo(-200, cy + sd * 900); ctx.closePath(); fillStroke(ctx, '#f0727a', 8);
    ctx.save(); ctx.clip(); ctx.fillStyle = 'rgba(120,0,20,.18)'; for (let i = 0; i < 30; i++) { ellipse(ctx, -200 + i * 55, cy + sd * (tubeHalf(-200 + i * 55) + 60), 18, 8); ctx.fill(); } ctx.restore();
  }
  const half = tubeHalf(cellX), R = 175; const sy = Math.min(1, (half - 12) / R), sx = 1 / Math.pow(sy, .7);
  drawRBC(ctx, cellX, cy, R, { shadow: false, sx, sy, face: sy < .8 ? { eyes: 'squint', mouth: 'teeth', browAng: .3 } : { eyes: 'happy', mouth: 'grin' }, t });
  pill(ctx, 'pembuluh lebih sempit', 540, 620, 40, clamp(lt2 / .3), '#fff', INK);
} });

// K — around the body nonstop for ~120 days
SHOTS.push({ start: 41.4, end: 44.95, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, 540, 990, 1.0 + lt * .03);
  bgLab(ctx, cam, t, '#fff0d9', '#fffaf2'); applyCam(ctx, cam, 1);
  drawStick(ctx, C(ME, { x: 540, y: 1830, s: 1150, sil: '#ffd2c8', shadow: false, arms: { L: [.55, -.15], R: [.55, -.15] }, legs: { L: [.16, -.04], R: [.16, -.04] } }));
  const P = [[540, 1260], [700, 1310], [770, 1460], [700, 1420], [610, 1600], [640, 1790], [560, 1650], [520, 1650], [440, 1790], [470, 1600], [380, 1420], [310, 1460], [380, 1310], [470, 1100], [540, 880], [610, 1100]];
  const cr = (u) => { const n = P.length; const i = Math.floor(u * n) % n, f = (u * n) % 1; const p0 = P[(i - 1 + n) % n], p1 = P[i], p2 = P[(i + 1) % n], p3 = P[(i + 2) % n]; const c = (a, b, c_, d) => .5 * (2 * b + (-a + c_) * f + (2 * a - 5 * b + 4 * c_ - d) * f * f + (-a + 3 * b - 3 * c_ + d) * f * f * f); return [c(p0[0], p1[0], p2[0], p3[0]), c(p0[1], p1[1], p2[1], p3[1])]; };
  ctx.setLineDash([22, 18]); ctx.lineDashOffset = -t * 120; ctx.beginPath(); for (let k = 0; k <= 200; k++) { const p = cr(k / 200); k ? ctx.lineTo(...p) : ctx.moveTo(...p); } ctx.lineWidth = 10; ctx.strokeStyle = '#e5342e'; ctx.stroke(); ctx.setLineDash([]);
  // heart
  const hb = 1 + .12 * Math.max(0, Math.sin(t * 7));
  ctx.save(); ctx.translate(540, 1260); ctx.scale(hb, hb); ctx.beginPath(); ctx.moveTo(0, 40); ctx.bezierCurveTo(-70, -10, -50, -70, 0, -35); ctx.bezierCurveTo(50, -70, 70, -10, 0, 40); fillStroke(ctx, '#e5342e', 7); ctx.restore();
  // running cell + trail
  const speed = .55 + clamp((lt - 1.8) / 1) * 1.2;
  const u0 = lt * .45 + Math.max(0, lt - 1.8) * .6;
  for (let k = 6; k >= 0; k--) { const p = cr(((u0 - k * .012) % 1 + 1) % 1); if (k) { circle(ctx, p[0], p[1], 34 - k * 4); ctx.fillStyle = `rgba(229,52,46,${.25 - k * .03})`; ctx.fill(); } else drawRBC(ctx, p[0], p[1], 52, { shadow: false, face: { eyes: 'normal', mouth: 'grin', browAng: .3 }, t, rot: Math.sin(t * 10) * .1 }); }
  // day counter
  const dp = kf(lt, [[1.8, 0], [3.15, 1, easeOut]]); const day = Math.max(1, Math.round(1 + dp * 119));
  const da = clamp((lt - .2) / .2);
  ctx.save(); ctx.globalAlpha = da; drawCalendar(ctx, 540, 560, 200, 'HARI KE', String(day)); ctx.restore();
} });

// L — old cells get caught by the spleen, iron is recycled
SHOTS.push({ start: 44.95, end: 49.85, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, 540, 960, 1.02 + lt * .02);
  bgLab(ctx, cam, t, '#efe6ff', '#fbf8ff'); applyCam(ctx, cam, 1);
  const caught = 1.45; // "limpa menangkapnya"
  const sx = 790, sy = 930;
  drawSpleen(ctx, sx, sy, 250, lt > caught && lt < 2.4 ? { eyes: 'normal', mouth: 'grin', browAng: .3 } : lt > 2.4 ? { eyes: 'happy', mouth: 'smile' } : { eyes: 'normal', mouth: 'smirk', look: [-1, .3], browOne: 1 }, t);
  pill(ctx, 'limpa', sx, sy - 250, 38, clamp((lt - caught + .3) / .2), '#8a4fc0', '#fff');
  // old cell shuffles in
  const ox = kf(lt, [[0, 80], [1.3, 380]], x => x) + (lt < 1.3 ? Math.sin(lt * 12) * 6 : 0);
  const grab = kf(lt, [[caught + .2, 0], [caught + .75, 1]]);
  const cellX = lerp(ox, sx - 40, ease(grab)), cellY = lerp(1060, sy, ease(grab)) - (lt < 1.3 ? Math.abs(Math.sin(lt * 6)) * 12 : 0);
  const fade = clamp(1 - (lt - (caught + .75)) / .3);
  // net
  const na = kf(lt, [[caught - .1, -1.6], [caught + .2, -.2, backOut], [caught + .75, -.9]]);
  const netA = clamp(1 - (lt - (caught + 1.1)) / .3); ctx.save(); ctx.globalAlpha = netA; ctx.translate(sx - 180, sy + 40); ctx.rotate(na); line(ctx, 0, 0, -150, 0, 14, '#9a6a3a'); ellipse(ctx, -240, 0, 95, 75); ctx.lineWidth = 8; ctx.strokeStyle = INK; ctx.stroke();
  ctx.save(); ellipse(ctx, -240, 0, 95, 75); ctx.clip(); for (let i = -7; i <= 7; i++) { line(ctx, -320 + i * 18, -80, -240 + i * 18, 80, 3); line(ctx, -320 - i * 18, -80, -240 - i * 18, 80, 3); } ctx.restore(); ctx.restore();
  if (fade > 0) {
    ctx.save(); ctx.globalAlpha = fade;
    if (lt < caught + .2) line(ctx, cellX + 120, cellY - 20, cellX + 140, cellY + 140, 10, '#8a5a2c');
    drawRBC(ctx, cellX, cellY, 120 * (1 - .4 * grab), { old: 1, face: lt > caught ? { eyes: 'wide', mouth: 'o', browUp: 1 } : { eyes: 'half', mouth: 'flat', browAng: -.2 }, t });
    ctx.restore();
  }
  if (lt < caught) pill(ctx, '±120 hari', ox, 860, 34, clamp(lt / .3) * clamp((caught - lt) / .2), '#fff', INK);
  // iron recycled
  const fe = clamp((lt - 2.6) / 1.5);
  if (fe > 0) {
    const fx = lerp(sx, 290, ease(fe)), fy = lerp(sy - 120, 960, ease(fe)) - Math.sin(fe * Math.PI) * 380;
    if (fe < 1) { circle(ctx, fx, fy, 46); fillStroke(ctx, '#d9822b', 7); text(ctx, 'Fe', fx, fy + 3, 38, '#fff', INK, 0); }
    ctx.save(); ctx.globalAlpha = clamp(fe * 4) * clamp((1 - fe) * 4 + .3); ctx.setLineDash([16, 14]); ctx.beginPath(); ctx.moveTo(sx, sy - 120); ctx.quadraticCurveTo(540, 420, 290, 960); ctx.lineWidth = 7; ctx.strokeStyle = '#d9822b'; ctx.stroke(); ctx.setLineDash([]); ctx.restore();
    pill(ctx, 'zat besi didaur ulang', 540, 1200, 38, clamp((lt - 2.65) / .2), '#d9822b', '#fff');
  }
  const nb = clamp((lt - 4.15) / .25);
  if (nb > 0) { drawRBC(ctx, 290, 960, 120 * backOut(nb), { face: { eyes: 'happy', mouth: 'grin' }, t }); for (let i = 0; i < 4; i++) sparkle(ctx, 290 + Math.cos(i * 1.7) * 170, 960 + Math.sin(i * 1.7) * 150, 26, clamp(1 - Math.abs(lt - 4.3 - i * .08) * 3)); }
} });

// M — since this video started: over 100 million new cells
SHOTS.push({ start: 49.85, end: 54.7, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, 540, 1000, 1.0 + lt * .02);
  bgRoom(ctx, cam, t); applyCam(ctx, cam, 1);
  const glow = clamp((lt - 3.9) / .3);
  const x = 540, y = 1720, s = 850;
  drawStick(ctx, C(ME, { x, y, s, face: lt > 2.2 ? { eyes: 'wide', mouth: 'grin', browUp: 1 } : { eyes: 'wide', mouth: 'o', look: [0, -1], browUp: 1 }, arms: lt > 2.2 ? { L: [2.3, .4], R: [2.3, .4] } : { L: [.5, -.3], R: [.5, -.3] } }));
  if (glow > 0) { glowDot(ctx, x, y - .32 * s, 260, 'rgba(255,60,60,.9)', glow * (.7 + .2 * Math.sin(t * 8))); glowDot(ctx, x, y - .5 * s, 200, 'rgba(255,60,60,.9)', glow * .5); }
  cellSpray(ctx, lt, .3, 120, x, y - .4 * s, 1.4, 21, .035, 1.7, [600, 1200], 1000);
} });

// N — the busiest factory in the world is inside you
SHOTS.push({ start: 54.7, end: 58.2, tr: 'cut', draw(ctx, lt, t) {
  const cam = camOf(t, 540, 1000, 1.03 + lt * .03);
  bgRoom(ctx, cam, t); applyCam(ctx, cam, 1);
  const x = 540, y = 1700, s = 850;
  const point = lt > 2.1;
  drawStick(ctx, C(ME, { x, y, s, face: { eyes: point ? 'happy' : 'normal', mouth: 'grin', browAng: .2 }, arms: point ? { L: { ik: [-.02, -.45], bend: -1 }, R: [.9, -2.2] } : POSE.hips.arms, bob: Math.sin(t * 4) * .004 }));
  const xr = clamp((lt - 1.5) / .3);
  if (xr > 0) { glowDot(ctx, x, y - .32 * s, 250, 'rgba(255,60,60,.9)', xr * (.6 + .2 * Math.sin(t * 8))); glowDot(ctx, x, y - .5 * s, 190, 'rgba(255,60,60,.9)', xr * .45); }
  const ta = clamp((lt - .3) / .3);
  if (ta > 0) { ctx.save(); ctx.translate(540, 610); ctx.rotate(Math.sin(t * 2) * .03); ctx.scale(backOut(ta), backOut(ta)); drawTrophy(ctx, 0, -20, 200); ctx.restore(); }
  pill(ctx, 'PABRIK TERSIBUK DI DUNIA', 540, 820, 44, ta, '#e5342e', '#fff');
  applyCam(ctx, { x: 540, y: 960, z: 1 }, 1); confetti(ctx, lt, .4, 80, 8);
} });
