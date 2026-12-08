# Jakarta Tenggelam Pelan-pelan: script + storyboard

Format: versi awal `/peta-cuan-reel` (dulu `/geo-time-machine-reel`). **Tampilan video ini masih meniru gaya @lucacadi; jangan diposting sebelum UI-nya diganti ke brand kit Peta Cuan.**
Durasi: **68,0 detik**, 1080x1920, 30 fps. VO: edge-tts `id-ID-ArdiNeural` +10% +2Hz, sudah dibuat di `audio/` (timing per kata di `audio/words.json`, per kalimat di `audio/lines.json`).

Twist terhadap referensi: counter tidak berhenti di 2026, tapi terus maju ke **2050 (skenario)**. Adegan terakhir sama dengan cold open, jadi video loop mulus.

---

## Timeline HUD (6 titik)

| Titik | Label atas | Kata kunci | Warna track |
|---|---|---|---|
| 1 | `1527` | Jayakarta | biru `#3fa7ff` |
| 2 | `1619` | Batavia | biru-teal |
| 3 | `1920an` | Kanal | teal |
| 4 | `1970an` | Sumur | oranye `#ff9a2e` |
| 5 | `2026 M` | Hari ini | merah-oranye `#ff5b2e` |
| 6 | `2050` | Skenario | merah putus-putus (zona proyeksi) |

Counter kanan atas pakai format `1527 M`, `1619 M`, `2026 M`, `2050 ?`. Tanda `?` di titik 2050 sengaja: ini proyeksi, bukan fakta.

---

## Naskah (VO + caption layar)

VO memakai angka yang dieja. Caption layar memakai angka.

| # | Waktu | VO | Caption layar |
|---|---|---|---|
| 0 | 0,00-4,41 | Tahukah kamu, sekitar empat puluh persen daratan Jakarta sekarang sudah lebih rendah dari permukaan laut? | Tahukah kamu, sekitar 40% daratan Jakarta sekarang sudah lebih rendah dari permukaan laut? |
| 1 | 4,96-10,26 | Hari ini, lebih dari sepuluh juta orang tinggal di kota yang tenggelam pelan-pelan. Begini kisahnya. | Hari ini, lebih dari 10 juta orang tinggal di kota yang tenggelam pelan-pelan. Begini kisahnya. |
| ⏪ | 10,6-12,7 | (tanpa VO, whoosh + tik counter) | (kartu rewind) |
| 2 | 12,66-18,35 | Tahun seribu lima ratus dua puluh tujuh, Sunda Kelapa menjadi Jayakarta, pelabuhan kecil di tengah rawa dan muara sungai. | Tahun 1527, Sunda Kelapa menjadi Jayakarta, pelabuhan kecil di tengah rawa dan muara sungai. |
| 3 | 18,75-26,32 | Tahun seribu enam ratus sembilan belas, VOC membangun Batavia dengan kanal ala Belanda. Dua tahun kemudian, banjir besar pertama tercatat. | Tahun 1619, VOC membangun Batavia dengan kanal ala Belanda. Dua tahun kemudian, banjir besar pertama tercatat. |
| 4 | 26,73-32,18 | Awal tahun seribu sembilan ratusan, Belanda menggali Banjir Kanal Barat dari Manggarai, membelokkan air langsung ke laut. | Awal 1900-an, Belanda menggali Banjir Kanal Barat dari Manggarai, membelokkan air langsung ke laut. |
| 5 | 32,58-39,24 | Lalu kota meledak. Jutaan orang dan gedung menyedot air tanah, dan Jakarta Utara ambles sampai empat meter dalam empat dekade. | Lalu kota meledak. Jutaan orang dan gedung menyedot air tanah, dan Jakarta Utara ambles sampai 4 meter dalam 4 dekade. |
| 6 | 39,64-44,67 | Hari ini, laut naik sekitar setengah sentimeter per tahun, tapi tanah di pesisir turun jauh lebih cepat. | Hari ini, laut naik sekitar 0,5 cm per tahun, tapi tanah di pesisir turun jauh lebih cepat. |
| 7 | 45,07-51,04 | Masjid di Muara Baru ini dulu tempat salat pekerja pelabuhan. Sekarang ditinggalkan, terendam di balik tanggul. | Masjid di Muara Baru ini dulu tempat salat pekerja pelabuhan. Sekarang ditinggalkan, terendam di balik tanggul. |
| 8 | 51,44-56,76 | Kalau tidak berubah, peneliti ITB memperkirakan sebagian besar Jakarta Utara bisa terendam pada tahun dua ribu lima puluh. | Kalau tidak berubah, peneliti ITB memperkirakan sebagian besar Jakarta Utara bisa terendam pada 2050. |
| 9 | 57,16-64,68 | Tokyo pernah ambles empat setengah meter, lalu melambat drastis setelah sedot air tanah dibatasi. Jakarta baru mulai tahun dua ribu dua puluh tiga. | Tokyo pernah ambles 4,5 meter, lalu melambat drastis setelah sedot air tanah dibatasi. Jakarta baru mulai tahun 2023. |
| 10 | 65,08-66,67 | Pertanyaannya, masih sempat? | Pertanyaannya, masih sempat? |

