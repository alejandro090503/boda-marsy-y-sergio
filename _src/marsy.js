/* Marsy & Sergio · entradas distintas por sección */
(function(){
  document.querySelectorAll('.brillo,.tb-card').forEach(function(c,i){
    c.style.setProperty('--sd',(-i*2.1)+'s');
    c.insertAdjacentHTML('beforeend','<i class="op-sheen"></i><i class="op-rim"></i><i class="op-fl" style="left:'+(i%2?'92%':'8%')+';top:'+(i%2?'90%':'8%')+'"></i>');
  });
  var q=document.getElementById('qr-wrap');
  if(q&&'IntersectionObserver' in window)new IntersectionObserver(function(e){q.classList.toggle('scanning',e[0].isIntersecting)}).observe(q);
  if(!window.gsap||prefersReduced)return;
  var st=function(t,s){return{trigger:t,start:s||'top 82%'}};
  /* mensaje: enfoque palabra por palabra */
  gsap.fromTo(splitToWords(document.querySelector('.msj-frase')),{opacity:0,filter:'blur(10px)',y:10},{opacity:1,filter:'blur(0px)',y:0,duration:.9,stagger:.07,ease:'power2.out',clearProps:'filter',scrollTrigger:st('.msj-frase')});
  gsap.fromTo('.fil',{scaleX:0},{scaleX:1,duration:1.2,ease:'power3.out',scrollTrigger:st('.fil','top 90%')});
  gsap.fromTo('.msj-casamos',{opacity:0,letterSpacing:'.12em'},{opacity:1,letterSpacing:'0em',duration:1.3,ease:'power2.out',scrollTrigger:st('.msj-casamos','top 88%')});
  /* familia: cortina hacia abajo */
  gsap.utils.toArray('.fam-c').forEach(function(c){gsap.fromTo(c,{clipPath:'inset(0 0 100% 0)'},{clipPath:'inset(-60px -60px -60px -60px)',duration:1.2,ease:'power3.out',clearProps:'clipPath',scrollTrigger:st(c,'top 86%')})});
  /* fecha: la foto se acerca al recorrerla; el 17 cuenta */
  gsap.fromTo('.fecha-foto img',{scale:1.18,yPercent:-8},{scale:1,yPercent:0,ease:'none',scrollTrigger:{trigger:'.fecha',start:'top bottom',end:'bottom top',scrub:true}});
  gsap.fromTo('.fecha-mes',{opacity:0,scale:1.2,filter:'blur(12px)'},{opacity:1,scale:1,filter:'blur(0px)',duration:1.4,clearProps:'filter',scrollTrigger:st('.fecha-num','top 72%')});
  /* lugar: las dos tarjetas se abren como un libro */
  gsap.utils.toArray('.lug').forEach(function(c,i){gsap.fromTo(c,{opacity:0,rotateY:i?-42:42,transformPerspective:900,transformOrigin:i?'100% 50%':'0% 50%'},{opacity:1,rotateY:0,duration:1.3,ease:'power3.out',clearProps:'transform',scrollTrigger:st(c,'top 84%')})});
  /* vestimenta: entran de los lados; muestras con rebote */
  gsap.fromTo('.dc-fig',{opacity:0,x:function(i){return i?70:-70}},{opacity:1,x:0,duration:1.3,ease:'power3.out',scrollTrigger:st('.dc-figs')});
  gsap.fromTo('.dc-swatches i',{scale:0},{scale:1,duration:1,stagger:.08,ease:'elastic.out(1,.55)',scrollTrigger:st('.dc-swatches','top 90%')});
  /* solo adultos: emerge de la niebla */
  gsap.fromTo('.ad-txt,.ad-txt2',{opacity:0,filter:'blur(16px)',scale:.96},{opacity:1,filter:'blur(0px)',scale:1,duration:1.7,stagger:.35,ease:'power1.out',clearProps:'filter',scrollTrigger:st('.ad-txt')});
  /* galería: título se abre desde el centro */
  gsap.fromTo('.gal-head h2',{clipPath:'inset(0 50% 0 50%)'},{clipPath:'inset(0 -5% 0 -5%)',duration:1.4,ease:'power3.inOut',scrollTrigger:st('.gal-head')});
  gsap.fromTo('.giftbox-stage > div',{opacity:0,y:-90,rotate:-8},{opacity:1,y:0,rotate:0,duration:1.3,ease:'bounce.out',scrollTrigger:st('.giftbox-stage','top 86%')});
})();
