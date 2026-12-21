import re,json,base64
src='/home/claude/zorya/src_v010.html';dst='/home/claude/zorya/src_v011.html'
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:90],s.count(a));s=s.replace(a,b)
def between(a,b):
    i=s.index(a);j=s.index(b,i);return s[i:j]
rep("const GAME_VERSION='v010';","const GAME_VERSION='v011';")
rep("' · art round 2 · 640×360'","' · sector 1: the Sunset Sea'")

WORLD=r"""
// ================= Sector 1: the Sunset Sea, built from parts at sprite pixel size =================
const HZ=286;const hsh=n=>{const v=Math.sin(n*127.1+311.7)*43758.5453;return v-Math.floor(v);};
const BAY=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5];
// sky: dithered sunset bands and a sun halo, built once
const SKYC=(()=>{const c=document.createElement('canvas');c.width=W;c.height=H;const q=c.getContext('2d'),im=q.createImageData(W,H),d=im.data;
  const st=[[0,[10,8,32]],[0.32,[34,16,70]],[0.52,[86,28,108]],[0.64,[160,42,118]],[0.72,[226,84,92]],[0.77,[255,150,78]],[0.795,[255,206,118]],[1,[255,206,118]]];
  for(let y=0;y<H;y++){const t=y/H;let i=0;while(i<st.length-2&&t>st[i+1][0])i++;const f=(t-st[i][0])/(st[i+1][0]-st[i][0]),c0=st[i][1],c1=st[i+1][1];
    for(let x=0;x<W;x++){let ff=f+(BAY[(y%4)*4+x%4]/16-0.5)*0.35;ff=Math.round(Math.min(1,Math.max(0,ff))*3)/3;
      // sun halo: warmer and brighter close to the sun
      const dx=(x-320)/150,dy=(y-HZ)/70,hl=Math.max(0,1-Math.hypot(dx,dy));const hq=Math.round(Math.min(1,hl*hl+(BAY[(y%4)*4+x%4]/16-0.5)*0.25)*3)/3;
      const o=(y*W+x)*4;for(let k=0;k<3;k++)d[o+k]=Math.min(255,c0[k]*(1-ff)+c1[k]*ff+[60,40,10][k]*hq);d[o+3]=255;}}
  q.putImageData(im,0,0);return c;})();
// the giant ringed planet: drawn in code at full resolution, slowly turning
const SATR=150,SATA=1.9,SATB=0.36,SATT=-0.2,SATC=document.createElement('canvas');SATC.width=Math.ceil(SATR*2*SATA)+6;SATC.height=Math.ceil(SATR*2)+6;let satT=99,satRot=0;
function satRender(rot){const q=SATC.getContext('2d'),w=SATC.width,h=SATC.height,im=q.createImageData(w,h),d=im.data,cx=w/2,cy=h/2,ct=Math.cos(SATT),sn=Math.sin(SATT);
  const pal=[[246,228,180],[234,192,124],[216,150,98],[196,112,104],[156,84,122]],L=[-0.42,0.52,0.74];
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){const dx=(x-cx)/SATR,dy=(y-cy)/SATR,rx=dx*ct+dy*sn,ry=-dx*sn+dy*ct,rn=Math.hypot(rx,ry/SATB),d2=dx*dx+dy*dy,b=BAY[(y%4)*4+x%4]/16-0.5;
    const ring=rn>1.22&&rn<1.86&&!(rn>1.55&&rn<1.6),front=ry>0;let r=0,g2=0,bl=0,a=0;
    if(ring&&(front||d2>=1)){const band=Math.sin(rn*46)*0.5+0.5,k=Math.round(Math.min(1,Math.max(0,band+b*0.4))*2)/2,c0=[204,150,104],c1=[246,222,170];
      r=c0[0]+(c1[0]-c0[0])*k;g2=c0[1]+(c1[1]-c0[1])*k;bl=c0[2]+(c1[2]-c0[2])*k;a=rn>1.8||rn<1.27?150:225;
      if(!front&&dx*L[0]+dy*L[1]<-0.2){r*=0.6;g2*=0.55;bl*=0.7;}}
    else if(d2<1){const z=Math.sqrt(1-d2),lon=Math.atan2(dx,z)+rot,t=dy*7.5+0.35*Math.sin(lon*3+dy*9)+0.18*Math.sin(lon*7-dy*15)+0.1*Math.sin(lon*13+dy*3);
      const pi=Math.min(4,Math.floor((Math.sin(t)*0.5+0.5)*5)),c=pal[pi],lam=dx*L[0]+dy*L[1]+z*L[2];let sh=Math.min(1,Math.max(0,lam*1.25+0.2+b*0.3));sh=Math.round(sh*3)/3;
      r=46+(c[0]-46)*sh;g2=22+(c[1]-22)*sh;bl=72+(c[2]-72)*sh;if(d2>0.93&&lam>0.25){r=Math.min(255,r+50);g2=Math.min(255,g2+35);}a=255;
      // planet shadow falls on the ring behind it
    }
    if(a){const hz=0.18+0.32*Math.max(0,Math.min(1,(y-cy*0.9)/(h*0.6)));const o=(y*w+x)*4;d[o]=r*(1-hz)+190*hz;d[o+1]=g2*(1-hz)+70*hz;d[o+2]=bl*(1-hz)+120*hz;d[o+3]=a;}}
  q.putImageData(im,0,0);}
// clouds drift in three layers with their own opacity, overlapping each other
const CLD=[];[[0.32,0.05,40,140,4],[0.55,0.11,120,215,4],[0.42,0.24,215,268,3]].forEach(([al,sp,y0,y1,n],L)=>{for(let i=0;i<n;i++)CLD.push({L,al,sp,y0,y1,k:1+((Math.random()*6)|0),x:Math.random()*(W+200),y:y0+Math.random()*(y1-y0),dr:3+Math.random()*6});});
const SKST=[];for(let i=0;i<110;i++)SKST.push({x:Math.random()*W,y:Math.random()*210,p:Math.random()*6.28,f:0.3+Math.random()*0.9,pk:0.25+Math.random()*0.5});
const MOONS=[{k:'pl1',x:120,y:70,sp:0.018},{k:'pl3',x:300,y:150,sp:0.03},{k:'pl5',x:560,y:190,sp:0.045},{k:'pl2',x:40,y:175,sp:0.026},{k:'pl4',x:720,y:120,sp:0.036}];
const CLIFFS=[];{let d=40;while(d<40000){CLIFFS.push({d,k:'cf'+(1+((Math.random()*5)|0))});d+=rnd(110,420);}}
const FGS=[];{let d=1400;while(d<90000){FGS.push({d,k:'fg'+[1,2,4][(Math.random()*3)|0]});d+=rnd(1300,2600);}}
const SPIRES=[];{let d=700;while(d<40000){SPIRES.push({d,k:'sr'+(1+((Math.random()*5)|0))});d+=rnd(260,640);}}
function wrapX(v,w){return((v%w)+w)%w;}
function drawWorld1(cam){
  g.drawImage(SKYC,0,(-cam*0.02)|0);
  for(const st of SKST){const w=0.5+0.5*Math.sin(M.t*st.f*2+st.p);g.globalAlpha=st.pk*(0.35+0.65*w*w)*(1-st.y/260);g.fillStyle='#e8e4ff';g.fillRect(st.x|0,(st.y-cam*0.02)|0,1,1);}g.globalAlpha=1;
  satT+=DT;if(satT>2){satT=0;satRot+=0.012;satRender(satRot);}
  g.drawImage(SATC,(470-SATC.width/2-BGX*0.006)|0,(118-SATC.height/2-cam*0.03)|0);
  for(const m of MOONS){const im=A[m.k];if(!im||!im.width)continue;const x=wrapX(m.x-BGX*m.sp,W+160)-80;g.drawImage(im,x|0,(m.y-cam*0.04)|0);}
  drawFleet(cam);drawMeteors(cam);
  const clouds=L=>{for(const c of CLD){if(c.L!==L)continue;const im=A['cl'+c.k];if(!im||!im.width)continue;const x=wrapX(c.x-BGX*c.sp-M.t*c.dr,W+im.width+60)-im.width-30;
    g.globalAlpha=c.al;g.drawImage(im,x|0,(c.y-cam*(0.05+c.L*0.04))|0);}g.globalAlpha=1;};
  clouds(0);clouds(1);
  // the sun sits on the horizon
  const hz=(HZ-cam*0.12)|0;g.fillStyle='#ffe49a';g.beginPath();g.arc(320,hz+3,24,0,6.2832);g.fill();g.fillStyle='#fff4c8';g.beginPath();g.arc(320,hz+3,17,0,6.2832);g.fill();
  // far ranges: one seamless strip
  if(A.rng.width){const rw=A.rng.width,x=-wrapX(BGX*0.09,rw);for(let k=0;k<3;k++)g.drawImage(A.rng,(x+k*rw)|0,hz-A.rng.height+2);}
  // cliffs stand in the far shallows
  for(const c of CLIFFS){const x=c.d-BGX*0.3;if(x<-60)continue;if(x>W+60)break;const im=A[c.k];if(im&&im.width)g.drawImage(im,(x-im.width/2)|0,hz+6-im.height);}
  // the sea: rows scroll faster toward the viewer; glints and a broken sun path shimmer
  const tq=(M.t*7)|0;
  for(let y=hz+1;y<H;y++){const k=(y-hz)/(H-hz),r=Math.round(118-90*k),gg=Math.round(64+12*k),b=Math.round(118-20*k);g.fillStyle=`rgb(${r},${gg},${b})`;g.fillRect(0,y,W,1);
    const sp=0.25+k*k*1.4,n=2+((k*7)|0);g.fillStyle=k<0.3?'#e08aa0':'#4fb0c0';
    for(let i=0;i<n;i++){const x=wrapX(hsh(y*13+i*7.1)*W*1.7-BGX*sp,W+20)-10;g.globalAlpha=0.5+0.5*hsh(y+i+tq*0.37);g.fillRect(x|0,y,2+((hsh(i*3+y)*5)|0),1);}
    const w=4+k*70,m=1+((k*5)|0);for(let i=0;i<m;i++){const hv=hsh(y*7.3+i*11+tq);if(hv<0.35)continue;const x=320+(hsh(y*3.1+i+tq*1.7)*2-1)*w;g.globalAlpha=0.55+0.45*hv;
      g.fillStyle=hv>0.8?'#fff0b8':'#ffb070';g.fillRect(x|0,y,2+((hv*6)|0),1);}g.globalAlpha=1;}
  clouds(2);
  // the shore
  const sy=(H-A.shore.height+6-cam*0.22)|0;if(A.shore.width){const sw=A.shore.width,x=-wrapX(BGX*GSPD,sw);for(let k=0;k<4;k++)g.drawImage(A.shore,(x+k*sw)|0,sy);}
  return sy;}
function drawFG(cam){for(const f of FGS){const x=f.d-BGX*1.7;if(x<-80)continue;if(x>W+80)break;const im=A[f.k];if(im&&im.width){g.globalAlpha=0.92;g.drawImage(im,(x-im.width/2)|0,(H-im.height*0.62-cam*0.3)|0);g.globalAlpha=1;}}}
"""
rep("// props scattered along the road after the home base",WORLD+"\n// props scattered along the road after the home base")

