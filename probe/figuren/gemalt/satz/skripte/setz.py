# setz.py basis quelle:ziel[:ymax] ... : Koerper und Gesicht exakt aus dem Grundbild, Haar/Hut ganz aus dem neuen Bild
import sys,numpy as np
from PIL import Image,ImageFilter
b=Image.open(sys.argv[1]).convert('RGB'); B=np.asarray(b).astype(int); Y=np.arange(B.shape[0])[:,None]
hl=lambda X:(X.max(2)<185)&(X[...,0]>=X[...,2]-6)
img=lambda m:Image.fromarray((m*255).astype('uint8'))
for e in sys.argv[2:]:
    q,z,y=(e.split(':')+['1280'])[:3]; a=Image.open(q).convert('RGB'); A=np.asarray(a).astype(int)
    d=(np.abs(A-B).max(2)>48)&(Y<int(y)); d=np.asarray(img(d).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(5)))>0
    lim=np.where(d.any(1))[0].max()
    near=np.asarray(img(d).resize((256,320)).filter(ImageFilter.MaxFilter(41)).resize((1024,1280)))>0
    h=(hl(A)|hl(B))&(Y<=lim)&near
    if lim>600: h&=(Y<575)|hl(A)&np.asarray(img(d).filter(ImageFilter.MaxFilter(15)))>0
    m=img(d|h).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.2))
    o=np.asarray(Image.composite(a,b,m)).copy(); o[o.min(2)>=249]=255; Image.fromarray(o).save(z)
    r=np.asarray(m)>0; print(z,'y bis',int(lim),'Koerper %.1f%%'%(r[600:1240,230:790].mean()*100))
