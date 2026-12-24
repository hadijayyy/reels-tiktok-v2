// Dunia clay: ayam celengan (presenter) + adegan hook. Semua gerak = fungsi t, tanpa random.
import * as THREE from 'three';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
const S=(e)=>{let s=e;return()=>((s=(s*16807)%2147483647)/2147483647)};
export const ease=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)};
const clayTex=(()=>{const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');g.fillStyle='#808080';g.fillRect(0,0,256,256);const r=S(77);
 for(let i=0;i<1500;i++){const v=r()<.5?90:165;g.fillStyle=`rgba(${v},${v},${v},.16)`;g.beginPath();g.ellipse(r()*256,r()*256,2+r()*11,1+r()*4,r()*3,0,7);g.fill()}
 const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(2,2);return t})();
export const clay=(color,o={})=>new THREE.MeshPhysicalMaterial({color,roughness:.62,clearcoat:.22,clearcoatRoughness:.5,bumpMap:clayTex,bumpScale:1.6,...o});
export const mesh=(g,m,p=[0,0,0],s=[1,1,1],r=[0,0,0])=>{const x=new THREE.Mesh(g,m);x.position.set(...p);x.scale.set(...s);x.rotation.set(...r);x.castShadow=x.receiveShadow=true;return x};
export const ball=(r=1)=>new THREE.SphereGeometry(r,48,36);
export const box=(w,h,d,r=.08)=>new RoundedBoxGeometry(w,h,d,5,r);
export function makeRenderer(w,h,alpha){const R=new THREE.WebGLRenderer({antialias:true,alpha,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(w,h);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;R.outputColorSpace=THREE.SRGBColorSpace;document.body.appendChild(R.domElement);return R}
export const envOf=(R,s,i)=>{const p=new THREE.PMREMGenerator(R);s.environment=p.fromScene(new RoomEnvironment(),.04).texture;s.environmentIntensity=i};

// ---------- ayam celengan ----------
export function ayam(){
 const G=new THREE.Group(),terra=clay('#d8602f'),cream=clay('#fbeed3'),red=clay('#e0303f'),lime=clay('#b6ee2c'),beak=clay('#ffb521'),dark=clay('#1a1310',{roughness:.3}),white=clay('#ffffff',{roughness:.2,clearcoat:.8,bumpScale:0}),black=clay('#0c0c10',{roughness:.08,clearcoat:1,bumpScale:0}),gold=clay('#ffc935',{metalness:.55,roughness:.28});
 // badan satu cetakan kayak celengan tanah liat
 const prof=[[0,0],[.62,0],[.74,.06],[.98,.38],[1.1,.8],[1.05,1.2],[.87,1.58],[.74,1.86],[.71,2.12],[.66,2.4],[.5,2.66],[.27,2.81],[0,2.86]].map(p=>new THREE.Vector2(...p));
 const curve=new THREE.SplineCurve(prof).getPoints(80).map(p=>new THREE.Vector2(Math.max(0,p.x),p.y));
 G.add(mesh(new THREE.LatheGeometry(curve,72),terra));
 const rAt=y=>{for(let i=1;i<curve.length;i++)if(curve[i].y>=y&&curve[i].y>curve[i-1].y){const a=curve[i-1],b=curve[i];return a.x+(b.x-a.x)*(y-a.y)/(b.y-a.y)}return .3};
 // cat tangan: perut krem, garis lime, titik-titik
 G.add(mesh(ball(1),cream,[0,.83,.42],[.74,.66,.72]));
 for(const[y,m,w]of[[1.5,lime,.045],[1.63,cream,.026]])G.add(mesh(new THREE.TorusGeometry(rAt(y)-.005,w,14,90),m,[0,y,0],[1,1,1],[Math.PI/2,0,0]));
 for(let i=0;i<16;i++){const a=i/16*Math.PI*2,y=.2,r=rAt(y);G.add(mesh(ball(.055),lime,[Math.sin(a)*r,y,Math.cos(a)*r]))}
 for(let i=0;i<5;i++){const a=i/5*6.283;G.add(mesh(ball(.075),lime,[Math.cos(a)*.13,.82+Math.sin(a)*.13,1.115],[1,1,.4]))} G.add(mesh(ball(.07),red,[0,.82,1.13],[1,1,.5]));
 // jengger, pial, ekor
 [[-.3,2.86,.2],[-.02,2.98,.27],[.27,2.9,.22]].forEach(([z,y,r])=>G.add(mesh(ball(r),red,[0,y,-z],[.5,1.12,1])));
 const tail=new THREE.Group();[[.75,cream,.5],[.32,lime,.62],[-.1,red,.54]].forEach(([a,m,l])=>{const f=new THREE.Group();f.rotation.x=-a;f.add(mesh(ball(1),m,[0,l,0],[.19,l,.24]));tail.add(f)});tail.position.set(0,1.05,-.86);G.add(tail);
 // koin setengah masuk
 const coin=mesh(new THREE.CylinderGeometry(.3,.3,.07,48),gold,[-.62,1.82,-.5],[1,1,1],[Math.PI/2,0,.5]);G.add(coin);G.add(mesh(box(.5,.07,.13,.03),dark,[-.6,1.6,-.5],[1,1,1],[0,.7,.5]));
 // muka
 const face=new THREE.Group();G.add(face);const eyes=[];
 for(const s of[-1,1]){const e=new THREE.Group();e.position.set(s*.285,2.3,.55);e.add(mesh(ball(.215),white,[0,0,0],[1,1.12,.62]));const p=mesh(ball(.118),black,[-s*.035,-.01,.105],[1,1.12,.6]);e.add(p);const gl=mesh(ball(.036),new THREE.MeshBasicMaterial({color:'#fff'}),[-s*.035+.042,.055,.17]);e.add(gl);
  const lid=mesh(ball(.232),terra,[0,0,0],[1,1.12,.72]);lid.visible=false;e.add(lid);const line=mesh(new THREE.TorusGeometry(.13,.02,10,30,Math.PI),dark,[0,.03,.16],[1,1,1],[0,0,Math.PI]);line.visible=false;e.add(line);
  const brow=mesh(new THREE.CapsuleGeometry(.034,.19,6,14),dark,[0,.31,.1],[1,1,1],[0,0,Math.PI/2]);e.add(brow);face.add(e);eyes.push({e,p,gl,lid,line,brow,s})}
 const up=mesh(new THREE.ConeGeometry(.21,.46,40),beak,[0,2.07,.86],[1.15,1,.62],[Math.PI/2+.12,0,0]);face.add(up);
 const jaw=new THREE.Group();jaw.position.set(0,2.03,.66);jaw.add(mesh(new THREE.ConeGeometry(.17,.38,40),clay('#e8890c'),[0,-.05,.15],[1.12,1,.42],[Math.PI/2+.05,0,0]));face.add(jaw);
 const mouth=mesh(ball(.16),clay('#5a1018'),[0,1.99,.7],[1,.1,.9]);face.add(mouth);
 for(const s of[-1,1])face.add(mesh(ball(.13),red,[s*.075,1.74,.7],[.62,1.1,.55]));
 for(const s of[-1,1])face.add(mesh(ball(.1),clay('#f2894f'),[s*.5,2.08,.47],[1,.65,.4]));
 // sayap = tangan
 const wing=s=>{const w=new THREE.Group();w.position.set(s*.93,1.38,.12);w.add(mesh(ball(1),terra,[s*.06,-.36,0],[.17,.5,.36]));[[-.16,-.74,.2],[0,-.84,.22],[.17,-.76,.2]].forEach(([z,y,r],i)=>w.add(mesh(ball(r),i==1?cream:lime,[s*.09,y,z],[.62,1.05,.75])));G.add(w);return w};
 const L=wing(-1),Rr=wing(1);
 const hp=new THREE.Group();hp.add(mesh(box(.62,1.16,.1,.09),clay('#10151c',{roughness:.25})));const scr=mesh(new THREE.PlaneGeometry(.53,1.03),new THREE.MeshBasicMaterial({map:cv(318,618,(g)=>{rr(g,0,0,318,618,0,'#f5f2ea');rr(g,0,0,318,84,0,'#0b0f14');rr(g,24,24,150,36,18,'#c8ff3d');rr(g,44,120,250,230,26,'#1d5c4a');ktp(g,58,134,222);rr(g,58,296,110,26,13,'#ffffff');rr(g,24,380,200,70,24,'#d9d3c4');rr(g,94,476,200,70,24,'#c8ff3d')}),toneMapped:false}),[0,0,.062]);hp.add(scr);hp.visible=false;G.add(hp);
 const POSE={ // yaw, L[x,z], R[x,z], alis, pupil
  idle:{yaw:.36,L:[0,-.22],R:[0,.22],b:0},
  point:{yaw:-.3,L:[-.35,-2.05],R:[0,.25],b:.12,look:[-.06,.03]},
  phone:{yaw:-.34,L:[0,-.3],R:[-1.5,.1],b:.08,phone:1},
  shock:{yaw:.12,L:[-.2,-2.5],R:[-.2,2.5],b:.42,big:1.17},
  think:{yaw:.42,L:[0,-.2],R:[-2.25,-.42],b:-.3,look:[.05,.06]},
  give:{yaw:.1,L:[0,-.75],R:[-1.4,.05],b:.18,phone:1,near:1}};
 G.userData.set=(pose,m=0,blink=false)=>{const P=POSE[pose];G.rotation.y=P.yaw;L.rotation.set(P.L[0],0,P.L[1]);Rr.rotation.set(P.R[0],0,P.R[1]);jaw.rotation.x=m*.5;jaw.position.y=2.03-m*.05;mouth.scale.y=.1+m*.7;mouth.position.y=2.0-m*.06;
  hp.visible=!!P.phone;if(P.phone){hp.position.set(P.near?.86:1.0,P.near?1.72:1.85,P.near?1.62:1.42);hp.rotation.set(-.05,P.near?-.1:.3,-.06);}
  for(const q of eyes){q.lid.visible=q.line.visible=blink;q.p.visible=q.gl.visible=!blink;q.e.scale.setScalar(P.big||1);const[lx,ly]=P.look||[0,0];q.p.position.x=-q.s*.035+lx;q.p.position.y=-.01+ly;q.gl.position.x=q.p.position.x+.042;q.gl.position.y=q.p.position.y+.065;q.brow.rotation.z=Math.PI/2+q.s*-P.b;q.brow.position.y=.31+Math.abs(P.b)*.12}};
 G.userData.set('idle');return G}
export const POSES=['idle','point','phone','shock','think','give'];

// ---------- layar canvas ----------
export const cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
const rr=(g,x,y,w,h,r,c)=>{g.fillStyle=c;g.beginPath();g.roundRect(x,y,w,h,r);g.fill()};
export function ktp(g,x,y,w){const h=w*.63,u=w/100;rr(g,x,y,w,h,u*4,'#8fc4ea');rr(g,x,y,w,h*.24,u*4,'#5ea6d8');g.fillStyle='#0b2a40';g.font=`700 ${u*6}px "PC Head"`;g.textAlign='center';g.fillText('KTP CONTOH',x+w/2,y+u*10);g.textAlign='left';
 for(let i=0;i<5;i++)rr(g,x+u*6,y+u*(21+i*8),u*[52,44,48,36,46][i],u*4,u*1.5,i?'rgba(11,42,64,.5)':'#0b2a40');rr(g,x+u*68,y+u*19,u*26,u*35,u*2,'#d43c46');g.fillStyle='#f0c39b';g.beginPath();g.arc(x+u*81,y+u*33,u*8,0,7);g.fill();g.fillStyle='#22262e';g.beginPath();g.arc(x+u*81,y+u*30,u*8.4,Math.PI,0);g.fill();rr(g,x+u*71,y+u*43,u*20,u*11,u*4,'#f7f7f7')}

// ---------- hook ----------
function person(o){const G=new THREE.Group();const skin=clay('#e2a478'),hair=clay('#1c1a22');G.add(mesh(ball(.5),skin,[0,0,0],[1,1.02,.96]));G.add(mesh(new THREE.SphereGeometry(.535,48,30,0,6.3,0,1.45),hair,[0,.05,-.05],[1.02,1,1.02],[-.42,0,0]));for(const s of[-1,1])G.add(mesh(ball(.12),skin,[s*.49,-.05,0]));G.add(mesh(ball(.07),skin,[0,-.06,.49]));const eyes=[];
 for(const s of[-1,1]){const cl=mesh(new THREE.TorusGeometry(.08,.016,8,24,Math.PI),clay('#2a1a14'),[s*.18,.04,.46],[1,1,1],[0,0,Math.PI]);const op=new THREE.Group();op.add(mesh(ball(.11),clay('#fff',{bumpScale:0}),[s*.18,.05,.42],[1,1.1,.5]),mesh(ball(.055),clay('#0c0c10',{bumpScale:0,roughness:.1}),[s*.18,.04,.475],[1,1,.5]));op.visible=false;G.add(cl,op);eyes.push([cl,op])}
 const m=mesh(new THREE.TorusGeometry(.06,.015,8,20,Math.PI),clay('#7a3322'),[0,-.24,.44],[1,1,1],[0,0,Math.PI]);G.add(m);G.userData.open=v=>eyes.forEach(([c,o])=>{c.visible=!v;o.visible=v});return G}

export function room(R){const s=new THREE.Scene();s.background=new THREE.Color('#0a1020');envOf(R,s,.10);const wall=clay('#33456b'),wood=clay('#7a4c34'),fl=clay('#4b3a3c');
 s.add(mesh(box(14,.3,12),fl,[0,-.15,0]),mesh(box(14,10,.3),wall,[0,4.5,-3.6]),mesh(box(.3,10,12),wall,[-4.4,4.5,0]));
 for(let i=0;i<9;i++)s.add(mesh(box(.02,.02,12,.01),clay('#2c2326'),[-4+i*1.1,.01,0]));
 // jendela + bulan
 s.add(mesh(box(2.5,2.9,.16),clay('#e9e2d2'),[2.75,5.0,-3.42]));s.add(mesh(box(2.2,2.6,.1),new THREE.MeshBasicMaterial({color:'#1b356b'}),[2.75,5.0,-3.36]));s.add(mesh(box(.1,2.6,.12,.03),clay('#e9e2d2'),[2.75,5,-3.31]),mesh(box(2.2,.1,.12,.03),clay('#e9e2d2'),[2.75,5,-3.31]));const mo=mesh(ball(.34),new THREE.MeshBasicMaterial({color:'#fff3c9'}),[3.2,5.7,-3.3],[1,1,.1]);mo.castShadow=false;s.add(mo);
 // kasur
 s.add(mesh(box(3.5,.7,5.4,.16),wood,[-.7,.45,-.6]),mesh(box(3.7,2.3,.35,.16),wood,[-.7,1.15,-3.25]),mesh(box(3.3,.5,5.1,.2),clay('#efe9dc'),[-.7,.98,-.55]),mesh(box(2.3,.42,1.15,.2),clay('#ffffff'),[-.7,1.38,-2.35],[1,1,1],[.15,0,0]));
 const bl=new THREE.Group();const lime=clay('#a9d93a');bl.add(mesh(ball(1),lime,[0,0,0],[1.3,.44,1.72]),mesh(box(3.45,.36,3.5,.17),lime,[0,-.25,.15]),mesh(box(3.5,.2,.55,.1),clay('#f5f2ea'),[0,.02,-1.6]));bl.position.set(-.7,1.5,.35);s.add(bl);
 const p=person();p.position.set(-.7,1.98,-2.05);p.rotation.set(-.72,.34,.1);s.add(p);
 // meja + hp
 s.add(mesh(box(1.5,1.5,1.4,.12),wood,[2.2,.75,-2.2]),mesh(box(1.3,.05,1.2,.02),clay('#8d5a3e'),[2.2,1.52,-2.2]),mesh(ball(.07),clay('#ffc935'),[2.2,.95,-1.47]));
 const hp=new THREE.Group();hp.add(mesh(box(.62,1.16,.09,.08),clay('#0d1118',{roughness:.25})));const scrM=new THREE.MeshBasicMaterial({color:'#05070a'});hp.add(mesh(box(.54,1.05,.02,.05),scrM,[0,0,.05]));hp.position.set(2.15,2.08,-2.1);hp.rotation.set(-.2,-.16,0);s.add(hp,mesh(box(.5,.14,.4,.05),clay('#f5f2ea'),[2.15,1.58,-2.1]));
 const lp=mesh(ball(.42),clay('#ef6a52'),[3.35,.42,-.3]);s.add(lp);s.add(mesh(box(1.1,.16,.7,.08),clay('#e0303f'),[1.7,.1,1.1],[1,1,1],[0,.4,0]));
 s.add(new THREE.HemisphereLight('#7f9cff','#1a1020',.42));const key=new THREE.DirectionalLight('#9dbdff',2.3);key.position.set(5,9,5);key.castShadow=true;key.shadow.mapSize.set(2048,2048);Object.assign(key.shadow.camera,{left:-7,right:7,top:8,bottom:-7});key.shadow.radius=7;key.shadow.bias=-.0006;s.add(key);
 const glow=new THREE.PointLight('#ff4d5e',0,9,1.4);glow.position.set(1.6,2.7,-1.1);s.add(glow);
 const cam=new THREE.PerspectiveCamera(34,9/16,.1,60);
 return{s,cam,a(t,d){p.userData.open(false);glow.intensity=0;scrM.color.set('#05070a');bl.scale.y=1+.045*Math.sin(t*3);const k=ease(t/d);cam.position.set(4.4-1.0*k,8.0-.9*k,14.6-1.9*k);cam.lookAt(.35,3.0,-1.2)},
  d(t,d,tAwake){const on=ease(t/.12);const pul=.72+.28*Math.sin(t*13);scrM.color.set('#ff5d6c').multiplyScalar(on*(.75+.25*pul));glow.intensity=13*on*pul;hp.rotation.z=Math.sin(t*70)*.05*on*(t%0.8<.42?1:0);p.userData.open(t>tAwake);const j=t>tAwake?Math.sin((t-tAwake)*9)*Math.exp(-(t-tAwake)*4)*.2:0;p.position.y=1.98+Math.max(0,j)*1.4;bl.scale.y=1;const k=ease(t/d);cam.position.set(2.3-.5*k,5.4-.3*k,10.6-1.1*k);cam.lookAt(.62,2.75,-2.1)}}}

export function thief(R){const s=new THREE.Scene();s.background=new THREE.Color('#0b0a12');envOf(R,s,.07);const hood=clay('#2b3040'),wall=clay('#3a2a48');
 s.add(mesh(box(16,10,.3),wall,[0,3,-4]),mesh(box(16,.3,12),clay('#241d2c'),[0,-2.2,0]));
 // rak belakang dengan kartu-kartu KTP contoh ditempel
 const kt=cv(512,322,(g,w)=>ktp(g,0,0,w));for(let i=0;i<9;i++){const x=(i%3-1)*2.15+(i>5?.2:-.1),y=5.5-Math.floor(i/3)*1.45;const m=mesh(new THREE.PlaneGeometry(1.6,1.0),new THREE.MeshStandardMaterial({map:kt,roughness:.8,transparent:true}),[x,y,-3.8],[1,1,1],[0,0,[.06,-.05,.03,-.04,.07,-.06,.05,-.03,.04][i]]);s.add(m,mesh(ball(.07),clay('#e0303f'),[x,y+.46,-3.76]))}
 const B=new THREE.Group();s.add(B);const torso=new THREE.Group();B.add(torso);torso.add(mesh(ball(1),hood,[0,-.2,0],[1.65,1.5,1.05]));const H=new THREE.Group();H.position.set(0,1.75,.05);B.add(H);H.add(mesh(ball(.98),hood,[0,0,-.08],[1,1.08,1]));H.add(mesh(new THREE.TorusGeometry(.66,.17,20,60),clay('#363d50'),[0,-.04,.62],[1,1.14,1]));H.add(mesh(ball(.68),clay('#07070b',{roughness:1,clearcoat:0}),[0,-.04,.5],[1,1.12,.72]));
 const ey=[];for(const x of[-.23,.23]){const e=mesh(ball(.095),new THREE.MeshBasicMaterial({color:'#eafff0'}),[x,.05,1.0],[1,1,.4]);H.add(e);ey.push(e)}
 for(const x of[-.2,.2])torso.add(mesh(new THREE.CapsuleGeometry(.03,.5,6,10),clay('#f5f2ea'),[x,.62,.98],[1,1,1],[-.25,0,0]));
 const arm=x=>{const g=new THREE.Group();g.add(mesh(new THREE.CapsuleGeometry(.36,1.1,10,24),hood,[x*1.35,-.35,.55],[1,1,1],[-1.0,0,x*.38]));g.add(mesh(ball(.3),clay('#c98d66'),[x*.62,-.02,1.32],[1,.9,1]));return g};B.add(arm(-1),arm(1));
 const hp=new THREE.Group();hp.add(mesh(box(1.02,1.9,.12,.1),clay('#10151c',{roughness:.25})));hp.add(mesh(ball(.09),clay('#2d3642'),[-.3,.7,-.07],[1,1,.4]));
 // layar: form pinjaman pakai foto KTP
 let st=-1;const c=document.createElement('canvas');c.width=640;c.height=1220;const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;
 const draw=n=>{if(n===st)return;st=n;const g=c.getContext('2d');rr(g,0,0,640,1220,0,'#f5f2ea');rr(g,0,0,640,150,0,'#0b0f14');g.fillStyle='#f5f2ea';g.font='700 52px "PC Head"';g.fillText('Ajukan pinjaman',40,98);g.fillStyle='#5b6470';g.font='600 34px "PC Body"';g.fillText('Foto KTP',40,215);
  if(n>=1)ktp(g,40,240,560);else{g.strokeStyle='#8b95a3';g.setLineDash([18,14]);g.lineWidth=5;g.strokeRect(42,242,556,350);g.setLineDash([])}
  g.fillStyle='#5b6470';g.fillText('Atas nama',190,680);rr(g,40,705,560,96,18,'#e2ddd0');g.fillStyle='#0b0f14';g.font='700 46px "PC Head"';if(n>=1)g.fillText('NAMA LO',190,770);
  rr(g,40,880,560,140,30,n>=2?'#ff4d5e':'#0b0f14');g.fillStyle='#fff';g.font='700 56px "PC Head"';g.textAlign='center';g.fillText(n>=2?'DISETUJUI':'Ajukan',320,968);g.textAlign='left';tx.needsUpdate=true};
 const scr=mesh(new THREE.PlaneGeometry(.92,1.75),new THREE.MeshBasicMaterial({map:tx,toneMapped:false}),[0,0,.068]);const flip=new THREE.Group();hp.add(scr);flip.add(hp);hp.rotation.y=Math.PI;flip.position.set(0,.18,1.62);flip.rotation.x=.42;B.add(flip);
 const up=new THREE.PointLight('#bfe6ff',11,6,1.5);up.position.set(0,.75,1.35);B.add(up);const rim=new THREE.SpotLight('#ff4d7a',90,18,.7,.7,1.6);rim.position.set(5,6,-2.4);rim.target=B;s.add(rim);const k=new THREE.DirectionalLight('#8d8bff',.95);k.position.set(-4,6,6);k.castShadow=true;k.shadow.mapSize.set(1024,1024);Object.assign(k.shadow.camera,{left:-6,right:6,top:7,bottom:-5});k.shadow.radius=6;s.add(k,new THREE.HemisphereLight('#6a6cff','#140a18',.35));
 const cam=new THREE.PerspectiveCamera(34,9/16,.1,60);
 return{s,cam,front(t,d){draw(0);H.visible=torso.visible=true;const q=ease(t/d);H.rotation.set(.16,Math.sin(t*1.4)*.1,0);const bl=t>.62&&t<.74?.12:1;ey.forEach(e=>e.scale.y=bl);cam.position.set(-1.5+1.0*q,1.9,9.6-1.5*q);cam.lookAt(0,1.75,0)},
  over(t,d,t1,t2){H.visible=torso.visible=false;draw(t<t1?0:t<t2?1:2);H.rotation.set(.22,-.1,0);const q=ease(t/d);const hit=t>t2?Math.exp(-(t-t2)*7)*.05:0;cam.position.set(.55-.4*q,2.15-.1*q+hit,-2.75+.5*q);cam.lookAt(0,.13,1.62)}}}
