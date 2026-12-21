import numpy as np,sys
from PIL import Image
P=5.73
def rebuild(path,box,thr=45):
    src=np.asarray(Image.open(path).convert('RGB')).astype(float)
    x0,x1,y0,y1=box;best=None
    for px in np.linspace(0,P,8,endpoint=False):
        for py in np.linspace(0,P,8,endpoint=False):
            xs=np.arange(x0+px,x1,P);ys=np.arange(y0+py,y1,P);var=0
            for y in ys[:-1]:
                for x in xs[:-1]:
                    var+=src[int(y)+1:int(y+P)-1,int(x)+1:int(x+P)-1].reshape(-1,3).var(0).sum()
            if best is None or var<best[0]:best=(var,px,py)
    _,px,py=best;xs=np.arange(x0+px,x1,P);ys=np.arange(y0+py,y1,P)
    out=np.zeros((len(ys),len(xs),4),np.uint8)
    for j,y in enumerate(ys):
        for i,x in enumerate(xs):
            c=np.median(src[int(y+P*0.3):int(y+P*0.7)+1,int(x+P*0.3):int(x+P*0.7)+1].reshape(-1,3),0)
            out[j,i,:3]=c;out[j,i,3]=255 if np.abs(c-160).sum()>thr else 0
    ys_,xs_=np.where(out[...,3]>0);return out[ys_.min():ys_.max()+1,xs_.min():xs_.max()+1]
def half(o):
    # 2x2 majority downscale keeping outline: pick the most common opaque colour, dark wins at edges
    h,w=o.shape[0]//2*2,o.shape[1]//2*2;o=o[:h,:w];out=np.zeros((h//2,w//2,4),np.uint8)
    for j in range(h//2):
        for i in range(w//2):
            b=o[2*j:2*j+2,2*i:2*i+2].reshape(-1,4);op=b[b[:,3]>0]
            if len(op)<2:continue
            lum=op[:,:3].mean(1)
            dark=op[lum<60]
            if len(op)<4 and len(dark):out[j,i]=dark[0];continue
            # most common by rounded colour
            keys=[tuple(c[:3]//16) for c in op];k=max(set(keys),key=keys.count);out[j,i]=op[keys.index(k)]
    return out
