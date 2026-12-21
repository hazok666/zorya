import re
src='/home/claude/zorya/src_v009.html';dst='/home/claude/zorya/src_v010.html'
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:90],s.count(a));s=s.replace(a,b)
rep("const GAME_VERSION='v009';","const GAME_VERSION='v010';")

LIVE=r"""
// ================= living sky: drifting nebula, shooting stars, distant traffic =================
// nebula: two tiling cloud layers, built once at half resolution with ordered dithering so they stay pixel art
const BAYER=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5];
function mkNebula(seed,col,thr,sc){const w=320,h=130,c=document.createElement('canvas');c.width=w;c.height=h;const q=c.getContext('2d'),im=q.createImageData(w,h);
  let r=seed;const rn=()=>{r=(r*16807)%2147483647;return r/2147483647;};
  const oct=[];for(let o=0;o<4;o++){const gw=4<<o,gh=Math.max(2,Math.round(gw*h/w*1.6)),gr=[];for(let i=0;i<gw*gh;i++)gr.push(rn());oct.push({gw,gh,gr});}
  const sm=t=>t*t*(3-2*t);
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){let n=0,amp=0.55,tot=0;
    for(const o of oct){const fx=x/w*o.gw,fy=y/h*(o.gh-1),x0=Math.floor(fx),y0=Math.floor(fy),tx=sm(fx-x0),ty=sm(fy-y0),
      a=o.gr[y0*o.gw+x0%o.gw],b=o.gr[y0*o.gw+(x0+1)%o.gw],cc=o.gr[Math.min(o.gh-1,y0+1)*o.gw+x0%o.gw],d=o.gr[Math.min(o.gh-1,y0+1)*o.gw+(x0+1)%o.gw];
      n+=amp*((a*(1-tx)+b*tx)*(1-ty)+(cc*(1-tx)+d*tx)*ty);tot+=amp;amp*=0.5;}
    n/=tot;const fade=Math.sin(y/h*Math.PI);let v=Math.max(0,(n-thr)*sc)*fade;
    const lv=Math.min(3,Math.floor(v*4+BAYER[(y%4)*4+x%4]/16));if(lv<=0)continue;
    const o4=(y*w+x)*4;im.data[o4]=col[0];im.data[o4+1]=col[1];im.data[o4+2]=col[2];im.data[o4+3]=[0,70,130,190][lv];}
  q.putImageData(im,0,0);return c;}
const NEB=[mkNebula(1234567,[42,200,190],0.50,3.2),mkNebula(7654321,[140,96,220],0.52,3.0)];
const NEBC=document.createElement('canvas');NEBC.width=640;NEBC.height=360;const nbq=NEBC.getContext('2d');
function drawNebula(cam){const t=M.t,q=nbq;q.imageSmoothingEnabled=false;q.clearRect(0,0,640,360);
  [[0,0.035,4,22,0.38,0.21],[1,0.07,-3,70,0.32,0.13]].forEach(([i,sp,drift,y0,base,ph])=>{const c=NEB[i],w=c.width*2,
    x=-((BGX*sp+t*drift)%w+w)%w,y=(y0-cam*(0.04+i*0.02))|0;q.globalAlpha=base+0.08*Math.sin(t*ph+i*2);
    for(let k=0;k<3;k++)q.drawImage(c,(x+k*w)|0,y,w,c.height*2);});q.globalAlpha=1;
  // the clouds sit behind the gas giant and the moons painted in the sky
  const sy=(3-cam*0.03);q.globalCompositeOperation='destination-out';q.fillStyle='#000';
  for(const [cx,cy,r] of [[479,149,116],[100,140,21],[363,275,12]]){q.beginPath();q.arc(cx,cy+sy,r,0,6.2832);q.fill();}
  q.globalCompositeOperation='source-over';g.drawImage(NEBC,0,0);}
// shooting stars: rare, thin, pale; they fall down-left and never cross the play area's lower half
const MET=[];let metT=3;
function drawMeteors(cam){metT-=DT;if(metT<=0){metT=3.5+Math.random()*6;const n=Math.random()<0.15?3:1;
  for(let i=0;i<n;i++)MET.push({x:200+Math.random()*440+i*18,y:10+Math.random()*80+i*6,vx:-(170+Math.random()*90),vy:70+Math.random()*50,t:-i*0.12,l:0.55+Math.random()*0.35});}
  for(const m of MET){m.t+=DT;if(m.t<0)continue;m.x+=m.vx*DT;m.y+=m.vy*DT;const k=m.t/m.l,a=Math.min(1,Math.sin(Math.min(1,k)*Math.PI)*1.3)*0.9,L=24,dx=m.vx/Math.hypot(m.vx,m.vy),dy=m.vy/Math.hypot(m.vx,m.vy);
    for(let j=0;j<L;j++){g.globalAlpha=a*Math.pow(1-j/L,0.8);g.fillStyle=j<3?'#f8f6ff':'#c4d0ff';g.fillRect((m.x-dx*j)|0,(m.y-dy*j-cam*0.04)|0,1,1);}}
  g.globalAlpha=1;for(let i=MET.length-1;i>=0;i--)if(MET[i].t>MET[i].l)MET.splice(i,1);}
// distant traffic: the evacuation fleet leaving, tiny dark silhouettes with amber engines, moving left to right (away from the fight)
const SHIPS=[];let shipT=2;
function drawFleet(cam){shipT-=DT;if(shipT<=0){shipT=9+Math.random()*12;const big=Math.random()<0.22,n=big?1:1+((Math.random()*3)|0),y=40+Math.random()*120,v=(big?10:18)+Math.random()*14;
  for(let i=0;i<n;i++)SHIPS.push({x:-30-i*16,y:y+i*7,v,big,ph:Math.random()*6});}
  for(const s of SHIPS){s.x+=s.v*DT;const x=s.x|0,y=(s.y-cam*0.05)|0;
    if(s.big){g.fillStyle='#0e1822';g.fillRect(x,y,24,4);g.fillRect(x+4,y-2,12,2);g.fillRect(x+18,y+4,6,1);g.fillStyle='#2a3b4c';g.fillRect(x+1,y,22,1);
      g.fillStyle=((M.t*1.5+s.ph)%1)<0.5?'#ffcf6a':'#8a6a3a';g.fillRect(x+10,y-2,1,1);g.fillRect(x+16,y+1,1,1);
      g.globalAlpha=0.8;g.fillStyle='#ffb648';g.fillRect(x-2,y+1,2,2);g.globalAlpha=1;}
    else{g.fillStyle='#0e1822';g.fillRect(x,y,7,2);g.fillRect(x+2,y-1,3,1);g.fillStyle='#2a3b4c';g.fillRect(x+1,y,5,1);
      const f=0.6+0.4*Math.sin(M.t*20+s.ph);g.globalAlpha=f;g.fillStyle='#ffb648';g.fillRect(x-1,y,1,2);g.globalAlpha=f*0.35;g.fillRect(x-3,y,2,1);g.globalAlpha=1;}}
  for(let i=SHIPS.length-1;i>=0;i--)if(SHIPS[i].x>W+40)SHIPS.splice(i,1);}
function drawLiveSky(cam){drawNebula(cam);drawStars(cam);drawFleet(cam);drawMeteors(cam);}
window.__live={SHIPS,MET};
"""
rep("// props scattered along the road after the home base",LIVE+"\n// props scattered along the road after the home base")
rep("  drawStars(cam);\n","  drawLiveSky(cam);\n")
rep("if(A.sky.width)g.drawImage(A.sky,0,1);drawStars(0);UI(drawScores);","if(A.sky.width)g.drawImage(A.sky,0,1);drawLiveSky(0);UI(drawScores);")
# crystal props catch the light now and then
rep("for(const p of ROAD){const x=p.d-BGX*bspd;if(x<-40)continue;if(x>W+40)break;foot(A[p.k],x);}",
"""for(const p of ROAD){const x=p.d-BGX*bspd;if(x<-40)continue;if(x>W+40)break;const im=A[p.k];foot(im,x);
    if(p.k[0]==='c'&&im.width){const ph=(M.t*0.6+p.d*0.0137)%3.2;if(ph<0.5){const k=Math.sin(ph/0.5*Math.PI),gx=(x)|0,gy=(by-im.height+3)|0;
      g.globalAlpha=0.85*k;g.fillStyle=p.k==='cry3'?'#ffe9a8':'#d8fff6';g.fillRect(gx,gy-2,1,5);g.fillRect(gx-2,gy,5,1);g.globalAlpha=1;}}}""")
open(dst,'w').write(s)
b=s.replace("__ZORYA__",open('/home/claude/zorya/logo_z.txt').read()).replace("__GUARD__",open('/home/claude/zorya/logo_g.txt').read())
art=re.search(r'const ART=(\{.*?\});',open('/home/claude/zorya/zorya_v008.html').read(),re.S).group(1)
b=b.replace('__ART__',art)
open('/home/claude/zorya/zorya_v010.html','w').write(b);print('ok',len(b))
