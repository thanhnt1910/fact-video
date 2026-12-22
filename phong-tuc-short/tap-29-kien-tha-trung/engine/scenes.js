// Mỗi cảnh: [câu, phần bắt đầu, phần kết thúc trong câu, tên, hàm(t giây, d dài, p 0..1)]
const S=[];const canh=(cau,a,b,ten,f)=>S.push({cau,a,b,ten,f});
const V=(cm,o,act)=>view(FULL,cm,()=>sanNha(o,act));
const M=(y,k,o)=>[y,()=>man(k,o)];
const ve=(t,w=9,a=14)=>sin(t*w)*a;
// tư thế dùng lại
const ngoiThem=(o)=>({y:1186,s:1.12,crouch:.36,hx:-12,lb:[16,0],lf:[42,0],...o});      // ngồi mép thềm
const NHA=[560,900,1.08],RONG=[960,1010,.82];
// ===== 1 =====
canh(1,0,.56,'c1a_ba_goi_thu_thoc',(t,d,p)=>{const j=abs(sin(t*7))*16;V(cam([1130,980,.92],[1150,1010,1.02],p),{},[
 M(1290,'ong',{x:1470,y:1290,f:-1,s:1.08,hb:[-58,-150+ve(t,4,4)],hf:[66,-220+ve(t,4,6)],eye:'wide',mouth:'o',look:[-.6,0],tilt:.1}),
 M(1330,'bin',{x:845,y:1360,f:1,s:1.12,hf:[78,-196+ve(t,5,6)],hb:[-72,-190+ve(t,5,6)],eye:'wide',mouth:'o',look:[.6,0],tilt:-.12}),
 M(1420,'ba',{x:1180,y:1440,s:1.16,up:j,f:1,hb:[-96,-330+ve(t,11,26)],hf:[98,-330-ve(t,11,26)],mouth:'shout',brow:.5,lb:[-34,0],lf:[36,0]})]);
 pop('THU THÓC NGAY!',t,.35,540,330,132)});
canh(1,.56,1,'c1b_nang_ma',(t,d,p)=>{V(cam([1140,900,1.18],[1115,1060,1.42],p),{sx:1240,sy:330},[
 M(1290,'ong',{x:1270,y:1420,f:-1,s:1.1,hf:[74,-392],eye:'open',look:[.2,-.8],mouth:'flat',tilt:-.12,sweat:1}),
 M(1330,'bin',{x:990,y:1430,f:1,s:1.12,hf:[72,-286],look:[.4,-.9],mouth:'o',sweat:1,tilt:-.14})]);
 pop('ĐANG NẮNG MÀ?',t,.3,540,300,112,'#fff')});
// ===== 2: nhìn từ trên xuống =====
canh(2,0,1,'c2_tu_tren_xuong',(t,d,p)=>{view(FULL,cam([0,0,1],[0,40,1.12],p),()=>{c.fillStyle='#74b84c';c.fillRect(-900,-1300,1800,2600);for(let i=0;i<240;i++){const x=-800+R(i)*1600,y=-1200+R(i*2.7)*2400;line([[x,y],[x+7,y-16]],5,i%2?'#5b9f3a':'#93d066')}
 rr(-470,-560,940,1240,14,'#dd9a6c',12);for(let i=1;i<16;i++)line([[-464,-560+i*78],[464,-560+i*78]],4,'#c27e52');for(let i=0;i<16;i++)for(let j=0;j<7;j++)line([[-464+j*140+(i%2)*70,-560+i*78],[-464+j*140+(i%2)*70,-482+i*78]],4,'#c98659');
 rr(-390,-300,780,880,70,'#f3bf3a',10);c.save();c.beginPath();c.roundRect(-390,-300,780,880,70);c.clip();const a=t*.95-1.2;for(let i=0;i<9;i++)shp(()=>{for(let y=-300;y<=590;y+=30)c.lineTo(-350+i*88+sin(y*.02+i)*9,y)},null,9,'#dba02c');for(let i=0;i<420;i++)el(-390+R(i)*780,-300+R(i*3.3)*880,8,3.6,i%3?'#ffe38f':'#c98a22',0,R(i*2)*3);
 c.restore();shp(()=>{c.rect(-900,-1300,1800,700)},'#c8603a',12);for(let r=0;r<9;r++)for(let i=0;i<24;i++)shp(()=>c.arc(-860+i*76+(r%2)*38,-1260+r*76,40,0,PI),r%2?'#d06a40':'#bd5733',5,'#7c3320');
 const nx=-180+sin(t*1.1)*190,ny=130+t*46;at(nx,ny,1,()=>{const g=abs(sin(t*4));limb([[18,30],[10,120+g*70]],11,'#b77c42',6);rr(-48,116+g*70,116,22,5,'#a5682f',7);el(6,60,17,17,'#f0bf94',7);el(0,0,64,36,'#96507e',8);c.globalAlpha=.25;el(14,24,120,112,'#2a1208',0);c.globalAlpha=1;el(0,0,112,112,'#f0d796',9);for(const q of[84,56,28])el(0,0,q,q,null,4,0,'#b98f45');el(0,0,8,8,'#b98f45',4)});
 for(let i=0;i<4;i++){const x=300-i*52+sin(t+i)*6,y=-430+cos(t*1.4+i)*14;el(x,y,i?14:30,i?11:22,i?'#ffd84a':'#b8532c',6);el(x-(i?13:32),y-2,i?8:14,i?8:13,i?'#ffd84a':'#c8653a',5)}});
 pop('MỚI NỬA BUỔI',t,.3,540,300,112,'#fff')});
// ===== 3 =====
canh(3,0,1,'c3_bin_ngoi_them',(t,d,p)=>{V(cam([700,1000,.95],[600,1010,1.45],p),{kien:0,thoc:1},[
 M(1190,'bin',ngoiThem({x:440,f:1,hf:[74,-74+ve(t,8,9)],hb:[24,-72],look:[.5,.8],mouth:'smile',tilt:.12,hold:()=>{c.rotate(.9);limb([[0,-26],[0,96]],7,'#8a5a30',5)}}))]);
 const k=ve(t,8,1);pop('LÚC NÃY…',t,.15,540,300,108,'#fff')});
