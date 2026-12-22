# v025: animated intro panel 1 with Eric's art (moon, two cloud banks, two limbs)
import re,json,base64,pathlib
R=pathlib.Path(__file__).resolve().parents[2]
s=(R/'src/src_v024.html').read_text()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:90],s.count(a));s=s.replace(a,b)
rep("const GAME_VERSION='v024';","const GAME_VERSION='v025';")
a=s.index("// intro panel 1:");b=s.index("function startStory(){")
s=s[:a]+(R/'tools/build/intro_moon.js').read_text()+s[b:]
rep("if(M.t>STORY[M.page].length/30+2.8)storyNext();","if(M.t>STORY[M.page].length/30+(M.page?2.8:6))storyNext();")
(R/'src/src_v025.html').write_text(s)
html=(R/'index.html').read_text()
art=json.loads(re.search(r'const ART=(\{.*?\});',html,re.S).group(1))
for key,f in [('in_moon','moon'),('in_cloudA','clouds_1'),('in_cloudB','clouds_2'),('in_limbA','limb_2')]:
    art[key]='data:image/png;base64,'+base64.b64encode((R/f'art/intro/{f}.png').read_bytes()).decode()
art.pop('in_limbB',None)
out=s.replace('__ART__',json.dumps(art,separators=(',',':'))).replace('__ZORYA__',(R/'src/logo_z.txt').read_text()).replace('__GUARD__',(R/'src/logo_g.txt').read_text())
(R/'index.html').write_text(out);print('ok',len(out))
