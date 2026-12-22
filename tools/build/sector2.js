// ================= Sector 2: Ember Rift =================
const LOGS={1:['ZORYA LOG, FINAL ENTRY: THE WATCH HAS FAILED.','THE SLEEPER DREAMS, AND ITS DREAMS HAVE TEETH.','ONE SHIP REMAINS.'],
  2:['ZORYA LOG: THE SUN BELOW US IS GOING OUT.','WHERE ITS DREAMS TOUCH THE PLANETS, THEY BURN.','SOMETHING DOWN THERE IS LOOKING UP.']};
const SPLR=['#ff4a3a','#c81e28','#8a0f1e','#5a0a16','#e8b0a0'];
Object.assign(TY,{watcher:{hp:3,w:30,h:28,pts:300,v:92},gnat:{hp:2,w:28,h:26,pts:150,v:140},stalker:{hp:16,w:50,h:46,pts:1500,v:70},cluster:{hp:26,w:48,h:50,pts:2500,v:30}});

// ---- art: k = world units per image pixel, a = world units per art pixel (for iris points) ----
const IRIS=__IRIS__;
const E2={watcher:{f:i=>IM['e2_w'+i],k:0.5,a:0.75,n:'watcher'},stalker:{f:i=>IM['e2_s'+i],k:1,a:1,n:'stalker'},cluster:{f:i=>IM['e2_c'+i],k:0.5,a:0.675,n:'cluster'}};
E2.gnat=E2.watcher;
const WARN_T=1.3,FIRE_T=0.7;

// ---- sky ----
let EMB=null,SKY2=null,LOW2=null;
function emberSky(){if(EMB)return EMB;
__SKY__
EMB=EMBER;SKY2=document.createElement('canvas');SKY2.width=640;SKY2.height=360;LOW2=document.createElement('canvas');LOW2.width=427;LOW2.height=240;return EMB;}
function drawSky2(){const E=emberSky(),q=SKY2.getContext('2d'),l=LOW2.getContext('2d'),dive=S?S.dive:0,t=M.t;
  q.clearRect(0,0,640,360);E.back(q,t,dive,S?S.bolt:null);
  l.imageSmoothingEnabled=true;l.imageSmoothingQuality='high';l.drawImage(SKY2,0,0,427,240);
  g.imageSmoothingEnabled=false;g.drawImage(LOW2,0,0,640,360);
  if(S&&S.boss&&S.boss.k===2){g.fillStyle='rgba(14,4,14,0.34)';g.fillRect(0,0,W,H);}}

// ---- lasers ----
// every beam starts at the iris of the frame being drawn; the aim point is locked when the warning starts
function laser(o){return{t:-o,on:false,tx:0,ty:0};}
function laserTick(L,period){L.t+=DT;if(L.t<0)return'idle';
  if(!L.on){L.on=true;L.t=0;L.tx=S.ship.x+6;L.ty=S.ship.y+2;beep(180,0.5,'sawtooth',0.012,0,760);}
  if(L.t>=WARN_T&&L.t-DT<WARN_T)beep(520,0.35,'sawtooth',0.03,0,90);
  if(L.t>=WARN_T+FIRE_T){L.on=false;L.t=-period*rnd(0.85,1.15);return'idle';}
  return L.t<WARN_T?'warn':'fire';}
const phaseOf=L=>!L.on?0:L.t<WARN_T?1:2;
function pushBeams(L,pts,spread){if(!L.on)return;
  pts.forEach((p,j)=>{const ty=L.ty+(pts.length>1?(j-(pts.length-1)/2)*spread:0),dx=L.tx-p[0],dy=ty-p[1];if(dx>-30)return;
    const d=Math.hypot(dx,dy),len=(p[0]+20)/(-dx/d);
    S.beams.push({ox:p[0],oy:p[1],ex:p[0]+dx/d*len,ey:p[1]+dy/d*len,fire:L.t>=WARN_T,p:Math.min(1,L.t/WARN_T),age:L.t-WARN_T,left:WARN_T+FIRE_T-L.t});});}
const lasersBusy=()=>S.en.reduce((n,e)=>n+(e.las&&e.las.on?1:0),0);
function frameOf(e){const ph=e.las?phaseOf(e.las):0;
  if(e.type==='cluster')return ph?1:0;
  if(e.type==='stalker')return ph===2?2:ph===1||e.openT>0?1:0;
  return ph===2?2:ph===1?1:((e.t*5)|0)%2;}
