---
name: geo-time-machine-reel
description: Bikin reel "mesin waktu di atas peta 3D" ala video viral Bandung danau purba (@lucacadi, 109K likes, 8,9K share, 10,3K save). Terrain satelit 3D, timeline HUD yang menghitung mundur/maju, cold open klimaks, rewind ke masa lalu, lalu babak kronologis sampai hari ini. Pakai saat user minta konten sejarah/geologi/kota di peta 3D, "kayak video Bandung danau purba", reel time-lapse tempat, ide konten format ini, atau script/storyboard untuknya.
---

# /geo-time-machine-reel

```
┌────────────────────────────────────┐
│ BABAK V · LINIMASA   19 Ribu Thn Lalu│  HUD timeline: selalu di atas, counter berjalan
│ ●━━━━━━━━━━━━━━━━━━━━━━━━━━●━━━━━━ │  6 titik era, handle bergerak kiri→kanan
│ BABAK V  20–16 RIBU TAHUN LALU     │  kicker mono oranye
│ Tanggul Barat Jebol                │  judul babak serif
│        ┌JEBOLAN CUKANGRAHONG┐      │  callout landmark + garis penunjuk
│   ▲▲▲  terrain satelit 3D  • Batujajar │  pil nama kota
│ ┌────────────────────────────────┐ │
│ │ Satu kalimat narasi, 2-3 baris │ │  caption kotak gelap, sepertiga bawah
│ └────────────────────────────────┘ │
└────────────────────────────────────┘
```

Format: **satu tempat yang dikenal audiens, diputar mundur jutaan/ribuan tahun, lalu diputar maju sampai hari ini, semua di atas terrain 3D asli tempat itu.** Detail analisis video referensi ada di `references/breakdown-bandung.md`, frame referensi di `references/ref-*.jpg`, bank ide di `references/ideas.md`.

## Kenapa format ini jalan (yang wajib dipertahankan)

1. **Cold open = klimaks.** Detik 0 langsung adegan paling dramatis (lahar menyumbat sungai), bukan intro. Judul besar + pil "TAHUKAH KAMU? · 90.000 THN LALU" + caption hook. Penonton dapat payoff visual sebelum sempat scroll.
2. **"Hari ini" jadi jembatan personal.** Detik ±4 pindah ke kota sekarang (gedung, landmark ikonik, angka penduduk). Penonton lokal nyari rumahnya sendiri, ini yang memicu share ("kirim ke temen Bandung").
3. **Rewind ritual.** Kartu "2026 M → LAUTAN PURBA" + counter angka tahun berputar mundur cepat. Ini janji perjalanan, jadi orang bertahan.
4. **Timeline HUD = progress bar cerita.** Penonton bisa lihat masih ada 4 titik lagi sebelum "2026 M Bandung". Rasa "tanggung, dikit lagi" menaikkan watch time dan replay.
5. **Satu babak = satu perubahan bentang alam yang kelihatan.** Laut surut, gunung tumbuh, meletus, danau terisi, tanggul jebol, kota tumbuh. Kalau satu babak tidak ada perubahan visual di terrain, buang babaknya.
6. **Nama tempat asli di peta.** Label Padalarang, Cimahi, Lembang, Batujajar = social proof + kebanggaan lokal + bahan komentar ("rumah gua di situ!").
7. **Angka konkret di label**: "G. SUNDA PURBA · 3.850 M", "SESAR LEMBANG · 29 KM". Satu angka per callout.
8. **Bisa dipahami tanpa suara.** Rekaman referensi diputar mute dan tetap bisa diikuti karena caption + judul babak + HUD. Wajib tetap begitu.

## Steps

