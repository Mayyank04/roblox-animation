"""director: 14 shots, 30 fps clock (t in s)"""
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
def on(o,mx,loc=(0,0,0),rot=(0,0,0),s=1): o.hide_render=False; o.matrix_world=mx@M.Translation(loc)@Euler([rad(a) for a in rot]).to_matrix().to_4x4()@(M.Diagonal((*s,1)) if isinstance(s,tuple) else M.Scale(s,4))
def P(n,loc,**k): c=W['c'][n]; c.set(loc=(W['ox']+loc[0],loc[1],loc[2]),**k); return c
def loc_of(n,p,ch):   # world point (set coords) -> char local
    return tuple(ch.root.matrix_basis.inverted()@V((W['ox']+p[0],p[1],p[2])))
def runp(t,f=2.6,st=.95,ph=0,armup=False):
    a=2*math.pi*(f*t+ph); s,c=math.sin(a),math.cos(a); d=dict(pel=(0,0,1.86+.14*abs(c)),lean=(14,0,5*s),fA=(.52,-st*s,.75*max(0,c)),fB=(-.52,st*s,.75*max(0,-c)),kA=(0,-1,0),kB=(0,-1,0))
    if armup: d.update(A=(1.9+.12*c,-.5,5.1+.18*s),B=(-1.9+.12*c,-.5,5.1-.18*s),pA=(1,0,0),pB=(-1,0,0))
    else: d.update(A=(1.65,-1.0*-s-.35,2.55+.3*abs(s)),B=(-1.65,-1.0*s-.35,2.55+.3*abs(s)))
    return d

def rod(r,tip,dr,L,rs=1.0):   # straight pencil from its tip (set coords)
    t=V((W['ox']+tip[0],tip[1],tip[2])); d=V(dr).normalized(); r.set([tuple(t+d*L*u) for u in(0,.5,1)],rs)
def wp(c,p): return c.root.matrix_basis@V(p)        # char local -> world
def sw(c,p): v=wp(c,p); return (v.x-W['ox'],v.y,v.z) # char local -> set
def pick(t,seq):   # last item whose time has passed
    r=seq[0][1]
    for a,v in seq:
        if t>=a: r=v
    return r
RN=random.Random(11); RV=[(RN.uniform(-1,1),RN.uniform(-1,1),RN.uniform(0,1),RN.uniform(-1,1)) for _ in range(300)]
def burst(objs,t0s,t,o,v=1.0,sp=(1.6,1.0,3.6),n=5,s=1.0,floor=None,g=9.0,k0=0):   # little chunks flying from o at times t0s
    m=len(objs); k=k0
    for a in t0s:
        for i in range(n):
            q=t-a; ob=objs[k%m]; r=RV[(k*7)%300]; k+=1
            if q<0 or q>.9: continue
            z=o[2]+(1.2+r[2]*sp[2])*v*q-g*q*q/2; x=o[0]+r[0]*sp[0]*v*q; y=o[1]-abs(r[1])*sp[1]*v*q
            if floor is not None and z<floor: z=floor
            at(ob,(x,y,z),(500*q*r[0],400*q*r[3],300*q),s*(.7+.7*r[2]))
C=[0,50,99,138,197,288,336,400,462,531,616,692,751,805,907]; TC=[c/30 for c in C]
def S_(i,s,n): return shot(TC[i],TC[i+1],s,n)
# =============================================================== TODAY'S KIDS
@S_(0,'now','stretch stick')
def s0(t):
    s=K(t,(0,.34),(.16,.20,out),(.78,1.0,lambda u:u*u*(2.2-1.2*u)),(1.22,1.06),(1.36,.12,lambda u:u*u*u),(1.62,.20)); w=.02*osc(t,9)*(s>.85)
    cam((0,-10.2+.5*sm(t/1.6),4.1),(0,-2.3,2.95+.1*s),52-3*s,t,1.3*imp(t,1.36,8)); x=.42+1.95*s; q=t-1.36
    c=P('kid',(0,-2.45,.10*math.sin(math.pi*cl(q/.24))*(q>0)),pel=(0,0,1.95),lean=(K(t,(0,8),(.8,-8),(1.36,8)),3*osc(t,1.1)*s,0),neck=(K(t,(0,10),(.8,-4),(1.36,4)),6*osc(t,1.2),0),sq=1+.10*imp(q,0,7)*osc(q,4)-.04*s,A=(x,-1.35,3.0+.25*s+w),B=(-x,-1.35,3.0+.25*s-w),pA=(.5,.3,-1),pB=(-.5,.3,-1),fA=(.75,-1.75,1.05+.18*osc(t,2.4)),fB=(-.75,-1.75,1.05-.18*osc(t,2.4)),kA=(0,0,1),kB=(0,0,1),face=pick(t,[(0,'drool'),(.42,'shockjoy'),(1.36,'happy')]))
    on(W['stick'].set(2*x+.35,.42*(1-.22*s)+.10*imp(q,0,8)*(q>0),.60*s**1.3,.30*s*(1-s*.5)+.04*osc(t,7)*s,.10*imp(q,0,5)*osc(q,6) if q>0 else 0),c.root.matrix_basis,(0,-1.62,3.0+.25*s),(0,0,0))
