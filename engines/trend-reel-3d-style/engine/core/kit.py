"""mesh builder, materials, bendy noob characters"""
import bpy, bmesh, math, numpy as np, os
from mathutils import Vector as V, Matrix as M, Euler, Quaternion
H=os.path.dirname(os.path.abspath(__file__)); T=H+'/tex/'; rad=math.radians
def lin(c): return tuple(((x/255)/12.92 if x/255<=.04045 else ((x/255+.055)/1.055)**2.4) for x in c)+(1,)
IM={}
def img(p):
    if p not in IM: IM[p]=bpy.data.images.load(p)
    return IM[p]
MT={}
def mat(n,c=(200,200,200),tex=None,rough=.5,coat=0,metal=0,emit=0,bump=0,alpha=None,spec=.5,sheen=0,ecol=None):
    if n in MT: return MT[n]
    m=bpy.data.materials.new(n); MT[n]=m; m.use_nodes=True; m.cycles.emission_sampling='NONE'; nt=m.node_tree; b=nt.nodes['Principled BSDF']; I=b.inputs
    I['Base Color'].default_value=lin(c); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.12; I['Specular IOR Level'].default_value=spec
    if sheen: I['Sheen Weight'].default_value=sheen
    if tex:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=img(tex if tex[0]=='/' else T+tex); t.name='TEX'; nt.links.new(t.outputs[0],I['Base Color'])
        if emit: nt.links.new(t.outputs[0],I['Emission Color']); I['Emission Strength'].default_value=emit
        if bump:
            g=nt.nodes.new('ShaderNodeBump'); g.inputs['Strength'].default_value=bump; g.inputs['Distance'].default_value=.02; nt.links.new(t.outputs[0],g.inputs['Height']); nt.links.new(g.outputs[0],I['Normal'])
    elif emit: I['Emission Color'].default_value=lin(ecol or c); I['Emission Strength'].default_value=emit
    if alpha is not None: I['Alpha'].default_value=alpha
    return m
