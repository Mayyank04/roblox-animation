"""music and effects. S(name, time, gain dB, length s, start offset s, pitch)"""
from mixkit import *
LIFT[:]=[(1.9,3.9,3)]
music('Happy Happy Game Show',0,1.9,.04,-18); music('Smooth Lovin',1.9,4.30,82.36,-17,SMOOTH,.004,.02); music('Happy Happy Game Show',4.32,D,.04,-18)
S('boots',.05,-3,.7); S('Fast Air Whoosh',.36,-7); S('Cartoon Spring Boing',.8,-3,.6); S('yay',.85,-4,.9); S('Rapid Bubble Pops',.8,-8,.5)
S('scratch',1.86,-3,.4); S('snore',2.0,2,1.85,.2); S('clock',2.2,-10,1.7)
S('Deep Air Whoosh',3.95,-5,.45); S('Heavy Impact Slam',4.32,1,.6); S('Cartoon Squeak',4.36,-3); S('gasp',4.45,-6,.6,.12); S('laugh',4.9,-7,1.0)
finish()
