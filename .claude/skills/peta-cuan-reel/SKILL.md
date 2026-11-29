---
name: peta-cuan-reel
description: Bikin reel keuangan/ekonomi "Peta Cuan" (cerita uang di atas peta 3D) dengan brand kit sendiri. Terrain satelit 3D, ticker harga yang menggambar sendiri, pembuka angka-dulu, transisi "tarik grafik ke kiri", bab bernomor, kartu caption kertas. Pakai saat user minta konten keuangan, ekonomi, kurs, krisis, harga tanah/properti, tambang/komoditas, sejarah dagang yang terjadi di tempat nyata, ide konten format ini, script/storyboard, atau render video-nya.
---

# /peta-cuan-reel

```
┌────────────────────────────────────┐
│ ┌ RP/US$ · KURS        JAN 1998 ┐ │  ticker: nilai + delta + garis harga
│ │ ±17.000 Rp          ▼ −86%     │ │  yang menggambar sendiri (= progres)
│ └ ─────────────────────●         ┘ │
│ [BAB 02/05]                        │  chip stabilo
│ Krisis merambat ke bank            │  judul sans
│        ┌● Jl. MH Thamrin ┐         │  price tag: tempat + nilai
│   peta 3D   ○ Kota Tua             │  pil kertas
│ ┃ Caption di kartu kertas,        │  kartu kertas rata kiri
│ ┃ rata kiri, satu kalimat.        │
│ Edukasi, bukan ajakan beli/jual.   │
└────────────────────────────────────┘
```

**Brand kit wajib dipakai:** `brand/brand-kit.md` (aturan), `brand/brand.css` + `brand/fonts/` (komponen), contoh tampilan `brand/brand-kit.png`. Video tanpa handle/watermark akun.

## Asal format dan batas meniru

Format ini lahir dari bedah reel viral @lucacadi (Bandung danau purba, `references/breakdown-bandung.md`). Yang diambil hanya **pola yang umum**: buka dengan momen paling kuat, peta 3D dengan nama tempat asli, ada penanda progres cerita, satu kalimat per bagian, bisa ditonton tanpa suara.

**Jangan pernah dipakai** (identitas mereka): panel linimasa lebar 6 titik dengan angka tahun kuning, pil oranye "TAHUKAH KAMU?", judul kapital dengan kata pertama oranye, "BABAK" + judul serif, kartu "2026 M → …"/"putar balik waktu", langit sepia/oranye/ungu per era, kotak caption gelap rata tengah, kalimat "Tahukah kamu… Hari ini… Begini kisahnya." Kalau ragu, bandingkan dengan tabel di `brand/brand-kit.md`.

## Kenapa format ini jalan

1. **Angka di 2 detik pertama.** Perbandingan nilai lama → baru memberi kejutan yang langsung terbaca, tanpa perlu suara.
2. **Tempat nyata yang dikenal.** Uang terasa nyata kalau ada di jalan yang penonton lewati. Nama tempat di peta = bahan komentar dan tag.
3. **Ticker = progress bar.** Garis harga yang belum selesai digambar bikin penonton menunggu ujungnya.
4. **Masa lalu hitam-putih, hari ini berwarna.** Penanda zaman yang langsung dimengerti.
5. **Satu bab = satu perubahan yang kelihatan** di peta atau di ticker. Kalau tidak ada yang berubah, buang babnya.
6. **Pelajaran di akhir.** Konten keuangan di-save kalau ada yang bisa dipakai penonton.

## Hemat usage (wajib)

- Kirim rencana singkat dulu untuk kerja besar (render, engine baru), kerjakan setelah disetujui.
- Cek visual: maksimal 1 contact sheet kecil (lebar ≤360 px per frame) per putaran; jangan baca still besar satu per satu.
- Cek fakta dalam satu putaran pencarian paralel, bukan dicicil.
- Render penuh hanya setelah still disetujui; jangan baca ulang gambar yang tidak berubah.
- Output perintah dipotong (`tail`, `grep`), jangan tampilkan log panjang.

## Steps

