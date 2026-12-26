#!/bin/bash
# satu perintah dari naskah sampai video: bash mesin/buat.sh ep11 [cek|draft|final]
#   cek   = naskah, suara, waktu, musik, lalu gerak diperiksa dari versi kecil
#   draft = cek + video 30 fps       final = cek + video 1080p 60 fps
# Berhenti di "cek" kalau ada gerakan loncat. Lanjut paksa: PAKSA=1
set -e; cd "$(dirname "$0")/.."; ep=$1; m=${2:-draft}; PY=${PY:-python3}; B=build/$ep
python3 mesin/baru.py $ep
$PY - $ep <<'P' || $PY mesin/vo.py auto $ep 2>&1 | grep -vE "it/s|%\|" | tail -4
import json,sys,pathlib
e=pathlib.Path(sys.argv[1]); J=json.load(open(e/"script.json")); sys.exit(any(not l.get("pakai") and not list((e/"audio/lines").glob(l["id"]+".t*.wav")) for l in J["lines"]))
P
$PY mesin/timeline.py $ep | tail -1 | cut -c1-60;
$PY - $ep <<'P' || [ "$PAKSA" = 1 ] || exit 1
import json,sys
m=json.load(open(sys.argv[1]+"/script.json")).get("minimal",0); d=json.load(open("build/"+sys.argv[1]+"/tl.json"))["dur"]
if d<m: print(f"Durasi {d:.1f} detik, di bawah minimal {m}. Tambah mata rantai cerita, bukan jeda."); sys.exit(1)
P
$PY mesin/mix.py $ep | tail -1
# "langsung": true di script.json = gerak diperiksa dari draftnya sendiri (buat seri yang render-nya berat); adegan yang dibenerin doang yang diulang
LGS=$($PY -c "import json;print(int(json.load(open('$ep/script.json')).get('langsung',False)))"); V=
if [ $LGS = 1 ] && [ $m = draft ]; then node mesin/render.mjs $ep draft; V=$B/draft.mp4; else node mesin/render.mjs $ep cek; fi
if ! $PY mesin/lompat.py $ep $V; then [ "$PAKSA" = 1 ] || { echo "Benerin dulu, atau tulis adegannya di \"sengaja\" (script.json)."; exit 1; }; fi
[ $m = cek ] && exit 0
[ -n "$V" ] || node mesin/render.mjs $ep $m; bash mesin/cek.sh $B/$m.mp4 $B/lembar.jpg
