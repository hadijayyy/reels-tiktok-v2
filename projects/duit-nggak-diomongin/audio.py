"""Sound for one episode: synthesized music sections + foley from the engine's events + the narrator.
Usage: python3 audio.py eps1   (needs <eps>/audio/vo.wav and <eps>/audio/events.json from `node engine/render.mjs info eps1`)
Music cues (event types): musicStop · drone · heartIn · warmIn · resolve. Everything else is a sound effect."""
import os, sys, json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
HERE = os.path.dirname(os.path.abspath(__file__)); EPS = sys.argv[1]; A = f"{HERE}/{EPS}/audio"
E = json.load(open(f"{A}/events.json")); SR = 48000; DUR = E["dur"] + .3; N = int(DUR * SR); tt = np.arange(N) / SR
EV = E["ev"]; first = lambda ty, d=None: next((e["t"] for e in EV if e["type"] == ty), d)
rng = np.random.default_rng(11)
lp = lambda x, f, o=2: sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
hp = lambda x, f, o=2: sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
bp = lambda x, a, b, o=2: sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
ss = lambda a, b, x: (lambda u: u * u * (3 - 2 * u))(np.clip((x - a) / (b - a), 0, 1))
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
X = lambda d: np.arange(int(d * SR)) / SR
music, sfx = np.zeros((N, 2)), np.zeros((N, 2))
def add(buf, sig, at, g=1.0, pan=0.0):
    i = int(at * SR); n = min(len(sig), N - max(i, 0))
    if n > 0 and i >= 0: buf[i:i + n, 0] += sig[:n] * g * (1 - pan); buf[i:i + n, 1] += sig[:n] * g * (1 + pan)

STOP, DRONE, HEART, WARM, RES = first("musicStop", DUR), first("drone", DUR), first("heartIn", DUR), first("warmIn", DUR), first("resolve", DUR)
BPM = 120; BEAT = 60 / BPM; BAR = 4 * BEAT

# ── instruments ──
def keys(m, d=1.6, bright=1.0):   # soft electric-piano: two partials + a little bell, slow decay
    x = X(d); f = hz(m); env = np.exp(-x * 2.2) * np.minimum(1, x / .01)
    return (np.sin(2 * np.pi * f * x) + .35 * bright * np.sin(2 * np.pi * 2 * f * x) * np.exp(-x * 4) + .12 * bright * np.sin(2 * np.pi * 3.01 * f * x) * np.exp(-x * 7)) * env
kick = lambda: (lambda x: np.sin(2 * np.pi * (46 + 70 * np.exp(-x * 32)) * x) * np.exp(-x * 12))(X(.3))
snare = lambda: (lambda x: lp(bp(rng.standard_normal(len(x)), 900, 6000), 5000) * np.exp(-x * 26) * .6 + np.sin(2 * np.pi * 190 * x) * np.exp(-x * 30) * .3)(X(.25))
hat = lambda: (lambda x: hp(rng.standard_normal(len(x)), 7000) * np.exp(-x * 80))(X(.05))

# section A: lo-fi, Fmaj7 - Em7 - Dm7 - Cmaj7, half-time beat, from 0 to STOP
CH_A = [[53, 57, 60, 64], [52, 55, 59, 62], [50, 53, 57, 60], [48, 52, 55, 59]]
for bi in range(int(STOP / BAR) + 1):
    t0 = bi * BAR; ch = CH_A[bi % 4]
    for k, m in enumerate(ch): add(music, keys(m, 2.4, .8), t0 + k * .012, .07, -.2 + k * .13)
    add(music, keys(ch[0] - 12, 2.0, .3), t0, .09)
    for b in range(4):
        tb = t0 + b * BEAT
        if b in (0,) or (b == 2 and bi % 2): add(music, kick(), tb, .32)
        if b in (1, 3): add(music, snare(), tb + .02, .1)
        add(music, hat(), tb + BEAT / 2 + .03, .04, .25)
crackle = np.zeros(N); idx = rng.integers(0, N, int(DUR * 25)); crackle[idx] = rng.uniform(-.25, .25, len(idx)); crackle = hp(crackle, 2000)
music[:, 0] += crackle * .25; music[:, 1] += crackle * .25
music *= (1 - ss(STOP - .02, STOP + .02, tt))[:, None]                   # cut dead at the number

# section B: low drone under the OJK data
nb = int(min(DUR, HEART + 1) * SR) - int(DRONE * SR)
if nb > 0:
    x = np.arange(nb) / SR
    dr = np.sin(2 * np.pi * 55 * x) * .6 + np.sin(2 * np.pi * 82.4 * x) * .25 + lp(rng.standard_normal(nb), 220) * .6
    dr *= np.minimum(1, x / 1.2) * np.minimum(1, (x[-1] - x) / .8)
    add(music, dr, DRONE, .16)

# section C: heartbeat only, slow (64 bpm), until the warm section
def lubdub():
    x = X(.5); a = np.sin(2 * np.pi * 52 * x) * np.exp(-x * 20); b = np.roll(np.sin(2 * np.pi * 46 * x) * np.exp(-x * 24) * .7, int(.2 * SR)); b[:int(.2 * SR)] = 0
    return lp(a + b, 160)
th = HEART + .2
while th < WARM - .3: add(music, lubdub(), th, .55); th += 60 / 64

