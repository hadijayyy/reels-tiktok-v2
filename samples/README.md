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
