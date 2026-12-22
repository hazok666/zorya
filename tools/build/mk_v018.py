# v018: boss fight with varied attacks, power-ups during it, double shot as the floor
import re,json,pathlib
R=pathlib.Path(__file__).resolve().parents[2]
s=(R/'src/src_v017.html').read_text()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:90],s.count(a));s=s.replace(a,b)
rep("const GAME_VERSION='v017';","const GAME_VERSION='v018';")
# never fewer than two barrels against the boss
rep("S.lvl=Math.max(1,S.lvl-1);","S.lvl=Math.max(S.boss?2:1,S.lvl-1);")
rep("function spawnBoss(){playMusic('boss');","function spawnBoss(){playMusic('boss');S.lvl=Math.max(2,S.lvl);")
rep("t:0,ph:0,hp:220,","t:0,ph:0,hp:160,mode:'enter',mt:0,last:'',ty:HOME,drop:4,shot:0,")
rep("mx=220+110;","mx=160+110;")
# weapon capsules: on a timer, and one from each broken limb
rep("S.parts++;award(p.x,p.y,3000,byDroid,'CLAW BREAK');","S.parts++;award(p.x,p.y,3000,byDroid,'CLAW BREAK');dropCap(p.x+30,p.y);")
# ---- movement and attacks ----
i=s.index("  // enter, then hover");j=s.index("  // damage\n  const parts=bossParts(B),d=S.droid;")
BRAIN=r"""  // the Husk picks its attacks: stalk you, ram you, loose its brood or spit
  const armsLeft=B.arms.filter(a=>a.hp>0).length;B.ph=armsLeft?0:1;B.mt+=DT;
  const to=(v,t,sp)=>v+cl(t-v,-sp*DT,sp*DT),set=m=>{B.mode=m;B.mt=0;B.shot=0;};
  const attack=()=>{const all=['lunge','brood','spit'].filter(m=>m!==B.last);const m=all[(Math.random()*all.length)|0];B.last=m;set(m==='lunge'?'aim':m);if(m==='lunge')SFX.launch();};
  if(B.mode==='enter'){B.x=to(B.x,W-190,62);if(B.x<=W-189)set('hover');}
  else if(B.mode==='hover'){B.x=to(B.x,W-190+Math.sin(B.t*0.8)*34,50);B.y=to(B.y,cl(sh.y+Math.sin(B.t*1.7)*54,96,262),B.ph?78:55);
    if(B.mt>(B.ph?2.2:3.4))attack();}
  else if(B.mode==='aim'){B.x=to(B.x,W-160,80);B.y=to(B.y,cl(sh.y,96,262),130);shake(0.05,rnd(-1,1),0);if(B.mt>(B.ph?0.7:0.95))set('dash');}
  else if(B.mode==='dash'){B.x=to(B.x,136,B.ph?400:330);if(B.x<=137&&B.mt>0.3)set('back');}
  else if(B.mode==='back'){B.x=to(B.x,W-190,170);B.y=to(B.y,HOME,45);if(B.x>=W-191)set('hover');}
  else if(B.mode==='brood'){B.x=to(B.x,W-150,70);B.y=to(B.y,HOME-6+Math.sin(B.t*2)*60,70);
    if(B.mt>0.5+B.shot*0.8&&B.shot<(B.ph?3:2)){B.shot++;for(const[oy,vy]of[[-18,-120],[14,120]])spawn('mite',B.y+oy,{x:B.x-6,vx:-60,vy,born:1,g:0.3});SFX.boom();}
    if(B.mt>3)set('hover');}
  else if(B.mode==='spit'){B.x=to(B.x,W-185,60);B.y=to(B.y,HOME-6+Math.sin(B.t*1.3)*70,60);
    if(B.mt>0.45+B.shot*(B.ph?0.26:0.34)&&B.shot<(B.ph?8:6)){B.shot++;const mx=B.x-44,my=B.y-44,a=Math.atan2(sh.y-my,sh.x-mx)+rnd(-0.09,0.09);S.eb.push({x:mx,y:my,vx:Math.cos(a)*138,vy:Math.sin(a)*138,w:5,h:5});}
    if(B.mt>3.2)set('hover');}
  const ramming=B.mode==='aim'||B.mode==='dash'||B.mode==='back';
  // the chest opens on its own rhythm, never while ramming
  B.cyc+=DT;const per=B.ph?2.4:3.0,openT=B.ph?1.5:1.7;const cp=B.cyc%per;const cn=Math.floor(B.cyc/per);const fresh=cn!==B.cn;if(fresh){B.cn=cn;B.soak=0;}
  const was=B.open;B.open=!ramming&&B.mode!=='enter'&&cp<openT&&B.soak<22?1:0;
  if(B.open&&!was&&B.mode==='hover'){const a0=Math.atan2(sh.y-B.y,sh.x-(B.x-34)),n=B.ph?5:3;
    for(let i=0;i<n;i++){const a=a0+(i-(n-1)/2)*0.26;S.eb.push({x:B.x-48,y:B.y,vx:Math.cos(a)*104,vy:Math.sin(a)*104,w:5,h:5});}}
  // limbs fire while it stalks
  B.arms.forEach((a,i)=>{if(a.hp<=0||B.mode!=='hover')return;a.fire-=DT;if(a.fire<=0){a.fire=2.8;
    for(const v of[-0.22,0,0.22])S.eb.push({x:B.x-120,y:B.y+a.dy,vx:-110*Math.cos(v),vy:110*Math.sin(v)+(i?12:-12),w:5,h:5});}});
  B.drop-=DT;if(B.drop<=0){B.drop=7;dropCap(430,rnd(80,260));}
"""
s=s[:i]+BRAIN+s[j:]
rep("function bossStep(B){","function dropCap(x,y){S.ups.push({x,y,w:12,h:12,t:0,k0:(Math.random()*4)|0});}\nfunction bossStep(B){")
# wings beat hard and the body shudders as it winds up a ram
rep("w=B.t*(B.ph?7:4.2),","w=B.t*(B.mode==='aim'||B.mode==='dash'?15:B.ph?7:4.2),")
rep("jx=warn?((B.t*30|0)&1)*2-1:0;","jx=warn||B.mode==='aim'?((B.t*30|0)&1)*(B.mode==='aim'?4:2)-(B.mode==='aim'?2:1):0;")
(R/'src/src_v018.html').write_text(s)
html=(R/'index.html').read_text()
art=re.search(r'const ART=(\{.*?\});',html,re.S).group(1)
out=s.replace('__ART__',art).replace('__ZORYA__',(R/'src/logo_z.txt').read_text()).replace('__GUARD__',(R/'src/logo_g.txt').read_text())
(R/'index.html').write_text(out);print('ok',len(out))
