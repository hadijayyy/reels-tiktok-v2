// node shot.mjs name1 name2 ... -> out/<name>.png (1080x1920). Serves this folder in-process.
import { createRequire } from 'module';
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const { chromium } = createRequire(import.meta.url)('playwright');
const root = path.dirname(fileURLToPath(import.meta.url));
const types = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2', '.json': 'application/json' };
const server = http.createServer((req, res) => {
  const f = path.join(root, decodeURIComponent(req.url.split('?')[0]));
  if (!f.startsWith(root) || !fs.existsSync(f)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res);
}).listen(0, '127.0.0.1');
await new Promise((ok) => server.once('listening', ok));
const port = server.address().port;
fs.mkdirSync(path.join(root, 'out'), { recursive: true });
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
for (const n of process.argv.slice(2)) {
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  page.on("pageerror", (e) => console.log(n, "ERR", e.message)); page.on("console", (m) => console.log(n, "LOG", m.text().slice(0, 200)));
  await page.goto(`http://127.0.0.1:${port}/${n}.html`);
  await page.waitForFunction(() => window.READY === true, null, { timeout: 300000 });
  await page.screenshot({ path: path.join(root, 'out', `${n}.png`) }); console.log('ok', n); await page.close();
}
await browser.close(); server.close();
