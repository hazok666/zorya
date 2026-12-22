// Ember Rift sky: painted-cel look. Flat colour bands, big shapes, few colours (not photo detail)
const EMBER=(()=>{
const W=640,H=360,BAY=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5].map(v=>v/16-0.47);
let seed=7;const R=()=>(seed=(seed*48271)%2147483647)/2147483647;
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c;};
const gl_c=mk(W,H),gl=gl_c.getContext('webgl',{antialias:false,preserveDrawingBuffer:true});
const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))console.error(gl.getShaderInfoLog(o));return o;};
const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}'));
gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,`precision highp float;uniform float t;
float b2(vec2 a){a=floor(a);return fract(a.x*.5+a.y*a.y*.75);}float b4(vec2 a){return b2(a*.5)*.25+b2(a);}
float h(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,v=0.;for(int i=0;i<5;i++){v+=a*n(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.52;}return v;}
vec3 ramp(float x){vec3 c=mix(vec3(.16,.01,.02),vec3(.58,.06,.02),smoothstep(0.,.3,x));c=mix(c,vec3(.95,.30,.03),smoothstep(.3,.56,x));c=mix(c,vec3(1.,.66,.12),smoothstep(.56,.78,x));return mix(c,vec3(1.,.95,.72),smoothstep(.78,1.,x));}
void main(){vec2 f=vec2(gl_FragCoord.x,360.-gl_FragCoord.y);vec2 uv=f/360.;float dz=b4(f);float y=uv.y;
  float sk=y*5.+dz*.55;vec3 col=sk<1.?vec3(.055,.025,.055):sk<2.?vec3(.10,.03,.065):sk<3.?vec3(.17,.04,.07):sk<3.6?vec3(.30,.06,.07):sk<4.2?vec3(.52,.11,.07):vec3(.74,.21,.07);
  vec2 q=uv+vec2(t*.006,0.);float nb=fbm(q*vec2(1.6,3.6)+vec2(fbm(q*2.+t*.01),0.));
  if(y<.55){if(nb+dz*.03>.60)col+=vec3(.07,.012,.012);if(nb+dz*.03>.70)col+=vec3(.07,.02,.008);}
  float st=h(floor(f/2.));if(st>.996&&y<.45)col=vec3(1.,.72,.55)*(.55+.45*step(.998,st))*(.8+.2*sin(t*2.+st*900.));
  vec2 c=vec2(1.22,.34);float R=.265*(1.+.008*sin(t*.9));vec2 d=uv-c;float r=length(d);vec2 dir=d/max(r,.001);
  float o=(r-R)/R;
  if(o<.75&&o+dz*.10<.75)col=mix(col,vec3(.66,.14,.05),.35);
  if(o<.42&&o+dz*.08<.42)col=mix(col,vec3(.86,.25,.05),.45);
  float tg=fbm(dir*4.+vec2(r*7.-t*.45,-r*6.+t*.2));float reach=.02+.13*pow(tg,2.6);
  if(r<R+reach)col=vec3(.98,.42,.06);
  if(r<R+reach*.45)col=vec3(1.,.72,.20);
  if(r<R){float z=sqrt(1.-r*r/(R*R));vec2 sq=d/R/(.55+.45*z)*1.5+vec2(t*.03,0.);
    vec2 wa=vec2(fbm(sq*1.3+t*.05),fbm(sq*1.3+vec2(3.,8.)-t*.04))-.5;float m=n(sq*1.7+wa*2.6)*.65+n(sq*3.9+wa*3.)*.35;
    m+=(dz)*.035;
    col=m<.36?vec3(.55,.07,.05):m<.50?vec3(.80,.17,.04):m<.64?vec3(.96,.36,.04):m<.76?vec3(1.,.58,.10):vec3(1.,.80,.28);
    float rim=r/R+dz*.025;if(rim>.86)col=max(col,vec3(1.,.55,.10));if(rim>.94)col=vec3(1.,.82,.34);if(rim>.975)col=vec3(1.,.95,.70);}
  gl_FragColor=vec4(col,1.);}`));
gl.linkProgram(pr);gl.useProgram(pr);
const vb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,vb);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
const ap=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(ap);gl.vertexAttribPointer(ap,2,gl.FLOAT,false,0,0);
const ut=gl.getUniformLocation(pr,'t');let last=-9;

// value noise that wraps horizontally
const P=new Float32Array(256*256);for(let i=0;i<P.length;i++)P[i]=R();
function vn(x,y,per){const xi=Math.floor(x),yi=Math.floor(y),fx=x-xi,fy=y-yi,u=fx*fx*(3-2*fx),v=fy*fy*(3-2*fy);
  const a=(i,j)=>P[((j&255)<<8)|((((i%per)+per)%per)&255)];
  return (a(xi,yi)*(1-u)+a(xi+1,yi)*u)*(1-v)+(a(xi,yi+1)*(1-u)+a(xi+1,yi+1)*u)*v;}
