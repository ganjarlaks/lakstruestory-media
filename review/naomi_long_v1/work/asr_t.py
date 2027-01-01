import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
f,s,d=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); lang=sys.argv[4] if len(sys.argv)>4 else None
x=np.frombuffer(subprocess.check_output(['ffmpeg','-nostdin','-v','error','-ss',str(s),'-t',str(d),'-i',f,'-f','f32le','-ac','1','-ar','16000','-']),dtype=np.float32)
m=WhisperModel('tiny',device='cpu',compute_type='int8',cpu_threads=1)
seg,info=m.transcribe(x,language=lang,beam_size=1)
print('LANG',info.language,round(info.language_probability,2))
for y in seg: print(round(s+y.start,1),round(s+y.end,1),y.text.strip())