# background: replace the old moon/ground layers with the new world
a=between("function drawBG(){","  // home base + road props")
rep(a,"""function drawBG(){
  const cam=S?S.cam:0,sc=S?S.scroll:1;
  const sy=drawWorld1(cam),gy0=sy+12;
""")
rep("const bspd=GSPD,bx=200-BGX*bspd,by=gy0+18;","const bspd=GSPD,bx=200-BGX*bspd,by=sy+20;")
rep("if(bx>-200){foot(A.tower,bx-120);foot(A.dome,bx-40);foot(A.dome,bx+40);foot(A.mast,bx+80);","if(bx>-200){foot(A.tower,bx-120);foot(A.sr4,bx-40);foot(A.sr4,bx+40);foot(A.mast,bx+80);")
old=between("  for(const p of ROAD){const x=p.d-BGX*bspd;","  // explosion light on the land")
rep(old,"""  for(const p of SPIRES){const x=p.d-BGX*bspd;if(x<-40)continue;if(x>W+40)break;foot(A[p.k],x);}
  // lime stains where the brood's blood landed; they ride away with the shore
  if(S)for(const st of S.stains){const x=st.d-BGX*GSPD;if(x<-4||x>W+4)continue;g.globalAlpha=Math.min(1,st.l/2)*0.9;g.fillStyle=st.c;g.fillRect(x|0,(st.y-cam*0.22)|0,st.w,1);}g.globalAlpha=1;
""")
rep("if(A.sky.width)g.drawImage(A.sky,0,1);drawLiveSky(0);UI(drawScores);","drawWorld1(0);UI(drawScores);")
# foreground silhouettes pass in front of the play layer, low on the screen
rep("  for(const b of S.bx){if(b.t<0)continue;","  drawFG(S.cam);\n  for(const b of S.bx){if(b.t<0)continue;")

