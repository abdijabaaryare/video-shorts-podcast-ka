import json,re,numpy as np,soundfile as sf
W=json.load(open('asr/words.json')); n=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
P=[];i=0
for ln in open('phrases.txt').read().splitlines():
    ph=[]
    for li,part in enumerate(ln.split('|')):
        for tok in part.split():
            hide=tok[0]=='-'; o,_,new=tok.lstrip('-').partition('=')
            assert n(o)==n(W[i][0]),(ln,o,W[i])
            if not hide: ph.append([li,new or o,W[i][1]])
            i+=1
    if ph:P.append(ph)
assert i==len(W),(i,len(W))
# silence cuts from audio energy
a,sr=sf.read('asr/a16.wav'); h=sr//100
e=20*np.log10(np.sqrt(np.convolve(a**2,np.ones(480)/480,'same')[::h])+1e-6)
end=137.42; q=e<-45; cuts=[];s=None
for k in range(int(end*100)):
    if q[k] and s is None:s=k
    if (not q[k]) and s is not None:
        if k-s>=38: cuts.append((s/100+.12,k/100-.10))
        s=None
print('speech p50',np.percentile(e,50),'p5',np.percentile(e,5)); print('cuts',cuts,sum(b-c for c,b in cuts))
F=30; keep=[];p=0
for c,b in cuts: keep.append((p,round(c*F)));p=round(b*F)
keep.append((p,round(end*F))); keep=[k for k in keep if k[1]>k[0]]
def m(t):
    f=t*F;acc=0
    for x,y in keep:
        if f<x:return acc/F
        if f<y:return (acc+f-x)/F
        acc+=y-x
    return acc/F
total=sum(y-x for x,y in keep); out=[]
for ph in P: out.append([[l,w,max(0,m(t)-.07)] for l,w,t in ph])
json.dump(dict(keep=keep,total=total,ph=out),open('plan.json','w')); print(len(out),total/F)
short=[(' '.join(w[1] for w in a),round(b[0][2]-a[0][2],2)) for a,b in zip(out,out[1:]) if b[0][2]-a[-1][2]<.3]; print(short)
