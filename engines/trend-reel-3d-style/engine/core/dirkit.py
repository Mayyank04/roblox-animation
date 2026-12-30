"""dirkit.py: shot table, easing, camera, posing and prop helpers (import * from d.py)"""
from kit import *
FPS=30; SH=[]; W={}
def shot(a,b,s,name):   # @shot(t0,t1,set,'label') on a function of local time t (seconds from the cut)
    def d(f): SH.append((a,b,s,name,f)); return f
    return d
def cl(x): return max(0.,min(1.,x))
def sm(u): u=cl(u); return u*u*(3-2*u)
def out(u): return 1-(1-cl(u))**3
def bk(u,s=1.9): u=cl(u)-1; return u*u*((s+1)*u+s)+1
def el(u): u=cl(u); return 1-math.cos(u*10)*math.exp(-5.2*u) if u<1 else 1
def mix(a,b,u): return tuple(x+(y-x)*u for x,y in zip(a,b)) if isinstance(a,(tuple,list,V)) else a+(b-a)*u
def K(t,*k,e=sm):
    if t<=k[0][0]: return k[0][1]
    for (a,x,*_),(b,y,*f) in zip(k,k[1:]):
        if t<=b: return mix(x,y,(f[0] if f else e)((t-a)/(b-a)))
    return k[-1][1]
def osc(t,f,ph=0): return math.sin(2*math.pi*(f*t+ph))
def imp(t,a,d=6): return 0 if t<a else math.exp(-d*(t-a))          # impulse decaying from time a
def cam(loc,tgt,fov,t=0,shake=0,roll=0):
    o=W['camo']; ox=W['ox']; dr=.022; l=V((ox+loc[0]+dr*osc(t,.31),loc[1],loc[2]+dr*osc(t,.23,.3)))
    if shake: l+=V((shake*.13*osc(t,9.7),0,shake*.16*osc(t,11.3,.2)))
    g=V((ox+tgt[0],tgt[1],tgt[2])); q=(g-l).to_track_quat('-Z','Y'); o.matrix_world=M.Translation(l)@q.to_matrix().to_4x4()@M.Rotation(rad(roll+.12*osc(t,.27)),4,'Z'); W['camd'].angle=rad(fov); W['camd'].dof.use_dof=False
def dof(d,f=2.0): c=W['camd'].dof; c.use_dof=True; c.focus_distance=d; c.aperture_fstop=f*.12
def at(o,loc,rot=(0,0,0),s=1): 
    o.hide_render=False; o.matrix_world=M.Translation((W['ox']+loc[0],loc[1],loc[2]))@Euler([rad(a) for a in rot]).to_matrix().to_4x4()@(M.Scale(s,4) if not isinstance(s,tuple) else M.Diagonal((*s,1)))
def on(o,mx,loc=(0,0,0),rot=(0,0,0),s=1): o.hide_render=False; o.matrix_world=mx@M.Translation(loc)@Euler([rad(a) for a in rot]).to_matrix().to_4x4()@(M.Diagonal((*s,1)) if isinstance(s,tuple) else M.Scale(s,4))
def P(n,loc,**k): c=W['c'][n]; c.set(loc=(W['ox']+loc[0],loc[1],loc[2]),**k); return c
def loc_of(n,p,ch):   # world point (set coords) -> char local
    return tuple(ch.root.matrix_basis.inverted()@V((W['ox']+p[0],p[1],p[2])))
def runp(t,f=2.6,st=.95,ph=0,armup=False):
    a=2*math.pi*(f*t+ph); s,c=math.sin(a),math.cos(a); d=dict(pel=(0,0,1.86+.14*abs(c)),lean=(14,0,5*s),fA=(.52,-st*s,.75*max(0,c)),fB=(-.52,st*s,.75*max(0,-c)),kA=(0,-1,0),kB=(0,-1,0))
    if armup: d.update(A=(1.9+.12*c,-.5,5.1+.18*s),B=(-1.9+.12*c,-.5,5.1-.18*s),pA=(1,0,0),pB=(-1,0,0))
    else: d.update(A=(1.65,-1.0*-s-.35,2.55+.3*abs(s)),B=(-1.65,-1.0*s-.35,2.55+.3*abs(s)))
    return d

def rod(r,tip,dr,L,rs=1.0):   # straight Rod/pencil from its tip (set coords)
    t=V((W['ox']+tip[0],tip[1],tip[2])); d=V(dr).normalized(); r.set([tuple(t+d*L*u) for u in(0,.5,1)],rs)
def wp(c,p): return c.root.matrix_basis@V(p)        # char local -> world
def sw(c,p): v=wp(c,p); return (v.x-W['ox'],v.y,v.z) # char local -> set
def pick(t,seq):   # last item whose time has passed
    r=seq[0][1]
    for a,v in seq:
        if t>=a: r=v
    return r
import random as _r; RN=_r.Random(11); RV=[(RN.uniform(-1,1),RN.uniform(-1,1),RN.uniform(0,1),RN.uniform(-1,1)) for _ in range(300)]
def burst(objs,t0s,t,o,v=1.0,sp=(1.6,1.0,3.6),n=5,s=1.0,floor=None,g=9.0,k0=0):   # little chunks flying from o at times t0s
    m=len(objs); k=k0
    for a in t0s:
        for i in range(n):
            q=t-a; ob=objs[k%m]; r=RV[(k*7)%300]; k+=1
            if q<0 or q>.9: continue
            z=o[2]+(1.2+r[2]*sp[2])*v*q-g*q*q/2; x=o[0]+r[0]*sp[0]*v*q; y=o[1]-abs(r[1])*sp[1]*v*q
            if floor is not None and z<floor: z=floor
            at(ob,(x,y,z),(500*q*r[0],400*q*r[3],300*q),s*(.7+.7*r[2]))
def cuts(C): return lambda i,s,n: shot(C[i]/FPS,C[i+1]/FPS,s,n)   # S_=cuts(CUTS); @S_(0,'now','label')
def frame(f):   # called by the renderer: hide everything, then let the shot show what it uses
    t=f/FPS
    for a,b,s,n,fn in SH:
        if a-1e-6<=t<b-1e-6: break
    W['ox']=W['OX'][s]
    for k in W['OX']: W[k].hide_render=(k!=s)
    for c in W['c'].values(): c.show(False)
    for o in W['props'].objects: o.hide_render=True
    fn(t-a); return n