# ---------- the new brood ----------
rep("cry1:IM.cry1,cry2:IM.cry2,cry3:IM.cry3,cry4:IM.cry4,cry5:IM.cry5,","cry1:IM.cry1,cry2:IM.cry2,cry3:IM.cry3,cry4:IM.cry4,cry5:IM.cry5,\n  rng:IM.rng,shore:IM.shore,pl1:IM.pl1,pl2:IM.pl2,pl3:IM.pl3,pl4:IM.pl4,pl5:IM.pl5,cl1:IM.cl1,cl2:IM.cl2,cl3:IM.cl3,cl4:IM.cl4,cl5:IM.cl5,cl6:IM.cl6,\n  cf1:IM.cf1,cf2:IM.cf2,cf3:IM.cf3,cf4:IM.cf4,cf5:IM.cf5,sr1:IM.sr1,sr2:IM.sr2,sr3:IM.sr3,sr4:IM.sr4,sr5:IM.sr5,fg1:IM.fg1,fg2:IM.fg2,fg4:IM.fg4,\n  maw:[IM.mw1,IM.mw2,IM.mw3,IM.mw2],mawOpen:IM.mw3,")
rep("const A={ship:IM.ship,atra:fr('atra',4),por:fr('por',2),mite:fr('mite',4),drifter:fr('drifter',4),spitter:fr('spitter',4),grub:fr('grub',4),",
    "const A={ship:IM.ship,atra:fr('atra',4),por:fr('por',2),mite:fr('wr',4),drifter:fr('sh',4),spitter:[IM.mw1,IM.mw2,IM.mw1,IM.mw2],grub:fr('sac',4),")
