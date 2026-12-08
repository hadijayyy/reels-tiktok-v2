"""Narator VO for one episode with VoxCPM2, cloned from audio/voice/narator_ref.wav (vx3), then slowed (atempo 0.88).
Usage: HF_HOME=... python vo_eps.py eps1
Out: <eps>/audio/line_<id>.wav (slowed), <eps>/audio/vo.wav (lines joined with gaps), <eps>/audio/lines.json [{id,t0,t1}]."""
import os, sys, json, time, subprocess, numpy as np, soundfile as sf
from voxcpm import VoxCPM

HERE = os.path.dirname(os.path.abspath(__file__))
EPS = sys.argv[1]; only = sys.argv[2:]   # optional: regenerate only these line ids
S = json.load(open(f"{HERE}/{EPS}/script.json"))
OUT = f"{HERE}/{EPS}/audio"; os.makedirs(OUT, exist_ok=True)
REF = f"{HERE}/audio/voice/narator_ref.wav"; REF_TXT = open(f"{HERE}/audio/voice/narator_ref.txt").read().strip()
TEMPO, SR = 0.88, 48000
GAP = {"default": 0.55, "ending": 0.9}   # silence before a line

m = None
for ln in S["lines"]:
    if only and ln["id"] not in only and os.path.exists(f"{OUT}/line_{ln['id']}.wav"): continue
    if m is None:
        m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False, device="cpu")
    text = " ".join(c["say"] for c in ln["cues"])
    t0 = time.time()
    wav = m.generate(text=text, prompt_wav_path=REF, prompt_text=REF_TXT, reference_wav_path=REF, cfg_value=2.0, inference_timesteps=10)
    raw = f"{OUT}/raw_{ln['id']}.wav"; sf.write(raw, wav, m.tts_model.sample_rate)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-af",
                    f"atempo={TEMPO},silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse",
                    "-ar", str(SR), "-ac", "1", f"{OUT}/line_{ln['id']}.wav"], check=True)
    print(ln["id"], f"{sf.info(f'{OUT}/line_{ln['id']}.wav').duration:.1f}s in {time.time()-t0:.0f}s", flush=True)

# join: 0.6 s lead-in, a gap before every line
parts, lines, t = [np.zeros(int(0.6 * SR), "float32")], [], 0.6
for ln in S["lines"]:
    if lines:
        g = GAP.get(ln["id"], GAP["default"]); parts.append(np.zeros(int(g * SR), "float32")); t += g
    a, _ = sf.read(f"{OUT}/line_{ln['id']}.wav", dtype="float32")
    lines.append({"id": ln["id"], "t0": round(t, 3), "t1": round(t + len(a) / SR, 3)}); parts.append(a); t += len(a) / SR
parts.append(np.zeros(int(1.5 * SR), "float32"))
sf.write(f"{OUT}/vo.wav", np.concatenate(parts), SR)
json.dump(lines, open(f"{OUT}/lines.json", "w"), indent=1)
print(f"vo.wav {t + 1.5:.1f}s")
