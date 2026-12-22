# v013: 1280x720 buffer, morphing nebula (WebGL), hi-res parallax objects, bigger brood built from the full-size rebuilds
import re,json,base64,io,pathlib
import numpy as np,cv2
from PIL import Image
R=pathlib.Path(__file__).resolve().parents[2]
s=(R/'src/src_v012.html').read_text()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:90],s.count(a));s=s.replace(a,b)
rep("const GAME_VERSION='v012';","const GAME_VERSION='v013';")

# ---------- 720p: the buffer doubles, all world coordinates stay 640x360 ----------
rep("const buf=document.createElement('canvas');buf.width=W;buf.height=H;","const RS=2;const buf=document.createElement('canvas');buf.width=W*RS;buf.height=H*RS;")
rep("function UI(f){g.save();g.setTransform(4/3,0,0,4/3,0,0);","function UI(f){g.save();g.setTransform(RS*4/3,0,0,RS*4/3,0,0);")
rep(" function render(dt){\n" if " function render(dt){\n" in s else "function render(dt){\n","function render(dt){\n  g.setTransform(RS,0,0,RS,0,0);g.imageSmoothingEnabled=false;\n")
rep("""  g.setTransform(1,0,0,1,0,0);
  if(S.shake.t>0){const k=S.shake.t*8;g.setTransform(1,0,0,1,Math.round(S.shake.x*k*Math.sin(M.t*80)),Math.round(S.shake.y*k*Math.cos(M.t*90)));}""",
"""  if(S.shake.t>0){const k=S.shake.t*8;g.setTransform(RS,0,0,RS,RS*Math.round(S.shake.x*k*Math.sin(M.t*80)),RS*Math.round(S.shake.y*k*Math.cos(M.t*90)));}""")
rep("drawBG();drawPlay();drawGlow();g.setTransform(1,0,0,1,0,0);","drawBG();drawPlay();drawGlow();g.setTransform(RS,0,0,RS,0,0);")

# ---------- hi-res sprites draw at half size (1 art pixel = 1 screen pixel) ----------
rep("const i=new Image();i.src=ART[k];IM[k]=i;}","const i=new Image();i.src=ART[k];i.hr=/^h[wsmk]\\d/.test(k);IM[k]=i;}")
rep("mite:fr('wr',4),drifter:fr('sh',4),spitter:[IM.mw1,IM.mw2,IM.mw1,IM.mw2],grub:fr('sac',4),","mite:fr('hw',4),drifter:fr('hs',4),spitter:[IM.hm1,IM.hm2,IM.hm1,IM.hm2],grub:fr('hk',4),")
rep("maw:[IM.mw1,IM.mw2,IM.mw3,IM.mw2],mawOpen:IM.mw3,","maw:[IM.hm1,IM.hm2,IM.hm3,IM.hm2],mawOpen:IM.hm3,")
rep("function spr(im,x,y,flip){if(!im)return;g.drawImage(im,(x-im.width/2)|0,(y-im.height/2)|0);}",
    "function spr(im,x,y,flip){if(!im||!im.width)return;const d=im.hr?RS:1,w=im.width/d,h=im.height/d;g.drawImage(im,Math.round((x-w/2)*RS)/RS,Math.round((y-h/2)*RS)/RS,w,h);}")
rep("g.drawImage(A.mawOpen,(e.x-A.mawOpen.width/2)|0,(e.y-A.mawOpen.height/2)|0);","spr(A.mawOpen,e.x,e.y);")
rep("g.drawImage(FL,(x-im.width/2+(dx||0))|0,(y-im.height/2+(dy||0))|0);}",
    "const d=im.hr?RS:1,w=im.width/d,h=im.height/d;g.drawImage(FL,Math.round((x-w/2+(dx||0))*RS)/RS,Math.round((y-h/2+(dy||0))*RS)/RS,w,h);}")
rep("""const TY={mite:{hp:2,w:24,h:22,pts:150,v:138},drifter:{hp:3,w:28,h:46,pts:250,v:98},spitter:{hp:6,w:34,h:26,pts:600,v:92},
  grub:{hp:22,w:44,h:52,pts:2000,v:38},""","""const TY={mite:{hp:2,w:28,h:26,pts:150,v:138},drifter:{hp:3,w:32,h:54,pts:250,v:98},spitter:{hp:6,w:42,h:30,pts:600,v:92},
  grub:{hp:22,w:52,h:62,pts:2000,v:38},""")