Catatan: waktu kalimat 2 ke atas sudah digeser +2,0 detik dari `audio/lines.json` untuk memberi ruang kartu rewind. Saat mixing, sisipkan 2,0 detik hening di VO setelah kalimat 1.

---

## Storyboard per shot

Peta: bbox lon 106,60-107,05, lat -6,05 s/d -6,80 (±50x83 km), jadi Teluk Jakarta di utara dan Gunung Salak + Gede-Pangrango di horizon selatan. Jakarta sendiri hampir datar, jadi:
- Kamera hampir selalu **dari arah laut menghadap ke selatan**, supaya laut di depan, kota di tengah, gunung di horizon (komposisi sama seperti referensi: gunung di atas, dataran di bawah).
- Eksagerasi vertikal tinggi (±6x) hanya untuk zona pesisir di adegan ambles, supaya penurunan 4 m terbaca. Gunung pakai ±2x.
- "Di bawah permukaan laut" divisualkan dengan bidang air laut di y=0 dan mesh daratan Jakarta Utara yang diturunkan pakai masker penurunan (makin dekat pantai makin dalam, puncak di Muara Baru/Pluit).

### Shot 0 · Cold open · 0,0-4,8 s

- **Era:** 2050 skenario. Langit abu-kebiruan berat, hujan halus (partikel garis).
- **Kamera:** tinggi rendah di atas Teluk Jakarta, dolly maju pelan ke arah Pluit/Muara Baru, sedikit tilt turun.
- **Terrain:** air laut sudah melewati garis tanggul, menggenangi Jakarta Utara. Kotak-kotak gedung putih setengah terendam, ujung Monas terlihat jauh di tengah kota.
- **Teks:** pil oranye `TAHUKAH KAMU? · SKENARIO 2050`. Judul 2 baris: **`AIR TANAH`** (oranye) `DISEDOT,` / `JAKARTA AMBLES`. Subjudul: `…hingga 40% daratannya kini di bawah permukaan laut.`
- **Label:** `• Pluit`, `• Muara Baru`, `• Ancol`, `• Monas`, callout `TANGGUL PANTAI` (garis bawah teal).
- **HUD:** kicker `FAKTANYA · 40% DI BAWAH LAUT`, counter `2050 ?`, handle di titik 6.
- **Audio:** rumble rendah, ombak, hujan.

### Shot 1 · Prolog: Jakarta Hari Ini · 4,8-10,6 s

- **Era:** 2026. Langit sepia hangat (sama dengan prolog referensi). Air turun kembali ke garis pantai sekarang.
- **Kamera:** orbit pelan dari Ancol ke arah Monas, ketinggian sedang.
- **Terrain:** kota padat (ribuan kotak putih instanced), landmark low-poly putih: Monas dan Bundaran HI. Garis tanggul pantai tipis abu di tepi laut.
- **Teks:** kicker `PROLOG   2026 MASEHI`, judul serif `Jakarta Hari Ini`.
- **Label:** callout `MONAS`, `• Kota Tua`, `• Pluit`, `• Manggarai`, `• Ancol`.
- **HUD:** kicker `HARI INI · DKI JAKARTA`, counter `2026 M`, handle di titik 5.

