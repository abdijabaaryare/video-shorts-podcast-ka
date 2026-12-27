import json,re,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;T=json.load(open('timing.json'));D=T['dur'];N=int(D*SR);S=[q[0] for q in json.load(open('shots.json'))[0]]
W={}
for w,t,l in T['words']:W.setdefault(l,[]).append(t)
rg=np.random.default_rng(1);mus=np.zeros((N+SR*4,2));fx=np.zeros((N+SR*4,2))
def add(b,x,t,g=1,pan=0):
    i=max(0,int(t*SR));x=x[:len(b)-i];b[i:i+len(x),0]+=x*g*(1-max(0,pan));b[i:i+len(x),1]+=x*g*(1+min(0,pan))
tt=lambda d:np.arange(int(d*SR))/SR
def bp(x,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f):return sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
def fade(x,a=.01,r=.05):
    x=x.copy();n=int(a*SR);m=int(r*SR);x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m);return x
f=lambda m:440*2**((m-69)/12)
def pluck(m,d=.9):
    t=tt(d);w=f(m);return (np.sin(2*np.pi*w*t)+.45*np.sin(4*np.pi*w*t)*np.exp(-t*6)+.2*np.sin(6*np.pi*w*t)*np.exp(-t*12))*np.exp(-t*5.5)*np.minimum(1,t/.003)
def pad(ms,d,c=1200):
    t=tt(d);x=sum(np.sin(2*np.pi*f(m)*t*(1+q)+p)+.4*np.sin(4*np.pi*f(m)*t*(1+q)+p) for m in ms for q,p in((-.0025,0),(.0025,1.3),(0,2.1)));return fade(lp(x,c),min(.6,d/3),min(.8,d/3))/len(ms)/3
def bass(m,d):
    t=tt(d);return fade(np.sin(2*np.pi*f(m)*t)+.3*np.sin(4*np.pi*f(m)*t),.01,.08)*np.exp(-t*1.2)
def kick(d=.35):
    t=tt(d);return np.sin(2*np.pi*(45*t+70*(1-np.exp(-t*30))/30))*np.exp(-t*11)
def hat(d=.05):return bp(rg.standard_normal(int(d*SR)),6000,14000)*np.exp(-tt(d)*90)
def whoosh(d=.45,lo=400,hi=4500):
    x=rg.standard_normal(int(d*SR));t=tt(d);e=np.sin(np.pi*np.clip(t/d,0,1))**2;a=bp(x,lo,lo*3);b=bp(x,hi/3,hi);m=np.sin(np.pi*t/d);return (a*(1-m)+b*m)*e
def hit(d=1.4):
    t=tt(d);return np.sin(2*np.pi*(38*t+90*(1-np.exp(-t*18))/18))*np.exp(-t*3.2)+.35*lp(rg.standard_normal(len(t)),900)*np.exp(-t*9)
def pop(a=480,b=1500,d=.1):
    t=tt(d);return np.sin(2*np.pi*(a*t+b*9*t*t))*np.exp(-t*38)*np.minimum(1,t/.002)
def ding():
    t=tt(.9);return sum(g*np.sin(2*np.pi*q*t)*np.exp(-t*k) for q,g,k in((1318,.6,5),(1976,.5,6),(2637,.25,9)))*np.minimum(1,t/.002)
def wood(d=.12):return bp(rg.standard_normal(int(d*SR)),300,1800)*np.exp(-tt(d)*45)+np.sin(2*np.pi*190*tt(d))*np.exp(-tt(d)*40)*.6
def riser(d):
    t=tt(d);u=t/d;x=np.sin(2*np.pi*(90*t+260*d*u**3/3))*u**2*.4+bp(rg.standard_normal(len(t)),800,6000)*u**3*.6;return fade(x,.05,.02)
