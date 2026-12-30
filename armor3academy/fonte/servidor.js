// Abre o site em http://localhost:8080 e refaz a prévia a cada mudança em src/ ou publico/.
const http = require('http'), fs = require('fs'), path = require('path');
const { spawnSync } = require('child_process');
const DIST = path.join(__dirname, 'dist'), PORTA = process.env.PORT || 8080;
const TIPOS = { '.html': 'text/html; charset=utf-8', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.xml': 'application/xml', '.txt': 'text/plain' };
const gerar = () => spawnSync(process.execPath, [path.join(__dirname, 'build.js')], { stdio: 'inherit' });
gerar();
let espera;
for (const d of ['src', 'publico']) fs.watch(path.join(__dirname, d), { recursive: true }, () => { clearTimeout(espera); espera = setTimeout(gerar, 200); });
http.createServer((req, res) => {
  let f = path.join(DIST, path.normalize(decodeURIComponent(req.url.split('?')[0])));
  if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
  const achou = f.startsWith(DIST) && fs.existsSync(f);
  if (!achou) f = path.join(DIST, '404.html');
  res.writeHead(achou ? 200 : 404, { 'Content-Type': TIPOS[path.extname(f)] || 'application/octet-stream' });
  res.end(fs.readFileSync(f));
}).listen(PORTA, '127.0.0.1', () => console.log('http://localhost:' + PORTA));
