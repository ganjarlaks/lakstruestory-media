import subprocess,json
from plan_t7 import *
for n,(k,ss,d) in [(n,v) for n,v in CLIPS.items() if n in ("HOOK","G2LIVE","TROPHY")]:
    fi=0.04; fo=0.12
    af=f'aresample=48000,afade=t=in:d={fi},afade=t=out:st={d-fo:.3f}:d={fo}'
    subprocess.run(['nice','-n','15','ffmpeg','-nostdin','-v','error','-y','-ss',f'{ss:.3f}','-t',f'{d:.3f}','-i',SRC[k],'-vn','-ac','1','-af',af,f'clips/{n}.wav'],check=True)
    json.dump({'name':n,'dur':d,'key':k,'ss':ss},open(f'clips/{n}.json','w')); print(n,d)
