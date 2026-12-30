"""director: 17 shots, 30 fps clock (t in s)"""
from sets import *
FPS=30; SH=[]; W={}
def shot(a,b,s,name): 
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
def on(o,mx,loc=(0,0,0),rot=(0,0,0),s=1): o.hide_render=False; o.matrix_world=mx@M.Translation(loc)@Euler([rad(a) for a in rot]).to_matrix().to_4x4()@M.Scale(s,4)
def P(n,loc,**k): c=W['c'][n]; c.set(loc=(W['ox']+loc[0],loc[1],loc[2]),**k); return c
def loc_of(n,p,ch):   # world point (set coords) -> char local
    return tuple(ch.root.matrix_basis.inverted()@V((W['ox']+p[0],p[1],p[2])))
def runp(t,f=2.6,st=.95,ph=0,armup=False):
    a=2*math.pi*(f*t+ph); s,c=math.sin(a),math.cos(a); d=dict(pel=(0,0,1.86+.14*abs(c)),lean=(14,0,5*s),fA=(.52,-st*s,.75*max(0,c)),fB=(-.52,st*s,.75*max(0,-c)),kA=(0,-1,0),kB=(0,-1,0))
    if armup: d.update(A=(1.9+.12*c,-.5,5.1+.18*s),B=(-1.9+.12*c,-.5,5.1-.18*s),pA=(1,0,0),pB=(-1,0,0))
    else: d.update(A=(1.65,-1.0*-s-.35,2.55+.3*abs(s)),B=(-1.65,-1.0*s-.35,2.55+.3*abs(s)))
    return d
def doorA(a): o=W['doorA']; o.rotation_euler=(0,0,rad(a))
def lights(v):
    for o in W['treeB'][1:2]: o.hide_render=not v
    for l in W['LB']: l.hide_render=not v
def pile(v):
    for o in W['pile']: o.hide_render=not v
# ------------------------------------------------------------------ AS A KID
@shot(0,2,'hall','door kid')
def s0(t):
    cam((0,-8.4+.4*sm(t/2),3.0),(0,0,3.15),K(t,(0,60),(.9,59),(2,55)),t,1.1*imp(t,.2,7)+.7*imp(t,.98,8))
    doorA(K(t,(0,16),(.2,104,lambda u:u*u),(.34,96),(.5,103),(.7,100)))
    if t<1.0:
        r=runp(t,3.2,1.0,0,True); P('kid',(K(t,(0,.3),(1,-.1)),K(t,(0,4.2),(.22,3.0),(1,-2.9,lambda u:u)),0),face='shockjoy',neck=(-6,4*osc(t,3),0),**r)
    else:
        q=t-1; j=abs(osc(q,1.9))*.10; P('kid',(-.1,-2.9-.12*out(q*3),j),pel=(0,0,1.75+.2*el(q*1.4)),lean=(-5+3*osc(q,1.9),3*osc(q,.95),0),neck=(-6,7*osc(q,1.9,.2),0),sq=1+.10*imp(q,0,5)*osc(q,3),A=(2.1+.1*osc(q,5),-.7,5.0+.15*osc(q,3.8)),B=(-2.1-.1*osc(q,5,.3),-.7,5.0+.15*osc(q,3.8,.4)),pA=(1,0,-.2),pB=(-1,0,-.2),fA=(.75,-.1,0),fB=(-.75,.15,0),face='shockjoy' if q<.95 else 'happy')
    w=sm((t-.35)/.6); h=abs(osc(t,2.3))*.42*(t>.5); g=abs(osc(t,2.3,.25))*.42*(t>.6)
    P('k1',(mix(.9,1.08,w),mix(4.9,.75,w),h),yaw=-14,face='happy',**{**runp(t,2.6,.6,.2,True),'lean':(8,-7,0)}); P('k2',(mix(-.6,-1.05,w),mix(5.4,1.0,w),g),yaw=14,face='shockjoy',**{**runp(t,2.8,.6,.5,True),'lean':(8,7,0)})
