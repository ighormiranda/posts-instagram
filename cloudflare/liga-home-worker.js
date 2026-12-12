// Worker "liga-home" (ligadomarketing.com e www) — versão do site novo do time de heróis.
// Também serve superagentes.ligadomarketing.com (página de vendas) a partir de superagentes-site/.
// Lê os arquivos de liga-site/ deste repositório (público) e serve com o tipo certo.
// Voltar ao site antigo: trocar PASTA para 'liga-antigo' (só index.html) ou colar a versão anterior do Worker.
const REPO = 'https://raw.githubusercontent.com/ighormiranda/posts-instagram/main/';
const PASTAS = { 'ligadomarketing.com': 'liga-site', 'superagentes.ligadomarketing.com': 'superagentes-site' };
const TIPOS = { html: 'text/html; charset=utf-8', webp: 'image/webp', svg: 'image/svg+xml', xml: 'application/xml; charset=utf-8', txt: 'text/plain; charset=utf-8', png: 'image/png', jpg: 'image/jpeg', ico: 'image/x-icon' };

export default {
  async fetch(req) {
    const url = new URL(req.url);
    if (url.hostname.startsWith('www.')) { url.hostname = url.hostname.slice(4); return Response.redirect(url.toString(), 301); }
    const PASTA = PASTAS[url.hostname] || 'liga-site';
    let p = decodeURIComponent(url.pathname).replace(/^\/+/, '');
    if (p.includes('..')) return Response.redirect(url.origin + '/', 301);
    if (p === '' || p.endsWith('/')) p += 'index.html';
    else if (!/\.[a-z0-9]+$/i.test(p)) return Response.redirect(url.origin + '/' + p + '/' + url.search, 301);
    const r = await fetch(REPO + PASTA + '/' + p, { cf: { cacheTtl: 300, cacheEverything: true } });
    if (!r.ok) return Response.redirect(url.origin + '/', 302);
    const ext = p.split('.').pop().toLowerCase();
    const h = new Headers();
    h.set('content-type', TIPOS[ext] || 'application/octet-stream');
    h.set('cache-control', ext === 'html' || ext === 'xml' || ext === 'txt' ? 'public, max-age=300' : 'public, max-age=86400');
    h.set('x-content-type-options', 'nosniff');
    return new Response(r.body, { status: 200, headers: h });
  }
};
