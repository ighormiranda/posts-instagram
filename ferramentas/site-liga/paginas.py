"""Páginas de texto do site: /sobre/, /resultados/ e /criacao-de-sites/.

HTML pronto, sem script além do Pixel. O build.py chama paginas() e inclui tudo no sitemap.
Regra: só entra número que já é público, com período e de quem é. Caso de cliente só com autorização.
"""
import html, json, re, urllib.parse

WA = 'https://wa.me/5521998867022?text='
wa = lambda t: WA + urllib.parse.quote(t)
DIAG = wa('Olá! Quero um diagnóstico grátis da minha empresa.')
FRASE = 'A Liga do Marketing é a agência de marketing do Ighor Miranda, de Niterói (RJ), com atendimento online para empresas de todo o Brasil.'

CSS = '''@font-face{font-family:"Barlow";font-style:normal;font-weight:400;font-display:swap;src:url(/fonts/barlow-400.woff2) format("woff2")}
@font-face{font-family:"Barlow";font-style:normal;font-weight:600;font-display:swap;src:url(/fonts/barlow-600.woff2) format("woff2")}
@font-face{font-family:"Barlow Condensed";font-style:normal;font-weight:800;font-display:swap;src:url(/fonts/condensed-800.woff2) format("woff2")}
:root{color-scheme:dark;--y:#E3E62A;--bg:#07050B}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:radial-gradient(900px 620px at 88% -4%,#47017D88,transparent 70%) no-repeat,var(--bg);color:#D6CDE4;font:18px/1.6 Barlow,system-ui,sans-serif}
h1,h2,h3{font-family:"Barlow Condensed",Impact,sans-serif;font-weight:800;line-height:1.05;color:#fff;text-wrap:balance;margin:0}
h1{font-size:clamp(42px,6.4vw,80px);max-width:17ch}h2{font-size:clamp(32px,4vw,46px);margin:0 0 14px}h3{font-size:26px;margin:0 0 6px}
a{color:var(--y)}a:focus-visible,summary:focus-visible{outline:3px solid #fff;outline-offset:3px}p{margin:0 0 16px;max-width:66ch}
.t{display:flex;align-items:center;flex-wrap:wrap;gap:0 6px;padding:10px max(4vw,16px);border-bottom:1px solid #ffffff1a}
.t a{display:inline-flex;align-items:center;min-height:44px;padding:0 10px;color:#E9E2F3;font-weight:600;font-size:15px;text-decoration:none}.t a:hover{color:var(--y)}
.t .logo{gap:10px;padding-left:0;font:800 21px "Barlow Condensed",sans-serif;color:#fff;margin-right:auto}.t .logo img{height:34px;width:auto}
main{max-width:1120px;margin:0 auto;padding:clamp(36px,6vw,76px) max(4vw,18px) 40px}
section{margin-top:clamp(52px,7vw,88px)}
.mig{font-size:15px;margin:0 0 18px;color:#B9AECB}.mig a{color:#D6CDE4}
.lead{font-size:clamp(20px,2.1vw,24px);line-height:1.5;color:#F3EEF9;margin-top:22px;max-width:58ch}
.ass{font-size:15px;color:#B9AECB;margin-top:18px}
.b{display:inline-flex;align-items:center;min-height:50px;padding:0 26px;border-radius:99px;background:var(--y);color:#07050B;font-weight:600;text-decoration:none;margin:10px 10px 0 0}.b.o{background:none;color:#fff;box-shadow:inset 0 0 0 2px #fff}
.tab{overflow-x:auto;margin-top:20px}table{border-collapse:collapse;width:100%;min-width:520px;font-size:17px}th,td{text-align:left;vertical-align:top;padding:14px 18px 14px 0;border-bottom:1px solid #ffffff24}thead th{color:#fff;font-weight:600;border-bottom:2px solid var(--y)}tbody th{color:#fff;font-weight:600}
.num{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px;margin-top:26px}.num b{display:block;font:800 clamp(38px,4.6vw,60px)/1 "Barlow Condensed",sans-serif;color:var(--y);margin-bottom:8px}
.g2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px 44px;margin-top:20px}
.obra{border-top:2px solid #ffffff2e;padding-top:18px}.obra p{margin-bottom:8px}.obra small{display:block;color:#B9AECB;font-size:15px;margin-bottom:4px}
ul{margin:0;padding-left:20px}li{margin-bottom:10px;max-width:62ch}
blockquote{margin:0;padding-left:24px;border-left:4px solid var(--y)}blockquote p{font-size:clamp(23px,2.7vw,32px);line-height:1.3;color:#fff}
.dupla{display:grid;grid-template-columns:minmax(0,1fr) 260px;gap:44px;align-items:center}.dupla img{width:100%;height:auto;border-radius:16px;display:block}
details{border-bottom:1px solid #ffffff24;max-width:820px}summary{cursor:pointer;padding:16px 0;font-weight:600;color:#fff;font-size:19px}
footer{max-width:1120px;margin:40px auto 0;padding:30px max(4vw,18px) 60px;border-top:1px solid #ffffff1a;font-size:15px;color:#B9AECB}footer a{color:#D6CDE4;display:inline-block;padding:6px 0}
@media(max-width:760px){.tab table{min-width:0}.tab thead{position:absolute;clip-path:inset(50%)}.tab tr{display:block;padding:16px 0;border-bottom:1px solid #ffffff24}.tab th,.tab td{display:block;border:0;padding:0}.tab tbody th{font-size:20px;margin-bottom:4px}.tab td::before{content:attr(data-l)": ";color:#B9AECB}.num,.g2,.dupla{grid-template-columns:minmax(0,1fr)}.dupla img{max-width:220px}.t .lk2{display:none}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}'''

