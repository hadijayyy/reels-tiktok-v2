from tegang import *
suara(pan={"kipasih":.2,"bucobek":.2,"poling":.18})
# pembuka: jantung + hantaman pas "anget"
gebrak(.02,.42); detak(.35,X("beli")-.1,70,.36); dengung(0,X("beli"),33,.07); gesek(.3,X("beli")-.02,75,76,.020); put(fx,thud(48,.8),cap("n1",1)+.02,.35); dengunglampu(X("beli"),X("malam"),.005)
seram(X("beli"),X("ikat"),(45,52,57),.036); nada(X("beli")+.1,[57,60,64],.07); [put(fx,ruang(tong(520,.08),.3,.2),s("n4")+.1+i*.45,.09,.3) for i in range(3)]; malam(X("malam"),X("ikat")); kipas(X("malam"),X("ikat"),.006)
i=X("ikat"); gebrak(cap("n6",1)-.03,.34,50); tali(i+.12,.07); dengung(i,X("kipas"),32,.06)
seram(X("kipas"),X("simpul"),(45,50,57),.034); kipas(X("kipas"),X("simpul"),.010); [tali(X("simpul")+.2+k*.75,.07,-.2+.2*k) for k in range(3)]; seram(X("simpul"),X("bungkus"),(44,51,56),.040); nada(cap("n8",0),[56,59,62],.08)
b=X("bungkus"); kain(b+.05,.6,.10); tarik(b+.02,.6,.06); dengung(b,X("cobek"),31,.075); gesek(b,X("cobek")-.05,74,77,.024); detak(b+.2,X("cobek"),84,.28)
dengunglampu(X("cobek"),X("sendiri"),.010); seram(X("cobek"),e("c2"),(43,50,55),.036); gebrak(e("c2")+.06,.42); [put(fx,klik(),e("c2")+.02+k*.09,.10,.2) for k in range(5)]
n=X("sendiri"); malam(n,X("kios")); dengung(n,X("kios"),33,.07); gesek(e("n10")-.2,X("kios"),76,78,.026); gebrak(s("n10")+.9,.22,56); angin(X("kios"),X("kompor"),.03); seram(X("kios"),X("kompor"),(45,51,57),.036); nada(s("n28"),[57,56,51],.09)
k=X("kompor"); api(k,X("rekam")-k,.05); dengung(k,X("rekam"),31,.09); gebrak(cap("n12",0),.30)
r=X("rekam"); tuts(r+.35,.06); seram(r,X("layar"),(45,52,57),.032); [put(fx,np.sin(2*np.pi*1500*tt(.06))*np.hanning(len(tt(.06))),r+.5+j*.8,.022,.2) for j in range(3)]
# rekaman: cuma dengung listrik + langkah guling
l=X("layar"); put(fx,ns(X("buang")-l,1500,7000),l,.008); dengunglampu(l,X("buang"),.012); gebrak(cap("n14",1)+.02,.50); dengung(cap("n14",1),X("tatap"),30,.09); detak(X("tatap"),X("ngiket"),54,.34); gesek(X("tatap")+.1,X("ngiket"),72,73,.020); [put(fx,ruang(thud(80,.2),.5,.3),X("ngiket")+.2+j*.35,.18) for j in range(3)]; tali(X("ngiket")+.6,.08); tali(s("n29"),.08); dengung(X("ngiket"),X("buang"),32,.06)
u=X("buang"); put(fx,whoosh(.5),u+.25,.16); cebur(u+1.30,.32); angin(u,X("pulang"),.035); seram(u,X("pulang"),(45,50,57),.034)
p=X("pulang"); [tetes(p+.15+j*.42,.06,.1*(j%3)) for j in range(6)]; dengung(p,X("tambang"),31,.075); gebrak(cap("n18",0),.26)
g=X("tambang"); [tali(g+.15+j*.40,.10,-.2) for j in range(6)]; seram(g,X("kebalik"),(45,52,57),.034); gebrak(X("kebalik")+.04,.40); tali(X("kebalik")+.2,.07); dengung(X("kebalik"),X("pura"),32,.07)
# puncak: nggak ada musik, cuma jantung dan napas
q=X("pura"); malam(q,X("napas"),.005); detak(q,s("p1")-.35,62,.34,1.5); dengung(X("napas"),s("p1")-.2,29,.085); napas(X("napas")+.1,1.0,.07); napas(X("napas")+1.6,1.0,.09); gesek(s("n23"),s("p1")-.2,77,80,.030); napas(s("p1")-.18,.3,.04)
t=X("teriak"); gebrak(t+.02,.60); api(t,X("lampu")-t,.20); put(fx,ns(.5,1500,9000)*np.exp(-tt(.5)*7),t,.20)
m=X("lampu"); nyala(m+.05,.14); nyala(m+.19,.10); dengunglampu(m,X("twist"),.007); kipas(m,X("twist"),.008); seram(m+.3,X("ngaku"),(45,50,57),.030); nada(s("p2")-.1,[57,60,64],.05); seram(X("ngaku"),e("p4"),(45,52,55),.032); gebrak(e("p4")+.15,.18,60)
# kejutan: semua suara mati dulu
w=X("twist"); gebrak(s("k5")-.05,.34,50); y=X("sunyi"); dengung(e("k5")+.05,X("anget"),33,.06); nada(e("k5")+.10,[57,60,63,68],.10,.22); kain(y+.2,.5,.05)
seram(X("anget"),X("akhir"),(45,52,57,60),.034); nada(s("p5"),[60,64,67],.05); [put(fx,ruang(thud(75,.22),.6,.4),X("pindah")+.22+j*.455,.20*(.86**j)) for j in range(6)]; dengunglampu(X("pindah"),X("akhir"),.006)
a=X("akhir"); malam(a,X("layu")+1.6); dengung(a,s("d5")-.25,33,.05); kipas(s("d5")-.2,X("layu")+1.7,.010); layu(X("layu")+.35,.06)
selesai()
