import numpy as np, soundfile as sf, subprocess, os
SR=48000; D=37.5; N=int(D*SR); mus=np.zeros((N+SR*2,2)); fx=np.zeros((N+SR*2,2)); G='../sfx/'
def ff(src,flt,ss=0,dur=None,out='work/_m.wav'):
    c=['ffmpeg','-v','error','-y','-ss',str(ss)]+(['-t',str(dur)] if dur else [])+['-i',src,'-af',flt+',aresample=48000','-ac','2',out]; subprocess.run(c,check=True); return sf.read(out)[0]
def nz(x,db): r=np.sqrt((x**2).mean())+1e-9; return x*10**(db/20)/r
def fade(x,a=.01,b=.03): 
    n,m=int(a*SR),int(b*SR); x=x.copy(); 
    if n: x[:n]*=np.linspace(0,1,n)[:,None]
    if m: x[-m:]*=np.linspace(1,0,m)[:,None]
    return x
def put(buf,x,t,g=0): i=int(t*SR); x=x[:len(buf)-i]; buf[i:i+len(x)]+=x*10**(g/20)
J='../music/Jingle Bells.mp3'; DK='../music/Deck the Halls B.mp3'; TF=1.346
eq='highpass=f=70,equalizer=f=3500:t=q:w=1:g=4,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=4'
k=ff(J,f'rubberband=tempo={TF}:pitch=1.122,{eq}',66.0-60,14.1*TF); put(mus,fade(nz(k,-17.5)[:int(14.02*SR)],.005,.02),0)
s=ff(J,'rubberband=tempo=.78:pitch=.72,lowpass=f=950,aecho=.7:.6:110|190:.35|.25',66.0-60,5.0*.78); put(mus,fade(nz(s,-27),.35,.5),14.55)
d=ff(DK,f'rubberband=tempo={TF}:pitch=1.122,{eq}',16.02-10,12.2*TF); put(mus,fade(nz(d,-17.5),.005,.5)[:int(12.15*SR)],19.5)
n=ff('../music/Silent Night.mp3','volume=1',25.6-24,4.2); put(mus,fade(nz(n,-23),.25,.35),31.45)
e=ff(J,f'rubberband=tempo={TF}:pitch=1.122,{eq}',76.7-60-5*.6735,5*.6735+.05); put(mus,fade(nz(e,-16.5)[:int(2.5*SR)],.005,.012),35.0)
C={}
def S(name,t,g=0,dur=None,ss=0,pitch=None,out=.05):
    p=next(q for q in(f'sfx/{name}.wav',f'{G}{name}.mp3',f'{G}{name}.wav',f'{G}lib/{name}.wav') if os.path.exists(q)); key=(p,pitch)
    if key not in C:
        x=ff(p,f'rubberband=pitch={pitch}' if pitch else 'anull',out='work/_s.wav'); i=np.argmax(np.abs(x).max(1)>.02*np.abs(x).max()); x=x[i:]; C[key]=x/np.abs(x).max()*.5
    x=C[key][int(ss*SR):]; x=x[:int(dur*SR)] if dur else x; put(fx,fade(x,.003,min(out,len(x)/SR*.4)),t,g)
