import sys
from playwright.sync_api import sync_playwright
from PIL import Image
S='C:/Users/aleja/AppData/Local/Temp/claude/s/566703939788/scratchpad/'
B=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8791/index.html'
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',headless=True,args=['--mute-audio']);g=b.new_context(viewport={'width':375,'height':700},device_scale_factor=2).new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)))
    g.add_init_script("HTMLMediaElement.prototype.play=function(){this.muted=true;this.pause();return Promise.resolve()}")
    g.goto(B);g.wait_for_timeout(1500);g.mouse.click(180,400);g.wait_for_timeout(10000);g.screenshot(path=S+'f0.png')
    for i in range(4):
        g.evaluate("i=>document.querySelectorAll('.ad')[i].scrollIntoView({block:'center',behavior:'instant'})",i);g.wait_for_timeout(2800);g.screenshot(path=S+f'f{i+1}.png')
    print(e,g.evaluate("[...document.querySelectorAll('.ad')].map(x=>x.naturalWidth)"));b.close()
s=Image.new('RGB',(1900,700))
for i in range(5): s.paste(Image.open(S+f'f{i}.png').convert('RGB').resize((375,700)),(i*380,0))
s.save(S+'f.jpg',quality=88)