@shot(2,4,'living','tree run')
def s1(t):
    lights(True); pile(True); cam((0,-14.6+.6*sm(t/2),3.9),(0,-1.5,3.35),47,t,1.3*imp(t,.78,6))
    L=.78
    def kid(n,x0,x1,d,ph,f2,jt,y1=-3.7,yaw=0):
        u=cl((t-d)/(L-.14)); lt=t-d
        if t<L+d:
            v=cl((t-d-.42)/.36); P(n,(mix(x0,x1,u),mix(-11.4,y1-.5,u),1.3*math.sin(math.pi*v)*.9),yaw=180,**{**runp(t,3.2,1.0,ph,True),'lean':(14+38*v,0,0)})
        elif t<jt: q=t-L-d; P(n,(x1,y1,-.25),yaw=180,pel=(0,0,1.0),lean=(48,0,14*osc(t,4.2)),A=(1.3,-1.5+.5*osc(t,5),1.6+.5*osc(t,5,.2)),B=(-1.3,-1.5+.5*osc(t,5,.5),1.6+.5*osc(t,5,.7)),fA=(.7,.6,0),fB=(-.7,.6,0))
        else:
            q=t-jt; h=1.15*math.sin(math.pi*cl(q/.42)) if q<.42 else .22*abs(osc(q-.42,1.7)); return P(n,(x1,y1-.2*sm(q*3),h),yaw=mix(180,yaw,out(q/.24)),pel=(0,0,2-.25*imp(q,.42,8)),lean=(-4,4*osc(q,1.7),0),neck=(-4,8*osc(q,1.7),0),A=(1.12,-.3,5.45+.08*osc(q,3.4)),B=(-1.12,-.3,5.45+.08*osc(q,3.4)),pA=(1,0,0),pB=(-1,0,0),fA=(.7,0,0),fB=(-.7,.1,0),face=f2)
    c=kid('kid',.25,0,0,0,'happy',1.02,-5.2); a=kid('k1',2.6,1.85,.10,.3,'shockjoy',1.22,-3.6,-10); b=kid('k2',-2.4,-1.85,.05,.6,'happy',1.32,-3.6,10)
    F=W['fly']
    for i,(x,vx,vz,sp) in enumerate([(-.9,-1.1,8.2,300),(.9,1.0,9.0,-260),(.1,.15,10.2,220),(-1.6,-1.0,6.8,-300),(1.7,.9,7.2,320)]):
        q=t-.80-.03*i
        if 0<q<1.25 and i>2 or 0<q<1.1 and i<3: at(F[i],(x+vx*q,-3.0-.6*q,.9+vz*q-8.2*q*q),(sp*q,sp*.6*q,40*q))
    for c_,g,k in((c,'fly0',1.0),(a,'fly1',.95),(b,'fly2',.95)):
        if c_: 
            o=bpy.data.objects[g]; on(o,c_.root.matrix_basis,(0,-.35,5.45+.08*osc(t,3.4)),(0,6*osc(t,2),0),1.35)
