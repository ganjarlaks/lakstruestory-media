import subprocess,os,sys
from PIL import Image,ImageDraw
from shots import *
items=[]
for b,l in BL.items():
    for i,(k,s,w) in enumerate(l): items.append((b,i,k,s))
ims=[]
def fr(k,t,o):
    vf='scale=320:-2'
    subprocess.run(['nice','-n','15','ffmpeg','-nostdin','-v','error','-y','-ss',f'{t}','-i',SRC[k],'-frames:v','1','-vf',vf,o],capture_output=True,timeout=180)
    return os.path.exists(o)
for n,(b,i,k,s) in enumerate(items):
    if k=='GF': continue
    o=f'/tmp/_qa_{b}_{i}.jpg'
    t=s+2.5
    if not os.path.exists(o): fr(k,t,o)
    if os.path.exists(o):
        im=Image.open(o).convert('RGB').resize((320,180)); d=ImageDraw.Draw(im); d.rectangle((0,0,120,13),fill=(0,0,0)); d.text((2,1),f'{b}.{i} {k} {int(s)}',fill=(255,255,0)); ims.append(im)
for g in range(0,len(ims),30):
    part=ims[g:g+30]; cols=6; rows=(len(part)+cols-1)//cols
    S=Image.new('RGB',(cols*320,rows*180))
    for j,im in enumerate(part): S.paste(im,((j%cols)*320,(j//cols)*180))
    S.save(f'qa/win_{g//30}.jpg',quality=72)
print('done',len(ims))
