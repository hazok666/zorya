# v016: new boss (the Husk v2) from Eric's art: flapping wings, opening chest, clawed limbs
import re,base64,pathlib
R=pathlib.Path(__file__).resolve().parents[2]
s=(R/'src/src_v015.html').read_text()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:90],s.count(a));s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,('MISSING',a)
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
rep("const GAME_VERSION='v015';","const GAME_VERSION='v016';")
rep(r"i.hr=/^h[wsmk]\d/.test(k)",r"i.hr=/^h([wsmk]\d|b_)/.test(k)")
rep("husk:IM.husk,claw:IM.claw,","husk:IM.husk,claw:IM.claw,bc:IM.hb_c,bo:IM.hb_o,wu:IM.hb_wu,wd:IM.hb_wd,limb:IM.hb_l,")
rep("S.boss={x:W+90,","S.boss={x:W+130,")
rep("arms:[{dy:-32,hp:30,fire:1.2,fl:0},{dy:22,hp:30,fire:2.0,fl:0}]","arms:[{dy:-38,hp:30,fire:1.2,fl:0},{dy:36,hp:30,fire:2.0,fl:0}]")
# hit boxes follow the new shape; the shell leaves a clear lane into the chest
rep("out.push({kind:'shell',x:B.x+40,y:B.y-6,w:156,h:104});",
    "out.push({kind:'shell',i:1,x:B.x+12,y:B.y-12,w:64,h:118},{kind:'shell',i:2,x:B.x-36,y:B.y-48,w:44,h:52},{kind:'shell',i:3,x:B.x-36,y:B.y+32,w:40,h:24});")
DRAW=r"""let WDARK=null;function wingDark(){if(WDARK||!A.wu.complete||!A.wu.width||!A.wd.complete||!A.wd.width)return WDARK;
  WDARK=[A.wu,A.wd].map(im=>{const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const q=c.getContext('2d');q.drawImage(im,0,0);q.globalCompositeOperation='source-atop';q.fillStyle='rgba(12,8,34,0.55)';q.fillRect(0,0,c.width,c.height);c.hr=true;return c;});return WDARK;}
// one wing, turned about its shoulder; two drawn poses with a small rotation between them
function wing(set,sx,sy,f){const up=f>0,im=set[up?0:1];if(!im||!im.width)return;const ax=up?11:7,ay=up?96:39,a=up?0.3*(1-f):-0.3*(1+f);
  g.save();g.translate(sx|0,sy|0);g.rotate(a);g.drawImage(im,-ax,-ay,im.width/RS,im.height/RS);g.restore();}
function drawBoss(B){
  const x=B.x,y=B.y,bx=(x-64)|0,by=(y-77)|0,w=B.t*(B.ph?7:4.2),dk=wingDark(),sx=x+30,sy=y-34;
  if(dk)wing(dk,sx-22,sy-10,Math.sin(w-0.7));
  const limb=(a,i)=>{const im=A.limb;if(!im.width)return;const wob=Math.round(Math.sin(B.t*3+i*2)*3),lx=(x-118+wob)|0,ly=(y+a.dy-20)|0;
    if(a.hp<=0)return;
    g.drawImage(im,lx,ly,im.width/RS,im.height/RS);if(a.fl>0)flashSpr(im,lx+im.width/4,ly+im.height/4);};
  limb(B.arms[0],0);
  const im=B.open?A.bo:A.bc,per=B.ph?2.4:3.4,warn=!B.open&&B.cyc%per>per-0.35,jx=warn?((B.t*30|0)&1)*2-1:0;
  if(im.width){g.drawImage(im,bx+jx,by,im.width/RS,im.height/RS);if(B.fl>0&&(M.t*12|0)&1){g.globalAlpha=0.35;flashSpr(im,bx+jx+im.width/4,by+im.height/4);g.globalAlpha=1;}}
  limb(B.arms[1],1);
  wing([A.wu,A.wd],sx,sy,Math.sin(w));
  // boss bar
  const tot=B.hp+B.arms.reduce((s,a)=>s+Math.max(0,a.hp),0),mx=52+60;g.fillStyle='#2a1840';g.fillRect(200,H-11,240,5);g.fillStyle='#b8ff3a';g.fillRect(200,H-11,(240*tot/mx)|0,5);
  T('THE HUSK',200,H-15,'#b8ff3a',10);
}
"""
cut("function drawBoss(B){","function drawGlow(){",DRAW)
# wounds in flesh and bone colours
rep("burst(p.x,p.y,[TEAL,'#fff',VIOL],16,1.4);debris(p.x,p.y,TEAL,8)","burst(p.x,p.y,['#c4323a','#e8dca8','#8a1f2c'],16,1.4);debris(p.x,p.y,'#8a1f2c',8);splat(p.x,p.y,14)")
# longer fight: more health, and each chest opening soaks only so much before the ribs shut
rep("t:0,ph:0,hp:52,","t:0,ph:0,hp:220,soak:0,cn:-1,")
rep("hp:30,fire:1.2","hp:55,fire:1.2");rep("hp:30,fire:2.0","hp:55,fire:2.0")
rep("B.open=cp<openT?1:0;","const cn=Math.floor(B.cyc/per);if(cn!==B.cn){B.cn=cn;B.soak=0;}B.open=cp<openT&&B.soak<22?1:0;")
rep("B.hp-=n;B.fl=0.06;","n=Math.min(n,22-B.soak);B.soak+=n;B.hp-=n;B.fl=0.06;if(B.soak>=22)B.open=0;")
s=s.replace("mx=52+60;","mx=220+110;")
html=(R/'index.html').read_text()
art=re.search(r'const ART=(\{.*?\});',html,re.S).group(1)
import json
art=json.loads(art)
for k,f in (('hb_c','body_c'),('hb_o','body_o'),('hb_wu','wing_up'),('hb_wd','wing_dn'),('hb_l','limb')):
    art[k]='data:image/png;base64,'+base64.b64encode((R/f'art/r4/{f}.png').read_bytes()).decode()
(R/'src/src_v016.html').write_text(s)
out=s.replace('__ART__',json.dumps(art,separators=(',',':'))).replace('__ZORYA__',(R/'src/logo_z.txt').read_text()).replace('__GUARD__',(R/'src/logo_g.txt').read_text())
(R/'index.html').write_text(out);print('ok',len(out))