rep("S.eb.push({x:e.x-22,y:e.y+4,","S.eb.push({x:e.x-30,y:e.y+5,")
rep("S.eb.push({x:e.x-36,y:e.y,","S.eb.push({x:e.x-44,y:e.y,")

# ---------- sky: nebula, hi-res stars, parallax objects ----------
NEW=r"""
// ---- morphing nebula: a small WebGL canvas, redrawn 20 times a second ----
const NB2=(()=>{const c=document.createElement('canvas');c.width=640;c.height=360;const gl=c.getContext('webgl',{premultipliedAlpha:true,antialias:false});if(!gl)return null;
  const sh=(t,src)=>{const o=gl.createShader(t);gl.shaderSource(o,src);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))console.warn(gl.getShaderInfoLog(o));return o;};
  const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}'));
  gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,`precision highp float;uniform float t,sc;
float h(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,v=0.;for(int i=0;i<5;i++){v+=a*n(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.52;}return v;}
void main(){vec2 uv=vec2(gl_FragCoord.x/640.,1.-gl_FragCoord.y/360.);vec2 p=vec2(uv.x*1.7778,uv.y);vec2 q=p+vec2(sc,0.);
  vec2 w=vec2(fbm(q*2.3+vec2(0.,t*.05)),fbm(q*2.3+vec2(5.2,1.3)-t*.04))-.5;
  vec2 w2=vec2(fbm(q*4.+w*2.+t*.07),fbm(q*4.+w*2.+vec2(8.,3.)-t*.06))-.5;
  vec3 col=vec3(0.);float a=0.;
  // the drifting bubble: a broken shell, cyan on one side, crimson on the other
  vec2 c=vec2(1.12-sc*.35,.36);vec2 d=p+w*.34+w2*.10-c;d.x*=.92;float r=length(d),R=.29+.012*sin(t*.35);
  float fil=pow(clamp(1.-abs(fbm(q*7.+w*3.+w2*2.)-.5)*3.2,0.,1.),3.);
  float rim=exp(-pow((r-R)/.032,2.))+.45*exp(-pow((r-R+.04)/.07,2.));float body=smoothstep(R+.02,0.,r)*.35+smoothstep(R+.01,R-.1,r)*.3;
  float side=smoothstep(-.22,.24,d.x+w.y*.25);vec3 tint=mix(vec3(.22,.60,.96),vec3(.92,.14,.34),side);
  float ring=clamp(rim*(.35+.9*fil),0.,1.),inner=clamp(body*fil*1.1,0.,1.);
  float m=clamp(ring+inner,0.,1.);col=tint*m+vec3(.98,.74,.92)*clamp(rim*fil*.55,0.,.6);a=m*.88;
  // loose gas around it
  float g1=smoothstep(.48,.82,fbm(q*1.6+w*1.4)),g2=smoothstep(.50,.84,fbm(q*1.9+w2*1.8+vec2(3.,7.)));
  float s1=g1*(.35+.65*fil)*.55,s2=g2*(.35+.65*fil)*.55;
  col=col*(1.)+vec3(.16,.34,.66)*s1*(1.-a)+vec3(.56,.10,.30)*s2*(1.-a);a=clamp(a+(s1+s2)*(1.-a)*.8,0.,.92);
  float fade=smoothstep(.80,.50,uv.y);col*=fade;a*=fade;
  col+=(h(gl_FragCoord.xy)-.5)/128.;gl_FragColor=vec4(min(col,vec3(a)),a);}`));
  gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))return null;gl.useProgram(pr);
  const vb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,vb);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
  const ap=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(ap);gl.vertexAttribPointer(ap,2,gl.FLOAT,false,0,0);
  const ut=gl.getUniformLocation(pr,'t'),us=gl.getUniformLocation(pr,'sc');let last=-9;
  // drawn into a 2D copy so the sky keeps it between updates
  const c2=document.createElement('canvas');c2.width=640;c2.height=360;const q2=c2.getContext('2d');
  return{c:c2,update(t,sc){if(Math.abs(t-last)<0.05)return;last=t;gl.viewport(0,0,640,360);gl.uniform1f(ut,t);gl.uniform1f(us,sc);gl.drawArrays(gl.TRIANGLES,0,3);q2.clearRect(0,0,640,360);q2.drawImage(c,0,0);}};})();
// ---- hi-res star field, drawn once ----
const STARC=(()=>{const c=document.createElement('canvas');c.width=1280;c.height=520;const q=c.getContext('2d');
  for(let i=0;i<2600;i++){const y=Math.random()*520,a=(0.2+Math.random()*Math.random()*0.8)*(1-y/560);q.fillStyle=['rgba(225,232,255,','rgba(255,225,235,','rgba(190,220,255,'][i%3]+a+')';const s=i<50?2:1;q.fillRect((Math.random()*1280)|0,y|0,s,s);}return c;})();
// ---- rocks: shaded at full screen resolution, lit warm from the sunset below ----
function mkRock(r,seed,haze,crystal){const S0=Math.ceil(r*2.8),c=document.createElement('canvas');c.width=c.height=S0;const q=c.getContext('2d'),im=q.createImageData(S0,S0),d=im.data;
  let k=seed*7919+17;const R=()=>(k=(k*48271)%2147483647)/2147483647;
  const P=new Float32Array(64*64);for(let i=0;i<P.length;i++)P[i]=R();
  const vn=(x,y)=>{const xi=Math.floor(x),yi=Math.floor(y),fx=x-xi,fy=y-yi,a=(i,j)=>P[((j&63)<<6)|(i&63)],u=fx*fx*(3-2*fx),v=fy*fy*(3-2*fy);return (a(xi,yi)*(1-u)+a(xi+1,yi)*u)*(1-v)+(a(xi,yi+1)*(1-u)+a(xi+1,yi+1)*u)*v;};
  const hgt=(x,y)=>vn(x*5/r+9,y*5/r+9)*0.6+vn(x*12/r,y*12/r)*0.3+vn(x*30/r,y*30/r)*0.1;
  const sq=0.6+R()*0.35,p1=R()*6.3,p2=R()*6.3;
  for(let y=0;y<S0;y++)for(let x=0;x<S0;x++){const dx=x-S0/2,dy=(y-S0/2)/sq,an=Math.atan2(dy,dx),edge=r*(0.8+0.2*Math.sin(an*3+p1)+0.12*Math.sin(an*5+p2)+0.35*(vn(Math.cos(an)*3+20,Math.sin(an)*3+20)-0.5)),dist=Math.hypot(dx,dy);
    if(dist>edge)continue;const e=1.6,nx=dx/edge-(hgt(x+e,y)-hgt(x-e,y))*r*0.22,ny=dy/edge-(hgt(x,y+e)-hgt(x,y-e))*r*0.22,nz=Math.sqrt(Math.max(0.05,1-Math.min(1,(dist/edge)**2)));
    const L=Math.hypot(nx,ny,nz),warm=Math.max(0,(ny*0.85-nx*0.2+nz*0.1)/L),cool=Math.max(0,(-nx*0.7-ny*0.6+nz*0.25)/L),grain=(hgt(x,y)-0.5)*26;
    let cr=30+warm*190+cool*40+grain,cg=18+warm*82+cool*70+grain*0.7,cb=52+warm*92+cool*140+grain;
    const o=(y*S0+x)*4;d[o]=cr*(1-haze)+66*haze;d[o+1]=cg*(1-haze)+30*haze;d[o+2]=cb*(1-haze)+88*haze;d[o+3]=Math.min(255,(edge-dist)*255);}
  q.putImageData(im,0,0);
  if(crystal){q.globalCompositeOperation='source-over';for(let i=0;i<4;i++){const x=S0/2+(R()-0.5)*r*0.9,y=S0/2-r*sq*0.55,h=r*(0.25+R()*0.4),w=h*0.24;
      q.fillStyle='#2f7f9e';q.beginPath();q.moveTo(x-w,y+4);q.lineTo(x+(R()-0.5)*w,y-h);q.lineTo(x+w,y+4);q.fill();q.fillStyle='#8fe6ee';q.beginPath();q.moveTo(x-w*0.3,y+2);q.lineTo(x,y-h*0.92);q.lineTo(x+w*0.15,y+2);q.fill();}}
  return c;}
const BELT=[],ISLES=[];
{for(let i=0;i<6;i++)BELT.push(mkRock(4+i*1.6,i+3,0.55));for(let i=0;i<5;i++)ISLES.push(mkRock([26,38,54,30,44][i],i+31,0.26,i%2===0));}
const BELTP=[];for(let i=0;i<70;i++){const x=Math.random()*760;BELTP.push({x,y:150+Math.sin(x/120)*26+(Math.random()-0.5)*52,k:(Math.random()*6)|0,sp:0.045+Math.random()*0.02,a:Math.random()*6.3,w:(Math.random()-0.5)*0.4});}
const ISLP=[{x:90,y:212,k:2,sp:0.15},{x:330,y:96,k:0,sp:0.12},{x:520,y:232,k:4,sp:0.17},{x:760,y:128,k:1,sp:0.13},{x:980,y:226,k:3,sp:0.16}];
function drawRock(img,x,y,a){g.save();g.translate(x,y);g.rotate(a);g.drawImage(img,-img.width/4,-img.height/4,img.width/2,img.height/2);g.restore();}
// ---- the wreck of a ring station, far out ----
const WRECK=(()=>{const c=document.createElement('canvas');c.width=420;c.height=300;const q=c.getContext('2d');q.translate(210,150);q.rotate(-0.28);
  const arc=(r,w,a0,a1,col)=>{q.strokeStyle=col;q.lineWidth=w;q.beginPath();q.ellipse(0,0,r,r*0.52,0,a0,a1);q.stroke();};
  for(const[a0,a1]of[[0.25,2.35],[2.62,4.3],[5.0,5.95]]){arc(150,22,a0,a1,'#2a1c4a');arc(159,3,a0,a1,'#a5528a');arc(141,2,a0,a1,'#4d3a78');for(let a=a0+0.08;a<a1;a+=0.13){const x=Math.cos(a)*150,y=Math.sin(a)*78;q.fillStyle=Math.sin(a*37)>0.55?'#ffcf7a':'#171030';q.fillRect(x-1.5,y-1.5,3,3);}}
  q.strokeStyle='#2a1c4a';q.lineWidth=7;for(const a of[0.9,3.2,5.4]){q.beginPath();q.moveTo(0,0);q.lineTo(Math.cos(a)*142,Math.sin(a)*74);q.stroke();}
  q.fillStyle='#2a1c4a';q.beginPath();q.ellipse(0,0,30,22,0,0,6.3);q.fill();q.strokeStyle='#a5528a';q.lineWidth=2.5;q.beginPath();q.ellipse(0,0,30,22,0,0.4,2.7);q.stroke();q.fillRect(-3,-78,6,60);return c;})();
const DUST=[];for(let i=0;i<46;i++)DUST.push({x:Math.random()*700,y:40+Math.random()*300,sp:1.3+Math.random()*1.5,a:0.08+Math.random()*0.2,l:2+Math.random()*7});
function drawWorld1(cam){"""
rep("function drawWorld1(cam){",NEW)
a=s.index("  g.drawImage(SKYC,0,(-cam*0.02)|0);");b=s.index("  drawFleet(cam);drawMeteors(cam);\n  const clouds",a)
s=s[:a]+"""  g.drawImage(SKYC,0,(-cam*0.02)|0);
  // darker upper sky so the brood stands out; the sunset stays at the horizon
  {const gr=g.createLinearGradient(0,0,0,HZ);gr.addColorStop(0,'rgba(6,8,24,0.78)');gr.addColorStop(0.55,'rgba(9,8,30,0.6)');gr.addColorStop(1,'rgba(10,8,30,0)');g.fillStyle=gr;g.fillRect(-8,-8,W+16,HZ+8);}
  g.imageSmoothingEnabled=true;
  g.drawImage(STARC,0,-cam*0.02,640,260);
  if(NB2){NB2.update(M.t,BGX*0.00012);g.drawImage(NB2.c,0,-cam*0.025,W,H);}
  g.imageSmoothingEnabled=false;
  for(const st of SKST){const w=0.5+0.5*Math.sin(M.t*st.f*2+st.p);g.globalAlpha=st.pk*(0.35+0.65*w*w)*(1-st.y/260);g.fillStyle='#e8e4ff';g.fillRect(st.x|0,(st.y-cam*0.02)|0,1,1);}g.globalAlpha=1;
  satT+=DT;if(satT>2){satT=0;satRot+=0.012;satRender(satRot);}
  // the ringed planet sits further off now: smaller and quieter
  {const sw=SATC.width*0.56,sh2=SATC.height*0.56;g.imageSmoothingEnabled=true;g.globalAlpha=0.8;g.drawImage(SATC,540-sw/2-BGX*0.004,92-sh2/2-cam*0.03,sw,sh2);g.globalAlpha=1;}
  for(const m of MOONS){const im=A[m.k];if(!im||!im.width)continue;const x=wrapX(m.x-BGX*m.sp,W+160)-80;g.drawImage(im,x|0,(m.y-cam*0.04)|0);}
  // wreck, asteroid belt, floating rocks: each at its own depth
  {g.imageSmoothingEnabled=true;const wx=wrapX(560-BGX*0.07,1500)-220,wy=152+Math.sin(M.t*0.2)*3-cam*0.05;g.globalAlpha=0.8;g.drawImage(WRECK,wx-105,wy-75,210,150);g.globalAlpha=1;
    if(((M.t*1.5)|0)%2){g.fillStyle='#ff4a5a';g.fillRect(wx-1,wy-37,2,2);}
    for(const r of BELTP){const x=wrapX(r.x-BGX*r.sp,760)-60;drawRock(BELT[r.k],x,r.y-cam*0.06,r.a+M.t*r.w);}
    for(let i=0;i<ISLP.length;i++){const r=ISLP[i],x=wrapX(r.x-BGX*r.sp,1140)-140;drawRock(ISLES[r.k],x,r.y+Math.sin(M.t*0.5+i*2)*3-cam*0.09,Math.sin(M.t*0.12+i)*0.06);}
    g.imageSmoothingEnabled=false;}
"""+s[b:]
rep("function drawFG(cam){","function drawDust(cam){for(const p of DUST){const x=wrapX(p.x-BGX*p.sp,700)-30;g.globalAlpha=p.a;g.fillStyle='#ffd9e8';g.fillRect(x,p.y-cam*0.35,p.l,0.5);}g.globalAlpha=1;}\nfunction drawFG(cam){drawDust(cam);")
(R/'src/src_v013.html').write_text(s)

