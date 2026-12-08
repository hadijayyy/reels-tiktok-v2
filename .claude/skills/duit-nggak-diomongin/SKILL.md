---
name: duit-nggak-diomongin
description: Bikin episode seri "Duit yang nggak diomongin" (keuangan pribadi pekerja kantoran, faceless VO + B-roll 3D) dengan style Tabletop App Flythrough 9:16 - meja kayu, kartu kertas, karakter voxel benda, satu take kamera. Pakai saat user minta episode baru seri ini, naskah/storyboard-nya, render, atau revisi episode yang ada.
---

# /duit-nggak-diomongin

Seri Reels/TikTok ±60 s, 1080×1920, 30 fps. Narator "temen sebelah meja": 28 th, gaji Rp8 juta, jujur tanpa drama, gaya "gua/lu". Identitas visual **terpisah** dari Peta Cuan dan Peta Tubuh (jangan pakai `brand.css`, lime, atau ticker). Tanpa handle/watermark akun.

Project: `projects/duit-nggak-diomongin/` (engine, script per episode, audio, README dengan sumber).

## Ciri khas seri (wajib tiap episode)

| Elemen | Aturan |
|---|---|
| Pembuka | VO selalu mulai "Tanggal 25. Gaji masuk." |
| Penutup | VO "Gaji masuk, gaji keluar. Yang nyisa: …" + kartu penutup jatuh ke meja (episode berikut / ajakan simpan). |
| Sticky note kuning | 1 per episode, isinya 3 langkah solusi; ditulis di pad lalu ditempel ke monitor. Episode berikutnya monitor sudah membawa sticky note episode sebelumnya. Eps 3: tiga note jejer. |
| Kalkulator HP | Angka penting selalu muncul di kalkulator HP, warna merah `#d23a3a`, lalu angka besar "naik" dari layar. |
| Disclaimer | "EDUKASI, BUKAN SARAN KEUANGAN." kecil di bawah. |

## Style: Tabletop App Flythrough (9:16)

Diadaptasi dari style *Tabletop App Flythrough* di [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar) oleh Lemomo (LemoLab). Docs CC BY-NC 4.0 + izin tambahan untuk film sendiri (komersial boleh); kode engine MIT (`engine/lib/LICENSE-NOTICE.md`). Film yang dibuat = milik user.

- **Meja = dunia.** Mat kertas bertitik (grid 0,03) di atas meja kayu oak terang, satu matahari sore rendah dari kiri-belakang (bayangan panjang), fill langit dingin/lantai hangat. Props: monitor (layar mati, matte), mug, pena, earbuds.
- **Layar = kartu kertas** tebal beberapa mm dengan UI tercetak: HP (m-banking, kalkulator, home screen, chat, telepon), struk cicilan, kartu data. Tidak ada logo/UI aplikasi asli; nama app generik ("Cicil", "Nanti", "Bank Kita").
- **Karakter = benda voxel** (pixel sprite yang "pop" jadi mainan): slip tagihan, koin, amplop, dll. Bermata, berkedip, lompat dengan squash & stretch, memantul saat menunggu. Narator tidak pernah terlihat; aksi jempol = perubahan di layar HP.
- **Satu take.** Tanpa cut: kamera meluncur, mengorbit, dan "whip" antar stasiun; penutup = tarik mundur ke seluruh meja.
- **Teks di dunia hanya kata kunci dan angka**; kalimat lengkap ada di subtitle.

Warna (`engine/lib/cards.js` COL): paper `#e5e9ed`, dot `#c8cfd7`, card `#fdfdfc`, ink `#20252b`, mute `#7f8790`, aksen amber `#e8890c` (satu hal penting per layar: badge episode, angka rata-rata), merah `#d23a3a` hanya untuk masalah/utang, hijau `#3c9c6e` hanya untuk uang masuk/berhasil, lemon `#f6d54a` hanya sticky note. Cast: teal `#2f8fb0`, plum `#8a5a9e`, mustard `#d9a441`, slate `#5a6f9e`.

