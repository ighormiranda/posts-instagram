/* Junta tudo que muda de uma página para outra. O build usa para gerar o HTML; o navegador usa ao trocar de página. */
function pageTitle(r){var t=C[r.l];return r.art?r.art[r.l].t+' | Armor 3 Academy':r.per?r.per.name+' | Armor 3 Academy':(r.id==='home'?'Armor 3 Academy | '+t.line.replace(/\.$/,''):t.nav[r.id]+' | Armor 3 Academy')}
function pageDescription(r){var t=C[r.l];return r.art?r.art[r.l].s:r.per?r.per[r.l].bio:(r.id==='home'?t.home.text:((t[r.id]||{}).intro||t.home.text))}
function pageBody(r){return r.art?article(r.l,r.art):r.per?personPage(r.l,r.per):PAGES[r.id](r.l)+nextLink(r.l,r.id)}
function pageNoHint(r){return !!(r.art||r.per||r.id!=='home')}
/* Todas as páginas do site, nos três idiomas. */
function allPages(){var out=[];['en','es','pt'].forEach(function(l){
 R.forEach(function(x){out.push({l:l,id:x.id,art:null,per:null})});
 ART.forEach(function(a){out.push({l:l,id:'learn',art:a,per:null})});
 Object.keys(PEOPLE).forEach(function(k){if(hasPage(PEOPLE[k]))out.push({l:l,id:'about',art:null,per:PEOPLE[k]})})});return out}
