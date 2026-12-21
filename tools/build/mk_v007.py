import json,base64,re
src='/home/claude/zorya/src_v006.html';dst='/home/claude/zorya/src_v007.html'
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:100],s.count(a))
    s=s.replace(a,b)
def between(a,b):
    i=s.index(a);j=s.index(b,i);return s[i:j]

rep("const GAME_VERSION='v006';","const GAME_VERSION='v007';")
rep("' · placeholder art drawn in code'","' · art round 1'")

# ---------- real art: embedded PNGs, loaded once ----------
rep("// ================= background: the home moon (drawn once, scrolled) =================",
"""// ================= real art (round 1), embedded =================
const ART=__ART__;const IM={};for(const k in ART){const i=new Image();i.src=ART[k];IM[k]=i;}
const fr=(n,c)=>Array.from({length:c},(_,i)=>IM[n+(i+1)]);
const A={ship:IM.ship,atra:fr('atra',4),por:fr('por',2),mite:fr('mite',4),drifter:fr('drifter',4),spitter:fr('spitter',4),grub:fr('grub',4),egg:fr('egg',2),
  husk:IM.husk,claw:IM.claw,core:[IM.core0,IM.core1,IM.core2],sky:IM.sky,mtn:IM.mtn,ground:IM.ground,dome:IM.dome,mast:IM.mast,tower:IM.tower};
// a flipped copy of the claw for the lower arm
let CLAWF=null;function clawF(){if(CLAWF||!A.claw.complete||!A.claw.width)return CLAWF;CLAWF=document.createElement('canvas');CLAWF.width=A.claw.width;CLAWF.height=A.claw.height;
  const q=CLAWF.getContext('2d');q.translate(0,A.claw.height);q.scale(1,-1);q.drawImage(A.claw,0,0);return CLAWF;}
// twinkle stars: dim blue-white pixels, only where the painted sky is dark
let SKYM=null;const TW=[];let GLINT={t:9,i:-1};
function skyMask(){if(SKYM||!A.sky.complete||!A.sky.width)return SKYM;const c=document.createElement('canvas');c.width=A.sky.width;c.height=A.sky.height;const q=c.getContext('2d');q.drawImage(A.sky,0,0);
  let d;try{d=q.getImageData(0,0,c.width,c.height).data;}catch(e){SKYM=new Uint8Array(c.width*c.height).fill(1);}
  if(d){SKYM=new Uint8Array(c.width*c.height);for(let y=1;y<c.height-1;y++)for(let x=1;x<c.width-1;x++){let mx=0;
    for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){const o=((y+dy)*c.width+x+dx)*4;mx=Math.max(mx,d[o]*0.3+d[o+1]*0.5+d[o+2]*0.2);}SKYM[y*c.width+x]=mx<34?1:0;}}
  for(let i=0;i<54;i++)TW.push({x:Math.random()*480,y:6+Math.random()*190,p:Math.random()*6.28,f:0.35+Math.random()*0.8,pk:i<5?0.6:0.22+Math.random()*0.16,a:0});
  return SKYM;}
function drawStars(cam){const m=skyMask();if(!m)return;const W0=A.sky.width,oy=cam*0.04;GLINT.t-=DT;
  if(GLINT.t<=0){GLINT={t:5+Math.random()*3,i:(Math.random()*5)|0,g:0.7};}if(GLINT.g>0)GLINT.g-=1/60;
  for(let i=0;i<TW.length;i++){const s=TW[i],x=((s.x-BGX*0.025)%480+480)%480,y=s.y-oy,xi=x|0,yi=y|0;
    const ok=xi>0&&yi>0&&xi<W0&&yi<A.sky.height&&m[yi*W0+xi];s.a+=((ok?1:0)-s.a)*0.08;if(s.a<0.02)continue;
    const w=0.5+0.5*Math.sin(M.t*s.f*2.1+s.p),b=s.pk*w*w*w*s.a;if(b<0.03)continue;
    g.globalAlpha=b;g.fillStyle='#b8c8ff';g.fillRect(xi,yi,1,1);
    if(i===GLINT.i&&GLINT.g>0){const k=GLINT.g/0.7;g.globalAlpha=0.55*Math.sin(k*Math.PI)*s.a;g.fillRect(xi-2,yi,2,1);g.fillRect(xi+1,yi,2,1);g.fillRect(xi,yi-2,1,2);g.fillRect(xi,yi+1,1,2);}}
  g.globalAlpha=1;}
// props scattered along the road after the home base (each stands on ground row 10)
const GSPD=1.0;const ROAD=[];{let d=760;while(d<26000){ROAD.push({d,k:['dome','mast','tower','dome','mast'][(Math.random()*5)|0]});d+=rnd(260,620);}}

// ================= background: the home moon (drawn once, scrolled) =================""")

