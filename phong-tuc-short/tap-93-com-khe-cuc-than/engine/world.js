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
CH.boN={...CH.bebe,shirt:'#4f8fc8',pants:'#5a4a3a'};CH.baN={...CH.me,shirt:'#96507e'};{const h1=hair;hair=function(k,C,f){h1(k=='boN'?'ongb':k=='baN'?'me':k,C,f)}}
const PH=(cm,act,n=.12)=>PN(cm,act,n);
// ===== đồ dùng chung loạt kinh nghiệm (tập 91-100) =====
const TT=(a,b,p,fn,z=1.08)=>{tia(a,b,540,1100,.4);VV(cam([540,960,1.0],[540,960,z],p),fn)};
const NG=(k,x,y,s,f,e,m,o={})=>man(k,{x,y,s,f,nosh:1,eye:e,mouth:m,tay:1,hf:[50,-150],hb:[-50,-150],...o});
const TD=(t,k,a,ta,b,tb,ca='#ffd23c',cb='#fff')=>{const s=k?b:a,z=Math.min(170,2060/s.length);pop(s,t,k?tb:ta,540,310,z,k?cb:ca)};
const HOIB=(x,y,o={})=>{const n=(o.n||5)*2;for(let i=0;i<n;i++){const q=NOW*(o.v||.5)+R(i*3+1),u=q%1,j=Math.floor(q);c.globalAlpha=Math.sin(Math.min(1,u*4)*1.57)*(1-u)*(o.a||.8);el(x+(R(i*7+j*3)-.5)*(o.w||50)*(o.n||5)*(.7+u*.6)+sin(NOW*2+i)*14,y-u*(o.h||230),(24+u*30)*(o.s||1),(20+u*24)*(o.s||1),o.C||'#fff',0);c.globalAlpha=1}};
const HAI=(k,C1,f1,s1,C2,f2,s2)=>{c.fillStyle='#3a2018';c.fillRect(0,0,W,H);KHUNG(90,C1,()=>{f1();nhan(s1,540,90,Math.min(.85,13/s1.length),'#ffd23c')});if(k)KHUNG(850,C2,()=>{f2();nhan(s2,540,90,Math.min(.85,13/s2.length),'#fff')})};
const HOI3=(t,t0,C='#ffd23c')=>{for(let i=0;i<3;i++){const u=back((t-t0-i*.15)/.3);if(u>0)at(250+i*290,980+(i%2)*-90,u+.001,()=>nhan('?',0,0,1.7,C),ve(t+i,4,.14))}};
const dongC=(w,h,n=40,C='#fffdf5',D='#efe6d2')=>{shp(()=>{c.moveTo(-w,0);c.quadraticCurveTo(-w*.6,-h*1.5,0,-h*1.5);c.quadraticCurveTo(w*.6,-h*1.5,w,0);c.closePath()},C,9);for(let i=0;i<n;i++){const u=R(i),a=(R(i+50)-.5)*2*(1-u*.8)*w*.8;el(a,-u*h*.98-6,9,6,D,0,R(i+9)*3)}};
const batX=(x,y,s,h,o={})=>at(x,y,s,()=>{if(h>0)at(0,-104,1,()=>dongC(122,h));shp(()=>{c.moveTo(-134,-110);c.quadraticCurveTo(-116,4,-48,10);c.lineTo(48,10);c.quadraticCurveTo(116,4,134,-110);c.quadraticCurveTo(0,-84,-134,-110);c.closePath()},o.col||'#fff',10);shp(()=>{c.moveTo(-118,-70);c.quadraticCurveTo(0,-40,118,-70)},null,7,'#4f8fc0');if(o.eye)at(0,-34,1,()=>matN(o.eye,o.mouth||'smile',1.4))},o.r||0);
// nồi: o.nuoc màu nước, o.fn vẽ đồ trong miệng nồi, o.vung đậy, o.hoi
const noiN=(x,y,s,o={})=>at(x,y,s,()=>{if(o.hoi)HOIB(0,-190,{C:o.hoiC||'#fff',n:4,h:210});el(0,-150,190,44,'#4a4850',10);if(o.nuoc)el(0,-146,168,34,o.nuoc,0);if(o.h)at(0,-146,[1.25,.5],()=>dongC(130,o.h,40,o.C,o.D));o.fn&&o.fn();shp(()=>{c.moveTo(-190,-150);c.quadraticCurveTo(-210,10,-120,26);c.lineTo(120,26);c.quadraticCurveTo(210,10,190,-150);c.quadraticCurveTo(0,-90,-190,-150);c.closePath()},o.col||'#5f5c66',11);for(const q of[-1,1])limb([[q*190,-110],[q*226,-100],[q*192,-70]],15,o.col||'#5f5c66',6);if(o.vung)vungN(0,-150-(o.nay?abs(sin(NOW*12))*8:0),1);if(o.eye)at(0,-36,1,()=>matN(o.eye,o.mouth||'smile',2,o.lx||0,o.ly||0))},0);
const vungN=(x,y,s,o={})=>at(x,y,s,()=>{shp(()=>{c.moveTo(-200,0);c.quadraticCurveTo(-170,-90,0,-94);c.quadraticCurveTo(170,-90,200,0);c.quadraticCurveTo(0,26,-200,0);c.closePath()},'#7a7684',11);rr(-26,-124,52,36,12,'#c98a4a',8);if(o.eye)at(0,-38,1,()=>matN(o.eye,o.mouth||'smile',1.7))},o.r||0);
// nồi cắt ngang: g mức gạo, n mức nước tính từ mặt gạo (đơn vị px)
const noiC=(x,y,s,g,n,o={})=>at(x,y,s,()=>{c.save();c.beginPath();c.moveTo(-230,-330);c.lineTo(230,-330);c.quadraticCurveTo(240,0,150,10);c.lineTo(-150,10);c.quadraticCurveTo(-240,0,-230,-330);c.closePath();c.fillStyle='#f3f6fa';c.fill();c.clip();if(n>0){c.fillStyle='#9fdcf7';c.fillRect(-260,-g-n,520,n+g);line([[-260,-g-n],[260,-g-n]],7,'#4f9ae8')}c.fillStyle='#fffdf5';c.fillRect(-260,-g,520,g+20);line([[-260,-g],[260,-g]],6,'#d9c9a0');for(let i=0;i<70;i++)el((R(i)-.5)*460,-R(i*3)*g,10,6,i%2?'#efe2c0':'#e6d6ae',0,R(i+5)*3);c.restore();shp(()=>{c.moveTo(-230,-330);c.quadraticCurveTo(-240,0,-150,10);c.lineTo(150,10);c.quadraticCurveTo(240,0,230,-330)},null,26,OL);shp(()=>{c.moveTo(-230,-330);c.quadraticCurveTo(-240,0,-150,10);c.lineTo(150,10);c.quadraticCurveTo(240,0,230,-330)},null,14,'#6f6c78')});
// ngón tay chỉ xuống, đầu ngón ở (0,0), đốt đầu dài 104
const ngonT=(x,y,s,o={})=>at(x,y,s,()=>{const S=o.C||'#efb98a',W_=o.w||1;limb([[52,-400],[66,-640]],118,o.T||'#96507e',10);limb([[-2,-24],[0,-250]],52*W_,S,10);rr(-44,-420,176,196,56,S,10);for(let i=0;i<3;i++)rr(28+i*36,-262+i*-8,40,82-i*6,20,S,8);limb([[-30,-330],[26,-296],[74,-300]],42,S,9);for(const q of[-98,-186])shp(()=>{c.moveTo(-17,q);c.quadraticCurveTo(0,q+9,17,q)},null,6);shp(()=>{c.moveTo(-13,-4);c.quadraticCurveTo(-15,-34,0,-36);c.quadraticCurveTo(15,-34,13,-4)},'#ffe6d2',5)},o.r||0);
const bepD=(x,y,s,q=1)=>at(x,y,s,()=>{kieng(0,0,1.5);for(let i=0;i<3;i++)limb([[-120+i*60,14],[-20+i*30,-8]],22,'#8a5a30',6);if(q)for(let i=0;i<3;i++)lua(-56+i*56,0,.9*q,1)});
const diaX=(x,y,s,fn)=>at(x,y,s,()=>{el(0,0,290,70,'#fff',10);el(0,-8,224,46,'#dfe9f2',6);el(0,-8,224,46,null,5,0,'#7aa8d8');fn&&fn()});
const timD=(x,y,s)=>at(x,y,s,()=>shp(()=>{c.moveTo(0,60);c.bezierCurveTo(-130,-20,-70,-100,0,-46);c.bezierCurveTo(70,-100,130,-20,0,60);c.closePath()},'#ff5a74',10));
const mamX=(x,y,s,fn)=>at(x,y,s,()=>{el(0,14,430,96,'#8a5a30',9);el(0,0,430,96,'#c98a4a',10);fn&&fn()});
// cảnh kết chung: người lớn k, Bin, và vật fn
const KET=(t,p,k,fn)=>{NHA(cam([560,1070,1.22],[560,1070,1.3],p),{ga:0},[M(1390,k,{x:200,y:1410,s:1.2,f:1,eye:'happy',mouth:'big',tay:1,hf:[80,-290+ve(t,8,18)],hb:[-50,-150]}),M(1410,'bin',{x:910,y:1430,s:1.25,f:-1,eye:'happy',mouth:'big',hf:[66,-236+ve(t,9,20)],hb:[-30,-100]}),[1400,fn]]);bbl(t)};
// ===== tập 93: cơm khê =====
const thanX=(x,y,s,o={})=>at(x,y,s,()=>{thanMat(0,0,1,o.q==null?1:o.q,{eye:o.eye||'open',mouth:o.mouth||'smile',lx:o.lx||0,ly:o.ly||0,nq:o.nq});if(o.lo)for(let i=0;i<16;i++)el((R(i)-.5)*230,60+(R(i+9)-.5)*70,7+R(i)*6,6+R(i)*5,'#3a201c',0)},0);
// mùi khê: đám khói xám có mặt
const muiK=(x,y,s,o={})=>at(x,y,s,()=>{for(const q of[[-40,8,40],[0,-16,52],[44,6,42],[4,22,46]])el(q[0],q[1],q[2],q[2]*.76,OL,0);for(const q of[[-40,8,32],[0,-16,44],[44,6,34],[4,22,38]])el(q[0],q[1],q[2],q[2]*.74,'#8f8a94',0);matN(o.eye||'open',o.mouth||'big',1.2,o.lx||0,o.ly||0)},o.r||0);
const gapT=(x,y,s,fn,r=0)=>at(x,y,s,()=>{for(const q of[-1,1])limb([[q*10,-10],[q*36,-260]],15,'#8a5a30',6);fn&&fn()},r);
const raX=(x,y,s,fn)=>at(x,y,s,()=>{el(0,-60,250,64,'#c98f45',10);fn&&fn();shp(()=>{c.moveTo(-250,-60);c.quadraticCurveTo(-200,70,0,76);c.quadraticCurveTo(200,70,250,-60);c.quadraticCurveTo(0,20,-250,-60);c.closePath()},'#dba85a',10);for(let i=-4;i<5;i++)line([[i*48,-20+abs(i)*-4],[i*36,64-abs(i)*8]],5,'#a5703a')});
const noiKhe=(x,y,s,o={})=>noiN(x,y,s,{h:46,C:'#f3e2b8',D:'#c9a25a',hoi:1,hoiC:'#8f8a94',...o});
