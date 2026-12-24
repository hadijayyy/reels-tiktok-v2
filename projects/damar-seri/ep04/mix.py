from suara import *
suara(toa=("t1",),pan={"kinan":-.15})
# suasana stasiun: gemuruh ruang besar + langkah jauh
put(fx,ns(A("karton"),120,900)*.8,0,.008); put(fx,ns(D-A("merah"),120,900)*.8,A("merah"),.008); [put(fx,ruang(step(),.8,.5),q,.03,rg.uniform(-.8,.8)) for q in np.arange(.2,A("karton"),.63)]
lagu(A("natap")+.02,A("jodoh"),.7,mel=False); lagu(A("jodoh"),A("pindah")-.05,.95); lagu(A("sendiri"),A("dada"),.6,mel=False,dr=False); put(mu,pad([57,60,64],A("dada")-A("sendiri")),A("sendiri"),.018)
lead(A("dada")+.05,[76,79,81,None,79,76,72],.30,.06); lagu(A("berdiri"),A("karton")-.05,.85); lead(A("karton")+.05,[76,72,69,72,74,71,67,71,72,69,76,81],.34); put(mu,pad([57,64,69],Z("wkwk")-A("karton")),A("karton"),.022)
lagu(A("merah"),A("kereta"),.7,mel=False); lagu(A("kereta"),A("pergi"),.8,mel=False); put(mu,pad([53,57,60,64],A("sobek")-A("pergi")),A("pergi"),.030); lead(A("pergi")+.1,[72,0,69,0,65,0,64,0,60,0,57],.42,.05)
stop=e("d5")+.08; lagu(A("sobek"),stop,1.12); put(mu,pad([57,60,64,69,76],stop-A("sobek")),A("sobek"),.036); cabut(stop)
q=A("jam")
while q<Z("jam"): put(fx,klik(),q,.28); q+=.5
put(fx,klik(),A("jam")+.52,.45); put(fx,tong(620,.2),A("jodoh")+.62,.30); put(fx,boing(220,.35),A("jodoh")+.60,.08); put(fx,ns(.2,900,5000)*np.hanning(int(.2*SR)),A("tiket")+.02,.10)
def decit(t,d=.24,g=.10,f=760): x=tt(d); put(fx,ruang(bp(np.sign(np.sin(2*np.pi*np.cumsum(f+130*np.sin(np.pi*x/d)+25*np.sin(2*np.pi*37*x))/SR)),500,4800)*np.sin(np.pi*x/d)**.6,.4,.2),t,g); put(fx,thud(130,.12),t+d*.9,.16)
w=(Z("pindah")-A("pindah"))/3; [decit(A("pindah")+i*w-.06,.26,.075+.025*i,700+70*i) for i in range(3)]; [put(mu,tong(620+120*i,.2),A("pindah")+i*w+.45,.10) for i in range(3)]
decit(A("sendiri")+.10,.16,.05,900); put(fx,ns(.18,1500,7000)*np.hanning(int(.18*SR)),A("sendiri")+.55,.05); ting(e("k3")+.02,.04,2200,-.2)
[decit(cap("n6",i)-.02,.18,.055,640+60*i) for i in range(4)]; x=tt(.8); put(fx,ns(.8,400,2200)*np.sin(np.pi*x/.8)**2*np.exp(-x*2),cap("n6",3)+.45,.09,-.2)
[put(fx,ns(.22,1200,7000)*np.exp(-tt(.22)*14),A("karton")+.55+i*.75,.13) for i in range(3)]; notif(A("wkwk")+.02,.07)
for i in(.55,1.5): x=tt(.12); put(fx,np.sin(2*np.pi*1480*x)*np.hanning(len(x)),A("merah")+i-.15,.045,-.2)
# kereta datang, berhenti, berangkat
a=A("kereta"); n=3.2; x=tt(n); put(fx,(lp(rg.standard_normal(len(x)),220)*2.2+.25*ns(n,300,2600))*np.sin(np.pi*np.clip(x/n,0,1))**1.2,a-.7,.30,.3); [put(fx,thud(75,.16)+np.pad(thud(75,.1),(0,int(.06*SR)))[:int(.16*SR)],a-.3+i*(.20+.03*i),.20,.3-.05*i) for i in range(9)]
def peluit(t,d,g): x=tt(d); put(fx,ruang(sum(np.sin(2*np.pi*f*x+.3*np.sin(2*np.pi*5*x)) for f in(622,740,932))*np.clip(x/.06,0,1)*np.clip((d-x)/.2,0,1),1.,.5),t,g)
for i,m in enumerate((72,76,79)): put(fx,ruang(gambang(m,1.2),.9,.5),s("t1")-.62+i*.17,.07)
b=A("sobek"); x=tt(.62); put(fx,ns(.62,1500,9000)*(.5+.5*np.abs(np.sin(2*np.pi*21*x)))*np.clip(x/.03,0,1)*np.clip((.62-x)/.05,0,1),b+.36,.30); peluit(b+.02,.9,.035)
n=D-b; x=tt(n); rum=(lp(rg.standard_normal(len(x)),200)*2+.2*ns(n,300,2200)[:len(x)])*np.clip(x/1.2,0,1)*np.clip((n-x)/(n*.8),0,1); put(fx,rum,b,.14,-.3); q=b+.9; dt=.52
while q<D-1.4: put(fx,thud(72,.14),q,.16*np.clip((D-q)/6,0.15,1),-.35); put(fx,thud(72,.14),q+.09,.12*np.clip((D-q)/6,.15,1),-.35); dt=max(.30,dt*.93); q+=dt
put(fx,thud(90,.2),A("kursi")+.32,.26); decit(A("kursi")+.10,.2,.05,600); put(fx,pop(900,.06),A("akhir")+.3,.05,-.2)
l=A("layu"); layu(l+.40,.07); [put(fx,ns(.10,2000,8000)*np.hanning(int(.10*SR)),l+q,.05) for q in(1.33,1.58)]
selesai()
