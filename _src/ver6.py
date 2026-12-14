# la canción no debe regresar a 0 tras abrir el sobre (Chrome propio, --mute-audio)
import sys
from playwright.sync_api import sync_playwright
B=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8791/index.html'
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',headless=True,args=['--mute-audio'])
    for tactil in (False,True):
        c=b.new_context(viewport={'width':375,'height':812},has_touch=tactil,is_mobile=tactil);g=c.new_page()
        g.add_init_script("window.S=[];document.addEventListener('seeking',e=>{if(e.target.tagName==='AUDIO')S.push(performance.now()|0)},true);window.A=[];const o=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){if(this.tagName==='AUDIO'&&!A.includes(this))A.push(this);return o.call(this)}")
        g.goto(B);g.wait_for_timeout(2000);(g.touchscreen.tap if tactil else g.mouse.click)(180,400);a=[]
        for i in range(13):
            g.wait_for_timeout(900)
            if i==11: g.mouse.wheel(0,500)
            a.append(g.evaluate("()=>A.map(m=>[+m.currentTime.toFixed(1),m.paused])"))
        t=[x[0][0] for x in a if x];print('tactil' if tactil else 'raton',a,'SIN REGRESO' if t==sorted(t) else 'SE REGRESA',g.evaluate('S'));c.close()
    b.close()
