import numpy as np, cv2, math
from PIL import Image, ImageDraw, ImageFont
O='tex/'; R=np.random.default_rng(7); FT='../assets/fonts/'
def mont(s,w=900): f=ImageFont.truetype(FT+'Montserrat.ttf',s); f.set_variation_by_axes([w]); return f
lucky=lambda s: ImageFont.truetype(FT+'LuckiestGuy-Regular.ttf',s); lil=lambda s: ImageFont.truetype(FT+'LilitaOne-Regular.ttf',s)
def noise(h,w,s,seed=0):
    r=np.random.default_rng(seed); f=np.fft.fft2(r.standard_normal((h,w))); y=np.fft.fftfreq(h)[:,None]; x=np.fft.fftfreq(w)[None]; g=np.real(np.fft.ifft2(f*np.exp(-2*np.pi**2*s*s*(y*y+x*x)))); return (g-g.mean())/g.std()
def grain(im,a,s=1,seed=1): z=np.array(im.convert('RGB')).astype(float); return Image.fromarray(np.clip(z+noise(*z.shape[:2],s,seed)[...,None]*a,0,255).astype(np.uint8))
def memphis(n,bg,cols,S=1024,k=46,sc=1.0,line=None,gr=2,seed=1):
    r=np.random.default_rng(seed); im=Image.new('RGB',(S,S),bg); d=ImageDraw.Draw(im); pts=[]
    for _ in range(6000):
        p=r.uniform(0,S,2)
        if all(min(abs(p[0]-q[0]),S-abs(p[0]-q[0]))**2+min(abs(p[1]-q[1]),S-abs(p[1]-q[1]))**2>(S/k**.5*.80)**2 for q in pts): pts.append(p)
        if len(pts)>=k: break
    for i,(x,y) in enumerate(pts):
        c=cols[i%len(cols)]; a=r.uniform(0,2*math.pi); z=S/k**.5*.27*sc; t=i%5
        for ox in(-S,0,S):
            for oy in(-S,0,S):
                X,Y=x+ox,y+oy; ro=lambda u,v:(X+u*math.cos(a)-v*math.sin(a),Y+u*math.sin(a)+v*math.cos(a)); w=int(z*.34)
                if t==0: d.polygon([ro(-z,z*.8),ro(z,z*.8),ro(0,-z)],fill=c)
                elif t==1: P=[ro(-1.5*z+3*z*j/6,(z*.45 if j%2 else -z*.45)) for j in range(7)]; d.line(P,fill=c,width=w,joint='curve')
                elif t==2: d.ellipse([X-z*.75,Y-z*.75,X+z*.75,Y+z*.75],outline=c,width=w)
                elif t==3: P=[ro(-1.4*z+2.8*z*j/40,math.sin(j/40*4*math.pi)*z*.45) for j in range(41)]; d.line(P,fill=c,width=w,joint='curve')
                else: [d.ellipse([q[0]-z*.16,q[1]-z*.16,q[0]+z*.16,q[1]+z*.16],fill=c) for q in(ro(u*z*.6,v*z*.6) for u in(-1,0,1) for v in(-1,0,1))]
    grain(im,gr).save(O+n,quality=95)
