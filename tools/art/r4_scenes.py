# cut intro scenes 2-4: ships with flames as separate layers, wrecks one by one, creature head, burning world
from PIL import Image, ImageDraw
import numpy as np, cv2, pathlib
D=pathlib.Path(__file__).resolve().parents[2]/'art/intro'
def load(name):
    a=np.array(Image.open(D/f'src_{name}.png').convert('RGB')).astype(np.int16)
    r,g,b=a[...,0],a[...,1],a[...,2]
    al=np.where((g>110)&(g>r*1.35+20)&(g>b*1.35+20),0,255)
    a[...,1]=np.where(g>np.maximum(r,b)+25,np.maximum(r,b)+25,g)
    al[:,-10:]=0; al[-4:,:]=0
    return np.dstack([a.clip(0,255),al]).astype(np.uint8)
def save(arr,name,box,scale):
    im=Image.fromarray(arr,'RGBA').crop(box)
    size=(max(1,round(im.width*scale)),max(1,round(im.height*scale)))
    im=im.convert('RGBa').resize(size,Image.BOX).convert('RGBA')
    al=im.getchannel('A').point(lambda v:255 if v>127 else 0)
    im=im.convert('RGB').quantize(56,dither=Image.NONE).convert('RGBA'); im.putalpha(al)
    im.save(D/f'{name}.png'); print(name,im.size,box)
def bbox(al):
    ys,xs=np.nonzero(al); return (int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1)
def flame_mask(shape,poly,a,low=175):
    m=Image.new('L',(shape[1],shape[0]),0); ImageDraw.Draw(m).polygon(poly,fill=255)
    r,g,b=(a[...,i].astype(int) for i in range(3))
    return (np.array(m)>0)&(a[...,3]>0)&(r>low)&((r>b+40)|((r>220)&(g>190)))
def ship(body,other,name,poly,width,low=175):
    a,o=load(body),load(other)
    fa,fb=flame_mask(a.shape,poly,a,low),flame_mask(o.shape,poly,o,low)
    base=a.copy(); base[fa,3]=0
    A=a.copy(); A[~fa,3]=0
    B=o.copy(); B[~fb,3]=0
    box=bbox((a[...,3]>0)|(B[...,3]>0)); s=width/(box[2]-box[0])
    save(base,name,box,s); save(A,name+'_fa',box,s); save(B,name+'_fb',box,s)
ship('ship2_1','ship2_2','ship2',[(0,560),(300,420),(400,430),(530,530),(520,600),(250,768),(0,768)],330)
ship('ship4_1','ship4_2','ship4',[(0,0),(345,0),(345,440),(0,440)],430,90)
g=load('gaze'); n,lab,st,cen=cv2.connectedComponentsWithStats(cv2.dilate((g[...,3]>0).astype(np.uint8),np.ones((3,3),np.uint8)))
big=sorted(range(1,n),key=lambda i:-st[i,4])[:3]
head=min(big,key=lambda i:cen[i][1]); h=g.copy(); h[lab!=head,3]=0; box=bbox(h[...,3]); save(h,'gaze',box,380/(box[2]-box[0]))
w=load('world'); box=bbox(w[...,3]); save(w,'world',box,210/720)
k=0
for sheet in ('wrecks_1','wrecks_2'):
    a=load(sheet); m=cv2.dilate((a[...,3]>0).astype(np.uint8),np.ones((61,61),np.uint8))
    n,lab,st,cen=cv2.connectedComponentsWithStats(m)
    for i in sorted(range(1,n),key=lambda i:-st[i,4])[:3]:
        c=a.copy(); c[lab!=i,3]=0; save(c,f'wreck{k}',bbox(c[...,3]),0.24); k+=1
print('wrecks',k)
