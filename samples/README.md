# Sample video per skill

Semua video 9:16, 1080x1920, 30 fps. Tiap `.sheet.jpg` adalah contact sheet; kotak merahnya safe area Instagram.

## artemnovitckii/claude-animation-skills

| Skill | File | Durasi | Isi |
|---|---|---|---|
| `/graph` | `graph.graph.mp4` | 4,0 s | 0 → 100.000 followers, Jan–Sep |
| `/minimalistic-graphics` | `minimalistic.minimalistic-graphics.mp4` | 3,8 s | "setiap langkah terasa kecil. / sampai kamu menoleh ke belakang." |
| `/dan-koe` | `dan-koe.dan-koe.mp4` | 4,0 s | "satu pilihan. / lalu pilihan berikutnya." |
| `/kurzgesagt` | `kurzgesagt.kurzgesagt.mp4` | 4,0 s | Semua planet muat di antara Bumi dan Bulan (saat Bulan terjauh) |
| `/map-route` | `map-route.map-route.mp4` | 4,0 s | Rute 2,8 km ke "Gym Senayan", 9 menit |
| `/breakdown` | `breakdown.breakdown.mp4` | 4,2 s | HP diurai jadi 6 lapisan berlabel |
| `/low-poly` | `low-poly.low-poly.mp4` | 4,8 s | Anjing menunggu di stasiun Shibuya |
| `/minecraft` | `minecraft.minecraft.mp4` | 4,0 s | Rumah tersusun "blok demi blok" |
| `/stick-figure` | `stick-figure.pirate.mp4` | 37,3 s | Contoh bawaan: kenapa bajak laut pakai penutup mata (suara Kokoro, musik + SFX) |
| `/zach-d-films` (= `/zach-3d-films`) | `zach-d-films.armor.mp4` | 29,5 s | Contoh bawaan: bisakah baju zirah kuno menahan peluru (suara Kokoro) |

Spec JSON di folder ini bisa diedit lalu dirender ulang dengan `build.py` skill-nya.

Catatan:
- Skill cepat: teks di spec ditulis dalam bahasa Indonesia. Beberapa label tertanam di template tetap bahasa Inggris (nama planet di `/kurzgesagt`, "Arrived"/"min" di `/map-route`).
- Dua engine besar memakai contoh bawaan berbahasa Inggris. Suara gratis Kokoro dan word-timing Parakeet hanya untuk bahasa Inggris; reel berbahasa Indonesia butuh rekaman suara sendiri dan alignment lain.
- `/zach-d-films` dirender tanpa GPU (`GL=swiftshader`, ±2,5 s/frame). Voiceover-nya dibuat ulang dengan Kokoro dan tiap kalimat ditaruh di waktu caption aslinya, karena contohnya dikirim tanpa suara.

## emilkowalski/skills — `animate`

| Skill | File | Durasi |
|---|---|---|
| `animate` | `animate-emil.mp4` | 13,6 s |

Skill ini menghasilkan kode animasi UI, bukan video. Video ini demo UI (daftar tugas) yang animasinya mengikuti tabel skill tersebut: stagger 50 ms, tombol press 0,97, toast keluar lewat jalan masuknya, dropdown 180 ms dari tombolnya, modal 250 ms dari skala 0,96, hold-to-confirm 2 s linear, dan shortcut keyboard tanpa animasi. Kurva: `cubic-bezier(0.23, 1, 0.32, 1)` (ease-out), `cubic-bezier(0.77, 0, 0.175, 1)` (ease-in-out), `cubic-bezier(0.32, 0.72, 0, 1)` (drawer).

## Custom: `/breakdown` anatomi torso

| File | Durasi | Isi |
|---|---|---|
| `breakdown.torso-anatomi.mp4` | 10,5 s | Torso manusia diurai 6 lapisan: otot dada, tulang rusuk, jantung, paru-paru, organ perut, tulang belakang |

Gaya `/breakdown` (latar gelap, label bernomor di kanan) dengan model anatomi asli. Source di `src/breakdown-torso/`:
- `scripts/anat_build.py`: menggabungkan, memotong dan menyederhanakan mesh BodyParts3D per organ jadi GLB.
- `scripts/anat_lungs.py`: memisahkan pohon bronkus, arteri dan vena pulmonalis.
- `scripts/anat_lungvol.py`: BodyParts3D tidak punya permukaan paru-paru, jadi bentuknya dibuat dari rongga di dalam tulang rusuk (convex hull) dikurangi jantung, pembuluh besar, tulang belakang dan kubah organ perut.
- `index.html` + `render.mjs`: scene three.js dan perender frame-per-frame (Playwright + ffmpeg). Sebelum render, buat symlink `three` dan `node_modules` ke `kit/node_modules/three` dan `kit/node_modules` milik repo animation-skills, lalu jalankan `node render.mjs video out.mp4`.

Catatan: BodyParts3D tidak punya otot perut lurus (rectus abdominis), jadi lapisan otot berisi pectoralis mayor, serratus anterior dan oblique eksternal.

Atribusi model: BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International. (Kredit ini juga tampil kecil di video.)

## Storytelling anatomi 3D: "Perjalanan Satu Napas"

