#!/usr/bin/env python3
"""Gera liga-site/blog/ a partir de artigos/*.html.

Cada artigo começa com um comentário JSON (título, busca, descrição, herói, cor, FAQ, fontes)
e segue com o texto em HTML. O endereço é o nome do arquivo.

Uso: python3 ferramentas/site-liga/blog/build.py [--data AAAA-MM-DD] [--previa PASTA]
--previa gera uma página única, com todos os artigos, para aprovação.
"""
import argparse, datetime, html, importlib.util, json, pathlib, re, shutil, sys

AQUI = pathlib.Path(__file__).resolve().parent
SITE = AQUI.parents[2] / 'liga-site'
spec = importlib.util.spec_from_file_location('site_build', AQUI.parent / 'build.py')
sys.path.insert(0, str(AQUI.parent))  # o build.py do site importa paginas.py
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
MES = 'janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split()
WA = 'https://wa.me/5521998867022?text=' + 'Ol%C3%A1!%20Li%20o%20blog%20da%20Liga%20e%20quero%20um%20diagn%C3%B3stico%20gr%C3%A1tis%20da%20minha%20empresa.'
e = html.escape


def ler():
    r = []
    for f in (AQUI / 'artigos').glob('*.html'):
        m = re.match(r'<!--(\{.*?\})-->\n(.*)', f.read_text(), re.S)
        a = json.loads(m.group(1)); a.update(slug=f.stem, corpo=m.group(2).replace('R$ ', 'R$&nbsp;')); r.append(a)
    return sorted(r, key=lambda a: a['ordem'])


def estilo(a): return f'--c:{a["cor"]};--on:{a["tinta"]};--cl:{a["claro"]}'


def cartao(a, um=False):
    return (f'<article class="cartao{" um" if um else ""}" style="{estilo(a)}"><div class="arte"><img src="/blog/img/{a["heroi"]}.webp" alt="" width="960" height="540"{"" if um else " loading=lazy"}></div>'
            f'<div class="tx"><h2><a href="/blog/{a["slug"]}/">{e(a["titulo"])}</a></h2><p>{e(a["resumo"])}</p><small>Leitura de {a["minutos"]} minutos</small></div></article>')


TOPO = f'''<a class="pula" href="#conteudo">Pular para o conteúdo</a>
<header class="top"><a class="logo" href="/"><svg width="30" height="34" viewBox="0 0 60 68" aria-hidden="true"><path d="M30 2l3 6 6 .5-4.6 4 1.4 6.3L30 15.6l-5.8 3.2 1.4-6.3L21 8.5l6-.5z" fill="#E3E62A"/><path d="M6 22h48v24L30 66 6 46z" fill="none" stroke="#E3E62A" stroke-width="3.5"/><path d="M11 26h38v18L30 60 11 44z" fill="none" stroke="#E3E62A" stroke-width="2"/><text x="30" y="47" text-anchor="middle" font-family="Barlow Condensed,Impact" font-weight="800" font-size="21" fill="#E3E62A">LM</text></svg><span>Liga do Marketing</span></a>
<nav><a class="lk s" href="/#servicos">Serviços e preços</a><a class="lk s" href="/resultados/">Resultados</a><a class="lk s" href="/sobre/">Sobre</a><a class="lk" href="/blog/">Blog</a><a class="btn" href="{WA}" target="_blank" rel="noopener">Diagnóstico grátis</a></nav></header>'''
CHAMA = f'''<section class="chama"><div><div style="padding:0;margin:0;display:block"><h2>Quer saber onde a sua empresa está perdendo venda?</h2><p>A gente olha o seu Instagram, o seu site e os seus anúncios e diz o que arrumar primeiro. É grátis, pelo WhatsApp.</p></div><a class="btn" href="{WA}" target="_blank" rel="noopener">Quero um diagnóstico grátis</a></div></section>'''
RODAPE = '''<footer><div>Liga do Marketing, a agência do Ighor Miranda. Sede em Niterói (RJ), atendimento online em todo o Brasil. WhatsApp <a href="https://wa.me/5521998867022">(21) 99886-7022</a> · <a href="mailto:adm@ligadomarketing.com">adm@ligadomarketing.com</a> · <a href="https://instagram.com/o.ighormiranda">@o.ighormiranda</a> · <a href="/sobre/">Sobre</a> · <a href="/resultados/">Resultados</a> · <a href="/privacidade/">Privacidade</a></div></footer>'''