# --- as a kid
S('barn',0.0,2,.5); S('Heavy Impact Slam',.17,-3,.7); S('kids',.28,1,1.7); S('Fast Air Whoosh',.55,-6); S('Cartoon Spring Boing',1.0,-3,.7)
S('boots',2.0,-2,.8); S('kids2',2.1,-5,1.8); S('Deep Air Whoosh',2.42,-5); S('fall2',2.78,2); S('tear2',2.95,-2,.8); S('Paper Crumple',3.1,-6,.7); S('yay',3.05,-3,.95); S('sleigh',3.02,-4)
S('Bright Bell Ding',4.05,-9); S('Fast Transition Swoosh',4.5,-5); S('Punchy Slap Smack',4.72,1); S('Rapid Bubble Pops',4.78,-6,.4); S('crunch',5.12,1); S('chip',5.4,0); S('munch',5.2,2,.8)
S('Soft Air Whoosh',6.0,-8); S('tear',6.38,1,.5); S('Bouncy Cartoon Pop',6.44,-1); S('Ascending Magic Sparkle',6.5,-9,.5); S('Cartoon Squeak',6.95,-4); S('Wrong Answer Buzzer',7.12,-6,.7)
S('Heavy Wind Whoosh',8.02,-6,.42); S('Heavy Impact Slam',8.42,3); S('Cinematic Sub Boom',8.42,-3,1.0); S('Crisp Finger Snap',9.05,0); S('Two-Tone Magic Ding',9.12,-4); S('wow',9.3,-7,.7)
S('cam',10.05,0,.9); S('Camera Shutter Click',10.95,-3); S('sleigh2',10.5,-8); S('Camera Shutter Click',11.5,-3)
S('snore',12.0,3,1.95,.2); S('Magic Sparkle Chime',12.35,-7,.6); S('Crisp Bell Ding',12.62,-4); S('kids',13.0,-10,.95,.8,1.15)
# --- now
S('scratch',14.0,3); S('creak2',14.2,1,1.3); S('wind',14.3,-8,4.5,0,None,.6); S('clock',15.6,-3,1.35); S('Soft Air Swish',16.0,-12); S('Awkward Silence Crickets',17.05,-5,1.05); S('bell',18.18,3,1.3)
S('Heavy Impact Slam',19.33,2); S('riser',18.7,-9,.62) ; S('Cinematic Bass Boom',19.35,-4,1.0); S('kids2',19.45,-2,1.6,.3,.84); S('yay',19.6,-3,1.2); S('sleigh2',19.5,-6); S('boots',19.98,-3,.75); S('Fast Air Whoosh',20.5,-6)
S('Heavy Punch Impact',21.0,-2); S('Cartoon Squeak',21.1,-4); S('Cartoon Squeak',21.55,-7,None,0,.85); S('Cartoon Squeak',22.0,-7,None,0,1.1)
S('Soft UI Notification',22.55,-10); S('Fast Transition Whoosh',23.05,-6,.5); S('Sword Metallic Ring',23.12,-13,.6); S('Steam Release Hiss',23.25,-8,1.0); S('Dramatic Reveal Sting',23.5,-4,.9); S('trombone',23.62,-6,1.35)
S('Soft Air Whoosh',25.0,-8); S('tear',25.38,1,.5); S('Bouncy Cartoon Pop',25.44,-1); S('Ascending Magic Sparkle',25.5,-9,.5); S('choir',26.12,4,1.4); S('Fairy Dust Sparkle',26.2,-5,1.2)
S('snore2',27.5,3,1.95,.2); S('snore',27.75,-2,1.7,.6,1.2); S('snore',27.6,-4,1.8,1.4,.8)
S('suitcase',29.55,-6,1.2); S('yay',29.65,-9,1.0); S('Soft Air Swish',30.3,-9); S('shut',30.92,3); S('Heavy Impact Slam',31.18,-9,.5)
S('clock',32.3,-6,2.4); S('wind',31.8,-13,2.8,0,None,.5)
S('boots',34.42,-1,.5); S('Fast Air Whoosh',34.72,-3); S('Heavy Impact Slam',34.92,2); S('Heavy Punch Impact',34.92,-3); S('kids2',35.0,-3,2.3,.3,.84); S('Deep Air Whoosh',35.28,-7); S('fall',35.7,-1); S('Cartoon Squeak',35.72,-6); S('sleigh2',35.0,-5); S('Success Chime Ding',36.0,-7); S('Fairy Dust Sparkle',36.0,-9,1.3)
# duck music under loud sfx
env=np.sqrt(np.convolve((fx**2).mean(1),np.ones(2400)/2400,'same')); dk=1-.38*np.clip(env/.12,0,1); dk=np.convolve(dk,np.ones(4800)/4800,'same'); mix=(mus*dk[:,None]+fx*.8)[:N]; mix[-int(.012*SR):]*=np.linspace(1,0,int(.012*SR))[:,None]
sf.write('work/mix_raw.wav',mix/max(1,np.abs(mix).max()/.98),SR,subtype='FLOAT'); r=lambda a,b:round(20*np.log10(np.sqrt((mix[int(a*SR):int(b*SR)]**2).mean())+1e-6),1); print('rms/s',[r(i,i+1) for i in range(37)])
subprocess.run('ffmpeg -v error -y -i work/mix_raw.wav -af "acompressor=threshold=-14dB:ratio=2.5:attack=5:release=90,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 work/mix.wav && ffmpeg -hide_banner -i work/mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:|LRA:" | tail -3',shell=True)