faq_html = lambda f: ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(f))

SOBRE_FAQ = [
    ('A Liga do Marketing é uma empresa registrada?', 'Sim. Liga do Marketing Ltda, CNPJ 46.135.649/0001-10, registrada em Niterói (RJ). Os sócios são Ighor Miranda e Marina Pacheco do Vale.'),
    ('É a mesma empresa que a Liga de Marketing ou a Liga Ventures?', 'Não. São empresas diferentes com nome parecido. A Liga do Marketing é a do Ighor Miranda, com site em ligadomarketing.com e Instagram @o.ighormiranda.'),
    ('Quem faz o trabalho, gente ou inteligência artificial?', 'Os dois. Cada superagente, que é um agente de inteligência artificial, tem uma tarefa: escrever, desenhar, revisar. O time humano decide o caminho, confere e responde pelo resultado. Os heróis do site são personagens que representam cada etapa.'),
    ('De quem são os acessos e as contas?', 'Da sua empresa. Instagram, conta de anúncios, site e domínio ficam no seu nome.'),
]
SITES_FAQ = [
    ('Quanto custa um site com a Liga?', 'Depende do tamanho: uma página de venda é diferente de um site com várias páginas. A gente olha o que você precisa no diagnóstico grátis e passa o valor antes de começar.'),
    ('O site fica no meu nome?', 'Fica. O domínio e os acessos são da sua empresa.'),
    ('O Google consegue ler um site com movimento na rolagem?', 'Consegue, se ele for feito do jeito certo. O texto precisa estar escrito na página, e não dentro de imagem ou só aparecer depois do movimento. É assim que a gente faz.'),
    ('Vocês escrevem os textos?', 'Sim. Você conta o que vende e para quem, a gente escreve, e você aprova antes de o site ir para o ar.'),
]

