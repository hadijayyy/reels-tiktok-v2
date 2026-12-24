"""Pahat tokoh (signed distance field) -> build/toy.bin + toy.json. Satuan: tinggi kepala = 1, telapak y=0, dagu y=2.8.
Ruang kepala: pusat kepala di origin, muka ke +z. Mesh disederhanakan supaya bidangnya kelihatan patah, kayak video episode 1."""
import numpy as np,json,os,sys
from scipy.ndimage import gaussian_filter,map_coordinates
from skimage.measure import marching_cubes
import fast_simplification as fs
F=np.float32;OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../build/www");os.makedirs(OUT,exist_ok=True)
def rgb(h):v=np.array([int(h[i:i+2],16) for i in(1,3,5)])/255;return np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)
Ln=lambda *a:np.sqrt(sum(q*q for q in a))
def ell(p,c,r):x,y,z=[p[i]-c[i] for i in range(3)];k0=Ln(x/r[0],y/r[1],z/r[2]);k1=Ln(x/r[0]**2,y/r[1]**2,z/r[2]**2);return k0*(k0-1)/np.maximum(k1,1e-6)
def cap(p,a,b,ra,rb=None):
    rb=ra if rb is None else rb;a=np.array(a,float);b=np.array(b,float);ba=b-a;h=np.clip(sum((p[i]-a[i])*ba[i] for i in range(3))/ba.dot(ba),0,1);return Ln(*[p[i]-a[i]-ba[i]*h for i in range(3)])-(ra+(rb-ra)*h)
def box(p,c,h,r):q=[np.abs(p[i]-c[i])-h[i]+r for i in range(3)];return Ln(*[np.maximum(a,0) for a in q])+np.minimum(np.maximum(q[0],np.maximum(q[1],q[2])),0)-r
def su(a,b,k):h=np.maximum(k-np.abs(a-b),0)/k;return np.minimum(a,b)-h*h*k*.25
def sx(a,b,k):return -su(-a,-b,k)
def chain(p,pts,k):
    d=None
    for(a,ra),(b,rb) in zip(pts[:-1],pts[1:]):c=cap(p,a,b,ra,rb);d=c if d is None else su(d,c,k)
    return d
mir=lambda p:(np.abs(p[0]),p[1],p[2])
out,blob={},bytearray()
def mesh(name,f,lo,hi,s,tris,flat=.5,col=None):
    ax=[np.arange(lo[i],hi[i]+s,s,dtype=F) for i in range(3)];p=np.meshgrid(*ax,indexing='ij',sparse=True)
    v=np.broadcast_to(f(p),[len(a) for a in ax]).astype(F);v=gaussian_filter(v,.5);V,T,_,_=marching_cubes(v,0);G=[gaussian_filter(q,1.0) for q in np.gradient(v)]
    if len(T)>tris:V,T=fs.simplify(V.astype(F),T.astype(np.int32),target_reduction=1-tris/len(T),agg=5)
    N=np.stack([map_coordinates(q,V.T,order=1) for q in G],1);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;P=V*s+np.array(lo)
    a,b,c=P[T[:,0]],P[T[:,1]],P[T[:,2]];fn=np.cross(b-a,c-a)
    if np.einsum('ij,ij->i',fn,N[T[:,0]]).mean()<0:T=T[:,::-1];a,b,c=P[T[:,0]],P[T[:,1]],P[T[:,2]];fn=np.cross(b-a,c-a)
    fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-12;I=T.reshape(-1);PP=P[I];NN=N[I]*(1-flat)+np.repeat(fn,3,0)*flat;NN/=np.linalg.norm(NN,axis=1,keepdims=True)+1e-9
    m={}
    for k,arr in(('p',PP),('n',NN),('c',col(PP) if col else None)):
        if arr is None:continue
        q=np.ascontiguousarray(arr,dtype=F).tobytes();m[k]=[len(blob),arr.size];blob.extend(q)
    out[name]=m;print(name,len(T),flush=True)
# ---------- kepala
def hd(p,g=0,A=.405,C=.405,B=.50):
    x,y,z=p;w=1-.20*np.clip(-y/.5,0,1)**1.4-.05*np.clip((y-.2)/.3,0,1);e=2.25
    return((np.abs(x)/(A*w))**e+(np.abs(y)/B)**e+(np.abs(z)/(C*(w*.6+.4)))**e)**(1/e)*.42-.42-g