@S_(1,'kit','dumpling squish')
def s1(t):
    cam((0,-9.2+.5*sm(t/1.6),5.7),(0,-.9,4.25),44,t); g=K(t,(0,0),(.22,1,out)); sq=max(0,max(imp(t,a,3.6)*sm((t-a)/.06) for a in(.34,.80,1.22))); pr=sm((t-.02)/.2); b=.05*abs(osc(t,2.2))
    for i,(x,y) in enumerate(((-1.25,-1.6),(1.25,-1.6))): at(W['steam'][i],(x,y,3.0),(0,0,30*i),(.84))
    at(W['dump'][1],(-1.25,-1.6,3.46),(6,0,10),.92); at(W['dump'][2],(1.25,-1.6,3.46),(6,0,-10),.92)
    hx=.92-.34*sq; hz=mix(2.45,2.85,g); c=P('k1',(0,.55,1.42+b),lean=(8-8*g,3*osc(t,1.1),0),neck=(8,8*osc(t,1.1),0),sq=1+.05*sq,A=(hx,-1.55,hz),B=(-hx,-1.55,hz),pA=(1,.2,-.6),pB=(-1,.2,-.6),face=pick(t,[(0,'awe'),(.34,'shockjoy'),(.80,'sparkle'),(1.22,'happy')]))
    on(W['dump'][0],c.root.matrix_basis,(0,-1.72,hz+.12+.22*sq),(4,6*osc(t,2),0),(1.18*(1-.40*sq),1.18*(1+.22*sq),1.18*(1+.42*sq)))
@S_(2,'now','pop eye toy')
def s2(t):
    p=max(imp(t,a,4.2)*sm((t-a)/.05) for a in(.18,.60,.98)); cam((0,-12.8+.5*sm(t/1.3),4.0),(0,-5.0,1.75),40,t,.25*p)
    c=P('k2',(0,-3.5,0),pel=(0,1.0,.75),lean=(56,0,3*osc(t,1.3)),neck=(-52,6*osc(t,1.3),0),A=(.66-.16*p,-3.05,.80),B=(-.66+.16*p,-3.05,.80),pA=(1,.2,-.1),pB=(-1,.2,-.1),fA=(.55,2.6+.2*osc(t,2.3),1.9+.6*osc(t,2.3)),fB=(-.55,2.6-.2*osc(t,2.3),1.9-.6*osc(t,2.3)),kA=(0,0,-1),kB=(0,0,-1),face=pick(t,[(0,'happy'),(.60,'shockjoy'),(.98,'happy')]))
    al=(0,-6.0,.80); sc=.70; at(W['alien'],al,(0,5*osc(t,2),0),(sc*(1-.22*p),sc*(1+.06*p),sc*(1+.20*p)))
    for i,s in enumerate((-1,1)): L=.06+1.15*p; at(W['aeye'][i],(s*(.25+.34*p),-6.0-.46-L*.75,.93+.42*p),(0,0,s*14*p),.72*(1+.45*p)); at(W['astk'][i],(s*.22,-6.0-.40,.90),(-26*p,0,s*22*p),(1.1,L*.85+.06,1.1))
    for i,(x,y,r,s) in enumerate(((-1.75,-5.9,(80,0,60),.95),(1.75,-5.9,(0,0,20),.95),(-1.25,-7.35,(82,20,0),.75),(1.25,-7.3,(0,0,-24),.8),(.0,-7.75,(0,0,0),.62))): at(W['toys'][i],(x,y,.12+(.42 if i in(0,2) else 0)*(.6 if i==2 else .7)),r,s)
