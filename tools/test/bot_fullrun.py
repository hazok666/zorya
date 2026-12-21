import asyncio
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':960,'height':540})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('file:///home/claude/zorya/zorya_v011.html');await pg.wait_for_timeout(300)
    await pg.mouse.click(700,300);await pg.wait_for_timeout(2500);await pg.evaluate('__zor.tap()');await pg.wait_for_timeout(300);await pg.evaluate('__zor.tap()')
    await pg.wait_for_timeout(1500);await pg.screenshot(path='v7_launch.png')
    shots={}
    r=await pg.evaluate('''()=>{const z=__zor;let i=0,lost=0,snaps=[];for(;i<60*140;i++){const S=z.S;if(z.M.mode!=='play')break;let t=0;if(S.boss)t=(S.boss.y-187)/136;else{const es=S.en.filter(e=>e.x>S.ship.x);if(es.length){const e=es.reduce((a,b)=>a.x<b.x?a:b);t=(e.y-187)/136;}}
      z.setStick(Math.max(-1,Math.min(1,t)));if(i%80===0)z.press(true);if(i%80===75)z.press(false);const l=S.lives;z.step();if(S.lives<l)lost++;if(S.lives<2)S.lives=3;}
      return {mode:z.M.mode,t:z.S.lt,lost,score:z.S.score,boss:!!z.S.boss}}''')
    print(r,errs)
    await b.close()
asyncio.run(m())
