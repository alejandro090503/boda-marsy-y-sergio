async (page) => {
  const S='C:/Users/aleja/AppData/Local/Temp/claude/s/566703939788/scratchpad/';const errs=[];page.on('pageerror',e=>errs.push(e.message));
  await page.route('**/api/confirmar**',r=>r.fulfill({json:{ok:true,invitado:{pases:2,estado:'pendiente'}}}));
  await page.setViewportSize({width:375,height:760});
  await page.goto('http://localhost:8791/index.html?para=Familia%20Prueba&pases=2');
  await page.evaluate(()=>{HTMLMediaElement.prototype.play=function(){this.muted=true;this.pause();return Promise.resolve();};document.querySelectorAll('audio,video').forEach(m=>{m.muted=true;m.pause();});});
  await page.waitForTimeout(1200);await page.mouse.click(180,400);await page.waitForTimeout(8000);
  let n=0;const shot=async()=>page.screenshot({path:S+'w_0'+(n++)+'.png'});
  const go=async(sel,d=0)=>{await page.evaluate(([s,d])=>{const r=document.querySelector(s).getBoundingClientRect();window.scrollTo({top:r.top+scrollY+d,behavior:'instant'})},[sel,d]);await page.waitForTimeout(2600)};
  await shot();await go('.fecha',-20);await shot();await go('.galeria',20);await shot();
  await page.mouse.click(180,360);await page.waitForTimeout(1200);await shot();
  await page.keyboard.press('Escape');await page.waitForTimeout(500);
  await go('#lluvia-sobres',60);await page.click('#lsGift');await page.waitForTimeout(1500);await shot();
  await go('#rsvp',40);await page.click('#btnYes');await page.waitForTimeout(600);await go('#btnYes',-330);await shot();
  await go('footer',-200);await shot();
  await page.setViewportSize({width:1280,height:800});await page.evaluate(()=>window.scrollTo({top:0,behavior:'instant'}));await page.waitForTimeout(2000);await shot();
  return {errs,inputs:await page.evaluate(()=>document.querySelectorAll('#rsvp-fields input').length),ov:await page.evaluate(()=>document.documentElement.scrollWidth)};
}