// ===== 4 =====
canh(4,0,.3,'c4a_bin_thay_kien',(t,d,p)=>{V(cam([600,1040,1.35],[610,960,1.55],p),{kien:1,ksp:80},[
 M(1190,'bin',ngoiThem({x:420,f:1,eye:'wide',mouth:'o',look:[.9,-.1+p*-.5],tilt:.06,hf:[40,-64],hb:[10,-64]}))])});
function macroCot(t,tr=[0,0,1],egg=1,n=8){view(FULL,[tr[0],tr[1],tr[2]],()=>{troi({});dong({});c.fillStyle='#e9c98f';c.fillRect(-1500,-1500,1130,3400);line([[-370,-1500],[-370,1900]],0,OL);shp(()=>c.rect(-370,-1500,740,3400),'#a8683c',14);
 for(let i=0;i<26;i++){const x=-330+R(i)*650,y=-1400+R(i*3)*3000,h=150+R(i*5)*260;shp(()=>{c.moveTo(x,y);c.quadraticCurveTo(x+20,y+h*.5,x-4,y+h)},null,7,i%2?'#7f4a28':'#c07f4e')}el(-160,-430,46,70,'#8c5230',9);el(-160,-430,20,36,'#6b3b20',6);el(190,520,40,62,'#8c5230',9);
 for(let k=0;k<n;k++){const y=1150-((t*210+k*300)%(n*300));kien(40+sin(y*.006)*90,y,2.5,-PI/2+cos(y*.006)*-.35,t+k*.3,egg)}})}
canh(4,.3,.72,'c4b_can_dan_kien',(t,d,p)=>{macroCot(t,[lerp(30,0,p),lerp(120,-80,p),lerp(1.15,.9,p)]);pop('HẠT GÌ TRẮNG TRẮNG?',t,.7,540,300,100)});
canh(4,.72,1,'c4c_bin_ngo_theo',(t,d,p)=>{V(cam([520,960,2.0],[520,930,2.3],p),{kien:1,ksp:80},[M(1190,'bin',ngoiThem({x:440,f:1,crouch:.1,eye:'wide',mouth:'o',look:[.9,-.3-p*.7],tilt:-.05-p*.16,hf:[52,-170],hb:[-40,-60]}))])});
// ===== 5 =====
canh(5,0,1,'c5_kien_trom_gao',(t,d,p)=>{const j=t<.5?sin(t/.5*PI)*70:abs(sin(t*8))*10;V(cam([720,1000,1.12],[700,1000,1.25],p),{kien:1,ksp:80},[
 M(1290,'ba',{x:1030,y:1290,s:1.12,f:-1,hf:[36,-190],hb:[-8,-190],eye:'wide',mouth:'o',look:[.3,0],hold:()=>cao(130,.12)}),
 M(1240,'bin',{x:800,y:1250,f:-1,s:1.15,up:j,hf:[106,-236+ve(t,12,5)],hb:[-70,-226],mouth:'shout',eye:'wide',look:[.8,-.3],lb:[-30,0],lf:[32,0]})]);
 pop('KIẾN TRỘM GẠO!',t,.45,540,330,126)});
// ===== 6 =====
canh(6,0,.45,'c6a_ba_cui_nhin',(t,d,p)=>{const o=go('ba',{y:1262,s:1.14},t,0,.75,1010,800);const L=E(t,.65,1.1);if(L>0){o.f=-1;o.lean=.42*L;o.hb=[lerp(-40,6,L),-66];o.hf=[46,-74-20*L];o.look=[.8,.1];o.eye=L>.6?'open':'open'}V(cam([740,1010,1.2],[660,1010,1.6],p),{kien:1,ksp:80},[M(1262,'ba',o),
 M(1190,'bin',{x:430,y:1080,f:1,s:1.12,hf:[58,-150],hb:[-34,-86],look:[.8,.1],eye:'wide',mouth:'o',lean:.12})])});
canh(6,.45,1,'c6b_gao_hay_trung',(t,d,p)=>{const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#ffe9b4');g.addColorStop(1,'#f3b765');c.fillStyle=g;c.fillRect(0,0,W,H);for(let i=0;i<16;i++)at(540,860,1,()=>poly([[0,0],[1700,-90],[1700,90]],'rgba(255,255,255,.22)',0),i*PI/8+t*.12);
 const a=back(t/.35),b=back((t-.55)/.35);at(290,640,[a,a],()=>{el(0,20,190,190,'#fff8e8',10);gao(0,20,6.6,-.3+ve(t,3,.05));});at(790,880,[max(0,b),max(0,b)],()=>{el(0,20,215,215,'#fff8e8',10);kien(-52,34+ve(t,6,4),3.2,-.25,t,1)});
 pop('GẠO',t,.1,290,905,90,'#fff',0);tich(425,500,1.5,t,.5,0);pop('TRỨNG KIẾN',t,.75,770,1160,92,'#ffd23c',0);tich(950,700,1.5,t,.95,1)});
// ===== 7 =====
canh(7,0,.36,'c7a_ba_ngo_troi',(t,d,p)=>{V(cam([830,1010,1.35],[900,900,1.5],p),{kien:1,wind:.15+p*.3},[M(1190,'bin',{x:560,y:1240,f:1,look:[.8,-.4],mouth:'smile'}),
 M(1262,'ba',{x:830,y:1290,s:1.16,f:1,hf:[74,-366],hb:[-54,-150],look:[.9,-.4],mouth:'flat',brow:.4,tilt:-.08})])});
