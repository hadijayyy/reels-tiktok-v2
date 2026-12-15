"""Detailed code-drawn illustrations for cinematic-reel (instead of plain boxes and rings).

  from illus import Barograph, TsunamiWave
  film.add(Barograph(x, y, 5200, 2600, t_in, t_draw, dur=3.0, spikes=7, title="BAROGRAF", sub="..."))
  film.add(TsunamiWave(x, y, 5600, 3200, t_in, rise=2.0))

Both are world-space items (engine units: 4K px at zoom 1), deterministic (seeded), with their own sound cues.
"""
import math
import random

import skia

from engine import Item, clamp, color, draw_text, ease_in_out, ease_out_cubic, paint, ramp

PAPER = (241, 233, 213)
GRID = (196, 120, 96)
INK = (38, 34, 40)
RED = (168, 28, 24)


def _shadow(c, rect, rr, a):
    c.drawRoundRect(rect.makeOffset(28, 46), rr, rr, paint((0, 0, 0), 0.45 * a, blur=60))


class Barograph(Item):
    """A barograph chart: graph paper, axes, a pen trace that draws on and spikes N times (numbered)."""
    z = 26

    def __init__(self, x, y, w, h, t_in, t_draw, dur=3.0, spikes=7, rot=-1.5, title="BAROGRAF",
                 sub="", days=("27", "28", "29", "30", "31"), t_out=None, z=None, sfx=True, seed=3):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot
        self.t_draw, self.dur, self.n, self.title, self.sub, self.days = t_draw, dur, spikes, title, sub, days
        rnd = random.Random(seed)
        # the trace in chart fractions: slow daily swell + small noise, with sharp pulses that fade in size
        self.spike_u = [0.07 + i * 0.84 / max(1, spikes - 1) + rnd.uniform(-0.015, 0.015) for i in range(spikes)]
        pts = []
        for i in range(700):
            u = i / 699
            v = 0.55 + 0.06 * math.sin(u * 2 * math.pi * 4.6) + 0.012 * math.sin(u * 97) + rnd.uniform(-0.004, 0.004)
            for k, su in enumerate(self.spike_u):
                amp = 0.36 * (0.86 ** k)
                d = (u - su) / 0.0065
                v -= amp * math.exp(-d * d) * (1 if d < 0 else 1.0) - 0.45 * amp * math.exp(-((u - su - 0.012) / 0.008) ** 2)
            pts.append((u, v))
        self.pts = pts

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        if not self.sfx:
            return []
        out = [("pop", self.t_in, 0.5, {})]
        out += [("tick", self.t_draw + self.dur * su, 0.35, {}) for su in self.spike_u]
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ease_out_cubic(ramp(t, self.t_in, 0.45))
        if a <= 0:
            return
        w, h = self.w, self.h
        lift = (1 - ease_out_cubic(ramp(t, self.t_in, 0.5))) * 140
        c.save(); c.translate(self.x, self.y + lift); c.rotate(self.rot)
        rect = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        _shadow(c, rect, 8, a)
        c.drawRect(rect, paint(PAPER, a))
        # paper fibre: faint diagonal strokes
        rnd = random.Random(11)
        for _ in range(140):
            px, py = rnd.uniform(-w / 2, w / 2), rnd.uniform(-h / 2, h / 2)
            c.drawLine(px, py, px + rnd.uniform(30, 120), py + rnd.uniform(-8, 8), paint((150, 130, 100), 0.08 * a, stroke=3))
        # chart area
        L, R, T, B = -w / 2 + w * 0.09, w / 2 - w * 0.04, -h / 2 + h * 0.2, h / 2 - h * 0.14
        cw, ch = R - L, B - T
        for i in range(61):                                   # fine grid, bold every 5
            gx = L + cw * i / 60
            c.drawLine(gx, T, gx, B, paint(GRID, (0.5 if i % 5 == 0 else 0.2) * a, stroke=6 if i % 5 == 0 else 2.5))
        for j in range(21):
            gy = T + ch * j / 20
            c.drawLine(L, gy, R, gy, paint(GRID, (0.5 if j % 5 == 0 else 0.2) * a, stroke=6 if j % 5 == 0 else 2.5))
        # curved hour arcs like a real drum chart
        for i in range(0, 61, 5):
            gx = L + cw * i / 60
            path = skia.Path(); path.moveTo(gx, T); path.quadTo(gx - cw * 0.012, T + ch / 2, gx, B)
            c.drawPath(path, paint(GRID, 0.35 * a, stroke=4))
        # labels
        draw_text(c, res, self.title, -w / 2 + w * 0.05, -h / 2 + h * 0.12, h * 0.085, "cond", INK, a, 0.08)
        if self.sub:
            draw_text(c, res, self.sub, w / 2 - w * 0.04, -h / 2 + h * 0.115, h * 0.045, "mono", (90, 70, 60), a, 0.02, "right")
        for k, lab in enumerate(("770", "760", "750", "740", "730")):
            draw_text(c, res, lab, L - w * 0.012, T + ch * k / 4 + h * 0.014, h * 0.035, "mono", (120, 80, 64), a, 0, "right")
        draw_text(c, res, "mm", L - w * 0.012, B + h * 0.075, h * 0.03, "mono", (120, 80, 64), a, 0, "right")
        for k, d in enumerate(self.days):
            gx = L + cw * (k + 0.5) / len(self.days)
            draw_text(c, res, d + " AGU", gx, B + h * 0.08, h * 0.038, "mono", (120, 80, 64), a, 0.04, "center")
        # the pen trace, drawn on
        u = clamp((t - self.t_draw) / self.dur)
        if u > 0:
            n = max(2, int(len(self.pts) * u))
            path = skia.Path()
            for i, (pu, pv) in enumerate(self.pts[:n]):
                X, Y = L + cw * pu, T + ch * pv
                (path.moveTo if i == 0 else path.lineTo)(X, Y)
            c.drawPath(path, paint((40, 40, 110), 0.18 * a, stroke=26, blur=6))
            c.drawPath(path, paint((34, 34, 96), 0.95 * a, stroke=9))
            hx, hy = L + cw * self.pts[n - 1][0], T + ch * self.pts[n - 1][1]
            # pen arm and nib
            c.drawLine(hx, hy, hx + w * 0.05, hy - h * 0.55, paint((70, 66, 60), 0.85 * a, stroke=14))
            nib = skia.Path(); nib.moveTo(hx, hy); nib.lineTo(hx + 26, hy - 70); nib.lineTo(hx - 10, hy - 74); nib.close()
            c.drawPath(nib, paint((20, 20, 24), a))
            # numbered pulses
            for k, su in enumerate(self.spike_u):
                tk = self.t_draw + self.dur * su
                if t < tk:
                    continue
                b = ease_out_cubic(ramp(t, tk, 0.3))
                i = int(su * (len(self.pts) - 1)); X = L + cw * su
                Y = T + ch * min(p[1] for p in self.pts[max(0, i - 8):i + 8]) - h * 0.06
                draw_text(c, res, str(k + 1), X, Y - (1 - b) * 40, h * 0.07, "hand", RED, a * b, 0, "center")
                tri = skia.Path(); tri.moveTo(X, Y + h * 0.02); tri.lineTo(X - h * 0.013, Y + h * 0.0); tri.lineTo(X + h * 0.013, Y + h * 0.0); tri.close()
                c.drawPath(tri, paint(RED, a * b))
        c.restore()


