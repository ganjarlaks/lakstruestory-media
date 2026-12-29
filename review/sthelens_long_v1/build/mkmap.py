import shapefile,math,subprocess,os,sys
from PIL import Image,ImageDraw,ImageFont
FD='/usr/share/fonts/truetype/google-fonts/'
W,H=1920,1080
sf=shapefile.Reader('/tmp/gpw/geopandas/datasets/naturalearth_lowres/naturalearth_lowres')
polys=[]
for sr in sf.shapeRecords():
    if sr.record[-2] in ('United States of America',) or 'United States' in str(sr.record):
        pts=sr.shape.points; parts=list(sr.shape.parts)+[len(pts)]
        for a,b in zip(parts[:-1],parts[1:]): polys.append(pts[a:b])
LON0,LON1,LAT0,LAT1=-126,-65,23,50.5
k=math.cos(math.radians(38))
sx=1700/((LON1-LON0)*k); sy=860/(LAT1-LAT0); s=min(sx,sy)
ox=(W-(LON1-LON0)*k*s)/2; oy=150
def P(lon,lat): return (ox+(lon-LON0)*k*s, oy+(LAT1-lat)*s)
ps=[[P(x,y) for x,y in p if x<-60 and 'x' ] for p in polys if max(x for x,y in p)<-60 and min(y for x,y in p)>20 or True]
ps=[[P(x,y) for x,y in p] for p in polys if any(-126<=x<=-65 and 23<=y<=50 for x,y in p)]
def fnt(n,sz): return ImageFont.truetype(FD+n,sz)
GOLD=(255,212,0)
WV=P(-81.1,38.5); WA=P(-122.19,46.25)
def base():
    im=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(im)
    for p in ps:
        if len(p)>2: d.polygon(p,fill=(34,34,34),outline=(70,70,70))
    return im,d
def lab(d,xy,t,sub,anchor='l'):
    d.text(xy,t,font=fnt('Poppins-Bold.ttf',46),fill=(255,255,255),anchor=anchor+'s')
    d.text((xy[0],xy[1]+44),sub,font=fnt('Poppins-Regular.ttf',34),fill=GOLD,anchor=anchor+'s')
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def dot(d,p,r,fill=GOLD):
    d.ellipse((p[0]-r,p[1]-r,p[0]+r,p[1]+r),fill=fill)
def pulse(d,p,t):
    for i in range(2):
        u=((t*0.9+i*0.5)%1); r=14+60*u; a=int(255*(1-u))
        d.ellipse((p[0]-r,p[1]-r,p[0]+r,p[1]+r),outline=(a,int(a*0.83),0),width=3)
def mk(name,dur,fn):
    os.makedirs(f'gfx/{name}_f',exist_ok=True); n=int(dur*30)
    for i in range(n):
        im,d=base(); fn(d,im,i/30.0); im.save(f'gfx/{name}_f/{i:04d}.png')
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-framerate','30','-i',f'gfx/{name}_f/%04d.png','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',f'gfx/{name}.mp4'])
    subprocess.run(['rm','-rf',f'gfx/{name}_f'])
def A(d,im,t):
    dot(d,WV,14); pulse(d,WV,t)
    lab(d,(WV[0]+40,WV[1]-30),'1896','Born near Ivydale, West Virginia')
    u=ease((t-3.0)/3.0)
    if u>0:
        x=WV[0]+(WA[0]-WV[0])*u; y=WV[1]+(WA[1]-WV[1])*u-90*math.sin(math.pi*u)
        prev=None
        for j in range(0,int(u*60)+1):
            v=j/60; px=WV[0]+(WA[0]-WV[0])*v; py=WV[1]+(WA[1]-WV[1])*v-90*math.sin(math.pi*v)
            if prev: d.line((prev,(px,py)),fill=GOLD,width=5)
            prev=(px,py)
        dot(d,(x,y),10)
    if t>6.0:
        dot(d,WA,14); lab(d,(WA[0]+40,WA[1]+70),'1907','Family moves to Washington State')
def B(d,im,t):
    dot(d,WA,14); pulse(d,WA,t)
    lab(d,(WA[0]+40,WA[1]+70),'1926','Spirit Lake, at the foot of Mount St. Helens')
def A0(d,im,t):
    dot(d,WV,14); pulse(d,WV,t); lab(d,(WV[0]+40,WV[1]-30),'1896','Born near Ivydale, West Virginia')
def A1(d,im,t):
    dot(d,WV,14); lab(d,(WV[0]+40,WV[1]-30),'1896','Born near Ivydale, West Virginia')
    u=ease(t/2.5); prev=None
    for j in range(0,int(u*60)+1):
        v=j/60; px=WV[0]+(WA[0]-WV[0])*v; py=WV[1]+(WA[1]-WV[1])*v-90*math.sin(math.pi*v)
        if prev: d.line((prev,(px,py)),fill=GOLD,width=5)
        prev=(px,py)
    if u>0.01: dot(d,prev,10)
    if t>2.5: dot(d,WA,14); pulse(d,WA,t); lab(d,(WA[0]+40,WA[1]+70),'1907','Family moves to Washington State')
which=sys.argv[1]
if which=='A0': mk('map_a0',11.0,A0)
elif which=='A1': mk('map_a1',7.0,A1)
else: mk('map_b',6.0,B)
