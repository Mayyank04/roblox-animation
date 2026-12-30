from kit import *
import random
def build():
    W={}; sc=bpy.context.scene
    def C(n): c=bpy.data.collections.new(n); sc.collection.children.link(c); W[n]=c; return c
    A,B,K,D,E,F,CH,PR=[C(n) for n in('hall','living','kitchen','chair','entry','arch','chars','props')]
    OX=dict(hall=0,living=40,kitchen=80,chair=120,entry=160,arch=200); W['OX']=OX
    white=mat('white',(232,230,226),rough=.38); trim=mat('trim',(240,239,236),rough=.3,coat=.2); floor=mat('floor',tex='floor.jpg',rough=.32,bump=.25); wall=mat('wall',tex='wall.jpg',rough=.85,bump=.2); wallw=mat('wallw',tex='wallw.jpg',rough=.85,bump=.15)
    metal=mat('metal',(190,190,195),metal=1,rough=.25); gold=mat('gold',(236,176,60),metal=1,rough=.22); black=mat('black',(20,20,22),rough=.35); red=mat('red',(204,20,30),rough=.32,coat=.3); green=mat('green',(18,104,54),rough=.5); fur=mat('fur',(246,246,248),rough=.95,sheen=.6)
    pine=mat('pine',(24,82,42),rough=.6); pine2=mat('pine2',(46,112,54),rough=.6); bulb=mat('bulb',(255,214,130),emit=26,ecol=(255,190,96)); bulbs2=[mat(f'cb{i}',c,emit=2.6) for i,c in enumerate([(255,60,50),(70,220,90),(70,140,255),(255,200,60)])]
    orn=[mat(f'orn{i}',c,metal=.75,rough=.14,coat=.5) for i,c in enumerate([(206,18,34),(238,176,52),(36,96,200),(230,230,236)])]
    wraps=[mat(f'w{i}',tex=f'w{i}.jpg',rough=.28,coat=.35) for i in range(1,6)]
    def shell(col,ox,w,d,h,wm,back=True,ceil=True):
        m=MB(); m.box((0,-d/2+3,-.1),(w+8,d+6,.2),floor,0,scale=5)
        if back: m.box((0,.1,h/2),(w,.2,h),wm,0,scale=6); m.box((0,-.05,.28),(w,.12,.56),trim,.03); m.box((0,-.1,h-.2),(w,.24,.4),trim,.08,3)
        for s in(-1,1): m.box((s*(w/2+.1),-d/2,h/2),(.2,d,h),wm,0,scale=6); m.box((s*(w/2-.05),-d/2,.28),(.12,d,.56),trim,.03)
        if ceil: m.box((0,-d/2,h+.1),(w+1,d,.2),white,0)
        return m
    def light(col,ox,kind,loc,e,c=(255,244,230),size=1.5,tgt=None,sy=None):
        l=bpy.data.lights.new('L',kind); l.energy=e; l.color=lin(c)[:3]
        if kind=='AREA': l.shape='RECTANGLE'; l.size=size; l.size_y=sy or size
        elif kind=='POINT': l.shadow_soft_size=size
        o=link(bpy.data.objects.new('L',l),col,(ox+loc[0],loc[1],loc[2])); o.visible_camera=False
        if tgt: o.rotation_euler=(V((ox+tgt[0],tgt[1],tgt[2]))-o.location).to_track_quat('-Z','Y').to_euler()
        return o
    def panel_door(m,w,h,mm,t=.16,x0=0):   # slab from x0 to x0+w, front face at y=0, panels raised frames
        m.box((x0+w/2,t/2,h/2),(w,t,h),mm,.02)
        for r,(z0,z1) in enumerate(((.55,2.5),(2.85,4.55),(4.9,h-.35))):
            for cx in(.29,.71):
                pw=w*.34; c=x0+w*cx; z=(z0+z1)/2; ph=z1-z0
                for y in(-.025,t+.025):
                    for a in((c,z0,pw,.09),(c,z1,pw,.09)): m.box((a[0],y,a[1]),(a[2]+.09,.05,a[3]),mm,.02)
                    for q in(-1,1): m.box((c+q*pw/2,y,z),(.09,.05,ph),mm,.02)
                    m.box((c,y,z),(pw-.3,.04,ph-.3),mm,.02)
    def knob(m,x,z,mm):
        for y,s in((-.0,-1),(.16,1)): m.cyl((x,y,z),(x,y+s*.05,z),.16,mm); m.cyl((x,y,z),(x,y+s*.2,z),.05,mm); m.sph((x,y+s*.27,z),.13,mm)
    def wreath(m,c,R,seed=1,y=0):
        r=random.Random(seed)
        for i in range(330):
            a=r.uniform(0,2*math.pi); b=r.uniform(0,2*math.pi); p=V((c[0]+math.cos(a)*(R+.12*math.cos(b)),c[1]-.12+.12*math.sin(b)*-1,c[2]+math.sin(a)*(R+.12*math.cos(b)))); d=V((math.cos(a)*math.cos(b)-.5*math.sin(a),-abs(math.sin(b))-.1,math.sin(a)*math.cos(b)+.5*math.cos(a))).normalized()*.26; n=d.cross(V((0,1,.3))).normalized()*.035
            m.add([p-n,p+n,p+d],[(0,1,2)],pine if i%2 else pine2,smooth=False)
        for i in range(12): a=i*math.pi/6; m.sph((c[0]+R*math.cos(a),c[1]-.24,c[2]+R*math.sin(a)),.07,orn[i%2],10)
        bow(m,(c[0],c[1]-.28,c[2]-R),.34,red)
    def bow(m,c,s,mm):
        for q in(-1,1):
            m.tube([(c[0],c[1],c[2])]+smoothpath([(c[0]+q*.1*s,c[1],c[2]),(c[0]+q*.9*s,c[1]-.1*s,c[2]+.55*s),(c[0]+q*1.15*s,c[1],c[2]),(c[0]+q*.8*s,c[1],c[2]-.25*s),(c[0]+q*.1*s,c[1],c[2])],6),[.12*s]+[.16*s]*25,mm,8,.35); m.tube(smoothpath([(c[0],c[1],c[2]),(c[0]+q*.35*s,c[1]-.05*s,c[2]-.6*s),(c[0]+q*.5*s,c[1],c[2]-1.1*s)],6),[.15*s]*13,mm,8,.3)
        m.sph(c,.2*s,mm,12)
    def garland(m,a,b,sag,n=60,seed=2):
        r=random.Random(seed); a,b=V(a),V(b)
        for i in range(n*7):
            u=r.random(); p=a.lerp(b,u)-V((0,0,sag*4*u*(1-u))); d=V((r.uniform(-1,1),-abs(r.uniform(0,1)),r.uniform(-1,1))).normalized()*.24; q=d.cross(V((0,1,.2))).normalized()*.03; m.add([p-q,p+q,p+d],[(0,1,2)],pine if i%2 else pine2,smooth=False)
        for i in range(n//4): u=(i+.5)/(n//4); p=a.lerp(b,u)-V((0,0,sag*4*u*(1-u))); m.sph((p.x,p.y-.14,p.z),.055,bulb,8)
    # ---- christmas tree (shared mesh)
    def tree():
        rng=np.random.default_rng(4); m=MB(); m.cyl((0,0,0),(0,0,1.2),.2,mat('bark',(74,48,30),rough=.9)); m.lathe([(.0,.0),(.9,.02),(.95,.12),(.6,.3),(0,.32)],red,28)
        m.lathe([(1.35,1.05),(.0,5.6)],mat('pinein',(8,30,16),rough=1),20); vs=[[],[]]; 
        Hh=5.6
        for i in range(1250):
            u=rng.random()**1.35; z=.95+u*(Hh-1.05); R=(1-u)**.86*2.05+.1; a=rng.uniform(0,2*np.pi); L=rng.uniform(.55,.95)*(.5+.5*(1-u)); r0=R-L*.75; dr=np.array([np.cos(a),np.sin(a),-.28+rng.uniform(-.1,.12)]); dr/=np.linalg.norm(dr); p0=np.array([np.cos(a)*r0,np.sin(a)*r0,z+.15]); sd=np.cross(dr,[0,0,1]); sd/=np.linalg.norm(sd); up=np.cross(sd,dr)
            for k in range(17):
                t=(k+.5)/17; p=p0+dr*L*t; b=rng.uniform(0,2*np.pi); dd=dr*.75+(sd*np.cos(b)+up*np.sin(b))*.8; ln=.19*(1.25-.6*t); w=np.cross(dd,[.3,.2,1]); w=w/np.linalg.norm(w)*.016; vs[i%2]+= [p-w,p+w,p+dd*ln]
        for q,mm in((0,pine),(1,pine2)): n=len(vs[q])//3; m.add(vs[q],[(3*j,3*j+1,3*j+2) for j in range(n)],mm,uvs=[(0,0)]*len(vs[q]),smooth=False)
        for i in range(74):
            u=((i+.5)/74)**1.15; z=1.05+u*(Hh-1.4); R=(1-u)**.86*2.05+.06; a=i*2.39996; m.sph((R*math.cos(a),R*math.sin(a),z),.15-.05*u,orn[i%4],14); m.cyl((R*math.cos(a),R*math.sin(a),z+.12-.04*u),(R*math.cos(a),R*math.sin(a),z+.2-.04*u),.035,gold,8)
        b=MB()
        for i in range(260): u=(i+.5)/260; u=u**1.25; z=1.0+u*(Hh-1.15); R=(1-u)**.86*2.05+.1; a=u**.8*2*math.pi*9; b.sph((R*math.cos(a),R*math.sin(a),z),.042,bulb,8)
        s=MB(); star(s,(0,0,Hh+.2),.5,mat('starm',(255,190,24),metal=.2,rough=.25,emit=.7,ecol=(255,170,20))); return m,b,s
    def star(m,c,r,mm):
        vs=[(0,-.16*r*2,0),(0,.16*r*2,0)]
        for i in range(10): a=math.pi/2+i*math.pi/5; q=r if i%2==0 else r*.46; vs.append((q*math.cos(a),0,q*math.sin(a)))
        fs=[]; 
        for i in range(10): j=(i+1)%10; fs+=[(0,2+j,2+i),(1,2+i,2+j)]
        m.add(vs,fs,mm,smooth=False,mx=M.Translation(c))
    W['star']=star
    tm,tb,ts=tree(); W['treeB']=[tm.obj('tree',B,(40,-1.7,0)),tb.obj('bulbs',B,(40,-1.7,0)),ts.obj('star',B,(40,-1.7,0))]
    for o in W['treeB']: q=o.copy(); F.objects.link(q); q.location=(200+2.5,4.6,0); q.scale=(.95,)*3
    # ---- gifts
    def gift(name,size,wi,rc=0,col=PR,bowk=1.0,loc=(0,0,0)):
        x,y,z=size; m=MB(); m.box((0,0,z/2),size,wraps[wi],.035,2,scale=1.5); rm=[mat('rib0',(252,250,244),rough=.25,coat=.4),mat('rib1',(236,180,50),rough=.22,metal=.5),mat('rib2',(206,20,34),rough=.25,coat=.4),mat('rib3',(20,120,62),rough=.25,coat=.4)][rc]; w=min(.2,min(x,y)*.2)
        m.box((0,0,z/2),(w,y+.03,z+.03),rm,.01); m.box((0,0,z/2),(x+.03,w,z+.03),rm,.01); s=.38*bowk
        for i in range(8): a=i*math.pi/4; m.tube(smoothpath([(0,0,z),(math.cos(a)*s*.7,math.sin(a)*s*.7,z+s*.62),(math.cos(a)*s*1.05,math.sin(a)*s*1.05,z+s*.25),(0,0,z+.02)],5),[.07*bowk]*16,rm,8,.35)
        m.sph((0,0,z+s*.35),.1*bowk,rm,10); return m.obj(name,col,loc)
    W['gift']=gift; r=random.Random(5)
    for i,(x,y,s,w,rc,ya) in enumerate([(-1.55,-2.6,(1.3,1.0,1.1),0,1,12),(1.5,-2.7,(1.2,1.2,.9),1,0,-15),(-.2,-3.1,(1.1,.9,.7),3,3,6),(-2.25,-1.6,(1.0,1.0,2.4),2,0,-6),(2.35,-1.7,(1.1,1.0,1.9),4,2,10),(.75,-2.4,(.9,.9,1.5),2,1,25),(-1.4,-2.5,(.8,.7,.6),4,2,30),(1.55,-2.7,(.75,.75,.6),3,3,-30)]): 
        o=gift(f'g{i}',s,w,rc,B,1,(40+x,y,(1.1 if i==6 else .9 if i==7 else 0))); o.rotation_euler.z=rad(ya)
    W['pile']=[bpy.data.objects[f'g{i}'] for i in range(8)]
    # ================= LIVING
    m=shell(B,40,15,16,9,wall); 
    m.box((0,-.02,4.2),(6.4,.1,6.2),mat('night',tex='night.jpg',rough=.6,emit=.9),0,scale=6.4)
    for x in(-3.2,0,3.2): m.box((x,-.12,4.2),(.18,.16,6.3),trim,.03)
    for z in(1.1,4.4,7.3): m.box((0,-.135,z),(6.52,.17,.18),trim,.03)
    cu=mat('curtain',tex='curtain.jpg',rough=.9,sheen=.4)
    for s in(-1,1):
        xs=np.linspace(2.35,4.3,70); vs=[];fs=[]
        for i,x in enumerate(xs): y=-.42-.13*math.sin(i*.95); vs+=[(s*x,y,.12),(s*x,y,8)]
        fs=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(69)]; m.add(vs,fs,cu,scale=3)
    m.cyl((-4.7,-.45,8.05),(4.7,-.45,8.05),.07,black); garland(m,(-4.4,-.6,8.05),(0,-.6,8.05),.5); garland(m,(0,-.6,8.05),(4.4,-.6,8.05),.5,seed=5)
    m.box((0,-5.6,.03),(8.6,6.2,.06),mat('rug',tex='rug.jpg',rough=.95,bump=.5,sheen=.3),.02,scale=2.6)
    so=mat('sofa',tex='sofa.jpg',rough=.95,sheen=.4,bump=.3); 
    for s,x in((-1,-5.0),(1,5.0)):
        m.box((x,-4.4,.85),(2.3,5.2,.9),so,.16,3,scale=2); m.box((x+s*.9,-4.4,1.9),(.8,5.2,2.2),so,.25,4,scale=2)
        for y in(-6.9,-1.9): m.box((x,y,1.25),(2.4,.7,1.5),so,.22,4,scale=2)
        m.box((x-s*.1,-5.4,1.9),(.5,1.5,1.4),mat('plaidc',tex='plaid.jpg',rough=.95,sheen=.4),.2,4,scale=1.6,rot=(0,s*-14,8)); m.box((x-s*.1,-3.4,1.9),(.5,1.4,1.3),mat('plaidgc',tex='plaidg.jpg',rough=.95,sheen=.4),.2,4,scale=1.6,rot=(0,s*-14,-8))
    m.obj('living',B,(40,0,0))
    W['LB']=[light(B,40,'POINT',(-1.9,-3.7,2.6),60,(255,176,92),.5),light(B,40,'POINT',(1.9,-3.7,3.6),60,(255,176,92),.5)]
    light(B,40,'AREA',(-3.5,-9.5,8.0),520,(255,246,236),3.5,(0,-4,2)); light(B,40,'AREA',(4.5,-8,6),170,(255,214,170),3,(0,-4,2)); light(B,40,'AREA',(0,-.8,8.4),130,(170,196,255),5,(0,-5,2),1)
    # ================= HALL
    m=MB(); w,h=3.5,6.7; m.box((0,-6,-.1),(16,26,.2),floor,0,scale=5)
    for s in(-1,1): m.box((s*(w/2+3),.12,8),(6,.24,16),wallw,0,scale=6); m.box((s*(w/2+.2),-.05,h/2+.05),(.42,.14,h+.1),trim,.03,3); m.box((s*(w/2+3.3),-.05,.28),(5.8,.12,.56),trim,.03)
    m.box((0,.12,h+4.6),(w,.24,9.2),wallw,0,scale=6); m.box((0,-.06,h+.22),(w+.95,.16,.44),trim,.04,3); m.box((0,-3,11),(14,7,.2),white,0)
    m.box((0,7.5,4.5),(14,.2,9),mat('bedwall',(70,92,132),rough=.8),0); m.box((-2.6,5.4,1.1),(3,3.6,1.2),mat('bedq',tex='plaidb.jpg',rough=.95,sheen=.4),.3,4,scale=2); m.box((-2.6,7.1,1.8),(3.2,.3,3.2),mat('dark',tex='dark.jpg',rough=.4),.06); m.box((-2.6,6.4,1.95),(2,1,.5),fur,.22,4); m.box((1.7,7.3,5),(1.6,.05,2.2),mat('poster',(230,80,50),rough=.6),0)
    m.box((-2.75,-.03,3.9),(.42,.06,.62),trim,.03); m.box((-2.75,-.08,3.92),(.12,.08,.2),trim,.02,rot=(18,0,0))
    garland(m,(-2.3,-.2,h+.5),(2.3,-.2,h+.5),.28,seed=8); m.obj('hall',A)
    for i in range(3): s=MB(); x=2.55; 
    s=MB(); st=mat('stockm',(196,20,32),rough=.9,sheen=.5); s.tube(smoothpath([(2.62,-.2,5.0),(2.62,-.2,4.3),(2.6,-.22,3.7),(2.25,-.25,3.45)],8),[.24]*17+[.25]*4+[.24,.2,.12,.04],st,14,.7); s.cyl((2.62,-.2,4.85),(2.62,-.2,5.2),.3,fur,18); s.obj('stock',A)
    d=MB(); panel_door(d,3.46,6.64,trim); knob(d,3.12,3.1,metal); wreath(d,(1.73,-.06,5.0),.55); W['doorA']=d.obj('doorA',A,(-1.73,.04,0))
    light(A,0,'AREA',(-2.5,-7.5,7.5),430,(255,247,238),3,(0,0,3)); light(A,0,'AREA',(3.2,-5,5),100,(255,206,150),2.5,(0,0,3)); light(A,0,'AREA',(1.5,3.5,8),160,(255,196,130),2,(0,3,0))
    # ================= KITCHEN
    m=shell(K,80,14,9,9.5,wallw); cab=mat('cab',(238,236,232),rough=.3,coat=.3); mb=mat('marble',tex='marble.jpg',rough=.12,coat=.4); drk=mat('drk',(48,52,58),rough=.4)
    m.box((0,-.9,1.5),(14,1.8,3),drk,.02); m.box((0,-.95,3.08),(14,2,.16),mb,.03,scale=4)
    for i in range(7):
        x=-5.4+i*1.8
        if i==4: continue
        m.box((x,-.65,7.2),(1.74,1.3,3.4),cab,.02); m.box((x,-1.32,7.2),(1.6,.06,3.2),cab,.03); m.box((x+.62,-1.4,5.95),(.06,.08,.5),metal,.02)
    m.box((1.8,-.8,6.6),(1.7,1.6,.5),metal,.04); m.box((1.8,-.5,8.2),(.9,.9,3),metal,.03)
    m.box((-3.2,-.35,4.4),(2.6,.6,.1),mat('dark'),.02)
    for i,x in enumerate((-4.1,-3.5,-2.9,-2.3)): m.cyl((x,-.4,4.46),(x,-.4,4.95),.2,[red,cab,green,cab][i])
    m.cyl((1.4,-.9,3.16),(1.4,-.9,3.9),.36,red,24); m.cyl((2.5,-.9,3.16),(2.5,-.9,3.65),.3,metal,24); garland(m,(-6,-1.5,5.5),(0,-1.5,5.5),.35,seed=3); garland(m,(0,-1.5,5.5),(6,-1.5,5.5),.35,seed=4)
    m.obj('kitchen',K,(80,3.4,0)); i=MB(); i.box((0,0,1.4),(9,2.4,2.8),mat('dark'),.02,scale=4); i.box((0,-.02,2.9),(9.4,2.9,.2),mb,.05,3,scale=5); i.obj('island',K,(80,-1.3,0))
    light(K,80,'AREA',(-3,-7,8.6),420,(255,248,240),3,(0,0,3)); light(K,80,'AREA',(4,-4,6.5),130,(255,206,150),2.5,(0,0,3)); light(K,80,'AREA',(0,1.5,9),150,(255,226,190),4,(0,1.6,3),1)
    # plate, cookies
    p=MB(); p.lathe([(0,.02),(.9,.02),(1.0,.05),(1.45,.2),(1.5,.24),(1.42,.23),(.98,.09),(0,.07)],mat('plate',(244,246,250),rough=.1,coat=.6),48); p.lathe([(1.2,.155),(1.36,.205)],mat('platb',(40,90,190),rough=.15,coat=.5),48); W['plate']=p.obj('plate',PR)
    ck=mat('cookie',tex='cookie.jpg',rough=.75,bump=.5); chp=mat('chip',(58,30,16),rough=.35); bn=mat('burnt',tex='burnt.jpg',rough=.9,bump=.6); r=random.Random(3)
    def cookie(kind,i):
        c=MB(); mm=ck if kind else bn; c.lathe([(0,0),(.36,0),(.44,.05),(.42,.12),(.3,.17),(0,.19)],mm,22)
        if kind:
            q=i%3
            if q==0: [c.sph((.27*math.cos(a)*r.uniform(.3,1),.27*math.sin(a)*r.uniform(.3,1),.17),.05,chp,8) for a in(0,1,2,3,4,5,5.7)]
            else:
                c.lathe([(.38,.12),(.36,.185),(.2,.215),(0,.22)],red if q==1 else mat('ice',(36,150,76),rough=.2,coat=.5),22); [c.sph((.22*math.cos(a),.22*math.sin(a),.215),.035,fur,8) for a in np.linspace(0,5.4,6)]; c.sph((0,0,.22),.04,gold,8)
        return c.obj(f'ck{kind}{i}',PR)
    W['ck']=[cookie(1,i) for i in range(9)]; W['bk']=[cookie(0,i) for i in range(7)]
    f=MB(); rng=np.random.default_rng(2); vs=[];n=26; sg=52
    for i in range(sg):
        a=2*math.pi*i/sg
        for j in range(n): u=j/(n-1); R=1.62*math.sin(u*math.pi/2); z=.75*math.cos(u*math.pi/2)**.8+.05; k=rng.uniform(-.055,.055); vs.append((R*math.cos(a)*(1+k),R*math.sin(a)*(1+k),z+rng.uniform(-.045,.045)))
    f.add(vs,[(i*n+j,((i+1)%sg)*n+j,((i+1)%sg)*n+j+1,i*n+j+1) for i in range(sg) for j in range(n-1)],mat('foil',(222,224,230),metal=1,rough=.16),uvs=[(0,0)]*len(vs),smooth=False); W['foil']=f.obj('foil',PR)
    # ================= CHAIR
    m=shell(D,120,13,11,9,mat('wallb',(58,76,104),rough=.8)); 
    for x in range(-6,7,2): m.box((x,-.04,1.9),(.14,.1,2.9),trim,.02)
    m.box((0,-.05,3.4),(13,.14,.2),trim,.03); m.box((0,-.02,1.9),(13,.06,2.9),trim,0); wreath(m,(0,-.05,6.9),.9,6); ch=mat('chairm',tex='chair.jpg',rough=.6,sheen=.2,bump=.3)
    m.box((0,-3.2,.03),(8,6,.06),mat('rug'),.02,scale=2.6)
    m.cyl((3.5,-1.2,0),(3.5,-1.2,.1),.6,gold); m.cyl((3.5,-1.2,.1),(3.5,-1.2,5.0),.06,gold); m.lathe([(.95,4.7),(.6,5.9)],mat('shade',(255,226,180),rough=.8,emit=2.4,ecol=(255,200,130)),28,M.Translation((3.5,-1.2,0)))
    m.box((-3.6,-1.3,1.3),(1.4,1.3,2.6),mat('dark'),.05); m.sph((-3.6,-1.3,2.95),.35,orn[0]); m.sph((-3.25,-1.55,2.85),.25,orn[1])
    c=MB(); c.box((0,-2.6,1.0),(2.7,2.6,1.1),ch,.25,4,scale=2); c.box((0,-1.5,2.9),(3.0,.9,4.0),ch,.38,5,scale=2,rot=(-9,0,0))
    for s in(-1,1): c.box((s*1.75,-2.5,1.45),(.85,2.9,2.1),ch,.34,5,scale=2)
    c.obj('achair',D,(120,0,0)); m.obj('chairroom',D,(120,0,0))
    light(D,120,'AREA',(-3.5,-8,7.5),330,(255,244,232),3,(0,-2,3)); light(D,120,'POINT',(3.2,-1.9,5.0),110,(255,186,110),.5); light(D,120,'AREA',(4,-6,4),60,(255,200,150),2,(0,-2,3))
    # ================= ENTRY
    m=MB(); w,h=3.9,7.0; m.box((0,-6,-.1),(18,14,.2),floor,0,scale=5); m.box((0,-2.4,.03),(4.6,2.6,.06),mat('mat',(120,30,34),rough=.95),.02)
    for s in(-1,1): m.box((s*(w/2+3),.12,8),(6,.24,16),wall,0,scale=6); m.box((s*(w/2+.22),-.05,h/2),(.46,.16,h+.1),trim,.03,3); m.box((s*(w/2+3.3),-.05,.28),(5.8,.12,.56),trim,.03)
    m.box((0,.12,h+4.5),(w,.24,9),wall,0,scale=6); m.box((0,-.06,h+.24),(w+1.05,.18,.48),trim,.04,3); garland(m,(-2.5,-.22,h+.55),(2.5,-.22,h+.55),.3,seed=9)
    snow=mat('snow',(238,242,250),rough=.9); m.box((0,14,-.05),(40,27.4,.2),snow,.05); m.box((0,27,9),(44,.2,20),mat('sky',tex='day.jpg',emit=1.0,rough=1),0,scale=40)
    for x,y,s in((-3.6,13,1.3),(3.9,11,1.1),(-1.9,20,1.6),(1.6,22,1.7),(6,18,1.5)):
        m.cyl((x,y,0),(x,y,1),.2*s,mat('bark'))
        for k in range(4): m.lathe([((1.5-k*.32)*s,(.8+k*.95)*s),((1.35-k*.32)*s,(1.0+k*.95)*s),(.05,(2.3+k*.95)*s)],pine if k%2 else snow,12,M.Translation((x,y,0)),True)
    m.box((2.9,-.1,5.6),(1.5,.1,.16),mat('dark'),.02); [m.cyl((x,-.1,5.55),(x,-.38,5.5),.05,metal) for x in(2.45,2.9,3.35)]; m.tube(smoothpath([(2.5,-.35,5.5),(2.45,-.4,4.4),(2.5,-.4,3.4)],8),[.12]+[.2]*8+[.24]*8,mat('plaidgc'),12,.5)
    m.obj('entry',E,(160,0,0)); d=MB(); dg=mat('fdoor',(150,22,30),rough=.3,coat=.4); panel_door(d,3.86,6.94,dg); knob(d,3.5,3.2,gold); wreath(d,(1.93,-.06,5.1),.72,3); W['doorE']=d.obj('doorE',E,(160-1.93,.04,0))
    light(E,160,'AREA',(-3,-8,8),420,(255,247,238),3,(0,0,3)); light(E,160,'AREA',(3.6,-5,5),110,(255,206,150),2.5,(0,0,3)); light(E,160,'AREA',(0,6,9.5),900,(226,236,255),5,(0,0,2))
    # ================= ARCH
    m=MB(); m.box((0,0,-.1),(22,24,.2),floor,0,scale=5); w=6.4; h=6.4
    for s in(-1,1): m.box((s*(w/2+3),.4,8),(6,.8,16),wall,0,scale=6); m.box((s*(w/2+3),-.05,.28),(6,.12,.56),trim,.03)
    vs=[];fs=[]; N=28
    for i in range(N+1): a=math.pi*i/N; x=-w/2*math.cos(a); z=h-1.7+1.7*math.sin(a); vs+=[(x,0,z),(x,0,16),(x,.8,z)]
    fs=[(3*i,3*i+3,3*i+4,3*i+1) for i in range(N)]+[(3*i,3*i+2,3*i+5,3*i+3) for i in range(N)]; m.add(vs,fs,wall,smooth=False,scale=6)
    m.box((0,7.6,4.5),(16,.2,9),wallw,0,scale=6); m.box((-2.6,7.48,4.4),(2.8,.06,3.4),mat('night'),0,scale=3); [m.box((-2.6,7.385,z),(3.12,.15,.16),trim,.02) for z in(2.7,4.4,6.1)]; [m.box((x,7.4,4.4),(.16,.14,3.5),trim,.02) for x in(-4.05,-2.6,-1.15)]
    m.box((-2.8,5.6,.85),(3.6,2,.9),so,.16,3,scale=2); m.box((-2.8,6.5,1.9),(3.6,.7,2),so,.22,4,scale=2); garland(m,(-3.1,-.12,5.3),(3.1,-.12,5.3),-1.35,seed=11); m.box((0,4.5,9.1),(16,7.2,.2),white,0)
    m.obj('arch',F,(200,0,0)); [gift(f'ag{i}',s,w_,rc,F,1,(200+x,y,0)) for i,(x,y,s,w_,rc) in enumerate([(.6,3.2,(1,.9,.9),0,1),(2.6,2.9,(1.1,1,.7),2,0)])]
    W['LF']=[light(F,200,'POINT',(.6,2.6,3),70,(255,176,92),.5)]; light(F,200,'AREA',(-3.2,-8,8),430,(255,246,236),3,(0,-1,3)); light(F,200,'AREA',(4,-5,5),110,(255,206,150),2.5,(0,-1,3)); light(F,200,'AREA',(0,4,8.8),260,(255,210,160),4,(0,4,0))
    # ================= CHARACTERS
    blue,lime=(18,96,190),(158,200,34); H0={}
    def santa(o):
        m=MB(); m.lathe([(.55,.98),(.74,1.0),(.8,1.1),(.74,1.22),(.6,1.24)],fur,28); m.tube(smoothpath([(0,0,1.05),(0,0,1.45),(.16,0,1.9),(.55,.02,2.05),(.86,.02,1.72)],8),list(np.linspace(.67,.1,33)),red,22); m.sph((.9,.02,1.62),.17,fur,14); o.hat(m.obj(o.n+'hat',CH))
    def antl(o):
        m=MB(); an=mat('antler',(120,74,40),rough=.6); m.tube(smoothpath([(-.72,0,.6),(-.66,0,1.1),(0,0,1.33),(.66,0,1.1),(.72,0,.6)],8),[.05]*33,red,10)
        for s in(-1,1): m.tube(smoothpath([(s*.36,0,1.2),(s*.46,0,1.55),(s*.4,0,1.9)],7),[.085]*8+[.075]*7,an,10); m.tube(smoothpath([(s*.45,0,1.5),(s*.64,0,1.6),(s*.7,0,1.8)],7),[.07]*15,an,10); m.tube([(s*.42,0,1.7),(s*.28,0,1.85)],[.06,.05],an,10); m.sph((s*.4,0,1.9),.075,an,10); m.sph((s*.7,0,1.8),.07,an,10)
        o.hat(m.obj(o.n+'ant',CH))
    def dadhair(o,c):
        m=MB(); hm=mat(f'hair{c}',c,rough=.6)
        for s in(-1,1):
            m.tube(smoothpath([(s*.02,-.7,.47),(s*.2,-.74,.47),(s*.4,-.68,.38),(s*.52,-.6,.42)],6),[.05]+[.1]*6+[.11]*6+[.085,.07,.055,.04,.03,.02],hm,12,.8)
            for k in range(7): a=rad(8+k*26); m.sph((s*.62*math.cos(a),.62*math.sin(a),.62+.05*(k%2)),.17,hm,12,(1,1,1.25))
        o.hat(m.obj(o.n+'hair',CH))
    c={}; c['kid']=Noob('kid',CH,blue,lime,.72,1.28); c['k1']=Noob('k1',CH,(214,34,36),(30,120,64),.72,1.28); c['k2']=Noob('k2',CH,(26,138,72),(196,30,36),.66,1.3); c['hero']=Noob('hero',CH,blue,lime,1.0,1.12); c['b1']=Noob('b1',CH,(214,34,36),(48,60,84),1.03,1.1); c['b2']=Noob('b2',CH,(26,138,72),(92,72,54),.97,1.12)
    pl=mat('plaidS',tex='plaid.jpg',rough=.5,coat=.05); jean=(44,66,112); c['dad']=Noob('dad',CH,pl,jean,1.1,1.1); c['old']=Noob('old',CH,mat('cardi',tex='plaidg.jpg',rough=.6),(96,82,70),1.06,1.1)
    for n in('k1','b1'): santa(c[n])
    for n in('k2','b2'): antl(c[n])
    dadhair(c['dad'],(92,56,28)); dadhair(c['old'],(232,232,236)); W['c']=c
    # glasses for old dad
    g=MB(); 
    for s in(-1,1): g.tube([(s*.3+.21*math.cos(a),-.7-.0*abs(s),.64+.2*math.sin(a)) for a in np.linspace(0,2*math.pi,25)],[.022]*25,gold,8,close=False); g.tube(smoothpath([(s*.5,-.68,.66),(s*.68,-.35,.66),(s*.68,.05,.64)],5),[.02]*11,gold,6)
    g.tube([(-.09,-.71,.66),(.09,-.71,.66)],[.02,.02],gold,6); c['old'].hat(g.obj('glasses',CH))
    # ================= PROPS
    sockm=mat('sockm',tex='sock.png',rough=.9,sheen=.5,bump=.3)
    s=MB()
    for x in(-.3,.3): s.tube(smoothpath([(x,0,.9),(x,0,.3),(x,-.02,-.35),(x,-.28,-.72),(x,-.75,-.78)],8),[.23]*24+[.24]*4+[.23,.21,.17,.11,.03],sockm,18,.85); s.cyl((x,0,.78),(x,0,1.04),.27,fur,20)
    W['socks']=s.obj('socks',PR); b=MB(); q=wraps[0]
    for a in(((0,0,.03),(1.9,1.4,.06)),((-.92,0,.5),(.06,1.4,1)),((.92,0,.5),(.06,1.4,1)),((0,-.67,.5),(1.9,.06,1)),((0,.67,.5),(1.9,.06,1))): b.box(a[0],a[1],q,.015,scale=1.5)
    for y in(-.71,): b.box((0,y,.5),(.24,.03,1),mat('rib1'),.01)
    W['box']=b.obj('box',PR); l=MB(); l.box((0,0,.12),(2.04,1.54,.24),q,.03,scale=1.5); l.box((0,0,.13),(.24,1.57,.25),mat('rib1'),.01); bow(l,(0,0,.38),.45,mat('rib1')); W['lid']=l.obj('lid',PR)
    W['big']=gift('big',(2.3,1.7,5.6),1,2,PR,1.9)
    W['tiny']=gift('tiny',(.62,.62,.5),0,1,PR,.7)
    g=[gift(f'fly{i}',s,w_,rc,PR) for i,(s,w_,rc) in enumerate([((.9,.9,.8),0,1),((1,.8,.7),4,2),((.9,.8,.9),2,0),((.8,.8,.8),3,3),((.7,.7,.7),1,0)])]; W['fly']=g
    cm=MB(); cb=mat('camb',(34,34,40),rough=.35,coat=.3); cm.box((0,0,0),(.62,1.3,.74),cb,.12,4); cm.cyl((0,-.6,.04),(0,-.98,.04),.3,cb,28); cm.cyl((0,-.96,.04),(0,-1.04,.04),.27,metal,28); cm.lathe([(.22,0),(.12,.05),(0,.06)],mat('lens',(16,12,60),rough=.05,coat=1),24,M.Translation((0,-1.045,.04))@M.Rotation(rad(90),4,'X')); cm.box((.52,.1,.05),(.06,1.0,.62),cb,.03); cm.cyl((.31,.3,.05),(.52,.3,.05),.06,metal); cm.box((-.0,.2,.42),(.3,.6,.12),metal,.04); W['cam']=cm.obj('camc',PR); q=MB(); q.sph((.2,-.68,.28),.05,mat('rec',(255,20,20),emit=30),10); W['rec']=q.obj('rec',PR)
    g=MB(); g.lathe([(0,0),(.26,0),(.3,.04),(.3,.62),(.27,.64),(.25,.6),(.25,.5),(0,.5)],mat('mug',(236,236,238),rough=.15,coat=.5),28); g.lathe([(.25,.52),(0,.52)],mat('coffee',(50,28,14),rough=.1),20); g.tube(smoothpath([(.28,0,.5),(.5,0,.45),(.5,0,.2),(.28,0,.14)],6),[.045]*19,mat('mug'),10); W['mug']=g.obj('mug',PR)
    def suit(n,cc):
        m=MB(); mm=mat(f'su{cc}',cc,rough=.4,coat=.2); m.box((0,0,1.35),(1.7,.85,2.3),mm,.18,4); [m.box((x,-.43,1.35),(.07,.05,1.9),mm,.02) for x in(-.55,-.28,0,.28,.55)]; [m.cyl((x,0,2.4),(x,0,3.2),.04,metal) for x in(-.35,.35)]; m.box((0,0,3.22),(.86,.14,.12),black,.04); [m.sph((x,y,.11),.11,black,12) for x in(-.65,.65) for y in(-.3,.3)]; return m.obj(n,PR)
    W['suit']=[suit('su0',(30,60,110)),suit('su1',(30,30,34))]
    def pack(n,cc): m=MB(); mm=mat(f'pk{cc}',cc,rough=.7); m.box((0,.85,1.05),(1.5,.75,1.8),mm,.26,5); m.box((0,1.25,.75),(1.1,.3,.9),mm,.12,4); [m.box((s*.62,-.53,1.15),(.24,.06,1.7),mm,.03) for s in(-1,1)]; [m.box((s*.62,.1,2.0),(.24,1.3,.07),mm,.03) for s in(-1,1)]; return m.obj(n,PR)
    W['pack']=[pack('pk0',(214,120,30)),pack('pk1',(60,60,70)),pack('pk2',(120,40,140))]
    s=MB(); star(s,(0,0,0),.62,mat('starm')); W['hstar']=s.obj('hstar',PR); 
    u=MB(); u.sph((0,0,0),1,mat('bub',(190,226,255),rough=.05,coat=1,alpha=.32),28); W['bub']=[u.obj('bub0',PR)]+[None]*3
    for i in range(1,4): o=W['bub'][0].copy(); PR.objects.link(o); W['bub'][i]=o
    # string lights wrapped round a seated dad
    L=MB(); pth=[]
    for i in range(170): t=i/169; a=t*2*math.pi*3.6; rr=(1.98,.98); e=4; cx=math.copysign(abs(math.cos(a))**(2/e),math.cos(a)); sy=math.copysign(abs(math.sin(a))**(2/e),math.sin(a)); pth.append((rr[0]*cx,rr[1]*sy,.35+1.35*t+.05*math.sin(a*3)))
    L.tube(pth,[.025]*170,green,6)
    for i in range(3,170,2): p=pth[i]; L.sph((p[0]*1.03,p[1]*1.04,p[2]),.075,bulbs2[(i//4)%4],10)
    W['strand']=L.obj('strand',PR)
    for o in PR.objects: o.hide_render=True
    # ---- world + camera
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(T+'apartment.exr'); bg=nt.nodes['Background']; nt.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.55; w.cycles.sampling_method='NONE' if hasattr(w,'cycles') and False else w.cycles.sampling_method
    cd=bpy.data.cameras.new('cam'); W['camd']=cd; W['camo']=link(bpy.data.objects.new('cam',cd),sc.collection); sc.camera=W['camo']; cd.sensor_fit='VERTICAL'; cd.clip_start=.05; return W
