from suara import *
suara(pan={"danu":.15,"rara":.15,"lurah":.2})
# orkes jauh: dangdut karangan, disaring; ramai tamu
def orkes(a,b,g=.10):
    n=int((b-a)*SR); z=np.zeros(n+SR); q=60/112/2; ms=[69,72,76,74,72,71,69,67,69,72,74,76,77,76,74,72]; ba=[45,45,52,45,43,43,50,43]
    def p(y,t,v):
        i=int(t*SR)
        if i<n: y=y[:len(z)-i]; z[i:i+len(y)]+=y*v
    for i in range(int((b-a)/q)):
        t=i*q
        if i%2==0: p(bas(ba[(i//2)%8],.35),t,.5)
        if i%4 in(2,3): p(turun(260,150,.14),t,.35)
        if i%8 in(0,5): p(thud(80,.2),t,.5)
        p(ecek()*.6,t,.3); p(gambang(ms[(i//2)%16]+(12 if i%2 else 0),.3),t,.35 if i%2==0 else .15)
    y=ruang(bp(z[:n],250,2600),.6,.35)[:n]; x=tt(n/SR)[:len(y)]; put(fx,y*np.clip(x/.25,0,1)*np.clip((b-a-x)/.12,0,1),a,g,.35)
def ramai(a,b,g=.010): x=tt(b-a); put(fx,bp(rg.standard_normal(len(x)),260,1100)*(.7+.3*np.sin(2*np.pi*1.7*x+np.sin(5*x))),a,g); [put(fx,ruang(tong(rg.uniform(2300,3400),.07),.3,.2),t,.035,rg.uniform(-.8,.8)) for t in np.arange(a+.3,b-.2,.83)]
ramai(0,A("karton")); ramai(A("kode"),A("borgol")); orkes(0,A("agen")-.02); orkes(A("geser"),A("karton")-.05,.055); orkes(A("kinclong"),A("jalan")+.80,.06)
def kresek(t,d=.14,g=.07): put(fx,ns(d,1200,4200)*np.exp(-tt(d)*9),t,g,.2); put(fx,klik(),t,.12)
put(fx,ns(.10,1500,8000)*np.exp(-tt(.10)*40),.12,.30); put(fx,ns(.07,1500,8000)*np.exp(-tt(.07)*50),.22,.18)
kresek(s("p1")-.18); kresek(e("p1")+.06,.18); kresek(s("p3")-.12); kresek(e("p3")+.05,.18)
put(fx,tong(700,.08),A("agen")+.92,.12); dok(cap("n2",1)+.05,.65); lagu(A("agen")+.02,A("geser")-.02,.85,mel=False)
g=A("geser"); lagu(g,A("minta")-.05,.8,mel=False)
for t0,n in((.25,5),(1.75,5)): langkah(g+t0,n,.14,.11,-.2)
for t0,n in((.55,5),(2.05,5)): langkah(g+t0,n,.14,.13,.3); langkah(g+t0+.02,n,.14,.10,.4)
put(fx,tong(2600,.10),g+1.1,.10); put(fx,tong(2400,.10),g+2.65,.10); langkah(A("muter"),13,.24,.08); ting(cap("n3",2)+.1,.05)
put(mu,pad([53,57,60],A("chat")-A("minta")),A("minta"),.02); f=e("d1")+.28; put(fx,klik(),f,.6); put(fx,tong(1700,.06),f+.03,.4); put(fx,klik(),f+.10,.4)
c=A("chat"); put(fx,whoosh(.2,800,5000),c+.02,.07); notif(c+.75,.07); notif(c+1.55,.07); put(mu,gambang(57,.9),c+1.62,.14); put(mu,gambang(56,.9),c+2.0,.12)
lagu(A("kenapa"),A("karton")-.05,.75,mel=False); k=A("karton"); lead(k+.05,[72,69,65,69,71,67,64,67,69,72,76,72,69],.34); put(mu,pad([53,57,60],Z("karton")-k),k,.022); put(fx,klik(),cap("n5",2)-.12,.3); put(fx,klik(),e("n5")+.05,.4); [put(fx,klik(),k+.2+i*.13,.05) for i in range(8)]
put(fx,ruang(turun(300,150,.2),.3,.2),A("kode")+.28,.06); dok(e("n6")+.05,.5); lagu(A("kinclong"),A("jalan")-.05,.55,mel=False); put(fx,ns(.25,300,2000)*np.hanning(int(.25*SR)),A("alatnya")+.03,.12)
[put(fx,ruang(tong(3000+200*(i%2),.08),.2,.2),A("suap")+.15+i*.65,.08) for i in range(3)]
j=A("jalan"); stop=e("d4")+.10; put(fx,ruang(turun(500,160,.35),.5,.4),j+.80,.10,.2); put(fx,ns(.10,300,2500)*np.exp(-tt(.1)*30),j+.85,.3); langkah(j,12,.24,.10); lagu(j+.95,stop,1.18); put(mu,pad([57,60,64,69,76],stop-j-.95),j+.95,.036)
x=tt(.7); put(fx,ruang(np.sin(2*np.pi*np.cumsum(1500+500*(1-np.exp(-x*6)))/SR)*np.sin(np.pi*x/.7),.6,.3),A("pidato")+.02,.022); q=e("d3")+.18; put(fx,ruang(tong(2900,.16),.6,.5),q,.34,.4); put(fx,ruang(tong(3300,.10),.6,.5),q+.14,.18,.4); put(fx,tong(3100,.08),q+.23,.09,.4); cabut(stop)
b=A("borgol"); [put(fx,np.sin(2*np.pi*np.cumsum(rg.uniform(2700,3700)*(1+.2*np.sin(2*np.pi*12*tt(.09))))/SR)*np.hanning(len(tt(.09))),t,.012,rg.uniform(-.8,.8)) for t in np.arange(b,D-.3,.71)]
l=A("layu"); put(fx,ns(.35,1500,7000)*np.hanning(int(.35*SR)),l+.12,.09,.3); put(fx,ns(.2,1500,7000)*np.hanning(int(.2*SR)),l+.42,.06,.3); layu(l+.65,.08); dok(l+1.5,.5); orkes(l+1.55,D,.06)
selesai()
