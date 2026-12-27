# Narrator matched to the reference channel: an "Adam"-type stock voice played back 1.36x (pitch and formants rise together).
# One sentence at a time, each put at its caption time, so the picture never needs a new render.
import sys,json,re,os;from tts import *
from scipy.signal import resample
P=float(os.environ.get('PITCH',1.36));SID=11;C=.93           # C: words a bit quicker than the captions' take, the rest becomes a breath
# single shouted names are unclear on their own: say them as one phrase -> line:(first word, last word, text, length)
JOIN={'L28':(0,3,'Dad, Mom, June.',1.08),'L42':(5,9,'Mom! Dad! Cole! June!',1.08),'L31':(0,1,'Cole!',1.0),'L26':(0,5,'It can change a memory.',1.0)}
def trim(s,sr,th=.012):
    z=np.where(abs(s)>th)[0];return max(0,z[0]-int(.012*sr)),min(len(s),z[-1]+int(.036*sr))
if __name__=='__main__':
    k,n=map(int,sys.argv[1].split('/'));out='va';only=sys.argv[2:];os.makedirs(out,exist_ok=True);t=eng();T=json.load(open('timing.json'))
    L={l.split('|',2)[0]:l.split('|',2)[2] for l in open('script.txt').read().strip().split('\n')};LT={a:(b,c) for a,b,c in T['lines']}
    for i,(id,x) in enumerate(L.items()):
        if i%n!=k or (only and id not in only) or (not only and os.path.exists(f'{out}/{id}.wav')):continue
        o,sr=sf.read(f'v/{id}.wav');b,e=LT[id];W=[(w,tt-b) for w,tt,l in T['words'] if l==id];S=[];c=[]
        for w,tt in W:
            c.append((w,tt))
            if re.search(r'[.?!]["”]?$',w):S.append(c);c=[]
        if c:S.append(c)
        J=JOIN.get(id)
        if J:S=[s for s in S if s[0][1]<W[J[0]][1]]+[W[J[0]:J[1]]]+[s for s in S if s[0][1]>=(W+[('',1e9)])[J[1]][1]]
        y=np.zeros(int((e-b+.3)*48000),'float32');info=[]
        for j,s in enumerate(S):
            a0=max(0,s[0][1]-.06) if j else 0;a1=max(0,S[j+1][0][1]-.06) if j+1<len(S) else e-b
            q=o[int(a0*sr):int(a1*sr)];u,v=trim(q,sr);st=a0+u/sr;d=(v-u)/sr*C;tx=' '.join(w for w,_ in s).replace('"','')
            if J and s[0]==W[J[0]]:tx=J[2];d*=J[3]
            sp=1.0;best=None
            for it in range(5):
                g=np.array(t.generate(tx,sid=SID,speed=sp).samples,dtype='float32');p,r=trim(g,24000);g=g[p:r];l=len(g)/24000/P
                if best is None or abs(l/d-1)<abs(best[0]-1):best=(l/d,g,sp)
                if abs(l/d-1)<.03:break
                sp*=(l/d)**(1,.7,.5,.4,.3)[it]
            r,g,sp=best;m=int(len(g)/24000/P*48000);z=resample(g,m).astype('float32');z[-500:]*=np.linspace(1,0,500);z[:120]*=np.linspace(0,1,120);p=int(st*48000);y[p:p+m]+=z[:len(y)-p];info.append((round(sp,2),round(r,2)))
        z=np.where(abs(y)>1e-4)[0][-1];y=y[:z+1];sf.write(f'{out}/{id}.wav',y,48000);print(id,round(len(y)/48000,2),round(e-b,2),info,flush=True)
