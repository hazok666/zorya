// Ember Rift sky: burning dying sun (WebGL) + baked cloud decks with soft dithered edges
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
void main(){vec2 f=vec2(gl_FragCoord.x,360.-gl_FragCoord.y);vec2 uv=f/360.;
  float y=uv.y;vec3 col=mix(vec3(.028,.016,.030),vec3(.10,.022,.035),smoothstep(0.,.55,y));col=mix(col,vec3(.62,.15,.05),smoothstep(.45,.82,y));
  vec2 q=uv+vec2(t*.006,0.);vec2 w=vec2(fbm(q*2.+t*.012),fbm(q*2.+vec2(5.,1.)-t*.01))-.5;
  float neb=smoothstep(.45,.85,fbm(q*2.6+w*2.2));float dust=smoothstep(.50,.78,fbm(q*4.3-w*1.7+vec2(9.,2.)));
  col+=vec3(.30,.055,.03)*neb*(1.-smoothstep(.55,.8,y));col*=1.-dust*.55*(1.-smoothstep(.4,.7,y));
  float st=h(floor(f));if(st>.9965)col+=vec3(1.,.75,.6)*(st-.9965)*230.*(1.-smoothstep(.2,.65,y))*(.7+.3*sin(t*2.+st*900.));
  vec2 c=vec2(1.22,.34);float R=.265*(1.+.008*sin(t*.9));vec2 d=uv-c;float r=length(d),an=atan(d.y,d.x);vec2 dir=d/max(r,.001);
  float pulse=.93+.07*sin(t*1.7)+.05*(n(vec2(t*3.,0.))-.5);
  float o=max(r-R,0.);col+=vec3(1.,.30,.05)*exp(-o*9.)*.55*pulse+vec3(.6,.07,.02)*exp(-o*3.)*.45;
  float tongue=fbm(dir*5.+vec2(r*9.-t*.55,-r*7.+t*.21));float wisp=fbm(dir*11.+w*2.+vec2(-t*.35,r*16.-t*.9));
  float reach=.015+.15*pow(tongue,2.4);float cor=smoothstep(R+reach,R-.004,r)*smoothstep(.30,.72,wisp+(R+reach*.4-r)*3.);
  if(r>R-.006)col=mix(col,ramp(.42+.55*cor+.25*(1.-o/.1)),clamp(cor*1.25,0.,1.));
  for(int i=0;i<3;i++){float fi=float(i);float a0=fi*2.3+2.0+.25*sin(t*.11+fi);vec2 pc=c+vec2(cos(a0),sin(a0))*R*.98;float pr2=.050+.028*sin(t*.23+fi*2.);
    vec2 dd=uv-pc+(vec2(fbm(uv*18.+t*.3+fi),fbm(uv*18.-t*.25))-.5)*.035;float ring=abs(length(dd)-pr2);float arc=exp(-ring*ring/.00005)*step(R,r)*smoothstep(.3,.7,fbm(dd*40.+t*.6));col=mix(col,vec3(1.,.55,.14),clamp(arc*1.3,0.,1.));}
  if(r<R){float z=sqrt(1.-r*r/(R*R));vec2 s=d/R/(.45+.55*z);vec2 sq=s*2.1+vec2(t*.025,0.);
    vec2 wa=vec2(fbm(sq*1.7+t*.05),fbm(sq*1.7+vec2(3.,8.)-t*.04))-.5;
    float m=fbm(sq*2.+wa*2.4);float gr=fbm(sq*9.+wa*3.+t*.12);float fil=pow(clamp(1.-abs(fbm(sq*3.4+wa*3.5)-.5)*4.,0.,1.),3.);
    float v=.12+m*.62+(gr-.5)*.55+fil*.34;v-=smoothstep(.50,.30,fbm(sq*1.25+vec2(11.,4.)+wa))*.0;
    float spot=smoothstep(.56,.72,fbm(sq*1.3+vec2(11.,4.)+wa*1.4));v*=1.-spot*.75;
    v+=pow(1.-z,2.2)*.75;col=ramp(clamp(v*pulse*.90,0.,1.));col+=vec3(1.,.75,.35)*smoothstep(.93,1.,r/R)*.55;}
  float dz=b4(f)*1.0;col=floor(col*22.+dz+.5)/22.;gl_FragColor=vec4(col,1.);}`));
gl.linkProgram(pr);gl.useProgram(pr);
const vb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,vb);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
const ap=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(ap);gl.vertexAttribPointer(ap,2,gl.FLOAT,false,0,0);
const ut=gl.getUniformLocation(pr,'t');let last=-9;

// value noise that wraps horizontally
const P=new Float32Array(256*256);for(let i=0;i<P.length;i++)P[i]=R();
function vn(x,y,per){const xi=Math.floor(x),yi=Math.floor(y),fx=x-xi,fy=y-yi,u=fx*fx*(3-2*fx),v=fy*fy*(3-2*fy);
  const a=(i,j)=>P[((j&255)<<8)|((((i%per)+per)%per)&255)];
  return (a(xi,yi)*(1-u)+a(xi+1,yi)*u)*(1-v)+(a(xi,yi+1)*(1-u)+a(xi+1,yi+1)*u)*v;}
// one cloud deck: heaps of lit puffs, wrapped, broken up with noise, soft dithered edge
function deck(o){const w=o.w,h=o.h,fld=new Float32Array(w*h),lit=new Float32Array(w*h),al=new Float32Array(w*h),puffs=[];
  for(let k=0;k<o.heaps;k++){const hx=(k+R()*0.8)*w/o.heaps,top=o.top+R()*o.vary,big=o.size*(0.6+R()*0.8);
    for(let i=0;i<o.per;i++){const a=R()*Math.PI,rr=Math.pow(R(),0.6),r=big*(0.16+0.34*(1-rr)+R()*0.14);
      puffs.push({x:hx+Math.cos(a)*rr*big*1.7,y:top+big-Math.sin(a)*rr*big*0.95+R()*big*0.5,r,z:R()});}}
  puffs.sort((a,b)=>a.y-b.y);
  for(const p of puffs){const r=p.r;for(let y=Math.max(0,(p.y-r*1.4)|0);y<Math.min(h,p.y+r*1.4);y++)for(let x=(p.x-r*1.4)|0;x<p.x+r*1.4;x++){
    const X=((x%w)+w)%w,n1=vn(X*64/w,y/10,64),n2=vn(X*160/w,y/4,160),dx=x-p.x+(n1-0.5)*r*0.8,dy=y-p.y+(n2-0.5)*r*0.55,q=Math.hypot(dx,dy)/r;
    const a=Math.min(1,Math.max(0,(1.12-q)*o.soft));if(a<=0)continue;const nz=Math.sqrt(Math.max(0,1-Math.min(1,q*q))),nx=dx/r,ny=dy/r;
    const l=Math.max(0,nx*0.35-ny*0.85+nz*0.30),i=y*w+X,m=a*Math.min(1,0.35+nz);
    lit[i]=lit[i]*(1-m)+l*m;al[i]=a+al[i]*(1-a);}}
  const c=mk(w,h),q=c.getContext('2d'),im=q.createImageData(w,h),d=im.data;
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=y*w+x,fill=Math.min(1,Math.max(0,(y-o.top-o.vary*0.6-o.size*0.7)/(o.size*0.7)));
    let a=Math.max(al[i],fill);if(a<=0.01)continue;
    const g=(vn(x*96/w,y/7,96)-0.5)*0.16+(vn(x*256/w,y/2.5,256)-0.5)*0.09;
    let v=Math.min(1,Math.max(0,lit[i]*(1-fill*0.45)+fill*(0.16+(vn(x*40/w,y/13,40)-0.5)*0.45)+g));v*=Math.max(0.25,1-(y-o.top)/(h-o.top)*o.shade);
    const t=BAY[((y&3)<<2)|(x&3)];v=Math.round(v*11+t)/11;
    const s=o.cols,k=Math.min(s.length-2,Math.max(0,Math.floor(v*(s.length-1)))),f=Math.min(1,Math.max(0,v*(s.length-1)-k)),j=i*4;
    for(let n=0;n<3;n++)d[j+n]=s[k][n]+(s[k+1][n]-s[k][n])*f;
    d[j+3]=Math.min(1,Math.max(0,Math.round(a*o.alpha*12+t)/12))*255;}
  q.putImageData(im,0,0);return c;}
const DECKS=[
 {y:204,v:-5,  c:deck({w:900, h:160,heaps:46,per:40,size:15,top:8, vary:18,soft:2.4,alpha:0.96,shade:0.45,cols:[[70,19,30],[112,28,32],[176,52,30],[234,98,36],[255,180,76]]})},
 {y:238,v:9,   c:deck({w:1100,h:130,heaps:30,per:64,size:25,top:6, vary:34,soft:1.8,alpha:0.95,shade:0.55,cols:[[34,8,22],[62,13,28],[124,28,28],[206,66,30],[255,156,60]]})},
 {y:288,v:-34, c:deck({w:1300,h:90, heaps:26,per:70,size:28,top:5, vary:30,soft:1.4,alpha:0.97,shade:0.45,cols:[[12,4,13],[24,7,19],[50,11,23],[108,26,28],[214,80,36]]})}];
// thin see-through wisps that pass in front of the action
const WISP={y:250,v:-70,c:deck({w:1500,h:120,heaps:4,per:30,size:30,top:10,vary:40,soft:0.55,alpha:0.30,shade:0.2,cols:[[90,24,28],[190,70,40],[255,150,80]]})};
function strip(g,L,t){const w=L.c.width,x=-(((-L.v*t)%w)+w)%w;for(let k=x;k<W;k+=w)g.drawImage(L.c,Math.round(k),L.y+Math.round(Math.sin(t*0.25+L.y)*3));}
const EMB=Array.from({length:90},()=>({x:R()*W,y:R()*H,v:14+R()*46,u:8+R()*16,p:R()*6.3,s:R()<0.12?2:1}));
return{
 back(g,t){if(Math.abs(t-last)>=0.05){last=t;gl.viewport(0,0,W,H);gl.uniform1f(ut,t);gl.drawArrays(gl.TRIANGLES,0,3);}g.imageSmoothingEnabled=false;g.drawImage(gl_c,0,0);for(const L of DECKS)strip(g,L,t);},
 front(g,t){strip(g,WISP,t);for(const e of EMB){const x=((e.x-e.v*t+Math.sin(t*1.3+e.p)*9)%W+W)%W,y=((e.y-e.u*t)%H+H)%H;g.fillStyle=Math.sin(t*5+e.p)>0?'#ffd95a':'#ff6a1f';g.fillRect(x|0,y|0,e.s,e.s);}}
};})();
