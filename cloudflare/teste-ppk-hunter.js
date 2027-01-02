// Testa o Worker da PPK Hunter sem publicar; o GitHub é simulado. node cloudflare/teste-ppk-hunter.js
const fs = require('fs'), path = require('path'), assert = require('assert');
const pasta = path.join(__dirname, '..', 'ppkhunter-site');
let fora = false;
globalThis.fetch = async (u, o) => {
  if (fora) return new Response('x', { status: 500 });
  const f = path.join(pasta, decodeURI(u.split('/ppkhunter-site/')[1]));
  if (!fs.existsSync(f)) return new Response('404', { status: 404 });
  return new Response(fs.readFileSync(f), o.headers.range ? { status: 206, headers: { 'content-range': 'bytes 0-1/9' } } : {});
};
(async () => {
  const src = fs.readFileSync(path.join(__dirname, 'ppk-hunter-worker.js'), 'utf8');
  const w = (await import('data:text/javascript;base64,' + Buffer.from(src).toString('base64'))).default;
  const D = 'https://ppkhunter.ligadomarketing.com', pede = (u, o) => w.fetch(new Request(D + u, o));
  const vistos = new Set(), fila = ['/', '/robots.txt', '/sitemap.xml'];
  while (fila.length) { // segue todos os endereços internos do site e exige que existam
    const u = fila.pop(); if (vistos.has(u)) continue; vistos.add(u);
    const r = await pede(u); assert.equal(r.status, 200, u); assert(r.headers.get('strict-transport-security'));
    if (!r.headers.get('content-type').startsWith('text/html') && !u.endsWith('.xml')) continue;
    const h = await r.text(); assert(!/claude\.ai|<form(?![^>]*data-envio="\/inscrever")|<mark>/.test(h), 'sobra de prévia em ' + u);
    for (const m of h.matchAll(/(?:href|src|poster|content)=["']([^"'#]+)|url\(["']?([^"')#]+)|<loc>([^<]+)/g)) {
      const x = m[1] || m[2] || m[3]; if (/^(data:|mailto:)/.test(x) || (m[0].startsWith('content') && !x.startsWith(D))) continue;
      const a = new URL(x, D + u); if (a.origin === D) fila.push(a.pathname);
    }
  }
  assert.equal((await pede('/nao-existe/')).status, 404);
  assert.equal((await pede('/erarca')).headers.get('location'), D + '/erarca/');
  assert.equal((await pede('/', { method: 'POST' })).status, 405);
  const guardados = new Map(); let hoje = 0;
  const LISTA = { prepare: q => ({ bind: (...a) => ({ first: async () => ({ n: hoje }), run: async () => { if (!guardados.has(a[0])) guardados.set(a[0], a); } }) }) };
  const manda = async (d, o = D) => { const b = new URLSearchParams(d).toString(); return (await w.fetch(new Request(D + '/inscrever', { method: 'POST', body: b, headers: { origin: o, 'content-length': b.length, 'content-type': 'application/x-www-form-urlencoded' } }), { LISTA })).status; };
  assert.equal(await manda({ email: ' Ana@Exemplo.com ', idioma: 'en' }), 204); assert.equal(await manda({ email: 'ana@exemplo.com' }), 204);
  assert.deepEqual([guardados.size, guardados.get('ana@exemplo.com')[1]], [1, 'en']);
  for (const e of ['', 'ana', 'a@b', 'a b@c.com', 'x'.repeat(255) + '@c.com']) assert.equal(await manda({ email: e }), 400, e);
  assert.equal(await manda({ email: 'b@c.com' }, 'https://outro.com'), 400); assert.equal(await manda({ email: 'robo@c.com', site: 'x' }), 204);
  hoje = 2000; assert.equal(await manda({ email: 'c@c.com' }), 503); assert.equal(guardados.size, 1);
  assert.equal((await pede('/inscrever')).status, 405);
  const v = [...vistos].find(x => x.endsWith('.mp4'));
  if (v) { const r = await pede(v, { headers: { range: 'bytes=0-1' } }); assert.equal(r.status, 206); assert(r.headers.get('content-range')); }
  fora = true; assert.equal((await pede('/')).status, 503);
  console.log('ok', vistos.size, 'endereços conferidos');
})().catch(e => { console.error(e.message); process.exit(1); });
