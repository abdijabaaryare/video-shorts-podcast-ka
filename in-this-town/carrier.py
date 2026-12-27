# very short lines are unclear when spoken slowly on their own: say them inside a sentence and cut them out
import sys,json,re,os;from voice2x import *;import sherpa_onnx as so
from scipy.signal import resample_poly
P=float(os.environ.get('PITCH',1.62));T=json.load(open('timing.json'));LN={a:(b,c) for a,b,c in T['lines']};t=eng();os.makedirs('v2x',exist_ok=True)
M='models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
r=so.OfflineRecognizer.from_transducer(M+'encoder.int8.onnx',M+'decoder.int8.onnx',M+'joiner.int8.onnx',M+'tokens.txt',num_threads=1,model_type='nemo_transducer')
# carrier sentence, words before the target, words in the target, speaking speed
C={'L24b':("She said, check the hooks! By our front door.",2,3,.5),'L28':("One by one. Dad. Mom. June. One coat left.",3,3,.74)}
def asr(s,sr):
    q=resample_poly(s,16000//np.gcd(sr,16000),sr//np.gcd(sr,16000)).astype('float32');z=np.zeros(3200,'float32');x=r.create_stream();x.accept_waveform(16000,np.concatenate([z,q,z]));r.decode_stream(x);h=[]
    for tk,ts in zip(x.result.tokens,x.result.timestamps):
        if tk.startswith((' ','▁')) or not h:h.append([tk.strip(' ▁'),ts-.2])
        else:h[-1][0]+=tk
    return h
for id in sys.argv[1:] or C:
    x,pre,cnt,sp=C[id];s=np.array(t.generate(x,sid=14,speed=sp).samples,dtype='float32');w=asr(s,24000);assert len(w)>pre+cnt,(id,w)
    e=np.convolve(s**2,np.ones(360)/360,'same')
    def low(a,b):a=max(0,int(a*24000));b=min(len(e)-1,int(b*24000));return a+int(e[a:b].argmin())
    y=trim(s[low(w[pre][1]-.28,w[pre][1]+.03):low(w[pre+cnt][1]-.28,w[pre+cnt][1]+.03)],24000);n=int(len(y)/24000/P*48000)
    v=resample(y,n).astype('float32');v[-500:]*=np.linspace(1,0,500);v[:100]*=np.linspace(0,1,100);sf.write(f'v2x/{id}.wav',v,48000);print(id,round(n/48000,2),'s, line',round(LN[id][1]-LN[id][0],2))
