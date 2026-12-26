from suara import *
suara(pan={"yanto":.15,"rara":.15})
def mal(a,b,g=.007): put(fx,ns(b-a,150,1100),a,g)
def pel(a,b,d=.92,g=.05):
    for t in np.arange(a,b-.3,d): x=tt(d*.8); put(fx,bp(rg.standard_normal(len(x)),500,2600)*np.sin(np.pi*x/x[-1])**2,t,g,-.1)
for a,b in((0,A("karton")),(A("atas"),A("chat"))): mal(a,b)
pel(0,A("manajer")); lagu(A("punya")-.05,A("palem")-.05,.85,mel=False); lagu(A("rebut"),A("beda")+.6,.9); lagu(A("beda")+.75,A("karton")-.05,.75,mel=False)
put(fx,gambang(100,.5),.25,.05); ting(A("jam")+.2,.05,2600)
m=A("manajer"); [put(fx,tong(900,.06),m+q,.22) for q in np.arange(0,.75,.27)]; put(fx,turun(1500,700,.16),m+.86,.05); [put(fx,tong(1000,.06),m+1.25+i*.15,.24*(1-i*.08)) for i in range(9)]
dok(cap("n3",1)-.02,.6); pel(A("elegan"),A("palem"),1.4,.05); lead(A("elegan")+.1,[69,None,72,76,None,74,72,None,69],.36,.04)
p=A("palem"); put(fx,pop(480),p+.62,.10); put(fx,pop(560),p+.80,.10); x=tt(1.35); put(fx,ruang(lp(ns(1.35,120,1600)*np.sin(np.pi*x/1.35)**.5*(1+.5*np.sin(2*np.pi*27*x)),1200)*1.5,.3,.2),p+1.45,.30); put(mu,gambang(57,.7),p+.05,.10); put(mu,gambang(64,.7),p+1.2,.07)
put(fx,whoosh(.2),A("rebut")+.02,.14); put(fx,tong(420,.2),A("rebut")+.22,.35); pel(A("lolos"),A("gaji"),.62,.06); [put(fx,klik(),q,.03) for q in np.arange(A("gaji"),A("karton"),.21)]; put(fx,ns(A("karton")-A("gaji"),60,260),A("gaji"),.02)
[put(fx,thud(120,.12),A("masalah")+.42+i*.40,.35) for i in range(2)]
k=A("karton"); put(fx,lp(ns(Z("karton")-k,45,240)*(1+.4*np.sin(2*np.pi*7*tt(Z("karton")-k))),300),k,.16); lead(k+.05,[72,76,79,76,74,71,67,71,72,76,72,69],.34); put(mu,pad([57,64,69],Z("karton")-k),k,.022)
c=cap("n6",2)+.35
for i in range(3): x=tt(.7); put(fx,lp(np.sign(np.sin(2*np.pi*np.cumsum(70+14*np.sin(2*np.pi*x/.7))/SR))*np.sin(np.pi*x/.7)**2*(.5+.5*np.sin(2*np.pi*26*x)),600),c+i*1.0,.09,.2)
lagu(A("atas"),A("ngaku")-.05,.75,mel=False); langkah(A("atas"),14,.30,.10); pel(A("atas"),A("seragam"),.7,.05); put(fx,ns(.35,600,3000)*np.hanning(int(.35*SR)),e("y4")+.1,.06,.3)
put(mu,pad([57,60,64,69],A("ajak")-A("ngaku")),A("ngaku"),.04); ting(cap("n7",0)+.25,.05); put(mu,pad([53,57,60,64],A("stan")-A("ajak")),A("ajak"),.03); [put(mu,gambang(q,.6),A("ajak")+i*.9,.06) for i,q in enumerate([57,60,57,64,62])]
put(fx,ns(.3,600,4000)*np.hanning(int(.3*SR)),A("stan")+.1,.12); put(fx,thud(150,.12),A("stan")+.55,.2); lagu(A("stan"),A("iba")-.05,.6,mel=False); lead(A("iba")+.05,[76,None,72,None,69,None,64],.42,.04)
sd=e("d4")+.12; x=tt(.6); put(fx,bp(rg.standard_normal(len(x)),700,2600)*(.5+.5*np.sign(np.sin(2*np.pi*23*x)))*np.sin(np.pi*x/.6),sd,.09,.2)
q=A("chat"); [put(fx,klik(),q+.1+i*.085,.05) for i in range(13)]; put(fx,pop(700),q+1.22,.08); notif(q+1.95,.07); put(mu,gambang(57,.8),q+2.5,.09)
h=A("hotel"); stop=e("d5")+.10; engsel(h,.5,.05); put(fx,ruang(thud(60,.5),.8,.5),h+.42,.4); lagu(h+.02,stop,1.15); put(mu,pad([57,60,64,69,76],stop-h),h,.036)
L=stop-h; n=np.zeros(int(L*SR))
for i in range(int(L*70)):
    j=int(rg.uniform(.3,L-.05)*SR); y=ns(.03,900,5200)*np.exp(-tt(.03)*130); y=y[:len(n)-j]; n[j:j+len(y)]+=y*rg.uniform(.3,1)
put(fx,ruang(n,.7,.4)[:len(tt(L))]*np.clip((L-tt(L))/.4,0,1)*np.where(tt(L)>A("siap")-h,.45,1),h,.10); cabut(stop)
a=A("akhir"); y=s("y7"); put(fx,ruang(lp(ns(.45,300,2600)*np.hanning(int(.45*SR)),2200),.3,.2),a+.02,.10); put(fx,klik(),y-.12,.30); put(fx,pop(900,.05),y-.10,.10)
def spidol(t,d): x=tt(d); put(fx,bp(rg.standard_normal(len(x)),1400,4200)*(.6+.4*np.sin(2*np.pi*38*x))*np.sin(np.pi*x/d)**.5,t,.055,.3)
c2,c3=cap("y7",2),cap("y7",3); spidol(y+.15,.6); spidol(c2-.15,.25); spidol(c2+.10,.25); spidol(c2+.35,max(.25,c3-c2-.35)); spidol(c3,.4)
l=A("layu"); put(fx,klik(),l+.10,.32); layu(l+.55,.08); dok(l+1.35,.5)
selesai()
