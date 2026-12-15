# Sound bed for "Jakarta Tenggelam": dark cinematic drone + low pulse, rain/sea, rewind whoosh and counter ticks,
# flood gurgles, ground creaks under the subsidence, a soft hit on the closing question. Voice on top, music ducked.
#   python3 audio.py  ->  audio/mix.wav  (68 s, 48 kHz stereo)
import os, json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000; DUR = 68.0; N = int(DUR * SR); t = np.arange(N) / SR; SHIFT = 2.0
rng = np.random.default_rng(3)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def ss(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
music = np.zeros((N, 2)); sfx = np.zeros((N, 2))
def add(buf, sig, at, gain=1.0, pan=0.0):
    i = int(at * SR); n = min(len(sig), N - i)
    if n <= 0 or i < 0: return
    if sig.ndim == 1: buf[i:i + n, 0] += sig[:n] * gain * (1 - pan); buf[i:i + n, 1] += sig[:n] * gain * (1 + pan)
    else: buf[i:i + n] += sig[:n] * gain
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

# --- music: slow minor pad (Am F C G / Am F Dm E), 8 s per chord, sub drone, pulse from Babak IV
chords = [[45, 57, 60, 64], [41, 53, 57, 60], [48, 55, 60, 64], [43, 55, 59, 62], [45, 57, 60, 64], [41, 53, 57, 60], [38, 50, 57, 62], [40, 52, 56, 59], [45, 57, 60, 64]]
CL = 8.0
for i, ch in enumerate(chords):
    t0 = i * CL - 0.5; n = int((CL + 1.5) * SR); x = np.arange(n) / SR
    pad = sum((np.sin(2 * np.pi * hz(m) * x) + .35 * np.sin(2 * np.pi * hz(m) * 1.004 * x + 1.3)) * (0.5 if m < 50 else 1) for m in ch) / 6
    e = np.minimum(1, x / 1.2) * np.minimum(1, (CL + 1.5 - x) / 1.2)
    add(music, lp(pad * e, 1400), t0, .30, -.15 if i % 2 else .15)
sub = np.sin(2 * np.pi * hz(33) * t) * .5 + np.sin(2 * np.pi * hz(45) * t) * .25
music[:, 0] += lp(sub, 120) * .35; music[:, 1] += lp(sub, 120) * .35
# heartbeat-like low pulse, rising through Babak IV and the 2050 scenario
pulse_amt = np.maximum(ss(32.6, 36, t) * (1 - ss(39.2, 40.5, t)), ss(51.6, 54, t) * (1 - ss(58.5, 61, t))) + 0.4 * ss(65.0, 66, t)
beat = 60 / 84
for k in range(int(DUR / beat)):
    tb = k * beat; a = np.interp(tb, t[::480], pulse_amt[::480])
    if a < 0.05: continue
    x = np.arange(int(.35 * SR)) / SR
    add(music, np.sin(2 * np.pi * (44 + 40 * np.exp(-x * 30)) * x) * np.exp(-x * 9), tb, .55 * a)
music *= (ss(0, 1.2, t) * (1 - ss(DUR - 1.2, DUR, t)))[:, None]

# --- ambience: rain + sea (2050 scenes), harbour water (1527), sea at the wall (2026)
def noise(n): return rng.standard_normal(n)
rain_amt = np.clip(1 - ss(4.4, 5.0, t) + ss(52.5, 55.5, t) * (1 - ss(59.2, 63, t) * .7) * (t < 65.1) + (t >= 65.1) * (0.3 + 0.5 * ss(65.3, 67.8, t)), 0, 1)
rain = np.stack([hp(noise(N), 2500), hp(noise(N), 2500)], 1) * .06
sea = np.stack([lp(noise(N), 500), lp(noise(N), 500)], 1) * (0.6 + 0.4 * np.sin(2 * np.pi * t / 6.5))[:, None] * .22
sea_amt = np.clip(rain_amt * .8 + ss(12.7, 13.5, t) * (1 - ss(18.4, 18.8, t)) * .6 + ss(39.6, 40.2, t) * (1 - ss(50.8, 51.6, t)), 0, 1)
sfx += rain * rain_amt[:, None] + sea * sea_amt[:, None]

# --- rewind: reverse whoosh + accelerating ticks on the counter
n = int(2.2 * SR); x = np.arange(n) / SR
wh = bp(noise(n), 300, 4000) * (x / 2.2) ** 2.5
add(sfx, wh, 10.45, .35)
def tick(f=2600):
    x = np.arange(int(.025 * SR)) / SR; return np.sin(2 * np.pi * f * x) * np.exp(-x * 220)
tt = 10.7
while tt < 12.5:
    add(sfx, tick(), tt, .12, rng.uniform(-.3, .3)); tt += max(0.035, 0.16 * (1 - (tt - 10.7) / 1.8) ** 2)
for a0, a1 in [(52.4, 56.8), (59.2, 63.6)]:                       # slower ticks when the counter rolls 2026 <-> 2050
    tt = a0
    while tt < a1: add(sfx, tick(2000), tt, .06); tt += 0.18
# soft whooshes on the cuts
for c in [4.8, 18.75, 26.7, 32.6, 35.2, 39.6, 45.1]:
    n = int(.6 * SR); x = np.arange(n) / SR; add(sfx, bp(noise(n), 500, 3000) * np.sin(np.pi * x / .6) ** 2, c - .3, .08)

# --- 1621 flood: gurgle swell; canal flow; Babak IV creaks + rumble as the ground sinks
n = int(2.4 * SR); x = np.arange(n) / SR
gurgle = bp(noise(n), 200, 1200) * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * x)) * np.sin(np.pi * x / 2.4)
add(sfx, gurgle, 24.6, .35)
n = int(4.5 * SR); x = np.arange(n) / SR
add(sfx, bp(noise(n), 300, 2200) * np.sin(np.pi * x / 4.5) ** 2, 27.0, .12, -.2)
n = int(3.4 * SR); x = np.arange(n) / SR
rumble = lp(noise(n), 90, 4) * np.sin(np.pi * x / 3.4) * 3.0
add(sfx, rumble, 36.2, .55)
for at in [36.6, 37.3, 37.9, 38.6]:
    m = int(.5 * SR); y = np.arange(m) / SR
    cr = bp(noise(m), 150, 900) * np.exp(-y * 7) * (1 + np.sin(2 * np.pi * 23 * y))
    add(sfx, cr, at, .3, rng.uniform(-.4, .4))