| File | Durasi | Isi |
|---|---|---|
| `anatomi-story.perjalanan-satu-napas.mp4` | 59,6 s | Oksi si molekul oksigen: hidung → paru-paru → darah → jantung → otak & otot kaki → kembali sebagai CO₂ dan keluar lewat hidung. Narasi bahasa Indonesia (edge-tts, suara Ardi), caption per kata, angka fakta, musik + SFX sintetis |

Fakta di narasi: ±20.000 napas per hari, ±480 juta alveoli, ±100.000 km pembuluh darah, otak ±2% berat badan tapi memakai ±20% oksigen, darah keliling tubuh dalam ±1 menit.

Render ulang (dari `src/anatomi-story/`):
1. `python3 scripts/vo_id.py ardi/script.json ardi/audio id-ID-ArdiNeural +12% +3Hz` → `vo.wav` + timing per kata.
2. `python3 scripts/story_audio2.py ardi/audio/vo.wav ardi/mix.wav ardi/audio_cfg.json` → `ardi/mix.wav` (musik, detak jantung, whoosh, riser, dentuman, VO di atasnya).
3. `PAGE=ardi.html node render.mjs video ardi/silent.mp4 [f0] [f1]` (bisa dipecah jadi beberapa proses), lalu gabung dengan `mix.wav` + `loudnorm=I=-14`.

### Engine

Source di `src/anatomi-story/`: seluruh tubuh dari BodyParts3D (kulit transparan, kerangka, otak, jantung, paru-paru, arteri, vena, otot kaki), "Oksi" si molekul oksigen yang bergerak di jalur anatomi asli (hidung → batang tenggorok → paru-paru → jantung → aorta → karotis → otak), caption per kata, label organ, dan gelombang cahaya dari jantung ke seluruh arteri.

- `scripts/body_build.py`: mesh seluruh tubuh + titik jalur (`models/points.json`).
- `scripts/transcribe.py`: timing per kata dari voice over apa pun (faster-whisper, bahasa Indonesia).
- `scripts/vo_id.py`: voice over bahasa Indonesia (edge-tts, suara Ardi/Gadis) dengan timing per kata.
- `scripts/story_audio.py`: drone, detak jantung, desir napas, riser, dentuman, di-mix di bawah suara.
- `index.html` + `render.mjs`: scene dan perender frame-per-frame.

Versi tes (`anatomi-story.tes-vo.mp4`, 17,6 s) memakai klip audio pihak ketiga, jadi file videonya tidak di-commit ke repo.

## Custom: `/stick-figure` "2 juta sel darah merah per detik"

| File | Durasi | Isi |
|---|---|---|
| `stick-figure.sel-darah-merah.mp4` | 69,2 s | Kisah sel darah merah: pabrik di sumsum tulang merah (pinggul, dada, tulang belakang), sel punca membelah, ginjal kirim sinyal saat oksigen turun, ±1 minggu diisi hemoglobin, inti sel dibuang, membawa ±1 miliar molekul oksigen, menyelip di pembuluh sempit, hidup ±120 hari, ditangkap limpa, zat besi didaur ulang |

Gaya `/stick-figure` (dunia kartun cerah, garis tebal, whip transition, caption 1–2 kata) dengan narasi bahasa Indonesia edge-tts (Ardi, kecepatan normal +0%, +2Hz, jeda antarkalimat 0,5 s). Penghitung di atas layar menghitung 2 juta sel per detik sejak video mulai, jadi saat kalimat "lebih dari seratus juta" diucapkan angkanya memang sudah lewat 100.000.000.

Source di `src/stick-sel-darah/` (folder reel untuk engine `skills/stick-figure/engine`):
- `script.json`: narasi; `audio/words.json` timing per kata dari edge-tts, `audio/words_new.json` versi caption (tanda baca dan angka). Shot di `shots.js` ditulis dengan timing versi pertama (`audio/words_ref.json`, lebih cepat); `audio/warp.json` memetakannya ke narasi yang sekarang, jadi animasi dan SFX ikut melambat.
- `web/env2.js`: properti baru (sel darah merah, sel muda + inti, sel punca, tulang, kerangka, ginjal, limpa, pabrik, penghitung); `web/shots.js`: 16 shot.
- `audio.py`: musik dan SFX sintetis di bawah suara.

Render: buat VO dengan `GAP=.5 GAP_Q=.65 python scripts/vo_id.py script.json audio id-ID-ArdiNeural +0% +2Hz` (dari `src/anatomi-story`), `python audio.py`, lalu `node <engine>/tools/render.js segments 0,1,...,15` dan gabungkan `seg/shot_*.mp4` dengan `audio/mix.wav`.

## `/peta-cuan-reel` (versi awal, UI masih gaya referensi): "Jakarta Tenggelam Pelan-pelan"

| File | Durasi | Isi |
|---|---|---|
| `projects/jakarta-tenggelam/jakarta-tenggelam.mp4` | 68,0 s | Mesin waktu di atas peta 3D Jakarta: cold open skenario 2050 → Jakarta hari ini → putar balik ke 1527 → Batavia & banjir 1621 → Banjir Kanal Barat → kota menyedot air tanah dan ambles → masjid Wal Adhuna di balik tanggul → skenario 2050 → Tokyo. Narasi edge-tts Ardi, musik + SFX sintetis |

Source, data, dan cara render ulang: `projects/jakarta-tenggelam/README.md`. Naskah + cek fakta: `projects/jakarta-tenggelam/storyboard.md`.
