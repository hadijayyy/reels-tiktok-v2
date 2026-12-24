"""Pilih take terbaik per kalimat (ASR), gabung jadi vo.wav, waktu per kata -> audio/meta.json. python align.py"""
import json,re,glob,pathlib,difflib,subprocess,numpy as np,soundfile as sf
from faster_whisper import WhisperModel
H=pathlib.Path(__file__).parent; S=json.load(open(H/"script.json")); SR=48000
m=WhisperModel("small",device="cpu",compute_type="int8"); n=lambda w:re.sub(r"[^a-z0-9]","",w.lower())
JOIN={"KTP":3,"KTP,":3,"iDebKu,":3,"OJK.":3,"OJK":3,"HP.":2}   # teks caption -> jumlah kata ucapan
NUM={"satu":"1","dua":"2","tiga":"3","empat":"4","157":"satulimatujuh"}
def pcm(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
out=[];pos=S["lead"];words=[];lines=[]
chunks=[np.zeros(int(SR*S["lead"]))]
for l in S["lines"]:
    say=l["say"].split(); best=None
    for f in sorted(glob.glob(str(H/f"audio/lines/{l['id']}.t*.wav"))):
        segs,_=m.transcribe(pcm(f),language="id",word_timestamps=True,beam_size=5,initial_prompt="KTP, HP, OJK, iDebKu, lo, nggak, pinjol, ngutang.")
        hyp=[(w.word.strip(),w.start,w.end) for s in segs for w in s.words]
        a="".join(n(x) for x in say); b="".join(n(x[0]) for x in hyp)
        for k,v in NUM.items(): b=b.replace(v,k) if v.isdigit() else b.replace(k,v)
        b=b.replace("ktp","katepe").replace("ojk","ojeka").replace("hp","hape").replace("chat","cet").replace("idebku","aidebku")
        r=difflib.SequenceMatcher(None,a,b,autojunk=False).ratio()
        if best is None or r>best[0]+.02: best=(r,f,hyp,b)
    r,f,hyp,b=best; x,_=sf.read(f); x=x*(10**(-20/20)/(np.sqrt(np.mean(x[np.abs(x)>.01]**2))+1e-9)); x=np.clip(x,-.95,.95); dur=len(x)/SR
    # peta huruf ucapan -> waktu lewat huruf ASR (tiap kata ASR dibagi rata per huruf)
    ct=[]
    for w,t0,t1 in hyp:
        q=n(w); q={"ktp":"katepe","ojk":"ojeka","hp":"hape","157":"satulimatujuh","1":"satu","2":"dua","3":"tiga","4":"empat","chat":"cet","idebku":"aidebku"}.get(q,q)
        for i,c in enumerate(q): ct.append((c,t0+(t1-t0)*i/len(q),t0+(t1-t0)*(i+1)/len(q)))
    ref="".join(n(w) for w in say); T=[None]*len(ref)
    for g in difflib.SequenceMatcher(None,ref,"".join(c[0] for c in ct),autojunk=False).get_matching_blocks():
        for k in range(g.size): T[g.a+k]=ct[g.b+k][1:]
    known=[i for i,t in enumerate(T) if t]
    for i in range(len(T)):
        if T[i] is None:
            p=max([k for k in known if k<i],default=None);q=min([k for k in known if k>i],default=None)
            a0=T[p][1] if p is not None else 0.;b0=T[q][0] if q is not None else dur; pp=-1 if p is None else p;qq=len(T) if q is None else q
            T[i]=(a0+(b0-a0)*(i-pp-1)/max(1,qq-pp-1),a0+(b0-a0)*(i-pp)/max(1,qq-pp-1))
    st=[];c=0
    for w in say: st.append((T[c][0],T[c+len(n(w))-1][1])); c+=len(n(w))
    if l["id"] in("a1","b1","c1","d1","r1"):   # kata terpisah jeda: pakai energi suara, lebih presisi dari ASR
        h=480;e=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x)-h,h)])>.012;seg=[];i=0
        while i<len(e):
            if e[i]:
                j=i
                while j<len(e) and e[j:j+14].any(): j+=1
                if j-i>8: seg.append((i*h/SR,j*h/SR))
                i=j
            i+=1
        print("   segmen",l["id"],[(round(p,2),round(q,2)) for p,q in seg])
        if len(seg)==len(st): st=seg
        elif len(seg)>=2:
            st[0]=seg[0];s1=seg[1][0];st[1:]=[(max(p,s1),max(q,s1+.1)) for p,q in st[1:]]
            if st[1][0]>s1: st[1]=(s1,st[1][1])
    si=0
    for w in l["text"].split():
        k=JOIN.get(w,1); words.append({"text":w,"line":l["id"],"start":round(pos+st[si][0],3),"end":round(pos+min(dur,st[si+k-1][1]),3)}); si+=k
    assert si==len(say),(l["id"],si,len(say))
    lines.append({"id":l["id"],"t0":round(pos,3),"t1":round(pos+dur,3)})
    print(f"{l['id']} {r:.2f} {dur:.2f}s {pathlib.Path(f).name} | {' '.join(h[0] for h in hyp)}")
    g=int(SR*l["gap"]); chunks+= [x,np.zeros(g)]; pos+=(len(x)+g)/SR
v=np.concatenate(chunks); sf.write(H/"audio/vo.wav",v,SR)
json.dump({"dur":round(len(v)/SR,3),"lines":lines,"words":words},open(H/"audio/meta.json","w"),indent=0,ensure_ascii=False); print("DUR",len(v)/SR)
