"""post.py still <frames> <out> t1,t2 | seg <frames> f0 f1 out.mp4"""
import sys,os,math,numpy as np,cv2,subprocess
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920; FPS=30; sm=lambda u:(lambda v:v*v*(3-2*v))(min(1,max(0,u)))
def font(s,w=900): f=ImageFont.truetype('../assets/fonts/Montserrat.ttf',s); f.set_variation_by_axes([w]); return f
def text(L,sw=11):   # L = [(line,size,fill)]
    hs=[int(s*1.10) for _,s,_ in L]; im=Image.new('RGBA',(W,sum(hs)+sw*4+20),(0,0,0,0)); sh=im.copy(); d=ImageDraw.Draw(im); e=ImageDraw.Draw(sh); y=sw*2
    for (l,s,c),h in zip(L,hs):
        f=font(s); w=d.textlength(l,font=f); assert w+2*sw<W-60,(l,w); x=(W-w)/2; k=max(7,int(sw*s/104)); e.text((x,y+6),l,font=f,fill=(0,0,0,120),stroke_width=k,stroke_fill=(0,0,0,120)); d.text((x,y),l,font=f,fill=c,stroke_width=k,stroke_fill=(8,8,8,255)); y+=h
    sh=cv2.GaussianBlur(np.array(sh),(0,0),6); a=np.array(im).astype(np.float32); b=sh.astype(np.float32); al=a[...,3:]/255; bl=b[...,3:]/255; return np.dstack([a[...,:3]*al,al+bl*(1-al)])
wh=(255,255,255,255); T=[(0,4.59,text([("Today's kids",116,wh),('entertaining themselves:',66,wh)])),(4.59,26.82,text([('90s kids',124,(255,214,40,255)),('entertaining themselves:',66,wh)])),(26.82,99,text([('90s kids',116,(255,214,40,255)),("with today's toys:",84,wh)]))]
def comp(im,o,cy,s=1.0,cx=W/2,a=1.0):
    if s!=1: o=cv2.resize(o,None,fx=s,fy=s,interpolation=cv2.INTER_LINEAR)
    h,w=o.shape[:2]; x=int(cx-w/2); y=int(cy-h/2); x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    q=o[y0-y:y1-y,x0-x:x1-x]; im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-q[...,3:]*a)+q[...,:3]*a
def spark(r):
    n=r*2+1; y,x=np.mgrid[-r:r+1,-r:r+1].astype(np.float32)/r; k=np.clip(1-(np.abs(x)**.5+np.abs(y)**.5),0,1)**.6; g=np.exp(-(x*x+y*y)*9)*.55; a=np.clip(k*1.6+g,0,1)*np.clip((1-np.hypot(x,y))*6,0,1); return np.dstack([a*255,a*(236+19*k),a*(150+105*k),a])
SP=spark(90)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VG=(1-.18*np.clip(((xx-W/2)/(W*.78))**2+((yy-H/2)/(H*.72))**2-.25,0,1)**1.1)[...,None]
R=np.random.default_rng(7); LN=[(a,R.uniform(.015,.045),R.uniform(560,760)) for a in np.linspace(0,2*math.pi,34)[:-1]+R.uniform(-.06,.06,33)]
SPK=[(180,1480,.0,1.1),(860,1130,.25,1.3),(520,1370,.5,.9),(930,1420,.75,.8),(240,1000,.4,.8),(700,1240,.95,1.1),(330,1330,1.2,1.0),(840,900,1.1,.7)]
def lines(x,cx,cy,al,seed):   # radial speed lines from the edges
    m=np.zeros((H,W),np.uint8)
    for a,w,r in LN:
        a+=seed*.7; r*=1.15; p=[(cx+r*math.cos(a),cy+r*math.sin(a)*1.25),(cx+2300*math.cos(a-w),cy+2300*math.sin(a-w)),(cx+2300*math.cos(a+w),cy+2300*math.sin(a+w))]; cv2.fillConvexPoly(m,(np.array(p)*8).astype(np.int32),255,cv2.LINE_AA,3)
    k=(m.astype(np.float32)/255*al)[...,None]; return x*(1-k)+255*k
