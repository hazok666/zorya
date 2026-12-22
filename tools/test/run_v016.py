# full bot run, checkpoint restarts, brood sac births, screenshots. usage: python3 run_v016.py <shot_dir>
import asyncio,sys,pathlib
from playwright.async_api import async_playwright
R=pathlib.Path(__file__).resolve().parents[2];OUT=sys.argv[1]
BOT='''()=>{window.__bot=(until,god)=>{const z=__zor;let i=0,lost=0,maxEn=0;const by={};for(;i<60*400;i++){const S=z.S;if(z.M.mode!=='play'||S.lt>=until)break;let t=0;if(S.boss)t=(S.boss.y-187)/136;else{const es=S.en.filter(e=>e.x>S.ship.x);if(es.length){const e=es.reduce((a,b)=>a.x<b.x?a:b);t=(e.y-187)/136;}}
 if(god)S.ship.inv=1;z.setStick(Math.max(-1,Math.min(1,t)));if(i%80===0)z.press(true);if(i%80===75)z.press(false);const l=S.lives;z.step();if(S.lives<l){lost++;const k=S.boss?'boss':S.lt<90?'A':'B';by[k]=(by[k]||0)+1;}if(S.lives<2)S.lives=3;maxEn=Math.max(maxEn,S.en.length);}
 return {mode:z.M.mode,lt:+z.S.lt.toFixed(1),lost,by,maxEn,births:z.S.births||0,check:z.S.check,score:z.S.score}};return 1}'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=await b.new_page(viewport={'width':960,'height':540});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto((R/'index.html').as_uri());await pg.wait_for_timeout(300);await pg.evaluate(BOT)
    async def shot(n):await pg.wait_for_timeout(100);await pg.screenshot(path=f'{OUT}/{n}.png')
    for k in range(3):
      await pg.evaluate('__zor.newRun()');print('full',k,await pg.evaluate('__bot(999,false)'))
    await pg.evaluate('__zor.newRun()');await pg.wait_for_timeout(2500);await shot('card')
    for t,n in [(31,'sac'),(90.6,'ck1'),(101,'wall'),(122,'partB'),(180.6,'ck2'),(192,'boss')]:
      await pg.evaluate(f'__bot({t},true)');await shot(n)
    # die after each checkpoint, continue, confirm the restart point
    for t in (50,100,183):
      await pg.evaluate('__zor.newRun()');await pg.evaluate(f'__bot({t},true)')
      r=await pg.evaluate('()=>{const z=__zor;z.S.lives=1;z.S.ship.inv=0;for(let i=0;i<60*30&&z.M.mode==="play";i++){z.S.eb.push({x:z.S.ship.x,y:z.S.ship.y,vx:0,vy:0,w:5,h:5});z.S.droid.st="out";z.step();}const m=z.M.mode,ck=z.S.check;z.tap();return {m,ck,after:z.M.mode,lt:z.S.lt,card:z.S.card}}')
      print('die at',t,r)
    print('errors',errs);await b.close()
asyncio.run(main())
