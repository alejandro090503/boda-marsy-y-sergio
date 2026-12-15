import re,io
H='C:/Users/aleja/';P=H+'boda-marsy-y-sergio/';N=H+'boda-nicole-y-leslie/_src/';K=H+'kit-efectos-elysium/luz/'
rd=lambda p:io.open(p,encoding='utf-8').read()
s=rd(H+'boda-alma-y-luis/index.html')
MAPA='https://www.google.com/maps/place/Hermoso+Jard%C3%ADn/@19.5321572,-99.1790876,17z/data=!3m1!4b1!4m6!3m5!1s0x85d1f7f0c5969ee1:0xb4679e31e9c4b82!8m2!3d19.5321572!4d-99.1765127!16s%2Fg%2F11b6gpyvvc'
def rep(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:80]);return t.replace(a,b)
def cut(t,a,b):
    i=t.index(a);j=t.index(b,i);return t[:i]+t[j:]
HEX={'#F8F5EC':'#FDF6FF','#8B8500':'#B14BB5','#666100':'#85189A','#0A0F26':'#2B0231','#A87D00':'#85189A','#F2C84B':'#E89CF2','#E6AC00':'#D562C6','#B5AD3A':'#E89CF2','#1E2F4E':'#520458','#151E34':'#FBF4FD','#11053b':'#520458','#E6ECF5':'#F4DFF9','#D8CF6B':'#E89CF2','#D4CE7A':'#E89CF2','#C4920A':'#85189A','#858585':'#6A3B73','#3A55C0':'#85189A','#1a3a7a':'#A03AB0','#111828':'#2B0231','#011d57':'#85189A','#000060':'#520458','#E8EAF6':'#FBF4FD','#EEF0FA':'#FBF4FD','#F8F8FF':'#FBF4FD',
 # bloques de Nicole & Leslie
 '#B76E79':'#A93BB5','#D9A7AE':'#E89CF2','#FBE9E2':'#FDF3FF','#8E4C57':'#520458','#3F6487':'#85189A','#87B6E0':'#D562C6','#FBF6EE':'#FBF4FD','#F3E9DA':'#F1D9F7','#FFFAF2':'#FFFBFF','#1F2A36':'#520458','#E9B9BF':'#E89CF2','#F7E7CE':'#FBE4FD'}
RGB={'30,47,78':'82,4,88','230,172,0':'213,98,198','232,213,160':'232,156,242','201,164,86':'177,75,181','1,29,87':'133,24,154','139,133,0':'177,75,181','20,30,50':'58,2,64','0,0,128':'133,24,154','102,97,0':'133,24,154','22,36,62':'82,4,88','17,5,59':'82,4,88','232,201,110':'232,156,242','0,0,40':'43,2,49','0,0,20':'43,2,49','248,248,255':'251,244,253','248,245,236':'253,246,255','8,12,24':'43,2,49','10,15,28':'43,2,49','255,248,220':'253,243,255','255,240,180':'251,228,253','201,123,139':'213,98,198',
 '183,110,121':'169,59,181','217,167,174':'232,156,242','251,246,238':'251,244,253','31,42,54':'58,2,64','142,76,87':'82,4,88','63,100,135':'133,24,154','135,182,224':'213,98,198','247,231,206':'251,228,253','212,175,55':'232,156,242','3,30,46':'43,2,49','255,248,240':'253,243,255'}
HU={k.upper():v for k,v in HEX.items()}
def col(t):
    t=re.sub(r'#[0-9a-fA-F]{6}\b',lambda m:HU.get(m.group(0).upper(),m.group(0)),t)
    return re.sub(r'\b(\d+), ?(\d+), ?(\d+)\b',lambda m:RGB.get(','.join(m.groups()),m.group(0)),t)
