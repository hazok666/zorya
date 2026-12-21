import json,base64
src='/home/claude/zorya/src_v007.html';dst='/home/claude/zorya/src_v008.html'
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:100],s.count(a))
    s=s.replace(a,b)
def between(a,b):
    i=s.index(a);j=s.index(b,i);return s[i:j]

rep("const GAME_VERSION='v007';","const GAME_VERSION='v008';")
rep("' · art round 1'","' · art round 2 · 640×360'")
# ---------- resolution: game 640x360, screen canvas 1280x720 (exact 2x), intro keeps its 960x540 layout via a 4/3 transform ----------
rep('<canvas id="c" width="960" height="540"></canvas>','<canvas id="c" width="1280" height="720"></canvas>')
rep("const SW=960,SH=540,W=480,H=270,TOP=18,BOT=262,HOME=140,GY=212;","const SW=960,SH=540,W=640,H=360,TOP=24,BOT=350,HOME=187,GY=283;")
rep("function render(dt){\n  sx.setTransform(1,0,0,1,0,0);","function UI(f){g.save();g.setTransform(4/3,0,0,4/3,0,0);f();g.restore();}\nfunction render(dt){\n  sx.setTransform(4/3,0,0,4/3,0,0);")
rep("const OFF=()=>102;","const OFF=()=>136;")
rep("const HOMEX=70,BACKX=30,FWDX=60;","const HOMEX=80,BACKX=40,FWDX=80;")
rep("ship:{x:70,y:","ship:{x:80,y:")
rep("S.scroll=ease(k);sh.x=70;","S.scroll=ease(k);sh.x=80;")
rep("function onPause(e){const gx=(e.clientX-ox)/scale/2,gy=(e.clientY-oy)/scale/2;return gx>W-28&&gy<18;}",
    "function onPause(e){const gx=(e.clientX-ox)/scale/1.5,gy=(e.clientY-oy)/scale/1.5;return gx>W-37&&gy<24;}")
# UI screens keep their 480x270 layout and are drawn scaled 4/3
for f in ["function drawBoot(){","function drawScores(){","function drawEntry(){","function drawClear(){","function drawCont(){","function drawSay(){","function drawSub(){","function drawHUD(){"]:
    rep(f,f+"const W=480,H=270;")
rep("if(M.mode==='boot'){drawBoot();blit();return;}","if(M.mode==='boot'){UI(drawBoot);blit();return;}")
rep("drawStars(0);drawScores();","drawStars(0);UI(drawScores);")
rep("drawOverlays();drawHUD();drawSay();","drawOverlays();UI(drawHUD);UI(drawSay);")
rep("if(M.mode==='clear'){drawClear();drawSay();}if(M.mode==='cont')drawCont();if(M.mode==='entry')drawEntry();",
    "if(M.mode==='clear'){UI(drawClear);UI(drawSay);}if(M.mode==='cont')UI(drawCont);if(M.mode==='entry')UI(drawEntry);")
rep("neon('SECTOR 1',W/2,108,22,'#2ad4c8');T('THE HOME MOON',W/2,126,'#ecebff',8,'center');","neon('SECTOR 1',W/2,144,29,'#2ad4c8');T('THE HOME MOON',W/2,168,'#ecebff',11,'center');")
rep("g.fillRect(0,96,W,44);neon('WARNING',W/2,126,26,'#ff4fa0');","g.fillRect(0,128,W,59);neon('WARNING',W/2,168,34,'#ff4fa0');")
rep("g.fillStyle='#2a1840';g.fillRect(140,H-9,200,4);g.fillStyle='#b8ff3a';g.fillRect(140,H-9,(200*tot/mx)|0,4);","g.fillStyle='#2a1840';g.fillRect(200,H-11,240,5);g.fillStyle='#b8ff3a';g.fillRect(200,H-11,(240*tot/mx)|0,5);")
rep("T('THE HUSK',140,H-12,'#b8ff3a',8);","T('THE HUSK',200,H-15,'#b8ff3a',10);")
# ---------- pace: the screen is a third wider, so things move ~25% faster to keep the rhythm ----------
rep("const TY={mite:{hp:2,w:30,h:16,pts:150,v:110},drifter:{hp:3,w:30,h:20,pts:250,v:78},spitter:{hp:6,w:32,h:22,pts:600,v:74},\n  grub:{hp:22,w:70,h:32,pts:2000,v:30},egg:{hp:4,w:24,h:20,pts:400,v:50}};",
    "const TY={mite:{hp:2,w:30,h:16,pts:150,v:138},drifter:{hp:3,w:30,h:20,pts:250,v:98},spitter:{hp:6,w:32,h:22,pts:600,v:92},\n  grub:{hp:22,w:70,h:32,pts:2000,v:38},egg:{hp:4,w:24,h:20,pts:400,v:62}};")
