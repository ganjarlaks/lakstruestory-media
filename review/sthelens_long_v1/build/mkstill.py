import sys,os,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
W,H=1920,1080
def mk(name,src,dur,label=None,fgh=960):
    im=ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    bg=im.resize((W,int(W*im.height/im.width)) if im.width/im.height>W/H else (int(H*im.width/im.height),H)).copy()
    bg=ImageOps.fit(im,(W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(40)); bg=Image.eval(bg,lambda v:int(v*0.45))
    os.makedirs(f'gfx/{name}_f',exist_ok=True); n=int(dur*30)
    F=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf',30)
    for i in range(n):
        z=1.0+0.06*i/n; h=int(fgh*z); w=int(im.width*h/im.height)
        fg=im.resize((w,h),Image.LANCZOS); c=bg.copy()
        # fit/clip into frame
        c.paste(fg,((W-w)//2,(H-h)//2))
        if label:
            d=ImageDraw.Draw(c); tw=d.textlength(label,font=F)
            d.rectangle((50,H-110,50+tw+36,H-58),fill=(0,0,0)); d.text((68,H-84),label,font=F,fill=(255,255,255),anchor='lm')
        c.save(f'gfx/{name}_f/{i:04d}.jpg',quality=93)
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-framerate','30','-i',f'gfx/{name}_f/%04d.jpg','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',f'gfx/{name}.mp4'])
    subprocess.run(['rm','-rf',f'gfx/{name}_f'])
mk('still_portrait','stills/portrait.png',8)
mk('still_troop','stills/troop.jpg',9,'Troopship at dock, about 1918. Illustration only; not the Tuscania. Library of Congress',fgh=900)
mk('still_prohib','stills/prohib.jpg',8,'Prohibition raid, New York, 1920s. Illustration. Library of Congress',fgh=900)
