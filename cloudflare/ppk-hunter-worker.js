// Worker "ppk-hunter": só ppkhunter.ligadomarketing.com (site da PPK Hunter e páginas do Erarca).
// Separado do "liga-home" de propósito: mexer aqui não afeta o site da Liga.
// Lê a pasta ppkhunter-site/ do main deste repositório (público). Não recebe nem guarda dados.
// Os arquivos são gerados no projeto da PPK Hunter. Teste: node cloudflare/teste-ppk-hunter.js
const BASE = 'https://raw.githubusercontent.com/ighormiranda/posts-instagram/main/ppkhunter-site/';
const TIPOS = {
  html: 'text/html; charset=utf-8', xml: 'application/xml; charset=utf-8', txt: 'text/plain; charset=utf-8', webp: 'image/webp', svg: 'image/svg+xml',
  png: 'image/png', jpg: 'image/jpeg', ico: 'image/x-icon', woff2: 'font/woff2', mp4: 'video/mp4',
};
const CURTO = new Set(['html', 'xml', 'txt']);
const SEGURANCA = {
  'x-content-type-options': 'nosniff',
  'referrer-policy': 'strict-origin-when-cross-origin',
  'strict-transport-security': 'max-age=31536000',
  'permissions-policy': 'camera=(), microphone=(), geolocation=()',
  'content-security-policy': "frame-ancestors 'self'",
};
const resposta = (corpo, status, tipo, cache, extra = {}) => new Response(corpo, { status, headers: { ...SEGURANCA, 'content-type': tipo, 'cache-control': cache, ...extra } });
const aviso = (status, texto) => resposta(`<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><meta name="robots" content="noindex"><title>PPK Hunter</title><body style="background:#000;color:#fcf6ec;font:20px/1.5 system-ui;padding:14vh 24px"><h1>${texto}</h1><p><a style="color:#ff4a40" href="/">PPK Hunter</a></p>`, status, TIPOS.html, 'no-store');

async function serve(req) {
  const url = new URL(req.url);
  if (req.method !== 'GET' && req.method !== 'HEAD') return aviso(405, 'Só leitura. Read only.');
  let p;
  try { p = decodeURIComponent(url.pathname).replace(/^\/+/, ''); } catch { return aviso(404, 'Página não encontrada. Page not found.'); }
  if (p.includes('..') || p.includes('\\')) return aviso(404, 'Página não encontrada. Page not found.');
  if (p === '' || p.endsWith('/')) p += 'index.html';
  else if (!/\.[a-z0-9]+$/i.test(p)) return Response.redirect(url.origin + '/' + encodeURI(p) + '/' + url.search, 301);
  const ext = p.split('.').pop().toLowerCase(), pedaco = ext === 'mp4' && req.headers.get('range');
  const r = await fetch(BASE + encodeURI(p), { headers: pedaco ? { range: pedaco } : {}, cf: { cacheEverything: true, cacheTtlByStatus: { '200-299': 300, 404: 60, '500-599': 0 } } });
  if (r.status === 404) return aviso(404, 'Página não encontrada. Page not found.');
  if (!r.ok) return aviso(503, 'O site já volta. Back in a minute.');
  const extra = {};
  if (ext === 'mp4') {
    extra['accept-ranges'] = 'bytes';
    for (const h of ['content-range', 'content-length']) if (r.headers.get(h)) extra[h] = r.headers.get(h);
  }
  return resposta(r.body, r.status, TIPOS[ext] || 'application/octet-stream', CURTO.has(ext) ? 'public, max-age=300' : 'public, max-age=604800, stale-while-revalidate=86400', extra);
}

export default { fetch: req => serve(req).catch(() => aviso(503, 'O site já volta. Back in a minute.')) };
