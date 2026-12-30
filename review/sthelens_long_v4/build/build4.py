import subprocess,json,os,sys
sys.path.insert(0,'.')
from plan4 import *
os.makedirs('blk',exist_ok=True)
PHOTO='/home/claude/lakstruestory-media/assets/story_photos/harry_r_truman.png'
ENC=['-c:v','libx264','-preset','veryfast','-crf','14','-g','30','-bf','0','-pix_fmt','yuv420p','-r','30','-threads','2','-an']
# grade chains per source (applied before upscale)
PRE4={'N':'yadif,scale=ih*4/3:ih,setsar=1',
      'U':'yadif,scale=ih*4/3:ih,setsar=1',
      'KP':'setsar=1','KS':'setsar=1','CF':'setsar=1','KM':'crop=iw:ih*0.94:0:ih*0.02,setsar=1'}
GR={'N':'normalize=independence=1:strength=0.9:smoothing=24,eq=gamma=1.08:saturation=1.15,hqdn3d=2:1.5:3:3',
    'U':'normalize=independence=0.8:strength=0.8:smoothing=24,eq=gamma=1.05:saturation=1.1,hqdn3d=1.8:1.4:3:3',
    'KP':'normalize=independence=0.6:strength=0.7:smoothing=24,eq=saturation=1.1,hqdn3d=1.5:1.2:2:2',
    'KS':'normalize=independence=0.6:strength=0.7:smoothing=24,eq=saturation=1.1,hqdn3d=1.5:1.2:2:2',
    'CF':'normalize=independence=0.6:strength=0.7:smoothing=24,eq=gamma=1.1:saturation=1.1,hqdn3d=1.5:1.2:2:2',
    'KM':'normalize=independence=0.5:strength=0.6:smoothing=24,eq=saturation=1.1,hqdn3d=1.5:1.2:2:2'}
# per-piece overrides: key (src,start) -> extra eq string
XTRA=json.load(open('xtra.json')) if os.path.exists('xtra.json') else {}
SHARP='unsharp=5:5:0.6:5:5:0.0'
FIN='setsar=1,fps=30,format=yuv420p'
from gains import calc
ALPHA={'N':0.9,'U':0.7,'KP':0.6,'KS':0.6,'CF':0.6,'KM':0.5}
def key(k): return 'N' if k=='NR' else k
def frag(k,srckey,start,al=4.0):
    sk=key(srckey); x=XTRA.get(f'{sk}@{start}','')
    cm=''
    if sk in ALPHA:
        gr,gg,gb=calc(SRC[sk],PRE4[sk],max(start,0),max(al,2.0),ALPHA[sk])
        m=max(gr,gg,gb)
        if m>1.95: gr,gg,gb=[round(v*1.95/m,3) for v in (gr,gg,gb)]
        cm=f"colorchannelmixer=rr={gr}:gg={gg}:bb={gb},"
    g=f"{PRE4[sk]},{cm}{GR[sk]}{(','+x) if x else ''}"
    # 4:3 -> pillarbox on blurred bg ; 16:9 (KM) -> cover
    return (f"[{k}:v]{g},split=2[a{k}][b{k}];[a{k}]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=40:6[bg{k}];"
            f"[b{k}]scale=-2:1080:flags=lanczos,{SHARP}[fg{k}];[bg{k}][fg{k}]overlay=(W-w)/2:0,{FIN}")
def pieces(name,L):
    sh=SH[name]; ln=lambda a:a[2] if a[0]=='P' else a[3]
    tot=sum(ln(a) for a in sh); f=L/tot
    return [(a,ln(a)*f) for a in sh]
def photo_frag(k,kind,al):
    n=max(1,round(al*30)); 
    dz,yf=(0.06,0.5) if kind=='portrait' else (0.14,0.18)
    z0=1.0 if kind=='portrait' else 1.06
    return (f"[{k}:v]split=2[a{k}][b{k}];[a{k}]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=40:6,eq=brightness=-0.12[bg{k}];"
            f"[b{k}]scale=-2:2160:flags=lanczos,zoompan=z='{z0}+{dz}*in/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)*{yf}':d=1:s=884x1080:fps=30[fg{k}];[bg{k}][fg{k}]overlay=(W-w)/2:0,{FIN}")
def run(b,s,e):
    i=b['i']; out=f"blk/{i:02d}_{b['name']}.mp4"
    if os.path.exists(out): return out
    L=e-s; n=round(L*30); tmp=out+'.tmp.mp4'
    if b['kind']=='card':
        cmd=['ffmpeg','-nostdin','-v','error','-y','-ss',f'{s:.3f}','-t',f'{L:.3f}','-i',V3,'-vf','scale=1920:1080,setsar=1,fps=30,format=yuv420p','-frames:v',str(n)]+ENC+[tmp]
    elif b['kind']=='clip' and b['name'] in CLIPS:
        sk,ss,du=CLIPS[b['name']]; st=ss-0.4-(F if i>0 else 0)
        fc=frag(0,sk,ss,min(du,6))+f",tpad=stop_mode=clone:stop_duration=3,trim=duration={L:.3f},setpts=PTS-STARTPTS[o]"
        cmd=['ffmpeg','-nostdin','-v','error','-y','-ss',f'{max(st,0):.3f}','-t',f'{L+0.1:.3f}','-i',SRC[sk],'-filter_complex',fc,'-map','[o]','-frames:v',str(n)]+ENC+[tmp]
    else:
        nm=b['name']+('PIC' if b['kind']=='clip' else '')
        PL=pieces(nm,L); ins=[]; fc=[]
        for k,(a,al) in enumerate(PL):
            if a[0]=='P':
                ins+=['-loop','1','-framerate','30','-t',f'{al+0.1:.3f}','-i',PHOTO]
                fc.append(photo_frag(k,a[1],al)+f",trim=duration={al:.3f},setpts=PTS-STARTPTS[v{k}]")
            else:
                ins+=['-ss',f'{a[2]:.3f}','-t',f'{al+0.1:.3f}','-i',SRC[a[1]]]
                fc.append(frag(k,a[1],a[2],al)+f",tpad=stop_mode=clone:stop_duration=2,trim=duration={al:.3f},setpts=PTS-STARTPTS[v{k}]")
        fc.append(''.join(f'[v{k}]' for k in range(len(PL)))+f"concat=n={len(PL)}:v=1:a=0,tpad=stop_mode=clone:stop_duration=1[o]")
        cmd=['ffmpeg','-nostdin','-v','error','-y']+ins+['-filter_complex',';'.join(fc),'-map','[o]','-frames:v',str(n)]+ENC+[tmp]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode: print('FAIL',out,r.stderr[-800:]); return None
    os.rename(tmp,out); print('ok',out,flush=True); return out
if __name__=='__main__':
    only=set(sys.argv[1:]); c=cuts()
    for b,s,e in zip(BL,c,c[1:]):
        if only and b['name'] not in only: continue
        run(b,s,e)
