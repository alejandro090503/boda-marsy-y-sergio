async (page) => {
  const S='C:/Users/aleja/AppData/Local/Temp/claude/s/566703939788/scratchpad/';
  await page.addInitScript(()=>{HTMLMediaElement.prototype.play=function(){this.muted=true;this.pause();return Promise.resolve();};});
  await page.setViewportSize({width:375,height:812});await page.goto('http://localhost:8791/index.html');await page.waitForTimeout(1200);await page.mouse.click(180,400);await page.waitForTimeout(6500);
  const go=async(s,d)=>{await page.evaluate(([s,d])=>window.scrollTo({top:document.querySelector(s).getBoundingClientRect().top+scrollY+d,behavior:'instant'}),[s,d]);await page.waitForTimeout(3000)};
  await go('.fecha',0);await page.screenshot({path:S+'x0.png'});await page.waitForTimeout(2000);await page.screenshot({path:S+'x1.png'});await go('.itin',60);await page.screenshot({path:S+'x2.png'});return 'ok';
}
