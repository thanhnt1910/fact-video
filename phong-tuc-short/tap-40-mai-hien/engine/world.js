// ===== Bối cảnh tập 40: mái hiên thấp, nhìn cắt ngang nhà =====
CH.khach={...CH.ong,hip:-190,tor:160,ll:[88,87],al:[86,80],shirt:'#c8703a',pants:'#4a4a55',pl:1,hair:'#2c1c16',skin:'#e3ae80'};let CURO={};{const h0=hair,f0=face;face=function(k,C,o){CURO=o;f0(k,C,o)};hair=function(k,C,f){h0(k=='khach'?'nong':k,C,f);if(f&&k=='khach'){if(CURO.u>0)at(26,-C.r-8,CURO.u,()=>{el(0,0,30,26,'#f09a86',6);el(-6,-8,9,6,'#ffc9bb',0)});if(CURO.u2>0)at(C.r+2,-14,CURO.u2,()=>el(0,0,26,24,'#f09a86',6))}}}
const HK=-426; // tâm đầu bác khách
const u_=(q=1)=>()=>{if(q>0)at(30,HK-66,q,()=>{el(0,0,30,26,'#f09a86',6);el(-6,-8,9,6,'#ffc9bb',0)})};
const SAN=1290;
// hiên: o.ngan 0..1 (mái ngắn và cao), o.storm, o.mua
function hien(o,act){const n=o.ngan||0,k=o.storm||0,m=(a,b='#4a4048')=>mix(a,b,k*.3);o.trungdat=0;troi(o);if(o.mayden)mayden(...o.mayden);dong(o);tre(1500,3300,985,430,(o.wind||0),k);san(o);dat(o);
 const EX=lerp(1000,640,n),EY=lerp(700,470,n);
 // trong nhà
 c.fillStyle=m('#e9c98f');c.beginPath();c.moveTo(-1200,-100);c.lineTo(-200,-100);c.lineTo(440,lerp(-120,EY-46,640/(EX+214))+24);c.lineTo(440,1260);c.lineTo(-1200,1260);c.closePath();c.fill();for(let i=0;i<40;i++)line([[-900+R(i)*1300,250+R(i+50)*900],[-868+R(i)*1300,250+R(i+50)*900]],5,m('#d3ac6c'));
 rr(-260,520,250,220,8,m('#7a4526'));c.fillStyle=m('#8fd3f4');c.fillRect(-238,542,206,176);for(let i=0;i<4;i++)limb([[-206+i*48,542],[-206+i*48,718]],9,m('#a5683a'),4);non(120,560,1.0);for(let i=0;i<4;i++)el(250+(i%2)*16,500+i*30,15,17,m('#fbf1e2'),5);
 // giường
 if(o.giuong!==0){for(const q of[-120,230])limb([[q,1150],[q,1252]],20,m('#8a5a30'),7);rr(-150,1120,410,38,10,m('#b98a52'),8);rr(-140,1092,130,32,14,'#fff',7)}
 // nền
 rr(-1200,1250,2120,70,6,m('#d8b48a'),8);for(let i=0;i<14;i++)line([[-1160+i*150,1254],[-1168+i*150,1316]],4,m('#b58a60'));rr(-1200,1318,2190,40,6,m('#b5764a'),8);
 // vách ngoài có cửa mở
 limb([[430,560],[430,700]],40,m('#c79a5c'),8);limb([[430,640],[430,1250]],16,m('#7a4526'),7);poly([[438,700],[520,730],[520,1240],[438,1250]],m('#8a5230'),8);line([[479,730],[479,1236]],5,m('#5e3a22'));
 const L=[...act];L.push([1262,()=>{const px=lerp(890,600,n);limb([[px,EY+30-(1000-px)*.1],[px,1250]],30,m('#a0643a'),8);rr(px-34,1232,68,26,6,m('#9a9a94'),7)}]);
 if(o.ga!==0){const gx=o.gax||1700;L.push([1480,()=>ga(gx+sin(NOW*.5)*30,1480,1,cos(NOW*.5)>0?1:-1,NOW,1)])}
 L.sort((a,b)=>a[0]-b[0]).forEach(q=>q[1]());
 // mái
 shp(()=>{c.moveTo(-1200,-120);c.lineTo(-200,-120);c.lineTo(EX+14,EY-46);c.lineTo(EX,EY+16);c.lineTo(-1200,lerp(280,160,n));c.lineTo(-1200,-120);c.closePath()},m('#c8603a'),10);c.save();c.clip();for(let r=0;r<18;r++)for(let i=0;i<34;i++){const u=i/33,X=lerp(-900,EX+20,u),Y=lerp(-420,EY-60,u)+r*40;shp(()=>c.arc(X,Y,26,.2,PI+.4),m(r%2?'#d06a40':'#bd5733'),4,m('#7c3320'))}c.restore();line([[-200,-120],[EX+14,EY-46]],12,OL);limb([[-200,lerp(330,190,n)],[EX-6,EY+18]],18,m('#8a5230'),7);
 if(o.rain)hatMua(o,EX,EY);if(o.sau)o.sau(EX,EY)}
