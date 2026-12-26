from tegang import *
suara(pan={"nagodong":.16,"kipasih":.2,"bucobek":.2,"bocah":.2})
# lagu odong-odong dari toa: melodi sendiri, pelan-pelan makin fals dan makin lambat
MEL=[72,76,79,76,74,77,81,77,76,79,84,79,77,74,71,72]
def lagu(a,b,g=.030,bpm=150,fals=0.,k0=0):
    t=a; k=k0; d=60/bpm
    while t<b-.05:
        L=min(d*1.7,b-t+.02); x=tt(L); f=hz(MEL[k%16]+fals*(.6*np.sin(k*1.7)-.5)); v=np.sin(2*np.pi*f*x+.012*np.sin(2*np.pi*5.5*x)*f/6)+.45*np.sin(4*np.pi*f*x)*np.exp(-x*9)+.25*np.sin(6*np.pi*f*x)*np.exp(-x*14)
        put(mu,np.tanh(1.6*v*np.exp(-x*4.2)*np.minimum(1,x*400))*np.minimum(1,(L-x)*60),t,g,.16); t+=d; k+=1
    return k
def roda(a,b,g=.05):
    t=a
    while t<b: put(fx,ruang(tong(300+60*((t*7)%1),.05),.2,.1),t,g*.5,-.1); t+=.34
h=X("hook"); gebrak(.02,.42); k=lagu(.1,X("lapangan"),.022,132,.6); dengung(h,X("lapangan"),33,.075); api(cap("n1",1)-.1,.7,.06); gebrak(cap("n1",1),.28,52); gesek(.5,X("lapangan")-.03,74,76,.020); roda(h,X("lapangan"))
k=lagu(X("lapangan"),X("asap"),.034,150,0,k); malam(X("lapangan"),X("asap"),.004); dengung(X("supir"),X("lagu"),33,.06); gebrak(s("n30")-.05,.18,58)
p=X("asap"); lagu(p,X("kipas"),.018,140,.4,k); dengung(p,X("kipas"),32,.07); api(cap("n6",1)-.1,.6,.09); seram(X("kipas"),X("duit"),(45,51,57),.032); lagu(X("kipas"),X("duit"),.012,140,.4)
d=X("duit"); lagu(d,X("mulut"),.020,140,.3); put(fx,kertas(),d+.5,.14) if "kertas" in globals() else kain(d+.5,.3,.10); m=X("mulut"); gebrak(m+.05,.30,50); tarik(m+.1,.5,.06); put(fx,thud(110,.12),e("n24")-.15,.30,.1); kain(e("n24")-.2,.25,.08,.1)
# dia nengok: lagu berhenti sendiri
y=X("mata"); dengung(y,X("tiga"),30,.085); detak(y+.1,X("pegang"),60,.36,1.3); tali(y+.15,.09,.2); tali(s("n9"),.10,.1); gesek(y,X("pegang"),75,78,.026); gebrak(s("g1")-.08,.40)
lagu(X("tiga"),X("sabuk"),.024,150); malam(X("tiga"),X("sabuk"),.004); q=X("sabuk"); gebrak(cap("n11",1)-.02,.44); put(fx,klik(),cap("n11",1)-.05,.30); dengung(q,X("keluar"),31,.08); tali(q+.3,.08)
k=lagu(X("keluar"),X("kemana"),.024,140,.5); roda(X("keluar"),X("kemana"),.05); seram(X("keluar"),X("kantor"),(45,50,57),.030); angin(X("lewat"),X("kantor"),.028); dengung(X("kantor"),X("kemana"),33,.05); nada(cap("n25",1),[57,60,63],.06); gebrak(s("n33"),.20,58)
c=X("kemana"); seram(c,X("terbang"),(45,51,56),.036); roda(c,X("terbang"),.04); nada(e("d2")+.05,[56,59,63],.07); gebrak(s("g2")-.05,.28,48)
f=X("terbang"); tarik(f-.02,1.1,.08); roda(f,cap("n14",1)-.1,.06); gebrak(cap("n14",1),.40); angin(f,X("rumah"),.040); dengung(f,X("awan"),32,.07); lagu(X("awan"),X("telepon"),.016,120,.8); seram(X("awan"),X("telepon"),(45,52,57),.032); dengung(X("pesawat"),X("telepon"),40,.05); put(fx,klik(),X("telepon")+.1,.12); seram(X("telepon"),X("lompat"),(45,50,57),.026)
detak(X("lompat"),s("g3")-.1,92,.34); gesek(X("lompat"),s("g3")-.1,76,79,.028); gebrak(cap("g3",1)-.05,.34,46); dengung(s("g3"),X("wasiat"),30,.08)
seram(X("wasiat"),X("petir"),(45,48,52),.034); angin(X("wasiat"),X("petir"),.026); [kain(X("wasiat")+.3+i*.35,.18,.05) for i in range(5)]; r=X("petir"); [(put(fx,ns(1.6,60,2600)*np.exp(-tt(1.6)*3.2),r+z,.34*v,p0),gebrak(r+z,.44*v,40)) for z,v,p0 in ((.12,1.,-.2),(1.35,.7,.3))]; angin(r,X("mendarat"),.050); lagu(r,X("dingin"),.018,120,1.2); dengung(r,X("dingin"),31,.08); seram(X("dingin"),X("mau"),(45,51,57),.030)
# puncak: nggak ada lagu
o=X("mau"); detak(o,X("mendarat")-.2,58,.40,1.4); dengung(o,X("mendarat"),29,.09); gesek(e("d5"),X("mendarat")-.15,77,80,.030); napas(e("d5")+.05,.9,.08,.16); gebrak(cap("g4",1)-.06,.36)
u=X("mendarat"); put(fx,thud(62,.5),u+.75,.40); roda(u+.8,u+1.5,.05); malam(u,X("twist"),.007); lagu(u+.2,s("n27")+.1,.022,110,1.0); nada(X("capek")+.1,[57,60,64],.05); napas(s("g5")-.5,.45,.05,.16); seram(X("tanya"),s("d6"),(45,51,57),.028); dengung(s("d6")-.1,X("twist")-.05,33,.06)
w=X("twist"); gebrak(s("k4")-.06,.32,50); gebrak(cap("k4",1)-.03,.24,58); nada(e("k4")+.05,[57,60,63,68],.09,.22)
i=X("hitung"); seram(i,X("cobek"),(45,52,57,60),.036); lagu(i,X("cobek"),.022,130); [put(fx,klik(),i+.15+z*.10,.07,.2) for z in range(15)]; z=X("cobek"); malam(z,X("layu")+1.6); gebrak(z+.02,.20,58); lagu(s("d7")-.05,X("layu")+1.3,.016,120,.2); layu(X("layu")+.35,.06)
v=e("n37")-.25; [put(fx,ns(.09,500,4000)*np.hanning(len(tt(.09))),v+i*.075,.10,.2) for i in range(10)]; [put(fx,np.sin(2*np.pi*(430+60*np.sin(2*np.pi*14*tt(.28)))*tt(.28))*np.hanning(len(tt(.28))),X("burung")+z,.05,.1) for z in (.1,.5)]; lagu(X("tidur"),X("telepon"),.020,96,1.1)
selesai()