1. **Pilih tempat + plot.** Pakai `references/ideas.md` atau skill `viral-hook-formula`. Syarat: tempatnya dikenal luas, ada 5-7 perubahan fisik yang bisa digambar di terrain, dan ada kondisi "hari ini" yang dekat dengan audiens.
2. **Riset dan fact-check** tiap tahun, angka, dan nama (web search). Klaim yang diperdebatkan pakai "diduga"/"disebut". Catat sumbernya di file proyek. Satu angka salah = kolom komentar isinya koreksi.
3. **Tulis script** pakai blueprint di bawah. Total 45-70 detik, 9-13 kalimat, tiap kalimat 12-22 kata (±3-6 detik dibaca).
4. **Tentukan 6 titik timeline** (label angka + kata kunci 1 kata), misal `25 Jt / Laut`, `560 Rb / G. Sunda`, `205 Rb / Kaldera`, `90 Rb / Danau`, `16 Rb / Jebol`, `2026 M / Bandung`. Skala posisi di bar boleh tidak linear (rata per titik).
5. **Storyboard per shot**: kamera (posisi, arah, gerak), kondisi terrain (level air, tinggi gunung, partikel), warna langit, label yang muncul, caption, nilai counter awal-akhir.
6. **Build** (lihat "Produksi"). Render still di tiap awal babak dulu, cek, baru render full.
7. **QA**: semua teks di dalam safe area IG (atas 220 px dan bawah 380 px di 1080x1920 jangan ada caption/judul penting kecuali HUD), label tidak tabrakan, counter tidak pernah lompat arah yang salah, angka cocok dengan narasi.
8. **Caption post + CTA** (lihat bawah). Serahkan mp4, contact sheet, dan daftar sumber.

## Blueprint script (struktur referensi)

| # | Bagian | Durasi | Isi | HUD counter |
|---|---|---|---|---|
| 0 | **Cold open** | 0-4 s | Hook "Tahukah kamu, [tempat] dulu [kejadian ekstrem] karena [penyebab bernama]?" di atas adegan klimaks | diam di tahun klimaks, kicker "FAKTANYA · …" |
| 1 | **Prolog: Hari ini** | 4-7 s | "Hari ini, [angka besar] tinggal di [bekas …]. Begini kisahnya." Kota modern, 1-2 landmark ikonik 3D | tahun sekarang |
| 2 | **Rewind** | 7-9 s | Kartu "2026 M → [ERA AWAL]" + subjudul "Menelusuri … hingga …" | berputar mundur cepat (ease-in) |
| 3-8 | **Babak I-VI** | 5-9 s tiap babak | Satu kalimat per babak, satu perubahan bentang alam | berjalan maju sepanjang rentang babak |
| 9 | **Kembali ke hari ini** | 4-6 s | Tutup lingkaran: kota sekarang, kalimat penutup yang menyentil ("dan sesarnya masih aktif sampai sekarang") | tahun sekarang, handle di ujung kanan |

Aturan narasi:
- Bahasa Indonesia rapi tapi santai, kalimat aktif, kata kerja dramatis (menjulang, meruntuhkan, menyumbat, menenggelamkan, jebol, menguras).
- Angka diucapkan dengan kata di VO ("dua ratus ribu tahun lalu") tapi ditulis angka di HUD/label.
- Penutup jangan "sekian/terima kasih". Pakai fakta yang bikin kepikiran atau loop ke hook supaya video replay mulus.
- Tidak ada em dash di caption.

## Spesifikasi visual (canvas 1080x1920, 30 fps)

**Terrain**
- Satelit asli + DEM, eksagerasi vertikal ±1,8-2,5x supaya gunung terasa raksasa.
- Kamera sinematik oblique 30-55°, selalu bergerak pelan (dolly/orbit/push-in). Tidak pernah diam total.
- Atmosfer/fog kuat di kejauhan, horizon lembut.
- Warna langit per era: sepia hangat (hari ini/prolog), abu kebiruan (laut purba, danau), oranye-cokelat gelap (letusan), ungu pucat sore (kota lahir). Transisi langit = penanda pindah zaman.
- Elemen dinamis: bidang air yang naik/turun (laut, danau), sungai garis biru terang bercahaya, gunung yang tumbuh/runtuh (morph heightmap), partikel abu/bara/asap, aliran lahar (tekstur cokelat-oranye mengalir di lembah), kota = ribuan kotak putih instanced yang muncul dari pusat keluar, landmark low-poly putih kecil.

