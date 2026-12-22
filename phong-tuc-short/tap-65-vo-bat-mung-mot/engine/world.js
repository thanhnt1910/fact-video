const dao=(x,y,s)=>at(x,y,s,()=>{shp(()=>{c.moveTo(-50,0);c.quadraticCurveTo(-70,-90,-30,-130);c.lineTo(30,-130);c.quadraticCurveTo(70,-90,50,0);c.closePath()},'#4f8fc0',8);for(const L of[[[0,-126],[-20,-260],[-110,-400]],[[0,-126],[30,-280],[120,-420]],[[-10,-240],[60,-360],[20,-480]]])limb(L,12,'#6b4128',5);for(let i=0;i<18;i++){const X=(R(i)-.5)*280,Y=-250-R(i*3)*240;for(let k=0;k<5;k++)el(X+cos(k*1.257)*12,Y+sin(k*1.257)*12,10,10,'#ff9ab8',3);el(X,Y,6,6,'#ffd23c',2)}});
// ===== bộ đồ chung nhóm Tết (tập 63-66) =====
const NGOI={crouch:.42,lf:[52,0],lb:[24,0],tay:1};
const KHUNG=(y,C,fn)=>{c.save();c.beginPath();c.roundRect(24,y,1032,700,22);c.save();c.clip();c.translate(0,y);c.fillStyle=C;c.fillRect(0,0,W,700);fn();c.restore();rr(24,y,1032,700,22,null,13);c.restore()};
const CHAY=(t,k=12,L=48)=>({lf:[sin(t*k)*L,-max(0,cos(t*k))*34],lb:[-sin(t*k)*L,-max(0,-cos(t*k))*34],up:abs(sin(t*k))*10,tay:1});
const NT=(cm,act,o={})=>NHA(cm,{ga:0,...o},[[1340,()=>dao(960,1345,.95)],...act]);
const PT_=(cm,act,n=0)=>PN(cm,[[1230,()=>dao(980,1240,.9)],...act],n);
const mat=(x,y,s,C,o={},n=1.2)=>at(x,y,s,()=>{if(C)el(0,6,40,30,C,0);matN(o.eye||'open',o.mouth||'smile',n,o.lx||0,o.ly||0)});
const xu=(x,y,s,i=0,o={})=>at(x,y,s,()=>{el(5,6,58,58,'#b97a1a',8);el(0,0,56,56,'#ffcf3c',8);el(0,0,43,43,null,5,0,'#d99a22');if(o.mat===0){rr(-13,-13,26,26,3,'#b97a1a',5)}else matN(o.eye||(i%2?'vui':'open'),o.mouth||'big',1.25,o.lx||0);if(o.chan)for(const q of[-1,1])limb([[q*20,52],[q*20+sin(NOW*16+q*1.6+i)*20,84]],9,'#d99a22',4)},o.r||0);
const lixi=(x,y,s,o={})=>at(x,y,s,()=>{rr(-60,-90,120,180,12,'#e2302a',9);shp(()=>{c.moveTo(-58,-86);c.lineTo(0,-34);c.lineTo(58,-86)},null,6,'#a81c1c');rr(-44,54,88,16,5,'#ffcf3c',4);mat(0,8,1.5,'#f04a3c',{eye:'vui',mouth:'big',...o})},o.r||0);
const may_=(x,y,s,o={})=>at(x,y,s,()=>{for(const q of[[-80,10,60],[0,-24,84],[84,6,64],[0,26,90]])el(q[0],q[1],q[2],q[2]*.72,OL,0);for(const q of[[-80,10,50],[0,-24,74],[84,6,54],[0,26,80]])el(q[0],q[1],q[2],q[2]*.7,o.col||'#6d7690',0);matN(o.eye||'open',o.mouth||'sad',2,o.lx||0)});
const LX=(cm,act,o={})=>XA(cm,{khoi:0,sx:-900,...o},act);
const nghi=(x,y,s,fn)=>at(x,y,s,()=>{el(0,0,200,150,'#fff',10);el(-120,180,30,24,'#fff',8);el(-150,236,17,14,'#fff',7);fn()});
CH.chu={...CH.bac,shirt:'#c8703a'};CH.co={...CH.me,shirt:'#7a9a4a'};
// ===== tập 65: vỡ bát mùng một =====
const BC=['#5aa3d8','#e88a6a','#7ab86a','#e3b04a','#b58ad0'];
const batF=(x,y,s,i=0,o={})=>at(x,y,s,()=>{const C=o.col||BC[i%5];if(o.tay)for(const q of[-1,1])limb([[q*70,-44],[q*o.tay,-52+sin(NOW*8+q)*6]],13,C,6);shp(()=>{c.moveTo(-84,-86);c.quadraticCurveTo(-76,-6,-32,6);c.lineTo(32,6);c.quadraticCurveTo(76,-6,84,-86);c.closePath()},C,8);el(0,-86,84,17,o.com?'#fff':mix(C,'#3b2117',.35),7);if(o.com){shp(()=>{c.moveTo(-74,-86);c.quadraticCurveTo(-50,-140,0,-138);c.quadraticCurveTo(50,-140,74,-86);c.quadraticCurveTo(0,-68,-74,-86);c.closePath()},'#fff',7)}shp(()=>{c.moveTo(-74,-60);c.quadraticCurveTo(0,-42,74,-60)},null,5,'rgba(255,255,255,.75)');at(0,-30,1,()=>matN(o.eye||'open',o.mouth||'smile',1.0,o.lx||0,o.ly||0))},o.r||0);
const manhF=(x,y,s,i=0,o={})=>at(x,y,s,()=>{poly([[[-60,30],[-30,-60],[10,-20],[50,-70],[64,24],[0,44]],[[-70,-20],[0,-74],[66,-10],[40,40],[-40,46]],[[-50,-50],[56,-64],[70,20],[10,60],[-64,30]]][i%3],o.col||BC[0],8);if(o.mat)at(0,-4,.9,()=>matN(o.eye||'open',o.mouth||'smile',1.1,o.lx||0))},o.r||0);
const choiB=(x,y,s,r=0)=>at(x,y,s,()=>{limb([[0,0],[0,-250]],13,'#c99a55',6);shp(()=>{c.moveTo(-26,-10);c.quadraticCurveTo(-70,60,-84,110);c.lineTo(84,110);c.quadraticCurveTo(70,60,26,-10);c.closePath()},'#e3b85a',8);for(let i=-3;i<4;i++)line([[i*7,0],[i*22,104]],4,'#a87a2a');rr(-32,-16,64,22,6,'#e2503c',6)},r);
const trungM=(x,y,s,i=0,o={})=>at(x,y,s,()=>{shp(()=>{c.moveTo(0,-62);c.bezierCurveTo(44,-56,54,44,0,46);c.bezierCurveTo(-54,44,-44,-56,0,-62);c.closePath()},i%2?'#fff3e0':'#f6dcc0',7);matN(o.eye||'open',o.mouth||'o',.95,0,o.ly||0)},o.r||0);
const xam=(k=1)=>{c.save();c.globalCompositeOperation='saturation';c.globalAlpha=k;c.fillStyle='#808080';c.fillRect(0,0,W,H);c.restore()};
const KH3=(y,C,fn)=>{c.save();c.beginPath();c.roundRect(24,y,1032,480,22);c.save();c.clip();c.translate(0,y);c.fillStyle=C;c.fillRect(0,0,W,480);fn();c.restore();rr(24,y,1032,480,22,null,13);c.restore()};
const mamT=(x,y,s)=>at(x,y,s,()=>{el(0,0,440,150,'#a5602f',12);el(0,-12,400,128,'#c98a4a',7)});
