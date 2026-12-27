import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
v=sys.argv[1]
B=Image.open(f't2/basis_{v}.png').convert('RGB')
W=Image.new('RGB',(2400,1400),'white')
for i,z in enumerate(sys.argv[2:]):
    n,q=z.split('='); S=Image.open(f't2/{q}.png').convert('RGB')
    m=Image.new('L',B.size,0); d=ImageDraw.Draw(m)
    if v=='hinten': d.rectangle([0,0,1024,545],fill=255)
    else:
        d.rectangle([0,0,1024,545],fill=255); d.polygon([(428,400),(500,400),(520,330),(600,300),(760,300),(760,600),(428,600)],fill=0)
    m=m.filter(ImageFilter.GaussianBlur(3)); o=B.copy(); o.paste(S,(0,0),m); o.save(f't2/roh/hut_{n}_{v}.png')
    W.paste(o.crop((100,0,924,640)).resize((600,466)),((i%4)*600,(i//4)*466))
W.save(f't2/k3_{v}.png')
