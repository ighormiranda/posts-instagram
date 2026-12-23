// Testa o Worker sem publicar: GitHub e HighLevel são simulados. node cloudflare/teste-worker.js
const vm = require('vm'), fs = require('fs'), path = require('path'), assert = require('assert');
const raiz = path.join(__dirname, '..'), codigo = fs.readFileSync(path.join(__dirname, 'liga-home-worker.js'), 'utf8');

function monta({ segredo = true, existente = false, github = 200, crm = 200 } = {}) {
  const chamadas = [], cache = new Map();
  let ouvinte;
  const fetchFalso = async (u, o = {}) => {
    if (u.startsWith('https://raw.')) {
      if (github !== 200) return new Response('x', { status: github });
      const f = path.join(raiz, u.split('/main/')[1]);
      return fs.existsSync(f) ? new Response(fs.readFileSync(f)) : new Response('404', { status: 404 });
    }
    chamadas.push([o.method, u.replace('https://services.leadconnectorhq.com', ''), o.body && JSON.parse(o.body)]);
    if (crm !== 200) return new Response('{}', { status: crm });
    return Response.json(u.includes('duplicate') ? { contact: existente ? { id: 'velho' } : null } : { contact: { id: 'novo' } });
  };
  const ctx = { URL, Request, Response, Headers, Set, console: { error() {} }, fetch: fetchFalso, addEventListener: (_, f) => { ouvinte = f; },
    caches: { default: { match: async k => cache.get(k.url)?.clone(), put: async (k, r) => void cache.set(k.url, r) } } };
  if (segredo) Object.assign(ctx, { GHL_TOKEN: 'segredo-teste', GHL_LOCATION: 'loc' });
  vm.runInNewContext(codigo, ctx);
  const pede = (u, o) => new Promise(ok => ouvinte({ request: new Request(u, { redirect: 'manual', ...o }), respondWith: ok }));
  return { pede, chamadas };
}
const L = 'https://ligadomarketing.com';
const bom = { nome: 'Ana Teste', whatsapp: '(21) 99999-0000', aceite: true, site: '', ms: 9000, heroi: 'barao-do-roi', respostas: { dor: 'x', perfil: 'y', pressa: 'z' }, utm: { utm_source: 'ig' } };
const envia = (w, d, origem = L) => w.pede(L + '/api/contato', { method: 'POST', headers: { origin: origem, 'cf-connecting-ip': '1.1.1.1' }, body: typeof d === 'string' ? d : JSON.stringify(d) });

const testes = {
  async 'páginas, tipos e cache'() {
    const w = monta({ segredo: false });
    for (const [u, tipo] of [['/', 'text/html'], ['/midia-social/', 'text/html'], ['/privacidade/', 'text/html'], ['/sitemap.xml', 'application/xml'], ['/logo-liga.svg', 'image/svg'], ['/img/ighor-m.webp', 'image/webp']]) {
      const r = await w.pede(L + u);
      assert.equal(r.status, 200, u); assert(r.headers.get('content-type').startsWith(tipo), u); assert(r.headers.get('strict-transport-security'));
    }
    assert((await w.pede('https://superagentes.ligadomarketing.com/')).ok);
    assert(!(await (await w.pede(L + '/')).text()).includes("__API='/api"));
  },
  async 'redirecionamentos'() {
    const w = monta();
    let r = await w.pede('https://www.ligadomarketing.com/midia-social/?a=1'); assert.equal(r.status, 301); assert.equal(r.headers.get('location'), L + '/midia-social/?a=1');
    r = await w.pede(L + '/midia-social?a=1'); assert.equal(r.headers.get('location'), L + '/midia-social/?a=1');
  },
  async '404 de verdade, sem laço quando o GitHub cai'() {
    const r = await monta().pede(L + '/nao-existe/'); assert.equal(r.status, 404); assert((await r.text()).includes('Voltar'));
    assert.equal((await monta().pede(L + '/%E0%A4%A')).status, 404);
    assert.equal((await monta({ github: 500 }).pede(L + '/')).status, 503);
    assert.equal((await monta().pede(L + '/', { method: 'POST' })).status, 405);
  },
  async 'formulário só liga com o segredo, e o token nunca sai'() {
    const t = await (await monta().pede(L + '/')).text();
    assert(t.includes("window.__API='/api/contato'")); assert(!t.includes('segredo-teste'));
    assert.equal((await envia(monta({ segredo: false }), bom)).status, 503);
  },
  async 'contato novo'() {
    const w = monta(); assert.equal((await envia(w, bom)).status, 200);
    assert.deepEqual(w.chamadas.map(c => c[0] + ' ' + c[1].split('?')[0]), ['GET /contacts/search/duplicate', 'POST /contacts/', 'POST /contacts/novo/notes']);
    assert.equal(w.chamadas[1][2].phone, '+5521999990000'); assert(w.chamadas[2][2].body.includes('Barão do ROI'));
  },
  async 'contato que já existe não é renomeado'() {
    const w = monta({ existente: true }); assert.equal((await envia(w, bom)).status, 200);
    assert.deepEqual(w.chamadas.map(c => c[1].split('?')[0]), ['/contacts/search/duplicate', '/contacts/velho/tags', '/contacts/velho/notes']);
  },
  async 'recusas'() {
    for (const [d, s, o] of [[bom, 403, 'https://outro.com'], ['{', 400], ['null', 400], ['x'.repeat(5000), 413], [{ ...bom, nome: 'A' }, 422], [{ ...bom, whatsapp: '123' }, 422], [{ ...bom, whatsapp: '5511' }, 422], [{ ...bom, aceite: 'sim' }, 422]]) {
      const w = monta(); assert.equal((await envia(w, d, o)).status, s); assert.equal(w.chamadas.length, 0);
    }
  },
  async 'robô não grava'() {
    for (const d of [{ ...bom, site: 'x' }, { ...bom, ms: 10 }, { ...bom, ms: undefined }]) { const w = monta(); assert.equal((await envia(w, d)).status, 200); assert.equal(w.chamadas.length, 0); }
  },
  async 'limite por IP e queda do CRM'() {
    const w = monta(); for (let i = 0; i < 5; i++) assert.equal((await envia(w, bom)).status, 200); assert.equal((await envia(w, bom)).status, 429);
    assert.equal((await envia(monta({ crm: 500 }), bom)).status, 502);
  },
};
(async () => { let ruim = 0; for (const [n, f] of Object.entries(testes)) try { await f(); console.log('ok   ', n); } catch (e) { ruim++; console.log('FALHA', n, e.message); } process.exit(ruim ? 1 : 0); })();