def noise(d,lo,hi,g=1):return fade(bp(rg.standard_normal(int(d*SR)),lo,hi)*(1+.5*np.sin(2*np.pi*.35*tt(d))),.25,.35)*g
L=lambda k,i=0:W[k][i]
t5=L('L5');t8=L('L8')
# --- music: tension
add(mus,pad([33,40,45],t5,500),0,.5);nb=0;t=0
while t<t5-.25:add(mus,kick(),t,.75);add(mus,kick(),t+.2,.4);t+=max(.42,.95-.055*t)
for i in range(int((t5-.3)/.25)):add(mus,hat(),i*.25,.10 if i%2 else .05,.3)
add(mus,riser(2.6),t5-2.65,.38)
# wonder after nothing
add(mus,pad([57,64,69,72],t8-t5+.3,1500),t5+.25,.34);add(mus,pad([45,52],t8-t5+.3,500),t5+.25,.3)
for i,m in enumerate([81,76,84,79,81,72,76,69]):add(mus,pluck(m,1.6),t5+1.2+i*1.05,.07,(-1)**i*.4)
# groove  104 bpm Am F Dm E
bt=60/104;bar=4*bt;CH=[(45,[57,60,64,69]),(41,[57,60,65,69]),(38,[57,62,65,69]),(40,[56,59,64,68])]
end=L('L31')-.05;t=t8;k=0
quiet=lambda x:any(a<=x<b for a,b in((L('L12')-.05,L('L14')),(L('L18')-.05,L('L18',5)),(L('L24',5)-.05,L('L25')),(L('L28')-.05,L('L29'))))
while t<end:
    r,c=CH[k%4];d=min(bar,end-t);lift=12 if L('L25')<=t<L('L30') else 0
    add(mus,pad([m for m in c],d+.3,1100),t,.17)
    for b in range(8):
        x=t+b*bt/2
        if x>=end:break
        q=quiet(x);add(mus,pluck(c[[0,2,1,3,2,1,3,2][b]]+12+(lift if b%4==0 else 0)),x,.045 if q else .105,(-1)**b*.35)
        if not q:
            if b in(0,3,4):add(mus,bass(r,bt*.8),x,.30)
            if b in(0,4):add(mus,kick(),x,.42)
            if b%2:add(mus,hat(),x,.10,.2)
            if b in(2,6):add(mus,bp(rg.standard_normal(int(.1*SR)),1200,5000)*np.exp(-tt(.1)*40),x,.14)
    t+=bar;k+=1
# finale
add(mus,pad([33,40,45,52],D-end,700),end,.5);t=end
while t<D-.2:add(mus,kick(),t,.65);add(mus,kick(),t+.2,.35);t+=.78
add(mus,riser(L('L33')-L('L32',4)),L('L32',4),.22)
# --- fx
for i,s in enumerate(S[1:]):
    if abs(s-t5)<.2:continue
    add(fx,whoosh(.32+.12*(i%3)),s-.16,[.13,.08,.10][i%3],[-.4,.4,0][i%3])
def span(a,b):return S[a],S[b]
for a,b,g in((0,2,.22),(6,9,.30),(9,12,.14),(16,19,.13),(61,62,.13),(63,None,.22)):
    x=S[a];y=S[b] if b else D;add(fx,noise(y-x+.2,180,1400),x,g*1.6)
t=tt(1.5);horn=fade(sum(np.sin(2*np.pi*q*t)+.5*np.sign(np.sin(2*np.pi*q*t))*.5 for q in(87,110,131)),.12,.4);add(fx,lp(horn,900),.02,.13);add(fx,lp(horn,900),D-1.0,.09)
for i in range(6):
    b=S[2]+.1+i*.5
    if b<S[3]-.1:add(fx,fade(np.sin(2*np.pi*1250*tt(.09)),.005,.02),b,.05)
b=S[4]
while b<S[6]-.1:add(fx,fade(np.sin(2*np.pi*(620+180*np.sin(2*np.pi*2.4*tt(.4)))*tt(.4)),.02,.05),b,.05);b+=.55
add(fx,lp(rg.standard_normal(int(2.6*SR)),130)*fade(np.ones(int(2.6*SR)),.4,.3),S[5],1.0)
for i in range(3):add(fx,hit(.8),L('L4',i),.42)
# impact -> silence wash
add(fx,hit(2.2),t5-.14,.55);add(fx,whoosh(1.5,250,2500),t5-.05,.22);t=tt(2.2);add(fx,sum(np.sin(2*np.pi*q*t+i)*np.exp(-t*1.4) for i,q in enumerate((1760,2217,2637,3520)))*np.minimum(1,t/.2),t5+.05,.018)
for i in range(3):
    t=tt(1.3);add(fx,np.sin(2*np.pi*1050*t)*np.exp(-t*4)*np.minimum(1,t/.004),S[12]+.15+i*.95,.10)
