import subprocess,os
from plan_t6 import *
tl,T=timeline()
files=[f"blk6/{i:02d}_{it['name']}.mp4" for i,it in enumerate(tl)]
durs=[it['d'] for it in tl]
def xf(fl,ds,out,enc):
    fc=[];prev='[0:v]';acc=ds[0]
    for i in range(1,len(fl)):
        o=f'[x{i}]' if i<len(fl)-1 else '[o]'
        fc.append(f"{prev}[{i}:v]xfade=transition=fade:duration={F:.5f}:offset={acc-F:.5f}{o}"); prev=o; acc+=ds[i]
    c=['ffmpeg','-nostdin','-v','error','-y','-threads','1','-filter_threads','1','-filter_complex_threads','1']
    for f in fl: c+=['-i',f]
    if len(fl)==1: raise SystemExit('single')
    subprocess.run(c+['-filter_complex',';'.join(fc),'-map','[o]']+enc+[out],check=True)
    return acc-(len(fl)-1)*F if False else acc
ENC0=['-c:v','libx264','-preset','veryfast','-crf','10','-g','30','-pix_fmt','yuv420p','-r','30','-threads','1','-an']
N=13; chunks=[];cd=[]
for s in range(0,len(files),N):
    fl=files[s:s+N]; ds=durs[s:s+N]; out=f'chunk6_{s//N}.mp4'
    if s>0: ds=[ds[0]+F]+ds[1:]
    if len(fl)==1: chunks.append(fl[0]); cd.append(ds[0]); continue
    if not os.path.exists(out):
        xf(fl,ds,out+'.part.mp4',ENC0); os.rename(out+'.part.mp4',out)
    chunks.append(out); cd.append(sum(durs[s:s+N])+(F if s>0 else 0))
    print('chunk',out,round(cd[-1],2),flush=True)
V=['-c:v','libx264','-preset','medium','-b:v','1250k','-maxrate','2500k','-bufsize','5000k','-g','60','-bf','2','-pix_fmt','yuv420p','-r','30','-threads','1','-x264-params','keyint=60']
fc=[];prev='[0:v]';acc=cd[0]
for i in range(1,len(chunks)):
    o=f'[x{i}]' if i<len(chunks)-1 else '[o]'
    fc.append(f"{prev}[{i}:v]xfade=transition=fade:duration={F:.5f}:offset={acc-F:.5f}{o}"); prev=o; acc+=cd[i]-F
def base(a=False):
    c=['ffmpeg','-nostdin','-v','error','-y','-threads','1','-filter_threads','1','-filter_complex_threads','1']
    for f in chunks: c+=['-i',f]
    if a: c+=['-i','a6/mix_final.wav']
    return c+['-filter_complex',';'.join(fc),'-map','[o]']
subprocess.run(base()+V+['-pass','1','-passlogfile','pl6','-an','-f','null','/dev/null'],check=True)
subprocess.run(base(True)+['-map',f'{len(chunks)}:a']+V+['-pass','2','-passlogfile','pl6','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-movflags','+faststart','-t',f'{T:.3f}','maradona_long_v6_1080p.mp4'],check=True)
print('DONE',T)
