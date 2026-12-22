# v021: Sector 2, Ember Rift (tools/build/sector2.js), played after sector 1 or started from the title
import re,base64,pathlib,json,io
import numpy as np
from PIL import Image
R=pathlib.Path(__file__).resolve().parents[2]
s=(R/'src/src_v020.html').read_text()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:90],s.count(a));s=s.replace(a,b)
rep("const GAME_VERSION='v020';","const GAME_VERSION='v021';")
# ---- sky module from tools/art/ember_sky.js, made lazy and able to dive ----
sky=(R/'tools/art/ember_sky.js').read_text()
def srep(a,b):
    global sky
    assert sky.count(a)==1,('SKY',a);sky=sky.replace(a,b)
srep("back(g,t){if(Math.abs(t-last)>=0.05){last=t;gl.viewport(0,0,W,H);gl.uniform1f(ut,t);gl.drawArrays(gl.TRIANGLES,0,3);}g.imageSmoothingEnabled=false;g.drawImage(gl_c,0,0);for(const L of DECKS)strip(g,L,t);},",
"""back(g,t,dive,bolt){dive=dive||0;if(Math.abs(t-last)>=0.05){last=t;gl.viewport(0,0,W,H);gl.uniform1f(ut,t);gl.drawArrays(gl.TRIANGLES,0,3);}g.imageSmoothingEnabled=false;if(dive>0)g.drawImage(gl_c,0,0);g.drawImage(gl_c,0,Math.round(dive*46));
   if(dive>0){g.fillStyle='rgba(20,4,26,'+0.58*dive+')';g.fillRect(0,0,W,H);}
   if(bolt){let x=bolt.x,y=0,k=Math.floor(bolt.x*7)+3;g.fillStyle='rgba(255,60,40,'+0.28*(1-bolt.t/0.35)+')';g.fillRect(0,0,W,H);
     if(((bolt.t*30)|0)%3!==1){g.lineCap='butt';const pts=[[x,0]];while(y<250){k=(k*48271)%2147483647;x+=(k%41)-20;y+=14+(k%17);pts.push([x,y]);}
       for(const[w,c]of[[7,'rgba(200,20,40,0.5)'],[3,'#ff5a3a'],[1,'#ffe8d0']]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.stroke();}}}
   DECKS.forEach((L,i)=>strip(g,L,t,-Math.round(dive*[34,26,8][i])));
   if(dive>0){g.save();g.translate(0,0);g.scale(1,-1);const L=DECKS[2],w=L.c.width,x=-(((t*46)%w)+w)%w,yy=-(Math.round(-150+dive*190));for(let p=x;p<W;p+=w)g.drawImage(L.c,Math.round(p),yy-L.c.height+4);g.restore();}},""")
srep("function strip(g,L,t){","function strip(g,L,t,dy){")
srep("Math.round(L.y+Math.round(Math.sin(t*0.25+L.y)*3))" if "Math.round(L.y+Math.round" in sky else "L.y+Math.round(Math.sin(t*0.25+L.y)*3)","L.y+(dy||0)+Math.round(Math.sin(t*0.25+L.y)*3)")
iris=json.loads((R/'art/r5/iris.json').read_text())
code=(R/'tools/build/sector2.js').read_text().replace('__IRIS__',json.dumps(iris,separators=(',',':'))).replace('__SKY__',sky)
rep("// ================= boss: the Husk =================",code+"// ================= boss: the Husk =================")
rep("const T3={};","SECTORS[2]={name:'EMBER RIFT',top:'#fff2c0',mid:'#ff9a2a',low:'#e0301e',shine:'#ffffff',under:'#8a1030',side:'#4a0a24',rim:'#14040c'};\nconst T3={};")
# ---- state and flow ----
rep("function coin(){beep(1320,0.05,'square',0.05);beep(1760,0.09,'square',0.05,80);newRun();}",
    "function coin(sec){beep(1320,0.05,'square',0.05);beep(1760,0.09,'square',0.05,80);newRun(0,sec);}")
