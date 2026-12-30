var PAGES={
 home:function(l){var t=C[l],h=t.home;
  return story([
   step({b:1,i:'',html:'<p class="kicker">'+esc(h.kicker)+'</p><h1 class="hero-title" lang="en">Knowledge protects.<em>Opportunity transforms.</em></h1><p class="lead">'+esc(h.text)+'</p><p class="support">'+esc(h.support)+'</p><div class="btns"><a class="btn primary" href="'+href('learn',l)+'">'+esc(t.start)+'</a><a class="btn ghost" href="'+href('partners',l)+'">'+esc(t.bring)+'</a></div>'}),
   step({b:2,i:'',html:'<h2>'+esc(h.who_h)+'</h2><p>'+esc(h.who)+'</p>'}),
   step({b:3,i:'',html:'<h2>'+esc(h.fr_h)+'</h2>'+ul(h.fr)+'<div class="btns"><a class="btn ghost" href="'+href('programs',l)+'">'+esc(h.fr_cta)+'</a></div>'}),
   step({i:'steps',html:'<h2>'+esc(h.how_h)+'</h2><p>'+esc(h.how)+'</p>'}),
   step({i:'calendar',html:'<h2>'+esc(h.ws_h)+'</h2><p>'+esc(h.ws)+'</p><div class="btns"><a class="btn ghost" href="'+href('workshops',l)+'">'+esc(h.ws_cta)+'</a></div>'}),
   step({i:'hands',html:'<h2>'+esc(h.pa_h)+'</h2><p>'+esc(h.pa)+'</p><div class="btns"><a class="btn brass" href="'+href('partners',l)+'">'+esc(t.bring)+'</a></div>'}),
   step({i:'question',html:'<h2>'+esc(h.fq_h)+'</h2>'+t.faq.q.slice(0,3).map(function(q){return '<details><summary>'+esc(q[0])+'</summary><p>'+esc(q[1])+'</p></details>'}).join('')+'<div class="btns"><a class="btn ghost" href="'+href('faq',l)+'">'+esc(h.fq_all)+'</a></div>'}),
   step({i:'compass',html:'<h2>'+esc(h.end_h)+'</h2><p>'+esc(h.end)+'</p><div class="btns"><a class="btn primary" href="'+href('learn',l)+'">'+esc(t.start)+'</a></div>'})
  ],'')},
 about:function(l){var a=C[l].about;return head('Armor 3 Academy',a.h,a.intro)+story(a.s.map(function(s){return step({i:s.i,html:'<h2>'+esc(s.h)+'</h2>'+(s.p?'<p>'+esc(s.p)+'</p>':'')+(s.l?ul(s.l):'')})}).concat([step({i:'people',html:peopleBlock(l)}),step({i:'hands',html:'<h2>'+esc(C[l].nav.partners)+'</h2><p>'+esc(C[l].home.pa)+'</p><div class="btns"><a class="btn brass" href="'+href('partners',l)+'">'+esc(a.cta)+'</a></div>'})]))},
 programs:function(l){var a=C[l].programs;return head('Armor 3 Academy',a.h,a.intro)+story(a.s.map(function(s){return step({i:s.i,html:'<h2>'+esc(s.h)+'</h2><p>'+esc(s.p)+'</p><div class="btns"><a class="btn ghost" href="'+href(s.to,l)+'">'+esc(s.c)+'</a></div>'})}))},
 learn:function(l){var a=C[l].learn;return head('Armor 3 Academy',a.h,a.intro)+'<div class="blogwrap">'+blogList(l)+'</div>'+story(a.topics.map(function(s,k){var n=ART.filter(function(x){return x.topic===k});return step({i:s.i,html:(n.length?'':'<span class="tag">'+esc(a.soon)+'</span>')+'<h2>'+esc(s.h)+'</h2><p>'+esc(s.p)+'</p>'+(n.length?'<ul>'+n.map(function(x){return '<li><a href="'+artHref(x,l)+'">'+esc(x[l].t)+'</a></li>'}).join('')+'</ul>':'')})}).concat([step({i:'play',html:'<h2>'+esc(a.vid_h)+'</h2><div class="video"><div>'+icon('play').replace('stroke="#0B3D2E"','stroke="#D2B46E"')+'<p>'+esc(a.vid)+'</p><p><a href="'+YT+'" target="_blank" rel="noopener">'+esc(a.vid_c)+' @Armor3Academy</a></p></div></div>'+fixed(l)})]))},
 workshops:function(l){var a=C[l].workshops;return head('Armor 3 Academy',a.h,a.intro)+story([step({i:'calendar',html:'<div class="empty"><strong>'+esc(a.empty_h)+'</strong><p>'+esc(a.empty)+'</p></div>'}),step({i:'people',html:'<h2>'+esc(a.fmt_h)+'</h2>'+ul(a.fmt)}),step({i:'mail',html:'<h2>'+esc(a.notify_h)+'</h2>'+form('notify',l)})])},
 careers:function(l){var a=C[l].careers;return head('Armor 3 Academy',a.h,a.intro)+story(a.s.map(function(s){return step({i:s.i,html:'<h2>'+esc(s.h)+'</h2>'+(s.l?ul(s.l):'')+(s.form?form(s.form,l):'')})}))},
 partners:function(l){var a=C[l].partners;return head('Armor 3 Academy',a.h,a.intro)+story(a.s.map(function(s){return step({i:s.i,html:'<h2>'+esc(s.h)+'</h2>'+(s.l?ul(s.l):'')+(s.form?form(s.form,l):'')})}))},
 faq:function(l){var a=C[l].faq;return head('Armor 3 Academy',a.h,a.intro)+story([step({i:'question',html:a.q.map(function(q){return '<details><summary>'+esc(q[0])+'</summary><p>'+esc(q[1])+'</p></details>'}).join('')+fixed(l)})])},
 contact:function(l){var a=C[l].contact;return head('Armor 3 Academy',a.h,a.intro)+story([step({i:'mail',html:form('contact',l)})])},
 privacy:function(l){return legal(l,'privacy')},terms:function(l){return legal(l,'terms')},disclaimer:function(l){return legal(l,'disclaimer')}
};
function legal(l,k){var a=C[l][k];return head('Armor 3 Academy',a.h,'')+story([step({i:'scale',html:'<span class="draft">'+esc(C[l].legalDraft)+'</span><p>'+esc(a.p)+'</p>'})])}
