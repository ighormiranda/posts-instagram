function ini(p){return p.name.split(' ').map(function(w){return w[0]}).join('')}
/* Só tem página própria quem já tem bio. */
function hasPage(p){return !p.pending&&!!p.en.bio}
/* Foto da pessoa ou, sem foto, as iniciais. */
function avatar(p,px,cls,lazy){return p.av?'<img src="'+p.av+'" alt="" width="'+px+'" height="'+px+'"'+(lazy?' loading="lazy"':'')+'>':'<span class="ini'+(cls?' '+cls:'')+'" aria-hidden="true">'+ini(p)+'</span>'}
function personBySlug(s){for(var k in PEOPLE)if(PEOPLE[k].slug===s&&hasPage(PEOPLE[k]))return PEOPLE[k];return null}
function personHref(p,l){return href('about',l)+p.slug+'/'}
function peopleBlock(l){var b=PL[l];
 return '<h2>'+esc(b.h)+'</h2><p>'+esc(b.p)+'</p><div class="pgrid">'+Object.keys(PEOPLE).filter(function(k){return !PEOPLE[k].pending}).map(function(k){var p=PEOPLE[k],pg=hasPage(p);
  return (pg?'<a class="pcard" href="'+personHref(p,l)+'">':'<div class="pcard">')+avatar(p,72,'',1)+'<span><b>'+esc(p.name)+'</b><br>'+esc(p[l].role)+(pg?'<br><small>'+esc(b.see)+' &rarr;</small>':'')+'</span>'+(pg?'</a>':'</div>')}).join('')+'</div>'}
function personPage(l,p){var b=PL[l],x=p[l];var mine=ART.filter(function(a){return a.author&&PEOPLE[a.author]===p});
 return '<article class="art person"><a class="backl" href="'+href('about',l)+'">&larr; '+esc(b.back)+'</a><p class="meta"><span class="draft">'+esc(b.draft)+'</span></p>'
 +'<div class="phead"><img src="'+p.img+'" alt="'+esc(p.name)+'" width="600" height="900" fetchpriority="high"><div><h1>'+esc(p.name)+'</h1><p class="sum">'+esc(x.role)+'<br><small>'+esc(x.org)+'</small></p>'+(x.city?'<p class="pbase">'+esc(b.base)+': '+esc(x.city)+'</p>':'')+'</div></div>'
 +'<p>'+esc(x.bio)+'</p>'+(x.more?'<p>'+esc(x.more)+'</p>':'')+'<h2>'+esc(b.contrib)+'</h2><p>'+esc(x.contrib)+'</p><h2>'+esc(b.spec)+'</h2><p>'+esc(x.spec)+'</p><h2>'+esc(b.ach)+'</h2><ul class="chk dot">'+x.ach.map(function(c){return '<li>'+esc(c)+'</li>'}).join('')+'</ul>'
 +(mine.length?'<h2>'+esc(b.arts)+'</h2><ul class="rel">'+mine.map(function(a){return '<li><a href="'+artHref(a,l)+'">'+esc(a[l].t)+'</a></li>'}).join('')+'</ul>':'')
 +(p.links.length?'<h2>'+esc(b.links)+'</h2><ul class="rel">'+p.links.map(function(k){return '<li><a href="'+k[1]+'" target="_blank" rel="noopener">'+esc(k[0])+'</a></li>'}).join('')+'</ul>':'')+'</article>'}
/* Assinatura no topo do artigo. */
function byline(l,a){if(!a.author)return '';var p=PEOPLE[a.author],pg=hasPage(p);
 return (pg?'<a class="byline" href="'+personHref(p,l)+'">':'<p class="byline">')+avatar(p,44)+'<span>'+esc(PL[l].by)+' <b>'+esc(p.name)+'</b><br><small>'+esc(p[l].role)+'</small></span>'+(pg?'</a>':'</p>')}
/* Caixa "Sobre o autor" no fim do artigo. */
function authorBox(l,a){if(!a.author)return '';var p=PEOPLE[a.author],b=PL[l],pg=hasPage(p);
 return '<div class="abox">'+avatar(p,88,'big',1)+'<div><small>'+esc(b.about)+'</small><h2>'+esc(p.name)+'</h2><p>'+esc(pg?p[l].bio:p[l].role)+'</p>'+(pg?'<a href="'+personHref(p,l)+'">'+esc(b.see)+' &rarr;</a>':'')+'</div></div>'}