class TsunamiWave(Item):
    """An engraving-style tsunami: a curling wave with hatching and foam rolling onto a coast with palms and stilt huts,
    plus a height ruler. rise: seconds for the wave to build and roll in."""
    z = 24

    def __init__(self, x, y, w, h, t_in, rise=2.2, label="PULUHAN METER", t_out=None, z=None, sfx=True, seed=5):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rise, self.label, self.seed = x, y, w, h, rise, label, seed

    def bounds(self, res):
        r = max(self.w, self.h) * 0.8
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("whoosh", self.t_in + 0.2, 0.7, {}), ("impact", self.t_in + self.rise, 0.6, {})] if self.sfx else []

    def _wave_path(self, w, h, s, ph):
        """Closed wave silhouette in local coords (0,0 = sea level at the wave's foot), scaled by s, phase ph."""
        H = h * s
        p = skia.Path()
        p.moveTo(-w * 0.62, 0)
        p.cubicTo(-w * 0.45, -H * 0.05, -w * 0.28, -H * 0.18, -w * 0.12, -H * 0.55)
        p.cubicTo(-w * 0.04, -H * 0.86, w * 0.08, -H * 1.02, w * 0.2, -H * 0.98)        # crest
        p.cubicTo(w * 0.3, -H * 0.94, w * 0.34, -H * 0.8, w * 0.3, -H * 0.66)          # lip curls forward
        p.cubicTo(w * 0.27, -H * 0.58, w * 0.2, -H * 0.6, w * 0.17, -H * 0.68)         # hook back
        p.cubicTo(w * 0.15, -H * 0.5, w * 0.18, -H * 0.2, w * 0.26 + 20 * math.sin(ph), 0)
        p.close()
        return p

    def draw(self, c, res, t):
        a = self.fade(t) * ease_out_cubic(ramp(t, self.t_in, 0.4))
        if a <= 0:
            return
        w, h = self.w, self.h
        u = ease_in_out(clamp((t - self.t_in) / self.rise))
        ph = t * 3.1
        c.save(); c.translate(self.x, self.y)
        frame = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        _shadow(c, frame, 10, a)
        # engraved sky + sea plate
        sky = skia.GradientShader.MakeLinear([skia.Point(0, -h / 2), skia.Point(0, h * 0.2)],
                                             [color((226, 214, 190), a), color((196, 190, 176), a)])
        p = skia.Paint(AntiAlias=True); p.setShader(sky); c.drawRect(frame, p)
        c.save(); c.clipRect(frame)
        for j in range(60):                                   # horizontal engraving lines in the sky
            yy = -h / 2 + h * 0.7 * j / 60
            c.drawLine(-w / 2, yy, w / 2, yy, paint((120, 104, 86), 0.12 * a, stroke=3))
        sea_y = h * 0.22
        c.drawRect(skia.Rect.MakeLTRB(-w / 2, sea_y, w / 2, h / 2), paint((58, 84, 92), a))
        for j in range(26):
            yy = sea_y + (h / 2 - sea_y) * j / 26
            c.drawLine(-w / 2, yy, w / 2, yy + 6 * math.sin(j + ph), paint((150, 176, 180), 0.25 * a, stroke=4))
        # coast on the right: beach, palms, stilt huts
        coast = skia.Path(); coast.moveTo(w * 0.18, sea_y); coast.cubicTo(w * 0.28, sea_y - h * 0.05, w * 0.38, sea_y - h * 0.07, w / 2, sea_y - h * 0.08)
        coast.lineTo(w / 2, sea_y + 4); coast.close()
        c.drawPath(coast, paint((150, 128, 92), a))
        rnd = random.Random(self.seed)
        for k in range(6):
            bx = w * (0.26 + 0.045 * k) + rnd.uniform(-30, 30); by = sea_y - h * (0.035 + 0.008 * k)
            hgt = h * rnd.uniform(0.16, 0.24); lean = rnd.uniform(-0.25, 0.1)
            tr = skia.Path(); tr.moveTo(bx, by); tr.quadTo(bx + hgt * lean * 0.3, by - hgt * 0.6, bx + hgt * lean, by - hgt)
            c.drawPath(tr, paint((52, 40, 30), a, stroke=16))
            tx, ty = bx + hgt * lean, by - hgt
            for f in range(9):
                ang = -math.pi + f * math.pi / 8 + rnd.uniform(-0.1, 0.1)
                ln = hgt * rnd.uniform(0.28, 0.4)
                fr = skia.Path(); fr.moveTo(tx, ty)
                fr.quadTo(tx + math.cos(ang) * ln * 0.6, ty + math.sin(ang) * ln * 0.6 - ln * 0.15, tx + math.cos(ang) * ln, ty + math.sin(ang) * ln * 0.5 + ln * 0.25)
                c.drawPath(fr, paint((40, 54, 34), a, stroke=12))
        for k in range(2):                                    # stilt huts
            hx = w * (0.3 + 0.1 * k); hy = sea_y - h * 0.05
            for sx in (-60, 0, 60):
                c.drawLine(hx + sx, hy, hx + sx, hy - h * 0.07, paint((60, 46, 34), a, stroke=10))
            c.drawRect(skia.Rect.MakeXYWH(hx - 90, hy - h * 0.12, 180, h * 0.05), paint((116, 86, 58), a))
            roof = skia.Path(); roof.moveTo(hx - 130, hy - h * 0.12); roof.lineTo(hx, hy - h * 0.19); roof.lineTo(hx + 130, hy - h * 0.12); roof.close()
            c.drawPath(roof, paint((84, 62, 40), a))
            for r in range(8):
                c.drawLine(hx - 120 + r * 32, hy - h * 0.125, hx - 10 + r * 10, hy - h * 0.18, paint((60, 44, 30), 0.6 * a, stroke=3))
        # the wave: rolls in from the left and builds
        s = 0.35 + 0.65 * u
        wx = -w * 0.18 + w * 0.12 * u
        c.save(); c.translate(wx, sea_y + 6)
        wp = self._wave_path(w * 0.9, h * 0.68, s, ph)
        g = skia.GradientShader.MakeLinear([skia.Point(0, -h * 0.68 * s), skia.Point(0, 0)],
                                           [color((150, 190, 192), a), color((40, 72, 84), a)])
        wpaint = skia.Paint(AntiAlias=True); wpaint.setShader(g); c.drawPath(wp, wpaint)
        c.save(); c.clipPath(wp, skia.ClipOp.kIntersect, True)
        for k in range(46):                                   # hatching that follows the wave face
            off = k * 26
            hp = skia.Path(); hp.moveTo(-w * 0.6, -off * 0.1); hp.cubicTo(-w * 0.3, -h * 0.1 * s - off * 0.2, -w * 0.08, -h * 0.5 * s - off * 0.4, w * 0.25, -h * 0.7 * s - off * 0.5)
            c.drawPath(hp, paint((24, 44, 56), 0.22 * a, stroke=5))
        c.restore()
        c.drawPath(wp, paint((20, 36, 46), 0.8 * a, stroke=8))
        # foam on the crest and lip: irregular blobs + spray
        frnd = random.Random(self.seed + 7)
        H = h * 0.68 * s; W9 = w * 0.9
        for k in range(90):
            q = frnd.random()
            fx = -W9 * 0.06 + W9 * 0.38 * q + frnd.uniform(-40, 40)
            fy = -H * (0.62 + 0.38 * math.sin(math.pi * min(1, q * 1.05))) + frnd.uniform(-30, 30) + 10 * math.sin(ph + k)
            rx, ry = frnd.uniform(18, 60) * (0.6 + s), frnd.uniform(10, 34) * (0.6 + s)
            c.save(); c.translate(fx, fy); c.rotate(frnd.uniform(-40, 40))
            c.drawOval(skia.Rect.MakeXYWH(-rx, -ry, 2 * rx, 2 * ry), paint((246, 244, 236), frnd.uniform(0.55, 0.95) * a))
            c.restore()
        for k in range(40):
            q = frnd.random(); d = frnd.uniform(0, 260) * u
            fx = W9 * (0.18 + 0.12 * q) + d; fy = -H * (0.95 - 0.3 * q) - d * 0.6 + 6 * math.sin(ph * 1.3 + k)
            r = frnd.uniform(6, 16)
            c.drawCircle(fx, fy, r, paint((240, 240, 232), 0.7 * a))
        c.restore()
        c.restore()
        # height ruler on the left edge
        rx0, top, bot = -w / 2 + w * 0.06, sea_y - h * 0.68, sea_y
        c.drawLine(rx0, top, rx0, bot, paint((30, 26, 22), a, stroke=10))
        for k in range(9):
            yy = bot - (bot - top) * k / 8
            c.drawLine(rx0, yy, rx0 + (60 if k % 2 == 0 else 32), yy, paint((30, 26, 22), a, stroke=8))
        lvl = bot - (bot - top) * u * 0.92
        c.drawLine(rx0 - 20, lvl, rx0 + 150, lvl, paint(RED, a, stroke=12))
        draw_text(c, res, self.label, rx0 + 180, lvl + h * 0.022, h * 0.06, "cond", RED, a * ease_out_cubic(ramp(t, self.t_in + self.rise * 0.6, 0.4)), 0.05)
        # plate border
        c.drawRect(frame.makeInset(22, 22), paint((40, 34, 28), 0.9 * a, stroke=10))
        c.drawRect(frame, paint((240, 232, 214), a, stroke=44))
        c.restore()


