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
// ===== tập 68: trộm vía =====
const PH=(cm,act,n=.12)=>PN(cm,act,n);
// mặt em bé: tâm (0,0)
const beM=(x,y,s,o={})=>at(x,y,s,()=>{el(0,0,74,66,'#ffdcbc',8);for(const q of[-1,1])el(q*72,6,13,16,'#ffdcbc',6);for(const q of[-1,1])el(q*44,24,26,22,'#ffb8a4',0);shp(()=>{c.moveTo(-10,-60);c.quadraticCurveTo(-6,-96,16,-88);c.quadraticCurveTo(26,-78,12,-72)},null,8);at(0,0,1,()=>matN(o.eye||'open',o.mouth||'smile',1.5,o.lx||0,o.ly||0));},o.r||0);
// nôi tre: gốc giữa đáy
const noiB=(x,y,s,o={})=>at(x,y,s,()=>{const r=o.lac?sin(NOW*o.lac)*.08:0;for(const q of[-1,1])limb([[q*120,-20],[q*170,20]],20,'#8a5a30',7);c.rotate(r);if(o.be!==0){beM(-60,-196+(o.nhun||0),.98,o);}shp(()=>{c.moveTo(-190,-170);c.quadraticCurveTo(-170,0,-100,0);c.lineTo(100,0);c.quadraticCurveTo(170,0,190,-170);c.quadraticCurveTo(0,-120,-190,-170);c.closePath()},'#d9a85a',9);for(let i=-4;i<5;i++)line([[i*40,-140],[i*24,-6]],5,'#a5783a');line([[-172,-90],[172,-90]],5,'#a5783a');shp(()=>{c.moveTo(-60,-150);c.quadraticCurveTo(60,-210,186,-168);c.quadraticCurveTo(170,-90,120,-86);c.quadraticCurveTo(20,-80,-60,-150);c.closePath()},'#8fcbe8',8);for(let i=0;i<5;i++)el(10+i*32,-136+(i%2)*22,7,7,'#fff',0)});
const viaM=(x,y,s,i=0,o={})=>at(x,y,s,()=>{const g=c.createRadialGradient(0,0,8,0,0,110);g.addColorStop(0,'rgba(255,255,220,.9)');g.addColorStop(1,'rgba(255,255,200,0)');c.fillStyle=g;c.fillRect(-120,-120,240,240);el(0,0,54,54,['#fff3a8','#ffd0dc','#c8ecff'][i%3],7);if(o.tay)for(const q of[-1,1])limb([[q*50,6],[q*82,-14+sin(NOW*9+q+i)*14]],9,'#fff3a8',4);matN(o.eye||(i%2?'vui':'open'),o.mouth||'smile',1.25,o.lx||0)},o.r||0);
const mamC=(x,y,s,o={})=>at(x,y,s,()=>{const z=o.run?ve(NOW,34,5):sin(NOW*3)*6;limb([[0,0],[z*.4,-90],[z,-170]],18,'#7fb84a',6);for(const q of[-1,1])at(z,-168,1,()=>shp(()=>{c.moveTo(0,0);c.quadraticCurveTo(q*50,-100,q*140,-70);c.quadraticCurveTo(q*110,10,0,0);c.closePath()},'#8cd05c',8),q*.05*sin(NOW*4));mat(z*.6,-100,1.25,'#7fb84a',o,1.3)});
const chuB=(tx,x,y,s,C='#fff',B='#fff')=>at(x,y,s,()=>{c.font='800 72px Baloo';const w=c.measureText(tx).width/2+46;rr(-w,-66,w*2,132,40,B,9);poly([[-40,60],[0,60],[-40,112]],B,8);rr(-46,48,56,14,0,B,0);c.textAlign='center';c.textBaseline='middle';c.fillStyle=C;c.fillText(tx,0,6)});
CH.meb={...CH.me,shirt:'#c86a8a'};
