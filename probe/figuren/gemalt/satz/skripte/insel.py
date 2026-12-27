# lose Flecken: Pixelinseln ausserhalb der Hauptfigur
import sys,numpy as np
from PIL import Image
from collections import deque
for f in sys.argv[1:]:
    a=np.asarray(Image.open(f).convert('RGB').resize((512,640),0)).astype(int); m=a.min(2)<246; s=np.zeros_like(m); n=[]
    for y,x in zip(*np.where(m)):
        if s[y,x]: continue
        q=deque([(y,x)]); s[y,x]=1; c=0; bb=[y,x,y,x]
        while q:
            v,u=q.popleft(); c+=1; bb=[min(bb[0],v),min(bb[1],u),max(bb[2],v),max(bb[3],u)]
            for i,j in ((v+1,u),(v-1,u),(v,u+1),(v,u-1)):
                if 0<=i<640 and 0<=j<512 and m[i,j] and not s[i,j]: s[i,j]=1; q.append((i,j))
        n.append((c,[k*2 for k in bb]))
    n.sort(reverse=True); r=[z for z in n[1:] if z[0]>12]
    print(f.split('/')[-1],'OK' if not r else r[:6])
