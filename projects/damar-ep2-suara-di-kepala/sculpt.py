"""Pahat tokoh (signed distance field) -> build/toy.bin + toy.json. Satuan: tinggi kepala = 1, telapak y=0, dagu y=2.8.
Ruang kepala: pusat kepala di origin, muka ke +z. Mesh disederhanakan supaya bidangnya kelihatan patah, kayak video episode 1."""
import numpy as np,json,os,sys
from scipy.ndimage import gaussian_filter,map_coordinates
from skimage.measure import marching_cubes
import fast_simplification as fs
F=np.float32;OUT="build/www";os.makedirs(OUT,exist_ok=True)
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
    d=hd(p,0,A);X=mir(p)
    d=sx(d,-ell(X,(.195,.075,.425),(.125,.080,.060)),.08)                    # rongga mata
    d=sx(d,-ell(X,(.43,-.17,.20),(.10,.14,.16)),.12)                        # pipi agak cekung
    d=su(d,nose(p,ns),.022)
    ear=sx(ell(X,(A+.035,-.02,-.03),(.045,.105,.075)),-ell(X,(A+.075,-.015,.0),(.025,.065,.04)),.02);d=su(d,ear,.03)
    if old:
        for q in([(.09,-.10,.40),(.165,-.20,.375)],[(.13,-.005,.415),(.23,-.03,.385)]):d=sx(d,-cap(X,q[0],q[1],.007),.018)
    return d
def headcol(h):
    S=rgb(h)
    def f(P):
        x=np.abs(P[:,0]);y,z=P[:,1],P[:,2];b=np.exp(-(((x-.265)/.085)**2+((y+.115)/.07)**2))*(z>.1);n=np.exp(-((x/.07)**2+((y+.09)/.06)**2))*(z>.44);e=np.exp(-(((x-.45)/.04)**2+((y+.02)/.1)**2));t=np.clip(.55*b+.35*n+.4*e,0,.7)[:,None]
        o=np.exp(-(((x-.195)/.13)**2+((y-.10)/.075)**2))*(z>.2);return (S*(1-t)+S*np.array([1.12,.50,.42])*t)*(1-.16*o[:,None])
    return f
SK={"damar":"#c8834a","rara":"#eab98c","rusli":"#b87646","ito":"#cd9058","ibu":"#c8834a","f0":"#c98a55","f1":"#b4733f","f2":"#dba271"}
LO,HI=(-.52,-.56,-.5),(.52,.54,.56)
for k,c in SK.items():
    if k!="ibu":mesh("head_"+k,(lambda p,a=(.43 if k=="rusli" else .405 if k!="ito" else .39),o=k=="rusli":head(p,a,1.15 if o else 1,o)),LO,HI,.0135,5200 if k in("damar","rara","rusli","ito") else 2200,.30,headcol(c))
grid=[];xs=np.linspace(-.36,.36,49);ys=np.linspace(-.46,.46,61);Z=np.linspace(.56,0,560)
g=np.meshgrid(xs,ys,Z,indexing="ij",sparse=True);D=np.broadcast_to(head(g),(49,61,560))<0;surf=np.where(D.any(2),Z[D.argmax(2)],0)
# ---------- rambut
def shell(p,g,line,A=.405):return sx(hd(p,g,A),line,.03)
def zig(a,n,s):q=(a*n/np.pi+s)%1;return np.abs(q-.5)*2
def hairline(p,front,side,back,zz=.05,n=11):   # nilai >0 = di luar rambut
    x,y,z=p;a=np.arctan2(np.abs(x),z);f=np.interp(np.ravel(a),[0,.55,.95,1.25,1.5,1.75,2.2,3.15],[front,front,front-.05,side+.05,side,back+.10,back,back]).reshape(np.broadcast(x,z).shape) if False else None
    A=np.arctan2(np.abs(x),z);f=np.interp(A.reshape(-1),[0,.60,.95,1.22,1.42,1.62,2.0,3.15],[front,front,front-.02,.16,side,side+.10,back,back]).reshape(A.shape);return f-zz*zig(np.arctan2(x,z),n,.25)*(A<1.3)-y
