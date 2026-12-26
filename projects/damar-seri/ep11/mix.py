from suara import *
suara(jauh=("r1","h1","r2"),telp=("h2",),pan={"tatik":.15,"rara":.2,"hendra":.2})
def malam(a,b): put(fx,ns(b-a,120,600),a,.005); [put(fx,np.sin(2*np.pi*4300*tt(.05))*np.hanning(len(tt(.05))),t+j*.07,.006,-.6) for t in np.arange(a+.5,b-.4,1.7) for j in range(3)]
for a,b in((0,A("karton")),(A("janji"),A("buka"))): malam(a,b)
def ketik(a,b,g=.05): [put(fx,klik(),t,g*rg.uniform(.6,1.1),.3) for t in np.arange(a,b,.13) if rg.random()>.25]
def nada(t,ms,g=.12): [put(mu,gambang(m,.9),t+i*.16,g) for i,m in enumerate(ms)]
dok(.04,.5); nada(.05,[57,56]); put(mu,pad([45,52,56],A("sendal")),0,.030); put(fx,boing(190,.35),A("sendal")+.02,.06)
lagu(A("sendal")+.02,A("celah")-.05,.7,mel=False); put(mu,pad([45,51,57],A("cu1")-A("celah")),A("celah"),.045); langkah(A("celah")+.5,5,.38,.10,.3)
lagu(A("cu1"),A("kuping")-.05,.7,mel=False); ting(s("n5"),.04); ketik(A("kuping")+.05,A("bisik")-.1,.035); put(mu,pad([45,52],A("bisik")-A("kuping")),A("kuping"),.03)
lagu(A("bisik"),A("karton")-.05,.75,mel=False); put(fx,thud(60,.5),s("d1")+.02,.35); nada(s("d1"),[57,60,63],.09)
k=A("karton"); lead(k+.05,[69,72,76,74,72,69,67,64,67,69,72,71,69],.36); put(mu,pad([53,57,60],Z("karton")-k),k,.022); put(fx,boing(240,.35),cap("n7",2),.05)
lagu(A("janji"),A("kuping2")-.05,.85,mel=False); ketik(A("kuping2")+.05,s("h1")-.05,.035); put(mu,pad([44,50,56],A("kaget")-A("kuping2")),A("kuping2"),.045); put(fx,thud(52,.7),s("h1")+.1,.35)
put(fx,boing(150,.5),A("kaget")+.02,.09); nada(A("kaget")+.05,[68,63,57],.10); lagu(A("kaget")+.3,A("buka")+.2,1.0)
[put(fx,tong(2700+q*400,.07),s("t2")+.1+q*.09,.06,-.3) for q in range(4)]
b=A("buka"); put(fx,ruang(thud(62,.6)+.8*ns(.6,300,2600)*np.exp(-tt(.6)*16),.6,.4),b+.34,.75); engsel(b+.36,.25,.05); langkah(b+.5,3,.12,.25); put(fx,whoosh(.3),b+.12,.12)
stop=s("r3")-.12; lagu(b+.5,stop,1.1); cabut(stop); ketik(A("rapat"),s("r3")-.1,.05); kipas(A("rapat"),D,.006)
put(fx,whoosh(.4),s("r4")+.12,.10); notif(A("layar")+.05,.03); ting(cap("r4",2),.05,1500); dok(cap("r4",2),.35)
v=A("layu"); layu(v+.30,.08); [put(fx,klik(),v+1.05+i*.15,.05,.3) for i in range(3)]; notif(v+1.5,.05)
selesai()