# =============================================================== 90s KIDS
WK=[(0,'a_winkL'),(.56,'a_winkR'),(1.00,'a_winkL'),(1.40,'a_winkR'),(1.72,'a_winkL')]
@S_(3,'ret','one eye')
def s3(t):
    k=sm(t/1.95); cam((-.55,-10.6+1.1*k,5.2),(-.1,-1.6,4.40+.10*k),41-3*k,t); at(W['desk2'],(0,-3.1,0)); f=pick(t,WK); s=-1 if f[-1]=='L' else 1; a=max(x for x,_ in WK if t>=x); u=out((t-a)/.12); tw=mix(-s,s,u) if a else s
    P('hero',(0,-1.0,.18),lean=(15,0,0),neck=(2,5.5*tw,0),sq=1-.05*imp(t,a,9),A=(.02,-1.34,3.02),B=(-.10,-1.66,3.06),pA=(1.2,-.5,-.6),pB=(-1.2,-.5,-.6),face=f)
    at(W['candle'],(-1.75,-3.5,3.0),(0,0,0),.75); at(W['cass'],(1.75,-3.6,3.0),(0,0,24),.8)
HOP=[0,.50,.95,1.36,1.72,2.02,2.28,2.50,2.70,2.87]
@S_(4,'ret','globe hops')
def s4(t):
    i=max(k for k,a in enumerate(HOP) if t>=a); e=-1 if i%2==0 else 1; cam((.95*e+.0,-10.6,5.6),(.16*e,-2.4,4.22),32,0,0,1.2*e); at(W['desk2'],(0,-3.1,0)); gx,gy=(.50,-3.0)
    at(W['globe'],(gx,gy,3.0)); at(W['glass'],(gx,gy,4.30)); at(W['ghl'],(gx,gy,4.30)); at(W['flk'],(gx,gy,4.30),(9*osc(t,.5),7*osc(t,.6),t*70+i*34)); at(W['candle'],(-.95,-3.5,3.0),(0,0,0),.9); at(W['cup'],(-.75,-2.05,3.0),(0,0,0),1.15); at(W['cass'],(-.55,-4.25,3.0),(0,0,-18),.62)
    for r,(tx,ty,dx,dy) in zip(W['cupp'],((-.83,-2.1,-.24,.05),(-.67,-2.0,.16,.1),(-.75,-1.95,-.03,.2))): rod(r,(tx+dx*1.9,ty+dy*1.9,3.05+1.9),(-dx,-dy,-1),1.9,.85)
    a=HOP[i]; j=imp(t,a,8); c=P('mini',(gx+(.05*e*j),gy-.12,3.78+.03*j),yaw=6*e,lean=(0,-14*e*j,0),neck=(0,-18*e*j,0),A=(1.75,-.5,3.3+1.0*j),B=(-1.75,-.5,3.3+1.0*j),pA=(1,0,0),pB=(-1,0,0),face=pick(t,[(0,'smile'),(.95,'confused'),(1.72,'jaw'),(2.50,'dizzy')]))
ST5=[.10+.17*i for i in range(9)]
def stabw(t,ts,up=.09,dn=.05):   # 1 = tip in the eraser
    return max([0]+[sm((t-a+dn)/dn) if t<a else 1-sm((t-a)/up) for a in ts if a-dn<=t<=a+up])
def erasers(split=0,x0=0,y0=-4.3,z0=3.0):
    s=split; at(W['er'][0],(x0-.26*s,y0-.58-.10*s,z0+.55*math.sin(math.pi*cl(s))),(0,30*s*(1-s),13*s)); at(W['er'][1],(x0+.20*s,y0+.58+.08*s,z0+.40*math.sin(math.pi*cl(s))),(0,-26*s*(1-s),-11*s)); 
def holes(ts,H,t,split=0,x0=0,y0=-4.3,z0=3.0,base=()):
    k=0
    for p in base: at(W['hole'][k],(x0+p[0],y0+p[1],z0+.541),(0,0,0),p[2]); k+=1
    for a,p in zip(ts,H):
        if t>=a and k<46: 
            s=split; 
            if s: pc=W['er'][0 if p[1]<0 else 1]; yy=p[1]+(.58 if p[1]<0 else -.58); on(W['hole'][k],pc.matrix_world,(p[0],yy,.541),(0,0,0),.78)
            else: at(W['hole'][k],(x0+p[0],y0+p[1],z0+.541),(0,0,0),.78)
            k+=1
