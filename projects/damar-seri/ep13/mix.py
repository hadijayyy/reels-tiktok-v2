from suara import *
suara(pan={"rara":.2,"tatik":.15,"ito":.25,"damar":-.05})
def nada(t,ms,g=.11,d=.16): [put(mu,gambang(m,1.),t+i*d,g) for i,m in enumerate(ms)]
def lonceng(t,g=.06): [put(fx,np.sin(2*np.pi*f*tt(2.))*np.exp(-tt(2.)*q),t,g*a) for f,q,a in((392,2.2,1),(787,3,.5),(1180,4.5,.35),(1810,7,.2))]
def malam(a,b): put(fx,ns(b-a,120,600),a,.005); [put(fx,np.sin(2*np.pi*np.cumsum(rg.uniform(2600,3500)*(1+.2*np.sin(2*np.pi*11*tt(.1))))/SR)*np.hanning(len(tt(.1))),t,.007,.6) for t in np.arange(a+.7,b-.2,2.3)]
malam(0,A("karton")); malam(A("kena"),D)
[put(fx,whoosh(.16,600,5000),.05+i*.17,.05) for i in range(3)]; lonceng(s("n1")-.05,.07); put(mu,pad([45,52,56],A("sapa")),0,.035); put(fx,boing(180,.4),cap("n1",1),.06)
p=A("sapa"); langkah(p+.05,9,.30,.12,.2); lagu(p,e("d1")+.05,.8); cabut(e("d1")+.1); put(mu,pad([45,51,57],Z("sapa")-e("d1")-.4),e("d1")+.4,.045); [put(fx,np.sin(2*np.pi*4300*tt(.05))*np.hanning(len(tt(.05))),e("d1")+.35+j*.07,.03,-.4) for j in range(3)]
f=A("foto"); lonceng(f+.02,.08); put(mu,pad([44,50,56,59],Z("foto")-f),f,.045); nada(cap("n3",1),[56,59,62],.09); put(fx,thud(70,.4),A("kasur")+.02,.4); lagu(A("kasur"),A("ingat")-.05,.7,mel=False); lagu(A("ingat"),A("baca")-.05,.6,mel=False); nada(cap("n5",1),[69,72,76],.07,.1)
b=A("baca"); put(mu,pad([45,52,57,60],Z("baca")-b),b,.050); lonceng(b+.05,.05); put(fx,ns(.35,1200,5000)*np.hanning(int(.35*SR)),b+.1,.05); put(fx,boing(150,.5),A("lama")+.02,.08); lagu(A("lama")+.3,A("karton")-.05,.7,mel=False)
k=A("karton"); lead(k+.05,[69,72,76,74,72,69,67,64,67,69,72,71,69],.36); put(mu,pad([53,57,60],Z("karton")-k),k,.022); put(fx,pop(900,.06),cap("n7",2),.10); put(fx,pop(600,.06),cap("n7",2)+.85,.08); put(mu,pad([45,52,57],Z("kena")-A("kena")),A("kena"),.035); lonceng(A("kena")+.05,.05)
t=A("tembok"); langkah(t+.08,6,.10,.16); put(fx,ruang(thud(85,.35),.4,.3),t+.70,.85); put(fx,tong(420,.2),t+.70,.25); [put(fx,np.sin(2*np.pi*(1900+300*i)*tt(.12))*np.hanning(len(tt(.12))),t+.95+i*.13,.025) for i in range(4)]
q=A("pamit"); lead(q+.1,[64,67,72,71,67,64,65,69,72],.42,.05); put(mu,pad([53,57,60,64],Z("pamit")-q),q,.040); put(fx,boing(230,.4),A("ito")+.02,.09); stop=s("t2")-.12
lagu(A("denger")+.02,A("twist"),1.1); nada(A("denger"),[72,76,79,84],.08,.08); cabut(A("twist")+.02); lonceng(A("twist")+.12,.03); put(fx,ruang(tong(700,.12),.3,.2),s("t2")+.45,.14); lagu(A("jujur"),A("akhir")-.1,.55,mel=False)
v=A("layu"); layu(v+.30,.08); put(fx,pop(520,.10),v+1.1,.10); put(fx,np.sin(2*np.pi*4300*tt(.05))*np.hanning(len(tt(.05))),v+1.4,.03,-.4); put(fx,np.sin(2*np.pi*4300*tt(.05))*np.hanning(len(tt(.05))),v+1.5,.03,-.4)
selesai()
