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
def grip(d,p,near):
    c=(255,228,200) if near else (226,186,160); d.ellipse([p[0]-34,p[1]-32,p[0]+34,p[1]+32],fill=c,outline=OUT,width=8)
c=Image.new('RGB',b.size,'white'); d=ImageDraw.Draw(c); hip=(520,880)
e=pt((560,690),48,95); h=pt(e,72,110); limb(d,[(560,690),e,h],50,(226,186,160)); grip(d,h,False)
leg(d,hip,38,-4,0,False); leg(d,hip,72,-6,0,True); c.paste(t,(0,0),m); d=ImageDraw.Draw(c)
e=pt((500,715),38,85); h=pt(e,74,135); limb(d,[(500,715),e,h],54,(255,228,200)); grip(d,h,True)
sl=Image.new('L',b.size,0); ImageDraw.Draw(sl).polygon([(440,600),(545,600),(552,726),(446,742)],fill=255); c.paste(b,(0,0),sl); c.save('t2/g_sitz_seite.png')