# ---------- background ----------
a=between("function drawBG(){","  // explosion light on the land")
rep(a,"""function drawBG(){
  const cam=S?S.cam:0,sc=S?S.scroll:1;
  g.fillStyle='#0b0d22';g.fillRect(0,0,W,H);
  if(A.sky.width)g.drawImage(A.sky,0,(2-cam*0.03)|0);
  drawStars(cam);
  // mountains: one tiling layer between sky and ground
  if(A.mtn.width){const mw=A.mtn.width,mx=-(BGX*0.16)%mw,my=(GY-72-cam*0.10)|0;for(let k=0;k<3;k++)g.drawImage(A.mtn,(mx+k*mw)|0,my);}
  { const myb=((GY-72-cam*0.10)|0)+86,gyb=((GY-cam*0.22)|0)+40;g.fillStyle='#546279';if(gyb>myb)g.fillRect(0,myb,W,gyb-myb);}
  // line-scrolled ground: lower rows move faster (perspective floor)
  // the painted strip already has its perspective, so it scrolls as one piece (line-scrolling tore the craters apart)
  const gh=H-GY,gy0=(GY-cam*0.22)|0;g.fillStyle='#4a5068';g.fillRect(0,gy0+34,W,H-gy0);
  if(A.ground.width){const gw=A.ground.width,xx=-(BGX*GSPD)%gw;for(let k=0;k<2;k++)g.drawImage(A.ground,(xx+k*gw)|0,gy0);}
  // home base + road props, standing on row 10 of the ground, scrolling with that row (so they stay upright)
  const bspd=GSPD,bx=200-BGX*bspd,by=gy0+21;
  const foot=(im,x)=>{if(im.width)g.drawImage(im,(x-im.width/2)|0,(by-im.height)|0);};
  if(bx>-200){foot(A.tower,bx-120);foot(A.dome,bx-40);foot(A.dome,bx+40);foot(A.mast,bx+80);
    if(((M.t*2)|0)%2){g.fillStyle='#ff3a3a';g.fillRect((bx+80)|0,(by-A.mast.height-1)|0,2,2);}
    if(S&&S.base.fire>0)for(const x0 of[bx-40,bx+40])for(let i=0;i<4;i++){g.fillStyle=['#ffb648','#ff6a2a','#ffe27a'][i%3];g.globalAlpha=0.8*S.base.fire;
      g.fillRect((x0-6+Math.sin(M.t*13+i*2)*5)|0,(by-18-((M.t*30+i*7)%14))|0,2,3);g.globalAlpha=1;}}
  for(const p of ROAD){const x=p.d-BGX*bspd;if(x<-40)continue;if(x>W+40)break;foot(A[p.k],x);}
""")
rep("g.drawImage(BG.sky,0,-20);drawScores();","if(A.sky.width)g.drawImage(A.sky,0,1);drawStars(0);drawScores();")
rep("function bgStep(){if(S)BGX+=60*(S.scroll===undefined?1:S.scroll)*DT;}","function bgStep(){if(S)BGX+=60*(S.scroll===undefined?1:S.scroll)*DT;}\n// sky slowly drifts on the scores screen too")

