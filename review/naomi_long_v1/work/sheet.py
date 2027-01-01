import subprocess,sys
from PIL import Image,ImageDraw
src,crop,step,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
st=int(sys.argv[5]) if len(sys.argv)>5 else 0; en=int(sys.argv[6]) if len(sys.argv)>6 else None
d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src]))
en=en or int(d)
ts=list(range(st,en,step)); W,H=200,112; C=10; R=(len(ts)+C-1)//C
S=Image.new('RGB',(W*C,H*R))
for i,t in enumerate(ts):
    vf=(crop+',' if crop!='null' else '')+f'scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2'
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(t),'-i',src,'-frames:v','1','-vf',vf,'/tmp/s.jpg'])
    im=Image.open('/tmp/s.jpg'); ImageDraw.Draw(im).text((3,3),str(t),fill=(255,255,0)); S.paste(im,((i%C)*W,(i//C)*H))
S.save(out,quality=75); print(d,len(ts))
