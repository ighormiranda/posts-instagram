/* Acende cada bloco e troca o ícone conforme a rolagem. */
var steps=[],stageIc=null,stageEm=null;
function setupStory(){steps=[].slice.call(document.querySelectorAll('.step'));stageIc=document.querySelector('.stage .ic');stageEm=document.querySelector('.stage .em');apply(0)}
var lastI=-1;
function apply(i){if(!steps.length)return;var s=steps[i];steps.forEach(function(x,k){x.classList.toggle('on',k===i)});
 var build=+(s.dataset.build||0),ic=s.dataset.icon;var em=stageEm;if(!em)return;
 var e1=em.querySelector('.e1'),e2=em.querySelector('.e2'),e3=em.querySelector('.e3');
 if(build||!ic){em.classList.remove('dim');var b=build||3;e1.style.opacity=1;e2.style.opacity=1;e2.style.transform=b>=2?'translate(-50%,-50%) scale(1)':'translate(-50%,-50%) scale(.86)';e3.style.opacity=b>=3?1:0;e3.style.transform=b>=3?'scale(1)':'scale(.92)';em.style.opacity=1;stageIc.style.opacity=0}
 else{em.style.opacity=.06;em.classList.add('dim');e2.style.opacity=1;e3.style.opacity=1;if(i!==lastI){stageIc.style.opacity=0;setTimeout(function(){stageIc.innerHTML=icon(ic);stageIc.style.opacity=1},180)}}
 lastI=i}
function onScroll(){document.body.classList.toggle('scrolled',scrollY>60);if(!steps.length)return;var mid=innerHeight*0.55,best=0,bd=1e9;steps.forEach(function(s,k){var r=s.getBoundingClientRect();var d=Math.abs((r.top+r.bottom)/2-mid);if(r.top<mid&&r.bottom>mid)d=0;if(d<bd){bd=d;best=k}});if(best!==lastI)apply(best)}
addEventListener('scroll',onScroll,{passive:true});addEventListener('resize',onScroll);
