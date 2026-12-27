import sys;from tts import *
SID=int(sys.argv[2]);only=set(sys.argv[3:]);t=eng();SP={'L5':1.0,'L24b':.9,'L22':.92,'L31':.9,'L43':.9,'L40':1.05,'L47':1.0,'L11':1.08,'L23':1.05,'L33':1.08}
for i,l in enumerate(open('script.txt').read().strip().split('\n')):
    n,p,x=l.split('|');x=x.replace('"','')
    if (i%4!=int(sys.argv[1])) if not only else (n not in only):continue
    a=t.generate(x,sid=SID,speed=SP.get(n,1.14));s=np.array(a.samples,dtype='float32');z=np.where(abs(s)>.012)[0];s=s[max(0,z[0]-300):z[-1]+900];s[-400:]*=np.linspace(1,0,400);sf.write(f'v/{n}.wav',s,a.sample_rate)
