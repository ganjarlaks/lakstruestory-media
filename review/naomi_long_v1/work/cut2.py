import subprocess,os,sys
from shots import *
from plan_t import narlen,CLIPS,pre,POST,F,GAP
os.makedirs('cuts',exist_ok=True)
only=set(sys.argv[1:])
def run(cmd,out):
    r=subprocess.run(cmd+[out+'.t.mp4'],capture_output=True,text=True)
    if r.returncode or not os.path.exists(out+'.t.mp4'): print('FAIL',out,r.stderr[-300:]); return
    os.rename(out+'.t.mp4',out)
def cut1(key,s,dur,out):
    if key in GFX:
        p=GFX[key]
        if key.startswith('PH'):
            n=int(dur*30)
            vf=f"scale=2560:1440,zoompan=z='1+0.10*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1920x1080:fps=30,format=yuv420p"
            run(['nice','-n','15','ffmpeg','-nostdin','-v','error','-y','-loop','1','-framerate','30','-i',p,'-vf',vf,'-frames:v',str(n),'-c:v','libx264','-crf','16','-preset','veryfast','-threads','1'],out)
        else:
            run(['nice','-n','15','ffmpeg','-nostdin','-v','error','-y','-loop','1','-framerate','30','-i',p,'-t',f'{dur:.3f}','-vf','scale=1920:1080,setsar=1,format=yuv420p','-c:v','libx264','-crf','16','-preset','veryfast','-threads','1'],out)
        return
    f=FLT[key]; vf=['-vf',f+',setsar=1'] if f!='null' else ['-vf','setsar=1']
    run(['nice','-n','15','ffmpeg','-nostdin','-v','error','-y','-ss',f'{max(0,s):.3f}','-t',f'{dur:.3f}','-i',SRC[key],'-an']+vf+['-c:v','libx264','-crf','16','-preset','veryfast','-threads','1'],out)
for b,l in BL.items():
    if only and b not in only: continue
    isclip=b in CLIPDEF
    if not isclip and not os.path.exists(f'tts/out/{b}.wav'): continue
    L=(CLIPS[b]+pre(b)+POST+F) if isclip else narlen(b)+GAP+F
    tw=sum(w for _,_,w in l)
    for i,(k,s,w) in enumerate(l):
        out=f'cuts/{b}_{i}.mp4'
        if os.path.exists(out): continue
        piece=L*w/tw
        if isclip: s0=s-pre(b); d=piece+1.0
        else: s0=s; d=piece*1.1+0.8
        cut1(k,s0,d,out)
print('done')
