// ================= story intro (after start) and hidden level menu =================
// DEV: the level menu is for the web build only. Set to false for an iOS build.
const DEV=true;
const STORY=['BEFORE THE STARS, SOMETHING SLEPT BETWEEN THEM.','THE ZORYA WERE SET TO WATCH IT. THEY FORGOT WHY.',
  'NOW IT DREAMS. ITS DREAMS TAKE FLESH, AND BURN WORLDS.','YOU FLY HALCYON, THE LAST SHIP. KILL EACH HERALD. DO NOT LET IT WAKE.'];
function startStory(){BGX=0;S=null;M.page=0;go('story');playMusic('title');}
const typed=i=>Math.min(STORY[i].length,(M.t*30)|0);
function storyNext(){if(M.page<STORY.length-1){M.page++;M.t=0;beep(900,0.03,'square',0.02);}else newRun(0,1);}
function storyTap(){if(M.t<0.25)return;if(IN.tx>780&&IN.ty<80){newRun(0,1);return;}if(typed(M.page)<STORY[M.page].length){M.t=99;return;}storyNext();}
function storyStep(){M.t+=DT;BGX+=40*DT;if(M.t>=90){M.wait=(M.wait||0)+DT;if(M.wait>3){M.wait=0;storyNext();}}else{M.wait=0;if(M.t>STORY[M.page].length/30+2.8)storyNext();}}
function drawStory(){const i=M.page,t=Math.min(M.t,9),a=Math.min(1,(M.t>=90?1:t)*1.6);
  g.fillStyle='#05030e';g.fillRect(0,0,W,H);g.globalAlpha=a;
  if(i===0){g.drawImage(STARC,0,0,640,260);const im=IM['e2_y0_0'];if(im&&im.width){g.globalAlpha=a*0.5;g.drawImage(im,320-156,150-126,312,252);}}
  else if(i===1){drawWorld1(0);spr(A.ship,120+Math.min(M.t,9)*26,120);}
  else if(i===2){emberSky();drawSky2();g.fillStyle='rgba(8,2,12,0.45)';g.fillRect(0,0,W,H);const b=IM.e2_body,x=470-Math.min(M.t,9)*14;if(b&&b.width){g.drawImage(b,x-40,70,b.width*0.65,b.height*0.65);
    SOCK.forEach(([sx,sy],n)=>{const e=IM['e2_y'+GEYE[n]+'_'+(M.t>0.8+n*0.3?1:0)];if(e&&e.width)g.drawImage(e,x-40+(sx*1.3)-e.width*0.1625,70+(sy*1.3)-e.height*0.1625,e.width*0.325,e.height*0.325);});}}
  else{drawWorld1(0);const x=90+Math.min(M.t,9)*34,f=FLAME[((M.t*24)|0)%3];g.drawImage(f,x-92,128,f.width,f.height);g.drawImage(f,x-92,142,f.width,f.height);if(A.ship.width)g.drawImage(A.ship,x-95,110,A.ship.width,A.ship.height);}
  g.globalAlpha=1;}
function drawStoryText(){const W=480,H=270,i=M.page,txt=STORY[i].slice(0,M.t>=90?999:typed(i));
  g.fillStyle='rgba(4,2,12,0.82)';g.fillRect(0,H-66,W,66);
  g.font='11px Silkscreen, monospace';const lines=[''];for(const w of STORY[i].split(' ')){const l=(lines[lines.length-1]+' '+w).trim();if(g.measureText(l).width>W-70)lines.push(w);else lines[lines.length-1]=l;}
  let n=txt.length;lines.forEach((l,k)=>{T(l.slice(0,Math.max(0,n)),W/2-g.measureText(l).width/2,H-44+k*15,'#ecebff',11);g.font='11px Silkscreen, monospace';n-=l.length+1;});
  if(i===STORY.length-1)T('LEFT THUMB: FLY     RIGHT THUMB: FIRE, HOLD TO CHARGE',W/2,H-8,'#8ff3ff',8,'center');
  T('SKIP >',W-10,16,'#ffd25a',10,'right');}

// ---- hidden level menu: five quick taps on the logo ----
let LOGO_N=0,LOGO_AT=0,GOD=false;
const onLogo=()=>IN.tx>190&&IN.tx<770&&IN.ty>70&&IN.ty<340;
function logoTap(){const now=performance.now();LOGO_N=now-LOGO_AT<700?LOGO_N+1:1;LOGO_AT=now;M.t=M.mode==='title'?0:Math.max(M.t,3.6);beep(600+LOGO_N*140,0.04,'square',0.03);
  if(LOGO_N>=5){LOGO_N=0;go('dev');}}
const DEVB=[]; // [x,y,w,label,action] in 480x270 space
function devJump(sec,where){TIM=[];BGX=0;newRun(where===1?1:0,sec);S.dev=true;
  if(where===2){S.lt=BOSS_WARN-0.6;S.ev=S.LV.findIndex(e=>e.t>=S.lt);S.card=0;S.launch=0;S.scroll=1;S.ship.y=HOME;S.lvl=2;S.check=2;if(sec===2)S.dive=1;}}
['START','HALFWAY','BOSS'].forEach((n,k)=>{DEVB.push([118+k*110,74,100,n,()=>devJump(1,k)]);DEVB.push([118+k*110,132,100,k===1?'CLOUD DIVE':n,()=>devJump(2,k)]);});
DEVB.push([118,196,100,'INTRO',()=>startStory()],[228,196,100,'INVINCIBLE',()=>{GOD=!GOD;}],[338,196,100,'BACK',()=>{go('title');}]);
function devTap(){if(M.t<0.35)return;const x=IN.tx/2,y=IN.ty/2;for(const b of DEVB)if(x>=b[0]&&x<=b[0]+b[2]&&y>=b[1]&&y<=b[1]+34){beep(1320,0.05,'square',0.04);b[4]();return;}}
function drawDev(){const W=480,H=270;g.fillStyle='#08061a';g.fillRect(0,0,W,H);neon('LEVEL SELECT',W/2,44,18);
  T('SECTOR 1',24,96,'#ffd25a',10);T('SECTOR 2',24,154,'#ff8a4a',10);
  for(const b of DEVB){const on=b[3]==='INVINCIBLE'&&GOD;g.fillStyle=on?'#2ad4c8':'#3a3570';g.fillRect(b[0],b[1],b[2],34);g.fillStyle=on?'#08302c':'#1a1640';g.fillRect(b[0]+1,b[1]+1,b[2]-2,32);
    T(b[3]==='INVINCIBLE'?(GOD?'UNHURT: ON':'UNHURT: OFF'):b[3],b[0]+b[2]/2,b[1]+21,on?'#8ff3ff':'#ecebff',9,'center');}
  T('TEST MENU. RUNS FROM HERE DO NOT ENTER THE HIGH SCORES.',W/2,252,'#7d78c8',8,'center');}
