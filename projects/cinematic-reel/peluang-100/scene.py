"""Peluang 100%: renungan dari kutipan dr. Gia Pratama. Look charcoal, semua visual ilustrasi kode (illus.py).
Papan grid 3 kolom x 4 baris supaya tarik mundur terakhir rapi di 9:16."""
from engine import BigText, Counter, Film
from illus import Candle, CityNight, Hourglass, Panel, PrayerMat, Tangle, TearCalendar

PORTRAIT_H = 6827
CREAM = (246, 238, 222)


def lift(y, zoom, k=0.1):
    return y + PORTRAIT_H / zoom * k


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    D = doc.duration
    film = Film(D, fps=30, look="charcoal")
    film.look["grain"] = film.look.get("grain", 0.05) * 0.8

    HX, HY, HH = 0, 0, 3600                     # hourglass
    CX, CY = -5300, 300                         # candle
    KX, KY = 5300, 700                          # calendar
    TX, TY = -5000, 8600                        # tangle
    WX, WY = 5000, 8600                         # window
    PY = 16600                                  # three panels
    NX, NY = -3700, 25200                       # city
    SX, SY = 4200, 25000                        # prayer mat

    # 1-2  jam pasir, 100% terukir, nama
    film.add(Hourglass(HX, HY, HH, L(1) - 0.3, t_sand0=L(1) + 0.5, t_sand1=E(11) + 0.6, label="100%", label_t=W(2, "seratus") - 0.05))
    film.add(BigText("— dr. Gia Pratama", HX, HY + 2450, 300, W(2, "Gia") - 0.1, t_out=L(3) + 1.0, font="label", rgb=CREAM, grunge=False, shadow=False, type_on=0.6))
    # 3  lilin
    film.add(Candle(CX, CY, 2900, L(3) - 0.3))
    film.add(BigText("BERHARGA", CX, CY + 2300, 420, W(3, "berharga") - 0.1, rgb=(255, 206, 120), grunge=False, shadow=False))
    # 4-5  kalender + jumlah hari
    film.add(TearCalendar(KX, KY, 2500, L(4) - 0.2, t_tear=W(5, "lembar") - 0.15))
    film.add(Counter(KX, KY - 2500, 760, 25550, W(4, "dua") - 0.1, dur=1.4, suffix=" HARI", caption="70 TAHUN", rgb=CREAM))
    # 6  benang kusut + SEKALI
    film.add(Tangle(TX, TY, 1350, L(6) - 0.1, dur=E(6) - L(6)))
    film.add(BigText("SEKALI", TX, TY - 2000, 720, W(6, "sekali") - 0.05, rgb=CREAM, grunge=False, shadow=False))
    # 8  jalani, syukuri, nikmati
    for i, (kind, word, lab) in enumerate((("path", "Jalani", "JALANI"), ("terraces", "syukuri", "SYUKURI"), ("tea", "nikmati", "NIKMATI"))):
        film.add(Panel(kind, -5300 + 5300 * i, PY, 3400, 4300, W(8, word) - 0.35, label=lab, label_t=W(8, word) - 0.05, rot=(-1.5, 1.0, -0.8)[i], seed=3 + i))
    # 9  jendela pagi
    film.add(Panel("window", WX, WY, 3600, 4300, L(9) - 0.2, label="BANGUN PAGI", label_t=W(9, "pagi"), rot=1.2))
    # 10  kota malam   11  sajadah + tasbih
    film.add(CityNight(NX, NY, 6000, 4200, L(10) - 0.3, t_on=E(10) - L(10) + 0.3))
    film.add(PrayerMat(SX, SY, 3000, L(11) - 0.2))
    film.add(BigText("TAAT", SX, SY - 3100, 700, W(11, "taat") - 0.05, rgb=(255, 214, 140), grunge=False, shadow=False))

    # kamera: pelan, dekat ke tiap hero, kembali ke jam pasir di baris 7, mundur di akhir
    film.shot(0.0, HX, lift(HY - 300, 0.8), 0.8)
    film.shot(E(1), HX, lift(HY - 200, 0.86), 0.86)
    film.shot(W(2, "seratus") + 0.3, HX, lift(HY + 300, 0.9), 0.9, rot=-0.4)
    film.shot(E(2) + 0.1, HX, lift(HY + 400, 0.85), 0.85)
    film.shot(L(3) + 0.5, CX, lift(CY + 300, 1.0), 1.0, rot=0.5)
    film.shot(E(3), CX, lift(CY + 500, 0.94), 0.94)
    film.shot(L(4) + 0.4, KX, lift(KY - 1100, 0.86), 0.86, rot=-0.4)
    film.shot(E(4), KX, lift(KY - 800, 0.82), 0.82)
    film.shot(W(5, "lembar") + 0.3, KX, lift(KY + 300, 0.95), 0.95, rot=0.4)
    film.shot(E(5), KX, lift(KY + 400, 0.9), 0.9)
    film.shot(L(6) + 0.4, TX, lift(TY - 700, 0.92), 0.92, rot=-0.5)
    film.shot(E(6), TX, lift(TY - 600, 0.87), 0.87)
    film.shot(L(7) + 0.6, HX, lift(HY + 400, 1.25), 1.25, rot=0.3)          # pasir terus jatuh, dekat
    film.shot(E(7), HX, lift(HY + 500, 1.15), 1.15)
    film.shot(W(8, "Jalani") + 0.2, -5300, lift(PY + 200, 0.92), 0.92, rot=-0.4)
    film.shot(W(8, "syukuri") + 0.2, 0, lift(PY + 200, 0.92), 0.92)
    film.shot(W(8, "nikmati") + 0.2, 5300, lift(PY + 200, 0.92), 0.92, rot=0.4)
    film.shot(E(8) + 0.6, 0, lift(PY + 200, 0.33), 0.33)
    film.shot(L(9) + 0.6, WX, lift(WY + 200, 0.92), 0.92, rot=0.4)
    film.shot(E(9) + 0.3, WX, lift(WY + 300, 0.87), 0.87)
    film.shot(L(10) + 0.5, NX, lift(NY, 0.58), 0.58, rot=-0.3)
    film.shot(E(10), NX + 300, lift(NY, 0.55), 0.55)
    film.shot(L(11) + 0.6, SX, lift(SY - 700, 0.8), 0.8, rot=0.4)
    film.shot(E(11) + 0.4, SX, lift(SY - 600, 0.75), 0.75)
    film.shot(L(12) + 1.0, 0, lift(11800, 0.175), 0.175, radius=30000, strength=0.15)
    film.shot(D, 0, lift(11800, 0.165), 0.165, radius=30000, strength=0.1)
    return film