// one cloud deck: heaps of round puffs in four flat tones, crisp scalloped tops, soft stepped edge
function deck(o){const w=o.w,h=o.h,tone=new Uint8Array(w*h),al=new Float32Array(w*h),puffs=[];
  for(let k=0;k<o.heaps;k++){const hx=(k+R()*0.8)*w/o.heaps,top=o.top+R()*o.vary,big=o.size*(0.6+R()*0.8);
    for(let i=0;i<o.per;i++){const a=R()*Math.PI,rr=Math.pow(R(),0.6),r=big*(0.30+0.34*(1-rr)+R()*0.14);
      puffs.push({x:hx+Math.cos(a)*rr*big*1.6,y:top+big-Math.sin(a)*rr*big*0.9+R()*big*0.45,r});}}
  puffs.sort((a,b)=>a.y-b.y);
  for(const p of puffs){const r=p.r;for(let y=Math.max(0,(p.y-r*1.3)|0);y<Math.min(h,p.y+r*1.3);y++)for(let x=(p.x-r*1.3)|0;x<p.x+r*1.3;x++){
    const dx=(x-p.x)/r,dy=(y-p.y)/r,q=Math.hypot(dx,dy),a=Math.min(1,Math.max(0,(1.14-q)*o.soft));if(a<=0)continue;
    const i=y*w+((x%w)+w)%w;al[i]=Math.max(al[i],a);if(a<0.6)continue;
    const l=-dy*0.92+dx*0.30;if(q>0.66&&l>0.62)tone[i]=3;else if(q>0.42&&l>0.30)tone[i]=2;else if(l>-0.20)tone[i]=1;else tone[i]=0;}}
  const c=mk(w,h),q=c.getContext('2d'),im=q.createImageData(w,h),d=im.data;
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=y*w+x,wob=Math.sin(x*6.283*5/w)*9+Math.sin(x*6.283*13/w+2)*6+Math.abs(Math.sin(x*3.14159*31/w))*-7,fill=y>o.top+o.vary+o.size*1.5+wob;let a=al[i];if(fill)a=1;if(a<=0.01)continue;
    const t=BAY[((y&3)<<2)|(x&3)],low=(y-wob-o.top-o.vary*0.6-o.size*0.9)/(o.size*0.8)+t*0.5;
    let k=tone[i];if(low>0)k=Math.max(0,k-1);if(low>1||fill&&al[i]<0.6)k=0;
    const j=i*4,col=o.cols[k];d[j]=col[0];d[j+1]=col[1];d[j+2]=col[2];
    d[j+3]=Math.min(1,Math.max(0,Math.round(a*o.alpha*3+t*0.6)/3))*255;}
  q.putImageData(im,0,0);return c;}
const DECKS=[
 {y:204,v:-5,  c:deck({w:900, h:160,heaps:34,per:14,size:17,top:8, vary:18,soft:5,alpha:1,cols:[[104,26,32],[138,36,32],[188,60,30],[240,112,38]]})},
 {y:240,v:9,   c:deck({w:1100,h:130,heaps:20,per:16,size:30,top:6, vary:30,soft:4,alpha:1,cols:[[60,13,30],[86,19,31],[140,34,30],[222,82,32]]})},
 {y:292,v:-34, c:deck({w:1300,h:90, heaps:16,per:16,size:36,top:5, vary:26,soft:3,alpha:1,cols:[[22,6,19],[36,9,24],[70,16,28],[160,46,32]]})}];
// thin see-through wisps that pass in front of the action
const WISP={y:262,v:-70,c:deck({w:1500,h:110,heaps:4,per:10,size:30,top:10,vary:30,soft:1.2,alpha:0.33,cols:[[120,30,30],[150,44,34],[200,74,42],[255,140,70]]})};
function strip(g,L,t){const w=L.c.width,x=-(((-L.v*t)%w)+w)%w;for(let k=x;k<W;k+=w)g.drawImage(L.c,Math.round(k),L.y+Math.round(Math.sin(t*0.25+L.y)*3));}
const EMB=Array.from({length:45},()=>({x:R()*W,y:R()*H,v:14+R()*46,u:8+R()*16,p:R()*6.3,s:R()<0.12?2:1}));
return{
 back(g,t){if(Math.abs(t-last)>=0.05){last=t;gl.viewport(0,0,W,H);gl.uniform1f(ut,t);gl.drawArrays(gl.TRIANGLES,0,3);}g.imageSmoothingEnabled=false;g.drawImage(gl_c,0,0);for(const L of DECKS)strip(g,L,t);},
 front(g,t){strip(g,WISP,t);for(const e of EMB){const x=((e.x-e.v*t+Math.sin(t*1.3+e.p)*9)%W+W)%W,y=((e.y-e.u*t)%H+H)%H;g.fillStyle=Math.sin(t*5+e.p)>0?'#ffd95a':'#ff6a1f';g.fillRect(x|0,y|0,e.s,e.s);}}
};})();
