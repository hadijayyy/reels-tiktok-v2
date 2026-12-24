from suara import *
suara(pan={"suryo":.15,"rara":.10,"lala":-.2,"bocah":.05})
# gang pagi: burung, angin
def burung(t,g=.02,p=.5):
    for i in range(int(rg.integers(2,5))): x=tt(.09); f=rg.uniform(2600,3900); put(fx,np.sin(2*np.pi*np.cumsum(f*(1+.25*np.sin(2*np.pi*11*x)))/SR)*np.hanning(len(x)),t+i*.13,g,p)
for a,b in((0,A("karton")),(A("pasrah"),A("chat")),(A("teh"),D-3)):
    put(fx,ns(b-a,200,1400),a,.0055); [burung(q,.013,rg.uniform(-.8,.8)) for q in np.arange(a+.6,b-.5,2.7)]
def jatuh(t): x=tt(.4); put(fx,ns(.4,1500,9000)*np.exp(-x*9),t,.20); put(fx,thud(110,.25),t,.45); [put(fx,gambang(96+i*3,.3),t+.03+i*.05,.045) for i in range(3)]; [put(fx,klik(),t+.2+i*.07*(1+i*.12),.07) for i in range(9)]
def kayuh(a,b): q=a; 
def rantai(a,b): [put(fx,klik(),q,.045) for q in np.arange(a,b,.075)]
def TAK(t,g=.9): put(fx,ruang(tong(900,.12)+tong(1500,.12)*.7+np.pad(ns(.05,1500,9000)*np.exp(-tt(.05)*90),(0,int(.12*SR)-int(.05*SR))),.5,.35),t,g)
def air(a,b,g=.012): put(fx,ns(b-a,1400,8000),a,g,.5)
rantai(0,.40); jatuh(.62); air(0,Z("gang"),.010); lagu(A("gang")+.7,A("sadar")-.02,.7,mel=False)
[put(fx,klik(),A("jam")+q,.18) for q in(.45,.84,1.2)]; put(fx,whoosh(.3,300,4000),A("sadar")+.15,.12); put(fx,tong(620,.2),A("sadar")+.42,.30); ting(A("sadar")+.25,.03,2600)
lagu(A("sadar")+.45,A("tak")+.1,.9); lagu(A("silang"),A("takdir"),.95); ting(s("p1")-.25,.04,2350,.2); ting(e("p1")+.10,.05,1900,.2)
TAK(A("tak")+.16,1.0); put(fx,boing(210,.35),A("tak")+.22,.08); put(fx,whoosh(.35,300,4500),A("tak")+.72,.14)
m=A("mundur"); put(fx,whoosh(.4,300,4500),m,.12)
for i in range(15): x=step()[::-1]; put(fx,x,m+.3+i*.19,.13,(-1)**i*.5)
for i in range(5): x=gambang([76,72,69,65,60][i],.6)[::-1]; put(mu,x,m+.2+i*.55,.075)
x=tt(.9); put(fx,sum(np.sin(2*np.pi*(500+700*x/.9+60*k)*x+3*np.sin(2*np.pi*(17+k)*x)) for k in(0,1))*np.hanning(len(x)),m+.8,.022,.3)
q=A("silang"); rantai(q,q+.5); jatuh(q+.76); q=A("bantal"); rantai(q+.3,q+.92); put(fx,whoosh(.2),q+.05,.08); put(fx,lp(ns(.3,60,900)*np.exp(-tt(.3)*13),700)*2,q+1.18,.55); put(fx,thud(65,.25),q+1.18,.35); air(q,Z("bantal"),.010)
lagu(A("takdir"),s("r1")-.25,.5,mel=False,dr=False); lagu(A("lembut"),s("r2")-.5,.45,mel=False,dr=False)
for k in range(3): put(fx,ns(.16,500,2600)*np.hanning(int(.16*SR))*(.6+.4*np.sin(2*np.pi*28*tt(.16))),A("sedot")+.05+k*.21,.075,.1)
put(fx,tong(620,.2),A("inget")+.14,.25); put(fx,turun(400,1100,.25),A("inget")+.08,.03); lagu(A("inget")+.3,A("karton")-.05,.8,mel=False)
lead(A("karton")+.05,[76,72,69,72,74,71,67,71,72,69,76,81],.36); put(mu,pad([57,64,69],Z("stiker")-A("karton")),A("karton"),.022); put(fx,pop(700),A("stiker")+.04,.10); notif(A("stiker")+.76,.07)
put(mu,pad([53,57,60,64],Z("chat")-A("pasrah")),A("pasrah"),.028); lead(A("pasrah")+.1,[72,0,69,0,65,0,64],.40,.05)
put(fx,pop(620),A("chat")+.32,.09); put(fx,pop(760),e("n9")+.24,.12); put(fx,whoosh(.2,900,7000),e("n9")+.24,.07)
lagu(A("teh"),A("ronda")-.05,.95); [put(fx,lp(ns(.12,200,900)*np.hanning(int(.12*SR)),700),A("teh")+.42+i*.19,.30) for i in range(3)]; ting(s("p2")-.2,.045,2350,.2); air(A("mangga"),Z("mangga"),.013)
stop=e("d4")+.12; put(fx,whoosh(.4,200,4000),A("ronda")-.05,.16); put(fx,thud(58,.45),A("ronda")+.12,.4); lagu(A("ronda"),stop,1.18); put(mu,pad([57,60,64,69,76],stop-A("ronda")),A("ronda"),.036); [put(mu,tong(480,.12),A("ronda")+q*B/2,.05) for q in range(int((stop-A("ronda"))/(B/2)))]; cabut(stop)
burung(A("hening")+.5,.016,.6); put(fx,klik(),A("hening")+1.2,.05)
a=A("akhir"); x=tt(.9); put(fx,lp(ns(.9,80,1200),700)*np.sin(np.pi*x/.9)*1.6,a,.18); [put(fx,klik(),a+.1+i*.08,.05) for i in range(9)]; put(fx,np.sin(2*np.pi*100*tt(D-a))*.6+np.sin(2*np.pi*200*tt(D-a))*.3,a+.4,.006)
l=A("layu"); [put(fx,klik(),l+.1+i*.075,.10,-.1) for i in range(9)]; layu(l+.40,.07)
for i in(1.72,1.95): x=tt(.16); put(fx,np.sign(np.sin(2*np.pi*165*x))*np.hanning(len(x)),l+i,.030,.2)
selesai()
