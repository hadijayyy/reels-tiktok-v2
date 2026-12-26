"""Alat musik, efek, dan pencampur. Dipakai <ep>/mix.py: from suara import *; ...; selesai(). Jalankan: python mesin/mix.py ep03"""
import json,os,pathlib,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
H=pathlib.Path(__file__).parent.parent/"build"/os.environ["EP"]; SR=48000; TL=json.load(open(H/"tl.json")); D=TL["dur"]; N=int(D*SR); SH={h["name"]:h for h in TL["shots"]}; LN=TL["lines"]; rg=np.random.default_rng(7)
vo,mu,fx,hd=[np.zeros((N+SR*4,2)) for _ in range(4)]; tt=lambda d:np.arange(int(d*SR))/SR; hz=lambda m:440*2**((m-69)/12); A=lambda n:SH[n]["a"]; Z=lambda n:SH[n]["b"]; s=lambda i:LN[i]["s"]; e=lambda i:LN[i]["e"]; cap=lambda i,k:LN[i]["caps"][k][0]
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,min(hi,23000)],"band",fs=SR,output="sos"),x)
def lp(x,f,o=2): return sosfilt(butter(o,f,fs=SR,output="sos"),x)
def put(b,x,t,g=1.,pan=0.):
    i=int(t*SR); x=np.asarray(x); 
    if i<0: x=x[-i:]; i=0
    x=x[:len(b)-i]; b[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.414; b[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.414
ns=lambda d,lo,hi:bp(rg.standard_normal(int(d*SR)),lo,hi)
# alat musik
def tong(f=620,d=.16): t=tt(d); return (np.sin(2*np.pi*f*t)*np.exp(-t*42)+.5*np.sin(2*np.pi*f*2.63*t)*np.exp(-t*70)+.25*ns(d,600,4000)*np.exp(-t*140))
def gambang(m,d=.6): t=tt(d); f=hz(m); return (np.sin(2*np.pi*f*t)*np.exp(-t*9)+.42*np.sin(2*np.pi*f*3.98*t)*np.exp(-t*26)+.12*np.sin(2*np.pi*f*9.7*t)*np.exp(-t*60))*np.minimum(1,t*900)
def bas(m,d=.42): t=tt(d); f=hz(m); return sum(np.sin(2*np.pi*f*n*t)/n**1.7 for n in (1,2,3,4))*np.exp(-t*5.5)*np.minimum(1,t*250)*np.clip((d-t)/.05,0,1)
def ecek(): t=tt(.06); return ns(.06,5500,13000)*np.exp(-t*60)
def pad(ms,d): t=tt(d); return sum(np.sin(2*np.pi*hz(m)*c*t+p) for m in ms for c,p in ((1,0),(1.004,1),(.996,2)))/len(ms)*np.clip(t/.6,0,1)*np.clip((d-t)/.4,0,1)
def biola(m0,m1,d): t=tt(d); g=np.clip((t-.12)/.10,0,1); m=m0+(m1-m0)*g; f=hz(m)*(1+.007*np.sin(2*np.pi*5.8*t)*np.clip(t/.4,0,1)); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(n*ph)/n for n in range(1,14)); return bp(x,250,5200)*np.clip(t/.09,0,1)*np.clip((d-t)/.15,0,1)
# efek
whoosh=lambda d=.35,lo=300,hi=5000:ns(d,lo,hi)*np.sin(np.pi*np.arange(int(d*SR))/int(d*SR))**2
def pop(f=520,d=.10): t=tt(d); return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*38)
def thud(f=70,d=.3): t=tt(d); return np.sin(2*np.pi*(f*t+1.6*(1-np.exp(-t*30))))*np.exp(-t*14)
def boing(f=170,d=.5): t=tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+.35*np.sin(2*np.pi*13*t)*np.exp(-t*5)))/SR)*np.exp(-t*7)
def klik(): t=tt(.03); return ns(.03,1500,8000)*np.exp(-t*220)+.5*np.sin(2*np.pi*900*t)*np.exp(-t*200)
def turun(a,b,d): t=tt(d); return np.sin(2*np.pi*np.cumsum(a*(b/a)**(t/d))/SR)*np.sin(np.pi*np.clip(t/d,0,1))**.5
def step(): t=tt(.05); return thud(110,.1)*.6+np.pad(ns(.05,900,4500)*np.exp(-t*70)*.3,(0,int(.1*SR)-len(t)))
def sorak(d,n=34):   # penonton: puluhan "oooo/aaa" sintetis + desis tangan
    t=tt(d); y=np.zeros(len(t))
    for i in range(n):
        f0=rg.uniform(115,330); on=rg.uniform(0,.16); g=f0*(1+.35*np.clip((t-on)/.18,0,1)*np.exp(-np.clip(t-on,0,9)*.6)+.02*np.sin(2*np.pi*rg.uniform(4,7)*t+i)); ph=np.cumsum(g)/SR; saw=2*(ph%1)-1; k=rg.uniform(.9,1.15); v=bp(saw,560*k,860*k,1)+.6*bp(saw,1000*k,1350*k,1)+.25*bp(saw,2400*k,2900*k,1)
        y+=v*np.clip((t-on)/.06,0,1)*(.6+.4*np.sin(2*np.pi*rg.uniform(.5,2)*t+i))*rg.uniform(.5,1)
    y=y/np.abs(y).max()+.10*ns(d,900,6000)*np.clip(t/.1,0,1); return y*np.clip((d-t)/(d*.55),0,1)