// mưa hắt xiên từ phải sang, bị mái chặn: mọi giọt tính theo toạ độ thế giới
function hatMua(o,EX,EY){const q=o.rain,sl=.5;c.lineCap='round';for(let i=0;i<200*q;i++){const sp=1500+R(i)*500,u=((NOW*sp+R(i*7.1)*2300)%2300),y0=-500+u,x0=300+R(i*3.3)*2100-u*sl+500;const roofY=x0<EX?lerp(EY-46,-120,cl((EX-x0)/(EX+200))):9999;if(x0<EX+16&&y0>roofY-20){// dưới mái: chỉ có giọt lọt qua mép ngoài
   const xe=EX+14-(y0-EY)*sl;if(y0<EY||x0<xe)continue}if(y0>1560)continue;if(x0<440&&!o.ngan)continue;if(y0>1240&&x0<930)continue;line([[x0,y0],[x0-22,y0+46]],5,'rgba(214,238,250,.9)')}
 for(let i=0;i<8;i++){const u=(NOW*1.7+i/8)%1;giotN(EX+4+u*4,EY+20+u*(1400-EY),.95)}for(let i=0;i<24;i++){const u=(NOW*2.4+R(i))%1;c.globalAlpha=1-u;el(1010+R(i*5)*900,1390+R(i*9)*150,6+u*24,3+u*7,null,4,0,'#e8f6fd');c.globalAlpha=1}}
// tia nắng có mặt: đầu tại (x,y), hướng xuống trái
function tiaN(x,y,s,o={}){at(x,y,s,()=>{c.save();c.rotate(-.96);const g=c.createLinearGradient(0,0,620,0);g.addColorStop(0,'rgba(255,220,80,.95)');g.addColorStop(1,'rgba(255,220,80,0)');c.beginPath();c.moveTo(0,-34);c.lineTo(620,-60);c.lineTo(620,60);c.lineTo(0,34);c.closePath();c.fillStyle=g;c.fill();c.restore();el(0,0,62,60,'#ffdc52',8);matN(o.eye||'open',o.mouth||'smile',1.5,o.lx||0,o.ly||0);if(o.u)el(-30,-54,20,17,'#f09a86',5);for(const q of[-1,1])limb([[q*56,10],[q*86,-6+sin(NOW*9+q)*10]],10,'#ffc93c',5)},o.r||0)}
function cho(x,y,s,o={}){at(x,y,[s*(o.f||1),s],()=>{const w=sin(NOW*(o.ngu?1:9))*(o.ngu?3:16);c.globalAlpha=.2;el(0,2,100,11,'#2a1208',0);c.globalAlpha=1;if(o.ngu){el(-10,-34,96,38,'#d9a05a',8);shp(()=>{c.moveTo(-96,-30);c.quadraticCurveTo(-140,-16,-120,2)},null,24,OL);shp(()=>{c.moveTo(-96,-30);c.quadraticCurveTo(-140,-16,-120,2)},null,12,'#d9a05a');at(76,-30,1,()=>{el(0,0,46,36,'#d9a05a',8);shp(()=>{c.moveTo(-26,-26);c.quadraticCurveTo(-54,-10,-44,20);c.quadraticCurveTo(-24,14,-12,-20);c.closePath()},'#a5703a',6);el(30,8,26,17,'#f4dcb4',6);el(46,2,8,7,OL,0);shp(()=>c.arc(8,-8,8,PI*.1,PI*.9),null,6)})}else{for(const q of[-50,-28,34,54])limb([[q,-50],[q,-8]],16,'#d9a05a',6);shp(()=>{c.moveTo(-70,-80);c.quadraticCurveTo(-110,-100+w,-104,-134+w)},null,24,OL);shp(()=>{c.moveTo(-70,-80);c.quadraticCurveTo(-110,-100+w,-104,-134+w)},null,12,'#d9a05a');el(-4,-72,76,36,'#d9a05a',8);at(74,-116,1,()=>{el(0,0,44,38,'#d9a05a',8);el(28,12,26,18,'#f4dcb4',6);el(46,4,8,7,OL,0);el(8,-8,6,8,OL,0);shp(()=>{c.moveTo(-20,-30);c.quadraticCurveTo(-50,-20,-42,18);c.quadraticCurveTo(-20,10,-8,-24);c.closePath()},'#a5703a',6)})}})}
const amchen=(x,y,s)=>at(x,y,s,()=>{el(0,6,92,18,'#a5683a',6);shp(()=>{c.moveTo(-40,0);c.bezierCurveTo(-56,-40,-30,-60,0,-60);c.bezierCurveTo(30,-60,56,-40,40,0);c.closePath()},'#7a4a3a',7);el(0,-62,12,8,'#5a3428',5);limb([[42,-24],[66,-44]],10,'#7a4a3a',5);for(const q of[-68,70])poly([[q-14,-18],[q+14,-18],[q+10,4],[q-10,4]],'#fff',5)});
const roD=(x,y,s,q)=>at(x,y,s,()=>{for(let i=-5;i<6;i++)limb([[i*8,20],[i*16*(1+(1-q)*.3),-60*q-30*(1-q)]],6,'#d9b06a',3);for(let k=0;k<5*q;k++)shp(()=>c.ellipse(0,14-k*14,44+k*9,10+k,0,0,PI),null,6,'#a5783a');el(0,22,44,12,'#c99a55',6)});
