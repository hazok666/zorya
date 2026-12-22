# v022: story intro, hidden level menu (web only), own music for sector 2
import re,pathlib
R=pathlib.Path(__file__).resolve().parents[2]
s=(R/'src/src_v021.html').read_text()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:90],s.count(a));s=s.replace(a,b)
rep("const GAME_VERSION='v021';","const GAME_VERSION='v022';")
# ---- sector 2 music: same band and shape as stage1, its own harmony and melody ----
S2='''const S2A=[[[76,3],[72,3],[69,2],[81,6,-2],[79,2]],[[77,4],[76,2],[72,2],[77,6,-1],[76,2]],[[74,3],[71,3],[67,2],[79,6,-2],[77,2]],[[76,6],[80,2],[83,8,-2]],
  [[84,4,-1],[83,2],[81,2],[76,8]],[[81,4],[77,2],[72,2],[77,4],[81,4]],[[81,3],[77,3],[74,2],[86,6,-2],[84,2]],[[83,4],[80,4],[76,4],[71,4]]];
const S2B=[[[81,12,-3],[84,4]],[[83,8],[79,4],[74,4]],[[76,10,-2],[72,2],[76,4]],[[81,4],[83,4],[84,8,-1]],[[86,6],[84,2],[81,8]],[[83,6],[81,2],[79,8]],[[80,4],[83,4],[88,8,-2]],[[86,4],[83,4],[80,8]]];
Object.assign(CH,{G:[43,[55,59,62]],E:[40,[52,56,59]],Dm:[38,[50,53,57]]});
const SONGS={
  stage2:{bpm:148,ch:['Am','F','G','E','Am','F','Dm','E','F','G','Am','Am','F','G','E','E'],lead:seq([...S2A,...S2B]),lv:0.075,
    bass:'pump',arp:b=>b<8,pad:b=>b>=8,brass:b=>b<8?'..x.......x.....':'x.......x.......',
    K:'x..x..x.x..x....',Sn:'....x.......x...',H:'x.x.x.x.x.x.x.x.',fill:'....x...x.x.xxxx',crash:b=>b===0||b===8},
'''
rep("const SONGS={\n",S2)
rep("go('play');\n  playMusic('stage1');","go('play');\n  playMusic(two?'stage2':'stage1');")
# ---- intro and level menu ----
code=(R/'tools/build/intro_dev.js').read_text()
rep("// ================= meta state machine =================",code+"// ================= meta state machine =================")
rep("function coin(sec){beep(1320,0.05,'square',0.05);beep(1760,0.09,'square',0.05,80);newRun(0,sec);}",
    "function coin(){beep(1320,0.05,'square',0.05);beep(1760,0.09,'square',0.05,80);startStory();}")
rep("if(M.mode==='intro'){if(M.t<3.6){M.t=3.6;return;}coin();return;}","if(M.mode==='story'){storyTap();return;}\n  if(M.mode==='dev'){devTap();return;}\n  if(DEV&&(M.mode==='intro'||M.mode==='title')&&onLogo()){logoTap();return;}\n  if(M.mode==='intro'){if(M.t<3.6){M.t=3.6;return;}coin();return;}")
rep("if(M.mode==='title'||M.mode==='scores'){coin(IN.tx<250&&IN.ty>450?2:1);IN.tx=999;return;}","if(M.mode==='title'||M.mode==='scores'){coin();return;}")
rep("  stxt('SECTOR 2 >',112,SH*0.91,'#ff8a4a',16);\n","")
rep("if(M.mode!=='play')return;\n  if(S.stop>0)","if(M.mode==='story'){storyStep();return;}\n  if(M.mode!=='play')return;\n  if(S.stop>0)")
rep("M.mode==='scores'||M.mode==='power'){M.t+=DT;","M.mode==='scores'||M.mode==='power'||M.mode==='dev'){M.t+=DT;")
rep("if(M.mode==='boot'){UI(drawBoot);blit();return;}","if(M.mode==='boot'){UI(drawBoot);blit();return;}\n  if(M.mode==='story'){drawStory();UI(drawStoryText);blit();return;}\n  if(M.mode==='dev'){UI(drawDev);blit();return;}")
rep("function shipHit(dx){const sh=S.ship;if(sh.inv>0)return;","function shipHit(dx){const sh=S.ship;if(sh.inv>0||(S.dev&&GOD))return;")
rep("function afterRun(){if(","function afterRun(){if(S&&S.dev){S=null;go('title');playMusic('title');return;}if(")
rep("ext:S.ext,bestChain:S.bestChain};","ext:S.ext,bestChain:S.bestChain,dev:S.dev};")
rep("const ck=S.check;newRun(ck,S.sec);S.score=0;","const ck=S.check,dev=S.dev;newRun(ck,S.sec);S.dev=dev;S.score=0;")
rep("closeMenu();TIM=[];newRun(false,S?S.sec:1);","closeMenu();TIM=[];const dev=S&&S.dev;newRun(false,S?S.sec:1);S.dev=dev;")
(R/'src/src_v022.html').write_text(s)
html=(R/'index.html').read_text()
art=re.search(r'const ART=(\{.*?\});',html,re.S).group(1)
out=s.replace('__ART__',art).replace('__ZORYA__',(R/'src/logo_z.txt').read_text()).replace('__GUARD__',(R/'src/logo_g.txt').read_text())
(R/'index.html').write_text(out);print('ok',len(out))
