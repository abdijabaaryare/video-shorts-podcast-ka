import * as T from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
export {T};
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,t)=>a+(b-a)*t,ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)};
export const back=x=>{x=clamp(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
export const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const mc=new Map();
export function mat(c,o={}){const k=c+JSON.stringify(o);if(!mc.has(k))mc.set(k,new T.MeshLambertMaterial({color:c,...o}));return mc.get(k)}
const gc=new Map(),box1=new T.BoxGeometry(1,1,1);
function rb(w,h,d,r){const k=[w,h,d,r].join();if(!gc.has(k))gc.set(k,new RoundedBoxGeometry(w,h,d,3,r));return gc.get(k)}
export function B(p,w,h,d,c,x=0,y=0,z=0,o={}){const m=typeof c==='object'?c:mat(c,o.m||{});let g;if(o.r)g=new T.Mesh(rb(w,h,d,o.r),m);else{g=new T.Mesh(box1,m);g.scale.set(w,h,d)}
 g.position.set(x,y,z);if(o.ry)g.rotation.y=o.ry;if(o.rx)g.rotation.x=o.rx;if(o.rz)g.rotation.z=o.rz;g.castShadow=o.cast!==false;g.receiveShadow=true;p.add(g);return g}
export function M(p,geo,c,x=0,y=0,z=0,o={}){const g=new T.Mesh(geo,typeof c==='object'?c:mat(c,o.m||{}));g.position.set(x,y,z);g.castShadow=o.cast!==false;g.receiveShadow=true;p.add(g);return g}
export const G=(p,x=0,y=0,z=0,ry=0)=>{const g=new T.Group();g.position.set(x,y,z);g.rotation.y=ry;p.add(g);return g};
export function ct(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');f(x,w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
export function P(p,w,h,tex,x=0,y=0,z=0,o={}){const m=new T.Mesh(new T.PlaneGeometry(w,h),o.lit?new T.MeshLambertMaterial({map:tex,transparent:!!o.tr}):new T.MeshBasicMaterial({map:tex,transparent:o.tr!==false,depthWrite:!!o.dw,toneMapped:false,side:o.ds?2:0}));m.position.set(x,y,z);m.receiveShadow=!!o.lit;p.add(m);return m}
export function txt(s,o={}){const S=o.s||200,w=o.w||Math.max(300,s.length*S*.66),h=o.h||S*1.5;return ct(w,h,(x)=>{if(o.bg){x.fillStyle=o.bg;x.beginPath();x.roundRect(0,0,w,h,o.rad??0);x.fill()}x.font=`700 ${S}px Fredoka`;x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';if(o.st){x.lineWidth=S*.2;x.strokeStyle=o.st;x.strokeText(s,w/2,h/2+S*.04)}x.fillStyle=o.c||'#fff';x.fillText(s,w/2,h/2+S*.04)})}
export function sign(p,s,w,h,c,bg,x,y,z,o={}){const S=300,W=Math.round(S*1.5*w/h);let fs=S;const t=ct(W,S*1.5,(q)=>{q.fillStyle=bg;q.fillRect(0,0,W,S*1.5);do{q.font=`700 ${fs}px Fredoka`;fs-=6}while(q.measureText(s).width>W*.9);q.textAlign='center';q.textBaseline='middle';q.fillStyle=c;q.fillText(s,W/2,S*.78)});return P(p,w,h,t,x,y,z,{lit:1,...o})}
// ---------- faces
function face(kind,o){return ct(512,512,(x)=>{const E=(cx,r,py,ps)=>{x.fillStyle='#fff';x.strokeStyle='#1a1212';x.lineWidth=7;x.beginPath();x.ellipse(cx,225,r*.86,r,0,0,7);x.fill();x.stroke();x.fillStyle='#17110f';x.beginPath();x.arc(cx+(o.look||0),225+py,ps,0,7);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(cx+(o.look||0)-ps*.3,225+py-ps*.35,ps*.3,0,7);x.fill()};
 const brow=(cx,a,y,s)=>{x.save();x.translate(cx,y);x.rotate(a*s);x.fillStyle=o.brow||'#22150f';x.beginPath();x.roundRect(-58,-12,116,24,12);x.fill();x.restore()};
 const L=150,R=362,ln=(a,b,c,d)=>{x.strokeStyle='#1a1212';x.lineWidth=15;x.lineCap='round';x.beginPath();x.moveTo(a,b);x.quadraticCurveTo(256,c,d,b);x.stroke()};
 const O=(w,h,y=390)=>{x.fillStyle='#4a1220';x.beginPath();x.ellipse(256,y,w,h,0,0,7);x.fill();x.fillStyle='#e2606d';x.beginPath();x.ellipse(256,y+h*.5,w*.65,h*.4,0,0,7);x.fill();x.strokeStyle='#1a1212';x.lineWidth=7;x.beginPath();x.ellipse(256,y,w,h,0,0,7);x.stroke()};
 const smileO=()=>{x.fillStyle='#4a1220';x.beginPath();x.moveTo(166,362);x.lineTo(346,362);x.quadraticCurveTo(330,460,256,460);x.quadraticCurveTo(182,460,166,362);x.fill();x.fillStyle='#fff';x.fillRect(180,362,152,24)};
 const closed=()=>{x.strokeStyle='#1a1212';x.lineWidth=13;x.lineCap='round';for(const c of[L,R]){x.beginPath();x.moveTo(c-50,225);x.quadraticCurveTo(c,262,c+50,225);x.stroke()}};
 if(kind==='shock'){E(L,72,0,24);E(R,72,0,24);brow(L,-.2,112,1);brow(R,.2,112,1);O(46,66,400)}
 else if(kind==='worry'){E(L,60,4,30);E(R,60,4,30);brow(L,-.35,135,1);brow(R,.35,135,1);ln(190,405,360,322)}
 else if(kind==='shut'){closed();brow(L,-.3,160,1);brow(R,.3,160,1);x.fillStyle='#fff';x.strokeStyle='#1a1212';x.lineWidth=9;x.beginPath();x.roundRect(176,365,160,56,20);x.fill();x.stroke();for(let i=1;i<4;i++){x.beginPath();x.moveTo(176+i*40,365);x.lineTo(176+i*40,421);x.stroke()}}
 else if(kind==='happy'){E(L,60,0,32);E(R,60,0,32);brow(L,-.08,128,1);brow(R,.08,128,1);smileO()}
 else if(kind==='sly'){E(L,46,6,28);E(R,46,6,28);brow(L,.32,152,1);brow(R,-.32,152,1);ln(180,372,450,340)}
 else if(kind==='think'){E(L,58,-14,30);E(R,58,-14,30);brow(L,.05,140,1);brow(R,.2,108,1);ln(200,402,386,300)}
 else if(kind==='talk'){E(L,60,0,32);E(R,60,0,32);brow(L,0,128,1);brow(R,0,128,1);O(52,34,392)}
 else if(kind==='blink'){closed();ln(190,390,414,322)}
 else{E(L,60,0,32);E(R,60,0,32);brow(L,0,130,1);brow(R,0,130,1);ln(190,385,425,322)}
 if(o.glasses){x.strokeStyle='#15110f';x.lineWidth=13;for(const c of[L,R]){x.beginPath();x.arc(c,225,84,0,7);x.stroke()}x.beginPath();x.moveTo(L+84,225);x.lineTo(R-84,225);x.stroke()}
 if(o.stache){x.fillStyle=o.hair;x.beginPath();x.moveTo(256,318);x.quadraticCurveTo(170,300,140,362);x.quadraticCurveTo(200,378,256,350);x.quadraticCurveTo(312,378,372,362);x.quadraticCurveTo(342,300,256,318);x.fill()}
 if(o.mask){x.globalCompositeOperation='destination-over';x.fillStyle='#15151c';x.fillRect(0,130,512,190)}
})}
const css=c=>'#'+new T.Color(c).getHexString();
export function person(p,o,x=0,y=0,z=0,ry=0){const g=G(p,x,y,z,ry);const sk=o.skin??0xc98b62,top=o.top??0xff7a1a,leg=o.leg??0x2b3f6b,r=.07;
 const body=G(g);g.body=body;B(body,1.12,1.1,.6,top,0,1.5,0,{r});
 if(o.vest){B(body,.36,1.12,.64,0xffffff,0,1.5,0,{r:.03});B(body,.12,.55,.66,o.tie??0x992222,0,1.7,0,{r:.02})}
 if(o.life){B(body,.44,1.0,.72,0xff5a1f,-.36,1.5,0,{r:.08});B(body,.44,1.0,.72,0xff5a1f,.36,1.5,0,{r:.08});B(body,1.22,.13,.76,0xf5f07a,0,1.45,0,{r:.03})}
 if(o.apron){B(body,.86,1.3,.08,0xf4efe2,0,1.28,.32,{r:.03})}
 if(o.coat){B(body,1.16,.35,.64,top,0,.92,0,{r:.05});for(let i=0;i<3;i++)for(const s of[-.2,.2])B(body,.09,.09,.05,0xf2c14e,s,1.8-i*.28,.31,{r:.02})}
 if(o.zip){B(body,.05,1.05,.03,0xffffff,0,1.5,.305);B(body,.7,.28,.05,top,0,1.2,.31,{r:.02});B(body,.8,.2,.5,top,0,2.06,-.12,{r:.08})}
 if(o.pack){B(body,.86,.95,.42,0x2f7d5b,0,1.55,-.5,{r:.1});B(body,.6,.4,.16,0x3f9b72,0,1.35,-.75,{r:.05})}
 const limb=(X,Y,w,h,c,ft,fc)=>{const q=G(body,X,Y,0);B(q,w,h*.7,.5,c,0,-h*.35,0,{r});B(q,w*.94,h*.34,.48,ft,0,-h*.83,fc?.04:0,{r});return q};
 g.aL=limb(.82,2.0,.44,1.1,top,sk);g.aR=limb(-.82,2.0,.44,1.1,top,sk);
 const L=(X)=>{const q=G(body,X,.98,0);B(q,.52,.86,.54,leg,0,-.42,0,{r});B(q,.54,.24,.7,o.shoe??0xf2f2f2,0,-.86,.07,{r:.06});return q};g.lL=L(.28);g.lR=L(-.28);
 const h=G(body,0,2.08,0);g.head=h;B(h,1.0,.92,.9,sk,0,.5,0,{r:.13});
 const fm=new T.MeshLambertMaterial({transparent:true});const fp=new T.Mesh(new T.PlaneGeometry(.86,.86),fm);fp.position.set(0,.5,.457);h.add(fp);const F={};const fo={hair:css(o.hair??0x1c1210),brow:css(o.browc??o.hair??0x1c1210),glasses:o.glasses,stache:o.stache,mask:o.mask};
 g.face=(k)=>{F[k]??=face(k,fo);if(fm.map!==F[k]){fm.map=F[k];fm.needsUpdate=true}};g.face('calm');
 const hc=o.hair??0x1c1210,R=rng(o.seed??7);
 if(o.do==='curly'){B(h,1.08,.34,1.0,hc,0,.93,-.02,{r:.12});B(h,1.08,.6,.4,hc,0,.68,-.32,{r:.1});for(let i=0;i<26;i++)B(h,.26,.26,.26,hc,(R()-.5)*.98,.98+R()*.16,(R()-.5)*.95,{r:.08,ry:R(),rx:R()})}
 else if(o.do==='flat'){B(h,1.06,.22,.96,hc,0,.96,0,{r:.08});B(h,1.06,.55,.3,hc,0,.72,-.36,{r:.06});B(h,.6,.14,.2,hc,.2,.9,.42,{r:.05})}
 else if(o.do==='long'){B(h,1.1,.26,1.0,hc,0,.96,0,{r:.1});B(h,1.12,1.2,.34,hc,0,.42,-.38,{r:.1});for(const s of[-.52,.52])B(h,.14,.95,.6,hc,s,.45,-.15,{r:.06})}
 if(o.hat==='cap'){B(h,1.12,.3,1.04,0xf7f7f7,0,1.04,-.02,{r:.1});B(h,1.06,.16,.98,0x14233f,0,.9,0,{r:.05});B(h,.9,.07,.36,0x101826,0,.86,.56,{r:.03});B(h,.2,.18,.06,0xf2c14e,0,1.02,.51,{r:.03})}
 if(o.hat==='beanie'){B(h,1.1,.42,1.0,o.hatc,0,.96,0,{r:.14});B(h,1.14,.18,1.04,o.hatc,0,.8,0,{r:.06});B(h,.24,.24,.24,0xffffff,0,1.26,0,{r:.1})}
 if(o.hat==='fedora'){B(h,1.5,.07,1.4,o.hatc,0,.92,0,{r:.03});B(h,.98,.4,.9,o.hatc,0,1.12,0,{r:.12});B(h,1.0,.1,.92,0x1a1a1a,0,.99,0,{r:.04})}
 if(o.hat==='tri'){B(h,1.36,.08,1.2,o.hatc,0,.92,0,{r:.03});B(h,.9,.34,.8,o.hatc,0,1.1,0,{r:.1})}
 if(o.beard){B(h,1.05,.34,.3,o.beard,0,.14,.36,{r:.08});for(const s of[-.5,.5])B(h,.1,.55,.5,o.beard,s,.32,.2,{r:.04})}
 g.walk=(t,s=9)=>{const a=Math.sin(t*s)*.7;g.lL.rotation.x=a;g.lR.rotation.x=-a;g.aL.rotation.x=-a*.8;g.aR.rotation.x=a*.8;body.position.y=Math.abs(Math.cos(t*s))*.08};
 g.pose=(q={})=>{for(const k of['aL','aR','lL','lR','head']){const v=q[k]||[0,0,0];g[k].rotation.set(...v)}body.position.y=q.y||0;body.rotation.set(...(q.b||[0,0,0]))};
 g.idle=(t,q={})=>{const b=Math.sin(t*3+(o.seed||0));g.pose({...q,aL:[(q.aL?.[0]||0)+b*.03,q.aL?.[1]||0,(q.aL?.[2]||.05)],aR:[(q.aR?.[0]||0)-b*.03,q.aR?.[1]||0,(q.aR?.[2]||-.05)],head:[(q.head?.[0]||0)+b*.02,(q.head?.[1]||0)+Math.sin(t*1.7)*.04,q.head?.[2]||0]})};
 return g}
export const WHO={
 me:{skin:0xa9683f,hair:0x17100d,do:'curly',top:0xff8a1f,leg:0x2d4a8a,zip:1,pack:1,seed:3},
 cap:{skin:0xe8b48e,hair:0xb9b9b9,top:0x182a4d,leg:0x101826,coat:1,hat:'cap',beard:0xc9c9c9,seed:5,shoe:0x111111},
 c1:{skin:0xf0c29c,hair:0xa5501f,do:'flat',top:0xf5c518,leg:0x32475b,life:1,hat:'beanie',hatc:0x2a7de1,seed:9},
 c2:{skin:0x6f4427,hair:0x120c0a,do:'long',top:0x2aa198,leg:0x32475b,life:1,seed:12},
 m1:{skin:0xf0c29c,hair:0x5a3418,do:'flat',top:0x6b3f8f,leg:0x3a2a22,vest:1,glasses:1,stache:1,seed:21,shoe:0x2a1a12},
 m2:{skin:0xe2a77c,hair:0x2b211d,do:'flat',top:0x2f6b4f,leg:0x2a2a33,vest:1,tie:0xe0a020,glasses:1,seed:22,shoe:0x2a1a12},
 m3:{skin:0xf3cba8,hair:0xd8d8d8,do:'flat',top:0x8a3b2a,leg:0x2a2a33,vest:1,stache:1,seed:23,shoe:0x2a1a12},
 sailor:{skin:0xe2a77c,hair:0x7a4a22,do:'flat',top:0x35507a,leg:0xd9cdb0,hat:'tri',hatc:0x2b1c14,beard:0x7a4a22,seed:31,shoe:0x2a1a12},
 thief:{skin:0xe2a77c,hair:0x111111,top:0x23232e,leg:0x15151c,hat:'beanie',hatc:0x23232e,mask:1,seed:41,shoe:0x111111},
 boss:{skin:0xf0c29c,hair:0x33241c,do:'flat',top:0x4b5563,leg:0x374151,vest:1,tie:0xc0392b,hat:'fedora',hatc:0x4b5563,seed:51,shoe:0x111111},
 owner:{skin:0xe8b48e,hair:0x8a5a2b,do:'flat',top:0xc0392b,leg:0x3a5a8a,apron:1,stache:1,seed:61,shoe:0x4a2c17},
 eg:{skin:0xc08552,hair:0x17100d,do:'flat',top:0xe0a43a,leg:0x6b4a1f,seed:71},
 su:{skin:0x5b3822,hair:0x120c0a,do:'curly',top:0x3aa66b,leg:0x1f5a3a,seed:72},
 k1:{skin:0xf0c29c,hair:0xd9a441,do:'long',top:0xe85d9a,leg:0x4a4a7a,seed:81},k2:{skin:0x6f4427,hair:0x120c0a,do:'curly',top:0x37a3e0,leg:0x333344,seed:82},k3:{skin:0xe2a77c,hair:0x2b211d,do:'flat',top:0x7bc043,leg:0x444455,seed:83}
};
// ---------- maps
export const merc=la=>Math.log(Math.tan(Math.PI/4+la*Math.PI/360));
const PAL=['#f7c948','#ef7b5a','#8fce6b','#c58be0','#f29ac0','#f5a742','#74c9b0','#e9dc7a'];
export function drawMap(x,w,h,geo,v,o={}){const pr=v.pr||((lo,la)=>[(lo-v.l0)/(v.l1-v.l0)*w,v.m?(merc(v.a1)-merc(la))/(merc(v.a1)-merc(v.a0))*h:(v.a1-la)/(v.a1-v.a0)*h]);
 if(!o.nobg){x.fillStyle=o.sea||'#5ab9e6';x.fillRect(0,0,w,h)}
 x.lineWidth=o.gw||w/1400;x.strokeStyle=o.grid||'rgba(255,255,255,.35)';const st=o.step||15;for(let lo=-180;lo<=180;lo+=st){x.beginPath();for(let la=-84;la<=84;la+=4){const q=pr(lo,la);la<-83?x.moveTo(...q):x.lineTo(...q)}x.stroke()}for(let la=-75;la<=75;la+=st){x.beginPath();for(let lo=-180;lo<=180;lo+=5){const q=pr(lo,la);lo<-179?x.moveTo(...q):x.lineTo(...q)}x.stroke()}
 x.lineJoin='round';for(const c of geo.C){if(v.m&&c.n==='Antarctica')continue;x.beginPath();for(const p of c.p){p.forEach((q,i)=>{const s=pr(q[0],Math.max(-84.5,Math.min(84.5,q[1])));i?x.lineTo(...s):x.moveTo(...s)});x.closePath()}x.fillStyle=o.one||(c.n==='Greenland'?'#fdfdfd':PAL[(c.c||1)%8]);x.fill();x.strokeStyle=o.edge||'rgba(70,45,30,.75)';x.lineWidth=o.lw||w/2000;x.stroke()}return pr}
