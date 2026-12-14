# apertura del sobre en un Chrome propio, sin interfaz y en silencio
import sys,time
from playwright.sync_api import sync_playwright
B=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8791/index.html'
MUDO="const P=HTMLMediaElement.prototype,o=P.play;P.play=function(){this.muted=true;if(this.id==='env-video')return o.call(this);this.pause();return Promise.resolve();};"
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',headless=True,args=['--mute-audio'])
    for modo in ('normal','sinvideo'):
        c=b.new_context(viewport={'width':375,'height':812});g=c.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)))
        if modo=='sinvideo': g.route('**/envelope.mp4',lambda r:r.abort())
        g.add_init_script(MUDO);g.goto(B);g.wait_for_timeout(2000);t=time.time();g.mouse.click(180,400);a=[]
        while time.time()-t<25:
            g.wait_for_timeout(700)
            s=g.evaluate("()=>{const v=document.getElementById('env-video'),s=document.getElementById('envelope-screen');return [+v.currentTime.toFixed(2),v.paused,v.readyState,s.classList.contains('se-va'),getComputedStyle(s).display]}")
            a.append((round(time.time()-t,1),s[0],s[2],s[3]))
            if s[4]=='none':break
        print(modo,a,s[4],e);c.close()
    b.close()
