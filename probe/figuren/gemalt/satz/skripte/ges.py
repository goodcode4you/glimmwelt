import sys,numpy as np
from PIL import Image
v=sys.argv[1]; bx=(400,440,620,540) if v=='vorn' else (560,440,690,540)
L=lambda f:np.asarray(Image.open(f).convert('RGB').crop(bx)).astype(int)
b=L(f't2/basis_{v}.png')
for f in sys.argv[2:]: print(f[3:],'Gesicht abweichend %.1f%%'%((np.abs(L(f)-b).max(2)>40).mean()*100))
