var TILT=.32,WAVES=[["#064E3B",.55,.66,.05,170,22,.9,22,0],["#0B7A55",.7,.70,.045,90,18,1.3,17,1.4],["#14A877",.9,.69,.04,0,1,1.7,19,2.2],["#1450A0",.6,.76,.05,60,14,1.1,15,3.1],["#B9975B",.85,.73,.035,0,1,2.0,21,4.0]];
/* portal waves: layered ribbons that move with scroll (parallax), breathe slowly and follow the mouse a little. Static when the system asks for reduced motion. */
(function(){var c=document.getElementById('waves');if(!c||!c.getContext)return;var x=c.getContext('2d'),W=0,H=0,dpr=1,mx=0,my=0,tx=0,ty=0,sy=0,last=0,run=true,mob=false;
var RM=matchMedia('(prefers-reduced-motion: reduce)');
var L=WAVES;/* [color, alpha, base(0-1 of height), amp, thickness, fibres, parallax, breath period (s), phase] */
function size(){mob=innerWidth<700;dpr=Math.min(devicePixelRatio||1,mob?1:1.5);W=innerWidth;H=innerHeight;c.width=W*dpr;c.height=H*dpr;x.setTransform(dpr,0,0,dpr,0,0);draw(performance.now())}
function ha(h,a){return 'rgba('+parseInt(h.slice(1,3),16)+','+parseInt(h.slice(3,5),16)+','+parseInt(h.slice(5,7),16)+','+a+')'}
function yAt(l,u,f,ph,base,amp){return base+Math.sin(u*4.6+ph)*amp+Math.sin(u*1.9-ph*0.7+f*0.05)*amp*0.7-(u-0.5)*H*TILT+tx*l[6]*14*Math.sin(u*3)}
function draw(t){x.clearRect(0,0,W,H);var s=t/1000;x.globalCompositeOperation='lighter';var fade=mob?0.55:1;
 for(var i=0;i<L.length;i++){var l=L[i],sp=l[6],br=1+0.16*Math.sin(s*2*Math.PI/l[7]+l[8]),ph=l[8]+sy*0.0018*sp+s*0.06;
  var base=H*l[2]+Math.sin(sy/1000*sp*2+l[8])*H*0.06+ty*sp*14,amp=l[3]*Math.min(H,900)*br,n=l[5],th=l[4];
  var g=x.createLinearGradient(0,0,W,0);g.addColorStop(0,ha(l[0],0));g.addColorStop(mob?0.2:0.3,ha(l[0],mob?.5:.22));g.addColorStop(mob?0.5:0.58,l[0]);g.addColorStop(0.94,l[0]);g.addColorStop(1,ha(l[0],0));x.strokeStyle=g;x.lineCap='round';
  if(th){x.globalAlpha=l[1]*0.16*fade;x.lineWidth=th*0.9;x.beginPath();for(var px=-20;px<=W+20;px+=18){var y=yAt(l,px/W,n/2,ph,base,amp);px===-20?x.moveTo(px,y):x.lineTo(px,y)}x.stroke()}
  for(var f=0;f<n;f++){var k=n>1?f/(n-1):0,off=n>1?(k-0.5)*th:0,a=l[1]*fade*(n>1?(0.25+0.75*Math.sin(Math.PI*k)):1);x.globalAlpha=a;x.lineWidth=n>1?1:1.8;x.beginPath();
   for(var px=-20;px<=W+20;px+=14){var u=px/W,y=yAt(l,u,f,ph,base,amp)+off*(0.55+0.45*Math.sin(u*3.3+ph));px===-20?x.moveTo(px,y):x.lineTo(px,y)}
   x.stroke()}}
 x.globalAlpha=1;x.globalCompositeOperation='source-over'}
function loop(t){if(!run)return;requestAnimationFrame(loop);if(t-last<33)return;last=t;tx+=(mx-tx)*0.05;ty+=(my-ty)*0.05;draw(t)}
addEventListener('resize',size);addEventListener('scroll',function(){sy=scrollY;if(RM.matches)draw(0)},{passive:true});
addEventListener('pointermove',function(e){mx=e.clientX/W-0.5;my=e.clientY/H-0.5},{passive:true});
document.addEventListener('visibilitychange',function(){run=!document.hidden&&!RM.matches;if(run)requestAnimationFrame(loop)});
size();run=!RM.matches;if(run)requestAnimationFrame(loop);})();