def nose(p,s=1):
    x,y,z=p;t=np.clip((.11-y)/.235,0,1);zf=.375+.145*t;hw=(.024+.056*t)*s   # baji: pangkal sempit, ujung lebar, bawah rata
    side=(np.abs(x)-hw*np.clip((zf-z)/.12+.30,0,1.15))*.75;return np.maximum(np.maximum(side,(z-zf)*.86),np.maximum(-.128-y+.10*np.clip(z-.40,0,1),np.maximum(y-.13,.2-z)))
def head(p,A=.405,ns=1,old=0):
    d=egg(p,0,A);X=mir(p)
    d=sx(d,-ell(X,(.195,.075,.425),(.125,.080,.060)),.08)                    # rongga mata
    d=sx(d,-ell(X,(.43,-.17,.20),(.10,.14,.16)),.12)                        # pipi agak cekung
    d=su(d,nose(p,ns),.022)
    ear=sx(ell(X,(A+.035,-.02,-.03),(.045,.105,.075)),-ell(X,(A+.075,-.015,.0),(.025,.065,.04)),.02);d=su(d,ear,.03)
    if old:
        for q in([(.09,-.10,.40),(.165,-.20,.375)],[(.13,-.005,.415),(.23,-.03,.385)]):d=sx(d,-cap(X,q[0],q[1],.007),.018)
    return d
def egg(p,g=0,A=.415):
    x,y,z=p;t=np.clip(-y/.5,0,1);u=np.clip(y/.5,0,1);w=1-.27*t**1.7-.10*u**1.6;zc=1-.16*t**1.5;e=2.15
    return((np.abs(x)/(A*w))**e+(np.abs(y)/.505)**e+(np.abs(z)/(.40*zc))**e)**(1/e)*.42-.42-g
def muka(p,A=.415,ns=1,old=0,halus=0):   # tulang alis, rongga mata, tulang pipi, hidung bersudut, moncong
    d=egg(p,0,A);X=mir(p);k=1-.45*halus
    d=su(d,cap(X,(.06,.180,.345),(.29,.160,.255),.040*k,.030*k),.07);d=sx(d,-ell(X,(.182,.050,.408),(.102,.066,.070)),.06)
    d=su(d,ell(X,(.265,-.115,.235),(.085,.075,.075*k)),.10);d=sx(d,-ell(X,(.375,-.235,.20),(.07*k,.12,.15)),.10)
    d=su(d,cap(p,(0,.13,.360),(0,-.068,.372+.100*(k*.5+.5)),.020*ns,.042*ns*(k*.4+.6)),.022);d=su(d,ell(X,(.038*ns,-.090,.425*(k*.12+.88)),(.040*ns,.030,.042)),.030)
    d=su(d,ell(p,(0,-.255,.322),(.115,.085,.066)),.06)
    ear=sx(ell(X,(A+.012,-.03,-.03),(.045,.110,.070)),-ell(X,(A+.052,-.025,0),(.025,.065,.04)),.02);d=su(d,ear,.03)
    if old:
        for q in([(.10,-.12,.40),(.165,-.22,.36)],[(.13,-.03,.40),(.23,-.05,.36)]):d=sx(d,-cap(X,q[0],q[1],.008),.018)
    return d
def headcol(h):
    S=rgb(h)
    def f(P):
        x=np.abs(P[:,0]);y,z=P[:,1],P[:,2];b=np.exp(-(((x-.265)/.085)**2+((y+.115)/.07)**2))*(z>.1);n=np.exp(-((x/.07)**2+((y+.09)/.06)**2))*(z>.44);e=np.exp(-(((x-.45)/.04)**2+((y+.02)/.1)**2));t=np.clip(.55*b+.35*n+.4*e,0,.7)[:,None]
        o=np.exp(-(((x-.195)/.13)**2+((y-.10)/.075)**2))*(z>.2);return (S*(1-t)+S*np.array([1.12,.50,.42])*t)*(1-.16*o[:,None])
    return f
