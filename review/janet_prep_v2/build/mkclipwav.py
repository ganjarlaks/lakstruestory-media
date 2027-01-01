import subprocess,os
from shots import CLIPDEF,SRC
for n,w in CLIPDEF.items():
    parts=[]
    for i,(k,s,d) in enumerate(w):
        o=f'clips/_{n}_{i}.wav'
        subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(s),'-t',str(d),'-i',SRC[k],'-vn','-ac','1','-ar','48000',o],check=True); parts.append(o)
    lst=f'clips/_{n}.txt'; open(lst,'w').write(''.join(f"file '{p[6:]}'\n" for p in parts))
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',f'clips/{n}.wav'],check=True)
    print(n)
