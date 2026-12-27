# narr.wav + timing.json + shots.json -> voice48.wav + bed.wav   (muusig + sound effects, dhammaan numpy)
import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
SR=48000;T=json.load(open('timing.json'));SH,END=json.load(open('shots.json'));D=END;N=int(D*SR);S=[q[0] for q in SH]
W={}
for w,t,l in T['words']:W.setdefault(l,[]).append(t)
L=lambda k,i=0:W[k][i]
rg=np.random.default_rng(7);mus=np.zeros((N+SR*5,2));fx=np.zeros((N+SR*5,2));dry=np.zeros((N+SR*5,2))
def add(b,x,t,g=1,pan=0):
    i=max(0,int(t*SR));x=x[:len(b)-i];b[i:i+len(x),0]+=x*g*(1-max(0,pan));b[i:i+len(x),1]+=x*g*(1+min(0,pan))
tt=lambda d:np.arange(int(d*SR))/SR
wn=lambda d:rg.standard_normal(int(d*SR))
def bp(x,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f):return sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
def hp(x,f):return sosfilt(butter(2,f,'high',fs=SR,output='sos'),x)
def fade(x,a=.01,r=.05):
    x=x.copy();n=max(1,int(a*SR));m=max(1,int(r*SR));x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m);return x
f=lambda m:440*2**((m-69)/12)
# --- instruments
def box(m,d=1.8):   # music box
    t=tt(d);w=f(m)*(1+.0015*np.sin(2*np.pi*5*t));p=2*np.pi*np.cumsum(w)/SR;return (np.sin(p)*np.exp(-t*3)+.5*np.sin(3.01*p)*np.exp(-t*7)+.22*np.sin(5.4*p)*np.exp(-t*14))*np.minimum(1,t/.002)
def strings(ms,d,c=1500,a=.5,r=.6,trem=0):
    t=tt(d);x=0
    for m in ms:
        for q in(-.004,-.0015,.0015,.004):
            ph=(f(m)*(1+q)*t+rg.random())%1;x=x+(2*ph-1)
    x=lp(lp(x/len(ms)/4,c),c*1.6)
    if trem:x*=.65+.35*np.sin(2*np.pi*trem*t)
    return fade(x,min(a,d/2.1),min(r,d/2.1))
def drone(m,d):
    t=tt(d);x=np.sin(2*np.pi*f(m)*t)+.45*np.sin(2*np.pi*f(m)*2.003*t)+.25*np.sin(2*np.pi*f(m)*3.01*t+np.sin(t*.7));return fade(x*(1+.18*np.sin(2*np.pi*.21*t)),min(1,d/3),min(1,d/3))*.5
def heart():
    t=tt(.42);return np.sin(2*np.pi*(42*t+70*(1-np.exp(-t*32))/32))*np.exp(-t*12)
def boom(d=2.4,lo=34):
    t=tt(d);return np.sin(2*np.pi*(lo*t+110*(1-np.exp(-t*14))/14))*np.exp(-t*2.3)+.4*lp(wn(d),700)*np.exp(-t*8)+.25*bp(wn(d),1500,5000)*np.exp(-t*26)
def tick(hi):
    t=tt(.09);return (bp(wn(.09),2200 if hi else 1500,6000)*np.exp(-t*110)+.55*np.sin(2*np.pi*(1900 if hi else 1300)*t)*np.exp(-t*90))
def bong(m=50):
    t=tt(3.2);return sum(g*np.sin(2*np.pi*f(m)*r*t)*np.exp(-t*k) for r,g,k in((.5,.5,1),(1,1,1.3),(1.19,.5,1.8),(1.5,.4,2.2),(2,.45,2.6),(2.74,.25,4),(3.76,.16,6)))*np.minimum(1,t/.003)
def whoosh(d=.4,lo=300,hi=3800):
    x=wn(d);t=tt(d);e=np.sin(np.pi*np.clip(t/d,0,1))**2;a=bp(x,lo,lo*3);b=bp(x,hi/3,hi);m=np.sin(np.pi*t/d);return (a*(1-m)+b*m)*e
