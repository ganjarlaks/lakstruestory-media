import subprocess,json,os,sys
from concurrent.futures import ThreadPoolExecutor
from plan_t import *
os.makedirs('blk',exist_ok=True)
tl,T=timeline()
POST_ENC=['-c:v','libx264','-preset','veryfast','-crf','17','-g','30','-bf','0','-pix_fmt','yuv420p','-r','30','-threads','1','-an']
CORE='setsar=1,hqdn3d=1.5:1.2:2:2,unsharp=5:5:0.7:5:5:0.0,fps=30,format=yuv420p'
def dims(p):
    o=subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',p],text=True).strip().split(',')
    return int(o[0]),int(o[1])
def frag(k,p,tail):
    w,h=dims(p)
    if w/h>1.7:
        return f"[{k}:v]scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,{CORE}{tail}"
    return (f"[{k}:v]split=2[a{k}][b{k}];[a{k}]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=40:6,eq=brightness=-0.12[bg{k}];"
            f"[b{k}]scale=-2:1080:flags=lanczos[fg{k}];[bg{k}][fg{k}]overlay=(W-w)/2:0,{CORE}{tail}")
def run(i,it):
    out=f"blk/{i:02d}_{it['name']}.mp4"
    L=it['d']+(F if i>0 else 0); n=round(L*30)
    if os.path.exists(out): return out
    tmp=out+'.tmp.mp4'
    if it['kind']=='card':
        cmd=['ffmpeg','-nostdin','-v','error','-y','-loop','1','-framerate','30','-i',f"cards/{it['name']}.png",'-vf','scale=1920:1080,setsar=1,format=yuv420p','-frames:v',str(n)]+POST_ENC+[tmp]
    else:
        PL=pieces(it['name'],L); ins=[];fc=[]
        for k,((key,j),al) in enumerate(PL):
            p=f"cuts/{it['name']}_{j}.mp4"
            ins+=['-t',f'{al+0.05:.3f}','-i',p]
            fc.append(frag(k,p,f",tpad=stop_mode=clone:stop_duration=3,trim=duration={al:.3f},setpts=PTS-STARTPTS[v{k}]"))
        fc.append(''.join(f'[v{k}]' for k in range(len(PL)))+f"concat=n={len(PL)}:v=1:a=0[cc];[cc]tpad=stop_mode=clone:stop_duration=1[o]")
        cmd=['ffmpeg','-nostdin','-v','error','-y']+ins+['-filter_complex',';'.join(fc),'-map','[o]','-frames:v',str(n)]+POST_ENC+[tmp]
    r=subprocess.run(['nice','-n','15']+cmd,capture_output=True,text=True)
    if r.returncode: print('FAIL',out,r.stderr[-600:]); return None
    os.rename(tmp,out); print('ok',out,flush=True); return out
if __name__=='__main__':
    only=set(sys.argv[1:])
    with ThreadPoolExecutor(1) as ex:
        res=list(ex.map(lambda a:run(*a),[(i,it) for i,it in enumerate(tl) if not only or it['name'] in only]))
    print('DONE',sum(r is None for r in res),'fail')
