const { chromium } = require('playwright'); const fs = require('fs'); const http = require('http'); const path = require('path');
const root = __dirname; const types = { '.html': 'text/html', '.js': 'text/javascript', '.ttf': 'font/ttf' };
const server = http.createServer((q, r) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0]));
  if (!p.startsWith(root) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); });
(async () => {
  const tl = JSON.parse(fs.readFileSync('timeline.json')); await new Promise(r => server.listen(0, '127.0.0.1', r));
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-proxy-server'] });
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.goto(`http://127.0.0.1:${server.address().port}/scene.html`); await pg.waitForFunction('window.ready === true');
  await pg.evaluate(t => window.setup(t), tl);
  for (const t of process.argv.slice(2)) {
    await pg.evaluate(x => { window.renderAt(x); document.getElementById('cap').textContent = ''; }, Number(t));
    fs.writeFileSync(`prev/thumb_${t}.png`, await pg.screenshot({ type: 'png' }));
  }
  await b.close(); server.close();
})();
