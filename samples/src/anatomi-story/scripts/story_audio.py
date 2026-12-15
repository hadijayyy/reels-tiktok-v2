# Sound bed for the test reel: ambient pad, heartbeats on the same beat times as the picture,
# an inhale whoosh, a riser into "lawan" and an impact on it. Mixed under the voice.
import sys, json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
vo_path, out, DUR, T_LAWAN = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
SR = 48000; N = int(DUR * SR); t = np.arange(N) / SR
rng = np.random.default_rng(7)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def env(a, b, x): return np.clip((x - a) / (b - a), 0, 1)
mix = np.zeros((N, 2))
def add(sig, at, gain=1.0, pan=0.0):
    i = int(at * SR); n = min(len(sig), N - i)
    if n <= 0: return
    mix[i:i + n, 0] += sig[:n] * gain * (1 - pan) ; mix[i:i + n, 1] += sig[:n] * gain * (1 + pan)
# pad: A minor-ish drone with slow movement, swelling into the turn
pad = sum(np.sin(2 * np.pi * f * t + 0.3 * np.sin(2 * np.pi * 0.07 * t * (k + 1))) * a for k, (f, a) in enumerate([(55, .5), (82.4, .3), (110, .25), (130.8, .15), (164.8, .1)]))
pad = lp(pad + 0.15 * lp(rng.standard_normal(N), 400), 900)
pad *= (0.35 + 0.65 * env(12.4, 16.4, t)) * env(0, 1.5, t) * (1 - 0.85 * env(T_LAWAN, T_LAWAN + .05, t)) + 0.5 * env(T_LAWAN + .3, DUR, t) * 0
add(pad, 0, 0.05); add(pad, 0, 0.05, 0)
# heartbeat: lub-dub
def thump(f=52, dec=14, n=.35):
    x = np.arange(int(n * SR)) / SR
    s = np.sin(2 * np.pi * (f + 30 * np.exp(-x * 40)) * x) * np.exp(-x * dec)
    return lp(s + 0.15 * lp(rng.standard_normal(len(x)), 180) * np.exp(-x * 30), 220)
BEATS = [(b, .025) for b in np.arange(.4, 12.4, .95)] + [(12.75, .045), (13.45, .05), (14.15, .055), (14.8, .065), (15.4, .075), (15.95, .085)]
for b, a in BEATS:
    g = (a / .085) ** 1.2 * (0.55 if b < 12.4 else 1.0)
    add(thump(), b, 0.55 * g); add(thump(60, 18, .25), b + .2, 0.35 * g)
# inhale whoosh as Oksi enters the nose
n = int(1.3 * SR); x = np.arange(n) / SR
wh = bp(rng.standard_normal(n), 500, 3500) * np.sin(np.pi * x / 1.3) ** 2
add(wh, 2.9, 0.06)
# riser into "lawan"
a0 = 13.6; n = int((T_LAWAN - a0) * SR); x = np.arange(n) / SR; L = n / SR
rs = hp(rng.standard_normal(n), 900) * (x / L) ** 2.2 + 0.4 * np.sin(2 * np.pi * (180 * x + 420 * x * x / L)) * (x / L) ** 3
add(rs, a0, 0.06)
# impact on "lawan": sub drop + noise burst + tail
n = int(2.2 * SR); x = np.arange(n) / SR
boom = np.sin(2 * np.pi * (38 + 70 * np.exp(-x * 12)) * x) * np.exp(-x * 2.6)
crack = lp(rng.standard_normal(n), 2500) * np.exp(-x * 9)
tail = lp(rng.standard_normal(n), 700) * np.exp(-x * 1.8) * 0.25
add(boom, T_LAWAN, 0.9); add(crack, T_LAWAN, 0.25); add(tail, T_LAWAN, 0.3)
add(thump(48, 8, .8), T_LAWAN, 0.9)
# voice on top, music ducked under it
vo, sr = sf.read(vo_path, always_2d=True)
assert sr == SR
vo = vo[:N]; v = np.zeros((N, 2)); v[:len(vo)] = vo if vo.shape[1] == 2 else np.repeat(vo, 2, 1)
lvl = np.sqrt(lp(np.mean(v ** 2, 1), 6, 1).clip(0))
duck = 1 - 0.45 * np.clip(lvl / (lvl.max() * .25 + 1e-9), 0, 1)
mix *= duck[:, None]
final = v * 0.9 + mix
final /= max(1.0, np.abs(final).max() / 0.95)
sf.write(out, final, SR)
print('peak', np.abs(final).max().round(3))
