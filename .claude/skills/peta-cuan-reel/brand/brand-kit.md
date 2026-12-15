# Brand kit: Peta Cuan

"Cerita uang di atas peta." Reel keuangan/ekonomi yang terjadi di tempat nyata: kurs, harga tanah, tambang, pelabuhan, krisis, proyek besar. Contoh tampilan: `brand-kit.png` (opener, tengah cerita, transisi, lembar brand). Komponen siap pakai: `brand.css` + `fonts/`. Angka kurs di contoh: Rp2.380 (Juni 1997, Tirto), ±Rp17.000 (pertengahan Jan 1998, CNN Indonesia), ±Rp16.650-16.800 (Juni 1998, detik/Bisnis.com); cek ulang ke data BI sebelum dipakai di video. Halaman contoh: `preview/preview.html?f=f1..f4`.

Tanpa handle/watermark akun di video.

## Prinsip (yang membedakan dari referensi @lucacadi)

| Elemen | Peta Cuan | Jangan dipakai (milik referensi) |
|---|---|---|
| Pembuka | Angka dulu: nilai lama dicoret → nilai baru besar → satu kalimat dengan stabilo | "Tahukah kamu…? Hari ini… Begini kisahnya." + pil oranye + judul kata pertama oranye |
| Penanda progres | Ticker harga kiri atas, garis harga yang menggambar sendiri | Panel linimasa lebar dengan 6 titik era + angka tahun kuning |
| Bab | Chip stabilo `BAB 02/05` + judul sans | `BABAK II` oranye + judul serif |
| Mundur waktu | "Tarik grafik ke kiri": garis harga menyapu layar, peta jadi hitam-putih | Kartu "2026 M → LAUTAN PURBA" + "putar balik waktu" |
| Warna era | Masa lalu hitam-putih arsip, hari ini berwarna dingin | Langit sepia/oranye/ungu per era |
| Caption | Kartu kertas terang, rata kiri, garis stabilo di kiri | Kotak gelap transparan rata tengah |
| Label peta | Pil kertas dengan cincin + price tag gelap berisi nilai | Pil hitam titik putih + callout uppercase bergaris bawah |
| Penutup | "Pelajarannya:" satu kalimat + pertanyaan ke penonton | Loop ke hook |

## Warna

| Token | Hex | Pakai untuk |
|---|---|---|
| `--ink` | `#0B0F14` | panel, teks di atas kertas |
| `--ink-2` | `#161D26` | panel kedua, grid grafik |
| `--paper` | `#F5F2EA` | kartu caption, teks di atas ink |
| `--stabilo` | `#C8FF3D` | aksen brand: stabilo kata kunci, titik nilai sekarang, chip bab. **Satu per layar.** |
| `--naik` | `#1FD39A` | naik / untung |
| `--turun` | `#FF4D5E` | turun / rugi / risiko |
| `--biru` | `#4C8DFF` | air, seri data netral |
| `--kabut` | `#8B95A3` | teks sekunder, sumbu, nilai lama |

Grade peta: hari ini `saturate(.72) contrast(1.06) brightness(.92)` (`.grade-now`), masa lalu `grayscale(1) contrast(1.12)` (`.grade-past`). Di engine three.js, terapkan grade yang sama di shader (desaturasi + kontras) atau sebagai CSS filter pada canvas.

## Huruf (semua OFL, ada di `fonts/`)

| Peran | Font | Aturan |
|---|---|---|
| Judul, bab, transisi | Space Grotesk 700 / 500 | sentence case (bukan kapital semua), tracking −1 s.d. −2,5 px |
| Semua angka, ticker, chip, sumber | IBM Plex Mono 600 / 500 | tabular, titik ribuan dan koma desimal gaya Indonesia (`Rp16.800`, `−86%`) |
| Caption, label tempat | Inter 700 / 600 | caption 40 px, label 24 px |

## Komponen (class di `brand.css`)

- **`.pc-ticker`** kiri atas (x 40, y 116, lebar 640): simbol + rentang (`RP/US$ · KURS`, `1997 → 1998`), nilai besar mono 62 px, badge delta (`.pc-delta.naik/.turun`), sparkline SVG 592x58. Garis menggambar sendiri sepanjang video; titik stabilo = posisi sekarang. Ini pengganti progress bar.
- **`.pc-open`** pembuka: tag rentang waktu, nilai lama dicoret merah, nilai baru 150 px, judul dengan `.pc-mark`. Selalu di atas `.pc-scrim`.
- **`.pc-bab`** chip `BAB 02/05` + judul 52 px. Maksimal 5 bab.
- **`.pc-place`** pil kertas nama tempat. **`.pc-tag`** price tag gelap: nama + nilai mono berwarna (stabilo netral, hijau naik, merah turun) + tangkai ke titik di peta.
- **`.pc-cap`** kartu caption kertas, y ±1210, rata kiri, kata kunci boleh hijau tua `<b>`.
- **`.pc-sweep`** transisi: garis harga stabilo menyapu layar + label "Kita mundur ke …".
- **`.pc-calc`** segmen tetap "Hitungan Cuan" di akhir video (lihat SKILL.md). Contoh: `projects/sample-gaya/sample-gaya.png` (opsi 2).
- **Grafik di peta**: garis seri besar di atas kota + `.pc-grid` + pin `.pc-pin` ke lokasi kejadian, dengan kamera dari atas (opsi 1).
- **`.pc-disc`** "Edukasi, bukan ajakan beli/jual." selalu ada di bawah (di atas zona UI aplikasi). Tanpa handle akun.

## Gaya pembuka (rumus)

**[Nilai lama] → [Nilai baru]. [Satu kalimat akibat, dengan stabilo]. [Janji: "Ini yang terjadi di (tempat)."]**

Contoh:
- "Juni 1997 satu dolar Rp2.380. Setahun kemudian Rp16.800. Ini yang terjadi di Jakarta."
- "Tanah di sini dulu dihargai per hektare. Sekarang per meter, dan termahal di Indonesia."
- "Satu pulau kecil di Maluku melahirkan saham pertama di dunia."

Aturan: angka di 2 detik pertama, maksimal 7 detik dibaca, satu angka utama, tidak memakai "Tahukah kamu" atau "Begini kisahnya".

## Gaya penutup

"Pelajarannya: [satu kalimat yang bisa dipakai penonton]." lalu satu pertanyaan ke komentar ("Kamu sendiri ingat harga apa yang paling berubah?"). Tanpa ajakan beli/jual aset tertentu.

## Suara

- Ticker berputar: tik halus mono. Angka besar muncul: satu "ding" pendek bernada rendah (bukan bunyi koin/kasir yang norak).
- Musik: pulse elektronik minimal 90-100 bpm, bukan drone sinematik gelap.
- Transisi sweep: whoosh pendek naik.
