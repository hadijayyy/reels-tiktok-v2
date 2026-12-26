from tegang import *
suara(pan={"kipasih":.2,"bucobek":.2,"poling":.1,"ufoso":.18,"lelo":.05})
def tingting(t,g=.10,n=5,p=0):   # sendok ngetok mangkok: ting, ting ting ting ting
    for i in range(n): x=tt(.55); put(fx,ruang((np.sin(2*np.pi*2350*x)+.6*np.sin(2*np.pi*3910*x)+.35*np.sin(2*np.pi*6120*x))*np.exp(-x*13)*np.minimum(1,x*2500),.7,.3),t+(0 if not i else .34+(i-1)*.15),g*(.8+.2*(i%2)),p)
def ufo(a,b,g=.05,m=57):          # dengung piringan: dua nada berdekatan yang berayun
    d=b-a
    if d<=0: return
    x=tt(d); v=(np.sin(2*np.pi*hz(m)*x+3*np.sin(2*np.pi*.8*x))+np.sin(2*np.pi*hz(m)*1.012*x)+.5*np.sin(2*np.pi*hz(m+12)*x+2*np.sin(2*np.pi*3.1*x)))*(.75+.25*np.sin(2*np.pi*5.2*x)); put(mu,ruang(v*np.minimum(1,x*3)*np.minimum(1,(d-x)*4),.8,.4),a,g*.5)
