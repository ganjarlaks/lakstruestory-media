import os,subprocess,math,shutil
from PIL import Image,ImageDraw,ImageFont
FD='/usr/share/fonts/truetype/google-fonts/'
W,H=1920,1080
GOLD=(255,212,0);WH=(255,255,255);GR=(170,170,170)
def F(n,s): return ImageFont.truetype(FD+n,s)
def fade(t,t0,d=0.5): return max(0,min(1,(t-t0)/d))
def col(c,a): return tuple(int(v*a) for v in c)
def render(name,dur,fn):
    d=f'gfx/{name}_f'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
    for i in range(int(dur*30)):
        im=Image.new('RGB',(W,H),(0,0,0)); fn(ImageDraw.Draw(im),i/30); im.save(f'{d}/{i:04d}.jpg',quality=92)
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-framerate','30','-i',f'{d}/%04d.jpg','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',f'gfx/{name}.mp4'],check=True)
    shutil.rmtree(d)
def lines(spec):
    def fn(d,t):
        for txt,font,sz,c,y,t0 in spec:
            a=fade(t,t0)
            if a>0: d.text((960,y),txt,font=F(font,sz),fill=col(c,a),anchor='mm')
    return fn
P='Poppins-Bold.ttf';M='Poppins-Medium.ttf';R='Poppins-Regular.ttf'
render('card_birth',4.5,lines([('c. 1896',P,120,GOLD,380,0.2),('Born in West Virginia',M,64,WH,560,1.0),('He never knew his birthday, so he picked one: October 30',R,44,GR,680,2.2)]))
render('card_army',6.5,lines([('1917 to 1919',P,110,GOLD,330,0.2),('U.S. Army, 100th Aero Squadron mechanic',M,56,WH,520,1.0),('His troopship, the SS Tuscania,',R,48,GR,660,2.6),('was torpedoed off Ireland. He survived.',R,48,GR,730,3.2)]))
render('card_prohib',5.5,lines([('The 1920s',P,110,GOLD,360,0.2),('Prohibition',M,70,WH,540,1.0),('By his own telling, he smuggled liquor up from California',R,46,GR,680,2.2)]))
render('card_blackburn',6.5,lines([('REID BLACKBURN',P,100,WH,400,0.2),('Photographer',M,56,GOLD,540,1.0),('National Geographic and The Columbian',R,46,GR,640,1.6),('He was about eight miles from the crater',R,46,GR,740,3.0)]))
render('card_landsburg',6.8,lines([('ROBERT LANDSBURG',P,100,WH,400,0.2),('Photographer',M,56,GOLD,540,1.0),('He shielded his film with his own body',R,46,GR,640,1.6),('The film survived',P,56,WH,760,3.4)]))
render('redzone',5.0,lines([('RED ZONE',P,130,(255,70,70),330,0.1),('No entry without a pass',M,62,WH,520,0.8),('$500 fine or six months in jail',P,62,GOLD,640,2.0),('Declared April 30, 1980',R,40,GR,780,3.0)]))
# Coldwater schematic
def cw(d,t):
    a=fade(t,0.1)
    cx,cy=960,760
    d.polygon([(cx-90,cy+60),(cx,cy-60),(cx+90,cy+60)],fill=col((90,90,90),a),outline=col(GR,a))
    d.text((cx,cy+110),'Mount St. Helens crater',font=F(R,40),fill=col(GR,a),anchor='mm')
    b=fade(t,1.0)
    px,py=cx-180,cy-380
    d.line((cx-70,cy-40,px,py),fill=col(GOLD,b),width=5)
    d.ellipse((px-16,py-16,px+16,py+16),fill=col(GOLD,b))
    d.text((px-40,py-40),'Coldwater II observation post',font=F(P,48),fill=col(WH,b),anchor='rm')
    c=fade(t,2.2)
    d.text((px+60,(py+cy)//2-30),'about 6 miles (10 km)',font=F(M,50),fill=col(GOLD,c),anchor='lm')
    e=fade(t,3.4)
    d.text((960,170),'David Johnston, USGS volcanologist, on watch',font=F(M,52),fill=col(WH,e),anchor='mm')
    d.text((960,1030),'Schematic, not to scale. North is up.',font=F(R,34),fill=col(GR,a),anchor='mm')
    d.text((1700,150),'N',font=F(P,60),fill=col(GR,a),anchor='mm')
render('coldwater',6.0,cw)
print('ok')