@shot(4,6,'kitchen','cookies')
def s2(t):
    hit=.72; cam((0,-9.0+.4*sm(t/2),5.8),(0,-.9,3.95),47,t,1.2*imp(t,hit,8)); R=[('kid',0,.95,0),('k1',1.72,1.05,-10),('k2',-1.7,1.1,10)]
    at(W['plate'],(0,-1.55,3.0),(0,0,0)); q=t-hit; pos=[(0,0),(.6,.2),(-.6,.25),(.3,-.55),(-.35,-.5),(.02,.62),(.75,-.35),(-.8,-.25),(.1,-.05)]
    for i,(x,y) in enumerate(pos):
        if t<hit+.10: at(W['ck'][i],(x,-1.55+y,3.09+(.17 if i==8 else 0)+.0),(0,0,i*47))
    for j,(n,x,y,yw) in enumerate(R):
        d=.03*j; g=K(t,(hit-.42+d,0),(hit-.18+d,-.35),(hit+d,1,lambda u:u*u),(hit+.12+d,1),(hit+.42+d,0)); z=.95+(0.12 if n=='k2' else 0)
        bob=.05*abs(osc(t,3.2,j*.2)) if t>hit+.5 else 0; f='drool' if t<hit+.02 else ('jaw' if False else ('chew' if t>hit+.38+d else 'shockjoy'))
        c=P(n,(x,y,z+bob),yaw=yw,lean=(K(t,(0,4),(.5,12),(hit,20),(hit+.45,-2)),0,2*osc(t,.8,j*.3)),neck=(6 if t<hit else -4,5*osc(t,1.6 if t>hit+.4 else .5,j*.3),0),sq=1+(.05*osc(t,3.2,j*.2) if t>hit+.5 else 0),face=f,A=(0,0,0))
        mouth=(.42,-1.05,4.25); mb=(-.42,-1.05,4.25); pl=c.root.matrix_basis.inverted()@V((W['ox']+x*.22+.18,-1.75,3.3)); pb=c.root.matrix_basis.inverted()@V((W['ox']+x*.22-.35,-1.6,3.3)); ra=(1.15,-1.55,2.95); rb=(-1.15,-1.55,2.95)
        G=max(g,0); w=sm((t-hit-.28-d)/.18); ch=.10*osc(t,3.2,j*.2)
        A_=mix(mix(ra,tuple(pl),G),(mouth[0]+.35,mouth[1]-.15,mouth[2]-.55+ch),w); B_=mix(mix(rb,tuple(pb),G),(mb[0]-.35,mb[1]-.15,mb[2]-.55+ch),w)
        c=P(n,(x,y,z+bob),yaw=yw,lean=(K(t,(0,4),(.5,12),(hit,20),(hit+.45,-2)),0,2*osc(t,.8,j*.3)),neck=(6 if t<hit else -4,5*osc(t,1.6 if t>hit+.4 else .5,j*.3),0),sq=1+(.05*osc(t,3.2,j*.2) if t>hit+.5 else 0),A=A_,B=B_,pA=(1,.2,-.4),pB=(-1,.2,-.4))
        if t>hit+.10:
            for s_,H_ in((0,A_),(1,B_)): on(W['ck'][j*2+s_],c.root.matrix_basis,(H_[0]*.98,H_[1]-.28,H_[2]+.42),(78,0,30*s_),1.25)
@shot(6,8,'living','socks kid')
def s3(t): socks(t,'kid',.72,False)
def socks(t,n,k,now):
    lights(True); pile(True); W['pile'][2].hide_render=True; T1=.42; T2=.95
    push=K(t,(0,0),(T2+.2,.15),(2.5 if now else 2,1)); z=1.0 if not now else 1.32
    cam((.42*(not now),(-13.2 if not now else -14.6)+push*1.6,2.7*z),((.42*(not now)),-5,(2.5 if not now else 3.0)*(z if not now else 1.12)),(36 if not now else 41)-3*push,t,.6*imp(t,T1,9))
    y=-5.4; b=.06*osc(t,2.6) if t<T1 else 0; up=K(t,(T1+.12,0),(T2,1,bk)); 
    if now: up2=K(t,(T2+.25,0),(T2+.75,1,bk)); face='a_smile' if t<T1 else 'a_shockjoy' if t<T2+.28 else 'a_sparkle'
    else: up2=0; face='happy' if t<T1 else 'shockjoy' if t<T2+.08 else 'disgust'
    c=W['c'][n]; f=dict(pel=(0,0,.55+(.10*abs(osc(t,1.6)) if up2>.9 else 0)),lean=(K(t,(0,5),(T1,12),(T2,-3)),0,0),fA=(1.0,-1.75,.42),fB=(-1.0,-1.75,.42),kA=(.6,0,1),kB=(-.6,0,1))
    sway=3*osc(t,1.6) if up2>.5 else 0
    bx=(0,-1.62,.42); a0,b0=(1.05,-1.6,1.35),(-1.05,-1.6,1.35); lift=((1.42,-1.0,2.5) if not now else (0,-1.7,1.55)); s0=(.35,-1.6,1.1)
    sp=mix(s0,lift,up); sp=mix(sp,(0,-.30,4.85),up2) if up2 else sp
    if not now: sp=(sp[0]+.0,sp[1],sp[2]); 
    A_=mix(a0,(sp[0]+.25,sp[1]+.2,sp[2]+1.0) if not now else (sp[0]+.72,sp[1]+.05,sp[2]+.55),sm((t-T1-.05)/.18)); B_=mix(b0,(sp[0]-.72,sp[1]+.05,sp[2]+.55),up2) if now and up2 else (mix(b0,(-1.5,-1.0,1.0),sm((t-T1)/.3)) if not now else mix(b0,(sp[0]-.72,sp[1]+.05,sp[2]+.55),up))
    neck=(K(t,(0,16),(T1,14),(T2,4),(T2+.4,6 if not now else -14)),K(t,(T2,0),(T2+.3,-8 if not now else 0))+sway,K(t,(T2,0),(T2+.3,20 if not now else 0)))
    c=P(n,(0,y,0),neck=neck,A=A_,B=B_,face=face,pA=(1,0,-.3),pB=(-1,0,-.3),sq=1+.14*imp(t,T2+.08,9)*osc(t,4),**f); R=c.root.matrix_basis
    on(W['box'],R,(bx[0],bx[1]-.0,bx[2]+.05*(b)),(0,b*20,0),1.05)
    if t<T1: on(W['lid'],R,(0,-1.62,1.45+b*.3),(0,b*30,0),1.05)
    else:
        q=t-T1
        if q<.8: on(W['lid'],R,(5.2*q,-1.4+.3*q,1.6+9.5*q-7*q*q),(-150*q,420*q,0),1.05)
    if t>T1+.1: on(W['socks'],R,(sp[0],sp[1]-.32,sp[2]),(0,9*osc(t,1.3)*(1-.4*up2),K(t,(T1,40),(T2,0))),1.0 if not now else 1.05)
