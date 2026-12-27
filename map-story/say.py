import sys,sherpa_onnx as so,soundfile as sf,numpy as np
k=int(sys.argv[1]);sid=int(sys.argv[2]);M='models/kokoro-multi-lang-v1_0/'
t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=M+'model.onnx',voices=M+'voices.bin',tokens=M+'tokens.txt',data_dir=M+'espeak-ng-data',lexicon=M+'lexicon-us-en.txt'),num_threads=1)))
for i,l in enumerate(open('script.txt').read().strip().split('\n')):
    if i%4!=k: continue
    n,p,x=l.split('|');a=t.generate(x,sid=sid,speed=1.12);s=np.array(a.samples);nz=np.where(abs(s)>.012)[0];s=s[max(0,nz[0]-400):nz[-1]+1200];sf.write(f'v/{n}.wav',s,a.sample_rate)
