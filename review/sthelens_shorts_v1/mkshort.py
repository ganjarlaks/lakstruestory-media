import subprocess,os,sys,json
from PIL import Image,ImageDraw,ImageFont
FD='/usr/share/fonts/truetype/google-fonts/'
SRC={'U':'src/USFS.mp4','KM':'src/KIMA.mp4','KP':'src/KEEPER.mp4','KS':'src/KSPS.mp4'}
PRE={'KM':'crop=iw:ih*0.94:0:ih*0.02,'}
TITLE='Harry Truman : Mount St. Helens Eruption'
def run(c): subprocess.run(c,check=True)
def shot(k,ss,d,out):
    vf=PRE.get(k,'')+"split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:5,eq=brightness=-0.15[bg];[b]scale=1080:-2:flags=lanczos,hqdn3d=1.5:1.5:4:4,unsharp=5:5:0.6[fg];[bg][fg]overlay=0:(H-h)/2-180,fps=30,format=yuv420p"
    run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(ss),'-t',str(d),'-i',SRC[k],'-filter_complex',vf,'-an','-c:v','libx264','-preset','veryfast','-crf','20',out])
def cap(text,keys,path):
    im=Image.new('RGBA',(1080,260),(0,0,0,0));d=ImageDraw.Draw(im)
    f=ImageFont.truetype(FD+'Poppins-Bold.ttf',68)
    words=text.upper().split(); lines=[[]]
    for w in words:
        t=' '.join(lines[-1]+[w])
        if d.textlength(t,font=f)>980 and lines[-1]: lines.append([w])
        else: lines[-1].append(w)
    y=10
    for ln in lines[:3]:
        tw=d.textlength(' '.join(ln),font=f); x=(1080-tw)/2
        for w in ln:
            col=(255,212,0,255) if w.strip('.,!?"\'') in keys else (255,255,255,255)
            for dx in(-3,0,3):
                for dy in(-3,0,3): d.text((x+dx,y+dy),w,font=f,fill=(0,0,0,255))
            d.text((x,y),w,font=f,fill=col); x+=d.textlength(w+' ',font=f)
        y+=82
    im.save(path)
def footer(path):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rectangle((0,1720,1080,1920),fill=(0,0,0,235))
    f1=ImageFont.truetype(FD+'Poppins-Bold.ttf',46);f2=ImageFont.truetype(FD+'Poppins-Medium.ttf',40)
    d.text((540,1780),'A TRUE STORY',font=f1,fill=(255,212,0),anchor='mm'); d.text((540,1850),TITLE,font=f2,fill=(255,255,255),anchor='mm')
    im.save(path)