SITES = [
    ('Dra. Larissa Fontaine', 'Cliente · Transplante capilar, Muriaé (MG)', 'Um contador sobe até o número real de fios transplantados.', 'https://site.ligadomarketing.com/dra.larissafontaine'),
    ('By Process, de Daniel Feliciano', 'Cliente · Consultoria de processos, Rio de Janeiro', 'Começa no dono que não consegue desligar o celular e termina na empresa que funciona sem ele.', 'https://site.ligadomarketing.com/daniel-feliciano'),
    ('NeuroBusiness, de Lucão Mendanha', 'Cliente · Mentoria de 12 semanas', 'Leva o visitante pelas três etapas de uma decisão: perceber, lembrar e escolher.', 'https://site.ligadomarketing.com/neurobusiness'),
    ('ELO', 'Comunidade de que o Ighor participa · Saúde', 'Seis especialistas ligados ao dono de clínica, que sente o peso de juntar todo mundo.', 'https://elo.ligadomarketing.com'),
    ('Arkyon', 'Empresa do grupo · IA comercial para clínicas', 'Uma paciente fica sem resposta às 23:47. O site volta a noite e mostra o que mudaria.', 'https://arkyon.io'),
    ('Clínica Aura', 'Demonstração, clínica inventada · Cirurgia plástica', 'Um corpo interativo: cada região mostra os procedimentos daquela parte.', 'https://aura.arkyon.io'),
]
obras = lambda s: '<div class="g2">' + ''.join(f'<article class="obra"><small>{k}</small><h3>{n}</h3><p>{t}</p><a href="{u}" target="_blank" rel="noopener">Abrir o site<span style="position:absolute;clip-path:inset(50%)"> {n}</span></a></article>' for n, k, t, u in s) + '</div>'

TABELA_SERVICOS = '''<div class="tab" tabindex="0" role="region" aria-label="Serviços e preços"><table><thead><tr><th scope="col">Serviço</th><th scope="col">O que você recebe</th><th scope="col">Preço</th></tr></thead><tbody>
<tr><th scope="row"><a href="/midia-social/">Presença 365</a></th><td>De 1 a 3 posts por dia no Instagram, criados, revisados e publicados</td><td>R$ 1.200 a R$ 2.400 por mês</td></tr>
<tr><th scope="row"><a href="/trafego-pago/">Gestão de anúncios</a></th><td>Anúncios no Instagram, no Facebook e no Google, com relatório em reais</td><td>R$ 3.000 por mês, mais o valor do anúncio</td></tr>
<tr><th scope="row"><a href="/seo-e-geo/">SEO e GEO</a></th><td>A sua empresa preparada para ser achada no Google e citada pelas IAs</td><td>R$ 3.000 cada, ou R$ 5.000 os dois</td></tr>
<tr><th scope="row">Atendente de WhatsApp com IA</th><td>Responde quem chama, agenda, lembra do horário e faz follow-up</td><td>Valor passado no diagnóstico grátis</td></tr>
<tr><th scope="row"><a href="/criacao-de-sites/">Criação de sites</a></th><td>Site ou página de venda, com texto, desenho e publicação</td><td>Valor passado no diagnóstico grátis</td></tr>
<tr><th scope="row"><a href="https://superagentes.ligadomarketing.com/">Mentoria do Ighor</a></th><td>Você aprende a usar IA no marketing da sua empresa e recebe os superagentes da Liga</td><td>Valor passado na conversa com o Ighor</td></tr></tbody></table></div>'''

