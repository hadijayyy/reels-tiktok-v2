#!/usr/bin/env python3
"""Word times for doc.W and the captions: faster-whisper (small, Indonesian) on each line, aligned to its spoken words.

  <venv with faster-whisper, librosa>/bin/python align_words.py --project my-film

Reads audio/timing.json + audio/lines/segNN.wav; adds "words": [[word, t0, t1], ...] (one per word of `vo`) to each
segment. doc.W() and the captions use them; without them both fall back to each word's letter share of the line.
"""
import argparse, difflib, json, pathlib, re


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", required=True); ap.add_argument("--lang", default="id"); ap.add_argument("--model", default="small")
    a = ap.parse_args()
    proj = pathlib.Path(a.project).resolve(); tp = proj / "audio" / "timing.json"; T = json.loads(tp.read_text())
    from faster_whisper import WhisperModel
    import librosa
    model = WhisperModel(a.model, device="cpu", compute_type="int8")
    norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
    tempo = T.get("tempo", 1.0) or 1.0
    for seg in T["segments"]:
        audio, _ = librosa.load(str(proj / "audio" / "lines" / f"seg{seg['id']:02d}.wav"), sr=16000, mono=True)
        dur = len(audio) / 16000
        segs, _ = model.transcribe(audio, language=a.lang, word_timestamps=True, beam_size=5, vad_filter=False)
        hyp = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
        ref = seg["vo"].split(); times = [None] * len(ref)
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [norm(w) for w in ref], [norm(w) for w, _, _ in hyp], autojunk=False).get_opcodes():
            if tag == "equal":
                for k in range(i2 - i1): times[i1 + k] = hyp[j1 + k][1:]
            elif tag == "replace" and j2 > j1:
                t0, t1 = hyp[j1][1], hyp[j2 - 1][2]; n = i2 - i1
                for k in range(n): times[i1 + k] = (t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n)
        known = [i for i, t in enumerate(times) if t]
        for i in range(len(times)):
            if not times[i]:
                p = max([k for k in known if k < i], default=None); q = min([k for k in known if k > i], default=None)
                times[i] = (times[p][1] if p is not None else 0.0, times[q][0] if q is not None else dur)
        seg["words"] = [[w, round(seg["start"] + t0 / tempo, 3), round(seg["start"] + t1 / tempo, 3)] for w, (t0, t1) in zip(ref, times)]
        print(f"line {seg['id']:>2}: {len(known)}/{len(ref)} words matched")
    tp.write_text(json.dumps(T, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