def riser(d):
    t=tt(d);u=t/d;x=np.sin(2*np.pi*(70*t+300*d*u**3/3))*u**2*.4+bp(wn(d),700,5500)*u**3*.6+.25*lp(np.sign(np.sin(2*np.pi*(110*t+120*d*u**2/2))),1500)*u**2;return fade(x,.05,.015)
def suck(d=.5):return fade((bp(wn(d),500,5000)*np.linspace(0,1,int(d*SR))**4),.01,.004)
def knock(k=0):   # glass
    t=tt(.7);g=sum(a*np.sin(2*np.pi*q*(1+.01*k)*t)*np.exp(-t*r) for q,a,r in((640,.7,26),(1180,.5,34),(2350,.35,40),(3920,.22,55),(5200,.12,60)));return g*np.minimum(1,t/.0008)+.8*lp(wn(.7),500)*np.exp(-t*45)+.35*np.sin(2*np.pi*120*t)*np.exp(-t*30)
def thud(d=.35):
    t=tt(d);return np.sin(2*np.pi*(62*t+60*(1-np.exp(-t*30))/30))*np.exp(-t*14)+.6*lp(wn(d),600)*np.exp(-t*22)
def cloth(d=.35):
    t=tt(d);return bp(wn(d),900,6500)*np.sin(np.pi*np.clip(t/d,0,1))**1.5*(.6+.4*np.sin(2*np.pi*31*t))
def crunch():
    x=np.zeros(int(.22*SR));
    for i in range(26):
        k=int(rg.random()**1.3*.17*SR);n=int(.012*SR);x[k:k+n]+=rg.standard_normal(n)*np.exp(-np.arange(n)/n*5)*(.4+rg.random())
    return bp(x,900,5200)*1.6+.4*lp(wn(.22),300)*np.exp(-tt(.22)*20)
def creak(d):
    t=tt(d);fr=95+60*np.sin(np.pi*t/d)+18*np.sin(2*np.pi*3.1*t);p=np.cumsum(fr)/SR;x=((p%1)<.12)*1.-.12;return fade(bp(x*(.7+.6*rg.standard_normal(len(t))*.3),500,2600)*np.sin(np.pi*t/d)**.6,.03,.08)
def wind(d,g=1):
    t=tt(d);x=wn(d);a=bp(x,160,520);b=bp(x,520,1300);m=.5+.5*np.sin(2*np.pi*.19*t+rg.random()*6)*np.sin(2*np.pi*.07*t+1);return fade(a*(1-m*.4)+b*m*.7,min(.3,d/4),min(.35,d/4))*g
def shimmer(d=1.2,up=1):
    x=np.zeros(int(d*SR))
    for i in range(12):
        k=int(i*.045*SR);n=box([81,84,88,93,96,100][i%6]+(12 if i>7 else 0),.7);n=n[:len(x)-k];x[k:k+len(n)]+=n*(.4+.05*i)
    return fade(x,.03,.4)
def sting(d=2.2,b=50):
    return strings([b,b+1,b+6,b+13,b+19,b+20],d,4200,.004,d*.75,11)*1.3
def ring(d=2,q=3150):
    t=tt(d);return fade(np.sin(2*np.pi*q*t)+.4*np.sin(2*np.pi*q*1.007*t),.25,d*.5)