SK={"damar":"#c8834a","rara":"#eab98c","rusli":"#b87646","ito":"#cd9058","mamat":"#b97a48","endang":"#d9a070","kinan":"#e3ad7d","suryo":"#d59a68","melati":"#d19a6b","lala":"#c98d5c","gun":"#a96c3e","yanto":"#bf8450","bekal":"#c98f60","tatik":"#cf9766","danu":"#c58a58","lurah":"#b97d4c","hendra":"#c9905f","buhendra":"#dba477","ibu":"#c8834a","f0":"#c98a55","f1":"#b4733f","f2":"#dba271"}
LO,HI=(-.52,-.56,-.5),(.52,.54,.56)
for k,c in SK.items():
    if k!="ibu":mesh("head_"+k,(lambda p,a={"rusli":.435,"mamat":.43,"ito":.40,"rara":.41,"endang":.425,"kinan":.405,"suryo":.425,"melati":.43,"lala":.41,"gun":.445,"yanto":.42,"bekal":.43,"tatik":.44,"danu":.42,"lurah":.435,"hendra":.445,"buhendra":.435}.get(k,.415),o=k in("rusli","mamat","bekal","gun","suryo","tatik","lurah","hendra","buhendra"),h=k in("rara","endang","bekal","kinan","melati","lala","tatik","buhendra"):muka(p,a,1.15 if o else .92 if h else 1,o,h)),LO,HI,.0125,2200 if k[0]!="f" else 1700,.50,headcol(c))
grid=[];xs=np.linspace(-.36,.36,49);ys=np.linspace(-.46,.46,61);Z=np.linspace(.56,0,560)
g=np.meshgrid(xs,ys,Z,indexing="ij",sparse=True);D=np.broadcast_to(muka(g),(49,61,560))<0;surf=np.where(D.any(2),Z[D.argmax(2)],0)
# ---------- rambut
def shell(p,g,line,A=.405):return sx(egg(p,g,A),line,.03)
def zig(a,n,s):q=(a*n/np.pi+s)%1;return np.abs(q-.5)*2
def hairline(p,front,side,back,zz=.05,n=11):   # nilai >0 = di luar rambut
    x,y,z=p;a=np.arctan2(np.abs(x),z);f=np.interp(np.ravel(a),[0,.55,.95,1.25,1.5,1.75,2.2,3.15],[front,front,front-.05,side+.05,side,back+.10,back,back]).reshape(np.broadcast(x,z).shape) if False else None
    A=np.arctan2(np.abs(x),z);f=np.interp(A.reshape(-1),[0,.60,.95,1.22,1.42,1.62,2.0,3.15],[front,front,front-.02,.16,side,side+.10,back,back]).reshape(A.shape);return f-zz*zig(np.arctan2(x,z),n,.25)*(A<1.3)-y
def rdamar(p):
    x,y,z=p;a=np.arctan2(x,z);A=np.abs(a);f=np.interp(A.reshape(-1),[0,.75,1.05,1.20,1.36,1.55,1.75,2.1,3.15],[.385,.350,.27,.10,-.08,-.10,.0,-.22,-.27]).reshape(A.shape);zz=.055*zig(a,9,.22)*(A<1.1)
    d=sx(egg(p,.050),f-zz-y,.012)
    for b,e,h,w in [(-1.45,.17,.10,.10),(-1.05,.27,.15,.12),(-.66,.35,.14,.115),(-.27,.40,.11,.11),(.12,.41,.11,.11),(.50,.38,.14,.115),(.88,.31,.15,.12),(1.28,.22,.13,.11),(1.9,.26,.10,.13),(2.5,.24,.09,.13),(-1.9,.26,.10,.13),(-2.5,.24,.09,.13),(3.1,.24,.08,.13)]:
        c=np.array([np.sin(b)*.345,e,np.cos(b)*.335]);n=np.array([np.sin(b)*.55,.95,np.cos(b)*.30]);n/=np.linalg.norm(n);d=su(d,cap(p,c-n*.09,c+n*h,w,.002),.02)
    d=d+.012*np.sin(9*a+4*y)*(y>.05)+.010*np.sin(23*a)*np.sin(9*y);return sx(d,f-zz-y,.012)
