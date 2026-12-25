from suara import *
suara(pan={"rara":.2,"mamat":.2,"damar":-.05})
def nada(t,ms,g=.11,d=.15): [put(mu,gambang(m,.9),t+i*d,g) for i,m in enumerate(ms)]
def lakban(t,d=.45,g=.09): x=tt(d); put(fx,bp(rg.standard_normal(len(x)),1200,7000)*(.6+.4*np.sin(2*np.pi*38*x))*np.sin(np.pi*x/d)**.5,t,g)
def hujan(a,b,g=.03): x=tt(b-a); put(fx,ns(b-a,900,7000)*np.clip(x/.3,0,1)*np.clip((b-a-x)/.3,0,1),a,g); [put(fx,pop(rg.uniform(900,2200),.04),t,.02,rg.uniform(-.6,.6)) for t in np.arange(a+.1,b-.1,.09)]
def cap_(t,g=.6): put(fx,ruang(thud(95,.2)+.6*ns(.2,200,2500)*np.exp(-tt(.2)*40),.25,.2),t,g)
kipas(0,A("gelap")+.4,.005); kipas(A("karton"),D,.005)
cap_(.03,.45); nada(.05,[64,69,71]); put(mu,pad([45,52,57],A("isi")),0,.028); put(fx,boing(190,.35),cap("n1",1),.06); lagu(A("label"),A("isi")-.05,.7,mel=False)
lakban(A("isi")+.02); put(fx,whoosh(.3),A("isi")+.12,.10); lagu(A("isi")+.3,A("hujan")-.05,.7,mel=False)
hujan(A("hujan"),A("berdua"),.035); hujan(A("berdua"),A("senter"),.012); put(fx,thud(48,1.0),A("hujan")+.05,.4); put(mu,pad([45,51,57,60],A("berdua")-A("hujan")),A("hujan"),.05); nada(s("n4"),[57,60,63],.10)
lagu(A("berdua"),A("senter")-.05,.7,mel=False); nada(cap("d1",1),[69,75,81],.07); lakban(A("senter")+.02); put(fx,whoosh(.25),A("senter")+.08,.09); put(fx,klik(),A("senter")+.42,.10)
g=A("gelap"); put(fx,klik(),g+.42,.22); put(fx,turun(220,40,.7),g+.42,.12); put(fx,klik(),g+.85,.20); put(mu,pad([44,50,56,59],Z("gelap")-g-.85),g+.85,.055); nada(g+.9,[56,59,62],.10)
k=A("karton"); lead(k+.05,[69,72,76,74,72,69,67,64,67,69,72,71,69],.36); put(mu,pad([53,57,60],Z("haru")-k),k,.026); [put(fx,bp(rg.standard_normal(int(.10*SR)),1500,5000)*np.hanning(int(.10*SR)),k+.1+i*.21,.045) for i in range(int((Z("karton")-k-.2)/.21))]; nada(A("haru")+.1,[72,76,81],.07,.22)
lakban(A("helm")+.02); lagu(A("helm")+.1,cap("n9",1)-.05,.8,mel=False); put(fx,boing(150,.5),cap("n9",1),.10); lagu(A("bayi")+.1,A("mepet")-.05,.6,mel=False); put(fx,thud(70,.3),A("mepet")+.02,.35); nada(A("mepet"),[64,65,68],.09); lagu(A("mepet")+.3,A("chat")-.05,.9)
c=A("chat"); [put(fx,klik(),c+.12+i*.075,.05) for i in range(11)]; put(fx,pop(700),c+1.02,.10); put(fx,pop(760),c+1.76,.10); [put(fx,ruang(tong(1500 if i%2 else 1250,.05),.2,.15),c+.5+i*.5,.045,-.4) for i in range(4)]
n=A("numpuk"); [cap_(n+.16+i*.11,.40+.02*i) for i in range(11)]; lagu(n+.1,A("retur")+.1,1.05)
stop=s("k1")-.02; put(fx,ruang(thud(80,.3)+.8*ns(.3,300,3500)*np.exp(-tt(.3)*30),.4,.3),cap("k1",0)+.34,.75); cabut(A("retur")+.1); put(mu,pad([53,57,60],A("akhir")-A("tumpuk2")),A("tumpuk2"),.022)
[put(fx,ruang(thud(100,.15)+.5*ns(.15,400,3000)*np.exp(-tt(.15)*40),.3,.2),A("tumpuk2")+.05+i*.10,.22,-.6+.2*i) for i in range(6)]
v=A("layu"); layu(v+.30,.08); put(fx,tong(700,.12),v+1.08,.16); put(fx,tong(520,.12),v+1.20,.08); notif(v+1.5,.05)
selesai()
