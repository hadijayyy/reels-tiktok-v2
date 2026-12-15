# Sound bed (Peta Tubuh): calm pulse 90 bpm, soft pad, heartbeat under the brain chapters, ticks on count-ups, low dings on key numbers.
#   python3 audio.py -> audio/mix.wav (61.2 s). Timing follows engine/main.js (0.6 s gap before line 1, +0.6 s before line 5).
import os, json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000; DUR = 61.2; N = int(DUR * SR); t = np.arange(N) / SR
rng = np.random.default_rng(7)
lp = lambda x, f, o=2: sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
hp = lambda x, f, o=2: sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
bp = lambda x, a, b, o=2: sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
ss = lambda a, b, x: (lambda u: u * u * (3 - 2 * u))(np.clip((x - a) / (b - a), 0, 1))
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
lines = json.load(open(os.path.join(HERE, 'audio', 'lines.json'))); words = json.load(open(os.path.join(HERE, 'audio', 'words.json')))
shift = lambda i: (.6 if i >= 1 else 0) + (.6 if i >= 5 else 0)
st = lambda i: lines[i]['start'] + shift(i)
wt = lambda line, w: next(x['s'] for x in words if x['line'] == line and x['w'].startswith(w)) + shift(line)
B1, B2, B3, B4, CALC, LES = st(1) - .3, st(2) - .3, st(3) - .3, st(4) - .3, st(5) - .4, st(7) - .2
R1, R2 = wt(5, 'seratus'), wt(5, 'tinggal')
music = np.zeros((N, 2)); sfx = np.zeros((N, 2))
def add(buf, sig, at, g=1.0, pan=0.0):
    i = int(at * SR); n = min(len(sig), N - i)
    if n > 0 and i >= 0: buf[i:i + n, 0] += sig[:n] * g * (1 - pan); buf[i:i + n, 1] += sig[:n] * g * (1 + pan)
BEAT = 60 / 90; BAR = 4 * BEAT
chords = [[50, 57, 62, 65], [46, 53, 58, 62], [48, 55, 60, 64], [45, 52, 57, 60]]   # Dm Bb C Am, soft
for bi in range(int(DUR / BAR) + 1):
    ch = chords[bi % 4]; n = int((BAR + .8) * SR); x = np.arange(n) / SR
    pad = sum(np.sin(2 * np.pi * hz(m + 12) * x) + .3 * np.sin(2 * np.pi * hz(m + 12) * 1.004 * x) for m in ch) / 8
    add(music, lp(pad * np.minimum(1, x / .7) * np.minimum(1, (BAR + .8 - x) / .7), 1300), bi * BAR, .3, .1 if bi % 2 else -.1)
    for k in range(8):
        m = ch[[0, 2, 3, 2, 1, 2, 3, 2][k]] + 24; nn = int(.2 * SR); xx = np.arange(nn) / SR
        add(music, np.sin(2 * np.pi * hz(m) * xx) * np.exp(-xx * 20), bi * BAR + k * BEAT / 2, .04, .3 if k % 2 else -.3)
kick = lambda: (lambda x: np.sin(2 * np.pi * (44 + 70 * np.exp(-x * 30)) * x) * np.exp(-x * 11))(np.arange(int(.3 * SR)) / SR)
hat = lambda: (lambda x: hp(rng.standard_normal(len(x)), 7500) * np.exp(-x * 70))(np.arange(int(.05 * SR)) / SR)
for i in range(int(DUR / BEAT)):
    tb = i * BEAT
    if tb < B1 or CALC + 9.5 <= tb < LES + 1.0: continue            # pulse from bab 01; drops around the caveat + lesson
    add(music, kick(), tb, .36); add(music, hat(), tb + BEAT / 2, .06)
music *= (ss(0, 1.0, t) * (1 - ss(DUR - 1.5, DUR, t)))[:, None]
# heartbeat (lub-dub) under the opener and the brain chapters
def thump(f=55): x = np.arange(int(.22 * SR)) / SR; return np.sin(2 * np.pi * f * x) * np.exp(-x * 18)
for a0, a1, g in [(0.2, B1, .5), (B2, B3, .35), (B4, CALC, .3)]:
    tt = a0
    while tt < a1: add(sfx, thump(), tt, g); add(sfx, thump(48), tt + .17, g * .7); tt += .92
# bab transitions: soft rising whoosh
for c in (B1, B2, B3, B4, CALC):
    n = int(1.0 * SR); x = np.arange(n) / SR; add(sfx, bp(rng.standard_normal(n), 500, 4500) * (x / 1.0) ** 2 * np.sin(np.pi * x / 1.0) ** .5, c - .7, .14)
# ticks on the ticker count-ups, low dings on key numbers
tick = lambda f=2400: (lambda x: np.sin(2 * np.pi * f * x) * np.exp(-x * 240))(np.arange(int(.02 * SR)) / SR)
for a0, a1 in [(.3, 1.6), (B1 + .3, B1 + 1.6), (B2 + .3, B2 + 1.6), (B3 + .3, B3 + 1.6), (B4 + .3, B4 + 1.6), (R1, R1 + .7), (R2 + .1, R2 + 1.0)]:
    tt = a0
    while tt < a1: add(sfx, tick(), tt, .06, rng.uniform(-.2, .2)); tt += .1
def ding(at, g=1.0):
    n = int(1.4 * SR); x = np.arange(n) / SR
    add(sfx, (np.sin(2 * np.pi * 440 * x) + .4 * np.sin(2 * np.pi * 880 * x) + .2 * np.sin(2 * np.pi * 659 * x)) * np.exp(-x * 4), at, .11 * g)
for at in (1.6, B2 + 1.6, R2 + 1.0, LES + .3): ding(at)
# voice with the two gaps
vo, sr = sf.read(os.path.join(HERE, 'audio', 'vo.wav'), always_2d=True); vo = vo.mean(1)
c1, c5 = int((lines[1]['start'] - .05) * SR), int((lines[5]['start'] - .05) * SR); z = np.zeros(int(.6 * SR))
vo = np.concatenate([vo[:c1], z, vo[c1:c5], z, vo[c5:]]); v = np.zeros(N); v[:min(len(vo), N)] = vo[:N]
lvl = np.sqrt(lp(v ** 2, 4, 1).clip(0)); lvl /= lvl.max() + 1e-9; duck = 1 - .6 * np.clip(lvl * 4, 0, 1)
out = np.stack([v, v], 1) + music * .5 * duck[:, None] + sfx * (1 - .3 * np.clip(lvl * 4, 0, 1))[:, None]
sf.write(os.path.join(HERE, 'audio', 'mix.wav'), out / max(1.0, np.abs(out).max() / .95), SR); print('ok', round(B1, 2), round(CALC, 2), round(R2, 2))
