"""Splice: v1 video [0, tG-F) + new blocks (blk2) + v1 video [tA5old, end) ; audio = new mix (mix_final.wav).
Old timeline (plan.py): GEN block t0=tG, A5 block t0=tA5old. New timeline (plan2.py).
"""
import subprocess,os,sys
import plan, plan2
F=plan.F
tl_old,T_old=plan.timeline(); tl_new,T_new=plan2.timeline()
tG=[x for x in tl_old if x['name']=='GEN'][0]['t0']
tA5o=[x for x in tl_old if x['name']=='A5'][0]['t0']
names=['G1','G2','G3','G4','G5','G6','GENS','G7']
idx={x['name']:i for i,x in enumerate(tl_new)}
blks=[f"blk2/{idx[n]:02d}_{n}.mp4" for n in names]
for b in blks: assert os.path.exists(b),b
d={x['name']:x['d'] for x in tl_new}
tA5n=[x for x in tl_new if x['name']=='A5'][0]['t0']
print('tG',tG,'tA5old',tA5o,'tA5new',tA5n,'delta',tA5n-tA5o,'T_new',T_new)
V1='/home/claude/lakstruestory-media/review/apollo13_long_v1/apollo13_long_v1_1080p.mp4'
lenA=tG-F
fc=[f"[0:v]trim=end={lenA:.5f},setpts=PTS-STARTPTS,fps=30,settb=1/30,setpts=PTS-STARTPTS,format=yuv420p[A]"]
fc.append(f"[{len(blks)+1}:v]trim=start={tA5o:.5f},setpts=PTS-STARTPTS,fps=30,settb=1/30,setpts=PTS-STARTPTS,format=yuv420p[B]")
prev='[A]'; acc=lenA
for i,n in enumerate(names):
    # blocks are standard length d+F (G1 and G7 have +F extra); see build_video2
    L=d[n]+F+(F if n in('G1','G7') else 0)
    off=acc-F
    out=f'[x{i}]'
    fc.append(f"[{i+1}:v]fps=30,settb=1/30,setpts=PTS-STARTPTS[b{i}];{prev}[b{i}]xfade=transition=fade:duration={F:.5f}:offset={off:.5f}{out}")
    prev=out; acc=off+L
fc.append(f"{prev}[B]xfade=transition=fade:duration={F:.5f}:offset={acc-F:.5f}[o]")
total=acc-F+ (T_old-tA5o)
print('video total',total,'expected',T_new)
cmd=['ffmpeg','-nostdin','-v','error','-y','-threads','2','-i',V1]
for b in blks: cmd+=['-i',b]
cmd+=['-i',V1,'-i','mix_final.wav']
V=['-c:v','libx264','-preset','medium','-b:v','1600k','-maxrate','3000k','-bufsize','6000k','-g','60','-bf','2','-pix_fmt','yuv420p','-r','30','-threads','2','-x264-params','keyint=60']
cmd=[*cmd,'-filter_complex',';'.join(fc),'-map','[o]']
amap=['-map',f'{len(blks)+2}:a']
if not os.path.exists('pl2-0.log'): subprocess.run(['nice','-n','15']+cmd+V+['-pass','1','-passlogfile','pl2','-an','-f','null','/dev/null'],check=True)
subprocess.run(['nice','-n','15']+cmd+amap+V+['-pass','2','-passlogfile','pl2','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-movflags','+faststart','-t',f'{T_new:.3f}','apollo13_long_v2_1080p.mp4'],check=True)
print('DONE',T_new)
