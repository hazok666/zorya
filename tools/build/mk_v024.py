# v024: intro panel 1 is a red moon with a huge limb coiling round it (the sleeper is never shown)
import re,pathlib
R=pathlib.Path(__file__).resolve().parents[2]
s=(R/'src/src_v023.html').read_text()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:90],s.count(a));s=s.replace(a,b)
rep("const GAME_VERSION='v023';","const GAME_VERSION='v024';")
code=(R/'tools/build/intro_moon.js').read_text()
rep("function startStory(){BGX=0;S=null;M.page=0;",code+"function startStory(){BGX=0;S=null;M.page=0;M.mt=0;")
rep("function storyStep(){M.t+=DT;","function storyStep(){M.t+=DT;M.mt=(M.mt||0)+DT;")
a=s.index("  if(i===0){g.drawImage(STARC");b=s.index("  else if(i===1){drawWorld1(0);",a)
s=s[:a]+"  if(i===0){drawMoon(M.mt||0);}\n"+s[b:]
(R/'src/src_v024.html').write_text(s)
html=(R/'index.html').read_text()
art=re.search(r'const ART=(\{.*?\});',html,re.S).group(1)
out=s.replace('__ART__',art).replace('__ZORYA__',(R/'src/logo_z.txt').read_text()).replace('__GUARD__',(R/'src/logo_g.txt').read_text())
(R/'index.html').write_text(out);print('ok',len(out))
