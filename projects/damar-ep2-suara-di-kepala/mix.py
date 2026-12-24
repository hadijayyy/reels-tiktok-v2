"""Musik 95 bpm (kentongan, gambang, bas), efek suara, campur dialog -> build/mix.wav. python mix.py"""
import json,pathlib,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
H=pathlib.Path(__file__).parent; SR=48000; TL=json.load(open(H/"build/www/tl.json")); D=TL["dur"]; N=int(D*SR); SH={h["name"]:h for h in TL["shots"]}; LN=TL["lines"]; rg=np.random.default_rng(7)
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
R={}
for i,l in LN.items():
    x,_=sf.read(H/f"build/seg/{i}.wav"); w=l["who"]
    if w in("suara","sinetron"): x=tvfx(x,w); x=ruang(x,.35 if w=="suara" else .6,.12 if w=="suara" else .13); put(vo,x,l["s"],1.05 if w=="suara" else 1.2); u=l["e"]-l["s"]; put(fx,ns(u+.3,1800,7000)*np.hanning(int((u+.3)*SR))**.3,l["s"]-.12,.010); put(fx,klik(),l["s"]-.10,.10)
    elif w=="ibu": x=bp(x,330,3300,3); x=np.tanh(x*2.4)/1.8; put(vo,x,l["s"],1.0,-.12)
    else:
        lebar={"rusli":.10,"ito":.05}.get(w,.035) if i[0]!="n" else .015; put(vo,ruang(bp(x,70,15000,1)if 1 else x,.28,lebar),l["s"],1.0,{"rara":.12,"ito":.12}.get(w,0))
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
lagu(A("n1")+.02,s("s1")+.10,.9,mel=False); lagu(A("r1")+.05,s("s2")-.12,.85,mel=False); lagu(A("n2")+.05,cap("n2",1)-.05,.5,mel=False,dr=False)
lagu(A("gag"),s("s3")-.05,.95); lagu(A("d2"),A("sd")-.05,.95); 
# kilas balik: gambang mainan, pelan
for k,m in enumerate([76,72,69,72,74,71,67,71,72,69,76,81]): put(mu,gambang(m,1.),A("sd")+.05+k*.30,.055*(1 if k<9 else 1.2),(-1)**k*.3)
put(mu,pad([57,64,69],Z("sd")-A("sd")),A("sd"),.022)
put(mu,pad([45,52,57,60],Z("malam")-A("malam")+.1),A("malam"),.020)
for m0,m1,a,d in((76,81,A("malam")+.02,.62),(80,76,cap("s4",1)-.30,.5),(76,72,e("s4")-.05,.9)): put(mu,ruang(bp(biola(m0,m1,d),300,3800),.5,.3),a,.050,.2)
put(mu,bas(33,1.2),s("s4")-.30,.20); put(mu,pad([53,57,60,64],Z("i1")-A("d3")),A("d3"),.020)
lagu(A("m1"),s("s5")-.10,.9,mel=False); lagu(A("d4")+.02,e("d4")+.10,.6,mel=False,dr=False)
stop=e("d6")+.08 # musik mati sebelum kejutan
lagu(A("d5"),stop,1.12); put(mu,pad([57,60,64,69,76],stop-A("d5")),A("d5"),.030)
for k in range(10): put(mu,tong(480,.12),A("d6")+k*B/4,.02+.004*k,-.2)
put(mu,gambang(33,1.),s("p1")-.02,.0)
# efek: isi adegan
put(fx,ns(Z("warkop")+.2,120,900),0,.006); put(fx,whoosh(.22,500,5000),.03,.10,.2); put(fx,pop(760,.09),s("gol")+.02,.06)
r=ruang(sorak(1.9),.6,.25); put(fx,r,A("warkop")-.10,.30); put(fx,thud(60,.4),A("warkop")+.12,.30); [put(fx,step(),A("warkop")+.10+rg.uniform(0,.12),.25,rg.uniform(-.6,.6)) for _ in range(12)]; [put(fx,klik(),A("warkop")+.4+rg.uniform(0,1.0),.05,rg.uniform(-.7,.7)) for _ in range(26)]
put(fx,ns(1.2,200,1200)*np.linspace(1,0,int(1.2*SR)),A("n1"),.012)
for k in range(3): put(fx,step(),s("s1")+.10-.45*(k+1),.22)
put(fx,boing(),s("s1")+.18,.13); put(fx,whoosh(.2),s("s1")+.08,.08)
put(fx,thud(95,.15),A("r1")+.03,.22,.3); [put(fx,step(),A("r1")+.05+k*.16,.14,.3) for k in range(2)]
put(fx,pop(1300,.05),s("s2")+.32,.05,.2); put(fx,turun(300,900,.25),cap("n2",1)-.02,.03)
for k in range(5):   # sedotan
    if A("gag")+.75+k*.2<A("gag")+1.75: put(fx,ns(.16,500,2600)*np.hanning(int(.16*SR))*(.6+.4*np.sin(2*np.pi*28*tt(.16))),A("gag")+.75+k*.2,.065,.2)
