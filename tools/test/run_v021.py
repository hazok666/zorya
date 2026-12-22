# sector 2 bot: dodges beams, shoots what is in front. usage: python3 run_v021.py <shot_dir> [runs]
import asyncio,sys,pathlib,json
from playwright.async_api import async_playwright
R=pathlib.Path(__file__).resolve().parents[2];OUT=sys.argv[1]
BOT='''()=>{window.__bot=(until,god)=>{const z=__zor;let i=0,lost=0;const by={};let bossT=0;
 for(;i<60*420;i++){const S=z.S;if(z.M.mode!=='play'||S.lt>=until)break;const sh=S.ship;
  let t=sh.y;if(S.boss&&S.boss.k===2){const es=S.boss.eyes.filter(e=>!e.out&&(e.las&&e.las.on||e.hold>0));if(es.length)t=S.boss.y+es[0].sy-7;else t=S.boss.y+60;bossT+=1/60;}
  else if(S.boss){t=S.boss.y;}else{const es=S.en.filter(e=>e.x>sh.x+20);if(es.length){const e=es.reduce((a,b)=>a.x<b.x?a:b);t=e.y-7;}}
  // keep clear of beams
  const at=(B,x)=>B.oy+(B.ey-B.oy)*(x-B.ox)/(B.ex-B.ox);
  const bad=y=>S.beams.some(B=>(B.fire||B.p>0.35)&&Math.abs(at(B,sh.x)-y)<16);
  if(bad(t)||bad(sh.y)){for(let d=0;d<260;d+=8){if(t-d>60&&!bad(t-d)){t=t-d;break;}if(t+d<320&&!bad(t+d)){t=t+d;break;}}}
  if(god)sh.inv=1;z.setStick(Math.max(-1,Math.min(1,(t-187)/136)));if(i%80===0)z.press(true);if(i%80===75)z.press(false);const l=S.lives;z.step();if(S.lives<l){lost++;const k=S.boss?'boss':S.lt<90?'A':'B';by[k]=(by[k]||0)+1;}if(S.lives<2)S.lives=3;}
 const S=z.S;return {mode:z.M.mode,sec:S.sec,lt:+S.lt.toFixed(1),lost,by,bossSecs:Math.round(bossT),eyes:S.parts,check:S.check,score:S.score}};return 1}'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=await b.new_page(viewport={'width':960,'height':540});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto((R/'index.html').as_uri());await pg.wait_for_timeout(400);await pg.evaluate(BOT)
    async def shot(n):await pg.wait_for_timeout(250);await pg.screenshot(path=f'{OUT}/{n}.png')
    await pg.evaluate('__zor.newRun(0,2)');await pg.wait_for_timeout(1800);await shot('g_card');print('errors so far',errs)
    for t,n in [(27,'g_a'),(43,'g_clus'),(63,'g_stalk'),(105,'g_dive'),(128,'g_b'),(188,'g_boss'),(195,'g_boss2')]:
      print(n,await pg.evaluate(f'__bot({t},true)'));await shot(n)
    for k in range(int(sys.argv[2]) if len(sys.argv)>2 else 3):
      await pg.evaluate('__zor.newRun(0,2)');print('full s2',k,await pg.evaluate('__bot(999,false)'))
    await shot('g_clear')
    for t in (50,100,183):
      await pg.evaluate('__zor.newRun(0,2)');await pg.evaluate(f'__bot({t},true)')
      r=await pg.evaluate('()=>{const z=__zor;z.S.lives=1;z.S.ship.inv=0;for(let i=0;i<60*40&&z.M.mode==="play";i++){z.S.eb.push({x:z.S.ship.x,y:z.S.ship.y,vx:0,vy:0,w:5,h:5});z.S.droid.st="out";z.step();}const m=z.M.mode,ck=z.S.check;z.tap();return {m,ck,after:z.M.mode,sec:z.S.sec,lt:z.S.lt}}')
      print('die at',t,r)
    # sector 1 still works and leads into sector 2
    await pg.evaluate('__zor.newRun()');r=await pg.evaluate('__bot(999,false)');print('full s1',r)
    r=await pg.evaluate('()=>{const z=__zor,sc=z.S.score;z.M.t=3;z.tap();return {mode:z.M.mode,sec:z.S.sec,kept:z.S.score===sc,lt:z.S.lt}}');print('after clear',r)
    await pg.evaluate("__zor.go('title')");await pg.wait_for_timeout(600);await shot('g_title')
    await pg.mouse.click(110,492);await pg.wait_for_timeout(200);print('title button',await pg.evaluate('[__zor.M.mode,__zor.S&&__zor.S.sec]'))
    print('errors',errs[:5]);await b.close()
asyncio.run(main())