PAGINAS = {
    'sobre': dict(
        titulo='Sobre a Liga do Marketing: quem somos, preços e como trabalhamos', migalha='Sobre a Liga', tipo='AboutPage',
        desc='Agência de marketing do Ighor Miranda, de Niterói (RJ), com atendimento online em todo o Brasil. Quem faz, quanto custa, para quem serve e para quem não serve.',
        faq=SOBRE_FAQ, corpo=f'''<div class="dupla"><div><h1>Quem é a Liga do Marketing</h1>
<p class="lead">{FRASE} Ela cuida do Instagram, dos anúncios, do site e da presença da sua empresa no Google e nas respostas de IA.</p>
<a class="b" href="{DIAG}" target="_blank" rel="noopener">Quero um diagnóstico grátis</a><a class="b o" href="/resultados/">Ver resultados</a></div>
<img src="/img/ighor-s.webp" alt="Ighor Miranda, fundador da Liga do Marketing, em versão de quadrinho" width="440" height="550"></div>
<section><h2>O que a Liga faz e quanto custa</h2><p>O preço fica na tela para você decidir com calma, antes de falar com alguém.</p>{TABELA_SERVICOS}</section>
<section><h2>Quem responde pelo trabalho</h2><div class="g2"><div><h3>Ighor Miranda</h3><p>Fundador e líder dos superagentes. Cuida da estratégia, da entrega e das vendas, e está à frente da Liga desde 2021. Testa tudo no próprio perfil antes de levar para o cliente.</p><p><a href="/ighor-miranda/">Conhecer o Ighor</a></p></div><div><h3>Marina Pacheco do Vale</h3><p>Sócia. Cuida de contrato, nota fiscal, acessos e da organização de cada cliente. É a Capitã Marina do time de heróis.</p><p><a href="/capita-marina/">Conhecer a Capitã Marina</a></p></div></div></section>
<section><h2>Como a Liga trabalha</h2><ul><li><b>Cada etapa tem um responsável.</b> Um superagente escreve, outro desenha, outro revisa. Uma pessoa do time confere antes de sair.</li><li><b>Você aprova antes.</b> Nenhum post vai para o ar sem você ver.</li><li><b>Tudo por escrito.</b> Prazo, o que entra e o que não entra ficam no contrato, que você lê antes de começar.</li><li><b>As contas são suas.</b> Instagram, conta de anúncios, site e domínio ficam no nome da sua empresa.</li></ul></section>
<section><h2>Para quem a Liga serve, e para quem não serve</h2><div class="g2"><div><h3>Serve para você se</h3><ul><li>você tem uma empresa e o marketing sempre fica para depois</li><li>quer um time só para Instagram, anúncio, site e Google</li><li>prefere aprovar pelo celular a participar de reunião toda semana</li></ul></div><div><h3>Não serve se</h3><ul><li>você quer garantia de número de seguidores ou de vendas. A gente não promete</li><li>precisa de alguém para responder o seu direct. Isso fica com você</li><li>precisa de equipe de filmagem no local. Os vídeos são gravados por você, com o nosso roteiro</li></ul></div></div></section>
<section id="faq"><h2>Dúvidas sobre a empresa</h2>{faq_html(SOBRE_FAQ)}</section>'''),
    'resultados': dict(
        titulo='Resultados e trabalhos da Liga do Marketing, para abrir e conferir', migalha='Resultados', tipo='CollectionPage',
        desc='Números com a origem ao lado, depoimento de cliente e sites no ar para você abrir. O que a Liga do Marketing já fez, sem promessa de resultado igual.',
        faq=None, corpo=f'''<div class="dupla"><div><h1>Resultados para abrir e conferir</h1>
<p class="lead">Aqui estão os números, os trabalhos e o depoimento que a Liga do Marketing pode mostrar em público. Ao lado de cada número está de onde ele vem.</p></div>
<img src="/img/barao-do-roi-s.webp" alt="Barão do ROI, o herói da Liga que cuida dos números" width="440" height="782"></div>
<section><h2>Os números, e de onde eles vêm</h2><div class="num"><div><b>+393%</b>de visualizações no perfil do Ighor, nos primeiros 30 dias de post automático.</div><div><b>0 dias</b>sem post no mesmo perfil desde 6 de outubro de 2026.</div><div><b>300 mil+</b>reais por mês em clínicas atendidas pelo Ighor. Elas vendiam 25 mil, e a mudança levou menos de um ano.</div></div>
<p style="margin-top:26px">O perfil do Ighor, <a href="https://instagram.com/o.ighormiranda" target="_blank" rel="noopener">@o.ighormiranda</a>, é o nosso laboratório: o que funciona ali vai para o cliente. São resultados destes casos. A sua empresa tem outro ponto de partida e outro ritmo, por isso a gente não promete número.</p></section>
<section><h2>Quem já trabalha com a Liga</h2><blockquote><p>Eu odeio produzir conteúdo. E eu consegui tornar um ajudador.</p></blockquote><p style="margin-top:16px"><b>Lucão Mendanha</b>, mentor de neuromarketing e cliente da Liga. <a href="https://365.ligadomarketing.com/">Ver o vídeo dele na página da Presença 365</a></p></section>
<section><h2>Sites que estão no ar</h2><p>Abra no celular e role a página. Cada um conta a história de quem compra, e diz ao lado se é cliente, empresa do grupo ou demonstração.</p>{obras(SITES)}<p style="margin-top:24px"><a href="https://site.ligadomarketing.com/portfolio">Ver o portfólio completo</a></p></section>
<section><h2>Como a gente mede</h2><ul><li><b>Antes:</b> no começo, a gente guarda os números do seu perfil, com data.</li><li><b>Durante:</b> o relatório mostra o que mudou, em língua de dono.</li><li><b>Em público:</b> caso de cliente só aparece aqui com autorização dele, com o período e a origem do número.</li></ul></section>'''),
    'criacao-de-sites': dict(
        titulo='Criação de sites e páginas de venda | Liga do Marketing', migalha='Criação de sites', tipo='WebPage',
        desc='Site ou página de venda com texto, desenho e publicação, rápido no celular e pronto para o Google ler. Veja seis sites no ar e peça um diagnóstico grátis.',
        faq=SITES_FAQ, corpo=f'''<div class="dupla"><div><h1>Site que conta a sua história e chama para comprar</h1>
<p class="lead">A Liga do Marketing cria sites e páginas de venda para empresas: escreve o texto, desenha, publica e deixa pronto para o Google ler. O atendimento é online, em todo o Brasil.</p>
<a class="b" href="{wa('Olá! Vi o site da Liga e quero um site para a minha empresa. Pode me mandar o diagnóstico grátis?')}" target="_blank" rel="noopener">Quero um site para a minha empresa</a><a class="b o" href="#sites">Ver sites no ar</a></div>
<img src="/img/grafite-s.webp" alt="Grafite, o herói da Liga que desenha posts e sites" width="440" height="782"></div>
<section><h2>Site ou página de venda: qual você precisa?</h2><div class="tab" tabindex="0" role="region" aria-label="Comparação entre site e página de venda"><table><thead><tr><th scope="col">Situação</th><th scope="col">Página de venda</th><th scope="col">Site completo</th></tr></thead><tbody>
<tr><th scope="row">Para que serve</th><td>Vender uma oferta só</td><td>Apresentar a empresa e cada serviço</td></tr>
<tr><th scope="row">De onde vem a visita</th><td>Anúncio, Instagram ou WhatsApp</td><td>Google, indicação e IAs</td></tr>
<tr><th scope="row">Quantas páginas</th><td>Uma</td><td>Uma para a empresa e uma para cada serviço</td></tr>
<tr><th scope="row">Combina com</th><td><a href="/trafego-pago/">Gestão de anúncios</a></td><td><a href="/seo-e-geo/">SEO e GEO</a></td></tr></tbody></table></div></section>
<section id="sites"><h2>Seis sites para abrir agora</h2><p>Abra no celular e role. É assim que a maioria dos seus clientes vai ver.</p>{obras(SITES)}</section>
<section><h2>O que entra em todo site da Liga</h2><ul><li><b>Texto feito para o seu cliente,</b> em palavra simples, com um próximo passo claro.</li><li><b>Abertura rápida no celular.</b> Este site que você está lendo segue a mesma regra.</li><li><b>Texto que o Google lê.</b> Nada de informação importante presa dentro de imagem.</li><li><b>Botão de WhatsApp medido,</b> para você saber quantas pessoas tocaram.</li><li><b>Domínio e acessos no nome da sua empresa.</b></li></ul></section>
<section id="faq"><h2>Dúvidas antes de fazer o site</h2>{faq_html(SITES_FAQ)}</section>'''),
}

