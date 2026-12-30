"""titles and screen effects on top of the rendered frames"""
from postkit import *
T=[(0,1.9,text([('Kids',124,WHITE),('on a Friday night:',70,WHITE)])),(1.9,99,text([('Adults',124,YELLOW),('on a Friday night:',70,WHITE)]))]
def render(im,t):
    x=glow(fit(im)); x=memory(x) if 1.9<=t<3.9 else x; x=grade(x,1.08)
    x=flash(x,t,[(.8,.35,.12),(4.32,.5,.13)])
    if 4.32<=t<4.55: x=lines(x,540,1000,.5*(1-(t-4.32)/.23),1)
    x=np.clip(vig(x),0,255); x=zzz(x,t,1.9,4.3,[(700,700)]); return np.clip(titles(x,t,T),0,255).astype(np.uint8)
if __name__=='__main__': main(render)
