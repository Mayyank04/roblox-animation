"""setkit.py: room, furniture, light and hat builders shared by every reel (import * from sets.py)"""
from kit import *
import random
white=mat('white',(234,232,228),rough=.4); trim=mat('trim',(242,241,238),rough=.3,coat=.2); metal=mat('metal',(190,190,195),metal=1,rough=.25); gold=mat('gold',(236,176,60),metal=1,rough=.22); black=mat('black',(22,22,26),rough=.35); red=mat('red',(214,28,38),rough=.32,coat=.3); green=mat('green',(24,130,70),rough=.45,coat=.2); leaf=mat('leaf',(54,150,64),rough=.5,coat=.2); teal=mat('teal',(24,170,170),rough=.35,coat=.3); pink=mat('pink',(246,104,150),rough=.35,coat=.3); purple=mat('purple',(126,84,206),rough=.35,coat=.3); yellow=mat('yellow',(250,196,40),rough=.35,coat=.3); cream=mat('cream',(246,236,216),rough=.6)
dark=mat('dark',tex='dark.jpg',rough=.4); fur=mat('fur',(246,246,248),rough=.95,sheen=.6); mat('hairb',(96,58,30),rough=.6)
def shell(ox,w,d,h,wm,fm,scw=6,scf=5,sk=trim,ceil=True,crown=True):
    m=MB(); m.box((0,-d/2+3,-.1),(w+8,d+6,.2),fm,0,scale=scf); m.box((0,.1,h/2),(w,.2,h),wm,0,scale=scw); m.box((0,-.05,.28),(w,.12,.56),sk,.03)
    if crown: m.box((0,-.1,h-.2),(w,.24,.4),sk,.08,3)
    for s in(-1,1): m.box((s*(w/2+.1),-d/2,h/2),(.2,d,h),wm,0,scale=scw); m.box((s*(w/2-.05),-d/2,.28),(.12,d,.56),sk,.03)
    if ceil: m.box((0,-d/2,h+.1),(w+1,d,.2),white,0)
    return m
def light(col,ox,kind,loc,e,c=(255,244,230),size=1.5,tgt=None,sy=None):
    l=bpy.data.lights.new('L',kind); l.energy=e; l.color=lin(c)[:3]
    if kind=='AREA': l.shape='RECTANGLE'; l.size=size; l.size_y=sy or size
    elif kind=='POINT': l.shadow_soft_size=size
    o=link(bpy.data.objects.new('L',l),col,(ox+loc[0],loc[1],loc[2])); o.visible_camera=False
    if tgt: o.rotation_euler=(V((ox+tgt[0],tgt[1],tgt[2]))-o.location).to_track_quat('-Z','Y').to_euler()
    return o
def pic(m,c,w,h,tex,emit=0,fr=None,t=.08,ft=.09):   # framed picture facing -Y, uv fitted
    x,y,z=c; mm=mat('pic_'+tex,tex=tex,rough=.55 if not emit else .25,emit=emit); y0=y-t
    m.add([(x-w/2,y0,z-h/2),(x+w/2,y0,z-h/2),(x+w/2,y0,z+h/2),(x-w/2,y0,z+h/2)],[(0,1,2,3)],mm,[(0,0),(1,0),(1,1),(0,1)],False)
    if fr:
        for s in(-1,1): m.box((x+s*(w/2+ft/2),y0+.01,z),(ft,t+.06,h+2*ft),fr,.02); m.box((x,y0+.01,z+s*(h/2+ft/2)),(w,t+.06,ft),fr,.02)
def star(m,c,r,mm,dp=.16):
    vs=[(0,-dp*r*2,0),(0,dp*r*2,0)]
    for i in range(10): a=math.pi/2+i*math.pi/5; q=r if i%2==0 else r*.5; vs.append((q*math.cos(a),0,q*math.sin(a)))
    fs=[]
    for i in range(10): j=(i+1)%10; fs+=[(0,2+j,2+i),(1,2+i,2+j)]
    m.add(vs,fs,mm,smooth=False,mx=M.Translation(c))
def plant(m,c,s,n=9,seed=1):
    r=random.Random(seed); x,y,z=c; m.lathe([(0,0),(.3,0),(.36,.05),(.44,.7),(.4,.74),(.36,.66),(0,.64)],white,20,M.Translation(c)@M.Scale(s,4))
    for i in range(n): a=i*2.4+r.random(); L=r.uniform(.9,1.5); m.tube([(x+s*(.05*math.cos(a)+L*.75*u**1.4*math.cos(a)),y+s*(.05*math.sin(a)+L*.75*u**1.4*math.sin(a)),z+s*(.65+L*(1.25*u-.45*u*u))) for u in np.linspace(0,1,9)],[s*v for v in(.03,.05,.1,.15,.17,.16,.12,.07,.01)],leaf,8,.25)
