// Cara singkat nulis adegan seri Anomali: babak(latar, lampu, { tokoh: pose }, kamera, tambahan).
// pose boleh fungsi (t, u, k). Mulut gerak sendiri dari kalimat dialog (id yang bukan "n").
import { THREE, S, cam, cl, pr, mix, sm, back, tv, mv } from './core.js'; import { TL, sets, use, dolly, focus, talk, s, e, cap, grade } from './engine.js';
export const T = {}; export const mulut = (w, t) => { for (const [i, l] of Object.entries(TL.lines)) if (l.who == w && i[0] != 'n' && t >= l.s && t < l.e) return talk(i, t); return {} };
export const lampu = (p, c = '#ffc98a', i = 8) => { tv.position.set(...p); tv.color.set(c); tv.intensity = i };
// kamera: { a: [posisi, sasaran], b: [posisi, sasaran], f: lensa, d: kedalaman, di: titik fokus, h: goyang, lem: true = gerak lembut }
// w = lebar minimal yang kelihatan di titik sasaran; kamera mundur sendiri kalau kurang (layar tegak gampang motong dua tokoh)
const lebar = ([p, q], o) => { if (!o.w) return [p, q]; const d = Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]), l = 2 * d * Math.tan((o.f ?? 32) * Math.PI / 360) * 9 / 16, k = Math.max(1, o.w / l); return [p.map((x, i) => q[i] + (x - q[i]) * k), q] };
export const babak = (lt, lp, tokoh, c, x) => { const f = (t, u, k, only) => { const [n, r = 6.5, pusat = [0, 2, -.4]] = [].concat(lt); const g = use(n, lp, pusat, r); f.x0?.(t, u, k, g); for (const w in tokoh) { const q = typeof tokoh[w] == 'function' ? tokoh[w](t, u, k) : tokoh[w]; if (q) T[w].pose(t, { ...q, ...mulut(w, t) }) } const q = typeof c == 'function' ? c(t, u, k) : c, A = lebar(q.a, q), b = lebar(q.b ?? q.a, q); dolly(A, b, q.lem === false ? k : sm(k), t, q.f ?? 32, q.h ?? .010); focus(q.di ?? q.a[1], q.d ?? .5); x?.(t, u, k, g) }; f.sumber = [lt, lp, tokoh, c, x].map(v => typeof v == 'function' ? v + '' : JSON.stringify(v, (_, z) => typeof z == 'function' ? z + '' : z)).join('|'); return f };
export const naik = (t, a, d = .3) => sm(pr(t, a, a + d)), saat = { s, e, cap };
