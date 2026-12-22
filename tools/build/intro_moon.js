// intro panel 1: a red moon, clouds, and one limb of something coiling round it (all drawn here, no stock art)
const MW=427,MH=240,MCX=205,MCY=84,MR=64;
let MOON=null;
function moonBake(){
  const mk=()=>{const c=document.createElement('canvas');c.width=MW;c.height=MH;return c;};
  const h=(x,y)=>{const n=Math.sin(x*127.1+y*311.7)*43758.5453;return n-Math.floor(n);};
  const vn=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),f=x-i,k=y-j,u=f*f*(3-2*f),v=k*k*(3-2*k);
    return (h(i,j)*(1-u)+h(i+1,j)*u)*(1-v)+(h(i,j+1)*(1-u)+h(i+1,j+1)*u)*v;};
  const fbm=(x,y)=>vn(x,y)*0.5+vn(x*2.1,y*2.1)*0.27+vn(x*4.3,y*4.3)*0.15+vn(x*8.9,y*8.9)*0.08;
  const B=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5];
  const paint=(c,fn)=>{const x2=c.getContext('2d'),d=x2.createImageData(MW,MH);
    for(let y=0;y<MH;y++)for(let x=0;x<MW;x++){const p=fn(x,y);if(!p)continue;const o=(y*MW+x)*4,q=(B[(y&3)*4+(x&3)]/16-0.5)*10;
      for(let n=0;n<3;n++)d.data[o+n]=Math.round((p[n]+q)/10)*10;d.data[o+3]=p[3]===undefined?255:p[3];}
    x2.putImageData(d,0,0);return c;};
  const mix=(a,b,t)=>a.map((v,n)=>v+(b[n]-v)*t),cl=t=>t<0?0:t>1?1:t;
  const sky=paint(mk(),(x,y)=>{const dd=Math.hypot(x-MCX,y-MCY),gl=Math.pow(cl(1-(dd-MR)/80),2);
    let p=mix([6,5,18],[18,10,34],y/MH);p=mix(p,[120,30,26],gl*0.8);if(h(x,y)>0.9965)p=h(y,x)>0.7?[220,225,255]:[120,120,170];return p;});
  const moon=paint(mk(),(x,y)=>{const nx=(x-MCX)/MR,ny=(y-MCY)/MR,r=nx*nx+ny*ny;if(r>1)return null;const z=Math.sqrt(1-r);
    const lit=cl(nx*0.62-ny*0.25+z*0.55),sea=cl((fbm(nx*2.2+7,ny*2.2+3)-0.45)*4),cr=fbm(nx*9+1,ny*9+5)-0.5;
    let p=mix([48,8,14],[190,52,22],cl(lit*1.5));p=mix(p,[255,150,60],cl((lit-0.55)*2));p=mix(p,[60,10,16],sea*0.55);
    p=p.map(v=>v*(1+cr*0.55));if(r>0.93&&lit>0.45)p=mix(p,[255,196,110],(r-0.93)*11);return p;});
  const dens=(x,y,s,base)=>(y-base)/34+(fbm(x/46+s,y/34+s)-0.5)*3.2+(vn(x/13+s,y/11)-0.5)*0.5;
  const bank=(s,base,lo,hi,rim)=>paint(mk(),(x,y)=>{const d0=dens(x,y,s,base);if(d0<=0)return null;
    const top=cl(1-dens(x+5,y-8,s,base)),near=cl(1-Math.abs(x-MCX-20)/230);
    let p=mix(lo,hi,cl(top*0.9));p=mix(p,rim,cl(top*top*near*1.1));p=mix(p,[10,6,18],cl((y-base-30)/60));p.push(Math.round(cl(d0*3)*4)*63);return p;});
  MOON={sky,moon,far:bank(3.7,138,[34,14,34],[104,34,36],[214,96,48]),near:bank(11.3,172,[16,9,26],[62,26,44],[196,108,66]),back:mk(),front:mk()};
}
const curve=(P,u)=>{const n=P.length-1,i=Math.min(n-1,(u*n)|0),t=u*n-i,a=P[Math.max(0,i-1)],b=P[i],c=P[i+1],d=P[Math.min(n,i+2)];
  return [0,1,2].map(k=>0.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t*t*t));};
