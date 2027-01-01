import json,re,difflib,subprocess,numpy as np,sys
from faster_whisper import WhisperModel
L={e[0]:e[1:] for e in json.load(open('lines.json')) if e[0].startswith('G')}
NUM={'1968':'nineteen sixty eight','twenty-first':'twenty first','twenty-seventh':'twenty seventh'}
def norm(t):
    t=t.lower().replace('-',' ').replace('1968','nineteen sixty eight')
    return re.sub(r'[^a-z ]','',t).split()
for mn in ['small.en','medium.en']:
    m=WhisperModel(mn,device='cpu',compute_type='int8',cpu_threads=2)
    for k,v in L.items():
        raw=subprocess.run(['ffmpeg','-v','error','-i',f'tts/out/{k}.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
        a=np.frombuffer(raw,dtype=np.float32)
        segs,_=m.transcribe(a,beam_size=5,language='en')
        hyp=' '.join(s.text for s in segs)
        ref=' '.join(v)
        r=difflib.SequenceMatcher(None,norm(ref),norm(hyp)).ratio()
        print(mn,k,round(r,2),'|',hyp.strip()[:400])
