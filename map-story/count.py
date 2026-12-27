# slower, dramatic countdown: separate takes with gaps
import sherpa_onnx as so,soundfile as sf,numpy as np
M='models/kokoro-multi-lang-v1_0/'
t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=M+'model.onnx',voices=M+'voices.bin',tokens=M+'tokens.txt',data_dir=M+'espeak-ng-data',lexicon=M+'lexicon-us-en.txt'),num_threads=3)))
o=[]
for w in('Three.','Two.','One.'):
    a=t.generate(w,sid=16,speed=.95);s=np.array(a.samples,dtype='float32');n=np.where(abs(s)>.012)[0];s=s[max(0,n[0]-300):n[-1]+800];L=int(.82*a.sample_rate);o.append(np.pad(s,(0,max(0,L-len(s)))))
sf.write('v/L4.wav',np.concatenate(o)[:-int(.2*24000)],24000)
