import numpy as np, soundfile as sf, json
from scipy import signal
SR = 44100
import json as _j, os as _os
WARP = _j.load(open('audio/warp.json')) if _os.path.exists('audio/warp.json') else None
def toNew(x):
    if not WARP: return x
    A = WARP['anchors']
    if x <= A[0][0]: return x - A[0][0] + A[0][1]
    for i in range(len(A) - 1):
        if x <= A[i + 1][0]: k = (x - A[i][0]) / (A[i + 1][0] - A[i][0]); return A[i][1] + k * (A[i + 1][1] - A[i][1])
    return x - A[-1][0] + A[-1][1]
DUR = WARP['new_end'] + 1.2
N = int(DUR * SR)
rng = np.random.default_rng(3)
def T(n): return np.arange(n) / SR
def env(n, a=.005, d=.2, curve=4):
    t = T(n); e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) * curve / max(d, 1e-4)); return e
RAW = False
def place(buf, x, at, g=1.0):
    i = int((at if RAW else toNew(at)) * SR); j = min(len(buf), i + len(x))
    if i < 0 or i >= len(buf): return
    buf[i:j] += x[:j - i] * g
def bp(x, lo, hi, order=2):
    b, a = signal.butter(order, [lo / (SR / 2), min(hi / (SR / 2), .99)], 'band'); return signal.lfilter(b, a, x)
def lp(x, f, order=2):
    b, a = signal.butter(order, f / (SR / 2), 'low'); return signal.lfilter(b, a, x)
def hp(x, f, order=2):
    b, a = signal.butter(order, f / (SR / 2), 'high'); return signal.lfilter(b, a, x)

# ---------------- SFX ----------------
def whoosh(dur=.35, up=True):
    n = int(dur * SR); x = rng.standard_normal(n); t = T(n)
    lo, hi = bp(x, 250, 1200), bp(x, 1500, 6000); k = np.linspace(0, 1, n) if up else np.linspace(1, 0, n)
    e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    return (lo * (1 - k) + hi * k) * e * 1.6
def thud(f0=70, dur=.35, g=1):
    n = int(dur * SR); t = T(n); f = f0 * (1 + 1.5 * np.exp(-t * 30))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 12)
    x += lp(rng.standard_normal(n), 900) * np.exp(-t * 40) * .6
    return x * g
def clang(f0=520, dur=1.0):
    n = int(dur * SR); t = T(n); x = np.zeros(n)
    for k, (r, a, d) in enumerate([(1, 1, 5), (2.76, .6, 7), (5.4, .4, 10), (8.9, .25, 14), (1.5, .5, 6)]):
        x += a * np.sin(2 * np.pi * f0 * r * t + k) * np.exp(-t * d)
    x += hp(rng.standard_normal(n), 2000) * np.exp(-t * 60) * .8
    return x * .5 + thud(90, dur, .7)[:n]
def pluck(f, dur=.5, bright=.5):
    n = int(dur * SR); p = int(SR / f); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = bright * buf[i % p] + (1 - bright) * .5 * (buf[i % p] + buf[(i + 1) % p]) * .996 if False else .5 * (buf[i % p] + buf[(i + 1) % p]) * .995
    return out
def chime(f=1760, dur=.8):
    n = int(dur * SR); t = T(n)
    return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.01 * t) + .3 * np.sin(2 * np.pi * f * 3 * t)) * np.exp(-t * 6) * np.minimum(1, t / .003) * .5
def sparkle_sfx():
    out = np.zeros(int(.7 * SR))
    for i, f in enumerate([2093, 2637, 3136, 4186]): place(out, chime(f, .5) * .5, i * .05)
    return out
def tick(): n = int(.04 * SR); t = T(n); return hp(rng.standard_normal(n), 3000) * np.exp(-t * 200) * .8 + np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 150) * .4
def pop(f=600):
    n = int(.12 * SR); t = T(n); fr = f * (1 + 2 * t * 10); return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 40)
