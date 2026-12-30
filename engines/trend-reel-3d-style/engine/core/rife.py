import os,sys,time,numpy as np,cv2,openvino as ov
c_=ov.Core(); m_=c_.read_model('../assets/model/rife49.xml'); nm=[i.any_name for i in m_.inputs]; m_.reshape({nm[0]:[1,3,1920,1088],nm[1]:[1,3,1920,1088],nm[2]:[1]})
S=c_.compile_model(m_,'CPU',{'INFERENCE_NUM_THREADS':4,'PERFORMANCE_HINT':'LATENCY','INFERENCE_PRECISION_HINT':'bf16'})
ld=lambda f:np.pad(cv2.imread(f'frames/f{f:04d}.png')[:,:,::-1].astype(np.float32).transpose(2,0,1)[None]/255,((0,0),(0,0),(0,0),(0,8)),'edge')
for f in map(int,open('work/mid.txt').read().split()):
    o=f'frames/m{f:04d}.jpg'
    if os.path.exists(o): continue
    r=S([ld(f-1),ld(f+1),np.array([.5],np.float32)])[0][0,:,:1920,:1080]; cv2.imwrite(o+'.tmp.jpg',np.clip(r.transpose(1,2,0)[:,:,::-1]*255+.5,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,97,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]); os.replace(o+'.tmp.jpg',o)
