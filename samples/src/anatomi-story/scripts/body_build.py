# Full-body meshes for the "perjalanan satu napas" reel, from BodyParts3D (CC BY 4.0).
# Output frame: metres, x = lateral (+ = patient's left), y = up (0 at the soles), z = front.
import sys, os, glob, json, numpy as np, trimesh, fast_simplification
A, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
elem = {'partof': {}, 'isa': {}}
for kind in elem:
    for line in open(os.path.join(A, f'{kind}_element_parts.txt')).read().splitlines()[1:]:
        c, n, f = line.split('\t'); elem[kind].setdefault(c, set()).add(f)
files = {os.path.basename(p)[:-4]: p for p in glob.glob(os.path.join(A, 'partof/*/*.obj')) + glob.glob(os.path.join(A, 'isa/*/*.obj'))}
cache = {}
def load(fid):
    if fid in cache: return cache[fid]
    v, f = [], []
    for line in open(files[fid]):
        if line.startswith('v '): v.append([float(x) for x in line.split()[1:4]])
        elif line.startswith('f '): f.append([int(x.split('/')[0]) - 1 for x in line.split()[1:4]])
    cache[fid] = (np.array(v, np.float64), np.array(f, np.int64)); return cache[fid]
def fids(cids, kind='partof'):
    return sorted(set().union(*[elem[kind].get(c, set()) for c in cids]))
def merged(cids, kind='partof', filt=None):
    vs, fs, off = [], [], 0
    for fid in fids(cids, kind):
        if fid not in files: continue
        v, f = load(fid)
        if filt and not filt(v): continue
        vs.append(v); fs.append(f + off); off += len(v)
    return np.concatenate(vs), np.concatenate(fs)
skin_v, _ = merged(['FMA7163'])
X0 = (skin_v[:, 0].min() + skin_v[:, 0].max()) / 2
Z0 = skin_v[:, 2].min()
Y0 = (skin_v[:, 1].min() + skin_v[:, 1].max()) / 2
json.dump([X0, Y0, Z0], open(os.path.join(OUT, 'origin.json'), 'w'))
def to3(v):  # BP3D mm (x, y back+, z up) -> three metres
    return np.stack([(v[:, 0] - X0), (v[:, 2] - Z0), -(v[:, 1] - Y0)], 1) / 1000.0
def save(name, v, f, target):
    m = trimesh.Trimesh(v, f, process=True); m.merge_vertices()
    n0 = len(m.faces)
    if n0 > target:
        a, b = fast_simplification.simplify(m.vertices.astype(np.float32), m.faces.astype(np.int32), target_reduction=1 - target / n0, agg=5)
        m = trimesh.Trimesh(a, b, process=True)
    trimesh.Trimesh(to3(m.vertices), m.faces, process=False).export(os.path.join(OUT, f'{name}.glb'))
    print(f'{name}: {n0} -> {len(m.faces)}')
PARTS = {
  'skin':     (['FMA7163'], 'partof', 70000, None),
  'skeleton': (['FMA23881'], 'partof', 160000, None),
  'brain':    (['FMA50801'], 'partof', 45000, None),
  'heart':    (['FMA7088'], 'partof', 30000, None),
  'arteries': (['FMA49894'], 'partof', 70000, None),
  'veins':    (['FMA45626'], 'partof', 50000, None),
  'legmuscle':(['FMA9622'], 'isa', 70000, None),
  'trachea':  (['FMA7394'], 'partof', 6000, None),
}
for name, (cids, kind, target, filt) in PARTS.items():
    v, f = merged(cids, kind, filt)
    save(name, v, f, target)
# waypoints for Oksi's path, from the real anatomy
def c3(cids, kind='partof', pick=None):
    v, _ = merged(cids, kind); p = to3(v)
    return p if pick is None else pick(p)
P = {}
sk = to3(skin_v)
head = sk[sk[:, 1] > sk[:, 1].max() - 0.25]
nose = head[np.argmax(head[:, 2])]; P['nose'] = nose.tolist()
tr = c3(['FMA7394']); P['trachea_top'] = tr[np.argmax(tr[:, 1])].tolist(); P['trachea_bottom'] = tr[np.argmin(tr[:, 1])].tolist()
P['trachea_mid'] = tr.mean(0).tolist()
hp = c3(['FMA7088']); P['heart'] = hp.mean(0).tolist(); P['heart_lo'] = hp.min(0).tolist(); P['heart_hi'] = hp.max(0).tolist()
br = c3(['FMA50801']); P['brain'] = br.mean(0).tolist(); P['brain_lo'] = br.min(0).tolist(); P['brain_hi'] = br.max(0).tolist()
arch = c3(['FMA3768']); P['aorta_arch_top'] = arch[np.argmax(arch[:, 1])].tolist()
asc = c3(['FMA3736']); P['aorta_root'] = asc[np.argmin(asc[:, 1])].tolist()
lcc = c3(['FMA4058']); P['lcarotid_lo'] = lcc[np.argmin(lcc[:, 1])].tolist(); P['lcarotid_hi'] = lcc[np.argmax(lcc[:, 1])].tolist()
ab = c3(['FMA3789']); P['abdaorta_hi'] = ab[np.argmax(ab[:, 1])].tolist(); P['abdaorta_lo'] = ab[np.argmin(ab[:, 1])].tolist()
lci = c3(['FMA14766']); P['liliac_lo'] = lci[np.argmin(lci[:, 1])].tolist()
lei = c3(['FMA18807']); P['lextiliac_lo'] = lei[np.argmin(lei[:, 1])].tolist()
lfa = c3(['FMA70250']); P['lfemoral_hi'] = lfa[np.argmax(lfa[:, 1])].tolist(); P['lfemoral_lo'] = lfa[np.argmin(lfa[:, 1])].tolist()
lf = c3(['FMA24475']); P['lfemur'] = lf.mean(0).tolist(); P['lfemur_lo'] = lf.min(0).tolist(); P['lfemur_hi'] = lf.max(0).tolist()
P['skin_lo'] = sk.min(0).tolist(); P['skin_hi'] = sk.max(0).tolist()
json.dump(P, open(os.path.join(OUT, 'points.json'), 'w'), indent=1)
for k, v in P.items(): print(k, np.round(v, 3))