HB=[(-.34,-.95,.62),(.30,-1.0,.7),(.06,-.72,.55),(-.36,-.34,.7),(.38,-.38,.6),(-.14,.30,.6),(.34,.22,.7),(-.38,.66,.68),(.10,.92,.6),(.38,.92,.55)]
@S_(5,'cls','stab medium')
def s5(t):
    cam((.45,-12.4+.7*sm(t/1.6),5.5),(.18,-3.4,4.10),41,t,.55*stabw(t,ST5)); at(W['desk'],(0,-4.35,0)); w=stabw(t,ST5); erasers(0,-.12,-5.0); holes(ST5,[(-.2+.13*(i%4),-.5+.26*(i%5)) for i in range(9)],t,0,-.12,-5.0); tip=(-.05+.10*osc(t,1.7),-5.05+.12*osc(t,2.3),4.12-.66*w); at(W['er'][2],(-1.35,-4.7,3.0),(0,0,25),.9); at(W['er'][3],(1.45,-4.95,3.0),(0,0,-30),.9)
    c=P('b1',(0,-2.95,.12),lean=(20+3*w,0,0),neck=(-14+4*w,-5+3*osc(t,1.2),0),sq=1-.03*w,A=(0,0,0),face='a_focus'); d=V((.78,-.26,1.0)).normalized(); h=(tip[0]+d.x*.95,tip[1]+d.y*.95,tip[2]+d.z*.95); hl=loc_of('b1',h,c)
    P('b1',(0,-2.95,.12),lean=(20+3*w,0,0),neck=(-14+4*w,-5+3*osc(t,1.2),0),sq=1-.03*w,A=(hl[0]+.1,hl[1]+.18,hl[2]+.05),pA=(1,.2,-.1),B=(-1.35,-1.55,3.05),pB=(-1,.2,-.3),face=pick(t,[(0,'a_focus'),(1.02,'a_manic')])); rod(W['pencil'],tip,d,2.7)
    burst(W['crumb'],ST5,t,(-.05,-5.05,3.6),.8,n=4,floor=3.05)
ST6=[.18,.55,.88,1.14,1.35,1.52,1.72]; H6=[(-.12,-.18),(.2,-.7),(-.3,-.55),(.1,.55),(-.2,.98),(.32,.62),(0,-.02)]
@S_(6,'cls','stab close')
def s6(t):
    w=stabw(t,ST6,.11,.06); sp=out((t-1.72)/.24) if t>1.72 else 0; cam((.45,-9.5+.35*sm(t/2.1),7.5),(.16,-4.42,3.62),36-2*sm(t/2.1),t,.9*w+1.6*imp(t,1.72,8)); at(W['desk'],(0,-4.35,0)); erasers(sp,.0,-4.6); base=HB if not sp else ()
    holes(ST6,H6,t,sp,0,-4.6,3.0,base)
    if sp:
        for k,p in enumerate(HB): pc=W['er'][0 if p[1]<0 else 1]; on(W['hole'][20+k],pc.matrix_world,(p[0],p[1]+(.58 if p[1]<0 else -.58),.541),(0,0,0),p[2])
    at(W['er'][2],(-1.02,-4.05,3.0),(0,0,30),.72); at(W['er'][3],(1.08,-5.35,3.0),(0,0,-22),.72)
    nx=[a for a in ST6 if t<a+.06]; i=ST6.index(nx[0]) if nx else 6; p=H6[i]; pp=H6[max(0,i-1)]; u=sm((t-(ST6[i-1]+.06 if i else -.2))/max(.08,ST6[i]-.06-(ST6[i-1]+.06 if i else -.2))); q=mix(pp,p,u); tip=(q[0],-4.6+q[1],4.15-.78*w+(.5*sm((t-1.85)/.2)))
    d=V((.72,-.10,1.0)).normalized(); c=W['c']['b1']; c.root.matrix_basis=M.Translation((W['ox']-.1,-2.3,.12)); h=(tip[0]+d.x*.95,tip[1]+d.y*.95,tip[2]+d.z*.95); hl=loc_of('b1',h,c); P('b1',(-.1,-2.3,.12),lean=(16,0,0),neck=(-2+4*w,-4,0),A=(hl[0]+.12,hl[1]+.15,hl[2]+.08),pA=(1,.3,.1),B=(-1.35,-1.75,3.05),pB=(-1,.2,-.3),face='a_manic'); rod(W['pencil'],tip,d,2.7)
    burst(W['crumb'],ST6,t,(q[0],-4.6+q[1],3.6),.8,n=5,floor=3.05,s=.9); 
    if sp: burst(W['crumb'],[1.72],t,(0,-4.6,3.5),1.25,n=12,floor=3.05,k0=40)
