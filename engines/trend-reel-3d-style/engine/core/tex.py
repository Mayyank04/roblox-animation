"""procedural photo-like textures"""
import numpy as np, cv2
from PIL import Image, ImageDraw
O='tex/'; R=np.random.default_rng(3)
def noise(h,w,sy,sx,seed=0):   # tileable smooth noise
    r=np.random.default_rng(seed); n=r.standard_normal((h,w)); f=np.fft.fft2(n); y=np.fft.fftfreq(h)[:,None]; x=np.fft.fftfreq(w)[None]
    g=np.real(np.fft.ifft2(f*np.exp(-2*np.pi**2*((y*sy)**2+(x*sx)**2)))); g-=g.mean(); return g/g.std()
def fbm(h,w,s,seed=0,o=5): return sum(noise(h,w,s/2**i,s/2**i,seed+i)*.55**i for i in range(o))
def sv(n,a): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(O+n,quality=95)
def wood(n,base,dark,planks,seed,S=2048,gap=3):
    out=np.zeros((S,S,3)); ph=S//planks
    for p in range(planks):
        off=np.random.default_rng(seed+p); v=noise(ph,S,5,300,seed*7+p*3)*.5+noise(ph,S,1.6,120,seed*7+p*3+1)*.55
        yy=np.linspace(0,1,ph)[:,None]; ring=np.sin((yy*off.uniform(4,9)+noise(ph,S,30,420,seed+p*5)*.9)*2*np.pi)*.35
        pore=np.clip(noise(ph,S,.7,16,seed+p*11)-1.2,0,2)*.9; m=np.clip(.42+.22*v+.18*ring+pore*.4,0,1)[...,None]
        c=np.array(base)*(1-m)+np.array(dark)*m; c=c*off.uniform(.86,1.1)
        if gap: c[:gap]*=.35; c[-1:]*=.6
        if planks>3: j=off.integers(0,S); c[:,j:j+gap]*=.35
        out[p*ph:(p+1)*ph]=c
    out[planks*ph:]=out[:S-planks*ph] if planks*ph<S else out[planks*ph:]; sv(n,out)
