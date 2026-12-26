"""Dengar ulang rekaman (ASR) dan nilai cocok tidaknya dengan naskah. Dipakai vo.py dan timeline.py."""
import re,difflib,subprocess,numpy as np
n=lambda w:re.sub(r"[^a-z0-9]","",w.lower()); SUB=[("53","limapuluhtiga"),("64","enampuluhempat"),("12","duabelas"),("11","sebelas"),("40","empatpuluh"),("2","dua"),("4","empat"),("5","lima"),("6","enam"),("7","tujuh"),("8","delapan"),("9","sembilan"),("itu","ito"),("tivi","tv"),("nelfon","nelpon"),("telpon","nelpon"),("besuk","besok"),("gua","gw"),("gue","gw"),("malam","malem"),("nggak","gak"),("enggak","gak"),("tidak","gak"),("1","satu"),("3","tiga"),("tahu","tau"),("tau","to"),("katepe","ktp"),("dalam","dalem"),("sudah","udah"),("53","limapuluhtiga"),("64","enampuluhempat"),("gu ","gw")]
def nn(s):
    s=n(s)
    for a,b in SUB: s=s.replace(a,b)
    return s
cache={}; model=None
def asr(f):
    global model
    k=f"{f.name}:{f.stat().st_size}"
    if k not in cache:
        if model is None:
            from faster_whisper import WhisperModel; model=WhisperModel("small",device="cpu",compute_type="int8")
        x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(f),"-ar","16000","-ac","1","-f","f32le","-"],capture_output=True).stdout,np.float32).copy()
        x=np.concatenate([np.zeros(4000,np.float32),x,np.zeros(8000,np.float32)]); segs,_=model.transcribe(x,language="id",word_timestamps=True,beam_size=5,initial_prompt="Damar, Mar, Ra, To, gw, lo, nggak, malem.")
        cache[k]=[(w.word.strip(),max(0,w.start-.25),max(0,w.end-.25)) for s in segs for w in s.words]
    return cache[k]
def nilai(say,f,d):
    """-> (skor, kemiripan 0..1, huruf per detik, transkrip)"""
    h=asr(f); r=difflib.SequenceMatcher(None,nn(say),"".join(nn(w[0]) for w in h),autojunk=False).ratio(); sp=len(n(say))/d
    return r-.02*max(0,sp-17)-.02*max(0,8-sp),r,sp,h