function eyePoints(e){const d=E2[e.type],fr=frameOf(e),im=d.f(fr),pts=IRIS[d.n+fr];if(!pts||!im||!im.width)return null;
  const x0=e.x-im.width*d.k/2,y0=e.y-im.height*d.k/2;return pts.map(p=>[x0+p[0]*d.a,y0+p[1]*d.a]);}
function beamHits(){const sh=S.ship;for(const B of S.beams){if(!B.fire||B.age<0.05||B.left<0.14)continue;
  const dx=B.ex-B.ox,dy=B.ey-B.oy,u=cl(((sh.x-B.ox)*dx+(sh.y-B.oy)*dy)/(dx*dx+dy*dy),0,1);
  if(Math.hypot(B.ox+dx*u-sh.x,B.oy+dy*u-sh.y)<4.5)shipHit(-5);}}

// ---- enemies ----
function eyeStep(e){const sh=S.ship;
  if(e.type==='gnat'){e.x+=e.vx*DT;e.y=e.y0+Math.sin(e.t*3+(e.ph||0))*(e.amp||30);return;}
  if(!e.las)e.las=laser(e.type==='cluster'?1.6:e.type==='stalker'?1.4:rnd(0.7,1.8));
  const busy=e.las.on;
  // a new warning waits its turn: at most two shooters aim at once
  const may=busy||(e.x<W-18&&e.x>sh.x+110&&lasersBusy()<2);
  if(may||e.las.t<-0.05){const was=busy;laserTick(e.las,e.type==='cluster'?3.4:e.type==='stalker'?2.2:2.6);if(was&&!e.las.on&&e.type==='stalker'){e.openT=0.8;e.shots=(e.shots||0)+1;}}
  if(e.openT>0)e.openT-=DT;
  const slow=e.las.on?0.2:1;
  if(e.type==='watcher'){e.x+=e.vx*DT*slow;e.wt=(e.wt||0)+DT*slow;e.y=e.y0+Math.sin(e.wt*1.9+(e.ph||0))*(e.amp||30);}
  else if(e.type==='stalker'){const stay=(e.shots||0)<3;if(!stay||e.x>W-78)e.x+=e.vx*(stay?1:1.6)*DT*slow;
    if(stay)e.y+=cl(sh.y-e.y,-18,18)*DT*slow;e.y=cl(e.y,HOME-OFF()+10,HOME+OFF()-10);}
  else{e.x+=e.vx*DT*slow;e.wt=(e.wt||0)+DT*slow;e.y=e.y0+Math.sin(e.wt*0.9)*26;}
  const pts=eyePoints(e);if(pts)pushBeams(e.las,pts,74);}
// the armoured one can only be hurt while its lids are apart
const shut=e=>e.type==='stalker'&&frameOf(e)===0;
function eyeKill(e){const big=e.type==='cluster'||e.type==='stalker';
  if(big){boom('bl',e.x,e.y);boom('bm',e.x-20,e.y-8,0.12);boom('bm',e.x+18,e.y+8,0.22);S.stop=4;shake(0.25,4,2);}else boom('bm',e.x,e.y);
  burst(e.x,e.y,['#ff4a3a','#e8dca8','#fff'],big?12:5);splat(e.x,e.y,big?30:12,SPLR);S.light=Math.min(1,S.light+(big?0.8:0.3));SFX.boom();
  if(e.type==='cluster')for(const[oy,ph]of[[-30,0],[0,2],[30,4]])spawn('gnat',e.y+oy,{x:e.x,vx:-120,amp:18,ph});
  if(big&&e.type==='stalker')dropCap(e.x,e.y);}
function drawEye(e){const d=E2[e.type],im=d.f(frameOf(e));if(!im||!im.width)return;const w=im.width*d.k,h=im.height*d.k,x=Math.round((e.x-w/2)*RS)/RS,y=Math.round((e.y-h/2)*RS)/RS;
  g.drawImage(im,x,y,w,h);if(e.fl>0){g.globalCompositeOperation='lighter';g.globalAlpha=0.55;g.drawImage(im,x,y,w,h);g.globalAlpha=1;g.globalCompositeOperation='source-over';}}
