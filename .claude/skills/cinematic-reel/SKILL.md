---
name: cinematic-reel
description: Bikin film dokumenter/explainer sinematik 9:16 (Reels/TikTok) berbahasa Indonesia, digambar seluruhnya dengan kode - satu gerakan kamera di atas satu papan (gabus, peta, foto arsip, kartu, angka besar), stempel/stabilo/angka naik tepat di kata narator, SFX sintetis, subtitle di atas zona UI. Pakai untuk "video dokumenter", "sejarah", "explainer", "kisah nyata", "kayak Vox", "papan bukti", atau topik sejarah/sains/peristiwa yang mau dijadikan reel. Bukan untuk seri Peta Cuan, Peta Tubuh, atau Duit yang nggak diomongin.
---

# /cinematic-reel

Adaptasi 9:16 + bahasa Indonesia dari skill **cinematic-film** ([Moh4696/cinematic-skill](https://github.com/Moh4696/cinematic-skill), MIT © 2026 exploraX, commit `bf43556`, lisensi di `LICENSE-cinematic-skill.txt`). Engine Skia (Python) - tiap frame digambar kode, render deterministik, ganti suara = timing ikut sendiri.

Identitas visual **terpisah** dari Peta Cuan / Peta Tubuh / Duit yang nggak diomongin (jangan pakai `brand.css`, lime, lavender). Tanpa handle/watermark akun. Contoh jadi: `projects/cinematic-reel/krakatau/`.

## Yang diubah dari aslinya

| Bagian | Asli | Di sini |
|---|---|---|
| Format | 16:9 1920x1080 | **1080x1920** default (`render.py --size`) |
| Subtitle | 26% bawah | pita 60-88% tinggi (di atas UI Reels/TikTok), ukuran huruf setara 1080p |
| Suara | `say`/espeak + `split_takes.py` | **VoxCPM2** klon narator (`vo_voxcpm.py`, satu klip per baris) |
| Waktu kata | porsi huruf per baris | **faster-whisper** (`align_words.py`) -> `doc.W()` & subtitle pakai waktu kata asli; fallback porsi huruf |
| Angka | `36,000` | `36.000` (pemisah ribuan Indonesia) |

Sisanya (looks, item, kamera, spotlight, SFX, mix, `references/*.md`) sama dengan aslinya; baca `references/film.md` sebelum menulis scene.

## Aturan

1. **Satu hero per baris**; spotlight meredupkan sisanya.
2. **Hit jatuh di kata yang diucapkan**: `doc.W(baris, "kata")` mencari di teks `spoken` (minta "tiga", bukan "36").
3. **Waktu cerita cuma maju** setelah pembuka.
4. **Teks terbaca di HP dalam 1 detik**: huruf kondensed besar, label ≥3% tinggi frame (di 9:16: world px ≥ `0.03 * 6827 / zoom`).
5. **Tidak ada yang dikarang tapi tampak asli.** Foto asli dicatat kreditnya; dokumen buatan kode = "rekonstruksi"; AI still hanya ilustrasi.
6. **Detail, bukan bentuk dasar.** User tidak mau kotak/lingkaran polos. Tiap hero = gambar arsip asli (domain publik / CC BY-SA, dengan kredit) atau ilustrasi kode berlapis (`scripts/illus.py`: `Barograph` kertas grafik dengan jarum menggambar, `TsunamiWave` ombak gaya gravir + pantai, pohon kelapa, rumah panggung, penggaris tinggi). Kit renungan (sudah ada): `Hourglass` (jam pasir kayu, pasir turun, label terukir), `Candle`, `TearCalendar` (lembar sobek melayang), `Tangle` (benang kusut), `Panel(kind=path|terraces|tea|window)`, `CityNight`, `PrayerMat` (sajadah + tasbih). Hindari `Card` polos dan `PenMark("ellipse")` sebagai hero; tambah item baru di `illus.py` bila perlu (subclass `Item`: `bounds`, `draw`, `cues`).
7. **Cek fakta semua klaim** dalam satu putaran pencarian paralel; klaim yang sumbernya beda-beda ditulis longgar ("puluhan meter", "salah satu ... yang pernah tercatat"). Catat di `fact_notes`.

## Layout 9:16

- Frame di zoom 1 = **3840 x 6827** world px (skala ikut lebar). Papan tetap dirancang melebar, tapi kluster ditumpuk **vertikal** dan kamera lebih sering zoom-out.
- Taruh hero di ±40% tinggi frame: kamera `y = hero_y + 6827/zoom * 0.1` (helper `lift()` di `krakatau/scene.py`). Pita 60-88% milik subtitle - angka besar jangan di situ.
- Pull-back akhir: seluruh cerita muat dalam lebar 3840/zoom; sisa atas-bawah = papan, jangan kosong melompong (taruh judul/tanggal di sana).

## Alur (gate = tunggu approve user)

1. **Naskah** `script.json` (takes -> lines: `text`, `spoken` angka dieja, `hero`, `typed`, `gap_after`) + `fact_notes`. 25-30 dtk ≈ 7 baris, 60-90 dtk ≈ 150-230 kata. `make_beats.py` -> `beats.md`. **Gate:** beat table + fakta (boleh digabung dengan gate 3 untuk contoh pendek).
2. **Gambar** (wajib ada hero visual yang detail): `photos.json`; arsip via `fetch_commons.py`. API Commons sering 429 lewat proxy: ambil nama file dari halaman artikel Wikipedia (HTML, bukan API), cek lisensi di halaman `File:` lalu unduh `https://commons.wikimedia.org/wiki/Special:FilePath/<nama>?width=1280` (lebar thumbnail harus standar: 960/1280/1920; jeda beberapa detik antar unduhan) ke `assets/photos/`, isi `file`, `credit`, `license`. Peta: `map.json` -> `make_map.py` (world-atlas via jsdelivr jalan). Lalu `get_fonts.py`, `prep_assets.py`.
3. **Suara**: `vo_voxcpm.py` -> `build_narration.py` -> `align_words.py`. Cek laporan "words matched".
4. **Scene** `scene.py`, lalu `render.py --probe t1,t2,…` (1080x1920) -> **1 contact sheet** ≤360 px/frame. **Gate:** user approve still.
5. **Suara efek & render**: `render.py --cues` -> `build_sfx.py` -> `mix_soundtrack.py` (default -14 LUFS) -> `render.py --out out/final.mp4 --audio audio/mix.m4a` (jalankan di background) -> `burn_captions.py --style highlighter` + SRT.
6. **Serah**: mp4 + caption + "Sumber: …" + `credits.md` kalau ada foto.

## Suara narator

VoxCPM2 (Apache-2.0), klon `projects/duit-nggak-diomongin/audio/voice/narator_ref.wav` (+ `.txt`), lalu `atempo=0.88`. Teks `spoken`: angka dieja ("delapan belas delapan puluh tiga"), singkatan per huruf. Jangan ganti suara tanpa izin user.

## Setup (container baru)

```bash
apt-get install -y libegl1 libgl1                    # skia-python butuh libEGL
python3 -m venv $SP/skenv && $SP/skenv/bin/pip install skia-python numpy pillow scipy
# suara: venv dengan torch (CPU) + voxcpm==2.0.3, HF_HOME untuk model openbmb/VoxCPM2 (±5 GB)
# timing: venv dengan faster-whisper + librosa
$SP/skenv/bin/python .claude/skills/cinematic-reel/scripts/check_setup.py
```

Semua script: `--project <folder>`; jalankan engine dengan python dari venv skia. Kecepatan (CPU 4 core): still ±1,3 dtk, film 31 dtk 1080x1920 ±4 menit + subtitle ±1,5 menit. Untuk dikirim: encode ulang `-crf 25` (±30 MB per 30 dtk; grain bikin file besar).

Contoh yang sudah di-approve user: `projects/cinematic-reel/krakatau/` (dokumenter: peta + arsip + ilustrasi) dan `projects/cinematic-reel/peluang-100/` (renungan/kutipan 75 dtk: look charcoal, papan grid 3x4, tanpa musik). Untuk kutipan tokoh: baca teks persis, kalimat narator terpisah, nama di layar, tanpa foto tokoh, sumber di caption. Durasi kurang? tambah `gap_after` di `audio/segments.json` lalu `build_narration.py` + `align_words.py` lagi.

## Cek mandiri (dari aslinya + 9:16)

- Tinta gelap di papan gelap = hilang: pakai huruf terang, atau `bar=HILITE, bar_h=0.92`.
- Kamera pindah tapi spotlight tertinggal: pakai `film.shot()`.
- Hero/angka masuk pita subtitle (60-88%) atau terpotong tepi kiri-kanan (lebar 9:16 sempit!).
- Label peta tabrakan; kluster nangkring di tepi peta.
- Highlight meleset dari kata: `PaperDoc.phrase_spans`, `doc.on(print, fx, fy)`.
