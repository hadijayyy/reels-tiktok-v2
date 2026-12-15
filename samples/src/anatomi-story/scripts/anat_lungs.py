# Lungs for the torso breakdown: BodyParts3D has the bronchial trees and pulmonary vessels but no lung surface,
# so split the tree by type and grow a smooth lung envelope around it (voxelise, dilate, fill, marching cubes).
import sys, os, glob, json, numpy as np, trimesh, fast_simplification
from scipy import ndimage
from skimage import measure
A, OUT = sys.argv[1], sys.argv[2]
elem = {}
for line in open(os.path.join(A, 'partof_element_parts.txt')).read().splitlines()[1:]:
    c, n, f = line.split('\t'); elem.setdefault(c, set()).add(f)
files = {os.path.basename(p)[:-4]: p for p in glob.glob(os.path.join(A, 'partof/*/*.obj'))}
def load(fid):
    v, f, name = [], [], ''
    for line in open(files[fid]):
        if line.startswith('v '): v.append([float(x) for x in line.split()[1:4]])
        elif line.startswith('f '): f.append([int(x.split('/')[0]) - 1 for x in line.split()[1:4]])
        elif 'English name' in line: name = line.split(':', 1)[1].strip().lower()
    return np.array(v, np.float32), np.array(f, np.int64), name
CENTER = np.array(json.load(open(os.path.join(OUT, 'center.json'))))
def to_three(v):
    v = (v - CENTER) / 1000.0
    return np.stack([v[:, 0], v[:, 2], -v[:, 1]], 1)
def save(name, v, f, target):
    m = trimesh.Trimesh(v, f, process=True); m.merge_vertices()
    if len(m.faces) > target:
        vv, ff = fast_simplification.simplify(m.vertices.astype(np.float32), m.faces.astype(np.int32), target_reduction=1 - target / len(m.faces), agg=5)
        m = trimesh.Trimesh(vv, ff, process=True)
    trimesh.Trimesh(to_three(m.vertices), m.faces, process=False).export(os.path.join(OUT, f'{name}.glb'))
    print(name, len(m.faces))
buckets = {'bronchi': [], 'partery': [], 'pvein': []}
sides = {'L': [], 'R': []}
for side, cid in (('R', 'FMA7309'), ('L', 'FMA7310')):
    for fid in sorted(elem[cid]):
        v, f, name = load(fid)
        k = 'bronchi' if 'bronch' in name else 'partery' if 'arter' in name else 'pvein' if 'vein' in name else 'bronchi'
        buckets[k].append((v, f)); sides[side].append(v)
for k, lst in buckets.items():
    vs, fs, off = [], [], 0
    for v, f in lst: vs.append(v); fs.append(f + off); off += len(v)
    save(k, np.concatenate(vs), np.concatenate(fs), 30000 if k == 'bronchi' else 20000)
# envelope per lung
VOX = 4.0
for side, vl in sides.items():
    pts = np.concatenate(vl)
    lo = pts.min(0) - 40; dims = np.ceil((pts.max(0) + 40 - lo) / VOX).astype(int)
    grid = np.zeros(dims, bool)
    idx = ((pts - lo) / VOX).astype(int); grid[idx[:, 0], idx[:, 1], idx[:, 2]] = True
    grid = ndimage.binary_dilation(grid, iterations=int(14 / VOX))
    for z in range(grid.shape[2]): grid[:, :, z] = ndimage.binary_fill_holes(grid[:, :, z])
    grid = ndimage.binary_closing(grid, iterations=int(16 / VOX))
    grid = ndimage.binary_erosion(grid, iterations=int(4 / VOX))
    fld = ndimage.gaussian_filter(grid.astype(np.float32), 2.0)
    vv, ff, _, _ = measure.marching_cubes(fld, 0.5)
    vv = vv * VOX + lo
    m = trimesh.Trimesh(vv, ff[:, ::-1], process=True)
    trimesh.smoothing.filter_taubin(m, iterations=25)
    save('lung' + side, m.vertices, m.faces, 16000)
