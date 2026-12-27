# "2x" voice: record slowly, play back PITCH times faster -> pitch and formants rise together, line length stays the same
import sys;from tts import *
from scipy.signal import resample
def trim(s,sr):
    z=np.where(abs(s)>.012)[0];return s[max(0,z[0]-int(.012*sr)):z[-1]+int(.036*sr)]
def line(t,x,P,dur,sid=14,sp0=1.14):
    sp=sp0/P;n=int(dur*48000)
    best=None
    for it in range(5):
        a=t.generate(x.replace('"',''),sid=sid,speed=sp);s=trim(np.array(a.samples,dtype='float32'),24000);d=len(s)/24000/P
        if best is None or abs(d/dur-1)<abs(best[0]-1):best=(d/dur,s,sp)
        if abs(d/dur-1)<.02:break
        sp*=(d/dur)**(1,.7,.5,.4,.3)[it]
    r,s,sp=best
    y=resample(s,n).astype('float32');y[-600:]*=np.linspace(1,0,600);y[:200]*=np.linspace(0,1,200);return y,round(sp,3),round(r,3)
if __name__=='__main__':
    P=float(sys.argv[1]);out=sys.argv[2];k,n=map(int,sys.argv[3].split('/'));only=sys.argv[4:];import os;os.makedirs(out,exist_ok=True);t=eng()
    L=[l.split('|',2) for l in open('script.txt').read().strip().split('\n')]
    for i,(id,p,x) in enumerate([l for l in L if not only or l[0] in only]):
        if i%n!=k or os.path.exists(f'{out}/{id}.wav'):continue
        o,sr=sf.read(f'v/{id}.wav');y,sp,r=line(t,x,P,len(o)/sr);sf.write(f'{out}/{id}.wav',y,48000);print(id,sp,r,flush=True)
