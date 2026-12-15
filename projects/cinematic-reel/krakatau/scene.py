"""Krakatau 1883: contoh 9:16 skill cinematic-reel (look wall, peta Samudra Hindia, tanpa foto).
Hero ditaruh di ±40% tinggi frame: kamera digeser ke bawah (+FH*0.1) supaya subtitle (60-88%) tidak menutupi."""
from engine import BigText, Card, Counter, Film, GeoMap, MapPin, PenMark, RegionFill, Route, HILITE, RUST, MUSTARD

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

    # 1  tanggal di blok kuning
    film.add(BigText("27 AGUSTUS 1883", kx, ky - 2600, 560, L(1) - 0.1, t_out=L(3), type_on=0.6,
                     bar=HILITE, bar_h=0.92, rgb=(30, 26, 22), shadow=False))
    # 2  pin Krakatau + Indonesia menyala
    film.add(RegionFill(m, ["Indonesia"], RUST, W(2, "Krakatau") - 0.1, to_rgb=MUSTARD, t_change=L(4)))
    film.add(MapPin(kx, ky, "KRAKATAU", W(2, "Krakatau"), label_size=210, size=2.4))
    film.add(PenMark("ellipse", kx, ky, 1500, 1100, t_in=W(2, "meledak"), dur=0.5, width=40))
    # 3  rute ke Rodrigues + angka jarak
    film.add(Route((kx, ky), (rx, ry), t_in=W(3, "kedengeran") - 0.1, dur=1.4, bend=0.12, width=160))
    film.add(MapPin(rx, ry, "RODRIGUES", W(3, "Rodrigues") - 0.1, label_side="right", label_size=300, size=6))
    film.add(Counter(mx, my, 3300, 4800, W(3, "empat") - 0.15, dur=1.1, suffix=" KM", caption="TERDENGAR SEJAUH"))
    # 4  tsunami di pesisir
    film.add(Card(bx + 300, by + 2400, 3500, 2000, L(4) + 0.05, title="TSUNAMI", lines=["Puluhan meter", "Pesisir Banten & Lampung"],
                  accent=(168, 28, 24), title_size=440, body_size=290))
    # 5  korban
    film.add(Counter(bx + 300, by + 5000, 1250, 36000, W(5, "tiga") - 0.15, dur=1.2, suffix="+", caption="ORANG MENINGGAL"))
    # 6  gelombang tekanan
    film.add(Counter(kx - 5200, ky + 3300, 1500, 7, W(6, "tujuh") - 0.1, dur=0.6, suffix="×", caption="TEREKAM BAROMETER"))
    film.add(PenMark("ellipse", kx - 5200, ky + 3000, 3800, 2600, t_in=W(6, "keliling"), dur=0.9, width=45, rgb=(246, 206, 46)))

    # 7  judul di atas peta untuk tarik mundur
    film.add(BigText("KRAKATAU 1883", (kx + rx) / 2, -9200, 3400, L(7) + 0.3, type_on=0.8, rgb=(246, 243, 236)))

    # kamera
    z1 = 0.55
    film.shot(0.0, kx, lift(ky - 2600, z1 * 0.9), z1 * 0.9)
    film.shot(E(1) - 0.1, kx, lift(ky - 2600, z1), z1)
    film.shot(L(2) + 0.4, kx, lift(ky - 900, 0.5), 0.5, rot=-0.6)
    film.shot(E(2), kx, lift(ky - 900, 0.46), 0.46, rot=-0.3)
    zw = 0.115
    film.shot(W(3, "kedengeran") + 0.2, (kx + mx) / 2, lift(my - 1500, 0.2), 0.2, rot=0.4)
    film.shot(W(3, "Rodrigues") + 0.4, mx, lift(my - 2600, zw), zw, rot=0.2, radius=26000, strength=0.25)
    film.shot(E(3), mx, lift(my - 2400, zw * 1.05), zw * 1.05, radius=26000, strength=0.25)
    film.shot(L(4) + 0.5, bx + 300, lift(by + 2300, 0.5), 0.5, rot=-0.5)
    film.shot(E(4), bx + 300, lift(by + 2400, 0.47), 0.47)
    film.shot(L(5) + 0.4, bx + 300, lift(by + 4900, 0.5), 0.5, rot=0.4)
    film.shot(E(5) + 0.3, bx + 300, lift(by + 4900, 0.46), 0.46)
    film.shot(L(6) + 0.5, kx - 5200, lift(ky + 3200, 0.36), 0.36, rot=-0.4)
    film.shot(E(6), kx - 5200, lift(ky + 3200, 0.33), 0.33)
    film.shot(L(7) + 0.8, (kx + rx) / 2, lift(my - 2600, 0.115), 0.115, radius=30000, strength=0.12)
    film.shot(film.duration, (kx + rx) / 2, lift(my - 2600, 0.106), 0.106, radius=30000, strength=0.1)
    return film
