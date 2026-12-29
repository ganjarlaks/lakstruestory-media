from PIL import Image, ImageDraw, ImageFont
FD='/usr/share/fonts/truetype/google-fonts/'
W,H=1920,1080
GOLD=(255,212,0); WHITE=(255,255,255); GREY=(150,150,150); DG=(70,70,70)
AV=Image.open('/home/claude/lakstruestory-media/review/lts_channel_avatar_UCeAZvL0yM_ZOl0AIft4_p9w.jpg').convert('RGB')
def font(name,size,var=None):
    f=ImageFont.truetype(FD+name,size)
    if var:
        try: f.set_variation_by_name(var)
        except Exception as e: print('var',e)
    return f
def spaced(d,cy,text,f,fill,track,cx=960):
    ws=[d.textlength(c,font=f) for c in text]; tot=sum(ws)+track*(len(text)-1)
    x=cx-tot/2
    for c,w in zip(text,ws):
        d.text((x,cy),c,font=f,fill=fill,anchor='lm'); x+=w+track
def logo(im,cy,size):
    l=AV.resize((size,size),Image.LANCZOS); im.paste(l,(960-size//2,cy-size//2))
def rule(d,cy,w,fill,t=3): d.rectangle((960-w//2,cy-t//2,960+w//2,cy+t//2),fill=fill)
def center(d,cy,text,f,fill): d.text((960,cy),text,font=f,fill=fill,anchor='mm')
def opening(out,name,title,place,warn,ws=26,wstep=40,wy=919):
    im=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(im)
    logo(im,205,222)
    spaced(d,402,'A TRUE STORY',font('Poppins-Medium.ttf',34),GOLD,14)
    rule(d,440,140,GOLD)
    center(d,527,name,font('Lora-Italic-Variable.ttf',56),GREY)
    center(d,650,title,font('Lora-Variable.ttf',100 if len(title)<34 else 84,'Bold'),WHITE)
    rule(d,748,840,DG,2)
    spaced(d,815,place,font('Poppins-Regular.ttf',31),(110,110,110),8)
    for i,(t,c) in enumerate(warn):
        center(d,wy+wstep*i,t,font('Poppins-Regular.ttf',ws),c)
    im.save(out)
def chapter(out,label,title,n):
    im=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(im)
    spaced(d,321,label,font('Poppins-Medium.ttf',24),GOLD,10)
    rule(d,370,60,GOLD,2)
    center(d,519,title,font('Lora-Variable.ttf',92,'Bold'),WHITE)
    spaced(d,660,n,font('Poppins-Regular.ttf',22),(90,90,90),8)
    im.save(out)
def closing(out,text):
    im=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(im)
    if isinstance(text,(list,tuple)):
        for i,t in enumerate(text): center(d,240+80*i,t,font('Lora-Variable.ttf',66,'Bold'),WHITE)
    else: center(d,280,text,font('Lora-Variable.ttf',66,'Bold'),WHITE)
    rule(d,390,140,(120,100,0),2)
    logo(im,795,182)
    im.save(out)
def refs(out,lines,note,nsize=22):
    im=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(im)
    logo(im,150,120)
    spaced(d,300,'RESEARCH REFERENCES',font('Poppins-Medium.ttf',26),GOLD,10)
    rule(d,340,140,(120,100,0),2)
    n=len(lines); fs=28 if n<=9 else 25; step=fs*1.62
    y0=400
    for i,t in enumerate(lines):
        center(d,int(y0+i*step),t,font('Poppins-Regular.ttf',fs),(215,215,215))
    for j,nt in enumerate(note if isinstance(note,(list,tuple)) else [note]):
        center(d,int(y0+n*step+50+nsize*1.6*j),nt,font('Poppins-Regular.ttf',nsize),(150,150,150))
    im.save(out)
if __name__=='__main__':
    opening('cards/open.png','Jeffrey Epstein','The Deal, The Arrest, The Cell','NEW YORK AND FLORIDA  ·  2005 TO 2023',
      [('The film discusses the sexual abuse of minors and a death in custody.',WHITE),('It shows no victims and no scene photographs. Viewer discretion is advised.',(150,150,150))])
    for i,(l,t) in enumerate([('CHAPTER ONE','The Deal'),('CHAPTER TWO','The Arrest'),('CHAPTER THREE','The Cell')]):
        chapter(f'cards/ch{i+1}.png',l,t,f'{i+1}  /  3')
    closing('cards/close1.png','One deal ended a case. One night ended the trial.')

def refs2(out,lines,note,fs=21):
    im=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(im)
    logo(im,100,100)
    spaced(d,205,'RESEARCH REFERENCES',font('Poppins-Medium.ttf',24),GOLD,10)
    rule(d,238,140,(120,100,0),2)
    half=(len(lines)+1)//2; step=int(fs*1.75); y0=290
    for ci,col in enumerate((lines[:half],lines[half:])):
        x=480 if ci==0 else 1440
        for i,t in enumerate(col): d.text((x,y0+i*step),t,font=font('Poppins-Regular.ttf',fs),fill=(215,215,215),anchor='mm')
    yn=y0+half*step+30
    for j,nt in enumerate(note): d.text((960,yn+j*34),nt,font=font('Poppins-Regular.ttf',22),fill=(150,150,150),anchor='mm')
    im.save(out)
