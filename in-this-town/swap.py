# same timeline as the picture, new voice: put every line at its old start time, then compare word times
import json,re,difflib,numpy as np,soundfile as sf,sherpa_onnx as so
from scipy.signal import resample_poly
T=json.load(open('timing.json'));SR=48000;n=int(T['dur']*SR);out=np.zeros(n+SR,'float32')
M='models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
r=so.OfflineRecognizer.from_transducer(M+'encoder.int8.onnx',M+'decoder.int8.onnx',M+'joiner.int8.onnx',M+'tokens.txt',num_threads=3,model_type='nemo_transducer')
lv=lambda y:np.sqrt((y[abs(y)>.02]**2).mean());V={id:sf.read(f'{__import__("sys").argv[1]}/{id}.wav',dtype='float32') for id,_,_ in T['lines']};ref=np.median([lv(y) for y,_ in V.values()])   # one level for every line
N=lambda w:re.sub(r"[^a-z0-9']",'',w.lower());D=[];bad=[]
for id,a,b in T['lines']:
    y,sr=V[id];assert sr==SR;y=np.clip(y*np.clip(ref/lv(y),.7,1.6),-.98,.98);i=int(a*SR);out[i:i+len(y)]+=y
    q=resample_poly(y,1,3).astype('float32');s=r.create_stream();s.accept_waveform(16000,np.concatenate([np.zeros(3200,'float32'),q,np.zeros(3200,'float32')]));r.decode_stream(s);h=[]
    for tk,ts in zip(s.result.tokens,s.result.timestamps):
        if tk.startswith((' ','▁')) or not h:h.append([tk.strip(' ▁'),ts-.2])
        else:h[-1][0]+=tk
    W=[(w,t) for w,t,l in T['words'] if l==id];wn=[N(w) for w,_ in W];hn=[N(x[0]) for x in h];got=set()
    for m in difflib.SequenceMatcher(None,wn,hn,autojunk=False).get_matching_blocks():
        for j in range(m.size):D.append((a+h[m.b+j][1]-W[m.a+j][1],W[m.a+j][0],id));got.add(m.a+j)
    ms=[wn[j] for j in range(len(wn)) if j not in got]
    if ms:bad.append((id,ms,s.result.text))
sf.write(__import__('sys').argv[2],out[:n],SR);d=np.array([x[0] for x in D]);print('words timed',len(d),'median shift',np.median(d).round(3),'p95 |shift|',np.percentile(abs(d-np.median(d)),95).round(3));print('largest',sorted(D,key=lambda x:-abs(x[0]))[:8])
F={l:min(t for w,t,q in T['words'] if q==l) for l,_,_ in T['lines']};I=np.array([a for (a,w,l) in D if not(a<-.12)]);print('inner words',len(I),'mean',I.mean().round(3),'p95',np.percentile(abs(I),95).round(3),'max',abs(I).max().round(2));print('late/early >.15:',[(w,l,round(float(a),2)) for a,w,l in D if a>.15])