Huruf: Instrument Sans (judul, angka besar, subtitle), IBM Plex Mono (label caps berjarak). Subtitle: bar tinta 74% di y ±1452 (di atas zona UI Reels/TikTok), satu frasa per cue, angka kunci di `<b>` amber.

## Suara narator

VoxCPM2 (engine VoiceStudio, Apache-2.0), clone dari `audio/voice/narator_ref.wav` (desain vx3: "young Indonesian man in his late twenties, friendly and relaxed, conversational storytelling at an unhurried pace") dengan prompt + reference, lalu `atempo=0.88`. Teks TTS: angka dieja ("seratus delapan puluh sembilan ribu"), singkatan per huruf ("O J K"), "iDebKu" → "ai deb ku". Jangan ganti suara tanpa izin user.

## Steps

1. **Naskah → `<eps>/script.json`**: `lines[{id, cues[{say, show}]}]` + `sources`. Cek fakta semua klaim dalam satu putaran pencarian paralel; kalau sumber lemah, usulkan kalimat pengganti ke user.
2. **VO**: `HF_HOME=… <venv-voxcpm>/python vo_eps.py epsN` → `epsN/audio/vo.wav`, `lines.json`. Satu baris saja: tambah id baris di argumen.
3. **Timing**: `<venv>/python align.py epsN` (faster-whisper small, id) → `subs.json` (waktu per kata). Cek laporan "words matched"; kalau rendah, dengarkan barisnya.
4. **Film**: `engine/epsN/film.js` (salin pola `eps1/film.js`): `MAT`, `CARDS`, `build(ctx)` → `update(t)`, `keys(ctx)` (kamera), `shakes`, `dur`. Semua waktu dari `cue(line, k)` / `word(line, k, w)`, bukan angka tetap.
5. **Still dulu**: `cd engine && node render.mjs stills epsN 1.0,8.5,… out/check` → 1 contact sheet ≤360 px/frame, kirim ke user, tunggu approve.
6. **Render**: `node render.mjs info epsN` (events.json) → `python3 audio.py epsN` (mix.wav) → 4 proses paralel `node render.mjs video epsN out/parts/pK.mp4 f0 f1` → concat + mux `loudnorm=I=-14:TP=-1.5`.
7. **Serah**: mp4, contact sheet, caption + "Sumber: …" + "Konten edukasi, bukan saran keuangan.", daftar sumber di README.

## Setup (container baru)

- Engine: `cd engine && npm install` (three@0.170, @fontsource instrument-sans + ibm-plex-mono). Playwright global sudah ada.
- Suara: venv Python dengan `torch torchaudio` (index CPU pytorch) + `voxcpm==2.0.3`; model `openbmb/VoxCPM2` (±5 GB, unduh otomatis). Timing: `faster-whisper`.
- Render ±9 s/frame/proses di 4 sub-frame (kualitas "Standar", tanpa DOF, swiftshader); 4 proses paralel → episode 80 s ≈ 1,5 jam. Jalankan di background.

## QA sebelum serah

- [ ] Pembuka "Tanggal 25. Gaji masuk." dan penutup "Gaji masuk, gaji keluar. Yang nyisa…" ada.
- [ ] Sticky note kuning muncul dan nempel di monitor; angka penting merah di kalkulator HP.
- [ ] Tiap stasiun ada gerak kecil (karakter memantul/berkedip); tidak ada diam > 1,5 s.
- [ ] Teks di dunia terbaca di sudut kamera itu dan tidak ketutup subtitle; subtitle di atas zona UI.
- [ ] Merah hanya untuk utang/masalah, hijau hanya uang masuk, lemon hanya sticky note, aksen amber satu per layar.
- [ ] Semua angka punya sumber tercatat; tidak ada nama/logo app atau bank asli.
- [ ] Disclaimer tampil; tanpa handle akun.
