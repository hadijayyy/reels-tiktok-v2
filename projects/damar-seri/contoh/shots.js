// Adegan biasa ditulis di script.json ("adegan"). Di sini cuma tokoh, latar, dan adegan khusus.
import { person } from '../mesin/core.js'; import { boot, sets, use } from '../mesin/engine.js'; import { P } from '../mesin/alat.js'; import { lengkapi, ruang } from '../mesin/pola.js';
let D, Ra;
const setup = () => { D = person('damar'); Ra = person('rara'); sets.kos = ruang({ dinding: 'hijau', papan: 'KOS' }) };
const ctx = { orang: () => ({ damar: D, rara: Ra }), latar: { kos: () => use('kos', 'siang', [0, 2, -.5], 6) } };
const shots = {}; // adegan khusus: nama: (t, u, k) => { ... }
boot({ setup, actors: () => [D, Ra].map(p => p.g).concat(Object.values(P)), shots: lengkapi(shots, ctx) }).catch(x => { window.err = x.stack });
