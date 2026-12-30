"""post.py still <frames> <out> t1,t2 | seg <frames> f0 f1 out.mp4 | prev <frames> out.mp4"""
import sys,os,math,numpy as np,cv2,subprocess
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920; FPS=30; sm=lambda u:(lambda v:v*v*(3-2*v))(min(1,max(0,u)))
def font(s,w=900): f=ImageFont.truetype('../assets/fonts/Montserrat.ttf',s); f.set_variation_by_axes([w]); return f
def text(t,size,fill,sw,lh=1.06):
    f=font(size); L=t.split('\n'); im=Image.new('RGBA',(W,int(size*lh*len(L)+sw*4+20)),(0,0,0,0)); sh=im.copy(); d=ImageDraw.Draw(im); e=ImageDraw.Draw(sh)
    for i,l in enumerate(L):
        y=sw*2+i*size*lh; w=d.textlength(l,font=f); x=(W-w)/2; e.text((x,y+6),l,font=f,fill=(0,0,0,120),stroke_width=sw,stroke_fill=(0,0,0,120)); d.text((x,y),l,font=f,fill=fill,stroke_width=sw,stroke_fill=(8,8,8,255))
    sh=np.array(sh); sh=cv2.GaussianBlur(sh,(0,0),6); a=np.array(im).astype(np.float32); b=sh.astype(np.float32); al=a[...,3:]/255; bl=b[...,3:]/255; o=np.dstack([a[...,:3]*al,al+bl*(1-al)]); return o   # premultiplied
T=[(0,14,text('Christmas\nas a kid',104,(255,255,255,255),11)),(14,34.9,text('Christmas\nnow',104,(255,34,34,255),11)),(34.9,99,text('Some things\nnever change',98,(255,255,255,255),11))]
def comp(im,o,cy,s=1.0,cx=W/2,a=1.0):
    if s!=1: o=cv2.resize(o,None,fx=s,fy=s,interpolation=cv2.INTER_LINEAR)
    h,w=o.shape[:2]; x=int(cx-w/2); y=int(cy-h/2); x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    q=o[y0-y:y1-y,x0-x:x1-x]; im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-q[...,3:]*a)+q[...,:3]*a
def glyph(c,size,fill,sw): 
    f=font(size); im=Image.new('RGBA',(size*2,size*2),(0,0,0,0)); ImageDraw.Draw(im).text((size,size),c,font=f,fill=fill,stroke_width=sw,stroke_fill=(8,8,8,255),anchor='mm'); a=np.array(im).astype(np.float32); al=a[...,3:]/255; return np.dstack([a[...,:3]*al,al])
ZG=glyph('Z',110,(255,255,255,255),9); EX=glyph('!',260,(255,40,40,255),16)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VG=(1-.20*np.clip(((xx-W/2)/(W*.78))**2+((yy-H/2)/(H*.72))**2-.25,0,1)**1.1)[...,None]
R=np.random.default_rng(5); FL=np.stack([R.uniform(0,W,150),R.uniform(0,H,150),R.uniform(2,8,150),R.uniform(.5,1.6,150),R.uniform(0,6.28,150)],1); SMK=[(R.uniform(-150,150),R.uniform(0,1.2),R.uniform(60,120),R.uniform(0,6.28)) for _ in range(16)]
SO=cv2.GaussianBlur(np.pad(np.ones((60,60),np.float32),70),(0,0),22); SO/=SO.max()
def look(t):   # saturation, gain, cool
    if 14<=t<19.34: return .10,.84,.05
    if 31.5<=t<34.92: u=sm((t-32.4)/1.2); return 1.08-.62*u,1-.10*u,.03*u
    return 1.08,1.0,0
def grade(x,s,g,c):
    l=(x@np.array([.299,.587,.114],np.float32))[...,None]; y=(l+(x-l)*s)*g; 
    if c: y=y*np.array([1-c,1,1+c*1.6],np.float32)
    return y
