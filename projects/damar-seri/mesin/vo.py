"""Suara VoxCPM2 buat satu atau beberapa episode.
python mesin/vo.py auto ep03 [ep04 ...]     satu take per kalimat, didengar ulang, yang jelek diulang sampai 4 take
python mesin/vo.py 1,2 ep03 [ep04 ...] [id=a,b]   take tertentu saja
Suara acuan: mesin/voice/<tokoh>.wav + .txt. Tokoh baru dibuat dari "voices" di script.json (deskripsi + kalimat contoh)."""
import json,os,sys,pathlib,subprocess,torch,soundfile as sf
M=pathlib.Path(__file__).parent; torch.set_num_threads(4)
from voxcpm import VoxCPM
m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False,device="cpu"); SR=m.tts_model.sample_rate
TR="silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse"
def save(w,o): r=str(o)+".raw.wav"; sf.write(r,w,SR); subprocess.run(["ffmpeg","-y","-v","error","-i",r,"-af",TR,"-ar","48000","-ac","1",str(o)],check=True); pathlib.Path(r).unlink(); print(o.parent.parent.parent.name,o.name,flush=True)
ids=[a[3:].split(",") for a in sys.argv if a.startswith("id=")]; ids=ids[0] if ids else None; eps=[a for a in sys.argv[2:] if not a.startswith("id=")]
for ep in eps:
    J=json.load(open(M.parent/ep/"script.json"))
    for k,(d,t) in J.get("voices",{}).items():
        if (M/f"voice/{k}.wav").exists(): continue
        torch.manual_seed(7); save(m.generate(text=f"({d}){t}",cfg_value=2.0,inference_timesteps=10),M/f"voice/{k}.wav"); (M/f"voice/{k}.txt").write_text(t)
AUTO=sys.argv[1]=="auto"; CEPAT=os.environ.get("CEPAT")=="1"; BAGUS=.78 if CEPAT else .93   # CEPAT=1: langkah lebih sedikit, maksimal 2 take
if AUTO: import dengar
def rekam(l,o):
    w=l["who"]; p=M/f"voice/{w}.wav"; r=M/f"voice/{w}_acuan.wav"; r=r if r.exists() else p
    save(m.generate(text=l["say"],prompt_wav_path=str(p),prompt_text=(M/f"voice/{w}.txt").read_text().strip(),reference_wav_path=str(r),cfg_value=2.0,inference_timesteps=6 if CEPAT else 10),o)
for ep in eps:
    J=json.load(open(M.parent/ep/"script.json")); L=M.parent/ep/"audio/lines"; L.mkdir(parents=True,exist_ok=True); X=[l for l in J["lines"] if not l.get("pakai") and (not ids or l["id"] in ids)]; PIN=J.get("pilih",{})
    if AUTO:
        C=M.parent/"build"/ep/"asr.json"; C.parent.mkdir(parents=True,exist_ok=True); dengar.cache.clear(); dengar.cache.update(json.load(open(C)) if C.exists() else {}); jelek=[]
        for l in X:
            if l["id"] in PIN: continue
            best=0
            for T in range(1,3 if CEPAT else 5):
                o=L/f"{l['id']}.t{T}.wav"
                if not o.exists(): torch.manual_seed(300+T*50+len(l["say"])); rekam(l,o)
                best=max(best,dengar.nilai(l["say"],o,sf.info(o).duration)[0])
                if best>=BAGUS: break
            else: jelek.append(f"{l['id']} {best:.2f}")
            json.dump(dengar.cache,open(C,"w"))
        print(ep,"suara beres" if not jelek else "dengerin manual: "+", ".join(jelek),flush=True); continue
    for T in map(int,sys.argv[1].split(",")):
        torch.manual_seed(300+T)
        for l in X:
            o=L/f"{l['id']}.t{T}.wav"
            if not o.exists(): rekam(l,o)
