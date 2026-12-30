import subprocess,json,os,sys
from concurrent.futures import ThreadPoolExecutor
from plan_s import *
os.makedirs('blk',exist_ok=True)
tl,T=timeline()
POST_ENC=['-c:v','libx264','-preset','veryfast','-crf','14','-g','30','-bf','0','-pix_fmt','yuv420p','-r','30','-threads','1','-an']
CORE='setsar=1,hqdn3d=1.5:1.2:2:2,unsharp=5:5:0.7:5:5:0.0,fps=30,format=yuv420p'
FNT='/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf'
def esc(t): return t.replace("\\","\\\\").replace("'","\u2019").replace(":","\\:").replace("%","\\%")
def stamp(key,label=None):
    return ''
    t=label if label else LAB.get(key)
    if not t or t=='x': return ''
    y='64' if key in TOP else 'h-118'
    return f",drawtext=fontfile={FNT}:text='{esc(t)}':x=64:y={y}:fontsize=38:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=14"
def capt(name,off):
    p=f'capt/{name}.json'
    if not os.path.exists(p): return ''
    out=''
    for k,(a,b,t) in enumerate(json.load(open(p))):
        fn=f'capt/{name}_{k}.txt'; open(fn,'w').write(t)
        out+=f",drawtext=fontfile={FNT}:textfile={fn}:expansion=none:x=(w-text_w)/2:y=h-118:fontsize=46:fontcolor=white:box=1:boxcolor=black@0.7:boxborderw=12:enable='between(t,{a+off:.2f},{b+off:.2f})'"
    return out
def frag(k,key,tail,label=None,cap=''):
    pre=PRECROP.get(key); mode=MODE.get(key,'c'); p=(pre+',') if pre else ''
    if mode=='p':
        return (f"[{k}:v]{p}split=2[a{k}][b{k}];[a{k}]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=40:6[bg{k}];"
                f"[b{k}]scale=-2:1080:flags=lanczos[fg{k}];[bg{k}][fg{k}]overlay=(W-w)/2:0,{CORE}{stamp(key,label)}{cap}{tail}")
    if mode=='l':
        return (f"[{k}:v]{p}split=2[a{k}][b{k}];[a{k}]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=40:6,eq=brightness=-0.12[bg{k}];"
                f"[b{k}]scale=1920:-2:flags=lanczos[fg{k}];[bg{k}][fg{k}]overlay=0:(H-h)/2,{CORE}{stamp(key,label)}{cap}{tail}")
    return f"[{k}:v]{p}scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,{CORE}{stamp(key,label)}{cap}{tail}"
def run(i,it):
    out=f"blk/{i:02d}_{it['name']}.mp4"
    pic=(it['kind']=='clip' and it['name']+'PIC' in SH)
    L=it['d']+(F if i>0 else 0); n=round(L*30)
    if os.path.exists(out): return out
    tmp=out+'.tmp.mp4'
    if it['kind']=='card':
        cmd=['ffmpeg','-nostdin','-v','error','-y','-loop','1','-framerate','30','-i',f"cards/{it['name']}.png",'-vf','scale=1920:1080,setsar=1,format=yuv420p','-frames:v',str(n)]+POST_ENC+[tmp]
    elif it['kind']=='clip' and not pic:
        j=json.load(open(f"clips/{it['name']}.json"))
        st=j['ss']-pre(it['name'])-(F if i>0 else 0); du=L; pad=max(0.0,-st)
        fc=frag(0,j['key'],f",tpad=start_duration={pad:.3f}:start_mode=clone:stop_duration=3:stop_mode=clone[o]",cap=capt(it['name'],pre(it['name'])+(F if i>0 else 0)))
        cmd=['ffmpeg','-nostdin','-v','error','-y','-ss',f'{max(st,0):.3f}','-t',f'{du:.3f}','-i',SRC[j['key']],'-filter_complex',fc,'-map','[o]','-frames:v',str(n)]+POST_ENC+[tmp]
    else:
        PL=pieces(it['name']+('PIC' if pic else ''),L); ins=[];fc=[]
        for k,(a,al) in enumerate(PL):
            if a[0]=='G':
                ins+=['-ss','0','-t',f'{al+0.05:.3f}','-i',f'gfx/{a[1]}.mp4']; fc.append(f"[{k}:v]setsar=1,fps=30,format=yuv420p,tpad=stop_mode=clone:stop_duration=4,trim=duration={al:.3f},setpts=PTS-STARTPTS[v{k}]")
            else:
                ins+=['-ss',f'{a[2]:.3f}','-t',f'{al+0.05:.3f}','-i',SRC[a[1]]]
                fc.append(frag(k,a[1],f",tpad=stop_mode=clone:stop_duration=2,trim=duration={al:.3f},setpts=PTS-STARTPTS[v{k}]",label=(a[4] if len(a)>4 else None)))
        fc.append(''.join(f'[v{k}]' for k in range(len(PL)))+f"concat=n={len(PL)}:v=1:a=0[cc];[cc]tpad=stop_mode=clone:stop_duration=1[o]")
        cmd=['ffmpeg','-nostdin','-v','error','-y']+ins+['-filter_complex',';'.join(fc),'-map','[o]','-frames:v',str(n)]+POST_ENC+[tmp]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode: print('FAIL',out,r.stderr[-600:]); return None
    os.rename(tmp,out); print('ok',out,flush=True); return out
if __name__=='__main__':
    only=set(sys.argv[1:])
    with ThreadPoolExecutor(2) as ex:
        res=list(ex.map(lambda a:run(*a),[(i,it) for i,it in enumerate(tl) if not only or it['name'] in only]))
    print('DONE',sum(r is None for r in res),'fail')