add(fx,noise(S[13]-S[12],40,260),S[12],.35);add(fx,hit(1.4),S[13]-.35,.35)
pops=[S[3]+.1,S[3]+.6,S[13]+.6,S[14]+.75,S[16]+.3,S[27]+.7,S[45]+.2,S[46]+.2,S[47]+1.6,S[48]+1.3,S[50]+1.3,S[52]+.5,S[52]+1.9]+[S[15]+.12*i for i in range(7)]+[S[60]+.08*i for i in range(5)]
for i,x in enumerate(pops):add(fx,pop(420+60*(i%5)),x,.16)
rng2=np.random.default_rng(4)
for i in range(12):add(fx,pop(360+50*(i%6)),S[62]+.5+rng2.random()*1.2,.09)
Q=[(L('L8')+.2,L('L10',11)),(L('L12')+.1,L('L13',3)),(L('L19',1),L('L20',10)),(L('L28')+.1,L('L29',19))]
for a,b in Q:add(fx,pop(300,900,.16),a,.24);add(fx,ding(),b+.1,.13)
for a in(19,20,21,24):
    d=(S[a+1]-S[a])
    for i in range(int(d/.17)):add(fx,bp(rg.standard_normal(int(.12*SR)),2500,7000)*np.sin(np.pi*tt(.12)/.12),S[a]+i*.17,.045,.2)
for i in range(18):add(fx,hat(.03),S[22]+.4+i*.06,.13)
for i in range(5):add(fx,wood(),S[28]+.75+i*.17,.22)
add(fx,ding(),L('L14',16)+.05,.10)
add(fx,wood(.2),S[30]+.6,.75);add(fx,fade(sum(np.sin(2*np.pi*q*tt(.5))*np.exp(-tt(.5)*14) for q in(2100,3170,4400)),.001,.1),S[30]+.6,.10)
add(fx,hit(),S[33],.5);add(fx,wood(.15),S[33],.4)
t=tt(S[36]-S[35]);add(fx,fade(lp(np.sign(np.sin(2*np.pi*46*t+2*np.sin(2*np.pi*9*t))),500),.2,.25),S[35],.12)
add(fx,hit(1.0),S[37]+.45,.45);[add(fx,wood(),S[37]+.4+i*.07,.3) for i in range(4)];add(fx,noise(S[39]-S[36],3500,5200),S[36],.03)
for a,b0,b1 in((45,1.35,2.2),(46,.65,1.5)):add(fx,bp(rg.standard_normal(int((b1-b0)*SR)),1800,6000)*np.sin(np.pi*tt(b1-b0)[:int((b1-b0)*SR)]/(b1-b0)),S[a]+b0,.12)
add(fx,whoosh(.6,150,900),S[47]+1.45,.3);add(fx,noise(S[51]-S[50],250,1100),S[50],.22)
d=1.9;t=tt(d);add(fx,fade(np.sin(2*np.pi*(900*t-190*t*t))*(.6+.4*np.sin(2*np.pi*11*t)),.1,.3),S[53]+1.0,.05)
for i in range(14):add(fx,pop(330+45*i,700,.09),S[54]+1.35+(i+1)/14,.17)
add(fx,whoosh(1.3,200,2600),S[58]+.45,.32);t=tt(1.0);add(fx,fade(np.sin(2*np.pi*(260*t+230*t*t)),.05,.2),S[59]+.1,.06)
add(fx,whoosh(1.4,200,3000),S[62]+2.0,.22)
# reverb on fx+music lightly
ir=rg.standard_normal((int(1.3*SR),2))*np.exp(-np.arange(int(1.3*SR))/SR*4.5)[:,None];ir/=np.sqrt((ir**2).sum(0))
def rev(b,g):return b+g*np.stack([lp(fftconvolve(b[:,c],ir[:,c])[:len(b)],5000) for c in(0,1)],1)
mus=rev(mus,.35)[:N];fx=rev(fx,.22)[:N]
v,sr=sf.read('narr.wav');assert sr==24000
from scipy.signal import resample_poly
v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N]
env=np.sqrt(np.maximum(1e-9,lp(v**2,5)));duck=1-.55*np.clip(env/.06,0,1)
mus*=duck[:,None];n=int(.02*SR);mus[-n:]*=np.linspace(1,0,n)[:,None]
sf.write('voice48.wav',v,SR);sf.write('bed.wav',np.clip(mus*.24+fx*.5,-1,1),SR);print(D,abs(mus).max(),abs(fx).max(),np.sqrt((mus**2).mean()),np.sqrt((v**2).mean()))