# ── base ──
i0=s.index('<style>')+7;i1=s.index('</style>',i0);css=col(s[i0:i1])
for a,b in (('/* ============ DRESS ====','/* ============ MUSIC PLAYER'),('/* ============ ITINERARIO V3','/* ============ ENVELOPE OPENING'),('/* ============ LIGHTBOX','/* ============ GIFTS — LLUVIA')):
    css=cut(css,a,b)
css=cut(css,'.vinyl-btn{','/* ============ GIFTS ====') if '.vinyl-btn{' in css else css
karen=rd(H+'boda-karen-y-david/index.html');a=karen.index('/* ===== C-vinilo');vin=col(karen[a:karen.index('/* ═══ Luz Premium',a)])
b1=s.index('<body>');bj=s.index('<script>\nwindow.scrollTo(0,0)');body=s[b1:bj];js=s[bj:]
album=body[body.index('  <section class="section-bg album">'):body.index('  <!-- DIVIDER: bg → paper -->',body.index('section-bg album'))]
rsvp=body[body.index('  <section class="section-paper rsvp-jen">'):body.index('  <!-- FOOTER -->')]
album=rep(album,'data-fecha="2027-01-02"','data-fecha="2027-04-17"');album=album.replace('boda-alma-y-luis','boda-marsy-y-sergio')
rsvp=rep(rsvp,'16 de Diciembre de 2026','15 de Febrero de 2027',2)
rsvp=rep(rsvp,'<section class="section-paper rsvp-jen">','<section class="section-paper rsvp-jen" id="rsvp" data-lp-union="velo">\n    <div class="lp-flare" data-x="86%" data-y="9%" data-s=".8"></div>')
foot=body[body.index('  <footer>'):body.index('</footer>')+9]
foot=re.sub(r'<svg class="footer-ornament".*?</svg>','',foot,flags=re.S)
foot=re.sub(r'<div class="footer-names">.*?</div>','<div class="footer-names lp-cascada">Marsy &amp; Sergio</div>',foot)
foot=rep(foot,'<div class="footer-names','<p class="footer-frase">El amor nos une, la vida nos encuentra y ustedes hacen inolvidable este momento.<br><span>Será un honor contar con su presencia.</span></p>\n      <div class="footer-names')
foot=re.sub(r'<div class="footer-date">.*?</div>','<div class="footer-date">17 · 04 · 2027</div>',foot);foot=rep(foot,'<footer>','<footer>\n    <div class="pie-tinta" aria-hidden="true"><div>'+'<img src="assets/tinta-pie.webp" alt="" width="768" height="1016" decoding="async">'*4+'</div></div>\n    <div class="lp-niebla"></div>\n    <canvas class="lp-caida" data-n="6" data-sprites="assets/caida-1.webp,assets/caida-2.webp,assets/caida-3.webp"></canvas>')
# ── bloques ──
B=lambda n:rd(N+'bloques/'+n)
pos=['48% 40%','47% 38%','42% 40%','50% 40%','50% 40%','50% 45%','52% 38%','50% 45%','50% 45%']
cards=''.join(f'    <div class="car3d-card" style="--p:{p};--d:{i*.9:.1f}s"><div class="car3d-photo"><img src="fotos/f{i+1}-t.webp" data-full="fotos/f{i+1}.webp" alt="Marsy y Sergio" decoding="async" draggable="false"></div><div class="car3d-refl" aria-hidden="true"><img src="fotos/f{i+1}-t.webp" alt="" decoding="async" draggable="false"></div></div>\n' for i,p in enumerate(pos))
gal='''  <div class="car3d-scene" id="car3d-scene" role="group" aria-label="Galería de fotos de Marsy y Sergio. Desliza para girar.">
    <div class="car3d-pool" aria-hidden="true"></div>
    <div class="car3d-ring" id="car3d-ring">
'''+cards+'''    </div>
  </div>
  <p class="car3d-hint" aria-hidden="true">desliza o toca una foto</p>'''
