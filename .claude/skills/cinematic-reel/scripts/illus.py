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
