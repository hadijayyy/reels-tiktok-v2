// Frame-exact renderer. Serves the project folder in-process, drives engine/index.html with Playwright (swiftshader).
//   node render.mjs stills eps1 2.5,10,21 out/check [n=4]       -> out/check/t_<t>.jpg
//   node render.mjs video  eps1 out/p0.mp4 <f0> <f1> [n=4]       -> frames [f0, f1) at 30 fps, H.264 (no audio)
//   node render.mjs info   eps1                                  -> prints DUR and the sound events (JSON) to events.json
import { createRequire } from 'module';
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { spawn } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const { chromium } = createRequire(import.meta.url)('playwright');
const HERE = path.dirname(fileURLToPath(import.meta.url)), ROOT = path.resolve(HERE, '..');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2', '.json': 'application/json', '.ttf': 'font/ttf' };
const server = http.createServer((req, res) => {
  const f = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]));
  if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res);
}).listen(0, '127.0.0.1');
await new Promise(ok => server.once('listening', ok));
const [mode, eps, a, b, c, d] = process.argv.slice(2);
const n = mode === 'stills' ? (b && !isNaN(+b) ? +b : (c || 4)) : (mode === 'video' ? (d || 4) : 1);
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
page.on('pageerror', e => console.log('PAGE ERR', e.message));
page.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text().slice(0, 300)); });
await page.goto(`http://127.0.0.1:${server.address().port}/engine/index.html?eps=${eps}&n=${n}`);
await page.waitForFunction(() => window.READY === true, null, { timeout: 240000 }).catch(e => { console.log('READY timeout'); process.exit(1); });
const DUR = await page.evaluate(() => window.DUR);
const shot = async (t, file, type = 'jpeg') => { await page.evaluate(t => window.render(t), t); return page.screenshot({ path: file, type, ...(type === 'jpeg' ? { quality: 88 } : {}) }); };

if (mode === 'info') {
  const EV = await page.evaluate(() => window.EV);
  fs.writeFileSync(path.join(ROOT, eps, 'audio', 'events.json'), JSON.stringify({ dur: DUR, ev: EV.sort((x, y) => x.t - y.t) }, null, 1));
  console.log('DUR', DUR.toFixed(2), 'events', EV.length);
} else if (mode === 'stills') {
  const out = path.resolve(HERE, b && isNaN(+b) ? b : 'out/check'); fs.mkdirSync(out, { recursive: true });
  for (const t of a.split(',').map(Number)) { await shot(t, path.join(out, `t_${t.toFixed(2)}.jpg`)); console.log('still', t); }
} else if (mode === 'video') {
  const out = path.resolve(HERE, a), f0 = +b, f1 = Math.min(+c, Math.ceil(DUR * 30)); fs.mkdirSync(path.dirname(out), { recursive: true });
  const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const t0 = Date.now();
  for (let f = f0; f < f1; f++) {
    const buf = await shot(f / 30, undefined, 'png'); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if ((f - f0) % 60 === 0) console.log(`frame ${f}/${f1} ${((Date.now() - t0) / 1000 / Math.max(1, f - f0)).toFixed(2)} s/frame`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
}
await browser.close(); server.close();