h=X("hook"); gebrak(.02,.42); ufo(h,X("bunyi"),.060); dengung(h,X("bunyi"),33,.075); tarik(.1,1.2,.05); gebrak(cap("n1",1),.30,50); gesek(.5,X("bunyi")-.03,75,77,.020); seram(s("n2"),X("bunyi"),(45,51,57),.030)
b=X("bunyi"); malam(b,X("satu"),.007); tingting(s("n3")+.55,.12,5,-.3); dengung(e("n3"),X("satu")+.1,31,.06)
seram(X("satu"),X("dua"),(45,50,57),.034); gebrak(cap("n4",1)-.02,.26,50); kain(s("n5")-.1,.4,.06); put(fx,klik(),X("hape")+.1,.14,.2); nada(e("n6")-.5,[57,60,63],.07)
d=X("dua"); dengung(d,X("kipas"),32,.07); [put(fx,ruang(tong(620,.06),.5,.3),d+.3+k*.30*.86**k,.07*.85**k,.2) for k in range(7)]; gebrak(cap("n8",1)-.03,.30,48); gesek(d,X("kipas")-.03,74,76,.020)
seram(X("kipas"),X("lubang"),(45,51,57),.030); l=X("lubang"); angin(l,X("tetangga"),.045); gebrak(l+.02,.36,46); dengung(l,X("tetangga"),30,.08); seram(X("tetangga"),X("cobek"),(45,50,57),.030); [put(fx,ruang(tong(900+k*130,.12),.4,.3),s("n28")-.1+k*.13,.06,.3) for k in range(3)]
seram(X("cobek"),X("tiga"),(43,50,55),.032); nada(s("c1")-.05,[57,60,64],.05); t=X("tiga"); ufo(t,X("nagih"),.045); tingting(t+.05,.07,3,-.3); gebrak(cap("n10",1)-.02,.32); dengung(t,X("nagih"),32,.07); dengung(X("nagih"),X("pola"),33,.05); nada(s("n30"),[57,56,51],.07)
p=X("pola"); seram(p,X("jebak"),(45,51,56),.038); [put(fx,ruang(thud(150,.10),.3,.2),s("n12")+.5+k*.12,.16,-.2+.2*k) for k in range(4)]; gebrak(s("n12")+.5,.34,46)
j=X("jebak"); dengung(j,X("yakin"),31,.07); put(fx,klik(),j+1.15,.22); detak(j,X("yakin"),74,.28); seram(X("yakin"),X("terima"),(45,48,52,57),.034); gesek(X("yakin"),X("terima"),72,73,.016)
r=X("terima"); notif(r+.12,.08); detak(r,cap("n15",1),92,.36,1.4); [put(fx,klik(),r+.6+k*.11,.05,.3) for k in range(12)]; c=X("cahaya"); tarik(c-.05,1.0,.09); gebrak(cap("n15",1)-.05,.50); ufo(c,X("dalam"),.075,59); dengung(c,X("dalam"),32,.08); angin(cap("n15",1),X("dalam"),.045); gebrak(s("k2")-.05,.24,56); kain(s("k2"),.4,.08)
# di dalam piring: sunyi, dengung, kaldu
z=X("dalam"); ufo(z,X("twist"),.022,50); gelembung(z,X("twist"),46,.022,.3); dengung(z,X("pintu"),29,.07); tetes(z+.8,.06,.3); seram(X("pintu"),X("kabur"),(44,51,56),.028); gebrak(cap("n31",1),.18,52); [put(fx,klik(),X("meja")+.9+k*.2,.05,-.3+.3*k) for k in range(3)]; nada(e("p1")+.05,[57,60,63],.07); dengung(X("lapar"),X("nomor"),31,.06); nada(e("l2")+.05,[57,55,52],.06)
n=X("nomor"); tingting(n+.02,.09,2,.3); gebrak(s("n20")-.05,.44); gesek(n,X("panci"),75,78,.022); dengung(n,X("panci"),30,.08); gebrak(cap("u5",1)-.05,.22,56); q=X("panci"); goreng(q,X("nanya"),.010); gelembung(q,X("nanya"),18,.05); dengung(q,X("takut"),29,.09); gebrak(s("n22")-.05,.32,46); detak(q+.2,X("nanya"),84,.36,1.4); seram(X("takut"),X("nanya"),(44,48,51),.030)
dengung(X("nanya"),X("twist")-.05,33,.055); nada(e("u2")+.05,[56,60,63],.07)
# kejutan: semua dengung mati
w=X("twist"); gebrak(s("k4")-.06,.32,50); gebrak(s("k5")-.05,.22,58); nada(e("k5")+.05,[57,60,63,68],.09,.22)
seram(X("jelas"),X("ting"),(45,52,57,60),.034); ufo(X("jelas"),X("pulang"),.018,57); [put(fx,klik(),X("jelas")+.5+k*.5,.05,-.3+.3*k) for k in range(3)]; nada(e("u3")+.05,[60,57],.07,.25); nada(e("u4")+.02,[57,60,64],.05)
u=X("pulang"); ufo(u,X("ting"),.040); angin(u,X("ting"),.030); [(tarik(u+.05+k*.65,.5,.04),put(fx,ruang(thud(80,.2),.5,.3),u+.75+k*.65,.18,.2)) for k in range(3)]
y=X("ting"); malam(y,X("jatuh"),.007); tingting(e("n25")-.15,.12,5,-.3); dengung(y+.8,X("jatuh"),31,.06); o=X("jatuh"); hh=s("n26")+1.05; tarik(o,hh-o,.10); gebrak(hh,.62,40); put(fx,ns(1.1,300,5200)*np.exp(-tt(1.1)*4.5),hh,.26); [put(fx,ruang(tong(420+90*k,.08),.4,.3),hh+.12+k*.11,.10*.88**k,-.3+.08*k) for k in range(8)]
a=X("akhir"); malam(a,X("layu")+1.6); [put(fx,ruang(tong(500+70*k,.07),.3,.2),a+.25+k*.23,.05,.2) for k in range(3)]; nada(e("c2")+.12,[57,60,64,67],.06); layu(X("layu")+.35,.06)
put(fx,kain_ if "kain_" in globals() else klik(),X("stiker")+.1,.10); gebrak(s("n33")-.05,.26,52); nada(e("n33")+.05,[57,60,63],.05)
selesai()
