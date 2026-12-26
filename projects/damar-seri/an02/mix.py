from tegang import *
suara(pan={"lelo":.14,"kipasih":.2,"bude":.2,"warung":.2})
# mesin motor itu detak jantungnya: nadanya naik tiap Elpi makin curiga
def jalan(a,b,g=.034,f0=62,f1=62): motor(a,b,g,f0,f1); angin(a,b,.018)
h=X("hook"); gebrak(.02,.42); jalan(h,X("pesan"),.040,56,66); dengung(h,X("pesan"),33,.07); gesek(.3,X("pesan")-.03,74,76,.020); gelembung(.5,X("pesan"),6,.035); gebrak(cap("n1",1),.26,52)
malam(X("pesan"),X("datang")); nada(X("pesan")+.1,[57,60,64],.07); put(fx,klik(),e("n3")-.35,.16,.2)
d=X("datang"); motor(d,d+1.2,.036,70,48); seram(d,X("jalan"),(45,51,57),.034); malam(d,X("jalan")); gelembung(s("l2")-.1,e("l10"),8,.040); nada(e("l2")+.05,[56,59,63],.07)
jalan(X("jalan"),X("belok"),.032,60,64); dengung(X("jalan"),X("belok"),33,.055); gebrak(e("d7")+.02,.34,48); gelembung(e("d7"),e("l12"),5,.05)
jalan(X("belok"),X("jembatan"),.032,64,76); gebrak(cap("n5",1)-.02,.30,50); seram(X("belok"),X("spion"),(44,51,56),.034); dengung(X("spion"),X("bundar"),31,.075); gesek(X("spion"),X("bundar")-.05,73,76,.024); gelembung(cap("n6",1),X("bundar"),9,.045)
detak(X("bundar"),X("chat"),76,.28); seram(X("bundar"),X("argo"),(45,50,57),.032); put(fx,klik(),X("chat")+.3,.14,.2); nada(e("k1")-.1,[57,60,64],.05); dengung(X("argo"),X("jembatan"),32,.065); [put(fx,klik(),X("argo")+.2+k*.33,.07,.3) for k in range(9) if X("argo")+.2+k*.33<X("jembatan")]
# jembatan: mesin mati. tinggal angin sama tetes air
j=X("jembatan"); motor(j,j+.8,.030,60,40); angin(j,X("diam"),.040); malam(j,X("doa"),.006); dengung(j,X("culik"),30,.085); [tetes(j+1.0+k*.62,.05,.2) for k in range(5)]; gebrak(s("l5")-.35,.24,46); detak(e("l5"),X("culik"),70,.32)
seram(X("culik"),X("kejam"),(45,51,56),.038); tarik(X("kejam")-.02,.7,.06); dengung(X("kejam"),X("mohon"),31,.07); gesek(X("kejam"),s("n14")+.3,75,79,.026); put(fx,klik(),e("n14")-.25,.22); gebrak(e("n14")-.18,.56)
seram(X("mohon"),X("diam"),(45,48,52,57),.036); gelembung(s("l6"),e("l6"),10,.040); i=X("diam"); angin(i,X("doa"),.030); [tetes(i+.3+k*.7,.05,.1) for k in range(4) if i+.3+k*.7<X("foto")]; dengung(i,X("foto"),29,.07); nada(s("l7")-.1,[57,60,64,67],.06); seram(X("foto"),X("doa"),(45,50,57),.032)
jalan(X("doa"),X("titip"),.028,56,60); seram(X("doa"),X("titip"),(45,48,53),.034); goreng(X("bau")+.2,X("titip"),.012); dengung(X("titip"),X("sampai"),31,.075); motor(X("titip"),X("titip")+.7,.026,54,40); tali(X("titip")+.7,.08,.2); detak(X("gemetar"),X("sampai"),88,.32); gelembung(s("l9"),e("l9"),7,.04)
a=X("sampai"); goreng(a,X("twist"),.028,.2); seram(a,X("segar"),(45,51,57),.030); dengung(X("segar"),X("merem"),33,.07); gebrak(cap("n19",1)+.02,.42); nada(s("w1")-.1,[56,60,63],.08); detak(X("merem"),X("twist")-.1,58,.40,1.3); gesek(X("merem"),X("twist")-.1,77,80,.028)
# kejutan: semua mati, wajan doang
w=X("twist"); goreng(w,X("ingat"),.010,.2); gebrak(s("k3")-.06,.30,50); goreng(cap("k3",1)-.05,e("k3")+.3,.045,.2); nada(e("k3")+.05,[57,60,63,68],.09,.22)
seram(X("ingat"),X("pesan2"),(45,52,57,60),.036); gebrak(cap("n21",0),.16,60); nada(s("n22"),[57,60,64,69],.07); goreng(X("pesan2"),X("pulang"),.026,.2); put(fx,klik(),e("d4")+.05,.10)
jalan(X("pulang"),X("lima"),.024,60,66); seram(X("pulang"),X("besok"),(45,52,57,60),.034); [nada(X("lima")+.35+k*.16,[69+k*2],.045) for k in range(5)]; malam(X("besok"),X("layu")+1.6); nada(X("besok")+.1,[57,60,64],.05)
z=X("akhir"); motor(z,z+1.0,.030,66,46); dengung(z,s("d5")-.2,33,.05); gelembung(z+.4,e("n26"),6,.040); nada(s("d5")-.1,[57,60,64,67],.06); layu(X("layu")+.35,.06)
put(fx,klik(),X("profil")+.1,.14,.2); gebrak(cap("n31",1)-.05,.28,50); nada(e("n31")+.03,[57,60,63],.05)
selesai()