### Shot 2 · Rewind · 10,6-12,7 s

- **Kamera:** naik cepat ke ketinggian (crane up) sambil gedung-gedung menyusut masuk ke tanah dari pinggir ke pusat (kebalikan animasi tumbuh).
- **Teks tengah:** kicker `PUTAR BALIK WAKTU`, kartu serif besar `2026 M →` / `SUNDA KELAPA`, subjudul `Menelusuri lima abad Jakarta melawan air`.
- **HUD:** counter berputar mundur cepat `2026 → 1527 M` (ease-in, tik-tik), handle meluncur ke titik 1.
- **Audio:** whoosh terbalik + tik counter.

### Shot 3 · Babak I: Pelabuhan di Muara · 12,7-18,75 s

- **Era:** 1527. Langit abu kebiruan pagi, kabut tipis.
- **Kamera:** turun dari ketinggian ke muara Ciliwung, push-in pelan.
- **Terrain:** tanpa kota. Rawa hijau gelap di pesisir (overlay warna), garis pantai lebih ke selatan dari sekarang (lahan reklamasi Pluit/Ancol dihilangkan). Sungai-sungai bercahaya biru mengalir ke teluk, Ciliwung paling terang. 6-10 perahu kecil di muara.
- **Teks:** kicker `BABAK I   1527 MASEHI`, judul `Pelabuhan di Muara`.
- **Label:** callout `SUNDA KELAPA → JAYAKARTA · 1527`, `• Ciliwung`, `• Teluk Jakarta`.
- **HUD:** kicker `BABAK I · LINIMASA`, counter `1527 → 1600 M`.

### Shot 4 · Babak II: Batavia & Banjir Pertama · 18,75-26,7 s

- **Era:** 1619-1621. Langit krem pucat.
- **Kamera:** dolly lateral pelan di atas Kota Tua, sudut 45°.
- **Terrain:** kanal-kanal lurus (garis biru grid) tergambar sendiri di sekitar muara, benteng persegi kecil, blok-blok rendah oranye-cokelat (atap genteng). Pada kalimat "banjir besar pertama", air meluap dari kanal dan menyebar tipis ke sekeliling (wash biru transparan), lalu surut.
- **Teks:** kicker `BABAK II   1619 – 1621 MASEHI`, judul `Batavia & Banjir Pertama`.
- **Label:** callout `KASTEEL BATAVIA`, callout `BANJIR BESAR · 1621` (garis bawah oranye), `• Kota Tua`.
- **HUD:** counter `1619 → 1621 M`, handle di titik 2.

### Shot 5 · Babak III: Kanal Banjir Barat · 26,7-32,6 s

- **Era:** awal 1900-an. Langit kuning pucat, sedikit sepia.
- **Kamera:** terbang mengikuti jalur kanal dari Manggarai ke barat laut (follow-cam di atas garis yang sedang digambar).
- **Terrain:** kota tumbuh ke selatan (blok rendah). Garis biru baru tergambar dari Manggarai ke Muara Angke, Ciliwung di belakangnya meredup (airnya dibelokkan).
- **Teks:** kicker `BABAK III   AWAL 1900-AN`, judul `Membelokkan Sungai`.
- **Label:** callout `BANJIR KANAL BARAT` (teal), `• Manggarai`, `• Muara Angke`, `• Tanah Abang`.
- **HUD:** counter `1900 → 1930 M`, handle di titik 3.

### Shot 6 · Babak IV: Kota yang Haus · 32,6-39,6 s

