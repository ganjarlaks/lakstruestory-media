import subprocess,json,os,sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from plan2 import *
os.makedirs('blk2',exist_ok=True)
tl,T=timeline()
POST_ENC=['-c:v','libx264','-preset','veryfast','-crf','18','-g','30','-bf','0','-pix_fmt','yuv420p','-r','30','-threads','1','-an']
CORE='setsar=1,unsharp=5:5:0.7:5:5:0.0,fps=30,format=yuv420p'
CORE0='setsar=1,hqdn3d=2:2:5:5,fps=30,format=yuv420p'
FNT='/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf'
def esc(t): return t.replace("\\","\\\\").replace("'","\u2019").replace(":","\\:").replace("%","\\%").replace(",","\\,")
def stamp(t,tl_=False):
    if not t: return ''
    return f",drawtext=fontfile={FNT}:text='{esc(t)}':x=64:y=h-118:fontsize=36:fontcolor=white:box=1:boxcolor=black@0.62:boxborderw=14"
def vfrag(k,src,al,label,pre=''):
    # footage in 4:3 -> letterbox over blurred background
    return (f"[{k}:v]{pre}split=2[a{k}][b{k}];[a{k}]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=40:6,eq=brightness=-0.15[bg{k}];"
            f"[b{k}]scale=-2:1080:flags=lanczos[fg{k}];[bg{k}][fg{k}]overlay=(W-w)/2:0,{CORE0}{stamp(label)},tpad=stop_mode=clone:stop_duration=2,trim=duration={al:.3f},setpts=PTS-STARTPTS[v{k}]")
def sfrag(k,key,al,kb,label):
    f,_=ST[key]; im=Image.open(f'stills/out/{f}.jpg'); w,h=im.size
    sc=min(1920/w,1000/h); W=int(w*sc)//2*2; H=int(h*sc)//2*2
    n=max(2,round(al*30))
    if kb=='in': z="z='1+0.07*on/%d'"%n; xy="x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
    elif kb=='out': z="z='1.07-0.07*on/%d'"%n; xy="x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
    elif kb=='down': z="z='1.25'"; xy="x='iw/2-(iw/zoom/2)':y='(ih-ih/zoom)*on/%d'"%n
    else: z="z='1.25'"; xy="x='iw/2-(iw/zoom/2)':y='(ih-ih/zoom)*(1-on/%d)'"%n
    return (f"[{k}:v]split=2[a{k}][b{k}];[a{k}]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=40:6,eq=brightness=-0.28[bg{k}];"
            f"[b{k}]scale={W*2}:{H*2}:flags=lanczos,zoompan={z}:{xy}:d={n}:s={W}x{H}:fps=30[fg{k}];[bg{k}][fg{k}]overlay=(W-w)/2:(H-h)/2,{CORE}{stamp(ST[key][1])},trim=duration={al:.3f},setpts=PTS-STARTPTS[v{k}]")
def pieces(key,L):
    sh=VIS[key]; ws=[a[3] if a[0]=='v' else a[2] for a in sh]
    tot=sum(ws); return [(a,L*w/tot) for a,w in zip(sh,ws)]
def run(i,it):
    out=f"blk2/{i:02d}_{it['name']}.mp4"
    L=it['d']+(F if i>0 else 0)+(F if it['name'] in ('G1','G7') else 0); n=round(L*30)
    if os.path.exists(out): return out
    tmp=out+'.tmp.mp4'
    if it['kind']=='card':
        cmd=['ffmpeg','-nostdin','-v','error','-y','-loop','1','-framerate','30','-i',f"cards/{it['name']}.png",'-vf','scale=1920:1080,setsar=1,format=yuv420p','-frames:v',str(n)]+POST_ENC+[tmp]
    elif it['kind'] in('rc','mc'):
        s,ss,du=(RC if it['kind']=='rc' else MC)[it['name']]
        pre=PRE if it['kind']=='rc' else 0
        ss=RCPIC.get(it['name'],ss) if s=='HQ' else ss
        st=ss-pre-(F if i>0 else 0); pad=max(0.0,-st)
        fc=vfrag(0,s,L,SL[s]).replace(f"trim=duration={L:.3f},setpts=PTS-STARTPTS[v0]",f"setpts=PTS-STARTPTS[o]")
        fc=fc.replace(f"tpad=stop_mode=clone:stop_duration=2,","tpad=start_duration=%.3f:start_mode=clone:stop_duration=3:stop_mode=clone,"%pad)
        cmd=['ffmpeg','-nostdin','-v','error','-y','-ss',f'{max(st,0):.3f}','-t',f'{L:.3f}','-i',SRC[s],'-filter_complex',fc,'-map','[o]','-frames:v',str(n)]+POST_ENC+[tmp]
    else:
        PL=pieces(it['name'],L); ins=[];fc=[]
        for k,(a,al) in enumerate(PL):
            if a[0]=='v':
                ins+=['-ss',f'{a[2]:.3f}','-t',f'{al+0.1:.3f}','-i',SRC[a[1]]]; fc.append(vfrag(k,a[1],al,SL[a[1]]))
            elif a[0]=='s':
                f=ST[a[1]][0]; ins+=['-i',f'stills/out/{f}.jpg']; fc.append(sfrag(k,a[1],al,a[3],ST[a[1]][1]))
            else:
                ins+=['-loop','1','-framerate','30','-t',f'{al+0.1:.3f}','-i',f'cards/{a[1]}.png']; fc.append(f"[{k}:v]scale=1920:1080,setsar=1,fps=30,format=yuv420p,trim=duration={al:.3f},setpts=PTS-STARTPTS[v{k}]")
        fc.append(''.join(f'[v{k}]' for k in range(len(PL)))+f"concat=n={len(PL)}:v=1:a=0[cc];[cc]tpad=stop_mode=clone:stop_duration=1[o]")
        cmd=['ffmpeg','-nostdin','-v','error','-y']+ins+['-filter_complex',';'.join(fc),'-map','[o]','-frames:v',str(n)]+POST_ENC+[tmp]
    r=subprocess.run(['nice','-n','15']+cmd,capture_output=True,text=True)
    if r.returncode: print('FAIL',out,r.stderr[-700:]); return None
    os.rename(tmp,out); print('ok',out,flush=True); return out
if __name__=='__main__':
    only=set(sys.argv[1:])
    with ThreadPoolExecutor(2) as ex:
        res=list(ex.map(lambda a:run(*a),[(i,it) for i,it in enumerate(tl) if not only or it['name'] in only]))
    print('DONE',sum(r is None for r in res),'fail')