dk=lambda h:(lambda P:np.broadcast_to(rgb(h),P.shape)*(1+.35*np.clip(P[:,1:2],-.3,.6)))
mesh("hair_damar",rdamar,(-.62,-.36,-.62),(.62,.74,.62),.0115,900,.96,dk("#2b2623"))
def rrara(p):   # bob: poni rata, samping lurus sampai dagu
    x,y,z=p;a=np.abs(x);r=((a/.50)**2.7+(np.abs(z+.02)/.475)**2.7)**(1/2.7);dome=((a/.50)**2.4+(np.abs(z+.02)/.475)**2.4+(np.clip(y-.02,0,9)/.545)**2.4)**(1/2.4);d=(dome-1)*.46;d=np.maximum(d,-.46-y)
    d=sx(d,-egg(p,.012),.02);op=np.maximum(np.maximum(a-(.325+.04*np.clip(-y,0,1)),y-.275-.012*np.cos(16*x)),.05-z);d=sx(d,-op,.02);return d+.007*np.sin(24*np.arctan2(x,z))
mesh("hair_rara",rrara,(-.58,-.52,-.58),(.58,.62,.56),.0145,1700,.72,dk("#2b2523"))
def rsanggul(p):
    x,y,z=p;d=sx(egg(p,.052,.425),hairline(p,.30,-.12,-.26,.0,9),.02);d=su(d,ell(p,(0,.30,-.40),(.19,.18,.16)),.03);d=su(d,cap(p,(-.10,.36,.30),(.27,.22,.27),.085,.05),.05);return d+.008*np.sin(30*np.arctan2(x,z)+9*y)
def rkinan(p):   # sebahu, belah samping, diselipin satu sisi (kanan layar terbuka telinga)
    x,y,z=p;d=sx(egg(p,.052,.42),hairline(p,.27,-.10,-.26,.0,9),.02);d=su(d,cap(p,(-.12,.37,.26),(.30,.20,.29),.09,.05),.05);d=su(d,cap(p,(-.12,.37,.26),(-.37,.10,.20),.08,.06),.05)
    b=np.maximum(np.abs(np.sqrt((x/1.08)**2+(z+.02)**2)-.415)-.075,np.maximum(y-.05,-.62-y));cut=np.where(x>0,z+.02,z-.21);b=sx(b,cut,.05);d=su(d,b,.05);return d+.009*np.sin(26*np.arctan2(x,z))
def rklimis(p):   # sisir samping rapi
    x,y,z=p;d=sx(egg(p,.045,.425),hairline(p,.30,-.02,-.26,.0,9),.015);d=su(d,cap(p,(-.18,.37,.22),(.30,.30,.10),.12,.08),.06);d=su(d,cap(p,(-.14,.42,.06),(.24,.38,-.12),.12,.10),.08);return d+.007*np.sin(40*(x*.35+y)+6*z)
mesh("hair_klimis",rklimis,(-.6,-.36,-.6),(.6,.66,.6),.0145,1300,.78,dk("#2c2421"))
mesh("hair_kinan",rkinan,(-.62,-.70,-.62),(.62,.62,.58),.0155,1700,.78,dk("#3a2a22"))
mesh("hair_sanggul",rsanggul,(-.6,-.36,-.66),(.6,.66,.56),.0145,1400,.8,dk("#33291f"));mesh("hair_konde",lambda p:su(sx(egg(p,.04,.43),hairline(p,.30,-.02,-.24,.0,9),.02),ell(p,(0,.10,-.46),(.17,.16,.13)),.03)+.007*np.sin(26*np.arctan2(p[0],p[2])),(-.6,-.36,-.68),(.6,.62,.56),.0155,1300,.8,dk("#b5aca2"))
def rpendek(p):d=sx(egg(p,.042),hairline(p,.35,-.02,-.20,.03,15),.02);return d+.006*np.sin(20*p[0]+9*p[2])*np.sin(17*p[1])
mesh("hair_pendek",rpendek,(-.56,-.36,-.56),(.56,.62,.56),.016,900,.85,dk("#302824"))
def ruban(p):   # Pak Rusli: tipis di atas, uban di samping
    return sx(sx(egg(p,.04,.43),hairline(p,.2,-.05,-.22,.02,9),.02),p[1]-.27+.10*np.clip(p[2],-.2,.4)+.012*np.sin(18*p[0]),.03)