@shot(8,10,'living','biggest')
def s4(t):
    lights(True); pile(True); Td=.42; cam((.35,-15.4+.9*sm((t-.6)/1.4),3.5),(.35,-4,3.35),42,t,2.2*imp(t,Td,6))
    z=K(t,(.12,9),(Td,0,lambda u:u*u),(Td+.09,.28,out),(Td+.2,0,lambda u:u*u)); at(W['big'],(1.12,-5.1,z),(0,K(t,(Td+.5,0),(Td+.8,2.5)),-12),(1+.10*imp(t,Td,9),)*2+(1-.10*imp(t,Td,9),))
    j=.5*math.sin(math.pi*cl((t-Td)/.26)) if t>Td else 0; u=bk((t-.85)/.35)
    P('kid',(-.62,-5.6,j),yaw=6,face='shockjoy' if t<.85 else 'smug',pel=(0,0,2-.12*u),lean=(0,mix(0,9,u),0),neck=(mix(-22,-6,u),mix(0,-9,u)+2*osc(t,.7)*u,mix(12,0,u)),A=mix((1.9,-.4,4.2),(1.45,-.55,3.72),u),B=mix((-1.9,-.4,4.2),(-1.28,-.55,2.45),u),pA=(1,-.3,-1),pB=(-1,.4,.2),fA=(.45,0,0),fB=mix((-.7,0,0),(-.35,-.5,0),u))
    g=.16*imp(t,Td,5)
    P('k1',(-2.25,-3.3,.7*j),yaw=22,face='happy' if t<Td else 'jaw',neck=(-8,0,0),lean=(4,0,0),A=(1.0,-1.0,3.9-.6*0),B=(-1.0,-1.0,3.9),pA=(1,0,-.4),pB=(-1,0,-.4)); P('k2',(2.75,-3.0,.7*j),yaw=-26,face='happy' if t<Td else 'jaw',neck=(-8,0,0),A=(1.9,-.2,1.9),B=(-1.9,-.2,1.9))
@shot(10,12,'arch','dad cam')
def s5(t):
    k=sm(t/2); cam((0,-10.3+.6*k,4.7),(0,-1,4.35),44,t); n=5*osc(t,1.5)
    c=P('dad',(.1,-2.2,.04*abs(osc(t,1.5))),face='dadlaugh' if t>.35 else 'warm',lean=(2,2*osc(t,.75),0),neck=(-2,n,0),B=(-.62,-2.15+.05*osc(t,1.1),2.75),pB=(-1,.2,-.5),A=(2.35+.3*osc(t,2.6),-.5,4.55),pA=(1,0,-.7))
    on(W['cam'],c.root.matrix_basis,(-.58,-2.4+.05*osc(t,1.1),3.5),(4,-3,6),1.0)
    if (t*1.6)%1<.6: on(W['rec'],c.root.matrix_basis,(-.58,-2.4,3.5),(4,-3,6),1.0)
def bubble(i,c,t,f=.55,ph=0,s=.36): 
    r=s*(.35+.65*(.5+.5*osc(t,f,ph))); b=W['bub'][i]; b.hide_render=False; b.matrix_world=c.HM@M.Translation((.2+r*.55,-.72-r*.5,.36))@M.Scale(r,4)
