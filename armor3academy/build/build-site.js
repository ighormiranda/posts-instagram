// Builds the Armor 3 Academy site for the official domain (armor3academy.org):
// one real page per route and language (English at the root, /es/ and /pt/),
// local assets, sitemap and robots. Usage:
//   node build-site.js [--index] [--endpoint=https://...]
// --index removes noindex (only after Diogo approves the texts).
// --endpoint sets where the forms are sent.
const fs = require('fs'), path = require('path'), http = require('http');
let pw; try { pw = require('playwright'); } catch (e) { pw = require('/opt/node-tools/node_modules/playwright'); }
const ROOT = path.resolve(__dirname, '..'), REPO = path.resolve(ROOT, '..');
const OUT = path.join(REPO, 'armor3academy-site');
const args = process.argv.slice(2), INDEX = args.includes('--index') || args.includes('--launch');
// --launch = --index + forms to contact@armor3academy.org (FormSubmit; the first submission asks that inbox to confirm once).
const LAUNCH = args.includes('--launch');
const EP = (args.find(a => a.startsWith('--endpoint=')) || '').split('=').slice(1).join('=') || (LAUNCH ? 'https://formsubmit.co/ajax/contact@armor3academy.org' : '');
const RAW = 'https://raw.githubusercontent.com/ighormiranda/posts-instagram/main/';
const ORIGIN = 'https://www.armor3academy.org';

fs.rmSync(OUT, { recursive: true, force: true });
fs.mkdirSync(path.join(OUT, 'assets/fonts'), { recursive: true });
fs.mkdirSync(path.join(OUT, 'assets/people'), { recursive: true });
fs.mkdirSync(path.join(OUT, 'assets/brand'), { recursive: true });
for (const f of fs.readdirSync(path.join(REPO, 'armor3-brand'))) if (/academy|wordmark-academy/.test(f)) fs.copyFileSync(path.join(REPO, 'armor3-brand', f), path.join(OUT, 'assets/brand', f));
for (const f of ['manrope.woff2', 'inter.woff2']) fs.copyFileSync(path.join(REPO, 'armor3-fonts', f), path.join(OUT, 'assets/fonts', f));
for (const f of fs.readdirSync(path.join(ROOT, 'people'))) fs.copyFileSync(path.join(ROOT, 'people', f), path.join(OUT, 'assets/people', f));
fs.copyFileSync(path.join(ROOT, 'og2.jpg'), path.join(OUT, 'assets/og.jpg'));

let tpl = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8')
  .split(RAW + 'armor3-fonts/').join('/assets/fonts/')
  .split(RAW + 'armor3-brand/').join('/assets/brand/')
  .split(RAW + 'armor3academy/people/').join('/assets/people/')
  .split(RAW + 'armor3academy/og2.jpg').join(ORIGIN + '/assets/og.jpg')
  .replace('</head>', LAUNCH ? '<style>.draft{display:none}</style>\n</head>' : '</head>')
  .replace('<html lang="en">', '<html lang="en" data-paths="1"' + (LAUNCH ? ' data-live="1"' : '') + (EP ? ' data-form-endpoint="' + EP + '"' : '') + '>');
if (LAUNCH) {
  // Leave out articles on hold (hold:1) and pending author profiles, so they are not even in the page source.
  tpl = tpl.replace(/\{id:'[^']+',[^\n]*hold:1,[\s\S]*?\n(?=\{id:'|\];)/g, '');
  tpl = tpl.replace(/\nPEOPLE\.\w+=\{[^\n]*pending:1[^\n]*\};/g, '');
  tpl = tpl.replace(/\b(draft|legalDraft):'[^']*'/g, "$1:''");
  if (/hold:1|pending:1/.test(tpl)) throw new Error('held content left in the launch build');
}
if (INDEX) tpl = tpl.replace(/<meta name="robots"[^>]*>\n?/, '');

const srv = http.createServer((req, res) => {
  const u = decodeURIComponent(req.url.split('?')[0]);
  const f = path.join(OUT, u);
  if (u.startsWith('/assets/') && fs.existsSync(f)) { res.end(fs.readFileSync(f)); return; }
  res.setHeader('Content-Type', 'text/html; charset=utf-8'); res.end(tpl);
}).listen(8099);

(async () => {
  const b = await pw.chromium.launch(), p = await b.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://localhost:8099/');
  const paths = await p.evaluate(() => {
    const out = [];
    ['en', 'es', 'pt'].forEach(l => {
      R.forEach(r => out.push(href(r.id, l)));
      ART.forEach(a => out.push(artHref(a, l)));
      Object.keys(PEOPLE).filter(k => !PEOPLE[k].pending).forEach(k => out.push(personHref(PEOPLE[k], l)));
    });
    return out;
  });
  for (const u of paths) {
    await p.goto('http://localhost:8099' + u, { waitUntil: 'load' });
    await p.waitForTimeout(150);
    const html = await p.evaluate(() => {
      document.body.classList.remove('scrolled');
      document.querySelectorAll('.step.on').forEach(s => s.classList.remove('on'));
      return '<!DOCTYPE html>\n' + document.documentElement.outerHTML;
    });
    const dir = path.join(OUT, u); fs.mkdirSync(dir, { recursive: true });
    fs.writeFileSync(path.join(dir, 'index.html'), html);
  }
  fs.copyFileSync(path.join(OUT, 'index.html'), path.join(OUT, '404.html'));
  const today = new Date().toISOString().slice(0, 10);
  fs.writeFileSync(path.join(OUT, 'sitemap.xml'), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    paths.map(u => '  <url><loc>' + ORIGIN + u + '</loc><lastmod>' + today + '</lastmod></url>').join('\n') + '\n</urlset>\n');
  fs.writeFileSync(path.join(OUT, 'robots.txt'), INDEX ? 'User-agent: *\nAllow: /\nSitemap: ' + ORIGIN + '/sitemap.xml\n' : 'User-agent: *\nDisallow: /\n');
  console.log(paths.length + ' pages', INDEX ? 'indexable' : 'noindex (preview)', EP ? 'forms -> ' + EP : 'forms: preview only', 'errors', JSON.stringify(errs));
  await b.close(); srv.close();
})();