# ---------- ship & ATRA ----------
rep("function shoot(){const sh=S.ship,L=S.lvl,x=sh.x+14,","function shoot(){const sh=S.ship,L=S.lvl,x=sh.x+34,")
rep("if(d.st==='att'){d.x=sh.x+17;d.y=sh.y-0.5;}","if(d.st==='att'){d.x=sh.x+27;d.y=sh.y+1;}")
rep("const dx=sh.x+17-d.x,","const dx=sh.x+27-d.x,")
rep("x0=(sh.x+14)|0,len=","x0=(sh.x+34)|0,len=")
rep("if(S.beamOn)for(let x=S.ship.x+14;","if(S.beamOn)for(let x=S.ship.x+34;")
a=between("    const f=((M.t*30)|0)%2;g.fillStyle='#ffd25a';","  // droid")
rep(a,"""    const f=((M.t*30)|0)%2,b=Math.round(sh.bank*1.6),ex=sh.x-27;g.fillStyle='#ffd25a';g.fillRect((ex-3-f*2)|0,(sh.y+1+b)|0,4+f*2,3);g.fillStyle='#ff8a2a';g.fillRect((ex-6-f*3)|0,(sh.y+2+b)|0,3,1);
    // banking done in code: nudge the sprite and shear 1 px so it tilts into the move
    if(A.ship.width){const w=A.ship.width,h=A.ship.height,x0=(sh.x-w/2)|0,y0=(sh.y-h/2+b)|0;
      if(Math.abs(sh.bank)<0.3)g.drawImage(A.ship,x0,y0);else{const sgn=sh.bank>0?1:-1;g.drawImage(A.ship,0,0,w/2|0,h,x0,y0+sgn,w/2|0,h);g.drawImage(A.ship,w/2|0,0,w-(w/2|0),h,x0+(w/2|0),y0,w-(w/2|0),h);}}}
""")
a=between("  spr(SPR.atra,d.x,d.y);","  if(d.st!=='att'){g.fillStyle='rgba(143,243,255,0.4)';")
rep(a,"""  spr(A.atra[((M.t*4)|0)%4],d.x,d.y);const ch=S.fire.charge>=1;
  if(ch&&((M.t*10)|0)%2){g.fillStyle='rgba(143,243,255,0.7)';g.fillRect((d.x-10)|0,(d.y-7)|0,1,14);g.fillRect((d.x+10)|0,(d.y-7)|0,1,14);}
""")
rep("g.fillRect((d.x-18)|0,(d.y-1)|0,12,3);","g.fillRect((d.x-22)|0,(d.y-1)|0,12,3);")
rep("add(S.ship.x-14,S.ship.y,2,","add(S.ship.x-29,S.ship.y,2,")
rep("for(let i=0;i<Math.max(0,S.lives-1);i++)g.drawImage(SPR.ship,206+i*16,4,12,6);",
    "for(let i=0;i<Math.max(0,S.lives-1);i++)if(A.ship.width&&i<4)g.drawImage(A.ship,190+i*12,4,11,6);")
# hit boxes for droid vs enemies grow a little with the sprite
rep("hit({x:d.x,y:d.y,w:12,h:12},e)","hit({x:d.x,y:d.y,w:16,h:13},e)")

# ---------- enemies: bigger, tougher, fewer ----------
rep("""const TY={mite:{hp:1,w:12,h:8,pts:100,v:125},drifter:{hp:2,w:12,h:10,pts:150,v:85},spitter:{hp:4,w:18,h:12,pts:400,v:80},
  grub:{hp:14,w:28,h:18,pts:1200,v:34},egg:{hp:3,w:13,h:13,pts:300,v:55}};""",
"""const TY={mite:{hp:2,w:30,h:16,pts:150,v:110},drifter:{hp:3,w:30,h:20,pts:250,v:78},spitter:{hp:6,w:32,h:22,pts:600,v:74},
  grub:{hp:22,w:70,h:32,pts:2000,v:30},egg:{hp:4,w:24,h:20,pts:400,v:50}};""")
rep("function spawn(type,y,o){const T=TY[type];S.en.push(Object.assign({type,x:W+20,","function spawn(type,y,o){const T=TY[type];S.en.push(Object.assign({type,x:W+48,")
rep("function line(type,y,n,gap){for(let i=0;i<n;i++)","function line(type,y,n,gap){n=Math.max(2,Math.round(n*0.7));gap*=1.3;for(let i=0;i<n;i++)")
rep("function vee(type,y,n){for(let i=0;i<n;i++){const k=i-(n-1)/2;at(Math.abs(k)*0.18,()=>spawn(type,y+k*14));}}",
    "function vee(type,y,n){n=Math.max(3,(Math.round(n*0.7)|1));for(let i=0;i<n;i++){const k=i-(n-1)/2;at(Math.abs(k)*0.22,()=>spawn(type,y+k*24));}}")