canh(7,.36,.72,'c7b_vet_may_den',(t,d,p)=>{V(cam([2050,560,1.05],[2250,600,1.2],p),{wind:.35,storm:.12+.2*p,sx:1700,sy:60,mayden:[2470-p*130,560,1.0]},[]);pop('MÂY ĐEN KÌA!',t,.35,540,340,120)});
canh(7,.72,1,'c7c_gio_doi',(t,d,p)=>{V(cam([1900,560,1.15],[1960,540,1.3],p),{wind:1.1,storm:.35,mayden:[2500,300,1.2]},[]);for(let i=0;i<7;i++){const x=(t*1500+i*330)%1900-500,y=430+i*130;c.globalAlpha=.8;shp(()=>{c.moveTo(x,y);c.bezierCurveTo(x+140,y-50,x+260,y+40,x+390,y);c.bezierCurveTo(x+450,y-24,x+430,y-70,x+396,y-52)},null,8,'#fff');c.globalAlpha=1}});
// ===== 8 =====
canh(8,0,1,'c8_ba_ho',(t,d,p)=>{const z=t<.3?0:sin(t*40)*4*(1-p);V(cam([850+z,860,2.2],[850+z,850,2.6],p),{wind:.7,storm:.4},[M(1262,'ba',{x:830,y:1210,s:1.16,f:1,lean:.08+ve(t,10,.02),hb:[-46,-312],hf:[78,-316],bb:-1,bf:-1,armsFront:1,mouth:'shout',eye:'open',brow:.8,tilt:-.1})]);
 for(let i=0;i<3;i++){const q=(t*1.8+i/3)%1;c.globalAlpha=1-q;shp(()=>c.arc(650,1010,130+q*330,-.55,.45),null,16,'#fff');c.globalAlpha=1}
 pop('CẢ NHÀ ƠI!',t,.1,540,300,134)});
// ===== 9 =====
const gatThoc=(t)=>{for(let i=0;i<10;i++){const u=(t*1.7+R(i))%1;el(1130+R(i)*70-u*70,1190-sin(u*PI)*80,8,4,'#ffd860',3,u*9)}};
function ongCao(t,x,y,s=1.12){const u=(sin(t*4.2)+1)/2;return{x,y,s,f:-1,lean:.2+u*.16,hb:[26+u*40,-176],hf:[58+u*40,-140],lb:[-36,0],lf:[38,0],mouth:'flat',sweat:1,brow:.4,mid:()=>{const hx=58+u*40;c.save();c.translate(hx,-140);c.rotate(-.72);limb([[0,-70],[0,176]],8,'#b77c42',5);rr(-46,170,92,20,5,'#a5682f',6);for(let i=0;i<6;i++)limb([[-37+i*15,190],[-37+i*15,202]],3,'#a5682f',4);c.restore()}}}
function baXuc(t,x,y,s=1.14){const u=(t*1.25)%1,g=u<.45?ss(u/.45):1-ss((u-.45)/.55);return{x,y,s,f:-1,lean:.62-g*.3,crouch:.16,hb:[lerp(70,30,g),lerp(-34,-150,g)],hf:[lerp(92,58,g),lerp(-30,-150,g)],bf:-1,lb:[-26,0],lf:[26,0],mouth:'flat',brow:.3,hold:()=>{at(8,0,1,()=>{shp(()=>{c.moveTo(-34,-8);c.lineTo(34,-14);c.quadraticCurveTo(28,24,-6,22);c.closePath()},'#c98f45',6);if(g>.2||u<.45)shp(()=>{c.moveTo(-28,-9);c.quadraticCurveTo(0,-40,30,-13);c.closePath()},'#f3bf3a',5)})}}}
function binKeo(t,x,y,s=1.12,v=-150){const o={k:'bin',x,y,s,f:-1,lean:-.34,eye:'shut',mouth:'flat',sweat:1,hb:[34,-108],hf:[40,-100]};gait(o,-v,2.6);o.f=1;o.lean=-.36;return o}
canh(9,0,.42,'c9a_ca_nha_thu_thoc',(t,d,p)=>{const q=lerp(1,.72,p),bx=1050-t*110;V(cam([1130,1040,.86],[1080,1040,.98],p),{thoc:q,wind:.6,storm:.35+.15*p,mayden:[2000-p*160,120,1.3],ga:0},[
 M(1200,'ong',ongCao(t,1640-p*50,1215)),[1330,()=>thung(1000,1330,1.05,.25+p*.7)],M(1335,'ba',baXuc(t,1150,1360)),
 [1470,()=>{const o=binKeo(t,860-t*70,1480,1.15,70);o.f=1;bao(o.x+118,1486,.95,.18+ve(t,11,.05));man('bin',o)}]])});
canh(9,.42,.7,'c9b_ong_cao_ba_xuc',(t,d,p)=>{V(cam([1290,1130,1.55],[1230,1130,1.7],p),{thoc:lerp(.72,.5,p),wind:.7,storm:.55},[M(1140,'ong',ongCao(t+.4,1500,1235)),[1330,()=>thung(1060,1340,1.05,.8)],M(1335,'ba',baXuc(t+.3,1215,1370)),[1331,()=>gatThoc(t)]])});
canh(9,.7,1,'c9c_bin_keo_bao',(t,d,p)=>{const x=900-t*85;V(cam([940,1250,1.7],[840,1250,1.75],p),{thoc:.4,wind:.8,storm:.65,ga:0},[[1470,()=>{const o=binKeo(t,x,1480,1.2,85);o.f=1;bao(x+126,1488,1.05,.2+ve(t,12,.07));for(let i=0;i<4;i++){const u=(t*2+i/4)%1;c.globalAlpha=.7*(1-u);el(x+190+u*70,1476-u*30,16+u*20,12+u*14,'#e8c9a4',4,0,'#a5785a');c.globalAlpha=1}man('bin',o)}]]);pop('HÂY… DÔ!',t,.1,540,330,120)});
// ===== 10 =====
canh(10,0,.55,'c10a_thung_cuoi',(t,d,p)=>{const mk=(k,y,x0,x1,o)=>go(k,{y,f:-1,...o},t,0,d*.98,x0,x1);const o=mk('ong',1080,860,330,{s:1.1,hb:[44,-190],hf:[62,-186],mouth:'big',brow:.5});o.mid=()=>thung(70,-176,.95,.9);
 const b=mk('ba',1068,680,180,{s:1.1,mouth:'big'}),n=mk('bin',1086,1010,500,{s:1.1,hb:[-40,-190],hf:[46,-200],mouth:'big',eye:'happy'});
 V(cam([640,960,1.2],[440,930,1.4],p),{thoc:0,trong:1,wind:1,storm:.8,rain:0,ga:0},[M(1068,'ba',b),M(1080,'ong',o),M(1086,'bin',n)])});
