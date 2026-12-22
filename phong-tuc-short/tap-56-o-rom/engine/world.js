// ===== Bối cảnh tập 56: ổ rơm =====
CH.b1={...CH.bebe,shirt:'#d9583a'};CH.b2={...CH.ongb,shirt:'#8a9a4a'};CH.b3={...CH.bebe,shirt:'#4f8fc8'};CH.b4={...CH.ongb,shirt:'#c8703a'};
{const h0=hair;hair=function(k,C,f){const m={b1:'bebe',b2:'ongb',b3:'bebe',b4:'ongb'}[k];h0(m||k,C,f)}}
const ROM=['#f0cf6a','#dcb04a','#e8c25c','#c99a3a'];
const NGOI={crouch:.42,lf:[52,0],lb:[24,0],tay:1};
const NA=(cm,act,o={})=>NHA(cm,{ga:0,...o},act);
const KHUNG=(y,C,fn)=>{c.save();c.beginPath();c.roundRect(24,y,1032,700,22);c.save();c.clip();c.translate(0,y);c.fillStyle=C;c.fillRect(0,0,W,700);fn();c.restore();rr(24,y,1032,700,22,null,13);c.restore()};
// đống cọng rơm trong elip rx,ry
const romD=(x,y,s,rx,ry,n=60,sd=0)=>at(x,y,s,()=>{shp(()=>{c.moveTo(-rx,8);c.bezierCurveTo(-rx*1.05,-ry*.7,-rx*.5,-ry,0,-ry);c.bezierCurveTo(rx*.5,-ry,rx*1.05,-ry*.7,rx,8);c.quadraticCurveTo(0,26,-rx,8);c.closePath()},'#dcb04a',9);for(let i=0;i<n;i++){const u=R(i+sd)*2-1,v=R(i*3+sd),X=u*rx*(1-v*.35)*.94,Y=-v*ry*.9*(1-u*u*.6),a=(R(i*7+sd)-.5)*1.4,L=34+R(i*5+sd)*40;line([[X-cos(a)*L,Y-sin(a)*L],[X+cos(a)*L,Y+sin(a)*L]],i%4?6:8,i%5==0?'#9a7428':ROM[i%4])}for(let i=0;i<14;i++){const q=(i/13*2-1)*rx*.96,a=-PI/2+q/rx*.9+sin(NOW*2+i)*.04,Y=-ry*Math.sqrt(max(0,1-(q/rx)**2))*.94;line([[q,Y],[q+cos(a)*46,Y+sin(a)*46]],9,OL);line([[q,Y],[q+cos(a)*46,Y+sin(a)*46]],5,ROM[i%4])}});
// bó rơm ôm: rộng 260 cao 320, gốc giữa
const boRom=(x,y,s,r=0,o={})=>at(x,y,s,()=>{for(let i=0;i<26;i++){const u=i/25*2-1;line([[u*70,150-abs(u)*20],[u*135+sin(i*3)*10,-170+R(i)*40]],15,OL)}for(let i=0;i<26;i++){const u=i/25*2-1;line([[u*70,150-abs(u)*20],[u*135+sin(i*3)*10,-170+R(i)*40]],9,ROM[i%4])}limb([[-92,30],[0,46],[92,30]],20,'#a5783a',6);if(o.mat)at(0,-50,2.3,()=>{el(0,6,44,34,'#f0cf6a',6);matN(o.eye||'vui',o.mouth||'big',1.2)})},r);
// cọng rơm có mặt dài L
const cong=(x,y,s,r,i=0,o={})=>at(x,y,s,()=>{rr(-110,-15,220,30,12,ROM[i%4],7);line([[-90,-5],[90,-5]],4,'rgba(255,255,255,.6)');for(const q of[-50,46])line([[q,-14],[q,14]],4,'#9a7428');if(o.mat)at(0,-2,1.25,()=>{el(0,4,34,26,ROM[i%4],5);matN(o.eye||'vui',o.mouth||'smile',1)})},r);
// giường tre: gốc giữa chân, rộng 640
const giuong=(x,y,s,o={})=>at(x,y,s,()=>{for(const q of[-290,290])limb([[q,-110],[q,4]],28,'#a9864a',8);for(let i=0;i<11;i++)limb([[-300+i*60,-124],[-300+i*60,-104]],18,'#c9a25a',5);rr(-330,-146,660,28,10,'#d2ad66',8);for(let i=0;i<5;i++)line([[-240+i*120,-144],[-240+i*120,-120]],5,'#9a7a3a')});
const chieu=(x,y,s,w=300)=>at(x,y,s,()=>{rr(-w,-16,w*2,24,8,'#e9d9a0',7);for(let i=0;i<Math.floor(w/22);i++)line([[-w+22+i*44,-14],[-w+22+i*44,6]],6,i%2?'#c8503c':'#5c8a55')});
// người nằm: mặt lên phía trên, có chăn. x,y: chỗ vai
const nam=(k,x,y,s,o={})=>at(x,y,s,()=>{man(k,{x:0,y:-26,s:1,nosh:1,f:1,rot:-PI/2,eye:o.eye||'open',mouth:o.mouth||'flat',tay:1,look:o.look||[0,0],hf:[30,-110],hb:[-30,-110],lf:[14,0],lb:[-14,0],...o.m});});
const chanM=(x,y,s,w,col,h=90)=>at(x,y,s,()=>{shp(()=>{c.moveTo(-w,10);c.bezierCurveTo(-w*1.06,-h*1.1,-w*.6,-h*1.15,-w*.3,-h);c.bezierCurveTo(0,-h*.85,w*.5,-h*1.2,w,-h*.5);c.quadraticCurveTo(w*1.1,-10,w,10);c.closePath()},col,9);for(let i=0;i<4;i++)shp(()=>{for(let k=0;k<5;k++){const a=k*1.257;c.moveTo(-w*.65+i*w*.4+12,-h*.45);c.ellipse(-w*.65+i*w*.4+cos(a)*12,-h*.45+sin(a)*12,9,9,0,0,7)}},'#ffe9a8',0)});
// hơi ấm có mặt
const amH=(x,y,s,i=0,o={})=>at(x,y,s,()=>{shp(()=>{c.moveTo(0,-54);c.bezierCurveTo(44,-20,48,40,0,44);c.bezierCurveTo(-48,40,-44,-20,0,-54);c.closePath()},o.col||'#ff9a4a',7);at(0,8,1.05,()=>matN(o.eye||(i%2?'open':'vui'),o.mouth||'big',1,o.lx||0));if(o.tay!==0)for(const q of[-1,1])limb([[q*36,10],[q*62,-8+sin(NOW*9+q+i)*12]],10,o.col||'#ff9a4a',5)},(o.r||0)+sin(NOW*5+i)*.08);
const khiB=(x,y,s,i=0,o={})=>at(x,y,s,()=>{el(0,0,44,44,'#cfeefb',7);el(-15,-18,10,7,'#fff',0);at(0,2,1.05,()=>matN(o.eye||(i%3?'vui':'open'),o.mouth||'smile',1));if(o.tay)for(const q of[-1,1])limb([[q*42,4],[q*74,-4+sin(NOW*5+i)*6]],11,'#cfeefb',5)});
const PNL=(cm,act,o=.7)=>PN(cm,act,o);
// tóc rơm cho Bin (đặt trong over)
const tocRom=()=>{for(let i=0;i<13;i++){const a=-PI*1.02+i*PI*1.04/12,X=cos(a)*52,Y=-226+sin(a)*52;for(const[W1,C]of[[11,OL],[6,ROM[i%4]]])line([[X,Y],[X+cos(a)*(46+R(i)*26),Y+sin(a)*(46+R(i)*26)]],W1,C)}};