for k in range(4): put(fx,klik(),A("gag")+.30+k*.35,.07,.35); put(fx,thud(230,.06),A("gag")+.31+k*.35,.05,.35)
put(fx,boing(140,.3),A("gag")+1.95,.04,-.3)
put(fx,turun(500,1500,.22),s("s3")-.18,.03); put(fx,whoosh(.18,600,6000),cap("d2",0)-.10,.10); put(fx,pop(500),cap("d2",0),.07); put(fx,pop(1150,.05),e("d2")+.12,.06,.3)
u=Z("hujan")-A("hujan"); h=ns(u+.3,900,9000)*.6+ns(u+.3,250,900); put(fx,h*np.clip(np.arange(len(h))/2400,0,1)*np.clip((len(h)-np.arange(len(h)))/9600,0,1),A("hujan"),.050); put(fx,ruang(thud(45,1.4)*1.0+lp(rg.standard_normal(int(1.4*SR)),160)*np.exp(-tt(1.4)*2.6)*2,.9,.4),A("hujan")+.02,.30)
for k in range(8): put(fx,step(),A("hujan")+.1+k*.27,.10,(-1)**k*.6)
for k in range(int(u*14)): put(fx,pop(rg.uniform(900,2000),.03),A("hujan")+rg.uniform(0,u),.018,rg.uniform(-.7,.7))
put(fx,pop(620),A("hujan")+1.0,.08)
for k in range(9): put(fx,ns(.05,2500,7000)*np.hanning(int(.05*SR)),A("sd")+.1+k*.17,.025,-.4)
for k in range(3): put(fx,turun(700+200*k,1300+200*k,.16),cap("n3",2)+k*.16,.045)
t=tt(Z("malam")-A("malam")+.1); put(fx,sum(np.sin(2*np.pi*f*t)*(np.sin(2*np.pi*r*t)>.3)*(np.sin(2*np.pi*.9*t+p)>0) for f,r,p in((4100,22,0),(4600,19,2))),A("malam"),.0045,.5); put(fx,pop(300,.08),s("s4")+.12,.10)
put(fx,klik(),A("d3")+.02,.12); put(fx,pop(980,.06),A("d3")+.05,.06); put(fx,turun(520,470,.12),e("i1")+.10,.05)
put(fx,ns(Z("m1")-A("m1"),200,900)*.8,A("m1"),.010); [put(fx,step(),A("m1")+.05+k*.2,.10,.4) for k in range(3)]
for i in("s3","s5"): put(fx,turun(400,1100,.2),s(i)-.2,.02)
# kuis: bel salah tipis, folder jatuh
t=tt(.34); put(fx,bp(np.sign(np.sin(2*np.pi*196*t))+np.sign(np.sin(2*np.pi*147*t)),200,2600)*np.clip((.34-t)/.05,0,1),e("s5")+.04,.035)
f=e("d4")+.22+.52; put(fx,thud(85,.25),f,.45,.15); put(fx,ns(.14,700,6500)*np.exp(-tt(.14)*35),f,.22,.15); put(fx,whoosh(.4,300,2500),f-.42,.07,.15); [put(fx,ns(.12,2500,9000)*np.hanning(int(.12*SR)),f+.12+k*.13,.022,.2) for k in range(3)]
put(fx,whoosh(.4,200,3500),A("d5")-.12,.14); put(fx,thud(55,.5),A("d5")+.05,.30); put(fx,ruang(gambang(88,1.)+gambang(93,1.),.9,.6),cap("d5",2)+.02,.035)
put(fx,whoosh(.18),cap("d6",1)-.08,.08); put(fx,pop(700),cap("d6",1),.07)
put(fx,turun(420,60,.32)*.8,stop,.05) # musik "dicabut"
hm=tt(D-stop+.5); put(fx,np.sin(2*np.pi*100*hm)*.6+np.sin(2*np.pi*200*hm)*.3+.5*bp(rg.standard_normal(len(hm)),150,700),stop+.1,.0045)
[put(fx,step(),s("p1")-.38+k*.22,.12,.3) for k in range(2)]; put(fx,klik(),cap("p1",1)+.55,.08,.2)
a=A("layu")+.55; t=tt(.85); put(fx,np.sin(2*np.pi*np.cumsum(520*(110/520)**(t/.85)*(1+.02*np.sin(2*np.pi*9*t)))/SR)*np.sin(np.pi*t/.85)**.6,a,.075); put(fx,boing(95,.4),a+.82,.12)
put(fx,sorak(1.6)*1.,A("tvgol")+.55,0.)
r=lp(ruang(sorak(2.2),.9,.6),900); put(fx,r,s("g2")+.42,.34,.35) # sorak telat, dari jauh
# campur: musik turun di bawah dialog, lalu -14 LUFS dan puncak -1.5 dB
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
fo=int(.25*SR); m[-fo:]*=np.linspace(1,0,fo)[:,None]; sf.write(H/"build/mix.wav",m,SR,subtype="PCM_24"); print("LUFS",round(lufs(m),2),"puncak dB",round(20*np.log10(np.abs(resample_poly(m,4,1,axis=0)).max()),2),"dur",round(len(m)/SR,2))
