import numpy as np, soundfile as sf, subprocess, os
SR=48000; D=907/30; N=int(round(D*SR)); mus=np.zeros((N+SR*3,2)); fx=np.zeros((N+SR*3,2)); G='../sfx/'
def ff(src,flt,ss=0,dur=None,out='work/_m.wav'):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss)]+(['-t',str(dur)] if dur else [])+['-i',src,'-af',flt+',aresample=48000','-ac','2',out],check=True); return sf.read(out)[0]
def nz(x,db): return x*10**(db/20)/(np.sqrt((x**2).mean())+1e-9)
def fade(x,a=.01,b=.03):
    n,m=int(a*SR),int(b*SR); x=x.copy()
    if n: x[:n]*=np.linspace(0,1,n)[:,None]
    if m: x[-m:]*=np.linspace(1,0,m)[:,None]
    return x
def put(buf,x,t,g=0): i=int(t*SR); x=x[:len(buf)-i]; buf[i:i+len(x)]+=x*10**(g/20)
GS='../music/Happy Happy Game Show.mp3'; SL='../music/Smooth Lovin.mp3'
eq='highpass=f=60,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3'; sx='highpass=f=50,equalizer=f=1100:t=q:w=1:g=3,equalizer=f=4000:t=q:w=1:g=2.5,acompressor=threshold=-22dB:ratio=3:attack=8:release=140:makeup=4'
put(mus,fade(nz(ff(GS,eq,.04,4.5),-18),.003,.42),0)
put(mus,fade(nz(ff(SL,sx+',aecho=.8:.5:70:.18',82.36,22.45),-16.5)[:int(22.22*SR)],.004,.012),4.6)       # the 90s: slow sax
put(mus,fade(nz(ff(GS,eq,.04,1.3),-18)[:int(1.10*SR)],.004,.02),26.95)                                       # back to today
put(mus,fade(nz(ff(SL,sx+',aecho=.8:.5:70:.18',82.36,2.2),-17),.05,.35)[:int(1.75*SR)],28.50)               # bliss
C={}
LIFT=[(3.28,4.0,5),(4.58,6.5,4),(6.55,9.55,3.5),(9.6,11.2,3.5),(13.35,15.3,3),(20.7,22.4,7),(23.0,25.0,5)]
def S(name,t,g=0,dur=None,ss=0,pitch=None,out=.05):
    g+=next((b for u,v,b in LIFT if u<=t<v),0)
    p=next(q for q in(f'sfx/{name}.wav',f'{G}{name}.mp3',f'{G}{name}.wav',f'{G}lib/{name}.wav') if os.path.exists(q)); key=(p,pitch)
    if key not in C:
        x=ff(p,f'rubberband=pitch={pitch}' if pitch else 'anull',out='work/_s.wav'); i=np.argmax(np.abs(x).max(1)>.02*np.abs(x).max()); x=x[i:]; C[key]=x/np.abs(x).max()*.5
    x=C[key][int(ss*SR):]; x=x[:int(dur*SR)] if dur else x; put(fx,fade(x,.003,min(out,len(x)/SR*.4)),t,g)
