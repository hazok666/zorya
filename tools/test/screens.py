import asyncio
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':960,'height':540})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('file:///home/claude/zorya/zorya_v011.html');await pg.wait_for_timeout(300)
    await pg.mouse.click(700,300);await pg.wait_for_timeout(2500);await pg.evaluate('__zor.tap()');await pg.wait_for_timeout(300);await pg.evaluate('__zor.tap()')
    await pg.wait_for_timeout(200)
    await pg.evaluate('()=>{window.__stop=1}')
    async def run(until,name):
      await pg.evaluate('''(u)=>{const z=__zor;for(let i=0;i<60*200;i++){const S=z.S;if(z.M.mode!=='play'||S.lt>=u)break;S.ship.inv=1;let t=0;if(S.boss)t=(S.boss.y-187)/136;else{const es=S.en.filter(e=>e.x>S.ship.x);if(es.length){const e=es.reduce((a,b)=>a.x<b.x?a:b);t=(e.y-187)/136;}}
      z.setStick(Math.max(-1,Math.min(1,t))*0.8);if(i%80===0)z.press(true);if(i%80===75)z.press(false);z.step();}}''',until)
      await pg.evaluate('__zor.S.ship.inv=0');await pg.wait_for_timeout(120);await pg.screenshot(path=name)
    await run(13,'v11_a.png');await run(26.5,'v11_b.png');await run(37,'v11_c.png');await run(75,'v11_boss.png')
    await run(999,'v11_end.png');await pg.wait_for_timeout(3000);await pg.screenshot(path='v11_clear.png')
    print(errs);await b.close()
asyncio.run(m())
