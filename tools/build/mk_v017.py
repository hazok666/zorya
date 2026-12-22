# v017: new Halcyon (shots from the visible gun), ATRA is voice only (no robot; full charge fires a blast), painted asteroids
import re,base64,json,pathlib
R=pathlib.Path(__file__).resolve().parents[2]
s=(R/'src/src_v016.html').read_text()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:90],s.count(a));s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,('MISSING',a)
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
rep("const GAME_VERSION='v016';","const GAME_VERSION='v017';")
rep("const A={ship:IM.ship,","const A={ship:IM.hb_s,rocks:Array.from({length:26},(_,i)=>IM['hb_r'+i]),")
# ---- shots leave the gun under the nose ----
rep("function shoot(){const sh=S.ship,L=S.lvl,x=sh.x+34,y=sh.y,","function shoot(){const sh=S.ship,L=S.lvl,x=sh.x+38,y=sh.y+7,")
rep("const sh=S.ship,L=S.lvl,bw=[0,3,4,5,6][L],dps=[0,8,11,14,18][L],y=sh.y;","const sh=S.ship,L=S.lvl,bw=[0,3,4,5,6][L],dps=[0,8,11,14,18][L],y=sh.y+7;")
cut("  if(S.beamOn){const bw","    g.globalCompositeOperation='lighter';","  if(S.beamOn){const bw=[0,3,4,5,6][S.lvl],x0=sh.x+38,x1=S.beamEnd,t=M.t,by0=sh.y+7;\n")
rep("x===x0?g.moveTo(xx,sh.y-h):g.lineTo(xx,sh.y-h);","x===x0?g.moveTo(xx,by0-h):g.lineTo(xx,by0-h);")
rep("g.lineTo(xx,sh.y+h);}g.fill();}","g.lineTo(xx,by0+h);}g.fill();}")
rep("fxs(HALO.charge,x0,sh.y,true,0.7);if(x1<W){fxs(HALO.spark,x1,sh.y,true);fxs(HITS[((t*20)|0)%3],x1,sh.y);}}",
    "fxs(HALO.charge,x0,by0,true,0.7);if(x1<W){fxs(HALO.spark,x1,by0,true);fxs(HITS[((t*20)|0)%3],x1,by0);}}")