# ================= music
t6=L('L6');cd0=L('L15');cd1=L('L37',4)
# 1. hook 0-11.4 : drone + heart, tension from the first frame
add(mus,boom(2.6),0,.8);add(mus,drone(26,t6+.4),0,.9);add(mus,strings([50,57],4.6,900,.2,.4),0,.55);add(mus,strings([50,56,62],t6-L('L3'),1100,.3,.2,6),L('L3')-.05,.55)
t=.0;i=0
while t<L('L5')-.1:add(mus,heart(),t,.8);add(mus,heart(),t+.19,.45);t+=max(.46,.92-.05*i);i+=1
add(mus,riser(2.0),S[9]-2.0+.48,.55);add(mus,boom(2.4),S[9]+.48,.95);add(mus,sting(1.5,49),S[9]+.48,.42)
# 2. family : music box, every name a note, last one wrong
for m,x in zip([74,77,81,86],[S[10],S[11],S[12],S[13]]):add(mus,box(m,2),x+.02,.36,.2);add(mus,box(m-12,2),x+.02,.2,-.2)
add(mus,box(87,2.4),S[14]+.25,.36);add(mus,box(80,2.4),S[14]+.27,.28);add(mus,drone(26,3.6),t6,.55)
add(mus,strings([50,53,57],S[16]-t6,900,.4,.4),t6,.28)
add(mus,drone(26,L('L10')-S[15]+.3),S[15]-.1,.95);add(mus,suck(.7),S[16]-.72,.35);add(mus,boom(2.4),S[16]+.62,.7)
add(mus,strings([50,51,57],L('L10')-S[17],1000,.5,.4,5),S[17],.5);t=S[17]
while t<S[21]-.2:add(mus,heart(),t,.62);add(mus,heart(),t+.2,.34);t+=.86
# 3. memory : warm box waltz that detunes and dies
def waltz(t0,t1,sour=0,g=.2,step=.21):
    M=[69,74,78,81,78,74, 67,71,74,79,74,71, 69,73,76,81,76,73, 66,69,74,78,74,69];k=0;t=t0
    while t<t1-.1:
        m=M[k%len(M)];u=(t-t0)/(t1-t0);add(mus,box(m+12-(sour*u*1.0),1.3),t,g*(1.25 if k%3==0 else .8),(-1)**k*.35);k+=1;t+=step*(1+sour*.5*u)
