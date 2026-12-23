// Worker "liga-home": ligadomarketing.com, www e superagentes.ligadomarketing.com.
// Lê os arquivos do main deste repositório (público) e serve com o tipo certo.
// Também recebe os pedidos de contato do diagnóstico (POST /api/contato) e cria o contato na HighLevel.
//
// Segredos (Cloudflare > Workers > liga-home > Configurações > Variáveis e segredos). NUNCA no código:
//   GHL_TOKEN     token de integração privada da subconta Liga (contacts.readonly e contacts.write)
//   GHL_LOCATION  id da subconta
// Sem os dois, o formulário não aparece no site e /api/contato responde 503. O resto funciona igual.
//
// Teste: node cloudflare/teste-worker.js
// Voltar: Implantações > versão anterior.
const REPO = 'https://raw.githubusercontent.com/ighormiranda/posts-instagram/main/';
const PASTAS = { 'ligadomarketing.com': 'liga-site', 'superagentes.ligadomarketing.com': 'superagentes-site' };
const TIPOS = {
  html: 'text/html; charset=utf-8', css: 'text/css; charset=utf-8', js: 'text/javascript; charset=utf-8', json: 'application/json; charset=utf-8',
  xml: 'application/xml; charset=utf-8', txt: 'text/plain; charset=utf-8', webp: 'image/webp', svg: 'image/svg+xml', png: 'image/png', jpg: 'image/jpeg',
  ico: 'image/x-icon', woff2: 'font/woff2', mp4: 'video/mp4', pdf: 'application/pdf',
};
const CURTO = new Set(['html', 'xml', 'txt', 'json']);
const SEGURANCA = {
  'x-content-type-options': 'nosniff',
  'referrer-policy': 'strict-origin-when-cross-origin',
  'strict-transport-security': 'max-age=31536000',
  'permissions-policy': 'camera=(), microphone=(), geolocation=()',
  'content-security-policy': "frame-ancestors 'self' https://*.ligadomarketing.com",
};

addEventListener('fetch', e => e.respondWith(handle(e.request, e).catch(() => foraDoAr())));

const contatoLigado = () => typeof GHL_TOKEN === 'string' && GHL_TOKEN && typeof GHL_LOCATION === 'string' && GHL_LOCATION;
const resposta = (corpo, status, tipo, cache) => new Response(corpo, { status, headers: { ...SEGURANCA, 'content-type': tipo, 'cache-control': cache } });
const json = (o, status = 200) => resposta(JSON.stringify(o), status, TIPOS.json, 'no-store');
const foraDoAr = () => resposta('<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Já voltamos | Liga do Marketing</title><body style="background:#07050B;color:#fff;font:18px/1.5 system-ui;padding:12vh 24px"><h1>O site já volta</h1><p>Recarregue em um minuto ou <a style="color:#E3E62A" href="https://wa.me/5521998867022">chame a Liga no WhatsApp</a>.</p>', 503, TIPOS.html, 'no-store');
const busca = caminho => fetch(REPO + caminho, { cf: { cacheEverything: true, cacheTtlByStatus: { '200-299': 300, 404: 60, '500-599': 0 } } });

async function handle(req, ev) {
  const url = new URL(req.url);
  if (url.hostname.startsWith('www.')) { url.hostname = url.hostname.slice(4); return Response.redirect(url.toString(), 301); }
  if (url.pathname === '/api/contato') return contato(req, url);
  if (req.method !== 'GET' && req.method !== 'HEAD') return json({ erro: 'metodo' }, 405);

  let p;
  try { p = decodeURIComponent(url.pathname).replace(/^\/+/, ''); } catch { return naoAchei(); }
  if (p.includes('..') || p.includes('\\')) return naoAchei();
  if (p === '' || p.endsWith('/')) p += 'index.html';
  else if (!/\.[a-z0-9]+$/i.test(p)) return Response.redirect(url.origin + '/' + encodeURI(p) + '/' + url.search, 301);

  const r = await busca((PASTAS[url.hostname] || 'liga-site') + '/' + p);
  if (r.status === 404) return naoAchei();
  if (!r.ok) return foraDoAr();
  const ext = p.split('.').pop().toLowerCase();
  let corpo = r.body;
  if (ext === 'html' && contatoLigado()) corpo = (await r.text()).replace('window.__PATHMODE=1', "window.__PATHMODE=1;window.__API='/api/contato'");
  return resposta(corpo, 200, TIPOS[ext] || 'application/octet-stream', CURTO.has(ext) ? 'public, max-age=300' : 'public, max-age=604800, stale-while-revalidate=86400');
}

async function naoAchei() {
  const r = await busca('liga-site/404.html');
  return r.ok ? resposta(r.body, 404, TIPOS.html, 'public, max-age=60') : resposta('Página não encontrada', 404, TIPOS.txt, 'no-store');
}

