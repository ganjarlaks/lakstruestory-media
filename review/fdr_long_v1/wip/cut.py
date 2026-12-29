import subprocess,os,sys
from shots import *
os.makedirs('cuts',exist_ok=True)
only=set(sys.argv[1:])
for b,l in BL.items():
    for i,(k,s,w) in enumerate(l):
        out=f'cuts/{b}_{i}.mp4'
        if os.path.exists(out) or (only and k not in only): continue
        src=f'src/{RAW[k]}.mp4'
        if not os.path.exists(src): print('MISSING',src); continue
        r=subprocess.run(['nice','-n','15','ffmpeg','-nostdin','-v','error','-y','-ss',str(s),'-t',str(w*1.15+0.4),'-i',src,'-an','-c:v','libx264','-crf','17','-preset','veryfast','-threads','1',out+'.t.mp4'],capture_output=True,text=True)
        if r.returncode: print('FAIL',out,r.stderr[-200:])
        else: os.rename(out+'.t.mp4',out)
print('done')
