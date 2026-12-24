# Damar Yakin Banget, ep. 3 sampai 10

`mesin/` dipakai bersama: `sculpt.py` (bentuk tokoh), `core.js` (tokoh, lampu), `engine.js` (kamera, warna, subtitle), `perabot.js` dan `alat.js` (properti), `vo.py`, `timeline.py`, `suara.py`, `render.sh`, `cek.sh`, `lompat.py`.
Tiap `epNN/` isinya `script.json` (dialog dan susunan adegan), `shots.js`, `mix.py`, `caption.md`.

```
python mesin/sculpt.py                 # sekali, bikin bentuk tokoh
python mesin/vo.py 1,2 ep04            # suara
python mesin/timeline.py ep04          # waktu adegan ikut suara
python mesin/mix.py ep04               # musik, efek, campur
EP=ep04 node mesin/run.mjs still       # cek gambar
bash mesin/render.sh ep04 4 60         # render penuh
bash mesin/cek.sh build/ep04/final.mp4 lembar.jpg; EP=ep04 python mesin/lompat.py
```
Suara, hasil render, dan video nggak ikut masuk repo.