def chairdad(n,t):
    br=osc(t,.55); return P(n,(0,-2.35,0),pel=(0,0,1.55),lean=(-15+1.6*br,0,0),neck=(13+3*br,-13,-6),tsq=1+.018*br,face='sleep',A=(1.95,-1.5,2.35),B=(-1.95,-1.5,2.35),pA=(1,.5,.2),pB=(-1,.5,.2),fA=(.85,-2.0,-.0),fB=(-.8,-2.05,-.0),kA=(.2,-1,1),kB=(-.2,-1,1),sq=1)
@shot(12,14,'chair','dad asleep')
def s6(t):
    k=sm(t/2); cam((0,-12.3+.6*k,4.9),(0,-1.9,3.65),43,t); d=chairdad('dad',t); on(W['strand'],d.root.matrix_basis@d.TM,(0,0,-.1)); bubble(0,d,t,.55,-.1)
    Ts=.62; z=K(t,(0,1.4),(Ts,0,lambda u:u*u),(Ts+.08,.10),(Ts+.18,0)); on(W['hstar'],d.HM,(-.02,-.1,1.55+z),(0,8,0),1.0)
    g=t>Ts+.12; h=.14*abs(osc(t,3.1))*g; h2=.14*abs(osc(t,3.1,.25))*g
    P('kid',(1.75,.05-.55,1.9+h),yaw=-16,face='smile' if not g else 'chew' if False else 'happy',neck=(12 if not g else 0,-10 if not g else 6*osc(t,3.1),0),A=(1.2,-1.1,2.6) if not g else (.45,-1.05,3.7),B=K(t,(0,(-1.7,-1.15,5.2)),(Ts,(-1.75,-1.15,4.1),lambda u:u*u),(Ts+.3,(-.45,-1.05,3.7))),pB=(-1,0,.4),pA=(1,0,-.4))
    P('k1',(-1.8,-.5,1.75+h2),yaw=16,face='smile' if t<.35 else 'happy',neck=(4,6*osc(t,3.1,.25)*g,0),A=(.45,-1.05,3.7),B=(-.45,-1.05,3.7),pA=(1,0,-.4),pB=(-1,0,-.4))
# ------------------------------------------------------------------ NOW
@shot(14,17,'hall','door now')
def s7(t):
    cam((0,-8.6+1.2*sm(t/3),3.35),(0,0,3.75),58-5*sm(t/3),t); doorA(K(t,(.05,0),(1.05,84),(1.3,88)))
    wk=math.sin(math.pi*cl((t-.72)/1.0)); sl=sm((t-1.95)/.4)-.7*sm((t-2.5)/.35); sip=0; bl=1.62<t<1.76 or 2.3<t<2.66
    c=P('hero',(0,4.1-3.9*sm((t-.72)/1.0),0),face='a_deadclosed' if bl else 'a_dead',lean=(7+4*sl,0,0),neck=(5+7*sl,-5-2*sl,0),nk=-.05-.08*sl,pel=(0,0,2-.03*sl),A=(1.05,-1.35,2.95-.08*sl),pA=(1,.3,-.8),B=(-1.62,-.12,1.98-.12*sl),fA=(.55,-.45*wk*osc(t,1.6),.25*wk*max(0,osc(t,1.6,.25))),fB=(-.55,.1+.45*wk*osc(t,1.6),.25*wk*max(0,osc(t,1.6,.75))),tilt=(0,2.5*wk*osc(t,1.6),0))
    on(W['mug'],c.root.matrix_basis,(1.02,-1.55,3.38-.08*sl),(0,0,-20),1.35)
@shot(17,19,'living','tree now')
def s8(t):
    lights(False); pile(False); at(W['tiny'],(1.0,-3.3,.06),(0,0,18)); q=t-1.18; r=out(q/.13)
    cam((0,-15.6+.4*sm(t/2),4.3),(0,-1.5,3.6),47,t)
    P('hero',(-1.45,-4.3,.35*math.sin(math.pi*cl(q/.22)) if q>0 else 0),yaw=mix(18,14,r),face='a_dead' if q<0 else 'a_jaw',lean=(mix(9,-4,r),0,0),neck=(mix(14,-4,r),mix(-6,0,r),mix(14,-48,r)*1.0),nk=mix(-.1,0,r),A=(1.6,-.1,1.95),B=(-1.6,-.1,1.95) if q<0 else (-1.75,-.35,2.35))