mesh("hair_rusli",ruban,(-.58,-.36,-.56),(.58,.42,.56),.016,1700,.55,dk("#b9b1a8"))
def rkeriting(p):
    d=sx(egg(p,.03),hairline(p,.35,.02,-.20,.02),.03);n=70;g=np.pi*(3-5**.5);r=np.random.default_rng(7)
    for i in range(n):
        yy=1-1.25*i/n;q=np.sqrt(max(0,1-yy*yy));c=np.array([q*np.cos(i*g)*.41,yy*.50,q*np.sin(i*g)*.41])
        if(c[2]>.12 and c[1]<.33)or(abs(c[0])>.3 and c[1]<.06 and c[2]>-.12)or c[1]<-.2:continue
        d=su(d,Ln(p[0]-c[0],p[1]-c[1],p[2]-c[2])-(.075+.03*r.random()),.02)
    return d
mesh("hair_keriting",rkeriting,(-.58,-.36,-.58),(.58,.66,.58),.017,1700,.75,dk("#2b211c"))
mesh("brow",lambda p:chain(p,[((-.110,-.052,-.052),.015),((-.055,-.006,-.018),.025),((.01,.012,.0),.027),((.07,.000,-.004),.026),((.105,-.024,-.006),.020)],.02),(-.17,-.09,-.09),(.17,.07,.06),.008,320,.35)
mesh("stache",lambda p:chain(mir(p),[((0,-.175,.425),.022),((.07,-.19,.42),.026),((.135,-.225,.385),.010)],.02),(-.18,-.27,.33),(.18,-.12,.48),.009,420,.4)
def rrol(p):   # Bu Tatik: sanggul + satu rol di poni
    d=su(sx(egg(p,.052,.44),hairline(p,.27,-.12,-.26,.0,9),.02),ell(p,(0,.22,-.44),(.20,.18,.15)),.03);d=su(d,cap(p,(-.17,.42,.27),(.17,.42,.27),.115),.03);return d+.008*np.sin(30*np.arctan2(p[0],p[2]))*(p[1]<.3)+.008*np.sin(60*p[0])*(p[1]>.36)*(p[2]>.15)
mesh("hair_rol",rrol,(-.6,-.36,-.68),(.6,.68,.56),.0145,1500,.8,dk("#4a3d35"))
def kucing(p):   # duduk gembul, hadap +z
    x,y,z=p;X=mir(p);d=ell(p,(0,.30,-.04),(.30,.32,.31));d=su(d,ell(X,(.20,.16,.02),(.15,.16,.22)),.06);d=su(d,cap(X,(.09,.36,.17),(.09,.05,.25),.075,.07),.04)
    d=su(d,ell(p,(0,.74,.12),(.255,.215,.21)),.06);d=su(d,ell(X,(.13,.69,.20),(.12,.10,.12)),.04);d=su(d,ell(p,(0,.69,.31),(.075,.055,.05)),.02);d=su(d,cap(X,(.15,.86,.09),(.20,1.03,.07),.085,.022),.03)
    d=sx(d,-ell(X,(.105,.77,.325),(.055,.055,.035)),.02);return su(d,chain(p,[((.20,.10,-.26),.06),((.42,.09,-.10),.065),((.44,.09,.16),.06),((.30,.09,.32),.05)],.04),.04)
def warnakucing(P):
    x=np.abs(P[:,0]);y,z=P[:,1],P[:,2];C=np.where(((np.sin(P[:,1]*26+3*np.abs(P[:,0]))>.45)&(z<.16))[:,None],rgb("#77736e"),rgb("#9a958e"));w=((np.abs(P[:,0])<.10+.04*(y<.45))&(z>.15)&(y<.72))|((y<.10)&(z>.16));return np.where(w[:,None],rgb("#e9e2d6"),C)
mesh("kucing",kucing,(-.55,-.03,-.5),(.6,1.1,.5),.0125,3800,.6,warnakucing)
# ---------- badan (dunia: telapak y=0)
def torso(ky,kw,kd,e=2.35):
    from scipy.interpolate import PchipInterpolator as Pc
    fw,fd=Pc(ky,kw),Pc(ky,kd)
    def f(p,g=0,bel=0):
        y=np.clip(p[1],ky[0],ky[-1]);a=fw(y);b=fd(y);b=b+bel*np.exp(-((p[1]-1.66)/.26)**2)*(p[2]>0);return((np.abs(p[0]/a)**e+np.abs(p[2]/b)**e)**(1/e)-1)*np.minimum(a,b)-g
    return f