CL=[.30,.66,.98,1.24,1.44,1.60,1.74,1.86,1.96]
@S_(7,'ret','pen clicks')
def s7(t):
    cam((-.75,-12.0+.9*sm(t/2),5.0),(-.62,-3,4.45),40-2*sm(t/2),t,.3*(t>1.4)); k=stabw(t,CL,.06,.04); m=t>1.24; j=.03*osc(t,11)*(t>1.5)
    c=P('b2',(-1.05+j,-3.4,0),yaw=8,lean=(3,2,0),neck=(4 if m else 0,K(t,(0,-8),(.3,-13))+3*k,-6),A=(1.28,-1.25,4.0-.05*k),pA=(1,.2,-.9),B=(-1.75,-.15,2.0),face=pick(t,[(0,'a_smug'),(1.24,'a_manic')]),sq=1-.03*k)
    R=c.root.matrix_basis@M.Translation((1.22,-1.55,3.55-.05*k))@Euler((rad(-6),rad(-14),rad(6))).to_matrix().to_4x4(); sc=.80; on(W['penlo'],R,(0,0,0),(0,0,0),sc); on(W['penup'],R,(0,0,1.52*sc),(0,0,0),sc); on(W['penbt'],R,(0,0,(3.02-.20*k)*sc),(0,0,0),sc)
@S_(8,'ret','spring')
def s8(t):
    To,Tl,Tb=.72,1.18,1.74; cam((-1.05,-10.4+.3*sm(t/2.3),4.8),(-1.05,-3,4.35),40,t,1.2*imp(t,Tl,8)+1.6*imp(t,Tb,7)); op=bk((t-To+.05)/.22) if t>To-.05 else 0; tw=.10*osc(t,3.4)*(t<To-.05); cp=K(t,(To+.1,1.0),(Tl-.05,.42),(Tl,1.35)); f=pick(t,[(0,'a_focus'),(To,'a_awe'),(Tl,'a_jaw'),(Tb,'a_squish'),(2.12,'a_dizzy')])
    up=t>Tl; nk=K(t,(Tl,8),(Tl+.12,-20),(Tb-.05,-16),(Tb+.05,16),(Tb+.3,2)); hz=2.28; x=.30+.72*op
    c=P('b2',(-1.05,-3.4,0),lean=(K(t,(Tb,4),(Tb+.06,-7),(Tb+.3,2)),0,0),neck=(nk,(9*osc(t-Tb,1.6) if t>Tb+.2 else 0),0),sq=1-.16*imp(t,Tb,7)*(t>Tb),A=(x+.05,-1.62,hz+.80+.28*op),pA=(1,.1,-.5),B=(-.30-.05*op,-1.62,hz+.05),pB=(-1,.1,-.5),face=f); R=c.root.matrix_basis; sc=.78
    on(W['penlo'],R,(-.02,-1.95,hz-.55),(0,0,0),sc); on(W['refill'],R,(-.02,-1.95,hz+.55),(0,0,0),(sc,sc,sc*.72)) if op>.02 else None
    on(W['penup'],R,(-.02+op*1.02,-1.95,hz-.55+1.52*sc+.35*op),(0,22*op,60*tw*10),sc); on(W['penbt'],R,(-.02+op*1.02+(1.5*sc*math.sin(rad(22*op))),-1.95,hz-.55+1.52*sc+.35*op+1.5*sc*math.cos(rad(22*op))),(0,22*op,0),sc)
    if op>.02:
        z0=hz-.55+1.5*sc
        if t<Tl: on(W['spring'],R,(-.02,-1.95,z0),(0,0,0),(1.25,1.25,1.05*cp))
        elif t<Tb: q=t-Tl; on(W['spring'],R,(.02,-1.95+.6*q,z0+18*q-(18*.56-(4.72-z0))/.3136*q*q),(300*q,80*q,0),(1.25,1.25,1.1))
        else: q=t-Tb; on(W['spring'],R,(.02+1.5*q,-1.61-1.1*q,4.72+5.2*q-11*q*q),(500*q,200*q,0),(1.25,1.25,1.0))
