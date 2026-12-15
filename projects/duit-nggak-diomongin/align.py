"""Word timing for one episode: faster-whisper (small, id) on each line wav, aligned to the script's `say` words.
Usage: python align.py eps1  ->  <eps>/audio/subs.json  {dur, lines:[{id,t0,t1}], cues:[{line,show,say,t0,t1,words:[[w,t0,t1]]}]}"""
import os, sys, json, re, difflib
from faster_whisper import WhisperModel
import soundfile as sf, librosa

HERE = os.path.dirname(os.path.abspath(__file__)); EPS = sys.argv[1]
S = json.load(open(f"{HERE}/{EPS}/script.json")); LINES = json.load(open(f"{HERE}/{EPS}/audio/lines.json"))
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
model = WhisperModel("small", device="cpu", compute_type="int8")
cues, report = [], []
for ln, lt in zip(S["lines"], LINES):
    wav = f"{HERE}/{EPS}/audio/line_{ln['id']}.wav"; dur = sf.info(wav).duration
    a16, _ = librosa.load(wav, sr=16000, mono=True)
    segs, _ = model.transcribe(a16, language="id", word_timestamps=True, beam_size=5, vad_filter=False)
    hyp = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    ref = [(ci, w) for ci, c in enumerate(ln["cues"]) for w in c["say"].split()]
    a, b = [norm(w) for _, w in ref], [norm(w) for w, _, _ in hyp]
    times = [None] * len(ref)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1): times[i1 + k] = (hyp[j1 + k][1], hyp[j1 + k][2])
        elif tag == "replace" and j2 > j1:   # spread the hypothesis span over the reference words
            t0, t1 = hyp[j1][1], hyp[j2 - 1][2]; n = i2 - i1
            for k in range(n): times[i1 + k] = (t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n)
    # fill gaps by interpolation between known neighbours
    known = [i for i, t in enumerate(times) if t]
    for i in range(len(times)):
        if times[i]: continue
        p = max([k for k in known if k < i], default=None); q = min([k for k in known if k > i], default=None)
        t0 = times[p][1] if p is not None else 0.0; t1 = times[q][0] if q is not None else dur
        times[i] = (t0, t1)
    matched = sum(1 for x, y in zip(a, b) if x == y)
    report.append(f"{ln['id']}: {len(known)}/{len(ref)} words matched | heard: {' '.join(w for w, _, _ in hyp)[:160]}")
    for ci, c in enumerate(ln["cues"]):
        idx = [i for i, (cj, _) in enumerate(ref) if cj == ci]
        ws = [[ref[i][1], round(lt["t0"] + times[i][0], 3), round(lt["t0"] + times[i][1], 3)] for i in idx]
        cues.append({"line": ln["id"], "show": c["show"], "say": c["say"], "t0": ws[0][1], "t1": ws[-1][2], "words": ws})
dur = sf.info(f"{HERE}/{EPS}/audio/vo.wav").duration
json.dump({"dur": round(dur, 3), "lines": LINES, "cues": cues}, open(f"{HERE}/{EPS}/audio/subs.json", "w"), indent=1, ensure_ascii=False)
print("\n".join(report)); print(f"dur {dur:.1f}s, {len(cues)} cues")
