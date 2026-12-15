"""Voice-design sample with OmniVoice (VoiceStudio's default engine).
Usage: OV=<voicestudio repo> MODEL=<omnivoice model dir> python vo_design.py out_dir
Writes one wav per voice option for the Eps 1 hook + twist lines."""
import os, sys, time, torch
sys.path.insert(0, os.environ["OV"])
from omnivoice.models.omnivoice import OmniVoice
from omnivoice.utils.audio import save_audio

out = sys.argv[1]; os.makedirs(out, exist_ok=True)
TEXT = ("Tanggal dua puluh lima. Gaji masuk. Dan nggak ada yang tau total paylater gua. "
        "Termasuk gua sendiri. Sampai gua jumlahin. Satu juta dua ratus ribu lebih. Tiap bulan.")
VOICES = {"a_cowok_sedang": "male, young adult, moderate pitch",
          "b_cowok_rendah": "male, young adult, low pitch",
          "c_cewek_sedang": "female, young adult, moderate pitch"}
torch.manual_seed(7)
t0 = time.time()
model = OmniVoice.from_pretrained(os.environ["MODEL"], device_map="cpu", dtype=torch.float32,
                                  allow_tokenizer_fallback=True)
print(f"load {time.time()-t0:.0f}s", flush=True)
for name, ins in VOICES.items():
    t0 = time.time(); torch.manual_seed(7)
    wav = model.generate(text=TEXT, language="Indonesian", instruct=ins)[0]
    save_audio(f"{out}/{name}.wav", wav, model.sampling_rate)
    print(f"{name}: {wav.shape[-1]/model.sampling_rate:.1f}s audio in {time.time()-t0:.0f}s", flush=True)
