import subprocess,os,sys
from shots import *
from plan_t import narlen,CLIPS,pre,POST,F,GAP
os.makedirs('cuts',exist_ok=True)
only=set(sys.argv[1:])
def cut1(key,s,dur,out):
    vf=['-vf','scale=640:480:flags=lanczos,setsar=1'] if key in FIX else []
    if key=='CD':
        a=7.3-max(0,s); b=17.6-max(0,s)
        vf=['-vf',f"scale=640:480:flags=lanczos,setsar=1,delogo=x=14:y=8:w=104:h=44:enable='between(t,{a:.2f},{b:.2f})'"]
    cmd=['nice','-n','15','ffmpeg','-nostdin','-v','error','-y','-ss',f'{max(0,s):.3f}','-t',f'{dur:.3f}','-i',SRC[key],'-an']+vf+['-c:v','libx264','-crf','16','-preset','veryfast','-threads','1',out+'.t.mp4']
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode or not os.path.exists(out+'.t.mp4'): print('FAIL',out,r.stderr[-200:]); return
    os.rename(out+'.t.mp4',out)
for b,l in BL.items():
    if only and b not in only: continue
    isclip=b in CLIPDEF
    L=(CLIPS[b]+pre(b)+POST+F) if isclip else narlen(b)+GAP+F
    tw=sum(w for _,_,w in l)
    for i,(k,s,w) in enumerate(l):
        out=f'cuts/{b}_{i}.mp4'
        if os.path.exists(out): continue
        piece=L*w/tw
        if isclip and len(l)==1: s0=s-pre(b); d=piece+1.0
        else: s0=s; d=piece*1.1+0.8
        cut1(k,s0,d,out)
print('done')
