/* regalo que se abre (diseño de Paola & Iván) */
(function(){
  var box=document.getElementById('giftbox'),cta=document.getElementById('giftbox-cta'),m=document.getElementById('gift-backdrop'),x=document.getElementById('gift-close'),cv=document.getElementById('confetti-canvas'),open=false;
  if(!box||!m)return;
  document.body.appendChild(m);                       /* fixed siempre respecto a la pantalla (iOS) */
  m.addEventListener('touchmove',function(e){e.preventDefault()},{passive:false});
  function burst(){
    if(prefersReduced)return;
    var r=cv.getBoundingClientRect(),d=Math.min(2,devicePixelRatio||1),g=cv.getContext('2d'),C=['#520458','#85189A','#D562C6','#E89CF2','#FFFFFF'],P=[],t0=0;
    cv.width=r.width*d;cv.height=r.height*d;g.scale(d,d);
    for(var i=0;i<54;i++){var a=Math.PI*2*i/54,s=3+Math.random()*4.5;P.push({x:r.width/2,y:r.height/2,vx:Math.cos(a)*s*.8,vy:Math.sin(a)*s*.7-3.4,w:5+Math.random()*6,h:3+Math.random()*4,r:a,q:(Math.random()-.5)*.2,c:C[i%5]})}
    (function f(t){t0=t0||t;var l=1-(t-t0)/2200;g.clearRect(0,0,r.width,r.height);if(l<=0)return;
      P.forEach(function(p){p.vy+=.14;p.vx*=.992;p.x+=p.vx;p.y+=p.vy;p.r+=p.q;g.save();g.globalAlpha=l;g.translate(p.x,p.y);g.rotate(p.r);g.fillStyle=p.c;g.fillRect(-p.w/2,-p.h/2,p.w,p.h);g.restore()});requestAnimationFrame(f)})(performance.now());
  }
  box.addEventListener('click',function(e){if(open)return;open=true;box.classList.add('is-open');box.setAttribute('aria-expanded','true');cta.classList.add('is-hidden');burst();
    setTimeout(function(){m.classList.add('is-open');if(e.detail===0)x.focus()},420)});
  function close(){if(!open)return;m.classList.remove('is-open');setTimeout(function(){open=false;box.classList.remove('is-open');box.setAttribute('aria-expanded','false');cta.classList.remove('is-hidden')},420)}
  x.addEventListener('click',close);m.addEventListener('click',function(e){if(e.target===m)close()});document.addEventListener('keydown',function(e){if(e.key==='Escape')close()});
  var b=m.querySelector('.gr-copy'),n=m.querySelector('.gr-clabe'),tm;
  function listo(){b.textContent='¡CLABE copiada!';b.classList.add('ok');clearTimeout(tm);tm=setTimeout(function(){b.textContent='Copiar CLABE';b.classList.remove('ok')},2400)}
  function plan(){var t=document.createElement('textarea');t.value=b.dataset.clabe;t.readOnly=true;t.style.cssText='position:fixed;top:0;opacity:0;font-size:16px';m.appendChild(t);t.select();t.setSelectionRange(0,30);var ok=false;try{ok=document.execCommand('copy')}catch(e){}t.remove();
    if(ok)listo();else{getSelection().selectAllChildren(n);b.textContent='Mantén presionada la CLABE'}}
  b.addEventListener('click',function(){if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(b.dataset.clabe).then(listo,plan);else plan()});
})();