def boing(f=220, dur=.5):
    n = int(dur * SR); t = T(n); fr = f * (1 + .35 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 3)) * (1 + t)
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 5) * .6
def tweet():
    out = np.zeros(int(1.2 * SR))
    for i in range(4):
        n = int(.1 * SR); t = T(n); fr = 3200 + 900 * np.sin(2 * np.pi * 30 * t)
        place(out, np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.sin(np.pi * t / .1) * .25, i * .25)
    return out
def scribble(dur=.18):
    n = int(dur * SR); t = T(n); return bp(rng.standard_normal(n), 1500, 6000) * (0.5 + .5 * np.sin(2 * np.pi * 30 * t)) * np.sin(np.pi * t / dur) * .5
def riser(dur=2.8):
    n = int(dur * SR); t = T(n); f = 200 * (2 ** (t / dur * 2.5))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * .3 + bp(rng.standard_normal(n), 800, 5000) * .3 * (t / dur)
    return x * (t / dur) ** 2
def waves(dur):
    n = int(dur * SR); t = T(n); x = lp(rng.standard_normal(n), 700, 2)
    return x * (0.5 + .5 * np.sin(2 * np.pi * t / 4.5) ** 2) * .5
def heartbeat():
    out = np.zeros(int(.8 * SR)); place(out, thud(55, .3, .8), 0); place(out, thud(50, .3, .6), .22); return out


sfx = np.zeros(N)
R = np.random.default_rng(9)
def beep(f=880, dur=.12):
    n = int(dur * SR); t = T(n); return np.sign(np.sin(2 * np.pi * f * t)) * .3 * np.minimum(1, t / .005) * np.minimum(1, (dur - t) / .01)
