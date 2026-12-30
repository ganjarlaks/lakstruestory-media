import subprocess,re
def run(g):
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','mix_raw.f32','-af',f'volume={g}dB,alimiter=limit=0.68:attack=5:release=120:level=disabled','-ar','48000','mix_final.wav'],check=True)
    r=subprocess.run(['ffmpeg','-nostdin','-hide_banner','-nostats','-i','mix_final.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    s=r[r.rindex('Summary:'):]
    return float(re.search(r'I:\s+(-?[\d.]+) LUFS',s).group(1)),float(re.search(r'Peak:\s+(-?[\d.]+) dBFS',s).group(1))
g=0.0
for _ in range(4):
    I,P=run(g); print('pre',g,'I',I,'TP',P,flush=True)
    if abs(I+16.0)<=0.2 and P<=-1.5: break
    g+=(-16.0-I)
print('FINAL',g,I,P)