def build(name,segs,caps):
    """segs: list of (audiofile,astart,adur,[shots]); caps:[(t0,t1,text,keys)]"""
    os.makedirs(f'sh/{name}',exist_ok=True); P=f'sh/{name}/'
    pieces=[];wavs=[];t=0
    for i,(af,a0,ad,shots) in enumerate(segs):
        for j,(k,ss,d) in enumerate(shots):
            o=f'{P}s{i}_{j}.mp4';shot(k,ss,d+(0.3 if (j==len(shots)-1 and i<len(segs)-1) else 0),o);pieces.append(o)
        run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(a0),'-t',str(ad),'-i',af,'-ar','48000','-ac','1',f'{P}a{i}.wav']);wavs.append(f'{P}a{i}.wav')
        if i<len(segs)-1:
            run(['ffmpeg','-nostdin','-v','error','-y','-f','lavfi','-t','0.3','-i','anullsrc=r=48000:cl=mono',f'{P}g{i}.wav']);wavs.append(f'{P}g{i}.wav')
    # gap extension: stretch last shot of each seg by 0.3 via tpad
    open(P+'v.txt','w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in pieces))
    open(P+'a.txt','w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in wavs))
    run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i',P+'a.txt','-c','copy',P+'voice.wav'])
    # closing card
    cl='tts/out/SHORT_CL.wav'
    Image.new('RGB',(1080,1920),(0,0,0)).save(P+'cl.png')
    im=Image.open(P+'cl.png');d=ImageDraw.Draw(im)
    d.text((540,860),'Watch the full video',font=ImageFont.truetype(FD+'Poppins-Bold.ttf',84),fill=(255,255,255),anchor='mm')
    d.text((540,980),'at our channel',font=ImageFont.truetype(FD+'Poppins-Bold.ttf',84),fill=(255,212,0),anchor='mm');im.save(P+'cl.png')
    run(['ffmpeg','-nostdin','-v','error','-y','-loop','1','-framerate','30','-t','3.4','-i',P+'cl.png','-c:v','libx264','-pix_fmt','yuv420p',P+'cl.mp4'])
    run(['ffmpeg','-nostdin','-v','error','-y','-i',cl,'-af','apad=whole_dur=3.4','-ar','48000','-ac','1',P+'cla.wav'])
    run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i',P+'v.txt','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',P+'body.mp4'])
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',P+'voice.wav']))
    # overlays
    footer(P+'foot.png'); ins=['-i',P+'body.mp4','-i',P+'foot.png'];fc='[0:v][1:v]overlay=0:0[v0]';cur='v0'
    for n,(t0,t1,tx,keys) in enumerate(caps):
        cap(tx,keys,f'{P}c{n}.png');ins+=['-i',f'{P}c{n}.png']
        fc+=f";[{cur}][{n+2}:v]overlay=0:1330:enable='between(t,{t0},{t1})'[v{n+1}]";cur=f'v{n+1}'
    run(['ffmpeg','-nostdin','-v','error','-y']+ins+['-filter_complex',fc,'-map',f'[{cur}]','-t',f'{dur:.3f}','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',P+'main.mp4'])
    run(['ffmpeg','-nostdin','-v','error','-y','-i',P+'main.mp4','-i',P+'cl.mp4','-filter_complex','[0:v]fps=30,setsar=1,format=yuv420p[x];[1:v]fps=30,setsar=1,format=yuv420p[y];[x][y]concat=n=2:v=1:a=0[v]','-map','[v]','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',P+'vid.mp4'])
    run(['ffmpeg','-nostdin','-v','error','-y','-i',P+'voice.wav','-i',P+'cla.wav','-i','music/Heart_of_Nowhere.mp3','-filter_complex',f'[0:a][1:a]concat=n=2:v=0:a=1[v];[2:a]volume=0.10,atrim=0:{dur+3.4+1},afade=t=out:st={dur+2.4}:d=1[m];[v][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14.6:TP=-2.4:LRA=7[a]','-map','[a]','-ar','48000','-c:a','aac','-b:a','192k',P+'aud.m4a'])
    run(['ffmpeg','-nostdin','-v','error','-y','-i',P+'vid.mp4','-i',P+'aud.m4a','-c:v','copy','-c:a','copy','-shortest','-movflags','+faststart',f'sh/{name}.mp4'])
    print(name,dur+3.4)
if __name__=='__main__':
    which=sys.argv[1]
    if which=='A':
        build('shortA',[
         ('clips/HOOK.wav',1.3,5.4,[('KM',179.1,5.4)]),
         ('tts/out/B4.wav',0,5.97,[('KM',152,2),('U',84,2),('KM',160,2)]),
         ('tts/out/C1.wav',0,9.29,[('KM',236,3.1),('KP',1020,3.1),('KM',264,3.1)])],
         [(0.15,1.3,"That's my life.",{"LIFE."}),(1.4,3.3,"Spirit Lake and Mount St. Helens is my life, folks.",{"LIFE,","SPIRIT","LAKE"}),(3.4,5.4,"I've lived there 50 years.",{"50"}),
          (5.9,8.0,"Most of its residents left.",{"LEFT."}),(10.3,11.8,"Harry Truman did not.",{"NOT.","TRUMAN"}),
          (12.1,16.5,"At 8:32 on Sunday morning, an earthquake struck.",{"8:32","EARTHQUAKE"}),(17.5,21.2,"Within twenty seconds the entire north face began to slide.",{"SLIDE.","TWENTY"})])
    else:
        build('shortB',[
         ('tts/out/H1.wav',6.81,1.84,[('KP',1020,1.84)]),
         ('tts/out/H1.wav',0,6.36,[('KM',248,3.2),('KM',272,3.2)]),
         ('tts/out/H2.wav',0,3.88,[('U',360,2),('U',365,1.9)]),
         ('tts/out/C4.wav',0,10.53,[('U',296,4),('U',304,3),('U',270,3.6)])],
         [(0.0,1.9,"Fifty-seven people died.",{"FIFTY-SEVEN","DIED."}),(2.3,8.4,"A Sunday in May, 1980. A mountain lost 1,300 feet of its summit.",{"1,300","1980."}),
          (8.9,12.7,"One was an old man told to leave.",{"OLD","LEAVE."}),(19.6,23.4,"Vancouver, Vancouver, this is it.",{"IT."}),(13.1,18.8,"David Johnston was on watch, six miles north.",{"JOHNSTON"})])
