// Shared renderer for the episodes: scene, lights, camera moves, depth of field, bloom, captions.
import {T,clamp,lerp,ss,back,rng,G,ct} from './kit.js';
const Q=new URLSearchParams(location.search);export const K=+(Q.get('k')||1),WW=Math.round(2160*K),HH=Math.round(3840*K);
export const font=async(name,w,url)=>{const f=new FontFace(name,`url(${url})`,{weight:String(w)});await f.load();document.fonts.add(f)};
const FS=new URL('./node_modules/@fontsource/',import.meta.url).href;
for(const w of[800,900])await font('Montserrat',w,`${FS}montserrat/files/montserrat-latin-${w}-normal.woff2`);
await font('Marker',400,`${FS}permanent-marker/files/permanent-marker-latin-400-normal.woff2`);await font('Hand',400,`${FS}reenie-beanie/files/reenie-beanie-latin-400-normal.woff2`);
export const r=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});r.setSize(WW,HH,false);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=1.02;r.setClearColor(0,0);
export const s=new T.Scene(),c=new T.PerspectiveCamera(50,9/16,.08,900),root=new T.Group();s.fog=new T.Fog(0,1,2);s.add(root);
export const SET={},set=n=>{const g=G(root);g.visible=false;g.name=n;SET[n]=g;return g};
export const sun=new T.DirectionalLight(0xffffff,3),spot=new T.SpotLight(0xffffff,0,30,1.2,.55,1.5);for(const l of[sun,spot]){l.shadow.mapSize.set(2048,2048);l.shadow.radius=5;l.shadow.normalBias=.035;s.add(l,l.target)}sun.shadow.bias=-.0006;spot.shadow.bias=-.0012;spot.shadow.camera.near=.4;
export const hemi=new T.HemisphereLight(0xffffff,0x445566,1);s.add(hemi);export const pl=new T.PointLight(0xffaa55,0,40,1.4),pl2=pl.clone(),pl3=pl.clone();s.add(pl,pl2,pl3);
export const lamp=(l,x,y,z,col,i,d=40)=>{l.position.set(x,y,z);l.color.set(col);l.intensity=i;l.distance=d};
export const beam=(x,y,z,tx,ty,tz,col,i,ang=.6,pen=.6,dist=60,dec=1.1)=>{spot.position.set(x,y,z);spot.target.position.set(tx,ty,tz);spot.color.set(col);spot.intensity=i;spot.angle=ang;spot.penumbra=pen;spot.distance=dist;spot.decay=dec;spot.castShadow=true};
export const grad=(...cs)=>ct(540,960,(x,w,h)=>{const C=cs.map(q=>new T.Color(q)).map(q=>{q.convertLinearToSRGB();return[q.r*255,q.g*255,q.b*255]}),I=x.createImageData(w,h),R=rng(3);for(let y=0;y<h;y++){const u=y/(h-1)*(C.length-1),i=Math.min(C.length-2,Math.floor(u)),f=u-i;for(let k=0;k<w;k++){const o=(y*w+k)*4,n=R()+R()-1;for(let j=0;j<3;j++)I.data[o+j]=Math.round(C[i][j]*(1-f)+C[i+1][j]*f+n);I.data[o+3]=255}}x.putImageData(I,0,0)});
export let gt=0,shk=0;export const setShk=v=>{shk=v},setGt=v=>{gt=v};export const OV={};
// camera: slow handheld drift only (low frequencies), shk = short impact shake
export const cam=(a,b,fv=50,roll=0)=>{const n=(q,k)=>Math.sin(gt*k*1.1+q)+Math.sin(gt*k*1.83+q*2.3)*.5,S=shk;c.position.set(a[0]+n(1,.7)*.012+S*Math.sin(gt*31),a[1]+n(2,.6)*.012+S*Math.sin(gt*37+1),a[2]);c.lookAt(b[0]+n(3,.5)*.008,b[1]+n(4,.6)*.008,b[2]);c.rotateZ(roll);if(c.fov!==fv){c.fov=fv;c.updateProjectionMatrix()}};
export const L3=(a,b,p)=>a.map((v,i)=>lerp(v,b[i],p)),mv=(a0,a1,b0,b1,p,f0=50,f1=f0,roll=0)=>cam(L3(a0,a1,p),L3(b0,b1,p),lerp(f0,f1,p),roll);
// ease used for camera moves: soft start, never fully stops -> no "parking" before the cut
export const ez=p=>{p=clamp(p);return .55*p+.45*(1-Math.pow(1-p,2.2))};
export const cv=document.createElement('canvas');cv.width=WW;cv.height=HH;const x=cv.getContext('2d',{willReadFrequently:true});document.body.appendChild(cv);
const LW=Math.round(WW/2),LH=Math.round(HH/2);const mk=(w,h)=>{const q=document.createElement('canvas');q.width=w;q.height=h;return q.getContext('2d',{willReadFrequently:true})};const lo=mk(LW,LH),bl=mk(Math.round(WW/8),Math.round(HH/8));
export const tx=(s,X,Y,z,col,lw=.2,w=900,f='Montserrat')=>{if(z<8)return;x.font=`${w} ${z}px ${f}`;x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';x.shadowColor='rgba(0,0,0,.5)';x.shadowBlur=z*.14*K;x.shadowOffsetY=z*.05*K;x.lineWidth=z*lw;x.strokeStyle='#0b0b0f';x.strokeText(s,X,Y);x.shadowColor='transparent';x.shadowBlur=x.shadowOffsetY=0;x.fillStyle=col;x.fillText(s,X,Y)};
const SHARP=new Set(['table','people','sharp']);
export const paintGL=()=>{x.setTransform(1,0,0,1,0,0);x.filter='none';const full=()=>{r.setScissorTest(false);r.setViewport(0,0,WW,HH)};
 if(!OV.dof){full();r.render(s,c);x.drawImage(r.domElement,0,0);return}
 const vis=[];const hide=o=>{if(o.visible){vis.push(o);o.visible=false}},each=(f)=>{for(const g of[root,...Object.values(SET)])if(g.visible)for(const o of g.children)if(!SET[o.name]||o.name==='people')f(o)};
 each(o=>SHARP.has(o.name)&&hide(o));r.setScissorTest(true);r.setScissor(0,0,LW,LH);r.setViewport(0,0,LW,LH);r.render(s,c);lo.globalCompositeOperation='copy';lo.filter='none';lo.drawImage(r.domElement,0,HH-LH,LW,LH,0,0,LW,LH);lo.globalCompositeOperation='source-over';lo.filter=`blur(${OV.dof*K}px)`;lo.drawImage(r.domElement,0,HH-LH,LW,LH,-6*K,-6*K,LW+12*K,LH+12*K);lo.filter='none';vis.forEach(o=>o.visible=true);vis.length=0;x.imageSmoothingQuality='high';x.drawImage(lo.canvas,0,0,WW,HH);
 const bg=s.background;s.background=null;each(o=>!SHARP.has(o.name)&&hide(o));full();r.render(s,c);x.drawImage(r.domElement,0,0);vis.forEach(o=>o.visible=true);s.background=bg};
const bloom=(a=.34)=>{bl.globalCompositeOperation='copy';bl.filter=`brightness(.74) contrast(2.4) blur(${5*Math.min(1,K*2)}px)`;bl.drawImage(cv,0,0,bl.canvas.width,bl.canvas.height);bl.filter='none';x.globalCompositeOperation='screen';x.globalAlpha=a;x.drawImage(bl.canvas,0,0,WW,HH);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.scale(K,K)};
export const finish=(a)=>{c.updateMatrixWorld();for(const l of[pl,pl2,pl3,sun,spot])l.visible=l.intensity>0;paintGL();bloom(a)};
// ---------- captions: 2-3 words at a time, spoken word highlighted
export const captions=(TM,END,o={})=>{const cap=[];let g=null;TM.words.forEach((w,i)=>{const nw=TM.words[i+1],len=g?g.w.reduce((a,b)=>a+b[0].length+1,0)+w[0].length:0,pv=TM.words[i-1];if(!g||pv[2]!==w[2]||/[.?!:,…]["”]?$/.test(pv[0])||g.w.length>=3||len>17){g={w:[],a:w[1],l:w[2]};cap.push(g)}g.w.push([w[0].replace(/[.,;"“”]|:(?!\d)/g,'').toUpperCase(),w[1]])});cap.forEach((q,i)=>{const e=cap[i+1]?.a??END;q.b=Math.min(e,(q.w.at(-1)[1])+(o.hold||1.05))});return cap};
const drawCap=(cap,t,KEYW,hide,tone)=>{if(hide?.(t))return;for(const q of cap)if(t>=q.a-.03&&t<q.b-.03){const i=clamp((t-q.a+.03)/.13),z=lerp(.78,1,back(i)),fs=178;x.font=`900 ${fs}px Montserrat`;const gap=fs*.27,ws=q.w.map(w=>x.measureText(w[0]).width),tot=ws.reduce((a,b)=>a+b,0)+gap*(ws.length-1),k=Math.min(1,1880/tot);x.save();x.globalAlpha=clamp(i*3);x.translate(1080,2740);x.scale(z*k,z*k);let X=-tot/2,on=0;q.w.forEach((w,j)=>{if(t>=w[1]-.03)on=j});q.w.forEach((w,j)=>{tx(w[0],X+ws[j]/2,0,fs,j===on?tone?.(q.l)||(KEYW.test(w[0].replace(/[^A-Z]/g,''))?'#ff4a3a':'#ffd92e'):'#ffffff',.23);X+=ws[j]+gap});x.restore()}};
// ---------- one frame
export const start=({S,END,cap,KEYW,reset,after,hud,hideCap,tone})=>{
 window.draw=t=>{gt=t;shk=0;Object.assign(OV,{dof:0,labels:[],flash:0,vig:0,memo:0,swirl:0,glitch:0,tint:null,bloom:.34,over:null,fade:0});pl.intensity=pl2.intensity=pl3.intensity=0;spot.intensity=0;sun.intensity=0;s.environment=null;reset(t);
  let q=S[0];for(const a of S)if(a.t<=t+1e-6)q=a;S.cur=q.t;const lt=t-q.t;q.fn(lt,clamp(lt/q.d),q.d);after(t,q);finish(OV.bloom);
  if(OV.memo>0){x.globalCompositeOperation='soft-light';x.fillStyle=`rgba(255,196,110,${.55*OV.memo})`;x.fillRect(0,0,2160,3840);x.globalCompositeOperation='source-over';const g=x.createRadialGradient(1080,1900,900,1080,1920,2250);g.addColorStop(0,'rgba(255,240,215,0)');g.addColorStop(1,`rgba(255,240,215,${.7*OV.memo})`);x.fillStyle=g;x.fillRect(0,0,2160,3840)}
  if(OV.memo<0){x.globalCompositeOperation='saturation';x.fillStyle=`rgba(90,100,130,${-OV.memo})`;x.fillRect(0,0,2160,3840);x.globalCompositeOperation='multiply';x.fillStyle=`rgba(130,150,215,${-OV.memo*.7})`;x.fillRect(0,0,2160,3840);x.globalCompositeOperation='source-over'}
  if(OV.glitch>0){const R=rng(Math.floor(t*18));for(let i=0;i<6;i++){const y=R()*3600,h=40+R()*170,dx=(R()-.5)*260*OV.glitch;x.drawImage(cv,0,y*K,WW,h*K,dx,y,2160,h)}}
  if(OV.swirl>0){x.save();x.translate(1080,1800);x.globalCompositeOperation='screen';x.lineCap='round';for(let i=0;i<9;i++){x.strokeStyle=`rgba(${150+i*8},${190+i*4},255,${.10*OV.swirl})`;x.lineWidth=26+i*9;x.beginPath();for(let k=0;k<=50;k++){const a=k*.13+i*.7+t*1.7,q=lerp(2300,260,k/50*OV.swirl)*(1+.04*Math.sin(k+i));x.lineTo(Math.cos(a)*q*.8,Math.sin(a)*q)}x.stroke()}x.restore()}
  {const g=x.createRadialGradient(1080,1850,1200,1080,1920,2350);g.addColorStop(0,'rgba(0,0,10,0)');g.addColorStop(1,`rgba(0,0,12,${.38+OV.vig})`);x.fillStyle=g;x.fillRect(0,0,2160,3840)}
  OV.over?.(x);
  for(const[s1,p3,z,col,f]of OV.labels){const v=new T.Vector3(...p3).project(c);tx(s1,(v.x*.5+.5)*2160,(-v.y*.5+.5)*3840,z,col,.17,900,f)}
  if(OV.flash>0){x.fillStyle=`rgba(255,250,240,${OV.flash})`;x.fillRect(0,0,2160,3840)}
  if(OV.fade>0){x.fillStyle=`rgba(0,0,0,${OV.fade})`;x.fillRect(0,0,2160,3840)}
  hud?.(t,x);drawCap(cap,t,KEYW,hideCap,tone);
  if(t>END-.25){x.fillStyle=`rgba(0,0,0,${ss(END-.25,END-.02,t)})`;x.fillRect(0,0,2160,3840)}};
 window.shots=S.map(q=>[q.t,q.d,q.l]);window.END=END;window.DBG={r,s,c,sun,spot,T,x};window.grab=async(t,q=.95)=>{window.draw(t);return await new Promise(o=>cv.toBlob(o,'image/jpeg',q))};window.ready=1};
export const ctx=x;
// shot table: shot('A1',3,fn) starts on word 3 of line A1
export const table=TM=>{const tw={};TM.words.forEach(w=>{(tw[w[2]]??=[]).push(w[1])});const S=[];return{S,at:(l,i)=>tw[l][i],shot:(l,i,fn,off=-.05)=>S.push({t:S.length?tw[l][i]+off:0,fn,l:l+'.'+i}),done:END=>{S.sort((a,b)=>a.t-b.t);S.forEach((q,i)=>q.d=(S[i+1]?.t??END)-q.t)}}};
