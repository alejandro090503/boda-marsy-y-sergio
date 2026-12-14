/* ramitas de "¡Nos casamos!" mecidas por el viento: se doblan desde la esquina, más en las puntas (WebGL; si falla queda la imagen fija) */
(function(){
  var bg=document.querySelector('.mensaje .sec-bg');if(!bg||prefersReduced||!('IntersectionObserver' in window))return;
  var cv=document.createElement('canvas'),g=cv.getContext('webgl',{alpha:false,antialias:false,depth:false,powerPreference:'low-power'});if(!g)return;
  cv.setAttribute('aria-hidden','true');cv.style.cssText='position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity 1s ease';
  var VS='attribute vec2 p;varying vec2 v;void main(){v=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}',
  FS='precision highp float;varying vec2 v;uniform sampler2D s;uniform vec2 c,d;uniform float t;'+
  /* giro alrededor de la esquina de donde nace la rama; la racha viaja de la base a la punta */
  'vec2 rama(vec2 q,vec2 o,float f){vec2 r=q-o;float l=length(r);'+
  'float racha=.62+.38*sin(t*.31+f);'+
  'float a=(sin(t*.95-l*2.1+f)*.026+sin(t*1.7-l*4.3+f*2.)*.009)*racha*smoothstep(.05,.8,l);'+
  'vec2 m=vec2(-r.y,r.x)*a;'+
  'm+=vec2(sin(t*2.3+q.y*17.+f),cos(t*2.0+q.x*19.+f))*.0022*smoothstep(.2,.7,l);return m;}'+
  'void main(){vec2 u=.5+(v-.5)*c*.95;vec2 q=u*d;float k=u.x+u.y;'+
  'vec2 m=rama(q,vec2(0.),0.)*(1.-smoothstep(.78,1.,k))+rama(q,d,2.4)*smoothstep(1.,1.22,k);'+
  'gl_FragColor=vec4(texture2D(s,(q+m)/d).rgb,1.);}';
  function sh(y,x){var o=g.createShader(y);g.shaderSource(o,x);g.compileShader(o);return o}
  var P=g.createProgram();g.attachShader(P,sh(g.VERTEX_SHADER,VS));g.attachShader(P,sh(g.FRAGMENT_SHADER,FS));g.linkProgram(P);
  if(!g.getProgramParameter(P,g.LINK_STATUS))return;
  g.useProgram(P);g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);
  var L=g.getAttribLocation(P,'p');g.enableVertexAttribArray(L);g.vertexAttribPointer(L,2,g.FLOAT,false,0,0);
  var uc=g.getUniformLocation(P,'c'),ud=g.getUniformLocation(P,'d'),ut=g.getUniformLocation(P,'t'),im=new Image(),on=false,raf=0,ok=false,muerto=false;
  function talla(){if(!ok)return;var w=bg.clientWidth,h=bg.clientHeight,z=Math.min(1.75,window.devicePixelRatio||1);if(!w||!h)return;
    cv.width=Math.round(w*z);cv.height=Math.round(h*z);g.viewport(0,0,cv.width,cv.height);
    var A=im.naturalWidth/im.naturalHeight,B=w/h;g.uniform2f(uc,B>A?1:B/A,B>A?A/B:1);g.uniform2f(ud,1,1/A);pinta(performance.now())}
  function pinta(n){g.uniform1f(ut,n/1000);g.drawArrays(g.TRIANGLES,0,3)}
  function loop(n){raf=0;if(!on||!ok||muerto||document.hidden)return;pinta(n);raf=requestAnimationFrame(loop)}
  function va(){if(!raf)raf=requestAnimationFrame(loop)}
  im.onload=function(){g.bindTexture(g.TEXTURE_2D,g.createTexture());
    [[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR]].forEach(function(x){g.texParameteri(g.TEXTURE_2D,x[0],x[1])});
    g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,im);ok=true;bg.appendChild(cv);talla();va();requestAnimationFrame(function(){cv.style.opacity=1})};
  cv.addEventListener('webglcontextlost',function(){muerto=true;cv.remove()});
  addEventListener('resize',talla);if(window.ResizeObserver)new ResizeObserver(talla).observe(bg);
  document.addEventListener('visibilitychange',va);
  new IntersectionObserver(function(e){on=e[e.length-1].isIntersecting;if(on){if(!im.src)im.src='assets/fondo-flores.webp';va()}},{rootMargin:'150px'}).observe(bg);
})();