def plush(m,c,s,cc,ear):   # round toy with ears and eyes
    x,y,z=c; mm=mat(f'pl{cc}',cc,rough=.85,sheen=.5); m.sph((x,y,z+.42*s),.45*s,mm,16,(1,1,.92)); [m.sph((x+q*.16*s,y-.41*s,z+.48*s),.05*s,black,8) for q in(-1,1)]; m.sph((x,y-.42*s,z+.36*s),.06*s,pink,8,(1.2,.5,.8))
    for q in(-1,1):
        if ear=='b': m.sph((x+q*.3*s,y,z+.8*s),.15*s,mm,10)
        elif ear=='r': m.sph((x+q*.18*s,y,z+1.05*s),.12*s,mm,10,(1,.7,2.6),(0,q*10,0))
        else: m.cyl((x+q*.25*s,y,z+.7*s),(x+q*.34*s,y,z+1.02*s),.13*s,mm,10,.01)
def headphones(o):   # glowing streamer headphones
    h=MB(); hp=mat('hp',(250,250,252),rough=.25,coat=.5); h.tube(smoothpath([(-.72,.05,.62),(-.62,.05,1.18),(0,.05,1.42),(.62,.05,1.18),(.72,.05,.62)],8),[.07]*33,hp,12); [(h.cyl((s*.62,.05,.58),(s*.84,.05,.58),.27,hp,22),h.cyl((s*.84,.05,.58),(s*.88,.05,.58),.18,mat('hpg',(255,80,170),emit=1.6,ecol=(255,60,160)),20)) for s in(-1,1)]; return o.hat(h.obj(o.n+'_hphones',o.col))

def mop(o):   # curly brown mop
    h=MB(); hb=mat('hairb',(96,58,30),rough=.6); r=random.Random(4)
    for i in range(70):
        a=i*2.39996; u=(i+.5)/70; z=.92+.55*(1-u); R=.72*math.sqrt(min(1,u*1.25)); y=R*math.sin(a); 
        if y<-.40 and z<1.1: z=1.1
        h.sph((R*math.cos(a),y,z+r.uniform(-.03,.05)),r.uniform(.17,.23),hb,10)
    return o.hat(h.obj(o.n+'_mop',o.col))

def beanie(o):   # knitted beanie with pompom
    h=MB(); bn=mat('beanie',(255,206,70),rough=.9,sheen=.6); h.lathe([(.7,.86),(.735,.9),(.735,1.08),(.69,1.12)],mat('beanb',(255,120,60),rough=.9,sheen=.5),36); h.lathe([(.69,1.02),(.7,1.2),(.6,1.45),(.35,1.62),(0,1.68)],bn,36); h.sph((0,0,1.76),.17,mat('beanb'),14); return o.hat(h.obj(o.n+'_beanie',o.col))

def spikes(o):   # frosted-tip spikes
    h=MB(); hd=mat('haird',(70,42,24),rough=.5); hl=mat('hairl',(250,226,130),rough=.45); h.lathe([(.685,.84),(.70,1.0),(.6,1.2),(.36,1.32),(0,1.36)],hd,32); r=random.Random(2)
    for i in range(46):
        a=i*2.39996; u=(i+.5)/46; R=.62*math.sqrt(u); b=V((R*math.cos(a),R*math.sin(a),1.3-.42*u*u)); dr=V((b.x*.9,b.y*.8-.15,1.0-.25*u)).normalized(); L=r.uniform(.3,.42); L*=1.12; h.cyl(b-dr*.12,b+dr*L*.72,.20,hd,9,.088); h.cyl(b+dr*L*.64,b+dr*L*1.28,.098,hl,9,.014)
    return o.hat(h.obj(o.n+'_spikes',o.col))