rep("for(let i=0;i<6;i++)at(i*0.3,()=>spawn('drifter',HOME,{amp:70,ph:0}));","for(let i=0;i<4;i++)at(i*0.42,()=>spawn('drifter',HOME,{amp:70,ph:0}));")
rep("for(let i=0;i<8;i++)at(i*0.22,()=>spawn('drifter',HOME+(i%2?1:-1)*30,{amp:45,ph:i}));","for(let i=0;i<5;i++)at(i*0.36,()=>spawn('drifter',HOME+(i%2?1:-1)*34,{amp:45,ph:i}));")
rep("for(let i=0;i<6;i++)at(i*0.3,()=>spawn('drifter',HOME,{amp:90,ph:i*0.5}));","for(let i=0;i<4;i++)at(i*0.42,()=>spawn('drifter',HOME,{amp:80,ph:i*0.5}));")
rep("S.en=S.en.filter(e=>!e.dead&&e.x>-50);","S.en=S.en.filter(e=>!e.dead&&e.x>-80);")
rep("S.eb.push({x:e.x-10,y:e.y,vx:Math.cos(a)*92","S.eb.push({x:e.x-20,y:e.y,vx:Math.cos(a)*92")
rep("S.eb.push({x:e.x-14,y:e.y,vx:-84*Math.cos(a)","S.eb.push({x:e.x-36,y:e.y,vx:-84*Math.cos(a)")
rep("if(!e.stop&&e.x<W-70){e.stop=true;","if(!e.stop&&e.x<W-80){e.stop=true;")
rep("else if(e.type==='grub'){e.fire-=DT;","else if(e.type==='grub'){e.fire-=DT;",0) if False else None
a=between("    if(e.type==='mite')spr(SPR.mite","    if(e.fl>0){")
rep(a,"""    const k=e.type==='mite'?10:e.type==='grub'?5:e.type==='egg'?3:6,fa=A[e.type],im=fa[((M.t*k+(e.x*0.01|0))|0)%fa.length];
    spr(im,e.x,e.y);
    if(e.type==='spitter'&&e.open>0){g.fillStyle=LIME;g.fillRect((e.x-21)|0,(e.y-2)|0,5,5);g.fillStyle='#fff';g.fillRect((e.x-20)|0,(e.y-1)|0,2,2);}
""")
rep("if(e.type==='mite')add(e.x+4,e.y,2,'rgba(184,255,58,0.7)');","if(e.type==='mite')add(e.x+10,e.y+2,2,'rgba(184,255,58,0.6)');")
# hit flash: tint the sprite's own pixels instead of a box
rep("if(e.fl>0){g.globalCompositeOperation='lighter';g.fillStyle='rgba(255,255,255,0.7)';g.fillRect((e.x-e.w/2)|0,(e.y-e.h/2)|0,e.w,e.h);g.globalCompositeOperation='source-over';}}",
    "if(e.fl>0)flashSpr(im,e.x,e.y);}")
rep("const pad=n=>String(n).padStart(7,'0');","""const pad=n=>String(n).padStart(7,'0');
// white hit-flash in the sprite's own shape
const FL=document.createElement('canvas'),flq=FL.getContext('2d');
function flashSpr(im,x,y,dx,dy){if(!im||!im.width)return;FL.width=im.width;FL.height=im.height;flq.drawImage(im,0,0);flq.globalCompositeOperation='source-atop';flq.fillStyle='rgba(255,255,255,0.75)';flq.fillRect(0,0,FL.width,FL.height);flq.globalCompositeOperation='source-over';
  g.drawImage(FL,(x-im.width/2+(dx||0))|0,(y-im.height/2+(dy||0))|0);}""")

# ---------- the Husk, assembled from body, teal claws and the socket core ----------
# geometry: core centre = (B.x-34, B.y); body top-left = (B.x-56, B.y-65); socket at body (22,65)
rep("S.boss={x:W+70,y:HOME,t:0,ph:0,hp:34,arms:[{dy:-34,hp:22,fire:1.2,fl:0},{dy:34,hp:22,fire:2.0,fl:0}]",
    "S.boss={x:W+70,y:HOME,t:0,ph:0,hp:62,arms:[{dy:-32,hp:30,fire:1.2,fl:0},{dy:22,hp:30,fire:2.0,fl:0}]")
