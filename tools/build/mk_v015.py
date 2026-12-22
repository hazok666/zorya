# v015: shots, hits, pickups and halos redrawn as hi-res pixel sprites (no more square blocks); ground gap fixed
import re,pathlib
R=pathlib.Path(__file__).resolve().parents[2]
s=(R/'src/src_v014.html').read_text()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:90],s.count(a));s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,('MISSING',a)
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
rep("const GAME_VERSION='v014';","const GAME_VERSION='v015';")
rep("homing:{n:'HOMING',c:'#b8ff3a',k:'H'}","homing:{n:'HOMING',c:'#c98bff',k:'H'}")

# ---------- ground: a taller shore, so moving up never shows the sea underneath ----------
rep("function drawWorld1(cam){","""let SHOREX=null;function shoreTall(){const im=A.shore;if(SHOREX||!im.width)return SHOREX;const w=im.width,h=im.height,ext=Math.min(48,h),c=document.createElement('canvas');c.width=w;c.height=h+ext;const q=c.getContext('2d');
  q.translate(0,h*2);q.scale(1,-1);q.drawImage(im,0,0);q.setTransform(1,0,0,1,0,0);q.drawImage(im,0,0);q.fillStyle='rgba(8,6,26,0.35)';q.globalCompositeOperation='source-atop';q.fillRect(0,h,w,ext);return SHOREX=c;}
function drawWorld1(cam){""")
rep("g.drawImage(A.shore,(x+k*sw)|0,sy);","g.drawImage(shoreTall(),(x+k*sw)|0,sy);")

# ---------- effect sprites ----------
FX=r"""
// ================= effect sprites: drawn once at screen resolution, stepped colours, round shapes =================
function pix(w,h,fn){const c=document.createElement('canvas');c.width=w;c.height=h;const q=c.getContext('2d'),im=q.createImageData(w,h);
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){const v=fn(x+0.5-w/2,y+0.5-h/2,x,y);if(v){const o=(y*w+x)*4;im.data[o]=v[0];im.data[o+1]=v[1];im.data[o+2]=v[2];im.data[o+3]=v.length>3?v[3]:255;}}q.putImageData(im,0,0);return c;}
const dz=(x,y)=>([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]][y&3][x&3])/16;
// soft round halo in three steps, dithered between them
function halo(r,col,al){return pix(r*2,r*2,(x,y,i,j)=>{const t=1-Math.hypot(x,y)/r;if(t<=0)return 0;const k=Math.floor(t*t*4+dz(i,j)*0.9)/4;return k>0?[col[0],col[1],col[2],Math.round(255*al*Math.min(1,k))]:0;});}
const HALO={lime:halo(14,[150,255,60],0.55),cyan:halo(13,[70,190,255],0.6),gold:halo(14,[255,150,50],0.55),violet:halo(12,[200,90,255],0.55),amber:halo(30,[255,200,90],0.45),charge:halo(30,[130,235,255],0.7),core:halo(60,[160,255,60],0.6),spark:halo(22,[255,190,120],0.7)};
// enemy bullet: a boiling lime orb with a dark rim and an off-centre white core
const EBS=[0,1,2,3].map(f=>pix(20,20,(x,y)=>{const a=Math.atan2(y,x),r=Math.hypot(x,y),R=7.8+Math.sin(a*5+f*1.57)*0.45;
  if(r>R+1.7)return 0;if(r>R)return[16,26,8];if(Math.hypot(x+1.6,y+1.6)<2.4)return[255,255,255];if(Math.hypot(x+1,y+1)<4.4)return[236,255,160];return r>R-2.2?[86,170,30]:[184,255,58];}));
// pulse bolt: a tapered lance
const lance=(w,h,c0,c1,c2)=>pix(w,h,(x,y)=>{const u=(x+w/2)/w,half=(h/2)*(u<0.72?Math.pow(u/0.72,0.8):Math.sqrt(Math.max(0,1-Math.pow((u-0.72)/0.28,2)))),d=Math.abs(y)/Math.max(0.4,half);
  if(d>1)return 0;if(u>0.45&&d<0.38)return[255,255,255];if(u>0.2&&d<0.68)return c1;return u<0.25?[c2[0],c2[1],c2[2],170]:c2;});
const BOLT=lance(34,8,[255,255,255],[150,240,255],[40,130,255]),BOLT2=lance(42,12,[255,255,255],[150,240,255],[50,110,255]);
const FIRE=lance(24,11,[255,255,255],[255,214,90],[255,96,30]),DART=lance(22,8,[255,255,255],[230,160,255],[130,50,220]);
// hit spark: a star that cracks open into a ring of shards
const HITS=[0,1,2,3,4].map(f=>pix(40,40,(x,y)=>{const r=Math.hypot(x,y),a=Math.atan2(y,x),ray=Math.pow(Math.abs(Math.cos(a*3+f*0.5)),14),ray2=Math.pow(Math.abs(Math.sin(a*4.5+1)),22);
  const out=[9,14,17,18,19][f],inr=[0,0,7,11,15][f],len=out*(0.28+0.72*ray+0.3*ray2);if(r>len||r<inr)return 0;const t=(r-inr)/(len-inr+0.01);
  if(f>2&&ray+ray2<0.25)return 0;return t<0.35&&f<3?[255,255,255]:t<0.65?[255,232,130]:f<4?[255,130,60]:[200,60,110,210];}));
// weapon pickups: a round capsule with a metal ring, letter drawn on top
const CAPS={};function capsule(col){return CAPS[col]||(CAPS[col]=(()=>{const n=parseInt(col.slice(1),16),c=[n>>16,(n>>8)&255,n&255];return pix(30,30,(x,y)=>{const r=Math.hypot(x,y),l=(-x-y)/(r+0.01);
  if(r>14)return 0;if(r>12.6)return[14,10,28];if(r>10)return l>0.3?[236,240,255]:l<-0.4?[92,92,140]:[160,164,205];if(r>9)return[14,10,28];
  if(Math.hypot(x+3.5,y+3.5)<2.4)return[255,255,255];const k=r<5?1:r<7.5?0.8:0.6;return[c[0]*k|0,c[1]*k|0,c[2]*k|0];});})());}
function fxs(im,x,y,add,al){if(add)g.globalCompositeOperation='lighter';if(al!==undefined)g.globalAlpha=al;g.drawImage(im,Math.round((x-im.width/4)*RS)/RS,Math.round((y-im.height/4)*RS)/RS,im.width/2,im.height/2);g.globalAlpha=1;g.globalCompositeOperation='source-over';}
function rot(im,x,y,a){g.save();g.translate(x,y);g.rotate(a);g.drawImage(im,-im.width/4,-im.height/4,im.width/2,im.height/2);g.restore();}
function streak(x,y,vx,vy,len,w,c){const L=Math.hypot(vx,vy)||1;g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.beginPath();g.moveTo(x,y);g.lineTo(x-vx/L*len,y-vy/L*len);g.stroke();}
function drawPlay(){"""
rep("function drawPlay(){",FX)

