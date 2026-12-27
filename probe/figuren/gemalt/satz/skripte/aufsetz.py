import numpy as np
from PIL import Image,ImageDraw,ImageFilter
Y=np.arange(1280)[:,None]
I=lambda m:Image.fromarray((m*255).astype('uint8'))
def bau(quelle,ziel,unten,cut,fell=False):
    q=Image.open(quelle).convert('RGB'); a=np.asarray(q).astype(int); b=np.asarray(Image.open('t2/basis_hinten.png').convert('RGB')).copy()
    h=(a[...,2]-a[...,0]>60)&(a[...,2]>(170 if fell else 70))
    if fell:
        f=q.copy()
        for p in ((2,2),(1020,2),(2,1270),(1020,1270)): ImageDraw.floodfill(f,p,(255,0,255),thresh=30)
        z=np.asarray(f); bg=(z[...,0]==255)&(z[...,1]==0)&(z[...,2]==255); h|=~bg&(a.min(2)>140)
    h&=Y<unten
    if fell: h&=(Y<470)|(np.arange(1024)[None]<292)
    # geschlossene glatte Flaeche, Linien in der Muetze bleiben erhalten
    s=I(h).filter(ImageFilter.MaxFilter(23 if fell else 11)).filter(ImageFilter.MinFilter(23 if fell else 11)).filter(ImageFilter.MedianFilter(7)); hm=np.asarray(s)>127
    for y in range(cut):
        x=np.where(hm[y])[0]
        if len(x): b[y,:max(x.min()-2,0)]=255; b[y,x.max()+3:]=255
        else: b[y]=255
    o=Image.fromarray(b); r=s.filter(ImageFilter.MaxFilter(11 if fell else 15)).filter(ImageFilter.GaussianBlur(1.5)).point(lambda v:min(255,max(0,(v-90)*4)))
    o.paste((20,14,18),(0,0),r); o.paste(q,(0,0),s.filter(ImageFilter.GaussianBlur(1))); o.save(ziel)
bau('t2/m_trucker_hinten_7.png','t2/fin_trucker.png',350,300)
bau('t2/m_zipfel_hinten_7.png','t2/fin_zipfel.png',560,400,True)
bau('t2/g_rueck_hinten.png','t2/fin_rueck.png',356,318)
W=Image.new('RGB',(1800,500),'white')
for i,n in enumerate(('trucker','zipfel','rueck')): W.paste(Image.open(f't2/fin_{n}.png').crop((130,0,900,620)).resize((600,483)),(i*600,10))
W.save('t2/s_fin.png')
