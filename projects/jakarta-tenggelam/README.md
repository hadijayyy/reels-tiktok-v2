# Jakarta Tenggelam (reel 68 s, 1080x1920)

Reel versi awal `/peta-cuan-reel` (dulu `/geo-time-machine-reel`). **UI video ini (HUD, judul, caption) masih gaya referensi @lucacadi**: engine-nya dipakai ulang, tapi tampilannya wajib diganti dengan `.claude/skills/peta-cuan-reel/brand/` sebelum ada yang diposting. Naskah, storyboard, dan cek fakta ada di `storyboard.md`. Hasil akhir: `jakarta-tenggelam.mp4`.

## Isi folder

| Path | Isi |
|---|---|
| `script.json` | 11 kalimat VO (angka dieja) |
| `audio/vo.wav`, `audio/lines.json`, `audio/words.json` | VO edge-tts `id-ID-ArdiNeural` +10% +2Hz + timing per kalimat/kata |
| `audio.py` → `audio/mix.wav` | musik drone + pulse, hujan/laut, whoosh rewind + tik counter, gemericik banjir, gemuruh ambles, ombak di tanggul, hit penutup. VO disisipi jeda 2 s sebelum kalimat 2 (kartu rewind) |
| `data/build_data.py` | unduh + jahit DEM (AWS Terrain Tiles, Terrarium z12) dan citra Sentinel-2 cloudless 2016 (EOX, CC BY 4.0, z13), lalu tambal awan di atas Salak/Gede-Pangrango |
| `data/build_coast.py` → `data/coast.png` | masker laut + jarak dari pantai (km x 20), dipakai shader air/banjir |
| `engine/index.html`, `engine/main.js` | scene three.js + HUD/label/caption DOM. `window.renderAt(t)` |
| `engine/render.mjs` | Playwright (swiftshader) → ffmpeg |

## Render ulang

```bash
cd projects/jakarta-tenggelam
python3 data/build_data.py && python3 data/build_coast.py      # sekali saja (butuh akses s3.amazonaws.com + tiles.maps.eox.at)
(cd engine && npm install three@0.169.0)
python3 audio.py                                               # -> audio/mix.wav
cd engine
node render.mjs stills 1,7,16,25,38.5,48,55 out/check          # cek dulu
for i in 0 1 2 3; do node render.mjs video out/parts/p$i.mp4 $((i*510)) $((i*510+510)) & done; wait
printf "file 'p%d.mp4'\n" 0 1 2 3 > out/parts/list.txt
ffmpeg -f concat -safe 0 -i out/parts/list.txt -i ../audio/mix.wav -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5 -shortest ../jakarta-tenggelam.mp4
```

Tanpa GPU ±1 s/frame satu proses, ±3,5 s/frame per proses kalau 4 jalan bersamaan di 4 core (total ±30 menit).

## Catatan teknis

- Skala dunia 1 unit = 1 km. Ketinggian: laut `h*0.02`, daratan `min(h,40)*0.005 + max(h-40,0)*0.0024` (dataran 5x, gunung 2,4x).
- DEM dataran rendah dihaluskan (box blur 3x) karena noise atap/pohon lebih besar dari relief Jakarta yang sebenarnya. Dasar laut dipaksa di bawah muka air setelah blur.
- Ambles divisualkan di vertex shader: `y -= uSub * 0.22 * aSub`, `aSub` = masker (dekat pantai Muara Angke–Marunda, puncak di Pluit, nol di 150 m pertama dari pantai supaya tanggul berdiri di tanah).
- Banjir = satu bidang air di `uLevel`, dibuang di fragment shader kalau jarak dari pantai > `uFlood` (+ noise). Lembar biru bergaris "muka laut" (Babak IV–V) menunjukkan daratan yang sudah di bawah laut.
- Era lama: tekstur kota diganti vegetasi berdasar luminansi (`uUrban`), rawa pesisir (`uSwamp`), kota = 11.000 kotak instanced yang tumbuh menurut jarak dari Kota Tua.
- Sungai/kanal = tube dengan `uRev` (garis menggambar sendiri). Koordinat sungai disederhanakan.
