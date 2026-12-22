# v014: straight exhaust flame, 16-bit palette nebula (teal/magenta, dithered), sparkle stars
import re,pathlib
R=pathlib.Path(__file__).resolve().parents[2]
s=(R/'src/src_v013.html').read_text()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:90],s.count(a));s=s.replace(a,b)
rep("const GAME_VERSION='v013';","const GAME_VERSION='v014';")

# ---------- flame: long, layered, dead straight ----------
a=s.index("const f=((M.t*30)|0)%2,b=Math.round(sh.bank*1.6),ex=sh.x-27;");b=s.index("\n",a)
s=s[:a]+"""const b=Math.round(sh.bank*1.6),ex=sh.x-27,fy=sh.y+2+b,fl=((M.t*30)|0)%3,push=1+Math.max(0,sh.x-HOMEX)/FWDX*0.7;
    // [length, half height, colour, alpha]: widest and faintest first
    for(const[L,hh,c,al]of[[58,2.5,'#c2287a',0.45],[44,2,'#ff5a1f',0.8],[31,1.5,'#ff9a2a',1],[20,1,'#ffd95a',1],[10,0.5,'#fffbe0',1]]){
      const len=Math.round((L+fl*L*0.08)*push);g.globalAlpha=al;g.fillStyle=c;g.fillRect(ex-len*0.55,fy-hh,len*0.55,hh*2);g.fillRect(ex-len*0.8,fy-hh*0.55,len*0.25,hh*1.1);g.fillRect(ex-len,fy-0.5,len*0.2,1);}g.globalAlpha=1;"""+s[b:]

# ---------- nebula: saturated teal/magenta, Mega Drive style colour steps with ordered dither ----------
rep("vec3(.22,.60,.96),vec3(.92,.14,.34)","vec3(.06,.80,.74),vec3(.90,.10,.60)")
rep("vec3(.98,.74,.92)*","vec3(.78,.96,.98)*")
rep("vec3(.16,.34,.66)*s1","vec3(.02,.40,.48)*s1")
rep("vec3(.56,.10,.30)*s2","vec3(.46,.06,.46)*s2")
rep("float h(vec2 p){","float b2(vec2 a){a=floor(a);return fract(a.x*.5+a.y*a.y*.75);}float b4(vec2 a){return b2(a*.5)*.25+b2(a);}\nfloat h(vec2 p){")
rep("col+=(h(gl_FragCoord.xy)-.5)/128.;gl_FragColor=vec4(min(col,vec3(a)),a);}",
    "float dz=b4(gl_FragCoord.xy)-.47;col=floor(col*7.+dz+.5)/7.;a=floor(a*7.+dz+.5)/7.;gl_FragColor=vec4(min(col,vec3(a)),a);}")
rep("""  if(NB2){NB2.update(M.t,BGX*0.00012);g.drawImage(NB2.c,0,-cam*0.025,W,H);}
  g.imageSmoothingEnabled=false;""","""  g.imageSmoothingEnabled=false;
  if(NB2){NB2.update(M.t,BGX*0.00012);g.drawImage(NB2.c,0,Math.round(-cam*0.025),W,H);}""")
# four-point sparkles
rep("q.fillRect((Math.random()*1280)|0,y|0,s,s);}return c;})();","""q.fillRect((Math.random()*1280)|0,y|0,s,s);}
  for(let i=0;i<14;i++){const x=(Math.random()*1280)|0,y=(Math.random()*330)|0,r=i<4?12:6;q.fillStyle=['#aef6f2','#ffc2ee','#ffffff'][i%3];q.fillRect(x-r,y,r*2+2,2);q.fillRect(x,y-r,2,r*2+2);q.fillRect(x-2,y-2,6,6);}return c;})();""")
(R/'src/src_v014.html').write_text(s)
prev=(R/'index.html').read_text()
art=re.search(r'const ART=(\{.*?\});',prev,re.S).group(1)
out=s.replace('__ART__',art).replace('__ZORYA__',(R/'src/logo_z.txt').read_text()).replace('__GUARD__',(R/'src/logo_g.txt').read_text())
(R/'index.html').write_text(out);print('ok',len(out))
