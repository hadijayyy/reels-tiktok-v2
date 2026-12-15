# Peta Tubuh: Kurang tidur 1 malam (reel 61 s, 1080x1920)

Seri **Peta Tubuh** (kesehatan, aksen lavender `#B9A4FF`) dengan sistem desain `brand.css` yang sama dengan Peta Cuan. Engine dari `samples/src/anatomi-story` (model BodyParts3D). Tanpa handle. Hasil: `kurang-tidur.mp4`; cek visual: `kurang-tidur.sheet.jpg`.

## Struktur

Pembuka angka (0,05%) → Bab 01 Fokus → Bab 02 Emosi (amigdala) → Bab 03 Gula darah (insulin) → Bab 04 Sampah otak (beta-amiloid) → Hitungan Sehat (100% → ±75%) → catatan studi kecil → pelajaran + pertanyaan.

## Sumber

| Klaim di video | Sumber |
|---|---|
| Melek 17–19 jam ≈ performa kadar alkohol darah 0,05% di sebagian tes | Williamson & Feyer, Occup Environ Med 2000 |
| Amigdala >60% lebih reaktif setelah ±35 jam melek | Yoo et al., Current Biology 2007 (n=26) |
| Tidur 4 jam satu malam → kepekaan insulin turun ±25% | Donga et al., J Clin Endocrinol Metab 2010 (n=9) |
| Beta-amiloid +±5% di hipokampus dan talamus setelah ±31 jam melek | Shokri-Kojori et al., PNAS 2018 (n=20) |

Posisi amigdala, hipokampus, talamus, dan korteks prefrontal di layar diperkirakan dari kotak batas model otak (model tidak punya sub-bagian itu).

## Render ulang

```bash
cd projects/kurang-tidur
python3 ../../samples/src/anatomi-story/scripts/vo_id.py script.json audio id-ID-ArdiNeural +8% +2Hz   # lalu salin audio/{lines,words}.json ke engine/
python3 audio.py                                  # -> audio/mix.wav
cd engine
node render.mjs stills 2,13,22,29.5,37.5,48.5,56 out/check
for i in 0 1 2 3; do node render.mjs video out/parts/p$i.mp4 $((i*459)) $((i*459+459)) & done; wait
printf "file 'p%d.mp4'\n" 0 1 2 3 > out/parts/list.txt
ffmpeg -f concat -safe 0 -i out/parts/list.txt -i ../audio/mix.wav -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5 -shortest ../kurang-tidur.mp4
```

`engine/models` dan `engine/three` adalah symlink ke engine anatomi dan three.js milik proyek Jakarta.