class MB:
    """accumulates parts into one mesh object"""
    def __init__(s): s.v=[]; s.f=[]; s.uv=[]; s.mi=[]; s.sm=[]; s.ms=[]; s.n=0
    def add(s,vs,fs,m,uvs=None,smooth=True,mx=None,scale=1.0):
        vs=np.asarray(vs,float)
        if mx is not None: A=np.array(mx); vw=vs@A[:3,:3].T+A[:3,3]
        else: vw=vs
        if m not in s.ms: s.ms.append(m)
        k=s.ms.index(m)
        for i,f in enumerate(fs):
            P=vs[list(f)]
            if uvs is not None: s.uv.append([uvs[j] for j in f])
            else:
                nn=np.abs(np.cross(P[1]-P[0],P[2]-P[0])); a=int(nn.argmax()); ax=[(1,2),(0,2),(0,1)][a]; s.uv.append([(p[ax[0]]/scale,p[ax[1]]/scale) for p in P])
            s.f.append([j+s.n for j in f]); s.mi.append(k); s.sm.append(smooth if isinstance(smooth,bool) else smooth[i])
        s.v.append(vw); s.n+=len(vs); return s
    def box(s,c,size,m,bev=.03,seg=2,scale=1.0,rot=None):
        bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); 
        for v in bm.verts: v.co=V((v.co.x*size[0],v.co.y*size[1],v.co.z*size[2]))
        if bev: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bev,min(size)*.49),segments=seg,profile=.5,affect='EDGES')
        bm.verts.index_update(); bm.normal_update(); vs=[v.co[:] for v in bm.verts]; fs=[[v.index for v in f.verts] for f in bm.faces]; sm=[max(abs(x) for x in f.normal)<.999 for f in bm.faces]; bm.free()
        mx=M.Translation(c)@(Euler([rad(a) for a in rot]).to_matrix().to_4x4() if rot else M()); return s.add(vs,fs,m,None,sm,mx,scale)
    def lathe(s,prof,m,seg=32,mx=None,sharp=False):
        vs=[];fs=[];uv=[];n=len(prof)
        for i in range(seg+1):
            a=2*math.pi*i/seg
            for j,(r,z) in enumerate(prof): vs.append((r*math.cos(a),r*math.sin(a),z)); uv.append((i/seg*3,j/(n-1)))
        for i in range(seg):
            for j in range(n-1): fs.append((i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1))
        return s.add(vs,fs,m,uv,not sharp,mx)
    def cyl(s,a,b,r,m,seg=20,r2=None):
        a,b=V(a),V(b); L=(b-a).length; r2=r if r2 is None else r2; q=V((0,0,1)).rotation_difference(b-a).to_matrix().to_4x4(); e=min(r,.03,L*.3)
        return s.lathe([(0,0),(max(r-e,0),0),(r,e),(r2,L-e),(max(r2-e,0),L),(0,L)],m,seg,M.Translation(a)@q)
    def sph(s,c,r,m,seg=16,sq=(1,1,1),rot=None):
        P=[(r*math.sin(math.pi*j/(seg//2)),-r*math.cos(math.pi*j/(seg//2))) for j in range(seg//2+1)]
        return s.lathe(P,m,seg,M.Translation(c)@(Euler([rad(a) for a in rot]).to_matrix().to_4x4() if rot else M())@M.Diagonal((*sq,1)))
    def tube(s,path,radii,m,seg=12,flat=1.0,close=True):
        P=np.array(path,float); n=len(P); t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]+1e-9; u=np.cross(t[0],[0,0,1.]); u=u if np.linalg.norm(u)>.05 else np.cross(t[0],[1.,0,0]); vs=[]; fs=[]; uv=[]
        for i in range(n):
            u=u-t[i]*np.dot(u,t[i]); u/=np.linalg.norm(u); w=np.cross(t[i],u)
            for k in range(seg+1): a=2*math.pi*k/seg; vs.append(P[i]+radii[i]*(u*math.cos(a)+w*math.sin(a)*flat)); uv.append((k/seg,i/(n-1)*2))
        q=seg+1
        for i in range(n-1):
            for k in range(seg): fs.append((i*q+k,i*q+k+1,(i+1)*q+k+1,(i+1)*q+k))
        if close: fs.append(tuple(range(seg))[::-1]); fs.append(tuple((n-1)*q+k for k in range(seg)))
        return s.add(vs,fs,m,uv)
    def obj(s,name,col,loc=(0,0,0),parent=None):
        me=bpy.data.meshes.new(name); me.from_pydata(np.concatenate(s.v).tolist(),[],s.f); me.polygons.foreach_set('material_index',s.mi); me.polygons.foreach_set('use_smooth',s.sm)
        for m in s.ms: me.materials.append(m)
        l=me.uv_layers.new(); l.data.foreach_set('uv',np.array([c for f in s.uv for c in f],np.float32).ravel()); me.update(); return link(bpy.data.objects.new(name,me),col,loc,parent)
def link(o,col,loc=(0,0,0),parent=None):
    col.objects.link(o); o.location=loc
    if parent: o.parent=parent
    return o
def smoothpath(P,n=14):
    P=[V(p) for p in P]; Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(Q)-2):
        for k in range(n): t=k/n; a,b,c,d=Q[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return [tuple(p) for p in o+[P[-1]]]
# ---------------------------------------------------------------- limb: rounded-square block that bends smoothly
def section(w,d,r=.11):
    P=[]
    for cx,cy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for a in(-1,0,30,60,90,91):
            if a==-1: q=(cx*(w-r)+(r if a0 in(0,) else 0)*1,0)
        for a in(0,22,45,68,90): t=rad(a0+a); P.append((cx*(w-r)+r*math.cos(t),cy*(d-r)+r*math.sin(t)))
    o=[]; n=len(P)     # extra loops hugging each corner so the flat sides shade flat
    for i in range(n):
        o.append(P[i])
        if i%5==4: a,b=np.array(P[i]),np.array(P[(i+1)%n]); L=np.linalg.norm(b-a); e=min(.06,L*.3)/L; o+= [tuple(a+(b-a)*e),tuple(b-(b-a)*e)]
    return np.array(o)
class Limb:
    NP=26
    def __init__(s,name,col,m,w,d): 
        s.w,s.d=w,d; s.S=section(w,d); k=len(s.S); r=.11; q=s.q=s.NP+10; fs=[]
        for i in range(q-1):
            for j in range(k): fs.append((i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j))
        fs.append(tuple(range(k))[::-1]); fs.append(tuple((q-1)*k+j for j in range(k)))
        me=bpy.data.meshes.new(name); me.from_pydata(np.zeros((q*k,3)).tolist(),[],fs); me.materials.append(m); sm=[True]*(len(fs)-2)+[False]*2; me.polygons.foreach_set('use_smooth',sm); s.o=link(bpy.data.objects.new(name,me),col); s.r=r
        s.prof=[(0,.72),(0,.99)]+[(r*(1-math.cos(rad(a))),1-(1-math.sin(rad(a)))*r/w) for a in(35,60,90)]
    def set(s,S,E,Hd,x0):
        S,E,Hd=(np.array(v,float) for v in(S,E,Hd)); a=S+(E-S)*.42; b=E+(Hd-E)*.58; pts=[]
        pts=[S+(a-S)*u for u in np.linspace(0,1,8)[:-1]]+[(1-u)**2*a+2*u*(1-u)*E+u*u*b for u in np.linspace(0,1,15)]+[b+(Hd-b)*u for u in np.linspace(0,1,8)[1:]]
        P=np.array(pts); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); tot=L[-1]; ds=[p[0] for p in s.prof]+list(np.linspace(.15,tot-.15,s.NP))+[tot-p[0] for p in s.prof[::-1]]; sc=[p[1] for p in s.prof]+[1]*s.NP+[p[1] for p in s.prof[::-1]]
        C=np.stack([np.interp(ds,L,P[:,k]) for k in range(3)],1); tg=np.gradient(P,axis=0); Tn=np.stack([np.interp(ds,L,tg[:,k]) for k in range(3)],1); Tn/=np.linalg.norm(Tn,axis=1)[:,None]
        q=V((0,0,-1)).rotation_difference(V(Tn[0])); u=np.array(q@V(x0)); vs=[]
        for i in range(len(ds)):
            u=u-Tn[i]*np.dot(u,Tn[i]); u/=np.linalg.norm(u); w=np.cross(u,Tn[i]); vs.append(C[i]+sc[i]*(s.S[:,:1]*u+s.S[:,1:]*w))
        s.o.data.vertices.foreach_set('co',np.concatenate(vs).astype(np.float32).ravel()); s.o.data.update()
def ik(S,Tg,l1,l2,pole,mx=1.45):
    S,Tg,pole=V(S),V(Tg),V(pole); d=Tg-S; L=d.length
    k=min(max(1,L/(l1+l2)*1.002),mx); l1*=k; l2*=k
    if L>l1+l2: Tg=S+d*((l1+l2)*.999/L); d=Tg-S; L=d.length
    L=max(L,.35); a=(l1*l1-l2*l2+L*L)/(2*L); h=math.sqrt(max(l1*l1-a*a,0)); n=d.normalized(); p=pole-n*pole.dot(n)
    if p.length<1e-3: p=V((0,1,0))
    return S+n*a+p.normalized()*h,Tg
FACES={}
class Noob:
    def __init__(s,name,col,shirt,pants,scale=1.0,headk=1.12,extra=None):
        s.n=name; s.k=scale; s.root=link(bpy.data.objects.new(name,None),col); s.col=col
        skin=mat('skin',(250,206,18),rough=.3,coat=.25); s.hk=headk
        sh=shirt if isinstance(shirt,bpy.types.Material) else mat(f'sh{shirt}',shirt,rough=.34,coat=.2); pa=pants if isinstance(pants,bpy.types.Material) else mat(f'pa{pants}',pants,rough=.36,coat=.15)
        s.tor=MB().box((0,0,1),(2,1.02,2),sh,.13,4,scale=1.6).obj(name+'_t',col)
        s.arm={k:Limb(f'{name}_a{k}',col,skin,.47,.47) for k in 'AB'}; s.leg={k:Limb(f'{name}_l{k}',col,pa,.485,.49) for k in 'AB'}
        for l in[*s.arm.values(),*s.leg.values()]: l.o.parent=s.root
        # head: lathe with rounded ends; front half gets the face texture
        r,h,b=.66,1.24,.3; prof=[(0,0),(r-b-.06,.0),(r-b,.004)]+[(r-b+b*math.sin(rad(a)),b*.9-b*.9*math.cos(rad(a))) for a in(20,40,60,80,90)]+[(r,h*.5)]+[(r-b+b*math.cos(rad(a)),h-b*1.05+b*1.05*math.sin(rad(a))) for a in(0,15,30,45,60,75,90)]+[(r-b-.06,h),(0,h)]
        seg=64; vs=[];uv=[];n=len(prof)
        for i in range(seg+1):
            a=2*math.pi*i/seg
            for R,z in prof: x,y=R*math.cos(a),R*math.sin(a); vs.append((x,y,z)); uv.append((.5+x/(2*r*1.02),z/h))
        f1=[];f2=[]
        for i in range(seg):
            for j in range(n-1): (f1 if math.pi<2*math.pi*(i+.5)/seg<2*math.pi else f2).append((i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1))
        fm=mat('face_'+name,tex=H+'/faces/smile.png',rough=.3,coat=.25); m=MB(); m.add(vs,f1,fm,uv); m.add(vs,f2,skin,uv); s.head=m.obj(name+'_h',col); s.fm=fm
        # weld seam so the shading is continuous
        bm=bmesh.new(); bm.from_mesh(s.head.data); bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=1e-4); bm.to_mesh(s.head.data); bm.free()
        s.hats=[]; s.decs=[]; s.vis=True
    def hat(s,o): o.parent=s.head; s.hats.append(o); return o
    def decal(s,tex,sz=1.5,z=1.02):
        m=bpy.data.materials.new('dec_'+tex); m.use_nodes=True; m.cycles.emission_sampling='NONE'; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=img(T+tex); nt.links.new(t.outputs[0],b.inputs['Base Color']); nt.links.new(t.outputs[1],b.inputs['Alpha']); b.inputs['Roughness'].default_value=.4
        h=sz/2; o=MB().add([(-h,-.516,z-h),(h,-.516,z-h),(h,-.516,z+h),(-h,-.516,z+h)],[(0,1,2,3)],m,[(0,0),(1,0),(1,1),(0,1)],False).obj(s.n+'_dec',s.col); s.decs.append(o)
    def face(s,n):
        im=img(f'{H}/faces/{n}.png'); t=s.fm.node_tree.nodes['TEX']
        if t.image!=im: t.image=im
    def show(s,v):
        for o in[s.tor,s.head,*s.hats,*s.decs,*(l.o for l in[*s.arm.values(),*s.leg.values()])]: o.hide_render=not v
    def set(s,loc=(0,0,0),yaw=0,pel=(0,0,2),lean=(0,0,0),neck=(0,0,0),nk=0,sq=1.0,tsq=1.0,A=(1.6,0,2.05),B=(-1.6,0,2.05),pA=(.5,1,-.3),pB=(-.5,1,-.3),fA=(.52,0,0),fB=(-.52,0,0),kA=(.15,-1,0),kB=(-.15,-1,0),face=None,tilt=(0,0,0),wide=1.0):
        s.show(True); s.root.matrix_basis=M.Translation(loc)@Euler([rad(tilt[0]),rad(tilt[1]),rad(yaw+tilt[2])],'XYZ').to_matrix().to_4x4()@M.Scale(s.k,4)
        R=s.root.matrix_basis; Tm=M.Translation(pel)@Euler([rad(a) for a in lean]).to_matrix().to_4x4(); w=1/math.sqrt(tsq); s.tor.matrix_basis=R@Tm@M.Diagonal((w*wide,w,tsq,1)); s.TM=Tm
        for o in s.decs: o.matrix_basis=s.tor.matrix_basis
        q=s.hk; Hm=Tm@M.Translation((0,0,2*tsq-.05+nk))@Euler([rad(a) for a in neck]).to_matrix().to_4x4()@M.Diagonal((q/math.sqrt(sq),q/math.sqrt(sq),q*sq,1)); s.head.matrix_basis=R@Hm; s.HM=R@Hm
        for k,sg,Tg,pl in(('A',1,A,pA),('B',-1,B,pB)):
            S=Tm@V((sg*1.46*wide,0,1.5*tsq)); E,Tg2=ik(S,Tg,.98,.98,pl); d=(E-S).normalized(); s.arm[k].set(S-d*.46,E,Tg2,(1,0,0))
        for k,sg,Tg,pl in(('A',1,fA,kA),('B',-1,fB,kB)):
            S=Tm@V((sg*.5,0,.0)); E,Tg2=ik(S,Tg,1.0,1.0,pl); d=(E-S).normalized(); s.leg[k].set(S-d*.3,E,Tg2,(1,0,0))
        if face: s.face(face)
    def w(s,p): return s.root.matrix_basis@V(p)

class Rod:
    """dynamic round rod following a path; profile = [(u 0..1, radius)], mats by segment"""
    def __init__(s,name,col,prof,segm,mats,seg=14):
        s.prof=np.array([p for p in prof],float); s.k=seg; n=len(prof); fs=[]; mi=[]
        for i in range(n-1):
            for j in range(seg): fs.append((i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j)); mi.append(segm(i))
        fs.append(tuple(range(seg))[::-1]); fs.append(tuple((n-1)*seg+j for j in range(seg))); mi+=[segm(0),segm(n-2)]
        me=bpy.data.meshes.new(name); me.from_pydata(np.zeros((n*seg,3)).tolist(),[],fs); [me.materials.append(m) for m in mats]; me.polygons.foreach_set('material_index',mi); me.polygons.foreach_set('use_smooth',[True]*(len(fs)-2)+[False]*2); s.o=link(bpy.data.objects.new(name,me),col)
    def set(s,path,rs=1.0):
        P=np.array(path,float); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); u=s.prof[:,0]*L[-1]; C=np.stack([np.interp(u,L,P[:,k]) for k in range(3)],1); g=np.gradient(P,axis=0); T_=np.stack([np.interp(u,L,g[:,k]) for k in range(3)],1); T_/=np.linalg.norm(T_,axis=1)[:,None]+1e-9
        q=np.cross(T_[0],[0,1.,0]); q=q if np.linalg.norm(q)>.05 else np.array([1.,0,0]); a=2*np.pi*np.arange(s.k)/s.k; vs=[]
        for i in range(len(u)): q=q-T_[i]*np.dot(q,T_[i]); q/=np.linalg.norm(q); w=np.cross(T_[i],q); r=s.prof[i,1]*(rs if np.isscalar(rs) else rs[i]); vs.append(C[i]+r*(np.cos(a)[:,None]*q+np.sin(a)[:,None]*w))
        s.o.data.vertices.foreach_set('co',np.concatenate(vs).astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=False
