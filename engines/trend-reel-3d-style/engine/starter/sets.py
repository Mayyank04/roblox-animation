"""sets, cast and props. build() runs once; positions are per set (x right, y away from camera, z up; characters face -Y)"""
from setkit import *
def build():
    W=stage(now=0,late=40); A,B,CH,PR=(W[n] for n in('now','late','chars','props'))
    oak=mat('oak',tex='oak.jpg',rough=.35,bump=.2)
    def room(col,ox,wall,cc,evening):
        m=shell(ox,16,17,9,mat(f'w{ox}',wall,rough=.85),oak); sofa(m,(0,-1.9,0),cc); rug(m,(0,-5.8,0),3.5,(250,246,250),(255,110,170) if not evening else (120,110,190))
        pic(m,(-4.3,0,5.0),3.2,4.0,'sunw.jpg' if evening else 'dayw.jpg',.95,trim,.06,.2); pic(m,(1.2,-.02,6.3),1.6,2.2,'po1.jpg',0,white,.05,.1); pic(m,(3.4,-.02,6.1),1.5,2.1,'po2.jpg',0,white,.05,.1); plant(m,(6.2,-1.4,0),1.5,11,5); plush(m,(-5.2,-2.2,0),1.5,(150,130,240),'r'); m.obj(f'room{ox}',col,(ox,0,0))
        # key (big, front left), warm fill (right), window, small accent
        k=.62 if evening else 1
        light(col,ox,'AREA',(-3.5,-10,8),560*k,(255,250,244) if not evening else (255,226,196),3.5,(0,-3,2)); light(col,ox,'AREA',(5,-8,6),180*k,(255,206,170),3,(0,-3,2)); light(col,ox,'AREA',(-4.3,-.6,5),130*k,(200,226,255),3.2,(0,-6,1),4); light(col,ox,'AREA',(1,-.5,7.6),60,(255,150,120) if evening else (255,110,200),4,(0,-4,2),1)
    room(A,0,(206,204,232),(98,196,186),False); room(B,40,(150,158,204),(210,110,96),True)
    c=W['c']                                  # scale .72-.74 + headk 1.28 = kid; 1.0 + 1.12 = adult
    c['kid']=Noob('kid',CH,(255,120,90),(70,90,200),.74,1.28); c['kid'].decal('d_bolt.png',1.5); beanie(c['kid'])
    c['man']=Noob('man',CH,(26,26,32),(60,96,160),1.0,1.12); c['man'].decal('d_geo.png',1.6); spikes(c['man'])
    g=MB(); g.box((0,0,0),(.11,.09,.03),mat('conf',(255,206,70),rough=.4),.005); y=copies(g.obj('conf0',PR),20,PR); g=MB(); g.box((0,0,0),(.11,.09,.03),mat('conf2',(255,70,140),rough=.4),.005); W['conf']=y+copies(g.obj('confb',PR),20,PR)
    return finish(W)
