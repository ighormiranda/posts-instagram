/* Rodapé. */
function footer(l){var t=C[l];var li=function(ids){return '<ul>'+ids.map(function(id){return '<li><a href="'+href(id,l)+'">'+esc(t.nav[id])+'</a></li>'}).join('')+'</ul>'};
 return '<div class="fgrid"><div><div class="brand" style="gap:12px;display:flex;align-items:center"><span class="mark" style="width:34px;height:54px"><img src="/assets/brand/simbolo-academy.svg" alt="" width="34" height="54"></span><img class="wmi" style="height:40px" src="/assets/brand/wordmark-academy-creme.svg" alt="" width="125" height="40"></div><p class="slogan" lang="en">Knowledge protects. Opportunity transforms.</p><p style="margin-top:8px;font-size:16px">'+esc(t.line)+'</p></div>'
 +'<div><h2 class="fh">'+esc(t.foot.explore)+'</h2>'+li(['about','programs','learn','workshops','careers','partners','faq','contact'])+'</div>'
 +'<div><h2 class="fh">'+esc(t.foot.legal)+'</h2>'+li(['privacy','terms','disclaimer'])+'<h2 class="fh" style="margin-top:22px">'+esc(t.foot.follow)+'</h2><ul><li><a href="'+IG+'" target="_blank" rel="noopener">Instagram @armor3academy</a></li><li><a href="'+YT+'" target="_blank" rel="noopener">YouTube @Armor3Academy</a></li></ul></div></div>'
 +'<p class="fline">'+esc(t.inst)+'</p>'}
/* Link "Continue em", no fim de cada página. */
function nextLink(l,id){var i=ORDER.indexOf(id);if(i<0)return '';var n=ORDER[(i+1)%ORDER.length];return '<div class="next"><a href="'+href(n,l)+'"><span><small>'+esc(C[l].next)+'</small><br><b>'+esc(C[l].nav[n])+'</b></span><span aria-hidden="true" style="font:600 40px var(--serif);color:var(--brass)">&rarr;</span></a></div>'}
