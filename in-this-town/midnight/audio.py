# narr.wav + timing.json + shots.json (cwd) -> voice48.wav + bed.wav. Instruments come from ../audio.py
import os,json
H=os.path.dirname(os.path.abspath(__file__));exec(open(H+'/../audio.py').read().split('# ================= music')[0])
Z={q[2]:q[0] for q in SH};Y={q[2]:q[1] for q in SH}
s=lambda l,i=0:Z[f'{l}.{i}'];e=lambda l,i=0:s(l,i)+Y[f'{l}.{i}']
# --- extra sounds
def wood(k=0):
    t=tt(.5);return sum(a*np.sin(2*np.pi*q*(1+.015*k)*t)*np.exp(-t*r) for q,a,r in((118,1,16),(205,.8,22),(390,.5,34),(760,.25,60)))*np.minimum(1,t/.0008)+.9*lp(wn(.5),900)*np.exp(-t*48)
def engine(d,a=62,b=62,g=1):
    t=tt(d);f0=np.linspace(a,b,len(t))*(1+.02*np.sin(2*np.pi*5.3*t));p=np.cumsum(f0)/SR;x=2*(p%1)-1+.7*(2*((p*.5)%1)-1)+.4*np.sin(2*np.pi*p*3);return fade(lp(x,420)*(.8+.2*np.sin(2*np.pi*p*.5))+.5*bp(wn(d),120,700),min(.12,d/4),min(.18,d/4))*.5*g
def skid(d=.9):
    t=tt(d);fr=1150-380*t/d+40*np.sin(2*np.pi*23*t);p=2*np.pi*np.cumsum(fr)/SR;return fade((np.sin(p)+.6*np.sin(1.51*p)+.4*np.sin(2.02*p))*.25*np.exp(-t*1.3)+bp(wn(d),700,3500)*.5*np.exp(-t*1.6),.02,.2)
def bolt():
    t=tt(.22);return bp(wn(.22),1400,5200)*np.exp(-t*26)*.6+np.sin(2*np.pi*1720*t)*np.exp(-t*38)*.35+np.sin(2*np.pi*240*t)*np.exp(-t*40)*.8
def switch():
    t=tt(.12);return bp(wn(.12),900,5000)*np.exp(-t*90)+.7*np.sin(2*np.pi*150*t)*np.exp(-t*45)
def jingle(d=.5):
    x=np.zeros(int(d*SR))
    for i in range(14):
        k=int(rg.random()*d*.7*SR);n=int(.14*SR);q=3200+rg.random()*4200;tq=np.arange(n)/SR;y=np.sin(2*np.pi*q*tq)*np.exp(-tq*42);x[k:k+n]+=y[:len(x)-k]*(.3+rg.random()*.7)
    return x*.5
def ringtone(d=.55):
    t=tt(d);p=(t*18)%1;return fade((np.sin(2*np.pi*1245*t)*(p<.5)+np.sin(2*np.pi*1568*t)*(p>=.5))*.6+.25*np.sin(2*np.pi*2490*t),.01,.05)
def buzz(d=.55):
    t=tt(d);return fade(lp(np.sign(np.sin(2*np.pi*148*t)),900)*.6+.3*bp(wn(d),200,900),.02,.05)
def beep(q,d=.16):return fade(np.sin(2*np.pi*q*tt(d))+.2*np.sin(4*np.pi*q*tt(d)),.006,.02)
def write(d):
    t=tt(d);return fade(bp(wn(d),2400,7500)*(.35+.65*np.abs(np.sin(2*np.pi*(7.5*t+.6*np.sin(9*t))))),.01,.04)
def brush(d):
    t=tt(d);return bp(wn(d),700,4200)*np.sin(np.pi*np.clip(t/d,0,1))**.8
def rip(d=.35):
    t=tt(d);return fade(bp(wn(d),1200,8500)*(rg.random(len(t))>.35)*(.4+.6*np.abs(np.sin(2*np.pi*38*t))),.005,.06)
def crickets(d):
    t=tt(d);return fade(sum(np.sin(2*np.pi*q*t)*np.maximum(0,np.sin(2*np.pi*r*t+a))**6*(np.sin(2*np.pi*b*t+a)>-.2) for q,r,b,a in((4300,17,.9,0),(4750,15,.7,2))),.2,.3)*.4
