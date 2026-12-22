# v026: intro panels 2-4 in the same painted look as panel 1
import re,json,base64,pathlib
R=pathlib.Path(__file__).resolve().parents[2]
s=(R/'src/src_v025.html').read_text()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:90],s.count(a));s=s.replace(a,b)
a=s.index("// intro panel 1:");b=s.index("function startStory(){")
s=s[:a]+(R/'tools/build/intro_moon.js').read_text()+(R/'tools/build/intro_scenes.js').read_text()+s[b:]
rep("const GAME_VERSION='v025';","const GAME_VERSION='v026';")
rep("THEY FORGOT WHY.","THEY FAILED.")
rep("KILL EACH HERALD.","DESTROY THE NIGHTMARES.")
rep("DO NOT LET IT WAKE.","DO NOT LET THE SLEEPER WAKE.")
rep("if(M.page<STORY.length-1){M.page++;M.t=0;","if(M.page<STORY.length-1){M.page++;M.t=0;M.mt=0;")
rep("if(M.t>STORY[M.page].length/30+(M.page?2.8:6))storyNext();","if(M.t>STORY[M.page].length/30+(M.page?4.4:6))storyNext();")
a=s.index("  else if(i===1){drawWorld1(0);");b=s.index("  g.globalAlpha=1;}",a)
s=s[:a]+"  else [sc_sceneWatch,sc_sceneDream,sc_sceneCharge][i-1](M.mt||0);\n"+s[b:]
(R/'src/src_v026.html').write_text(s)
html=(R/'index.html').read_text()
art=json.loads(re.search(r'const ART=(\{.*?\});',html,re.S).group(1))
files=[('in_moon','moon'),('in_cloudA','clouds_1'),('in_cloudB','clouds_2'),('in_limbA','limb_2'),('in_gaze','gaze'),('in_world','world')]
for n in ('ship2','ship4'): files+=[('in_'+n,n),('in_'+n+'_fa',n+'_fa'),('in_'+n+'_fb',n+'_fb')]
files+=[(f'in_wreck{i}',f'wreck{i}') for i in range(5)]
for key,f in files: art[key]='data:image/png;base64,'+base64.b64encode((R/f'art/intro/{f}.png').read_bytes()).decode()
out=s.replace('__ART__',json.dumps(art,separators=(',',':'))).replace('__ZORYA__',(R/'src/logo_z.txt').read_text()).replace('__GUARD__',(R/'src/logo_g.txt').read_text())
(R/'index.html').write_text(out);print('ok',len(out))
