import sys,glob; from PIL import Image,ImageDraw
F=sorted(glob.glob(sys.argv[1]+'/f????.png')); W=int(sys.argv[3]); n=int(sys.argv[4]); H=W*16//9; S=Image.new('RGB',(W*n,H*(-(-len(F)//n))))
for i,f in enumerate(F): m=Image.open(f).convert('RGB').resize((W,H)); ImageDraw.Draw(m).text((3,3),f'{int(f[-8:-4])/30:.2f}',fill='red'); S.paste(m,(i%n*W,i//n*H))
S.save(sys.argv[2],quality=90)
