import subprocess,os,sys,shutil
from PIL import Image,ImageDraw,ImageFont
ASS_FONTS='/usr/share/fonts/truetype/google-fonts'
SRC={'U':'src/USFS.mp4','KM':'src/KIMA.mp4','KP':'src/KEEPER.mp4','KS':'src/KSPS.mp4','NR':'src/NARA13364.mp4'}
PRE={'KM':'crop=iw:ih*0.94:0:ih*0.02,'}
TITLE='Harry Truman : Mount St. Helens Eruption'
ASSET='/home/claude/lakstruestory-media/assets/shorts_v5/'
LN={'shortB':-13.2}
def run(c): subprocess.run(c,check=True)
def shot(k,ss,d,out):
    vf=PRE.get(k,'')+"scale=-2:1344:flags=lanczos,crop=1080:1344,hqdn3d=1.5:1.5:4:4,unsharp=5:5:0.6,pad=1080:1920:0:0:black,fps=30,setsar=1,format=yuv420p"
    run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(ss),'-t',f'{d:.3f}','-i',SRC[k],'-vf',vf,'-an','-c:v','libx264','-preset','veryfast','-crf','20',out])
def wrap(t,n=27):
    out=[];cur=''
    for w in t.upper().split():
        if cur and len(cur+' '+w)>n: out.append(cur);cur=w
        else: cur=(cur+' '+w).strip()
    out.append(cur); assert len(out)<=2,t
    return out