- **Era:** 1970-2020-an. Langit beralih ke oranye-cokelat kusam (polusi).
- **Kamera:** mulai tinggi melihat kota tumbuh, lalu turun rendah sejajar pantai Pluit (side view) saat tanah ambles.
- **Terrain:**
  - 32,6-35,0 s: ribuan kotak putih tumbuh dari pusat ke segala arah, sebagian jadi gedung tinggi (Sudirman-Thamrin).
  - 35,0-39,6 s: ikon sumur/pipa tipis menyala menusuk ke tanah di banyak titik. Mesh Jakarta Utara turun perlahan (masker penurunan), gedung ikut turun. Garis putus-putus putih `MUKA LAUT` tetap di y=0, sehingga daratan pesisir terlihat jatuh di bawahnya.
- **Teks:** kicker `BABAK IV   1970-AN – 2020-AN`, judul `Kota yang Haus`.
- **Label:** callout `AMBLES S.D. 4 M · 40 TAHUN` (oranye), `• Pluit`, `• Muara Baru`, `• Sudirman`.
- **HUD:** counter `1970 → 2020 M`, handle di titik 4. Track mulai berubah oranye.
- **Opsional:** inset kecil irisan tanah (kotak di sudut kanan) yang menunjukkan lapisan tanah lempung memampat saat air disedot.

### Shot 7 · Babak V: Lebih Rendah dari Laut · 39,6-51,4 s

Dua kalimat, satu shot panjang.

- **Era:** 2026. Langit sepia kembali (sama dengan prolog, menandai sudah sampai hari ini).
- **Kamera:** 39,6-45,1 s: side view rendah melintasi tanggul pantai, laut di kiri lebih tinggi dari daratan di kanan. 45,1-51,4 s: push-in ke Muara Baru, berhenti melayang di atas satu bangunan kecil berkubah yang terendam di sisi laut tanggul.
- **Terrain:** dua indikator angka berdampingan muncul di sisi frame: `LAUT ▲ ±0,5 CM/THN` (biru) dan `TANAH ▼ s.d. BELASAN CM/THN` (oranye) di kalimat 6. Lalu fokus ke masjid: bangunan low-poly putih berkubah, air laut setinggi jendela.
- **Teks:** kicker `BABAK V   2026 MASEHI`, judul `Lebih Rendah dari Laut`.
- **Label:** callout `MASJID WAL ADHUNA · 1996` (putih), callout `TANGGUL PANTAI` (teal), `• Muara Baru`.
- **HUD:** counter `2026 M`, handle di titik 5.

### Shot 8 · Babak VI: Skenario 2050 · 51,4-57,2 s

- **Era:** 2050 skenario. Langit abu-kebiruan berat, hujan halus (persis cold open).
- **Kamera:** crane naik dari Muara Baru, mundur ke arah laut, sampai framing cold open.
- **Terrain:** air laut naik melewati tanggul, merembes ke selatan menggenangi Penjaringan, Pluit, Kelapa Gading. Batas air berhenti sebelum Monas.
- **Teks:** kicker `BABAK VI   SKENARIO 2050`, judul `Jika Tak Berubah`. Badge kecil di bawah judul: `PROYEKSI · BUKAN KEPASTIAN`.
- **Label:** callout `SKENARIO ITB · 90-95% JAKUT` (oranye putus-putus), `• Kelapa Gading`, `• Penjaringan`, `• Monas`.
- **HUD:** counter `2026 → 2050 ?`, track masuk zona merah putus-putus.

### Shot 9 · Penutup: Belajar dari Tokyo · 57,2-65,1 s

- **Kamera:** tetap di framing 2050, lalu pelan air surut kembali ke garis 2026 (memberi harapan) selama kalimat Tokyo.
- **Visual pendukung:** kartu kecil di tengah atas (di bawah HUD), dua baris data:
  `TOKYO · AMBLES 4,5 M → MELAMBAT SETELAH AIR TANAH DIBATASI`
  `JAKARTA · ZONA BEBAS AIR TANAH SEJAK 1 AGU 2023`
- **HUD:** counter `2050 ? → 2026 M` (mundur pelan), handle kembali ke titik 5.

### Shot 10 · Pertanyaan + loop · 65,1-68,0 s

