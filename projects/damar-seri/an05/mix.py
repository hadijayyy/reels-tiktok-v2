from tegang import *
suara(pan={"kipasih":.2,"bucobek":.2,"bocah":.12})
def dengkur(a,b,g=.030):   # napas hangat rice cooker: desis pelan naik turun
    t=a
    while t<b-.2: d=min(1.3,b-t); x=tt(d); put(fx,bp(ns(d,120,900)[:len(x)],120,900)*np.sin(np.pi*x/d)**2,t,g,.1); t+=2.6
def cetek(t,g=.18): put(fx,klik(),t,g,.1); put(fx,ruang(tong(700,.06),.2,.1),t+.02,g*.4,.1)
def ketuk(t,n=3,g=.20,j=.30,p=.05): [(put(fx,ruang(thud(170,.10),.3,.2),t+i*j,g,p),put(fx,ruang(tong(480,.05),.3,.2),t+i*j,g*.6,p)) for i in range(n)]
def buka(t,g=.10): cetek(t,g*1.5); engsel(t+.03,.5,g*.6); put(fx,ns(1.0,900,7000)*np.exp(-tt(1.0)*3.6),t+.02,g*.7,.1)
h=X("hook"); gebrak(.02,.42); detak(.35,s("n2"),72,.36,1.3); dengung(h,X("muncul"),33,.075); gesek(.3,s("n2"),75,77,.022); dengkur(h,s("n2")); buka(s("n2")+.02,.16); gebrak(s("n2")+.05,.46,42); api(s("n2")+.05,.9,.05); seram(s("n2"),X("muncul"),(44,51,56),.034)
seram(X("muncul"),X("kabel"),(45,52,57),.034); nada(X("muncul")+.1,[57,60,64],.06); dengung(X("diam"),X("kabel"),32,.055); [put(fx,klik(),X("diam")+.9+i*.42,.05,-.3+.3*i) for i in range(3)]; k=X("kabel"); dengung(k,X("rusak"),31,.08); gebrak(s("n6")-.05,.34,48); gesek(k,X("rusak"),74,77,.022); dengkur(s("n6"),X("lapar"),.05); seram(X("rusak"),X("lapar"),(45,50,57),.030)
dengung(X("lapar"),X("sentuh"),33,.045); nada(e("n30")-.1,[57,56,51],.06); gelembung(X("mie"),X("sentuh"),9,.03); [put(fx,ns(.22,1500,6000)*np.hanning(len(tt(.22))),X("mie")+.3+i*.62,.05,.2) for i in range(4) if X("mie")+.3+i*.62<X("sentuh")]
y=X("sentuh"); detak(y,s("n8")-.1,80,.32,1.3); dengung(y,s("n8"),31,.07); gesek(y,s("n8"),75,79,.028); cetek(s("n8")+.08,.40); gebrak(s("n8")+.10,.46,50); seram(s("n8")+.2,X("pindah"),(45,51,57),.034)
p=X("pindah"); dengung(p,X("balik"),29,.085); [put(fx,ruang(thud(95,.16),.7,.4),p+.15+i*.42,.12*(1+.12*i),.1) for i in range(5) if p+.15+i*.42<X("balik")]; dengunglampu(p,X("balik"),.012); gebrak(e("n9")-.35,.30,46)
seram(X("balik"),X("tahu"),(45,50,57),.032); langkah(X("balik")+.1,5,.42,.10); gebrak(cap("n11",1)-.05,.24,54); t=X("tahu"); dengung(t,X("mandi"),30,.085); tali(t+.4,.08); gesek(s("n13")-.1,X("mandi"),76,79,.026); gebrak(s("n13")-.05,.30,46)
m=X("mandi"); put(fx,ns(max(.3,s("n37")-m),900,8000),m,.022,.3); [tetes(s("n37")+i*.5,.06,.3) for i in range(4)]; gebrak(s("n37")-.03,.26,50); dengung(s("n37"),X("loak"),31,.07)
seram(X("loak"),X("bunyi"),(45,51,57),.032); w=cap("n32",1); gebrak(w-.06,.20,60); [put(fx,klik(),w+.08+i*.10,.16*(.88**i),-.2-.08*i) for i in range(9)]; tarik(w,.6,.05)
b=X("bunyi"); malam(b,X("ngetuk"),.006); dengung(b,X("ngetuk"),30,.08); ketuk(e("n14")+.10,3,.32); detak(X("ngetuk"),X("suruh"),76,.36,1.2); gesek(X("ngetuk"),X("suruh"),75,78,.028); gebrak(s("k2")-.08,.32,46); ketuk(e("k2")-.05,2,.16); seram(X("suruh"),X("siap"),(43,48,52),.038); gebrak(cap("c2",1)-.05,.26,50)
q=X("siap"); seram(q,X("meledak"),(45,48,52,57),.038); [gebrak(q+.1+i*.62,.24,54) for i in range(3)]; put(fx,ruang(tong(410,.25),.5,.3),q+.15,.16); tali(q+.75,.06); nada(e("n15")-.4,[57,60,64,69],.05); dengung(X("meledak"),X("tarik"),32,.06); api(e("d4")+.02,.5,.14)
r=X("tarik"); detak(r,s("n18")-.1,104,.38,1.5); dengung(r,s("n18")-.05,31,.085); [tali(r+.1+i*.6,.10,.1) for i in range(8) if r+.1+i*.6<s("n18")-.1]; gesek(r,s("n18")-.05,74,80,.030); seram(X("bertiga"),s("n18")-.05,(45,51,56),.032); gebrak(X("bertiga")+.02,.30,48)
# dia nangis: semua tegangnya jatuh, tinggal tetesan
c=s("n18"); gebrak(c-.06,.22,58); [tetes(c+.2+i*.55,.07,.1,900) for i in range(int((X("selimut")-c)/.55))]; nada(c+.1,[69,67,64,60],.05,.35); seram(X("nangis"),X("selimut"),(45,48,52,57),.028); dengung(X("henti"),X("selimut"),33,.045)
l=X("selimut"); seram(l,X("listrik"),(45,52,57,60),.034); kain(l+.2,.7,.09); dengkur(l+.8,X("listrik"),.045); nada(s("n21"),[60,64,67],.05,.25); dengunglampu(X("listrik"),X("melek"),.008); nada(e("d5")+.05,[57,60,63],.06)
g=X("melek"); dengung(g,X("twist")-.05,33,.055); gebrak(cap("n22",1)-.05,.24,48); nada(cap("n22",1)+.2,[64,67,72],.06,.3); seram(X("lihat"),X("twist")-.05,(45,52,57),.030)
# kejutan: semuanya mati dulu
z=X("twist"); gebrak(s("k3")-.06,.26,54); gebrak(s("k4")-.05,.20,60); nada(e("k4")+.05,[60,64,67,72],.09,.25); dengkur(e("k4"),X("subuh"),.045)
seram(X("jelas"),X("subuh"),(45,52,57,60),.036); malam(X("tunggu"),X("subuh"),.007); [kain(X("tunggu")+.4+i*.7,.2,.03) for i in range(2)]
f=X("subuh"); nada(f+.05,[60,64,67],.05,.3); buka(cap("n25",1)+.02,.12); seram(f,X("telur"),(48,55,60,64),.040); seram(X("telur"),X("retak"),(48,52,57,60),.036); gebrak(e("n26")-.35,.24,56); nada(e("n26")-.25,[64,67,72],.06,.18)
i0=X("retak"); detak(i0,X("bayi")-.1,70,.34,1.4); [put(fx,klik(),i0+.12+i*.21+.05*(i%2),.16,.1*(i%3-1)) for i in range(9) if i0+.12+i*.21<X("bayi")-.1]; dengung(i0,X("bayi")-.05,36,.05)
v=X("bayi"); put(fx,pop(420,.14),v+.12,.32); put(fx,klik(),v+.10,.20); [ting(v+.25+i*.09,.045,1900+i*260,.1) for i in range(4)]; seram(v,X("mirip"),(48,55,60,64),.034); dengung(X("mirip"),X("papa")-.05,33,.05); gebrak(s("c3")+.1,.18,60); nada(e("d3")+.02,[57,60,63],.05)
a1=X("papa"); nada(e("a1")+.08,[60,64,67,72,76],.08,.16); seram(e("a1")+.1,X("layu")+.8,(48,55,60,64),.030); a=X("akhir"); malam(a,X("layu")+1.6); layu(X("layu")+.35,.06)
v=cap("n38",1); [tali(v+i*.30,.07,.05) for i in range(int(max(1,(e("n39")-v)/.30)))]; gesek(v,X("mandi")-.05,74,78,.024); gebrak(v-.05,.26,48)
selesai()