KY=[1.16,1.24,1.34,1.55,1.80,2.05,2.25,2.38,2.48,2.60,2.86]
tj=torso(KY,[.36,.40,.43,.448,.440,.415,.375,.300,.232,.212,.212],[.29,.33,.35,.365,.35,.32,.285,.245,.215,.205,.210])
fold=lambda p,a=1:a*(.016*np.sin(7*p[1]+5*p[0]+2*np.sin(3.5*p[0]+4*p[2]))*np.sin(4.5*p[0]-7*p[1]+1)+.010*np.sin(17*p[1]-10*np.abs(p[0])+3*np.sin(6*p[2])))
def lipat(p):
    x,y,z=p;a=np.arctan2(x,z);g=lambda s:np.abs((s%1)-.5)*2
    return .040*g(y*1.9+.55*np.sin(a*1.3+.4)+.12*np.sin(a*4))**2+.028*g(y*2.7-a*.55+.3*np.sin(3*y))**2-.022
def jaket(p):
    x,y,z=p;X=mir(p);b=tj(p);a=np.arctan2(x,z);m=np.clip((2.35-y)*4,0,1)*np.clip((y-1.30)*6,0,1);d=b+lipat(p)*m+fold(p,.5)*m+.016*np.sin(a*13)*np.clip((1.42-y)*6,0,1)
    d=sx(sx(d,1.17-y,.03),y-2.84,.03);    pk=cap(X,(.27,1.80,.40),(.385,1.44,.36),.012);d=sx(d,-pk,.02);d=su(d,np.maximum(np.abs(b-.012)-.014,cap(X,(.245,1.80,.40),(.36,1.44,.36),.016)),.02) # saku
    return su(d,ell(X,(.40,2.24,0),(.13,.13,.16)),.10)
BL,BH=(-.72,1.08,-.58),(.72,2.92,.62)
mesh("body_damar",jaket,BL,BH,.0175,1700,.86)
tk=torso([1.10,1.2,1.5,1.8,2.05,2.25,2.38,2.48,2.60,2.86],[.45,.455,.45,.435,.43,.40,.30,.18,.135,.13],[.33,.335,.335,.325,.31,.28,.23,.165,.13,.125])
def kaos(p):b=tk(p);d=b+fold(p,.8)*np.clip((2.3-p[1])*4,0,1);d=sx(sx(d,1.12-p[1],.03),p[1]-2.47,.03);return su(d,ell(mir(p),(.37,2.24,0),(.15,.14,.16)),.10)
mesh("body_kaos",kaos,BL,BH,.020,1500,.75)
def blazer(p):
    x,y,z=p;b=tk(p);d=b-.022+fold(p,.6)*np.clip((2.3-y)*4,0,1);d=sx(sx(d,1.10-y,.03),y-2.47,.03);v=np.maximum(np.abs(x)-.24*np.clip((y-1.72)/.7,0,1),.05-z);d=sx(d,-np.maximum(v,-(b+.03)),.015);return su(d,ell(mir(p),(.38,2.25,0),(.16,.14,.17)),.09)
mesh("body_blazer",blazer,BL,BH,.0195,1700,.7);mesh("body_dalam",lambda p:np.maximum(tk(p)+.012,np.maximum(1.2-p[1],p[1]-2.47)),BL,BH,.022,700,.5)
def pola(c0,c1,c2,f=1):
    def g(P):
        a=np.arctan2(P[:,0],P[:,2]);u=(a*2.6*f)%1-.5;v=(P[:,1]*3.4*f+.5*(np.floor(a*2.6*f)%2))%1-.5;q=np.sqrt(u*u+v*v);C=np.where((q<.17)[:,None],rgb(c1),rgb(c0));return np.where((np.abs(q-.34)<.05)[:,None],rgb(c2),C)
    return g
