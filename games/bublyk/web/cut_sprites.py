"""Cut a 2x2 magenta-background hero sheet into 4 trimmed transparent WebP poses."""
import sys, json
import numpy as np
from PIL import Image
src, name, out = sys.argv[1:4]
im = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
K = np.median(im[:12].reshape(-1,3), axis=0)
m = np.minimum(im[...,0], im[...,2]) - im[...,1]
mk = min(K[0],K[2])-K[1]
a = 1 - np.clip((m-14)/(mk-14-14), 0, 1)
F = (im - (1-a)[...,None]*K) / np.maximum(a,.05)[...,None]
F = np.clip(F,0,255)
g = F[...,1]; spill = np.clip(np.minimum(F[...,0],F[...,2])-g-4,0,None)
F[...,0]-=spill; F[...,2]-=spill
# magenta bounce light tints pale wool pink: pull near-neutral pixels back to warm, strongest at the rim
import cv2
d=cv2.distanceTransform((a>.98).astype(np.uint8),cv2.DIST_L2,5); w=np.clip(1-d/26,0,1)
pink=F[...,2]>F[...,1]*.9
for ch,lim in((2,.9),(0,1.07)):
    t=np.minimum(F[...,ch],F[...,1]*lim); F[...,ch]=np.where(pink,F[...,ch]*(1-w)+t*w,F[...,ch])
a[a<.06]=0
rgba = np.dstack([F, a*255]).astype(np.uint8)
H,W = a.shape
meta={}
for i,p in enumerate(['idle','runA','runB','happy']):
    y0,x0=(i//2)*H//2,(i%2)*W//2
    q=rgba[y0:y0+H//2,x0:x0+W//2]
    ys,xs=np.where(q[...,3]>60)
    b=(max(xs.min()-4,0),max(ys.min()-4,0),min(xs.max()+5,W//2),min(ys.max()+5,H//2))
    c=Image.fromarray(q,'RGBA').crop(b)
    c.save(f'{out}/{name}_{p}.webp',quality=86,method=6); meta[p]=[c.width,c.height]
print(json.dumps(meta))
