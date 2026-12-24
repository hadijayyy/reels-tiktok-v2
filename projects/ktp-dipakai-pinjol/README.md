# Ada yang ngutang pakai KTP lo (Peta Cuan, 9:16, ±70 detik)

Workflow diadaptasi dari artikel @hanifproduktif, "How to make 2-minute AI videos for $1": script, VO sekali dengan waktu per kata, tabel adegan, pilih jenis visual, animasi dikunci ke kata, lint, render, cek contact sheet. Metodenya yang dipakai. Desain, karakter, dan naskah orisinal.

## Urutan jalan
```bash
npm i                                  # hyperframes, gsap, three
$VO vo.py --take 1 [id ...]            # VoxCPM2, venv: torch==2.9.1 voxcpm==2.0.3 faster-whisper scipy
$VO align.py && $VO audio.py vol       # vo.wav, meta.json (waktu per kata), vol.json (mulut presenter)
node build.mjs                         # index.html + events.json + hook.json + LINT (exit 1 kalau gagal)
node three/render.mjs ayam             # sprite presenter (sekali saja, bisa dipakai ulang)
for k in 0 1 2 3; do node three/render.mjs hook $k 4 & done; wait   # lalu ffmpeg jadi assets/hook1.mp4 dan hook2.mp4
$VO audio.py                           # SFX + musik + mix -14 LUFS
npx hyperframes render -o out/video.mp4 -f 30 --crf 17
```
`hook1.mp4` = frame 0 sampai `n1` di `hook.json`, sisanya `hook2.mp4` (30 fps, libx264 crf 14).

Ganti satu kalimat: ubah `script.json`, hapus `audio/lines/<id>.*`, rekam ulang id itu, lalu `align.py` dan seterusnya. Semua visual ikut bergeser. Kalau kata pemicu hilang, `build.mjs` berhenti dengan pesan cue.

## Lint
Visual diam > 1,6 dtk, adegan > 7 dtk, framing kembar berurutan, awal adegan kosong, presenter di 2 dtk pertama, angka di layar yang nggak diucapin, jeda suara > 0,75 dtk, durasi > 179 dtk.

## Presenter
Celengan ayam tanah liat, `three/toy.js` fungsi `ayam()`. Pose: idle, point, phone, shock, think, give. Sprite di `assets/ayam/<pose>_<0..3|b>.png` (buka mulut 0 sampai 3, b = kedip).

## Fakta dan sumber (dicek 24 Des 2026)
| Klaim | Sumber |
|---|---|
| iDebKu gratis, unggah KTP dan foto diri, hasil lewat email paling lambat satu hari kerja | [CNN Indonesia 16/12/2026](https://www.cnnindonesia.com/edukasi/20261216172726-561-1439645/cara-cek-nik-ktp-dipakai-utang-pinjol-atau-tidak-begini-langkahnya), [CNBC Indonesia](https://www.cnbcindonesia.com/market/20260502110714-17-731668/cek-ktp-dipakai-pinjol-atau-tidak-begini-langkahnya) |
| Sejak 1 Juli 2026 SLIK cuma menampilkan fasilitas di atas Rp1 juta | [Bisnis.com](https://finansial.bisnis.com/read/20261006/90/2009983/utang-rp1-juta-tidak-masuk-slik-begini-dampaknya-bagi-kpr) (dibaca dari ringkasan pencarian) |
| Pinjol berizin wajib lapor SLIK sejak 31 Juli 2025 | [Bisnis.com](https://finansial.bisnis.com/read/20250619/563/1886407/data-pinjol-masuk-slik-mulai-31-juli-2025-ojk-wajibkan-p2p-laporkan-debitur) |
| Sanggah ke penyelenggara, minta bukti pengajuan | CNN Indonesia (di atas) |
| Lapor OJK 157 dan polisi | [detik](https://www.detik.com/jogja/bisnis/d-7731428/apa-yang-harus-dilakukan-jika-ktp-disalahgunakan-untuk-pinjaman-online) |
| Tulis tanggal dan tujuan di foto KTP | [Kompas](https://www.kompas.com/tren/read/2021/09/15/094247065/cegah-penyalahgunaan-data-ini-cara-beri-watermark-di-ktp-elektronik) |

Layar iDebKu di video itu ilustrasi (situsnya nggak bisa dibuka dari container). KTP di video fiktif.

## Caption post
Cek nama lo sebelum tagihannya yang nyari lo.

1. Cek: idebku.ojk.go.id, gratis
2. Baca: cari pinjaman yang nggak pernah lo ajuin
3. Sanggah: minta bukti pengajuan ke pinjolnya
4. Lapor: OJK 157, lalu polisi

Catatan: laporan ini cuma nampilin utang di atas Rp1 juta dari lembaga yang lapor ke OJK. Bersih belum tentu aman.

Kirim ke orang yang pernah ngirim foto KTP lewat chat.

Edukasi, bukan nasihat hukum atau keuangan. Suara dibuat dengan AI.
#pinjol #KTP #OJK #literasikeuangan