canh(10,.55,1,'c10b_mua_do',(t,d,p)=>{const s=sin(t*50)*7*max(0,1-t*2);V(cam([1080+s,960,.84],[1080,990,.92],p),{thoc:0,trong:1,wind:1,storm:1,rain:cl(t*4),puddle:cl(t*1.2),mayden:[1250,60,1.5]},[]);if(t<.12){c.globalAlpha=.4*(1-t/.12);c.fillStyle='#fff';c.fillRect(0,0,W,H);c.globalAlpha=1}pop('ÀO ÀO!',t,.12,540,360,170,'#8fdcff')});
// ===== 11 =====
const MUA={thoc:0,trong:1,wind:.4,storm:.9,rain:1,puddle:1};
canh(11,0,1,'c11_sao_ba_biet',(t,d,p)=>{V(cam([400,860,1.75],[390,850,2.1],p),MUA,[M(1070,'ba',{x:560-90,y:1076,s:1.1,f:-1,mouth:'smile',eye:t%1.4>.9?'happy':'open',look:[.4,.5]}),
 M(1082,'bin',{x:300,y:1084,s:1.12,f:1,up:abs(sin(t*6))*8,eye:'wide',mouth:'talk',look:[.8,-.8],tilt:-.18,hb:[-24,-190],hf:[36,-190],bb:-1,armsFront:1})]);pop('SAO BÀ BIẾT?',t,.3,540,290,126)});
// ===== 12 =====
function chong(x,y){for(const q of[-150,150])limb([[x+q,y-60],[x+q,y]],16,'#c99a55',6);rr(x-180,y-78,360,24,8,'#dcb46a',7);for(let i=-5;i<6;i++)line([[x+i*32,y-74],[x+i*32,y-58]],4,'#a5783a')}
const ngoiChong=(k,o)=>({y:1078,s:1.08,crouch:k=='bin'?.12:.4,hx:-10,lb:[24,k=='bin'?-26:0],lf:[48,k=='bin'?-26:0],nosh:1,...o});
canh(12,0,.42,'c12a_ba_ngoi_ke',(t,d,p)=>{V(cam([330,920,1.5],[330,910,1.65],p),MUA,[[1050,()=>chong(330,1080)],M(1066,'ba',ngoiChong('ba',{x:410,f:-1,mouth:'talk',hf:[72,-190+ve(t,5,14)],hb:[10,-120],eye:'open',look:[.6,.3]})),M(1067,'bin',ngoiChong('bin',{x:240,y:1066,f:1,mouth:'smile',eye:'wide',look:[.7,-.5],tilt:-.12+ve(t,2,.03)}))])});
// đồng ruộng ngày xưa
function dongXua(o,act){troi(o);if(o.mayden)mayden(...o.mayden);const k=o.storm||0,m=a=>mix(a,'#5c6a66',k*.6);shp(()=>{c.moveTo(-1500,860);for(let x=-1500;x<4000;x+=380)c.quadraticCurveTo(x+190,600+R(x+3)*90,x+380,840);c.lineTo(4000,1000);c.lineTo(-1500,1000);c.closePath()},m('#86bd8d'),6);
 if(o.tre!==0)tre(-200,420,960,520,o.wind||.1,k);at(1500,955,.9,()=>{poly([[-190,-150],[190,-150],[170,0],[-170,0]],m('#dfb878'));poly([[-250,-140],[0,-330],[250,-140]],m('#c69a4c'));rr(-40,-105,80,105,4,m('#5a3420'))});
 for(let r=0;r<9;r++){const y=940+r*70,h=70;c.fillStyle=m(r%2?'#a9d65a':'#97c94e');c.fillRect(-1500,y,5500,h+2);for(let i=0;i<90;i++){const x=-600+i*36+(r%2)*18,sw=sin(NOW*2+i*.4+r)*(5+(o.wind||0)*16);if(r>1&&r<5)continue;line([[x,y+h],[x+sw-6,y+h-44-r*5]],7,m('#5f9a30'));line([[x+4,y+h],[x+sw+12,y+h-36-r*5]],6,m('#c5e87a'))}}
 shp(()=>c.rect(-1500,1085,5500,180),m('#c99a66'),8);for(let i=0;i<40;i++)el(-600+i*83,1110+R(i)*130,14,6,m('#a97a4a'),0);
 act.sort((a,b)=>a[0]-b[0]).forEach(q=>q[1]());for(let i=0;i<60;i++){const x=-500+i*48,sw=sin(NOW*2.2+i)*(6+(o.wind||0)*16);shp(()=>{c.moveTo(x-8,1660);c.quadraticCurveTo(x+sw*.4,1540,x+sw+16,1470+R(i)*40);c.quadraticCurveTo(x+16,1560,x+12,1660)},m(i%2?'#6fae3a':'#8ccb4c'),5)}c.fillStyle=m('#6fae3a');c.fillRect(-1500,1560,5500,1200)}
