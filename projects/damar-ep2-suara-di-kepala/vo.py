"""Suara VoxCPM2. python vo.py desain            -> voice/{suara,rusli,ito,sinetron}.wav (suara sintetis dari deskripsi)
python vo.py 1,2,3 [id ...]  -> audio/lines/<id>.t<TAKE>.wav"""
import json,sys,pathlib,subprocess,torch,soundfile as sf
H=pathlib.Path(__file__).parent; torch.set_num_threads(4)
from voxcpm import VoxCPM
m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False,device="cpu"); SR=m.tts_model.sample_rate
D={"suara":("Pria 40 tahun, pembawa acara televisi Indonesia, suara dalam, rapi, ramah, artikulasi jelas","Selamat malam, pemirsa. Terima kasih sudah bersama kami. Acara ini akan berlanjut sebentar lagi."),
"rusli":("Pria tua Indonesia 62 tahun, suara pelan, serak halus, sangat sabar, agak lelah","Iya, nggak apa-apa. Bapak cuma mau nonton sebentar. Tapi dari kemarin rasanya sepi."),
"ito":("Pria muda Indonesia 26 tahun, suara cempreng, lemas, cemas","Gw udah revisi tujuh kali. Dosennya belum bales juga sampai sekarang."),
"sinetron":("Wanita Indonesia 50 tahun, aktris sinetron, sedih, dramatis, suara bergetar","Ibu selalu menunggumu di sini, Nak. Ibu tidak pernah marah kepadamu.")}
TR="silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse"
def save(w,o): r=str(o)+".raw.wav"; sf.write(r,w,SR); subprocess.run(["ffmpeg","-y","-v","error","-i",r,"-af",TR,"-ar","48000","-ac","1",str(o)],check=True); pathlib.Path(r).unlink(); print(o.name,flush=True)
if sys.argv[1]=="desain":
    torch.manual_seed(7)
    for k,(d,t) in D.items(): save(m.generate(text=f"({d}){t}",cfg_value=2.0,inference_timesteps=10),H/f"voice/{k}.wav"); (H/f"voice/{k}.txt").write_text(t)
else:
    for T in map(int,sys.argv[1].split(",")):
        torch.manual_seed(300+T)
        for l in json.load(open(H/"script.json"))["lines"]:
            o=H/f"audio/lines/{l['id']}.t{T}.wav"
            if (sys.argv[2:] and l["id"] not in sys.argv[2:]) or o.exists(): continue
            w=l["who"]; p=H/f"voice/{w}.wav"; r=H/f"voice/{w}_acuan.wav"; r=r if r.exists() else p
            save(m.generate(text=l["say"],prompt_wav_path=str(p),prompt_text=(H/f"voice/{w}.txt").read_text().strip(),reference_wav_path=str(r),cfg_value=2.0,inference_timesteps=10),o)