1. **Pilih cerita** dari `references/ideas-keuangan.md` atau minta user. Syarat: terjadi di tempat yang dikenal, ada 1 angka utama yang berubah drastis, ada 3-5 kejadian yang bisa digambar di peta.
2. **Riset dan cek fakta** tiap angka, tanggal, nama lembaga (web search). Catat sumber per klaim. Angka keuangan sering beda antar sumber (kurs harian vs bulanan, nominal vs riil): tulis definisinya ("kurs penutupan", "harga nominal").
3. **Tentukan seri ticker**: simbol (`RP/US$`, `RP/M² · SCBD`, `US$/TON NIKEL`), satuan, 8-60 titik data dengan sumbernya. Ticker harus monoton maju dalam waktu, nilainya boleh naik-turun.
4. **Tulis naskah** pakai blueprint di bawah. 45-70 detik, 8-12 kalimat, 12-22 kata per kalimat.
5. **Storyboard per shot**: kamera, grade (masa lalu/hari ini), elemen peta (kota tumbuh, kolom harga, rute, label), isi ticker, bab, caption.
6. **Build** (lihat Produksi). Still dulu di awal tiap bab, cek, baru render full.
7. **QA**: checklist di bawah.
8. **Serahkan** mp4, contact sheet, caption post, daftar sumber.

## Blueprint naskah

| # | Bagian | Durasi | Isi | Layar |
|---|---|---|---|---|
| 0 | **Buka angka** | 0-5 s | "[Nilai lama] → [nilai baru]. [Akibat]. Ini yang terjadi di [tempat]." | `.pc-open` di atas `.pc-scrim`, peta berwarna |
| 1 | **Konteks hari ini** | 5-10 s | Kenapa penonton harus peduli sekarang (angka yang dekat dengan mereka) | ticker muncul di nilai sekarang |
| 2 | **Tarik grafik ke kiri** | 10-12 s | (tanpa VO atau 3-4 kata) | `.pc-sweep`, peta berubah hitam-putih, ticker mundur |
| 3-7 | **Bab 01-05** | 6-9 s per bab | Satu kalimat, satu kejadian, satu perubahan di peta/ticker | `.pc-bab`, ticker menggambar maju, price tag di tempat kejadian |
| 8 | **Hitungan Cuan** | 6-8 s | Segmen tetap: satu hitungan dari angka yang sudah dicek ("Rp10 juta di 1997 → nilainya dalam dolar setahun kemudian") | `.pc-calc` di atas peta yang diblur gelap |
| 9 | **Pelajaran + pertanyaan** | 4-6 s | "Pelajarannya: …" + satu pertanyaan ke penonton | peta kembali berwarna |

Aturan naskah:
- Bahasa santai tapi rapi, kalimat aktif, angka dieja di VO dan ditulis angka di layar.
- **Edukasi, bukan saran.** Tidak menyebut "beli/jual/pasti naik", tidak menyebut produk investasi tertentu sebagai rekomendasi, tidak menjanjikan hasil. Proyeksi selalu diberi label dan sumber.
- Tidak ada em dash di caption. Tidak memakai "Tahukah kamu" dan "Begini kisahnya".

## Gaya standar: kamera atas + grafik di peta + Hitungan Cuan

Dipilih user (opsi 1 + 2 di `projects/sample-gaya/sample-gaya.png`). Wajib untuk video peta:
- **Kamera atas**: pitch 55-75° (hampir dari atas), ketinggian 4-9 km, gerak pelan (pan/zoom), tanpa terbang rendah sinematik. Close-up boleh sesekali, tetap ≥ 2 km.
- **Grafik di peta**: seri ticker digambar sebagai garis besar di atas kota (SVG overlay atau tube di bidang tanah), grid putus-putus tipis, tiap titik kejadian diberi pin vertikal ke lokasinya di peta + label gelap. Garis menggambar sendiri mengikuti narasi. Ticker kecil di kiri atas tetap ada.
- **Hitungan Cuan** (segmen tetap di akhir, sebelum pelajaran): kartu kertas `.pc-calc` dengan judul "Hitungan Cuan", satu pertanyaan, dua baris angka (sebelum → sesudah), kotak kesimpulan gelap dengan satu angka stabilo. Hanya pakai angka yang sudah dicek dan hitungan sederhana (kali/bagi); tulis rumusnya di file sumber. Bukan saran investasi.

## Elemen peta khas keuangan

- **Kolom harga**: balok/silinder stabilo atau hijau/merah yang tumbuh dari titik di peta, tinggi = nilai (harga tanah, nilai ekspor). Label `.pc-tag` di puncaknya.
- **Kota tumbuh / berhenti**: InstancedMesh gedung yang tumbuh; proyek mangkrak = gedung setengah jadi berwarna kabut.
- **Rute uang/barang**: garis menggambar sendiri antar lokasi (pelabuhan → pabrik → ekspor).
- **Grade**: masa lalu `grayscale` + kontras, hari ini desaturasi ringan dingin. Jangan pakai warna langit per era.

