from suara import *
suara(pan={"rara":.2,"tatik":.15,"ito":.2,"damarbaru":.2,"damar":-.05})
def nada(t,ms,g=.11,d=.16): [put(mu,gambang(m,1.),t+i*d,g) for i,m in enumerate(ms)]
def seram(a,b,ms=(45,51,57),g=.045): put(mu,pad(list(ms),b-a),a,g)
def malam(a,b): put(fx,ns(b-a,120,600),a,.005); [put(fx,np.sin(2*np.pi*4300*tt(.05))*np.hanning(len(tt(.05))),t+j*.07,.006,-.6) for t in np.arange(a+.5,b-.4,1.7) for j in range(3)]
def desis(a,b,g=.03): put(fx,ns(b-a,2500,9000),a,g,-.2)
X=lambda n:A(n)
kipas(0,X("tujuh"),.005); kipas(X("menang"),X("tunggu"),.005); malam(X("tujuh"),X("pilih")); malam(X("tunggu"),X("temu"))
put(fx,ns(.25,1200,6000)*np.hanning(int(.25*SR)),.04,.12); nada(.05,[64,68,71],.11); seram(0,X("buku"),(45,52,56),.028); put(fx,boing(200,.4),cap("n1",1),.06); lagu(X("buku"),X("cu1")-.05,.7,mel=False); put(fx,thud(60,.5),X("cu1")+.02,.35); seram(X("cu1"),X("sop"),(44,50,56))
lagu(X("sop"),X("air")-.05,.75); [put(fx,tong(2200,.06),X("sop")+.25+i*.3,.04,.3) for i in range(3)]; desis(X("air"),X("motor"),.035); put(fx,boing(170,.45),cap("n4",1),.08); lagu(X("motor"),X("kertas")-.05,.7,mel=False)
put(fx,ns(.25,1500,7000)*np.hanning(int(.25*SR)),X("kertas")+.03,.12); nada(cap("n5",1),[56,59,62],.10); seram(X("kertas"),X("jaket"),(44,50,56,59),.04); ting(X("jaket")+.1,.05,2600); lagu(X("jaket"),X("tempe")-.05,.6,mel=False); put(fx,thud(110,.25),X("tempe")+.02,.35); lagu(X("tempe"),X("jadi")-.05,.65,mel=False); nada(cap("n20",1),[56,59,62],.09)
seram(X("jadi"),X("karton"),(45,51,57,60),.05); put(fx,thud(50,.8),s("n7")+.02,.35); k=X("karton"); lead(k+.05,[69,72,76,74,72,69,67,64,67,69,72,71,69],.36); put(mu,pad([53,57,60],Z("karton")-k),k,.022); put(fx,sorak(1.2,12),cap("n9",1)-.1,.045)
seram(X("tujuh"),X("dalam"),(33,45,51,57),.055); put(fx,thud(48,1.0),cap("n10",1),.45); [put(fx,tong(700+60*i,.08),X("enam")+.12+i*.16,.10) for i in range(6)]; engsel(X("intip")+.15,.9,.05); langkah(X("intip")+.1,3,.3,.06)
d=X("dalam"); seram(d,X("pilih"),(45,52,57,59),.045); [put(fx,ns(.5,2500,9000)*np.hanning(int(.5*SR)),q,.03,.1) for q in np.arange(d+.3,X("pilih")-.5,1.3)]; put(fx,ruang(thud(46,1.0),.8,.5),s("n14")+.05,.55); nada(s("n14"),[57,60,63],.12); put(fx,boing(230,.4),s("n21")+.9,.05)
lagu(X("pilih"),s("r3")-.05,.55,mel=False); put(fx,boing(140,.5),e("r3")+.05,.10); m=X("menang"); lead(m+.05,[57,60,64,69],.15,.09); lagu(m+.3,cap("n17",1)-.05,1.1); [put(fx,ns(.20,1500,6500)*np.hanning(int(.20*SR)),X("sapu")+.05+i*.285,.10) for i in range(int((X("piring")-X("sapu"))/.285))]
[put(fx,tong(2400+200*(i%3),.06),X("piring")+.1+i*.16,.05) for i in range(int((cap("n17",1)-X("piring")-.3)/.16))]; q=cap("n17",1)-.05; [put(fx,ruang(tong(1700+rg.uniform(0,2200),.25),.4,.3),q+rg.uniform(0,.35),.20,rg.uniform(-.4,.4)) for i in range(12)]; put(fx,ruang(ns(.5,2500,10000)*np.exp(-tt(.5)*9),.4,.3),q,.35)
desis(X("masak"),X("cicip"),.03); lagu(X("masak"),s("i2")-.05,1.0); put(fx,ns(.7,150,2500)*np.exp(-tt(.7)*4),s("i2")-.25,.30); cabut(s("i2")-.1); lagu(X("cicip"),X("beda")-.05,.55,mel=False); put(fx,boing(180,.45),e("r4")+.05,.08); lagu(X("beda"),X("tunggu")-.05,.7,mel=False)
t=X("tunggu"); seram(t,X("twist"),(33,45,50,56),.06); [put(fx,ruang(tong(1500 if i%2 else 1250,.05),.2,.15),t+.1+i*.5,.06,-.4) for i in range(int((cap("n19",1)-t)/.5))]; engsel(cap("n19",1)-.05,1.0,.08); [put(fx,ruang(thud(54,.3),.4,.3),z,.42) for z in np.arange(X("temu")+.05,X("twist")-.2,.6)]
put(fx,boing(160,.5),e("m1")+.04,.09); cabut(X("twist")+.05); put(fx,tong(900,.12),e("t3")+.08,.14); lagu(e("t3")+.2,s("t5")-.1,.9); put(fx,boing(210,.4),e("r5")+.08,.08); cabut(s("t5")-.05); g=X("tagih"); seram(s("t5"),X("akhir"),(45,51,57),.04); put(fx,thud(50,.9),e("t5")+.1,.4)
w=X("layu"); layu(w+.30,.08); put(fx,ns(.25,1200,6000)*np.hanning(int(.25*SR)),w+1.15,.12); put(fx,thud(110,.2),w+1.35,.35)
selesai()
