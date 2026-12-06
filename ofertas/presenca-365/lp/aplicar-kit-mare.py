import sys,re
src,dst,base=sys.argv[1],sys.argv[2],sys.argv[3]
s=open(src).read()
def one(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
I=lambda n: base+n
css='''
/* ===== kit Maré Alta (dez/2026) ===== */
.stage{background:#07050B}
.heroImg{position:absolute;inset:0;z-index:0;pointer-events:none}
.heroImg picture,.heroImg img{display:block;width:100%;height:100%}
.heroImg img{object-fit:cover;object-position:70% 50%;border-radius:0!important;box-shadow:none!important;max-height:none!important;aspect-ratio:auto!important}
.heroImg::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(7,5,11,.92) 0%,rgba(7,5,11,.7) 38%,rgba(7,5,11,0) 62%)}
.heroImg .who{display:none}
.heroGrid{grid-template-columns:minmax(0,1fr) minmax(0,.9fr)}
.heroGrid .heroTxt{grid-column:1;grid-row:1}
.headTop{display:flex;align-items:center;gap:14px}
.mood{flex:none;width:clamp(64px,7vw,96px);height:clamp(64px,7vw,96px);aspect-ratio:1;border-radius:50%;object-fit:cover;border:2px solid rgba(140,120,255,.7);box-shadow:0 0 0 6px rgba(78,73,193,.15),0 0 48px rgba(140,90,255,.55)}
.fxs{position:relative;overflow:hidden}
.fxs>.wrap{position:relative;z-index:1}
.fxbg{position:absolute;z-index:0;pointer-events:none;width:min(760px,80vw);aspect-ratio:1;right:-12%;top:50%;transform:translateY(-50%);background:var(--fx) center/contain no-repeat;mix-blend-mode:screen;opacity:.42}
.fxbg.l{right:auto;left:-14%}
.does .pose{width:auto;max-height:560px;aspect-ratio:auto;border-radius:0;object-fit:contain;margin-inline:auto;filter:brightness(1.3) saturate(1.1) drop-shadow(0 0 40px rgba(140,90,255,.5))}
.does>.pose{background:radial-gradient(closest-side,rgba(110,70,255,.35),transparent)}
.plan.main .fly{position:absolute;right:-18px;top:-8px;width:130px;opacity:.95;pointer-events:none;z-index:0}
.plan.main>*:not(.wv):not(.fly){position:relative;z-index:1}
.finalGrid .pose{max-height:640px;border-radius:0;filter:drop-shadow(0 0 50px rgba(140,90,255,.45))}
.pose,.plan.main .fly{-webkit-mask-image:radial-gradient(ellipse 50% 50% at 50% 50%,#000 62%,transparent 100%);mask-image:radial-gradient(ellipse 50% 50% at 50% 50%,#000 62%,transparent 100%)}
@supports (animation-timeline:view()){
 @media (prefers-reduced-motion:no-preference){
  .fxbg{animation:fxburst linear both;animation-timeline:view();animation-range:entry 0% cover 50%}
  @keyframes fxburst{from{opacity:0;transform:translateY(-38%) scale(.6) rotate(-8deg);filter:blur(10px) brightness(2)}to{opacity:.42;transform:translateY(-50%) scale(1) rotate(0);filter:none}}
 }
}
@media (max-width:760px){
 .heroImg::after{background:linear-gradient(180deg,rgba(7,5,11,.6) 0%,rgba(7,5,11,.55) 40%,rgba(7,5,11,.05) 70%)}
 .heroImg img{object-position:50% 100%}
 .heroTxt{padding-top:24px}
 .mood{width:60px;height:60px}
 .tide .cals{display:none}
 .does .pose{max-height:none;width:min(58vw,230px);height:auto;filter:brightness(1.35) saturate(1.15) drop-shadow(0 0 40px rgba(140,90,255,.6))}
 .does{gap:20px}
 .fxbg{width:120vw;right:-40%;opacity:.3}
 .plan.main .fly{width:96px}
}
'''
one('</style>\n\n<div class="wrap top">', css+'</style>\n\n<div class="wrap top">')
# hero
s=re.sub(r'<img src="[^"]*mare-grafico\.jpg"[^>]*>',
 f'<picture><source media="(max-width:760px)" srcset="{I("hero-9x16.webp")}"><img src="{I("hero-16x9.webp")}" alt="A Maré Alta de mãos na cintura, com a onda violeta virando um gráfico que sobe" width="1672" height="941"></picture>',s,count=1)
# move heroImg out of grid: keep, CSS absolute. need stage positioned (already relative)
moods={'O problema':('brava','A Maré Alta brava'),'Como começa':('pensativa','A Maré Alta pensando, com a mão no queixo'),
 'Lista de contatos inclusa':('piscando','A Maré Alta piscando'),'Na ponta do lápis':('determinada','A Maré Alta séria e confiante'),
 'O combinado':('confiante','A Maré Alta confiante'),'Ainda ficou dúvida?':('explicando','A Maré Alta explicando, com a mão aberta')}
for tag,(n,alt) in moods.items():
    one(f'<span class="tag">{tag}</span>', f'<div class="headTop"><img class="mood" src="{I("expr-"+n+".webp")}" alt="{alt}" width="360" height="360" loading="lazy"><span class="tag">{tag}</span></div>')
# does pose
s=re.sub(r'<img class="reveal" src="[^"]*mare-rosto\.jpg"[^>]*>', f'<img class="reveal pose" src="{I("pose-celular.webp")}" alt="A Maré Alta postando pelo celular" width="170" height="620" loading="lazy">',s,count=1)
# fx backgrounds: proof section and plans
one('<section class="block">\n  <div class="wtop ink" aria-hidden="true"><svg viewBox="0 0 1200 48" preserveAspectRatio="none"><path d="M0,22 C220,46 420,2 640,26 C860,48 1040,6 1200,28 L1200,48 L0,48Z"/></svg></div>\n  <div class="wrap">\n    <div class="head reveal">\n      <span class="tag">Testei em mim primeiro</span>',
 f'<section class="block fxs">\n  <div class="fxbg" style="--fx:url({I("efeito-grafico.webp")})" aria-hidden="true"></div>\n  <div class="wtop ink" aria-hidden="true"><svg viewBox="0 0 1200 48" preserveAspectRatio="none"><path d="M0,22 C220,46 420,2 640,26 C860,48 1040,6 1200,28 L1200,48 L0,48Z"/></svg></div>\n  <div class="wrap">\n    <div class="head reveal">\n      <span class="tag">Testei em mim primeiro</span>')
one('<section class="block band" id="planos">', f'<section class="block band fxs" id="planos">\n  <div class="fxbg l" style="--fx:url({I("efeito-onda.webp")})" aria-hidden="true"></div>')
one('<div class="plan main reveal" style="--h:52%">', f'<div class="plan main reveal" style="--h:52%">\n        <img class="fly" src="{I("pose-voando.webp")}" alt="" width="247" height="680" loading="lazy">')
# final
s=re.sub(r'<img class="reveal" src="[^"]*mare-corpo\.jpg"[^>]*>', f'<img class="reveal pose" src="{I("pose-grafico.webp")}" alt="A Maré Alta erguendo o braço, com a onda virando um gráfico que sobe" width="283" height="760" loading="lazy">',s,count=1)
one('<section class="block final">', f'<section class="block final fxs">\n  <div class="fxbg" style="--fx:url({I("efeito-onda.webp")})" aria-hidden="true"></div>')
one('<div class="vid"><!--VIDEO_LUCAO--></div>', f'<div class="vid"><video controls playsinline preload="none" poster="{I("lucao-capa.jpg")}" width="720" height="1280"><source src="{I("lucao.mp4")}" type="video/mp4">Seu navegador não toca este vídeo.</video></div>')
open(dst,'w').write(s)
print('ok')