function beamStroke(x0,y0,x1,y1,w,col){g.strokeStyle=col;g.lineWidth=w;g.beginPath();g.moveTo(x0,y0);g.lineTo(x1,y1);g.stroke();}
function beamOrb(x,y,r){for(const[k,c]of[[1,'rgba(220,20,40,0.85)'],[0.6,'#ff9060'],[0.3,'#ffffff']]){g.fillStyle=c;g.beginPath();g.arc(x,y,r*k,0,7);g.fill();}}
function drawBeams(){g.lineCap='round';for(const B of S.beams){
  if(!B.fire){const p=B.p,len=Math.pow(p,1.4),x=B.ox+(B.ex-B.ox)*len,y=B.oy+(B.ey-B.oy)*len;
    const gr=g.createLinearGradient(B.ox,B.oy,x+0.01,y);gr.addColorStop(0,'rgba(255,190,170,'+(0.8+0.2*p)+')');gr.addColorStop(1,'rgba(255,110,90,0.35)');
    beamStroke(B.ox,B.oy,x,y,2.5+p*2,'rgba(50,0,12,'+(0.35+0.25*p)+')');beamStroke(B.ox,B.oy,x,y,0.75+p,gr);beamOrb(B.ox,B.oy,1+p*3);}
  else{const k=Math.max(0.1,Math.min(1,B.age/0.08,B.left/0.18));
    for(const[w,c]of[[7,'#2a000a'],[5,'#dc1428'],[2.5,'#ff6a50'],[1,'#fff5e6']])beamStroke(B.ox,B.oy,B.ex,B.ey,w*k,c);beamOrb(B.ox,B.oy,1.5+3*k);}}}

// ---- level ----
const flock=(y,n,amp)=>{for(let i=0;i<n;i++)at(i*0.3,()=>spawn('gnat',y,{amp:amp||30,ph:i*0.7}));};
const eyes=(...fs)=>fs.forEach((f,i)=>at(i*0.7,()=>spawn('watcher',Y(f),{ph:i*2})));
const stalk=f=>spawn('stalker',Y(f));
const clus=f=>spawn('cluster',Y(f));
const LEVEL2=[
 {t:4,f:()=>eyes(-0.45,0.45)},
 {t:10,f:()=>{flock(HOME,5);eggAt(0.5,2);}},
 {t:16,f:()=>eyes(-0.7,0,0.7)},
 {t:24,f:()=>stalk(0)},
 {t:34,f:()=>{flock(Y(-0.5),4);at(1.2,()=>flock(Y(0.5),4));eggAt(0,2.4);}},
 {t:40,f:()=>clus(0)},
 {t:50,f:()=>eyes(-0.75,0.25,-0.25,0.75)},
 {t:59,f:()=>{stalk(-0.6);at(2.5,()=>stalk(0.6));eggAt(0,4);}},
 {t:70,f:()=>{clus(0.45);at(1.5,()=>eyes(-0.6));at(3,()=>flock(Y(-0.3),5));}},
 {t:80,f:()=>{eyes(-0.6,0.6,0);at(2,()=>eggAt(0.2));}},
 {t:CHECKS[0],f:()=>checkpoint(1)},
 {t:92,f:()=>{S.bolt={t:0,x:420};}},
 {t:96,f:()=>{flock(Y(-0.6),6,50);at(0.8,()=>flock(Y(0.6),6,50));}},
 {t:103,f:()=>{stalk(0);at(1,()=>eyes(-0.75,0.75));}},
 {t:113,f:()=>{clus(-0.5);at(2,()=>clus(0.5));eggAt(0,3);}},
 {t:124,f:()=>{eyes(-0.5,0.5,-0.15,0.15);at(3,()=>flock(HOME,7,70));}},
 {t:134,f:()=>{stalk(-0.65);stalk(0.65);eggAt(0,1.5);}},
 {t:146,f:()=>{clus(0);at(2.5,()=>eyes(-0.8,0.8));}},
 {t:157,f:()=>{for(let k=0;k<3;k++)at(k*1.6,()=>flock(Y((k-1)*0.65),5,26));eggAt(-0.3,3);}},
 {t:165,f:()=>{stalk(0.4);at(1,()=>eyes(-0.7,-0.2));at(4,()=>clus(-0.2));}},
 {t:CHECKS[1],f:()=>checkpoint(2)},
 {t:BOSS_WARN,f:()=>{S.warn=3.0;playMusic(null);SFX.warn();}},
 {t:LEVEL_END,f:()=>spawnGaze()}
];
const levelOf=sec=>sec===2?LEVEL2:LEVEL;
function emberStep(){S.dive=cl(S.dive+(S.lt>CHECKS[0]+1?DT/4:0),0,1);
  if(S.bolt){S.bolt.t+=DT;if(S.bolt.t>0.35)S.bolt=null;}
  else if(S.dive>0.9&&!S.boss&&Math.random()<DT/3.2)S.bolt={t:0,x:60+Math.random()*520};}