@S_(9,'cls','rubber pencil')
def s9(t):
    k=sm(t/2.8); cam((-1.95,-15.2+2.0*k,4.9),(-1.95,-3,4.85-.18*k),43-1.5*k,t); f=2.15; ph=2*math.pi*f*t; am=K(t,(0,.0),(.25,.75),(1.2,.95),(1.9,1.35)); th=math.radians(24)*am*math.sin(ph); bn=.42*am
    c=P('hero',(-2.32,-3.6,-.62),lean=(2,0,0),neck=(4,3*math.sin(ph-1.2)*(t>1.2),0),A=(1.36,-1.45,3.72+.10*math.sin(ph)),pA=(1,.1,-.9),B=(-1.6,-.1,2.0),face=pick(t,[(0,'a_stare'),(1.22,'a_hypno')]))
    o=wp(c,(1.12,-1.80,3.78+.10*math.sin(ph))); L=2.9; sp=.72; P1=[]
    def side(L_,sg):
        q=[]; x=z=0; n=16
        for i in range(n): s_=L_*i/(n-1); a=th+bn*s_/1.4*math.sin(ph-1.15)*1.6; q.append((x,z)); x+=sg*math.cos(a)*L_/(n-1); z+=-sg*math.sin(a)*L_/(n-1)*-1
        return q
    l=side(L-sp,-1); r=side(sp,1); pts=[(o.x+x,o.y,o.z+z) for x,z in l[::-1]]+[(o.x+x,o.y,o.z+z) for x,z in r[1:]]; W['pred'].set(pts,1.12)
LC=[.25+.115*i for i in range(14)]
@S_(10,'ret','lead')
def s10(t):
    Ts=1.96; cam((.75,-10.6+.9*sm(t/2.2),5.15),(.30,-2.4,4.55),37-2*sm(t/2.2),t,1.0*imp(t,Ts,9)); at(W['desk2'],(0,-3.1,0)); n=sum(sm((t-a)/.05) for a in LC); k=stabw(t,LC,.05,.03); L=.10+.128*n; at(W['cup'],(-1.7,-3.4,3.0)); at(W['cass'],(1.7,-3.9,3.0),(0,0,20),.8); [rod(r,(-1.7+dx*1.9,-3.4+dy*1.9,4.95),(-dx,-dy,-1),1.9,.85) for r,(dx,dy) in zip(W['cupp'],((-.2,.05),(.16,.1),(-.02,.2)))]
    c=P('b1',(0,-1.0,.18),lean=(10,0,0),neck=(4 if t<Ts else -2,-9*(t<Ts),-10*(t<Ts)),A=(1.05,-1.75,3.42-.03*k),pA=(1,.1,-.6),B=K(t,(Ts,(-1.15,-1.75,3.0)),(Ts+.1,(-1.5,-1.2,3.9),out)),pB=(-1,.1,-.4),face=pick(t,[(0,'a_awe'),(1.05,'a_sparkle'),(Ts,'a_horror')]),sq=1+.10*imp(t,Ts,8)*(t>Ts)); R=c.root.matrix_basis; dr=V((-.30,-.06,1.0)).normalized(); q=V((0,0,-1)).rotation_difference(dr).to_matrix().to_4x4(); tip=V((.42,-2.12,4.62)); sc=.66
    o=W['mp']; o.hide_render=False; o.matrix_world=R@M.Translation(tip)@q@M.Scale(sc,4); tw=R@tip; dw=(R.to_3x3()@dr); lt=L if t<Ts else .34; dp=.05*max(0,L-.7)**2; wob=.03*osc(t,6)*L
    W['lead'].set([tuple(tw+dw*(lt*u)+V((-(dp+wob)*u*u*lt/L*(1 if t<Ts else .1),0,-.35*dp*u*u*(t<Ts)))) for u in np.linspace(-.02,1,9)],1.35)
    if t>=Ts: 
        q_=t-Ts; ct=tw+dw*(L*.6)+V((-.5*q_-.1,-.5*q_,.9*q_-6.5*q_*q_)); a=rad(-17-240*q_); dd=V((math.sin(a),0,math.cos(a)))
        if ct.z<3.1: ct.z=3.1; dd=V((1,.15,.0)).normalized()
        W['lead2'].set([tuple(ct+dd*(L-.34)*(u-.5)) for u in(0,.33,.66,1)],1.35); burst(W['crumb'],[],t,(0,0,0))