for w in [3.62, 9.3, 12.0, 15.13, 19.3, 23.6, 28.5, 32.95, 36.75, 41.4, 44.95, 49.85]: place(sfx, whoosh(.36), w - .22, .35)
# A hook: cells burst out
place(sfx, boing(300, .4), 1.95, .4); place(sfx, sparkle_sfx(), 2.1, .3)
for i in range(26): place(sfx, pop(450 + R.random() * 700), 1.95 + i * .045, .22)
# B: counter appears, cells pop out of the phone
place(sfx, pop(900), 4.6, .45); place(sfx, chime(1568, .6), 4.62, .25)
for i in range(22): place(sfx, pop(500 + R.random() * 600), 6.62 + i * .07, .2)
# C: dive into the bone
place(sfx, riser(toNew(9.3) - toNew(8.2)), 8.2, .45); place(sfx, chime(2093, .7), 8.4, .25)
# D1: lid lifts, factory pops up, label
place(sfx, whoosh(.5), 9.8, .3); place(sfx, thud(70, .4, .6), 10.3); place(sfx, boing(260, .4), 10.35, .4); place(sfx, sparkle_sfx(), 11.0, .3)
# D2: three bones light up
for k, (tt, f) in enumerate([(12.55, 1319), (13.48, 1568), (14.59, 2093)]): place(sfx, chime(f, .9), tt, .45); place(sfx, pop(700), tt, .3)
# E: divisions, day/night, open 24h
for k in range(4): place(sfx, pop(380 + k * 40), 15.13 + .35 + k * 1.05 + .45, .5); place(sfx, boing(420, .3), 15.13 + .35 + k * 1.05 + .5, .2)
place(sfx, whoosh(.6), 17.45, .3); place(sfx, whoosh(.6, False), 17.9, .3)
place(sfx, boing(320, .4), 18.58, .45); place(sfx, chime(1760, .6), 18.6, .25)
# F1: oxygen drops -> alarm -> kidney shouts, letter flies
place(sfx, whoosh(.8, False), 19.65, .3)
for i in range(6): place(sfx, beep(880 if i % 2 == 0 else 660), 20.35 + i * .18, .22)
place(sfx, boing(250, .4), 21.04, .4); place(sfx, whoosh(.5), 21.7, .4)
# F2: letter lands, factory overdrive
place(sfx, thud(55, .5, .9), 22.57); place(sfx, clang(420, .8), 22.57, .45); place(sfx, sparkle_sfx(), 22.6, .3)
for i in range(22): place(sfx, pop(450 + R.random() * 700), 22.62 + i * .04, .2)
# G: calendar pages, haemoglobin pouring, oxygen hooks on
for k in range(7): place(sfx, scribble(.12), 23.75 + k * .165, .35)
place(sfx, chime(1046, .8), 24.29, .3)
for i in range(30): place(sfx, tick(), 25.75 + i * .05 + R.random() * .02, .18)
place(sfx, chime(1319, .9), 26.45, .3); place(sfx, sparkle_sfx(), 27.5, .35)
# H: cap drops, tension, nucleus ejected
place(sfx, boing(350, .4), 29.95, .45); place(sfx, sparkle_sfx(), 29.7, .3)
place(sfx, riser(toNew(32.05) - toNew(30.9)), 30.9, .5); place(sfx, thud(50, .6, 1.0), 32.05); place(sfx, pop(300), 32.05, .7); place(sfx, whoosh(.5), 32.1, .4); place(sfx, boing(500, .5), 32.15, .3)
# I: relief, oxygen pours in, 1 billion
place(sfx, boing(180, .6), 33.1, .3)
for i in range(24): place(sfx, pop(1000 + R.random() * 800), 34.25 + i * .09, .14)
place(sfx, sparkle_sfx(), 35.36, .45); place(sfx, chime(2093, 1.0), 35.36, .3)
# J: donut, jiggle, squeeze
place(sfx, pop(600), 37.45, .45); place(sfx, boing(240, .7), 38.5, .5); place(sfx, boing(600, .5), 39.95, .35); place(sfx, pop(800), 40.75, .5)
# K: heartbeat laps, day counter
for k in range(4): place(sfx, heartbeat(), 41.45 + k * .9, .45)
for i in range(27): place(sfx, tick(), 43.2 + i * .05, .3)
place(sfx, chime(1568, .9), 44.56, .4)
# L: shuffle, net, iron, rebirth
for i in range(5): place(sfx, thud(160, .07, .25), 45.0 + i * .26)
place(sfx, whoosh(.4), 46.25, .4); place(sfx, thud(70, .35, .7), 46.6); place(sfx, boing(280, .4), 46.65, .3)
place(sfx, pop(700), 47.55, .5); place(sfx, whoosh(1.2), 47.6, .3); place(sfx, sparkle_sfx(), 49.15, .45)
# M: over 100 million
for i in range(50): place(sfx, pop(450 + R.random() * 800), 50.15 + i * .07, .13)
place(sfx, riser(toNew(52.97) - toNew(51.95)), 51.95, .4); place(sfx, chime(2093, 1.0), 52.97, .4); place(sfx, sparkle_sfx(), 53.0, .4)
# N: trophy, confetti, button
place(sfx, sparkle_sfx(), 55.0, .45); place(sfx, boing(330, .4), 55.05, .35)
for i in range(16): place(sfx, pop(900 + R.random() * 900), 55.1 + i * .06, .12)

# ---------------- music ----------------
def midi(m): return 440 * 2 ** ((m - 69) / 12)
def saw_pad(f, dur, g=.2):
    n = int(dur * SR); t = T(n); vib = 1 + .004 * np.sin(2 * np.pi * 5.5 * t)
    ph = np.cumsum(f * vib) / SR; x = 2 * (ph % 1) - 1 + .6 * (2 * ((ph * 1.005) % 1) - 1)
    x = lp(x, 1400); e = np.minimum(1, t / .06) * np.minimum(1, (dur - t) / .08)
    return x * e * g
