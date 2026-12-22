# v019: calmer headings (white Silkscreen), and a 3D pixel title for each sector's name; fonts built in
import re,base64,pathlib
R=pathlib.Path(__file__).resolve().parents[2]
s=(R/'src/src_v018.html').read_text()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,('MISSING',a[:90],s.count(a));s=s.replace(a,b)
rep("const GAME_VERSION='v018';","const GAME_VERSION='v019';")
def face(f,fam,w):
    return "@font-face{font-family:'%s';font-weight:%s;src:url(data:font/woff2;base64,%s) format('woff2')}"%(fam,w,base64.b64encode((R/'art/fonts'/f).read_bytes()).decode())
css=face('silkscreen-latin-400-normal.woff2','Silkscreen',400)+face('silkscreen-latin-700-normal.woff2','Silkscreen',700)+face('russo-one-latin-400-normal.woff2','Russo One',400)
rep('<link rel="preconnect" href="https://fonts.googleapis.com">\n','')
s,n=re.subn(r'<link href="https://fonts\.googleapis\.com/css2[^>]*>','<style>'+css+'</style>',s);assert n==1
# ---- headings: white, bold, thin dark rim ----
i=s.index("function neon(");j=s.index("const pad=n=>",i)
s=s[:i]+"""function neon(s,x,y,size){g.font=`700 ${size}px Silkscreen, monospace`;g.textAlign='center';g.textBaseline='alphabetic';g.lineJoin='round';
  g.lineWidth=3;g.strokeStyle='#120a28';g.strokeText(s,x,y);g.fillStyle='#ffffff';g.fillText(s,x,y);}
// ---- sector names: extruded pixel lettering, one colour set per sector ----
const SECTORS={1:{name:'SUNSET SEA',top:'#fff6c8',mid:'#ffd25a',low:'#ff7a3c',shine:'#ffffff',under:'#b8327a',side:'#5c1d66',rim:'#140822'}};
const T3={};
function title3d(n){if(T3[n])return T3[n];if(!document.fonts.check("40px 'Russo One'")){document.fonts.load("40px 'Russo One'");return null;}
  const S_=SECTORS[n],fs=52,depth=20,pad2=4,probe=document.createElement('canvas').getContext('2d');probe.font=fs+"px 'Russo One'";
  const tw=Math.ceil(probe.measureText(S_.name).width)+S_.name.length*2,fh=Math.round(fs*0.74),W_=tw+pad2*2,H_=fh+depth+pad2*2,cx=W_/2;
  const m0=document.createElement('canvas');m0.width=W_;m0.height=fh;const q0=m0.getContext('2d');q0.font=fs+"px 'Russo One'";q0.letterSpacing='2px';q0.textAlign='center';q0.fillText(S_.name,cx,fh-1);
  // lean the letters back: the top of the word is narrower than its foot
  const m1=document.createElement('canvas');m1.width=W_;m1.height=fh;const q1=m1.getContext('2d');for(let y=0;y<fh;y++){const k=0.86+0.14*y/fh;q1.drawImage(m0,0,y,W_,1,cx-cx*k,y,W_*k,1);}
  const d=q1.getImageData(0,0,W_,fh).data,on=(x,y)=>x>=0&&y>=0&&x<W_&&y<fh&&d[(y*W_+x)*4+3]>115;
  const c=document.createElement('canvas');c.width=W_;c.height=H_;const q=c.getContext('2d'),px=new Array(W_*H_).fill(null),put=(x,y,col)=>{if(x>=0&&y>=0&&x<W_&&y<H_)px[y*W_+x]=col;};
  // sides first, far end to near: they run down and in toward one vanishing point
  for(let k=depth;k>0;k--)for(let y=0;y<fh;y++)for(let x=0;x<W_;x++){if(!on(x,y))continue;const nx=Math.round(cx+(x-cx)*(1-k*0.0042)),col=!on(x,y+1)?(k>depth*0.6?S_.side:S_.under):S_.side;put(nx,y+pad2+k,col);put(nx+1,y+pad2+k,col);}
  for(let y=0;y<fh;y++){const t=y/fh;for(let x=0;x<W_;x++){if(!on(x,y))continue;let col=t<0.34?S_.top:t<0.66?S_.mid:S_.low;
    if(y===Math.round(fh*0.42)||y===Math.round(fh*0.52))col=S_.shine;if(Math.abs(t-0.34)<0.03&&(x+y)&1)col=S_.mid;if(Math.abs(t-0.66)<0.03&&(x+y)&1)col=S_.low;
    if(!on(x,y-1)||!on(x-1,y))col=S_.shine;put(x,y+pad2,col);}}
  for(let y=0;y<H_;y++)for(let x=0;x<W_;x++){let col=px[y*W_+x];if(!col){if(px[y*W_+x-1]||px[y*W_+x+1]||(y>0&&px[(y-1)*W_+x])||(y<H_-1&&px[(y+1)*W_+x]))col=S_.rim;else continue;}q.fillStyle=col;q.fillRect(x,y,1,1);}
  return T3[n]=c;}
"""+s[j:]
# ---- sector card ----
i=s.index("    neon('SECTOR 1',W/2,66,24,'#2ad4c8');");j=s.index("  if(S.warn>0&&",i)
s=s[:i]+"""    neon('SECTOR 1',W/2,70,14);
    {const c=title3d(1);if(c){const sm=g.imageSmoothingEnabled;g.imageSmoothingEnabled=false;const rise=Math.round((1-cl((CARD_T-S.card)*2.2,0,1))*14);g.drawImage(c,Math.round(W/2-c.width/2),76+rise);g.imageSmoothingEnabled=sm;}}
    T('ZORYA LOG, FINAL ENTRY: THE WATCH HAS FAILED.',W/2,176,'#ecebff',9,'center');
    T('THE SLEEPER DREAMS, AND ITS DREAMS HAVE TEETH.',W/2,188,'#ecebff',9,'center');
    T('ONE SHIP REMAINS.',W/2,200,'#ecebff',9,'center');g.globalAlpha=1;}
"""+s[j:]
rep("g.globalAlpha=a*0.55;g.fillStyle='#0a0820';g.fillRect(0,36,W,100);","g.globalAlpha=a*0.55;g.fillStyle='#0a0820';g.fillRect(0,48,W,164);")
# ---- the other big headings ----
rep("neon('WARNING',W/2,168,34,'#ff4fa0');","neon('WARNING',W/2,163,18);")
for a,b in (("neon('HIGH SCORES',W/2,52,20,'#2ad4c8')","neon('HIGH SCORES',W/2,52,13)"),("neon('NEW HI-SCORE!',W/2,66,20,'#ffd25a')","neon('NEW HI-SCORE!',W/2,66,13)"),
    ("neon('SECTOR CLEAR',W/2,(S.say?100:74),24,'#2ad4c8')","neon('SECTOR CLEAR',W/2,(S.say?100:74),14)"),("neon('CONTINUE?',W/2,100,24,'#ff4fa0')","neon('CONTINUE?',W/2,100,14)")):rep(a,b)
# the real pixel font is wider than the fallback: keep the life icons clear of the score
rep("g.drawImage(A.ship,174+i*16,5,15,5);","g.drawImage(A.ship,181+i*14,5,13,5);")
(R/'src/src_v019.html').write_text(s)
html=(R/'index.html').read_text()
art=re.search(r'const ART=(\{.*?\});',html,re.S).group(1)
out=s.replace('__ART__',art).replace('__ZORYA__',(R/'src/logo_z.txt').read_text()).replace('__GUARD__',(R/'src/logo_g.txt').read_text())
(R/'index.html').write_text(out);print('ok',len(out))
