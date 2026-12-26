#!/usr/bin/env python3
"""Gera liga-site/ a partir de ferramentas/site-liga/index.html.

O código do site mora em index.html (uma página só). Este script abre cada endereço
no Chrome, grava o conteúdo já pronto dentro do HTML (para o Google e as IAs lerem
sem JavaScript) e escreve título, descrição, dados estruturados e sitemap.

Uso: python3 ferramentas/site-liga/build.py [--data AAAA-MM-DD]
Precisa de: node + playwright e /usr/bin/google-chrome.
"""
import argparse, datetime, html, http.server, json, pathlib, re, subprocess, threading

import paginas as extra_paginas

AQUI = pathlib.Path(__file__).resolve().parent
SITE = AQUI.parent.parent / 'liga-site'
BASE = 'https://ligadomarketing.com'
# O Pixel entra no primeiro toque, rolagem ou movimento, ou 8 s depois de a página abrir, para não pesar na abertura.
# Os eventos ficam na fila até lá. Quem sai antes disso ainda conta: a visita vai por um pedido leve no pagehide.
PIXEL = """<script>!function(w,d,id){if(w.fbq)return;var n=w.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!w._fbq)w._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];n('init',id);n('track','PageView');var ok=0,ev=['pointerdown','touchstart','keydown','wheel','mousemove'];function vai(){if(ok)return;ok=1;var s=d.createElement('script');s.async=!0;s.src='https://connect.facebook.net/en_US/fbevents.js';d.head.appendChild(s)}ev.forEach(function(e){w.addEventListener(e,vai,{passive:!0,once:!0})});w.addEventListener('scroll',function(){if(w.scrollY>80)vai()},{passive:!0});w.addEventListener('load',function(){setTimeout(vai,8000)});w.addEventListener('pagehide',function(){if(ok)return;ok=1;fetch('https://www.facebook.com/tr/?id='+id+'&ev=PageView&noscript=1&dl='+encodeURIComponent(location.href)+'&rl='+encodeURIComponent(d.referrer),{mode:'no-cors',keepalive:!0,credentials:'include'}).catch(function(){})})}(window,document,'366192342438521')</script>"""
SERVICO = {
    'mare-alta': ('Presença 365: posts no Instagram todo dia', 'Gestão de mídia social', [('Marola', 1200), ('Pororoca', 1800), ('Tsunami', 2400)]),
    'barao-do-roi': ('Gestão de tráfego pago', 'Tráfego pago (Meta Ads e Google Ads)', [('Gestão mensal', 3000)]),
    'shine-e-shadow': ('SEO e GEO', 'SEO e GEO (otimização para Google e IAs)', [('SEO', 3000), ('GEO', 3000), ('SEO e GEO juntos', 5000)]),
}

ORG = {'@type': 'ProfessionalService', '@id': BASE + '/#org', 'name': 'Liga do Marketing', 'url': BASE + '/',
       'logo': BASE + '/img/logo-liga.png', 'image': BASE + '/img/og-liga.jpg', 'email': 'adm@ligadomarketing.com',
       'telephone': '+55 21 99886-7022', 'priceRange': 'R$ 1.200 a R$ 5.000',
       'address': {'@type': 'PostalAddress', 'addressLocality': 'Niterói', 'addressRegion': 'RJ', 'addressCountry': 'BR'},
       'areaServed': [{'@type': 'Country', 'name': 'Brasil'}, {'@type': 'Country', 'name': 'Estados Unidos'}],
       'legalName': 'Liga do Marketing Ltda', 'taxID': '46.135.649/0001-10',
       'sameAs': ['https://instagram.com/o.ighormiranda', 'https://www.linkedin.com/company/liga-do-marketing-gestaodetrafego'],
       'founder': {'@id': BASE + '/ighor-miranda/#ighor'}, 'knowsLanguage': 'pt-BR',
       'knowsAbout': ['Gestão de Instagram', 'Tráfego pago', 'SEO', 'GEO (Generative Engine Optimization)', 'Criação de sites', 'Agentes de IA para marketing'],
       'description': extra_paginas.FRASE + ' Cuida do Instagram todo dia (Presença 365), de anúncios, de sites, de SEO e de GEO, com superagentes de IA e revisão humana.'}
PESSOA = {'@type': 'Person', '@id': BASE + '/ighor-miranda/#ighor', 'name': 'Ighor Miranda',
          'jobTitle': 'Fundador da Liga do Marketing e líder dos superagentes', 'worksFor': {'@id': BASE + '/#org'},
          'knowsAbout': ['Postar todo dia no Instagram', 'Agentes de IA para marketing', 'Tráfego pago', 'SEO e GEO'],
          'sameAs': ['https://instagram.com/o.ighormiranda', 'https://www.linkedin.com/in/ighor-miranda-30789a9b'], 'url': BASE + '/ighor-miranda/'}
SITEJ = {'@type': 'WebSite', '@id': BASE + '/#site', 'url': BASE + '/', 'name': 'Liga do Marketing', 'inLanguage': 'pt-BR',
         'publisher': {'@id': BASE + '/#org'}}

