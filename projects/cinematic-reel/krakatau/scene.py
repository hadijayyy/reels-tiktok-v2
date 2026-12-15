"""Krakatau 1883: contoh 9:16 skill cinematic-reel (look wall, peta Samudra Hindia, gambar arsip + ilustrasi kode).
Hero ditaruh di ±40% tinggi frame: kamera digeser ke bawah (+FH*0.1) supaya subtitle (60-88%) tidak menutupi."""
from engine import BigText, Counter, Film, GeoMap, MapPin, Print, RegionFill, Route, HILITE, RUST, MUSTARD
from illus import Barograph, TsunamiWave

K = 40000
PORTRAIT_H = 6827          # world px of frame height at zoom 1 in a 1080x1920 render


def lift(y, zoom, k=0.1):
    """Camera y that puts world y at (50 - k*100)% of the frame height."""
    return y + PORTRAIT_H / zoom * k


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="wall")
    m = film.add(GeoMap(doc.map("laut"), K))
    kx, ky = m.place("Krakatau")
    rx, ry = m.place("Rodrigues")
    bx, by = m.place("Banten")
    mx, my = (kx + rx) / 2, (ky + ry) / 2 + 900
    cx = (kx + rx) / 2

    # 1  tanggal, lalu 2  litografi letusan (Royal Society 1888) di samping pin Krakatau
    film.add(BigText("27 AGUSTUS 1883", kx - 1700, ky - 4300, 560, L(1) - 0.1, type_on=0.6,
                     bar=HILITE, bar_h=0.92, rgb=(30, 26, 22), shadow=False))
    film.add(Print("A01", kx - 1900, ky - 1000, 2700, rot=-2.2, t_in=L(1) + 0.9,
                   label="LITOGRAFI · ROYAL SOCIETY, 1888", label_t=W(2, "meledak") - 0.2))
    film.add(RegionFill(m, ["Indonesia"], RUST, W(2, "Krakatau") - 0.1, to_rgb=MUSTARD, t_change=L(4)))
    film.add(MapPin(kx + 250, ky, "KRAKATAU", W(2, "Krakatau"), label_size=210, size=2.4))
    # 3  rute ke Rodrigues + angka jarak
    film.add(Route((kx, ky), (rx, ry), t_in=W(3, "kedengeran") - 0.1, dur=1.4, bend=0.12, width=160))
    film.add(MapPin(rx, ry, "RODRIGUES", W(3, "Rodrigues") - 0.1, label_side="right", label_size=300, size=6))
    film.add(Counter(mx, my, 3300, 4800, W(3, "empat") - 0.15, dur=1.1, suffix=" KM", caption="TERDENGAR SEJAUH"))
    # 4  tsunami (ilustrasi gravir) + blok koral asli di Anyer
    wy = by + 2700
    film.add(TsunamiWave(bx + 400, wy, 5200, 3300, L(4) - 0.1, rise=2.4))
    film.add(Print("A03", bx - 1000, by + 5900, 2500, rot=2.5, t_in=W(4, "menyapu") - 0.1,
                   label="KORAL TERLEMPAR KE DARAT, ANYER 1883", label_t=W(4, "Banten")))
    # 5  korban
    film.add(Counter(bx + 2400, by + 5600, 1250, 36000, W(5, "tiga") - 0.15, dur=1.2, suffix="+", caption="ORANG MENINGGAL"))
    # 6  kertas barograf: jarum menggambar 7 lonjakan tekanan
    gx, gy = kx - 5600, ky + 3800
    film.add(Barograph(gx, gy, 7000, 3500, L(6) - 0.2, t_draw=W(6, "Gelombang") + 0.1, dur=W(6, "tujuh") - W(6, "Gelombang") + 0.1,
                       spikes=7, sub="GELOMBANG TEKANAN, AGUSTUS 1883"))
    # 7  tarik mundur: judul + langit senja merah 1883 di atas peta
    film.add(BigText("KRAKATAU 1883", cx - 4800, -19300, 3600, L(7) + 0.3, type_on=0.8, rgb=(246, 243, 236)))
    film.add(Print("A04", cx + 11000, -17800, 5600, rot=2.0, t_in=L(7) + 0.5, label="LANGIT SENJA, W. ASCROFT 1883", label_t=L(7) + 1.0))

    # kamera
    z1 = 0.5
    film.shot(0.0, kx - 1500, lift(ky - 4100, z1 * 0.9), z1 * 0.9)
    film.shot(E(1) - 0.2, kx - 1400, lift(ky - 3300, 0.44), 0.44)
    film.shot(L(2) + 0.4, kx - 1100, lift(ky - 1500, 0.43), 0.43, rot=-0.6)
    film.shot(E(2) + 0.1, kx - 1000, lift(ky - 1400, 0.41), 0.41, rot=-0.3)
    zw = 0.115
    film.shot(W(3, "kedengeran") + 0.2, (kx + mx) / 2, lift(my - 1500, 0.2), 0.2, rot=0.4)
    film.shot(W(3, "Rodrigues") + 0.4, mx, lift(my - 2600, zw), zw, rot=0.2, radius=26000, strength=0.25)
    film.shot(E(3), mx, lift(my - 2400, zw * 1.05), zw * 1.05, radius=26000, strength=0.25)
    film.shot(L(4) + 0.4, bx + 400, lift(wy - 300, 0.42), 0.42, rot=-0.5)
    film.shot(W(4, "menyapu") + 0.3, bx + 400, lift(wy + 900, 0.36), 0.36)
    film.shot(L(5) + 0.4, bx + 450, lift(by + 5500, 0.42), 0.42, rot=0.4)
    film.shot(E(5) + 0.3, bx + 450, lift(by + 5500, 0.39), 0.39)
    film.shot(L(6) + 0.5, gx, lift(gy - 200, 0.44), 0.44, rot=-0.4)
    film.shot(E(6), gx, lift(gy - 200, 0.41), 0.41)
    film.shot(L(7) + 0.8, cx + 1500, lift(-6000, 0.115), 0.115, radius=30000, strength=0.12)
    film.shot(film.duration, cx + 1500, lift(-6000, 0.106), 0.106, radius=30000, strength=0.1)
    return film
