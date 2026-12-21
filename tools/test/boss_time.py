import asyncio
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':960,'height':540})
    await pg.goto('file:///home/claude/zorya/zorya_v008.html');await pg.wait_for_timeout(300)
    await pg.mouse.click(700,300);await pg.wait_for_timeout(2500);await pg.evaluate('__zor.tap()');await pg.wait_for_timeout(300);await pg.evaluate('__zor.tap()');await pg.wait_for_timeout(200)
    for mode in ['pulse','throw']:
      r=await pg.evaluate('''(mode)=>{const z=__zor;z.newRun();z.go('play');const S=z.S;S.launch=0;S.scroll=1;z.bossNow();let i=0;for(;i<60*120;i++){if(z.M.mode!=='play')break;S.ship.inv=1;const B=S.boss;const t=B?(B.y-187)/136:0;
        z.setStick(Math.max(-1,Math.min(1,t)));if(mode==='throw'){if(i%80===0)z.press(true);if(i%80===75)z.press(false);}else{if(i===0)z.press(true);S.fire.charge=0;}z.step();}z.press(false);return {mode,sec:i/60,lives:S.lives}}''',mode)
      print(r)
    await b.close()
asyncio.run(m())