def ruang(x,d=.5,w=.2,lo=300,hi=5000): r=ns(d,lo,hi)*np.exp(-tt(d)*7/d); r/=np.sqrt((r**2).sum()); return np.pad(x,(0,len(r)-1))+w*fftconvolve(x,r)
def tvfx(x,m): # suara TV lewat headset: sempit, sedikit pecah, ada kotak kecilnya
    y=bp(x,260,4300,2); y=np.tanh(y*3.2)/2.3; dl=int(.011*SR); z=y.copy(); z[dl:]+=.30*y[:-dl]; return z
def suara(toa=(),jauh=(),telp=(),pan={}):   # taruh semua dialog; narasi (id n*) kering, dialog dikasih ruang
    for i,l in LN.items():
        x,_=sf.read(H/f"seg/{i}.wav"); w=l["who"]
        if i in toa: x=.55*bp(x,90,14000,1)+.75*np.tanh(bp(x,420,3600,2)*3)/2.6; x=ruang(x,.55,.13)
        elif i in telp: x=bp(x,330,3300,3); x=np.tanh(x*2.4)/1.8
        elif i in jauh: x=ruang(bp(x,150,6000,1),.7,.25)
        else: x=ruang(bp(x,70,15000,1),.28,.015 if i[0]=="n" else .045)
        put(vo,x,l["s"],1.0,pan.get(i,pan.get(w,0)))
