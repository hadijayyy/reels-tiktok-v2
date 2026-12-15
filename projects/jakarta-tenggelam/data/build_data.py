# Download + stitch terrain data for the Jakarta reel.
#   python3 build_data.py            -> data/height.f32, data/sat.jpg, data/meta.json, data/tiles/ (cache)
# Elevation: AWS Terrain Tiles (Terrarium encoding, Mapzen; SRTM/GMTED/ETOPO1 etc).
# Imagery:   Sentinel-2 cloudless 2016 by EOX IT Services GmbH (CC BY 4.0, contains modified Copernicus Sentinel data 2016).
import os, math, io, json, sys, urllib.request
import numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
LON0, LON1 = 106.60, 107.05     # west, east
LAT0, LAT1 = -5.92, -6.80       # north, south
NW, NH = 360, 704               # height grid (cols x rows)
SW, SH = 2560, 5004             # imagery size
DEM_Z, SAT_Z = 12, 13
DEM_URL = 'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'
SAT_URL = 'https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg'
CACHE = os.path.join(HERE, 'tiles')

def tx(lon, z): return (lon + 180) / 360 * 2 ** z
def ty(lat, z):
    r = math.radians(lat); return (1 - math.log(math.tan(r) + 1 / math.cos(r)) / math.pi) / 2 * 2 ** z

def fetch(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 0: return
    for a in range(4):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'reel-terrain-builder'})
            data = urllib.request.urlopen(req, timeout=30).read()
            open(path, 'wb').write(data); return
        except Exception as e:
            if a == 3: raise RuntimeError(f'{url}: {e}')

def mosaic(url, z, kind):
    x0, x1 = int(tx(LON0, z)), int(tx(LON1, z))
    y0, y1 = int(ty(LAT0, z)), int(ty(LAT1, z))
    os.makedirs(CACHE, exist_ok=True)
    jobs = [(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]
    def one(xy):
        x, y = xy; p = os.path.join(CACHE, f'{kind}_{z}_{x}_{y}')
        fetch(url.format(z=z, x=x, y=y), p); return xy, p
    with ThreadPoolExecutor(8) as ex: res = list(ex.map(one, jobs))
    W, H = (x1 - x0 + 1) * 256, (y1 - y0 + 1) * 256
    big = Image.new('RGB', (W, H))
    for (x, y), p in res: big.paste(Image.open(p).convert('RGB'), ((x - x0) * 256, (y - y0) * 256))
    print(kind, len(jobs), 'tiles', W, 'x', H)
    return np.asarray(big), x0, y0

def sample(img, x0, y0, z, cols, rows):
    # bilinear sample a tile mosaic on a regular lon/lat grid (north row first)
    lons = np.linspace(LON0, LON1, cols); lats = np.linspace(LAT0, LAT1, rows)
    px = (tx(lons, z) - x0) * 256 - 0.5
    py = np.array([(ty(l, z) - y0) * 256 - 0.5 for l in lats])
    X, Y = np.meshgrid(px, py)
    xi = np.clip(np.floor(X).astype(int), 0, img.shape[1] - 2); yi = np.clip(np.floor(Y).astype(int), 0, img.shape[0] - 2)
    fx = (X - xi)[..., None]; fy = (Y - yi)[..., None]
    a = img[yi, xi]; b = img[yi, xi + 1]; c = img[yi + 1, xi]; d = img[yi + 1, xi + 1]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy

def declouded():
    # Sentinel-2 2016 mosaic still has cumulus over Salak / Gede-Pangrango: mask bright low-saturation blobs and
    # fill them from a normalized blur of the surrounding cloud-free ground.
    from scipy import ndimage
    im = np.asarray(Image.open(os.path.join(HERE, 'sat.jpg'))).astype(np.float32)
    mx, mn = im.max(2), im.min(2); sat = (mx - mn) / (mx + 1)
    cloud = (mx > 150) & (sat < 0.28)
    rows = np.arange(im.shape[0])[:, None] / im.shape[0]
    cloud &= np.broadcast_to(rows > 0.45, cloud.shape)          # only the southern (mountain) half
    cloud = ndimage.binary_opening(cloud, iterations=2)
    cloud = ndimage.binary_dilation(cloud, iterations=10)
    w = (~cloud).astype(np.float32)
    out = im.copy()
    for s in (12, 30, 80):
        num = np.stack([ndimage.gaussian_filter(im[..., c] * w, s) for c in range(3)], -1)
        den = ndimage.gaussian_filter(w, s)[..., None] + 1e-4
        fill = num / den
        hole = cloud & (ndimage.gaussian_filter(w, s) > 0.02)
        out[hole] = fill[hole]; w = np.maximum(w, hole.astype(np.float32)); cloud &= ~hole; im = out
    soft = ndimage.gaussian_filter((w < 1).astype(np.float32), 3)[..., None]
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(os.path.join(HERE, 'sat.jpg'), quality=88)
    print('declouded')

if __name__ == '__main__':
    dem, dx0, dy0 = mosaic(DEM_URL, DEM_Z, 'dem')
    dem = dem.astype(np.float64)
    h = dem[..., 0] * 256 + dem[..., 1] + dem[..., 2] / 256 - 32768
    hg = sample(h[..., None], dx0, dy0, DEM_Z, NW, NH)[..., 0].astype(np.float32)
    hg.tofile(os.path.join(HERE, 'height.f32'))
    print('height range', hg.min(), hg.max())

    sat, sx0, sy0 = mosaic(SAT_URL, SAT_Z, 'sat')
    sg = sample(sat.astype(np.float32), sx0, sy0, SAT_Z, SW, SH)
    Image.fromarray(np.clip(sg, 0, 255).astype(np.uint8)).save(os.path.join(HERE, 'sat.jpg'), quality=88)

    kmx = (LON1 - LON0) * 111.32 * math.cos(math.radians((LAT0 + LAT1) / 2))
    kmz = (LAT0 - LAT1) * 110.57
    json.dump({'lon0': LON0, 'lon1': LON1, 'lat0': LAT0, 'lat1': LAT1, 'nw': NW, 'nh': NH,
               'km_x': round(kmx, 3), 'km_z': round(kmz, 3), 'sat': [SW, SH]},
              open(os.path.join(HERE, 'meta.json'), 'w'), indent=1)
    declouded()
    print('done', kmx, kmz)