mesh("body_batik",kaos,BL,BH,.013,8000,.45,pola("#6d3a22","#e0b36a","#c98a45"));mesh("body_daster",kaos,BL,BH,.013,8000,.45,pola("#3f7f73","#f0dfb8","#a9c9a0"))
mesh("body_tatik",kaos,BL,BH,.013,8000,.45,pola("#5f8f52","#d9e6b8","#3f6e3c",1.15));mesh("body_batikhijau",kaos,BL,BH,.013,8000,.45,pola("#9db884","#f0ead0","#6f8f5a"));mesh("body_batikabu",kaos,BL,BH,.013,8000,.45,pola("#8a8782","#e2dccd","#5f5c58"));mesh("body_batikbata",kaos,BL,BH,.013,8000,.45,pola("#9c3b34","#efd2a8","#6b2620"))
mesh("body_kotak",kaos,BL,BH,.013,8000,.45,lambda P:np.where((((np.arctan2(P[:,0],P[:,2])*3.2)%1<.16)|((P[:,1]*5)%1<.16))[:,None],rgb("#6f6d6a"),rgb("#b9b4ab")))
mesh("body_daster2",kaos,BL,BH,.013,8000,.45,pola("#c9645a","#f6e6cc","#e8a48f"))
def rokp(p):t=torso([.42,.8,1.15,1.35],[.47,.46,.45,.44],[.38,.37,.35,.34]);return np.maximum(t(p)+.016*np.sin(9*np.arctan2(p[0],p[2]))*np.clip((1.2-p[1])*2,0,1),np.abs(p[1]-.88)-.47)
mesh("rok",rokp,(-.62,.3,-.55),(.62,1.5,.55),.018,1100,.6)
mesh("neck",lambda p:np.maximum(Ln(p[0]/1,(p[2]+.01)/1)-.150,np.abs(p[1]-2.62)-.24),(-.2,2.3,-.2),(.2,2.95,.2),.02,300,.3)
tr=torso([1.10,1.3,1.5,1.75,2.0,2.22,2.36,2.48,2.6],[.37,.385,.36,.32,.335,.335,.25,.15,.13],[.29,.31,.29,.265,.27,.25,.2,.15,.12])
def rbaju(p):d=tr(p)+fold(p,.5);d=sx(sx(d,1.30-p[1],.03),p[1]-2.48,.02);return su(d,ell(mir(p),(.32,2.24,0),(.12,.12,.13)),.08)
mesh("rara_baju",rbaju,BL,BH,.0195,1500,.7)
def rover(p):   # overall: celana tinggi + dada + tali
    x,y,z=p;b=tr(p);w=np.maximum(b-.028+fold(p,.5),y-1.74);bib=np.maximum(np.maximum(np.maximum(np.abs(b-.02)-.022,np.abs(x)-.215),y-2.14),1.6-y);bib=np.maximum(bib,-z);st=np.maximum(np.maximum(np.abs(b-.022)-.020,np.abs(np.abs(x)-.19-.02*(y-2.1))-.036),np.maximum(1.6-y,y-2.42));pk=np.maximum(np.maximum(np.maximum(np.abs(b-.045)-.018,np.abs(x)-.125),np.abs(y-1.94)-.095),-z);return su(su(su(sx(w,1.10-y,.03),bib,.02),st,.02),pk,.01)
mesh("rara_over",rover,BL,BH,.0165,4200,.42)
ts=torso([1.10,1.25,1.5,1.7,1.95,2.2,2.36,2.48,2.6,2.86],[.46,.48,.50,.495,.455,.41,.29,.18,.14,.13],[.36,.38,.385,.38,.345,.29,.23,.165,.13,.125])
def singlet(p,g=0):
    x,y,z=p;X=mir(p);d=ts(p,g,.09)+fold(p,.5)*np.clip((2.1-y)*4,0,1);d=sx(d,1.2-y,.03);d=sx(d,-ell(p,(0,2.50,.16),(.17,.34,.36)),.02);return sx(d,-ell(X,(.47,2.24,0),(.15,.29,.30)),.02)
mesh("singlet",singlet,BL,BH,.0195,3000,.40)
def dada(p):d=ts(p,-.022,.09);d=sx(d,1.3-p[1],.03);return su(sx(d,p[1]-2.5,.03),ell(mir(p),(.36,2.24,0),(.14,.13,.14)),.10)
mesh("dada",dada,BL,BH,.021,1800,.35)
def sarung(p):
    x,y,z=p;a=np.arctan2(x,z);t=torso([.10,.3,.9,1.3,1.52],[.40,.40,.44,.485,.49],[.30,.30,.345,.375,.385]);d=t(p,.02,0)+.016*np.sin(a*9+2*y)*np.clip((1.3-y)*2,0,1);d=np.maximum(d,np.abs(y-.80)-.70);return su(d,np.maximum(np.abs(t(p,.03))-.035,np.abs(y-1.44)-.06),.03)