waltz(S[21]+.05,S[23]);add(mus,strings([50,57,62,66],S[23]-S[21]+.3,1500,.4,.3),S[21],.42)
waltz(S[23],S[24]+.5,1.4);add(mus,suck(.6),S[24]-.05,.5);add(mus,boom(2.2),S[24]+.5,.75);add(mus,ring(1.6,2380),S[24]+.4,.018)
# 4. Hales
add(mus,drone(24,S[31]-S[25]+1.4),S[25]-.05,.95);add(mus,strings([48,55,60,63],S[31]-S[25],1100,.6,.3),S[25],.55);add(mus,strings([72,75],S[31]-S[27],2200,.6,.4,5.5),S[27],.2)
for k,m in enumerate([75,74,72,67,68,67,63,62]):add(mus,box(m,2),S[25]+.1+k*.84,.17,(-1)**k*.4)
z=L('L14',7);add(mus,suck(.8),z-.82,.6);add(mus,boom(2.6,30),z-.02,1.05);add(mus,sting(1.8,47),z-.02,.3)
# 5. countdown bed : 124 -> 156 bpm pulse, layers join as time runs out
CH=[(38,[62,65,69]),(34,[58,62,65]),(36,[60,63,67]),(33,[57,61,64])]
stops=[(L('L20b')-.02,L('L21')+.15),(L('L21',4)-.05,L('L23',4)+.1),(L('L31')-.55,L('L32')),(L('L33')-.1,L('L33',5)),(L('L34',11),L('L35')-.05)]
quiet=lambda x:any(a<=x<b for a,b in stops)
t=cd0;k=0
while t<cd1-.4:
    u=(t-cd0)/(cd1-cd0);q=60/(122+36*u)/2;r,c=CH[(k//8)%4]
    if not quiet(t):
        e=k%8;add(mus,heart(),t,.62) if e in(0,3,6) else None
        add(mus,strings([r+12],q*1.05,700+1100*u,.006,q*.5),t,.42+.16*u,.15*(-1)**k)      # low staccato
        if u>.18 and k%2:add(mus,strings([c[(k//2)%3]+12],q*.9,2200,.005,q*.6),t,.20+.12*u,-.3)
        if u>.5:add(mus,hp(wn(.05),7000)*np.exp(-tt(.05)*90),t,.05+.05*u,.3)
    t+=q;k+=1
for a,b in((cd0,L('L20b')),(L('L24'),L('L31')-.5),(L('L35'),cd1)):
    x=a;j=0
    while x<b-.3:
        d=min(3.0,b-x);r,c=CH[j%4];add(mus,strings(c,d+.35,1000+j*60,.35,.4),x,.36);add(mus,drone(r-12,d+.3),x,.55);x+=d;j+=1
# real clock ticking the whole countdown
t=cd0;k=0
while t<cd1-.1:
    if not(L('L22')-.1<t<L('L23')):add(dry,tick(k%2),t,.17 if t<L('L35') else .30,.25*(-1)**k)
    t+=.5 if t<L('L35') else .335;k+=1
for a in('L15','L19','L24','L35'):add(fx,bong(57),L(a)-.05,.26)
add(fx,bong(57),L('L27',2)-.05,.26)
# L20b cole whispers : air drops out
add(mus,drone(25,L('L21')-L('L20b')+.8),L('L20b'),.8);add(mus,strings([61,62],2.3,1500,.5,.5,4.5),L('L20b'),.32)
# L21-L23 window
add(mus,riser(1.35),L('L21')+.05,.42);add(mus,drone(24,4.8),L('L21',4),1.0)
for i in range(5):
    x=S[49+i]+.01;add(fx,knock(i),x,.55+.09*i,[.3,-.3,.2,-.2,0][i]);add(mus,boom(1.2,40),x,.30+.10*i);add(mus,strings([60+i*2,61+i*2],.6,2600,.004,.4,12),x,.18+.05*i)
add(mus,sting(2.0,51),L('L23')+.02,.42);add(mus,suck(.7),L('L24')-.75,.4)
# L25 grandpa carving : box returns
waltz(S[60],S[62]-.05,.35,.10,.24)
for i in range(6):add(fx,cloth(.13),S[60]+.15+i*.26,.22,.2)
# coats
add(fx,cloth(.4),S[66]+.45,.5,-.3);add(fx,cloth(.4),S[66]+1.15,.5,.1)
for i in(67,68,69):add(fx,cloth(.32),S[i]+.02,.55,[-.3,0,.3][i-67]);add(fx,thud(),S[i]+.24,.55);add(mus,boom(.9,46),S[i],.45)
add(fx,cloth(.3),S[71]+.25,.35)
# L30/31  Cole
add(mus,riser(1.25),L('L30')+.05,.6);add(fx,cloth(.5),S[72]+.35,.5);x=L('L31');add(mus,boom(2.8,31),x+.13,1.15);add(mus,sting(1.3,46),x+.13,.34);add(mus,ring(2.6,3150),x+.2,.02)
# L32 no hook
add(mus,drone(23,L('L33',5)-L('L32')+.4),L('L32'),.9);add(mus,strings([59,60],2.6,1700,1.2,.2,5),L('L32')+.1,.34);x=L('L32',9);add(mus,boom(2.6,30),x-.02,1.0);add(mus,strings([47,53,59,60],2.8,1300,.02,1.5),x,.6)
for i in range(4):add(fx,thud(.3),S[78]+.62+i*.06,.32,[-.5,.5,-.2,.2][i])      # one step back
# L34 it's me
add(mus,strings([57,62,65],L('L34',11)-L('L34'),1700,.05,.3,6),L('L34'),.42);add(mus,drone(26,L('L35')-L('L34')+.2),L('L34'),.8);add(mus,strings([69,70],L('L35')-L('L34',9),1900,.8,.3,4),L('L34',9),.26)
# door
add(fx,creak(.75),S[85]+.12,.42,.3);add(fx,wind(cd1-S[85]+.2),S[85]+.3,.5)
for k,m in enumerate([74,72,70,69,65,64,62]):add(mus,box(m,2.2),S[87]+k*.43,.24,(-1)**k*.3)
for i in range(4):add(fx,crunch(),S[89]+.12+i*.27,.5,(-1)**i*.2)
x=S[90]+.44;add(mus,riser(.9),x-.92,.3);add(fx,boom(1.6,48),x,.95);add(fx,thud(.3),x,.9);add(dry,bp(wn(.05),1500,6000)*np.exp(-tt(.05)*120),x+.30,.5);add(dry,bp(wn(.05),900,4000)*np.exp(-tt(.05)*100),x+.37,.5)
# 6. outside
add(fx,wind(END-S[90]-.1),S[90]+.5,.42);add(mus,drone(26,S[96]-S[91]+.6),S[91],.75)
x=L('L37',11);add(mus,sting(1.0,55),x-.02,.22);add(mus,boom(1.5,40),x-.02,.55)
waltz(S[93]+.05,S[95]+.6,.3,.15,.27);add(mus,strings([50,57,62,65],S[96]-S[93],1300,.5,.5),S[93],.46)
add(mus,strings([50,51,57,58],S[98]-S[96],1200,.6,.05,6),S[96],.6);add(mus,riser(S[98]-S[96]),S[96],.5);add(fx,cloth(.5),S[97]+.10,.5,.2);add(fx,cloth(.45),S[97]+.52,.5,-.2)
t=tt(.5);add(fx,fade(np.sin(2*np.pi*(900*t+500*t*t))*(.5+.5*np.sin(2*np.pi*27*t)),.05,.1),S[97]+.4,.03)
x=S[98];add(mus,boom(2.8,30),x,1.15);add(mus,sting(1.8,48),x,.42)
add(mus,drone(25,S[101]-x),x+.2,.9);add(mus,strings([61,62,68],S[101]-S[99],1400,.8,.1,5),S[99],.42);x=L('L41',9);add(mus,boom(2,33),x,.7)
# run to the window : hearts race
t=S[101];g=.7
while t<S[106]-.3:add(mus,heart(),t,g);add(mus,heart(),t+.12,g*.55);t+=.31
for i in range(6):add(fx,crunch(),S[101]+.05+i*.165,.5,(-1)**i*.25)
add(mus,strings([50,57],S[106]-S[101],2000,.05,.1,14),S[101],.5);add(mus,riser(S[106]-S[101]),S[101],.55)
for m,x in zip([74,77,81,86],S[102:106]):add(mus,box(m,1.6),x+.02,.32);add(mus,boom(.8,48),x,.38)
# AND ME
x=S[106];add(mus,suck(.22),x-.22,.5);add(mus,boom(3.2,28),x,1.25);add(mus,sting(2.6,50),x,.72);add(mus,ring(3,3150),x+.3,.022);add(mus,box(87,2.5),x+.02,.4)
add(mus,drone(24,S[111]-x),x+.4,1.0);add(mus,strings([48,49,55,61],S[111]-S[107],1200,.7,.3,5),S[107],.5)
for i in range(5):add(fx,tick(1),S[109]+.12+i*.16,.2);add(mus,box([74,77,81,86,87][i],1.2),S[109]+.12+i*.16,.17)
add(fx,creak(.6),S[110]+.05,.3,.3);x=S[111];add(mus,suck(.5),x-.5,.5);add(mus,boom(2.6,30),x,1.1);add(mus,sting(1.2,49),x,.4)
add(mus,strings([60,61,67],S[113]-S[112],1500,.3,.4,5),S[112],.45);add(mus,drone(23,S[114]-S[112]+.9),S[112],1.0)
# GOOD. everyone's home.
add(fx,creak(.4),S[113]+.1,.25);add(fx,thud(),S[113]+.56,.7)
for k,m in enumerate([74,78,81]):add(mus,box(m,1.6),S[114]+.05+k*.24,.3)
x=S[114]+.92
for q in(.78,.85):add(dry,bp(wn(.04),2000,9000)*np.exp(-tt(.04)*140),S[114]+q,.25)
add(dry,thud(.2),x,.8);add(dry,bp(wn(.05),1200,6000)*np.exp(-tt(.05)*110),x,.6)
add(mus,boom(2.0,27),x+.01,1.2);add(mus,drone(23,1.5),x,1.1);add(mus,box(87,1.5),x+.33,.5);add(mus,sting(1.0,52),x+.33,.45)
# ================= other fx
for a,b,g in((0,2,.55),(4,6,.5),(25,32,.5),(54,55,.6)):add(fx,wind(S[b]-S[a]+.15),S[a],g)
for x in(S[2]+.1,):add(fx,bong(50),x,.34)
for x in(S[2]+.1,S[2]+.6):add(dry,tick(0),x,.3)
add(fx,suck(.35),S[4]-.02,.4);add(mus,sting(.9,54),S[4]+.36,.26);add(fx,creak(.35),S[5],.3);add(fx,thud(),S[5]+1.2,.7);add(fx,crunch(),S[5]+1.22,.6)
add(fx,thud(),S[7]+1.0,.8)
for i in range(5):add(dry,thud(.16),S[9]+.02+i*.115,.32,[-.4,.4,-.3,.3,0][i])
add(fx,shimmer(),S[21]-.2,.12);add(fx,shimmer(),S[36]-.2,.10);add(fx,shimmer(),S[60]-.2,.08)
t=tt(1.5);add(fx,fade(bp(wn(1.5),3000,8000)*(np.sin(2*np.pi*13*t)>.6),.1,.3),S[21]+.1,.05)          # bike chain
add(fx,creak(.5),S[27]-.1,.3);add(fx,boom(1.0,50),S[27]+.62,.6);add(fx,crunch(),S[27]+.55,.6)
# Cole hums
x=S[39]+.05
for m,d in((69,.3),(71,.22),(74,.42),(71,.26)):
    t=tt(d+.08);p=2*np.pi*np.cumsum(f(m-12)*(1+.008*np.sin(2*np.pi*5.5*t)))/SR;add(fx,fade(np.sin(p)+.35*np.sin(2*p)+.12*np.sin(3*p),.05,.07),x,.12,-.2);x+=d
cut=[1,3,7,8,17,20,26,29,30,33,34,38,40,42,43,44,45,46,55,56,58,59,62,63,70,74,76,79,80,81,82,86,87,95,107,108,112]
for j,i in enumerate(cut):add(fx,whoosh(.28+.08*(j%3)),S[i]-.14,[.22,.15,.18][j%3],[-.45,.45,0][j%3])
# --- space
ir=rg.standard_normal((int(1.9*SR),2))*np.exp(-np.arange(int(1.9*SR))/SR*3.4)[:,None];ir/=np.sqrt((ir**2).sum(0))
def rev(b,g):return b+g*np.stack([hp(lp(fftconvolve(b[:,c],ir[:,c])[:len(b)],4500),160) for c in(0,1)],1)
mus=rev(mus,.34)[:N];fx=(rev(fx,.28)+dry)[:N]
v,sr=sf.read(__import__('os').environ.get('NARR','narr.wav'))
v=resample_poly(v,SR//sr,1);v=np.pad(v,(0,max(0,N-len(v))))[:N]
env=np.sqrt(np.maximum(1e-9,lp(v**2,5)));duck=1-.5*np.clip(env/.06,0,1);mus*=duck[:,None];fx*=(1-.25*np.clip(env/.06,0,1))[:,None]
bed=mus*.26+fx*.42;pk=abs(bed).max();bed=np.tanh(bed*1.0);n=int(.06*SR);bed[-n:]*=np.linspace(1,0,n)[:,None]
sf.write('voice48.wav',v,SR);sf.write('bed.wav',bed,SR);print('dur',D,'peak',pk,'rms mus',np.sqrt((mus**2).mean())*.26,'fx',np.sqrt((fx**2).mean())*.42)
