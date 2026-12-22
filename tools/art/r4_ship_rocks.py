# new Halcyon and the two asteroid sheets, cut to art pixels
import sys,pathlib,numpy as np,cv2
from PIL import Image
R=pathlib.Path(__file__).resolve().parents[2];sys.path.insert(0,str(R/'tools/art'))
from grid import rebuild,P
D=R/'art/r4'
def quant(a,n):
    rgb=Image.fromarray(a[...,:3]).quantize(n,dither=Image.Dither.NONE).convert('RGB')
    o=np.dstack([np.asarray(rgb),a[...,3]]);o[a[...,3]==0]=0;return o
s=quant(rebuild(D/'src_halcyon.png',(150,1300,140,570)),48)
Image.fromarray(s).save(D/'halcyon.png',optimize=True);print('ship',s.shape[1],s.shape[0])
n=0
for f in ('a','b'):
    src=np.asarray(Image.open(D/f'src_rocks_{f}.png').convert('RGB')).astype(int)
    r,g,b=src[...,0],src[...,1],src[...,2]
    mask=(~((g>140)&(g-r>60)&(g-b>60))).astype(np.uint8)
    k,lab,st,_=cv2.connectedComponentsWithStats(mask,8)
    comps=sorted([i for i in range(1,k) if st[i,4]>1500],key=lambda i:-st[i,4])
    for i in comps:
        x,y,w,h,_=st[i];W,H=int(round(w/P)),int(round(h/P))
        cells=cv2.resize(np.where((lab==i)[y:y+h,x:x+w],255,0).astype(np.uint8),(W,H),interpolation=cv2.INTER_AREA)
        o=np.zeros((H,W,4),np.uint8)
        for j in range(H):
            for q in range(W):
                if cells[j,q]<128:continue
                px=x+int((q+0.5)*w/W);py=y+int((j+0.5)*h/H)
                o[j,q,:3]=np.median(src[max(0,py-1):py+2,max(0,px-1):px+2].reshape(-1,3),0);o[j,q,3]=255
        Image.fromarray(quant(o,24)).save(D/f'rock{n:02d}.png',optimize=True);n+=1
    print(f,len(comps))
print('rocks',n)