const cuoc=()=>{limb([[0,-120],[0,186]],9,'#b77c42',5);poly([[-8,176],[58,186],[52,214],[-8,204]],'#8d949c',6)};
const XUA=f=>{f();c.globalCompositeOperation='multiply';c.fillStyle='#ffe6b8';c.fillRect(0,0,W,H);c.globalCompositeOperation='source-over';const g=c.createRadialGradient(540,900,560,540,900,1250);g.addColorStop(0,'rgba(90,50,20,0)');g.addColorStop(1,'rgba(90,50,20,.42)');c.fillStyle=g;c.fillRect(0,0,W,H)};
canh(12,.42,1,'c12b_ngay_xua',(t,d,p)=>{XUA(()=>view(FULL,cam([700,960,.85],[800,980,1.05],p),()=>dongXua({sx:1050,sy:200},[M(1180,'nong',go('nong',{y:1190,s:1.1,hat:1,hf:[34,-240],hold:()=>{c.rotate(-.9);limb([[0,-150],[0,120]],9,'#b77c42',5);poly([[-8,-150],[60,-140],[54,-112],[-8,-122]],'#8d949c',6)},mouth:'smile'},t,0,d+.5,380,980)),M(1240,'cu',go('cu',{y:1250,s:1.08,hat:1,mouth:'smile'},t,0,d+.5,180,760))])));pop('NGÀY XƯA',t,.2,540,320,130,'#fff')});
// ===== 13 =====
canh(13,0,.36,'c13a_nhin_troi',(t,d,p)=>{XUA(()=>view(FULL,cam([800,1040,1.35],[860,900,1.35],p),()=>dongXua({sx:1180,sy:420},[M(1200,'nong',{x:780,y:1230,s:1.16,f:1,hat:1,tilt:-.16,look:[.6,-1],mouth:'flat',hf:[74,-368],hb:[-66,-190],holdB:cuoc})])));pop('NHÌN TRỜI',t,.15,540,330,120)});
canh(13,.36,.68,'c13b_nhin_cay',(t,d,p)=>{XUA(()=>view(FULL,cam([260,820,1.25],[240,700,1.4],p),()=>dongXua({wind:.7,sx:900,sy:200},[M(1200,'nong',{x:420,y:1200,s:1.0,f:-1,hat:1,tilt:-.1,look:[.6,-.9],mouth:'o',hb:[-54,-170]})])));pop('NHÌN CÂY',t,.1,540,330,120,'#a5ec6a')});
canh(13,.68,1,'c13c_nhin_con_vat',(t,d,p)=>{XUA(()=>view(FULL,cam([790,1080,1.5],[820,1070,1.65],p),()=>dongXua({tre:0},[M(1130,'nong',{x:700,y:1190,s:1.1,crouch:.42,f:1,hat:1,lean:.3,look:[.7,.6],mouth:'smile',hf:[84,-60],hb:[34,-60]}),[1220,()=>ga(900,1230,1.15,-1,t,1)],[1221,()=>gacon(1000,1240,1.2,-1,t)],[1222,()=>gacon(1062,1236,1.2,-1,t+1)],[1223,()=>gacon(960,1256,1.2,-1,t+2)]])));pop('NHÌN CON VẬT',t,.1,540,330,116,'#ffd23c')});
// ===== 14 =====
canh(14,0,1,'c14_ba_hoi_be',(t,d,p)=>{const k=sin(t*6.5),cp=abs(k);XUA(()=>view(FULL,cam([360,900,1.35],[370,890,1.6],p),()=>{sanNha({thoc:.0,ga:0},[[1050,()=>chong(330,1080)],
 M(1066,'cu',ngoiChong('cu',{x:430,f:-1,mouth:cp>.5?'big':'smile',eye:'happy',hb:[lerp(50,34,cp),-200],hf:[lerp(84,52,cp),-200],tilt:k*.06})),
 M(1067,'bebe',ngoiChong('bin',{x:235,y:1066,f:1,mouth:cp>.5?'big':'smile',eye:t%2<1?'open':'happy',hb:[lerp(26,44,cp),-140],hf:[lerp(74,54,cp),-140],tilt:-k*.09}))])}));
 for(let i=0;i<5;i++){const u=(t*.45+i/5)%1;c.globalAlpha=sin(u*PI);at(250+i*150+sin(u*6+i)*30,760-u*420,1.6,()=>{el(0,0,15,11,'#ffd23c',6,-.3);limb([[13,-4],[13,-56]],4,'#ffd23c',5);limb([[13,-54],[34,-40]],5,'#ffd23c',5)},ve(t+i,3,.2));c.globalAlpha=1}pop('ĐẶT THÀNH CÂU',t,.4,540,300,108,'#fff')});
// ===== 15 =====
function dongChu(ws,t,ts,y,sz,col){c.font=`800 ${sz}px Baloo`;c.textBaseline='middle';c.textAlign='center';const gap=sz*.26,w=ws.map(a=>c.measureText(a).width),tot=w.reduce((a,b)=>a+b)+gap*(ws.length-1);let x=540-tot/2;ws.forEach((a,i)=>{const p=(t-ts[i])/.25;if(p>0)at(x+w[i]/2,y,back(p),()=>{c.lineJoin='round';c.lineWidth=sz*.26;c.strokeStyle=OL;c.strokeText(a,0,6);c.strokeText(a,0,0);c.fillStyle=col;c.fillText(a,0,0)});x+=w[i]+gap})}
canh(15,0,.47,'c15a_kien_den_tha_trung',(t,d,p)=>{const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#8fd3f4');g.addColorStop(1,'#fdf0c4');c.fillStyle=g;c.fillRect(0,0,W,H);view(FULL,[540,960,1],()=>{const P=[[-120,1660],[260,1500],[420,1220],[640,1130],[800,860],[1200,700]];shp(()=>{c.moveTo(-200,1700);c.lineTo(260,1540);c.lineTo(440,1262);c.lineTo(660,1172);c.lineTo(830,900);c.lineTo(1300,720);c.lineTo(1300,2100);c.lineTo(-200,2100);c.closePath()},'#a4603c',12);for(let i=0;i<30;i++){const x=R(i)*1080,y=1300+R(i*3)*600;if(y>1700-x*.85+130)el(x,y,16,11,'#c98a5c',5)}dan(P,205,170,1.75,t,1)});
 const T=WT(15);dongChu(['KIẾN','ĐEN'],t,T.slice(0,2),330,150,'#fff');dongChu(['THA','TRỨNG'],t,T.slice(2,4),490,150,'#fff');dongChu(['LÊN','CAO'],t,T.slice(4,6),660,176,'#ffd23c')});
canh(15,.47,1,'c15b_mua_rao_rat_to',(t,d,p)=>{const T=WT(15),q=E(t,.5,1.3);V(cam([1250,880,.95],[1200,930,1.0],p),{thoc:0,wind:1,storm:1,rain:q,puddle:q,mayden:[1250,150,1.55]},[]);
 dongChu(['THẾ','NÀO','CŨNG','CÓ'],t,T.slice(6,10),330,118,'#fff');dongChu(['MƯA','RÀO'],t,T.slice(10,12),490,164,'#8fdcff');dongChu(['RẤT','TO'],t,T.slice(12,14),690,210,'#ffd23c')});
