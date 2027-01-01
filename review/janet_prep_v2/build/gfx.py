import subprocess,sys,math
from PIL import Image,ImageDraw,ImageFont
FD='/usr/share/fonts/truetype/google-fonts/'
W,H=1920,1080
GOLD=(255,212,0); WHITE=(255,255,255); GREY=(150,150,150); DG=(70,70,70)
def F(n,s,var=None):
    f=ImageFont.truetype(FD+n,s)
    if var:
        try: f.set_variation_by_name(var)
        except Exception: pass
    return f
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def fade(t,t0,d=0.5): return ease((t-t0)/d)
EV=[ # (key, decimal year, date label, text)
 ('sep04',2004.72,'22 Sep 2004','Fine of $550,000 proposed'),
 ('mar06',2006.2,'Mar 2006','Fine made final; CBS appeals'),
 ('jun06',2006.45,'15 Jun 2006','Law raises the maximum to $325,000'),
 ('jul08',2008.55,'21 Jul 2008','Third Circuit throws out the fine'),
 ('y09',2009.5,'2009','Supreme Court sends the case back'),
 ('nov11',2011.85,'Nov 2011','Third Circuit again, 2 to 1'),
 ('jun12',2012.5,'29 Jun 2012','Supreme Court declines to hear the appeal'),
]
X0,X1=200,1720; Y=560
def xof(y): return X0+(y-2004)/(2013-2004)*(X1-X0)
def timeline(t,reveal,dim):
    im=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(im)
    d.text((960,170),'THE CASE IN DATES',font=F('Poppins-Medium.ttf',30),fill=GOLD,anchor='mm')
    d.rectangle((890,205,1030,208),fill=GOLD)
    d.rectangle((X0,Y-2,X1,Y+2),fill=DG)
    for yr in range(2004,2013):
        x=xof(yr); d.rectangle((x-1,Y-10,x+1,Y+10),fill=(110,110,110)); d.text((x,Y+38),str(yr),font=F('Poppins-Regular.ttf',26),fill=(120,120,120),anchor='mm')
    for i,(k,yr,dl,tx) in enumerate(EV):
        if k not in reveal and k not in dim: continue
        a=1.0 if k in dim else fade(t,reveal[k])
        if a<=0: continue
        col=tuple(int(c*a*(0.45 if k in dim else 1)) for c in (GOLD if k not in dim else GOLD))
        wc=tuple(int(c*a*(0.55 if k in dim else 1)) for c in WHITE)
        x=xof(yr); up=(i%2==0); ys=Y-(120 if up else -150)
        d.line((x,Y,x,ys),fill=col,width=2)
        r=int(11*a+4); d.ellipse((x-r,Y-r,x+r,Y+r),fill=col)
        yy=ys-(115 if up else -60)
        if up: d.text((x,yy-22),dl,font=F('Poppins-Medium.ttf',30),fill=col,anchor='mm')
        d.text((x,yy+(22 if up else -22)+ (0)),'',font=F('Poppins-Regular.ttf',26),fill=wc,anchor='mm')
        # text wrapped to two lines
        words=tx.split(); lines=[];c=''
        for w in words:
            z=(c+' '+w).strip()
            if d.textlength(z,font=F('Poppins-Regular.ttf',27))<=300: c=z
            else: lines.append(c); c=w
        lines.append(c)
        if up:
            for j,ln in enumerate(lines):
                d.text((x,yy+22+j*32),ln,font=F('Poppins-Regular.ttf',27),fill=wc,anchor='mm')
        else:
            for j,ln in enumerate(lines):
                d.text((x,ys+30+j*32),ln,font=F('Poppins-Regular.ttf',27),fill=wc,anchor='mm')
            d.text((x,ys+30+len(lines)*32+10),dl,font=F('Poppins-Medium.ttf',30),fill=col,anchor='mm')
    return im
def fine(t):
    im=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(im)
    d.text((960,210),'THE PROPOSED FINE',font=F('Poppins-Medium.ttf',30),fill=GOLD,anchor='mm'); d.rectangle((890,245,1030,248),fill=GOLD)
    n=int(round(20*ease(t/2.2))); tot=n*27500
    d.text((520,540),str(n),font=F('Lora-Variable.ttf',170,'Bold'),fill=WHITE,anchor='mm')
    d.text((520,680),'stations',font=F('Poppins-Regular.ttf',34),fill=GREY,anchor='mm')
    d.text((840,540),'×',font=F('Poppins-Regular.ttf',90),fill=GOLD,anchor='mm')
    d.text((1120,540),'$27,500',font=F('Lora-Variable.ttf',120,'Bold'),fill=WHITE,anchor='mm')
    d.text((1120,680),'legal maximum each',font=F('Poppins-Regular.ttf',34),fill=GREY,anchor='mm')
    a=fade(t,2.4,0.5)
    if a>0:
        c=tuple(int(v*a) for v in GOLD); d.rectangle((300,790,1620,793),fill=tuple(int(v*a) for v in DG))
        d.text((960,900),'= $%s'%format(tot,','),font=F('Lora-Variable.ttf',130,'Bold'),fill=c,anchor='mm')
    return im
def render(out,dur,fn):
    n=int(dur*30)
    p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-threads','1',out],stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(fn(i/30).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    name=sys.argv[1]; dur=float(sys.argv[2]); L=dur
    if name=='D6': render('r/gfx_D6.mp4',dur,fine)
    if name=='D9b':
        rv={'sep04':0.4,'mar06':2.2,'jun06':3.8,'jul08':5.6}
        render('r/gfx_D9b.mp4',dur,lambda t:timeline(t,rv,set()))
    if name=='D11':
        rv={'y09':0.6,'nov11':3.0,'jun12':5.4}
        render('r/gfx_D11.mp4',dur,lambda t:timeline(t,rv,{'sep04','mar06','jun06','jul08'}))