def birds(d):
    x=np.zeros(int(d*SR));k=0
    while k<d-.3:
        n=.09+rg.random()*.08;t=tt(n);q=2600+rg.random()*1500;y=np.sin(2*np.pi*(q*t+(rg.random()-.3)*9000*t*t))*np.sin(np.pi*t/n);i=int(k*SR);x[i:i+len(y)]+=y;k+=n+(.05 if rg.random()>.4 else .3+rg.random()*.4)
    return x*.4
def static(d):return fade(bp(wn(d),900,3400)*(.5+.5*np.sin(2*np.pi*3.1*tt(d))*np.sin(2*np.pi*7.7*tt(d))),.05,.08)
def drip():
    t=tt(.25);return np.sin(2*np.pi*(700*t+2600*t*t))*np.exp(-t*24)
def beat(a,b,step=.86,g=.6):
    t=a
    while t<b-.15:add(mus,heart(),t,g);add(mus,heart(),t+.19*min(1,step/.8),g*.55);t+=step
def pulse(a,b,bpm=128,root=(38,34,36,33),g=.42,up=0):
    t=a;k=0;q=60/bpm/2
    while t<b-.08:
        r=root[(k//8)%len(root)];u=(t-a)/(b-a);add(mus,strings([r],q*1.05,800+900*u,.006,q*.5),t,g*(1+.4*u),.12*(-1)**k)
        if k%8 in(0,3,6):add(mus,heart(),t,.62)
        if up and k%2:add(mus,strings([r+24+(0,3,7)[(k//2)%3]],q*.9,2300,.005,q*.6),t,up*(.6+.6*u),-.3)
        t+=q;k+=1
def box_line(ms,a,step,g=.24,d=2.0):
    for k,m in enumerate(ms):add(mus,box(m,d),a+k*step,g,(-1)**k*.3)
TH=[74,77,81,80]                                             # the girl's four notes; the last one is wrong
hit=lambda x,g=1,b=49,sg=.4:(add(mus,boom(2.4,32),x,g),add(mus,sting(1.5,b),x,sg))
# ================= 1. the rule
add(mus,boom(2.6),0,.85);add(mus,drone(26,s('A4')+.3),0,.95);add(mus,strings([50,57],2.4,900,.05,.4),0,.5);add(fx,wind(5),0,.35)
beat(.05,s('A3'),.62,.75);add(mus,suck(.5),s('A1',8)-.05,.4);add(fx,bong(50),L('A1',9),.5);add(mus,boom(2,36),L('A1',9),.75)
add(mus,strings([61,62],s('A4')-s('A2'),1700,.4,.3,6),s('A2'),.34);box_line(TH,s('A3')+.1,.30,.22)
# ================= 2. 11:59
t=s('A4');k=0
while t<s('A7',4):add(dry,tick(k%2),t,.26,.25*(-1)**k);t+=.36;k+=1
pulse(s('A4'),s('A7',4),132,(38,38,34,33),.36,.10);add(mus,riser(1.6),s('A4',6)-1.6,.35);add(mus,boom(2,36),s('A4',6),.6);add(fx,bong(55),L('A4',4),.3)
for i in range(9):add(fx,crunch(),s('A4',6)+i*.14,.30*(1-i*.08),(-1)**i*.4)
t=tt(.6);add(fx,fade(bp(wn(.6),300,2600)*(.4+.6*(np.sin(2*np.pi*21*t)>0)),.02,.05),s('A5')+.02,.62,-.3);add(fx,thud(),s('A5')+.55,.85,-.2);add(dry,switch(),s('A5')+.2,.35)
for i in range(7):add(dry,switch(),s('A6')+.04+i*.094,.42,(-.5,.5,-.4,.4,-.25,.25,0)[i]);add(mus,boom(.7,44),s('A6')+.04+i*.094,.22)
add(fx,creak(.35),s('A7')+.02,.35);add(fx,thud(.4),s('A7')+.30,1.0)
for i in range(3):add(dry,bolt(),s('A7',4)+.10+i*.17,.75,(-.2,0,.2)[i])
add(mus,boom(2.4,33),s('A7',4)+.46,.75)
# ================= 3. nobody talks
add(mus,drone(25,s('A8')-s('B1')+.4),s('B1'),.95);add(mus,strings([60,61,67],s('A8')-s('B1'),1300,.5,.4,5),s('B1'),.36);add(fx,wind(s('A8')-s('B2')+.3),s('B2'),.55);add(fx,creak(.7),s('B2')+.35,.22,-.4);box_line(TH,s('B2',5)+.25,.33,.20)
# ================= 4. Daniel
add(mus,strings([50,57,62,65],s('B3')-s('A8'),1400,.15,.3),s('A8'),.42);box_line([69,74,77,81,77],s('A8')+.02,.27,.22);pulse(s('A8',3),s('B3'),112,(38,41),.24)
add(fx,rip(),s('A8',8)+.46,.75,-.2);add(fx,cloth(.4),s('A8',8)+.75,.5);add(mus,boom(2,36),s('A8',8)+.5,.7)
# dream
add(mus,suck(.5),s('B3')-.45,.35);add(mus,drone(24,s('A9')-s('B3')+.2),s('B3'),1.0);add(mus,strings([57,58,64],s('A9')-s('B3'),1000,.6,.2,3.5),s('B3'),.45);add(fx,wind(s('A9')-s('B3',7)),s('B3',7),.8);box_line([81,77,74,68,81,77,74,68],s('B3')+.2,.36,.18,2.6);beat(s('B3',7),s('A9'),.70,.7);add(mus,riser(1.35),s('A9')-1.36,.55)
nd,_=sf.read('v/C1.wav');nd=resample_poly(nd[:int(.55*48000)],1,1);nd=fade(nd,.02,.12)                 # the child's voice says his name
for i,(dx,g,pn) in enumerate(((-.05,.5,-.6),(.17,.42,.6),(.36,.34,-.3),(.52,.28,.35),(.66,.22,0))):add(mus,np.concatenate([nd,np.zeros(9000)])[:len(nd)+9000],L('B3',16)+dx,g*1.7,pn)
# ================= 5. midnight, the drive
add(mus,boom(2.6,33),s('A9'),.8);t=s('A9');k=0
while t<s('A9',4):add(dry,tick(k%2),t,.30);t+=.30;k+=1
for i in range(3):add(fx,bong(50),L('A9',3)+i*.95,.45-.08*i)
add(dry,jingle(),s('A9',4)+.22,.6);add(fx,cloth(.3),s('A9',4)+.05,.4);add(dry,jingle(.4),s('A9',4)+.5,.4)
a=s('A9',7);add(fx,engine(a-s('A9',4)+.05,40,58,.6),s('A9',4)+.45,.45);add(fx,engine(s('B4')-a+.1,58,84),a,.62);add(fx,engine(s('A10')-s('B4')+.1,76,82,.85),s('B4'),.50);add(fx,engine(s('A11')-s('A10')+.4,82,60,.85),s('A10'),.5)
pulse(a,s('B5'),134,(38,34,36,33),.42,.15);add(mus,strings([50,57,62],s('B4')-a+.1,1500,.1,.2),a,.4);add(mus,boom(2.2,36),s('A9',11),.55);add(fx,whoosh(.7,200,2600),s('A9',11)+.35,.55)
for i,q in enumerate((-27,-19,-11,-3,5)):x=s('B4')+((q+44)/62)*Y['B4.0']*1.02-.12;add(dry,switch(),x,.55,(-1)**i*.5);add(mus,boom(1.0,42),x,.42)
for q,x,g in((880,.05,.18),(740,.2,.18),(587,.35,.2),(392,.5,.26)):add(dry,beep(q,.13),s('B5')+x,g)
add(fx,static(.7),s('B5')+.4,.25);add(mus,suck(.5),s('B5')-.02,.3);pulse(s('B5',0)+.5,s('A10',6),134,(33,33,34,34),.40,.12);add(mus,drone(23,s('A11')-s('B5')),s('B5'),.8)
# ================= 6. the sign
add(mus,riser(Y['A10.6']+.02),s('A10',6),.8);beat(s('A10',6),s('A11'),.36,.75);hit(s('A11'),1.1,48,.5);add(mus,drone(23,s('A13')-s('A11')),s('A11'),1.0);add(mus,strings([59,60,66],s('A12',4)-s('A11'),1500,.7,.1,6),s('A11')+.2,.42);add(fx,wind(s('A13')-s('A11')),s('A11'),.5);beat(s('A11')+.5,s('A12'),.8,.55)
for i,d in((2,.24),(3,.20)):add(fx,brush(d),L('A12',i)-.04,.75,-.2+.2*(i-2));add(mus,boom(1.3,40),L('A12',i),.55);add(mus,strings([50+i,51+i],.35,2200,.005,.25,12),L('A12',i),.28)
add(fx,brush(.24),L('A12',4)-.05,.9);x=L('A12',4)-.02;add(mus,boom(3,27),x,1.3);add(mus,sting(2.0,50),x,.62);add(mus,ring(2.2,3150),x+.35,.02);beat(x+.7,s('A13')-.1,.5,.6)
# ================= 7. he stops, he gets out
add(dry,skid(.95),s('A13')+.02,.55,.1);add(fx,engine(1.0,80,40),s('A13'),.5);add(fx,thud(.4),s('A13')+.78,.8);add(mus,strings([50,51],s('A14')-s('A13'),1500,.02,.2,10),s('A13'),.42)
add(mus,drone(25,s('A15')-s('A14')+.2),s('A14'),.9);add(fx,wind(s('A15')-s('A14')),s('A14'),.55);add(fx,crickets(s('A15')-s('A14')),s('A14'),.12)
for i in range(3):add(fx,crunch(),s('A14')+.08+i*.27,.5,(-1)**i*.2)
add(mus,strings([57,60,63],s('A15')-s('A14',4),1200,.5,.2,4),s('A14',4),.36)
def waltz(t0,t1,sour=0,g=.2,step=.21):
    M_=[69,74,78,81,78,74,67,71,74,79,74,71];k=0;t=t0
    while t<t1-.1:u=(t-t0)/(t1-t0);add(mus,box(M_[k%12]+12-sour*u,1.3),t,g*(1.25 if k%3==0 else .8),(-1)**k*.35);k+=1;t+=step*(1+sour*.5*u)
add(fx,shimmer(),s('A15')-.2,.11);waltz(s('A15')+.03,s('A16'),0,.20);add(mus,strings([50,57,62,66],s('A16')-s('A15'),1500,.2,.2),s('A15'),.40);add(fx,birds(s('A16')-s('A15')),s('A15'),.10)
waltz(s('A16'),e('A16'),1.7,.17,.26);add(mus,drone(24,Y['A16.0']),s('A16'),.9);x=L('A16',6);add(mus,sting(.5,55),x-.02,.5);add(dry,static(.2),x-.02,.4);add(mus,boom(1.6,34),x,.8);nk=nd[::-1];add(mus,nk,x-.05,.5)
# ================= 8. something small
add(mus,suck(.4),s('B6')-.42,.35);add(mus,drone(23,s('A17')-s('B6')),s('B6'),1.0);add(fx,wind(s('A17')-s('B6')),s('B6'),.55)
for i in range(9):add(fx,crunch(),s('B6')+.2+i*.125,.55,.7-i*.12)
add(mus,strings([60,61,66],Y['B6.0'],1700,.6,.1,7),s('B6'),.40);x=s('B6',6);add(mus,boom(2.4,30),x+.05,.95);add(mus,sting(1.2,47),x+.05,.36);box_line(TH,x+.35,.22,.24)
# ================= 9. mirror
a=s('A17');add(dry,skid(.6),a,.42);add(fx,engine(s('A18')-a,60,98),a,.62);pulse(a,s('A18')-.05,146,(38,38,34,33),.46,.17);add(mus,strings([50,57],s('B7',4)-a,1800,.1,.1,14),a,.32)
add(mus,suck(.35),s('B7',4)-.36,.5);hit(s('B7',4),1.0,50,.45);add(mus,strings([62,63,69],Y['B7.4'],1700,.3,.1,7),s('B7',4),.36);add(mus,boom(1.6,34),L('B7',8),.6)
add(mus,riser(s('A18')-s('B7b')),s('B7b'),.75)
for i in range(3):x=s('B7b',3)+.32*i;add(mus,boom(1.4,34+i*3),x,.7+.2*i);add(mus,sting(.4,50+i*3),x,.36+.1*i)
# ================= 10. the photograph
x=s('A18');add(fx,thud(.5),x,.6);add(fx,creak(.42),x+.02,.4,-.3);add(dry,switch(),x+.55,.6);add(fx,thud(),x+.9,.5);add(mus,drone(26,s('A19')-x+.3),x,.8)
t=s('A18',6)-.1;k=0
while t<s('A25'):add(dry,tick(k%2),t,.10,.3*(-1)**k);t+=.5;k+=1
add(mus,strings([57,60,64],s('B8')-s('A18',6)+.2,1100,.6,.4),s('A18',6),.34);box_line(TH,s('A18',6)+.55,.28,.25);add(dry,bolt(),s('B8')+.3,.35);add(mus,boom(2.2,33),L('B8',4),.7);add(mus,strings([61,62,68],s('A19')-s('B8',5),1500,.3,.2,6),s('B8',5),.40);beat(s('B8',5),s('A19'),.55,.55)
x=s('A19');add(dry,switch(),x,.5);add(fx,shimmer(),x-.05,.09);add(mus,drone(24,s('A21')-x),x,.85);add(mus,strings([50,57,60,64],s('A20',6)-x,1200,.5,.2),x,.36);box_line([81,77,74,69,72,76],x+.12,.36,.19)
x=s('A20',6);add(mus,suck(.4),x-.42,.45);hit(x+.02,.95,49,.34);add(mus,strings([59,60],s('B9')-x,1700,.2,.2,6),x,.3)
add(mus,strings([53,57,60],s('A21')-s('B9'),1300,.3,.3,5),s('B9'),.42);beat(s('B9'),s('A22'),.58,.55);add(mus,boom(1.7,35),s('B9',4),.6);add(mus,riser(Y['A21.0']),s('A21'),.45);add(mus,strings([61,62],Y['A21.0'],1800,.5,.05,7),s('A21'),.34)
x=s('A22');add(fx,shimmer(),x-.1,.13);waltz(x+.02,s('A23'),.6,.20,.23);add(mus,strings([50,57,62,65],s('A23')-x,1400,.2,.2),x,.38);add(mus,strings([59,60,65],Y['A23.0'],1700,.3,.05,7),s('A23'),.42);add(mus,suck(.35),s('A23',6)-.36,.5);hit(s('A23',6),1.15,48,.5)
x=s('A24');add(mus,drone(23,Y['A24.0']),x,.9);box_line(TH,x+.1,.25,.27);add(mus,riser(Y['A24.0']*.7),x,.45);x+=Y['A24.0']*.68;add(mus,boom(2.2,30),x,1.1);add(mus,sting(.7,55),x,.6);add(dry,static(.15),x-.06,.35)
# ================= 11. the back
add(mus,drone(26,s('A27')-s('A25')+.2),s('A25'),.85);add(fx,cloth(.5),s('A25')+.36,.75);add(fx,whoosh(.55,250,2600),s('A25')+.45,.3);add(mus,strings([57,58,64],s('A27')-s('A25'),1100,.6,.2,4),s('A25'),.36);beat(s('A26'),s('B10'),.74,.5)
add(mus,drone(24,s('B10')-s('A27')),s('A27'),1.0);add(mus,strings([60,61,66],s('B10')-s('A27'),1300,.4,.1,5),s('A27'),.38)
for i in range(6):b_=L('A27',i+1) if i<5 else L('A27',5)+.45;add(dry,write(max(.09,b_-L('A27',i)-.02)),L('A27',i)-.12,.42)
add(mus,suck(.4),s('B10')-.42,.4);add(mus,boom(2.2,32),s('B10'),.7);add(mus,riser(Y['B10.0']),s('B10'),.45);hit(L('B10',7),1.1,49,.45);add(mus,drone(23,s('A28')-s('B10')),s('B10'),.9)
# ================= 12. the call
t=L('A28',3)
while t<s('A30')+.05:add(dry,ringtone(),t,.17 if t<s('B11') else .10);add(dry,buzz(),t,.42 if t<s('B11') else .24,.1);t+=.9
add(mus,boom(1.8,36),L('A28',2),.6);add(mus,drone(25,s('A30')-s('A28')),s('A28'),.7);add(mus,strings([61,62,68],s('A30')-s('A28',3),1500,.6,.3,6),s('A28',3),.36);beat(s('A28',3),s('A30'),.52,.6);add(mus,boom(1.8,34),L('B11',4),.55);add(mus,boom(1.8,34),L('A29',4),.5)
x=s('A30');add(dry,beep(1320,.07),x+.12,.2);add(mus,suck(.5),x-.4,.35);add(mus,drone(23,s('C2')-x),x,.95);add(fx,static(s('A32')-x),x+.15,.10);add(mus,strings([60,61],s('C1')-x,1500,.8,.2,4),x,.28);beat(s('A31'),s('C1'),.8,.5)
add(mus,strings([72,73],s('B12')-s('C1'),2200,.6,.3,4),s('C1'),.18);add(fx,wind(s('B12')-s('C1',2)),s('C1',2),.55);add(mus,boom(2.6,28),s('C1',2),.95);box_line(TH,s('C1',2)+.25,.36,.18);beat(s('B12'),s('C2'),.6,.6)
x=s('C2');waltz(x+.03,s('A32')-.1,.9,.17,.27);add(mus,strings([50,57,60,65],s('A32')-x,1300,.4,.3),x,.46);add(fx,engine(Y['C2.4'],66,84,.6),s('C2',4),.32);add(mus,riser(1.0),s('A32')-1.0,.35)
for i in range(3):add(dry,beep(480,.17),s('A32')+.02+i*.30,.24)
add(mus,boom(2,30),s('A32')+.02,.8)
# ================= 13. three knocks
add(mus,drone(23,1.0),s('A32')+.5,.7);t=s('B13');KN=[L('B13',4)+.62+i*.38 for i in range(3)]
while t<KN[0]-.3:add(dry,tick(0),t,.12);t+=.5
for i,x in enumerate(KN):add(fx,wood(i),x,1.5,-.15);add(mus,boom(1.6,38),x,.55)
beat(KN[2]+.42,s('B14')+.9,.5,.7);add(fx,creak(.85),s('B14')+.1,.55,-.2);add(fx,wind(s('B15b')-s('B14')+.3),s('B14')+.2,.75);add(mus,strings([59,60,66],s('B14',4)-s('B14'),1500,.5,.05,6),s('B14'),.42);add(mus,suck(.35),s('B14',4)-.36,.5);add(mus,drone(23,s('A33')-s('B14',4)),s('B14',4),.95);add(mus,boom(2,34),s('B14',4),.7);add(fx,crickets(1.2),s('B14',4),.14)
for i in range(4):add(fx,drip(),s('B15')+.1+i*.31,.35,(-1)**i*.4)
for i in range(7):add(fx,thud(.16),s('B15')+.35+i*.23,.30,-.5+i*.17);add(fx,drip(),s('B15')+.40+i*.23,.16,-.5+i*.17)
add(mus,strings([61,62,67],s('B15b')-s('B15'),1500,.6,.1,6),s('B15'),.38);x=s('B15b');add(mus,suck(.6),x+.30,.5);x+=Y['B15b.0']*.53;add(mus,boom(2.4,28),x,1.15);add(mus,sting(1.0,49),x,.5);box_line(TH,x+.1,.17,.26);add(fx,thud(.5),e('B15b')-.10,1.2);add(mus,boom(2.2,30),e('B15b')-.10,.9)
# ================= 14. gone
x=s('A33');add(fx,birds(s('A33',4)-x+.4),x+.15,.13);add(mus,strings([50,57,62],s('B16')-x,1200,.3,.3),x+.05,.38);y=s('A33',4)+.2;add(mus,riser(.6),y,.28);box_line([81,77,74,69,65],y,.13,.20);add(mus,suck(.5),y+.1,.4);add(mus,boom(2.2,33),y+.62,.75)
x=L('B16',3)-.05;add(fx,whoosh(.35,300,4200),x-.1,.6);add(mus,boom(1.8,36),x,.8);add(dry,switch(),x,.4);add(mus,boom(2.2,33),L('B16',7),.8);add(mus,drone(25,s('B17')-s('B16')),s('B16'),.8);add(mus,strings([57,60,63],s('B17')-s('B16',4),1100,.5,.2,4),s('B16',4),.36)
for i in range(6):add(fx,crunch(),s('A34')+.1+i*.25,.22,(-1)**i*.4)
beat(s('A34'),s('B17'),.62,.5)
for i,q in enumerate((0,3,6)):x=s('B17',q);add(mus,boom(1.6,34-i*2),x,.75+.15*i);add(mus,strings([50-i,53-i,57-i],Y[f'B17.{q}'],1500,.01,.2),x,.52)
add(mus,strings([61,62],Y['B17.6'],1700,.6,.2,5),s('B17',6),.30)
x=s('A35');add(fx,whoosh(1.2,250,2800),x,.38);add(mus,riser(Y['A35.0']),x,.55);beat(x,s('A36'),.40,.7);add(mus,drone(24,s('B18')-x),x,.85)
for i in range(9):add(fx,crunch(),x+.05+i*.15,.26,(-1)**i*.6)
x=s('A36');add(mus,suck(.4),x-.42,.45);add(mus,boom(2.4,31),x,.9);box_line(TH,x+.12,.36,.27);y=x+Y['A36.0']*.62;add(mus,boom(2.2,30),y,.85);add(mus,sting(.9,49),y,.34)
# ================= 15. a new sign
x=s('B18');add(fx,crickets(END-x),x,.16);add(fx,wind(END-x),x,.5);add(mus,drone(23,END-x),x,1.0);add(mus,strings([60,61,66],s('B18',7)-x,1300,.6,.1,5),x,.40);beat(x,s('B18',7)-.3,.56,.6)
a=L('B18',4)-.1;b=L('B18',7)+.55
for i in range(3):add(fx,brush(.24),x+.08+i*.26,.5,.2)
for i in range(6):add(fx,brush((b-a)/6*.95),a+i*(b-a)/6,.75,-.3+.12*i);add(mus,boom(.8,40),a+i*(b-a)/6,.18+.06*i)
add(mus,riser(b-a),a,.6);add(mus,boom(3,27),b,1.3);add(mus,sting(1.8,50),b,.55);add(mus,ring(1.6,3150),b+.3,.02);z=s('B18',7);g=z+Y['B18.7']*.78;box_line(TH,z+.55,.24,.30);add(mus,sting(.6,56),g,.5);add(mus,boom(1.4,30),g,.9)
# whooshes on the plain cuts
for j,(l,i) in enumerate((('A1',3),('A2',0),('A4',0),('A5',0),('B2',0),('B2',5),('A8',3),('B5b',0),('A10',0),('A14',4),('A15',7),('B7',0),('B8',5),('A20',0),('B9',4),('A26',0),('B10',4),('A29',0),('A31',0),('B12',0),('B15',4),('A34',0),('B18',4))):add(fx,whoosh(.28+.08*(j%3)),s(l,i)-.14,[.22,.15,.18][j%3],[-.45,.45,0][j%3])
# ================= mix
ir=rg.standard_normal((int(2.1*SR),2))*np.exp(-np.arange(int(2.1*SR))/SR*3.1)[:,None];ir/=np.sqrt((ir**2).sum(0))
def rev(b,g):return b+g*np.stack([hp(lp(fftconvolve(b[:,c],ir[:,c])[:len(b)],4500),160) for c in(0,1)],1)
mus=rev(mus,.36)[:N];fx=(rev(fx,.30)+dry)[:N]
v,sr=sf.read(os.environ.get('NARR','narr.wav'));v=resample_poly(v,SR//sr,1);v=np.pad(v,(0,max(0,N-len(v))))[:N]
for k in('C1','C2'):                                           # the child is on the phone: narrower sound + a little room
    a,b=[int(q*SR) for q in next((l[1]-.02,l[2]+.35) for l in T['lines'] if l[0]==k)];q=v[a:b].copy();ph=bp(q,420,4200)*1.25;rv=lp(fftconvolve(q,ir[:,0])[:len(q)],3800)*.16;v[a:b]=.45*q+.75*ph+rv
env=np.sqrt(np.maximum(1e-9,lp(v**2,5)));k=np.clip(env/.06,0,1);mus*=(1-.5*k)[:,None];fx*=(1-.32*k)[:,None]
bed=mus*.26+fx*.42;pk=abs(bed).max();bed=np.tanh(bed);n=int(.06*SR);bed[-n:]*=np.linspace(1,0,n)[:,None]
sf.write('voice48.wav',v,SR);sf.write('bed.wav',bed,SR);print('dur',D,'peak',round(pk,2),'mus',round(np.sqrt((mus**2).mean())*.26,4),'fx',round(np.sqrt((fx**2).mean())*.42,4))
