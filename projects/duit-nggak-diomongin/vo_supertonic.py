"""Supertonic-3 preset voices (VoiceStudio engine), Indonesian. Usage: python vo_supertonic.py out_dir [speed]"""
import os, sys, numpy as np, soundfile as sf
from supertonic import TTS
out = sys.argv[1]; speed = float(sys.argv[2]) if len(sys.argv) > 2 else 0.9; os.makedirs(out, exist_ok=True)
TEXT = ("Tanggal dua puluh lima. Gaji masuk. Dan nggak ada yang tau total paylater gua. "
        "Termasuk gua sendiri. Sampai gua jumlahin. Satu juta dua ratus ribu lebih. Tiap bulan.")
tts = TTS(model="supertonic-3")
for v in ["M1", "M2", "M3", "M4", "M5", "F1", "F2", "F3", "F4", "F5"]:
    wav, _ = tts.synthesize(text=TEXT, voice_style=tts.get_voice_style(v), total_steps=16, speed=speed, lang="id")
    wav = np.asarray(wav).squeeze()
    sf.write(f"{out}/st_{v}.wav", wav, getattr(tts, "sample_rate", 44100)); print(v, f"{len(wav)/getattr(tts,'sample_rate',44100):.1f}s", flush=True)
