"""qa.py: specs, loudness, black / frozen / single-frame-glitch check and a contact sheet for every file in out/"""
import cv2,numpy as np,subprocess,glob,sys,reel as Q
V=sorted(glob.glob(f'out/{Q.NAME}*.mp4')); P=[]
for v in V:
    print(v,subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=width,height,r_frame_rate,nb_read_packets,duration','-of','csv=p=0',v],capture_output=True,text=True).stdout.strip())
    P.append(subprocess.Popen(['ffmpeg','-hide_banner','-nostats','-i',v,'-vn','-af','ebur128=peak=true:framelog=quiet','-f','null','-'],stderr=subprocess.PIPE,text=True))
c=cv2.VideoCapture(V[0]); L=[]; T=[]
while 1:
    k,f=c.read()
    if not k: break
    if len(L)%15==7: T.append(cv2.resize(f,(216,384),interpolation=cv2.INTER_AREA))
    L.append(cv2.resize(f,(135,240),interpolation=cv2.INTER_AREA).astype(np.float32))
L=np.array(L); d=np.abs(L[1:]-L[:-1]).mean((1,2,3)); n=len(L); ok=n==Q.N
print('frames',n,'expected',Q.N,'' if ok else '<-- WRONG'); print('black frames',np.where(L.mean((1,2,3))<12)[0].tolist(),' frozen',(np.where(d<.05)[0]+1).tolist())
print('one-frame glitches',[i for i in range(1,n-1) if min(d[i-1],d[i])>4*np.abs(L[i+1]-L[i-1]).mean()+1])
print('big jumps away from cuts (should be planned pops/flashes)',[int(i)+1 for i in np.where(d>30)[0] if min(abs(i+1-x) for x in Q.CUTS)>1])
for v,p in zip(V,P): e=p.communicate()[1]; print(v,[l.strip() for l in e.splitlines() if 'I:' in l or 'Peak:' in l])
while len(T)%10: T.append(np.zeros_like(T[0]))
cv2.imwrite('work/qa.jpg',np.vstack([np.hstack(T[i:i+10]) for i in range(0,len(T),10)])); print('now LOOK at work/qa.jpg')
