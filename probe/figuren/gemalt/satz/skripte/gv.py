from PIL import Image,ImageDraw
O=(20,14,18)
src=open('guide2.py',encoding='utf8').read().split("for n in ('vorn'")[0]
src=src.replace("in {1:(fw,bk,ab,af),2:(st,li,n,n),3:(bk,fw,af,ab),4:(li,st,n,n)}","in {9:((.72,0,1),(.95,0,.95),(.55,0,1),(.55,0,1))}").replace("t2/g_{name}_{i}","t2/g_sitz_{name}")
exec(src)
for v in ('vorn','hinten'): run(v)
c=Image.open('t2/g_sitz_vorn.png'); d=ImageDraw.Draw(c); S=(255,228,200)
d.rectangle([296,735,383,900],fill='white'); d.rectangle([653,735,735,900],fill='white')
for s in (-1,1):
    a=[(512+s*158,725),(512+s*182,800),(512+s*118,850)]
    for w,k in ((72,O),(54,S)): 
        d.line(a,fill=k,width=w)
        for p in a: d.ellipse([p[0]-w/2,p[1]-w/2,p[0]+w/2,p[1]+w/2],fill=k)
    x=512+s*108; d.ellipse([x-42,814,x+42,892],fill=S,outline=O,width=8)
c.save('t2/g_sitz_vorn.png')
