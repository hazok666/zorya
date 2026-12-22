// preview of the Ember Rift look. Every beam starts at the iris point of the frame being drawn (art/r5/iris.json)
const A={};for(const k in SRC){A[k]=new Image();A[k].src=SRC[k];}
const b=document.createElement('canvas');b.width=640;b.height=360;const g=b.getContext('2d'),c=document.getElementById('c'),q=c.getContext('2d');
let boss=false,SHIP={x:150,y:240},PX=3;
// background only: shrink the sky so one pixel covers PX screen pixels, sprites stay sharp
const low=document.createElement('canvas'),lq=low.getContext('2d');
function sky(){const w=Math.round(1280/PX),h=Math.round(720/PX);if(low.width!==w){low.width=w;low.height=h;}lq.imageSmoothingEnabled=true;lq.imageSmoothingQuality='high';lq.clearRect(0,0,w,h);lq.drawImage(b,0,0,w,h);q.imageSmoothingEnabled=false;q.drawImage(low,0,0,1280,720);}
c.onclick=e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;if(x>0.75&&y<0.12)PX=PX===4?2:PX+1;else boss=!boss;};
const put=(n,x,y,s=1)=>{const im=A[n];if(im.width)q.drawImage(im,Math.round(x),Math.round(y),im.width*s,im.height*s);};
// one shooter: idle, then warns (dashed), then fires. Aim is locked at warning start, origin follows the iris
function phase(t,per,off){const u=((t+off)%per);const w=per-2.1,f=per-0.8;return{fire:u>f,warn:u>w&&u<=f,p:(u-w)/(f-w),age:u-f,left:per-u,t0:t-u+w};}
const shipY=t=>240+Math.sin(t*1.6)*90;
function beams(list,name,x,y,s,ph){const pts=IRIS[name];if(!pts)return;
  pts.forEach(([ix,iy],j)=>{const ox=Math.round(x)+ix*s,oy=Math.round(y)+iy*s,tx=220,ty=shipY(ph.t0)+40+(pts.length>1?(j-1)*150:0),k=(0-ox)/(tx-ox),ex=0,ey=oy+(ty-oy)*k;
    list.push({ox,oy,ex,ey,fire:ph.fire,warn:ph.warn,p:ph.p,age:ph.age,left:ph.left});});}
// warning: a faint thin beam creeps out from the iris and shows the direction. Then it snaps to full width, and thins away
function stroke(x0,y0,x1,y1,w,col){q.strokeStyle=col;q.lineWidth=w;q.beginPath();q.moveTo(x0,y0);q.lineTo(x1,y1);q.stroke();}
function orb(x,y,r){for(const [k,col] of [[1,'rgba(220,20,40,.85)'],[0.6,'#ff9060'],[0.3,'#ffffff']]){q.fillStyle=col;q.beginPath();q.arc(x,y,r*k,0,7);q.fill();}}
function drawBeams(list){q.lineCap='round';for(const B of list){
  if(B.warn){const p=B.p,len=Math.pow(p,1.4),x=B.ox+(B.ex-B.ox)*len,y=B.oy+(B.ey-B.oy)*len;
    const gr=q.createLinearGradient(B.ox,B.oy,x,y);gr.addColorStop(0,'rgba(255,190,170,'+(0.8+0.2*p)+')');gr.addColorStop(1,'rgba(255,110,90,0.35)');
    stroke(B.ox,B.oy,x,y,5+p*4,'rgba(50,0,12,'+(0.35+0.25*p)+')');stroke(B.ox,B.oy,x,y,1.5+p*2,gr);
    orb(B.ox,B.oy,2+p*6);}
  if(B.fire){const k=Math.min(1,B.age/0.08,B.left/0.18);
    for(const [w,col] of [[14,'#2a000a'],[10,'#dc1428'],[5,'#ff6a50'],[2,'#fff5e6']])stroke(B.ox,B.oy,B.ex,B.ey,Math.max(1,w*k),col);
    orb(B.ox,B.oy,3+6*k);}}}
const SOCK=[[232,356],[425,272],[437,392],[613,368],[412,496],[642,500]],EYES=[1,3,5,0,2,4];
function draw(t){EMBER.back(g,t);sky();
  SHIP={x:150,y:shipY(t)};const list=[];
  if(!boss){
    [[800,130,0],[940,310,1.9]].forEach(([x,y0,off])=>{const y=y0+Math.sin(t*2+off)*24,ph=phase(t,4.2,off),n=ph.fire?'watcher2':ph.warn?'watcher1':'watcher'+((t*5|0)%2);put(n,x-12,y-12);beams(list,n,x-12,y-12,1.5,ph);});
    {const x=1070,y=180+Math.sin(t*1.3)*30,ph=phase(t,5,2.7),n=ph.fire?'stalker2':ph.warn?'stalker1':'stalker0';put(n,x,y,2);beams(list,n,x,y,2,ph);}
    {const x=1080,y=410+Math.sin(t)*36,ph=phase(t,6,4.4),n=ph.fire||ph.warn?'cluster1':'cluster0';put(n,x-20,y-30);beams(list,n,x-20,y-30,1.35,ph);}
  }else{
    const bx=870+Math.sin(t*0.6)*40,by=200+Math.sin(t*1.1)*60;put('body',bx,by);
    SOCK.forEach(([sx,sy],i)=>{const ph=phase(t,5.4,i*0.9),st=ph.fire?2:ph.warn?1:((t+i*1.7)%6<0.5?0:1),n='eye'+EYES[i]+'_'+st,im=A[n];
      const x=Math.round(bx+(sx-199)/5.73*2-im.width/2),y=Math.round(by+(sy-42)/5.73*2-im.height/2);put(n,x,y);beams(list,n,x,y,1,ph);});
  }
  q.fillStyle='#ff5a1f';q.fillRect(90,SHIP.y+33,60,4);q.fillRect(98,SHIP.y+49,52,4);q.fillStyle='#ffc850';q.fillRect(114,SHIP.y+35,36,3);put('ship',150,SHIP.y);
  drawBeams(list);
  g.clearRect(0,0,640,360);EMBER.front(g,t);sky();
  q.font='20px sans-serif';q.fillStyle='rgba(255,230,210,.85)';q.fillText(boss?'Tap: enemies':'Tap: boss',16,30);q.fillText('Pixel size '+PX+' (tap here)',1060,30);}
window.__draw=draw;window.__boss=v=>{boss=v;return 1};window.__px=v=>{PX=v;return 1};
if(!window.__still){const loop=ms=>{draw(ms/1000);requestAnimationFrame(loop)};requestAnimationFrame(loop);}
