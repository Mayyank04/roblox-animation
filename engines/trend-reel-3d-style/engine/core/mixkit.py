"""mixkit.py: music and sound-effect placement, ducking, loudness (import * from mix.py)"""
import numpy as np, soundfile as sf, subprocess, os
from reel import N as FRAMES
SR=48000; D=FRAMES/30; N=int(round(D*SR)); mus=np.zeros((N+SR*3,2)); fx=np.zeros((N+SR*3,2)); os.makedirs('work',exist_ok=True)
BRIGHT='highpass=f=60,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3'
SMOOTH='highpass=f=50,equalizer=f=1100:t=q:w=1:g=3,equalizer=f=4000:t=q:w=1:g=2.5,acompressor=threshold=-22dB:ratio=3:attack=8:release=140:makeup=4,aecho=.8:.5:70:.18'
SAD='rubberband=tempo=.78:pitch=.72,lowpass=f=950,aecho=.7:.6:110|190:.35|.25'   # turns any happy tune into its sad ghost
def ff(src,flt,ss=0,dur=None,out='work/_m.wav'):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss)]+(['-t',str(dur)] if dur else [])+['-i',src,'-af',flt+',aresample=48000','-ac','2',out],check=True); return sf.read(out)[0]
def nz(x,db): return x*10**(db/20)/(np.sqrt((x**2).mean())+1e-9)
def fade(x,a=.01,b=.03):
    n,m=int(a*SR),int(b*SR); x=x.copy()
    if n: x[:n]*=np.linspace(0,1,n)[:,None]
    if m: x[-m:]*=np.linspace(1,0,m)[:,None]
    return x
def put(buf,x,t,g=0): i=int(t*SR); x=x[:len(buf)-i]; buf[i:i+len(x)]+=x*10**(g/20)
def music(name,t0,t1,ss,db=-17.5,flt=BRIGHT,fin=.005,fout=.03,speed=1.0):   # play track from ss seconds between reel times t0 and t1; speed = tempo factor already in flt
    x=nz(ff(f'../music/{name}.mp3',flt,ss,(t1-t0)*speed+.2),db)[:int((t1-t0)*SR)]; put(mus,fade(x,fin,fout),t0)
C={}; LIFT=[]   # LIFT=[(t0,t1,dB)] raises quiet passages of effects
def S(name,t,g=0,dur=None,ss=0,pitch=None,out=.05):   # leading silence is cut, peak set to -6 dB, so t is the moment you hear it
    g+=next((b for u,v,b in LIFT if u<=t<v),0); p=next((q for q in(f'sfx/{name}.wav',f'sfx/{name}.mp3',f'../sfx/{name}.mp3',f'../sfx/{name}.wav',f'../sfx/lib/{name}.wav') if os.path.exists(q)),None); assert p,f'no sound called {name}'; key=(p,pitch)
    if key not in C:
        x=ff(p,f'rubberband=pitch={pitch}' if pitch else 'anull',out='work/_s.wav'); i=np.argmax(np.abs(x).max(1)>.02*np.abs(x).max()); x=x[i:]; C[key]=x/np.abs(x).max()*.5
    x=C[key][int(ss*SR):]; x=x[:int(dur*SR)] if dur else x; put(fx,fade(x,.003,min(out,len(x)/SR*.4)),t,g)
def _out(x,name,I,tail):
    x=x[:N].copy(); m=int(tail*SR); x[-m:]*=np.linspace(1,0,m)[:,None]; sf.write('work/_r.wav',x/max(1,np.abs(x).max()/.98),SR,subtype='FLOAT')
    subprocess.run(f'ffmpeg -v error -y -i work/_r.wav -af "acompressor=threshold=-14dB:ratio=2.5:attack=5:release=90,loudnorm=I={I}:TP=-1.5:LRA=11,apad" -t {D:.4f} -ar 48000 work/{name}.wav && ffmpeg -hide_banner -i work/{name}.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2',shell=True)
def finish(duck=.36,tail=.03):   # ducks music under effects; writes work/mix.wav (-14 LUFS) and work/mix_sfx.wav (effects only, -17)
    env=np.sqrt(np.convolve((fx**2).mean(1),np.ones(2400)/2400,'same')); dk=1-duck*np.clip(env/.12,0,1); dk=np.convolve(dk,np.ones(4800)/4800,'same')[:,None]
    r=lambda x,i:round(float(20*np.log10(np.sqrt((x[int(i*SR):int(min(D,i+1)*SR)]**2).mean())+1e-6)),1); k=range(int(np.ceil(D))); print('music dB/s',[r(mus*dk,i) for i in k]); print('fx    dB/s',[r(fx*.8,i) for i in k])
    _out(mus*dk+fx*.8,'mix',-14,tail); _out(fx*.8,'mix_sfx',-17,tail)
