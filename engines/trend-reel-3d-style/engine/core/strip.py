import sys; from PIL import Image,ImageDraw
d,a,b,st,n,o,W=sys.argv[1],*map(int,sys.argv[2:6]),sys.argv[6],int(sys.argv[7]); H=W*16//9; F=list(range(a,b,st)); S=Image.new('RGB',(W*n,H*(-(-len(F)//n))))
for i,f in enumerate(F): m=Image.open(f'{d}/f{f:04d}.png').convert('RGB').resize((W,H)); ImageDraw.Draw(m).text((2,2),str(f),fill='red'); S.paste(m,(i%n*W,i//n*H))
S.save(o,quality=88)