rep("const v=kind==='m'?150:450;","const v=kind==='m'?190:560;")
rep("let sp=Math.min(300,","let sp=Math.min(380,")
rep("d.x+=470*DT;","d.x+=600*DT;");rep("v=520*DT;if(L<v)","v=650*DT;if(L<v)")
rep("u.x-=38*DT;","u.x-=48*DT;")
rep("BGX+=60*(S.scroll","BGX+=75*(S.scroll")
rep("vx:Math.cos(a)*92,vy:Math.sin(a)*92","vx:Math.cos(a)*112,vy:Math.sin(a)*112")
rep("vx:-84*Math.cos(a),vy:84*Math.sin(a)","vx:-102*Math.cos(a),vy:102*Math.sin(a)")
rep("vx:Math.cos(a)*96,vy:Math.sin(a)*96","vx:Math.cos(a)*116,vy:Math.sin(a)*116")
rep("vx:-90*Math.cos(v),vy:90*Math.sin(v)","vx:-110*Math.cos(v),vy:110*Math.sin(v)")
rep("(e.amp||50)","(e.amp||66)")
rep("{amp:70,ph:0}","{amp:93,ph:0}");rep("{amp:45,ph:i}","{amp:60,ph:i}");rep("{amp:80,ph:i*0.5}","{amp:106,ph:i*0.5}")
rep("spawn(type,y+k*24)","spawn(type,y+k*30)")
rep("e.y=e.y0+Math.sin(e.t*3)*6;","e.y=e.y0+Math.sin(e.t*3)*8;")
# boss placement for the wider screen
rep("S.boss={x:W+70,y:HOME,t:0,ph:0,hp:62,","S.boss={x:W+90,y:HOME,t:0,ph:0,hp:52,")
rep("if(B.x>W-150)B.x-=48*DT;","if(B.x>W-190)B.x-=58*DT;")
rep("B.x<W-130",'B.x<W-170',2)
rep("B.y=HOME-4+Math.sin(B.t*(B.ph?0.9:0.6))*(B.ph?46:36);","B.y=HOME-6+Math.sin(B.t*(B.ph?0.9:0.6))*(B.ph?62:48);")
rep("line('mite',B.y+rnd(-30,30),3,0.2)","line('mite',B.y+rnd(-40,40),3,0.2)")

# ---------- stars for the wider sky ----------
rep("SKYM[y*c.width+x]=mx<34?1:0;","SKYM[y*c.width+x]=mx<46?1:0;")
rep("for(let i=0;i<54;i++)TW.push({x:Math.random()*480,y:6+Math.random()*190,","for(let i=0;i<72;i++)TW.push({x:Math.random()*640,y:6+Math.random()*250,")
rep("x=((s.x-BGX*0.025)%480+480)%480","x=((s.x-BGX*0.025)%640+640)%640")
rep("pk:i<5?0.6:0.22+Math.random()*0.16","pk:i<6?0.6:0.22+Math.random()*0.16")
# road props: crystals and the odd dome
rep("const GSPD=1.0;const ROAD=[];{let d=760;while(d<26000){ROAD.push({d,k:['dome','mast','tower','dome','mast'][(Math.random()*5)|0]});d+=rnd(260,620);}}",
    "const GSPD=1.0;const ROAD=[];{let d=820;while(d<32000){ROAD.push({d,k:['cry1','cry2','cry3','cry4','cry5','cry1','cry2','cry4','dome','mast'][(Math.random()*10)|0]});d+=rnd(150,420);}}")