**HUD timeline (selalu tampil, top ±130 px dari atas konten)**
- Panel gelap `rgba(22,24,28,.88)`, radius 10, lebar ±92%, tinggi ±75 px, bayangan halus.
- Kiri atas: kicker mono kecil abu (`BABAK V · LINIMASA`, `HARI INI · BANDUNG RAYA`, `FAKTANYA · 90.000 THN LALU`).
- Kanan atas: counter mono bold kuning-oranye `#f5b23c`, format `22,3 Juta Thn Lalu`, `429 Ribu Thn Lalu`, `1956 M`, `2026 M`.
- Track tipis gradasi biru `#3fa7ff` (kiri, zaman laut) ke merah-oranye `#ff5b2e` lalu kuning; bagian yang sudah dilewati menyala, sisanya abu.
- Handle bulat putih-kuning dengan glow.
- 6 titik: angka mono kecil + kata kunci; titik aktif bold putih.

**Teks**
- Judul cold open: sans extra-bold uppercase putih 2 baris, kata kunci pertama oranye `#ff9a2e`, drop shadow gelap. Di atasnya pil oranye `#e2622b` teks mono kecil. Di bawahnya subjudul dalam kotak gelap kecil diawali "…".
- Judul babak: kicker mono oranye kecil (`BABAK V   20 – 16 RIBU TAHUN LALU`) + judul serif putih ±48 px dengan bayangan, kiri atas di bawah HUD.
- Pil kota: kotak hitam radius penuh, titik putih + nama bold ±24 px (`• Cimahi`).
- Callout landmark: uppercase letter-spacing lebar, bold putih di kotak gelap, garis bawah tipis berwarna (oranye untuk sesar/bahaya, teal untuk air/jebolan, putih netral), garis penunjuk vertikal tipis ke titik di terrain.
- Caption narasi: sans bold putih ±40 px, kotak `rgba(15,15,15,.78)` radius 6, lebar ±82%, rata tengah, 2-3 baris, posisi y ±66-74%. Muncul per kalimat (bukan per kata).

## Produksi (engine di repo ini)

**Engine yang sudah jadi: `projects/jakarta-tenggelam/`** (lihat README-nya). Untuk tempat baru, salin folder itu, ganti bbox di `data/build_data.py`, jalankan `build_data.py` + `build_coast.py`, lalu tulis ulang bagian label, sungai, `SHOTS` dan `state(t)` di `engine/main.js`. HUD, caption, judul, label, air/banjir, kota instanced, sungai menggambar sendiri, hujan, dan `render.mjs` bisa dipakai apa adanya.

Pelajaran dari produksi Jakarta (wajib dicek di tempat baru):
- **DEM dataran rendah berisik** (atap, pohon ±5-15 m). Haluskan dulu, dan pakai eksagerasi kecil untuk dataran (±5x), lebih besar untuk gunung. Tanpa ini kota datar kelihatan seperti pegunungan runcing.
- **Setelah dihaluskan, paksa dasar laut di bawah muka air**, kalau tidak terrain menutupi laut dekat pantai jadi bercak hitam.
- **Sentinel-2 cloudless 2016 masih ada awan** di puncak gunung. Tambal pakai normalized blur (`declouded()` di `build_data.py`). Versi 2018+ lisensinya non-komersial.
- **Masker laut**: DEM lama menganggap pulau reklamasi sebagai laut; pakai warna satelit untuk koreksi, lalu flood-fill dari tepi peta.
- **Skala model**: gedung 50-100 m, landmark dibesarkan 3-5x. Tembok/tanggul tipis (±65 m), kalau tebal jadi balok raksasa di close-up.
- **Kamera close-up jangan lebih dekat dari ±1,5 km**: citra 19 m/px blur kalau terlalu dekat.
- **Penurunan/kenaikan muka air perlu pembanding visual**: lembar transparan bergaris di ketinggian muka laut membuat "lebih rendah dari laut" langsung terbaca.
- Render: ±1 s/frame satu proses swiftshader; 4 proses paralel di 4 core ±3,5 s/frame per proses.

