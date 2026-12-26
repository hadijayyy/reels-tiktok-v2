# Damar Yakin Banget, ep. 3 sampai 16

`mesin/` dipakai bersama: `sculpt.py` (bentuk tokoh), `core.js` (tokoh, lampu), `engine.js` (kamera, warna, subtitle), `perabot.js` dan `alat.js` (properti), `vo.py`, `timeline.py`, `suara.py`, `render.mjs`, `cek.sh`, `lompat.py`.
`mesin/latar.js`: lokasi yang siap pakai (lorong, kamar, ruang tamu, dapur, atap kos, jalan, kampung, kardus kilas balik) plus properti (dus paket, headset, foto muka datar, es teh, benda dipegang dua tangan).

Frame 9:16 sempit: di jarak kamera 7 dan lensa 33 cuma muat selebar 2,3 satuan. Dua orang butuh jarak sekitar 7,5, tiga orang sekitar 8,5.

Properti yang berubah keadaan (cap, helm, lampu) harus dikembalikan di fungsi latarnya, karena adegan dirender acak dan sisa adegan lain bisa kebawa.

Isi `"minimal":100` di `script.json` biar `buat.sh` berhenti kalau videonya kependekan.

Tiap `epNN/` isinya `script.json` (dialog dan susunan adegan), `shots.js`, `mix.py`, `caption.md`.

## Bikin episode

```
python3 mesin/baru.py ep11             # kerangka dari contoh/, lalu isi script.json
bash mesin/buat.sh ep11 cek            # suara, waktu, musik, periksa gerak dari versi kecil
bash mesin/buat.sh ep11                # video jadi, siap upload (mutu draft)
```
`PY` = python yang punya voxcpm dan faster-whisper. Render diulang cuma buat adegan yang berubah (`mesin/render.mjs`).

| mutu | 3D | fps | buat |
|---|---|---|---|
| cek | 270x480 | 60 | cari gerakan loncat |
| draft | 720p, teks 1080p | 30 | **bawaan, versi upload** |
| final | 1080p | 60 | cuma kalau diminta, sekitar 4x lebih lama |

Mesin dengan kartu grafis: `GPU=1 bash mesin/buat.sh ...` (belum pernah dites).

## Adegan dari naskah

Isi `"adegan"` di `script.json`; contoh lengkap di `contoh/`. Adegan khusus tetap ditulis di `shots.js` dan selalu menang.

- `cu` wajah, `duo` berdua, `luas` sebadan: `siapa`, `latar`, mimik (`brow ang lid wide smile gaze head jam`), tangan `L`/`R` (nama pose di `ARM`), `jarak`.
- `chat`: `nama`, `ikon`, `ketik`, `isi` = `[["gw"|"dia", teks, kapan]]`. `telepon`: `nama`, `angkat`.
- `lalu`: ganti pose di tengah adegan, selalu dihaluskan. Waktu: detik, `"d3"`, `"d3:1"` (caption ke-1), `"d3:akhir"`.
- Kalimat narator pakai id berawalan `n`, jadi mulutnya diam.
- `"sengaja": ["nama"]` buat adegan yang loncatannya memang disengaja.

Suara, hasil render, dan video nggak ikut masuk repo.

## Seri Anomali Kos (an01 sampai an05)

Tokoh utamanya Elpi (tabung gas 3 kg campur ayam). Tetangga kosnya juga dua benda yang nggak nyambung: Kipasih (kipas angin + cewek judes), Bu Cobek (cobek + ibu kos), Poling (pocong + guling), Lelo (lele + ojol), Rice cooker + ayam, Nagodong (naga + odong-odong), UFO + gerobak bakso.

| ep | cerita | yang dibalik di ujung |
|---|---|---|
| an01 | Guling yang anget | Elpi yang jadi gulingnya |
| an02 | Ojol yang helmnya isi air | tujuannya warung pecel lele |
| an03 | Odong-odong yang napas | dua ribu dapet tiga menit, Elpi masukin lima puluh ribu |
| an04 | Bakso jam tiga pagi | yang dianter pembelinya, bukan baksonya |
| an05 | Rice cooker yang merem | dia lagi ngeram |

Bedanya sama seri Damar: bahan realistis (`mesin/bahan.js`: karat, cat ngelupas, tanah liat, kain), lampu film misteri (`mesin/core.js`: misteri, gelap, bulan, pagi), lokasi siap pakai (`mesin/lokasi.js`), penulis adegan pendek (`mesin/babak.js`), dan suara tegang (`mesin/tegang.py`). Video 24 fps, `"langsung": true` di `script.json` bikin gerak diperiksa langsung dari draft.

Cara bikin sama: `bash mesin/buat.sh an01 draft`. Jangan jalanin dua proses suara barengan, modelnya makan sekitar 7 GB memori.
