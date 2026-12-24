from suara import *
suara(telp=("i1","i2"),pan={"hendra":-.12,"buhendra":.15})
def detik(a,b,g=.05): [put(fx,ruang(tong(1500 if i%2 else 1250,.05),.2,.15),a+i*.5,g,-.4) for i in range(int((b-a)/.5))]
def sore(a,b): put(fx,ns(b-a,120,700),a,.005); [put(fx,np.sin(2*np.pi*np.cumsum(rg.uniform(2600,3500)*(1+.2*np.sin(2*np.pi*11*tt(.1))))/SR)*np.hanning(len(tt(.1))),t,.007,.6) for t in np.arange(a+.7,b-.2,2.3)]
for a,b in((0,A("chat")),(A("kemarin"),A("karton")),(A("jaring"),A("telpon")),(A("mulai"),D)): sore(a,b)
detik(.05,A("kontrak"),.10); detik(A("kemarin"),A("karton"),.035); detik(A("jaring"),A("telpon"),.035)
p=A("surat"); x=tt(1.0); put(fx,bp(rg.standard_normal(len(x)),900,3600)*np.sin(np.pi*x)**.6,p+.45,.10); put(fx,tong(1900,.06),p+1.46,.16); put(mu,gambang(57,.9),p+.1,.12); put(mu,gambang(56,.9),p+1.0,.12)
dok(cap("n2",0)+.05,.65); put(fx,boing(200,.4),A("kontrak")+.28,.06); lagu(A("kontrak")+.05,A("chat")-.02,.8,mel=False)
c=A("chat"); lagu(c,A("kemarin")-.05,.85); notif(c+.05,.06); notif(c+1.0,.06); notif(c+1.9,.06)
put(mu,pad([45,52,57],A("bukan")-A("kemarin")),A("kemarin"),.035); lagu(A("bukan"),A("langkah")-.05,.65,mel=False); put(fx,ns(.4,1200,5000)*np.hanning(int(.4*SR)),A("nangis")+.05,.05,.2)
for q in(.03,.20): put(fx,ruang(bp(ns(.11,200,1800),250,1500)*np.exp(-tt(.11)*26),.2,.2),A("siap")+q,.20)
l=A("langkah")
for i in range(8): put(fx,ruang(lp(ns(.05,120,900)*np.exp(-tt(.05)*60),700),.3,.3),l+.32+i*.095,.55,.5-.12*i)
put(fx,ruang(sum(np.pad(tong(f,.12),(0,1))[:int(.12*SR)] for f in(2300,3100,3900)),.5,.4),l+1.42,.22,.4); put(fx,ruang(ns(.32,2200,9000)*np.exp(-tt(.32)*13),.5,.35),l+1.42,.34,.4)
for i in range(6): put(fx,tong(2600+350*(i%3),.06),l+1.60+i*.07*(1+.25*i),.10*(1-i*.13),.4)
dt=l+2.45; put(fx,ruang(tong(900,.08),.4,.3),dt,.05)
put(mu,pad([53,57,60,64],Z("deg")-A("deg")),A("deg"),.045); lead(A("deg")+.08,[72,76,79,None,77,76],.36,.045)
for i in range(4): [put(fx,thud(58,.16),A("deg")+.15+i*.62+q,.30-q*.4) for q in(0,.17)]
k=A("karton"); lead(k+.05,[69,72,76,74,72,69,67,64,67,69,72,71,69],.36); put(mu,pad([53,57,60],Z("karton")-k),k,.022); w=cap("n5",2)-.2; put(fx,ns(Z("karton")-w,2200,8000)*(.7+.3*np.sin(2*np.pi*9*tt(Z("karton")-w))),w,.022); [put(fx,pop(rg.uniform(900,1500),.05),w+.4+i*.16,.05) for i in range(int((Z("karton")-w-.5)/.16))]
def centang(t): put(fx,bp(rg.standard_normal(int(.07*SR)),1800,5200)*np.hanning(int(.07*SR)),t,.16); put(fx,bp(rg.standard_normal(int(.11*SR)),1800,5200)*np.hanning(int(.11*SR)),t+.08,.20)
centang(e("h3")+.12); centang(A("kabur")+.05); lagu(A("bingung"),A("kasian")-.05,.6,mel=False); put(mu,pad([57,60,64,69],Z("kasian")-A("kasian")),A("kasian"),.04)
a=A("pasal"); lagu(a,A("telpon")-.05,.75,mel=False); x=tt(.85); put(fx,bp(rg.standard_normal(len(x)),500,2400)*np.sin(np.pi*x/.85),a+.85,.045)
t0=A("telpon")
for i in range(1): x=tt(.38); put(fx,np.sin(2*np.pi*425*x)*np.clip(x/.02,0,1)*np.clip((.38-x)/.02,0,1),t0+.02,.045)
put(fx,ns(A("mulai")-t0,200,1300),t0,.007); [put(fx,bp(rg.standard_normal(int(.10*SR)),1500,5000)*np.hanning(int(.10*SR)),A("mana")+.1+i*.24,.05) for i in range(6)]
for i in range(2): x=tt(.16); put(fx,np.sin(2*np.pi*425*x)*np.clip((.16-x)/.01,0,1),e("i2")+.14+i*.27,.035)
stop=e("d7")+.12; m=A("mulai"); put(fx,ruang(thud(52,.8),.6,.4),m+.02,.5); lagu(m,stop,1.15); put(mu,pad([57,60,64,69,76],stop-m),m,.040); put(fx,whoosh(.3),A("turun")-.02,.14); put(fx,thud(75,.3),A("turun")+.32,.4); cabut(stop)
q=A("akhir"); put(fx,thud(110,.25),q+.38,.45,.3); put(fx,tong(1700,.08),q+.40,.10,.3); put(fx,ns(.3,900,5000)*np.exp(-tt(.3)*12),q+.50,.14,.3); detik(q+.6,D-.2,.05)
def meong(t,g=.10,d=.42): x=tt(d); u=x/d; f=np.interp(u,[0,.25,.6,1],[480,760,700,430]); ph=2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*22*x)))/SR; y=sum(np.sin(n*ph)/n**1.1 for n in range(1,9)); y=bp(y,500,3200); put(fx,ruang(y*np.sin(np.pi*u)**.7,.3,.2),t,g,.15)
v=A("layu"); layu(v+.30,.08); dok(v+1.08,.45); [put(fx,ns(.05,1500,6000)*np.exp(-tt(.05)*50),v+1.45+i*.20,.13,.1) for i in range(3)]; meong(v+2.05,.075)
selesai()
