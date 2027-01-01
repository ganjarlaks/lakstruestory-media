import subprocess,os,sys
from shots import *
from plan_t import narlen,CLIPS,pre,POST,F,GAP
os.makedirs('cuts',exist_ok=True)
only=set(sys.argv[1:])
def cut1(key,s,dur,out):
    if key=='HS': dur=min(dur,348-max(0,s))
    if key=='AR' and 2100<=s<2150: dur=min(dur,2121-s)
    vf=[]
    if key=='AR':
        f='delogo=x=24:y=24:w=46:h=126'
        if 2830<=s<2910: f+=',crop=1280:610:0:0'
        vf=['-vf',f]
    elif key=='HS': vf=['-vf','delogo=x=1138:y=70:w=100:h=100']
    elif key=='HR': vf=['-vf','crop=508:356:0:0']
    elif key=='HX': vf=['-vf','crop=480:355:0:0']
    elif key=='C7': vf=['-vf','crop=400:225:0:0']
    elif key=='CT': vf=['-vf','crop=310:225:0:0']
    elif key=='HH': vf=['-vf','crop=930:690:22:14,delogo=x=1:y=1:w=120:h=96']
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
        else: s0=s; d=piece*1.35+1.0
        cut1(k,s0,d,out)
print('done')
