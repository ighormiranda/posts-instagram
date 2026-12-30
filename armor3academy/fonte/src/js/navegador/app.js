/* Troca de página e de idioma sem recarregar. */
var app=document.getElementById('app'),cur={l:'en',id:'home'};
function parse(){var m,l;if(PM){var pm=location.pathname.match(/^\/(?:(es|pt)(?:\/|$))?([^\/]*)\/?([^\/]*)/);m=pm?[0,pm[1]||'en',pm[2]||'',pm[3]||'']:null;l=m?m[1]:'en'}else{m=(location.hash||'').match(/^#\/(en|es|pt)\/?([^\/]*)\/?([^\/]*)/);l=m?m[1]:null}
 if(!l){var n=(navigator.language||'en').slice(0,2);l='en';if(!location.hash&&(n==='es'||n==='pt'))l=n}
 var s=m?m[2]:'';var r=R.filter(function(x){return x.s[l]===s})[0]||R[0];var sub=m?m[3]:'';var art=(r.id==='learn'&&sub)?artBySlug(l,sub):null;var per=(r.id==='about'&&sub)?personBySlug(sub):null;return {l:l,id:r.id,art:art,per:per}}
function render(){
 cur=parse();var r=cur,l=r.l,t=C[l],$=function(id){return document.getElementById(id)};document.documentElement.lang=l;
 app.innerHTML=pageBody(r);
 $('nav').innerHTML=menu(r);$('langs').innerHTML=languages(r);$('drawer').innerHTML=drawerMenu(r);
 $('ctaTop').textContent=t.start;$('ctaTop').href=href('learn',l);
 document.querySelector('[data-home]').href=href('home',l);
 $('menuBtn').textContent=t.menu;$('skip').textContent=t.skip;$('hintTxt').textContent=t.scroll;
 $('footer').innerHTML=footer(l);document.title=pageTitle(r);
 closeDrawer();document.body.classList.remove('scrolled');document.body.classList.toggle('nohint',pageNoHint(r));window.scrollTo(0,0);
 bindForms();bindBlog(l);setupStory();onScroll();setHead();
}
function meta(sel,attr,val,mk){var e=document.head.querySelector(sel);if(!e){e=document.createElement(mk[0]);for(var k in mk[1])e.setAttribute(k,mk[1][k]);document.head.appendChild(e)}e.setAttribute(attr,val)}
function setHead(){if(!PM)return;var r=cur,d=pageDescription(r);
 function u(x){return ORIGIN+hrefIn(r,x)}
 meta('meta[name=description]','content',d,['meta',{name:'description'}]);
 meta('meta[property="og:description"]','content',d,['meta',{property:'og:description'}]);
 meta('meta[property="og:title"]','content',document.title,['meta',{property:'og:title'}]);
 meta('meta[property="og:url"]','content',u(r.l),['meta',{property:'og:url'}]);
 meta('link[rel=canonical]','href',u(r.l),['link',{rel:'canonical'}]);
 ['en','es','pt'].forEach(function(x){meta('link[rel=alternate][hreflang='+x+']','href',u(x),['link',{rel:'alternate',hreflang:x}])});
 meta('link[rel=alternate][hreflang=x-default]','href',u('en'),['link',{rel:'alternate',hreflang:'x-default'}])}
if(PM){document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="/"]');if(!a||a.target||e.ctrlKey||e.metaKey||e.shiftKey||e.button)return;e.preventDefault();if(a.getAttribute('href')!==location.pathname)history.pushState(null,'',a.getAttribute('href'));render()});addEventListener('popstate',render)}
else addEventListener('hashchange',render);
render();
