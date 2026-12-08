// node render.mjs stills 0.5,5,14 out_dir   |   node render.mjs video out.mp4 [f0] [f1]
import { createRequire } from 'node:module'; const { chromium } = createRequire(import.meta.url)('playwright');
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { spawn } from 'node:child_process';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const types = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.woff2': 'font/woff2', '.ttf': 'font/ttf', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg' };
const server = http.createServer((req, res) => {
  const p = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]));
  fs.readFile(p, (e, d) => { if (e) { res.writeHead(404); res.end(); return; } res.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); res.end(d); });
}).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') console.log('[page]', m.text()); });
await page.goto(`http://localhost:${server.address().port}/engine/index.html`);
await page.waitForFunction(() => window.ready === true, null, { timeout: 300000 });
const [mode, a, b] = process.argv.slice(2);
const shot = (type) => page.screenshot({ type, ...(type === 'jpeg' ? { quality: 92 } : {}) });
if (mode === 'stills') {
  fs.mkdirSync(b, { recursive: true });
  for (const t of a.split(',').map(Number)) { const t0 = Date.now(); await page.evaluate((t) => renderAt(t), t); fs.writeFileSync(path.join(b, `t_${t.toFixed(2).padStart(5, '0')}.jpg`), await shot('jpeg')); console.log('still', t, Date.now() - t0, 'ms'); }
} else {
  const fps = 30, dur = await page.evaluate(() => window.DURATION), n = Math.round(dur * fps);
  const f0 = +(b || 0), f1 = Math.min(n, +(process.argv[5] || n));
  const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', a], { stdio: ['pipe', 'inherit', 'inherit'] });
  const T0 = Date.now();
  for (let f = f0; f < f1; f++) {
    await page.evaluate((t) => renderAt(t), f / fps);
    const buf = await shot('jpeg'); if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r));
    if (f % 30 === 0) console.log(`frame ${f}/${f1} ${((Date.now() - T0) / (f - f0 + 1)).toFixed(0)} ms/frame`);
  }
  ff.stdin.end(); await new Promise((r) => ff.on('close', r));
}
await browser.close(); server.close();