# pickups
cut("  for(const u of S.ups){const w=WEP","  // enemies\n","""  for(const u of S.ups){const w=WEP[capType(u)],y=u.y+Math.sin(u.t*5)*1;fxs(HALO.cyan,u.x,y,true,0.6+0.4*Math.sin(u.t*8));fxs(capsule(w.c),u.x,y);T(w.k,u.x+0.5,y+2.5,'#0d0b1e',7,'center');}
""")
# debris as small tumbling shards
rep("for(const b of S.deb){g.fillStyle=b.c;g.fillRect(b.x|0,b.y|0,2,2);}",
    "for(const b of S.deb){g.fillStyle=b.c;const a=b.land?0:b.t*11,c=Math.cos(a)*1.8,sn=Math.sin(a)*1.8;g.beginPath();g.moveTo(b.x+c,b.y+sn);g.lineTo(b.x-sn*0.7,b.y+c*0.7);g.lineTo(b.x-c*0.7,b.y-sn*0.7);g.fill();}")
# hit sparks use the new frames
rep("for(const b of S.bx){if(b.t<0)continue;const im=A[b.k][Math.min(A[b.k].length-1,(b.t*BFPS[b.k])|0)];spr(im,b.x,b.y);}",
    "for(const b of S.bx){if(b.t<0)continue;if(b.k==='sp'){const i=Math.min(4,(b.t*24)|0);if(i<2)fxs(HALO.spark,b.x,b.y,true);fxs(HITS[i],b.x,b.y);continue;}const im=A[b.k][Math.min(A[b.k].length-1,(b.t*BFPS[b.k])|0)];spr(im,b.x,b.y);}")
