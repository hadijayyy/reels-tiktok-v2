"""Pilih take terbaik (transkrip ASR), susun waktu adegan, tulis audio/vo.wav dan build/www/tl.json. python timeline.py [--cepat]"""
import json,re,glob,pathlib,difflib,subprocess,sys,numpy as np,soundfile as sf
H=pathlib.Path(__file__).parent; SR=48000; L={l["id"]:l for l in json.load(open(H/"script.json"))["lines"]}; L["g2"]={**L["gol"],"id":"g2"}
# urutan: angka = jeda (detik), "#nama" = potong ke adegan, selain itu id kalimat
SEQ=["#gol",.14,"gol",.72,"#warkop",1.55,"#n1",.10,"n1",.30,"#s1",.42,"s1",.72,"#r1",.12,"r1",.16,"#d1",.08,"d1",.24,"#s2",.22,"s2",.38,"#n2",.18,"n2",.42,"#gag",2.35,"#s3",.22,"s3",.34,"#d2",.14,"d2",.62,"#hujan",2.75,"#sd",.12,"n3",.50,"#malam",.40,"s4",.62,"#d3",.14,"d3",.22,"#i1",.06,"i1",.42,"#m1",.20,"m1",.26,"#s5",.24,"s5",.42,"#d4",.16,"d4",1.25,"#d5",.24,"d5",.36,"#d6",.14,"d6",.62,"#p1",.40,"p1",.30,"#layu",2.05,"#tvgol",1.55,"#tutup",.45,"g2",1.55]
n=lambda w:re.sub(r"[^a-z0-9]","",w.lower()); SUB=[("besuk","besok"),("gua","gw"),("gue","gw"),("malam","malem"),("nggak","gak"),("enggak","gak"),("tidak","gak"),("1","satu"),("3","tiga"),("tau","to")]
def nn(s):
    s=n(s)
    for a,b in SUB: s=s.replace(a,b)
    return s
C=H/"build/asr.json"; cache=json.load(open(C)) if C.exists() else {}; model=None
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
def words(ref,hyp,dur):
    ct=[(c,a+(b-a)*i/len(q),a+(b-a)*(i+1)/len(q)) for w,a,b in hyp for q in [nn(w)] for i,c in enumerate(q)]; R="".join(nn(w) for w in ref); T=[None]*len(R)
    for g in difflib.SequenceMatcher(None,R,"".join(c[0] for c in ct),autojunk=False).get_matching_blocks():
        for k in range(g.size): T[g.a+k]=ct[g.b+k][1]
    kn=[-1]+[i for i,t in enumerate(T) if t is not None]+[len(T)]; tv=[0.]+[t for t in T if t is not None]+[dur]; T=np.interp(range(len(T)),kn,tv); o=[];c=0
    for w in ref: o.append(float(T[c])); c+=len(nn(w))
    return o
pick={}; PIN=json.load(open(H/"pilih.json")) if (H/"pilih.json").exists() else {}
for i,l in L.items():
    src="gol" if i=="g2" else i; best=None
    for f in sorted((H/"audio/lines").glob(f"{src}.t*.wav")):
        if i in PIN and f.stem.split(".t")[1]!=str(PIN[i]): continue
        x,_=sf.read(f); d=len(x)/SR; h=asr(f); r=difflib.SequenceMatcher(None,nn(l["say"]),"".join(nn(w[0]) for w in h),autojunk=False).ratio(); sp=len(n(l["say"]))/d
        sc=r-.02*max(0,sp-17)-.02*max(0,8-sp)-(.004*int(f.stem[-1]))
        if best is None or sc>best[0]: best=(sc,r,f,x,h,d,sp)
    if best is None: print("belum ada take",i); sys.exit(1)
    pick[i]=best; print(f"{i:4} {best[1]:.2f} {best[5]:.2f}s {best[6]:.0f}h/s {best[2].name} | {' '.join(w[0] for w in best[4])}")
json.dump(cache,open(C,"w"))
GAIN={"suara":-19,"sinetron":-19,"ibu":-20}; lines={};shots=[];t=0.;seg=[]
for q in SEQ:
    if isinstance(q,(int,float)): t+=q; continue
    if q[0]=="#":
        t=round(t*30)/30
        if shots: shots[-1]["b"]=round(t,4)
        shots.append({"name":q[1:],"a":round(t,4)}); continue
    _,_,f,x,h,d,_=pick[q]; l=L[q]
    if q=="g2": x=np.interp(np.arange(0,len(x),.90),np.arange(len(x)),x); d=len(x)/SR   # lebih lemes dari yang pertama
    x=x*10**((GAIN.get(l["who"],-18)-20*np.log10(np.sqrt(np.mean(x[np.abs(x)>.01]**2))+1e-9))/20); x=np.tanh(x*1.05)/1.05
    b=SR//60; m=int(np.ceil(len(x)/b)); e=np.sqrt(np.mean(np.pad(x,(0,m*b-len(x))).reshape(m,b)**2,1)); e=np.convolve(e,[.2,.6,.2],"same"); e=np.clip(e/(np.percentile(e,92)+1e-9),0,1)**.8
    w=words(l["say"].split(),h,d); caps=[];k=0
    for c in l["caps"]: caps.append([round(t+(w[k] if k else 0),3),c]); k+=len(c.lstrip("*").split())
    lines[q]={"who":l["who"],"s":round(t,3),"e":round(t+d,3),"env":[round(float(v),3) for v in e],"caps":caps}; seg.append((t,x,q)); t+=d
dur=np.ceil(t*30)/30; shots[-1]["b"]=round(dur,4)
i=next(k for k,h in enumerate(shots) if h["name"]=="p1"); c=round((lines["p1"]["caps"][2][0]-.06)*30)/30; shots.insert(i+1,{"name":"p1b","a":round(c,4),"b":shots[i]["b"]}); shots[i]["b"]=round(c,4)
(H/"build/www").mkdir(parents=True,exist_ok=True); json.dump({"dur":dur,"lines":lines,"shots":shots},open(H/"build/www/tl.json","w")); (H/"build/seg").mkdir(exist_ok=True)
for a,x,q in seg: sf.write(H/f"build/seg/{q}.wav",x,SR)
print("DUR",round(dur,2)," ".join(f"{h['name']}@{h['a']:.1f}" for h in shots))