def miolo_lista(arts):
    return (f'<main id="conteudo"><div class="capa"><h1>O que perguntar antes de contratar marketing</h1><p>Preço, contrato, comparação e o que ninguém conta na reunião. Respostas diretas para quem tem empresa, com as fontes no fim de cada texto.</p></div>'
            f'<div class="lista">{cartao(arts[0], True)}{"".join(cartao(a) for a in arts[1:])}</div></main>')


def miolo_artigo(a, arts, data):
    d = datetime.date.fromisoformat(data)
    quando = f'{d.day} de {MES[d.month - 1]} de {d.year}'
    idx = ''.join(f'<a href="#{i}">{t}</a>' for i, t in re.findall(r'<h2 id="([\w-]+)">(.*?)</h2>', a['corpo']))
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(r)}</p></details>' for q, r in a['faq'])
    fon = ''.join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a></li>' for n, u in a['fontes'])
    return f'''<main id="conteudo" style="{estilo(a)}"><article>
<header class="abre{" duo" if "-e-" in a["heroi"] else ""}"><picture><source media="(max-width:700px)" srcset="/blog/img/{a["heroi"]}.webp"><img src="/img/{a["heroi"]}-lp.webp" alt="" width="1672" height="941" fetchpriority="high"></picture><div class="in"><p class="trilha"><a href="/blog/">Blog</a> › Contratar marketing</p><h1>{e(a["titulo"])}</h1>
<div class="autor"><img src="/img/ighor-av.webp" alt="" width="52" height="52"><span>Por <a href="/ighor-miranda/">Ighor Miranda</a>, fundador da Liga do Marketing<br>Atualizado em <time datetime="{data}">{quando}</time> · leitura de {a["minutos"]} minutos</span></div></div></header>
<div class="corpo"><div class="texto">{a["corpo"]}
<h2 id="duvidas">Dúvidas comuns</h2><div class="faq">{faq}</div>
<h2 id="fontes">De onde vieram os números</h2><ul class="fontes">{fon}</ul></div>
<nav class="indice" aria-label="Neste texto"><div><b>Neste texto</b>{idx}</div></nav></div></article>
{CHAMA}
<div class="mais"><h2>Leia também</h2></div><div class="lista">{"".join(cartao(x) for x in arts if x is not a)}</div></main>'''


