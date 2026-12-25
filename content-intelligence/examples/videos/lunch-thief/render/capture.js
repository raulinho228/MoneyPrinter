// node capture.js TIMELINE OUT.mp4            (FSTART/FEND = frame range)
// node capture.js TIMELINE PREFIX --preview t1 t2 ...  |  --cuts : one frame from every shot
const { chromium } = require('playwright'); const fs = require('fs'), http = require('http'), path = require('path'); const { spawn } = require('child_process');
const root = __dirname, types = { '.html': 'text/html', '.js': 'text/javascript', '.ttf': 'font/ttf' };
const server = http.createServer((q, r) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (!p.startsWith(root) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); });
(async () => {
  const [tlp, out, mode, ...ts] = process.argv.slice(2), tl = JSON.parse(fs.readFileSync(tlp)); await new Promise(r => server.listen(0, '127.0.0.1', r));
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-proxy-server'] }); const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  pg.on('console', m => { if (m.type() === 'error' && !/404/.test(m.text())) console.log('page:', m.text()); }); pg.on('pageerror', e => console.log('pageerror:', e.message));
  await pg.goto(`http://127.0.0.1:${server.address().port}/scene.html`); await pg.waitForFunction('window.ready===true', null, { timeout: 90000 }); const cuts = await pg.evaluate(t => window.setup(t), tl);
  const shoot = async t => { await pg.evaluate(x => window.renderAt(x), t); return pg.screenshot({ type: 'jpeg', quality: 93 }); };
  if (mode) { const part = Number(process.env.PART || 0), of = Number(process.env.OF || 1); const list = (mode === '--cuts' ? cuts.map(c => c[1] + (c[2] - c[1]) * 0.6) : ts.map(Number)).filter((_, i) => i % of === part);
    const t0 = Date.now(); for (const s of list) fs.writeFileSync(`${out}_${s.toFixed(2).padStart(5, '0')}.jpg`, await shoot(s)); console.log(list.length, 'frames', ((Date.now() - t0) / list.length).toFixed(0), 'ms each'); }
  else { const n = Math.ceil(tl.duration * 30), a = Number(process.env.FSTART || 0), e = Math.min(n, Number(process.env.FEND || n)); const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = a; i < e; i++) { const f = await shoot(i / 30); if (!ff.stdin.write(f)) await new Promise(r => ff.stdin.once('drain', r)); if ((i - a) % 60 === 0) console.log(i, e); } ff.stdin.end(); await new Promise(r => ff.on('close', r)); console.log('done', out); }
  await b.close(); server.close();
})();
