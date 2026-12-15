# Sea mask + inland distance from the coast (km) -> coast.png (R = km*20, 0 = sea), used by the water shader.
import os, json, numpy as np
from PIL import Image
from scipy import ndimage
HERE = os.path.dirname(os.path.abspath(__file__))
m = json.load(open(os.path.join(HERE, 'meta.json')))
h = np.fromfile(os.path.join(HERE, 'height.f32'), np.float32).reshape(m['nh'], m['nw'])
S = 4                                                  # upsample for a smoother shoreline
hu = ndimage.zoom(h, S, order=1)
sat = np.asarray(Image.open(os.path.join(HERE, 'sat.jpg')).resize(hu.shape[::-1], Image.BILINEAR)).astype(np.float32)
water_col = (sat[..., 2] + 4 > sat[..., 0]) & (sat.max(2) < 120)      # dark, bluish
bright = sat.mean(2) > 105                                            # reclaimed islands are sea in the old DEM
cand = ((hu < -0.8) | ((hu < 0.5) & water_col)) & ~bright
cand = ndimage.binary_opening(cand, iterations=2)
lab, n = ndimage.label(cand)
sea = np.isin(lab, list(set(np.unique(lab[0])) - {0}))
sea = ndimage.binary_closing(sea, iterations=2)
lab, n = ndimage.label(~sea)                                          # drop tiny land specks inside the sea
sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
sea |= np.isin(lab, [i + 1 for i, z in enumerate(sizes) if z < 400])
px_km = m['km_x'] / hu.shape[1]
dist = ndimage.distance_transform_edt(~sea) * px_km
img = np.clip(dist * 20, 0, 255).astype(np.uint8)
Image.fromarray(img).save(os.path.join(HERE, 'coast.png'))
print('coast', img.shape, 'sea frac', sea.mean().round(3))
