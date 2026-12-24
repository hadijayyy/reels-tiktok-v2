"""events.json + audio/vo.wav -> audio/mix.wav (-14 LUFS). Semua SFX + musik sintetis. `python audio.py vol` = audio/vol.json (mulut)."""
import json,sys,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
SR=48000;v,_=sf.read("audio/vo.wav")
if sys.argv[1:]==["vol"]:
    n=SR//60;e=np.array([np.sqrt(np.mean(v[i:i+n]**2)) for i in range(0,len(v),n)]);e=np.convolve(e,[.25,.5,.25],"same");e/=np.percentile(e[e>.01],92);json.dump([round(float(min(1,x)),2) for x in e],open("audio/vol.json","w"));sys.exit()
D=json.load(open("events.json"));N=int(D["dur"]*SR);R=np.random.default_rng(4)
f=lambda x,c,k:sosfilt(butter(2,c,k,fs=SR,output="sos"),x);X=lambda d:np.arange(int(d*SR))/SR;s=lambda q,x:np.sin(2*np.pi*q*x);nz=lambda d:R.standard_normal(int(d*SR));hz=lambda m:440*2**((m-69)/12)
mus=np.zeros((N,2));fx=np.zeros((N,2))
def add(b,x,at,g,p=0.):
    i=max(0,int(at*SR));n=min(len(x),N-i)
    if n>0:b[i:i+n,0]+=x[:n]*g*(1-p);b[i:i+n,1]+=x[:n]*g*(1+p)
def thump():x=X(.32);return s(48,x+.045*(1-np.exp(-x*30)))*np.exp(-x*12)+.25*f(nz(.32),1800,"low")*np.exp(-x*60)
def pop():x=X(.09);return np.sin(2*np.pi*(420*x+2600*x*x))*np.exp(-x*42)
def tick():x=X(.03);return s(2100,x)*np.exp(-x*190)
def whoosh(d=.42,a=350,b=4200):x=X(d);return f(f(nz(d),a,"high"),b,"low")*np.sin(np.pi*x/d)**2
def buzz():x=X(.26);return np.tanh(3*s(148,x))*(.6+.4*np.sign(s(26,x)))*np.exp(-x*5)*.5
def stamp():return np.concatenate([thump(),np.zeros(2000)])+np.concatenate([f(nz(.32),2600,"low")*np.exp(-X(.32)*38)*.6,np.zeros(2000)])
def ding():x=X(.9);return(s(1046,x)+.45*s(1568,x)+.15*s(3136,x))*np.exp(-x*6)
def typ():
    o=np.zeros(int(.5*SR))
    for i in range(7):k=int((i*.062+R.uniform(0,.012))*SR);c=f(nz(.02),1800,"high")*np.exp(-X(.02)*260);o[k:k+len(c)]+=c
    return o
def shutter():x=X(.14);return f(nz(.14),1500,"high")*(np.exp(-x*90)+.8*np.exp(-np.abs(x-.07)*160))
def dtmf(a,b):x=X(.24);return(s(a,x)+s(b,x))*np.minimum(1,x*200)*np.minimum(1,(.24-x)*60)
def drone():x=X(5);return(s(55,x)+.6*s(58.3,x)+.3*s(110.4,x))*np.minimum(1,x/.6)*np.minimum(1,(5-x)/1.5)
def swipe():return whoosh(.2,1200,7000)
LIB={"thump":(thump,.5),"pop":(pop,.26),"tick":(tick,.13),"whoosh":(whoosh,.3),"swoosh":(lambda:whoosh(.3,600,5000),.2),"buzz":(buzz,.17),"stamp":(stamp,.55),"ding":(ding,.085),"type":(typ,.3),"shutter":(shutter,.3),"dtmf1":(lambda:dtmf(697,1209),.09),"dtmf5":(lambda:dtmf(770,1336),.09),"dtmf7":(lambda:dtmf(852,1209),.09),"drone":(drone,.10),"swipe":(swipe,.15)}
last={}
for i,e in enumerate(D["ev"]):
    if e["t"]-last.get(e["type"],-9)<.05:continue
    last[e["type"]]=e["t"];fn,g=LIB[e["type"]];off=.12 if e["type"] in("whoosh","swoosh") else 0
    add(fx,fn(),e["t"]-off,g*e["g"],[-.18,.18,0][i%3])
# musik: hook tegang -> pulse ringan mulai janji -> mayor di ajakan
T=next(q["t0"] for q in D["scenes"] if q["id"]=="janji");END=next(q["t0"] for q in D["scenes"] if q["id"]=="cegah");B=60/102
CH=[[45,52,57,60],[41,48,53,57],[43,50,55,59],[40,47,52,55]];MJ=[[41,48,53,57],[43,50,55,59],[45,52,57,60],[48,52,55,64]]
k=0;tb=T
while tb<D["dur"]:
    bar,st=divmod(k,8);c=(MJ if tb>=END else CH)[bar%4]
    if st==0:x=X(4*B+.4);add(mus,f(sum(s(hz(m+12),x)+.4*s(hz(m+12)*1.004,x) for m in c),1100,"low")*np.minimum(1,x/.35)*np.minimum(1,(4*B+.4-x)/.4),tb,.032)
    if st in(0,3,6):x=X(.3);add(mus,np.tanh(1.6*s(hz(c[0]),x))*np.exp(-x*8),tb,.17)
    x=X(.2);add(mus,(s(hz(c[[0,2,3,1,2,3,1,2][st]]+24),x)+.3*s(hz(c[[0,2,3,1,2,3,1,2][st]]+36),x))*np.exp(-x*20),tb,.045,.35 if st%2 else -.35)
    if st in(0,4):x=X(.22);add(mus,s(50,x+.03*(1-np.exp(-x*40)))*np.exp(-x*15),tb,.2)
    if st%2:x=X(.04);add(mus,f(nz(.04),7500,"high")*np.exp(-x*90),tb,.05)
    k+=1;tb=T+k*B/2
fd=np.minimum(1,(D["dur"]-np.arange(N)/SR)/1.0).clip(0);mus*=fd[:,None]
vv=np.zeros(N);vv[:min(N,len(v))]=v[:N];vv=f(vv,75,"high");lv=np.sqrt(sosfilt(butter(1,5,fs=SR,output="sos"),vv**2).clip(0));lv=np.clip(lv/np.percentile(lv,90),0,1)
o=np.stack([vv,vv],1)*1.0+mus*(1-.5*lv)[:,None]*.8+fx*(1-.4*lv)[:,None]*.8
sf.write("audio/pre.wav",o/max(1,np.abs(o).max()/.98),SR,subtype="FLOAT")
L="acompressor=threshold=-20dB:ratio=2.5:attack=8:release=140:makeup=1.5"
r=subprocess.run(["ffmpeg","-hide_banner","-i","audio/pre.wav","-af",L+",loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json","-f","null","-"],capture_output=True,text=True).stderr;j=json.loads(r[r.rindex("{"):])
subprocess.run(["ffmpeg","-y","-v","error","-i","audio/pre.wav","-af",f"{L},loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}","-ar","48000","audio/mix.wav"],check=True);print("mix ok",j["input_i"])
