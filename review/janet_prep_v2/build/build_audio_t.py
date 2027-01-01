import subprocess,json,re,numpy as np,scipy.signal as ss
from plan_t import *
SR=48000
tl,T=timeline()
def load(path,ss_=None,dur=None):
    cmd=['ffmpeg','-nostdin','-v','error']+(['-ss',str(ss_)] if ss_ else [])+(['-t',str(dur)] if dur else [])+['-i',path,'-ac','1','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(cmd,capture_output=True).stdout,dtype=np.float32).copy()
def lufs(x):
    import tempfile,os
    p=tempfile.mktemp(suffix='.f32'); x.astype(np.float32).tofile(p)
    r=subprocess.run(['ffmpeg','-nostdin','-hide_banner','-f','f32le','-ar',str(SR),'-ac','1','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    os.remove(p); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
f1,f2,f3,f4=20.598997,107.65265,737.86223,12194.217
nums=[(2*np.pi*f4)**2*10**(1.9997/20),0,0,0,0]
dens=np.polymul([1,4*np.pi*f4,(2*np.pi*f4)**2],[1,4*np.pi*f1,(2*np.pi*f1)**2])
dens=np.polymul(np.polymul(dens,[1,2*np.pi*f3]),[1,2*np.pi*f2]); b_,a_=ss.bilinear(nums,dens,SR)
def dba(x): y=ss.lfilter(b_,a_,x); return 20*np.log10(np.sqrt(np.mean(y**2))+1e-12)
def limit(x,thr=0.7):
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    g=np.minimum(1.0,thr/np.maximum(np.abs(x),1e-9))
    g=minimum_filter1d(g,int(0.006*SR)); g=uniform_filter1d(g,int(0.006*SR))
    g=np.minimum(g,minimum_filter1d(g,1)); return (x*g).astype(np.float32)
def fade(x,fi=0.05,fo=0.08):
    x=x.copy(); a=int(fi*SR); b=int(fo*SR)
    x[:a]*=np.linspace(0,1,a); x[-b:]*=np.linspace(1,0,b); return x
N=int((T+2)*SR); voice=np.zeros(N,np.float32); clipt=np.zeros(N,np.float32); win=[]
TV=-16.0
for it in tl:
    s0=int(it['t0']*SR)
    if it['kind']=='nar':
        n=it['name']; x=load(f'tts/out/{n}.wav'); g=TV-lufs(x); x=fade(x*10**(g/20)); voice[s0:s0+len(x)]+=x; print(n,round(g,1),'dB')
    elif it['kind']=='clip':
        x=load(f"clips/{it['name']}.wav"); g=max(-18,min(28,TV-lufs(x))); x=limit(x*10**(g/20)); print('  clip LUFS after',round(lufs(x),1),'peak',round(20*np.log10(np.abs(x).max()),1))
        s1=s0+int(pre(it['name'])*SR); clipt[s1:s1+len(x)]+=x; win.append((s1/SR,(s1+len(x))/SR)); print(it['name'],round(g,1),'dB')
    elif it['name']=='close1':
        x=load('tts/out/CL.wav'); g=TV-lufs(x); x=fade(x*10**(g/20)); s1=s0+int(0.1*SR); voice[s1:s1+len(x)]+=x; print('CLOSE',round(g,1),'dB',len(x)/SR,'s in card of',it['d'])
# music bed v3: pocket EQ, loop with 2 s equal-power crossfade, gain from voice A/K
import os
MUS=os.environ.get('MUS','music/bedA.mp3')
raw=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',MUS,'-ac','1','-ar',str(SR),'-af','equalizer=f=1500:t=q:w=0.5:g=-4','-f','f32le','-'],capture_output=True).stdout,dtype=np.float32).copy()
xf=int(2*SR); L0=len(raw)
first=raw[:L0-int(6*SR)]; body=raw[int(20*SR):L0-int(6*SR)]; parts=[first]; tot=len(first)
while tot<N: parts.append(body); tot+=len(body)-xf
mus=parts[0]
for p in parts[1:]:
    fo=np.linspace(1,0,xf)**0.5; fi=np.linspace(0,1,xf)**0.5
    mus=np.concatenate([mus[:-xf],mus[-xf:]*fo+p[:xf]*fi,p[xf:]])
mus=mus[:N]
Tn=int(T*SR); span=mus[:Tn]
actv=np.convolve(np.abs(voice),np.ones(int(0.5*SR))/int(0.5*SR),'same')>2e-3
vA=dba(voice[actv]); vK=lufs(voice[actv])
A=dba(span); K=lufs(span)
gA=(vA-float(os.environ.get('AGAP','15.7')))-A; gK=(vK-float(os.environ.get('KGAP','12.0')))-K
gm=min(gA,gK)
print('vA',round(vA,1),'vK',round(vK,1),'span A',round(A,1),'K',round(K,1),'gA',round(gA,1),'gK',round(gK,1),'-> gain',round(gm,1))
mus=mus*10**(gm/20)
env=np.ones(N,np.float32); rp=int(0.3*SR)
for a,b in win:
    a=int((a-(0.0 if a<10 else 0.2))*SR); b=int((b+0.2)*SR)
    env[a:b]=0
    env[a-rp:a]=np.minimum(env[a-rp:a],np.linspace(1,0,rp)); env[b:b+rp]=np.minimum(env[b:b+rp],np.linspace(0,1,rp))
env[:int(0.5*SR)]*=np.linspace(0,1,int(0.5*SR))
fo=int(1.5*SR); env[Tn-fo:Tn]*=np.linspace(1,0,fo); env[Tn:]=0
# bed levels under narration (diagnostic)
act=np.convolve(np.abs(voice),np.ones(int(0.5*SR))/int(0.5*SR),'same')>2e-3
vv=voice[act[:len(voice)]]; bb=(mus*env)[act[:len(mus)]]
print('voice K',round(lufs(voice[act]),1),'voice A',round(dba(vv),1),'bed A under voice',round(dba(bb),1),'-> A gap',round(dba(vv)-dba(bb),1),'bed K',round(lufs(bb),1),'K gap',round(lufs(voice[act])-lufs(bb),1))

# per-segment bed lift: where bed sits >14.3 dB (K) under the voice, lift it toward 14.0 (max +8 dB), smooth across segments
pts=[]
for it in tl:
    if it['kind']!='nar': continue
    a=int(it['t0']*SR); b=int((it['t0']+it['d'])*SR); v=voice[a:b]; bd=(mus*env)[a:b]
    if len(v)<SR*2: continue
    a2=np.convolve(np.abs(v),np.ones(int(0.5*SR))/int(0.5*SR),'same')>2e-3
    if a2.sum()<SR: continue
    gk=lufs(voice[a:b][a2])-lufs(bd[a2]); lift=float(np.clip(gk-14.0,0,8)) if gk>14.3 else 0.0
    pts.append((it['t0']+it['d']/2,lift)); 
xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
tt=np.arange(N)/SR; lg=np.interp(tt,xs,ys)
from scipy.ndimage import uniform_filter1d
lg=uniform_filter1d(lg,int(1.5*SR)); print('LIFT',[(round(x),round(y,1)) for x,y in pts if y>0])
env=env*10**(lg/20)
mix=(voice+clipt+mus*env)[:Tn]
print('mix LUFS',lufs(mix),'peak',20*np.log10(np.abs(mix).max()))
mix.astype(np.float32).tofile('mix_raw.f32')
json.dump({'win':win,'T':T},open('mix_info.json','w'))
# per-segment bed gaps
mx=0;rows=[]
for it in tl:
    if it['kind']!='nar': continue
    a=int(it['t0']*SR); b=int((it['t0']+it['d'])*SR)
    v=voice[a:b]; bd=(mus*env)[a:b]
    if len(v)<SR*2: continue
    act2=np.convolve(np.abs(v),np.ones(int(0.5*SR))/int(0.5*SR),'same')>2e-3
    if act2.sum()<SR: continue
    ga=dba(v[act2])-dba(bd[act2]); gk=lufs(v[act2])-lufs(bd[act2]); rows.append((it['name'],round(ga,1),round(gk,1)))
print('SEG',rows); print('max A gap',max(r[1] for r in rows),'max K gap',max(r[2] for r in rows),'min K',min(r[2] for r in rows))
