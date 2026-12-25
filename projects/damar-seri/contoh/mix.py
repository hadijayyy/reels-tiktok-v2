from suara import *
suara(pan={"rara":.10})
put(fx,ns(D,200,1400),0,.005)                       # suara ruangan
for h in TL["shots"][1:]: put(fx,whoosh(.18),h["a"]-.08,.07)
b=A("layu")
for i,t in enumerate(np.arange(.2,b-.3,.5)): put(mu,gambang([57,60,64,60,55,59,62,59][i%8]),t,.09); i%2 or put(mu,bas([45,43][i//8%2]),t,.12)
cabut(b); layu(b+.5,.08)
selesai()
