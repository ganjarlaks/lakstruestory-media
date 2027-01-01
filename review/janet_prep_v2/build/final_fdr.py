import subprocess,os
from plan_t import *
tl,T=timeline()
files=[f"blk/{i:02d}_{it['name']}.mp4" for i,it in enumerate(tl)]
fc=[];prev='[0:v]';acc=tl[0]['d']
for i in range(1,len(files)):
    off=acc-F
    out=f'[x{i}]' if i<len(files)-1 else '[o]'
    fc.append(f"{prev}[{i}:v]xfade=transition=fade:duration={F:.5f}:offset={off:.5f}{out}")
    prev=out; acc+=tl[i]['d']
def base(a=False):
    c=['ffmpeg','-nostdin','-v','error','-y','-threads','2']
    for f in files: c+=['-i',f]
    if a: c+=['-i','mix_final.wav']
    return c+['-filter_complex',';'.join(fc),'-map','[o]']
V=['-c:v','libx264','-preset','medium','-b:v','1250k','-maxrate','2500k','-bufsize','5000k','-g','60','-bf','2','-pix_fmt','yuv420p','-r','30','-threads','2','-x264-params','keyint=60']
if not os.path.exists('pl-0.log'): subprocess.run(base()+V+['-pass','1','-passlogfile','pl','-an','-f','null','/dev/null'],check=True)
c=base(True)+['-map',f'{len(files)}:a']+V+['-pass','2','-passlogfile','pl','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-movflags','+faststart','-t',f'{T:.3f}','mcauliffe_long_v1_1080p.mp4']
subprocess.run(c,check=True)
print('DONE',T)