def dok(t,g=.6): put(fx,ruang(thud(120,.2)+.7*thud(230,.2)+.25*ns(.2,500,3500)*np.exp(-tt(.2)*60),.5,.3),t,g)
def engsel(t,d=.5,g=.05,a=520,b=760): q=tt(d); f=a+(b-a)*np.sin(np.pi*q/d)+30*np.sin(2*np.pi*11*q); x=2*((np.cumsum(f)/SR)%1)-1; put(fx,ruang(bp(x*(.5+.5*np.sign(np.sin(2*np.pi*np.cumsum(38+20*q/d)/SR))),600,4200)*np.sin(np.pi*q/d)**.5,.4,.2),t,g)
def layu(t,g=.075): q=tt(.85); put(fx,np.sin(2*np.pi*np.cumsum(520*(110/520)**(q/.85)*(1+.02*np.sin(2*np.pi*9*q)))/SR)*np.sin(np.pi*q/.85)**.6,t,g); put(fx,boing(95,.4),t+.82,g*1.6); put(fx,tong(480,.2),t+1.30,.20)
def ting(t,g=.05,f=2100,pan=0): q=tt(.7); put(fx,(np.sin(2*np.pi*f*q)*np.exp(-q*9)+.6*np.sin(2*np.pi*f*2.71*q)*np.exp(-q*16)),t,g,pan)
def kipas(a,b,g=.007): q=tt(b-a); put(fx,ns(b-a,120,700)*(.75+.25*np.sin(2*np.pi*3.2*q))[:int((b-a)*SR)]*np.clip(q/.1,0,1)*np.clip((b-a-q)/.1,0,1),a,g)
def notif(t,g=.05): put(fx,gambang(88,.3),t,g); put(fx,gambang(93,.35),t+.09,g)
def langkah(t,n,d=.25,g=.12,pan=0): [put(fx,step(),t+k*d,g,pan) for k in range(n)]
def cabut(t): put(mu[:0] if 0 else fx,turun(420,60,.32)*.8,t,.05)
def lead(t0,ms,d,g=.055,pan=.3): [put(mu,gambang(m,1.),t0+k*d,g,(-1)**k*pan) for k,m in enumerate(ms) if m]
# musik
B=60/95; PR=[(45,[57,60,64]),(41,[57,60,65]),(43,[55,59,62]),(40,[56,59,64])]; MEL=[[76,None,72,None,69,72,None,71],[72,None,69,None,65,69,None,71],[74,None,71,None,67,71,None,72],[71,None,68,None,64,None,68,None]]
def lagu(a,b,lv=1.,mel=True,dr=True,n0=0):
    n=n0; t=a
    while t<b-.06:
        br=(n//8)%4; q=n%8; r,ch=PR[br]; sw=B*.07 if n%2 else 0
        if q in(0,3,4,7): put(mu,bas(r+(12 if q==3 else 0)-(5 if q==7 else 0)),t+sw,.16*lv)
        if q in(2,6): [put(mu,gambang(c,.35),t,.040*lv,.25) for c in ch]
        if dr:
            if q in(0,3,6): put(mu,tong(620 if q else 480),t+sw,.075*lv,-.3)
            if q in(2,5): put(mu,tong(860,.1),t+sw,.045*lv,.3)
            put(mu,ecek(),t+sw,(.045 if n%2 else .022)*lv,.4)
        if mel and MEL[br][q]: put(mu,gambang(MEL[br][q]),t+sw,.070*lv,-.15)
        t+=B/2; n+=1
# campur: musik turun di bawah dialog, lalu -14 LUFS dan puncak -1.5 dB
def selesai():
    global mu,fx
    def env(x,a,r):
        m=np.abs(x).max(1); b=240; k=m[:len(m)//b*b].reshape(-1,b).max(1); y=np.zeros(len(k)); v=0
        for i,q in enumerate(k): v=q+(v-q)*(a if q>v else r); y[i]=v
        return np.interp(np.arange(len(x)),np.arange(len(y))*b,y)
    g=np.clip(env(vo,.5,.975)/.18,0,1); mu*=(1-.60*g)[:,None]; fx*=(1-.25*g)[:,None]; m=(vo*1.0+mu*1.35+fx)[:N]
    def kw(x): # K-weighting BS.1770
        from scipy.signal import lfilter
        y=lfilter([1.53512485958697,-2.69169618940638,1.19839281085285],[1,-1.69065929318241,.73248077421585],x,axis=0); return lfilter([1,-2,1],[1,-1.99004745483398,.99007225036621],y,axis=0)
    def lufs(x): y=kw(x); b=int(.4*SR); h=b//4; p=np.array([(y[i:i+b]**2).mean(0).sum() for i in range(0,len(y)-b,h)]); L=-.691+10*np.log10(p+1e-12); p=p[L>-70]; k=-.691+10*np.log10(p.mean())-10; return -.691+10*np.log10(p[-.691+10*np.log10(p)>k].mean())
    def lim(x,c): # limiter pandang depan
        u=np.abs(resample_poly(x,4,1,axis=0)).max(1)[:len(x)*4].reshape(-1,4).max(1); w=int(.004*SR); from scipy.ndimage import maximum_filter1d,uniform_filter1d; k=np.minimum(1,c/(maximum_filter1d(u,2*w+1)+1e-9)); return x*uniform_filter1d(k,w)[:,None]
    for _ in range(4): m=lim(m*10**((-14-lufs(m))/20),10**(-1.7/20))
    fo=int(.25*SR); m[-fo:]*=np.linspace(1,0,fo)[:,None]; sf.write(H/"mix.wav",m,SR,subtype="PCM_24"); print("LUFS",round(lufs(m),2),"puncak dB",round(20*np.log10(np.abs(resample_poly(m,4,1,axis=0)).max()),2),"dur",round(len(m)/SR,2))
