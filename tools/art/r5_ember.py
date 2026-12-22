# Ember Rift art: cut Eric's sheets to art pixels. Eyes are flipped to look left; the Watcher's duplicate pose is dropped.
import pathlib,numpy as np,cv2
from PIL import Image
R=pathlib.Path(__file__).resolve().parents[2];D=R/'art/r5';P=5.73
def load(n):
    a=np.asarray(Image.open(D/f'src_{n}.png').convert('RGB')).astype(int)
    bg=np.median(a[:20,:20].reshape(-1,3),0);return a,(np.abs(a-bg).sum(2)>42).astype(np.uint8)
def sample(a,m,x,y,w,h,n=48):
    W,H=int(round(w/P)),int(round(h/P));o=np.zeros((H,W,4),np.uint8)
    for j in range(H):
        for i in range(W):
            px=int(x+(i+0.5)*P);py=int(y+(j+0.5)*P)
            if not(0<=px<a.shape[1] and 0<=py<a.shape[0]) or m[py,px]==0:continue
            o[j,i,:3]=np.median(a[max(0,py-1):py+2,max(0,px-1):px+2].reshape(-1,3),0);o[j,i,3]=255
    rgb=np.asarray(Image.fromarray(o[...,:3]).quantize(n,dither=Image.Dither.NONE).convert('RGB'))
    q=np.dstack([rgb,o[...,3]]);q[o[...,3]==0]=0;return q
def save(o,n):Image.fromarray(o).save(D/f'{n}.png',optimize=True);return o.shape[1],o.shape[0]
def groups(m,join,minarea=900):
    k=cv2.dilate(m,np.ones((join,join),np.uint8));c,lab,st,_=cv2.connectedComponentsWithStats(k,8)
    g=[(i,cv2.boundingRect(((lab==i)&(m>0)).astype(np.uint8))) for i in range(1,c) if st[i,4]>minarea]
    return [(lab==i,bb) for i,bb in sorted(g,key=lambda t:(t[1][1]//240,t[1][0]))]
def sheet(n,prefix,join,expect):
    a,m=load(n);g=groups(m,join)
    assert len(g)==expect,(n,len(g),[b for _,b in g])
    for k,(sel,(x,y,w,h)) in enumerate(g):print(prefix,k,save(sample(a,m*sel,x,y,w,h),f'{prefix}{k}'))
sheet('props','prop',15,5);a,m=load('range')
for k,(y0,y1) in enumerate(((30,192),(195,383),(405,561),(562,740))):
    mm=m.copy();mm[:y0]=0;mm[y1:]=0;x,y,w,h=cv2.boundingRect(mm);print('range',k,save(sample(a,mm,x,y,w,h),f'range{k}'))
sheet('cluster','cluster',21,2);sheet('stalker','stalker',21,3)
a,m=load('watcher')
for k,(x0,x1) in enumerate(((60,378),(385,705),(1010,1345))):
    mm=m.copy();mm[:,:x0]=0;mm[:,x1:]=0;x,y,w,h=cv2.boundingRect(mm);print('watcher',k,save(sample(a,mm,x,y,w,h),f'watcher{k}'))
a,m=load('ground');x,y,w,h=cv2.boundingRect(m);print('ground',save(sample(a,m,0,y,1376,768-y,64),'ground'))
a,m=load('boss_body');x,y,w,h=cv2.boundingRect(m);print('body',save(sample(a,m,x,y,w,h),'body'),'origin',x,y)
# eyes: one fixed frame centred on each eye, so closed / open / glowing swap without jumping
for n,first in (('eyes_a',0),('eyes_b',3)):
    a,m=load(n)
    for r,(y0,y1) in enumerate(((15,264),(270,502),(508,752))):
        for c,(x0,x1) in enumerate(((40,440),(490,900),(960,1345))):
            cell=m[y0:y1,x0:x1];k,lab,st,ce=cv2.connectedComponentsWithStats(cell,8);i=1+np.argmax(st[1:,4])
            cx=x0+st[i,0]+st[i,2]/2;cy=y0+st[i,1]+st[i,3]/2;w,h=52*P,42*P
            o=sample(a,m,cx-w/2,cy-h/2,w,h,40)[:,::-1]
            save(o,f'eye{first+r}_{c}')
print('eyes done')

# fill pinholes: grey-keying punched small holes inside some sprites
def _fill_holes():
    import pathlib, numpy as np, cv2
    from PIL import Image
    for f in pathlib.Path(__file__).resolve().parents[2].joinpath('art/r5').glob('*.png'):
        if f.name.startswith(('src_','range','ground','prop')): continue
        a=np.array(Image.open(f).convert('RGBA'))
        empty=np.pad((a[...,3]<128).astype(np.uint8),1,constant_values=1)
        n,lab,st,_=cv2.connectedComponentsWithStats(empty,connectivity=4)
        hole=np.isin(lab,[i for i in range(1,n) if i!=lab[0,0] and st[i,cv2.CC_STAT_AREA]<=6])[1:-1,1:-1]
        if not hole.any(): continue
        rgb=a[...,:3].copy(); solid=(~hole)&(a[...,3]>=128)
        for y,x in zip(*np.nonzero(hole)):
            win=(slice(max(0,y-1),y+2),slice(max(0,x-1),x+2))
            px=rgb[win][solid[win]]
            if len(px): a[y,x]=(*np.median(px,0).astype(np.uint8),255)
        Image.fromarray(a).save(f)
_fill_holes()