// points: x, y, z (z<0 = behind the moon)
const LIMB=[[452,200,1],[388,180,1],[334,160,1],[290,134,1],[250,108,1],[206,94,1],[164,80,1],[134,56,1],[138,26,-1],[178,12,-1],[236,18,-1],[280,46,-1],[292,88,1],[266,126,1],[218,140,1],[176,128,1],[166,108,1],[184,102,1]];
function limbDraw(grow,time){
  const x2=MOON.front.getContext('2d'),x1=MOON.back.getContext('2d');x1.clearRect(0,0,MW,MH);x2.clearRect(0,0,MW,MH);
  const N=520,pts=[];for(let i=0;i<=N*grow;i++){const u=i/N,p=curve(LIMB,u),w=Math.sin(time*0.9-u*7)*3*u;
    pts.push([p[0]+w*0.6,p[1]+w,p[2],Math.max(1.2,22*Math.pow(1-u,0.8)*Math.min(1,(grow-u)*6+0.12)),u]);}
  const disc=(c,x,y,r,col)=>{c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,6.2832);c.fill();};
  // order: rim light first, then the dark body over it, so only a lit edge toward the moon remains
  for(const c of [x1,x2]){const list=pts.filter(p=>(c===x1)===(p[2]<0));
    for(const [x,y,,r] of list){const dx=MCX-x,dy=MCY-y,l=Math.hypot(dx,dy)||1;disc(c,x+dx/l*1.6,y+dy/l*1.6,r+0.6,'#e0602c');}
    for(const [x,y,,r] of list)disc(c,x,y,r,'#160818');
    for(const [x,y,,r] of list){const dx=MCX-x,dy=MCY-y,l=Math.hypot(dx,dy)||1;disc(c,x+dx/l*r*0.34,y+dy/l*r*0.34,r*0.56,'#2a0e22');}
    for(const [x,y,,r] of list){const dx=MCX-x,dy=MCY-y,l=Math.hypot(dx,dy)||1;disc(c,x+dx/l*r*0.52,y+dy/l*r*0.52,r*0.24,'#431428');}
    for(const [x,y,,r] of list){const dx=MCX-x,dy=MCY-y,l=Math.hypot(dx,dy)||1;disc(c,x-dx/l*r*0.12,y-dy/l*r*0.12,r*0.6,'#110516');}
    for(let i=3;i<list.length;i+=7){const [x,y,,r,u]=list[i];if(r<4)continue;const k=(i*7919)%13/13-0.5,a=Math.atan2(MCY-y,MCX-x)+k*1.3,d=r*(0.5+0.35*((i*31)%5)/5);
      disc(c,x+Math.cos(a)*d,y+Math.sin(a)*d,r*0.1+0.4,(i%3)?'#5a1c2c':'#0a0310');}}
  let acc=0;for(let i=1;i<pts.length;i++){const [x,y,z,r]=pts[i],q=pts[i-1];acc+=Math.hypot(x-q[0],y-q[1]);if(acc<r*0.5+1.5||r<2.5)continue;acc=0;
    const c=z<0?x1:x2,tx=x-q[0],ty=y-q[1],l=Math.hypot(tx,ty)||1,nx=ty/l,ny=-tx/l,s=(nx*(MCX-x)+ny*(MCY-y))>0?1:-1,an=Math.atan2(ty,tx);
    for(const [o,k] of [[0.72,0.2],[0.4,0.13]]){const sx=x+nx*s*r*o,sy=y+ny*s*r*o,e=(w,hh,col)=>{c.fillStyle=col;c.beginPath();c.ellipse(sx,sy,Math.max(0.7,w),Math.max(0.6,hh),an,0,6.2832);c.fill();};
      e(r*k,r*k*0.7,'#8a3c40');e(r*k*0.45,r*k*0.3,'#22081a');}}
}
function drawMoon(time){
  if(!MOON)moonBake();
  limbDraw(Math.min(1,0.42+time/8),time);
  const z=1+Math.min(time,12)*0.006,d=(c,ox)=>g.drawImage(c,320-320*z+(ox||0),150-150*z,640*z,360*z);
  const sm=g.imageSmoothingEnabled;g.imageSmoothingEnabled=false;
  d(MOON.sky);d(MOON.back);d(MOON.moon);d(MOON.far,-Math.min(time,12)*0.8);d(MOON.front);d(MOON.near,Math.min(time,12)*1.4-18);
  g.imageSmoothingEnabled=sm;
}