memphis('mem.jpg',(246,224,190),[(24,160,160),(236,92,120),(246,178,40),(110,84,190),(24,160,160)],k=40)
memphis('carpet.jpg',(38,42,96),[(255,86,150),(60,214,200),(255,206,60),(150,96,240),(255,120,50)],k=36,sc=1.15,gr=9)
memphis('blan.jpg',(250,206,70),[(230,50,90),(30,110,200),(20,170,140),(250,250,250),(40,40,60)],k=22,sc=1.2,gr=3)
# --- woods
im=np.array(Image.open(O+'dark.jpg').resize((1024,1024))).astype(float); p=im*np.array([1.18,1.0,.8]); 
for i in range(0,1024,128): p[:,i:i+5]*=.35; p[:,i+5:i+9]*=1.2
Image.fromarray(np.clip(p,0,255).astype(np.uint8)).save(O+'panel.jpg',quality=95)
im=np.array(Image.open(O+'floor.jpg').resize((1024,1024))).astype(float); Image.fromarray(np.clip(im*.55+np.array([214,186,150])*.52,0,255).astype(np.uint8)).save(O+'oak.jpg',quality=95)
im=np.array(Image.open(O+'table.jpg').resize((1024,1024))).astype(float); Image.fromarray(np.clip(im*.8+np.array([226,164,92])*.32,0,255).astype(np.uint8)).save(O+'desk.jpg',quality=95)
# --- chalkboard with doodles
W,H=2048,1024; im=Image.new('RGB',(W,H),(34,84,62)); d=ImageDraw.Draw(im); wh=(236,240,232)
f=lil(150); d.text((110,90),'NO PLAYING',font=f,fill=wh); d.text((110,250),'WITH PENCILS!',font=f,fill=(255,214,110)); d.line([(110,425),(1060,412)],fill=(255,150,150),width=12)
f=lil(120); d.text((1370,120),'12 + 8 = ?',font=f,fill=wh); d.text((1370,280),'7 x 6 = 42',font=f,fill=wh)
def sun(x,y,r,c): d.ellipse([x-r,y-r,x+r,y+r],outline=c,width=11); [d.line([(x+math.cos(a)*r*1.25,y+math.sin(a)*r*1.25),(x+math.cos(a)*r*1.65,y+math.sin(a)*r*1.65)],fill=c,width=11) for a in np.linspace(0,2*math.pi,9)[:-1]]
sun(1780,720,90,(255,220,120)); d.rectangle([260,640,470,820],outline=wh,width=11); d.line([(230,650),(365,520),(500,650)],fill=wh,width=11); d.rectangle([330,720,400,820],outline=wh,width=10)
for x in(760,900): d.ellipse([x-46,590,x+46,680],outline=(150,210,255),width=11); d.ellipse([x-20,622,x-8,634],fill=(150,210,255)); d.ellipse([x+8,622,x+20,634],fill=(150,210,255)); d.arc([x-22,630,x+22,662],10,170,fill=(150,210,255),width=7); d.line([(x,680),(x,800)],fill=(150,210,255),width=11); d.line([(x-60,715),(x,735),(x+60,715)],fill=(150,210,255),width=11); d.line([(x-48,880),(x,798),(x+48,880)],fill=(150,210,255),width=11)
z=np.array(im).astype(float); n=noise(H,W,60,3); z+=n[...,None]*5+np.clip(noise(H,W,1,5),0,3)[...,None]*4; z=cv2.GaussianBlur(z,(0,0),1.1); Image.fromarray(np.clip(z,0,255).astype(np.uint8)).save(O+'chalk.jpg',quality=95)
# alphabet strip
im=Image.new('RGB',(2048,150),(250,246,232)); d=ImageDraw.Draw(im); C=[(226,56,60),(30,120,210),(40,160,90),(240,160,30),(140,80,190)]
for i in range(13): d.text((80+i*157,75),'ABCDEFGHIJKLM'[i]+'abcdefghijklm'[i],font=lil(92),fill=C[i%5],anchor='mm'); d.line([(i*157,10),(i*157,140)],fill=(210,200,180),width=3)
im.save(O+'abc.jpg',quality=95)
# posters
def poster(n,bg,fn,S=(512,704)): im=Image.new('RGB',S,bg); fn(ImageDraw.Draw(im),im); im.save(O+n,quality=95)
def rad(d,im):
    for i in range(14): a=i*2*math.pi/14; d.polygon([(256,352),(256+900*math.cos(a),352+900*math.sin(a)),(256+900*math.cos(a+.22),352+900*math.sin(a+.22))],fill=(255,214,60))
    d.text((262,362),'RAD',font=lucky(230),fill=(20,20,40),anchor='mm'); d.text((252,350),'RAD',font=lucky(230),fill=(255,60,130),anchor='mm',stroke_width=8,stroke_fill=(255,255,255))
poster('po1.jpg',(60,200,210),rad)
def skate(d,im):
    d.ellipse([96,90,416,410],fill=(255,206,50),outline=(20,20,30),width=14); d.ellipse([185,190,220,270],fill=(20,20,30)); d.ellipse([292,190,327,270],fill=(20,20,30)); d.arc([165,200,347,350],20,160,fill=(20,20,30),width=14)
    d.text((256,520),'TOTALLY',font=lucky(108),fill=(255,255,255),anchor='mm'); d.text((256,622),'90S',font=lucky(120),fill=(60,230,220),anchor='mm')
