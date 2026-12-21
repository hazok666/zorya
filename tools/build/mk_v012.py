# v012: Brood Sac births Wretches, ~3.5 min sector + boss, two checkpoints, sector card
import re,pathlib
R=pathlib.Path(__file__).resolve().parents[2]
s=(R/'src/src_v011.html').read_text()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:90],s.count(a));s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1 and s.count(b)==1,('MISSING',a,b)
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
rep("const GAME_VERSION='v011';","const GAME_VERSION='v012';")

# ---------- level: part A, checkpoint 90, part B, checkpoint 180, boss ----------
cut("const CHECK_T=40;","let TIM=[];",r"""const CHECKS=[90,180],BOSS_WARN=182,LEVEL_END=185;
const OFF=()=>136;
const Y=f=>HOME+OFF()*f;
const eggAt=(f,d)=>at(d||0,()=>spawn('egg',Y(f)));
const maws=(...fs)=>fs.forEach((f,i)=>at(i*0.5,()=>spawn('spitter',Y(f))));
const sacs=(...fs)=>fs.forEach((f,i)=>at(i*0.8,()=>spawn('grub',Y(f))));
const snake=(n,amp,dy,step)=>{for(let i=0;i<n;i++)at(i*0.42,()=>spawn('drifter',HOME+(dy||0),{amp,ph:i*(step||0)}));};
// a column of Shrouds with one opening (slot 0..4, top to bottom)
function wall(gap){for(let k=0;k<5;k++)if(k!==gap)spawn('drifter',HOME+(k-2)*55,{amp:0.01});}
function checkpoint(n){S.check=n;pop(W/2,60,'CHECKPOINT','#2ad4c8',1.6);say('check');spawn('egg',HOME);}
const LEVEL=[
 // ---- part A: meet the brood ----
 {t:3.5,f:()=>line('mite',HOME,5,0.35)},
 {t:7,f:()=>{snake(4,93);eggAt(0.5,2.2);}},
 {t:11.5,f:()=>{line('mite',Y(-0.85),3,0.35);at(0.2,()=>line('mite',Y(0.85),3,0.35));eggAt(0,0.9);}},
 {t:16,f:()=>maws(-0.55,0.55)},
 {t:21,f:()=>vee('mite',HOME,7)},
 {t:27,f:()=>{sacs(0);at(2.2,()=>line('mite',Y(-0.75),4,0.3));}},
 {t:35,f:()=>{eggAt(-0.6);snake(5,60,0,1);}},
 {t:41,f:()=>maws(0,-0.8,0.8)},
 {t:48,f:()=>{for(let k=0;k<3;k++)at(k*1.2,()=>line('mite',Y((k-1)*0.6),5,0.22));eggAt(-0.4,3.6);}},
 {t:55,f:()=>sacs(-0.55,0.55)},
 {t:63,f:()=>{snake(4,106,0,0.5);at(1.0,()=>maws(-0.7,0.7));}},
 {t:70,f:()=>{eggAt(0);at(1.0,()=>wall(2));}},
 {t:75,f:()=>{vee('mite',HOME-30,7);at(1.4,()=>vee('mite',HOME+30,7));eggAt(0,3.2);}},
 {t:82,f:()=>{sacs(0);at(1.5,()=>maws(-0.75,0.75));}},
 {t:CHECKS[0],f:()=>checkpoint(1)},
 // ---- part B: the swarm thickens ----
 {t:93,f:()=>{line('mite',Y(-0.6),5,0.25);at(0.7,()=>line('mite',Y(0.6),5,0.25));}},
 {t:98,f:()=>{wall(1);at(2.6,()=>wall(3));}},
 {t:105,f:()=>{maws(-0.6,0,0.6);at(2.0,()=>line('mite',HOME,6,0.28));}},
 {t:112,f:()=>{snake(5,100,-30,0.6);at(1.5,()=>snake(5,60,40,0.9));eggAt(0.6,3);}},
 {t:119,f:()=>{sacs(-0.6,0.6);at(3,()=>vee('mite',HOME,7));}},
 {t:128,f:()=>{eggAt(-0.5);for(let k=0;k<4;k++)at(1+k*1.3,()=>line('mite',Y(k%2?0.7:-0.7),4,0.22));}},
 {t:136,f:()=>{wall(0);at(2.2,()=>maws(-0.4,0.8));}},
 {t:143,f:()=>{sacs(0);at(1.0,()=>snake(4,110,0,1.6));}},
 {t:151,f:()=>{eggAt(0.3);vee('mite',Y(-0.55),7);at(1.6,()=>vee('mite',Y(0.55),7));at(3.6,()=>vee('mite',HOME,7));}},
 {t:159,f:()=>{maws(-0.8,0.8);at(1.4,()=>wall(2));}},
 {t:166,f:()=>{sacs(-0.55,0.55);eggAt(0,2);at(3.5,()=>maws(0));}},
 {t:CHECKS[1],f:()=>checkpoint(2)},
 {t:BOSS_WARN,f:()=>{S.warn=3.0;playMusic(null);SFX.warn();}},
 {t:LEVEL_END,f:()=>spawnBoss()}
];
""")

