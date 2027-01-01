import sys,subprocess,os
from PIL import Image,ImageDraw
url,name,start,end,step=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5])
ts=[];t=start
while t<end: ts.append(t); t+=step
ims=[]
for t in ts:
    o=f'/tmp/_f_{name}_{int(t)}.jpg'
    subprocess.run(['nice','-n','10','ffmpeg','-nostdin','-v','error','-y','-ss',str(t),'-i',url,'-frames:v','1','-vf','scale=320:-2',o],capture_output=True,timeout=120)
    if os.path.exists(o):
        im=Image.open(o).convert('RGB'); d=ImageDraw.Draw(im); d.rectangle((0,0,70,14),fill=(0,0,0)); d.text((2,1),f'{int(t)}s',fill=(255,255,0)); ims.append(im)
cols=6; rows=(len(ims)+cols-1)//cols; w,h=320,max(i.height for i in ims)
S=Image.new('RGB',(cols*w,rows*h))
for k,im in enumerate(ims): S.paste(im,((k%cols)*w,(k//cols)*h))
S.save(f'sheets/{name}.jpg',quality=70); print(name,len(ims))