rep("""const TY={mite:{hp:2,w:30,h:16,pts:150,v:138},drifter:{hp:3,w:30,h:20,pts:250,v:98},spitter:{hp:6,w:32,h:22,pts:600,v:92},
  grub:{hp:22,w:70,h:32,pts:2000,v:38},""","""const TY={mite:{hp:2,w:24,h:22,pts:150,v:138},drifter:{hp:3,w:28,h:46,pts:250,v:98},spitter:{hp:6,w:34,h:26,pts:600,v:92},
  grub:{hp:22,w:44,h:52,pts:2000,v:38},""")
rep("if(e.type==='spitter'&&e.open>0){g.fillStyle=LIME;g.fillRect((e.x-21)|0,(e.y-2)|0,5,5);g.fillStyle='#fff';g.fillRect((e.x-20)|0,(e.y-1)|0,2,2);}",
    "if(e.type==='spitter'&&e.open>0&&A.mawOpen.width)g.drawImage(A.mawOpen,(e.x-A.mawOpen.width/2)|0,(e.y-A.mawOpen.height/2)|0);")
rep("S.eb.push({x:e.x-20,y:e.y,vx:Math.cos(a)*112","S.eb.push({x:e.x-22,y:e.y+4,vx:Math.cos(a)*112")
# ---------- enemy bullets: acid lime, white core, dark edge ----------
rep("for(const b of S.eb){g.fillStyle='#ff4fa0';g.fillRect((b.x-3)|0,(b.y-3)|0,6,6);g.fillStyle='#fff';g.fillRect((b.x-1)|0,(b.y-1)|0,2,2);}",
    "for(const b of S.eb){g.fillStyle='#12200a';g.fillRect((b.x-4)|0,(b.y-4)|0,8,8);g.fillStyle='#b8ff3a';g.fillRect((b.x-3)|0,(b.y-3)|0,6,6);g.fillStyle='#fff';g.fillRect((b.x-1)|0,(b.y-1)|0,2,2);}\n  // lime splatter: falls in arcs, olive tones, no white core (so it never reads as a bullet)\n  for(const p of S.spl){g.fillStyle=p.c;g.fillRect(p.x|0,p.y|0,1,p.vy>40?2:1);}")
