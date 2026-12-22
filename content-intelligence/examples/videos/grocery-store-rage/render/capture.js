// Usage: node capture.js TIMELINE.json OUT(.mp4 | prefix for --preview) [--preview t1 t2 ...]
const { chromium } = require('playwright');
const fs = require('fs');
const { spawn } = require('child_process');
const http = require('http');
const path = require('path');

const root = __dirname;
const types = { '.html': 'text/html', '.js': 'text/javascript', '.ttf': 'font/ttf', '.json': 'application/json' };
const server = http.createServer((req, res) => {
  const p = path.join(root, decodeURIComponent(req.url.split('?')[0]));
  if (!p.startsWith(root) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': types[path.extname(p)] || 'application/octet-stream' });
  fs.createReadStream(p).pipe(res);
});

(async () => {
  const [tlPath, out, ...rest] = process.argv.slice(2);
  const tl = JSON.parse(fs.readFileSync(tlPath, 'utf8'));
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const port = server.address().port;
  const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-proxy-server'] });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  page.on('console', m => { if (m.type() === 'error') console.log('page:', m.text()); });
  page.on('pageerror', e => console.log('pageerror:', e.message));
  await page.goto(`http://127.0.0.1:${port}/scene.html`);
  await page.waitForFunction('window.ready === true', null, { timeout: 60000 });
  await page.evaluate(t => window.setup(t), tl);
  const shoot = async (t) => { await page.evaluate(x => window.renderAt(x), t); return page.screenshot({ type: 'jpeg', quality: 92 }); };
  if (rest[0] === '--preview') {
    for (const s of rest.slice(1)) { const t0 = Date.now(); fs.writeFileSync(`${out}_${Number(s).toFixed(2)}.jpg`, await shoot(Number(s))); console.log(s, Date.now() - t0, 'ms'); }
  } else {
    const fps = 30, n = Math.ceil(tl.duration * fps);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    const f0 = Number(process.env.FSTART || 0), f1 = Number(process.env.FEND || n);
    for (let i = f0; i < f1; i++) {
      const buf = await shoot(i / fps);
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (i % 120 === 0) console.log(`frame ${i}/${n}`);
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
    console.log('done', out);
  }
  await browser.close(); server.close();
})();
