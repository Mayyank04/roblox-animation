"""meme-style line-art faces. coords: x -1..1 (viewer left->right), y -1..1 (up)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
N=1024; SS=2; S=N*SS; SK=(250,206,18); K=(16,13,10)
class F:
    def __init__(s): s.im=Image.new('RGB',(S,S),SK); s.d=ImageDraw.Draw(s.im)
    def p(s,x,y): return ((x+1)/2*S,(1-y)/2*S)
    def curve(s,P,n=90):
        P=np.array(P,float)
        if len(P)==2: P=np.array([P[0],(P[0]+P[1])/2,P[1]])
        Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
        for i in range(1,len(Q)-2):
            for t in np.linspace(0,1,n//(len(P)-1)+2):
                a,b,c,d=Q[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
        return np.array(o)
    def st(s,P,w=.035,taper=.35,c=K,both=True):   # ink stroke, thick in the middle
        C=s.curve(P); n=len(C)
        for i,(x,y) in enumerate(C):
            u=i/(n-1); k=taper+(1-taper)*(np.sin(np.pi*u)**.6 if both else (1-u)**.6); r=w*k/2*S/2; a,b=s.p(x,y); s.d.ellipse([a-r,b-r,a+r,b+r],fill=c)
    def el(s,x,y,rx,ry,c,o=None,w=.025,rot=0):
        t=np.linspace(0,2*np.pi,90); R=np.radians(rot); X=x+rx*np.cos(t)*np.cos(R)-ry*np.sin(t)*np.sin(R); Y=y+rx*np.cos(t)*np.sin(R)+ry*np.sin(t)*np.cos(R)
        pts=[s.p(a,b) for a,b in zip(X,Y)]; s.d.polygon(pts,fill=c)
        if o: s.d.line(pts+pts[:2],fill=o,width=int(w*S/2),joint='curve')
    def poly(s,P,c,o=K,w=.03,smooth=True):
        C=s.curve(list(P)+[P[0]]) if smooth else np.array(P,float); pts=[s.p(a,b) for a,b in C]; s.d.polygon(pts,fill=c)
        if o: s.d.line(pts+pts[:2],fill=o,width=int(w*S/2),joint='curve')
    def save(s,n): s.im.resize((N,N),Image.LANCZOS).save(f'faces/{n}.png')
def tears(f,L=1,R=1,l=.5):
    for sg,on in((-1,L),(1,R)):
        if on: f.poly([(sg*.30,.0),(sg*.24,-.12),(sg*.25,-.12-l),(sg*.33,-.2-l),(sg*.41,-.12-l),(sg*.38,-.1)],(150,214,250),(70,140,200),.018); f.st([(sg*.29,-.16),(sg*.295,-.1-l)],.02,c=(235,250,255))
W=(252,252,250); RD=(150,24,30); TG=(240,110,120)
def bags(f):
    for sg in(-1,1): f.st([(sg*.17,-.08),(sg*.30,-.14),(sg*.44,-.07)],.02); f.st([(sg*.21,-.15),(sg*.31,-.19),(sg*.41,-.15)],.014)
def stubble(f,seed=1):
    r=np.random.default_rng(seed)
    for _ in range(170):
        x=r.uniform(-.62,.62); y=r.uniform(-.92,-.34)
        if abs(x)<.3 and y>-.62: continue
        a,b=f.p(x,y); f.d.line([a,b,a+r.uniform(-5,5),b+r.uniform(12,20)],fill=(70,52,20),width=5)
def mk(n,fn,adult=False):
    f=F()
    if adult: stubble(f)
    fn(f); f.save(n)
def smile(f):
    for s in(-1,1): f.el(s*.2,.06,.062,.15,K)
    f.st([(-.24,-.28),(0,-.42),(.24,-.28)],.04)
def blink(f):
    for s in(-1,1): f.st([(s*.2-.1,.03),(s*.2,-.01),(s*.2+.1,.03)],.04)
    f.st([(-.24,-.28),(0,-.42),(.24,-.28)],.04)
def mouthbig(f,y=-.38,w=.36,h=.34,tip=0):
    f.poly([(-w,y+.12+tip),(-w*.4,y+.17),(w*.4,y+.17),(w,y+.12+tip),(w*.72,y-h*.55),(0,y-h),(-w*.72,y-h*.55)],RD,K,.034)
    f.poly([(-w*.52,y-h*.52),(0,y-h*.32),(w*.52,y-h*.52),(w*.3,y-h*.82),(0,y-h*.93),(-w*.3,y-h*.82)],TG,None)
    f.poly([(-w*.82,y+.115),(w*.82,y+.115),(w*.7,y+.02),(0,y+.0),(-w*.7,y+.02)],W,None)
def shockjoy(f):  # huge eyes, tiny pupils, screaming with joy
    for s in(-1,1):
        f.el(s*.3,.2,.235,.285,W,K,.034); f.el(s*.27,.17,.062,.07,K); f.el(s*.25,.2,.02,.022,W); f.st([(s*.12,.62),(s*.3,.7),(s*.5,.6)],.035)
    mouthbig(f,-.40,.40,.44,.05)
def happy(f):  # ^ ^ grin
    for s in(-1,1): f.st([(s*.28-.16,.04),(s*.28,.2),(s*.28+.16,.04)],.055,.5); f.st([(s*.16,.42),(s*.3,.48),(s*.44,.4)],.026)
    mouthbig(f,-.32,.38,.32,.06)
def chew(f):  # cheeks full
    for s in(-1,1): f.st([(s*.28-.13,-.02),(s*.28,.16),(s*.28+.13,-.02)],.05,.5); f.st([(s*.36,-.2),(s*.56,-.3),(s*.5,-.5),(s*.34,-.5)],.032); f.el(s*.52,-.22,.09,.05,(244,150,60))
    f.st([(-.2,-.33),(-.1,-.42),(0,-.33),(.1,-.42),(.2,-.33)],.04)
    for x,y in((-.3,-.6),(.24,-.64),(.05,-.7)): f.el(x,y,.03,.025,(150,90,40))
def drool(f):
    for s in(-1,1): f.el(s*.27,.12,.2,.24,W,K,.032); f.el(s*.25,.02,.11,.13,K); f.el(s*.22,.07,.04,.045,W); f.el(s*.29,-.02,.02,.02,W); f.st([(s*.12,.5),(s*.28,.56),(s*.44,.48)],.03)
    mouthbig(f,-.40,.26,.24,.02); f.poly([(.18,-.42),(.14,-.62),(.17,-.8),(.23,-.85),(.28,-.78),(.26,-.6)],(170,222,250),(80,150,210),.016)
def disgust(f):  # one brow up, half lids, wobbly mouth
    f.el(-.3,.08,.19,.17,W,K,.03); f.el(.3,.08,.19,.14,W,K,.03); f.el(-.26,.02,.05,.06,K); f.el(.33,.03,.05,.055,K)
    f.poly([(-.5,.1),(-.5,.3),(-.1,.3),(-.1,.13),(-.3,.12)],SK,None); f.st([(-.5,.1),(-.3,.13),(-.1,.13)],.034,.7); f.poly([(.1,.08),(.1,.3),(.5,.3),(.5,.1),(.3,.09)],SK,None); f.st([(.1,.08),(.3,.095),(.5,.1)],.034,.7)
    f.st([(-.5,.34),(-.32,.36),(-.1,.24)],.06,.3); f.st([(.1,.42),(.3,.6),(.5,.5)],.05,.3); f.st([(-.05,.33),(-.02,.24)],.022)
    f.st([(-.3,-.44),(-.18,-.34),(-.06,-.42),(.08,-.34),(.22,-.45),(.34,-.4)],.045,.5); f.st([(-.12,-.56),(.02,-.6),(.14,-.56)],.022); bags(f)
def smug(f):  # half-lidded, squiggle brows, long side smirk
    for s,dy in((-1,0),(1,.03)):
        x=s*.31; f.poly([(x-.2,.03+dy),(x,.13+dy),(x+.2,.04+dy),(x+.05,-.07+dy),(x-.08,-.06+dy)],W,None); f.el(x+.03,.04+dy,.075,.075,K); f.st([(x-.22,.03+dy),(x-.02,.13+dy),(x+.21,.05+dy)],.05,.5); f.st([(x-.14,-.06+dy),(x,-.09+dy),(x+.15,-.04+dy)],.016)
    f.st([(-.56,.3),(-.42,.42),(-.26,.3),(-.12,.27)],.05,.3); f.st([(.12,.24),(.22,.36),(.34,.3),(.44,.46),(.6,.5)],.055,.3); f.st([(-.03,.3),(.0,.2),(.05,.26)],.02)
    f.st([(-.3,-.46),(-.05,-.52),(.22,-.42),(.44,-.2)],.055,.45); f.st([(.36,-.16),(.46,-.18),(.52,-.27)],.035); f.st([(-.08,-.66),(.06,-.68),(.2,-.62)],.022)
def jaw(f):  # jealous shock
    for s in(-1,1): f.el(s*.29,.2,.22,.26,W,K,.03); f.el(s*.29,.2,.03,.034,K); f.st([(s*.12,.56),(s*.28,.66),(s*.46,.6)],.028)
    f.poly([(-.2,-.24),(0,-.18),(.2,-.24),(.24,-.6),(.0,-.86),(-.24,-.6)],(70,10,14),K,.034); f.poly([(-.13,-.66),(0,-.58),(.13,-.66),(0,-.8)],TG,None)
def sleep(f):
    for s in(-1,1): f.st([(s*.28-.17,.04),(s*.28,-.05),(s*.28+.17,.04)],.048,.5); [f.st([(s*.28+k*.1,-.03+abs(k)*.02),(s*.28+k*.13,-.1+abs(k)*.02)],.02) for k in(-1,0,1)]
    f.poly([(-.11,-.42),(0,-.36),(.11,-.42),(.09,-.56),(0,-.6),(-.09,-.56)],(70,10,14),K,.03)
def dead(f):  # tired adult
    for s in(-1,1):
        x=s*.3; f.el(x,.06,.17,.13,W,K,.026); f.poly([(x-.19,.04),(x-.19,.22),(x+.19,.22),(x+.19,.04),(x,.055)],SK,None); f.st([(x-.18,.05),(x,.065),(x+.18,.045)],.045,.7); f.el(x,-.0,.045,.05,K); f.st([(x-.17,.3),(x,.33),(x+.17,.29)],.04,.5)
    bags(f); f.st([(-.2,-.45),(0,-.44),(.2,-.46)],.04,.6)
def deadclosed(f):
    for s in(-1,1): f.st([(s*.3-.17,.0),(s*.3,-.03),(s*.3+.17,.0)],.045,.6); f.st([(s*.3-.17,.3),(s*.3,.33),(s*.3+.17,.29)],.04,.5)
    bags(f); f.st([(-.2,-.45),(0,-.44),(.2,-.46)],.04,.6)
def horror(f):  # blank stare, thousand yards
    for s in(-1,1): f.el(s*.3,.12,.23,.26,W,K,.03); f.el(s*.3,.12,.022,.024,K); f.st([(s*.1,.54),(s*.26,.52),(s*.46,.38)],.036); [f.st([(s*(.2+k*.08),-.2),(s*(.2+k*.08),-.3-.03*(k%2))],.014) for k in range(4)]
    f.st([(-.26,-.5),(-.17,-.42),(-.08,-.52),(.02,-.42),(.12,-.52),(.21,-.42),(.29,-.5)],.042,.6)
    for k in range(5): f.st([(-.5+k*.05,.86),(-.5+k*.05,.7-.03*(k%2))],.012)
def sparkle(f):  # pure bliss
    for s in(-1,1):
        x=s*.31; f.el(x,.1,.24,.28,(40,20,70),K,.034); f.el(x,-.03,.17,.13,(120,60,170)); f.el(x-.07,.2,.085,.095,W); f.el(x+.09,.02,.045,.05,W); f.el(x-.05,-.08,.025,.028,W); f.st([(x-.2,.5),(x,.58),(x+.2,.5)],.03); f.el(s*.54,-.24,.11,.055,(246,140,90))
        q=.05; f.poly([(x+.1,.24+q*1.5),(x+.1+q*.3,.24+q*.3),(x+.1+q*1.5,.24),(x+.1+q*.3,.24-q*.3),(x+.1,.24-q*1.5),(x+.1-q*.3,.24-q*.3),(x+.1-q*1.5,.24),(x+.1-q*.3,.24+q*.3)],(255,240,150),None,smooth=False)
    mouthbig(f,-.36,.24,.26,.04); tears(f,1,1,.28)
def cryhappy(f):
    for s in(-1,1): f.st([(s*.3-.18,.06),(s*.3,.2),(s*.3+.18,.06)],.055,.5); f.st([(s*.1,.52),(s*.28,.5),(s*.46,.36)],.036)
    tears(f,1,1,.62); mouthbig(f,-.38,.33,.32,.05)
def warm(f):  # dad: soft smile, closed-ish eyes
    for s in(-1,1): f.st([(s*.28-.15,.04),(s*.28,.15),(s*.28+.15,.04)],.048,.5); f.st([(s*.28-.16,.34),(s*.28,.41),(s*.28+.16,.35)],.05,.4)
    f.st([(-.26,-.42),(0,-.56),(.26,-.42)],.04)
def dadlaugh(f):
    for s in(-1,1): f.st([(s*.28-.15,.06),(s*.28,.2),(s*.28+.15,.06)],.05,.5); f.st([(s*.28-.16,.4),(s*.28,.48),(s*.28+.16,.4)],.05,.4)
    mouthbig(f,-.48,.30,.26,.04)
def sad(f):
    for s in(-1,1): f.el(s*.27,.06,.15,.17,W,K,.028); f.el(s*.25,-.01,.085,.1,K); f.el(s*.22,.04,.03,.034,W); f.el(s*.28,-.05,.018,.018,W); f.st([(s*.08,.42),(s*.24,.38),(s*.44,.24)],.045,.4)
    f.st([(-.2,-.56),(0,-.47),(.2,-.56)],.04); f.poly([(.36,-.12),(.31,-.26),(.36,-.34),(.42,-.26)],(150,214,250),(70,140,200),.016)
def sadsmile(f):
    for s in(-1,1): f.el(s*.27,.06,.15,.17,W,K,.028); f.el(s*.26,.02,.085,.1,K); f.el(s*.23,.07,.03,.034,W); f.st([(s*.08,.42),(s*.24,.38),(s*.44,.24)],.045,.4)
    f.st([(-.24,-.46),(0,-.56),(.24,-.46)],.04)
def squish(f):  # being hugged too hard
    for s in(-1,1): f.st([(s*.42,.18),(s*.2,.07),(s*.42,-.04)],.055,.5); f.st([(s*.12,.36),(s*.3,.44),(s*.46,.38)],.03)
    f.st([(-.2,-.3),(-.1,-.4),(0,-.3),(.1,-.4),(.2,-.3)],.045,.5); tears(f,1,1,.3)
for n,fn in dict(smile=smile,blink=blink,shockjoy=shockjoy,happy=happy,chew=chew,drool=drool,disgust=disgust,smug=smug,jaw=jaw,sleep=sleep,dead=dead,sparkle=sparkle,cryhappy=cryhappy,warm=warm,dadlaugh=dadlaugh,sad=sad,sadsmile=sadsmile,squish=squish).items(): mk(n,fn)
for n,fn in dict(shockjoy=shockjoy,happy=happy,dead=dead,deadclosed=deadclosed,horror=horror,sparkle=sparkle,cryhappy=cryhappy,sleep=sleep,squish=squish,smile=smile,chew=chew,smug=smug,jaw=jaw).items(): mk('a_'+n,fn,True)
import glob; L=sorted(glob.glob('faces/*.png')); q=225; Sh=Image.new('RGB',(8*q,-(-len(L)//8)*q))
for i,p in enumerate(L): m=Image.open(p).resize((q-4,q-4)); ImageDraw.Draw(m).text((4,4),p[6:-4],fill='red'); Sh.paste(m,(i%8*q,i//8*q))
Sh.save('work/faces.jpg',quality=90)