def rdamar(p):
    d=sx(hd(p,.045),hairline(p,.385,-.06,-.24,.07,7),.015);r=np.random.default_rng(3)
    for a,e,h in [(-1.30,.29,.16),(-.85,.37,.16),(-.36,.43,.14),(.14,.44,.13),(.62,.40,.16),(1.15,.31,.19),(1.95,.30,.16),(2.7,.30,.15),(-1.95,.30,.16),(-2.7,.30,.15)]:
        c=np.array([np.sin(a)*.325,e,np.cos(a)*.30]);n=np.array([np.sin(a)*.62,1.0 if abs(a)<1.5 else .5,np.cos(a)*.40]);n/=np.linalg.norm(n);d=su(d,cap(p,c-n*.07,c+n*h,.118,.004),.03)
    x,y,z=p;return d+.010*np.sin(17*np.arctan2(x,z)+5*y)*(y>.0)
dk=lambda h:(lambda P:np.broadcast_to(rgb(h),P.shape)*(1+.35*np.clip(P[:,1:2],-.3,.6)))
mesh("hair_damar",rdamar,(-.60,-.36,-.58),(.60,.74,.58),.015,1700,.80,dk("#3b312b"))
def rrara(p):   # bob: poni rata, samping lurus sampai dagu
    x,y,z=p;a=np.abs(x);r=((a/.50)**2.7+(np.abs(z+.02)/.475)**2.7)**(1/2.7);dome=((a/.50)**2.4+(np.abs(z+.02)/.475)**2.4+(np.clip(y-.02,0,9)/.545)**2.4)**(1/2.4);d=(dome-1)*.46;d=np.maximum(d,-.46-y)
    d=sx(d,-hd(p,.012),.02);op=np.maximum(np.maximum(a-(.325+.04*np.clip(-y,0,1)),y-.275-.012*np.cos(16*x)),.05-z);d=sx(d,-op,.02);return d+.007*np.sin(24*np.arctan2(x,z))
mesh("hair_rara",rrara,(-.58,-.52,-.58),(.58,.62,.56),.0155,2600,.55,dk("#2b2523"))
def rpendek(p):d=sx(hd(p,.042),hairline(p,.35,-.02,-.20,.03,15),.02);return d+.006*np.sin(20*p[0]+9*p[2])*np.sin(17*p[1])
mesh("hair_pendek",rpendek,(-.56,-.36,-.56),(.56,.62,.56),.016,1700,.55,dk("#28211d"))
def ruban(p):   # Pak Rusli: tipis di atas, uban di samping
    return sx(sx(hd(p,.04,.43),hairline(p,.2,-.05,-.22,.02,9),.02),p[1]-.27+.10*np.clip(p[2],-.2,.4)+.012*np.sin(18*p[0]),.03)
mesh("hair_rusli",ruban,(-.58,-.36,-.56),(.58,.42,.56),.016,1700,.55,dk("#b9b1a8"))
def rkeriting(p):
    d=sx(hd(p,.03),hairline(p,.35,.02,-.20,.02),.03);n=70;g=np.pi*(3-5**.5);r=np.random.default_rng(7)
    for i in range(n):
        yy=1-1.25*i/n;q=np.sqrt(max(0,1-yy*yy));c=np.array([q*np.cos(i*g)*.41,yy*.50,q*np.sin(i*g)*.41])
        if(c[2]>.12 and c[1]<.33)or(abs(c[0])>.3 and c[1]<.06 and c[2]>-.12)or c[1]<-.2:continue
        d=su(d,Ln(p[0]-c[0],p[1]-c[1],p[2]-c[2])-(.075+.03*r.random()),.02)
    return d