MENU = '<header class="t"><a class="logo" href="/"><img src="/logo-liga.svg" alt="" width="30" height="34">Liga do Marketing</a><a class="lk2" href="/#servicos">Serviços</a><a class="lk2" href="/resultados/">Resultados</a><a class="lk2" href="/sobre/">Sobre</a><a class="lk2" href="/blog/">Blog</a><a href="{d}" target="_blank" rel="noopener">Diagnóstico grátis</a></header>'
RODAPE = '''<footer><p>{f}</p><p>Serviços: <a href="/midia-social/">Instagram todo dia</a> · <a href="/trafego-pago/">Anúncios</a> · <a href="/seo-e-geo/">SEO e GEO</a> · <a href="/criacao-de-sites/">Criação de sites</a> · <a href="https://superagentes.ligadomarketing.com/">Mentoria e superagentes</a></p><p>A Liga: <a href="/sobre/">Sobre</a> · <a href="/resultados/">Resultados</a> · <a href="/blog/">Blog</a> · <a href="/ighor-miranda/">Ighor Miranda</a> · <a href="/privacidade/">Privacidade</a></p><p>WhatsApp <a href="https://wa.me/5521998867022">(21) 99886-7022</a> · <a href="mailto:adm@ligadomarketing.com">adm@ligadomarketing.com</a> · CNPJ 46.135.649/0001-10</p></footer>'''
MES = 'janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split()


