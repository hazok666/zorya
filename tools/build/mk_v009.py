src='/home/claude/zorya/src_v008.html';dst='/home/claude/zorya/src_v009.html'
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:90],s.count(a));s=s.replace(a,b)
rep("const GAME_VERSION='v008';","const GAME_VERSION='v009';")
# ATRA stays as the drone weapon, but no longer talks: no lines, no voice, no dialogue box
rep("function say(id){if(!LINES[id])return;","function say(id){return;if(!LINES[id])return;")
rep("if(M.mode==='intro'&&!M.vo&&M.t>2.4){M.vo=1;playVoice('boot');}","")
rep('  <label>ATRA voice <input id="voc" type="checkbox"></label>\n',"")
rep("$('mus').checked=SET.music;$('voc').checked=SET.voice;}","$('mus').checked=SET.music;}")
rep("$('voc').onchange=e=>{SET.voice=e.target.checked;store.set('zor_set',SET);};","")
open(dst,'w').write(s)
b=s.replace("__ZORYA__",open('/home/claude/zorya/logo_z.txt').read()).replace("__GUARD__",open('/home/claude/zorya/logo_g.txt').read())
# art is carried over from the v008 build
import re
art=re.search(r'const ART=(\{.*?\});',open('/home/claude/zorya/zorya_v008.html').read(),re.S).group(1)
b=b.replace('__ART__',art)
open('/home/claude/zorya/zorya_v009.html','w').write(b);print('ok',len(b))