rep("if(M.mode==='title'||M.mode==='scores'){coin();return;}","if(M.mode==='title'||M.mode==='scores'){coin(IN.tx<250&&IN.ty>450?2:1);IN.tx=999;return;}")
rep("if(M.mode==='clear'&&M.t>2.5){afterRun();return;}","if(M.mode==='clear'&&M.t>2.5){if(S.sec===1)nextSector();else afterRun();return;}")
rep("  if(ui(e))return;e.preventDefault();au();","  if(ui(e))return;e.preventDefault();au();IN.tx=(e.clientX-ox)/scale;IN.ty=(e.clientY-oy)/scale;")
rep("function newRun(fromCheckpoint){\n  const ck=fromCheckpoint|0;","function newRun(fromCheckpoint,sector){\n  const ck=fromCheckpoint|0,sec=sector===2?2:1,two=sec===2;")
rep("S={t:0,lt:ck?CHECKS[ck-1]:0,","S={sec,LV:levelOf(sec),beams:[],dive:two&&ck>0?1:0,bolt:null,t:0,lt:ck?CHECKS[ck-1]:0,")
rep("ship:{x:80,y:fromCheckpoint?HOME:GY+6,","ship:{x:80,y:fromCheckpoint||two?HOME:GY+6,")
rep("launch:fromCheckpoint?0:1,scroll:fromCheckpoint?1:0,","launch:fromCheckpoint||two?0:1,scroll:fromCheckpoint||two?1:0,")
rep("S.ev=LEVEL.findIndex(e=>e.t>=S.lt);if(S.ev<0)S.ev=LEVEL.length;\n  go('play');","S.ev=S.LV.findIndex(e=>e.t>=S.lt);if(S.ev<0)S.ev=S.LV.length;\n  if(two)emberSky();\n  go('play');")
rep("while(S.ev<LEVEL.length&&S.lt>=LEVEL[S.ev].t){LEVEL[S.ev].f();S.ev++;}","while(S.ev<S.LV.length&&S.lt>=S.LV[S.ev].t){S.LV[S.ev].f();S.ev++;}\n  S.beams=[];if(S.sec===2)emberStep();")
rep("S.lt=BOSS_WARN-0.1;S.ev=LEVEL.findIndex(e=>e.t>=S.lt);","S.lt=BOSS_WARN-0.1;S.ev=S.LV.findIndex(e=>e.t>=S.lt);")
rep("const ck=S.check;newRun(ck);S.score=0;say('cont');","const ck=S.check;newRun(ck,S.sec);S.score=0;say('cont');")
rep("closeMenu();TIM=[];newRun(false);","closeMenu();TIM=[];newRun(false,S?S.sec:1);")
# ---- enemies ----
rep("  for(const e of S.en){e.t+=DT;e.fl=Math.max(0,e.fl-DT);\n    if(e.type==='drifter')","  for(const e of S.en){e.t+=DT;e.fl=Math.max(0,e.fl-DT);\n    if(E2[e.type])eyeStep(e);\n    else if(e.type==='drifter')")
rep("if(!s.dead&&hit({x:s.x,y:s.y,w:6,h:3},e)){s.dead=true;e.hp-=","if(!s.dead&&hit({x:s.x,y:s.y,w:6,h:3},e)){s.dead=true;if(shut(e)){burst(s.x,s.y,['#8a8fa8'],2,0.5);continue;}e.hp-=")
rep("d.hit.add(e);e.hp-=8;","d.hit.add(e);e.hp-=shut(e)?0:8;")
rep("function kill(e,byDroid){const T=TY[e.type];award(e.x,e.y,T.pts,byDroid);e.dead=true;\n","function kill(e,byDroid){const T=TY[e.type];award(e.x,e.y,T.pts,byDroid);e.dead=true;\n  if(E2[e.type]){eyeKill(e);return;}\n")
rep("for(const e of S.en){if(!(e.g>0)&&e.x>sh.x","for(const e of S.en){if(!(e.g>0)&&!shut(e)&&e.x>sh.x")
rep("  if(S.boss)bossStep(S.boss);","  if(S.boss){if(S.boss.k===2)gazeStep(S.boss);else bossStep(S.boss);}\n  if(M.mode==='play')beamHits();")
rep("function splat(x,y,n){for(","function splat(x,y,n,cols){cols=cols||SPLC;for(")
rep("c:SPLC[i%SPLC.length]});}}","c:cols[i%cols.length]});}}")
rep("    if(p.y>=gy&&!p.done){","    if(S.sec===1&&p.y>=gy&&!p.done){")
rep("S.spl=S.spl.filter(p=>!p.done&&p.x>-10&&p.x<W+10);","S.spl=S.spl.filter(p=>!p.done&&p.x>-10&&p.x<W+10&&p.y<H+10);")
# ---- boss dispatch ----
rep("function bossParts(B){const out=[];","function bossParts(B){if(B.k===2)return gazeParts(B);const out=[];")
rep("function bossDamage(B,p,n,byDroid){","function bossDamage(B,p,n,byDroid){if(B.k===2)return gazeDamage(B,p,n,byDroid);")
rep("if(p.kind==='arm'||(p.kind==='core'&&B.open))bossDamage(","if(p.kind==='arm'||p.kind==='eye'||(p.kind==='core'&&B.open))bossDamage(")
rep("function drawBoss(B){\n","function drawBoss(B){\n  if(B.k===2){drawGaze(B);return;}\n")
# ---- drawing ----
rep("function drawBG(){\n  const cam=S?S.cam:0,sc=S?S.scroll:1;","function drawBG(){\n  if(S&&S.sec===2){drawSky2();return;}\n  const cam=S?S.cam:0,sc=S?S.scroll:1;")
rep("g.globalAlpha=0.45*(1-alt*0.8);","g.globalAlpha=S.sec===2?0:0.45*(1-alt*0.8);")
rep("for(const b of S.deb){g.fillStyle=b.c;","for(const b of S.sec===2?[]:S.deb){g.fillStyle=b.c;")
rep("  for(const e of S.en){\n    const k=e.type==='mite'","  for(const e of S.en){\n    if(E2[e.type]){drawEye(e);continue;}\n    const k=e.type==='mite'")
rep("  drawFG(S.cam);\n","  if(S.sec===1)drawFG(S.cam);\n")
rep("  // enemy bullets: lime orbs,","  drawBeams();if(S.sec===2)EMB.front(g,M.t);\n  // enemy bullets: lime orbs,")
# ---- card, clear screen, title ----
rep("neon('SECTOR 1',W/2,70,16);","neon('SECTOR '+S.sec,W/2,70,16);")
rep("{const c=title3d(1);","{const c=title3d(S.sec);")
i=s.index("    T('ZORYA LOG, FINAL ENTRY");j=s.index("g.globalAlpha=1;}",i)
s=s[:i]+"    LOGS[S.sec].forEach((l,n)=>T(l,W/2,176+n*12,'#ecebff',9,'center'));"+s[j:]
rep("['CLAWS BROKEN',S.parts+' / 2']","[S.sec===2?'EYES PUT OUT':'CLAWS BROKEN',S.parts+(S.sec===2?' / 6':' / 2')]")
rep("T('TAP TO CONTINUE',W/2,214,'#fff',10,'center');","T(S.sec===1?'TAP FOR SECTOR 2':'TAP TO CONTINUE',W/2,214,'#fff',10,'center');")
rep("  stxt('HI  '+pad(SCORES[0].s),SW/2,SH*0.90,'#ffd25a',16);","  stxt('SECTOR 2 >',112,SH*0.91,'#ff8a4a',16);\n  stxt('HI  '+pad(SCORES[0].s),SW/2,SH*0.90,'#ffd25a',16);")
rep("$('ver').textContent='ZORYA '+GAME_VERSION+' · sector 1: the Sunset Sea';","$('ver').textContent='ZORYA '+GAME_VERSION;")
(R/'src/src_v021.html').write_text(s)
# ---- art ----
def enc(a):
    o=io.BytesIO();Image.fromarray(a).save(o,'PNG');return 'data:image/png;base64,'+base64.b64encode(o.getvalue()).decode()
