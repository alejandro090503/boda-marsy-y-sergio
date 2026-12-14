# ramitas con viento: cuadros cada 0.8 s y mapa de movimiento
import sys
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops
S='C:/Users/aleja/AppData/Local/Temp/claude/s/566703939788/scratchpad/';B=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8791/index.html'
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',headless=True,args=['--mute-audio','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    g=b.new_context(viewport={'width':375,'height':700},device_scale_factor=2).new_page();e=[]
    g.on('pageerror',lambda x:e.append(str(x)));g.on('console',lambda m:m.type=='error' and e.append(m.text))
    g.add_init_script("HTMLMediaElement.prototype.play=function(){this.muted=true;this.pause();return Promise.resolve()}")
    g.goto(B);g.wait_for_timeout(1500);g.mouse.click(180,400);g.wait_for_timeout(9000)
    g.evaluate("()=>{document.querySelectorAll('canvas').forEach(c=>{if(!c.closest('.mensaje .sec-bg'))c.style.visibility='hidden'});document.querySelector('.mensaje').scrollIntoView({block:'center',behavior:'instant'})}");g.wait_for_timeout(5000)
    F=[]
    for i in range(6):
        g.screenshot(path=S+f'w{i}.png');F.append(Image.open(S+f'w{i}.png').convert('RGB'));g.wait_for_timeout(700)
    print(g.evaluate("()=>{const c=document.querySelector('.mensaje .sec-bg canvas');return c&&[c.width,c.height,getComputedStyle(c).opacity]}"),e);b.close()
d=ImageChops.difference(F[0],F[3]).convert('L').point(lambda v:min(255,v*4)).convert('RGB')
s=Image.new('RGB',(1520,700))
for k,f in enumerate([F[0],F[2],F[4],d]): s.paste(f.resize((375,700)),(k*380,0))
s.save(S+'w.jpg',quality=88)
