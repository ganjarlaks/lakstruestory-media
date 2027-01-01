import subprocess,sys
from PIL import Image,ImageDraw
from shots import BL
from plan_t import *
tl,T=timeline()
L={it['name']:it['d']+F for it in tl if it['kind']!='card'}
fr=[]
for b in sys.argv[2:]:
    l=BL[b];tw=sum(w for _,_,w in l);
    for j,(k,s,w) in enumerate(l):
        if k.startswith('G'):continue
        al=L[b]*w/tw;n=max(3,int(al/0.8))
        for i in range(n):
            t=min(al*(i+.5)/n,al-.1);o=f'/tmp/k_{b}_{j}_{i}.jpg'
            subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',f'{t:.2f}','-i',f'cuts/{b}_{j}.mp4','-frames:v','1','-vf','scale=320:180:force_original_aspect_ratio=decrease,pad=320:180:(ow-iw)/2:(oh-ih)/2','-q:v','4',o])
            fr.append((f'{b}_{j} {k}{s} {t:.1f}/{al:.1f}',o))
cols=6;rows=(len(fr)+cols-1)//cols;S=Image.new('RGB',(cols*320,rows*180))
for i,(lb,o) in enumerate(fr):
    im=Image.open(o).convert('RGB');d=ImageDraw.Draw(im);d.rectangle((0,0,230,13),fill=(0,0,0));d.text((2,1),lb,fill=(255,255,0));S.paste(im,((i%cols)*320,(i//cols)*180))
S.save(sys.argv[1],quality=78);print(len(fr))
