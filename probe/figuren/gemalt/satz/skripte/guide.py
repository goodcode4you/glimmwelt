import math
from PIL import Image,ImageDraw
OUT=(20,14,18)
b=Image.open('t2/basis_seite.png').convert('RGB'); W,H=b.size
# Oberkoerper-Ebene: Hintergrund per Fuellung weg, Beine unter dem Saum weg
f=b.copy(); 
for p in ((2,2),(W-3,2),(2,H-3),(W-3,H-3)): ImageDraw.floodfill(f,p,(255,0,255),thresh=40)
m=Image.new('L',b.size,255); mp=m.load(); fp=f.load()
for y in range(H):
    for x in range(W):
        if y>=863 or fp[x,y]==(255,0,255): mp[x,y]=0
t=b.copy(); d=ImageDraw.Draw(t)
d.polygon([(470,732),(530,722),(556,800),(556,846),(478,846)],fill=(233,96,54)); d.line([(476,852),(560,852)],fill=OUT,width=8)
def pt(p,a,l): return (p[0]+l*math.sin(math.radians(a)),p[1]+l*math.cos(math.radians(a)))
def limb(d,ps,w,c):
    for ww,cc in ((w+18,OUT),(w,c)):
        d.line(ps,fill=cc,width=ww)
        for p in ps: d.ellipse([p[0]-ww/2,p[1]-ww/2,p[0]+ww/2,p[1]+ww/2],fill=cc)
def shoe(d,a,tilt,c):
    s=[(-62,-28),(30,-34),(110,-10),(140,28),(138,52),(-66,52)]
    r=math.radians(tilt); q=lambda P:[(a[0]+x*math.cos(r)-y*math.sin(r),a[1]+x*math.sin(r)+y*math.cos(r)) for x,y in P]
    d.polygon(q(s),fill=c,outline=OUT,width=9); d.polygon(q([(-66,40),(138,40),(138,56),(-66,56)]),fill=(235,235,240),outline=OUT,width=5)
def leg(d,h,a1,a2,tilt,near):
    k=pt(h,a1,140); an=pt(k,a2,130); shoe(d,(an[0],an[1]+20),tilt,(112,72,42) if near else (72,46,30)); limb(d,[h,k,an],128,(62,66,112) if near else (38,40,74))
def arm(d,s,a,l,near):
    e=pt(s,a,l); limb(d,[s,e],54,(255,228,200) if near else (226,186,160)); d.ellipse([e[0]-38,e[1]-20,e[0]+38,e[1]+56],fill=(255,228,200) if near else (226,186,160),outline=OUT,width=8)
F=(24,14,-10);B=(-20,-40,32);S=(2,-2,0);X=(28,-42,30)
P={1:(F,B,-32,38),2:(S,X,-6,14),3:(B,F,34,None),4:(X,S,8,None)}
for n,(ne,fa,na,far) in P.items():
    c=Image.new('RGB',b.size,'white'); d=ImageDraw.Draw(c); hip=(522,880)
    if far is not None: arm(d,(560,690),far,165,False)
    leg(d,hip,*fa,False); leg(d,hip,*ne,True); c.paste(t,(0,0),m); arm(ImageDraw.Draw(c),(500,738),na,115,True)
    # Aermel wieder ueber den Armansatz
    sl=Image.new('L',b.size,0); ImageDraw.Draw(sl).polygon([(440,600),(545,600),(552,726),(446,742)],fill=255); c.paste(b,(0,0),sl)
    c.save(f't2/g_seite_{n}.png')
