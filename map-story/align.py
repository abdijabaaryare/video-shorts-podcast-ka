import sherpa_onnx as so,soundfile as sf,numpy as np,json,re,difflib
from concurrent.futures import ThreadPoolExecutor
L=[l.split('|') for l in open('script.txt').read().strip().split('\n')]
M='models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
r=so.OfflineRecognizer.from_transducer(M+'encoder.int8.onnx',M+'decoder.int8.onnx',M+'joiner.int8.onnx',M+'tokens.txt',num_threads=4,model_type='nemo_transducer')
SR=24000;out=[];T=0;W=[];Ls=[]
norm=lambda w:re.sub(r"[^a-z0-9']",'',w.lower())
for n,p,x in L:
    a,sr=sf.read(f'v/{n}.wav',dtype='float32');d=len(a)/sr
    s=r.create_stream();s.accept_waveform(sr,a);r.decode_stream(s);h=[]
    for tk,ts in zip(s.result.tokens,s.result.timestamps):
        if tk.startswith((' ','▁')) or not h:h.append([tk.strip(' ▁'),ts])
        else:h[-1][0]+=tk
    ws=x.replace('...',' ').split();hn=[norm(q[0]) for q in h];wn=[norm(w) for w in ws];t=[None]*len(ws)
    for b in difflib.SequenceMatcher(None,wn,hn,autojunk=False).get_matching_blocks():
        for j in range(b.size):t[b.a+j]=h[b.b+j][1]
    # interpolate the rest by character length
    t[0]=t[0] if t[0] is not None else 0.03; t.append(d)
    i=0
    while i<len(ws):
        if t[i] is None:
            j=i
            while t[j] is None:j+=1
            c=[len(w)+1 for w in ws[i-1:j]];S=sum(c);acc=0;a0=t[i-1];a1=t[j]
            for q in range(i,j):acc+=c[q-i];t[q]=a0+(a1-a0)*acc/S
            i=j
        i+=1
    Ls.append([n,round(T,3),round(T+d,3)])
    for w,q in zip(ws,t):W.append([w,round(T+max(0,q),3),n])
    miss=[w for w in wn if w not in hn]
    print(n,round(d,2),'|',s.result.text if miss else 'ok')
    out+= [a,np.zeros(int(float(p)*SR),dtype='float32')];T+=d+int(float(p)*SR)/SR
sf.write('narr.wav',np.concatenate(out),SR);json.dump({'words':W,'lines':Ls,'dur':round(T,3)},open('timing.json','w'));print('TOTAL',T)