rep("for(const b of S.eb)add(b.x,b.y,2,'rgba(255,79,160,0.55)');","for(const b of S.eb)add(b.x,b.y,2,'rgba(184,255,58,0.5)');")
# splatter physics + stains
rep("ups:[],deb:[],bx:[],","ups:[],deb:[],bx:[],spl:[],stains:[],")
rep("function debris(x,y,col,n){","""const SPLC=['#b8ff3a','#7fbf2a','#5a8a22','#46701c','#7fbf2a'];
function splat(x,y,n){for(let i=0;i<n;i++){const a=-Math.PI*Math.random(),v=rnd(40,150);S.spl.push({x,y,vx:Math.cos(a)*v-30,vy:Math.sin(a)*v*0.8-20,c:SPLC[i%SPLC.length]});}}
function debris(x,y,col,n){""")
rep("burst(e.x,e.y,cols,e.type==='grub'?10:4);","burst(e.x,e.y,cols,e.type==='grub'?10:4);splat(e.x,e.y,e.type==='grub'?34:14);")
rep("for(const b of S.bx){b.t+=DT;","""{const gy=H-A.shore.height+12-S.cam*0.22;for(const p of S.spl){p.vy+=360*DT;p.x+=p.vx*DT;p.y+=p.vy*DT;
    if(p.y>=gy&&!p.done){p.done=1;if(S.stains.length<90)S.stains.push({d:p.x+BGX*GSPD,y:gy+S.cam*0.22+((Math.random()*6)|0),c:p.c,w:1+((Math.random()*3)|0),l:9});}}
  S.spl=S.spl.filter(p=>!p.done&&p.x>-10&&p.x<W+10);for(const st of S.stains)st.l-=DT;S.stains=S.stains.filter(st=>st.l>0);}
  for(const b of S.bx){b.t+=DT;""")
open(dst,'w').write(s)

# ---------- build ----------
v8=open('/home/claude/zorya/zorya_v008.html').read()
art=json.loads(re.search(r'const ART=(\{.*?\});',v8,re.S).group(1))
P='/home/claude/art/'
def b64(f):return 'data:image/png;base64,'+base64.b64encode(open(P+f,'rb').read()).decode()
new={'rng':'r3/ranges_strip.png','shore':'r3/shore_1.png','tower':'prop_tower.png','mast':'r3/spires_5.png'}
for i in range(1,6):new[f'pl{i}']=f'r3/planets_{i}.png';new[f'cf{i}']=f'r3/cliffs_{i}.png';new[f'sr{i}']=f'r3/spires_{i}.png'
for i in range(1,7):new[f'cl{i}']=f'r3/clouds_{i}.png'
for k in (1,2,4):new[f'fg{k}']=f'r3/fg_{k}.png'
for i in range(1,5):new[f'wr{i}']=f'r3/wretchSPF_{i}.png';new[f'sh{i}']=f'r3/shroudSPF_{i}.png';new[f'sac{i}']=f'r3/sacPF_{i}.png'
for i in range(1,4):new[f'mw{i}']=f'r3/mawSPF_{i}.png'
for k,f in new.items():art[k]=b64(f)
for k in [f'mite{i}' for i in range(1,5)]+[f'drifter{i}' for i in range(1,5)]+[f'spitter{i}' for i in range(1,5)]+[f'grub{i}' for i in range(1,5)]:art.pop(k,None)
b=s.replace('__ART__',json.dumps(art))
b=b.replace("__ZORYA__",open('/home/claude/zorya/logo_z.txt').read()).replace("__GUARD__",open('/home/claude/zorya/logo_g.txt').read())
open('/home/claude/zorya/zorya_v011.html','w').write(b);print('ok',len(b))
