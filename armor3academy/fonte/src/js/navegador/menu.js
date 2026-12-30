/* Abre e fecha o menu do celular. */
var drawer=document.getElementById('drawer'),mb=document.getElementById('menuBtn');
function closeDrawer(){drawer.classList.remove('open');mb.setAttribute('aria-expanded','false')}
mb.addEventListener('click',function(){var o=drawer.classList.toggle('open');mb.setAttribute('aria-expanded',o)});