def curtains(o):   # 90s curtain hair
    h=MB(); hg=mat('hairg',(176,84,36),rough=.45,coat=.2); h.lathe([(.70,.72),(.73,.95),(.66,1.2),(.4,1.38),(0,1.42)],hg,32) if 0 else None
    for s in(-1,1):
        for k in range(7): a=k/6; x0=s*(.05+.05*a); y0=-.50+1.03*a; h.tube(smoothpath([(x0,y0*.6,1.36),(s*(.40+.05*math.sin(a*3)),y0*.98-.03*(1-a),1.40),(s*.73,y0*.92-.04*(1-a),1.08),(s*.78,y0*.72,.72),(s*.74,y0*.66,.52)],7),list(np.linspace(.10,.14,8))+list(np.linspace(.15,.14,12))+list(np.linspace(.15,.05,9)),hg,10,.9)
    h.lathe([(.66,.7),(.70,.95),(.62,1.18),(.38,1.33),(0,1.37)],hg,32,M.Translation((0,.10,0))); return o.hat(h.obj(o.n+'_curt',o.col))

def cap(o):   # neon backwards cap
    h=MB(); cp=mat('capn',(176,250,20),rough=.45,coat=.15); cb=mat('capb',(120,60,190),rough=.5); h.lathe([(.70,.80),(.725,.84),(.71,1.06),(.62,1.27),(.4,1.42),(.12,1.47),(0,1.47)],cp,40); h.sph((0,0,1.47),.07,cp,10)
    vs=[];n=16
    for i in range(n+1):
        a=rad(25+130*i/n)
        for R,z in((.70,.86),(1.25+.14*math.sin(a),.76),(1.25+.14*math.sin(a),.72),(.70,.81)): vs.append((R*math.cos(a)*(1 if R<1 else .8),R*math.sin(a),z))
    h.add(vs,[(4*i+j,4*i+4+j,4*i+4+(j+1)%4,4*i+(j+1)%4) for i in range(n) for j in range(4)],cb)
    P=[(.735*math.cos(rad(a)),.735*math.sin(rad(a)),.87) for a in range(225,316,6)]; h.tube(P,[.05]*len(P),cb,8,.5); P=[(.735*math.cos(rad(a)),.735*math.sin(rad(a)),.87+.24*math.sin(math.pi*(a-225)/90)) for a in range(225,316,6)]; h.tube(P,[.035]*len(P),cb,8)
    vs=[]; Q=[(a,.88+.24*math.sin(math.pi*(a-225)/90)) for a in range(225,316,6)]
    for a,zt in Q: vs+=[(.728*math.cos(rad(a)),.728*math.sin(rad(a)),.85),(.728*math.cos(rad(a)),.728*math.sin(rad(a)),zt)]
    h.add(vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(Q)-1)],mat('hairb'),uvs=[(0,0)]*len(vs)); return o.hat(h.obj(o.n+'_cap',o.col))

def santa(o):
    m=MB(); m.lathe([(.55,.98),(.74,1.0),(.8,1.1),(.74,1.22),(.6,1.24)],fur,28); m.tube(smoothpath([(0,0,1.05),(0,0,1.45),(.16,0,1.9),(.55,.02,2.05),(.86,.02,1.72)],8),list(np.linspace(.67,.1,33)),red,22); m.sph((.9,.02,1.62),.17,fur,14); o.hat(m.obj(o.n+'hat',o.col))
def antlers(o):
    m=MB(); an=mat('antler',(120,74,40),rough=.6); m.tube(smoothpath([(-.72,0,.6),(-.66,0,1.1),(0,0,1.33),(.66,0,1.1),(.72,0,.6)],8),[.05]*33,red,10)
    for s in(-1,1): m.tube(smoothpath([(s*.36,0,1.2),(s*.46,0,1.55),(s*.4,0,1.9)],7),[.085]*8+[.075]*7,an,10); m.tube(smoothpath([(s*.45,0,1.5),(s*.64,0,1.6),(s*.7,0,1.8)],7),[.07]*15,an,10); m.tube([(s*.42,0,1.7),(s*.28,0,1.85)],[.06,.05],an,10); m.sph((s*.4,0,1.9),.075,an,10); m.sph((s*.7,0,1.8),.07,an,10)
    o.hat(m.obj(o.n+'ant',o.col))
def dadhair(o,c):
    m=MB(); hm=mat(f'hair{c}',c,rough=.6)
    for s in(-1,1):
        m.tube(smoothpath([(s*.02,-.7,.47),(s*.2,-.74,.47),(s*.4,-.68,.38),(s*.52,-.6,.42)],6),[.05]+[.1]*6+[.11]*6+[.085,.07,.055,.04,.03,.02],hm,12,.8)
        for k in range(7): a=rad(8+k*26); m.sph((s*.62*math.cos(a),.62*math.sin(a),.62+.05*(k%2)),.17,hm,12,(1,1,1.25))
    o.hat(m.obj(o.n+'hair',o.col))