@shot(19,21,'entry','they came')
def s9(t):
    a=K(t,(.12,0),(.3,-1),(.34,0)); W['doorE'].rotation_euler=(0,0,rad(K(t,(.12,0),(.34,108,lambda u:u*u),(.48,99),(.62,103)))); cam((0,-11.8+.6*sm(t/2),3.7),(0,0,3.7),47,t,1.4*imp(t,.33,6))
    h=.28*abs(osc(t,1.8))*(t>.4); h2=.28*abs(osc(t,1.8,.25))*(t>.4); u=bk((t-.34)/.3); f=K(t,(.9,0),(2,1))
    for n,x,yw,hh,s in(('b1',1.02,-8,h,1),('b2',-1.02,8,h2,-1)): P(n,(x*1.12,mix(4.4,1.2,sm((t-.2)/.5))-1.0*f,hh),yaw=yw,face='shockjoy' if n=='b1' else 'a_happy',lean=(3,3*osc(t,1.8),0),neck=(0,7*osc(t,1.8,.2*s),0),A=mix((1.6,0,2.05),(2.3+.25*osc(t,3),-.6,4.75) if s>0 else (1.45,-.3,1.75),u),B=mix((-1.6,0,2.05),(-1.45,-.3,1.75) if s>0 else (-2.3+.25*osc(t,3),-.6,4.75),u),pA=(1,0,-.4),pB=(-1,0,-.4),fA=(.6,-.1,0),fB=(-.6,.1,0))
    at(W['suit'][0],(2.35,-.75+0*f,0),(0,0,-14)); at(W['suit'][1],(-2.4,-.8,0),(0,0,16))
    q=t-.95
    if q>0: P('hero',(mix(4.2,.0,cl(q/.8)),mix(-6.2,-1.5,cl(q/.85)),.8*math.sin(math.pi*cl((q-.55)/.5))),yaw=mix(222,180,cl(q/.8)),**{**runp(t,3.0,1.0,0,True),'lean':(16,0,0)})
@shot(21,22.5,'entry','hug')
def s10(t):
    W['doorE'].rotation_euler=(0,0,rad(103)); sw=5*osc(t,1.35); q=1+.045*osc(t,2.7); cam((0,-11.6+.7*sm(t/1.5),4.9),(0,-1.6,4.72),40,t,1.5*imp(t,.0,6)); j=.12*abs(osc(t,1.35))
    P('hero',(0,-1.9,.28+j),face='a_squish',lean=(0,sw*.6,0),neck=(-4,sw,0),sq=.93*q,tsq=1.04,wide=.9,A=(1.5,-.2,1.9),B=(-1.5,-.2,1.9),tilt=(0,sw*.3,0))
    P('b1',(1.72,-2.0,j),yaw=24,face='cryhappy',lean=(0,-5+sw,0),neck=(0,1+sw,0),B=(-2.2,-1.15,2.5),A=(-.75,-1.5,2.0),pB=(-.3,-1,0),pA=(.6,-1,0)); P('b2',(-1.74,-2.0,j),yaw=-24,face='a_happy',lean=(0,5+sw,0),neck=(0,-3+sw,0),A=(2.2,-1.15,2.7),B=(.75,-1.5,2.3),pA=(.3,-1,0),pB=(-.6,-1,0))
