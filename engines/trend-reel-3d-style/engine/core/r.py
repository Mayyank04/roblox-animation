"""r.py outdir spec spp pct ; env PART i/n THREADS"""
import sys,os,time,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True); import d as S
out,spec=sys.argv[1:3]; spp=int(sys.argv[3]); pct=int(sys.argv[4]); os.makedirs(out,exist_ok=True); t0=time.time(); S.setup(); print('build',round(time.time()-t0,1),flush=True)
s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=False; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_quality=os.environ.get('DQ','BALANCED'); c.denoising_prefilter='FAST'; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=2; c.transmission_bounces=1; c.transparent_max_bounces=6; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4; c.use_light_tree=False; c.blur_glossy=1; s.render.use_persistent_data=True
if os.environ.get('THREADS'): s.render.threads_mode='FIXED'; s.render.threads=int(os.environ['THREADS'])
RX,RY=(int(x) for x in os.environ.get('RES','1080x1920').split('x')); s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage=RX,RY,pct; s.view_settings.view_transform='Khronos PBR Neutral'; s.view_settings.exposure=float(os.environ.get('EXP','0')); im=s.render.image_settings; im.file_format='PNG'; im.color_mode='RGB'; im.compression=30
if spec=='board': F=[int((a+.62*(b-a))*30) for a,b,*_ in S.SH]
elif spec=='board2': F=[int((a+u*(b-a))*30) for a,b,*_ in S.SH for u in(.12,.35,.9)]
elif spec[0]=='@': F=[int(x) for x in open(spec[1:]).read().split()]
elif '-' in spec: r,_,st=spec.partition(':'); a,b=r.split('-'); F=list(range(int(a),int(b)+1,int(st or 1)))
else: F=[int(x) for x in spec.split(',')]
n,m=map(int,os.environ.get('PART','0/1').split('/')); F=F[n::m]
for f in F:
    p=f'{out}/f{f:04d}.png'
    if os.environ.get('SKIP') and os.path.exists(p): continue
    t=time.time(); nm=S.frame(f); t1=time.time(); s.render.filepath=p+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p+'.tmp.png',p); print(f'F {f} {nm} {t1-t:.2f}+{time.time()-t1:.1f}',flush=True)
