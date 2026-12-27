import json,urllib.request,urllib.parse,time,sys,pathlib
U='http://127.0.0.1:8188'
def post(j):
    w,h=1024,1280
    g={"1":("UNETLoader",dict(unet_name="flux-2-klein-4b.safetensors",weight_dtype="default")),"2":("CLIPLoader",dict(clip_name="qwen_3_4b.safetensors",type="flux2",device="default")),"3":("VAELoader",dict(vae_name="flux2-vae.safetensors")),
    "7":("CLIPTextEncode",dict(clip=["2",0],text=j['text'])),"8":("ConditioningZeroOut",dict(conditioning=["7",0])),
    "13":("EmptyFlux2LatentImage",dict(width=w,height=h,batch_size=1)),"14":("Flux2Scheduler",dict(steps=6,width=w,height=h)),"15":("RandomNoise",dict(noise_seed=j['seed'])),"16":("KSamplerSelect",dict(sampler_name="euler")),
    "17":("SamplerCustomAdvanced",dict(noise=["15",0],guider=["12",0],sampler=["16",0],sigmas=["14",0],latent_image=["13",0])),"18":("VAEDecode",dict(samples=["17",0],vae=["3",0])),"19":("SaveImage",dict(images=["18",0],filename_prefix="glimmwelt_figur/"+j['n']))}
    p,q=["7",0],["8",0]
    for k,r in enumerate(j['refs']):
        a=str(30+k*10)
        g[a]=("LoadImage",dict(image=r)); g[a+'v']=("VAEEncode",dict(pixels=[a,0],vae=["3",0]))
        g[a+'p']=("ReferenceLatent",dict(conditioning=p,latent=[a+'v',0])); g[a+'n']=("ReferenceLatent",dict(conditioning=q,latent=[a+'v',0]))
        p,q=[a+'p',0],[a+'n',0]
    g["12"]=("CFGGuider",dict(model=["1",0],positive=p,negative=q,cfg=1.0))
    b={k:dict(class_type=c,inputs=i) for k,(c,i) in g.items()}
    return json.load(urllib.request.urlopen(urllib.request.Request(U+'/prompt',json.dumps({'prompt':b}).encode(),{'Content-Type':'application/json'})))['prompt_id']
import subprocess
J=json.load(open(sys.argv[1],encoding='utf8'))
for r in {r for j in J for r in j['refs']}: subprocess.run(['curl','-sSf','-F',f'image=@t2/{r}.png;filename=t2_{r}.png','-F','overwrite=true',U+'/upload/image'],stdout=subprocess.DEVNULL,check=True)
for j in J:
    j['refs']=['t2_'+r+'.png' for r in j['refs']]
for j in J: #json.load(open(sys.argv[1],encoding='utf8')):
    t=time.time(); i=post(j); h=None
    while not h: time.sleep(.5); h=json.load(urllib.request.urlopen(f'{U}/history/{i}')).get(i)
    im=h.get('outputs',{}).get('19',{}).get('images')
    if im: pathlib.Path('t2/'+j['n']+'.png').write_bytes(urllib.request.urlopen(f'{U}/view?'+urllib.parse.urlencode(im[0])).read()); print(j['n'],round(time.time()-t,1),'s',flush=True)
    else: print('ERR',j['n'],json.dumps(h['status'])[:500],flush=True)
