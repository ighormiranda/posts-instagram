/* Rotas: cada página e o endereço dela em cada idioma. NAV = menu do topo. ORDER = ordem do "Continue em". */
var R=[
 {id:'home',    s:{en:'',                       es:'',                         pt:''}},
 {id:'about',   s:{en:'about',                  es:'sobre-nosotros',           pt:'sobre'}},
 {id:'programs',s:{en:'programs',               es:'programas',                pt:'programas'}},
 {id:'learn',   s:{en:'learn',                  es:'aprende',                  pt:'aprenda'}},
 {id:'workshops',s:{en:'workshops',             es:'talleres',                 pt:'workshops'}},
 {id:'careers', s:{en:'careers',                es:'carreras',                 pt:'carreiras'}},
 {id:'partners',s:{en:'partners',               es:'alianzas',                 pt:'parcerias'}},
 {id:'faq',     s:{en:'faq',                    es:'preguntas-frecuentes',     pt:'perguntas-frequentes'}},
 {id:'contact', s:{en:'contact',                es:'contacto',                 pt:'contato'}},
 {id:'privacy', s:{en:'privacy',                es:'privacidad',               pt:'privacidade'}},
 {id:'terms',   s:{en:'terms',                  es:'terminos',                 pt:'termos'}},
 {id:'disclaimer',s:{en:'educational-disclaimer',es:'aviso-educativo',         pt:'aviso-educacional'}}
];
var NAV=['about','programs','learn','workshops','careers','partners','contact'];
var ORDER=['home','about','programs','learn','workshops','careers','partners','faq','contact'];
function href(id,l){var r=R.filter(function(x){return x.id===id})[0];var s=r.s[l];if(PM)return '/'+(l==='en'?'':l+'/')+(s?s+'/':'');return '#/'+l+'/'+(s?s+'/':'')}