# ───────────────────────── reflective kit: hourglass, candle, calendar, tangle, panels, city, prayer ─────────────────────────
from engine import ease_out_back  # noqa: E402

WOOD_D, WOOD_M, WOOD_L = (74, 44, 24), (128, 82, 46), (176, 124, 76)
SAND = (214, 172, 104)


def lin(p0, p1, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(*p0), skia.Point(*p1)], [color(c, a) for c, a in cols], pos))
    return p


def rad(cx, cy, r, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(cx, cy), max(1, r), [color(c, a) for c, a in cols], pos))
    return p


def poly(pts, close=True):
    p = skia.Path()
    for i, (x, y) in enumerate(pts):
        (p.moveTo if i == 0 else p.lineTo)(x, y)
    if close:
        p.close()
    return p


class _Base(Item):
    """Shared: position, size, fade-in with a small rise, culling box."""
    def __init__(self, x, y, w, h, t_in, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h = x, y, w, h

    def bounds(self, res):
        r = max(self.w, self.h) * 0.9
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def alpha(self, t):
        return self.fade(t) * ease_out_cubic(ramp(t, self.t_in, 0.6))

    def cues(self):
        return [("pop", self.t_in, 0.4, {})] if self.sfx else []


def _wood_plate(c, x0, y0, w, h, a, seed):
    r = skia.Rect.MakeXYWH(x0, y0, w, h)
    c.drawRoundRect(r, h * 0.25, h * 0.25, lin((0, y0), (0, y0 + h), [(WOOD_L, a), (WOOD_M, a), (WOOD_D, a)], [0, 0.45, 1]))
    rnd = random.Random(seed)
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(r, h * 0.25, h * 0.25), skia.ClipOp.kIntersect, True)
    for _ in range(26):
        yy = y0 + rnd.uniform(0.08, 0.92) * h; ph = rnd.uniform(0, 6)
        pts = [(x0 + w * k / 40, yy + h * 0.05 * math.sin(k * 0.5 + ph)) for k in range(41)]
        c.drawPath(poly(pts, False), paint(WOOD_D, 0.35 * a, stroke=max(2, h * 0.018)))
    c.restore()
    c.drawRoundRect(r, h * 0.25, h * 0.25, paint((30, 16, 8), 0.7 * a, stroke=max(3, h * 0.03)))


def _turned_post(c, cx, y0, y1, r0, a, dark=False):
    pts_r, pts_l = [], []
    n = 60
    for k in range(n + 1):
        s = k / n; y = y0 + (y1 - y0) * s
        r = r0 * (0.75 + 0.35 * abs(math.sin(s * math.pi * 3)) + (0.5 if s < 0.06 or s > 0.94 else 0))
        pts_r.append((cx + r, y)); pts_l.append((cx - r, y))
    path = poly(pts_r + pts_l[::-1])
    k = 0.55 if dark else 1.0
    col = lambda c3: tuple(int(v * k) for v in c3)
    c.drawPath(path, lin((cx - r0 * 1.4, 0), (cx + r0 * 1.4, 0), [(col(WOOD_D), a), (col(WOOD_L), a), (col(WOOD_M), a), (col(WOOD_D), a)], [0, 0.35, 0.6, 1]))
    for k2 in range(1, 6):
        yy = y0 + (y1 - y0) * k2 / 6
        c.drawLine(cx - r0 * 1.1, yy, cx + r0 * 1.1, yy, paint((30, 16, 8), 0.5 * a, stroke=r0 * 0.12))


