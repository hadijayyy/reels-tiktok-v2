import { THREE, S, person, ARM, add, grp, bx, mat } from './core.js'; import { boot, sets, use, aim, focus } from './engine.js';
let D, Ra, Ru, It, C, En, Ma, Be; const setup = () => { D = person('damar'); Ra = person('rara'); Ru = person('rusli'); It = person('ito'); C = person('c1'); En = person('endang'); Ma = person('mamat'); Be = person('bekal'); const g = grp(S); add(g, new THREE.PlaneGeometry(30, 30), '#e7dcc6').rotation.x = -Math.PI / 2; add(g, new THREE.PlaneGeometry(30, 14), '#d9a08b', 0, 5, -3); g.visible = false; sets.t = g };
const actors = () => [D, Ra, Ru, It, C, En, Ma, Be].map(p => p.g);
const shots = {
  muka: t => { use('t', 'lurah', [0, 3, 0], 3); D.pose(1, { open: .55, mw: .045, brow: .35, yaw: .3 }); aim([.0, 3.45, 5.2], [0, 3.32, 0], 0, 22); focus([0, 3.3, .4], 1) },
  badan: t => { use('t', 'lurah'); D.pose(1, { yaw: .12, open: .7, smile: .9, mw: .1 }); aim([0, 2.4, 11], [0, 2.1, 0], 0, 25); focus([0, 2, 0], .6) },
  samping: t => { use('t', 'lurah'); D.pose(1, { yaw: 1.5, walk: 1.0, L: { ...ARM.rest }, }); aim([0, 2.4, 11], [0, 2.1, 0], 0, 25); focus([0, 2, 0], .6) },
  layu: t => { use('t', 'lurah', [0, 3, 0], 3); D.pose(1, { jam: 0, yaw: -.35, gaze: [.4, 0], brow: .4 }); aim([.0, 3.2, 6.4], [0, 3.1, 0], 0, 22); focus([0, 3.3, .4], 1) },
  rara: t => { use('t', 'lurah', [0, 3, 0], 3); Ra.pose(1, { R: ARM.sip, yaw: .1, gaze: [-.4, 0] }); aim([.0, 3.0, 7.4], [0, 2.75, 0], 0, 25); focus([0, 3.3, .4], 1) },
  endang: t => { use('t', 'lurah', [0, 3, 0], 3); En.pose(1, { R: ARM.hold, yaw: -.2, open: .4, lid: .2 }); aim([.0, 3.0, 7.4], [0, 2.75, 0], 0, 25); focus([0, 3.3, .4], 1) },
  grup: t => { use('t', 'lurah'); En.pose(1, { at: [-1.6, 0, 0] }); Ma.pose(1, { at: [-.5, 0, 0] }); Be.pose(1, { at: [.55, 0, 0], smile: .8 }); C.pose(1, { at: [1.65, 0, 0], L: ARM.up }); aim([0, 2.6, 14], [0, 2.0, 0], 0, 30); focus([0, 2, 0], .4) } };
boot({ setup, actors, shots }).catch(e => { window.err = e.stack });