def pagina(titulo, desc, url, grafo, miolo, tipo, img):
    t, ds = e(titulo), e(desc)
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [S.ORG, S.PESSOA, S.SITEJ] + grafo}, ensure_ascii=False).replace('</', '<\\/')
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{ds}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{tipo}"><meta property="og:site_name" content="Liga do Marketing"><meta property="og:locale" content="pt_BR"><meta property="og:url" content="{url}"><meta property="og:title" content="{t}"><meta property="og:description" content="{ds}">
<meta property="og:image" content="{S.BASE}{img}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/logo-liga.svg" type="image/svg+xml">
<link rel="preload" as="font" type="font/woff2" href="/fonts/condensed-800.woff2" crossorigin><link rel="preload" as="font" type="font/woff2" href="/fonts/barlow-400.woff2" crossorigin>
<style>{(AQUI / "base.css").read_text()}</style>
<script type="application/ld+json">{ld}</script>
{S.PIXEL}
</head>
<body>
{TOPO}
{miolo}
{RODAPE}
<script>{(AQUI / "blog.js").read_text()}</script>
</body>
</html>
'''


def migalha(*itens):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(itens)]}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--data', default=datetime.date.today().isoformat()); ap.add_argument('--previa')
    o = ap.parse_args(); arts = ler(); B = S.BASE + '/blog/'
    if o.previa: return previa(arts, o.data, pathlib.Path(o.previa))
    casa = ('Liga do Marketing', S.BASE + '/'); blog = ('Blog', B)
    dest = SITE / 'blog'; dest.mkdir(exist_ok=True)
    (dest / 'index.html').write_text(pagina('Blog da Liga do Marketing: antes de contratar uma agência', 'Quanto custa, como escolher e o que perguntar antes de contratar marketing. Respostas diretas para quem tem empresa.', B,
        [{'@type': 'Blog', '@id': B + '#blog', 'url': B, 'name': 'Blog da Liga do Marketing', 'inLanguage': 'pt-BR', 'publisher': {'@id': S.BASE + '/#org'}}, migalha(casa, blog)], miolo_lista(arts), 'website', '/img/og-liga.jpg'))
    for a in arts:
        u = f'{B}{a["slug"]}/'
        g = [{'@type': 'BlogPosting', '@id': u + '#artigo', 'headline': a['titulo'], 'description': a['desc'], 'url': u, 'mainEntityOfPage': u, 'image': f'{S.BASE}/img/{a["heroi"]}-lp.webp', 'inLanguage': 'pt-BR',
              'datePublished': a.get('publicado', o.data), 'dateModified': o.data, 'author': {'@id': S.BASE + '/ighor-miranda/#ighor'}, 'publisher': {'@id': S.BASE + '/#org'}, 'isPartOf': {'@id': B + '#blog'}, 'citation': [x[1] for x in a['fontes']]},
             S.faq(a['faq']), migalha(casa, blog, (a['titulo'], u))]
        (dest / a['slug']).mkdir(exist_ok=True)
        (dest / a['slug'] / 'index.html').write_text(pagina(a['busca'] + ' | Liga do Marketing', a['desc'], u, g, miolo_artigo(a, arts, o.data), 'article', f'/blog/img/{a["heroi"]}-og.jpg'))
    print(len(arts), 'artigos em', dest)


def previa(arts, data, dest):
    """Página única para aprovação: cada artigo é uma seção, trocada pelo # do endereço."""
    dest.mkdir(parents=True, exist_ok=True)
    secs = [('inicio', miolo_lista(arts))] + [(a['slug'], miolo_artigo(a, arts, data)) for a in arts]
    out = ''
    for s, m in secs:
        m = m.replace('id="conteudo"', f'data-pg="{s}"' + ('' if s == 'inicio' else ' hidden'))
        ids = set(re.findall(r'<h2 id="([\w-]+)"', m))
        for i in ids: m = m.replace(f'<h2 id="{i}"', f'<h2 id="{s}--{i}"').replace(f'href="#{i}"', f'href="#{s}--{i}"')
        out += m
    doc = TOPO.replace('#conteudo', '#inicio') + out + RODAPE
    doc = re.sub(r'href="/blog/([\w-]+)/"', r'href="#\1"', doc).replace('href="/blog/"', 'href="#inicio"')
    doc = re.sub(r'href="/(?!/)', f'href="{S.BASE}/', doc)
    css = (AQUI / 'base.css').read_text()
    for d in ('fonts', 'img', 'blog/img'): (dest / d).mkdir(parents=True, exist_ok=True)
    for p in sorted(set(re.findall(r'/((?:blog/img|(?<!blog/)img|fonts)/[\w.-]+|logo-liga\.svg)', re.sub(r'https?://[^"]*', '', doc) + css))): shutil.copy(SITE / p, dest / p)
    doc = doc.replace('src="/', 'src="').replace('srcset="/', 'srcset="'); css = css.replace('url(/', 'url(')
    rota = "{const ir=()=>{const h=location.hash.slice(1)||'inicio',s=h.split('--')[0],p=document.querySelector('[data-pg=\"'+s+'\"]');if(!p)return;for(const x of document.querySelectorAll('[data-pg]'))x.hidden=x!==p;h.includes('--')?document.getElementById(h)?.scrollIntoView():scrollTo(0,0)};addEventListener('hashchange',ir);ir()}"
    (dest / 'index.html').write_text(f'<!DOCTYPE html>\n<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Prévia do blog da Liga</title><meta name="claude:search" content="Prévia do blog da Liga do Marketing, com a página inicial e quatro artigos para quem vai contratar marketing: preço de agência, como escolher, melhores agências e quanto custa um social media. Fundo preto, artes dos heróis da Liga e botão de diagnóstico grátis."><style>{css}\n[hidden]{{display:none!important}}</style></head><body>{doc}<script>{(AQUI / "blog.js").read_text()}{rota}</script></body></html>')
    print('prévia em', dest)


if __name__ == '__main__':
    main()
