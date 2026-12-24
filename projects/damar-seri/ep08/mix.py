from suara import *
suara(pan={"rara":.15,"tatik":.15,"rusli":.2})
def kulkas(a,b,g=.02): x=tt(b-a); put(fx,(np.sin(2*np.pi*50*x)+.6*np.sin(2*np.pi*100*x)+.25*np.sin(2*np.pi*150*x))*(.8+.2*np.sin(2*np.pi*.7*x)),a,g); put(fx,ns(b-a,90,500),a,.005)
def jangkrik(a,b,g=.012):
    for t in np.arange(a,b-.4,.62): x=tt(.34); put(fx,np.sin(2*np.pi*4300*x)*(np.sin(2*np.pi*31*x)>0)*np.sin(np.pi*x/.34),t+rg.uniform(0,.08),g,rg.uniform(-.7,.7))
for a,b in((0,A("kamar")),(A("tepung"),A("jaga")+2.7)): kulkas(a,b); jangkrik(a,b,.008)
lagu(A("muka"),A("kulkas")-.03,.7,mel=False); put(fx,klik(),.10,.25); put(mu,gambang(57,.9),.15,.12); put(mu,gambang(56,.9),1.5,.10)
dok(cap("n3",0)+.75,.6); lagu(A("jejak"),A("sedot")-.02,.8,mel=False); put(fx,ns(.25,500,2600)*np.hanning(int(.25*SR)),A("jejak")+.1,.05)
def sedot(t,d,g=.09): x=tt(d); put(fx,bp(rg.standard_normal(len(x)),700,2600)*(.5+.5*np.sign(np.sin(2*np.pi*23*x)))*np.sin(np.pi*x/d),t,g,.2)
sedot(A("sedot")+.05,.62); ting(A("sedot")+.75,.05)
lagu(A("kamar"),A("karton")-.05,.85); put(mu,pad([57,60,64],A("karton")-A("kamar")),A("kamar"),.018); sedot(A("stres")+1.2,.4,.05); langkah(A("stres"),7,.48,.07)
k=A("karton"); lead(k+.05,[76,72,69,72,74,71,67,71,72,69,76,81],.34); put(mu,pad([57,64,69],Z("karton")-k),k,.022); put(fx,whoosh(.25),k-.05,.12); put(mu,pad([57,60,64,69],Z("insting")-A("insting")),A("insting"),.035); put(fx,boing(230,.35),A("insting")+.35,.05)
t0=A("tepung"); [put(fx,bp(rg.standard_normal(int(.28*SR)),1800,7000)*np.hanning(int(.28*SR)),t0+.1+i*.42,.06,-.1) for i in range(int((Z("tepung")-t0)/.42))]; lagu(t0,A("jaga")-.05,.65,mel=False); [put(fx,bp(rg.standard_normal(int(.16*SR)),300,1500)*np.hanning(int(.16*SR)),s("t1")+i*.22,.05,.3) for i in range(5)]
j=A("jaga"); jangkrik(j,j+2.7,.022); put(mu,turun(300,140,.8),j+1.7,.05)
for i in range(3): x=tt(.55); put(fx,lp(np.sign(np.sin(2*np.pi*np.cumsum(64+12*np.sin(2*np.pi*x/.55))/SR))*np.sin(np.pi*x/.55)**2*(.5+.5*np.sin(2*np.pi*24*x)),600),j+.9+i*.75,.06)
def ayam(t,g=.05):
    q=0
    for d,f0,f1 in((.14,620,760),(.12,700,840),(.22,760,980),(.55,980,560)): x=tt(d); f=np.linspace(f0,f1,len(x)); ph=2*np.pi*np.cumsum(f*(1+.02*np.sin(2*np.pi*28*x)))/SR; put(fx,ruang((np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3*ph))*np.sin(np.pi*x/d)**.5,.5,.3),t+q,g,.4); q+=d+.05
ayam(j+3.25)
for i in range(6): x=tt(.09); put(fx,np.sin(2*np.pi*np.cumsum(rg.uniform(2800,3800)*(1+.2*np.sin(2*np.pi*12*x)))/SR)*np.hanning(len(x)),j+3.6+i*.28,.013,.5)
kulkas(j+3.1,A("sofa"),.012); dok(A("pagi")+.05,.5); put(mu,pad([53,57,60,64],A("sofa")-A("pagi")),A("pagi"),.032)
stop=e("d7")+.10; so=A("sofa"); lagu(so,A("lama")-.03,.8,mel=False); put(fx,ns(.18,200,900)*np.hanning(int(.18*SR)),A("lama")+.12,.12,.3); put(fx,thud(90,.2),A("lama")+1.0,.35,.3)
tu=A("tunjuk"); put(fx,whoosh(.25),tu,.22); put(fx,ruang(thud(52,.8),.6,.4),tu+.24,.6); put(mu,pad([45,57,60,64,69],A("jalan")-tu),tu+.2,.05); lagu(tu+.25,stop,1.12); langkah(A("jalan"),11,.35,.10); put(mu,pad([57,60,64,69,76],stop-A("cctv")),A("cctv"),.036); cabut(stop)
a=A("akhir")
for i in range(int((D-a)/.45)): put(fx,bp(rg.standard_normal(int(.24*SR)),250,1200)*np.hanning(int(.24*SR)),a+i*.45,.035,.3)
put(fx,klik(),a+.20,.15); l=A("layu"); layu(l+.35,.08); put(fx,tong(520,.07),l+1.98,.32); put(fx,tong(640,.05),l+2.09,.14); dok(l+2.12,.35)
selesai()