def rotula(corpo):
    """No celular a tabela vira lista: cada célula leva o nome da coluna dela."""
    def tab(m):
        col = re.findall(r'<th scope="col">(.*?)</th>', m[0])
        def linha(l):
            n = iter(col[1:])
            return re.sub('<td>', lambda _: f'<td data-l="{next(n)}">', l[0])
        return re.sub(r'<tr><th scope="row">.*?</tr>', linha, m[0], flags=re.S)
    return re.sub(r'<table>.*?</table>', tab, corpo, flags=re.S)


def pagina(slug, data, base, grafo_base, faq_ld, pixel):
    p = PAGINAS[slug]
    url = f'{base}/{slug}/'
    a, m, d = data.split('-')
    grafo = grafo_base + [
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Liga do Marketing', 'item': base + '/'},
                                                        {'@type': 'ListItem', 'position': 2, 'name': p['migalha'], 'item': url}]},
        {'@type': p['tipo'], 'url': url, 'name': p['titulo'], 'description': p['desc'], 'inLanguage': 'pt-BR', 'dateModified': data,
         'isPartOf': {'@id': base + '/#site'}, 'about': {'@id': base + '/#org'}, 'author': {'@id': base + '/ighor-miranda/#ighor'}}]
    if slug == 'criacao-de-sites':
        grafo.append({'@type': 'Service', 'name': 'Criação de sites e páginas de venda', 'serviceType': 'Criação de sites', 'provider': {'@id': base + '/#org'}, 'areaServed': ['Brasil', 'Estados Unidos'], 'url': url})
    if p['faq']: grafo.append(faq_ld(p['faq']))
    t, ds = html.escape(p['titulo']), html.escape(p['desc'])
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{ds}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Liga do Marketing"><meta property="og:locale" content="pt_BR"><meta property="og:url" content="{url}"><meta property="og:title" content="{t}"><meta property="og:description" content="{ds}">
<meta property="og:image" content="{base}/img/og-liga.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.png" sizes="96x96" type="image/png"><link rel="apple-touch-icon" href="/favicon-180.png">
<link rel="preload" as="font" type="font/woff2" href="/fonts/condensed-800.woff2" crossorigin><link rel="preload" as="font" type="font/woff2" href="/fonts/barlow-400.woff2" crossorigin>
<style>
{CSS}</style>
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': grafo}, ensure_ascii=False).replace('</', '<\\/')}</script>
{pixel}
</head>
<body>
{MENU.format(d=DIAG)}
<main><p class="mig"><a href="/">Liga do Marketing</a> / {p['migalha']}</p>
{rotula(p['corpo'])}
<section><h2>Comece por uma conversa</h2><p>A gente olha o seu Instagram, o seu site e os seus anúncios e diz o que arrumar primeiro. É grátis, pelo WhatsApp.</p><a class="b" href="{DIAG}" target="_blank" rel="noopener">Quero um diagnóstico grátis</a>
<p class="ass">Página escrita pelo time da Liga e assinada por <a href="/ighor-miranda/">Ighor Miranda</a>. Atualizada em {int(d)} de {MES[int(m) - 1]} de {a}.</p></section></main>
{RODAPE.format(f=FRASE)}
<script>document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href*="wa.me/"]');if(a&&window.fbq)fbq('track','Contact',{{content_name:'{slug}: '+a.textContent.trim().slice(0,60)}})}})</script>
</body>
</html>
'''
