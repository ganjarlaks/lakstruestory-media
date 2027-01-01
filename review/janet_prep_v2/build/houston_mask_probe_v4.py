import cv2,numpy as np,subprocess,sys
W,H=1280,720
raw=subprocess.run(['ffmpeg','-nostdin','-v','error','-i','/tmp/B1_0_orig.mp4','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3); print(fr.shape)
k=cv2.getStructuringElement(cv2.MORPH_RECT,(9,9))
x0,x1,y0,y1=505,775,325,395
resp=[]
for i in range(len(fr)):
    g=cv2.cvtColor(fr[i],cv2.COLOR_BGR2GRAY)
    th=cv2.morphologyEx(g,cv2.MORPH_TOPHAT,k).astype(np.float32)
    resp.append(th[y0:y1,x0:x1])
resp=np.array(resp)
for i in range(0,len(fr),5): print(i, round(i/25,2), resp[i].max(), (resp[i]>40).sum())
med=np.median(resp[45:70],axis=0)
np.save('med.npy',med)
m=(med>25).astype(np.uint8)*255
cv2.imwrite('mask_probe.png',cv2.resize(m,None,fx=4,fy=4,interpolation=cv2.INTER_NEAREST))
print(m.sum()//255)