rep("husk:IM.husk,claw:IM.claw,core:[IM.core0,IM.core1,IM.core2],sky:IM.sky,mtn:IM.mtn,ground:IM.ground,dome:IM.dome,mast:IM.mast,tower:IM.tower};",
    "husk:IM.husk,claw:IM.claw,core:[IM.core0,IM.core1,IM.core2],sky:IM.sky,mtn:IM.mtn,ground:IM.ground,dome:IM.dome,mast:IM.mast,tower:IM.tower,\n  cry1:IM.cry1,cry2:IM.cry2,cry3:IM.cry3,cry4:IM.cry4,cry5:IM.cry5,bm:fr('bm',7),bl:fr('bl',7),sp:fr('sp',4)};")

# ---------- background for 640x360 ----------
a=between("function drawBG(){","  // home base + road props")
rep(a,"""function drawBG(){
  const cam=S?S.cam:0,sc=S?S.scroll:1;
  g.fillStyle='#0a1a22';g.fillRect(0,0,W,H);
  if(A.sky.width)g.drawImage(A.sky,0,(3-cam*0.03)|0);
  drawStars(cam);
  const gh=H-GY,gy0=(GY-cam*0.22)|0;
  // mountains: one tiling layer between sky and ground
  if(A.mtn.width){const mw=A.mtn.width,mx=-(BGX*0.16)%mw,my=(GY-96-cam*0.10)|0;for(let k=0;k<3;k++)g.drawImage(A.mtn,(mx+k*mw)|0,my);
    const myb=my+A.mtn.height-6;if(gy0+30>myb){g.fillStyle='#231a36';g.fillRect(0,myb,W,gy0+30-myb);}}
  // ground strip: scrolls as one piece (its perspective is painted in)
  g.fillStyle='#2a2036';g.fillRect(0,gy0+60,W,H-gy0);
  if(A.ground.width){const gw=A.ground.width,xx=-(BGX*GSPD)%gw;for(let k=0;k<2;k++)g.drawImage(A.ground,(xx+k*gw)|0,gy0-10);}
""")
rep("const bspd=GSPD,bx=200-BGX*bspd,by=gy0+21;","const bspd=GSPD,bx=200-BGX*bspd,by=gy0+18;")
rep("(gy0+32)|0,sw,2);g.fillRect((sh.x-sw/2+2+alt*10)|0,(gy0+31)|0","(gy0+22)|0,sw,2);g.fillRect((sh.x-sw/2+2+alt*10)|0,(gy0+21)|0")

