import numpy as np,colorsys,sys
from PIL import Image
def pop(path,out):
    a=np.asarray(Image.open(path)).astype(float).copy()
    rgb=a[...,:3]/255;A=a[...,3]>0
    # brighten and lift contrast of the flesh, keep outline dark and lime glow
    l=rgb.mean(2);mask=A&(l>0.16)
    lime=(rgb[...,1]>0.6)&(rgb[...,0]<0.8)&(rgb[...,2]<0.45)
    m=mask&~lime
    rgb[m]=np.clip((rgb[m]-0.5)*1.25+0.5+0.12,0,1)
    a[...,:3]=rgb*255
    # 1px dark halo outside the outline
    o=A;p=np.pad(o,1);halo=(p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:])&~o
    b=np.zeros((a.shape[0]+2,a.shape[1]+2,4));b[1:-1,1:-1]=a
    h=np.pad(halo,1);b[...,3]=np.where(b[...,3]>0,255,0)
    hh=np.zeros_like(h);hh[1:-1,1:-1]=halo
    pp=np.pad(o,2);ring=(pp[1:-1,:-2]|pp[1:-1,2:]|pp[:-2,1:-1]|pp[2:,1:-1])&~np.pad(o,1)
    b[ring]=[18,6,24,255]
    Image.fromarray(b.astype(np.uint8)).save(out)
for n in ['wretchS','mawS','shroudS','sac']:
    for i in range(1,5):pop(f'r3/{n}_{i}.png',f'r3/{n}P_{i}.png')
