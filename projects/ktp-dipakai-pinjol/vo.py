"""VO per kalimat pakai VoxCPM2 (clone narator Peta Cuan). python vo.py [--take N] [id ...] -> audio/lines/<id>.t<N>.wav"""
import json,sys,pathlib,subprocess,torch
H=pathlib.Path(__file__).parent; R=H.parents[0]/"duit-nggak-diomongin/audio/voice/narator_ref.wav"
a=sys.argv[1:]; take=int(a[a.index("--take")+1]) if "--take" in a else 1
ids=[x for i,x in enumerate(a) if x!="--take" and (i==0 or a[i-1]!="--take")]
from voxcpm import VoxCPM; import soundfile as sf
torch.manual_seed(100+take)
m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False,device="cpu")
trim="silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse"
for l in json.load(open(H/"script.json"))["lines"]:
    if ids and l["id"] not in ids: continue
    w=m.generate(text=l["say"],prompt_wav_path=str(R),prompt_text=R.with_suffix(".txt").read_text().strip(),reference_wav_path=str(R),cfg_value=2.0,inference_timesteps=10)
    raw=H/f"audio/lines/raw_{l['id']}_{take}.wav"; sf.write(raw,w,m.tts_model.sample_rate)
    subprocess.run(["ffmpeg","-y","-v","error","-i",str(raw),"-af",f"atempo=0.92,{trim}","-ar","48000","-ac","1",str(H/f"audio/lines/{l['id']}.t{take}.wav")],check=True); raw.unlink(); print(l["id"],flush=True)
