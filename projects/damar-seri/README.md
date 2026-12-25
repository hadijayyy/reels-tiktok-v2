# Damar Yakin Banget, ep. 3 sampai 10

`mesin/` dipakai bersama: `sculpt.py` (bentuk tokoh), `core.js` (tokoh, lampu), `engine.js` (kamera, warna, subtitle), `perabot.js` dan `alat.js` (properti), `vo.py`, `timeline.py`, `suara.py`, `render.mjs`, `cek.sh`, `lompat.py`.
Tiap `epNN/` isinya `script.json` (dialog dan susunan adegan), `shots.js`, `mix.py`, `caption.md`.

## Bikin episode

```
python3 mesin/baru.py ep11             # kerangka dari contoh/, lalu isi script.json
bash mesin/buat.sh ep11 cek            # suara, waktu, musik, periksa gerak dari versi kecil
bash mesin/buat.sh ep11 draft          # video 30 fps buat dilihat
bash mesin/buat.sh ep11 final          # 1080p 60 fps
```
`PY` = python yang punya voxcpm dan faster-whisper. Render diulang cuma buat adegan yang berubah (`mesin/render.mjs`).

| mutu | 3D | fps | buat |
|---|---|---|---|
| cek | 270x480 | 60 | cari gerakan loncat |
| draft | 720p, teks 1080p | 30 | dilihat dulu, layak upload |
| final | 1080p | 60 | versi jadi |

Mesin dengan kartu grafis: `GPU=1 bash mesin/buat.sh ...` (belum pernah dites).

## Adegan dari naskah

Isi `"adegan"` di `script.json`; contoh lengkap di `contoh/`. Adegan khusus tetap ditulis di `shots.js` dan selalu menang.

- `cu` wajah, `duo` berdua, `luas` sebadan: `siapa`, `latar`, mimik (`brow ang lid wide smile gaze head jam`), tangan `L`/`R` (nama pose di `ARM`), `jarak`.
- `chat`: `nama`, `ikon`, `ketik`, `isi` = `[["gw"|"dia", teks, kapan]]`. `telepon`: `nama`, `angkat`.
- `lalu`: ganti pose di tengah adegan, selalu dihaluskan. Waktu: detik, `"d3"`, `"d3:1"` (caption ke-1), `"d3:akhir"`.
- Kalimat narator pakai id berawalan `n`, jadi mulutnya diam.
- `"sengaja": ["nama"]` buat adegan yang loncatannya memang disengaja.

Suara, hasil render, dan video nggak ikut masuk repo.
