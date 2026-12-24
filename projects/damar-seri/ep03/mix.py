from suara import *
suara(toa=("e1","e3"),pan={"endang":-.12,"mamat":.12,"bekal":.12})
kipas(0,A("chat")); kipas(A("nomor"),A("karton")); kipas(A("ktp"),D,.006)
# musik
lagu(A("pintu")+.02,A("dok")+.10,.7,mel=False); lagu(A("sepi"),e("n2")+.1,.6,mel=False); lagu(A("atas"),e("n4")+.2,.95)
lagu(A("mamat"),A("masuk")-.05,.75,mel=False); lead(A("masuk")+.1,[64,0,63,0,60],.30,.05); lagu(A("tisu"),A("karton")-.05,.75,mel=False)
lead(A("karton")+.05,[76,72,69,72,74,71,67,71,72,69,76,81,76],.30); put(mu,pad([57,64,69],Z("karton")-A("karton")),A("karton"),.022)
lagu(A("chat2"),A("permen")-.05,.8); put(mu,pad([53,57,60,64],A("toa")-A("permen")),A("permen"),.026); lead(A("permen")+.2,[72,0,69,0,65,0,64,0,60],.45,.045)
k=A("toa")
while k<A("naik")-.05: put(mu,tong(620,.12),k,.09,-.2); k+=max(.09,.34*(1-(k-A("toa"))/(A("naik")-A("toa"))))
stop=e("d2")+.10; lagu(A("naik"),A("nengok"),1.05); lagu(A("hadang"),stop,1.15); put(mu,pad([57,60,64,69,76],stop-A("hadang")),A("hadang"),.034); cabut(stop)
# efek
engsel(.0,.45,.07); langkah(.15,5,.27,.13,.2); engsel(1.35,.35,.05,600,420); put(fx,thud(80,.35),1.98,.38,.2)
dok(A("dok")+.18,.95); dok(A("dok")+.50,1.0); put(fx,ns(.16,900,4000)*np.hanning(int(.16*SR)),A("dok")+.24,.16); put(fx,boing(200,.3),A("dok")+.55,.07)
put(fx,klik(),s("e1")-.16,.22,-.1); put(fx,ns(.12,1500,6000),s("e1")-.13,.03,-.1); put(fx,whoosh(.35,300,3500),A("atas")-.05,.10)
for i,q in enumerate((A("chat")+.03,cap("n4",1)+.1,cap("n4",2))): notif(q,.06)
[put(fx,ns(.04,2500,8000)*np.hanning(int(.04*SR)),A("nomor")+.05+q*.09,.05*rg.uniform(.5,1)) for q in range(13)]
put(fx,ns(.3,500,3000)*np.hanning(int(.3*SR)),A("mamat")+.05,.06,.1); put(fx,thud(190,.1),A("mamat")+.28,.10,.1); ting(cap("n5",1),.025,1500)
m=A("masuk"); engsel(m,.4,.07); langkah(m+.05,4,.25,.13); put(fx,thud(80,.35),m+1.12,.40); dok(m+1.38,.75); dok(m+1.70,.8)
put(fx,ns(.5,300,1800)*np.hanning(int(.5*SR)),A("tiarap")+.05,.05); t=tt(Z("celah")-A("tiarap")); [put(fx,thud(58,.22),A("tiarap")+.3+q*.42,.30) for q in range(int((Z("celah")-A("tiarap")-.3)/.42))]; langkah(A("celah")+.2,6,.23,.16)
put(fx,whoosh(.3,300,3000),A("tisu")-.08,.10); put(fx,thud(52,.5),cap("n6",1),.40); [put(fx,klik(),A("karton")+.2+q*.31,.05,(-1)**q*.5) for q in range(11)]
a=A("chat2"); [put(fx,klik(),a+.10+q*.064+rg.uniform(0,.02),.07) for q in range(18)]; put(fx,whoosh(.15,900,6000),a+1.33,.07); notif(a+1.85,.06)
langkah(A("ktp")-.05,3,.2,.12,-.3); put(fx,whoosh(.22,600,5000),s("e2")+.32,.10); put(fx,ns(.2,2500,8000)*np.hanning(int(.2*SR)),s("b1"),.05); [put(fx,thud(210,.07),cap("b1",1)+.1+q*.35,.08) for q in range(3)]
[put(fx,ns(.07,900,3600)*np.hanning(int(.07*SR)),A("kunyah")+.12+q*.349,.07) for q in range(5)]; put(fx,pop(1500,.04),A("kunyah")+1.2,.03)
put(fx,whoosh(.22,300,4000),A("toa")-.02,.18,-.4); put(fx,klik(),s("e3")-.10,.2,-.2); put(fx,boing(180,.35),s("e3")+.2,.07)
put(fx,thud(110,.2),A("naik")+.12,.28); put(fx,whoosh(.3),A("naik"),.14); put(fx,ns(.5,300,2200)*np.hanning(int(.5*SR)),A("nengok")+.05,.07)
for q in(.175,.524): put(fx,ns(.05,900,5000)*np.exp(-tt(.05)*70),A("nengok")+.75+q,.30,.2)
put(fx,whoosh(.35,200,3500),A("hadang")-.1,.16); put(fx,thud(58,.45),A("hadang")+.08,.35); [put(mu,tong(480,.12),A("hadang")+q*B/2,.05) for q in range(int((stop-A("hadang"))/(B/2)))]
engsel(A("akhir")+.05,.5,.07); put(fx,ns(D-A("akhir"),1800,6000)*(.5+.5*np.sin(tt(D-A("akhir"))*2*np.pi*4.1))**6,A("akhir")+.4,.006,.3)
for q in(.25,.7): ting(e("e4")+q,.045,2350,.25)
l=A("layu"); [ting(l+q,g,f,.25) for q,g,f in((.72,.07,2300),(.80,.04,2900))]; layu(l+.40,.07)
selesai()