# ---- no robot: a full charge is a heavy blast from the gun that punches through ----
cut("  // droid\n  if(d.st==='att'){d.x=sh.x+27;","\n  ","  // charged blast\n  if(d.st==='att'){d.x=sh.x+38;d.y=sh.y+7;}else{d.x+=560*DT;if(d.x>W+14)d.st='att';}") if False else None
i=s.index("  // droid\n  if(d.st==='att')");j=s.index("\n",s.index("  else{const dx=sh.x+27-d.x",i))
s=s[:i]+"  // charged blast\n  if(d.st==='att'){d.x=sh.x+38;d.y=sh.y+7;}else{d.x+=560*DT;if(d.x>W+14)d.st='att';}"+s[j:]
rep("hit({x:d.x,y:d.y,w:16,h:13},e)){d.hit.add(e);e.hp-=4;","hit({x:d.x,y:d.y,w:22,h:20},e)){d.hit.add(e);e.hp-=8;")
rep("if(d.st==='att'&&hit({x:d.x,y:d.y,w:10,h:12},b))","if(d.st!=='att'&&hit({x:d.x,y:d.y,w:20,h:20},b))")
rep("const r=dmg(p,6,true);","const r=dmg(p,12,true);")
rep("if(r==='block'){d.st='back';","if(r==='block'){d.st='att';")
rep("(byDroid?'ATRA ':'')","(byDroid?'BLAST ':'')")
DRAW="""  // charge glow at the muzzle, then the blast itself
  {const f=S.fire.charge,mx=sh.x+38,my=sh.y+7;
    if(d.st==='att'&&f>0.05){fxs(HALO.charge,mx,my,true,0.25+0.6*f);const b=BLAST[((M.t*16)|0)&1],k=0.25+0.55*f;g.drawImage(b,mx-b.width*k/4,my-b.height*k/4,b.width*k/2,b.height*k/2);}
    if(d.st!=='att'){fxs(HALO.charge,d.x,d.y,true);streak(d.x-8,d.y,1,0,34,5,'rgba(90,190,255,0.45)');streak(d.x-6,d.y,1,0,22,2.5,'rgba(220,250,255,0.8)');fxs(BLAST[((M.t*16)|0)&1],d.x,d.y);}}
"""
cut("  // droid\n  spr(A.atra","  // enemy bullets",DRAW)
rep("T(S.droid.st==='att'?'ATRA':'AWAY',366,11,S.droid.st==='att'?'#8ff3ff':'#ff4fa0');","T('BLAST',366,11,S.fire.charge>=1?'#ffffff':S.droid.st==='att'?'#8ff3ff':'#55607a');")
rep("if(!S.say)return;if(S.say.sub){drawSub();return;}","if(!S.say)return;drawSub();return;")
# ---- the ship, its flames, shadow and life icons ----
i=s.index("    const b=Math.round(sh.bank*1.6),ex=sh.x-27");j=s.index("  // charge glow at the muzzle",i)
s=s[:i]+"""    const b=Math.round(sh.bank*1.6),fl=((M.t*24)|0)%3,push=1+Math.max(0,sh.x-HOMEX)/FWDX*0.7,f=FLAME[fl],fw=f.width/2*push,fh=f.height/2;
    for(const[ny,k]of[[1,0.8],[8,1]])g.drawImage(f,sh.x-45-fw*k,sh.y+ny+b-fh/2,fw*k,fh);
    // banking: the rear half lifts or drops a pixel so the ship tilts into the move
    if(A.ship.width){const iw=A.ship.width,ih=A.ship.height,w=iw/RS,h=ih/RS,x0=Math.round((sh.x-w/2)*RS)/RS,y0=Math.round((sh.y-h/2+b)*RS)/RS,sgn=Math.abs(sh.bank)<0.3?0:sh.bank>0?1:-1;
      g.drawImage(A.ship,0,0,iw/2|0,ih,x0,y0+sgn,(iw/2|0)/RS,h);g.drawImage(A.ship,iw/2|0,0,iw-(iw/2|0),ih,x0+(iw/2|0)/RS,y0,(iw-(iw/2|0))/RS,h);}}
"""+s[j:]
rep("const sw=(42*(1-alt*0.6))|0;","const sw=(70*(1-alt*0.6))|0;")
rep("g.drawImage(A.ship,190+i*12,4,11,6);","g.drawImage(A.ship,190+i*12,5,11,4);")
FX=r"""
// exhaust: hot core to red edge, flickering tongues, three frames
const FLAME=[0,1,2].map(n=>pix(84,13,(x,y,i,j)=>{const t=1-i/84,len=1-t,hh=6.4*Math.pow(1-t,0.55)*(0.86+0.14*Math.sin(t*19+n*2.1+(j>6?1.7:0)));
  const r=Math.abs(y)/Math.max(0.1,hh);if(r>1)return 0;const heat=(1-t)*1.25-r*0.55+(dz(i,j)-0.5)*0.22;
  return heat>0.82?[255,251,224]:heat>0.6?[255,217,90]:heat>0.4?[255,154,42]:heat>0.22?[255,90,31]:heat>0.08?[194,40,122,190]:0;}));
// charged blast: white centre, blue shell, ragged rim
const BLAST=[0,1].map(n=>pix(34,34,(x,y,i,j)=>{const a=Math.atan2(y,x),r=Math.hypot(x,y)/(15+1.8*Math.sin(a*7+n*3.1));if(r>1)return 0;const v=r+(dz(i,j)-0.5)*0.16;
  return v<0.42?[255,255,255]:v<0.62?[195,245,255]:v<0.82?[90,190,255]:[50,90,210,220];}));
"""
rep("// enemy bullet: a boiling lime orb",FX.strip('\n')+"\n// enemy bullet: a boiling lime orb")
# ---- painted asteroids in two depth layers, from two sheets ----
cut("const BELT=[],ISLES=[];","const BELTP=[];","""let BELT=null,ISLES=null;
function rockSprite(im,wpx,flip,haze){const k=wpx/im.width,c=document.createElement('canvas');c.width=Math.max(2,Math.round(wpx));c.height=Math.max(2,Math.round(im.height*k));const q=c.getContext('2d');q.imageSmoothingEnabled=false;
  if(flip){q.translate(c.width,0);q.scale(-1,1);}q.drawImage(im,0,0,c.width,c.height);q.globalCompositeOperation='source-atop';q.fillStyle='rgba(58,30,88,'+haze+')';q.fillRect(0,0,c.width,c.height);return c;}
function rocks(){if(BELT)return true;if(!A.rocks.every(i=>i&&i.complete&&i.width))return false;
  const bySize=[...A.rocks].sort((a,b)=>b.width*b.height-a.width*a.height);
  BELT=Array.from({length:24},(_,i)=>rockSprite(A.rocks[(i*7)%26],8+hsh(i*5.3)*18,i&1,0.55));
  // eight middle-distance rocks at full detail: one art pixel is one screen pixel
  ISLES=[0,5,1,9,3,12,7,14].map((n,i)=>rockSprite(bySize[n],bySize[n].width,i&1,0.28+hsh(i*9.1)*0.14));return true;}
""")
rep("k:(Math.random()*6)|0,sp:0.045","k:(Math.random()*24)|0,sp:0.045")
i=s.index("const ISLP=[");j=s.index("\n",i)
s=s[:i]+"const ISLP=[{x:90,y:222,k:0,sp:0.15},{x:250,y:92,k:5,sp:0.11},{x:410,y:240,k:3,sp:0.17},{x:560,y:130,k:1,sp:0.12},{x:700,y:228,k:2,sp:0.16},{x:850,y:74,k:7,sp:0.1},{x:980,y:196,k:6,sp:0.14},{x:1100,y:118,k:4,sp:0.13}];"+s[j:]
rep("    for(const r of BELTP){","    g.imageSmoothingEnabled=false;\n    if(rocks()){for(const r of BELTP){")
rep("Math.sin(M.t*0.12+i)*0.06);}","Math.sin(M.t*0.12+i)*0.06);}}")
# without the robot blocking the nose, the boss needs thinner fire
rep("n=B.ph?7:5;","n=B.ph?5:3;")
rep("(i-(n-1)/2)*0.16;S.eb.push({x:B.x-48,y:B.y,vx:Math.cos(a)*116,vy:Math.sin(a)*116","(i-(n-1)/2)*0.26;S.eb.push({x:B.x-48,y:B.y,vx:Math.cos(a)*104,vy:Math.sin(a)*104")
rep("a.fire=2.2;","a.fire=2.8;")
rep("g.drawImage(A.ship,190+i*12,5,11,4);","g.drawImage(A.ship,174+i*16,5,15,5);")
rep("e.fire=1.7;","e.fire=2.2;");rep("e.fire=2.7;","e.fire=3.3;")
html=(R/'index.html').read_text()
art=json.loads(re.search(r'const ART=(\{.*?\});',html,re.S).group(1))
def uri(f):return 'data:image/png;base64,'+base64.b64encode((R/f'art/r4/{f}.png').read_bytes()).decode()
art['hb_s']=uri('halcyon')
for i in range(26):art[f'hb_r{i}']=uri(f'rock{i:02d}')
(R/'src/src_v017.html').write_text(s)
out=s.replace('__ART__',json.dumps(art,separators=(',',':'))).replace('__ZORYA__',(R/'src/logo_z.txt').read_text()).replace('__GUARD__',(R/'src/logo_g.txt').read_text())
(R/'index.html').write_text(out);print('ok',len(out))
