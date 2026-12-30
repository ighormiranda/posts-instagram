// Gera o site em dist/ a partir de src/ e publico/. Não precisa instalar nada, só Node 20 ou mais novo.
//   node build.js               prévia: noindex e formulários desligados
//   node build.js --lancamento  site oficial: indexável e formulários para contact@armor3academy.org
const fs = require('fs'), path = require('path'), vm = require('vm');
const SRC = path.join(__dirname, 'src'), DIST = path.join(__dirname, 'dist');
const FORM = 'https://formsubmit.co/ajax/contact@armor3academy.org';

const ler = f => fs.readFileSync(path.join(SRC, f), 'utf8').trimEnd();
const pasta = d => fs.readdirSync(path.join(SRC, d)).sort().map(f => path.join(d, f));
const attr = s => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
// Troca os {{campos}}; campo sem valor é erro, para nada sair pela metade.
const preencher = (modelo, v) => modelo.replace(/\{\{(\w+)\}\}/g, (m, k) => { if (!(k in v)) throw new Error('campo sem valor: ' + m); return v[k]; });

// No lançamento, artigo com hold:1 e pessoa com pending:1 não entram nem no código da página.
function conteudo(dir, lancamento) {
  return pasta(dir).filter(f => {
    const c = vm.createContext({ ART: [], PEOPLE: {} });
    vm.runInContext(ler(f), c, { filename: f });
    return !lancamento || ![...c.ART, ...Object.values(c.PEOPLE)].some(x => x.hold || x.pending);
  }).map(ler);
}

function montar({ lancamento = false, paths = true } = {}) {
  // Parte que roda no build e no navegador.
  let comum = ['var CFG=' + JSON.stringify({ paths, form: lancamento ? FORM : '' }) + ';',
    ...pasta('js/base').map(ler),
    'var C={},ART=[],PEOPLE={};', ...pasta('conteudo/textos').map(ler),
    ...conteudo('conteudo/artigos', lancamento), ...conteudo('conteudo/pessoas', lancamento),
    ...pasta('js/componentes').map(ler), ler('js/paginas.js'), ler('js/pagina.js')].join('\n');
  if (lancamento) comum = comum.replace(/\b(draft|legalDraft):'[^']*'/g, "$1:''");

  // Parte que só roda no navegador. app.js fica por último porque desenha a página.
  const navegador = ['busca-e-compartilhar', 'formularios', 'rolagem', 'menu', 'app'].map(f => ler('js/navegador/' + f + '.js')).join('\n');

  const s = vm.createContext({});
  vm.runInContext(comum, s, { filename: 'site.js' });
  for (const a of s.ART) if (a.author && !s.PEOPLE[a.author]) throw new Error('artigo "' + a.id + '" sem o autor "' + a.author + '" em conteudo/pessoas');

  const [fontes, ...estilos] = pasta('estilos').map(ler);
  const modelo = ler('modelo.html').replace('{{HEADER}}', () => ler('header.html'));
  const html = r => {
    const t = s.C[r.l], url = l => s.ORIGIN + s.hrefIn(r, l);
    return preencher(modelo, {
      FONTES: fontes, ESTILOS: estilos.join('\n') + (lancamento ? '\n.draft{display:none}' : ''),
      CODIGO: comum + '\n' + navegador, ONDAS: ler('js/navegador/ondas.js'),
      idioma: r.l, origem: s.ORIGIN, titulo: attr(s.pageTitle(r)), descricao: attr(s.pageDescription(r)),
      noindex: lancamento ? '' : '<meta name="robots" content="noindex, nofollow">\n',
      enderecos: !paths ? '' : `<meta property="og:url" content="${url(r.l)}">\n<link rel="canonical" href="${url(r.l)}">\n` +
        ['en', 'es', 'pt'].map(l => `<link rel="alternate" hreflang="${l}" href="${url(l)}">\n`).join('') + `<link rel="alternate" hreflang="x-default" href="${url('en')}">\n`,
      classe: s.pageNoHint(r) ? ' class="nohint"' : '',
      link_inicio: s.href('home', r.l), link_aprender: s.href('learn', r.l), botao_topo: s.esc(t.start), botao_menu: s.esc(t.menu),
      menu: s.menu(r), idiomas: s.languages(r), menu_celular: s.drawerMenu(r),
      pular: s.esc(t.skip), role: s.esc(t.scroll), pagina: s.pageBody(r), rodape: s.footer(r.l)
    });
  };
  return { origem: s.ORIGIN, paginas: s.allPages().map(r => ({ url: s.hrefIn(r, r.l), html: html(r) })) };
}

function gerar(lancamento, saida = DIST) {
  const { origem, paginas } = montar({ lancamento });
  fs.rmSync(saida, { recursive: true, force: true });
  fs.cpSync(path.join(__dirname, 'publico'), saida, { recursive: true });
  for (const p of paginas) {
    fs.mkdirSync(path.join(saida, p.url), { recursive: true });
    fs.writeFileSync(path.join(saida, p.url, 'index.html'), p.html);
  }
  fs.copyFileSync(path.join(saida, 'index.html'), path.join(saida, '404.html'));
  const hoje = new Date().toISOString().slice(0, 10);
  fs.writeFileSync(path.join(saida, 'sitemap.xml'), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    paginas.map(p => `  <url><loc>${origem}${p.url}</loc><lastmod>${hoje}</lastmod></url>`).join('\n') + '\n</urlset>\n');
  fs.writeFileSync(path.join(saida, 'robots.txt'), lancamento ? `User-agent: *\nAllow: /\nSitemap: ${origem}/sitemap.xml\n` : 'User-agent: *\nDisallow: /\n');
  console.log(paginas.length + ' páginas geradas ' + (lancamento ? '(lançamento: indexável, formulários ligados)' : '(prévia: noindex, formulários desligados)'));
}

module.exports = { montar, gerar };
if (require.main === module) gerar(process.argv.includes('--lancamento'));