// ===== 16 =====
canh(16,0,1,'c16_xuong_to_kien',(t,d,p)=>{const q=E(p,.3,.82);V([lerp(660,735,q),lerp(1010,1990,q),lerp(1.3,1.18,q)],{...MUA,storm:.6,rain:.35,puddle:.5,ga:0},[M(1240,'ba',{x:540,y:1078,s:1.1,f:1,lean:.24,hf:[118,-120],bf:-1,hb:[-46,-130],mouth:'talk',look:[.8,.9]}),M(1241,'bin',{x:370,y:1084,s:1.1,f:1,lean:.2,look:[.8,.9],eye:'wide',mouth:'o'})]);if(q>.5)pop('NHÀ KIẾN',t,d*.66,540,330,128)});
// ===== 17 =====
canh(17,0,.36,'c17a_khong_khi_am',(t,d,p)=>{V(cam([1150,1000,1.0],[1100,980,1.12],p),{storm:.3+.2*p,wind:0,thoc:1},[M(1330,'ong',{x:1020,y:1400,s:1.14,f:1,sweat:1,mouth:'flat',eye:'shut',hf:[96,-236+ve(t,12,12)],hold:()=>at(8,-6,1,()=>{shp(()=>{c.moveTo(0,8);c.quadraticCurveTo(-64,-40,-40,-104);c.quadraticCurveTo(0,-130,40,-104);c.quadraticCurveTo(64,-40,0,8)},'#e6c27a',6);line([[0,0],[0,-108]],4,'#a5783a')},.5)}),M(1331,'bin',{x:1300,y:1420,s:1.14,f:-1,sweat:1,mouth:'sad',eye:'sad',lean:.12,hb:[-28,-70],hf:[40,-60]})]);
 for(let i=0;i<22;i++){const u=(t*.32+R(i))%1;c.globalAlpha=.8*sin(u*PI);at(R(i*3)*1080+sin(u*8+i)*26,1500-u*1100,.9+R(i)*.7,()=>shp(()=>{c.moveTo(0,-20);c.quadraticCurveTo(17,6,0,14);c.quadraticCurveTo(-17,6,0,-20)},'#b8e7fb',4,'#5d9ab8'));c.globalAlpha=1}pop('ẨM HẲN LÊN',t,.4,540,330,120,'#8fdcff')});
function macroDat(t,fn){const g=c.createLinearGradient(0,0,0,1200);g.addColorStop(0,'#7f97a8');g.addColorStop(1,'#c3d0cf');c.fillStyle=g;c.fillRect(0,0,W,H);for(let i=0;i<9;i++){const x=60+i*130,sw=sin(t*1.4+i)*22;shp(()=>{c.moveTo(x-36,1120);c.quadraticCurveTo(x+sw*.4,700,x+60+sw,330+R(i)*300);c.quadraticCurveTo(x+40,800,x+40,1120)},i%2?'#5c9a4a':'#72b058',9)}
 shp(()=>{c.moveTo(-40,1120);for(let x=-40;x<1200;x+=120)c.quadraticCurveTo(x+60,1080+R(x)*50,x+120,1120);c.lineTo(1200,2000);c.lineTo(-40,2000);c.closePath()},'#a4603c',12);for(let i=0;i<34;i++)el(R(i)*1080,1190+R(i*3)*700,22+R(i)*16,14,i%2?'#8a4b2d':'#c98a5c',6);fn()}
canh(17,.36,1,'c17b_kien_nhan_ra',(t,d,p)=>{view(FULL,cam([540,960,1],[560,1000,1.18],p),()=>macroDat(t,()=>{shp(()=>{c.moveTo(330,1230);c.quadraticCurveTo(420,1060,560,1040);c.quadraticCurveTo(720,1060,800,1230);c.closePath()},'#8a4b2d',11);el(565,1130,140,74,'#2a140d',11);c.save();c.beginPath();c.rect(0,0,1080,1140);c.ellipse(565,1130,134,68,0,0,7);c.clip();kien(520,1096+ve(t,3,10)-E(t,0,.6)*40+40,5.2,-.62,t*.35,0,{an:26});c.restore();
 for(let i=0;i<12;i++){const u=(t*.4+R(i))%1;c.globalAlpha=sin(u*PI);at(120+R(i*3)*850,1250-u*800,1.3,()=>shp(()=>{c.moveTo(0,-20);c.quadraticCurveTo(17,6,0,14);c.quadraticCurveTo(-17,6,0,-20)},'#c8eefc',4,'#5d9ab8'));c.globalAlpha=1}}));
 for(let i=0;i<3;i++){const q=(t*1.3+i/3)%1;c.globalAlpha=1-q;shp(()=>c.arc(770,880,50+q*150,-1.5,.2),null,11,'#fff');c.globalAlpha=1}pop('SẮP MƯA RỒI!',t,d*.42,540,330,122)});
// ===== 18 =====
const LENCAO=[[650,2270],[590,2140],[575,1985],[570,1860],[640,1745],[700,1650],[716,1555],[700,1400],[668,1215]],LEN2=[[850,2120],[900,1990],[880,1860],[780,1790],[640,1745],[700,1650],[716,1555],[700,1400]];
canh(18,0,.48,'c18a_nuoc_tran_vao_to',(t,d,p)=>{V(cam([735,1850,1.2],[735,1960,1.25],p),{storm:1,rain:1,am:1,ngap:E(p,.1,1),ngapY:1840,puddle:1,ga:0,thoc:0,trungdat:4},[]);pop('NƯỚC TRÀN VÀO!',t,.25,540,320,120,'#8fdcff')});
canh(18,.48,1,'c18b_tha_trung_len_cao',(t,d,p)=>{V(cam([730,2000,1.35],[715,1420,1.3],p),{storm:.35,wind:.4,ga:0,trungdat:2,kien:1,ksp:150},[]);view(FULL,cam([730,2000,1.35],[715,1420,1.3],p),()=>{dan(LENCAO.slice(0,7),66,160,.6,t,1);dan(LEN2.slice(0,6),66,160,.6,t+.2,1)});pop('LÊN CAO MAU!',t,.3,540,320,124)});
// ===== 19 =====
canh(19,0,1,'c19_kien_lo_trung_ba_lo_thoc',(t,d,p)=>{const w19=WT(19),q=ss((t-w19[4]+.08)/.3),y=lerp(H,960,q),k=lerp(1.25,1,q);view([0,0,W,y],[540,480,k],()=>{c.fillStyle='#ffcf6e';c.fillRect(-600,-900,2300,2900);for(let i=0;i<14;i++)at(540,560,1,()=>poly([[0,0],[1900,-110],[1900,110]],'rgba(255,255,255,.28)',0),i*PI/7+t*.2);at(480,540+ve(t,5,8),lerp(4,5.4,ss(t/.3)),()=>{kien(0,0,1,-.08+ve(t,5,.05),t*.4,0,{an:9});trung(60,6,1.7)})});
 if(q>0)view([0,y,W,H-y],cam([770,960,1.6],[770,950,1.72],p),()=>sanNha({storm:.3,wind:.5,thoc:0,ga:0},[M(1262,'ba',{x:760,y:1230,s:1.14,f:1,eye:'happy',mouth:'smile',hb:[-26,-176],hf:[104,-160],tilt:.12+ve(t,4,.04),mid:()=>thung(38,-126,.86,.9)})]));
 if(q>0){c.fillStyle=OL;c.fillRect(0,y-9,W,18)}pop('LO CHO TRỨNG',t,.2,540,lerp(330,190,q),lerp(122,104,q),'#fff',-.03);pop('LO CHO THÓC',t,w19[5],540,1690,104,'#ffd23c',.03)});
