/* r = página atual: {l: idioma, id: rota, art: artigo ou null, per: pessoa ou null} */
/* Menu do topo (computador). Os itens vêm de NAV, em base/rotas.js. */
function menu(r){return NAV.map(function(id){return '<a href="'+href(id,r.l)+'"'+(id===r.id?' aria-current="page"':'')+'>'+esc(C[r.l].nav[id])+'</a>'}).join('')}
/* Endereço da página atual em outro idioma. */
function hrefIn(r,l){return r.art?artHref(r.art,l):r.per?personHref(r.per,l):href(r.id,l)}
/* Seletor EN, ES, PT. */
function languages(r){return ['en','es','pt'].map(function(x){return '<a href="'+hrefIn(r,x)+'" lang="'+x+'" hreflang="'+x+'"'+(x===r.l?' aria-current="true"':'')+'>'+x.toUpperCase()+'</a>'}).join('')}
/* Menu do celular (abre pelo botão Menu). */
function drawerMenu(r){return ['home'].concat(NAV).concat(['faq']).map(function(id){return '<a href="'+href(id,r.l)+'">'+esc(C[r.l].nav[id])+'</a>'}).join('')+'<div class="langs">'+languages(r)+'</div>'}
