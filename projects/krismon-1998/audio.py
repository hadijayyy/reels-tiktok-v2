# Sound bed (Peta Cuan): minimal electronic pulse 96 bpm, soft pad, sweep whoosh, ticker ticks, low "ding" on key numbers.
#   python3 audio.py -> audio/mix.wav (61 s)
import os, json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000; DUR = 61.0; N = int(DUR * SR); t = np.arange(N) / SR; SHIFT = 1.8
rng = np.random.default_rng(5)
lp = lambda x, f, o=2: sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
hp = lambda x, f, o=2: sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
bp = lambda x, a, b, o=2: sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
ss = lambda a, b, x: (lambda u: u * u * (3 - 2 * u))(np.clip((x - a) / (b - a), 0, 1))
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
music = np.zeros((N, 2)); sfx = np.zeros((N, 2))
def add(buf, sig, at, g=1.0, pan=0.0):
    i = int(at * SR); n = min(len(sig), N - i)
    if n > 0 and i >= 0: buf[i:i + n, 0] += sig[:n] * g * (1 - pan); buf[i:i + n, 1] += sig[:n] * g * (1 + pan)
BEAT = 60 / 96; BAR = 4 * BEAT
chords = [[45, 52, 57, 60], [41, 48, 53, 57], [43, 50, 55, 59], [40, 47, 52, 55]]
for bi in range(int(DUR / BAR) + 1):
    ch = chords[bi % 4]; n = int((BAR + .6) * SR); x = np.arange(n) / SR
    pad = sum(np.sin(2 * np.pi * hz(m + 12) * x) + .3 * np.sin(2 * np.pi * hz(m + 12) * 1.005 * x) for m in ch) / 8
    add(music, lp(pad * np.minimum(1, x / .5) * np.minimum(1, (BAR + .6 - x) / .5), 1500), bi * BAR, .28, .1 if bi % 2 else -.1)
    for k in range(8):
        m = ch[[0, 2, 3, 2, 1, 2, 3, 2][k]] + 24; nn = int(.18 * SR); xx = np.arange(nn) / SR
        add(music, np.sin(2 * np.pi * hz(m) * xx) * np.exp(-xx * 22), bi * BAR + k * BEAT / 2, .05, .3 if k % 2 else -.3)
kick = lambda: (lambda x: np.sin(2 * np.pi * (46 + 80 * np.exp(-x * 32)) * x) * np.exp(-x * 12))(np.arange(int(.28 * SR)) / SR)
hat = lambda: (lambda x: hp(rng.standard_normal(len(x)), 7500) * np.exp(-x * 70))(np.arange(int(.05 * SR)) / SR)
for i in range(int(DUR / BEAT)):
    tb = i * BEAT
    if tb < 12.4 or 52.0 <= tb < 53.5: continue                       # pulse starts after the sweep, drops for the lesson
    add(music, kick(), tb, .42); add(music, hat(), tb + BEAT / 2, .07)
music *= (ss(0, 1.0, t) * (1 - ss(DUR - 1.5, DUR, t)))[:, None]
# sweep whoosh (rising), ticker ticks while the rupiah moves, low dings on the key numbers
n = int(1.9 * SR); x = np.arange(n) / SR; add(sfx, bp(rng.standard_normal(n), 400, 5000) * (x / 1.9) ** 2 * np.sin(np.pi * x / 1.9) ** .5, 10.4, .3)
tick = lambda f=2400: (lambda x: np.sin(2 * np.pi * f * x) * np.exp(-x * 240))(np.arange(int(.02 * SR)) / SR)
for a0, a1 in [(0.6, 2.2), (23.0, 29.4), (29.8, 35.4), (36.0, 38.9), (44.2, 50.8)]:
    tt = a0
    while tt < a1: add(sfx, tick(), tt, .07, rng.uniform(-.2, .2)); tt += 0.11
def ding(at, g=1.0):
    n = int(1.4 * SR); x = np.arange(n) / SR
    add(sfx, (np.sin(2 * np.pi * 523 * x) + .4 * np.sin(2 * np.pi * 1046 * x) + .2 * np.sin(2 * np.pi * 784 * x)) * np.exp(-x * 4), at, .12 * g)
for at in (2.25, 38.9, 50.8): ding(at)
for c in (17.3, 22.6, 29.55, 35.55, 43.8):
    n = int(.5 * SR); x = np.arange(n) / SR; add(sfx, bp(rng.standard_normal(n), 600, 3500) * np.sin(np.pi * x / .5) ** 2, c - .25, .06)
# voice with 1.8 s gap before line 1
vo, sr = sf.read(os.path.join(HERE, 'audio', 'vo.wav'), always_2d=True); vo = vo.mean(1)
lines = json.load(open(os.path.join(HERE, 'audio', 'lines.json'))); cut = int((lines[1]['start'] - .05) * SR)
vo = np.concatenate([vo[:cut], np.zeros(int(SHIFT * SR)), vo[cut:]]); v = np.zeros(N); v[:min(len(vo), N)] = vo[:N]
lvl = np.sqrt(lp(v ** 2, 4, 1).clip(0)); lvl /= lvl.max() + 1e-9; duck = 1 - .6 * np.clip(lvl * 4, 0, 1)
out = np.stack([v, v], 1) + music * .5 * duck[:, None] + sfx * (1 - .3 * np.clip(lvl * 4, 0, 1))[:, None]
sf.write(os.path.join(HERE, 'audio', 'mix.wav'), out / max(1.0, np.abs(out).max() / .95), SR); print('ok')
