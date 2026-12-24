import json,sys,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
D='/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
plan=json.load(open('plan.json')); PH=plan['ph']; FPS=30; N=plan['total']
WD,HT=1080,1920; Y0,Y1=264,1653   # inner picture area
MAXW=930; PAD=90
def width(f,s): return f.getlength(s)
def sprite(txt,f,key):
    asc,desc=f.getmetrics(); w=int(width(f,txt))+2*PAD; h=asc+desc+2*PAD
    im=Image.new('L',(w,h),0); ImageDraw.Draw(im).text((PAD,PAD),txt,font=f,fill=255)
    a=np.asarray(im,np.float32)/255
    sh=np.zeros_like(a)
    if key:                      # long shadow, 45deg, fading to nothing
        L=80
        for d in range(L,0,-1):
            M=np.float32([[1,0,d],[0,1,d]]); s=cv2.warpAffine(a,M,(w,h))*(1-d/L)**1.1*.85
            sh=np.maximum(sh,s)
        sh=cv2.GaussianBlur(sh,(0,0),2.5)
    else: sh=cv2.GaussianBlur(cv2.warpAffine(a,np.float32([[1,0,0],[0,1,4]]),(w,h)),(0,0),7)*.6
    return a,sh
def layout(ph,idx):
    ks=' '.join(w for l,w,t in ph if l==1)
    kf=196
    f=ImageFont.truetype(D,kf); kf=min(kf,int(kf*MAXW/width(f,ks))); F1=ImageFont.truetype(D,kf)
    items=[]; cap=lambda F:F.getbbox('H')[3]-F.getbbox('H')[1]
    base=(1395 if any(l==2 for l,w,t in ph) else 1455)+cap(F1)//2          # key baseline
    for li in (0,1,2):
        ws=[(w,t) for l,w,t in ph if l==li]
        if not ws: continue
        if li==1: F=F1
        else:
            s=' '.join(w for w,_ in ws); F=ImageFont.truetype(D,68); F=ImageFont.truetype(D,min(68,int(68*MAXW/width(F,s))))
        line=' '.join(w for w,_ in ws); x=(WD-width(F,line))/2
        desc=any(c in 'gpqy,' for c in ks)
        by={0:base-cap(F1)-44,1:base,2:base+(int(kf*.2) if desc else 0)+34+cap(F)}[li]
        asc=F.getmetrics()[0]; pre=''
        for w,t in ws:
            a,sh=sprite(w,F,li==1); items.append((a,sh,int(round(x+width(F,pre)))-PAD,int(round(by-asc))-PAD,t,li==1)); pre+=w+' '
    return items
ST=[p[0][2] for p in PH]
def end(i):
    e=PH[i][-1][2]+1.5
    return min(e,ST[i+1]) if i+1<len(PH) else N/FPS+1
yy=np.arange(HT,dtype=np.float32); g=np.clip((yy-1020)/(1560-1020),0,1); g=g*g*(3-2*g)*.66; g[:Y0]=0; g[Y1:]=0
GR=(1-g)[:,None,None]
DUR=.5
def frame(img,n,cache):
    t=n/FPS; f=img.astype(np.float32); f[1000:Y1]*=GR[1000:Y1]
    i=int(np.searchsorted(ST,t+1e-6,'right'))-1
    if i>=0 and t<end(i):
        if cache.get('i')!=i: cache.clear(); cache['i']=i; cache['l']=layout(PH[i],i)
        left=i%3==2
        for pas in (1,0):
            for a,sh,x,y,t0,key in cache['l']:
                if t<t0: continue
                p=min(1,(t-t0+1/FPS)/DUR); e=1-(1-p)**3.2; dx=dy=0
                if left: dx=-int(round(95*(1-e)))
                else: dy=int(round(75*(1-e)))
                m=sh if pas else a; b=(1-e)*(26 if key else 16)
                if b>.4: m=cv2.GaussianBlur(m,(0,0),b)
                m=m*min(1,e*1.05); X,Y=x+dx,y+dy
                x0,x1=max(0,X),min(WD,X+m.shape[1]); y0,y1=max(Y0,Y),min(Y1,Y+m.shape[0])
                if x1<=x0 or y1<=y0: continue
                m=m[y0-Y:y1-Y,x0-X:x1-X,None]; r=f[y0:y1,x0:x1]; r*=1-m
                if not pas: r+=255*m
    return np.clip(f,0,255).astype(np.uint8)
if __name__=='__main__':
    a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; cv2.setNumThreads(1)
    r=subprocess.Popen(['ffmpeg','-v','error','-threads','1','-ss',f'{max(0,a/30-.005):.4f}','-i','cut.mp4','-frames:v',str(b-a),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-threads','1','-preset','veryfast','-crf','18','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    c={};k=0
    for n in range(a,b):
        d=r.stdout.read(WD*HT*3)
        if len(d)<WD*HT*3: break
        w.stdin.write(frame(np.frombuffer(d,np.uint8).reshape(HT,WD,3),n,c).tobytes());k+=1
    w.stdin.close();w.wait();print(out,k,b-a)