CAPTURA = r"""
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const base=process.argv[2],slugs=JSON.parse(process.argv[3]);
const out=await Promise.all(slugs.map(async s=>{const c=await b.newContext({viewport:{width:1280,height:800},reducedMotion:'reduce'});const p=await c.newPage();
 const er=[];p.on('pageerror',e=>er.push(e.message));
 await p.route(u=>!u.href.startsWith(base),r=>r.abort());
 await p.addInitScript(()=>{window.__PATHMODE=1;window.__PRERENDER=1;window.__TESTE=1});
 await p.goto(base+'/'+(s?s+'/':''),{waitUntil:'load'});await p.waitForTimeout(150);
 const d=await p.evaluate(()=>{const a=document.getElementById('app').cloneNode(true);a.querySelectorAll('canvas').forEach(c=>{c.removeAttribute('width');c.removeAttribute('height')});
  return {html:document.documentElement.getAttribute('style')||'',corpo:document.body.className,app:a.innerHTML,title:document.title,desc:document.querySelector('meta[name=description]').content,svc:window.__SVC}});
 if(er.length)throw new Error(s+': '+er.join('|'));return [s,d]}));
await b.close();process.stdout.write(JSON.stringify(out))})().catch(e=>{console.error(e);process.exit(1)});
"""


class Servidor(http.server.SimpleHTTPRequestHandler):
    """/img vem de liga-site; qualquer outro caminho devolve o index.html de origem."""
    def log_message(self, *a): pass
    def translate_path(self, p):
        p = p.split('?')[0]
        return str(SITE / p.lstrip('/')) if p.startswith('/img/') else str(AQUI / 'index.html')


def faq(itens):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in itens]}


SUPER = r"""
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await (await b.newContext({reducedMotion:'reduce'})).newPage();
const er=[];p.on('pageerror',e=>er.push(e.message));await p.route(/^http/,r=>r.abort());await p.addInitScript(()=>{window.__TESTE=1});await p.goto('file://'+process.argv[2]);
const d=await p.evaluate(()=>({faq:window.__FAQ,b:Object.fromEntries(['cast','fr','steps','team','av','ex','plans','faq'].map(i=>[i,document.getElementById(i).innerHTML]))}));
await b.close();if(er.length)throw new Error(er.join('|'));process.stdout.write(JSON.stringify(d))})().catch(e=>{console.error(e);process.exit(1)});
"""


