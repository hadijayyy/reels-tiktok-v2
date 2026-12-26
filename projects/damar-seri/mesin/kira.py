"""Waktu kira-kira (tanpa suara) biar still bisa dicek duluan: python3 mesin/kira.py ep04"""
import json,sys,pathlib
M=pathlib.Path(__file__).parent.parent; ep=sys.argv[1]; J=json.load(open(M/ep/"script.json")); L={l["id"]:l for l in J["lines"]}; t=0; sh=[]; ln={}
for x in J["seq"]:
    if isinstance(x,(int,float)): t+=x
    elif x[0]=="#":
        if sh: sh[-1]["b"]=t
        sh.append({"name":x[1:],"a":t})
    else:
        l=L[x]; d=len(l["say"])/16+.2; c=[]; u=t; n=sum(len(q) for q in l["caps"])
        for q in l["caps"]: c.append([u,q]); u+=d*len(q)/n
        ln[x]={"who":l["who"],"s":t,"e":t+d,"caps":c,"env":[.5]*int(d*60)}; t+=d
sh[-1]["b"]=t
for nm,i,k,b in J.get("belah",[]):
    z=next(k2 for k2,h in enumerate(sh) if h["name"]==nm); c=ln[i]["caps"][k][0]; sh.insert(z+1,{"name":b,"a":c,"b":sh[z]["b"]}); sh[z]["b"]=c
o=M/"build"/ep; o.mkdir(parents=True,exist_ok=True); json.dump({"dur":t,"lines":ln,"shots":sh,"adegan":J.get("adegan",{})},open(o/"tl.json","w")); print(round(t,1))