Pola render: halaman three.js dengan `window.renderAt(t)` + `window.DURATION`, dirender frame-per-frame oleh Playwright lalu dipipe ke ffmpeg. Di container ini Playwright global hanya bisa di-`require`, jadi di `.mjs` pakai `createRequire(import.meta.url)('playwright')`. Three.js: `npm install three@0.169.0` di folder engine.

1. **Data terrain**: tile elevasi Terrarium (`https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png`, decode `h = R*256 + G + B/256 - 32768`) zoom 11-12 untuk area ±40x60 km. Citra: Sentinel-2 cloudless (EOX, cantumkan atribusi) atau sumber lain yang lisensinya jelas. Unduh sekali, jahit jadi satu heightmap PNG 16-bit + satu tekstur JPG, simpan di folder proyek. Kalau host diblokir jaringan, minta izin buka host-nya.
2. **Mesh**: PlaneGeometry ±512x512 segmen, displacement dari heightmap di CPU (supaya bisa di-morph per era: gunung purba = heightmap + gaussian bump, kaldera = bump negatif). Satu `MeshStandardMaterial` dengan tekstur satelit, sedikit color grading per era di shader/uniform.
3. **Air**: plane transparan dengan level `y` dianimasikan (laut purba menutup semua, danau Bandung purba disebut sampai kontur ±712-725 mdpl, sumber berbeda, cek dulu). Sungai: CatmullRom tube tipis emisif biru dari koordinat asli.
4. **Label**: HTML overlay, posisi diproyeksikan dari koordinat dunia tiap frame. Konversi lat/lon ke koordinat mesh sekali di awal.
5. **Kota**: InstancedMesh kotak putih, sebar dari titik pusat dengan delay menurut jarak (tumbuh dari alun-alun ke luar).
6. **VO**: edge-tts bahasa Indonesia (`samples/src/anatomi-story/scripts/vo_id.py`, suara `id-ID-ArdiNeural`, ±+5%) menghasilkan timing per kata. Waktu tiap shot diambil dari timing kalimat VO.
7. **Audio**: drone sinematik rendah + rumble saat letusan/jebol + whoosh saat rewind + tik-tik halus saat counter berputar (lihat `story_audio2.py`). Loudness akhir `-14 LUFS`.
8. **Render**: still dulu (`node render.mjs stills 0.5,5,8,15,25 out/`), cek, lalu video. Tanpa GPU (swiftshader) terrain 512² masih ±1-2 s/frame, jadi pecah ke beberapa proses kalau perlu.

Jalur cepat tanpa engine 3D: capture fly-through Google Earth Studio / Cesium untuk terrain, lalu HUD, label, caption, dan efek (air, lahar, kota) dikomposisi di HTML overlay. Hasilnya mirip, tapi cek lisensi footage sebelum diposting.

## Caption post + distribusi

- Baris pertama = hook pendek ulang ("Sejarah kota Bandung yang jarang diceritakan 🌋").
- 3-5 kalimat ringkasan + "Sumber: …" (membangun kredibilitas, mengurangi debat di komentar).
- CTA share yang spesifik lokal: "Tag temen kamu yang tinggal di Cimahi/Padalarang".
- Pertanyaan pemancing komentar: "Rumah kamu dulu di dasar danau atau di pinggirnya?"
- Seri: tutup dengan "Kota mana selanjutnya?" lalu bikin sekuel dari permintaan terbanyak.

## Checklist sebelum serah

- [ ] Hook ≤ 8 detik dibaca, adegan klimaks di detik 0.
- [ ] 6 titik timeline, counter monoton tiap babak, format angka Indonesia (koma desimal, titik ribuan).
- [ ] Tiap babak ada satu perubahan fisik yang kelihatan.
- [ ] Minimal 4 nama tempat asli yang dikenal penonton target.
- [ ] Semua angka sudah dicek dan sumbernya dicatat.
- [ ] Bisa dipahami tanpa suara.
- [ ] Teks aman dari UI IG/TikTok (tombol kanan, caption bawah).
