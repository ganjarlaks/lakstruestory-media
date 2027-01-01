import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
f,s,d=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
x=np.frombuffer(subprocess.check_output(['ffmpeg','-nostdin','-v','error','-ss',str(s),'-t',str(d),'-i',f,'-f','f32le','-ac','1','-ar','16000','-']),dtype=np.float32)
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
seg,_=m.transcribe(x,language='en',beam_size=1,word_timestamps=True)
for y in seg: print(round(s+y.start,1),round(s+y.end,1),y.text.strip())