/* ---------- pedido de contato ---------- */
const HEROIS = { 'mare-alta': 'Maré Alta (mídia social)', 'barao-do-roi': 'Barão do ROI (anúncios)', 'shine-e-shadow': 'Shine e Shadow (Google e IAs)' };
const limpo = (v, n) => String(v ?? '').replace(/[\u0000-\u001f<>]/g, ' ').replace(/\s+/g, ' ').trim().slice(0, n);

// 10 ou 11 dígitos = Brasil com DDD; 12 ou 13 só valem se começarem com 55
function telefone(v) {
  const d = String(v ?? '').replace(/\D/g, '');
  const br = /^55\d{10,11}$/.test(d) ? d.slice(2) : d;
  return /^[1-9][1-9](9\d{8}|[2-5]\d{7})$/.test(br) ? '+55' + br : null;
}

async function ghl(metodo, caminho, corpo) {
  const r = await fetch('https://services.leadconnectorhq.com' + caminho, {
    method: metodo,
    headers: { authorization: 'Bearer ' + GHL_TOKEN, version: '2021-07-28', accept: 'application/json', 'content-type': 'application/json' },
    body: corpo ? JSON.stringify(corpo) : undefined,
  });
  if (!r.ok) throw new Error('HighLevel ' + r.status + ' em ' + metodo + ' ' + caminho.split('?')[0]);
  return r.json();
}

// no máximo 5 pedidos por IP a cada 10 minutos (contado por região da Cloudflare)
async function passouDoLimite(req) {
  const chave = new Request('https://limite.interno/' + encodeURIComponent(req.headers.get('cf-connecting-ip') || 'sem-ip'));
  const antes = await caches.default.match(chave);
  const n = antes ? Number(await antes.text()) + 1 : 1;
  if (n > 5) return true;
  await caches.default.put(chave, new Response(String(n), { headers: { 'cache-control': 'max-age=600' } }));
  return false;
}

async function contato(req, url) {
  if (req.method !== 'POST') return json({ erro: 'metodo' }, 405);
  if (!contatoLigado()) return json({ erro: 'desligado' }, 503);
  if (req.headers.get('origin') !== url.origin) return json({ erro: 'origem' }, 403);
  const bruto = await req.text();
  if (bruto.length > 4000) return json({ erro: 'tamanho' }, 413);
  let d;
  try { d = JSON.parse(bruto); } catch { return json({ erro: 'formato' }, 400); }
  if (!d || typeof d !== 'object') return json({ erro: 'formato' }, 400);
  // robô: preencheu o campo escondido ou enviou rápido demais. Responde ok e não grava.
  if (d.site || !(Number(d.ms) >= 1500)) return json({ ok: true });
  const nome = limpo(d.nome, 80), tel = telefone(d.whatsapp);
  if (nome.length < 2 || !tel || d.aceite !== true) return json({ erro: 'dados' }, 422);
  if (await passouDoLimite(req)) return json({ erro: 'limite' }, 429);

  const heroi = Object.hasOwn(HEROIS, d.heroi) ? d.heroi : null, resp = d.respostas || {}, utm = d.utm || {};
  const nota = ['Pediu contato pelo diagnóstico do site.', 'Nome informado: ' + nome,
    'Situação: ' + limpo(resp.dor, 160), 'Instagram hoje: ' + limpo(resp.perfil, 80), 'O que mais pesa: ' + limpo(resp.pressa, 80),
    'Herói indicado: ' + (heroi ? HEROIS[heroi] : 'nenhum'), 'Aceitou ser chamado no WhatsApp: sim, em ' + new Date().toISOString(),
    'Origem: ' + (['utm_source', 'utm_medium', 'utm_campaign', 'utm_content'].map(k => limpo(utm[k], 120)).filter(Boolean).join(' / ') || 'direto')].join('\n');
  const tags = ['site-diagnostico', ...(heroi ? ['interesse-' + heroi] : [])];
  try {
    // quem já é contato não tem nome nem etiquetas trocados: só ganha as novas e a nota
    const achado = await ghl('GET', '/contacts/search/duplicate?locationId=' + encodeURIComponent(GHL_LOCATION) + '&number=' + encodeURIComponent(tel));
    let id = achado.contact && achado.contact.id;
    if (id) await ghl('POST', `/contacts/${id}/tags`, { tags });
    else id = (await ghl('POST', '/contacts/', { locationId: GHL_LOCATION, name: nome, phone: tel, source: 'Site: diagnóstico', tags })).contact.id;
    await ghl('POST', `/contacts/${id}/notes`, { body: nota }).catch(e => console.error(e.message));
    return json({ ok: true });
  } catch (e) {
    console.error(e.message);
    return json({ erro: 'crm' }, 502);
  }
}
