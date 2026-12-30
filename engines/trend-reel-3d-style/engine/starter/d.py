"""director: one function per shot. t = seconds since the cut. Nothing is keyframed: every frame sets everything it shows."""
from sets import *
from dirkit import *
import reel
S_=cuts(reel.CUTS+[reel.N])
def setup(): W.update(build())
@S_(0,'now','kid runs in and cheers')
def s0(t):
    cam((0,-13.6+.8*sm(t/1.8),4.2),(0,-3.2,3.05),51,t,1.2*imp(t,.8,7)); L=.8
    if t<L: P('kid',(mix(-2.7,0,t/L),-4.4,.9*math.sin(math.pi*cl((t-.38)/.42))),yaw=62*(1-sm((t-.42)/.38)),face='shockjoy',**runp(t,3.2,1.0,0,True))
    else:
        q=t-L; j=abs(osc(q,1.9))*.28; P('kid',(0,-4.4,j),pel=(0,0,1.8+.2*el(q*1.4)),lean=(-5,3*osc(q,.95),0),neck=(-6,7*osc(q,1.9,.2),0),sq=1+.10*imp(q,0,5)*osc(q,3),A=(2.1,-.7,5.0+.2*osc(q,3.8)),B=(-2.1,-.7,5.0+.2*osc(q,3.8,.4)),pA=(1,0,-.2),pB=(-1,0,-.2),fA=(.75,-.1,0),fB=(-.75,.15,0),face='happy'); burst(W['conf'],[L,L+.12,L+.3],t,(0,-4.6,2.4),1.5,(2.6,1.0,4.2),13,1.3,.06)
def slump(t,**k):   # adult melted into the sofa
    b=.03*osc(t,.45); return dict(pel=(0,0,1.62),lean=(-16+2*b,0,4),neck=(20+40*b,7,0),A=(1.9,-1.1,1.55),B=(-1.95,-1.0,1.55),pA=(1,0,-.3),pB=(-1,0,-.3),fA=(.85,-2.5,.05),fB=(-.8,-2.6,.05),kA=(.15,-.4,1),kB=(-.15,-.4,1),**k)
@S_(1,'late','adult asleep')
def s1(t): cam((.2,-14.0+1.3*sm(t/2),4.5),(0,-2.6,3.25),50,t); P('man',(0,-2.3,0),**slump(t,face='a_sleep'))
@S_(2,'late','kid lands on the sofa')
def s2(t):
    H=.42; q=t-H; hit=imp(t,H,6); cam((.2,-14.2+.6*sm(t/2),4.6),(.2,-2.6,3.35),52,t,2.0*hit); u=cl(t/H); up=1-math.exp(-6*max(q,0))*math.cos(15*max(q,0)) if q>0 else 0
    z=1.25+(abs(osc(q,1.6))*.55 if q>.1 else 0) if u>=1 else mix(4.2,1.25,u*u)
    P('kid',(mix(4.2,1.65,u),-2.35,z),yaw=-10,lean=(4,-4*osc(t,1.6),0),neck=(-2,-6*osc(t,1.6),0),A=(2.0,-.6,4.9),B=(-2.0,-.6,4.9),pA=(1,0,0),pB=(-1,0,0),fA=(.6,-.1,.35*(u<1)),fB=(-.6,.1,.5*(u<1)),sq=1-.10*hit*(q>0),face='shockjoy' if t<H+.1 else 'happy')
    s=slump(t); s.update(lean=(mix(-16,2,up),0,4*(1-up)),neck=mix((20,7,0),(-4,5*osc(t,6)*hit,0),up),pel=(0,0,1.62+.55*math.sin(math.pi*cl(q/.3))),nk=.14*hit*(q>0)); P('man',(-1.25,-2.3,0),face='a_sleep' if q<0 else 'a_horror' if q<.9 else 'a_deadclosed',**s)