@shot(22.5,25,'kitchen','burnt cookies')
def s11(t):
    Tl=.62; k=sm((t-1.0)/1.5); cam((0,-9.6+1.3*k,6.2),(0,-.9,4.45+.15*k),47-1.5*k,t,.5*imp(t,Tl,7)); at(W['plate'],(0,-1.55,3.0)); g=t-Tl; up=K(t,(Tl-.05,0),(Tl+.22,1,out))
    for i,(x,y) in enumerate([(0,0),(.62,.2),(-.62,.25),(.34,-.55),(-.36,-.5),(.04,.6),(.12,-.05)]): at(W['bk'][i],(x,-1.55+y,3.09+(.17 if i==6 else 0)),(0,0,i*50))
    fz=3.02+up*1.75; fx=up*1.9; pz=K(t,(Tl-.05,0),(Tl,-.1))
    if up<.999 or t<Tl+.4: at(W['foil'],(fx,-1.55-up*.4,fz+(3*cl((t-Tl-.2)/.2) if t>Tl+.2 else 0)),(0,up*38,0),(1.0,1.0,1.0))
    z=.2; hr=t>Tl+.42; bn=.05*osc(t,14)*(hr and t<1.6)
    c=P('b1',(1.85,.95,z),yaw=-12,face='smug' if t<9 else '',lean=(6,0,0),neck=(2,-6+2*osc(t,.8),0),A=mix((1.3,-1.9,2.9),(1.95,-1.1,3.9),up),B=mix((-.9,-2.1,2.95),(-1.35,-.6,2.55),sm((t-Tl)/.4)),pA=(1,.2,-.5),pB=(-1,.3,0))
    P('hero',(bn,.85,z),face='a_smile' if t<Tl+.1 else 'a_shockjoy' if t<Tl+.42 else 'a_horror',lean=(K(t,(0,12),(Tl+.42,14),(Tl+.6,-5)),0,0),neck=(K(t,(0,10),(Tl+.42,12),(Tl+.6,-2)),0,0),sq=1+.12*imp(t,Tl+.42,8),A=(1.15,-1.5,3.3),B=(-1.15,-1.5,3.3)); P('b2',(-1.85+bn,.95,z),yaw=12,face='a_happy' if t<Tl+.42 else 'jaw',lean=(K(t,(0,10),(Tl+.42,12),(Tl+.6,-6)),0,0),neck=(4,6,0),A=(1.15,-1.5,3.3),B=(-1.15,-1.5,3.3))
@shot(25,27.5,'living','socks now')
def s12(t): socks(t,'hero',1,True)
@shot(27.5,29.5,'chair','all asleep')
def s13(t):
    k=sm(t/2); cam((0,-14.2+.6*k,5.6),(0,-2.2,3.35),42,t); d=chairdad('old',t); bubble(0,d,t,.55,-.1); on(W['strand'],d.root.matrix_basis@d.TM,(0,0,-.1)); on(W['hstar'],d.HM,(-.02,-.1,1.55),(0,8,0),1.0); b=osc(t,.55,.2)
    c=P('b1',(2.95,-3.1,0),yaw=-14,pel=(0,0,1.95),lean=(6+b,-15,0),neck=(8,-16+2*b,0),face='sleep',A=(1.7,-.3,2.0),B=(-1.5,-.9,3.1),pB=(-.5,1,0),fA=(.7,.1,0),fB=(-.4,0,0)); bubble(1,c,t,.55,.15,.3)
    c=P('b2',(-2.95,-3.1,0),yaw=14,pel=(0,0,1.95),lean=(6+b,15,0),neck=(8,12+2*b,0),face='a_sleep',B=(-1.7,-.3,2.0),A=(1.5,-.9,3.1),pA=(.5,1,0),fB=(-.7,.1,0),fA=(.4,0,0)); bubble(2,c,t,.55,.4,.3)
    c=P('hero',(.1,-5.3,0),pel=(0,0,.5),lean=(-20+b,0,0),neck=(-8,14+3*b,0),face='a_sleep',A=(1.9,-.7,.5),B=(-1.9,-.7,.5),fA=(1.0,-1.85,.45),fB=(-1.0,-1.85,.45),kA=(.5,0,1),kB=(-.5,0,1)); bubble(3,c,t,.55,.6,.34)
@shot(29.5,31.5,'entry','bye dad')
def s14(t):
    Tc=1.28; W['doorE'].rotation_euler=(0,0,rad(K(t,(Tc,103),(Tc+.4,0,lambda u:u*u*u),(Tc+.46,2.2),(Tc+.54,0)))); cam((0,-9.2+.3*sm(t/2),3.7),(0,0,3.65),50,t,.9*imp(t,Tc+.4,7)); f=2.9*sm((t-.62)/.68)
    for i,(n,x,y,yw,fc) in enumerate((('hero',0,3.0,0,'a_happy'),('b1',1.32,1.5,-8,'happy'),('b2',-1.32,1.5,8,'a_smile'))):
        w=osc(t,2.2,i*.2); c=P(n,(x*.92,y+f,.05*abs(osc(t,1.1,i*.3))+(.45*abs(osc(t,1.3)) if i==0 else 0)),yaw=yw,face=fc,neck=(0,5*osc(t,1.1,i*.3),0),lean=(0,2*osc(t,1.1,i*.3),0),**({'A':(1.75+.38*w,-.55,4.75),'pA':(1,0,-.5)} if i<2 else {'B':(-1.75+.38*w,-.55,4.75),'pB':(-1,0,-.5)})); on(W['pack'][i],c.root.matrix_basis@c.TM)