rep("""function bossParts(B){const out=[];B.arms.forEach((a,i)=>{if(a.hp>0)out.push({kind:'arm',i,x:B.x-30,y:B.y+a.dy,w:36,h:13,ref:a});});
  out.push({kind:'core',x:B.x-34,y:B.y,w:18,h:18});out.push({kind:'shell',x:B.x+6,y:B.y,w:66,h:60});return out;}""",
"""function bossParts(B){const out=[];B.arms.forEach((a,i)=>{if(a.hp>0)out.push({kind:'arm',i,x:B.x-72,y:B.y+a.dy,w:92,h:18,ref:a});});
  out.push({kind:'core',x:B.x-34,y:B.y,w:28,h:34});out.push({kind:'shell',x:B.x+40,y:B.y-6,w:156,h:104});return out;}""")
rep("if(B.x>W-62)B.x-=40*DT;","if(B.x>W-150)B.x-=48*DT;")
rep("B.y=HOME+Math.sin(B.t*(B.ph?0.9:0.6))*(B.ph?60:42);","B.y=HOME-4+Math.sin(B.t*(B.ph?0.9:0.6))*(B.ph?46:36);")
rep("S.eb.push({x:B.x-40,y:B.y,vx:Math.cos(a)*96","S.eb.push({x:B.x-48,y:B.y,vx:Math.cos(a)*96")
rep("S.eb.push({x:B.x-48,y:B.y+a.dy,vx:-90*Math.cos(v)","S.eb.push({x:B.x-120,y:B.y+a.dy,vx:-90*Math.cos(v)")
rep("B.open&&cp<DT*1.5&&B.x<W-40","B.open&&cp<DT*1.5&&B.x<W-130")
rep("if(a.fire<=0&&B.x<W-40){","if(a.fire<=0&&B.x<W-130){")
rep("burst(B.x+rnd(-40,40),B.y+rnd(-30,30),","burst(B.x+rnd(-40,110),B.y+rnd(-50,40),")
rep("burst(B.x,B.y,[TEAL,VIOL,LIME,GOLD,'#fff'],90,2.2);debris(B.x,B.y,TEAL,16);","burst(B.x+30,B.y,[TEAL,VIOL,LIME,GOLD,'#fff'],110,2.6);debris(B.x+30,B.y,TEAL,20);")
rep("burst(p.x,p.y,[ORG,'#fff',GOLD],40,1.6);debris(p.x,p.y,ORG,8);","burst(p.x,p.y,[TEAL,'#fff',VIOL],40,1.6);debris(p.x,p.y,TEAL,8);")
a=between("function drawBoss(B){","  // boss bar")
rep(a,"""function drawBoss(B){
  const x=B.x,y=B.y,bx=(x-56)|0,by=(y-65)|0,cf=clawF();
  // claws sit behind the shell; a broken claw leaves a dark stump
  B.arms.forEach((a,i)=>{const im=i?cf:A.claw;if(!im||!im.width)return;const wob=Math.round(Math.sin(B.t*3+a.dy)*2),cx=bx+40-im.width,cy=i?by+A.husk.height-46+wob:by+20+wob;
    if(a.hp<=0){g.fillStyle='#14202a';g.fillRect(bx+28,cy+(i?2:12),12,8);return;}
    g.drawImage(im,cx,cy);if(a.fl>0)flashSpr(im,cx+im.width/2,cy+im.height/2);});
  if(A.husk.width)g.drawImage(A.husk,bx,by);if(B.fl>0&&!B.open)flashSpr(A.husk,bx+A.husk.width/2,by+A.husk.height/2);
  const core=A.core[B.open?(B.ph?2:1):0];if(core.width){g.drawImage(core,(x-34-core.width/2)|0,(y-core.height/2)|0);if(B.fl>0&&B.open)flashSpr(core,x-34,y);}
""")
rep("const tot=B.hp+B.arms.reduce((s,a)=>s+Math.max(0,a.hp),0),mx=34+44;","const tot=B.hp+B.arms.reduce((s,a)=>s+Math.max(0,a.hp),0),mx=62+60;")
rep("if(S.boss&&S.boss.open)add(S.boss.x-34,S.boss.y,7,","if(S.boss&&S.boss.open)add(S.boss.x-34,S.boss.y,9,")

