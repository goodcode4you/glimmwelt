# setz2.py basis quelle:ziel:y0:y1 ... : nur zwischen y0 und y1 geaenderte, geschlossene Flaechen aus dem neuen Bild
import sys,numpy as np
from PIL import Image,ImageFilter
b=Image.open(sys.argv[1]).convert('RGB'); B=np.asarray(b).astype(int); Y=np.arange(1280)[:,None]
for e in sys.argv[2:]:
    q,z,y0,y1=e.split(':'); a=Image.open(q).convert('RGB'); A=np.asarray(a).astype(int)
    d=((np.abs(A-B).max(2)>42)|((A.min(2)>244)!=(B.min(2)>244))&(np.abs(A-B).max(2)>12))&(Y>=int(y0))&(Y<int(y1)); m=Image.fromarray((d*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
    m=m.filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.MinFilter(21)).filter(ImageFilter.GaussianBlur(1.2))
    o=np.asarray(Image.composite(a,b,m)).copy(); o[o.min(2)>=249]=255; Image.fromarray(o).save(z)
    r=np.where((np.asarray(m)>0).any(1))[0]; print(z,'y',int(r.min()),'-',int(r.max()))