class Hourglass(_Base):
    """Carved wooden hourglass, glass bulbs with highlights, sand draining from t_sand0 to t_sand1, etched label."""
    z = 28

    def __init__(self, x, y, h, t_in, t_sand0, t_sand1, label=None, label_t=None, t_out=None, z=None, sfx=True):
        super().__init__(x, y, h * 0.66, h, t_in, t_out, z, sfx)
        self.t0, self.t1, self.label, self.label_t = t_sand0, t_sand1, label, label_t

    def _r(self, s):          # bulb half-width at s in 0 (rim) .. 1 (neck), in units of H
        return 0.017 + 0.2 * (1 - s ** 2.4) ** 0.62 * (0.9 + 0.1 * math.sin(s * math.pi))

    def _bulb(self, H, top=True):
        pts = []
        for k in range(61):
            s = k / 60; y = -0.43 * H * (1 - s)
            pts.append((self._r(s) * H, y if top else -y))
        return poly(pts + [(-x, y) for x, y in pts[::-1]])

    def draw(self, c, res, t):
        a = self.alpha(t)
        if a <= 0:
            return
        H = self.h
        c.save(); c.translate(self.x, self.y)
        c.drawOval(skia.Rect.MakeXYWH(-0.42 * H, 0.47 * H, 0.84 * H, 0.09 * H), paint((0, 0, 0), 0.55 * a, blur=40))
        _turned_post(c, 0.05 * H, -0.45 * H, 0.45 * H, 0.022 * H, a, dark=True)       # back post
        top, bot = self._bulb(H, True), self._bulb(H, False)
        u = clamp((t - self.t0) / max(0.01, self.t1 - self.t0))
        # sand: top drains, bottom mound grows
        level = 0.18 + 0.82 * u                                            # s of the top surface
        c.save(); c.clipPath(top, skia.ClipOp.kIntersect, True)
        ys = -0.43 * H * (1 - level)
        sp = skia.Path(); sp.moveTo(-0.3 * H, ys); sp.quadTo(0, ys + 0.05 * H * (1 - u) + 0.01 * H, 0.3 * H, ys); sp.lineTo(0.3 * H, 0.01 * H); sp.lineTo(-0.3 * H, 0.01 * H); sp.close()
        c.drawPath(sp, lin((-0.22 * H, 0), (0.22 * H, 0), [((150, 112, 60), a), (SAND, a), ((236, 204, 140), a), ((150, 112, 60), a)], [0, 0.4, 0.6, 1]))
        c.restore()
        c.save(); c.clipPath(bot, skia.ClipOp.kIntersect, True)
        hgt = (0.06 + 0.26 * u) * H
        mp = skia.Path(); mp.moveTo(-0.3 * H, 0.44 * H); mp.lineTo(-0.3 * H, 0.43 * H - hgt * 0.35)
        mp.cubicTo(-0.1 * H, 0.43 * H - hgt * 0.6, -0.04 * H, 0.43 * H - hgt, 0, 0.43 * H - hgt)
        mp.cubicTo(0.04 * H, 0.43 * H - hgt, 0.1 * H, 0.43 * H - hgt * 0.6, 0.3 * H, 0.43 * H - hgt * 0.35); mp.lineTo(0.3 * H, 0.44 * H); mp.close()
        c.drawPath(mp, lin((-0.22 * H, 0), (0.22 * H, 0), [((150, 112, 60), a), (SAND, a), ((236, 204, 140), a), ((150, 112, 60), a)], [0, 0.4, 0.6, 1]))
        rnd = random.Random(int(t * 30))
        for _ in range(70):                                                 # grain speckle
            gx, gy = rnd.uniform(-0.2, 0.2) * H, rnd.uniform(0.43 * H - hgt, 0.43 * H)
            c.drawCircle(gx, gy, 0.0025 * H, paint((120, 86, 44), 0.5 * a))
        c.restore()
        if 0 < u < 1:                                                       # falling stream + grains
            c.drawLine(0, 0, 0, 0.43 * H - hgt, paint(SAND, 0.9 * a, stroke=0.006 * H))
            rnd = random.Random(int(t * 60))
            for _ in range(24):
                gy = rnd.uniform(0, 0.43 * H - hgt)
                c.drawCircle(rnd.uniform(-0.006, 0.006) * H, gy, 0.003 * H, paint((236, 204, 140), 0.8 * a))
        # glass: tint, rim lines, highlights
        for bp in (top, bot):
            c.drawPath(bp, paint((190, 210, 220), 0.1 * a))
            c.drawPath(bp, paint((230, 240, 244), 0.55 * a, stroke=0.004 * H))
        for sgn in (-1, 1):
            hl = skia.Path(); hl.moveTo(-0.15 * H, sgn * 0.36 * H); hl.cubicTo(-0.19 * H, sgn * 0.25 * H, -0.16 * H, sgn * 0.12 * H, -0.06 * H, sgn * 0.05 * H)
            c.drawPath(hl, paint((255, 255, 255), 0.5 * a, stroke=0.012 * H))
            c.drawLine(0.12 * H, sgn * 0.33 * H, 0.15 * H, sgn * 0.26 * H, paint((255, 255, 255), 0.35 * a, stroke=0.007 * H))
        if self.label and self.label_t is not None and t >= self.label_t:
            b = ease_out_cubic(ramp(t, self.label_t, 0.5))
            draw_text(c, res, self.label, 0, -0.17 * H, 0.085 * H, "cond", (250, 246, 236), 0.85 * a * b, 0.04, "center")
        for sx in (-0.29, 0.29):                                            # front posts
            _turned_post(c, sx * H, -0.45 * H, 0.45 * H, 0.026 * H, a)
        _wood_plate(c, -0.33 * H, -0.5 * H, 0.66 * H, 0.065 * H, a, 1)
        _wood_plate(c, -0.33 * H, 0.435 * H, 0.66 * H, 0.065 * H, a, 2)
        c.restore()

    def cues(self):
        return [("pop", self.t_in, 0.5, {}), ("shimmer", self.t0, 0.25, {})] if self.sfx else []


class Candle(_Base):
    """Wax candle on a brass dish: drips, melt pool, curved wick, layered flickering flame and warm glow."""
    z = 28

    def __init__(self, x, y, h, t_in, t_out=None, z=None, sfx=True, seed=4):
        super().__init__(x, y, h * 0.5, h, t_in, t_out, z, sfx)
        self.seed = seed

    def draw(self, c, res, t):
        a = self.alpha(t)
        if a <= 0:
            return
        H = self.h; R = 0.12 * H
        c.save(); c.translate(self.x, self.y)
        fl = math.sin(t * 13) * 0.5 + math.sin(t * 7.3 + 1) * 0.35 + math.sin(t * 23) * 0.15
        c.drawCircle(0, -0.34 * H, 0.9 * H, rad(0, -0.34 * H, 0.9 * H, [((255, 170, 80), 0.32 * a), ((255, 140, 60), 0.12 * a), ((0, 0, 0), 0)], [0, 0.4, 1]))
        # brass dish
        c.drawOval(skia.Rect.MakeXYWH(-0.36 * H, 0.4 * H, 0.72 * H, 0.12 * H), lin((-0.36 * H, 0), (0.36 * H, 0), [((90, 66, 30), a), ((214, 172, 92), a), ((120, 88, 40), a)], [0, 0.4, 1]))
        c.drawOval(skia.Rect.MakeXYWH(-0.3 * H, 0.405 * H, 0.6 * H, 0.08 * H), paint((60, 42, 18), 0.6 * a, stroke=0.006 * H))
        # wax body
        top_y = -0.18 * H
        body = skia.Rect.MakeLTRB(-R, top_y, R, 0.45 * H)
        c.drawRect(body, lin((-R, 0), (R, 0), [((206, 190, 160), a), ((246, 238, 220), a), ((236, 224, 200), a), ((170, 150, 120), a)], [0, 0.35, 0.65, 1]))
        rnd = random.Random(self.seed)
        for k in range(6):                                                  # drips
            dx = rnd.uniform(-0.9, 0.9) * R; ln = rnd.uniform(0.05, 0.28) * H * (1 + 0.15 * math.sin(t * 0.3 + k))
            wd = rnd.uniform(0.012, 0.024) * H
            dp = skia.Path(); dp.moveTo(dx - wd, top_y); dp.lineTo(dx - wd * 0.8, top_y + ln); dp.quadTo(dx, top_y + ln + wd * 2.2, dx + wd * 0.8, top_y + ln); dp.lineTo(dx + wd, top_y); dp.close()
            c.drawPath(dp, lin((dx - wd, 0), (dx + wd, 0), [((230, 216, 190), a), ((252, 246, 232), a), ((210, 194, 166), a)]))
        c.drawOval(skia.Rect.MakeXYWH(-R, top_y - 0.03 * H, 2 * R, 0.06 * H), paint((240, 226, 196), a))
        c.drawOval(skia.Rect.MakeXYWH(-R * 0.7, top_y - 0.018 * H, 1.4 * R, 0.036 * H), rad(0, top_y, R * 0.7, [((255, 214, 140), 0.9 * a), ((236, 210, 170), a)]))
        # wick + flame
        wp = skia.Path(); wp.moveTo(0, top_y); wp.quadTo(0.01 * H, top_y - 0.03 * H, 0.004 * H, top_y - 0.055 * H)
        c.drawPath(wp, paint((30, 22, 16), a, stroke=0.008 * H))
        fx, fy, fh = 0.004 * H + fl * 0.006 * H, top_y - 0.05 * H, 0.2 * H * (1 + 0.06 * fl)
        for k, (col, sc, al) in enumerate((((255, 150, 40), 1.35, 0.35), ((255, 196, 80), 1.0, 0.9), ((255, 244, 200), 0.6, 1.0))):
            fw = 0.05 * H * sc; hh = fh * sc
            f = skia.Path(); f.moveTo(fx, fy + 0.02 * H * sc)
            f.cubicTo(fx - fw, fy, fx - fw * 0.6, fy - hh * 0.55, fx + fl * 0.01 * H, fy - hh)
            f.cubicTo(fx + fw * 0.6, fy - hh * 0.55, fx + fw, fy, fx, fy + 0.02 * H * sc); f.close()
            c.drawPath(f, paint(col, al * a, blur=0.012 * H if k == 0 else None))
        c.drawOval(skia.Rect.MakeXYWH(fx - 0.012 * H, fy - 0.025 * H, 0.024 * H, 0.03 * H), paint((90, 140, 255), 0.6 * a))
        c.restore()


