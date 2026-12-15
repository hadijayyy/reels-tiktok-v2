# Peta Tubuh: Nasi vs es teh manis (reel 62 s, 1080x1920)

Seri **Peta Tubuh** (aksen lavender). Layar dibelah: tubuh yang sama dirender dua kali (kiri nasi putih 150 g, kanan es teh manis 1 gelas). Engine dari `samples/src/anatomi-story` (BodyParts3D); hati = elipsoid ilustrasi karena model tidak punya organ pencernaan. Kurva gula darah di ticker = ilustrasi. Hasil: `nasi-vs-esteh.mp4`; cek visual: `nasi-vs-esteh.sheet.jpg`.

## Sumber

| Klaim | Sumber |
|---|---|
| Es teh manis ±30 g gula per gelas | Uji sampel Menkes 2026 (iNews); es teh kekinian ukuran medium 31 g (Kumparan); kisaran sumber lain 23–35 g |
| Nasi putih ±28 g karbohidrat per 100 g; porsi 150 g | Alodokter, Halodoc; Isi Piringku Kemenkes (150 g) |
| Sukrosa = 50% glukosa + 50% fruktosa; fruktosa diolah terutama di hati | buku ajar biokimia |
| Minuman 29 g sukrosa: puncak gula darah menit 30 | PubMed 32416157 (2020) |
| Sayur + lauk dulu: gula darah ±37% lebih rendah di menit 60 | Shukla et al., Diabetes Care 2015 (n=11, diabetes tipe 2) |
| Jalan kaki 10 menit setelah makan: ±12% lebih rendah | Reynolds et al., Diabetologia 2016 (n=41, diabetes tipe 2) |

Hitungan: es teh 30 g sukrosa → ±15 g glukosa; nasi 150 g × 28 g/100 g ≈ 42 g; dua-duanya ±57 g glukosa + ±15 g fruktosa. 42/15 = 2,8×.

## Render ulang

```bash
cd projects/nasi-vs-esteh
python3 audio.py                     # -> audio/mix.wav
cd engine
node render.mjs stills 2.5,10,13.8,20,28.5,38,51,59.5 out/check
for i in 0 1 2 3; do node render.mjs video out/parts/p$i.mp4 $((i*467)) $((i*467+467)) & done; wait
printf "file 'p%d.mp4'\n" 0 1 2 3 > out/parts/list.txt
ffmpeg -f concat -safe 0 -i out/parts/list.txt -i ../audio/mix.wav -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5 -shortest ../nasi-vs-esteh.mp4
```

VO: edge-tts `id-ID-ArdiNeural` +8% +2Hz, lalu dipercepat `atempo=1.06` (timing di `lines.json`/`words.json` sudah dibagi 1,06).
