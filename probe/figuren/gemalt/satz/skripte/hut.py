import json,sys
B="strong royal blue"
F={
'cap':f"a {B} baseball cap with the visor to the front and one plain round empty white patch on the front",
'rueck':f"a {B} baseball cap worn backwards: the visor points to the back, the front shows the rounded cap with the small half-round opening and strap over the fringe",
'trucker':f"a trucker cap with a plain empty white front panel, {B} visor and {B} mesh sides and back",
'ohren':f"a {B} baseball cap with two small pointed {B} cat ears on top",
'visor':f"a {B} sun visor: only a headband with a visor to the front, open at the top so the spiky brown hair is fully visible above it",
'muetze':f"a {B} knitted wool beanie with folded brim and one big round {B} pompom on top",
'stroh':f"a natural straw hat with a wide brim and a {B} ribbon around the crown",
'schlapp':f"a soft floppy {B} fabric sun hat with a wide wavy drooping brim that does not cover the eyes",
'band':f"a {B} cloth headband around the forehead, the spiky brown hair stays fully visible above and below",
'kranz':"a flower crown of colorful blossoms in red, yellow, pink, white and violet with small green leaves, sitting on top of the hair around the head",
'lorbeer':"a golden laurel wreath with golden leaves, sitting on the hair around the head, open at the front",
'helm':f"a {B} bicycle helmet with dark air vents and a thin dark chin strap",
'zauber':f"a tall pointed {B} wizard hat with a wide brim and a plain golden band, the tip slightly bent, short enough to fit fully inside the frame",
'zipfel':f"a {B} stocking cap with white fluffy fur trim, its tip folded down to one side and ending in a white pompom",
'hase':f"a {B} headband hoop with two upright rabbit ears, {B} outside and lighter inside, short enough to fit fully inside the frame, the brown hair stays visible",
'kuerbis':"an orange pumpkin hat: a round ribbed pumpkin shape with a short green stem on top, no face on it"}
X={('cap','hinten'):"From behind no white patch and no visor are visible.",('cap','seite'):"The visor points right, the white patch is seen strongly foreshortened at the front edge.",
('rueck','seite'):"The visor points to the left, towards the back.",('rueck','hinten'):"The visor is visible at the back, pointing towards the viewer and down over the neck.",
('trucker','hinten'):"From behind only the blue mesh is visible, no white panel, no visor.",('trucker','seite'):"The visor points right, the white panel is at the front, blue mesh behind.",
('ohren','hinten'):"No visor visible from behind.",('ohren','seite'):"The visor points right.",('visor','seite'):"The visor points right.",('visor','hinten'):"Only the headband is visible from behind, no visor.",
('helm','hinten'):"No strap on the face visible.",('zipfel','hinten'):"The tip hangs to the opposite side as seen from the front."}
V={'vorn':"Front view, same face, both eyes fully visible, same gentle smile.",'seite':"Exact side profile facing right, only one eye visible, same face, eye and smile.",'hinten':"Seen exactly from behind, no face visible."}
K="Change only the headwear. The hair below it stays the same spiky dark brown hair. Head size, body, arms, legs, pose, clothes, yellow backpack, position and size in the frame stay completely identical. Plain material, no star, no logo, no letters, no text. Same painted anime style with fine dark outlines, whole headwear visible inside the frame with a margin at the top, plain pure white background, no ground shadow."
def job(n,v,s):
    t=f"Put {F[n]} on this child's head. {X.get((n,v),'')} {K} {V[v]}"; r=[f'basis_{v}']
    if v!='vorn': t="Edit image 1. "+t+" Image 2 shows the same headwear from the front: match its shape, size and colors, but keep the view and pose of image 1."; r.append(f'hut_{n}_vorn')
    return dict(n=f'm_{n}_{v}_{s}',refs=r,seed=s,text=t)
if __name__=='__main__': json.dump([job(*a.split(',')[:2],int(a.split(',')[2])) for a in sys.argv[2:]],open(sys.argv[1],'w'))
