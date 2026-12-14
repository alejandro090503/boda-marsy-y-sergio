async (page) => {
  const S='C:/Users/aleja/AppData/Local/Temp/claude/s/566703939788/scratchpad/';
  const errs=[];page.on('pageerror',e=>errs.push(e.message));page.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});
  await page.addInitScript(()=>{HTMLMediaElement.prototype.play=function(){this.muted=true;this.pause();return Promise.resolve();};});
  await page.setViewportSize({width:375,height:760});
  await page.goto('http://localhost:8791/index.html');
  await page.evaluate(()=>{document.querySelectorAll('audio,video').forEach(m=>{m.muted=true;m.pause();});});
  await page.waitForTimeout(1500);
  await page.screenshot({path:S+'v_env.png'});
  await page.mouse.click(180,400);
  await page.waitForTimeout(7500);
  const info=await page.evaluate(()=>({env:getComputedStyle(document.getElementById('envelope-screen')).display,ov:document.documentElement.scrollWidth,h:document.querySelector('footer').offsetTop+document.querySelector('footer').offsetHeight,
    secs:[...document.querySelectorAll('.wrap>section,.wrap>footer')].map(e=>e.className+':'+e.offsetTop+'+'+e.offsetHeight)}));
  let n=0;
  for(let y=0;y<info.h-100;y+=700){
    await page.evaluate(v=>window.scrollTo({top:v,behavior:'instant'}),y);
    await page.waitForTimeout(1900);
    await page.screenshot({path:S+'v_'+String(n).padStart(2,'0')+'.png'});n++;
  }
  const small=await page.evaluate(()=>[...document.querySelectorAll('.wrap *')].filter(e=>e.children.length===0&&e.textContent.trim().length>1&&e.offsetParent&&(parseFloat(getComputedStyle(e).fontSize)<13||/Pinyon/.test(getComputedStyle(e).fontFamily))).map(e=>e.className+'|'+getComputedStyle(e).fontSize+'|'+e.textContent.trim().slice(0,24)));
  const op=await page.evaluate(()=>[...document.querySelectorAll('.wrap h2,.wrap p,.lug,.fam-c,.eyebrow')].filter(e=>e.offsetParent&&+getComputedStyle(e).opacity<.9).map(e=>e.className||e.textContent.slice(0,20)));
  return {info,n,errs:[...new Set(errs)],small,op};
}
