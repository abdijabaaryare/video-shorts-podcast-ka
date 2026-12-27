import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../in-this-town'));from tts import *   # lexicon-ka la saxay + hubinta erayada maqan
k=int(sys.argv[1]);sid=int(sys.argv[2])
t=eng()
for i,l in enumerate(open('script.txt').read().strip().split('\n')):
    if i%4!=k: continue
    n,p,x=l.split('|');a=t.generate(x,sid=sid,speed=1.12);s=np.array(a.samples);nz=np.where(abs(s)>.012)[0];s=s[max(0,nz[0]-400):nz[-1]+1200];sf.write(f'v/{n}.wav',s,a.sample_rate)
