# boss v2 sprites from Eric's round 4 images: cut to art pixels, remove the baked-in wings, smooth with scale2x
import sys,pathlib,numpy as np
from PIL import Image,ImageDraw
R=pathlib.Path(__file__).resolve().parents[2];sys.path.insert(0,str(R/'tools/art'))
from grid import rebuild,P
D=R/'art/r4'
# outline of the baked wing (source image coords), right of the shell
WING=[(716,30),(1376,30),(1376,600),(880,600),(880,450),(858,400),(850,352),(838,318),(826,270),(806,243),(801,212),(786,172),(765,140),(744,108),(716,80)]
def cut(name,box,wing=False):
    im=Image.open(D/f'src_boss_{name}.png').convert('RGB')
    if wing:ImageDraw.Draw(im).polygon(WING,fill=(160,160,160))
    im.save('/tmp/boss/t.png');return im
def crop_fixed(path,box):
    # same grid and frame for both chest states, so they swap without jumping
    src=np.asarray(Image.open(path).convert('RGB')).astype(float);x0,x1,y0,y1=box
    xs=np.arange(x0,x1,P);ys=np.arange(y0,y1,P);o=np.zeros((len(ys),len(xs),4),np.uint8)
    for j,y in enumerate(ys):
        for i,x in enumerate(xs):
            c=np.median(src[int(y+P*0.3):int(y+P*0.7)+1,int(x+P*0.3):int(x+P*0.7)+1].reshape(-1,3),0)
            o[j,i,:3]=c;o[j,i,3]=255 if np.abs(c-160).sum()>45 else 0
    return o
def scale2x(a):
    p=np.pad(a,((1,1),(1,1),(0,0)));E=p[1:-1,1:-1];B=p[:-2,1:-1];Dn=p[2:,1:-1];L=p[1:-1,:-2];Rt=p[1:-1,2:]
    eq=lambda u,v:(u==v).all(2)
    out=np.repeat(np.repeat(a,2,0),2,1)
    for (dy,dx,u,v,nu,nv) in [(0,0,L,B,Dn,Rt),(0,1,B,Rt,L,Dn),(1,0,Dn,L,Rt,B),(1,1,Rt,Dn,B,L)]:
        m=eq(u,v)&~eq(u,nu)&~eq(v,nv)
        out[dy::2,dx::2][m]=u[m]
    return out
def quant(a,n=48):
    rgb=Image.fromarray(a[...,:3]).quantize(n,dither=Image.Dither.NONE).convert('RGB')
    o=np.dstack([np.asarray(rgb),a[...,3]]);o[a[...,3]==0]=0;return o
def save(a,n):Image.fromarray(a).save(D/f'{n}.png',optimize=True);print(n,a.shape[1],a.shape[0])
BOX=(262,880,38,756)
for n,k in (('closed','body_c'),('open','body_o')):
    cut(n,BOX,True);save(scale2x(quant(crop_fixed('/tmp/boss/t.png',BOX))),k)
for n,box in (('wing_up',(60,715,20,672)),('wing_dn',(728,1350,55,672))):
    save(scale2x(quant(rebuild(D/'src_boss_wing.png',box))),n)
save(quant(rebuild(D/'src_boss_limb.png',(130,1285,120,590))),'limb')
