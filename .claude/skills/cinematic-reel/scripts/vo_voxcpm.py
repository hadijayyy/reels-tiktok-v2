#!/usr/bin/env python3
"""Final Indonesian voice with VoxCPM2 (clone of the house narrator), one clip per script line.

  HF_HOME=<cache> <venv-voxcpm>/bin/python vo_voxcpm.py --project my-film            # every line
  HF_HOME=<cache> <venv-voxcpm>/bin/python vo_voxcpm.py --project my-film --only 3 5  # redo some lines

Reads   script.json (each line's `spoken`: numbers written as words, abbreviations letter by letter)
Writes  audio/lines/segNN.wav (48 kHz mono, slowed with atempo, silence trimmed), audio/segments.json
Then    build_narration.py --project my-film   (joins lines + gaps -> audio/narration.m4a, audio/timing.json)
        align_words.py --project my-film        (word times from faster-whisper -> timing.json, for doc.W)
Voice: clone prompt + reference = projects/duit-nggak-diomongin/audio/voice/narator_ref.wav (VoxCPM2 design vx3,
"cowok, ramah, santai, kayak lagi cerita"), then atempo 0.88. Do not change the voice without the user's OK.
"""
import argparse, json, pathlib, subprocess, sys

REPO = pathlib.Path(__file__).resolve().parents[4]
REF = REPO / "projects/duit-nggak-diomongin/audio/voice/narator_ref.wav"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", required=True)
    ap.add_argument("--only", type=int, nargs="*", default=None, help="line ids to (re)record")
    ap.add_argument("--ref", default=str(REF))
    ap.add_argument("--tempo", type=float, default=0.88, help="atempo after synthesis (0.88 = the house pace)")
    ap.add_argument("--gap", type=float, default=0.45); ap.add_argument("--take-gap", type=float, default=0.8)
    a = ap.parse_args()
    proj = pathlib.Path(a.project).resolve(); odir = proj / "audio" / "lines"; odir.mkdir(parents=True, exist_ok=True)
    ref = pathlib.Path(a.ref); ref_txt = ref.with_suffix(".txt").read_text().strip()
    script = json.loads((proj / "script.json").read_text())
    todo = [(take, i, ln) for take in script["takes"] for i, ln in enumerate(take["lines"])]
    from voxcpm import VoxCPM
    import soundfile as sf
    model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False, device="cpu")
    segments = []
    for take, i, ln in todo:
        last = i == len(take["lines"]) - 1
        segments.append({"id": ln["id"], "scene": take["take"], "caption": ln["text"], "vo": ln["spoken"],
                         "gap_after": ln.get("gap_after", a.take_gap if last else a.gap)})
        if a.only and ln["id"] not in a.only:
            continue
        raw = odir / f"raw{ln['id']:02d}.wav"
        wav = model.generate(text=ln["spoken"], prompt_wav_path=str(ref), prompt_text=ref_txt, reference_wav_path=str(ref),
                             cfg_value=2.0, inference_timesteps=10)
        sf.write(raw, wav, model.tts_model.sample_rate)
        trim = "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af", f"atempo={a.tempo},{trim}", "-ar", "48000", "-ac", "1",
                        str(odir / f"seg{ln['id']:02d}.wav")], check=True)
        raw.unlink()
        print(f"line {ln['id']:>2}: {ln['spoken'][:70]}", flush=True)
    (proj / "audio" / "segments.json").write_text(json.dumps({"segments": segments}, indent=1, ensure_ascii=False))
    print("next: build_narration.py, then align_words.py")


if __name__ == "__main__":
    main()