def superagentes():
    """superagentes.ligadomarketing.com: mesma ideia, uma página só."""
    fonte = AQUI / 'superagentes.html'
    r = subprocess.run(['node', '-', str(fonte)], input=SUPER, capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stderr)
    d = json.loads(r.stdout)
    p = fonte.read_text()
    for i, h in d['b'].items():
        p, n = re.subn(rf'(<div[^>]*id="{i}"[^>]*>)</div>', lambda m: m.group(1) + h + '</div>', p, count=1)
        assert n == 1, i
    url = 'https://superagentes.ligadomarketing.com/'
    t = html.escape(re.search(r'<title>(.*?)</title>', p).group(1))
    ds = re.search(r'<meta name="description" content="([^"]*)"', p).group(1)
    ofertas = [('Time de mídia social, 5 superagentes', 997)] + [(n, 397) for n in ('Maré Alta', 'Supercopy', 'Grafite', 'Olho Vivo', 'Doutor Registro', 'Lady Foco', 'Shine e Shadow')]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Product', 'name': 'Superagentes da Liga do Marketing', 'description': html.unescape(ds), 'image': BASE + '/img/og-superagentes.jpg',
         'brand': {'@type': 'Brand', 'name': 'Liga do Marketing'},
         'offers': [{'@type': 'Offer', 'name': n, 'price': str(v), 'priceCurrency': 'BRL', 'url': url} for n, v in ofertas]},
        faq(d['faq']), ORG]}
    head = f'''<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Liga do Marketing"><meta property="og:locale" content="pt_BR"><meta property="og:url" content="{url}"><meta property="og:title" content="{t}"><meta property="og:description" content="{ds}">
<meta property="og:image" content="{BASE}/img/og-superagentes.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.png" sizes="96x96" type="image/png"><link rel="apple-touch-icon" href="/favicon-180.png">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace('</', '<\\/')}</script>
{PIXEL}
</head>'''
    (SITE.parent / 'superagentes-site' / 'index.html').write_text(p.replace('</head>', head, 1))
    print(url, len(p) // 1024, 'KB')


def grava(s, novo, data):
    """Grava a página e devolve a data dela. Se só a data mudaria, mantém a antiga: o Google confia na data quando ela é verdadeira."""
    dest = SITE / s / 'index.html'
    dest.parent.mkdir(exist_ok=True)
    antes = dest.read_text() if dest.exists() else ''
    velha = re.search(r'"dateModified": "([\d-]+)"', antes)
    if velha and novo.replace(data, velha[1]) == antes:
        data = velha[1]
    else:
        dest.write_text(novo)
    print(f'{BASE}/{s + "/" if s else ""}  {len(novo) // 1024} KB  {data}')
    return data


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', default=datetime.date.today().isoformat())
    data = ap.parse_args().data
    fonte = (AQUI / 'index.html').read_text()
    slug = dict(re.findall(r"'([\w-]+)':'([\w-]+)'", re.search(r'const SLUG=\{(.*?)\}', fonte).group(1)))
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Servidor)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    r = subprocess.run(['node', '-', f'http://127.0.0.1:{srv.server_port}', json.dumps([''] + list(slug.values()))],
                       input=CAPTURA, capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stderr)
    paginas = dict(json.loads(r.stdout))
    por_slug = {v: k for k, v in slug.items()}
    svc = paginas['']['svc']
    datas = {}
    for s, d in paginas.items():
        hid = por_slug.get(s, '')
        url = BASE + '/' + (s + '/' if s else '')
        grafo = [ORG, PESSOA, SITEJ]
        if not s: grafo.append(faq(svc['FAQ']))
        if hid in SERVICO:
            nome, tipo, ofertas = SERVICO[hid]
            grafo.append({'@type': 'Service', 'name': nome, 'serviceType': tipo, 'provider': {'@id': BASE + '/#org'},
                          'areaServed': ['Brasil', 'Estados Unidos'], 'url': url,
                          'offers': [{'@type': 'Offer', 'name': n, 'price': str(p), 'priceCurrency': 'BRL', 'url': url} for n, p in ofertas]})
            grafo.append(faq(svc['SVC'][hid]['faq']))
        if s:
            grafo.append({'@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Liga do Marketing', 'item': BASE + '/'},
                {'@type': 'ListItem', 'position': 2, 'name': d['title'].split(' | ')[0], 'item': url}]})
        grafo.append({'@type': 'WebPage', 'url': url, 'name': d['title'], 'description': d['desc'], 'inLanguage': 'pt-BR',
                      'dateModified': data, 'isPartOf': {'@id': BASE + '/#site'}, 'about': {'@id': BASE + '/#org'}})
        t, ds = html.escape(d['title']), html.escape(d['desc'])
        lcp = (hid or 'ighor') + '-m'
        larga = 'ighor-lpm' if hid in ('', 'ighor') else hid + '-lp'
        head = f'''<title>{t}</title>
<meta name="description" content="{ds}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Liga do Marketing"><meta property="og:locale" content="pt_BR">
<meta property="og:url" content="{url}"><meta property="og:title" content="{t}"><meta property="og:description" content="{ds}">
<meta property="og:image" content="{BASE}/img/og-liga.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.png" sizes="96x96" type="image/png"><link rel="apple-touch-icon" href="/favicon-180.png">
<link rel="preload" as="image" href="/img/{lcp}.webp" media="(max-width:820px)" fetchpriority="high"><link rel="preload" as="image" href="/img/{larga}.webp" media="(min-width:821px)" fetchpriority="high">
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': grafo}, ensure_ascii=False).replace('</', '<\\/')}</script>
<script>window.__PATHMODE=1</script>
{PIXEL}'''
        p = re.sub(r'<title>.*?</title>\n<meta name="description"[^>]*>\n', '', fonte, count=1, flags=re.S)
        p = p.replace('</style>\n</head>', '</style>\n' + head + '\n</head>', 1)
        p, n = re.subn(r'(<main id="app"[^>]*>).*?</main>', lambda m: m.group(1) + d['app'] + '</main>', p, count=1, flags=re.S)
        p = p.replace('<html lang="pt-BR">', f'<html lang="pt-BR" style="{html.escape(d["html"])}">', 1).replace('<body>', f'<body class="{d["corpo"]}">', 1)
        assert n == 1 and 'rel="canonical"' in p, s
        # menu e rodapé ficam fora do #app: no HTML pronto os links já saem com o endereço de verdade
        p = re.sub(r'(<header class="top">.*?</header>|<footer>.*?</footer>)', lambda m: re.sub(
            r'href="#([\w-]*)"', lambda h: f'href="/{slug[h[1]]}/"' if h[1] in slug else f'href="/{"#" + h[1] if h[1] else ""}"', m[1]), p, flags=re.S)
        datas[s] = grava(s, p, data)
    for s in extra_paginas.PAGINAS:
        datas[s] = grava(s, extra_paginas.pagina(s, data, BASE, [ORG, PESSOA, SITEJ], faq, PIXEL), data)
    # o que outras frentes publicam em liga-site/ (blog, perfil-pronto...) entra no sitemap com a data do último commit
    for x in sorted(SITE.glob('**/index.html')):
        s = x.parent.relative_to(SITE).as_posix()
        if s != '.' and s not in datas and 'name="robots" content="noindex' not in x.read_text():
            datas[s] = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', str(x)], capture_output=True, text=True, cwd=AQUI).stdout.strip() or data
    (SITE / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        ''.join(f'<url><loc>{BASE}/{u + "/" if u else ""}</loc><lastmod>{dt}</lastmod></url>\n' for u, dt in datas.items()) + '</urlset>\n')
    superagentes()


if __name__ == '__main__':
    main()