load=lambda n:np.asarray(Image.open(R/f'art/r5/{n}.png').convert('RGBA'))
def epx(a):
    q=np.pad(a,((1,1),(1,1),(0,0)));E=q[1:-1,1:-1];U=q[:-2,1:-1];Dn=q[2:,1:-1];Lf=q[1:-1,:-2];Rt=q[1:-1,2:]
    eq=lambda u,v:(u==v).all(2);o=np.repeat(np.repeat(a,2,0),2,1).copy()
    for dy,dx,u,v,nu,nv in ((0,0,Lf,U,Dn,Rt),(0,1,U,Rt,Lf,Dn),(1,0,Dn,Lf,Rt,U),(1,1,Rt,Dn,U,Lf)):
        m=eq(u,v)&~eq(u,nu)&~eq(v,nv);o[dy::2,dx::2][m]=u[m]
    return o
def big(n,k):
    a=load(n);return np.asarray(Image.fromarray(epx(a)).resize((round(a.shape[1]*k),round(a.shape[0]*k)),Image.NEAREST))
html=(R/'index.html').read_text()
art=json.loads(re.search(r'const ART=(\{.*?\});',html,re.S).group(1))
for i in range(3):art[f'e2_w{i}']=enc(big(f'watcher{i}',1.5));art[f'e2_s{i}']=enc(load(f'stalker{i}'))
for i in range(2):art[f'e2_c{i}']=enc(big(f'cluster{i}',1.35))
art['e2_body']=enc(epx(load('body')))
for t in range(6):
    for st in range(3):art[f'e2_y{t}_{st}']=enc(load(f'eye{t}_{st}'))
out=s.replace('__ART__',json.dumps(art,separators=(',',':'))).replace('__ZORYA__',(R/'src/logo_z.txt').read_text()).replace('__GUARD__',(R/'src/logo_g.txt').read_text())
(R/'index.html').write_text(out);print('ok',len(out))