- **Kamera:** perlahan kembali ke framing cold open, air naik lagi sedikit (setengah jalan, tidak penuh).
- **Teks:** caption besar di tengah `Pertanyaannya, masih sempat?`.
- **HUD:** counter berkedip di antara `2026 M` dan `2050 ?`.
- **Frame terakhir dibuat mirip frame pertama** supaya replay otomatis terasa seperti satu putaran.

---

## Audio

- Musik: drone sinematik rendah (minor), naik intensitas di Babak IV, turun lembut di Shot 9.
- SFX: ombak + hujan (Shot 0, 8), whoosh terbalik + tik-tik counter (Shot 2), gemericik air kanal (Shot 4), arus air (Shot 5), crack/creak tanah + rumble rendah saat ambles (Shot 6), ombak menghantam tanggul (Shot 7), satu dentuman lembut di kalimat "masih sempat?".
- Mix akhir `loudnorm=I=-14`. VO selalu di atas, musik di-duck ±8 dB saat ada suara.

---

## Caption post (Instagram/TikTok)

```
Jakarta lagi tenggelam pelan-pelan, dan penyebab utamanya ada di bawah kaki kita 🌊

Sekitar 40% daratan Jakarta sekarang lebih rendah dari permukaan laut. Bukan cuma karena laut naik (±0,5 cm/tahun), tapi karena tanahnya ambles jauh lebih cepat, terutama akibat air tanah yang disedot terus-menerus. Jakarta Utara sudah turun sampai 4 meter dalam 40 tahun.

Tokyo pernah mengalami hal yang sama, lalu penurunannya melambat drastis setelah sedot air tanah dibatasi. Jakarta baru mulai lewat Zona Bebas Air Tanah tahun 2023.

Rumah kamu di Jakarta Utara, Pusat, atau Selatan? Tag temen kamu yang tinggal di Pluit, Muara Baru, atau Kelapa Gading 👇

Sumber: Jakarta Post (2026), riset Geodesi ITB, BRIN, NASA Sea Level, Pergub DKI 93/2021, IGES (Tokyo).

#jakarta #sejarahjakarta #batavia #jakartatenggelam #landsubsidence
```

---

## Cek fakta