class TearCalendar(_Base):
    """Day-per-page wall calendar: ring binding, stacked page edges; the top page tears at t_tear and flutters away."""
    z = 28

    def __init__(self, x, y, w, t_in, t_tear, day="15", month="DESEMBER 2026", weekday="SELASA", next_day="16",
                 next_weekday="RABU", t_out=None, z=None, sfx=True):
        super().__init__(x, y, w, w * 1.25, t_in, t_out, z, sfx)
        self.t_tear, self.day, self.month, self.wd, self.nd, self.nwd = t_tear, day, month, weekday, next_day, next_weekday

    def _page(self, c, res, w, h, day, wd, a, torn=False):
        c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), lin((0, -h / 2), (0, h / 2), [((252, 249, 240), a), ((238, 232, 218), a)]))
        c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h * 0.2), paint((176, 34, 28), a))
        draw_text(c, res, self.month, 0, -h / 2 + h * 0.135, h * 0.075, "cond", (252, 244, 232), a, 0.12, "center")
        draw_text(c, res, day, 0, h * 0.2, h * 0.46, "cond", (36, 30, 28), a, 0.0, "center")
        draw_text(c, res, wd, 0, h * 0.36, h * 0.07, "cond", (176, 34, 28), a, 0.2, "center")
        for k in range(3):
            c.drawLine(-w * 0.32, h * (0.41 + 0.025 * k), w * 0.32, h * (0.41 + 0.025 * k), paint((200, 190, 170), 0.6 * a, stroke=h * 0.004))
        if torn:
            zz = [(-w / 2 + w * k / 30, -h / 2 + (h * 0.012 if k % 2 else 0)) for k in range(31)]
            c.drawPath(poly(zz + [(w / 2, -h / 2 - h * 0.02), (-w / 2, -h / 2 - h * 0.02)]), paint((20, 18, 18), a))

    def draw(self, c, res, t):
        a = self.alpha(t)
        if a <= 0:
            return
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y)
        c.drawRect(skia.Rect.MakeXYWH(-w / 2 + 40, -h / 2 + 70, w, h), paint((0, 0, 0), 0.5 * a, blur=60))
        c.drawRect(skia.Rect.MakeXYWH(-w * 0.54, -h * 0.56, w * 1.08, h * 1.1), lin((0, -h / 2), (0, h / 2), [((70, 50, 34), a), ((48, 34, 22), a)]))   # backing board
        for k in range(10):                                                 # stacked page edges
            c.drawRect(skia.Rect.MakeXYWH(-w / 2 + k * 3, -h / 2 + 8 + k * 9, w, h), paint((226 - k * 6, 220 - k * 6, 204 - k * 6), a))
        self._page(c, res, w, h, self.nd, self.nwd, a)
        u = clamp((t - self.t_tear) / 1.8)
        if u < 1:
            c.save()
            if u > 0:
                e = ease_in_out(u)
                c.translate(w * 0.5 * e + math.sin(u * 9) * w * 0.05, h * 1.4 * e * e); c.rotate(28 * e + 10 * math.sin(u * 7))
                c.scale(1 - 0.25 * e, 1)
            self._page(c, res, w, h, self.day, self.wd, a * (1 - ease_in_out(clamp((u - 0.7) / 0.3))), torn=u > 0)
            c.restore()
        for k in range(7):                                                  # ring binding
            rx = -w * 0.36 + w * 0.72 * k / 6
            c.drawRoundRect(skia.Rect.MakeXYWH(rx - w * 0.012, -h / 2 - h * 0.05, w * 0.024, h * 0.085), w * 0.012, w * 0.012,
                            lin((rx - w * 0.012, 0), (rx + w * 0.012, 0), [((90, 90, 96), a), ((230, 230, 236), a), ((110, 110, 116), a)]))
        c.restore()

    def cues(self):
        return [("pop", self.t_in, 0.4, {}), ("snip", self.t_tear, 0.8, {}), ("slide", self.t_tear + 0.2, 0.5, {})] if self.sfx else []


class Tangle(_Base):
    """A tangled ball of red thread drawn on stroke by stroke, with one loose end running out straight."""
    z = 27

    def __init__(self, x, y, r, t_in, dur=2.5, t_out=None, z=None, sfx=True, seed=9):
        super().__init__(x, y, 2 * r, 2 * r, t_in, t_out, z, sfx)
        self.r, self.dur = r, dur
        rnd = random.Random(seed); pts = []
        ang, rr = 0.0, 0.3
        for k in range(900):
            ang += rnd.uniform(0.15, 0.55); rr += rnd.uniform(-0.09, 0.09); rr = min(1.0, max(0.25, rr))
            tilt = rnd.uniform(-0.6, 0.6); pts.append((math.cos(ang + tilt) * rr * r, math.sin(ang - tilt) * rr * r * 0.92))
        self.pts = pts

    def draw(self, c, res, t):
        a = self.alpha(t)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y)
        c.drawOval(skia.Rect.MakeXYWH(-self.r, self.r * 0.95, 2 * self.r, self.r * 0.22), paint((0, 0, 0), 0.5 * a, blur=40))
        u = clamp((t - self.t_in) / self.dur); n = max(3, int(len(self.pts) * ease_out_cubic(u)))
        p = skia.Path(); p.moveTo(*self.pts[0])
        for i in range(1, n - 1, 2):
            p.quadTo(*self.pts[i], *self.pts[i + 1])
        c.drawPath(p, paint((70, 10, 10), 0.6 * a, stroke=self.r * 0.035))
        c.drawPath(p, paint((196, 40, 34), 0.95 * a, stroke=self.r * 0.02))
        c.drawPath(p, paint((250, 140, 120), 0.35 * a, stroke=self.r * 0.006))
        if u > 0.8:                                                         # loose end, running out
            e = ease_out_cubic(clamp((u - 0.8) / 0.2))
            lx, ly = self.pts[n - 2]
            le = skia.Path(); le.moveTo(lx, ly); le.cubicTo(self.r * 0.9, self.r * 0.4, self.r * 1.3, self.r * 0.9, self.r * (1.3 + 1.2 * e), self.r * 1.0)
            c.drawPath(le, paint((196, 40, 34), a, stroke=self.r * 0.02))
        c.restore()

    def cues(self):
        return [("pencil", self.t_in, 0.5, {"dur": self.dur})] if self.sfx else []