def kotak(P):
    a=np.arctan2(P[:,0],P[:,2]);u=np.abs(((a*3.2/np.pi*2)%1)-.5);v=np.abs(((P[:,1]*3.6)%1)-.5);c=rgb("#8b8a88");k=((u<.13)*.5+(v<.13)*.5);return c*(1-.62*k[:,None])
mesh("sarung",sarung,(-.62,.05,-.5),(.62,1.6,.55),.018,9000,.25,kotak)
def rok(p):t=torso([.75,1.0,1.2,1.3],[.46,.42,.40,.38],[.38,.35,.32,.30]);return np.maximum(t(p)+.012*np.sin(9*np.arctan2(p[0],p[2])),np.abs(p[1]-1.0)-.28)
# ---------- tangan: pergelangan di origin, jari +y, telapak +z, jempol +x
def palm(p):return su(box(p,(0,.085,0),(.078,.085,.042),.035),cap(p,(0,-.06,0),(0,.05,0),.050,.052),.04)
FX=[(-.058,.118),(-.020,.142),(.020,.148),(.058,.130)]
def hrelax(p):
    d=palm(p)
    for x,l in FX:d=su(d,chain(p,[((x,.15,0),.024),((x*1.05,.15+l*.55,.018),.023),((x*1.05,.15+l*.92,.058),.019)],.01),.014)
    return su(d,chain(p,[((.065,.04,.01),.030),((.115,.105,.030),.027),((.118,.165,.045),.021)],.012),.03)
def hopen(p):
    d=palm(p)
    for x,l in FX:d=su(d,chain(p,[((x,.15,0),.024),((x*1.55,.15+l*1.02,.0),.019)],.01),.014)
    return su(d,chain(p,[((.065,.04,.01),.030),((.135,.10,.015),.027),((.175,.155,.015),.021)],.012),.03)
def hfist(p,n=4):
    d=palm(p)
    for i,(x,l) in enumerate(FX):
        if n==1 and i==3:d=su(d,cap(p,(x*.8,.15,.0),(x*.8,.335,.0),.025,.021),.012)
        else:d=su(d,chain(p,[((x,.155,.0),.027),((x,.195,.045),.027),((x,.15,.082),.025),((x,.095,.078),.022)],.012),.012)
    return su(d,chain(p,[((.07,.04,.02),.030),((.088,.105,.070),.027),((.030,.130,.110),.023)],.012),.025)
for n,f in(("h_relax",hrelax),("h_open",hopen),("h_fist",hfist),("h_point",lambda p:hfist(p,1))):mesh(n,f,(-.16,-.13,-.09),(.24,.36,.16),.0095,900,.35)
# ---------- kaki
def foot(p):return su(ell(p,(0,.055,.09),(.082,.055,.185)),cap(p,(0,.06,-.02),(0,.20,-.03),.066,.062),.06)
mesh("foot",foot,(-.13,-.03,-.16),(.13,.24,.32),.012,700,.3)
mesh("sol",lambda p:np.maximum(((np.abs(p[0])/(.112+.02*np.clip(p[2],-1,.2)))**2.4+(np.abs(p[2]-.075)/.245)**2.4)**(1/2.4)*.11-.11,np.abs(p[1]+.012)-.022),(-.16,-.05,-.2),(.16,.03,.36),.0095,500,.3)
mesh("sepatu",lambda p:sx(su(ell(p,(0,.075,.09),(.115,.095,.225)),cap(p,(0,.08,-.02),(0,.17,-.03),.09,.085),.06),-.035-p[1],.02),(-.16,-.06,-.2),(.16,.27,.36),.013,600,.35)
yy=np.linspace(1.2,2.84,42);zz=np.linspace(.7,0,700);q=np.broadcast_to(jaket(np.meshgrid(np.array([0.]),yy,zz,indexing="ij",sparse=True)),(1,42,700))[0]<0;zip_=zz[q.argmax(1)]
json.dump({"zip":[round(float(v),4) for v in zip_],"m":out,"surf":[[round(float(v),4) for v in r] for r in surf]},open(OUT+"/toy.json","w"));open(OUT+"/toy.bin","wb").write(blob);print(len(blob)/1e6,"MB")
