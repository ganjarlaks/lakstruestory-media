import subprocess,json,os,numpy as np
SRCS={}
CACHE='gains.json'
C=json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def calc(path,pre,start,ln,alpha):
    k=f'{path}|{start}|{ln}|{alpha}'
    if k in C: return C[k]
    vf=f"{pre},fps=1.5,scale=160:120,format=rgb24"
    raw=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',f'{start:.2f}','-t',f'{ln:.2f}','-i',path,'-vf',vf,'-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.uint8)
    if a.size<160*120*3: g=[1,1,1]
    else:
        a=a[:a.size//(160*120*3)*160*120*3].reshape(-1,3).astype(float)
        y=a.mean(1); m=(y>35)&(y<225)
        if m.sum()<500: m=y>10
        mu=a[m].mean(0) if m.sum()>200 else a.mean(0)
        t=mu.mean(); g=[float(np.clip((t/c)**alpha,0.6,1.9)) for c in mu]
        g=[round(x/ max(g[1],1e-6),3) for x in g]   # keep green gain 1
    C[k]=g; json.dump(C,open(CACHE,'w'))
    return g