def glasses(o):   # thin gold grandad glasses
    g=MB(); 
    for s in(-1,1): g.tube([(s*.3+.21*math.cos(a),-.7-.0*abs(s),.64+.2*math.sin(a)) for a in np.linspace(0,2*math.pi,25)],[.022]*25,gold,8,close=False); g.tube(smoothpath([(s*.5,-.68,.66),(s*.68,-.35,.66),(s*.68,.05,.64)],5),[.02]*11,gold,6)
    g.tube([(-.09,-.71,.66),(.09,-.71,.66)],[.02,.02],gold,6); return o.hat(g.obj(o.n+'_glasses',o.col))

# ---------------------------------------------------------------- scene plumbing
def stage(**OX):
    """stage(now=0,then=40): one collection per set, 40 units apart, plus 'chars' and 'props'. Returns W (the world dict)."""
    W={'OX':OX,'c':{}}
    for n in(*OX,'chars','props'): W[n]=bpy.data.collections.new(n); bpy.context.scene.collection.children.link(W[n])
    return W
def copies(o,n,col):   # [o]+n-1 linked copies: crumbs, goo, bubbles...
    r=[o]
    for _ in range(n-1): q=o.copy(); col.objects.link(q); r.append(q)
    return r
def finish(W,world=.55):   # hide props, soft indoor sky for reflections, camera
    sc=bpy.context.scene
    for o in W['props'].objects: o.hide_render=True
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(T+'apartment.exr'); bg=nt.nodes['Background']; nt.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=world
    cd=bpy.data.cameras.new('cam'); W['camd']=cd; W['camo']=link(bpy.data.objects.new('cam',cd),sc.collection); sc.camera=W['camo']; cd.sensor_fit='VERTICAL'; cd.clip_start=.05; return W
def sofa(m,c,cc,w=6.4,pillows=((255,110,170),(255,206,70))):   # seat top is z=1.2, seat centre y=c.y
    x,y,z=c; s_=mat(f'sofa{cc}',cc,rough=.8,sheen=.5); m.box((x,y,z+.75),(w,2.6,.9),s_,.24,4); m.box((x,y+1.05,z+1.9),(w,.8,2.4),s_,.3,5)
    for i,s in enumerate((-1,1)): m.box((x+s*(w/2-.1),y,z+1.2),(.85,2.7,1.7),s_,.3,5); m.box((x+s*(w/2-1.1),y+.35,z+1.85),(1.25,.45,1.25),mat(f'pil{pillows[i]}',pillows[i],rough=.85,sheen=.5),.2,4,rot=(-14,s*8,0))
def rug(m,c,r,c1=(250,246,250),c2=(255,110,170)): x,y,z=c; m.lathe([(0,0),(r,0),(r+.05,.06),(r-.05,.1),(0,.1)],mat(f'rug{c1}',c1,rough=.95,sheen=.8),48,M.Translation(c)); m.lathe([(r*.63,.101),(r*.77,.108),(r*.89,.101)],mat(f'rug{c2}',c2,rough=.95,sheen=.8),48,M.Translation(c))
def flame(m,c,r=.075):   # candle flame: black base + modest emission keeps it orange (a bright base or emit>1.2 tone-maps to pale pink)
    x,y,z=c; m.sph((x,y,z),r,mat('flame',(0,0,0),emit=1.0,ecol=(255,170,30),rough=1,spec=0),12,(1,1,1.9)); m.sph((x,y-r*.62,z-r*.35),r*.55,mat('flamec',(0,0,0),emit=1.0,ecol=(255,226,110),rough=1,spec=0),12,(1,.8,1.7))
PW=[(0,.004),(.018,.022),(.02,.025),(.085,.10),(.09,.11),(.095,.112)]+[(u,.112) for u in np.linspace(.12,.84,16)]+[(.85,.112),(.852,.122),(.87,.122),(.872,.114),(.89,.114),(.892,.122),(.915,.122),(.917,.112),(.975,.112),(.99,.095),(1.0,.05)]
def pencil(name,col,cc=(30,104,236)): return Rod(name,col,PW,lambda i:0 if i<1 else 1 if i<4 else 2 if i<22 else 3 if i<29 else 4,[black,mat('pwood',(236,190,130),rough=.6),mat(f'pen{cc}',cc,rough=.28,coat=.5),metal,pink])   # bendable: .set(path)