mel = [62, 65, 69, 67, 65, 64, 62, 64, 65, 64, 62, 61, 62, 65, 69, 72, 70, 69, 67, 65, 64, 62, 61, 62]  # 24 eighths = 4 bars of 6/8
chords = [(50, 57, 62, 65), (48, 55, 60, 64), (46, 53, 58, 62), (45, 52, 57, 61)]
plk_cache = {}
def plk(m, dur):
    k = (m, round(dur, 2))
    if k not in plk_cache: plk_cache[k] = pluck(midi(m), dur)
    return plk_cache[k]
music = np.zeros(N)
def jig(t0, t1, g=1.0, mel_on=True, bass_on=True, pad_on=True, drum=True, mel_g=.55):
    t = t0; i = 0
    while t < t1:
        bar = (i // 6) % 4; ch = chords[bar]
        if bass_on and i % 6 == 0: place(music, plk(ch[0] - 12, E8 * 6) * .7, t, g)
        if pad_on and i % 6 == 0:
            for m in ch[1:]: place(music, saw_pad(midi(m), min(E8 * 6, t1 - t)), t, g * .25)
        if mel_on and i % 3 == 0: place(music, plk(mel[i % 24], E8 * 3) * .8, t, g * mel_g)
        # light percussion: frame drum on 1 and 4
        if drum and i % 6 == 0: place(music, thud(100, .12, .15), t, g)
        t += E8; i += 1
def drone(t0, t1, g=1.0):
    n = int((t1 - t0) * SR); t = T(n)
    x = (np.sin(2 * np.pi * 73.4 * t) + .5 * np.sin(2 * np.pi * 110 * t + 1) + .3 * np.sin(2 * np.pi * 146.8 * t * 1.003)) * (0.7 + .3 * np.sin(2 * np.pi * .3 * t))
    x *= np.minimum(1, t / .4) * np.minimum(1, (t1 - t0 - t) / .4)
    place(music, x * .25, t0, g)
# ---- whimsical comedic underscore (replaces jig) ----
music = np.zeros(N)
BEAT = 60 / 100
def pizz(m, dur=.45, g=1.0):
    k = ('pz', m, round(dur, 2))
    if k not in plk_cache:
        x = pluck(midi(m), dur); n = len(x); t = T(n)
        x = bp(x, 180, 3500) * np.exp(-t * 7) + bp(rng.standard_normal(n), 1500, 5000) * np.exp(-t * 300) * .15
        plk_cache[k] = x / (np.max(np.abs(x)) + 1e-9)
    return plk_cache[k] * g
def glock(m, dur=1.2, g=1.0):
    n = int(dur * SR); t = T(n); f = midi(m)
    x = (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6) + .15 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 12))
    return x * np.exp(-t * 3.5) * np.minimum(1, t / .002) * .5 * g
def reed(m, dur=.22, g=1.0):
    n = int(dur * SR); t = T(n); f = midi(m); ph = (f * t) % 1
    x = lp(np.sign(np.sin(2 * np.pi * ph)) * .6 + (2 * ph - 1) * .4, 900)
    return x * np.minimum(1, t / .015) * np.exp(-t * 6) * np.minimum(1, (dur - t) / .03) * .5 * g
def strings(ms, dur, g=1.0):
    n = int(dur * SR); t = T(n); x = np.zeros(n)
    for m in ms:
        for d in (-.004, 0, .005):
            ph = np.cumsum(midi(m) * (1 + d) * (1 + .003 * np.sin(2 * np.pi * 5 * t))) / SR; x += 2 * (ph % 1) - 1
    x = lp(x / (len(ms) * 3), 1100); e = np.minimum(1, t / .5) * np.minimum(1, (dur - t) / .5)
    return x * e * g
