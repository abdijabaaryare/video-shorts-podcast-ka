import sys,glob,os
from PIL import Image
f=sorted(glob.glob(sys.argv[1]+'/*.jpg'));a,b=int(sys.argv[3]),int(sys.argv[4]);f=[q for q in f if a<=int(os.path.basename(q)[:2+(len(os.path.basename(q).split('_')[0])>2)])<b];n=int(sys.argv[5]) if len(sys.argv)>5 else 8
w=int(1920/n);h=w*16//9;im=Image.new('RGB',(w*n,h*-(-len(f)//n)))
for i,q in enumerate(f):im.paste(Image.open(q).resize((w,h),Image.LANCZOS),(i%n*w,i//n*h))
im.save(sys.argv[2],quality=88)