# section D: warm, Cmaj - G/B - Am - F, piano + light beat, resolving on C at RES
CH_D = [[48, 55, 60, 64], [47, 55, 59, 62], [45, 52, 57, 60], [41, 53, 57, 60]]
t0 = WARM
while t0 < RES - .1:
    bi = int(round((t0 - WARM) / BAR)); ch = CH_D[bi % 4]
    for k, m in enumerate(ch): add(music, keys(m + 12, 2.6, 1.0), t0 + k * .03, .07, -.2 + k * .13)
    add(music, keys(ch[0], 2.4, .4), t0, .1)
    for b in range(4):
        tb = t0 + b * BEAT
        if bi > 0 and b == 0: add(music, kick(), tb, .22)
        if bi > 0: add(music, hat(), tb + BEAT / 2, .03, .25)
    t0 += BAR
for k, m in enumerate([48, 55, 60, 64, 67, 72]): add(music, keys(m, 4.0, 1.0), RES + k * .05, .085, -.25 + k * .1)

# ── foley ──
def ding(f=1318, d=.9): x = X(d); return (np.sin(2 * np.pi * f * x) + .45 * np.sin(2 * np.pi * f * 2.76 * x) * np.exp(-x * 9)) * np.exp(-x * 6)
def cring(): x = X(.6); return (np.sin(2 * np.pi * 2093 * x) + .5 * np.sin(2 * np.pi * 3136 * x)) * np.exp(-x * 9) * .7 + bp(rng.standard_normal(len(x)), 3000, 9000) * np.exp(-x * 60) * .3
def land(): x = X(.18); return lp(rng.standard_normal(len(x)), 900) * np.exp(-x * 40) + np.sin(2 * np.pi * 110 * x) * np.exp(-x * 30) * .5
def whoosh(d=.55): x = X(d); return bp(rng.standard_normal(len(x)), 300, 3500) * np.sin(np.pi * x / d) ** 2
def click(f=3200): x = X(.03); return np.sin(2 * np.pi * f * x) * np.exp(-x * 220) + hp(rng.standard_normal(len(x)), 4000) * np.exp(-x * 300) * .3
def pop(f=700): x = X(.16); return np.sin(2 * np.pi * f * (1 + 1.6 * np.exp(-x * 45)) * x) * np.exp(-x * 28)
def boom(): x = X(1.6); return np.sin(2 * np.pi * (38 + 40 * np.exp(-x * 6)) * x) * np.exp(-x * 2.2)
def stamp(): x = X(.25); return lp(rng.standard_normal(len(x)), 500) * np.exp(-x * 30) + np.sin(2 * np.pi * 80 * x) * np.exp(-x * 22)
def tik(f=2600): x = X(.025); return np.sin(2 * np.pi * f * x) * np.exp(-x * 240)
def hop(): x = X(.2); return np.sin(2 * np.pi * (300 + 500 * x / .2) * x) * np.sin(np.pi * x / .2) * .6
def pluck(): x = X(.3); return np.sin(2 * np.pi * (520 - 260 * x / .3) * x) * np.exp(-x * 14)
def lock(): return click(1800) + np.roll(click(1200), int(.04 * SR))
def slap(): x = X(.2); return bp(rng.standard_normal(len(x)), 500, 5000) * np.exp(-x * 45) + np.sin(2 * np.pi * 140 * x) * np.exp(-x * 35) * .6
def buzz(d=.45): x = X(d); return (np.sign(np.sin(2 * np.pi * 150 * x)) * .3 + np.sin(2 * np.pi * 150 * x)) * (np.sin(np.pi * x / d) ** .3) * .5
for e in EV:
    ty, t = e["type"], e["t"]
    if ty == "ding": add(sfx, ding(1318 if e.get("k", 0) == 0 else 1568 + 90 * e["k"], .9), t, .16 if e.get("k", 0) == 0 else .11, (e.get("k", 0) - 2) * .15)
    elif ty == "cring": add(sfx, cring(), t, .09, -.2)
    elif ty == "land": add(sfx, land(), t, .2 * e.get("v", 1))
    elif ty == "whoosh": add(sfx, whoosh(), t - .3, .1)
    elif ty == "key": add(sfx, click(2600 + 120 * e.get("k", 0)), t, .14)
    elif ty == "big": add(sfx, boom(), t, .5); add(sfx, ding(523, 1.6), t + .02, .1)
    elif ty == "stamp": add(sfx, stamp(), t, .3)
    elif ty == "tik": add(sfx, tik(2200 + 25 * e.get("k", 0)), t, .03, rng.uniform(-.3, .3))
    elif ty == "pop": add(sfx, pop(700 + 80 * e.get("k", 0)), t, .14)
    elif ty == "hop": add(sfx, hop(), t, .1)
    elif ty == "pluck": add(sfx, pluck(), t, .14)
    elif ty == "lock": add(sfx, lock(), t, .2)
    elif ty == "slap": add(sfx, slap(), t, .3)
    elif ty == "slam": add(sfx, land(), t, .35); add(sfx, stamp(), t, .2)
    elif ty == "vibrate":
        tv = t
        while tv < DUR - .6: add(sfx, buzz(), tv, .12); add(sfx, buzz(), tv + .6, .12); tv += 2.0

vo, sr = sf.read(f"{A}/vo.wav", dtype="float64"); assert sr == SR
v = np.zeros(N); v[:min(len(vo), N)] = vo[:N]
env = lp(np.abs(v), 6); duck = 1 - .55 * np.clip(env / (env.max() * .25 + 1e-9), 0, 1)
music *= duck[:, None] * (ss(0, .4, tt) * (1 - ss(DUR - .8, DUR, tt)))[:, None]
out = np.stack([v, v], 1) * .95 + music * .9 + sfx
sf.write(f"{A}/mix.wav", out / max(1.0, np.abs(out).max() / .95), SR); print(f"mix {DUR:.1f}s")
