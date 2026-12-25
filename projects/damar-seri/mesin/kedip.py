# cari cacat satu frame: beda dari frame sebelum DAN sesudahnya, padahal dua tetangganya sama
import sys,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
f=sys.argv[1]; d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout); K=3; w,h=108,192
R=round(eval(subprocess.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=r_frame_rate","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip().strip(',')))
def g(i):
    a=max(0,i*d/K-.1); o=[]; p=subprocess.Popen(["ffmpeg","-v","error","-threads","1","-ss",f"{a:.3f}","-i",f,"-t",f"{d/K+.2:.3f}","-vf",f"scale={w}:{h}:flags=area,format=gray","-f","rawvideo","-"],stdout=subprocess.PIPE); B=[]; n=0
    while len(b:=p.stdout.read(w*h))==w*h:
        B=(B+[np.frombuffer(b,np.uint8).reshape(h,w).astype(np.int16)])[-3:]; n+=1
        if len(B)==3:
            x=np.minimum(abs(B[1]-B[0]),abs(B[1]-B[2]))-abs(B[2]-B[0]); m=(x>22); m[132:156]=0
            y,z=np.nonzero(m); c=len(y); o.append((round((a+(n-2)/R)*R),c,int(z.mean()*10) if c else 0,int(y.mean()*10) if c else 0))
    return o
L={o[0]:o for o in sum(T(K).map(g,range(K)),[])}   # cuma yang menonjol dibanding frame sekitarnya
for k,(q,n,x,y) in sorted(L.items()):
    s=[L[j][1] for j in range(k-6,k+7) if j!=k and j in L]
    if n>=14 and n>6*(np.median(s)+1) and n>=max(s): print(f"{k/R:.2f}s {n} titik di x{x} y{y}")
