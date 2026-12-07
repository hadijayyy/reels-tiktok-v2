"""VoxCPM2 voice design (VoiceStudio engine), Indonesian. Usage: python vo_voxcpm.py out_dir"""
import os, sys, time, soundfile as sf
from voxcpm import VoxCPM
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
TEXT = ("Tanggal dua puluh lima. Gaji masuk. Dan nggak ada yang tau total paylater gua. "
        "Termasuk gua sendiri. Sampai gua jumlahin. Satu juta dua ratus ribu lebih. Tiap bulan.")
DESIGNS = {
 "vx1_cowok_hangat": "A 28-year-old Indonesian man with a warm, calm voice, speaking slowly and casually, like confiding to a close friend at the next desk",
 "vx2_cowok_serak": "A 28-year-old Indonesian man with a slightly husky, low voice, tired but honest, speaking slowly with small pauses",
 "vx3_cowok_cerah": "A young Indonesian man in his late twenties, friendly and relaxed, conversational storytelling at an unhurried pace",
 "vx4_cewek_tenang": "A 28-year-old Indonesian woman with a soft, calm voice, speaking slowly and honestly, like talking to a friend",
}
t0 = time.time(); m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False, device="cpu"); print(f"load {time.time()-t0:.0f}s", flush=True)
sr = m.tts_model.sample_rate
for k, d in DESIGNS.items():
    t0 = time.time(); wav = m.generate(text=f"({d}){TEXT}", cfg_value=2.0, inference_timesteps=10)
    sf.write(f"{out}/{k}.wav", wav, sr); print(k, f"{len(wav)/sr:.1f}s audio in {time.time()-t0:.0f}s", flush=True)
