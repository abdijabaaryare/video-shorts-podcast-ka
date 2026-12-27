# script.txt -> v/ID.wav (48 kHz). Narrator: "Adam"-type stock voice at 1.36x (the channel's voice). C lines: whispering child.
import sys,os,re;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from tts import *
from scipy.signal import resample
H=os.path.dirname(os.path.abspath(__file__));P=float(os.environ.get('PITCH',1.36))
SPEED={'A11':.94,'A12':.90,'A16':.96,'B6':.94,'B7':.98,'A24':.96,'A27':.90,'B10':.92,'A31':.97,'B12':1.0,'B13':.88,'B14':.96,'B15':.88,'B17':.98,'A35':.95,'A36':.92,'B18':.88}
LINES=[l.split('|',2) for l in open(H+'/script.txt').read().strip().split('\n')]
say=lambda x:re.sub(r'\{[^=}]*=([^}]*)\}',r'\1',x).replace('"','')
def line(t,i,x,sp=None):
    kid=i[0]=='C';p=1.24 if kid else P;g=np.array(t.generate(say(x),sid=6 if kid else 11,speed=sp or (.72 if kid else SPEED.get(i,1.04))).samples,dtype='float32')
    z=np.where(abs(g)>.012)[0];g=g[max(0,z[0]-300):z[-1]+900];y=resample(g,int(len(g)/p*2)).astype('float32')
    y[:150]*=np.linspace(0,1,150);y[-600:]*=np.linspace(1,0,600);e=y[abs(y)>.02];return np.clip(y*.13/np.sqrt((e**2).mean()),-.98,.98)
if __name__=='__main__':
    k,n=map(int,sys.argv[1].split('/'));os.makedirs('v',exist_ok=True)
    open('spoken.txt.%d'%k,'w').write('\n'.join('|'.join([a,b,say(c)]) for a,b,c in LINES));import tts;tts.check('spoken.txt.%d'%k);tts.check=lambda *a:None;t=tts.eng()
    for j,(i,_,x) in enumerate(LINES):
        if j%n==k and (not sys.argv[2:] or i in sys.argv[2:]):y=line(t,i,x);sf.write(f'v/{i}.wav',y,48000);print(i,round(len(y)/48000,2),flush=True)
