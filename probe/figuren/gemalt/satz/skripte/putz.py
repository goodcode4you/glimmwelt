import sys,glob,os
import numpy as np
from PIL import Image
from scipy import ndimage as N
v=sys.argv[1]
B=np.asarray(Image.open(f't2/basis_{v}.png').convert('RGB')).astype(int)
for f in sorted(glob.glob(f't2/roh/*_{v}.png')):
    a=np.asarray(Image.open(f).convert('RGB')).copy()
    w=a.min(2)>=238; lw,_=N.label(w); r=np.unique(np.r_[lw[0],lw[-1],lw[:,0],lw[:,-1]]); a[np.isin(lw,r[r>0])]=255
    m=a.min(2)<250
    l,n=N.label(m,np.ones((3,3)))
    s=N.sum(m,l,range(1,n+1)); k=1+int(np.argmax(s))
    out=m&(l!=k); big=[int(x) for i,x in enumerate(s,1) if i!=k and x>150]
    a[out]=255; a[~m]=255
    Image.fromarray(a).save('t2/rein/'+os.path.basename(f))
    d=np.abs(a.astype(int)-B).max(2)>40; fig=B.min(2)<245
    body=d[600:][fig[600:]].mean()*100
    ys,xs=np.where(m&(l==k)); edge=min(xs.min(),1023-xs.max(),ys.min(),1279-ys.max())
    print(f"{os.path.basename(f):28} {a.shape} weg={int(out.sum())} gross={big} koerper={body:.1f}% rand={edge} grau={int(((a.min(2)<255)&~N.binary_dilation(l==k,iterations=2)).sum())}")