// ---- boss: many eyes in one body ----
const SOCK=[[232,356],[425,272],[437,392],[613,368],[412,496],[642,500]].map(([x,y])=>[(x-199)/5.73,(y-42)/5.73]),GEYE=[1,3,5,0,2,4];
function spawnGaze(){playMusic('boss');S.lvl=Math.max(2,S.lvl);
  S.boss={k:2,x:W+40,y:HOME-60,t:0,fl:0,dead:0,drop:4,spawnT:7,next:1.2,eyes:SOCK.map((s,i)=>({i,ty:GEYE[i],sx:s[0],sy:s[1],hp:24,fl:0,st:0,hold:0,las:null,out:false}))};}
const EW=26,EH=21;
const eyeFrame=e=>e.las&&e.las.on?(e.las.t<WARN_T?1:2):e.hold>0?1:0;
const eyePos=(B,e)=>({x:B.x+e.sx,y:B.y+e.sy});
function gazeParts(B){return B.eyes.filter(e=>!e.out&&eyeFrame(e)>0).map(e=>({kind:'eye',i:e.i,x:B.x+e.sx,y:B.y+e.sy,w:EW-2,h:EH-3,ref:e}));}
function gazeDamage(B,p,n,byDroid){const e=p.ref;if(e.out)return'block';e.hp-=n;e.fl=0.07;
  if(e.hp<=0){e.out=true;e.las=null;S.parts++;award(p.x,p.y,3000,byDroid,'EYE OUT');boom('bl',p.x,p.y);boom('bm',p.x-14,p.y+6,0.12);splat(p.x,p.y,26,SPLR);burst(p.x,p.y,['#ff4a3a','#e8dca8','#fff'],16,1.4);S.stop=6;shake(0.3,5,2);SFX.big();S.light=1;dropCap(p.x-20,p.y);
    if(B.eyes.every(q=>q.out)){B.dead=0.001;award(B.x+80,B.y+60,20000,byDroid,'THE GAZE');}}
  return true;}