# waves slapping the wall
for at in np.arange(40.0, 51.0, 2.3):
    m = int(1.0 * SR); y = np.arange(m) / SR
    add(sfx, lp(noise(m), 1500) * np.exp(-y * 5) * np.minimum(1, y / .05), at + rng.uniform(-.2, .2), .14, rng.uniform(-.3, .3))
# closing hit on "masih sempat?"
n = int(2.5 * SR); x = np.arange(n) / SR
add(sfx, np.sin(2 * np.pi * (36 + 60 * np.exp(-x * 10)) * x) * np.exp(-x * 2.2), 65.1, .7)
add(sfx, lp(noise(n), 1800) * np.exp(-x * 6), 65.1, .12)
# low hit under the cold-open title
add(sfx, np.sin(2 * np.pi * (36 + 60 * np.exp(-x * 10)) * x) * np.exp(-x * 2.5), 0.12, .5)

# --- voice: insert 2 s of silence after line 1 for the rewind card
vo, sr = sf.read(os.path.join(HERE, 'audio', 'vo.wav'), always_2d=True); assert sr == SR
vo = vo.mean(1)
lines = json.load(open(os.path.join(HERE, 'audio', 'lines.json')))
cut = int((lines[2]['start'] - 0.05) * SR)
vo = np.concatenate([vo[:cut], np.zeros(int(SHIFT * SR)), vo[cut:]])
v = np.zeros(N); n = min(len(vo), N); v[:n] = vo[:n]
lvl = np.sqrt(lp(v ** 2, 4, 1).clip(0)); lvl /= lvl.max() + 1e-9
duck = 1 - .6 * np.clip(lvl * 4, 0, 1)
final = np.stack([v, v], 1) * 1.0 + music * .5 * duck[:, None] + sfx * (1 - .35 * np.clip(lvl * 4, 0, 1))[:, None]
final /= max(1.0, np.abs(final).max() / .95)
sf.write(os.path.join(HERE, 'audio', 'mix.wav'), final, SR); print('ok', DUR)
