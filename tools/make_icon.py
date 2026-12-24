# App-Icon bauen (Glimmwelt). Quellen vorher holen:
#   git show origin/art-test:comfy/moss/frei/moss_zundel_a.png > /tmp/icon/comfy_moss_frei_moss_zundel_a.png
#   git show origin/art-test:comfy/welt/nacht/titel/titel_b.png > /tmp/icon/comfy_welt_nacht_titel_titel_b.png
# Ausgabe: /tmp/icon/out/ (icon-v2-*.png usw.). Bei einem neuen Icon die Dateinamen ändern (v3), sonst übernimmt Chrome es nicht.
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageChops
import numpy as np, math
S=1024
title=Image.open('/tmp/icon/comfy_welt_nacht_titel_titel_b.png').convert('RGB')
zun=Image.open('/tmp/icon/comfy_moss_frei_moss_zundel_a.png').convert('RGBA')
zun=zun.crop(zun.getbbox())
def background():
    bg=title.crop((390,0,850,460)).resize((S,S),Image.LANCZOS)
    bg=bg.filter(ImageFilter.GaussianBlur(7))
    bg=ImageEnhance.Color(bg).enhance(1.15)
    a=np.asarray(bg).astype(np.float32)
    yy,xx=np.mgrid[0:S,0:S].astype(np.float32)
    # warmer, golden light from behind the figure
    # tieferes Himmelsblau oben, sattere Wiese unten
    k=(yy/S)[...,None]
    top=np.array([.78,.88,1.0],np.float32);bot=np.array([.9,.97,.86],np.float32)
    a=a*(top*(1-k)+bot*k)
    cx,cy=S*.5,S*.55;r=np.sqrt((xx-cx)**2+(yy-cy)**2)/(S*.5)
    g=np.clip(1-r,0,1)**1.5
    glow=np.array([255,206,120],np.float32)
    a=a+(glow-a)*(g[...,None]*.55)
    # soft vignette
    v=np.sqrt(((xx-S/2)/(S/2))**2+((yy-S/2)/(S/2))**2)
    a=a*(1-np.clip(v-.75,0,1)[...,None]*.45)
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
def sparkle(img,x,y,r,col=(255,246,200)):
    lay=Image.new('RGBA',img.size,(0,0,0,0));d=ImageDraw.Draw(lay)
    # halo
    for k in range(6,0,-1):
        rr=r*k/2.2;al=int(28*(7-k)/6)
        d.ellipse((x-rr,y-rr,x+rr,y+rr),fill=col+(al,))
    w=r*.22
    d.polygon([(x,y-r*1.9),(x+w,y-w),(x+r*1.9,y),(x+w,y+w),(x,y+r*1.9),(x-w,y+w),(x-r*1.9,y),(x-w,y-w)],fill=(255,255,255,235))
    d.ellipse((x-w*1.3,y-w*1.3,x+w*1.3,y+w*1.3),fill=(255,255,255,255))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(r*.06)))
def compose(h_frac,center,maskable):
    img=background()
    th=int(S*h_frac);z=zun.resize((int(zun.width*th/zun.height),th),Image.LANCZOS)
    zx=int(center[0]-z.width/2);zy=int(center[1]-z.height/2)
    # ground shadow under the paws
    sh=Image.new('RGBA',(S,S),(0,0,0,0));d=ImageDraw.Draw(sh)
    fy=zy+z.height-int(th*.035);d.ellipse((zx+z.width*.12,fy-th*.05,zx+z.width*.80,fy+th*.05),fill=(40,30,20,120))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(th*.025)))
    # light rim around the figure for clear outline at small sizes
    al=z.split()[3];rim=Image.new('RGBA',(S,S),(0,0,0,0));m=Image.new('L',(S,S),0);m.paste(al,(zx,zy))
    m=m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(th*.02))
    rim.paste(Image.new('RGBA',(S,S),(255,244,214,255)),(0,0),m.point(lambda v:int(v*.75)))
    img.alpha_composite(rim)
    img.alpha_composite(z,(zx,zy))
    # sparkles (Glimm-Funkeln)
    fm=Image.new('L',(S,S),0);fm.paste(al,(zx,zy));fm=np.asarray(fm.filter(ImageFilter.MaxFilter(31)))
    cand=[(.16,.14,.022),(.86,.12,.017),(.08,.42,.014),(.93,.4,.016),(.9,.7,.013),(.12,.8,.012),(.5,.07,.014),(.3,.1,.012),(.7,.9,.011)] if not maskable else [(.2,.2,.016),(.82,.16,.013),(.13,.46,.012),(.88,.62,.012),(.5,.1,.012),(.22,.8,.011),(.8,.84,.011),(.14,.3,.011)]
    n=0
    for (x,y,r) in cand:
        X,Y=int(x*S),int(y*S);R=int(r*S*2.2)
        if fm[max(0,Y-R):Y+R,max(0,X-R):X+R].max()>0:continue
        if maskable and ((x-.5)**2+(y-.5)**2)**.5>.47:continue
        sparkle(img,X,Y,r*S);n+=1
        if n>=5:break
    return img.convert('RGB'),(zx,zy,z)
# 'any': grosse Figur
any_img,_=compose(.80,(S*.47,S*.53),False)
# 'maskable': Figur muss in den Kreis mit Radius 40 % passen
def fit_mask():
    best=None
    for hf in [x/100 for x in range(72,50,-1)]:
        th=int(S*hf);w=int(zun.width*th/zun.height)
        al=np.asarray(zun.resize((w,th),Image.BILINEAR).split()[3])>60
        ys,xs=np.nonzero(al)
        # optimal center: minimise max distance; simple search around bbox centre
        bx=(xs.min()+xs.max())/2;by=(ys.min()+ys.max())/2;bestc=None
        for dx in range(-40,41,4):
            for dy in range(-40,41,4):
                d=np.sqrt((xs-(bx+dx))**2+(ys-(by+dy))**2).max()
                if bestc is None or d<bestc[0]:bestc=(d,bx+dx,by+dy)
        if bestc[0]<=S*.405:return hf,(S/2+(w/2-bestc[1]),S/2+(th/2-bestc[2]))
    return .55,(S/2,S/2)
hf,ctr=fit_mask();print('maskable height',hf,ctr)
mask_img,_=compose(hf,ctr,True)
any_img.save('/tmp/icon/out/master_any.png');mask_img.save('/tmp/icon/out/master_mask.png')
for n,im,sz in [('icon-v2-512.png',any_img,512),('icon-v2-192.png',any_img,192),('apple-touch-icon-v2.png',any_img,180),('icon-v2-maskable-512.png',mask_img,512),('icon-v2-maskable-192.png',mask_img,192),('favicon-v2-48.png',any_img,48)]:
    im.resize((sz,sz),Image.LANCZOS).save('/tmp/icon/out/'+n,optimize=True)
print('done')