T=[c/30 for c in(0,50,99,138,197,288,336,400,462,531,616,692,751,805,907)]
# 0 stretch stick
S('Bouncy Cartoon Pop',.02,-2); S('stretch2',.16,1,.80); S('stretch1',.70,-3,.50); S('Quick Whip Snap',1.30,1); S('Cartoon Spring Boing',1.37,-3,.5)
# 1 dumpling squeezes
a=T[1]; S('Fast Air Whoosh',a-.05,-9,.4); [S('squelch',a+q-.04,0,.42,s,p) for q,s,p in((.34,0,1.25),(.80,.28,1.4),(1.22,.06,1.1))]; S('Soft Bubble Pop',a+.03,-4); S('Magic Sparkle Chime',a+.82,-11,.6)
# 2 alien eyes
a=T[2]; [(S('Single Bubble Pop',a+q-.01,1,None,0,p),S('Cartoon Squeak',a+q+.02,-5,.3,0,p)) for q,p in((.18,1.0),(.60,1.2),(.98,1.45))]; S('Sci-Fi Rising Whoosh',4.05,-9,.55); S('Fairy Dust Sparkle',4.42,-7,1.0)
# 3 winks
a=T[3]; [S('Hollow Water Pop' if i%2 else 'Water Drop Pop',a+q,-1,None,0,p) for i,(q,p) in enumerate(((.02,1),(.56,1.15),(1.00,1),(1.40,1.15),(1.72,1.0)))]; S('clock',a+.1,-13,1.8)
# 4 globe hops
a=T[4]; H=[0,.50,.95,1.36,1.72,2.02,2.28,2.50,2.70,2.87]
for i,q in enumerate(H): S('Snappy Wood Tap',a+q,-1,.25,0,1.0 if i%2 else .84); S('Crisp Bell Ding',a+q+.01,-15,.3)
S('wobble2',a+1.72,-7); S('wobble2',a+2.32,-6,.62,0,1.2)
# 5 stabbing, 6 close stabbing + split
a=T[5]; [(S('Snappy Wood Tap',a+.10+.17*i,-4,.16,0,.7),S('crunch',a+.10+.17*i,-7,.16,0,1.3)) for i in range(9)]
a=T[6]; [(S('Heavy Punch Impact',a+q,-8,.2),S('crunch',a+q,-2,.22,0,1.15)) for q in(.18,.55,.88,1.14,1.35,1.52)]; S('Heavy Impact Slam',a+1.72,1,.6); S('Paper Rip',a+1.72,-2,.5); S('Cinematic Sub Boom',a+1.72,-6,.6)
# 7 pen clicks
a=T[7]; S('Soft Air Swish',a,-10); [S('pen1',a+q-.02,3,None,.40,1+.02*i) for i,q in enumerate((.30,.66,.98,1.24,1.44,1.60,1.74,1.86,1.96))]; S('riser',a+1.45,-13,.6)
# 8 spring
a=T[8]; S('Fast Ratchet Clicks',a+.08,-8,.55); S('Quick Cork Pop',a+.69,0); S('stretch1',a+.84,-7,.32); S('boing',a+1.17,3,.50); S('Fast Air Whoosh',a+1.40,-9,.3); S('Punchy Slap Smack',a+1.73,1); S('twang',a+1.76,1); S('Cartoon Squeak',a+1.95,-7,None,0,.8)
# 9 rubber pencil: a whoosh on every half swing, deeper as it bends more
a=T[9]; [S('Soft Air Swish',a+i/4.3,-9+min(5,i*.5),.24,0,1.1 if i%2 else .92) for i in range(12)]; S('jelly',a+.15,-7,1.1); S('jelly',a+1.3,-3,1.45,0,.82); S('Digital Liquid Bloop',a+1.22,-6)
# 10 lead
a=T[10]; [S('Crisp Mouse Click',a+.25+.115*i,-1,None,0,1+.035*i) for i in range(14)]; S('Magical Sparkle Chime',a+1.05,-11,.8); S('woodsnap',a+1.955,4,.30); S('Glass Shatter Debris',a+2.02,-14,.4); S('gasp',a+1.98,-9,.55,.12,1.2)
# 11 corn cob, 12 trophy
a=T[11]; [S(('bite1','bite2','bite3')[i%3],a+q-.03,0,.24,(.10,.03,.12)[i%3],1+.05*(i%2)) for i,q in enumerate((.10,.32,.54,.76,.98,1.20,1.42))]; S('Fast Ratchet Clicks',a+.05,-13,1.45); S('munch',a+1.52,-4,.42)
a=T[12]; S('choir',a+.02,1,1.75,0,None,.3); S('Fairy Dust Sparkle',a+.05,-6,1.4); S('Bright Bell Ding',a+.02,-9)
# 13 twist
a=T[13]; S('scratch',a-.02,-1,.45); S('Bouncy Cartoon Pop',a+.10,-5); S('Cartoon Squeak',a+.30,-7); S('Blade Unsheathe',a+.38,-6,.5); S('Sci-Fi Rising Whoosh',a+.62,-10,.48); P=a+1.22
S('Fast Air Whoosh',P-.12,-5,.2); S('splat1',P-.01,5); S('splat2',P,3); S('Heavy Impact Slam',P,-1,.6); S('Cinematic Sub Boom',P,-4,.8); S('Single Bubble Pop',P,2); S('gasp',P+.12,-8,.6,.12,1.3); S('Two-Tone Magic Ding',P+.48,-9); S('Water Droplet Plop',P+1.0,-6); S('Water Drop Pop',P+1.42,-7); S('laugh',P+1.30,-9,.85)
env=np.sqrt(np.convolve((fx**2).mean(1),np.ones(2400)/2400,'same')); dk=1-.36*np.clip(env/.12,0,1); dk=np.convolve(dk,np.ones(4800)/4800,'same'); tail=int(.03*SR)
def out(x,name,I):
    x=x[:N].copy(); x[-tail:]*=np.linspace(1,0,tail)[:,None]; sf.write('work/_r.wav',x/max(1,np.abs(x).max()/.98),SR,subtype='FLOAT')
    subprocess.run(f'ffmpeg -v error -y -i work/_r.wav -af "acompressor=threshold=-14dB:ratio=2.5:attack=5:release=90,loudnorm=I={I}:TP=-1.5:LRA=11,apad" -t {D:.4f} -ar 48000 work/{name}.wav && ffmpeg -hide_banner -i work/{name}.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:|LRA:" | tail -3',shell=True)
r=lambda x,i:round(20*np.log10(np.sqrt((x[int(i*SR):int(min(D,i+1)*SR)]**2).mean())+1e-6),1); print('music',[r(mus*dk[:,None],i) for i in range(30)]); print('fx   ',[r(fx*.8,i) for i in range(30)])
out(mus*dk[:,None]+fx*.8,'mix',-14); out(fx*.8,'mix_sfx',-17)
