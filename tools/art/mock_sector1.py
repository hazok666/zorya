import numpy as np
from PIL import Image,ImageDraw
def shrink(path,h,cols=22):
    im=Image.open(path);a=np.asarray(im).astype(float);m=a[...,3]/255
    w=max(1,round(im.width*h/im.height))
    rgb=Image.fromarray((a[...,:3]*m[...,None]).astype(np.uint8)).resize((w,h),Image.BOX);al=Image.fromarray((m*255).astype(np.uint8)).resize((w,h),Image.BOX)
    r=np.asarray(rgb).astype(float);A=np.asarray(al).astype(float)/255
    r=np.clip(r/np.maximum(A,1e-3)[...,None],0,255).astype(np.uint8)
    q=np.asarray(Image.fromarray(r).quantize(colors=cols,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGBA')).copy()
    q[...,3]=np.where(A>0.4,255,0)
    o=q[...,3]>0;p=np.pad(o,1);edge=o&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]);q[edge,:3]=(28,14,30)
    return Image.fromarray(q)
for i in range(1,5):
    shrink(f'r3/wretch_{i}.png',int(34*Image.open(f'r3/wretch_{i}.png').height/60)).save(f'r3/wretchS_{i}.png')
    shrink(f'r3/maw_{i}.png',int(38*Image.open(f'r3/maw_{i}.png').height/52)).save(f'r3/mawS_{i}.png')
    shrink(f'r3/shroud_{i}.png',int(64*Image.open(f'r3/shroud_{i}.png').height/92)).save(f'r3/shroudS_{i}.png')
W,H=640,360
stops=[(0,(10,8,32)),(0.30,(36,18,72)),(0.50,(92,30,110)),(0.62,(170,46,120)),(0.70,(232,92,90)),(0.76,(255,160,80)),(0.80,(255,214,120)),(1.0,(255,214,120))]
B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-0.5
ys=np.arange(H)/H;ts=np.array([s[0] for s in stops]);cs=np.array([s[1] for s in stops],float)
idx=np.clip(np.searchsorted(ts,ys,side='right')-1,0,len(ts)-2)
f=(ys-ts[idx])/(ts[idx+1]-ts[idx])
F=np.clip(f[:,None]+np.tile(B,(H//4+1,W//4))[:H,:W]*0.35,0,1);F=np.round(F*3)/3
sky=(cs[idx][:,None,:]*(1-F[...,None])+cs[idx+1][:,None,:]*F[...,None]).astype(np.uint8)
scr=Image.fromarray(sky).convert('RGBA');d=ImageDraw.Draw(scr)
rng=np.random.default_rng(3)
for _ in range(90):
    x,y=int(rng.integers(0,W)),int(rng.integers(0,170));d.point((x,y),fill=(220,220,255,int(rng.integers(90,220))))
def P(f,x,y):scr.alpha_composite(Image.open(f),(x,y))
P('r3/giant_1.png',360,18);P('r3/planets_1.png',90,40);P('r3/planets_3.png',250,110);P('r3/planets_5.png',560,150);P('r3/planets_2.png',20,150)
P('r3/clouds_3.png',-20,170);P('r3/clouds_5.png',300,195);P('r3/clouds_1.png',150,140)
d.ellipse((290,262,350,322),fill=(255,226,140,255))
HZ=286
for y in range(HZ,H):
    k=(y-HZ)/(H-HZ);c=(int(20+20*k),int(60+50*k),int(90+40*k))
    d.line((0,y,W,y),fill=c+(255,))
    if y%2==0:
        w=int(14+80*k);o=int(rng.integers(-6,6));d.line((320-w+o,y,320+w+o,y),fill=(255,170,90,255))
for i,x in [(1,-10),(2,160),(3,330),(4,480)]:P(f'r3/ranges_{i}.png',x,HZ-27)
P('r3/cliffs_1.png',30,HZ-59);P('r3/cliffs_4.png',560,HZ-50);P('r3/cliffs_2.png',200,HZ-45)
sh=Image.open('r3/shore_1.png')
for x in (0,240,480):scr.alpha_composite(sh,(x,H-sh.height+6))
P('r3/spires_2.png',380,H-76);P('r3/spires_4.png',120,H-41)
P('r2/halcyon3_pop.png',80,170);P('atra_hand_f1.png',128,180)
for fn,x,y in [('r3/wretchSP_1.png',330,110),('r3/wretchSP_3.png',370,135),('r3/wretchSP_2.png',410,100),('r3/mawSP_3.png',470,200),('r3/shroudSP_1.png',250,60),('r3/sacP_1.png',540,90)]:P(fn,x,y)
for x in range(150,290,22):d.rectangle((x,186,x+8,187),fill=(200,250,255))
for (x,y) in [(440,210),(452,214),(300,150),(520,130)]:
    d.ellipse((x-2,y-2,x+3,y+3),fill=(20,30,10));d.ellipse((x-1,y-1,x+2,y+2),fill=(190,255,60));d.point((x,y),fill=(255,255,255))
cx,cy=600,240
for i in range(26):
    a=rng.uniform(-3.1,0.3);r=rng.uniform(4,22);x=int(cx+np.cos(a)*r);y=int(cy+np.sin(a)*r+r*0.3)
    col=[(190,255,60),(120,200,40),(70,120,30)][i%3];d.rectangle((x,y,x+1,y+(1 if i%2 else 2)),fill=col)
P('r2/bm_3.png',585,223)
scr.resize((1280,720),Image.NEAREST).save('r3/mock_s1b.png')
print('ok')
