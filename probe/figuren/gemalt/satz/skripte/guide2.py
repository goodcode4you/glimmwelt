from PIL import Image,ImageDraw,ImageEnhance,ImageChops
import json
def run(name):
    b=Image.open(f't2/basis_{name}.png').convert('RGB'); W,H=b.size; f=b.copy()
    for p in ((2,2),(W-3,2),(2,H-3),(W-3,H-3),(515,1200)): ImageDraw.floodfill(f,p,(255,0,255),thresh=30)
    fg=ImageChops.invert(Image.composite(Image.new('L',b.size,255),Image.new('L',b.size,0),Image.eval(ImageChops.difference(f,Image.new('RGB',b.size,(255,0,255))).convert('L'),lambda v:255 if v==0 else 0)))
    def region(pl):
        r=Image.new('L',b.size,0); ImageDraw.Draw(r).polygon(pl,fill=255); return ImageChops.multiply(r,fg)
    A={'L':region([(290,700),(320,712),(384,746),(378,960),(290,960)]),'R':region([(745,700),(716,712),(650,746),(652,960),(745,960)])}
    G={'L':region([(379,852),(515,852),(515,1240),(330,1240),(330,1000),(379,960)]),'R':region([(515,852),(651,852),(651,960),(700,1000),(700,1240),(515,1240)])}
    torso=fg.copy()
    for r in A.values(): torso.paste(0,(0,0),r)
    ImageDraw.Draw(torso).rectangle([330,866,700,1279],fill=0)
    def put(c,m,sy,dy,rot,br,top,cx):
        x0,_,x1,y1=m.getbbox(); box=(x0-40,top,x1+40,y1+4)
        im=ImageEnhance.Brightness(b.crop(box)).enhance(br); mk=m.crop(box); w,h=im.size; sz=(w,round(h*sy))
        im=im.resize(sz);mk=mk.resize(sz)
        if rot: im=im.rotate(rot,center=(w/2,0),resample=3,expand=0);mk=mk.rotate(rot,center=(w/2,0),resample=3)
        c.paste(im,(box[0]+cx,top+dy),mk)
    # je Schritt: Bein L (sy,dy,br), Bein R, Arm L (sy,rot,br), Arm R
    fw,bk,st,li=(1.035,0,1),(.80,0,.72),(1.0,0,1),(.86,0,.88)
    if name=='hinten': fw,bk=(.82,0,.75),(1.035,0,1)
    af,ab,n=(.80,12,1.0),(.88,-10,.85),(1,0,1)
    if name=='hinten': af,ab=(.80,-6,.85),(.95,-12,1)
    for i,(l,r,al,ar) in {1:(fw,bk,ab,af),2:(st,li,n,n),3:(bk,fw,af,ab),4:(li,st,n,n)}.items():
        c=Image.new('RGB',b.size,'white')
        order=sorted((('L',l),('R',r)),key=lambda t:t[1][0])
        for k,(sy,dy,br) in order: put(c,G[k],sy,dy,0,br,850,0)
        for k,(sy,rot,br) in (('L',al),('R',ar)): put(c,A[k],sy,0,rot if k=='L' else -rot,br,700,0)
        c.paste(b,(0,0),torso); c.save(f't2/g_{name}_{i}.png')
for n in ('vorn','hinten'): run(n)
base="Image 1 is a rough sketch of the pose, image 2 shows the finished character. Repaint image 1 as a finished clean illustration in the exact style of image 2, repairing rough edges, seams and missing outlines. Keep the exact pose of image 1: exact length and position of both legs, both shoes and both arms. {} Keep head, hair, t-shirt and yellow backpack completely identical, same position and size. Fine dark outlines, soft painted light and shadow, plain pure white background, no ground shadow."
X={'vorn':"The boy walks towards the viewer; the shorter darker leg is behind with a bent knee and lifted foot, the longer leg is in front. Same friendly face.",'hinten':"The boy is seen from behind and walks away from the viewer, no face visible; the shorter darker leg steps ahead away from the viewer."}
for n in X: json.dump([dict(n=f"gang_{n}_{i}_{s}",refs=[f"g_{n}_{i}",f"basis_{n}"],seed=s,text=base.format(X[n])) for s in (1,2) for i in (1,2,3,4)],open(f"b3_{n}.json","w"))