# ---------- checkpoints ----------
rep("function newRun(fromCheckpoint){","function newRun(fromCheckpoint){\n  const ck=fromCheckpoint|0;")
rep("lt:fromCheckpoint?CHECK_T:0","lt:ck?CHECKS[ck-1]:0")
rep("check:!!fromCheckpoint","check:ck")
rep("card:fromCheckpoint?0:3.2","card:ck?0:CARD_T")

# ---------- Brood Sac births Wretches ----------
rep("function kill(e,byDroid){","""function release(e){for(const vy of[-170,-65,65,170]){spawn('mite',e.y,{x:e.x,vx:-10,vy,born:1,g:0.3});S.births=(S.births||0)+1;}}
function kill(e,byDroid){""")
rep("if(e.type==='egg')S.ups.push(","if(e.type==='grub')release(e);\n  if(e.type==='egg')S.ups.push(")
rep("else{e.x+=e.vx*DT;if(e.type==='egg')e.y=e.y0+Math.sin(e.t*3)*8;}",
    "else{e.x+=e.vx*DT;if(e.type==='egg')e.y=e.y0+Math.sin(e.t*3)*8;\n      if(e.born){e.vx=Math.max(-TY.mite.v,e.vx-170*DT);e.y=cl(e.y+e.vy*DT,HOME-OFF(),HOME+OFF());e.vy*=0.955;}}\n    if(e.g>0){e.g-=DT;continue;}")
rep("for(const e of S.en){if(e.x>sh.x&&","for(const e of S.en){if(!(e.g>0)&&e.x>sh.x&&")

# ---------- progress bar with two checkpoint ticks ----------
rep("g.fillStyle='#ffd25a';g.fillRect((W*CHECK_T/LEVEL_END)|0,15,2,2);","g.fillStyle='#ffd25a';for(const c of CHECKS)g.fillRect((W*c/LEVEL_END)|0,15,2,2);")

# ---------- sector card with the log line ----------
cut("  if(S.card>0){","  if(S.warn>0&&","""  if(S.card>0){const a=cl(Math.min(S.card*1.5,(CARD_T-S.card)*3),0,1);g.globalAlpha=a*0.55;g.fillStyle='#0a0820';g.fillRect(0,36,W,100);g.globalAlpha=a;
    neon('SECTOR 1',W/2,66,24,'#2ad4c8');T('THE SUNSET SEA',W/2,84,'#ffd25a',11,'center');
    T('ZORYA LOG, FINAL ENTRY: THE WATCH HAS FAILED.',W/2,103,'#ecebff',9,'center');
    T('THE SLEEPER DREAMS, AND ITS DREAMS HAVE TEETH.',W/2,115,'#ecebff',9,'center');
    T('ONE SHIP REMAINS.',W/2,127,'#ecebff',9,'center');g.globalAlpha=1;}
""")
rep("const DT=1/60;","const DT=1/60,CARD_T=6.5;")
rep("bossNow(){S.lt=63.9;S.ev=LEVEL.findIndex(e=>e.t>=63.9);","bossNow(){S.lt=BOSS_WARN-0.1;S.ev=LEVEL.findIndex(e=>e.t>=S.lt);")
(R/'src/src_v012.html').write_text(s)

# ---------- build: art and logo come from the current build / src ----------
prev=(R/'index.html').read_text()
art=re.search(r'const ART=(\{.*?\});',prev,re.S).group(1)
b=s.replace('__ART__',art).replace('__ZORYA__',(R/'src/logo_z.txt').read_text()).replace('__GUARD__',(R/'src/logo_g.txt').read_text())
(R/'index.html').write_text(b);print('ok',len(b))