class Panel(_Base):
    """A framed illustration plate (kind: path | terraces | tea | window) with a caption that lands at label_t."""
    z = 27

    def __init__(self, kind, x, y, w, h, t_in, label=None, label_t=None, rot=0.0, t_out=None, z=None, sfx=True, seed=2):
        super().__init__(x, y, w, h, t_in, t_out, z, sfx)
        self.kind, self.label, self.label_t, self.rot, self.seed = kind, label, label_t, rot, seed

    def draw(self, c, res, t):
        a = self.alpha(t)
        if a <= 0:
            return
        w, h = self.w, self.h
        lift = (1 - ease_out_cubic(ramp(t, self.t_in, 0.6))) * 160
        c.save(); c.translate(self.x, self.y + lift); c.rotate(self.rot)
        fr = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.drawRect(fr.makeOffset(34, 60), paint((0, 0, 0), 0.5 * a, blur=70))
        c.drawRect(fr.makeOutset(70, 70), paint((240, 232, 214), a))
        c.save(); c.clipRect(fr)
        getattr(self, "_" + self.kind)(c, res, t, w, h, a)
        c.restore()
        c.drawRect(fr, paint((40, 32, 26), 0.8 * a, stroke=10))
        if self.label and self.label_t is not None and t >= self.label_t:
            b = ease_out_back(clamp((t - self.label_t) / 0.45))
            c.save(); c.translate(0, h / 2 + 330); c.scale(b, b)
            draw_text(c, res, self.label, 0, 110, 300, "cond", (34, 28, 24), a, 0.12, "center")
            c.restore()
        c.restore()

    def _path(self, c, res, t, w, h, a):
        hz = -h * 0.08
        c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h / 2 + hz + h * 0.01), lin((0, -h / 2), (0, hz), [((120, 160, 196), a), ((250, 214, 160), a)]))
        c.drawCircle(w * 0.08, hz - h * 0.02, h * 0.3, rad(w * 0.08, hz - h * 0.02, h * 0.3, [((255, 240, 200), a), ((255, 214, 150), 0.4 * a), ((255, 200, 140), 0)]))
        rnd = random.Random(self.seed)
        for layer, (col, base) in enumerate((((96, 116, 110), 0.0), ((70, 96, 74), 0.04), ((52, 78, 52), 0.08))):
            pts = [(-w / 2, hz + h * base + h * 0.04)]
            for k in range(25):
                pts.append((-w / 2 + w * k / 24, hz + h * base - h * rnd.uniform(0.0, 0.07) * (1 if abs(k - 13) > 2 else 0.3)))
            pts += [(w / 2, h / 2), (-w / 2, h / 2)]
            c.drawPath(poly(pts), paint(col, a))
        c.drawRect(skia.Rect.MakeXYWH(-w / 2, hz + h * 0.09, w, h), lin((0, hz), (0, h / 2), [((88, 120, 60), a), ((44, 70, 34), a)]))
        vx = w * 0.08; road = poly([(vx - w * 0.01, hz + h * 0.09), (vx + w * 0.01, hz + h * 0.09), (w * 0.36, h / 2), (-w * 0.28, h / 2)])
        c.drawPath(road, lin((0, hz), (0, h / 2), [((214, 190, 150), a), ((150, 120, 84), a)]))
        for k in range(14):                                                 # stepping stones in perspective
            s = (k / 14) ** 1.7; yy = hz + h * 0.1 + (h / 2 - hz - h * 0.1) * s; sw = w * (0.03 + 0.24 * s)
            cxk = vx + (w * 0.04 - vx) * s + rnd.uniform(-0.2, 0.2) * sw
            c.drawOval(skia.Rect.MakeXYWH(cxk - sw / 2, yy - sw * 0.12, sw, sw * 0.26), paint((120, 104, 88), 0.8 * a))
            c.drawOval(skia.Rect.MakeXYWH(cxk - sw / 2, yy - sw * 0.14, sw * 0.9, sw * 0.18), paint((176, 160, 140), 0.5 * a))
        for k in range(260):                                                # grass blades
            s = rnd.random() ** 0.8; yy = hz + h * 0.1 + (h / 2 - hz) * s
            side = -1 if rnd.random() < 0.5 else 1
            xx = vx + side * (w * 0.03 + w * 0.36 * s) + side * rnd.uniform(0, w * 0.25)
            bl = h * (0.01 + 0.05 * s)
            c.drawLine(xx, yy, xx + rnd.uniform(-0.3, 0.3) * bl, yy - bl, paint((120 + rnd.randint(0, 50), 150 + rnd.randint(0, 40), 70), 0.8 * a, stroke=2 + 6 * s))
        for side in (-1, 1):                                                # trees
            for k in range(3):
                tx = side * w * (0.28 + 0.08 * k); ty = hz + h * 0.06 + k * h * 0.02; th = h * (0.14 - 0.02 * k)
                c.drawLine(tx, ty, tx, ty - th * 0.5, paint((60, 40, 26), a, stroke=w * 0.008))
                for j in range(5):
                    c.drawCircle(tx + rnd.uniform(-0.06, 0.06) * w, ty - th * (0.6 + 0.12 * j) + rnd.uniform(-10, 10), th * 0.22, paint((44 + 8 * j, 74 + 8 * j, 44), 0.95 * a))

    def _terraces(self, c, res, t, w, h, a):
        c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), lin((0, -h / 2), (0, 0), [((246, 196, 140), a), ((252, 232, 196), a)]))
        sy = -h * 0.18 - h * 0.04 * ease_out_cubic(ramp(t, self.t_in, 3.0))
        c.drawCircle(-w * 0.15, sy, h * 0.4, rad(-w * 0.15, sy, h * 0.4, [((255, 250, 220), a), ((255, 220, 160), 0.5 * a), ((255, 210, 150), 0)]))
        c.drawCircle(-w * 0.15, sy, h * 0.06, paint((255, 246, 214), a))
        for k in range(12):                                                 # rays
            an = math.pi * (1 + k / 11); c.drawLine(-w * 0.15 + math.cos(an) * h * 0.09, sy + math.sin(an) * h * 0.09, -w * 0.15 + math.cos(an) * h * 0.3, sy + math.sin(an) * h * 0.3, paint((255, 236, 190), 0.4 * a, stroke=8))
        c.drawPath(poly([(-w / 2, -h * 0.08), (-w * 0.2, -h * 0.17), (w * 0.1, -h * 0.1), (w * 0.35, -h * 0.2), (w / 2, -h * 0.13), (w / 2, 0), (-w / 2, 0)]), paint((150, 160, 150), 0.7 * a))
        rnd = random.Random(self.seed)
        for k in range(16):                                                 # terraces, back to front
            yb = -h * 0.08 + h * 0.6 * (k / 15) ** 1.25
            band = []
            for j in range(41):
                xx = -w / 2 + w * j / 40
                band.append((xx, yb + h * 0.03 * math.sin(xx / w * 5 + k * 0.7) - h * 0.02 * math.cos(xx / w * 3 + k)))
            g = 110 + 5 * k
            c.drawPath(poly(band + [(w / 2, h / 2), (-w / 2, h / 2)]), lin((0, yb - h * 0.03), (0, yb + h * 0.06), [((90, g + 40, 60), a), ((60, g, 40), a)]))
            c.drawPath(poly(band, False), paint((220, 236, 190), 0.55 * a, stroke=3 + k * 0.6))
            for j in range(int(6 + k * 2)):                                 # rice tufts
                xx = rnd.uniform(-w / 2, w / 2); yy = yb + h * 0.02 + rnd.uniform(0, h * 0.02)
                for q in (-1, 0, 1):
                    c.drawLine(xx, yy, xx + q * (4 + k), yy - (6 + 2 * k), paint((50, 100 + k * 4, 40), 0.7 * a, stroke=2 + k * 0.25))
        for k in range(3):                                                  # mist
            c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h * 0.02 + k * h * 0.1, w, h * 0.05), paint((255, 250, 240), 0.18 * a, blur=40))
        for k in range(4):                                                  # birds
            bx = w * (0.05 + 0.08 * k) + t * 40 % (w * 0.3); by = -h * (0.34 - 0.03 * k)
            bp = skia.Path(); bp.moveTo(bx - 40, by); bp.quadTo(bx - 20, by - 25, bx, by); bp.quadTo(bx + 20, by - 25, bx + 40, by)
            c.drawPath(bp, paint((70, 60, 60), 0.8 * a, stroke=6))

    def _tea(self, c, res, t, w, h, a):
        c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h * 0.62), lin((-w / 2, 0), (w / 2, 0), [((96, 70, 52), a), ((150, 112, 78), a)]))
        c.drawRect(skia.Rect.MakeXYWH(-w * 0.42, -h * 0.44, w * 0.38, h * 0.4), lin((0, -h * 0.44), (0, -h * 0.04), [((255, 236, 196), a), ((250, 214, 160), a)]))   # window
        c.drawLine(-w * 0.23, -h * 0.44, -w * 0.23, -h * 0.04, paint((90, 64, 44), a, stroke=18))
        c.drawLine(-w * 0.42, -h * 0.24, -w * 0.04, -h * 0.24, paint((90, 64, 44), a, stroke=18))
        c.drawRect(skia.Rect.MakeXYWH(-w / 2, h * 0.12, w, h * 0.38), lin((0, h * 0.12), (0, h / 2), [((176, 130, 84), a), ((110, 76, 46), a)]))   # table
        for k in range(8):
            c.drawLine(-w / 2, h * (0.15 + 0.045 * k), w / 2, h * (0.16 + 0.045 * k), paint((90, 60, 36), 0.3 * a, stroke=4))
        cx, cy = w * 0.05, h * 0.2
        c.drawOval(skia.Rect.MakeXYWH(cx - w * 0.36, cy + h * 0.05, w * 0.72, h * 0.12), paint((0, 0, 0), 0.35 * a, blur=30))
        c.drawOval(skia.Rect.MakeXYWH(cx - w * 0.33, cy + h * 0.03, w * 0.66, h * 0.11), lin((cx - w * 0.33, 0), (cx + w * 0.33, 0), [((210, 206, 200), a), ((252, 250, 246), a), ((190, 186, 180), a)]))   # saucer
        cup = skia.Path(); cup.moveTo(cx - w * 0.22, cy - h * 0.16); cup.cubicTo(cx - w * 0.22, cy + h * 0.02, cx - w * 0.12, cy + h * 0.09, cx, cy + h * 0.09)
        cup.cubicTo(cx + w * 0.12, cy + h * 0.09, cx + w * 0.22, cy + h * 0.02, cx + w * 0.22, cy - h * 0.16); cup.close()
        c.drawPath(cup, lin((cx - w * 0.22, 0), (cx + w * 0.22, 0), [((200, 196, 190), a), ((252, 250, 246), a), ((246, 244, 240), a), ((170, 166, 160), a)], [0, 0.3, 0.6, 1]))
        hd = skia.Path(); hd.moveTo(cx + w * 0.2, cy - h * 0.12); hd.cubicTo(cx + w * 0.36, cy - h * 0.14, cx + w * 0.34, cy + h * 0.02, cx + w * 0.17, cy - h * 0.01)
        c.drawPath(hd, paint((226, 222, 216), a, stroke=w * 0.028))
        c.drawOval(skia.Rect.MakeXYWH(cx - w * 0.22, cy - h * 0.19, w * 0.44, h * 0.06), paint((236, 232, 226), a))
        c.drawOval(skia.Rect.MakeXYWH(cx - w * 0.2, cy - h * 0.183, w * 0.4, h * 0.046), lin((0, cy - h * 0.18), (0, cy - h * 0.14), [((150, 84, 30), a), ((96, 50, 18), a)]))
        c.drawOval(skia.Rect.MakeXYWH(cx - w * 0.12, cy - h * 0.18, w * 0.1, h * 0.012), paint((255, 230, 190), 0.6 * a))
        for k in range(4):                                                  # steam
            sp = skia.Path(); x0 = cx - w * 0.1 + k * w * 0.065; y0 = cy - h * 0.2
            sp.moveTo(x0, y0)
            for j in range(1, 13):
                sp.lineTo(x0 + w * 0.04 * math.sin(j * 0.7 + t * 2.2 + k * 1.3), y0 - h * 0.035 * j)
            c.drawPath(sp, paint((255, 252, 246), 0.28 * a, stroke=w * 0.02, blur=10))

    def _window(self, c, res, t, w, h, a):
        c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), lin((0, -h / 2), (0, h / 2), [((70, 54, 44), a), ((40, 30, 24), a)]))   # dim room
        wx, wy, ww, wh = -w * 0.3, -h * 0.42, w * 0.6, h * 0.5
        c.drawRect(skia.Rect.MakeXYWH(wx, wy, ww, wh), lin((0, wy), (0, wy + wh), [((176, 214, 240), a), ((255, 236, 200), a)]))
        c.drawCircle(wx + ww * 0.7, wy + wh * 0.82, wh * 0.5, rad(wx + ww * 0.7, wy + wh * 0.82, wh * 0.5, [((255, 248, 220), a), ((255, 220, 160), 0.3 * a), ((255, 220, 160), 0)]))
        for k in range(5):                                                  # distant roofs
            rx = wx + ww * k / 4; ry = wy + wh * 0.84
            c.drawPath(poly([(rx - ww * 0.12, wy + wh), (rx - ww * 0.12, ry), (rx, ry - wh * 0.08), (rx + ww * 0.12, ry), (rx + ww * 0.12, wy + wh)]), paint((110, 90, 90), 0.8 * a))
        for k in range(1, 3):
            c.drawLine(wx + ww * k / 3, wy, wx + ww * k / 3, wy + wh, paint((236, 226, 210), a, stroke=w * 0.014))
        c.drawLine(wx, wy + wh * 0.45, wx + ww, wy + wh * 0.45, paint((236, 226, 210), a, stroke=w * 0.014))
        c.drawRect(skia.Rect.MakeXYWH(wx, wy, ww, wh), paint((236, 226, 210), a, stroke=w * 0.03))
        for side in (-1, 1):                                                # curtains with folds
            x0 = wx - w * 0.06 if side < 0 else wx + ww - w * 0.08
            for k in range(6):
                cxk = x0 + k * w * 0.025
                c.drawRect(skia.Rect.MakeXYWH(cxk, -h / 2, w * 0.026, h * 0.72), lin((cxk, 0), (cxk + w * 0.026, 0), [((200, 170, 140), a), ((244, 224, 196), a), ((180, 150, 120), a)]))
        beam = poly([(wx + ww * 0.05, wy + wh), (wx + ww * 0.95, wy + wh), (w * 0.5, h / 2), (-w * 0.05, h / 2)])
        c.drawPath(beam, lin((0, wy + wh), (0, h / 2), [((255, 236, 190), 0.4 * a), ((255, 236, 190), 0.05 * a)]))
        c.drawRect(skia.Rect.MakeXYWH(-w / 2, h * 0.26, w, h * 0.24), lin((0, h * 0.26), (0, h / 2), [((150, 110, 72), a), ((92, 64, 40), a)]))
        rnd = random.Random(self.seed)
        for k in range(60):                                                 # dust in the beam
            px = rnd.uniform(-0.1, 0.4) * w + 30 * math.sin(t * 0.6 + k); py = rnd.uniform(0.1, 0.45) * h - (t * 20 + k * 37) % (h * 0.3)
            c.drawCircle(px, py, rnd.uniform(3, 8), paint((255, 244, 214), rnd.uniform(0.3, 0.8) * a))


