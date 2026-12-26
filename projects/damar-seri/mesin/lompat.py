"""Cari gerakan yang loncat di dalam satu adegan. python mesin/lompat.py ep05 [video]
Bawaannya baca build/<ep>/cek.mp4. Adegan yang loncatannya memang disengaja ditulis di script.json: "sengaja": ["jaga"]"""
import json,sys,subprocess,pathlib,numpy as np
M=pathlib.Path(__file__).parent.parent; EP=sys.argv[1]; f=sys.argv[2] if len(sys.argv)>2 else str(M/f"build/{EP}/cek.mp4")
TL=json.load(open(M/f"build/{EP}/tl.json")); OKE=set(json.load(open(M/EP/"script.json")).get("sengaja",[]))
r=subprocess.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=r_frame_rate","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip().split("/"); F=int(r[0])/int(r[1])
y=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-vf","scale=54:96:flags=area,format=gray","-f","rawvideo","-"],capture_output=True).stdout,np.uint8).reshape(-1,96,54).astype(float)
d=np.concatenate([[0],np.abs(np.diff(y,axis=0)).mean((1,2))]); cuts={int(np.ceil(h["a"]*F-.02)) for h in TL["shots"]}; n=0   # frame k dirender di t=k/F, jadi adegan baru mulai di pembulatan ke atas
for k,v in enumerate(d):
    if v<=4 or k in cuts: continue
    nb=np.median([d[j] for j in range(max(1,k-4),min(len(d),k+6)) if j not in cuts])
    nm=next((h["name"] for h in TL["shots"] if h["a"]*F-.02<=k<h["b"]*F-.02),"?")
    if v>nb*3 and nm not in OKE: n+=1; print(f"{k/F:.2f}s loncat {v:.1f} (sekitar {nb:.1f}) adegan {nm}")
print("gerak aman" if not n else f"{n} loncatan perlu dilihat"); sys.exit(n>0)
