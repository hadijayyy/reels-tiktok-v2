# Peta Cuan pinjol: user's VO (cleaned) + small SFX only, no music. python3 audio.py -> audio/mix.wav (67.2 s)
import os, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000; DUR = 67.2; N = int(DUR * SR)
rng = np.random.default_rng(3)
bp = lambda x, a, b: sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
sfx = np.zeros((N, 2))
def add(sig, at, g=1.0, pan=0.0):
    i = int(at * SR); n = min(len(sig), N - i)
    if n > 0 and i >= 0: sfx[i:i + n, 0] += sig[:n] * g * (1 - pan); sfx[i:i + n, 1] += sig[:n] * g * (1 + pan)
x_ = lambda d: np.arange(int(d * SR)) / SR
whoosh = lambda: (lambda x: bp(rng.standard_normal(len(x)), 400, 4000) * (x / .7) ** 2 * np.sin(np.pi * x / .7) ** .5)(x_(.7))
tick = lambda f=2400: (lambda x: np.sin(2 * np.pi * f * x) * np.exp(-x * 240))(x_(.02))
pop = lambda f=900: (lambda x: np.sin(2 * np.pi * f * (1 + 2 * np.exp(-x * 40)) * x) * np.exp(-x * 30))(x_(.15))
coin = lambda: (lambda x: (np.sin(2 * np.pi * 3100 * x) + .6 * np.sin(2 * np.pi * 4650 * x)) * np.exp(-x * 26))(x_(.25))
thud = lambda: (lambda x: np.sin(2 * np.pi * (50 + 60 * np.exp(-x * 25)) * x) * np.exp(-x * 9))(x_(.4))
ding = lambda: (lambda x: (np.sin(2 * np.pi * 660 * x) + .4 * np.sin(2 * np.pi * 1320 * x)) * np.exp(-x * 5))(x_(1.2))
for c in (9.225, 16.775, 21.975, 34.575, 54.325, 62.525): add(whoosh(), c - .55, .12)
for i in range(6): add(pop(700 + i * 60), 1.0 + i * 1.2, .14, .3)                     # bills fly out
for k in range(46): add(coin(), 6.0 + rng.uniform(.4, 3.0), .025, rng.uniform(-.5, .5))  # coins land
for j in range(51): add(tick(2600), 10.8 + j * 1.75 / 51, .035, rng.uniform(-.3, .3))   # stacks light up
for k in range(0, 140, 4): add(thud(), 17.25 + .38 + k * 3.0 / 140, .07)              # bundles land
tt = 24.3
while tt < 28.4: add(tick(), tt, .04); tt += .1                                         # line climbs
add(thud(), 30.0, .35); add(bp(rng.standard_normal(int(.5 * SR)), 2000, 8000) * np.exp(-x_(.5) * 8), 30.0, .08)  # crossing + sparks
for at in (38.3, 41.75, 46.3, 50.3): add(ding(), at, .07)
for i in range(1, 5): add(pop(500), 58.95 + i * .6, .1)                                 # calendar flips
add(whoosh(), 62.7, .1)
vo, sr = sf.read(os.path.join(HERE, 'audio', 'vo_clean.wav')); v = np.zeros(N); v[:min(len(vo), N)] = vo[:N]
out = np.stack([v, v], 1) + sfx
sf.write(os.path.join(HERE, 'audio', 'mix.wav'), out / max(1.0, np.abs(out).max() / .95), SR); print('ok', len(vo) / SR)