class CityNight(_Base):
    """Night skyline: layered towers, hundreds of windows switching on, a crescent moon, blinking roof lights."""
    z = 26

    def __init__(self, x, y, w, h, t_in, t_on=2.0, t_out=None, z=None, sfx=True, seed=7):
        super().__init__(x, y, w, h, t_in, t_out, z, sfx)
        self.t_on, self.seed = t_on, seed
        rnd = random.Random(seed); self.bld = []
        for layer in range(3):
            xx = -w / 2
            while xx < w / 2:
                bw = rnd.uniform(0.05, 0.11) * w; bh = rnd.uniform(0.25, 0.75 - 0.15 * layer) * h
                self.bld.append((layer, xx, bw, bh, rnd.random())); xx += bw + rnd.uniform(0, 0.012) * w

    def draw(self, c, res, t):
        a = self.alpha(t)
        if a <= 0:
            return
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y)
        fr = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.drawRect(fr.makeOffset(30, 60), paint((0, 0, 0), 0.5 * a, blur=70))
        c.drawRect(fr.makeOutset(70, 70), paint((240, 232, 214), a))
        c.save(); c.clipRect(fr)
        c.drawRect(fr, lin((0, -h / 2), (0, h / 2), [((14, 18, 44), a), ((44, 40, 80), a), ((120, 70, 80), a)], [0, 0.7, 1]))
        rnd = random.Random(self.seed + 1)
        for _ in range(120):
            c.drawCircle(rnd.uniform(-w / 2, w / 2), rnd.uniform(-h / 2, 0), rnd.uniform(2, 6), paint((255, 255, 240), rnd.uniform(0.3, 0.9) * a))
        mx, my = w * 0.3, -h * 0.3
        c.drawCircle(mx, my, h * 0.07, paint((250, 240, 210), a))
        c.drawCircle(mx + h * 0.03, my - h * 0.015, h * 0.065, paint((22, 26, 56), a))
        on = clamp((t - self.t_in) / self.t_on)
        wr = random.Random(self.seed + 2)
        for layer, bx, bw, bh, seedv in self.bld:
            sh = (30 + 22 * layer, 30 + 20 * layer, 50 + 24 * layer)
            top = h / 2 - bh
            c.drawRect(skia.Rect.MakeXYWH(bx, top, bw, bh), lin((bx, 0), (bx + bw, 0), [(sh, a), (tuple(v + 18 for v in sh), a)]))
            if seedv > 0.6:
                c.drawLine(bx + bw / 2, top, bx + bw / 2, top - h * 0.05, paint(sh, a, stroke=8))
                if math.sin(t * 4 + seedv * 9) > 0:
                    c.drawCircle(bx + bw / 2, top - h * 0.05, 10, paint((255, 60, 50), a))
            if layer == 0:
                continue
            cols, rows = max(2, int(bw / (w * 0.016))), int(bh / (h * 0.03))
            for r in range(rows):
                for q in range(cols):
                    lit = wr.random()
                    if lit < 0.55 and lit < on * 0.6:
                        wx = bx + bw * (q + 0.25) / cols; wy = top + h * 0.03 * (r + 0.3)
                        c.drawRect(skia.Rect.MakeXYWH(wx, wy, bw / cols * 0.5, h * 0.014), paint((255, 214 - int(lit * 80), 130), (0.6 + 0.4 * lit) * a))
        c.drawRect(skia.Rect.MakeXYWH(-w / 2, h * 0.4, w, h * 0.1), lin((0, h * 0.4), (0, h / 2), [((255, 170, 90), 0.0), ((255, 170, 90), 0.25 * a)]))
        c.restore(); c.restore()


