# v023: health bar (three hits per ship), refilled by hitting and killing enemies
import re,pathlib
R=pathlib.Path(__file__).resolve().parents[2]
s=(R/'src/src_v022.html').read_text()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:90],s.count(a));s=s.replace(a,b)
rep("const GAME_VERSION='v022';","const GAME_VERSION='v023';")
# tuning in one place
rep("function shipHit(dx){const sh=S.ship;if(sh.inv>0||(S.dev&&GOD))return;S.lives--;S.hits++;S.lvl=Math.max(S.boss?2:1,S.lvl-1);S.chain=0;sh.inv=2.2;S.flash=0.3;S.stop=6;",
"""const HIT_COST=34,HEAL_DMG=0.3,HEAL_KILL=4,HEAL_BIG=12,HEAL_PART=25;
function heal(n){if(!S||S.hp>=100)return;S.hp=Math.min(100,S.hp+n);S.healFx=0.25;}
function shipHit(dx){const sh=S.ship;if(sh.inv>0||(S.dev&&GOD))return;S.hits++;S.chain=0;S.hp-=HIT_COST;
  if(S.hp>0){sh.inv=1.5;S.flash=0.15;S.stop=4;shake(0.22,dx||-4,2);burst(sh.x,sh.y,['#ff4fa0','#fff',ORG],8);SFX.ouch();buzz(40);return;}
  S.hp=100;S.lives--;S.lvl=Math.max(S.boss?2:1,S.lvl-1);sh.inv=2.2;S.flash=0.3;S.stop=6;""")
rep("pop(sh.x+24,sh.y-10,'-1 LV','#ff4fa0');","pop(sh.x+24,sh.y-10,'SHIP LOST','#ff4fa0');")
rep("S={sec,","S={hp:100,healFx:0,sec,")
rep("if(S.chainT>0){S.chainT-=DT;","if(S.healFx>0)S.healFx-=DT;\n  if(S.chainT>0){S.chainT-=DT;")
# refill: every point of damage you deal, and a bonus per kill
rep("function kill(e,byDroid){const T=TY[e.type];award(e.x,e.y,T.pts,byDroid);e.dead=true;\n",
    "function kill(e,byDroid){const T=TY[e.type];award(e.x,e.y,T.pts,byDroid);e.dead=true;heal(T.pts>=1500?HEAL_BIG:HEAL_KILL);\n")
rep("continue;}e.hp-=s.dmg||1;e.fl=0.06;","continue;}e.hp-=s.dmg||1;heal((s.dmg||1)*HEAL_DMG);e.fl=0.06;")
rep("d.hit.add(e);e.hp-=shut(e)?0:8;","d.hit.add(e);e.hp-=shut(e)?0:8;heal(shut(e)?0:8*HEAL_DMG);")
rep("e.hp-=dps*DT;e.fl=0.03;","e.hp-=dps*DT;heal(dps*DT*HEAL_DMG);e.fl=0.03;")
rep("p.ref.hp-=n;p.ref.fl=0.06;if(p.ref.hp<=0){S.parts++;","p.ref.hp-=n;heal(n*HEAL_DMG);p.ref.fl=0.06;if(p.ref.hp<=0){heal(HEAL_PART);S.parts++;")
rep("n=Math.min(n,22-B.soak);B.soak+=n;B.hp-=n;","n=Math.min(n,22-B.soak);B.soak+=n;B.hp-=n;heal(n*HEAL_DMG);")
rep("const e=p.ref;if(e.out)return'block';e.hp-=n;e.fl=0.07;\n  if(e.hp<=0){e.out=true;",
    "const e=p.ref;if(e.out)return'block';e.hp-=n;heal(n*HEAL_DMG);e.fl=0.07;\n  if(e.hp<=0){heal(HEAL_PART);e.out=true;")
# HUD bar, plus a small one under the ship while damaged
rep("  // pause\n","""  const hc=S.healFx>0?'#b8ffb0':S.hp>67?'#4ade6a':S.hp>34?'#ffd25a':(((M.t*6)|0)%2?'#ff4a3a':'#a01828');
  T('HP',400,11,'#ff8a9a');g.fillStyle='#22284a';g.fillRect(414,5,42,5);g.fillStyle=hc;g.fillRect(414,5,Math.round(42*S.hp/100),5);
  // pause
""")
rep("  // charge glow at the muzzle, then the blast itself\n","""  if(S.hp<100){g.fillStyle='rgba(8,6,22,0.7)';g.fillRect((sh.x-15)|0,(sh.y+18)|0,30,3);g.fillStyle=S.healFx>0?'#b8ffb0':S.hp>67?'#4ade6a':S.hp>34?'#ffd25a':'#ff4a3a';g.fillRect((sh.x-14)|0,(sh.y+19)|0,Math.round(28*S.hp/100),1);}
  // charge glow at the muzzle, then the blast itself
""")
(R/'src/src_v023.html').write_text(s)
html=(R/'index.html').read_text()
art=re.search(r'const ART=(\{.*?\});',html,re.S).group(1)
out=s.replace('__ART__',art).replace('__ZORYA__',(R/'src/logo_z.txt').read_text()).replace('__GUARD__',(R/'src/logo_g.txt').read_text())
(R/'index.html').write_text(out);print('ok',len(out))