poster('po2.jpg',(110,60,180),skate)
poster('po3.jpg',(255,120,50),lambda d,im:([d.arc([-200+i*46,150+i*46,712-i*46,1062-i*46],180,360,fill=c,width=40) for i,c in enumerate([(230,40,70),(250,190,40),(40,180,160),(60,90,200)])],d.text((256,110),'BEST DAY',font=lucky(92),fill=(255,255,255),anchor='mm')))
# CRT screen: bars
im=Image.new('RGB',(512,400)); d=ImageDraw.Draw(im); [d.rectangle([i*74,0,i*74+74,290],fill=c) for i,c in enumerate([(230,230,230),(230,220,40),(40,220,220),(40,210,60),(220,50,210),(220,40,50),(50,60,220)])]; [d.rectangle([i*74,290,i*74+74,400],fill=c) for i,c in enumerate([(50,60,220),(20,20,20),(220,50,210),(20,20,20),(40,220,220),(20,20,20),(230,230,230)])]
z=np.array(im).astype(float); z[::4]*=.7; Image.fromarray(z.astype(np.uint8)).save(O+'crt.jpg',quality=95)
# window day (blue sky, hills) and sunset
def sky(n,a,b,hill):
    p=np.linspace(0,1,768)[:,None,None]; z=np.repeat(np.array(a)*(1-p)+np.array(b)*p,1024,1); c=np.clip(noise(768,1024,60,9)*.5+noise(768,1024,22,10)*.35-.35,0,1)[...,None]; z=z*(1-c*.8)+255*c*.8; im=Image.fromarray(np.clip(z,0,255).astype(np.uint8)); d=ImageDraw.Draw(im); d.ellipse([-300,560,620,1200],fill=hill); d.ellipse([360,600,1400,1300],fill=tuple(int(v*.85) for v in hill)); im.filter if 0 else None; im.save(O+n,quality=95)
sky('dayw.jpg',(96,176,240),(206,232,250),(112,190,90)); sky('sunw.jpg',(255,150,70),(255,222,150),(186,120,60))
# cork, chart, screen
im=grain(Image.new('RGB',(512,512),(196,146,92)),22,1.4,4); im.save(O+'cork.jpg',quality=95)
def game(d,im): 
    d.rectangle([0,0,1024,576],fill=(94,180,250)); d.rectangle([0,430,1024,576],fill=(90,190,80)); [d.rectangle([x,y,x+110,y+36],fill=c) for x,y,c in((120,330,(255,90,90)),(300,260,(255,190,40)),(480,190,(90,220,120)),(660,260,(190,110,250)),(840,330,(255,120,200)))]; [d.ellipse([x,y,x+34,y+34],fill=(255,214,40)) for x,y in((340,200),(520,130),(700,200))]; d.rectangle([505,118+40,535,186],fill=(30,96,200))
im=Image.new('RGB',(1024,576)); game(ImageDraw.Draw(im),im); im.save(O+'tv.jpg',quality=95)
# --- shirt decals (RGBA)
def dec(n,fn,S=512): im=Image.new('RGBA',(S*2,S*2),(0,0,0,0)); fn(ImageDraw.Draw(im),im); im.resize((S,S),Image.LANCZOS).save(O+n)
def jersey(d,im):
    d.text((512,235),'HOOPS',font=lucky(230),fill=(255,255,255,255),anchor='mm'); d.text((512,640),'90',font=lucky(560),fill=(255,255,255,255),anchor='mm')
dec('d_hoops.png',jersey)
def radt(d,im): d.text((512,420),'RAD',font=lucky(430),fill=(236,30,44,255),anchor='mm'); d.text((512,720),'SINCE 1990',font=lil(130),fill=(255,255,255,255),anchor='mm')
dec('d_rad.png',radt)
def geo(d,im):
    d.rectangle([130,130,894,894],fill=(40,190,190,255)); d.polygon([(130,894),(512,200),(894,894)],fill=(250,200,50,255)); d.ellipse([560,180,840,460],fill=(236,60,90,255)); d.line([(180,300),(260,220),(340,300),(420,220),(500,300)],fill=(30,30,50,255),width=34,joint='curve'); [d.ellipse([x-26,y-26,x+26,y+26],fill=(255,255,255,255)) for x in(380,512,644) for y in(620,752)]; d.rectangle([130,130,894,894],outline=(30,30,50,255),width=20)
dec('d_geo.png',geo)
dec('d_bolt.png',lambda d,im:d.polygon([(600,110),(270,560),(480,560),(390,920),(760,430),(540,430)],fill=(255,220,40,255)))
# label for the squishy stick
im=Image.new('RGB',(1024,256),(255,224,110)); d=ImageDraw.Draw(im); d.rectangle([0,40,1024,216],fill=(255,240,180)); d.text((512,146),'SQUISHY',font=lucky(170),fill=(30,90,210),anchor='mm'); d.rectangle([0,40,1024,52],fill=(30,90,210)); d.rectangle([0,204,1024,216],fill=(30,90,210)); im.save(O+'stick.jpg',quality=95)
print('tex ok')