function gazeStep(B){const sh=S.ship;B.t+=DT;
  if(B.dead){B.dead+=DT;if(Math.random()<0.5){if(Math.random()<0.25)boom(Math.random()<0.5?'bl':'bm',B.x+rnd(10,150),B.y+rnd(10,110));splat(B.x+rnd(20,120),B.y+rnd(20,100),4,SPLR);S.light=1;}
    if((B.dead*8|0)!==((B.dead-DT)*8|0))SFX.boom();shake(0.1,rnd(-3,3),rnd(-3,3));
    if(B.dead>2.4){for(let i=0;i<8;i++)boom('bl',B.x+rnd(10,150),B.y+rnd(10,110),i*0.09);burst(B.x+80,B.y+60,['#ff4a3a','#e8dca8','#8a0f1e','#fff'],48,2.2);SFX.big();S.flash=0.6;S.stop=8;S.boss=null;sectorClear();}return;}
  const alive=B.eyes.filter(e=>!e.out),rage=alive.length<=3;
  const arrive=B.x>W-199;B.x+=cl((W-200+Math.sin(B.t*0.5)*(rage?46:24))-B.x,-70*DT,70*DT);
  const ty=cl(HOME-62+Math.sin(B.t*(rage?0.95:0.6))*70,34,206);B.y+=cl(ty-B.y,-48*DT,48*DT);
  // wake one eye after another, in random order
  B.next-=DT;const active=alive.filter(e=>e.las&&e.las.on).length;
  if(B.next<=0&&!arrive&&active<(rage?3:2)){const idle=alive.filter(e=>!(e.las&&e.las.on)&&e.hold<=0);
    if(idle.length){const e=idle[(Math.random()*idle.length)|0];e.las=laser(0);laserTick(e.las,9);B.next=rage?0.7:1.15;}}
  for(const e of alive){e.fl=Math.max(0,e.fl-DT);if(e.hold>0)e.hold-=DT;
    if(e.las&&e.las.on){laserTick(e.las,9);if(!e.las.on){e.hold=1.2;continue;}
      const fr=eyeFrame(e),pts=IRIS['eye'+e.ty+'_'+fr];if(!pts)continue;const p=eyePos(B,e);
      let list=pts.map(q=>[p.x-EW/2+q[0]*0.5,p.y-EH/2+q[1]*0.5]);let spread=0;
      if(e.ty===3){list=[list[0],list[0],list[0]];spread=70;}                         // the insect eye fires a fan
      if(e.ty===4){list=[[p.x-EW/2+15.5*0.5,p.y-EH/2+21*0.5],[p.x-EW/2+26*0.5,p.y-EH/2+21*0.5]];spread=60;}  // twin pupils, twin beams
      pushBeams(e.las,list,spread);}}
  B.spawnT-=DT;if(B.spawnT<=0&&!arrive){B.spawnT=rage?7:10;const y=cl(B.y+62,70,300);flock(y,3,36);}
  B.drop-=DT;if(B.drop<=0){B.drop=7;dropCap(430,rnd(80,260));}
  // damage: shots pass over the hide and only bite open eyes, the armour behind stops them
  const parts=gazeParts(B),d=S.droid;
  for(const s of S.shots){if(s.dead)continue;for(const p of parts)if(hit({x:s.x,y:s.y,w:6,h:3},p)){s.dead=true;gazeDamage(B,p,s.dmg||1,false);boom('sp',s.x,s.y);SFX.hit();break;}
    if(!s.dead&&s.x>B.x+112&&s.y>B.y+12&&s.y<B.y+112){s.dead=true;burst(s.x,s.y,['#8a8fa8'],2,0.5);}}
  if(d.st!=='att')for(const p of parts)if(!d.hit.has('eye'+p.i)&&hit({x:d.x,y:d.y,w:14,h:14},p)){d.hit.add('eye'+p.i);gazeDamage(B,p,12,true);S.stop=3;}
  if(Math.hypot((sh.x-(B.x+66))/62,(sh.y-(B.y+62))/52)<1)shipHit(-6);}
function drawGaze(B){const body=IM.e2_body;if(!body||!body.width)return;const bx=Math.round(B.x*RS)/RS,by=Math.round(B.y*RS)/RS;
  g.drawImage(body,bx,by,body.width/2,body.height/2);
  for(const e of B.eyes){const x=bx+e.sx,y=by+e.sy;
    if(e.out){g.fillStyle='#1a040c';g.beginPath();g.ellipse(x,y,9,7,0,0,7);g.fill();g.fillStyle='#7a0f1c';for(let k=0;k<5;k++)g.fillRect((x-7+k*3.3)|0,(y+2+((k*7+(M.t*9|0))%9))|0,1,3);continue;}
    const im=IM['e2_y'+e.ty+'_'+eyeFrame(e)];if(!im.width)continue;const j=e.las&&e.las.on&&e.las.t<WARN_T?((B.t*30|0)&1):0;
    g.drawImage(im,x-EW/2+j,y-EH/2,EW,EH);
    if(e.fl>0){g.globalAlpha=0.55;g.globalCompositeOperation='lighter';g.drawImage(im,x-EW/2+j,y-EH/2,EW,EH);g.globalCompositeOperation='source-over';g.globalAlpha=1;}}
  const tot=B.eyes.reduce((s,e)=>s+Math.max(0,e.hp),0);g.fillStyle='#2a0c14';g.fillRect(200,H-11,240,5);g.fillStyle='#ff4a3a';g.fillRect(200,H-11,(240*tot/144)|0,5);
  T('THE GAZE',200,H-15,'#ff6a50',10);}
// start another sector, carrying ship, weapons and score along
function nextSector(){const k={score:S.score,lives:S.lives,wep:S.wep,lvl:S.lvl,ext:S.ext,bestChain:S.bestChain};TIM=[];newRun(0,2);Object.assign(S,k);}