// ===== 20 =====
canh(20,0,.36,'c20a_thoc_uot',(t,d,p)=>{V(cam([1250,1010,1.1],[1230,1030,1.3],p),{thoc:1,wet:E(p,0,.6),storm:.95,rain:1,puddle:p,wind:.6,ga:0},[M(1210,'ong',{x:1080,y:1215,s:1.08,f:1,hb:[-76,-384],hf:[84,-388],bb:-1,bf:-1,armsFront:1,eye:'wide',mouth:'shout',brow:-.6})]);pop('ƯỚT HẾT RỒI!',t,.2,540,320,122,'#8fdcff')});
canh(20,.36,.68,'c20b_nay_mam',(t,d,p)=>{V(cam([1310,1210,1.7],[1310,1230,2.0],p),{thoc:1,wet:1,mam:cl(p*1.25),storm:.35,puddle:.7,ga:0},[]);for(let i=0;i<9;i++){c.globalAlpha=.75*E(p,.1,.5);el(150+R(i)*780,900+R(i*5)*560,40+R(i)*30,24,'#8fa37a',5,0,'#5f7350');c.globalAlpha=1}pop('MỐC, NẢY MẦM!',t,.25,540,330,118,'#a5ec6a')});
canh(20,.68,1,'c20c_do_cong',(t,d,p)=>{V(cam([1080,1080,1.45],[1060,1070,1.65],p),{thoc:1,wet:1,mam:1,storm:.4,puddle:.8,ga:0},[M(1300,'ong',{x:1000,y:1380,s:1.14,f:1,crouch:.46,lean:.24,hb:[30,-160],hf:[58,-150],eye:'sad',mouth:'sad',tilt:.16,look:[.4,.6]}),M(1290,'bin',{x:1230,y:1390,s:1.12,f:-1,eye:'sad',mouth:'sad',look:[.3,.4],hf:[46,-130+ve(t,5,6)],tilt:.12})]);pop('CÔNG CỐC…',t,.2,540,320,124,'#fff')});
// ===== 21 =====
canh(21,0,.42,'c21a_khong_chi_kien',(t,d,p)=>{V(cam([700,980,1.3],[720,960,1.45],p),{kien:1,ksp:80},[M(1262,'ba',{x:800,y:1290,s:1.16,f:-1,look:[.8,-.2],mouth:'flat',hf:[50,-238],hb:[30,-168],tilt:.12,armsFront:1})]);pop('CHỈ NHÌN KIẾN?',t,.3,540,300,108,'#fff');});
canh(21,.42,1,'c21b_troi_van_nang',(t,d,p)=>{V(cam([1080,740,1.05],[1040,960,1.2],E(p,.1,.7)),{kien:1,sx:1250,sy:330,thoc:0},[[1261,()=>thung(1210,1310,1.1,1)],M(1262,'ba',{x:1010,y:1330,s:1.16,f:1,look:[.5,-.9],mouth:'big',eye:t%1.6>.8?'happy':'open',hf:[72,-392+ve(t,12,6)],bf:-1,hb:[-58,-150],tilt:-.08,sweat:1}),M(1263,'bin',{x:810,y:1350,s:1.12,f:1,up:abs(sin(t*7))*14,eye:'happy',mouth:'big',hf:[40,-120],hb:[8,-120]})]);pop('NẮNG CHANG CHANG!',t,.35,540,300,108)});
// ===== 22: ba khung xếp chồng =====
canh(22,0,.7,'c22a_kien_may_gio',(t,d,p)=>{const w22=WT(22),T=[0,w22[4]-.05,w22[7]-.08],q1=ss((t-T[1])/.28),q2=ss((t-T[2])/.28),y1=lerp(lerp(H,960,q1),640,q2),y2=lerp(H,1280,q2);
 view([0,0,W,y1],[540,320,lerp(1.45,1,q2)],()=>{c.fillStyle='#a8683c';c.fillRect(-20,-900,1120,2500);for(let i=0;i<44;i++)line([[R(i)*900,-800+i*50],[R(i)*900+240,-794+i*50]],7,i%2?'#7f4a28':'#c07f4e');dan([[-200,440],[1300,300]],330,210,2.5,t,1)});
 if(q1>0)view([0,y1,W,max(1,y2-y1)],[540,320,1],()=>{c.translate(540,330);c.scale(.9,.9);c.translate(-1900,-560);troi({storm:.55,wind:.5});mayden(1980-t*40,520,1.15)});
 if(q2>0)view([0,y2,W,max(1,H-y2)],[540,320,1],()=>{c.translate(540,360);c.scale(1.15,1.15);c.translate(-900,-880);sanNha({storm:.25,wind:1,thoc:0,ga:0,sx:-2000},[M(1262,'ba',{x:760,y:1190,s:1.2,f:1,hf:[112,-318],look:[.8,-.2],mouth:'flat',hb:[-50,-140],hold:()=>shp(()=>{const w=i=>sin(NOW*13-i*1.1)*(6+i*5);c.moveTo(0,-8);c.quadraticCurveTo(50,-26+w(1),100,-10+w(2));c.lineTo(174,-4+w(3));c.lineTo(168,34+w(3));c.lineTo(100,26+w(2));c.quadraticCurveTo(50,12+w(1),0,12);c.closePath()},'#e2503c',7)})])});
 c.fillStyle=OL;if(q1>0)c.fillRect(0,y1-8,W,16);if(q2>0)c.fillRect(0,y2-8,W,16);
 pop('KIẾN',t,.15,210,110,92,'#fff');pop('MÂY',t,T[1]+.15,210,y1+110,92,'#fff');pop('GIÓ',t,T[2]+.1,210,y2+110,92,'#fff');tich(960,110,1.25,t,.4);tich(960,y1+110,1.25,t,T[1]+.35);tich(960,y2+110,1.25,t,T[2]+.2)});
