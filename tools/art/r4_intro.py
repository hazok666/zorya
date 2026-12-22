# cut the green-screen intro layers and shrink them to game pixels
from PIL import Image
import numpy as np, pathlib
D=pathlib.Path(__file__).resolve().parents[2]/'art/intro'
def cut(name,scale=None,w=None,center=None):
    a=np.array(Image.open(D/f'src_{name}.png').convert('RGB')).astype(np.int16)
    r,g,b=a[...,0],a[...,1],a[...,2]
    key=(g>110)&(g>r*1.35+20)&(g>b*1.35+20)
    a[...,1]=np.where(g>np.maximum(r,b)+25,np.maximum(r,b)+25,g)   # despill
    al=np.where(key,0,255)
    al[:,-10:]=0; al[-4:,:]=np.where(name.startswith('clouds'),al[-8:-4,:],0)
    ys,xs=np.nonzero(al)
    x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    if center:   # symmetric around the limb's spine so it bends evenly
        h=max(center-y0,y1-center); y0,y1=center-h,center+h
    im=Image.fromarray(np.dstack([a.clip(0,255),al]).astype(np.uint8),'RGBA').crop((x0,y0,x1,y1))
    s=scale or w/im.width
    im=im.convert('RGBa').resize((round(im.width*s),round(im.height*s)),Image.BOX).convert('RGBA')
    al=im.getchannel('A').point(lambda v:255 if v>127 else 0)
    im=im.convert('RGB').quantize(48,dither=Image.NONE).convert('RGBA'); im.putalpha(al)
    im.save(D/f'{name}.png'); print(name,im.size)
cut('moon',w=196); cut('clouds_1',w=760); cut('clouds_2',w=760)
cut('limb_2',scale=0.4,center=385); cut('limb_1',scale=0.4,center=385)