wood('floor.jpg',(176,122,74),(96,58,30),8,1); wood('table.jpg',(190,116,58),(92,46,18),2,5,gap=0); wood('dark.jpg',(120,78,50),(58,34,20),1,9,gap=0)
def plaster(n,c,amp,seed): a=fbm(1024,1024,140,seed)*amp+noise(1024,1024,1.2,1.2,seed+9)*amp*.22; sv(n,np.array(c)[None,None]+a[...,None]*np.array([1,1,1.05]))
plaster('wall.jpg',(178,174,172),7,1); plaster('wallw.jpg',(206,192,172),5,4)
# marble
f=fbm(1024,1024,160,20); v=np.exp(-np.abs(np.sin(f*2.2+noise(1024,1024,60,60,31)*.8))*16); sv('marble.jpg',np.array([236,234,232])[None,None]-(v*75+noise(1024,1024,30,30,8)*3)[...,None]*np.array([1,.97,.92]))
# rug: woven cream with diamond pattern
y,x=np.mgrid[0:1024,0:1024]; d=(np.abs((x%256)-128)+np.abs((y%256)-128)); m=((d//22)%2==0)&(d<150); w=.5+.5*np.sin(x*np.pi/4)*np.sin(y*np.pi/4); a=np.where(m[...,None],np.array([172,52,44]),np.array([226,210,184]))*(.78+.25*w[...,None])+noise(1024,1024,1,1,3)[...,None]*7; sv('rug.jpg',a)
# fabric
def fab(n,c,seed): w=.5+.25*np.sin(x*np.pi/3)+.25*np.sin(y*np.pi/3); sv(n,np.array(c)*(.72+.35*w[...,None])+(noise(1024,1024,1,1,seed)*6+fbm(1024,1024,90,seed)*4)[...,None])
fab('sofa.jpg',(122,112,106),2); fab('chair.jpg',(134,88,56),6); fab('blanket.jpg',(70,98,122),7); fab('curtain.jpg',(214,206,196),8)
def plaid(n,a,b,line,s=128):
    im=np.zeros((512,512,3)); X=(x[:512,:512]%s)<s//2; Y=(y[:512,:512]%s)<s//2; a,b=np.array(a),np.array(b); im[:]=a; im[X^Y]=(a+b)/2; im[X&Y]=b
    L=((x[:512,:512]%s)//3==s//12)|((y[:512,:512]%s)//3==s//12); im[L]=im[L]*.4+np.array(line)*.6; sv(n,im*(.9+.1*np.sin((x+y)[:512,:512,None]*np.pi/2)))
plaid('plaid.jpg',(196,28,30),(34,12,14),(240,220,190)); plaid('plaidg.jpg',(24,96,52),(10,36,24),(220,60,50)); plaid('plaidb.jpg',(38,108,190),(14,30,66),(230,230,240))
# gift wraps
def wrap(n,bg,fn,s=2):
    S=512; im=Image.new('RGB',(S*s,S*s),bg); d=ImageDraw.Draw(im); fn(d,S*s); im.resize((S,S),Image.LANCZOS).save(O+n,quality=95)
def star(d,cx,cy,r,c,k=6,w=6):
    for i in range(k):
        a=i*2*np.pi/k; ex,ey=cx+r*np.cos(a),cy+r*np.sin(a); d.line([cx,cy,ex,ey],fill=c,width=w)
        for q in(.55,.8):
            for sg in(-.6,.6): d.line([cx+r*q*np.cos(a),cy+r*q*np.sin(a),cx+r*q*np.cos(a)+r*.25*np.cos(a+sg),cy+r*q*np.sin(a)+r*.25*np.sin(a+sg)],fill=c,width=w)
def grid(d,S,n,f):
    q=S/n
    for i in range(-1,n+1):
        for j in range(-1,n+1): f(i*q+(j%2)*q/2+q/2,j*q+q/2,q)
wrap('w1.jpg',(196,22,34),lambda d,S:grid(d,S,4,lambda a,b,q:star(d,a,b,q*.33,(255,240,236))))
def tree(d,a,b,q):
    for k in range(3): d.polygon([(a,b-q*.36+k*q*.15),(a-q*(.13+k*.05),b-q*.1+k*q*.17),(a+q*(.13+k*.05),b-q*.1+k*q*.17)],fill=(244,240,226))
wrap('w2.jpg',(16,98,58),lambda d,S:grid(d,S,4,lambda a,b,q:tree(d,a,b,q)))
wrap('w3.jpg',(28,88,176),lambda d,S:grid(d,S,6,lambda a,b,q:d.ellipse([a-q*.18,b-q*.18,a+q*.18,b+q*.18],fill=(250,250,250))))
wrap('w4.jpg',(248,244,236),lambda d,S:[d.polygon([(i*S/8,0),(i*S/8+S/16,0),(i*S/8+S/16+S,S),(i*S/8+S,S)],fill=(206,26,38)) for i in range(-9,9)])
wrap('w5.jpg',(224,170,48),lambda d,S:grid(d,S,5,lambda a,b,q:star(d,a,b,q*.3,(255,246,210),4,10)))
# socks (ugly christmas knit)
im=Image.new('RGB',(256,256),(200,30,38)); d=ImageDraw.Draw(im)
for i in range(4): d.rectangle([0,i*64+6,256,i*64+20],fill=(250,248,240)); [d.polygon([(j*32,i*64+28),(j*32+16,i*64+58),(j*32+32,i*64+28)],fill=(24,120,64)) for j in range(8)]
im.save(O+'sock.png')
# window night / day, cookie
im=Image.new('RGB',(512,768)); p=np.linspace(0,1,768)[:,None,None]; a=np.array([26,44,92])*(1-p)+np.array([98,120,168])*p; a=np.repeat(a,512,1); 
for _ in range(260): cx,cy,r=R.integers(0,512),R.integers(0,768),R.integers(1,5); cv2.circle(a,(int(cx),int(cy)),int(r),(235,240,250),-1,cv2.LINE_AA)
a[640:]=a[640:]*.2+np.array([200,212,236])*.8; sv('night.jpg',cv2.GaussianBlur(a,(0,0),1.6))
p=np.linspace(0,1,768)[:,None,None]; a=np.repeat(np.array([186,208,236])*(1-p)+np.array([240,240,244])*p,512,1); sv('day.jpg',a)
c=np.array([196,132,66])*(1+.10*fbm(256,256,30,3)[...,None]*.6); sv('cookie.jpg',c); c=np.array([22,18,17])*(1+.5*fbm(256,256,12,8)[...,None]*.6); sv('burnt.jpg',c)
for n in('night','day'): a=np.array(Image.open(O+n+'.jpg')); Image.fromarray(np.roll(a,-a.shape[0]//2,0)).save(O+n+'.jpg',quality=95)   # box uv starts mid-picture
print('ok')