def render(im,t):
    x=im.astype(np.float32); 
    if x.shape[0]!=H: x=cv2.resize(x,(W,H),interpolation=cv2.INTER_CUBIC)
    b=cv2.resize(x,(W//4,H//4),interpolation=cv2.INTER_AREA); l=b@np.array([.3,.55,.15],np.float32); b=b*np.clip((l[...,None]-236)/16,0,1); b=cv2.GaussianBlur(b,(0,0),5)*.55+cv2.GaussianBlur(b,(0,0),18)*.5; x=x+cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR)*.24
    if 25<=t<27.5 and t>26.15:      # holy light
        u=sm((t-26.15)/.35); a=np.arctan2(xx-W/2,yy+260); r=np.hypot(xx-W/2,yy+260); ray=(.5+.5*np.sin(a*22+t*.8))*(.6+.4*np.sin(a*9-t*.6)); x+=(ray*np.clip(1.15-r/1900,0,1)*np.clip(r/500,0,1)*95*u)[...,None]*np.array([1,.86,.48],np.float32)
    if 23.12<=t<25:                # cartoon burnt wisps rising off the cookies
        q=t-23.12; g_=np.zeros((H,W),np.uint8); o_=np.zeros((H,W),np.uint8)
        for dx,ph,amp,ln in((-190,0,20,190),(0,1.9,24,235),(190,3.7,20,190)):
            gr=sm((q-.05-abs(dx)*.0006)/.4); n=48
            if gr<=.08: continue
            pts=[]
            for j in range(n):
                f=j/(n-1)*gr; pts.append((540+dx*(1+.13*max(0,q-.6))+amp*(.35+f)*math.sin(f*7.5-q*6.5+ph),1264+86*max(0,q-.6)-f*ln,(math.sin(math.pi*min(1,.12+f*.88))**.7)*11+1.5))
            for r_,buf in((5,o_),(0,g_)):
                for j in range(n-1): 
                    (xa,ya,wa),(xb,yb,_)=pts[j],pts[j+1]; cv2.line(buf,(int(xa*8),int(ya*8)),(int(xb*8),int(yb*8)),255,int(wa+2*r_),cv2.LINE_AA,3)
        for buf,col,al in((o_,(38,34,36),.85),(g_,(196,192,194),.95)):
            k=(buf.astype(np.float32)/255*al)[...,None]; x=x*(1-k)+np.array(col,np.float32)*k
    s,g,c=look(t)
    if 19.34<=t<19.95:             # colour floods back in from the door
        u=sm((t-19.34)/.6); r=np.hypot(xx-W/2,(yy-1050)*.8); m=np.clip((u*1500-r)/160+1,0,1)[...,None]; ring=np.exp(-((r-u*1500)/70)**2)[...,None]*(1-u)*90; x=grade(x,.10,.84,.05)*(1-m)+grade(x,1.08,1,0)*m+ring
    else: x=grade(x,s,g,c)
    if 19.3<=t<22.5 or 29.5<=t<30.9:   # snow blowing in
        a=1.0 if t<21 else .5
        for X,Y,S,V,p in FL[:110 if t<21 else 60]:
            cx=(X+60*math.sin(t*2+p)+t*120*V)%W; cy=(Y+t*330*V)%H; cv2.circle(x,(int(cx*8),int(cy*8)),int(S*8),(250,252,255),-1,cv2.LINE_AA,3)
    for a,k in((8.42,.35),(19.36,.5),(34.92,.45)):
        if a<=t<a+.12: x=x+(255-x)*k*(1-(t-a)/.12)
    x=x*VG; x=np.clip(x,0,255)
    for c0,c1,P in((12,14,[(700,640)]),(27.5,29.5,[(640,560),(250,820),(700,900)])):
        if c0<=t<c1:
            for j,(X,Y) in enumerate(P):
                for k in range(3):
                    a=((t-c0)*.6+k/3+j*.21)%1; 
                    if (t-c0)*.6+k/3+j*.21<.15: continue
                    comp(x,ZG,Y-a*330,.35+.65*a,X+a*170+18*math.sin(a*9),math.sin(math.pi*min(1,a*1.05))**.6)
    if 18.2<=t<19: u=min(1,(t-18.2)/.12); comp(x,EX,560,.4+.6*u+.12*math.sin(u*math.pi),760)
    for a,b_,o in T:
        if a<=t<b_: q=t-a; k=1 if a==0 else (1+.16*math.exp(-9*q)*math.cos(22*q)); comp(x,o,292,k)
    return np.clip(x,0,255).astype(np.uint8)
def load(d,f):
    for p in(f'{d}/f{f:04d}.png',f'{d}/m{f:04d}.jpg'):
        if os.path.exists(p): return cv2.imread(p)[:,:,::-1]
    return cv2.imread(f'{d}/f{f-1:04d}.png')[:,:,::-1]
def enc(out,crf=15,extra=[]): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-',*extra,'-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf',str(crf),'-preset','medium' if crf<20 else 'veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','2',out],stdin=subprocess.PIPE)
if __name__=='__main__':
    m,d=sys.argv[1:3]
    if m=='still':
        os.makedirs(sys.argv[3],exist_ok=True)
        for t in sys.argv[4].split(','): f=int(round(float(t)*30)); f-=f%int(os.environ.get('STEP','1')); Image.fromarray(render(load(d,f),f/30)).save(f'{sys.argv[3]}/f{f:04d}.png')
    else:
        a,b=(int(sys.argv[3]),int(sys.argv[4])); p=enc(sys.argv[5],int(os.environ.get('CRF','15')))
        for f in range(a,b): p.stdin.write(render(load(d,f),f/30).tobytes())
        p.stdin.close(); sys.exit(p.wait())
