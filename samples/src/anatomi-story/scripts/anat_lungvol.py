# Lung volumes for the torso breakdown: fill the space inside the rib cage, then carve out the heart, great vessels,
# airway, spine and everything below the liver/stomach dome. BodyParts3D has no lung surface of its own.
import sys, os, glob, json, numpy as np, trimesh, fast_simplification
from scipy import ndimage
from skimage import measure
A, OUT = sys.argv[1], sys.argv[2]
elem = {}
for fn in ['partof_element_parts.txt', 'isa_element_parts.txt']:
    for line in open(os.path.join(A, fn)).read().splitlines()[1:]:
        c, n, f = line.split('\t'); elem.setdefault(c, set()).add(f)
files = {os.path.basename(p)[:-4]: p for p in glob.glob(os.path.join(A, 'partof/*/*.obj')) + glob.glob(os.path.join(A, 'isa/*/*.obj'))}
def pts(cids):
    out = []
    for c in cids:
        for fid in elem.get(c, ()):
            if fid not in files: continue
            v, f = [], []
            for line in open(files[fid]):
                if line.startswith('v '): v.append([float(x) for x in line.split()[1:4]])
                elif line.startswith('f '): f.append([int(x.split('/')[0]) - 1 for x in line.split()[1:4]])
            v = np.array(v); f = np.array(f)
            out.append(v); out.append(v[f].mean(1))          # vertices + face centres
            for w in (.25, .5, .75): out.append(v[f[:, 0]] * w + v[f[:, 1]] * (1 - w))
    return np.concatenate(out)
CENTER = np.array(json.load(open(os.path.join(OUT, 'center.json'))))
ribs = pts(['FMA7480', 'FMA7485'])
VOX = 3.0
lo = ribs.min(0) - 30; hi = ribs.max(0) + 30
dims = np.ceil((hi - lo) / VOX).astype(int)
def grid(p, dil_mm=0):
    g = np.zeros(dims, bool)
    i = np.floor((p - lo) / VOX).astype(int); ok = np.all((i >= 0) & (i < dims), 1); i = i[ok]
    g[i[:, 0], i[:, 1], i[:, 2]] = True
    if dil_mm: g = ndimage.binary_dilation(g, iterations=max(1, int(round(dil_mm / VOX))))
    return g
from scipy.spatial import ConvexHull
hull = ConvexHull(ribs[::7])
eq = hull.equations
gx, gy, gz = np.meshgrid(*[lo[k] + (np.arange(dims[k]) + .5) * VOX for k in range(3)], indexing='ij')
P = np.stack([gx.ravel(), gy.ravel(), gz.ravel()], 1)
inside = np.ones(len(P), bool)
for i in range(0, len(eq), 64):
    e = eq[i:i + 64]; inside &= np.all(P @ e[:, :3].T + e[:, 3] <= 0, 1)
inside = inside.reshape(dims)
R = grid(ribs, 3)
lung = ndimage.binary_erosion(inside, iterations=int(9 / VOX)) & ~ndimage.binary_dilation(R, iterations=int(5 / VOX))
xmid = np.median(pts(['FMA13478'])[:, 0])
mid = np.abs(gx - xmid) < 9
lung &= ~mid
# carve: heart + great vessels + airway/oesophagus + spine
lung &= ~grid(pts(['FMA7088', 'FMA3736', 'FMA3768', 'FMA3784']), 8)
lung &= ~grid(pts(['FMA7394', 'FMA7131']), 10)
lung &= ~grid(pts(['FMA13478']), 10)
# carve everything at or below the dome of the abdominal organs, column by column
ab = grid(pts(['FMA7197', 'FMA7148', 'FMA7196', 'FMA7198', 'FMA13295']), 4)
top = np.where(ab.any(2), dims[2] - 1 - np.argmax(ab[:, :, ::-1], 2), -1)
zz = np.arange(dims[2])[None, None, :]
lung &= ~(zz <= (top[:, :, None] + int(6 / VOX)))
# keep the two biggest pieces (left, right)
lab, n = ndimage.label(lung)
sizes = ndimage.sum(lung, lab, range(1, n + 1))
keep = np.argsort(sizes)[::-1][:2] + 1
print('components', n, 'kept sizes', sorted(sizes)[::-1][:3])
for k in keep:
    g = lab == k
    g = ndimage.binary_opening(g, iterations=1)
    fld = ndimage.gaussian_filter(g.astype(np.float32), 1.6)
    vv, ff, _, _ = measure.marching_cubes(fld, 0.5)
    vv = vv * VOX + lo
    m = trimesh.Trimesh(vv, ff[:, ::-1], process=True)
    trimesh.smoothing.filter_taubin(m, iterations=30)
    if len(m.faces) > 22000:
        a, b = fast_simplification.simplify(m.vertices.astype(np.float32), m.faces.astype(np.int32), target_reduction=1 - 22000 / len(m.faces), agg=5)
        m = trimesh.Trimesh(a, b, process=True)
    side = 'L' if m.vertices[:, 0].mean() > CENTER[0] else 'R'
    v = (m.vertices - CENTER) / 1000.0
    v = np.stack([v[:, 0], v[:, 2], -v[:, 1]], 1)
    trimesh.Trimesh(v, m.faces, process=False).export(os.path.join(OUT, f'lung{side}.glb'))
    print('lung' + side, len(m.faces), v.min(0).round(3), v.max(0).round(3), 'volume L', round(m.volume / 1e6, 2))
