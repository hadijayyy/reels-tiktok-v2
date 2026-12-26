from suara import *
suara(telp=("y1",),pan={"rara":.2,"tatik":.15,"ito":.15,"rusli":.2,"kinan":.2,"damar":-.05})
def nada(t,ms,g=.11,d=.16): [put(mu,gambang(m,1.),t+i*d,g) for i,m in enumerate(ms)]
def seram(a,b,ms=(45,51,57),g=.045): put(mu,pad(list(ms),b-a),a,g)
def malam(a,b): put(fx,ns(b-a,120,600),a,.005); [put(fx,np.sin(2*np.pi*4300*tt(.05))*np.hanning(len(tt(.05))),t+j*.07,.006,-.6) for t in np.arange(a+.5,b-.4,1.7) for j in range(3)]
def petasan(t,g=.5,pan=0):
    put(fx,turun(700,2400,.55),t-.55,.018,pan); put(fx,ruang(thud(58,.7),.8,.5),t,g,pan); x=tt(1.1); put(fx,ns(1.1,1800,9000)*np.exp(-x*3.2)*(rg.random(len(x))>.55),t+.08,.05*g/.5,pan)
def terompet(t,f=440,d=.5,g=.03,pan=.2): x=tt(d); q=2*np.pi*np.cumsum(f*(1+.03*np.sin(2*np.pi*7*x)))/SR; put(fx,bp(sum(np.sin(n*q)/n for n in range(1,8)),350,3500)*np.clip(x/.04,0,1)*np.clip((d-x)/.08,0,1),t,g,pan)
X=lambda n:A(n)
langkah(.05,8,.17,.13,.3); seram(0,X("jagung"),(45,52,56),.032); nada(.05,[57,56]); put(fx,boing(170,.4),cap("n1",1),.06); lagu(X("pamit")+.05,X("jagung")-.05,.65,mel=False); [put(fx,klik(),s("n2")+.2+i*.05,.05,.3) for i in range(6)]
lagu(X("jagung"),X("heran")-.05,.75,mel=False); put(fx,thud(85,.25),X("jagung")+.04,.4); put(fx,thud(75,.25),cap("n3",1),.4); put(fx,ns(.3,300,2500)*np.exp(-tt(.3)*12),X("arang")+.05,.16)
seram(X("heran"),X("jalan"),(44,50,56)); put(fx,ns(X("ibu")-X("jalan"),100,500),X("jalan"),.010); lagu(X("jalan"),X("ibu")-.05,.6,mel=False); lead(X("ibu")+.1,[69,67,64,62,60],.42,.05); seram(X("ibu"),X("tv"),(45,52,57),.03)
v=X("tv"); [put(fx,tong(980,.10),v+.05+i*.5,.09) for i in range(int((X("tahu")-v)/.5))]; seram(v,X("tahu"),(45,48,51),.035); put(fx,thud(50,.9),X("tahu")+.02,.4); lagu(X("tahu")+.2,X("karton")-.05,.6,mel=False)
k=X("karton"); lead(k+.05,[69,72,76,74,72,69,67,64,67,69,72,71,69],.36); put(mu,pad([53,57,60],Z("karton")-k),k,.022); seram(X("sepi"),X("tanya"),(45,52,57),.035); lagu(X("tanya"),X("tekad")-.05,.55,mel=False)
t=X("tekad"); lead(t+.05,[57,60,64,69,72],.30,.06); put(mu,pad([53,57,60,64],X("kumpul")-t),t,.045); lagu(X("kumpul"),X("dosa1")-.05,.7,mel=False)
for n,l in(("dosa1","d4"),("dosa2","d5"),("dosa3","d6")): put(fx,thud(70,.35),X(n)+.02,.40); seram(X(n),e(l),(50,53,57),.022); put(fx,boing({"dosa1":230,"dosa2":200,"dosa3":120}[n],.5),e(l)+.05,.10)
put(fx,ns(.8,200,900)*np.hanning(int(.8*SR)),e("d6")+.35,.03); [put(fx,np.sin(2*np.pi*4300*tt(.05))*np.hanning(len(tt(.05))),X("diem")+.15+j*.07,.035,-.4) for j in range(3)]; lagu(s("n15"),X("naik")-.1,.5,mel=False)
malam(X("naik"),X("ledak")); langkah(X("naik")+.1,10,.18,.10,-.2); seram(X("naik"),X("api"),(45,52,56,59),.045); seram(X("api"),X("hitung"),(44,51,56),.045); q=ns(X("titip")-X("api"),900,7000); put(fx,q*(lp(np.abs(rg.standard_normal(len(q))),40)>.86),X("api"),.03); [put(fx,klik(),X("api")+r*(X("titip")-X("api")),.10,.3) for r in rg.random(14)]
h=X("hitung"); [put(fx,ruang(thud(54,.3),.4,.3),q,.5) for q in np.arange(h+.05,s("i2"),.55)]; seram(h,X("ledak"),(44,50,56,59),.06); x=tt(max(.3,X("ledak")-s("i2"))); put(fx,ns(X("ledak")-s("i2"),400,6000)*np.linspace(0,1,int((X("ledak")-s("i2"))*SR))**2,s("i2"),.09)
L=X("ledak"); petasan(L+.03,1.0); [petasan(q,.34+.12*rg.random(),rg.uniform(-.6,.6)) for q in np.arange(L+.9,X("tahunbaru"),.85)]; [petasan(q,.15,rg.uniform(-.7,.7)) for q in np.arange(X("tahunbaru")+.4,D-.6,1.25)]
put(fx,sorak(X("tahunbaru")-L)*1.0,L+.1,.05); terompet(s("n19")-.35,392,.4,.02); terompet(X("sakit")+.05,523,.35,.03); cabut(L)
stop=s("d9")-.25; lagu(e("r4")+.1,stop,1.0); terompet(e("r4")+.08,440,.45,.035); terompet(X("jelas")+.05,587,.3,.022,-.3); cabut(stop); nada(X("tahunbaru")+.05,[72,76,79,84],.07,.09)
w=X("layu"); layu(w+.30,.08); terompet(w+1.25,262,.7,.035)
selesai()
