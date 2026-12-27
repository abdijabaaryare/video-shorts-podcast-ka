# v/*.wav -> narr.wav + timing.json (word times for captions and shots)
import os,sys,re,json,difflib,numpy as np,soundfile as sf,sherpa_onnx as so
from scipy.signal import resample_poly
H=os.path.dirname(os.path.abspath(__file__));M='models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
r=so.OfflineRecognizer.from_transducer(M+'encoder.int8.onnx',M+'decoder.int8.onnx',M+'joiner.int8.onnx',M+'tokens.txt',num_threads=4,model_type='nemo_transducer')
SR=48000;n=lambda w:re.sub(r"[^a-z0-9']",'',w.lower());out=[];T=0;W=[];Ls=[];bad=[];tot=0
for l in open(H+'/script.txt').read().strip().split('\n'):
    i,p,x=l.split('|',2);y,_=sf.read(f'v/{i}.wav',dtype='float32');d=len(y)/SR;z=np.zeros(4800,'float32')
    s=r.create_stream();s.accept_waveform(16000,np.concatenate([z,resample_poly(y,1,3).astype('float32'),z]));r.decode_stream(s);h=[]
    for tk,ts in zip(s.result.tokens,s.result.timestamps):
        if tk.startswith((' ','▁')) or not h:h.append([tk.strip(' ▁'),ts-.3])
        else:h[-1][0]+=tk
    ws=re.sub(r'\{([^=}]*)=[^}]*\}',r'\1',x).split();wn=[n(w) for w in ws];hn=[n(q[0]) for q in h];t=[None]*len(ws)
    for b in difflib.SequenceMatcher(None,wn,hn,autojunk=False).get_matching_blocks():
        for j in range(b.size):t[b.a+j]=max(0,h[b.b+j][1])
    miss=[w for w,q in zip(ws,t) if q is None];tot+=len(ws)
    if miss:bad.append((i,miss,s.result.text))
    t[0]=0.0 if t[0] is None or t[0]>.25 else t[0];t.append(d);k=0
    while k<len(ws):
        if t[k] is None:
            j=k
            while t[j] is None:j+=1
            c=[len(w)+1 for w in ws[k-1:j]];S=sum(c);acc=0;a,b=t[k-1],t[j]
            for q in range(k,j):acc+=c[q-k];t[q]=a+(b-a)*acc/S
            k=j
        k+=1
    Ls.append([i,round(T,3),round(T+d,3)]);W+=[[w,round(T+q,3),i] for w,q in zip(ws,t)]
    g=np.zeros(int(float(p)*SR),'float32');out+=[y,g];T+=d+len(g)/SR
sf.write('narr.wav',np.concatenate(out),SR);json.dump({'words':W,'lines':Ls,'dur':round(T,3)},open('timing.json','w'))
print('TOTAL',round(T,2),'words',tot,'wpm',round(tot/T*60))
for b in bad:print(*b)
