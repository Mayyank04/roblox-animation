"""postkit.py: titles, glow, grades, screen effects and encoding (import * from post.py)"""
import sys,os,math,numpy as np,cv2,subprocess
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920; FPS=30; sm=lambda u:(lambda v:v*v*(3-2*v))(min(1,max(0,u)))
def font(s,w=900): f=ImageFont.truetype('../assets/fonts/Montserrat.ttf',s); f.set_variation_by_axes([w]); return f
def text(L,sw=11):   # L = [(line,size,fill)]
    hs=[int(s*1.10) for _,s,_ in L]; im=Image.new('RGBA',(W,sum(hs)+sw*4+20),(0,0,0,0)); sh=im.copy(); d=ImageDraw.Draw(im); e=ImageDraw.Draw(sh); y=sw*2
    for (l,s,c),h in zip(L,hs):
        f=font(s); w=d.textlength(l,font=f); assert w+2*sw<W-60,(l,w); x=(W-w)/2; k=max(7,int(sw*s/104)); e.text((x,y+6),l,font=f,fill=(0,0,0,120),stroke_width=k,stroke_fill=(0,0,0,120)); d.text((x,y),l,font=f,fill=c,stroke_width=k,stroke_fill=(8,8,8,255)); y+=h
    sh=cv2.GaussianBlur(np.array(sh),(0,0),6); a=np.array(im).astype(np.float32); b=sh.astype(np.float32); al=a[...,3:]/255; bl=b[...,3:]/255; return np.dstack([a[...,:3]*al,al+bl*(1-al)])
WHITE,YELLOW,RED=(255,255,255,255),(255,214,40,255),(255,34,34,255)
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
def lines(x,cx,cy,al,seed):   # radial speed lines from the edges
    m=np.zeros((H,W),np.uint8)
    for a,w,r in LN:
        a+=seed*.7; r*=1.15; p=[(cx+r*math.cos(a),cy+r*math.sin(a)*1.25),(cx+2300*math.cos(a-w),cy+2300*math.sin(a-w)),(cx+2300*math.cos(a+w),cy+2300*math.sin(a+w))]; cv2.fillConvexPoly(m,(np.array(p)*8).astype(np.int32),255,cv2.LINE_AA,3)
    k=(m.astype(np.float32)/255*al)[...,None]; return x*(1-k)+255*k
def fit(im):
    x=im.astype(np.float32); return x if x.shape[0]==H else cv2.resize(x,(W,H),interpolation=cv2.INTER_CUBIC)