# ---------- hi-res brood frames from the full-size rebuilds ----------
def uri(im):
    b=io.BytesIO();im.save(b,'PNG');return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
def brood(name,scale):
    ims=[Image.open(R/f'art/r3/{name}_{i}.png').convert('RGBA') for i in range(1,5)]
    W0=max(i.width for i in ims);H0=max(i.height for i in ims);out=[]
    for im in ims:
        c=Image.new('RGBA',(W0,H0));c.alpha_composite(im,((W0-im.width)//2,H0-im.height))
        c=c.resize((round(W0*scale),round(H0*scale)),Image.LANCZOS);a=np.array(c).astype(np.float32)
        a[...,3]=np.where(a[...,3]>110,255,0)
        lime=(a[...,1]>150)&(a[...,2]<115);m=(a[...,:3].mean(2)>40)&~lime
        a[...,:3][m]=np.clip((a[...,:3][m]-128)*1.15+150,0,255)
        a=np.pad(a,((3,3),(3,3),(0,0)));A=(a[...,3]>0).astype(np.uint8);ring=cv2.dilate(A,np.ones((5,5),np.uint8))-A
        a[ring>0]=(14,4,20,255);out.append(Image.fromarray(a.clip(0,255).astype(np.uint8),'RGBA'))
    return out
prev=(R/'index.html').read_text()
art=json.loads(re.search(r'const ART=(\{.*?\});',prev,re.S).group(1))
for key,name,sc in (('hw','wretch',1.5),('hs','shroud',1.75),('hm','maw',1.75),('hk','sac',2.2)):
    for i,im in enumerate(brood(name,sc),1):art[f'{key}{i}']=uri(im)
for k in list(art):
    if re.fullmatch(r'(wr|sh|sac|mw)\d',k):art.pop(k)
b=s.replace('__ART__',json.dumps(art)).replace('__ZORYA__',(R/'src/logo_z.txt').read_text()).replace('__GUARD__',(R/'src/logo_g.txt').read_text())
(R/'index.html').write_text(b);print('ok',len(b))
