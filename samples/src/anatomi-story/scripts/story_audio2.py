# Sound bed for the narrated reel: upbeat pulse + pad, heartbeats matching the picture, breath whooshes,
# riser into the pump, impacts, all ducked under the voice. usage: story_audio2.py <vo.wav> <out.wav> <cfg.json>
import sys, json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
vo_path, out, cfg = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3]))
SR = 48000; DUR = cfg['duration']; N = int(DUR * SR); t = np.arange(N) / SR
rng = np.random.default_rng(11)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def env(a, b, x): return np.clip((x - a) / (b - a), 0, 1)
mix = np.zeros((N, 2)); music = np.zeros((N, 2))
def add(buf, sig, at, gain=1.0, pan=0.0):
    i = int(at * SR); n = min(len(sig), N - i)
    if n <= 0 or i < 0: return
    buf[i:i + n, 0] += sig[:n] * gain * (1 - pan); buf[i:i + n, 1] += sig[:n] * gain * (1 + pan)
# --- music: D minor-ish progression, soft pad + plucked arpeggio + light kick/hat at 112 bpm
BPM = 112; beat = 60 / BPM
chords = [[50, 57, 62, 65], [46, 53, 58, 62], [48, 55, 60, 64], [45, 52, 57, 61]]   # Dm Bb C A
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
bar = 4 * beat
for bi in range(int(DUR / bar) + 1):
    ch = chords[bi % 4]; t0 = bi * bar
    n = int(bar * SR); x = np.arange(n) / SR
    pad = sum(np.sin(2 * np.pi * hz(m) * x) + .3 * np.sin(2 * np.pi * hz(m) * 2.003 * x) for m in ch) / 6
    pad *= np.minimum(1, x / .4) * np.minimum(1, (bar - x) / .4)
    add(music, lp(pad, 1800), t0, .35, -.1)
    for k in range(8):   # eighth-note arpeggio
        m = ch[[0, 2, 1, 3, 2, 1, 3, 2][k]] + 12
        nn = int(.32 * SR); xx = np.arange(nn) / SR
        pl = (np.sin(2 * np.pi * hz(m) * xx) + .4 * np.sin(2 * np.pi * hz(m) * 3 * xx)) * np.exp(-xx * 9)
        add(music, pl, t0 + k * beat / 2, .16, .25 if k % 2 else -.25)
def kick():
    x = np.arange(int(.3 * SR)) / SR; return np.sin(2 * np.pi * (48 + 90 * np.exp(-x * 30)) * x) * np.exp(-x * 11)
def hat():
    x = np.arange(int(.06 * SR)) / SR; return hp(rng.standard_normal(len(x)), 7000) * np.exp(-x * 60)
for i in range(int(DUR / beat) + 1):
    tb = i * beat
    if tb < cfg['beat_in'] or any(a <= tb < b for a, b in cfg['drop_out']): continue
    add(music, kick(), tb, .45); add(music, hat(), tb + beat / 2, .12)
music *= (env(0, 2.0, t) * (1 - env(DUR - 2.5, DUR, t)))[:, None]
# --- heartbeats (same times as the picture)
def thump(f=52, dec=14, n=.35):
    x = np.arange(int(n * SR)) / SR
    s = np.sin(2 * np.pi * (f + 30 * np.exp(-x * 40)) * x) * np.exp(-x * dec)
    return lp(s + .15 * lp(rng.standard_normal(len(x)), 180) * np.exp(-x * 30), 220)
for b, a, g in cfg['heartbeats']:
    add(mix, thump(), b, .6 * g); add(mix, thump(60, 18, .25), b + .2, .4 * g)
# --- breath whooshes
for at, dur, gain, rev in cfg['whoosh']:
    n = int(dur * SR); x = np.arange(n) / SR
    e = np.sin(np.pi * x / dur) ** 2; w = bp(rng.standard_normal(n), 400, 3200) * e
    add(mix, w[::-1] if rev else w, at, gain)
# --- risers and impacts
for a0, a1, gain in cfg['risers']:
    n = int((a1 - a0) * SR); x = np.arange(n) / SR; L = n / SR
    add(mix, hp(rng.standard_normal(n), 900) * (x / L) ** 2.2 + .35 * np.sin(2 * np.pi * (180 * x + 420 * x * x / L)) * (x / L) ** 3, a0, gain)
for at, gain in cfg['impacts']:
    n = int(2.0 * SR); x = np.arange(n) / SR
    add(mix, np.sin(2 * np.pi * (38 + 70 * np.exp(-x * 12)) * x) * np.exp(-x * 2.6), at, .9 * gain)
    add(mix, lp(rng.standard_normal(n), 2500) * np.exp(-x * 9), at, .22 * gain)
    add(mix, lp(rng.standard_normal(n), 700) * np.exp(-x * 1.8), at, .08 * gain)
for at, gain in cfg.get('sparkles', []):   # soft chime
    n = int(1.6 * SR); x = np.arange(n) / SR
    add(mix, sum(np.sin(2 * np.pi * f * x) for f in (1760, 2637, 3520)) / 3 * np.exp(-x * 3), at, .05 * gain)
# --- voice on top, everything ducked under it
vo, sr = sf.read(vo_path, always_2d=True); assert sr == SR
v = np.zeros((N, 2)); n = min(len(vo), N); v[:n] = (vo if vo.shape[1] == 2 else np.repeat(vo, 2, 1))[:n]
lvl = np.sqrt(lp(np.mean(v ** 2, 1), 5, 1).clip(0)); lvl /= lvl.max() + 1e-9
duck = 1 - .55 * np.clip(lvl * 4, 0, 1)
final = v * .95 + (music * .55 * duck[:, None]) + mix * (1 - .3 * np.clip(lvl * 4, 0, 1))[:, None]
final /= max(1.0, np.abs(final).max() / .95)
sf.write(out, final, SR); print('ok', round(DUR, 2))
