// intro panels 2-4, painted layers (Eric's art), animated
let sc_GLOW=null;
function sc_glowBake(){
  const c=document.createElement('canvas');c.width=c.height=400;const x=c.getContext('2d'),d=x.createImageData(400,400),B=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5];
  for(let y=0;y<400;y++)for(let i=0;i<400;i++){const a=Math.pow(Math.max(0,1-Math.hypot(i-200,y-200)/200),2)+(B[((y>>1)&3)*4+((i>>1)&3)]/16-0.5)*0.07,o=(y*400+i)*4;
    d.data[o]=150;d.data[o+1]=38;d.data[o+2]=28;d.data[o+3]=Math.max(0,Math.round(a*12)/12)*235;}
  x.putImageData(d,0,0);
  // a sky without the moon's own sc_glow
  const s=document.createElement('canvas');s.width=640;s.height=360;const y2=s.getContext('2d'),g2=y2.createLinearGradient(0,0,0,360);g2.addColorStop(0,'#06050f');g2.addColorStop(1,'#1b0a1e');y2.fillStyle=g2;y2.fillRect(0,0,640,360);
  sc_GLOW={c,sky:s};
}
const sc_smooth=u=>{u=u<0?0:u>1?1:u;return u*u*(3-2*u);};
function sc_skyDraw(time,drift){
  if(!MOON)moonBake();if(!sc_GLOW)sc_glowBake();g.drawImage(sc_GLOW.sky,0,0);
  for(const [x,y,ph,sz] of MOON.stars){const a=0.4+0.4*Math.sin(time*2+ph);if(a<=0.05)continue;g.fillStyle='rgba(214,220,255,'+a.toFixed(2)+')';g.fillRect(((x-time*drift*(sz+0.5))%640+640)%640,y,sz,sz);}
}
const sc_glow=(x,y,r)=>g.drawImage(sc_GLOW.c,x-r,y-r,r*2,r*2);
const sc_pic=(im,cx,cy,s,rot)=>{if(!im||!im.width)return;g.save();g.translate(cx,cy);if(rot)g.rotate(rot);g.drawImage(im,-im.width*s/2,-im.height*s/2,im.width*s,im.height*s);g.restore();};
function sc_cloudsDraw(farX,nearX,drop){
  const far=IM.in_cloudB,near=IM.in_cloudA;g.save();g.globalAlpha*=0.8;g.drawImage(far,farX,322+drop-far.height*0.62);g.restore();g.drawImage(near,nearX,378+drop-near.height*0.55);
}
// ship + its flame, the flame flickering between the two paintings and stretching from the nozzle
function sc_shipDraw(name,cx,cy,s,time,nozzle){
  const b=IM['in_'+name],f=IM['in_'+name+(name==='ship4'||((time*14)|0)%2?'_fa':'_fb')];if(!b||!b.width)return;
  const w=b.width*s,h=b.height*s,x=cx-w/2,y=cy-h/2,k=1+Math.sin(time*31)*0.07+Math.sin(time*17)*0.05,nx=x+w*nozzle[0],ny=y+h*nozzle[1];
  g.drawImage(b,x,y,w,h);g.save();g.translate(nx,ny);g.scale(k,k);g.translate(-nx,-ny);g.drawImage(f,x,y,w,h);g.restore();
}
// scene 2: past the dead fleet, into the deep, towards the moon
function sc_sceneWatch(t){
  sc_skyDraw(t,1.5);sc_glow(505,78,190);sc_pic(IM.in_moon,505,78,0.56);
  const W2=[[3,330,58,0.55,-4],[4,420,196,0.6,-6],[2,128,62,0.85,-9],[1,560,212,0.9,-12],[0,70,182,0.95,-7]];
  for(const [n,x,y,s,v] of W2){g.save();if(s<0.7)g.globalAlpha*=0.6;sc_pic(IM['in_wreck'+n],x+v*t,y+Math.sin(t*0.6+n*2)*4,s,Math.sin(t*0.25+n*1.7)*0.09);g.restore();}
  sc_cloudsDraw(-60-t*4,-90+t*6,34);
  const u=sc_smooth(t/6.5),x=190+u*215,y=232-u*118+Math.sin(t*1.7)*3;
  sc_glow(x-70*(1-u*0.6),y+30*(1-u*0.6),70*(1-u*0.6));
  sc_shipDraw('ship2',x,y,1-u*0.66,t,[0.2,0.66]);
}
// scene 3: the dream takes flesh, its eyes open and it burns a world
const sc_SOCK3=[[93,145,0],[171,141,4],[201,179,2]];
function sc_sceneDream(t){
  sc_skyDraw(t,0.6);sc_glow(138,116,210);sc_pic(IM.in_world,138+t*0.8,118,0.92);
  const FIRE=2.9,hit=Math.max(0,Math.min(1,(t-FIRE)*4)),cx=470-sc_smooth(t/5)*30+(hit?Math.sin(t*47)*1.5:0),cy=146+Math.sin(t*1.1)*5,im=IM.in_gaze,S3=0.92;
  sc_cloudsDraw(-40-t*5,-105+t*8,24);
  sc_glow(cx-60,cy,180);sc_pic(im,cx,cy,S3);
  const iw=(im&&im.width)||380,ih=(im&&im.height)||312;
  const eyes=sc_SOCK3.map(([sx,sy,n],i)=>{const x=cx+(sx-iw/2)*S3,y=cy+(sy-ih/2)*S3,on=t>0.7+i*0.45,e=IM['e2_y'+n+(on?'_1':'_0')];
    sc_pic(e,x,y,0.95);const p=IRIS['eye'+n+'_1'],ir=e&&e.width&&p?[p[0][0]-e.width/2,p[0][1]-e.height/2]:[0,0];return {x:x+ir[0]*0.95,y:y+ir[1]*0.95,i};});
  const AIM=[[96,96],[150,158],[182,100]];
  for(const e of eyes){const [ax,ay]=AIM[e.i],start=FIRE-1+e.i*0.22,warn=(t-start)/1;if(warn<=0)continue;
    const dx=ax-e.x,dy=ay-e.y,len=Math.hypot(dx,dy),full=warn>=1,L=len*(full?1:sc_smooth(warn)),ux=dx/len,uy=dy/len;
    const line=(w,col,l)=>{g.strokeStyle=col;g.lineWidth=w;g.beginPath();g.moveTo(e.x,e.y);g.lineTo(e.x+ux*l,e.y+uy*l);g.stroke();};
    if(!full)line(1+warn*1.5,'rgba(255,60,50,0.75)',L);
    else{const fl=Math.sin(t*40+e.i*2);line(9+fl*2,'rgba(255,36,44,0.45)',len);line(5+fl,'#ff3a30',len);line(2,'#fff2e0',len);
      sc_glow(ax,ay,30+fl*5);g.fillStyle='#ffd27a';for(let k=0;k<9;k++){const q=(t*1.7+k*0.311+e.i*0.13)%1,an=k*2.4+e.i;g.fillRect((ax+Math.cos(an)*q*34)|0,(ay+Math.sin(an)*q*34+q*q*14)|0,q<0.5?3:2,q<0.5?3:2);}}
    g.fillStyle='#ffe8d8';g.fillRect(e.x-2,e.y-2,4,4);}
  g.fillStyle='#ff8a3a';for(let k=0;k<40;k++){const q=(t*0.12+k*0.137)%1;g.fillRect(((k*97)%640+Math.sin(t+k)*8)|0,(290-q*300)|0,2,2);}
}
// scene 4: the last ship charges
function sc_sceneCharge(t){
  sc_skyDraw(t,30);sc_glow(545,70,160);sc_pic(IM.in_moon,545-t*3,70,0.42);
  const far=IM.in_cloudB,near=IM.in_cloudA,loop=(im,speed,y,a)=>{if(!im||!im.width)return;const off=(t*speed)%(im.width*2);g.save();g.globalAlpha*=a;
    for(let k=0;k<3;k++){const x=k*im.width-off;if(k%2){g.save();g.translate(x+im.width,y);g.scale(-1,1);g.drawImage(im,0,0);g.restore();}else g.drawImage(im,x,y);}g.restore();};
  loop(far,90,188,0.8);
  g.fillStyle='rgba(255,170,100,0.55)';for(let k=0;k<26;k++){const v=380+(k*53)%420,x=700-((t*v+k*191)%860),y=14+(k*67)%240;g.fillRect(x|0,y,18+(k%5)*9,k%4?1:2);}
  const u=sc_smooth(t/1.4),x=-200+u*520+Math.max(0,t-1.4)*7,y=140+Math.sin(t*3.1)*3+Math.sin(t*41)*0.8;
  sc_glow(x-160,y-50,110);sc_shipDraw('ship4',x,y,0.92,t,[0.25,0.33]);
  loop(near,210,262,1);
}
