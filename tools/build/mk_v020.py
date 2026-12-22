# v020: headings in Tiny5 (lighter pixel font), sizes chosen so each font pixel is a whole number of screen pixels
import re,base64,pathlib
R=pathlib.Path(__file__).resolve().parents[2]
s=(R/'src/src_v019.html').read_text()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:90],s.count(a));s=s.replace(a,b)
rep("const GAME_VERSION='v019';","const GAME_VERSION='v020';")
face="@font-face{font-family:'Tiny5';src:url(data:font/woff2;base64,%s) format('woff2')}"%base64.b64encode((R/'art/fonts/tiny5-latin-400-normal.woff2').read_bytes()).decode()
rep("@font-face{font-family:'Russo One';",face+"@font-face{font-family:'Russo One';")
rep("function neon(s,x,y,size){g.font=`700 ${size}px Silkscreen, monospace`;","function neon(s,x,y,size){g.font=`${size}px Tiny5, Silkscreen, monospace`;")
rep("neon('SECTOR 1',W/2,70,14);","neon('SECTOR 1',W/2,70,16);")
rep("neon('WARNING',W/2,163,18);","neon('WARNING',W/2,166,24);")
for n,y in (("'HIGH SCORES'",'52'),("'NEW HI-SCORE!'",'66')):rep(f"neon({n},W/2,{y},13);",f"neon({n},W/2,{y},18);")
rep("neon('SECTOR CLEAR',W/2,(S.say?100:74),14)","neon('SECTOR CLEAR',W/2,(S.say?100:74),18)")
rep("neon('CONTINUE?',W/2,100,14)","neon('CONTINUE?',W/2,100,18)")
(R/'src/src_v020.html').write_text(s)
html=(R/'index.html').read_text()
art=re.search(r'const ART=(\{.*?\});',html,re.S).group(1)
out=s.replace('__ART__',art).replace('__ZORYA__',(R/'src/logo_z.txt').read_text()).replace('__GUARD__',(R/'src/logo_g.txt').read_text())
(R/'index.html').write_text(out);print('ok',len(out))
