import subprocess,glob,os
from plan import *
tl,T=timeline()
files=[f"blk/{i:02d}_{it['name']}.mp4" for i,it in enumerate(tl)]
for f in files: assert os.path.exists(f),f
ins=[];fc=[];prev='[0:v]';acc=tl[0]['d']
for i in range(1,len(files)):
    off=acc-F
    out=f'[x{i}]' if i<len(files)-1 else '[o]'
    fc.append(f"{prev}[{i}:v]xfade=transition=fade:duration={F:.5f}:offset={off:.5f}{out}")
    prev=out; acc+=tl[i]['d']
cmd=['ffmpeg','-nostdin','-v','error','-y']
for f in files: cmd+=['-i',f]
cmd+=['-filter_complex',';'.join(fc),'-map','[o]','-c:v','libx264','-preset','veryfast','-crf',"16",'-g','30','-bf','0','-pix_fmt','yuv420p','-r','30','-an','master.mp4']
print(len(files),T); subprocess.run(cmd,check=True)
