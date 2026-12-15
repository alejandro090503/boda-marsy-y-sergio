# capturas de las secciones modificadas (Chrome propio, sin sonido)
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
S='C:/Users/aleja/AppData/Local/Temp/claude/s/566703939788/scratchpad/'
B=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8791/index.html'
Q=[('.familia .fam-intro','start',-60),('.fam-testigos','center',0),('.lug','center',0),('.dc-nota','center',-120),('#lluvia-sobres .ls-heading','start',-80),('.footer-frase','center',0)]
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',headless=True,args=['--mute-audio']);g=b.new_context(viewport={'width':375,'height':700},device_scale_factor=2).new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)))
    g.add_init_script("HTMLMediaElement.prototype.play=function(){this.muted=true;this.pause();return Promise.resolve()}")
    g.goto(B);g.wait_for_timeout(1500);g.mouse.click(180,400);g.wait_for_timeout(10000)
    for k,(q,bl,dy) in enumerate(Q):
        g.evaluate("([q,b,d])=>{const el=document.querySelector(q);el.scrollIntoView({block:b,behavior:'instant'});scrollBy(0,d)}",[q,bl,dy]);g.wait_for_timeout(3200);g.screenshot(path=S+f'm{k}.png')
    g.evaluate("document.querySelector('#giftbox').scrollIntoView({block:'center',behavior:'instant'})");g.wait_for_timeout(2500);g.screenshot(path=S+'m6.png')
    print(e,g.evaluate("document.documentElement.scrollWidth"));b.close()
s=Image.new('RGB',(7*380,700))
for i in range(7): s.paste(Image.open(S+f'm{i}.png').convert('RGB').resize((375,700)),(i*380,0))
s.save(S+'m.jpg',quality=85)
