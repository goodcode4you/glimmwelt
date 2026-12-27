# clean.py in out [in out ...] : alles Helle, Neutrale, das mit dem Rand verbunden ist, wird reinweiss (Bodenschatten weg)
import sys,numpy as np
from PIL import Image
from collections import deque
for i,o in zip(sys.argv[1::2],sys.argv[2::2]):
    a=np.asarray(Image.open(i).convert('RGB')).copy().astype(int); H,W,_=a.shape
    n=(a.min(2)>105)&(a.max(2)-a.min(2)<26); up=np.arange(H)[:,None]<1080; n&=(~up)|(a.min(2)>225)
    s=np.zeros((H,W),bool); q=deque([(0,0),(0,W-1),(H-1,0),(H-1,W-1)])
    for p in q: s[p]=1
    while q:
        y,x=q.popleft()
        for v,u in ((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
            if 0<=v<H and 0<=u<W and n[v,u] and not s[v,u]: s[v,u]=1; q.append((v,u))
    a[s]=255; Image.fromarray(a.astype('uint8')).save(o)
