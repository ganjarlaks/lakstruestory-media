# v5: key-moment clip (Jackson/Timberlake finale) + neighbours for block B5 and Short A hook. HS = CBS halftime fan upload on archive.org.
import subprocess,sys
sys.path.insert(0,'.')
from shots import SRC
HS=SRC['HS']
DL='delogo=x=1138:y=70:w=100:h=100'
def cut(ss,dur,out,blur_from=None):
    vf=DL
    if blur_from is not None: vf+=f",gblur=sigma=28:steps=3:enable='gte(t,{blur_from:.3f})'"
    cmd=['nice','-n','15','ffmpeg','-nostdin','-v','error','-y','-ss',f'{ss:.3f}','-t',f'{dur:.3f}','-i',HS,'-an','-vf',vf,'-c:v','libx264','-crf','16','-preset','veryfast','-threads','1',out+'.t.mp4']
    subprocess.run(cmd,check=True); import os; os.rename(out+'.t.mp4',out); print('ok',out)
PULL=672.00   # first exposed frame is 672.05; blur starts 672.00 (fully covers)
cut(669.99,2.95,'cuts/B5_0.mp4',PULL-669.99)
cut(648.0,7.6,'cuts/B5_1.mp4')
cut(673.40,3.2,'cuts/B5_2.mp4')
cut(670.44,2.7,'cuts/KEYA_0.mp4',PULL-670.44)