## Produksi (engine di repo ini)

**Engine dasar: `projects/jakarta-tenggelam/`** (lihat README-nya). Peta, air, kota instanced, sungai/rute yang menggambar sendiri, label terproyeksi, hujan, dan `render.mjs` dipakai ulang. **UI di engine itu masih gaya lama (referensi), jadi wajib diganti** dengan komponen `brand/brand.css`: salin `brand.css` + `fonts/` ke folder engine, ganti markup `#hud/#co/#chap/#rw/#cap` di `index.html` dengan `.pc-ticker/.pc-open/.pc-bab/.pc-sweep/.pc-cap`, dan ganti palet langit per era di `main.js` dengan grade masa lalu/hari ini.

Untuk tempat baru: salin folder proyek, ganti bbox di `data/build_data.py`, jalankan `build_data.py` + `build_coast.py`, tulis ulang label, rute, `SHOTS` dan `state(t)` di `engine/main.js`.

Pelajaran teknis dari produksi Jakarta:
- **DEM dataran rendah berisik** (atap, pohon ±5-15 m). Haluskan dulu, eksagerasi dataran kecil (±5x), gunung ±2,4x. Tanpa ini kota datar kelihatan seperti pegunungan runcing.
- **Setelah dihaluskan, paksa dasar laut di bawah muka air**, kalau tidak terrain menutupi laut dekat pantai jadi bercak hitam.
- **Batas banjir/air yang diberi noise harus punya batas bawah**, kalau tidak laut terbuka ikut terbuang.
- **Sentinel-2 cloudless 2016 masih ada awan** di puncak gunung: tambal dengan `declouded()`. Versi 2018+ lisensinya non-komersial.
- **Masker laut**: DEM lama menganggap pulau reklamasi sebagai laut; koreksi pakai warna satelit, lalu flood-fill dari tepi peta.
- **Skala model**: gedung 50-100 m, landmark dibesarkan 3-5x, tembok tipis (±65 m).
- **Kamera tidak lebih dekat dari ±1,5 km** (citra 19 m/px).
- **Label dijepit ke dalam layar** dan dicek tidak saling tumpuk di tiap shot.
- Render: ±1 s/frame satu proses swiftshader; 4 proses paralel ±3,5 s/frame per proses. Playwright global di `.mjs`: `createRequire(import.meta.url)('playwright')`.
- VO: edge-tts `id-ID-ArdiNeural` (`samples/src/anatomi-story/scripts/vo_id.py`), atau rekaman suara sendiri + `transcribe.py` untuk timing. Mix akhir `loudnorm=I=-14:TP=-1.5`.

Data: elevasi AWS Terrain Tiles (Terrarium), citra Sentinel-2 cloudless 2016 © EOX (CC BY 4.0). Atribusi kecil wajib tampil di video.

## Caption post

- Baris 1: angka pembuka versi singkat ("Rp2.380 → Rp16.800 dalam setahun 📉").
- 3-5 kalimat ringkasan, lalu **"Sumber: …"** (wajib untuk konten keuangan).
- "Konten edukasi, bukan saran investasi."
- Satu pertanyaan ke komentar + ajakan share yang spesifik ("Kirim ke temen yang dulu kerja di Thamrin").
- Seri: "Cerita uang di kota mana selanjutnya?"

## Checklist sebelum serah

- [ ] Angka utama muncul di 2 detik pertama; pembuka ≤ 7 detik dibaca.
- [ ] Tidak ada elemen dari daftar "Jangan pernah dipakai".
- [ ] Ticker: simbol + satuan jelas, nilai cocok dengan narasi, format Indonesia (`Rp16.800`, `−86%`).
- [ ] Maksimal 5 bab, tiap bab ada perubahan yang kelihatan.
- [ ] Kamera atas + grafik di peta dipakai; segmen Hitungan Cuan ada dan hitungannya dicek.
- [ ] Satu stabilo per layar; hijau = naik, merah = turun, konsisten.
- [ ] Semua angka punya sumber tercatat; proyeksi diberi label.
- [ ] "Edukasi, bukan ajakan beli/jual." dan atribusi data peta tampil; tidak ada handle akun.
- [ ] Teks aman dari UI IG/TikTok (tombol kanan, caption bawah) dan bisa dipahami tanpa suara.
