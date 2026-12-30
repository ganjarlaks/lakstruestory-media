import subprocess,os,sys,shutil,re
sys.path.insert(0,'/home/claude/w4/b4')
from PIL import Image,ImageDraw,ImageFont
from gains import calc
REPO='/home/claude/lakstruestory-media/'
S='/home/claude/w4/src/'
SRC={'U':S+'U13504.mpeg','NR':S+'NR13364.mpeg','KM':S+'CAP1413.mp4','KP':S+'KEEPER.mp4'}
PRE={'NR':'yadif,scale=ih*4/3:ih,setsar=1','U':'yadif,scale=ih*4/3:ih,setsar=1','KM':'crop=iw:ih*0.94:0:ih*0.02,setsar=1'}
GR={'NR':'normalize=independence=1:strength=0.9:smoothing=24,eq=gamma=1.08:saturation=1.15,hqdn3d=2:1.5:3:3',
    'U':'normalize=independence=0.8:strength=0.8:smoothing=24,eq=gamma=1.05:saturation=1.1,hqdn3d=1.8:1.4:3:3','KM':'normalize=independence=0.5:strength=0.6:smoothing=24,eq=saturation=1.1,hqdn3d=1.5:1.2:2:2'}
AL={'NR':0.9,'U':0.7,'KM':0.5}
ASS_FONTS='/usr/share/fonts/truetype/google-fonts'
TITLE='Harry Truman : Mount St. Helens Eruption'
def run(c): subprocess.run(c,check=True)
def shot(k,ss,d,out):
    cm=''
    if k in AL:
        a,b,c=calc(SRC[k],PRE[k],ss,max(d,2),AL[k]); m=max(a,b,c); a,b,c=[round(v*min(1,1.95/m),3) for v in (a,b,c)]; cm=f"colorchannelmixer=rr={a}:gg={b}:bb={c},"
    vf=f"{PRE[k]},{cm}{GR[k]},scale=-2:1344:flags=lanczos,crop=1080:1344,unsharp=5:5:0.6:5:5:0.0,pad=1080:1920:0:0:black,fps=30,setsar=1,format=yuv420p"
    run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(ss),'-t',f'{d+0.1:.3f}','-i',SRC[k],'-vf',vf,'-frames:v',str(round(d*30)),'-an','-c:v','libx264','-preset','veryfast','-crf','16',out])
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
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
def build(name,segs,caps,v4):
    P=f'w/{name}/';shutil.rmtree(P,ignore_errors=True);os.makedirs(P)
    total=dur(v4); body=total-3.4; pieces=[]
    for i,(ad,shots) in enumerate(segs):
        for j,(k,ss,d) in enumerate(shots):
            dd=d+(0.3 if (j==len(shots)-1 and i<len(segs)-1) else 0); o=f'{P}s{i}_{j}.mp4'; shot(k,ss,dd,o); pieces.append(o)
    open(P+'v.txt','w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in pieces))
    run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i',P+'v.txt','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',P+'body.mp4'])
    im=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(im)
    d.text((540,1760),'A TRUE STORY',font=ImageFont.truetype(ASS_FONTS+'/Poppins-Bold.ttf',46),fill=(255,212,0),anchor='mm')
    d.text((540,1830),TITLE,font=ImageFont.truetype(ASS_FONTS+'/Poppins-Medium.ttf',40),fill=(255,255,255),anchor='mm');im.save(P+'foot.png')
    ass(caps,P+'c.ass')
    run(['ffmpeg','-nostdin','-v','error','-y','-i',P+'body.mp4','-i',P+'foot.png','-filter_complex',f"[0:v][1:v]overlay=0:0,subtitles={P}c.ass:fontsdir={ASS_FONTS},tpad=stop_mode=clone:stop_duration=1[v]",'-map','[v]','-t',f'{body:.3f}','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-r','30',P+'main.mp4'])
    run(['ffmpeg','-nostdin','-v','error','-y','-ss',f'{body:.3f}','-i',v4,'-an','-vf','fps=30,setsar=1,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','16',P+'close.mp4'])
    open(P+'f.txt','w').write(f"file '{os.path.abspath(P+'main.mp4')}'\nfile '{os.path.abspath(P+'close.mp4')}'\n")
    run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i',P+'f.txt','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',P+'vid.mp4'])
    run(['ffmpeg','-nostdin','-v','error','-y','-i',P+'vid.mp4','-i',v4,'-map','0:v','-map','1:a','-c:v','copy','-c:a','copy','-t',f'{total:.3f}','-movflags','+faststart',f'{name}.mp4'])
    print(name,dur(f'{name}.mp4'),total)
V4=REPO+'review/sthelens_shorts_v4/'
if __name__=='__main__':
    os.makedirs('w',exist_ok=True)
    if 'A' in sys.argv:
        build('shortA',[(9.29,[('KM',1353.2,5.4)]),(5.97,[('U',84,2.2),('NR',264.5,2.0),('NR',508.3,1.8)]),(9.29,[('NR',996,5.45),('NR',1001.45,3.84)])],
         [(0.1,1.2,"That's my life.",{"LIFE."}),(1.4,3.3,"Spirit Lake and Mount St. Helens is my life, folks.",{"LIFE,","SPIRIT","LAKE"}),(3.45,4.9,"I've lived there 50 years.",{"50"}),(4.95,5.8,"It's a part of me.",{"ME."}),
          (5.9,8.2,"Spirit Lake sat inside the danger area.",{"DANGER"}),(8.3,9.8,"Most of its residents left.",{"LEFT."}),(10.5,11.8,"Harry Truman did not.",{"NOT.","TRUMAN"}),
          (12.1,13.7,"At 8:32 on Sunday morning,",{"8:32"}),(13.8,16.7,"a magnitude 5.1 earthquake struck beneath the volcano.",{"EARTHQUAKE"}),
          (17.5,19.0,"Within 20 seconds,",{"20"}),(19.1,21.3,"the entire north face began to slide.",{"SLIDE."})],V4+'shortA.mp4')
    if 'B' in sys.argv:
        build('shortB',[(1.84,[('NR',1022,1.84)]),(6.36,[('NR',1006,3.2),('NR',1010.3,3.2)]),(3.88,[('NR',508.3,2.4),('NR',500,1.5)]),(10.53,[('NR',398,6.2),('NR',1016,4.3)])],
         [(0.0,1.9,"Fifty-seven people died.",{"FIFTY-SEVEN","DIED."}),(2.2,4.4,"On a Sunday morning in May 1980,",{"1980,"}),(4.5,6.0,"a mountain in Washington State",{}),(6.0,8.3,"lost 1,300 feet of its summit in seconds.",{"1,300"}),
          (8.9,10.4,"One of them was an old man",{"OLD"}),(10.4,12.4,"who had been told again and again to leave.",{"LEAVE."}),
          (13.0,14.1,"Six miles north,",{}),(14.2,16.8,"at an observation post called Coldwater II,",{"COLDWATER"}),(17.2,18.8,"David Johnston was on watch.",{"JOHNSTON"}),
          (19.6,21.2,"His last radio message was,",{}),(21.3,23.4,"Vancouver, Vancouver, this is it.",{"IT."})],V4+'shortB.mp4')