gj=B('C-galeria.js')
gj=rep(gj,'W=Math.round(Math.max(140,Math.min(210,vw*0.44)));','W=Math.round(Math.max(180,Math.min(270,vw*0.6)));')
gj=rep(gj,'H=Math.round(W*1.36);','H=Math.round(W*1.1);')
gj=rep(gj,"rotateY('+rot.toFixed(2)+'deg)';}","rotateY('+rot.toFixed(2)+'deg)';\n      var f=((Math.round(-rot/step)%n)+n)%n;if(f!==frente){if(frente>=0)cards[frente].classList.remove('frente','zoom');cards[f].classList.add('frente');frente=f;}}\n    var frente=-1,posada=false;\n    scene.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse')posada=true;});\n    scene.addEventListener('pointerleave',function(){posada=false;});\n    scene.addEventListener('pointerdown',function(){if(frente>=0)cards[frente].classList.add('zoom');});\n    ['pointerup','pointercancel','pointerleave'].forEach(function(v){scene.addEventListener(v,function(){setTimeout(function(){cards.forEach(function(c){c.classList.remove('zoom');});},700);});});")
gj=rep(gj,'vel+=(AUTO*dir-vel)','vel+=((posada?0:AUTO*dir)-vel)')
gj=rep(gj,'lbImg.src=img.currentSrc||img.src;','lbImg.src=img.dataset.full||img.src;')
gj=rep(gj,'{opacity:0,scale:.9},{opacity:1,scale:1,duration:.32,delay:.06}','{opacity:0,scale:.7},{opacity:1,scale:1,duration:.55,ease:"power3.out",delay:.06}')
it='''<div class="kit-itin" id="kitItiRoot">
  <div class="eyebrow">Itinerario</div>
  <h2>El recorrido de <em>nuestro día</em></h2>
  <div class="kit-itin-list" id="kitItiList">
    <svg class="kit-itin-svg" aria-hidden="true"><polyline id="kitItiLine" pathLength="1" points="0,0"/></svg>
    <div class="kit-itin-row"><div class="kit-itin-c"><span class="kit-itin-h">2:45 pm</span><span class="kit-itin-e">Ceremonia civil</span></div><i class="kit-itin-dot" aria-hidden="true"></i></div>
    <div class="kit-itin-row kit-itin-r"><div class="kit-itin-c"><span class="kit-itin-h">4:00 pm</span><span class="kit-itin-e">Recepción</span></div><i class="kit-itin-dot" aria-hidden="true"></i></div>
    <div class="kit-itin-row"><div class="kit-itin-c"><span class="kit-itin-h kit-itin-pv">Provisional</span></div><i class="kit-itin-dot" aria-hidden="true"></i></div>
    <div class="kit-itin-row kit-itin-r"><div class="kit-itin-c"><span class="kit-itin-h kit-itin-pv">Provisional</span></div><i class="kit-itin-dot" aria-hidden="true"></i></div>
    <div class="kit-itin-row"><div class="kit-itin-c"><span class="kit-itin-h kit-itin-pv">Provisional</span></div><i class="kit-itin-dot" aria-hidden="true"></i></div>
  </div>
</div>'''
sob=rep(rep(col(B('R-sobres.html')),'Celebra con nosotras','Con cariño'),'N&amp;L','S&amp;M')
sob=rep(rep(sob,'<span class="ls-eyebrow">Con cariño</span>','<span class="ls-eyebrow">Mesa de regalos</span>'),'<h2 class="ls-heading">Lluvia de sobres</h2>','<h2 class="ls-heading">Tu presencia es <em>nuestro mejor regalo</em></h2>')
sob=rep(sob,'<div class="ls-orn" aria-hidden="true"><i></i><b></b><i></i></div>','<div class="ls-orn" aria-hidden="true"><i></i><b></b><i></i></div>\n  <p class="rg-txt">Si deseas tener un detalle con nosotros, agradeceremos mucho sea mediante transferencia electrónica o lluvia de sobres el día del evento.</p>')
paola=rd(H+'boda-paola-e-ivan/index.html')
PAL={'#2C4266':'#6A0F78','#3A5478':'#85189A','#C9A456':'#E89CF2','#755D28':'#B14BB5','#E8D5A0':'#FBE4FD'}
g0=paola.index('<svg viewBox="0 0 200 190"');svg=paola[g0:paola.index('</svg>',g0)+6]
for k,v in PAL.items(): svg=svg.replace(k,v)
g0=paola.index('/* --- La caja --- */');gcss=col(paola[g0:paola.index('/* --- Carrusel interno --- */',g0)])+'.gr-title{font-family:var(--display);font-style:italic}'
tr=rd(P+'_src/regalo.html').replace('@@SVG@@',svg)
_old=lambda:rep(rep(rep(col(B('R-transfer.html')),'Krizya Nicole Chávez Anguiano','Martha Salazar'),'012 180 015516769411','012180029240550555'),'012180015516769411','012180029240550555')
cuerpo=rd(P+'_src/cuerpo.html').replace('@@MAPA@@',MAPA.replace('&','&amp;')).replace('@@ITIN@@',it).replace('@@GALERIA@@',gal).replace('@@SOBRES@@',sob).replace('@@TRANSFER@@',tr)
# ── extra (A polvo de estrellas) ──
ex=col(rd(N+'extra.css'));ex=ex[ex.index('/* A · polvo'):ex.index('@media (prefers-reduced')]
exj=rd(N+'extra.js');exj=col(exj[exj.index('/* A · polvo'):])
itc=col(B('K-itin.css')).replace('assets/kit-flare','assets/flare')
# ── js base ──
def drop(a,b):
    global js;js=cut(js,a,b)
