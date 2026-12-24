# Damar Yakin Banget, ep. 2: Suara di Kepala

Reel cerita 3D 9:16, 1080x1920, sekitar 1 menit. Lanjutan episode 1 (Foto Gw di Minimarket). Tokohnya dibangun ulang dari frame video episode 1, jadi sangat dekat tapi bukan file 3D yang sama.

## Cerita singkat
Damar dengar suara di kepalanya dan yakin dia dipilih. Penonton dikasih petunjuk jujur dari awal: headset putih di telinga, TV bola yang bisu di kamar seberang, dan Pak Rusli yang gebuk-gebuk remote.

## Yang diubah dari episode 1, pakai data retensi
| Data ep. 1 | Dampak ke ep. 2 |
| --- | --- |
| Penonton turun dari 91% ke 80% di detik 2 sampai 8 | Aksi mulai detik 0, tokoh kedua masuk sebelum detik 7 |
| Setelah detik 8 kurvanya landai | Struktur salah paham yang makin besar tetap dipakai |
| 67% nonton sampai habis | Kalimat terakhir sama dengan kalimat pertama ("Gol."), jadi enak diputar ulang |
| Share 0,1%, follow 0 | Caption ajak tag teman, nama seri disebut |

Patokan episode ini: di atas 80% di detik 8.

## Cara bikin ulang
```
python vo.py desain            # suara acuan tokoh baru (sintetis)
python vo.py 1,2,3             # take tiap kalimat ke audio/lines
python sculpt.py               # bentuk tokoh ke build/www
python timeline.py             # pilih take, susun waktu adegan
node run.mjs still             # satu still per adegan
node run.mjs render 0 900 build/p0.mp4   # frame 0 sampai 899, bisa dibagi ke beberapa proses
python mix.py                  # musik, efek, campur ke -14 LUFS
```
`pilih.json` mengunci nomor take tertentu. Folder `DEPS` (default ada di `run.mjs`) berisi three, esbuild, dan font Baloo 2 + Patrick Hand.