@shot(31.5,34.5,'arch','dad alone')
def s15(t):
    u=sm(t/3); cam((.15,-15.2+3.4*u,4.1),(.15,0,3.9),45,t); dn=sm((t-1.05)/.85); w=osc(t,1.7)*(1-sm((t-.7)/.7)); s=sm((t-1.5)/.6)
    P('old',(-.25,-1.2,0),face='warm' if t<1.15 else 'sadsmile' if t<1.95 else 'sad',lean=(5*s,0,0),neck=(9*s,3*w-5*s,0),nk=-.09*s,pel=(0,0,2),A=mix((1.95+.4*w,-.5,4.7),(1.58,-.05,1.98),dn),pA=(1,.2,-.6),B=(-1.58,-.05,1.98))
@shot(34.5,37.5,'arch','one last hug')
def s16(t):
    Th=.42; k=sm((t-.6)/2.4); cam((0,-13.4+1.3*k,4.5),(0,-1.2,3.75),42-2*k,t,2.0*imp(t,Th,6)); q=t-Th; e=1-math.exp(-5*max(q,0))*math.cos(14*max(q,0)); sw=4.5*osc(t,1.1)*cl(q*3); j=.10*abs(osc(t,1.1))*(q>.4)
    P('old',(0,-1.2,.35*math.sin(math.pi*cl(q/.3))*(q>0)+j),face='sad' if t<.16 else 'jaw' if q<.35 else 'cryhappy',neck=(-5,sw,0),lean=(0,sw*.6,0),sq=1-.10*imp(q,0,5) if q>0 else 1,A=(1.62,-.1,2.0) if q<.1 else K(q,(.1,(1.62,-.1,2.0)),(.4,(2.1,-1.35,2.6))),B=(-1.62,-.1,2.0) if q<.1 else K(q,(.1,(-1.62,-.1,2.0)),(.4,(-2.1,-1.35,2.6))),pA=(1,0,0),pB=(-1,0,0))
    u=cl((t-.02)/(Th-.02)); r=runp(t,3.4,.9,.1,True)
    for n,s,fc in(('b1',1,'cryhappy'),('b2',-1,'a_happy')):
        if u<1: P(n,(s*mix(5.2,1.85,u),mix(-2.6,-1.35,u),.5*math.sin(math.pi*u)),yaw=-s*75,face='shockjoy',**r)
        else: P(n,(s*(1.74+.15*imp(q,0,6)),-1.35,j),yaw=s*24,face=fc,lean=(0,-s*5+sw,0),neck=(0,s*2+sw,0),**({'B':(-2.2,-1.15,2.7),'A':(-.5,-1.5,2.2),'pB':(-.3,-1,0),'pA':(.6,-1,0)} if s>0 else {'A':(2.2,-1.15,2.9),'B':(.5,-1.5,2.5),'pA':(.3,-1,0),'pB':(-.6,-1,0)}))
    uh=out((t-.78)/.42); xx=mix(6.2,0,uh)
    if t>.78: P('hero',(xx,-4.3,.0),tilt=(0,-16*(1-uh)+5*imp(t,1.2,5)*osc(t,2.5),0),**(dict(pel=(0,0,.5),lean=(-10,sw*.5,0),neck=(-3,-sw,0),face='a_cryhappy',A=(1.75,.1,2.9),B=(-1.75,.1,2.9),pA=(1,-.3,0),pB=(-1,-.3,0),fA=(.95,-1.6,.42),fB=(-.95,-1.6,.42),kA=(.4,0,1),kB=(-.4,0,1))))
END=37.5
def setup(): W.update(build()); 
def frame(f):
    t=f/FPS
    for a,b,s,n,fn in SH:
        if a-1e-6<=t<b-1e-6: break
    W['ox']=W['OX'][s]
    for k in W['OX']: W[k].hide_render=(k!=s)
    for c in W['c'].values(): c.show(False)
    for o in W['props'].objects: o.hide_render=True
    fn(t-a); return n
