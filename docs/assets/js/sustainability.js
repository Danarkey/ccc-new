/* Sustainability page: scroll-driven chapter motion and chapter jump bar. Loaded on about/sustainability only. */
(function(){
var RM = matchMedia('(prefers-reduced-motion: reduce)').matches; var D=document;
D.documentElement.classList.add('js'); if(RM) D.documentElement.classList.add('rm');
function $(s,c){return (c||D).querySelector(s);} function $$(s,c){return [].slice.call((c||D).querySelectorAll(s));}
function cl(v,a,b){return Math.max(a,Math.min(b,v));}
function prog(el){ var r=el.getBoundingClientRect(), vh=innerHeight; return (vh-r.top)/(vh+r.height); }
function band(el,a,b){ var r=el.getBoundingClientRect(), vh=innerHeight; return cl((vh*a - r.top)/(r.height*b),0,1); }
// reveal
var rv=$$('.shero .copy > *, .shero .journey span, .sec-head > div, .nums div, .rain .chap, .rain h2, .rain .lead, .food .plate, .fmap, .loopsec .grid > div:last-child > *, .checks div, .turtle, .trees, .cert, .ctaend');
rv.forEach(function(el){ el.classList.add('rv'); var i=Array.prototype.indexOf.call(el.parentNode.children,el); el.style.transitionDelay=(Math.min(i,6)*90)+'ms'; });
if(RM||!('IntersectionObserver' in window)) rv.forEach(function(e){e.classList.add('in');});
else { var io=new IntersectionObserver(function(es){es.forEach(function(e){ if(e.isIntersecting){e.target.classList.add('in'); io.unobserve(e.target);} });},{threshold:.15,rootMargin:'0px 0px -8% 0px'}); rv.forEach(function(e){io.observe(e);}); }
// count-up
function countUp(el){ var t=el.textContent, m=t.match(/[\d,]+/); if(!m) return; var target=parseInt(m[0].replace(/,/g,'')), pre=t.slice(0,m.index), post=t.slice(m.index+m[0].length), st=null;
  function step(ts){ if(!st) st=ts; var k=cl((ts-st)/1400,0,1); k=1-Math.pow(1-k,3); el.textContent=pre+Math.round(target*k).toLocaleString('en-AU')+post; if(k<1) requestAnimationFrame(step); }
  if(RM) return; el.textContent=pre+'0'+post; requestAnimationFrame(step); }
if('IntersectionObserver' in window){ var co=new IntersectionObserver(function(es){es.forEach(function(e){ if(e.isIntersecting){ countUp(e.target); co.unobserve(e.target);} });},{threshold:.6}); $$('.nums b').forEach(function(b){ co.observe(b); }); }
// journey bar
var chapters=[['ch-sun','01','Sun'],['ch-rain','02','Rain'],['ch-food','03','Food'],['ch-loopsec','04','Waste'],['ch-legacy','05','Legacy']];
var bar=D.createElement('nav'); bar.className='jbar'; bar.setAttribute('aria-label','Chapters');
bar.innerHTML=chapters.map(function(c){return '<a href="#'+c[0]+'"><b>'+c[1]+'</b><span>'+c[2]+'</span></a>';}).join(''); D.body.appendChild(bar);
$$('.shero .journey span').forEach(function(s,i){ s.style.cursor='pointer'; s.onclick=function(){ D.getElementById(chapters[i][0]).scrollIntoView({behavior:RM?'auto':'smooth'}); }; });
// sun slider knob
var slider=$('.slider'), track=$('.slider i'), stxt=$('.slider > span'), knob=D.createElement('b'); knob.className='knob'; track.appendChild(knob);
var sundot=$('.sundot'), sweep=$('.sweep'), lens=$('.lens2'), fimg=$('.facade > img'), facade=$('.facade');
var tankG=$('.rain__svg .water'), tankTxt=[].slice.call(D.querySelectorAll('.rain__svg text')).filter(function(t){return /full today/.test(t.textContent);})[0];
var steps=$$('.rain .steps li'), routes=$$('.fmap .route'), plates=$$('.food .plate'), ring=$('.loop__svg .ring'), R=175, C=2*Math.PI*R;
var treeC=$$('.tree__svg circle'), turtle=$('.turtle img'), hb=$('.shero .bg'), hc=$('.shero .copy');
steps.forEach(function(s){s.classList.remove('on');});
function fmt(h){ var hh=Math.floor(h), mm=Math.round((h-hh)*60/5)*5; if(mm==60){hh++;mm=0;} var ap=hh>=12?'pm':'am', h12=((hh+11)%12)+1; return h12+':'+(mm<10?'0':'')+mm+ap; }
function onScroll(){
  var y=scrollY, vh=innerHeight;
  bar.classList.toggle('show', y>vh*0.7 && $('.ctaend').getBoundingClientRect().top>vh*0.5);
  var act=-1; chapters.forEach(function(c,i){ var r=D.getElementById(c[0]).getBoundingClientRect(); if(r.top<vh*0.5) act=i; });
  $$('.jbar a').forEach(function(a,i){ a.classList.toggle('on', i===act); });
  if(RM) return;
  if(y<vh*1.5){ hb.style.transform='translate3d(0,'+(y*0.35)+'px,0) scale(1.06)'; hc.style.transform='translate3d(0,'+(-y*0.15)+'px,0)'; hc.style.opacity=cl(1-y/(vh*0.8),0,1); }
  // sun
  var p=band(facade,0.85,0.9); var t=p; var x=8+t*80; var yy=78-Math.sin(t*Math.PI)*66;
  sundot.style.left=x+'%'; sundot.style.top=yy+'%';
  sweep.style.transform='translateX('+((t-0.5)*60)+'%)';
  knob.style.left=(t*100)+'%'; var hr=6+t*12; stxt.textContent=fmt(hr);
  lens.style.backgroundPosition=(48+t*24)+'% 52%';
  fimg.style.transform='scale(1.08) translate3d('+((0.5-t)*20)+'px,0,0)';
  fimg.style.filter='brightness('+(0.85+Math.sin(t*Math.PI)*0.3)+') saturate('+(0.9+Math.sin(t*Math.PI)*0.2)+')';
  // rain
  var rp=band($('.rain'),0.8,0.85);
  if(tankG){ tankG.style.transform='translateY('+((1-rp)*120)+'px)'; }
  if(tankTxt) tankTxt.textContent='rainwater tank · filling as you scroll';
  steps.forEach(function(s,i){ s.classList.toggle('on', rp*3>i && rp*3<=i+1.25 || (i==2 && rp>0.9)); });
  // food
  var fp=band($('.food .grid'),0.85,0.7);
  routes.forEach(function(r,i){ r.style.opacity=cl(fp*routes.length-i,0,1); });
  plates.forEach(function(pl,i){ var k=cl(fp*3-i,0,1); if(pl.classList.contains('in')){ pl.style.transform='translateX('+((1-k)*60)+'px)'; pl.style.opacity=0.3+0.7*k; } });
  // loop
  var lp=band($('.loopsec'),0.8,0.8); if(ring){ ring.setAttribute('stroke-dasharray',(C*lp).toFixed(0)+' 9999'); }
  // legacy
  var tp=band($('.trees'),0.95,0.8); treeC.forEach(function(c,i){ var k=cl(tp*treeC.length*1.1-i,0,1); c.style.transform='scale('+k+')'; });
  if(turtle){ var q=prog(turtle.parentNode); turtle.style.transform='translate3d(0,'+((q-.5)*-70)+'px,0) scale(1.15)'; }
}
var tk=false; addEventListener('scroll',function(){ if(!tk){ requestAnimationFrame(function(){onScroll(); tk=false;}); tk=true; } },{passive:true});
addEventListener('resize',onScroll); onScroll();
})();