drop('gsap.to(\'.hero-content\'','// ------ VERSO');drop('// ------ VERSO','// ------ DATE HERO')
i=js.index("gsap.fromTo('.date-h'");js=js[:i]+js[js.index('// ------ LOCATIONS'):]
drop('// ------ LOCATIONS','// ------ COUNTDOWN');drop('// ------ ITINERARIO V3','// ------ QR scan line')
js=rep(js,"ScrollTrigger.create({trigger:qrWrap,start:'top 80%',once:true,onEnter:()=>qrWrap.classList.add('scanning')});\n",'')
js=re.sub(r"gsap\.fromTo\('\.gifts-jen[^\n]*\n",'',js);js=re.sub(r"gsap\.fromTo\('\.footer-(ornament|names)'[^\n]*\n",'',js)
js=re.sub(r"gsap\.fromTo\('\.countdown \.eyebrow[^\n]*\n",'',js)
js=re.sub(r"\.fromTo\('\.hero-scroll'[^\n]*",';',js);js=rep(js,"heroIn.fromTo('.hero-ornament-top',{opacity:0,y:-20,scale:.9},{opacity:.85,y:0,scale:1,duration:1.2})\n    .fromTo('.hero-eyebrow'","heroIn.fromTo('.hero-eyebrow'");js=rep(js,"{opacity:1,y:0,duration:1},'-=.7')","{opacity:1,y:0,duration:1})")
js=js.replace("letterSpacing:'.5em',duration:1.2,scroll","letterSpacing:'.14em',duration:1.2,scroll")
drop('// ------ hair-word reveal','// ------ PARTÍCULAS');drop('// ------ PARTÍCULAS','// ------ MÚSICA')
js=rep(js,'  startParticles();\n','');js=rep(js,'const MUSIC_START_OFFSET = 17;','const MUSIC_START_OFFSET = 0;').replace('empieza en 0:17 ','')
js=rep(js,'2027-01-02T17:00:00-06:00','2027-04-17T14:45:00-06:00')
js=rep(js,"'https://boda-alma-y-luis.vercel.app'","'https://boda-marsy-y-sergio.vercel.app'");js=rep(js,'new Date(2026, 11, 16, 23, 59, 59, 999);   /* 16 dic 2026 */','new Date(2027, 1, 15, 23, 59, 59, 999);   /* 15 feb 2027 */')
js=js.replace('#9a4a3a','#85189A').replace("'#C4973A'","'#B14BB5'")
# sobre: cuando la luz ya casi llena la pantalla, el video se disuelve directo en la invitación
a=js.index('  function revealInvitation(){');b=js.index('  function onTimeUpdate(){')
js=js[:a]+'''  function triggerFlash(){
    if(flashed) return;
    flashed = true;
    if(safetyTimer) { clearTimeout(safetyTimer); safetyTimer = null; }
    wrap.style.visibility = 'visible';
    envScreen.classList.add('se-va');
    try { launchInvitation(); } catch(e){}
    try { startMusic(); } catch(e){}
    gsap.to(envScreen,{opacity:0,duration:1.9,ease:'sine.inOut',onComplete:function(){
      envScreen.style.display = 'none';
      try { envVideo.pause(); } catch(e){}
    }});
  }

'''+js[b:]
js=rep(js,'if(envVideo.currentTime >= dur - 2) triggerFlash();','if(envVideo.currentTime >= dur - .7) triggerFlash();')
js=rep(js,"if(envHint) gsap.to(envHint,","envScreen.classList.add('abriendo');\n    if(envHint) gsap.to(envHint,")
# el respaldo vigila el avance real del video: solo abre solo si lleva 5 s detenido
a=js.index("      if(envImage){\n        gsap.to(envImage,{opacity:0,duration:.7");b=js.index("      envVideo.addEventListener('timeupdate', onTimeUpdate);")
js=js[:a]+"""      var visto = false;
      function verVideo(){ if(visto || envVideo.currentTime <= 0) return; visto = true; gsap.to(envVideo,{opacity:1,duration:.5,ease:'power2.inOut',onComplete:function(){ if(envImage) envImage.style.display='none'; }}); }
      envVideo.addEventListener('timeupdate', verVideo);
"""+js[b:]
a=js.index("      var dur = envVideo.duration;\n      var timeout");b=js.index("    } else {\n      triggerFlash();",a)
js=js[:a]+"""      var ultimo = -1, quieto = 0;
      safetyTimer = setInterval(function(){
        if(flashed) return;
        if(envVideo.currentTime > ultimo){ ultimo = envVideo.currentTime; quieto = 0; return; }
        if(++quieto >= 10) triggerFlash();
      }, 500);
"""+js[b:]
js=rep(js,'clearTimeout(safetyTimer)','clearInterval(safetyTimer)')
# la canción arranca al tocar el sobre y NO se regresa al revelar la invitación
js=rep(js,"try { musicEl.currentTime = MUSIC_START_OFFSET; }","if(musicEl.currentTime > MUSIC_START_OFFSET && !musicEl.ended) return; // ya va sonando: no regresarla\n  try { musicEl.currentTime = MUSIC_START_OFFSET; }")
js=rep(js,"\n    .fromTo('.hero-place',{opacity:0,y:10},{opacity:1,y:0,duration:.8},'-=.4')",'')
# respaldo de audio propio (no la canción de otra boda)
js=js.replace('https://boda-isaac-y-claudia.vercel.app/cancion.mp3','cancion.mp3')
# ── head ──
head=s[:i0-7];D='Nuestra boda · Sábado 17 de abril de 2027 · Tlalnepantla'
head=head.replace('Alma Yesenia & David · Nuestra boda · Sábado 2 de enero de 2027 · Morelia','Marsy & Sergio · '+D).replace('Nuestra boda · Sábado 2 de enero de 2027 · Morelia',D).replace('Alma Yesenia & David · 2 Enero 2027 · Morelia','Marsy & Sergio · 17 Abril 2027').replace('Alma Yesenia & David · 2 Enero 2027','Marsy & Sergio · 17 Abril 2027').replace('Alma Yesenia y David','Marsy y Sergio').replace('boda-alma-y-luis','boda-marsy-y-sergio').replace('href="hed.jpeg"','href="fotos/f2.webp"').replace('&family=Pinyon+Script','')
head=re.sub(r'<meta property="og:url"[^\n]*\n|<meta name="twitter:url"[^\n]*\n','',head)
head=head.replace('&family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;','&family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;')
env=body[:body.index('<!-- LOADER -->')].replace('envelope.png','envelope.jpg')
head=head.replace('og-image.jpg','og-image.jpg?v=3')
top='''<!-- MUSIC -->
<audio id="music" preload="none" loop>
  <source src="cancion.mp3" type="audio/mpeg">
</audio>
<button class="vinyl-btn" id="music-btn" type="button" aria-label="Reproducir o pausar la música">
  <span class="vn-disc-wrap"><span class="vn-spin"><span class="vn-disc"><span class="vn-center"></span></span></span><span class="vn-glare" aria-hidden="true"></span></span>
  <img class="vn-needle" src="assets/aguja.webp" alt="" width="60" height="62" decoding="async" draggable="false">
</button>

<!-- PÉTALOS -->
<canvas class="lp-caida petalos" data-n="10" data-sprites="assets/caida-1.webp,assets/caida-2.webp,assets/caida-3.webp" aria-hidden="true"></canvas>

<div class="wrap">

'''
js_end=js.rindex('</body>') if '</body>' in js else len(js)
cfg="<script>window.LP_CONFIG={flareMini:'assets/flare-mini.webp',borde:'#FBF4FD',fundido:240,seda:{sombra:'#CFA0DE',base:'#EFD9F6',luz:'#FFFFFF'},niebla:'216,150,228',causticas:'#FBE4FD'};</script>\n"
out=(head+'<style>'+css+col(B('C-galeria.css'))+itc+col(B('R-sobres.css'))+col(B('R-transfer.css'))+gcss+ex+vin+rd(K+'luz-premium.css')+rd(P+'_src/marsy.css')+'</style>\n</head>\n'
 +env+top+cuerpo+'\n  <!-- ÁLBUM -->\n'+album+'\n  <!-- RSVP -->\n'+rsvp+'\n'+foot+'\n\n</div>\n\n'+js[:js_end]
 +'<script>\n'+exj+'</script>\n<script>\n'+col(gj)+'</script>\n<script>\n'+B('K-itin.js')+'</script>\n<script>\n'+col(B('R-sobres.js'))+B('R-transfer.js')+'</script>\n<script>\n'+rd(P+'_src/marsy.js')+rd(P+'_src/regalo.js')+rd(P+'_src/viento.js')+'</script>\n'+cfg+'<script>\n'+rep(rd(K+'luz-premium.js'),'float time=t*.35+23.','float time=t*.1+23.')+'\n</script>\n</body>\n</html>\n')
io.open(P+'index.html','w',encoding='utf-8',newline='\n').write(out)
io.open(P+'vercel.json','w',newline='\n').write('{\n  "redirects": [\n    { "source": "/album", "destination": "https://panel-invitados.vercel.app/subir/boda-marsy-y-sergio", "permanent": false }\n  ],\n  "headers": [\n    { "source": "/(assets|fotos)/(.*)", "headers": [{ "key": "Cache-Control", "value": "public, max-age=86400" }] }\n  ]\n}\n')
print(len(out),[w for w in ('Alma','David','alma','Nicole','Leslie','N&amp;L','Morelia','hed.jpeg','isaac','MAPA@@') if w in out])
import os
for f in set(re.findall(r'(?:src|href)="([^"#:]+\.\w{3,4})"|url\(([^)"\':#]+)\)',out)):
    g=[x for x in f if x][0]
    if not os.path.exists(P+g):print('falta',g)