CH_=[.10,.32,.54,.76,.98,1.20,1.42]
@S_(11,'st','corn cob')
def s11(t):
    e=sm((t-1.52)/.16); cam((0,-9.0+.5*sm(t/2),5.2),(0,.6,4.15),39,t,.35*(1-e)*stabw(t,CH_,.1,.05)); x=(.78*(2*abs(((t*1.15)%1)*2-1)-1))*(1-e); w=stabw(t,CH_,.1,.05)
    c=P('b2',(0,.55,0),pel=(0,0,2.1),lean=(12-5*e,0,0),neck=(4+4*w*(1-e)+6*e,5*osc(t,1.15)*(1-e),0),sq=1-.05*w*(1-e),A=mix((1.55+x,-1.62,4.10+.05*w),(1.35,-1.75,3.35),e),B=mix((-1.55+x,-1.62,4.10+.05*w),(-1.35,-1.75,3.35),e),pA=(1,.2,-.7),pB=(-1,.2,-.7),fA=(.95,-1.2,0),fB=(-.95,-1.2,0),kA=(.5,-1,.3),kB=(-.5,-1,.3),face='a_bite' if t<1.52 else 'a_happy')
    p=mix((x,-1.30,4.10+.05*w),(0,-2.0,3.45),e); o=W['chew']; o.hide_render=False; o.matrix_world=c.root.matrix_basis@M.Translation((p[0]-1.6,p[1],p[2]))@M.Rotation(rad(90),4,'Y')@M.Rotation(rad(300*t),4,'Z')@M.Diagonal((.85,.85,.64,1))
    burst(W['chip'],CH_,t,sw(c,(0,-1.5,4.3)),1.0,(3.0,1.0,1.6),n=6,s=.85)
@S_(12,'st','trophy')
def s12(t):
    k=sm(t/1.8); cam((0,-7.4+.5*k,5.0),(0,.6,4.62),45-2*k,t); an=math.radians(33+3*osc(t,.6)); L=3.0; cx,cz=.0,3.45; dx,dz=math.cos(an)*L/2,math.sin(an)*L/2
    c=P('b2',(0,.55,0),pel=(0,0,2.1),lean=(2,0,0),neck=(6,-6+3*osc(t,.6),0),A=(dx*.86,-2.1,cz+dz*.86-.16),B=(-dx*.86,-2.1,cz-dz*.86-.12),pA=(1,.2,-.6),pB=(-1,.2,-.6),fA=(.95,-1.2,0),fB=(-.95,-1.2,0),kA=(.5,-1,.3),kB=(-.5,-1,.3),face='a_sparkle')
    R=c.root.matrix_basis@M.Translation((cx-dx,-2.52,cz-dz))@M.Rotation(math.pi/2-an,4,'Y')@M.Rotation(rad(150*t),4,'Z'); o=W['chew']; o.hide_render=False; o.matrix_world=R@M.Diagonal((1.1,1.1,L/5,1))
# =============================================================== TWIST
def gooh(c,k,a,z,s,dr=0,hk=1):   # blob stuck on the front of a head
    r=.655; on(W['goo'][k],c.HM,(r*math.sin(rad(a)),-r*math.cos(rad(a)),z-dr*.5),(0,0,a),(s,s*.42,s*(1.05+dr*2.2)))