# player shots, beam
cut("  for(const s of S.shots){const x=s.x|0","  // ship\n","""  for(const s of S.shots){const a=Math.atan2(s.vy,s.vx);
    if(s.kind==='m'){streak(s.x,s.y,s.vx,s.vy,14,1.5,'rgba(190,110,255,0.55)');fxs(HALO.violet,s.x,s.y,true);rot(DART,s.x,s.y,a);}
    else if(s.kind==='spread'){fxs(HALO.gold,s.x,s.y,true);rot(FIRE,s.x,s.y,a);}
    else{fxs(HALO.cyan,s.x,s.y,true);rot(s.dmg>1?BOLT2:BOLT,s.x-2,s.y,a);}}
  if(S.beamOn){const bw=[0,3,4,5,6][S.lvl],x0=sh.x+34,x1=S.beamEnd,t=M.t;
    g.globalCompositeOperation='lighter';
    for(const[k,c]of[[2.6,'rgba(30,90,200,0.35)'],[1.6,'rgba(60,170,255,0.6)'],[1,'#8fe4ff'],[0.45,'#ffffff']]){g.fillStyle=c;g.beginPath();
      for(let x=x0;x<x1+6;x+=6){const xx=Math.min(x,x1),h=bw*0.5*k*(1+0.22*Math.sin(xx*0.21-t*38)+0.12*Math.sin(xx*0.57-t*61));x===x0?g.moveTo(xx,sh.y-h):g.lineTo(xx,sh.y-h);}
      for(let x=x1;x>x0-6;x-=6){const xx=Math.max(x,x0),h=bw*0.5*k*(1+0.22*Math.sin(xx*0.19-t*33+2)+0.12*Math.sin(xx*0.49-t*57));g.lineTo(xx,sh.y+h);}g.fill();}
    g.globalCompositeOperation='source-over';fxs(HALO.charge,x0,sh.y,true,0.7);if(x1<W){fxs(HALO.spark,x1,sh.y,true);fxs(HITS[((t*20)|0)%3],x1,sh.y);}}
""")
# droid charge ring and return trail; enemy bullets; splatter; particles
cut("  if(ch&&((M.t*10)|0)%2){","  // lime splatter:","""  if(ch){fxs(HALO.charge,d.x,d.y,true,0.6+0.4*Math.sin(M.t*14));g.strokeStyle='#cdf6ff';g.lineWidth=1;for(let i=0;i<3;i++){const a=M.t*7+i*2.094;g.beginPath();g.arc(d.x,d.y,11,a,a+1.1);g.stroke();}}
  if(d.st!=='att')streak(d.x-8,d.y,d.st==='out'?1:-1,0,18,2.5,'rgba(143,243,255,0.45)');
  // enemy bullets: lime orbs, the one thing in this colour that hurts
  for(const b of S.eb){streak(b.x,b.y,b.vx,b.vy,9,3,'rgba(120,220,50,0.35)');fxs(HALO.lime,b.x,b.y,true);fxs(EBS[((M.t*14+b.x*0.1)|0)&3],b.x,b.y);}
""")
rep("for(const p of S.spl){g.fillStyle=p.c;g.fillRect(p.x|0,p.y|0,1,p.vy>40?2:1);}","for(const p of S.spl)streak(p.x,p.y,p.vx,p.vy,1.5+Math.min(2,Math.abs(p.vy)*0.012),1.2,p.c);")
rep("for(const p of S.fx){g.fillStyle=p.c;const s=p.t<p.l*0.5?2:1;g.fillRect(p.x|0,p.y|0,s,s);}",
    "for(const p of S.fx){const k=1-p.t/p.l;streak(p.x,p.y,p.vx,p.vy,1+k*6,0.5+k,p.c);}")
# the old quarter-size glow layer painted squares: replaced by round halos on the few things that should glow
cut("function drawGlow(){","function drawHUD(){","""function drawGlow(){if(!S)return;
  for(const e of S.en)if(e.type==='egg')fxs(HALO.amber,e.x,e.y,true,0.8);
  if(S.boss&&S.boss.open)fxs(HALO.core,S.boss.x-34,S.boss.y,true,0.8+0.2*Math.sin(M.t*9));}
""")
(R/'src/src_v015.html').write_text(s)
prev=(R/'index.html').read_text()
art=re.search(r'const ART=(\{.*?\});',prev,re.S).group(1)
out=s.replace('__ART__',art).replace('__ZORYA__',(R/'src/logo_z.txt').read_text()).replace('__GUARD__',(R/'src/logo_g.txt').read_text())
(R/'index.html').write_text(out);print('ok',len(out))
