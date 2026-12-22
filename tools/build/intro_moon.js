// intro panel 1: a blood moon, two cloud banks and two limbs (Eric's art), animated. The sleeper is never shown.
const MCX=318,MCY=124;
let MOON=null;
function moonBake(){
  const mk=()=>{const c=document.createElement('canvas');c.width=640;c.height=360;return c;};
  const sky=mk(),x2=sky.getContext('2d'),d=x2.createImageData(640,360),B=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5];
  for(let y=0;y<360;y++)for(let x=0;x<640;x++){const gl=Math.pow(Math.max(0,1-(Math.hypot(x-MCX,y-MCY)-96)/130),2)*0.75,v=y/360,o=(y*640+x)*4,
    q=(B[((y>>1)&3)*4+((x>>1)&3)]/16-0.5)*9,p=[6+12*v,5+5*v,18+16*v],t=[125,32,26];
    for(let n=0;n<3;n++)d.data[o+n]=Math.round((p[n]+(t[n]-p[n])*gl+q)/9)*9;d.data[o+3]=255;}
  x2.putImageData(d,0,0);
  const stars=[];let r=7;const rnd=()=>(r=(r*16807)%2147483647)/2147483647;
  for(let i=0;i<190;i++)stars.push([(rnd()*640)|0,(rnd()*260)|0,rnd()*6.3,rnd()<0.12?2:1]);
  const src=im=>{const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const x=c.getContext('2d');x.drawImage(im,0,0);
    return {w:im.width,h:im.height,p:new Uint32Array(x.getImageData(0,0,im.width,im.height).data.buffer)};};
  const layer=()=>{const c=mk(),x=c.getContext('2d'),data=x.createImageData(640,360);return {c,x,data,p:new Uint32Array(data.data.buffer)};};
  MOON={sky,stars,a:src(IM.in_limbA),b:src(IM.in_limbB),back:layer(),front:layer(),other:layer()};
}
// spine points: x, y, z (z<0 = behind the moon)
const LIMB_A=[[724,292,1],[590,246,1],[480,214,1],[392,170,1],[300,138,1],[224,108,1],[206,62,-1],[252,30,-1],[340,22,-1],[414,52,1],[428,104,1],[392,128,1]];
const LIMB_B=[[-90,330,1],[30,290,1],[118,226,1],[170,160,1],[176,92,1],[214,52,1],[262,58,1],[268,92,1]];
const curve=(P,u)=>{const n=P.length-1,i=Math.min(n-1,(u*n)|0),t=u*n-i,a=P[Math.max(0,i-1)],b=P[i],c=P[i+1],d=P[Math.min(n,i+2)];
  return [0,1,2].map(k=>0.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t*t*t));};
// bend the straight painting along a spine, pixel by pixel; grow = how far the tip has reached
function bend(S,path,grow,time,amp,back,front){
  const N=110,pt=[],len=[0];
  for(let i=0;i<=N;i++){const u=i/N,p=curve(path,u),w=Math.sin(time*1.7-u*8)*amp*u*u;pt.push([p[0]+w*0.5,p[1]+w,p[2]]);
    if(i)len.push(len[i-1]+Math.hypot(pt[i][0]-pt[i-1][0],pt[i][1]-pt[i-1][1]));}
  const tan=pt.map((q,j)=>{const a=pt[Math.max(0,j-3)],b=pt[Math.min(N,j+3)],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1;return [(b[0]-a[0])/l,(b[1]-a[1])/l];});
  const L=len[N]*grow,hh=S.h/2;let i=1;
  for(let s=0;s<L;s+=0.3){while(len[i]<s&&i<N)i++;
    const a=pt[i-1],b=pt[i],f=(s-len[i-1])/((len[i]-len[i-1])||1),x=a[0]+(b[0]-a[0])*f,y=a[1]+(b[1]-a[1])*f;
    const tx=tan[i-1][0]+(tan[i][0]-tan[i-1][0])*f,ty=tan[i-1][1]+(tan[i][1]-tan[i-1][1])*f;
    const sx=Math.min(S.w-1,(S.w*(1-grow)+s/len[N]*S.w)|0),out=((a[2]+(b[2]-a[2])*f)<0?back:front).p;
    for(let v=-hh;v<hh;v+=0.7){const c=S.p[((v+hh)|0)*S.w+sx];if((c>>>24)<128)continue;
      const px=(x+ty*v+0.5)|0,py=(y-tx*v+0.5)|0;if(px<0||px>639||py<0||py>359)continue;out[py*640+px]=c;}}
}
function drawMoon(time){
  if(!MOON)moonBake();
  const t=Math.min(time,14),k=1-Math.pow(1-Math.min(1,t/6.5),2);
  for(const l of [MOON.back,MOON.front,MOON.other])l.p.fill(0);
  bend(MOON.a,LIMB_A,0.5+0.5*k,time,9,MOON.back,MOON.front);
  bend(MOON.b,LIMB_B,0.45+0.55*k,time+2.1,16,MOON.other,MOON.other);
  for(const l of [MOON.back,MOON.front,MOON.other])l.x.putImageData(l.data,0,0);
  const sm=g.imageSmoothingEnabled;g.imageSmoothingEnabled=false;
  g.drawImage(MOON.sky,0,0);
  for(const [x,y,ph,sz] of MOON.stars){const a=0.35+0.4*Math.sin(time*2+ph);if(a<=0.05)continue;g.fillStyle='rgba(214,220,255,'+a.toFixed(2)+')';g.fillRect(x,y,sz,sz);}
  const z=1+t*0.008,zoom=(f)=>{g.save();g.translate(MCX,MCY);g.scale(f,f);g.translate(-MCX,-MCY);f=null;};
  const d=(c,f,x,y)=>{zoom(f);g.drawImage(c,x||0,y||0);g.restore();};
  const M2=IM.in_moon;
  d(MOON.other.c,1+t*0.004);d(MOON.back.c,z);d(M2,z,MCX-M2.width/2,MCY-M2.height/2);
  const far=IM.in_cloudB,near=IM.in_cloudA;
  g.globalAlpha*=0.82;g.drawImage(far,-40-t*5,322-far.height*0.62);g.globalAlpha/=0.82;
  d(MOON.front.c,z);
  g.drawImage(near,-105+t*9,368-near.height*0.55);
  g.imageSmoothingEnabled=sm;
}