| Klaim di video | Status | Sumber |
|---|---|---|
| ±40% daratan Jakarta di bawah permukaan laut | ✅ | [Jakarta Post 2026](https://www.thejakartapost.com/indonesia/2026/01/13/jakarta-sinks-deeper-as-subsidence-worsens-flood-risks), [Jakarta Post 2016](https://www.thejakartapost.com/news/2016/06/06/land-subsidence-exacerbates-flood-risk-north-jakarta) |
| Lebih dari 10 juta penduduk | ✅ 10,72 juta (SUPAS 2025), 11,01 juta (Dukcapil smt I 2025) | [Kumparan](https://kumparan.com/kumparannews/milenial-dan-gen-z-kuasai-komposisi-penduduk-jakarta-pada-2025-27LV3dAVKCs), [Berita Jakarta](https://www.beritajakarta.id/en/read/61194/jakarta-population-recorded-at-1101-million) |
| 1527 Sunda Kelapa jadi Jayakarta | ✅ sejarah umum (22 Juni 1527, Fatahillah) | |
| 1619 VOC membangun Batavia | ✅ sejarah umum (J.P. Coen merebut Jayakarta) | |
| Banjir besar pertama tercatat 1621 | ✅ dikutip banyak sumber | [GNFI](https://www.goodnewsfromindonesia.id/2019/12/17/prasasti-banjir-jakarta), [Merdeka](https://www.merdeka.com/peristiwa/hikayat-banjir-jakarta-dari-zaman-jan-pieterszoon-sampai-jokowi.html) |
| Banjir Kanal Barat, Manggarai ke Muara Angke, awal 1900-an | ✅ tahun bervariasi (1912-1922), karena itu VO pakai "awal 1900-an" | [Wikipedia](https://en.wikipedia.org/wiki/Jakarta_Flood_Canal), [CNN Indonesia](https://www.cnnindonesia.com/nasional/20160202001438-20-108191/jakarta-banjir-sejak-era-batavia/) |
| Penyebab utama: sedot air tanah | ✅ ahli ITB menyebut 70-90% | [Kumparan](https://kumparan.com/kumparannews/menanti-jakarta-tenggelam-1540778495356462472), [Merdeka](https://www.merdeka.com/jakarta/5-penyebab-jakarta-bisa-tenggelam.html) |
| Jakarta Utara ambles s.d. 4 m dalam 4 dekade | ✅ | [Jakarta Post 2026](https://www.thejakartapost.com/indonesia/2026/01/13/jakarta-sinks-deeper-as-subsidence-worsens-flood-risks) |
| Laut naik ±0,5 cm/tahun | ✅ NASA: 4,5 mm/thn (tren 2023), 5,9 mm (2024) | [NASA](https://sealevel.nasa.gov/news/282) |
| Tanah pesisir turun jauh lebih cepat | ✅ titik terparah ±10-25 cm/thn; rata-rata kota ±3,5 cm/thn (BRIN). Label pakai "s.d. belasan cm/thn" | [Jakarta Post 2019](https://www.thejakartapost.com/news/2019/12/04/jakarta-sinks-at-slower-pace-but-more-areas-affected), [Inquirer](https://newsinfo.inquirer.net/1060256/jakarta-sinking-fast-experts/) |
| Masjid Wal Adhuna, Muara Baru, dibangun 1996, terendam di balik tanggul | ✅ | [Kumparan](https://kumparan.com/kumparannews/melihat-masjid-wal-adhuna-di-muara-baru-saksi-bisu-tenggelamnya-pesisir-jakarta-2514ZGDt1Nk) |
| Skenario ITB: 90-95% Jakarta Utara terendam 2050 | 🟡 proyeksi model, angkanya dilaporkan 90% dan 95%. VO pakai "sebagian besar", layar diberi label PROYEKSI | [Kontan](https://nasional.kontan.co.id/news/pakar-persoalan-jakarta-akan-tenggelam-bukan-sekadar-lelucon), [Jakarta Post 2018](https://www.thejakartapost.com/news/2018/12/05/jakarta-sinking-fast-experts-subsidence) |
| Tokyo ambles 4,5 m lalu melambat setelah air tanah dibatasi | ✅ titik Minamisuna, Koto, 4,50 m sejak 1918. Melambat, bukan berhenti total | [IGES](https://iges.or.jp/en/pub/land-subsidence-and-groundwater-management), [Kementerian Lingkungan Jepang](https://www.env.go.jp/en/water/wq/wemj/ground.html) |
| Jakarta mulai membatasi air tanah 2023 | ✅ Pergub 93/2021, berlaku 1 Agustus 2023 untuk gedung ≥5.000 m² atau ≥8 lantai di zona tertentu | [CNN Indonesia](https://www.cnnindonesia.com/nasional/20220106144559-20-743431/aturan-lengkap-larangan-air-tanah-di-jakarta-mulai-agustus-2023) |

Yang sengaja tidak dipakai: angka korban/luas banjir 2007 (sumber tidak konsisten), panjang tanggul NCICD (angka antar-dinas berbeda), pemindahan ibu kota (memancing debat politik, keluar dari inti cerita).

## Koordinat label (untuk engine)

| Label | Lat | Lon |
|---|---|---|
| Sunda Kelapa | -6.1235 | 106.8105 |
| Kota Tua (Fatahillah) | -6.1352 | 106.8133 |
| Muara Baru | -6.1050 | 106.8030 |
| Pluit | -6.1170 | 106.7900 |
| Muara Angke | -6.1060 | 106.7730 |
| Ancol | -6.1230 | 106.8400 |
| Kelapa Gading | -6.1600 | 106.9050 |
| Monas | -6.1754 | 106.8272 |
| Bundaran HI | -6.1951 | 106.8231 |
| Tanah Abang | -6.1860 | 106.8110 |
| Manggarai | -6.2097 | 106.8500 |
| Sudirman | -6.2150 | 106.8180 |

Koordinat dibulatkan dan cukup untuk penempatan label. Posisi persis Masjid Wal Adhuna perlu dicek di peta sebelum render (di area pelabuhan Muara Baru, sisi laut tanggul).
