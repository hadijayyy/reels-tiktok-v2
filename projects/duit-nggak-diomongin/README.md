# Seri: Duit yang nggak diomongin (3 episode, ±60 s, 1080x1920)

Faceless VO + B-roll buatan kode. Narator "temen sebelah meja" (28 th, gaji Rp8 juta). Identitas visual **terpisah** dari Peta Cuan / Peta Tubuh.

Motif tetap: pembuka "Tanggal 25. Gaji masuk.", penutup "Gaji masuk, gaji keluar. Yang nyisa: …", satu sticky note kuning per episode, angka penting di kalkulator HP warna merah.

## Status
- [x] Sampel style (4 kandidat dari [lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar)): `sample-style.sheet.jpg`, urutan kiri → kanan: dark-keynote, sketchnote, desktop-flythrough, data-physical. Semua frame = Eps 1 detik ±21 (kalkulator 1.227.000 × 12 = 14.724.000).
- [x] Sampel suara voice design OmniVoice (engine bawaan [VoiceStudio](https://github.com/VoiceStudio-Labs/VoiceStudio)): `audio/sample/vo-*.mp3`.
- [ ] Pilih style + suara → Eps 1 pilot (still → approve → render) → Eps 2-3.

## Sampel style
```bash
cd samples && npm install   # fonts (@fontsource) + three@0.170
node shot.mjs dark-keynote sketchnote desktop-flythrough data-physical   # -> samples/out/*.png
```
Lisensi lemo-opuscar: film yang dibuat dengan library = milik pembuat (komersial boleh, tanpa kredit); STYLE.md boleh diikuti untuk film sendiri.

## Suara (OmniVoice, CPU)
Model `k2-fsa/OmniVoice` (±3,1 GB) + venv dengan torch CPU, transformers ≥5.10, pydub, audioop-lts, soundfile, librosa.
```bash
OV=<clone VoiceStudio> MODEL=<folder model> python vo_design.py audio/sample
```
Voice design pakai tag `instruct` bawaan model (gender, umur, pitch). Tidak ada tag logat Indonesia; bahasa diset `Indonesian`. Kecepatan ±6x lebih lambat dari realtime di 4 core (10 s audio ≈ 60 s).