# ---------- ATRA portrait in the big box (sector clear) ----------
a=between("  g.globalAlpha=0.82*a;g.fillStyle='#0d0b1e';g.fillRect(96,22,288,34);","  // wrap")
rep(a,"""  g.globalAlpha=0.82*a;g.fillStyle='#0d0b1e';g.fillRect(90,20,300,46);g.globalAlpha=a;g.strokeStyle='#2ad4c8';g.lineWidth=1;g.strokeRect(90.5,20.5,299,45);
  const talk=VPLAY&&s.t<(VOD[s.id]||2),pf=A.por[talk&&((M.t*7)|0)%2?1:0];if(pf&&pf.width)g.drawImage(pf,94,24+(46-4-pf.height)/2|0);
""")
rep("lines.slice(0,3).forEach((l,i)=>T(l,132,33+i*10,'#ecebff',8));T('ATRA',101,62,'#2ad4c8',8);",
    "lines.slice(0,3).forEach((l,i)=>T(l,146,32+i*10,'#ecebff',8));T('ATRA',146,62,'#2ad4c8',8);")
rep("if(g.measureText(tl).width>244)lines.push(w);","if(g.measureText(tl).width>236)lines.push(w);")
# clear-screen rows move down a little so the box never covers them
rep("if(t>0.3)neon('SECTOR CLEAR',W/2,74,24,'#2ad4c8');","if(t>0.3)neon('SECTOR CLEAR',W/2,(S.say?100:74),24,'#2ad4c8');")
rep("T(r[0],140,112+i*20,'#9a96c8',8);T(r[1],340,112+i*20,'#ecebff',10,'right');","T(r[0],140,(S.say?126:112)+i*18,'#9a96c8',8);T(r[1],340,(S.say?126:112)+i*18,'#ecebff',10,'right');")

rep("const sw=(22*(1-alt*0.6))|0;","const sw=(42*(1-alt*0.6))|0;")
rep("(gy0+18)|0,sw,2);g.fillRect((sh.x-sw/2+2+alt*10)|0,(gy0+17)|0,sw-4,1)","(gy0+32)|0,sw,2);g.fillRect((sh.x-sw/2+2+alt*10)|0,(gy0+31)|0,sw-4,1)")
rep("g.fillStyle=`rgba(255,140,60,${0.22*S.light})`;g.fillRect(0,GY-70-cam*0.1,W,H);","g.fillStyle=`rgba(255,140,60,${0.10*S.light})`;g.fillRect(0,0,W,H);")
rep("if(M.mode==='clear')drawClear();","if(M.mode==='clear'){drawClear();drawSay();}")
open(dst,'w').write(s)
# ---------- build ----------
art={'ship':'halcyon_ship','husk':'husk_body','claw':'husk_claw_teal','core0':'husk_core_fit_0','core1':'husk_core_fit_1','core2':'husk_core_fit_2',
 'sky':'moon_sky_dim','mtn':'moon_mountains_480','ground':'moon_ground_tile','dome':'prop_dome','mast':'prop_mast','tower':'prop_tower',
 'egg1':'eggpod_f1','egg2':'eggpod_f2','por1':'atra_portrait_f1','por2':'atra_portrait_f2'}
for i in range(1,5):
    art[f'atra{i}']=f'atra_hand_f{i}';art[f'mite{i}']=f'mite_f{i}';art[f'drifter{i}']=f'drifter_full_f{i}';art[f'spitter{i}']=f'spitter_f{i}';art[f'grub{i}']=f'grub_f{i}'
D={k:'data:image/png;base64,'+base64.b64encode(open(f'/home/claude/art/{v}.png','rb').read()).decode() for k,v in art.items()}
v=json.load(open('/home/claude/voicegen/voice_b64.json'))
b=s.replace('__ART__',json.dumps(D)).replace('const VO={};','const VO='+json.dumps(v)+';',1)
b=b.replace("__ZORYA__",open('/home/claude/zorya/logo_z.txt').read()).replace("__GUARD__",open('/home/claude/zorya/logo_g.txt').read())
assert 'const VO={"' in b
open('/home/claude/zorya/zorya_v007.html','w').write(b);print('ok',len(b))
