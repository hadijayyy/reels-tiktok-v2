import os
EP=os.environ["EP"]
# lompatan antar frame di dalam satu adegan (bukan di potongan)
import json,subprocess,numpy as np,glob
TL=json.load(open(f"build/{EP}/tl.json")); cuts={round(h["a"]*60) for h in TL["shots"]}; N=round(TL['dur']*60); C=(N+29)//30
for f in sorted(glob.glob(f"build/{EP}/p/??.mp4")):
    i=int(f[-6:-4]); y=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-vf","scale=54:96,format=gray","-f","rawvideo","-"],capture_output=True).stdout,np.uint8).reshape(-1,96,54).astype(float); d=np.abs(np.diff(y,axis=0)).mean((1,2)); md=np.median(d)
    for k,v in enumerate(d):
        n=i*C+k+1; nb=np.median(d[max(0,k-4):k+5])
        if v>4 and v>nb*3 and n not in cuts: print(f"{n/60:.2f}s lompat {v:.1f} (sekitar {nb:.1f})",next(h["name"] for h in TL["shots"] if h["a"]-1e-3<=n/60<h["b"]))