# progressions (root, chord tones) in midi
DM = [(38, (62, 65, 69)), (43, (62, 67, 71)), (38, (62, 65, 69)), (45, (61, 64, 67))]   # Dm G Dm A7
DMAJ = [(38, (62, 66, 69)), (43, (62, 67, 71)), (45, (61, 64, 69)), (38, (62, 66, 69))]  # D G A D
motif = [(0, 74), (.5, 77), (1, 81), (2, 79), (2.5, 77), (3, 76)]  # glock line over 1 bar
def playful(t0, t1, prog, g=1.0, glock_on=True, stabs=True):
    t = t0; bar = 0
    while t < t1 - .05:
        root, ch = prog[bar % 4]
        place(music, pizz(root, .5, .9), t, g); place(music, pizz(root + 7, .5, .7), t + 2 * BEAT, g)
        if stabs:
            for bt in (1, 3): 
                for m in ch: place(music, pizz(m - 12, .3, .28), t + bt * BEAT, g)
        if glock_on and bar % 2 == 0:
            for (bt, m) in motif:
                mm = m if prog is DM else m + (1 if m % 12 in (5,) else 0)
                if t + bt * BEAT < t1: place(music, glock(mm, 1.0, .35), t + bt * BEAT, g)
        t += 4 * BEAT; bar += 1
def sneak(t0, t1, g=1.0):
    steps = [38, 38, 41, 40, 39, 38, 36, 37]
    t = t0; i = 0
    while t < t1 - .05:
        place(music, reed(steps[i % 8] + 12, .2, .8), t, g); place(music, pizz(steps[i % 8], .35, .6), t, g)
        t += BEAT * (1 if i % 2 == 0 else 1); i += 1

music = np.zeros(N)
RAW = True
n_ = toNew
playful(0, n_(8.2), DMAJ, .8, glock_on=False)
place(music, strings((50, 57, 62, 66), 1.3, .4), n_(8.2))
playful(n_(9.3), n_(19.3), DMAJ, .8)
playful(n_(19.3), n_(22.35), DM, .7, glock_on=False)
place(music, strings((50, 57, 62, 65), 3.0, .3), n_(19.3))
playful(n_(22.5), n_(30.9), DMAJ, .85)
place(music, strings((50, 56, 62), 1.2, .45), n_(30.9))
playful(n_(32.2), n_(45.0), DMAJ, .85)
playful(n_(45.0), n_(47.6), DM, .55, glock_on=False, stabs=False)
playful(n_(47.6), n_(57.2), DMAJ, .9)
place(music, strings((50, 57, 62, 66), 1.6, .5), n_(57.15))
for m in (62, 66, 69, 74): place(music, pizz(m - 12, .8, .5), n_(57.2)); place(music, glock(m + 12, 1.3, .25), n_(57.2))
RAW = False
music = lp(music, 6000)

# ---------------- VO + mix ----------------
vo, vsr = sf.read('audio/vo.wav')
if vo.ndim > 1: vo = vo.mean(1)
vo = signal.resample_poly(vo, SR, vsr)
vo = hp(vo, 90)
# gentle compression
envv = np.abs(signal.hilbert(vo)); envv = lp(envv, 20)
gain = np.where(envv > .15, (.15 / np.maximum(envv, 1e-6)) ** .4, 1.0); vo = vo * gain
vo = vo / np.max(np.abs(vo)) * .9
VO = np.zeros(N); VO[:min(N, len(vo))] = vo[:N]
# duck music under VO
venv = lp(np.abs(VO), 6); vtrack = np.clip(venv / .05, 0, 1)
duck = 1 - .55 * vtrack
mixL = VO * 1.0 + music * .22 * duck + sfx * .7
mixR = mixL.copy()
out = np.stack([mixL, mixR], 1)
fade = np.ones(N); fl = int(.5 * SR); fade[-fl:] = np.linspace(1, 0, fl); out *= fade[:, None]
pk = np.max(np.abs(out)); out = out / pk * .89
sf.write('audio/mix.wav', out, SR)
print('done', out.shape, 'rms dB', 20 * np.log10(np.sqrt(np.mean(out ** 2))))
