"""after prev.sh: measures motion, flags odd jumps, and splits frames into native (work/order.txt) and smoothed in-betweens (work/mid.txt)
run with the Blender python; uses reel.N, CUTS, NATIVE (frame ranges with fast or thin action that must be rendered), CALM (share of quiet pairs to fill)"""
import bpy,sys,os; sys.path.insert(0,'.'); bpy.ops.wm.read_factory_settings(use_empty=True)
import numpy as np, reel as Q, d as S; N=Q.N
def px(f):
    im=bpy.data.images.load(os.path.abspath(f'work/pv/f{f:04d}.png')); a=np.empty(len(im.pixels),np.float32); im.pixels.foreach_get(a); a=a.reshape(im.size[1],im.size[0],-1)[...,:3]*255; bpy.data.images.remove(im); h,w=a.shape[0]//2*2,a.shape[1]//2*2; return a[:h,:w].reshape(h//2,2,w//2,2,3).mean((1,3))
I=[px(f) for f in range(0,N,2)]; d=np.array([np.abs(I[i+1]-I[i]).mean() for i in range(len(I)-1)])
for i in range(1,len(d)-1):
    if d[i]>9 and d[i]>1.9*max(d[i-1],d[i+1]) and min(abs((i+1)*2-c) for c in Q.CUTS)>2: print(f'LOOK: jump at frame {(i+1)*2} ({(i+1)*2/30:.2f}s) size {d[i]:.0f} - fine if it is a pop/snap you planned')
S.setup(); st=[]; cm=[]
for f in range(N):
    n=S.frame(f); st.append((n,tuple((k,c.fm.node_tree.nodes['TEX'].image.name) for k,c in S.W['c'].items() if not c.tor.hide_render),tuple(o.name for o in S.W['props'].objects if not o.hide_render))); cm.append(np.array(S.W['camo'].matrix_basis)[:3,3])
q=np.quantile(d,getattr(Q,'CALM',.5)); nat=[]
for f in range(1,N,2):
    if f+1>=N or st[f-1]!=st[f+1] or st[f]!=st[f-1] or d[f//2]>q or np.linalg.norm(cm[f+1]-cm[f-1])>.25 or any(a<=f<b for a,b in getattr(Q,'NATIVE',[])): nat.append(f)
if not os.path.exists('../assets/model/rife49.xml'): nat=list(range(1,N,2)); print('no smoothing model: every frame will be rendered')
mid=[f for f in range(1,N,2) if f not in nat]; open('work/order.txt','w').write(' '.join(map(str,list(range(0,N,2))+nat))); open('work/mid.txt','w').write(' '.join(map(str,mid))); print('render',(N+1)//2+len(nat),'smooth',len(mid))
