from suara import *
suara(pan={"lurah":.2,"bekal":.2,"bocah":.25,"damar":-.05})
def nada(t,ms,g=.11,d=.16): [put(mu,gambang(m,1.),t+i*d,g) for i,m in enumerate(ms)]
def seram(a,b,ms=(45,51,57),g=.045): put(mu,pad(list(ms),b-a),a,g)
def burung(a,b): put(fx,ns(b-a,120,700),a,.005); [put(fx,np.sin(2*np.pi*np.cumsum(rg.uniform(2600,3500)*(1+.2*np.sin(2*np.pi*11*tt(.1))))/SR)*np.hanning(len(tt(.1))),t,.008,rg.uniform(-.6,.6)) for t in np.arange(a+.5,b-.2,1.6)]
def blup(t,g=.2,f=150): d=.22; x=tt(d); put(fx,ruang(np.sin(2*np.pi*np.cumsum(f*(1+1.6*x/d))/SR)*np.sin(np.pi*x/d)**.6,.5,.35),t,g)
def rebana(a,b,g=.13): [put(mu,thud(130 if i%4 in(0,3) else 210,.16)+.3*ecek_(),a+i*.22,g*(1 if i%4==0 else .6)) for i in range(int((b-a)/.22))]
def ecek_(): z=ecek(); return np.pad(z,(0,max(0,int(.16*SR)-len(z))))[:int(.16*SR)]
X=lambda n:A(n)
burung(0,X("karton")); burung(X("ember"),D); put(fx,sorak(1.9),.02,.07); rebana(.02,X("angkot"),.16); nada(.04,[69,72,76,81],.10,.10)
a=X("angkot"); x=tt(2.2); put(fx,lp(ns(2.2,60,420),400)*np.exp(-x*1.1),a,.16,.3); put(fx,sum(np.sin(2*np.pi*f*tt(.18)) for f in(392,494))*np.hanning(len(tt(.18))),a+.15,.03,.3); lagu(a+.1,X("sambut")-.05,.6,mel=False)
rebana(X("sambut"),X("salam")-.05,.11); lagu(X("sambut"),X("salam")-.05,.8); put(fx,whoosh(.4),cap("n3",1)-.35,.09); ting(cap("n3",1),.05); lagu(X("salam"),X("angin")-.05,.7,mel=False); put(fx,boing(160,.45),s("n5"),.08)
lagu(X("angin"),X("makan")-.05,.65,mel=False); nada(cap("n21",0),[57,56,52],.09); seram(X("makan"),X("pilih"),(45,51,57),.035); put(fx,thud(56,.6),s("b2")+.02,.35); nada(X("kasihan")+.1,[60,59,56],.09)
p=X("pilih"); lead(p+.05,[60,64,67,72],.18,.08); lagu(p+.4,X("karton")-.05,.8); k=X("karton"); lead(k+.05,[69,72,76,74,72,69,67,64,67,69,72,71,69],.36); put(mu,pad([53,57,60],Z("karton")-k),k,.022); put(fx,boing(240,.4),s("n9"),.07); [put(fx,bp(rg.standard_normal(int(.10*SR)),900,3800)*np.hanning(int(.10*SR)),s("n9")+.25+i*.26,.06) for i in range(6)]
langkah(X("ember")+.05,12,.11,.10); [put(fx,tong(1500+200*i,.10),X("ember")+.3+i*.33,.07) for i in range(5)]; lagu(X("ember"),X("berani")-.05,.8,mel=False); lagu(X("berani"),s("c2")-.05,.65,mel=False); seram(s("c2")-.05,X("bisik"),(44,50,56),.05); put(fx,thud(52,.7),cap("c2",1)+.1,.4)
seram(X("bisik"),X("kaget"),(45,51,57,60),.05); put(fx,thud(48,.9),s("l3")+.1,.5); put(fx,boing(140,.5),X("kaget")+.02,.09); nada(X("kaget")+.05,[68,63,57],.10); lagu(X("pulang"),X("sarung")-.05,.6,mel=False); put(fx,boing(210,.4),e("l4")+.05,.08)
[put(fx,bp(ns(.18,600,4200),600,4200)*np.exp(-tt(.18)*18),X("sarung")+.12+i*.22,.14) for i in range(2)]; lagu(X("sarung"),X("plastik")-.05,.75,mel=False); put(fx,ns(.7,2500,10000)*np.hanning(int(.7*SR))*(.6+.4*np.sin(2*np.pi*17*tt(.7))),X("plastik")+.02,.05); seram(X("plastik"),X("arak"),(44,51,56),.045)
r=X("arak"); [put(mu,ruang(thud(70,.4),.5,.3),q,.42) for q in np.arange(r+.05,X("lubang")-.2,.72)]; [put(mu,tong(480,.12),q,.07) for q in np.arange(r+.41,X("lubang")-.2,.72)]; seram(r,X("lubang"),(45,52,56,57),.045); langkah(r+.05,14,.24,.10)
l=X("lubang"); seram(l,X("silakan"),(33,39,45,51),.07); [blup(q,.26,rg.uniform(90,170)) for q in np.arange(l+.4,X("silakan"),.42)]; put(fx,ns(X("silakan")-l,80,300),l,.03); [blup(q,.10,130) for q in np.arange(X("silakan")+.3,X("mohon"),.7)]
seram(X("silakan"),X("twist"),(44,50,56,59),.045); [put(fx,ruang(thud(54,.3),.4,.3),q,.4) for q in np.arange(X("mohon")+.05,X("twist")-.3,.6)]; cabut(X("twist")+.02)
put(fx,boing(150,.5),e("l7")+.05,.10); [put(fx,np.sin(2*np.pi*4300*tt(.05))*np.hanning(len(tt(.05))),X("bukan")+.12+j*.07,.035,-.4) for j in range(3)]; lagu(X("bukan")+.3,X("ayam")-.05,.5,mel=False); put(fx,tong(1900,.10),X("ayam")+.05,.12); put(fx,tong(2300,.08),X("ayam")+.17,.08)
w=X("layu"); blup(X("akhir")+.2,.12,140); layu(w+.30,.08); blup(w+1.25,.30,95)
selesai()