canh(22,.7,1,'c22b_moi_goi',(t,d,p)=>{V(cam([830,930,1.75],[840,910,2.0],p),{storm:.4,wind:.7},[M(1262,'ba',{x:800,y:1250,s:1.16,f:1,hf:[104,-330+ve(t,10,16)],mouth:'big',brow:.5,hb:[-56,-150],look:[.6,-.1]})]);pop('THU THÓC!',t,.25,540,300,134)});
// ===== 23 =====
canh(23,0,1,'c23_phoi_lai_hay_uot',(t,d,p)=>{const m=WT(23)[8]-.05,q=ss((t-m)/.3),y=lerp(H,960,q);view([0,0,W,y],[1250,1130,lerp(1.12,.98,q)],()=>sanNha({thoc:lerp(.35,1,E(t,.2,m)),ga:0,sx:1500,sy:lerp(420,760,q)},[M(1330,'ba',{...ongCao(t,1060,1390,1.12),f:1,sweat:0,mouth:'smile',eye:'happy'})]));
 if(q>0)view([0,y,W,H-y],cam([1230,1130,.95],[1250,1140,1.02],p),()=>sanNha({thoc:.9,wet:1,storm:1,rain:1,puddle:1,ga:0,wind:.8},[M(1330,'ong',{x:1010,y:1400,s:1.12,f:1,crouch:.1,lean:.3,hb:[50,-110+ve(t,14,16)],hf:[84,-100-ve(t,14,16)],eye:'wide',mouth:'shout',brow:-.6})]));
 if(q>0){c.fillStyle=OL;c.fillRect(0,y-9,W,18)}pop('MAI PHƠI LẠI',t,.25,540,lerp(320,170,q),lerp(120,104,q),'#a5ec6a',-.03);pop('ƯỚT CẢ SÂN!',t,m+.35,540,1130,104,'#8fdcff',.03)});
// ===== 24 =====
canh(24,0,.5,'c24a_hom_sau',(t,d,p)=>{const o=go('bin',{y:1230,s:1.14,mouth:'big',eye:'happy'},t,0,d*.9,1150,730);V(cam([860,980,1.0],[760,1000,1.25],p),{puddle:.7,thoc:0,kien:1,sx:1200,sy:240},[M(1230,'bin',o)]);pop('HÔM SAU',t,.12,540,310,120,'#fff')});
canh(24,.5,1,'c24b_soi_dan_kien',(t,d,p)=>{V(cam([640,1000,1.45],[640,1000,1.62],p),{puddle:.7,thoc:0,kien:1,ksp:80,sx:1200,sy:240},[M(1231,'bin',{x:775,y:1236,s:1.14,f:-1,lean:.72,crouch:.12,hb:[34,-44],hf:[56,-48],lb:[-26,0],lf:[16,0],eye:'wide',mouth:'smile',look:[.8,.2],tilt:-.3}),M(1080,'ba',{x:452,y:1078,s:1.1,f:1,eye:'happy',mouth:'smile',hb:[-40,-120],hf:[44,-196],look:[.5,.4]})])});
// ===== 25 =====
canh(25,0,.6,'c25a_hoi_nguoi_xem',(t,d,p)=>{V(cam([1000,1000,1.35],[1000,990,1.55],p),{puddle:.4,thoc:1,sx:1290,sy:330},[M(1262,'ba',{x:1100,y:1380,s:1.16,f:-1,mouth:'talk',hb:[-60,-150],hf:[92,-250+ve(t,5,14)],look:[-.3,0]}),M(1263,'bin',{x:880,y:1400,s:1.16,f:1,eye:'wide',mouth:'smile',look:[-.4,0],hb:[-34,-86],hf:[60,-170],tilt:ve(t,3,.07)})]);pop('NHÀ BẠN CÓ\nCÂU NÀO?',t,.3,540,300,122)});
canh(25,.6,1,'c25b_binh_luan',(t,d,p)=>{V(cam([1110,1010,1.12],[1110,1000,1.24],p),{puddle:.4,thoc:1,kien:1,sx:1330,sy:330},[M(1262,'ba',{x:1130,y:1390,s:1.16,f:-1,eye:'happy',mouth:'big',hf:[96,-340+ve(t,10,18)],bf:-1}),M(1263,'bin',{x:880,y:1410,s:1.16,f:1,up:abs(sin(t*7))*26,mouth:'big',eye:'happy',hb:[-78,-250+ve(t,12,14)],bb:-1}),M(1200,'ong',{x:1395,y:1370,s:1.1,f:-1,mouth:'big',eye:'happy',hb:[-84,-340+ve(t,9,16)]})]);
 const q=back((t-.15)/.35);if(t>.15)at(540,330,q,()=>{shp(()=>{c.roundRect(-430,-120,860,220,70)},'#fff',11);poly([[-40,96],[60,96],[-30,170]],'#fff',11);c.fillStyle='#fff';c.fillRect(-34,82,86,18);c.font='800 104px Baloo';c.textAlign='center';c.textBaseline='middle';c.fillStyle='#d8432f';c.fillText('BÌNH LUẬN NHÉ!',0,-2)})});
