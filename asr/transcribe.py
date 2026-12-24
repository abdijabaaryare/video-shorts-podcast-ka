import sherpa_onnx,soundfile as sf,json,glob
d='sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',joiner=d+'joiner.int8.onnx',tokens=d+'tokens.txt',num_threads=4,model_type='nemo_transducer')
a,sr=sf.read('a16.wav',dtype='float32'); s=r.create_stream(); s.accept_waveform(sr,a); r.decode_stream(s)
W=[]
for t,ts,du in zip(s.result.tokens,s.result.timestamps,list(s.result.durations) or [0.1]*len(s.result.tokens)):
    if t.startswith((' ','▁')) or not W: W.append([t.strip(' ▁'),ts,ts+du])
    else: W[-1][0]+=t; W[-1][2]=ts+du
json.dump(W,open('words.json','w')); print(s.result.text)
print(' '.join(f"{i}:{w[0]}@{w[1]:.1f}" for i,w in enumerate(W)))
