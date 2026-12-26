"""Perkakas suara seri Anomali: tegang, jarang, serius. Lucunya datang dari cerita, jadi nggak ada boing."""
from suara import *
X=lambda n:A(n)
def nada(t,ms,g=.10,d=.16,p=0): [put(mu,ruang(gambang(m,1.2),1.2,.5),t+i*d,g,p) for i,m in enumerate(ms)]
def dengung(a,b,m=33,g=.075):   # drone: dua oktaf + kuint, filter buka-tutup pelan
    d=b-a; q=tt(d); f=hz(m); x=sum(np.sin(2*np.pi*f*k*(1+c)*q+p)/k**1.1 for k in (1,2,3,4,6) for c,p in ((0,0),(.0021,1),(-.0017,2))); put(mu,np.tanh(x*.35)*(.7+.3*np.sin(2*np.pi*.11*q))*np.clip(q/.9,0,1)*np.clip((d-q)/.25,0,1),a,g)
def seram(a,b,ms=(45,51,57),g=.040): put(mu,pad(list(ms),b-a),a,g)
def gesek(a,b,m0=74,m1=75,g=.022,p=.25):   # biola digesek tegang, makin keras
    d=b-a; q=tt(d); f=hz(m0+(m1-m0)*q/d); w=2*np.pi*np.cumsum(f*(1+.004*np.sin(2*np.pi*6.3*q)))/SR; x=sum(np.sin(k*w)/k for k in range(1,9))+.25*np.random.default_rng(3).standard_normal(len(q)); put(mu,ruang(bp(x,500,6500)*np.clip(q/d,0,1)**1.6*np.clip((d-q)/.04,0,1),.8,.3),a,g,p)
def detak(a,b,bpm=66,g=.34,naik=1.):   # jantung; naik>1 = makin cepat
    t=a; 
    while t<b-.1: k=(t-a)/max(.1,b-a); put(fx,thud(52,.28),t,g); put(fx,thud(46,.26),t+.17,g*.7); t+=60/(bpm*(1+(naik-1)*k))
def gebrak(t,g=.5,f=44): put(fx,ruang(thud(f,1.1)+.35*ns(1.1,60,900)*np.exp(-tt(1.1)*9),1.4,.6),t,g)
def tarik(t,d=.9,g=.09): q=tt(d); put(fx,ns(d,400,7000)*(q/d)**3,t-d,g)   # suara kesedot sebelum potongan
def malam(a,b,g=.007): put(fx,ns(b-a,90,500),a,g*.9); [put(fx,np.sin(2*np.pi*(4200+90*(j%2))*tt(.05))*np.hanning(len(tt(.05))),t+j*.07,g,-.6) for t in np.arange(a+.4,b-.4,1.9) for j in range(3)]
def angin(a,b,g=.030): d=b-a; q=tt(d); put(fx,ns(d,150,900)*(.55+.45*np.sin(2*np.pi*.35*q+1))*np.clip(q/.3,0,1)*np.clip((d-q)/.3,0,1),a,g)
def dengunglampu(a,b,g=.006): q=tt(b-a); put(fx,sum(np.sin(2*np.pi*100*k*q)/k for k in (1,2,3,5,7))*np.clip(q/.1,0,1)*np.clip((b-a-q)/.1,0,1),a,g,.2)
def kain(t,d=.35,g=.07,p=0): put(fx,ns(d,900,5200)*np.hanning(int(d*SR))*(.6+.4*np.sin(2*np.pi*17*tt(d))),t,g,p)
def tali(t,g=.06,p=0): q=tt(.38); put(fx,bp(np.sign(np.sin(2*np.pi*np.cumsum(70+130*q/.38+30*np.sin(2*np.pi*9*q))/SR))*(.4+.6*rg.random(len(q))),300,3200)*np.hanning(len(q)),t,g,p)
def tetes(t,g=.05,p=0,f=1100): q=tt(.12); put(fx,ruang(np.sin(2*np.pi*np.cumsum(f*(1+1.6*q/.12))/SR)*np.exp(-q*38),.5,.4),t,g,p)
def gelembung(a,b,n=5,g=.035,p=.1): r=np.random.default_rng(int(a*100)); [tetes(a+(b-a)*r.random(),g*(.5+.5*r.random()),p,380+500*r.random()) for _ in range(int((b-a)*n))]
def cebur(t,g=.3): put(fx,ruang(thud(70,.5)+.8*ns(.5,300,5000)*np.exp(-tt(.5)*9),.9,.4),t,g); gelembung(t+.2,t+1.0,9,.05)
def motor(a,b,g=.040,f0=62,f1=62,p=0):   # mesin bebek
    d=b-a; q=tt(d); f=f0+(f1-f0)*q/d; w=np.cumsum(f*(1+.02*np.sin(2*np.pi*5.1*q)))/SR; x=np.exp(-6*((w)%1))-.2; put(fx,lp(bp(x+.10*rg.standard_normal(len(q)),45,2400),1500)*np.clip(q/.15,0,1)*np.clip((d-q)/.15,0,1),a,g,p)
def goreng(a,b,g=.035,p=0,k=1): d=b-a; q=tt(d); put(fx,ns(d,2800,11000)*(.6+.4*rg.random(len(q)))*np.linspace(1/k,1,len(q))*np.clip(q/.3,0,1)*np.clip((d-q)/.2,0,1),a,g,p); r=np.random.default_rng(7); [put(fx,klik(),a+d*r.random(),g*2.2,p+.3*r.random()) for _ in range(int(d*9))]
def napas(t,d=.9,g=.05,p=.5): q=tt(d); put(fx,ns(d,350,2300)*np.sin(np.pi*q/d)**2,t,g,p)
def nyala(t,g=.10): put(fx,ruang(tong(3100,.12)+.5*np.pad(klik(),(0,int(.12*SR)-len(klik()))),.4,.3),t,g)
def api(t,d,g=.10): q=tt(d); put(fx,ns(d,110,1900)*(np.exp(-q*7)*1.5+.55)*np.clip((d-q)/.1,0,1),t,g)
def tuts(t,g=.05): put(fx,klik(),t,g*2); put(fx,np.sin(2*np.pi*1250*tt(.05))*np.hanning(len(tt(.05))),t,g)