mesh("hair_keriting",rkeriting,(-.58,-.36,-.58),(.58,.66,.58),.017,2600,.5,dk("#2b211c"))
mesh("brow",lambda p:chain(p,[((-.115,-.030,-.035),.019),((-.02,.016,.0),.030),((.12,-.004,-.014),.021)],.02),(-.17,-.09,-.09),(.17,.07,.06),.008,320,.35)
mesh("stache",lambda p:chain(mir(p),[((0,-.175,.425),.022),((.07,-.19,.42),.026),((.135,-.225,.385),.010)],.02),(-.18,-.27,.33),(.18,-.12,.48),.009,420,.4)
# ---------- badan (dunia: telapak y=0)
def torso(ky,kw,kd,e=2.35):
    from scipy.interpolate import PchipInterpolator as Pc
    fw,fd=Pc(ky,kw),Pc(ky,kd)
    def f(p,g=0,bel=0):
        y=np.clip(p[1],ky[0],ky[-1]);a=fw(y);b=fd(y);b=b+bel*np.exp(-((p[1]-1.66)/.26)**2)*(p[2]>0);return((np.abs(p[0]/a)**e+np.abs(p[2]/b)**e)**(1/e)-1)*np.minimum(a,b)-g
    return f
KY=[1.16,1.24,1.34,1.55,1.80,2.05,2.25,2.38,2.48,2.60,2.86]
tj=torso(KY,[.36,.41,.44,.462,.450,.425,.395,.33,.262,.240,.240],[.29,.335,.36,.38,.365,.33,.30,.265,.242,.232,.238])
fold=lambda p,a=1:a*(.016*np.sin(7*p[1]+5*p[0]+2*np.sin(3.5*p[0]+4*p[2]))*np.sin(4.5*p[0]-7*p[1]+1)+.010*np.sin(17*p[1]-10*np.abs(p[0])+3*np.sin(6*p[2])))
def jaket(p):
    x,y,z=p;X=mir(p);b=tj(p);a=np.arctan2(x,z);m=np.clip((2.35-y)*4,0,1)*np.clip((y-1.30)*6,0,1);d=b+fold(p,1.7)*m+.016*np.sin(a*13)*np.clip((1.42-y)*6,0,1)
    d=sx(sx(d,1.17-y,.03),y-2.84,.03);    pk=cap(X,(.27,1.80,.40),(.385,1.44,.36),.012);d=sx(d,-pk,.02);d=su(d,np.maximum(np.abs(b-.012)-.014,cap(X,(.245,1.80,.40),(.36,1.44,.36),.016)),.02) # saku
    return su(d,ell(X,(.40,2.24,0),(.13,.13,.16)),.10)
BL,BH=(-.72,1.08,-.58),(.72,2.92,.62)
mesh("body_damar",jaket,BL,BH,.0195,3400,.55)
tk=torso([1.10,1.2,1.5,1.8,2.05,2.25,2.38,2.48,2.60,2.86],[.45,.455,.45,.435,.43,.40,.30,.18,.135,.13],[.33,.335,.335,.325,.31,.28,.23,.165,.13,.125])
def kaos(p):b=tk(p);d=b+fold(p,.8)*np.clip((2.3-p[1])*4,0,1);d=sx(sx(d,1.12-p[1],.03),p[1]-2.47,.03);return su(d,ell(mir(p),(.37,2.24,0),(.15,.14,.16)),.10)
mesh("body_kaos",kaos,BL,BH,.021,2600,.42)
mesh("neck",lambda p:np.maximum(Ln(p[0]/1,(p[2]+.01)/1)-.150,np.abs(p[1]-2.62)-.24),(-.2,2.3,-.2),(.2,2.95,.2),.02,300,.3)
tr=torso([1.10,1.3,1.5,1.75,2.0,2.22,2.36,2.48,2.6],[.37,.385,.36,.32,.335,.335,.25,.15,.13],[.29,.31,.29,.265,.27,.25,.2,.15,.12])
def rbaju(p):d=tr(p)+fold(p,.5);d=sx(sx(d,1.30-p[1],.03),p[1]-2.48,.02);return su(d,ell(mir(p),(.32,2.24,0),(.12,.12,.13)),.08)
mesh("rara_baju",rbaju,BL,BH,.0195,2200,.42)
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