def glow(x,k=.24):   # bloom from the near-white parts only
    b=cv2.resize(x,(W//4,H//4),interpolation=cv2.INTER_AREA); l=b@np.array([.3,.55,.15],np.float32); g=b*np.clip((l[...,None]-236)/16,0,1); g=cv2.GaussianBlur(g,(0,0),5)*.55+cv2.GaussianBlur(g,(0,0),18)*.5; return x+cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR)*k
def memory(x,k=.38):   # soft warm diffusion for "back then" scenes
    b=cv2.resize(x,(W//4,H//4),interpolation=cv2.INTER_AREA); s=cv2.resize(cv2.GaussianBlur(b,(0,0),9),(W,H),interpolation=cv2.INTER_LINEAR); sc=255-(255-np.clip(x,0,255))*(255-s*.30)/255; return x*(1-k)+sc*k
def grade(x,sat=1.08,gain=1.0,cool=0):   # sat .10 gain .84 cool .05 = the sad grey "now"
    l=(x@np.array([.299,.587,.114],np.float32))[...,None]; y=(l+(x-l)*sat)*gain
    return y*np.array([1-cool,1,1+cool*1.6],np.float32) if cool else y
def flash(x,t,F):   # F=[(time,strength,length)] white hits
    for a,k,d in F:
        if a<=t<a+d: x=x+(255-x)*k*(1-(t-a)/d)
    return x
def dissolve(x,t,a,b,c):   # white memory dissolve: fades up a->b, away b->c (put the cut on b)
    if a<=t<c: k=sm((t-a)/(b-a)) if t<b-1e-6 else 1-sm((t-b)/(c-b)); x=x+(255-x)*k
    return x
def sweep(x,t,a,g0,g1,cx=W/2,cy=1050,d=.6):   # colour floods in: grade g0 -> g1 behind a growing bright ring
    u=sm((t-a)/d); r=np.hypot(xx-cx,(yy-cy)*.8); m=np.clip((u*1500-r)/160+1,0,1)[...,None]; ring=np.exp(-((r-u*1500)/70)**2)[...,None]*(1-u)*90; return grade(x,*g0)*(1-m)+grade(x,*g1)*m+ring
def hypno(x,t,a,cx=560,cy=1010):   # rings for a dizzy / trick shot
    r=np.hypot(xx-cx,yy-cy); th=np.arctan2(yy-cy,xx-cx); k=(np.sin(r/34-(t-a)*9+th*2)>0).astype(np.float32); k=cv2.GaussianBlur(k,(0,0),2)*np.clip((r-430)/330,0,1)*.17*sm((t-a)/.5); return x*(1-k[...,None])+255*k[...,None]
def rays(x,t,a,cx=W/2,cy=-260):   # golden holy light from above
    u=sm((t-a)/.35); th=np.arctan2(xx-cx,yy-cy); r=np.hypot(xx-cx,yy-cy); q=(.5+.5*np.sin(th*22+t*.8))*(.6+.4*np.sin(th*9-t*.6)); return x+(q*np.clip(1.15-r/1900,0,1)*np.clip(r/500,0,1)*95*u)[...,None]*np.array([1,.86,.48],np.float32)
def sparkles(x,t,a,b,P):   # P=[(x,y,phase,size)] twinkles between a and b
    for X,Y,p,s in P:
        q=(t-a-p*.8)%1.05
        if a<=t<b and t-a>=p*.8 and q<.6: u=math.sin(math.pi*q/.6); comp(x,SP,Y,s*(.25+.95*u),X,u**.5)
    return x
def glyph(c,size,fill,k=9):
    f=font(size); im=Image.new('RGBA',(size*2,size*2),(0,0,0,0)); ImageDraw.Draw(im).text((size,size),c,font=f,fill=fill,stroke_width=k,stroke_fill=(8,8,8,255),anchor='mm'); a=np.array(im).astype(np.float32); al=a[...,3:]/255; return np.dstack([a[...,:3]*al,al])
ZG=glyph('Z',110,WHITE)
def zzz(x,t,a,b,P):   # P=[(x,y)] sleeping Zs drifting up
    if a<=t<b:
        for j,(X,Y) in enumerate(P):
            for k in range(3):
                r=(t-a)*.6+k/3+j*.21; q=r%1
                if r>=.15: comp(x,ZG,Y-q*330,.35+.65*q,X+q*170+18*math.sin(q*9),math.sin(math.pi*min(1,q*1.05))**.6)
    return x
def titles(x,t,T,cy=286):   # T=[(t0,t1,text([...]))]; every title after the first pops in
    for a,b,o in T:
        if a-1e-6<=t<b-1e-6: q=t-a; comp(x,o,cy,1 if a==0 else 1+.16*math.exp(-9*q)*math.cos(22*q))
    return x
def vig(x): return x*VG
def load(d,f):
    for p in(f'{d}/f{f:04d}.png',f'{d}/m{f:04d}.jpg'):
        if os.path.exists(p): return cv2.imread(p)[:,:,::-1]
    raise SystemExit(f'missing frame {f}')
def enc(out,crf=15): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf',str(crf),'-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','2',out],stdin=subprocess.PIPE)
def main(render):   # post.py still <frames> <out> f1,f2 | seg <frames> f0 f1 out.mp4
    m,d=sys.argv[1:3]
    if m=='still':
        os.makedirs(sys.argv[3],exist_ok=True)
        for f in sys.argv[4].split(','): f=int(f); Image.fromarray(render(load(d,f),f/FPS)).save(f'{sys.argv[3]}/f{f:04d}.png')
    else:
        a,b=int(sys.argv[3]),int(sys.argv[4]); p=enc(sys.argv[5],int(os.environ.get('CRF','15')))
        for f in range(a,b): p.stdin.write(render(load(d,f),f/FPS).tobytes())
        p.stdin.close(); sys.exit(p.wait())