class PrayerMat(_Base):
    """Sajadah with border bands, a mihrab arch and geometric stars, fringe at both ends, and a tasbih (33 shaded beads
    + tassel) lying across it, in a soft pool of light."""
    z = 26

    def __init__(self, x, y, w, t_in, rot=-4.0, t_out=None, z=None, sfx=True, seed=12):
        super().__init__(x, y, w, w * 1.62, t_in, t_out, z, sfx)
        self.rot, self.seed = rot, seed

    def draw(self, c, res, t):
        a = self.alpha(t)
        if a <= 0:
            return
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y)
        c.drawCircle(0, 0, h * 0.85, rad(0, 0, h * 0.85, [((255, 226, 170), 0.35 * a), ((255, 210, 150), 0.1 * a), ((0, 0, 0), 0)], [0, 0.5, 1]))
        c.rotate(self.rot)
        fr = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.drawRect(fr.makeOffset(30, 50), paint((0, 0, 0), 0.5 * a, blur=60))
        c.drawRect(fr, paint((120, 22, 30), a))
        for k, (inset, col, sw) in enumerate(((0.03, (214, 170, 80), 0.025), (0.075, (30, 60, 70), 0.04), (0.13, (214, 170, 80), 0.012))):
            c.drawRect(fr.makeInset(w * inset, w * inset), paint(col, a, stroke=w * sw))
        for side in (-1, 1):                                                # zig-zag border motif
            pts = [(side * (w / 2 - w * 0.075) + (w * 0.018 if k % 2 else -w * 0.018), -h / 2 + w * 0.1 + k * (h - w * 0.2) / 40) for k in range(41)]
            c.drawPath(poly(pts, False), paint((236, 210, 150), 0.8 * a, stroke=w * 0.008))
        aw, top = w * 0.32, -h * 0.3                                        # mihrab arch
        arch = skia.Path(); arch.moveTo(-aw, h * 0.3); arch.lineTo(-aw, top + aw * 0.5)
        arch.cubicTo(-aw, top - aw * 0.3, -aw * 0.25, top - aw * 0.5, 0, top - aw * 1.05)
        arch.cubicTo(aw * 0.25, top - aw * 0.5, aw, top - aw * 0.3, aw, top + aw * 0.5); arch.lineTo(aw, h * 0.3); arch.close()
        c.drawPath(arch, paint((150, 30, 40), a))
        c.drawPath(arch, paint((226, 186, 100), a, stroke=w * 0.012))
        lamp_y = top + aw * 0.4
        c.drawLine(0, top - aw * 0.6, 0, lamp_y - w * 0.05, paint((226, 186, 100), a, stroke=w * 0.006))
        c.drawPath(poly([(-w * 0.04, lamp_y - w * 0.05), (w * 0.04, lamp_y - w * 0.05), (w * 0.025, lamp_y + w * 0.04), (-w * 0.025, lamp_y + w * 0.04)]), paint((236, 200, 110), a))
        def star(cx, cy, r, col, al):
            pts = []
            for k in range(16):
                rr = r if k % 2 == 0 else r * 0.55
                an = math.pi * k / 8
                pts.append((cx + math.cos(an) * rr, cy + math.sin(an) * rr))
            c.drawPath(poly(pts), paint(col, al))
        for j in range(4):
            for q in range(3):
                sx = -aw * 0.6 + aw * 0.6 * q; sy = top + aw * 0.95 + j * (h * 0.13)
                star(sx, sy, w * 0.05, (226, 186, 100), 0.85 * a); star(sx, sy, w * 0.022, (30, 60, 70), a)
        for side in (-1, 1):                                                # fringe
            y0 = side * h / 2
            for k in range(36):
                fx = -w / 2 + w * (k + 0.5) / 36
                c.drawLine(fx, y0, fx + 6 * math.sin(k), y0 + side * w * 0.07, paint((240, 226, 196), a, stroke=w * 0.006))
        # tasbih: 33 beads along a loop, a separator bead and tassel
        ox, oy = w * 0.05, h * 0.28
        beads = []
        for k in range(33):
            an = 2 * math.pi * k / 33
            beads.append((ox + math.cos(an) * w * 0.26 + w * 0.03 * math.sin(an * 3), oy + math.sin(an) * w * 0.16))
        c.drawPath(poly(beads), paint((60, 30, 20), 0.6 * a, stroke=w * 0.004))
        for bx, by in beads:
            br = w * 0.024
            c.drawCircle(bx + br * 0.25, by + br * 0.35, br, paint((0, 0, 0), 0.35 * a, blur=6))
            c.drawCircle(bx, by, br, rad(bx - br * 0.35, by - br * 0.35, br * 1.6, [((214, 160, 100), a), ((120, 66, 30), a), ((60, 30, 14), a)], [0, 0.55, 1]))
            c.drawCircle(bx - br * 0.35, by - br * 0.4, br * 0.25, paint((255, 236, 210), 0.6 * a))
        tx, ty = ox + w * 0.29, oy
        c.drawLine(tx, ty, tx + w * 0.08, ty + w * 0.1, paint((60, 30, 20), a, stroke=w * 0.005))
        c.drawCircle(tx + w * 0.08, ty + w * 0.1, w * 0.03, paint((140, 80, 40), a))
        for k in range(14):
            c.drawLine(tx + w * 0.08, ty + w * 0.12, tx + w * 0.08 + (k - 7) * w * 0.004, ty + w * 0.24, paint((176, 120, 60), a, stroke=w * 0.004))
        c.restore()
