import json,numpy as np,soundfile as sf
P=json.load(open('plan.json'));a,sr=sf.read('full.wav');X=[]
for x,y in P['keep']:
    s=a[x*1600:y*1600].copy();r=np.linspace(0,1,240)[:,None];s[:240]*=r;s[-240:]*=r[::-1];X.append(s)
v=np.concatenate(X); s=np.zeros_like(v); rng=np.random.default_rng(3)
def whoosh(d=.42):
    n=int(d*sr);t=np.arange(n)/sr;z=rng.standard_normal(n);o=np.zeros(n);l=b=0
    fc=400+2600*np.sin(np.pi*t/d)**2
    for i in range(n):
        k=2*np.sin(np.pi*fc[i]/sr);h=z[i]-l-.9*b;b+=k*h;l+=k*b;o[i]=b
    o*=np.sin(np.pi*t/d)**2;return o/abs(o).max()
def hit():
    t=np.arange(int(.5*sr))/sr;return np.sin(2*np.pi*(48*t+ 60*(1-np.exp(-t*28))/28))*np.exp(-t*9)*np.minimum(1,t/.004)
def pop():
    t=np.arange(int(.09*sr))/sr;return np.sin(2*np.pi*(520*t+1800*t*t))*np.exp(-t*50)*np.minimum(1,t/.002)
wh=[whoosh() for _ in range(3)];H=hit();O=pop()
big={'50 pounds','nuke','knife','brutal','hard mode','shut down','destroying'}; c=[0,0,0]
def add(sig,t,g,pan=0):
    i=max(0,int(t*sr));q=sig[:len(s)-i]*g;s[i:i+len(q),0]+=q*(1-pan);s[i:i+len(q),1]+=q*(1+pan)
for i,ph in enumerate(P['ph']):
    k=[w for w in ph if w[0]==1];kt=k[0][2];name=' '.join(w[1] for w in k)
    if name in big: add(H,kt,.16);add(wh[i%3],kt-.2,.035);c[0]+=1
    elif i%3==2: add(wh[i%3],kt-.12,.04,-.3);c[1]+=1
    elif i%3==0: add(O,kt+.03,.03);c[2]+=1
print(c,v.shape[0]/sr); sf.write('voice.wav',v,sr);sf.write('sfx.wav',s,sr)
