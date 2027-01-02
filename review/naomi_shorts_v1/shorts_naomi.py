import subprocess,json,os,re,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
import glob
SRC={os.path.basename(p)[:-4]:{'p':p} for p in glob.glob('cuts/*.mp4')}
SRC['RUFW']={'p':'clips/CK_RUF.wav'}; SRC['LEADW']={'p':'clips/CK_LEAD.wav'}
SR=48000; TV=-16.0; GAP=0.35
FD='/usr/share/fonts/truetype/google-fonts/'
TITLE='Naomi Campbell : The Blood Diamond'
os.makedirs('sk/sh',exist_ok=True)
PRE={}

import scipy.signal as ss
f1,f2,f3,f4=20.598997,107.65265,737.86223,12194.217
_nums=[(2*np.pi*f4)**2*10**(1.9997/20),0,0,0,0]
_dens=np.polymul([1,4*np.pi*f4,(2*np.pi*f4)**2],[1,4*np.pi*f1,(2*np.pi*f1)**2])
_dens=np.polymul(np.polymul(_dens,[1,2*np.pi*f3]),[1,2*np.pi*f2]); _b,_a=ss.bilinear(_nums,_dens,SR)
def dba(x): y=ss.lfilter(_b,_a,x); return 20*np.log10(np.sqrt(np.mean(y**2))+1e-12)
def load(path,ss=None,dur=None):
    cmd=['ffmpeg','-nostdin','-v','error']+(['-ss',str(ss)] if ss else [])+(['-t',str(dur)] if dur else [])+['-i',path,'-ac','1','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(cmd,capture_output=True).stdout,dtype=np.float32).copy()
def lufs(x):
    import tempfile
    p=tempfile.mktemp(suffix='.f32'); x.astype(np.float32).tofile(p)
    r=subprocess.run(['ffmpeg','-nostdin','-hide_banner','-f','f32le','-ar',str(SR),'-ac','1','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    os.remove(p); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
def fade(x,fi=0.03,fo=0.06):
    x=x.copy(); a=int(fi*SR); b=int(fo*SR); x[:a]*=np.linspace(0,1,a); x[-b:]*=np.linspace(1,0,b); return x
def trim_speech(x,thr_db=-42):
    w=int(0.01*SR); n=len(x)//w
    e=20*np.log10(np.sqrt(np.mean(x[:n*w].reshape(n,w)**2,axis=1))+1e-9)
    idx=np.where(e>thr_db)[0]; a=max(0,idx[0]*w-int(0.02*SR)); b=min(len(x),(idx[-1]+1)*w+int(0.05*SR)); return x[a:b]
_WM=None
def align_words(x,text):
    global _WM
    import difflib,scipy.signal as sg
    from faster_whisper import WhisperModel
    if _WM is None: _WM=WhisperModel('base',device='cpu',compute_type='int8',cpu_threads=1)
    y=sg.resample_poly(x,1,3).astype(np.float32)
    segs,_=_WM.transcribe(y,language='en',beam_size=1,word_timestamps=True)
    aw=[(w.start,w.end,re.sub(r'[^a-z0-9]','',w.word.lower())) for q in segs for w in q.words]
    tw=text.split(); tn=[re.sub(r'[^a-z0-9]','',w.lower()) for w in tw]
    sm=difflib.SequenceMatcher(None,tn,[a[2] for a in aw],autojunk=False)
    st=[None]*len(tw); en=[None]*len(tw)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size): st[blk.a+k]=aw[blk.b+k][0]; en[blk.a+k]=aw[blk.b+k][1]
    dur=len(x)/SR; t0=aw[0][0] if aw else 0.0; t1=aw[-1][1] if aw else dur
    i=0
    while i<len(tw):
        if st[i] is None:
            j=i
            while j<len(tw) and st[j] is None: j+=1
            a=en[i-1] if i>0 else t0; b=st[j] if j<len(tw) else t1; n=j-i
            for k in range(n): st[i+k]=a+(b-a)*k/n; en[i+k]=a+(b-a)*(k+1)/n
            i=j
        else: i+=1
    print('ALIGN',text[:40],[(w,round(a,2),round(b,2)) for w,a,b in zip(tw,st,en)])
    return tw,st,en
def sent(key,i):
    import re
    x=load(f'tts/out/{key}.wav'); J=json.load(open(f'tts/out/{key}.json'))
    if len(J)>i: t=J[i]; return trim_speech(x[int(t[0]*SR):int(t[1]*SR)]),t[2]
    txt=J[0][2]; ss_=re.split(r'(?<=[.!?])\s+',txt.strip()); n=len(ss_)
    w=int(0.01*SR); m=len(x)//w
    e=20*np.log10(np.sqrt(np.mean(x[:m*w].reshape(m,w)**2,axis=1))+1e-9)
    sil=e<-42; gaps=[];j=0
    while j<m:
        if sil[j]:
            k=j
            while k<m and sil[k]: k+=1
            if j>20 and k<m-20: gaps.append((k-j,(j+k)//2))
            j=k
        else: j+=1
    cuts=sorted(c for _,c in sorted(gaps,reverse=True)[:n-1]); b=[0]+[c*w for c in cuts]+[len(x)]
    return trim_speech(x[b[i]:b[i+1]]),ss_[i]
pf=lambda n,s:ImageFont.truetype(FD+n,s)
def wrap(d,text,f,mw):
    lines=[];c=''
    for w in text.split():
        x=(c+' '+w).strip()
        if d.textlength(x,font=f)<=mw: c=x
        else: lines.append(c); c=w
    lines.append(c); return lines
# v5 CAPTION STANDARD (owner 2 Jan 2027 10:03): lowercase/sentence case as narrated, ALL WHITE, black outline, Poppins Bold,
# ONE fixed position (ASS style copied from the approved review/sthelens_shorts_v5/mkshort5.py: Poppins Bold 95.3, Alignment 8 top-centre, MarginV 1380),
# max two lines growing downward only, no key-word colours.
ASS_FONTS='/usr/share/fonts/truetype/google-fonts'
def cap_lines(text):
    d=ImageDraw.Draw(Image.new('RGB',(10,10))); f=ImageFont.truetype(ASS_FONTS+'/Poppins-Bold.ttf',53.4)  # same em size as libass Fontsize 95.3
    L=wrap(d,text,f,940); assert len(L)<=2,text; return L
def ass_ts(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
def write_ass(caps,path):
    h="[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\nStyle: Default,Poppins,95.3,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,3,0,8,40,40,1380,1\n\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n"
    for a,b,tx in caps: h+='Dialogue: 0,%s,%s,Default,,0,0,0,,%s\n'%(ass_ts(a),ass_ts(b),'\\N'.join(cap_lines(tx)))
    open(path,'w').write(h)
def static_png(out):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((540,1690),'A TRUE STORY',font=pf('Poppins-Medium.ttf',30),fill=(255,212,0),anchor='mm')
    d.text((540,1745),TITLE,font=pf('Poppins-Bold.ttf',32),fill=(255,255,255),anchor='mm')
    im.save(out)
def hook_png(out,text,attr):
    im=Image.new('RGBA',(1080,420),(0,0,0,0)); d=ImageDraw.Draw(im); f=pf('Poppins-Bold.ttf',46); f2=pf('Poppins-Regular.ttf',28)
    lines=wrap(d,text,f,960); y=10
    for ln in lines: d.text((540,y),ln,font=f,fill=(255,255,255),anchor='mt',stroke_width=3,stroke_fill=(0,0,0)); y+=58
    d.text((540,y+10),attr,font=f2,fill=(255,212,0),anchor='mt',stroke_width=2,stroke_fill=(0,0,0)); im.save(out)
def title_card(out):
    W,H=1080,1920; im=Image.new('RGB',(W,H),0); d=ImageDraw.Draw(im)
    SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'; tf=ImageFont.truetype(SERIF,76)
    d.text((540,380),'A TRUE STORY',font=pf('Poppins-Medium.ttf',34),fill=(255,212,0),anchor='mm')
    lines=wrap(d,TITLE,tf,940); y=560
    for ln in lines: d.text((540,y),ln,font=tf,fill=(255,255,255),anchor='mt'); y+=92
    d.rectangle((460,y+30,620,y+38),fill=(255,210,0)); im.save(out)
def close_card(out):
    W,H=1080,1920; im=Image.new('RGB',(W,H),0); d=ImageDraw.Draw(im)
    SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'; tf=ImageFont.truetype(SERIF,76)
    lines=wrap(d,TITLE,tf,940); y=420
    for ln in lines: d.text((540,y),ln,font=tf,fill=(255,255,255),anchor='mt'); y+=92
    d.rectangle((460,y+30,620,y+38),fill=(255,210,0))
    av=Image.open('/home/claude/lakstruestory-media/assets/shorts_v5/channel_avatar.jpg').convert('RGB').resize((260,260)); m=Image.new('L',(260,260),0); ImageDraw.Draw(m).ellipse((0,0,259,259),fill=255); im.paste(av,(410,1130),m)
    d.text((540,1430),'Full video at our channel',font=ImageFont.truetype(SERIF,56),fill=(255,255,255),anchor='mt'); im.save(out)
BLURFIT="scale=1080:-2:flags=lanczos,split[a{i}][b{i}];[a{i}]scale=1080:1344,boxblur=30:3,eq=brightness=-0.15[g{i}];[g{i}][b{i}]overlay=0:(H-h)/2,setsar=1,fps=30,format=yuv420p"
def shotchain(i,sh,al):
    k=sh[0]; bf=BLURFIT.format(i=i)
    if k in ('blur','cropL') and sh[1] in PRE: bf=PRE[sh[1]]+','+bf
    if k=='blur':
        key,ss=sh[1],sh[2]
        return ['-ss',f'{ss:.3f}','-t',f'{al+0.05:.3f}','-i',SRC[key]['p']],f"[{i}:v]{bf},trim=duration={al:.3f},setpts=PTS-STARTPTS[s{i}]"
    if k=='cropL':
        key,ss=sh[1],sh[2]
        return ['-ss',f'{ss:.3f}','-t',f'{al+0.05:.3f}','-i',SRC[key]['p']],f"[{i}:v]crop=iw/2:ih:0:0,{bf},trim=duration={al:.3f},setpts=PTS-STARTPTS[s{i}]"
    if k=='gfx':
        g0=sh[2] if len(sh)>2 else 0.0
        return ['-ss',f'{g0:.3f}','-t',f'{al+0.05:.3f}','-i',f'gfx/{sh[1]}.mp4'],f"[{i}:v]{bf},tpad=stop_mode=clone:stop_duration=3,trim=duration={al:.3f},setpts=PTS-STARTPTS[s{i}]"
def build(name,hook,parts,out):
    segs=[]; hx,htxt=sent(hook['key'],hook['i']); g=TV-lufs(hx); hx=fade(hx*10**(g/20),0.01,0.06); hd=len(hx)/SR; segs.append(dict(t0=0.0,d=hd+GAP,shots=hook['shots'],audio=hx,cap=htxt,sd=hd)); t=hd+GAP
    for p in parts:
        if 'real' in p:
            rk,rs,rd=p['real']; x=load(SRC[rk]['p'],rs,rd); gg=TV-lufs(x); x=fade(x*10**(gg/20),0.02,0.08); d=len(x)/SR
            segs.append(dict(t0=t,d=d+GAP,shots=p['shots'],audio=x,cap=p['text'],sd=d,real=True)); t+=d+GAP; continue
        x,txt=sent(p['key'],p['i']); gg=TV-lufs(x); x=fade(x*10**(gg/20)); d=len(x)/SR
        segs.append(dict(t0=t,d=d+GAP,shots=p['shots'],audio=x,cap=txt,sd=d)); t+=d+GAP
    cl=trim_speech(load('/home/claude/lakstruestory-media/assets/shorts_v5/vo_fraser.wav')); g=TV-lufs(cl); cl=fade(cl*10**(g/20))
    card_t=t; TC=0.0; close_t=card_t+TC; T=close_t+3.4
    ins=[];fc=[];labs=[];n=0
    slab=[]
    for s in segs:
        tot=sum(w for _,w in s['shots']); ts=s['t0']
        for sh,w in s['shots']:
            al=s['d']*w/tot; a,f=shotchain(n,sh,al); ins+=a; fc.append(f); labs.append(f'[s{n}]'); n+=1
            if len(sh)>3 and sh[3]: slab.append((ts,ts+al,sh[3]))
            ts+=al
    fc.append(''.join(labs)+f"concat=n={n}:v=1:a=0[cc0];[cc0]tpad=stop_mode=clone:stop_duration=1[cc]")
    fc.append(f"color=c=black:s=1080x1920:r=30:d={T:.3f}[bk];[bk][cc]overlay=0:0:eof_action=pass,format=yuv420p[base0]")
    ins+=['-loop','1','-framerate','30','-t',f'{T:.3f}','-i','sk/sh/title.png','-loop','1','-framerate','30','-t',f'{T:.3f}','-i','sk/sh/close.png']
    fc.append(f"[{n}:v]fps=30,setsar=1,format=yuv420p[tv];[{n+1}:v]fps=30,setsar=1,format=yuv420p[cardv];[base0][tv]overlay=0:0:enable='between(t,{card_t:.3f},{close_t:.3f})'[bt];[bt][cardv]overlay=0:0:enable='gte(t,{close_t:.3f})'[base]"); n+=2
    static_png(f'sk/sh/{name}_static.png')
    ins+=['-i',f'sk/sh/{name}_static.png']; si=n; n+=1
    fc.append(f"[base][{si}:v]overlay=0:0:enable='lt(t,{card_t:.2f})'[b2]")
    prev='b2'; caps=[]
    for s_ in segs:
        if s_.get('hookcaps'):
            for a_,b_,t_ in s_['hookcaps']:
                ws=t_.split(); ch=[' '.join(ws[i:i+4]) for i in range(0,len(ws),4)]; tl=sum(len(c) for c in ch); u=a_
                for c in ch:
                    e=u+(b_-a_)*len(c)/tl; caps.append((s_['t0']+u,s_['t0']+e,c)); u=e
            continue
        if not s_['cap']: continue
        tw,st,en=align_words(s_['audio'],s_['cap'])
        c=[]
        for k,w in enumerate(tw):
            c.append(k)
            if len(c)>=3 or w.endswith(('.',',')) or k==len(tw)-1:
                caps.append((s_['t0']+st[c[0]],s_['t0']+en[c[-1]]+0.12,' '.join(tw[q] for q in c))); c=[]
    caps=[list(c) for c in caps]
    for j in range(len(caps)-1):
        caps[j][1]=caps[j+1][0]  # v6: hold the previous caption through every pause (band never empty)
    if caps: caps[-1][1]=max(caps[-1][1],card_t-0.04)  # v3: hold last caption to the closing card
    write_ass(caps,f'sk/sh/{name}.ass'); json.dump([[round(a,3),round(b,3),c] for a,b,c in caps],open(f'sk/sh/{name}_caps.json','w'))
    FNT=FD+'Poppins-Medium.ttf'
    for j,(a,b,lb) in enumerate(slab):
        fn=f'sk/sh/{name}_lab{j}.txt'; open(fn,'w').write(lb)
        fc.append(f"[{prev}]drawtext=fontfile={FNT}:textfile={fn}:expansion=none:x=40:y=304:fontsize=32:fontcolor=white:box=1:boxcolor=black@0.62:boxborderw=12:enable='between(t,{a:.3f},{b-0.02:.3f})'[L{j}]"); prev=f'L{j}'
    fc.append(f"[{prev}]subtitles=sk/sh/{name}.ass:fontsdir={ASS_FONTS}[capv]"); prev='capv'
    N=int((T+1)*SR); voice=np.zeros(N,np.float32)
    for s in segs: a=int(s['t0']*SR); voice[a:a+len(s['audio'])]+=s['audio']
    a=int((close_t+0.5)*SR); voice[a:a+len(cl)]+=cl
    m=load('music/bedA.mp3',20,T+3); m=m*10**((-39.3-dba(m[:int(T*SR)]))/20); print(name,'bed gain dB',round(-39.3-dba(load('music/bedA.mp3',20,T+3)[:int(T*SR)]),1)); m=np.pad(m,(0,max(0,N-len(m))))
    env=np.ones(len(m),np.float32); hb=int((hd+0.15)*SR); rp=int(0.3*SR); env[:hb]=0; env[hb:hb+rp]=np.linspace(0,1,rp)
    for sg in segs:
        if sg.get('real'):
            a=int((sg['t0']-0.15)*SR); b=int((sg['t0']+sg['sd']+0.25)*SR); env[a:b]=0
            env[a-rp:a]=np.minimum(env[a-rp:a],np.linspace(1,0,rp)); env[b:b+rp]=np.minimum(env[b:b+rp],np.linspace(0,1,rp))
    Tn=int(T*SR); fo=int(1.2*SR); env[Tn-fo:Tn]*=np.linspace(1,0,fo); env[Tn:]=0
    mix=(voice[:Tn]+(m*env)[:Tn]).astype(np.float32); mix.tofile(f'sk/sh/{name}.f32')
    pre=-16.0-lufs(mix)
    for _it in range(3):
        subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i',f'sk/sh/{name}.f32','-af',f'volume={pre:.2f}dB,alimiter=limit=0.80:attack=5:release=120:level=disabled','-ar','48000',f'sk/sh/{name}.wav'],check=True)
        got=lufs(load(f'sk/sh/{name}.wav')); print(name,'pre',round(pre,2),'got',round(got,2))
        if abs(got+16.0)<0.2: break
        pre+= -16.0-got
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i',f'sk/sh/{name}.f32','-af',f'volume={pre:.2f}dB,alimiter=limit=0.80:attack=5:release=120:level=disabled','-ar','48000',f'sk/sh/{name}.wav'],check=True)
    ins+=['-i',f'sk/sh/{name}.wav']
    cmd=['ffmpeg','-nostdin','-v','error','-y']+ins+['-filter_complex',';'.join(fc),'-map',f'[{prev}]','-map',f'{n}:a','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ac','2','-t',f'{T:.3f}','-movflags','+faststart',out]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode: print(r.stderr[-1500:]); return
    q=subprocess.run(['ffmpeg','-nostdin','-hide_banner','-i',out,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    print(name,'T',round(T,2),'I',re.findall(r'I:\s+(-?[\d.]+) LUFS',q)[-1],'TP',re.findall(r'Peak:\s+(-?[\d.]+) dBFS',q)[-1])

def L(k): return ''
if __name__=='__main__':
    import sys as _s; _s.path.insert(0,'/home/claude/lakstruestory-media/tools'); from shorts_closing_card import closing_card; closing_card(TITLE,'sk/sh/close.png'); title_card('sk/sh/title.png')
    def S(key,i,*shots): return dict(key=key,i=i,shots=[(('blur',f'{k}_{j}',0.0),1) for k,j in shots])
    H=lambda key,i,*shots: dict(src=None,key=key,i=i,shots=[(('blur',f'{k}_{j}',0.0),1) for k,j in shots])
    TAY=('blur','TAY6',0.0)
    PLANS={
     'A':(H('H1',0,('H1',0),('H1',1)),[S('H2',0,('H2',0),('H2',1)),S('H3',0,('H3',0),('H3',1),('H3',2))]),
     'B':(H('C3',0,('C3',0),('C3',1)),[S('C4',0,('C4',0),('C4',1)),S('C5',0,('C5',0),('C5',1)),S('C8',1,('C8',0),('C8',1))]),
     'C':(H('C8',0,('C8',0),('C8s2',1)),[S('B3',0,('B3',0),('B3',1)),dict(real=('RUFW',0.0,9.0),text="The documentary says the rebels earned as much as 400 million dollars from diamonds.",shots=[(('blur','CK_RUF_0',0.4),1)])]),
     'D':(H('D4',0,('D4',1)),[dict(key='D7',i=0,shots=[(TAY,2),(('blur','D8_0',0.0),1)]),S('D10',0,('D10s',0),('D10s',1))]),
    }
    for w in sys.argv[1:]:
        hook,parts=PLANS[w]; build(w,hook,parts,f'sk/sh/naomi_SHORT_{w}_'+('v7' if w=='C' else 'v6')+'_1080x1920.mp4')
