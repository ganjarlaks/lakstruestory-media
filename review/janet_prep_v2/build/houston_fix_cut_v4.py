import cv2,numpy as np,subprocess
W,H=1280,720
raw=subprocess.run(['ffmpeg','-nostdin','-v','error','-i','/tmp/B1_0_orig.mp4','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3).copy()
med=np.load('med.npy'); x0,y0=505,325
m=(med>25).astype(np.uint8)*255
m[:18,:]=0                      # antenna (background), not caption
m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
M=np.zeros((H,W),np.uint8); M[y0:y0+m.shape[0],x0:x0+m.shape[1]]=m
cv2.imwrite('mask_full.png',M)
for i in range(len(fr)):
    if 15<=i<=97:
        fr[i]=cv2.inpaint(fr[i],M,4,cv2.INPAINT_TELEA)
p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1280x720','-r','25','-i','-','-an','-c:v','libx264','-crf','16','-preset','veryfast','-threads','1','B1_0_fixed.mp4'],stdin=subprocess.PIPE)
p.stdin.write(fr.tobytes()); p.stdin.close(); p.wait()