def ts(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
def ass(caps,path):
    h="[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\nStyle: Default,Poppins,95.3,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,8,40,40,1380,1\n\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n"
    for t0,t1,tx,keys in caps:
        lines=wrap(tx); outl=[]
        for ln in lines:
            ws=[('{\\c&H00D4FF&}'+w+'{\\c&HFFFFFF&}') if w.strip('.,!?"\'') in keys else w for w in ln.split()]
            outl.append(' '.join(ws))
        h+=f"Dialogue: 0,{ts(t0)},{ts(t1)},Default,,0,0,0,,{'\\N'.join(outl)}\n"
    open(path,'w').write(h)
def card_close(path):
    im=Image.new('RGB',(1080,1920),(0,0,0));d=ImageDraw.Draw(im)
    av=Image.open(ASSET+'channel_avatar.jpg').convert('RGB').resize((260,260));m=Image.new('L',(260,260),0);ImageDraw.Draw(m).ellipse((0,0,259,259),fill=255);im.paste(av,(410,800),m)
    d.text((540,1135),'Full video at our channel',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',60),fill=(255,255,255),anchor='mm')
    im.save(path)
def card_title(path):
    im=Image.new('RGB',(1080,1920),(0,0,0));d=ImageDraw.Draw(im)
    d.text((540,640),'A TRUE STORY',font=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf',40),fill=(170,170,170),anchor='mm')
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',88)
    lines=['']
    for w in TITLE.split():
        if d.textlength((lines[-1]+' '+w).strip(),font=f)>940 and lines[-1]: lines.append(w)
        else: lines[-1]=(lines[-1]+' '+w).strip()
    y=800
    for ln in lines: d.text((540,y),ln,font=f,fill=(255,255,255),anchor='mm'); y+=108
    d.rectangle((460,y+10,620,y+18),fill=(255,212,0))
    d.text((540,y+90),'Spirit Lake, Washington  ·  1980',font=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf',40),fill=(170,170,170),anchor='mm')
    im.save(path)
def build(name,segs,caps):
    P=f'sh/{name}/';shutil.rmtree(P,ignore_errors=True);os.makedirs(P)
    pieces=[];wavs=[]
    for i,(af,a0,ad,shots) in enumerate(segs):
        for j,(k,ss,d) in enumerate(shots):
            o=f'{P}s{i}_{j}.mp4';shot(k,ss,d+(0.3 if (j==len(shots)-1 and i<len(segs)-1) else 0),o);pieces.append(o)
        run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(a0),'-t',str(ad),'-i',af,'-ar','48000','-ac','1',f'{P}a{i}.wav']);wavs.append(f'{P}a{i}.wav')
        if i<len(segs)-1:
            run(['ffmpeg','-nostdin','-v','error','-y','-f','lavfi','-t','0.3','-i','anullsrc=r=48000:cl=mono',f'{P}g{i}.wav']);wavs.append(f'{P}g{i}.wav')
    open(P+'v.txt','w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in pieces))
    open(P+'a.txt','w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in wavs))
    run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i',P+'a.txt','-c','copy',P+'voice.wav'])
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',P+'voice.wav']))
    run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i',P+'v.txt','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',P+'body.mp4'])
    # footer on black strip + captions via ASS
    im=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(im)
    d.text((540,1760),'A TRUE STORY',font=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',46),fill=(255,212,0),anchor='mm')
    d.text((540,1830),TITLE,font=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf',40),fill=(255,255,255),anchor='mm');im.save(P+'foot.png')
    ass(caps,P+'c.ass')
    run(['ffmpeg','-nostdin','-v','error','-y','-i',P+'body.mp4','-i',P+'foot.png','-filter_complex',f"[0:v][1:v]overlay=0:0,subtitles={P}c.ass:fontsdir={ASS_FONTS}[v]",'-map','[v]','-t',f'{dur:.3f}','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',P+'main.mp4'])
    card_close(P+'cl.png');card_title(P+'ti.png')
    run(['ffmpeg','-nostdin','-v','error','-y','-loop','1','-framerate','30','-t','2.0','-i',P+'ti.png','-c:v','libx264','-pix_fmt','yuv420p',P+'ti.mp4'])
    run(['ffmpeg','-nostdin','-v','error','-y','-loop','1','-framerate','30','-t','3.4','-i',P+'cl.png','-c:v','libx264','-pix_fmt','yuv420p',P+'cl.mp4'])
    run(['ffmpeg','-nostdin','-v','error','-y','-f','lavfi','-t','2.0','-i','anullsrc=r=48000:cl=mono',P+'sil.wav'])
    run(['ffmpeg','-nostdin','-v','error','-y','-i',ASSET+'vo_locked_closing.wav','-af','adelay=500:all=1,apad=whole_dur=3.4','-ar','48000','-ac','1',P+'cla.wav'])
    run(['ffmpeg','-nostdin','-v','error','-y','-i',P+'main.mp4','-i',P+'ti.mp4','-i',P+'cl.mp4','-filter_complex','[0:v]fps=30,setsar=1,format=yuv420p[x];[1:v]fps=30,setsar=1,format=yuv420p[y];[2:v]fps=30,setsar=1,format=yuv420p[z];[x][y][z]concat=n=3:v=1:a=0[v]','-map','[v]','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',P+'vid.mp4'])
    run(['ffmpeg','-nostdin','-v','error','-y','-i',P+'voice.wav','-i',P+'sil.wav','-i',P+'cla.wav','-i','music/Heart_of_Nowhere.mp3','-filter_complex',f'[0:a][1:a][2:a]concat=n=3:v=0:a=1[v];[3:a]volume=0.10,volume=1-clip(min((t-{dur:.3f})/0.25\\,({dur+2:.3f}-t)/0.25)\\,0\\,1):eval=frame,atrim=0:{dur+5.4},afade=t=out:st={dur+4.4}:d=1[m];[v][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I={LN.get(name,-13.5)}:TP=-2.5:LRA=7,alimiter=limit=0.79:level=disabled[a]','-map','[a]','-ar','48000','-c:a','aac','-b:a','192k',P+'aud.m4a'])
    run(['ffmpeg','-nostdin','-v','error','-y','-i',P+'vid.mp4','-i',P+'aud.m4a','-c:v','copy','-c:a','copy','-shortest','-movflags','+faststart',f'sh/{name}_v3.mp4'])
    print(name,dur+5.4)
if __name__=='__main__':
    if sys.argv[1]=='A':
        build('shortA',[
         ('clips/HOOK.wav',1.3,5.4,[('KM',1353.2,5.4)]),
         ('tts/out/B4.wav',0,5.97,[('U',84,2.2),('NR',264.5,2.0),('NR',508.3,1.8)]),
         ('tts/out/C1.wav',0,9.29,[('NR',996,5.45),('NR',1001.45,3.84)])],
         [(0.1,1.2,"That's my life.",{"LIFE."}),(1.4,3.3,"Spirit Lake and Mount St. Helens is my life, folks.",{"LIFE,","SPIRIT","LAKE"}),(3.45,4.9,"I've lived there 50 years.",{"50"}),(4.95,5.8,"It's a part of me.",{"ME."}),
          (5.9,8.2,"Spirit Lake sat inside the danger area.",{"DANGER"}),(8.3,9.8,"Most of its residents left.",{"LEFT."}),(10.5,11.8,"Harry Truman did not.",{"NOT.","TRUMAN"}),
          (12.1,13.7,"At 8:32 on Sunday morning,",{"8:32"}),(13.8,16.7,"a magnitude 5.1 earthquake struck beneath the volcano.",{"EARTHQUAKE"}),
          (17.5,19.0,"Within 20 seconds,",{"20"}),(19.1,21.3,"the entire north face began to slide.",{"SLIDE."})])
    else:
        build('shortB',[
         ('tts/out/H1.wav',6.81,1.84,[('NR',1022,1.84)]),
         ('tts/out/H1.wav',0,6.36,[('NR',1006,3.2),('NR',1010.3,3.2)]),
         ('tts/out/H2.wav',0,3.88,[('NR',508.3,2.4),('NR',500,1.5)]),
         ('tts/out/C4.wav',0,10.53,[('NR',398,6.2),('NR',1016,4.3)])],
         [(0.0,1.9,"Fifty-seven people died.",{"FIFTY-SEVEN","DIED."}),(2.2,4.4,"On a Sunday morning in May 1980,",{"1980,"}),(4.5,6.0,"a mountain in Washington State",{}),(6.0,8.3,"lost 1,300 feet of its summit in seconds.",{"1,300"}),
          (8.9,10.4,"One of them was an old man",{"OLD"}),(10.4,12.4,"who had been told again and again to leave.",{"LEAVE."}),
          (13.0,14.1,"Six miles north,",{}),(14.2,16.8,"at an observation post called Coldwater II,",{"COLDWATER"}),(17.2,18.8,"David Johnston was on watch.",{"JOHNSTON"}),
          (19.6,21.2,"His last radio message was,",{}),(21.3,23.4,"Vancouver, Vancouver, this is it.",{"IT."})])
