from kit import *
import random
def build():
    W={}; sc=bpy.context.scene
    def C(n): c=bpy.data.collections.new(n); sc.collection.children.link(c); W[n]=c; return c
    OX=dict(now=0,kit=40,ret=80,cls=120,st=160); A,K,B,D,E,CH,PR=[C(n) for n in(*OX,'chars','props')]; W['OX']=OX
    white=mat('white',(234,232,228),rough=.4); trim=mat('trim',(242,241,238),rough=.3,coat=.2); metal=mat('metal',(190,190,195),metal=1,rough=.25); gold=mat('gold',(236,176,60),metal=1,rough=.22); black=mat('black',(22,22,26),rough=.35); red=mat('red',(214,28,38),rough=.32,coat=.3); green=mat('green',(24,130,70),rough=.45,coat=.2); leaf=mat('leaf',(54,150,64),rough=.5,coat=.2); teal=mat('teal',(24,170,170),rough=.35,coat=.3); pink=mat('pink',(246,104,150),rough=.35,coat=.3); purple=mat('purple',(126,84,206),rough=.35,coat=.3); yellow=mat('yellow',(250,196,40),rough=.35,coat=.3); cream=mat('cream',(246,236,216),rough=.6)
    dark=mat('dark',tex='dark.jpg',rough=.4)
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
    # =============================================================== NOW: kid's streamer-style room
    oak=mat('oak',tex='oak.jpg',rough=.35,bump=.2); wn=mat('walln',(206,204,232),rough=.85)
    m=shell(0,16,17,9,wn,oak); pic(m,(-4.3,.0,5.0),3.4,4.2,'dayw.jpg',.95,trim,.06,.2); m.box((-4.3,-.08,5.0),(.12,.08,4.2),trim,.02); m.box((-4.3,-.08,5.0),(3.4,.08,.12),trim,.02); m.box((-4.3,-.2,2.7),(3.9,.5,.14),trim,.03)
    plant(m,(-5.3,-.35,2.77),.6,8,3); plush(m,(-3.3,-.3,2.77),.8,(250,150,180),'r')
    hx=[mat(f'hx{i}',c,emit=1.7,ecol=c,rough=.4) for i,c in enumerate([(255,70,170),(120,90,255),(40,190,255),(255,150,60)])]; q=.62
    for i,(a,b) in enumerate([(0,0),(1,0),(2,0),(0,1),(1,1),(3,0),(2,-1),(3,-1)]): X=-1.35+a*q*1.76+(b%2)*q*.88; Z=6.6+b*q*1.54; m.cyl((X,.0,Z),(X,-.12,Z),q*.93,hx[(a+b*2)%4],6) if 0 else m.add([(X,-.14,Z)]+[(X+q*.93*math.sin(k*math.pi/3),-.12,Z+q*.93*math.cos(k*math.pi/3)) for k in range(6)]+[(X+q*.93*math.sin(k*math.pi/3),0,Z+q*.93*math.cos(k*math.pi/3)) for k in range(6)],[(0,1+(k+1)%6,1+k) for k in range(6)]+[(1+k,1+(k+1)%6,7+(k+1)%6,7+k) for k in range(6)],hx[(a+b*2)%4],smooth=False)
    m.box((5.1,-.45,5.6),(3.6,.9,.12),oak,.03,scale=5); m.box((5.1,-.45,4.0),(3.6,.9,.12),oak,.03,scale=5)
    plush(m,(4.0,-.45,5.66),.95,(120,210,160),'b'); plush(m,(5.2,-.45,5.66),.8,(255,206,90),'c'); plush(m,(6.2,-.45,5.66),.95,(150,130,240),'r'); plush(m,(4.2,-.45,4.06),.75,(255,140,90),'c'); [m.box((5.1+i*.2,-.45,4.45),(.15,.6,.78+.08*(i%3)),[teal,pink,yellow,purple,red][i%5],.02) for i in range(7)]
    sofa=mat('sofan',(98,196,186),rough=.8,sheen=.5); m.box((0,-1.9,.75),(6.4,2.6,.9),sofa,.24,4); m.box((0,-.85,1.9),(6.4,.8,2.4),sofa,.3,5)
    for s in(-1,1): m.box((s*3.1,-1.9,1.2),(.85,2.7,1.7),sofa,.3,5); m.box((s*2.1,-1.55,1.85),(1.25,.45,1.25),[pink,yellow][s>0],.2,4,rot=(-14,s*8,0))
    m.lathe([(0,0),(3.5,0),(3.55,.06),(3.45,.1),(0,.1)],mat('rugw',(250,246,250),rough=.95,sheen=.8),48,M.Translation((0,-5.8,0))); m.lathe([(2.2,.101),(2.7,.108),(3.1,.101)],pink,48,M.Translation((0,-5.8,0)))
    m.sph((-5.6,-4.4,.85),1.25,mat('bean',(255,150,70),rough=.8,sheen=.4),24,(1,1,.75)); plant(m,(6.6,-1.4,0),1.5,11,5); m.obj('now',A,(0,0,0))
    light(A,0,'AREA',(-3.5,-10,8.0),560,(255,250,244),3.5,(0,-3,2)); light(A,0,'AREA',(5,-8,6),170,(255,206,220),3,(0,-3,2)); light(A,0,'AREA',(-4.3,-.6,5),130,(200,226,255),3.2,(0,-6,1),4); light(A,0,'AREA',(1,-.5,7.6),60,(255,110,200),4,(0,-4,2),1)
    # =============================================================== KITCHEN (today)
    cab=mat('cabm',(150,214,200),rough=.3,coat=.3); mb=mat('marble',tex='marble.jpg',rough=.12,coat=.4); tile=mat('tile',(250,248,244),rough=.2,coat=.4)
    m=shell(40,14,9,9.5,mat('wallk',(250,232,208),rough=.85),oak); m.box((0,-.9,1.5),(14,1.8,3),cab,.02); m.box((0,-.95,3.08),(14,2,.16),mb,.03,scale=4)
    for i in range(14):
        for j in range(4): m.box((-6.2+i*.95+(j%2)*.47,-.03,3.45+j*.46),(.91,.06,.42),tile,.02)
    for i in range(7):
        x=-5.4+i*1.8
        if i in(3,): continue
        m.box((x,-.65,7.2),(1.74,1.3,3.4),cab,.02); m.box((x,-1.32,7.2),(1.55,.06,3.15),cab,.04); m.box((x+.6,-1.42,5.95),(.07,.08,.5),gold,.02)
    m.box((0,-.5,5.95),(1.7,.9,.1),oak,.02,scale=5); plant(m,(0,-.5,6.0),.8,9,8); [m.cyl((x,-.9,3.16),(x,-.9,3.16+h),r,c,24) for x,h,r,c in((-4.4,.8,.32,pink),(-3.6,.6,.28,yellow),(3.3,.85,.34,teal),(4.2,.55,.3,red))]; plush(m,(-2.2,-.9,3.16),.8,(120,190,250),'b')
    for x in(-2.4,2.4): m.cyl((x,-4.6+2.6,9.4),(x,-4.6+2.6,7.9),.03,black); m.lathe([(.12,.7),(.6,.0),(.58,0),(.1,.66)],pink if x<0 else yellow,28,M.Translation((x,-2.0,7.2))); m.sph((x,-2.0,7.25),.2,mat('blb',(255,236,200),emit=5,ecol=(255,226,170)),12)
    m.obj('kitchen',K,(40,3.4,0)); i=MB(); i.box((0,0,1.4),(9,2.4,2.8),mat('isl',(255,150,120),rough=.35,coat=.3),.03); i.box((0,-.02,2.9),(9.4,2.9,.2),mb,.05,3,scale=5); i.obj('island',K,(40,-1.3,0))
    light(K,40,'AREA',(-3,-7,8.6),420,(255,250,244),3,(0,0,3)); light(K,40,'AREA',(4,-4,6.5),130,(255,212,170),2.5,(0,0,3)); light(K,40,'AREA',(0,1.5,9),150,(255,232,204),4,(0,1.6,3),1)
    # =============================================================== 90s BEDROOM
    mem=mat('mem',tex='mem.jpg',rough=.85); pan=mat('panel',tex='panel.jpg',rough=.35,coat=.2,bump=.3); car=mat('carpet',tex='carpet.jpg',rough=.97,sheen=.4)
    m=shell(80,15,15,9,mem,car,4.6,4.6,dark); m.box((0,-.05,1.5),(15,.12,3.0),pan,0,scale=3.2); m.box((0,-.12,3.05),(15,.24,.18),dark,.04,3)
    pic(m,(3.9,-.02,5.6),3.2,3.6,'sunw.jpg',1.1,dark,.06,.2); [m.box((3.9,-.26,4.0+i*.27),(3.3,.24,.03),cream,.008,rot=(-32,0,0)) for i in range(13)]; [m.box((3.9+s*1.2,-.28,5.6),(.05,.05,3.4),cream,0) for s in(-1,1)]
    pic(m,(-1.55,-.02,6.5),1.75,2.4,'po1.jpg',0,None,.03); pic(m,(.65,-.02,6.1),1.6,2.2,'po2.jpg',0,None,.03); pic(m,(-3.75,-.02,6.4),1.7,2.3,'po3.jpg',0,None,.03)
    # dresser + CRT + lava lamp + boombox
    m.box((-3.7,-1.0,1.35),(4.6,1.7,2.7),dark,.05,scale=4); [m.box((-3.7+s*1.12,-1.88,.55+k*.82),(2.1,.08,.7),pan,.03,scale=3) for s in(-1,1) for k in range(3)]; [m.sph((-3.7+s*1.12,-1.97,.55+k*.82),.09,gold,10) for s in(-1,1) for k in range(3)]
    tvc=mat('tvc',(58,56,62),rough=.45); m.box((-4.2,-1.05,4.0),(2.7,1.6,2.3),tvc,.16,4); m.box((-4.45,-1.86,4.05),(2.0,.1,1.75),black,.12,4); pic(m,(-4.45,-1.83,4.05),1.72,1.45,'crt.jpg',1.25,None,.1); [m.cyl((-3.18,-1.84,4.5-k*.42),(-3.18,-1.98,4.5-k*.42),.12,metal,14) for k in range(3)]; [m.cyl((-4.2,-1.0,5.1),(-4.2+s*.8,-1.0,6.2),.025,metal,8) for s in(-1,1)]
    m.lathe([(.0,0),(.26,0),(.14,.32),(.2,.36),(.0,.36)],metal,20,M.Translation((-2.3,-1.1,2.7))); m.lathe([(.19,.36),(.25,.7),(.1,1.35),(.13,1.38),(0,1.52)],mat('lava',(255,70,150),rough=.1,emit=1.3,ecol=(255,50,140)),20,M.Translation((-2.3,-1.1,2.7))); [m.sph((-2.3+x,-1.28,2.7+z),r,mat('lav2',(255,200,60),emit=2.2,ecol=(255,170,40)),10) for x,z,r in((.02,.62,.1),(-.04,.88,.08),(.03,1.1,.05))]
    # bed right with memphis blanket
    bl=mat('blan',tex='blan.jpg',rough=.95,sheen=.4); m.box((4.6,-3.0,.75),(4.0,5.4,.9),dark,.06,scale=4); m.box((4.6,-3.0,1.35),(3.9,5.3,.6),bl,.24,4,scale=3.4); m.box((4.6,-.7,2.0),(2.6,.8,1.0),cream,.28,5,rot=(-20,0,0)); m.box((4.6,-.2,2.2),(4.1,.3,3.0),dark,.08,scale=4)
    m.obj('ret',B,(80,0,0)); b=MB(); bx=0; b.box((0,0,.55),(1.9,.55,1.0),mat('boom',(50,50,58),rough=.4,coat=.2),.08,3); [b.cyl((s*.58,-.26,.5),(s*.58,-.33,.5),.32,metal,24) for s in(-1,1)]; [b.cyl((s*.58,-.32,.5),(s*.58,-.35,.5),.26,black,24) for s in(-1,1)]; b.box((0,-.3,.42),(.42,.06,.3),cream,.02); b.box((0,-.3,.85),(1.6,.05,.14),red,.02); b.tube(smoothpath([(-.8,0,1.0),(-.75,0,1.35),(.75,0,1.35),(.8,0,1.0)],8),[.04]*25,metal,8); W['boom']=b.obj('boom',B,(80+0,-.9,0)); 
    light(B,80,'AREA',(-3.5,-9.5,8.0),470,(255,240,216),3.4,(0,-4,2.5)); light(B,80,'AREA',(5,-7.5,5.5),190,(255,176,104),2.8,(0,-4,2.5)); light(B,80,'AREA',(3.9,-.7,5.6),230,(255,164,84),3,(-1,-6,1),3.4); light(B,80,'POINT',(-3.6,-2.6,4.4),46,(120,190,255),.6)
    # =============================================================== CLASSROOM
    lino=mat('lino',(206,190,160),rough=.3,coat=.2); wc=mat('wallc',(250,214,150),rough=.85)
    m=shell(120,18,17,10,wc,lino,sk=dark); 
    for i in range(-5,6): 
        for j in range(7): 
            if (i+j)%2: m.box((i*1.7,-j*1.7-.85,.003),(1.7,1.7,.01),mat('lino2',(150,176,160),rough=.3,coat=.2),0)
    pic(m,(0,-.02,5.35),9.4,4.5,'chalk.jpg',0,dark,.08,.2); m.box((0,-.3,2.95),(9.4,.36,.1),dark,.03); [m.box((x,-.32,3.05),(.42,.1,.1),c,.03) for x,c in((-2.2,white),(-1.6,yellow),(2.6,pink),(3.1,white))]; m.box((1.2,-.34,3.1),(.6,.24,.2),mat('eraserb',(60,60,70),rough=.9),.04)
    pic(m,(0,-.02,8.35),10.4,.76,'abc.jpg',0,None,.05); m.cyl((6.6,0,8.1),(6.6,-.2,8.1),.85,black,36); m.cyl((6.6,-.19,8.1),(6.6,-.23,8.1),.74,white,36); m.box((6.6,-.25,8.3),(.07,.03,.46),black,0); m.box((6.8,-.25,8.1),(.46,.03,.07),black,0); [m.box((6.6+.62*math.sin(k*math.pi/6),-.24,8.1+.62*math.cos(k*math.pi/6)),(.05,.02,.12),black,0,rot=(0,rad(0)+k*30,0)) for k in range(12)]
    pic(m,(-6.9,-.02,5.3),2.7,3.2,'cork.jpg',0,dark,.05,.12); [m.box((-6.9+x,-.1,5.3+z),(.7,.02,.85),c,0,rot=(0,a,0)) for x,z,c,a in((-.75,.8,cream,5),(.35,.9,pink,-6),(-.5,-.6,teal,-4),(.6,-.5,yellow,7))]; pic(m,(6.9,-.02,4.9),2.2,3.0,'po3.jpg',0,None,.04)
    def desk(mm,x,y,s=1.0):
        mm.box((x,y,2.9*s),(3.3*s,2.1*s,.16),mat('deskt',tex='desk.jpg',rough=.3,coat=.3),.05,3,scale=3.5); mm.box((x,y+.05,2.62*s),(2.9*s,1.7*s,.42*s),mat('dskb',(86,128,170),rough=.35,coat=.2),.05); [mm.cyl((x+a*1.3*s,y+b*.75*s,0),(x+a*1.3*s,y+b*.75*s,2.6*s),.07,metal,12) for a in(-1,1) for b in(-1,1)]
    for x,y in((-5.4,-3.0),(5.4,-3.0)): desk(m,x,y)
    m.obj('cls',D,(120,0,0)); light(D,120,'AREA',(-4.5,-10,9),620,(255,248,236),4,(0,-3,3)); light(D,120,'AREA',(6,-8,6.5),230,(255,206,150),3,(0,-3,3)); light(D,120,'AREA',(0,-3.5,9.7),200,(244,250,255),6,(0,-3.5,0),2)
    d=MB(); d.box((0,0,2.9),(5.2,2.7,.2),mat('deskt'),.06,3,scale=3.5); d.box((0,.1,2.6),(4.7,2.2,.42),mat('dskb'),.05); [d.cyl((a*2.2,b*1.0,0),(a*2.2,b*1.0,2.6),.09,metal,12) for a in(-1,1) for b in(-1,1)]; W['desk']=d.obj('desk',PR); W['desk2']=MB().box((0,0,2.86),(7.0,3.0,.28),dark,.05,3,scale=4).box((0,.2,1.4),(6.6,2.2,2.7),pan,.03,scale=3).obj('desk2',PR)
    # =============================================================== STAIRS
    ws=mat('walls',(236,196,140),rough=.85); m=MB(); m.box((0,-6,-.1),(18,16,.2),car,0,scale=4.6); m.box((0,8.5,7),(12,.2,18),ws,0)
    st=mat('stairw',tex='desk.jpg',rough=.35,coat=.25); 
    for i in range(12): m.box((0,.2+i*.95,.35+i*.72-.36*0),(6.6,1.05,.16),st,.04,2,scale=3); m.box((0,.72+i*.95-.05,.35+i*.72-.4),(6.5,.1,.72),cream,0)
    for s in(-1,1): m.box((s*3.5,4,6),(.2,18,14),ws,0); m.add([(s*3.38,-.4+a,b) for a,b in((0,0),(11.6,8.7),(11.6,9.5),(0,.85))],[(0,1,2,3) if s>0 else (3,2,1,0)],dark,smooth=False,scale=4); m.cyl((s*3.05,-.3,2.9),(s*3.05,11,11.4),.13,dark,14); m.box((s*3.05,-.35,1.5),(.34,.34,3.0),dark,.05); m.sph((s*3.05,-.35,3.15),.24,gold,16); [m.cyl((s*3.05,.6+k*.95,.4+k*.72),(s*3.05,.6+k*.95,3.6+k*.72),.05,cream,8) for k in range(10)]
    [pic(m,(x,8.4,z),1.7,2.2,t,0,dark,.05,.12) for x,z,t in((-2.0,8.6,'po1.jpg'),(1.9,8.9,'po2.jpg'))]; m.obj('st',E,(160,0,0)); 
    light(E,160,'AREA',(-3.2,-8,8.5),470,(255,244,226),3,(0,0,3)); light(E,160,'AREA',(4,-6,5),150,(255,190,120),2.6,(0,0,3)); light(E,160,'AREA',(0,6,12),200,(255,214,160),3,(0,3,3))
    # =============================================================== CHARACTERS
    c={}; W['c']=c
    c['kid']=Noob('kid',CH,(255,120,90),(70,90,200),.74,1.28); c['kid'].decal('d_bolt.png',1.5); c['k1']=Noob('k1',CH,(130,96,236),(40,44,60),.74,1.28); c['k2']=Noob('k2',CH,(40,190,190),(244,170,60),.74,1.28)
    c['hero']=Noob('hero',CH,(26,26,32),(60,96,160),1.0,1.12); c['hero'].decal('d_rad.png',1.6); c['b1']=Noob('b1',CH,(238,238,234),(104,150,200),1.0,1.12); c['b1'].decal('d_geo.png',1.65); c['b2']=Noob('b2',CH,(16,140,74),(222,206,176),1.0,1.12); c['b2'].decal('d_hoops.png',1.75)
    c['mini']=Noob('mini',CH,(18,96,190),(158,200,34),.205,1.5)
    # headphones (kid)
    h=MB(); hp=mat('hp',(250,250,252),rough=.25,coat=.5); h.tube(smoothpath([(-.72,.05,.62),(-.62,.05,1.18),(0,.05,1.42),(.62,.05,1.18),(.72,.05,.62)],8),[.07]*33,hp,12); [(h.cyl((s*.62,.05,.58),(s*.84,.05,.58),.27,hp,22),h.cyl((s*.84,.05,.58),(s*.88,.05,.58),.18,mat('hpg',(255,80,170),emit=1.6,ecol=(255,60,160)),20)) for s in(-1,1)]; c['kid'].hat(h.obj('hphones',CH))
    # curly mop (k1)
    h=MB(); hb=mat('hairb',(96,58,30),rough=.6); r=random.Random(4)
    for i in range(70):
        a=i*2.39996; u=(i+.5)/70; z=.92+.55*(1-u); R=.72*math.sqrt(min(1,u*1.25)); y=R*math.sin(a); 
        if y<-.40 and z<1.1: z=1.1
        h.sph((R*math.cos(a),y,z+r.uniform(-.03,.05)),r.uniform(.17,.23),hb,10)
    c['k1'].hat(h.obj('mop',CH))
    # beanie (k2)
    h=MB(); bn=mat('beanie',(255,206,70),rough=.9,sheen=.6); h.lathe([(.7,.86),(.735,.9),(.735,1.08),(.69,1.12)],mat('beanb',(255,120,60),rough=.9,sheen=.5),36); h.lathe([(.69,1.02),(.7,1.2),(.6,1.45),(.35,1.62),(0,1.68)],bn,36); h.sph((0,0,1.76),.17,mat('beanb'),14); c['k2'].hat(h.obj('beanie',CH))
    # frosted spikes (hero)
    h=MB(); hd=mat('haird',(70,42,24),rough=.5); hl=mat('hairl',(250,226,130),rough=.45); h.lathe([(.685,.84),(.70,1.0),(.6,1.2),(.36,1.32),(0,1.36)],hd,32); r=random.Random(2)
    for i in range(46):
        a=i*2.39996; u=(i+.5)/46; R=.62*math.sqrt(u); b=V((R*math.cos(a),R*math.sin(a),1.3-.42*u*u)); dr=V((b.x*.9,b.y*.8-.15,1.0-.25*u)).normalized(); L=r.uniform(.3,.42); L*=1.12; h.cyl(b-dr*.12,b+dr*L*.72,.20,hd,9,.088); h.cyl(b+dr*L*.64,b+dr*L*1.28,.098,hl,9,.014)
    c['hero'].hat(h.obj('spikes',CH))
    # 90s curtains (b1)
    h=MB(); hg=mat('hairg',(176,84,36),rough=.45,coat=.2); h.lathe([(.70,.72),(.73,.95),(.66,1.2),(.4,1.38),(0,1.42)],hg,32) if 0 else None
    for s in(-1,1):
        for k in range(7): a=k/6; x0=s*(.05+.05*a); y0=-.50+1.03*a; h.tube(smoothpath([(x0,y0*.6,1.36),(s*(.40+.05*math.sin(a*3)),y0*.98-.03*(1-a),1.40),(s*.73,y0*.92-.04*(1-a),1.08),(s*.78,y0*.72,.72),(s*.74,y0*.66,.52)],7),list(np.linspace(.10,.14,8))+list(np.linspace(.15,.14,12))+list(np.linspace(.15,.05,9)),hg,10,.9)
    h.lathe([(.66,.7),(.70,.95),(.62,1.18),(.38,1.33),(0,1.37)],hg,32,M.Translation((0,.10,0))); c['b1'].hat(h.obj('curt',CH))
    # neon backwards cap (b2)
    h=MB(); cp=mat('capn',(176,250,20),rough=.45,coat=.15); cb=mat('capb',(120,60,190),rough=.5); h.lathe([(.70,.80),(.725,.84),(.71,1.06),(.62,1.27),(.4,1.42),(.12,1.47),(0,1.47)],cp,40); h.sph((0,0,1.47),.07,cp,10)
    vs=[];n=16
    for i in range(n+1):
        a=rad(25+130*i/n)
        for R,z in((.70,.86),(1.25+.14*math.sin(a),.76),(1.25+.14*math.sin(a),.72),(.70,.81)): vs.append((R*math.cos(a)*(1 if R<1 else .8),R*math.sin(a),z))
    h.add(vs,[(4*i+j,4*i+4+j,4*i+4+(j+1)%4,4*i+(j+1)%4) for i in range(n) for j in range(4)],cb)
    P=[(.735*math.cos(rad(a)),.735*math.sin(rad(a)),.87) for a in range(225,316,6)]; h.tube(P,[.05]*len(P),cb,8,.5); P=[(.735*math.cos(rad(a)),.735*math.sin(rad(a)),.87+.24*math.sin(math.pi*(a-225)/90)) for a in range(225,316,6)]; h.tube(P,[.035]*len(P),cb,8)
    vs=[]; Q=[(a,.88+.24*math.sin(math.pi*(a-225)/90)) for a in range(225,316,6)]
    for a,zt in Q: vs+=[(.728*math.cos(rad(a)),.728*math.sin(rad(a)),.85),(.728*math.cos(rad(a)),.728*math.sin(rad(a)),zt)]
    h.add(vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(Q)-1)],mat('hairb'),uvs=[(0,0)]*len(vs)); c['b2'].hat(h.obj('cap',CH))
    # =============================================================== PROPS
    # stretchy squishy: dynamic box along X
    s_lab=mat('sticklab',tex='stick.jpg',rough=.35,coat=.25); s_y=mat('stick',(255,220,90),rough=.35,coat=.3)
    class Stretch:
        N=34
        def __init__(z):
            S_=section(.5,.5,.2); S_=S_/.5; z.S=S_; k=len(S_); fs=[];uv=[];mi=[]
            for i in range(z.N-1):
                for j in range(k):
                    j2=(j+1)%k; fs.append((i*k+j,(i+1)*k+j,(i+1)*k+j2,i*k+j2)); y=(S_[j]+S_[j2])/2; front=y[1]<-.9; mi.append(1 if front and 4<i<z.N-6 else 0); f=lambda a,b:((a-5)/(z.N-11),(S_[b][0]+1)/2); uv+= [f(i,j),f(i+1,j),f(i+1,j2),f(i,j2)]
            fs+=[tuple(range(k)),tuple((z.N-1)*k+j for j in range(k))[::-1]]; mi+=[0,0]; uv+=[(0,0)]*2*k
            me=bpy.data.meshes.new('stick'); me.from_pydata(np.zeros((z.N*k,3)).tolist(),[],fs); me.materials.append(s_y); me.materials.append(s_lab); me.polygons.foreach_set('material_index',mi); me.polygons.foreach_set('use_smooth',[True]*(len(fs)-2)+[False]*2); l=me.uv_layers.new(); l.data.foreach_set('uv',np.array(uv,np.float32).ravel()); z.o=link(bpy.data.objects.new('stick',me),PR)
        def set(z,L,h,thin,sag=0,wob=0):   # length, half-height, middle thinness 0..1
            k=len(z.S); vs=[]
            for i in range(z.N):
                u=i/(z.N-1); x=(u-.5)*L; e=min(1,min(u,1-u)*L/(.32*h)); r=h*(1-thin*math.sin(math.pi*u)**1.6)*(max(0,1-(1-e)**2)**.5*.75+.25)*(1+wob*math.sin(u*9)); zz=-sag*math.sin(math.pi*u)
                for a,b in z.S: vs.append((x,b*r*.8,a*r+zz))
            z.o.data.vertices.foreach_set('co',np.array(vs,np.float32).ravel()); z.o.data.update(); z.o.hide_render=False; return z.o
    W['stick']=Stretch()
    # dumplings + steamers
    bam=mat('bam',(222,176,110),rough=.55); bam2=mat('bam2',(180,126,66),rough=.6); m=MB(); m.lathe([(0,.06),(.78,.06),(.8,0),(.9,0),(.92,.08),(.92,.62),(.88,.68),(.82,.62),(.8,.16),(0,.16)],bam,40); [m.lathe([(.925,z),(.95,z+.04),(.925,z+.08)],bam2,40) for z in(.08,.5)]; W['steam']=[m.obj('steam0',PR)]; q=W['steam'][0].copy(); PR.objects.link(q); W['steam'].append(q); q=W['steam'][0].copy(); PR.objects.link(q); W['steam'].append(q)
    def dump(n,cc):
        m=MB(); mm=mat(f'du{cc}',cc,rough=.22,coat=.6); sg=56; prof=[(0,-.42),(.3,-.4),(.5,-.28),(.6,-.05),(.58,.16),(.44,.36),(.26,.5),(.14,.6),(.15,.68),(.0,.66)]; vs=[];fs=[];n_=len(prof)
        for i in range(sg):
            a=2*math.pi*i/sg
            for j,(r,z) in enumerate(prof): k=1+(.09*math.sin(a*9+j*.35)*max(0,(z+.05)/.6)); vs.append((r*k*math.cos(a),r*k*math.sin(a),z))
        for i in range(sg):
            for j in range(n_-1): p,q=i*n_,((i+1)%sg)*n_; fs.append((p+j,q+j,q+j+1,p+j+1))
        m.add(vs,fs,mm,uvs=[(0,0)]*len(vs)); [m.sph((s*.2,-.545,.05),.055,black,10) for s in(-1,1)]; m.tube([(-.09,-.585,-.07),(0,-.6,-.12),(.09,-.585,-.07)],[.022]*3,black,8); [m.sph((s*.33,-.48,-.05),.06,pink,8,(1,.4,.6)) for s in(-1,1)]; return m.obj(n,PR)
    W['dump']=[dump('du0',(255,150,50)),dump('du1',(110,220,110)),dump('du2',(255,140,190))]
    # alien with pop-out eyes
    ag=mat('alien',(90,240,50),rough=.25,coat=.5); m=MB(); m.sph((0,0,0),.8,ag,28,(1,.9,.92)); m.tube(smoothpath([(-.42,-.62,-.28),(0,-.74,-.42),(.42,-.62,-.28)],8),[.03]*17,black,8); [m.tube(smoothpath([(s*.2,0,.65),(s*.3,0,.95),(s*.46,0,1.1)],6),[.05]*13,ag,8) for s in(-1,1)]; [m.sph((s*.46,0,1.12),.12,pink,12) for s in(-1,1)]; m.box((0,.05,-.85),(.5,.42,.5),ag,.18,4); W['alien']=m.obj('alien',PR)
    e=MB(); e.sph((0,0,0),.3,white,20); e.sph((0,-.2,0),.15,black,14); e.sph((.05,-.33,.06),.035,white,8); W['aeye']=[e.obj('aeye0',PR)]; q=W['aeye'][0].copy(); PR.objects.link(q); W['aeye'].append(q); e=MB(); e.cyl((0,0,0),(0,-1,0),.11,pink,14); W['astk']=[e.obj('astk0',PR)]; q=W['astk'][0].copy(); PR.objects.link(q); W['astk'].append(q)
    # floor toys
    t=MB(); t.lathe([(0,0),(.32,.06),(.36,.4),(.2,1.1),(0,1.4)],mat('carr',(255,120,20),rough=.3,coat=.4),20); [t.tube([(0,0,0),(.12*math.cos(a),.12*math.sin(a),-.3),(.26*math.cos(a),.26*math.sin(a),-.5)],[.08,.07,.03],leaf,8) for a in(0,1.6,3.1,4.7)]; W['toys']=[t.obj('ty0',PR)]
    t=MB(); [t.sph((math.cos(i*2.4)*.34*math.sqrt(i/12),math.sin(i*2.4)*.34*math.sqrt(i/12),.22+.3*(1-i/12)),.2,purple,12) for i in range(13)]; W['toys'].append(t.obj('ty1',PR)); t=MB(); star(t,(0,0,0),.55,pink,.22); W['toys'].append(t.obj('ty2',PR)); t=MB(); t.box((0,0,.2),(1.3,.44,.36),mat('bun',(226,150,70),rough=.5),.17,4); t.cyl((-.78,0,.36),(.78,0,.36),.15,red,16); t.tube([(-.6+.1*i,.07*(-1)**i,.51) for i in range(13)],[.03]*13,yellow,8); W['toys'].append(t.obj('ty3',PR)); t=MB(); t.sph((0,0,.36),.38,mat('ball',(60,150,250),rough=.25,coat=.5),20); [t.sph((.36*math.cos(a)*math.cos(b),.36*math.sin(a)*math.cos(b),.36+.36*math.sin(b)),.09,mat('ball'),8) for a in np.linspace(0,5.6,9) for b in(-.5,.1,.7)]; W['toys'].append(t.obj('ty4',PR))
    # snow globe, candle, pencil cup, cassette
    g=MB(); g.lathe([(0,0),(1.02,0),(1.05,.1),(.92,.22),(.86,.42),(.9,.5),(.8,.56),(0,.56)],dark,40); g.lathe([(.905,.3),(.94,.34),(.9,.38)],gold,40); g.lathe([(.82,.56),(.6,.7),(.3,.78),(0,.8)],mat('snow',(244,246,252),rough=.9),32); [g.lathe([(.26-.06*k,.72+.2*k),(.02,1.02+.2*k)],mat('pinet',(40,130,70),rough=.7),12,M.Translation((x,.35,0))) for x in(-.48,.5) for k in range(3)]; W['globe']=g.obj('globe',PR)
    g=MB(); g.sph((0,0,0),.95,mat('glass',(225,240,255),rough=.02,coat=1,alpha=.13,spec=1),40); W['glass']=g.obj('glassb',PR); gm=mat('glass'); nt=gm.node_tree; lw=nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; pwn=nt.nodes.new('ShaderNodeMath'); pwn.operation='POWER'; pwn.inputs[1].default_value=3.2; ad=nt.nodes.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.75; ad.inputs[2].default_value=.05; nt.links.new(lw.outputs[1],pwn.inputs[0]); nt.links.new(pwn.outputs[0],ad.inputs[0]); nt.links.new(ad.outputs[0],nt.nodes['Principled BSDF'].inputs['Alpha'])
    g=MB(); hlm=mat('hl',(255,255,255),emit=.9,alpha=.38)
    for a0,a1,e0,e1 in((-56,-46,16,60),(-41,-37,26,56)):
        vs=[(.965*math.cos(rad(e))*math.sin(rad(a)),-.965*math.cos(rad(e))*math.cos(rad(a)),.965*math.sin(rad(e))) for a in np.linspace(a0,a1,7) for e in np.linspace(e0,e1,9)]; g.add(vs,[(i*9+j,(i+1)*9+j,(i+1)*9+j+1,i*9+j+1) for i in range(6) for j in range(8)],hlm,uvs=[(0,0)]*63)
    W['ghl']=g.obj('ghl',PR); g=MB(); r=random.Random(6)
    for i in range(46): a,b,rr=r.uniform(0,6.28),r.uniform(-.7,1),r.uniform(.3,.84); g.sph((rr*math.cos(a)*math.cos(b),rr*math.sin(a)*math.cos(b),rr*math.sin(b)),.022,mat('flk',(255,255,255),emit=.7),6)
    W['flk']=g.obj('flakes',PR)
    g=MB(); g.lathe([(0,.0),(.52,.0),(.54,.04),(.54,.62),(.5,.64),(.48,.5),(0,.48)],red,32); g.lathe([(.541,.18),(.546,.2),(.546,.42),(.541,.44)],cream,32); g.cyl((0,0,.48),(0,0,.6),.02,black,6); g.sph((0,0,.72),.075,mat('flame',(0,0,0),emit=1.0,ecol=(255,170,30),rough=1,spec=0),12,(1,1,1.9)); g.sph((0,-.046,.694),.041,mat('flamec',(0,0,0),emit=1.0,ecol=(255,226,110),rough=1,spec=0),12,(1,.8,1.7)); W['candle']=g.obj('candle',PR)
    pw=mat('pwood',(236,190,130),rough=.6); pr=[(0,.004),(.018,.022),(.02,.025),(.085,.10),(.09,.11),(.095,.112)]+[(u,.112) for u in np.linspace(.12,.84,16)]+[(.85,.112),(.852,.122),(.87,.122),(.872,.114),(.89,.114),(.892,.122),(.915,.122),(.917,.112),(.975,.112),(.99,.095),(1.0,.05)]
    pm=[black,pw,yellow,metal,pink]; sg_=lambda i:0 if i<1 else 1 if i<4 else 2 if i<22 else 3 if i<29 else 4
    def pencil(name,body=None): return Rod(name,PR,pr,sg_,[black,pw,body or yellow,metal,pink])
    W['pencil']=pencil('pencil',mat('pblue',(30,104,236),rough=.28,coat=.5)); W['pred']=pencil('pred',mat('pred',(230,30,44),rough=.28,coat=.5)); g=MB(); g.lathe([(0,0),(.44,0),(.46,.04),(.46,.95),(.42,.97),(.4,.9),(.4,.1),(0,.1)],teal,28); W['cup']=g.obj('cup',PR); W['cupp']=[pencil(f'cp{i}',b) for i,b in enumerate([yellow,red,mat('pblue',(40,110,230),rough=.3,coat=.4)])]
    g=MB(); g.box((0,0,.1),(1.5,.95,.2),mat('cass',(240,120,60),rough=.35,coat=.3),.05,3); g.box((0,0,.205),(1.25,.5,.02),cream,.01); [g.cyl((s*.3,0,.21),(s*.3,0,.235),.13,black,16) for s in(-1,1)]; W['cass']=g.obj('cass',PR)
    # eraser pieces with holes; crumbs
    er=mat('er',(250,110,140),rough=.7); hol=mat('hol',(92,28,44),rough=.95); W['er']=[]
    for i,(sx,sy) in enumerate(((1.05,1.15),(1.05,1.15),(.8,.75),(.75,.7))): g=MB(); g.box((0,0,.27),(sx,sy,.54),er,.09,3); W['er'].append(g.obj(f'er{i}',PR))
    g=MB(); g.lathe([(.0,.004),(.085,.004),(.12,.012),(.15,.004)],hol,14); W['hole']=[g.obj('hole0',PR)]
    for i in range(1,46): q=W['hole'][0].copy(); PR.objects.link(q); W['hole'].append(q)
    g=MB(); g.box((0,0,0),(.1,.08,.07),er,.02); W['crumb']=[g.obj('cr0',PR)]
    for i in range(1,40): q=W['crumb'][0].copy(); PR.objects.link(q); W['crumb'].append(q)
    # click pen: lower barrel, upper barrel + button, refill, spring
    pb=mat('penb',(30,120,240),rough=.2,coat=.6); pw2=mat('penw',(250,250,252),rough=.2,coat=.6); g=MB(); g.lathe([(0,0),(.05,0),(.07,.12),(.17,.5),(.2,.6),(.2,1.5),(.17,1.52),(.17,1.6),(0,1.6)],pw2,24); W['penlo']=g.obj('penlo',PR)
    g=MB(); g.lathe([(.17,0),(.2,.0),(.2,1.5),(.16,1.6),(.1,1.62),(0,1.62)],pb,24); g.box((0,-.26,1.05),(.12,.05,.95),metal,.02); g.box((0,-.21,1.5),(.12,.14,.08),metal,.02); W['penup']=g.obj('penup',PR); g=MB(); g.cyl((0,0,0),(0,0,.42),.09,red,18); W['penbt']=g.obj('penbt',PR); g=MB(); g.cyl((0,0,0),(0,0,1.9),.075,mat('refl',(20,40,140),rough=.2,coat=.5),14); W['refill']=g.obj('refill',PR)
    g=MB(); a=np.linspace(0,2*math.pi*8,170); g.tube(np.stack([.17*np.cos(a),.17*np.sin(a),a/a[-1]],1).tolist(),[.032]*170,metal,8); W['spring']=g.obj('spring',PR)
    # mechanical pencil + lead
    tl=mat('mpb',(0,176,160),rough=.2,coat=.6); g=MB(); g.lathe([(0,0),(.05,0),(.06,.18),(.16,.55),(.18,.6),(.18,2.3),(.15,2.34),(.15,2.5),(.12,2.52),(.12,2.66),(0,2.68)],tl,24); g.lathe([(0,-.001),(.052,-.001),(.064,.18),(.162,.55)],metal,24); g.lathe([(.152,2.34),(.156,2.5)],metal,20); g.cyl((0,0,2.6),(0,0,2.82),.115,white,16); g.box((0,-.22,1.95),(.1,.05,.8),metal,.02); W['mp']=g.obj('mp',PR); W['lead']=Rod('lead',PR,[(u,.036) for u in np.linspace(0,1,14)],lambda i:0,[mat('leadm',(46,46,54),rough=.3,metal=.4)],8); W['lead2']=Rod('lead2',PR,[(u,.036) for u in np.linspace(0,1,8)],lambda i:0,[mat('leadm')],8)
    # chewed pencil (hi-res rod with bite dents)
    rg=np.random.default_rng(5); Np=230; u=np.linspace(0,1,Np); base=np.full(Np,.15); base[u<.085]=np.interp(u[u<.085],[0,.02,.085],[.006,.03,.14]); base[u>.985]=.15*np.sqrt(np.clip(1-((u[u>.985]-.985)/.0152)**2,0,1))+.01; bl_=mat('chewb',(112,52,214),rough=.3,coat=.45)
    W['chewN']=Np; sg2=28; dent=np.ones((Np,sg2)); wood=np.zeros((Np,sg2),bool); aa=2*np.pi*np.arange(sg2)/sg2
    for k in range(64):
        c0=rg.uniform(.2,.74); a0=rg.uniform(0,2*np.pi); w=rg.uniform(.007,.012); aw=rg.uniform(.45,.8); d_=rg.uniform(.14,.34); G=np.exp(-((u[:,None]-c0)/w)**2)*np.exp(-(((aa-a0+np.pi)%(2*np.pi)-np.pi)/aw)**2); dent*=1-d_*G; wood|=(G>.62)&(d_>.2)
    sgm=lambda i:0 if u[i]<.02 else 1 if u[i]<.083 else 2 if u[i]<.80 else 3 if u[i]<.90 else 4
    R_=Rod('chew',PR,list(zip(u,base)),sgm,[black,pw,bl_,metal,pink],sg2); me=R_.o.data; mi=[]
    for i in range(Np-1):
        for j in range(sg2): mi.append(1 if wood[i,j] and .083<u[i]<.8 else sgm(i))
    mi+=[0,4]; me.polygons.foreach_set('material_index',mi); vs=np.zeros((Np,sg2,3)); L_=5.0
    vs[...,0]=(base[:,None]*dent)*np.cos(aa); vs[...,1]=(base[:,None]*dent)*np.sin(aa); vs[...,2]=u[:,None]*L_; me.vertices.foreach_set('co',vs.astype(np.float32).ravel()); me.update(); W['chew']=R_.o
    g=MB(); g.box((0,0,0),(.13,.05,.05),pw,.015); g.box((0,-.03,0),(.12,.012,.045),yellow,0); W['chip']=[g.obj('chip0',PR)]
    for i in range(1,24): q=W['chip'][0].copy(); PR.objects.link(q); W['chip'].append(q)
    # goo
    goo=mat('goo',(150,40,255),rough=.12,coat=.8); g=MB(); g.sph((0,0,0),1,goo,16); W['goo']=[g.obj('goo0',PR)]
    for i in range(1,150): q=W['goo'][0].copy(); PR.objects.link(q); W['goo'].append(q)
    W['sp']=[]; g=MB(); star(g,(0,0,0),1,mat('spk',(255,250,210),emit=9,ecol=(255,236,160)),.05); 
    for o in PR.objects: o.hide_render=True
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(T+'apartment.exr'); bg=nt.nodes['Background']; nt.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.55
    cd=bpy.data.cameras.new('cam'); W['camd']=cd; W['camo']=link(bpy.data.objects.new('cam',cd),sc.collection); sc.camera=W['camo']; cd.sensor_fit='VERTICAL'; cd.clip_start=.05; return W