def render(im,t):
    x=im.astype(np.float32)
    if x.shape[0]!=H: x=cv2.resize(x,(W,H),interpolation=cv2.INTER_CUBIC)
    old=4.59<=t<26.82
    b=cv2.resize(x,(W//4,H//4),interpolation=cv2.INTER_AREA); l=b@np.array([.3,.55,.15],np.float32); g=b*np.clip((l[...,None]-236)/16,0,1); g=cv2.GaussianBlur(g,(0,0),5)*.55+cv2.GaussianBlur(g,(0,0),18)*.5; x=x+cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR)*.24
    if old:                            # soft warm diffusion for the memories
        s=cv2.resize(cv2.GaussianBlur(b,(0,0),9),(W,H),interpolation=cv2.INTER_LINEAR); sc=255-(255-np.clip(x,0,255))*(255-s*.30)/255; x=x*.62+sc*.38
    l=(x@np.array([.299,.587,.114],np.float32))[...,None]; x=l+(x-l)*(1.10 if old else 1.08)
    if 14.93<=t<15.4: x=lines(x,540,1000,.5*sm((t-14.93)/.2),int(t*15))
    if 19.6<=t<20.533:                 # hypnotic swirl rings
        r=np.hypot(xx-560,(yy-1010)); a=np.arctan2(yy-1010,xx-560); u=sm((t-19.6)/.5); k=(np.sin(r/34-(t-19.6)*9+a*2)>0).astype(np.float32); k=cv2.GaussianBlur(k,(0,0),2)*np.clip((r-430)/330,0,1)*.17*u; x=x*(1-k[...,None])+255*k[...,None]
    for a,k,d in((1.36,.30,.10),(12.92,.45,.13),(17.14,.5,.13),(22.493,.35,.12),(28.053,.85,.20)):
        if a<=t<a+d: x=x+(255-x)*k*(1-(t-a)/d)
    x=np.clip(x*VG,0,255)
    if 25.033<=t<26.833:
        for X,Y,p,s in SPK:
            q=(t-25.033-p*.8)%1.05
            if t-25.033>=p*.8 and q<.6: comp(x,SP,Y,s*(.25+.95*math.sin(math.pi*q/.6)),X,math.sin(math.pi*q/.6)**.5)
    if 28.053<=t<28.25: x=lines(x,500,1130,.55*(1-(t-28.053)/.2),1)
    if 4.23<=t<5.0:                    # white memory dissolve
        k=sm((t-4.23)/.37) if t<4.59 else 1-sm((t-4.60)/.40); x=x+(255-x)*k
    for a,b_,o in T:
        if a<=t<b_: q=t-a; k=1 if a==0 else (1+.16*math.exp(-9*q)*math.cos(22*q)); comp(x,o,286,k)
    return np.clip(x,0,255).astype(np.uint8)
def load(d,f):
    for p in(f'{d}/f{f:04d}.png',f'{d}/m{f:04d}.jpg'):
        if os.path.exists(p): return cv2.imread(p)[:,:,::-1]
    raise SystemExit(f'missing frame {f}')
def enc(out,crf=15): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf',str(crf),'-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','2',out],stdin=subprocess.PIPE)
if __name__=='__main__':
    m,d=sys.argv[1:3]
    if m=='still':
        os.makedirs(sys.argv[3],exist_ok=True)
        for f in sys.argv[4].split(','): f=int(f); Image.fromarray(render(load(d,f),f/30)).save(f'{sys.argv[3]}/f{f:04d}.png')
    else:
        a,b=(int(sys.argv[3]),int(sys.argv[4])); p=enc(sys.argv[5],int(os.environ.get('CRF','15')))
        for f in range(a,b): p.stdin.write(render(load(d,f),f/30).tobytes())
        p.stdin.close(); sys.exit(p.wait())