# ---------- sprite explosions ----------
rep("function debris(x,y,col,n){","""const BFPS={sp:26,bm:15,bl:13};
function boom(k,x,y,delay){S.bx.push({k,x,y,t:-(delay||0)});}
function debris(x,y,col,n){""")
rep("ups:[],deb:[],","ups:[],deb:[],bx:[],")
rep("for(const p of S.pops){p.t+=DT;p.y-=16*DT;}","for(const b of S.bx){b.t+=DT;b.x-=(b.k==='bl'?20:28)*DT;}S.bx=S.bx.filter(b=>b.t*BFPS[b.k]<A[b.k].length);\n  for(const p of S.pops){p.t+=DT;p.y-=16*DT;}")
rep("burst(e.x,e.y,cols,e.type==='grub'?30:12);","if(e.type==='grub'){boom('bl',e.x,e.y);boom('bm',e.x-22,e.y-8,0.12);boom('bm',e.x+20,e.y+6,0.22);}else boom('bm',e.x,e.y);burst(e.x,e.y,cols,e.type==='grub'?10:4);")
rep("burst(s.x,s.y,['#fff'],2,0.5);SFX.hit();","boom('sp',s.x,s.y);SFX.hit();")
rep("burst(s.x,s.y,[r==='block'?'#8a8fa8':'#fff'],2,0.5);","if(r==='block')burst(s.x,s.y,['#8a8fa8'],2,0.5);else boom('sp',s.x,s.y);")
rep("burst(p.x,p.y,[TEAL,'#fff',VIOL],40,1.6);","boom('bl',p.x+10,p.y);boom('bm',p.x-25,p.y-6,0.1);boom('bm',p.x+40,p.y+4,0.2);burst(p.x,p.y,[TEAL,'#fff',VIOL],16,1.4);")
rep("burst(B.x+rnd(-40,110),B.y+rnd(-50,40),[TEAL,VIOL,LIME,'#fff'],8);","if(Math.random()<0.25)boom(Math.random()<0.5?'bl':'bm',B.x+rnd(-50,120),B.y+rnd(-55,45));")
rep("burst(B.x+30,B.y,[TEAL,VIOL,LIME,GOLD,'#fff'],110,2.6);","for(let i=0;i<7;i++)boom('bl',B.x+rnd(-40,110),B.y+rnd(-45,40),i*0.09);burst(B.x+30,B.y,[TEAL,VIOL,LIME,GOLD,'#fff'],40,2.2);")
rep("burst(sh.x,sh.y,['#ff4fa0','#fff',ORG],26);","boom('bm',sh.x,sh.y);burst(sh.x,sh.y,['#ff4fa0','#fff',ORG],12);")
rep("  if(S.boss)drawBoss(S.boss);\n","  if(S.boss)drawBoss(S.boss);\n  for(const b of S.bx){if(b.t<0)continue;const im=A[b.k][Math.min(A[b.k].length-1,(b.t*BFPS[b.k])|0)];spr(im,b.x,b.y);}\n")

rep('mx=62+60;','mx=52+60;')
open(dst,'w').write(s)
art={'ship':'r2/halcyon3_pop','husk':'husk_body','claw':'husk_claw_teal','core0':'husk_core_fit_0','core1':'husk_core_fit_1','core2':'husk_core_fit_2',
 'sky':'r2/sky640','mtn':'r2/mtn','ground':'r2/gnd','dome':'prop_dome','mast':'prop_mast','tower':'prop_tower',
 'egg1':'eggpod_f1','egg2':'eggpod_f2','por1':'atra_portrait_f1','por2':'atra_portrait_f2'}
for i in range(1,5):
    art[f'atra{i}']=f'atra_hand_f{i}';art[f'mite{i}']=f'mite_f{i}';art[f'drifter{i}']=f'drifter_full_f{i}';art[f'spitter{i}']=f'spitter_f{i}';art[f'grub{i}']=f'grub_f{i}';art[f'sp{i}']=f'r2/spark_{i}'
for i in range(1,6):art[f'cry{i}']=f'r2/cry_{i}'
for i in range(1,8):art[f'bm{i}']=f'r2/bm_{i}';art[f'bl{i}']=f'r2/bl_{i}'
D={k:'data:image/png;base64,'+base64.b64encode(open(f'/home/claude/art/{v}.png','rb').read()).decode() for k,v in art.items()}
v=json.load(open('/home/claude/voicegen/voice_b64.json'))
b=s.replace('__ART__',json.dumps(D)).replace('const VO={};','const VO='+json.dumps(v)+';',1)
b=b.replace("__ZORYA__",open('/home/claude/zorya/logo_z.txt').read()).replace("__GUARD__",open('/home/claude/zorya/logo_g.txt').read())
assert 'const VO={"' in b
open('/home/claude/zorya/zorya_v008.html','w').write(b);print('ok',len(b))
