"""Mulai episode baru atau periksa yang ada. python3 mesin/baru.py ep11
Bikin kerangka kalau belum ada, lalu cek naskah: id, caption, adegan yang belum punya gambar."""
import json,sys,re,pathlib
M=pathlib.Path(__file__).parent.parent; ep=sys.argv[1]; H=M/ep
if not (H/"script.json").exists():
    H.mkdir(exist_ok=True)
    for f in ("script.json","shots.js","mix.py","caption.md"): (H/f).write_text((M/"contoh"/f).read_text())
    print("kerangka dibuat di",ep)
J=json.load(open(H/"script.json")); S=(H/"shots.js").read_text(); L={l["id"]:l for l in J["lines"]}; bad=[]; A=J.get("adegan",{})
if len(L)!=len(J["lines"]): bad.append("ada id kalimat dobel")
for q in J["seq"]:
    if isinstance(q,str) and q[0]!="#" and q not in L: bad.append(f"seq pakai kalimat {q} yang nggak ada")
for i in L:
    if i not in J["seq"]: bad.append(f"kalimat {i} belum masuk seq")
    k=lambda x:re.sub(r"[^a-z0-9]","",x.lower())
    if k("".join(c.lstrip("*") for c in L[i]["caps"]))!=k(L[i]["say"]): print(f"catatan: caption {i} beda dari ucapan")
    if "—" in L[i]["say"]+"".join(L[i]["caps"]): bad.append(f"{i} pakai em dash")
sh=[q[1:] for q in J["seq"] if isinstance(q,str) and q[0]=="#"]+[b[3] for b in J.get("belah",[])]
kode=[x for x in sh if x not in A]; 
for x in kode:
    if not re.search(rf"\b{x}\b\s*[:(,}}]",S): bad.append(f"adegan {x} belum ada di naskah maupun shots.js")
print(f"{len(sh)} adegan: {len(sh)-len(kode)} dari pola, {len(kode)} kode sendiri"); print("\n".join(bad) if bad else "naskah aman"); sys.exit(bool(bad))
