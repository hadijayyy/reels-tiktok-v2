# Build decimated GLB layers for the torso breakdown from BodyParts3D (CC BY 4.0).
import sys, glob, os, json, numpy as np, trimesh, fast_simplification
A, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
elem = {}
for fn in ['partof_element_parts.txt', 'isa_element_parts.txt']:
    for line in open(os.path.join(A, fn), encoding='utf-8', errors='ignore').read().splitlines()[1:]:
        c, n, f = line.split('\t')
        elem.setdefault(c, set()).add(f)
files = {os.path.basename(p)[:-4]: p for p in glob.glob(os.path.join(A, 'partof/*/*.obj')) + glob.glob(os.path.join(A, 'isa/*/*.obj'))}

GROUPS = {   # sub-mesh name -> concept ids (each sub-mesh gets its own material in the scene)
  'muscle':  ['FMA13373', 'FMA13374', 'FMA13398', 'FMA13399', 'FMA13336', 'FMA13337'],
  'ribs':    ['FMA7480', 'FMA7485'],
  'lungs':   ['FMA7309', 'FMA7310'],
  'trachea': ['FMA7394'],
  'heart':   ['FMA7088'],
  'aorta':   ['FMA3736', 'FMA3768'],
  'liver':   ['FMA7197', 'FMA7202'],
  'stomach': ['FMA7148', 'FMA7198', 'FMA7196'],
  'smallint':['FMA7200'],
  'largeint':['FMA7201'],
  'spine':   ['FMA13478', 'FMA16580'],
}
TARGET = {'muscle': 60000, 'ribs': 70000, 'lungs': 36000, 'trachea': 6000, 'heart': 34000, 'aorta': 6000,
          'liver': 18000, 'stomach': 14000, 'smallint': 30000, 'largeint': 14000, 'spine': 60000}

def load(fid):
    v, f = [], []
    for line in open(files[fid]):
        if line.startswith('v '): v.append([float(x) for x in line.split()[1:4]])
        elif line.startswith('f '): f.append([int(x.split('/')[0]) - 1 for x in line.split()[1:4]])
    return np.array(v, np.float32), np.array(f, np.int64)

ZMIN, ZMAX = None, None
info = {}
meshes = {}
for g, cids in GROUPS.items():
    fids = sorted(set().union(*[elem.get(c, set()) for c in cids]))
    parts = []
    for fid in fids:
        if fid not in files: print('missing', fid); continue
        v, f = load(fid)
        parts.append((fid, v, f))
    meshes[g] = parts
    allv = np.concatenate([p[1] for p in parts])
    info[g] = dict(n=len(parts), lo=allv.min(0).round(0).tolist(), hi=allv.max(0).round(0).tolist())
    print(g, info[g])

# torso z range from the rib cage top to the bottom of the pelvis
rib_hi = info['ribs']['hi'][2]
keep_top = rib_hi + 15
out = {}
for g, parts in meshes.items():
    vs, fs, off = [], [], 0
    for fid, v, f in parts:
        if g == 'spine' and v[:, 2].mean() > keep_top - 10:   # drop cervical vertebrae above the rib cage
            continue
        vs.append(v); fs.append(f + off); off += len(v)
    v = np.concatenate(vs); f = np.concatenate(fs)
    m = trimesh.Trimesh(v, f, process=True)
    m.merge_vertices()
    n0 = len(m.faces)
    t = TARGET[g]
    if n0 > t:
        vv, ff = fast_simplification.simplify(m.vertices.astype(np.float32), m.faces.astype(np.int32), target_reduction=1 - t / n0, agg=5)
        m = trimesh.Trimesh(vv, ff, process=True)
    print(f'{g}: {n0} -> {len(m.faces)} faces')
    out[g] = m
# common frame: centre on the torso, metres, y-up with anterior = +z
allv = np.concatenate([m.vertices for m in out.values()])
c = (allv.min(0) + allv.max(0)) / 2
json.dump(c.tolist(), open(os.path.join(OUT, 'center.json'), 'w'))
meta = {}
for g, m in out.items():
    v = (m.vertices - c) / 1000.0
    # BP3D: x lateral, y posterior(+)/anterior(-), z up  ->  three: x, y=z, z=-y
    v = np.stack([v[:, 0], v[:, 2], -v[:, 1]], 1)
    mm = trimesh.Trimesh(v, m.faces, process=False)
    mm.export(os.path.join(OUT, f'{g}.glb'))
    meta[g] = dict(lo=v.min(0).round(4).tolist(), hi=v.max(0).round(4).tolist(), faces=len(m.faces))
json.dump(meta, open(os.path.join(OUT, 'meta.json'), 'w'), indent=1)
print(json.dumps(meta, indent=1))
