import json,sys
F={ # name: (vorn, seite, hinten)
'kurz':"a classic short boy's haircut: smooth flat hair close to the head, short fringe ending above the eyebrows, sides cut very short above the ears, ears completely free, no hair below the ears",
'stoppel':"a very short buzz cut, only a few millimeters of hair following the round skull, clear hairline, ears free",
'seite':"short smooth hair with a clear side parting, hair combed over to one side, ears free",
'wuschel':"messy, fluffy, tousled medium-short hair with thick rounded tufts in all directions, not taller than the original hair, no thin single hairs",
'afro':"a big, perfectly round afro with fine dense soft texture, one large smooth ball shape, no single curls visible",
'iro':"a short mohawk: a low spiky strip of hair, about as high as a hand, from forehead to nape in the middle, not taller than the original hair, both sides of the head shaved to very short stubble, ears free",
'bob':"a smooth chin-length bob with a straight fringe, ends curving slightly inwards",
'wellen':"shoulder-length hair with soft big smooth waves and a side-swept fringe, one closed compact shape without gaps, ending at the shoulders, not curly",
'pferd':"hair combed back smoothly with a soft fringe into one single ponytail at the back of the head, no bun",
'bun':"hair combed up smoothly with a soft fringe into one single round bun high on the back of the head",
'doppeldutt':"hair combed up with a soft fringe into two round buns, one on the upper left and one on the upper right side of the head",
'lang':"long straight smooth hair with a soft fringe that ends at mid-back, at the height of the shirt sleeves' hem, clearly above the waist"}
X={('pferd','vorn'):"From the front the ponytail is hidden behind the head: only smooth combed-back hair with the fringe is visible, no bun, nothing beside the neck.",('pferd','seite'):"The one ponytail hangs down behind the head on the left side of the image, ending above the backpack.",('pferd','hinten'):"The one ponytail hangs down in the middle of the back of the head, ending at the top of the backpack.",
('bun','seite'):"The one bun sits at the upper back of the head, on the left side of the image.",('bun','hinten'):"The one bun sits in the middle of the upper back of the head.",
('doppeldutt','seite'):"In this side view only the one near bun is visible, on top of the head slightly behind the middle.",
('lang','seite'):"All the hair falls behind the shoulder over the back, nothing hangs in front of the chest.",('lang','hinten'):"The hair falls over the upper part of the backpack and ends in the middle of the backpack.",
('iro','seite'):"The mohawk strip runs along the top of the head from the forehead to the nape, the visible side of the head is shaved.",('iro','hinten'):"The mohawk strip runs down the middle of the back of the head to the nape, left and right are shaved."}
V={'vorn':"Front view, same face, eyes, ears and gentle smile.",'seite':"Exact side profile facing right, only one eye visible, same face, eye and smile.",'hinten':"Seen exactly from behind, no face visible."}
K="Change only the hair. The hair color stays exactly the same dark brown as in image 1, with soft painted highlights. Head size and shape, body, arms, legs, pose, clothes, yellow backpack, position and size in the frame stay completely identical. Same painted anime style with fine dark outlines, whole hair visible inside the frame, plain pure white background, no ground shadow, no hair ties or accessories."
def job(n,v,s):
    t=f"Give this child {F[n]}. {X.get((n,v),'')} {K} {V[v]}"; r=[f'basis_{v}']
    if v!='vorn': t="Edit image 1. "+t+" Image 2 shows the same hairstyle from the front: match its length, shape and color, but keep the view and pose of image 1."; r.append(f'haar2_{n}_vorn')
    return dict(n=f'h_{n}_{v}_{s}',refs=r,seed=s,text=t)
if __name__=='__main__':
    json.dump([job(*a.split(',')[:2],int(a.split(',')[2])) for a in sys.argv[2:]],open(sys.argv[1],'w'))