GH=[(-52,.98,.20),(-20,1.12,.22),(30,1.10,.17),(58,.80,.17),(-64,.42,.16),(62,.34,.20),(12,.09,.13),(-34,.14,.12),(0,.72,.09)]; GT=[(-.7,1.5,.22),(.2,1.7,.26),(.75,1.1,.20),(-.3,.8,.24),(.4,.4,.18),(-.8,.4,.16)]
@S_(13,'now','kid gets it')
def s13(t):
    Tr,Ts=.62,1.12; Tp=Ts+.10; p=t>=Tp; q=t-Tp; cam((.05,-15.2+.9*sm((t-1.5)/1.8),4.3),(.10,-5,4.20),43.5,t,2.4*imp(t,Tp,6)); f=K(t,(0,.3),(.22,1))
    sq=.10*osc(t,3)*(t<Ts)*0; h=(-.12,-6.35,2.72); 
    wd=sm((t-2.35)/.3); kd=c=P('kid',(-1.18,-5.3,.10*abs(osc(t,2.6))*(t<.6)+.25*math.sin(math.pi*cl(q/.25))*p),yaw=26 if not p else 26-10*sm(q/.3),lean=(0 if not p else -4*imp(q,0,3),0,0),neck=(-8 if not p else mix(0,4,wd),0,0),A=(1.05,-1.75,3.25) if not p else mix((1.5,-1.3,3.4),(1.3,-1.6,3.9),wd),B=(.15,-1.95,3.05) if not p else (-1.5,-1.3,3.4),pA=(1,.2,-.5),pB=(-.6,-.2,-1),face=pick(t,[(0,'happy'),(Ts-.06,'jaw'),(Tp+1.05,'confused'),(2.42,'manic')]),sq=1-.12*imp(q,0,7)*p)
    rs=K(t,(Tr-.25,0),(Tr,1,out),(Ts-.09,1.06),(Ts,.0,lambda u:u*u)); tip=(mix(.25,1.72,rs),mix(-6.5,-5.85,rs),mix(3.02,4.35,rs)) if t>Tr-.25 else (mix(1.3,1.72,0),-5.9,2.5); 
    if p: e=sm((q-.35)/.3); tip=mix((.20,-6.4,2.95),(.75,-6.2,2.55),e)
    d=V((.74,.16,.80)).normalized()
    if t<=Tr-.25: tip=(1.55,-5.95,2.3)
    elif t<Tr: u_=out((t-Tr+.25)/.25); tip=mix((1.55,-5.95,2.3),(1.72,-5.85,4.35),u_)
    b=(1.02,-5.0,0); kw=dict(yaw=-24,lean=(5 if not p else mix(5,-2,sm((q-.3)/.4)),0,0),neck=(8 if not p else mix(6,-7,sm((q-.4)/.4)),2 if not p else 5*osc(q,.7),0)); c=P('hero',b,**kw); hp=(tip[0]+d.x*1.0,tip[1]+d.y*1.0,tip[2]+d.z*1.0); hl=loc_of('hero',hp,c)
    he=c=P('hero',b,**kw,A=(hl[0]+.05,hl[1]+.2,hl[2]),pA=(1,.2,-.3),B=(-1.6,-.1,2.0),face=pick(t,[(0,'a_dead'),(.42,'a_smug'),(Tr+.1,'a_manic'),(Tp+.42,'a_bliss')]),sq=1-.06*imp(q,0,7)*p); rod(W['pred'],tip,d,2.8)
    if not p:
        g=K(t,(Ts-.02,0),(Tp,1)); sc=.92*(1+.35*g); jj=.05*osc(t,2.6); at(W['alien'],(h[0],h[1],h[2]+jj),(0,6*osc(t,2.6),0),(sc,sc,sc*(1-.1*g)))
        for i,s in enumerate((-1,1)): at(W['aeye'][i],(h[0]+s*.30,h[1]-.62-.2*g,h[2]+.16+jj),(0,0,0),sc*(1+.7*g)); 
    else:
        for i in range(44):
            r=RV[i*3%300]; a=2*math.pi*i/44+r[0]; v=3.2+3.8*r[2]; x=h[0]+math.cos(a)*v*q; y=h[1]-abs(r[1])*2.4*q; z=h[2]+(math.sin(a)*v+2.2)*q-7.5*q*q
            if z<.1: z=.09
            if q<1.0 or z<.12: at(W['goo'][i],(x,max(y,-9),z),(0,0,0),((.08+.10*r[2])*(1 if z>.12 else 1.5),)*2+((.08+.10*r[2])*(1.25 if z>.12 else .25),))
        k=44; u=out(q/.12)
        for ch,sg in((kd,1),(he,-1)):
            for j,(a,z,s) in enumerate(GH): q3=s*u*(1.0 if sg>0 else .9); gooh(ch,k,a*sg,z,q3,.05*min(1,q*.7)*(j%3+1)); gooh(ch,k+1,a*sg+(9 if j%2 else -9),z-.62*s,q3*.62,.06*min(1,q*.7)*(j%2)); gooh(ch,k+2,a*sg+(-8 if j%2 else 11),z+.55*s,q3*.45); k+=3
            for j,(x,z,s) in enumerate(GT): on(W['goo'][k],ch.tor.matrix_basis,(x*sg,-.52,z-.03*q*(j%3)),(0,0,0),(s*u,s*.35*u,s*u*(1.1+.25*q*(j%2)))); on(W['goo'][k+1],ch.tor.matrix_basis,(x*sg+(.8*s if j%2 else -.75*s),-.52,z-.55*s-.05*q),(0,0,0),(s*.6*u,s*.3*u,s*.7*u*(1+.4*q))); on(W['goo'][k+2],ch.tor.matrix_basis,(x*sg+(-.6*s if j%2 else .7*s),-.52,z+.75*s),(0,0,0),(s*.42*u,s*.25*u,s*.42*u)); k+=3
END=907/30
def setup(): W.update(build())
def frame(f):
    t=f/FPS
    for a,b,s,n,fn in SH:
        if a-1e-6<=t<b-1e-6: break
    W['ox']=W['OX'][s]
    for k in W['OX']: W[k].hide_render=(k!=s)
    for c in W['c'].values(): c.show(False)
    for o in W['props'].objects: o.hide_render=True
    fn(t-a); return n
