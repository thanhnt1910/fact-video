// ===== Bối cảnh tập 30: gian bếp củi, xóm xưa, cục than =====
CH.me={hip:-136,tor:134,neck:76,r:66,sw:34,bw:42,al:[70,64],ll:[63,61],aw:26,lw:30,skin:'#e8b487',shirt:'#7a5138',sl:1,pants:'#2c2830',pl:1,shoe:null,hair:'#2c1c16'};
{const h0=hair;hair=function(k,C,f){if(k=='me'){if(!f){el(-C.r*.72,-C.r*.7,29,26,C.hair)}else h0('ba',C,1);return}h0(k,C,f)}}
// lửa: gốc (0,0), cao h
function lua(x,y,s,q=1,xanh=0){if(q<=.02)return;at(x,y,[s*(.7+.3*q),s*q],()=>{const f=(w,h,col,k)=>{const a=sin(NOW*9+k)*w*.16,b=sin(NOW*13+k*2)*h*.07;shp(()=>{c.moveTo(-w,0);c.bezierCurveTo(-w*1.25,-h*.45,-w*.35+a,-h*.5,-w*.12+a,-h-b);c.bezierCurveTo(w*.25+a,-h*.72,w*.5,-h*.6,w*.52+a*.4,-h*.82+b);c.bezierCurveTo(w*1.3,-h*.4,w*1.1,-h*.1,w,0);c.quadraticCurveTo(0,h*.12,-w,0);c.closePath()},col,k?0:7)};
 if(xanh){f(60,90,'#3f8ff0',0);f(34,54,'#a8dcff',3)}else{f(62,150,'#f0562a',0);f(42,104,'#ff9b2e',3);f(22,60,'#ffe169',5)}})}
// quầng sáng ấm
function quang(x,y,r,a=.5,col='255,150,50'){const v=a*(.9+.1*sin(NOW*7)+.05*sin(NOW*17));const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(${col},${v})`);g.addColorStop(1,`rgba(${col},0)`);c.save();c.globalCompositeOperation='screen';c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.restore()}
// cục than: q độ đỏ 0..1
function than(x,y,s,q=1,r=0){at(x,y,s,()=>{const g=q*(.86+.14*sin(NOW*5+x)),col=mix('#4a4442','#f2482a',g);poly([[-30,8],[-24,-16],[-4,-25],[20,-19],[32,2],[20,18],[-12,20]],col,6);poly([[-15,2],[-10,-12],[4,-15],[14,-4],[4,8]],mix('#5e5654','#ff9a3a',g),0);if(q>.4){line([[-22,-2],[-9,5],[2,-3],[16,9]],4,mix('#5e5654','#ffe08a',g))}else{el(6,-12,9,4,'#a19a96',0)}},r)}
function dongThan(x,y,s,q=1){[[-62,6,.9],[60,8,.9],[-22,14,1.05],[24,16,1],[-38,-18,.85],[34,-16,.9],[0,-32,1]].forEach((p,i)=>than(x+p[0]*s,y+p[1]*s,p[2]*s,q,i*.7))}
function utro(x,y,s,q=1,ho=0){at(x,y,[s,s*q],()=>{shp(()=>{c.moveTo(-150,22);c.bezierCurveTo(-120,-20,-70,-92,0,-96);c.bezierCurveTo(74,-92,124,-20,152,22);c.quadraticCurveTo(0,42,-150,22);c.closePath()},'#b9b0a8');for(let i=0;i<26;i++){const a=R(i*3)*2-1,b=R(i*5);el(a*110*(1-b*.6),12-b*80*(1-abs(a)*.6),6+R(i)*6,3,i%2?'#d6cec6':'#968d86',0)}})}
function kieng(x,y,s){at(x,y,s,()=>{for(const q of[-1,1])limb([[q*92,-118],[q*112,14]],12,'#4b4a50',6);limb([[0,-112],[0,-86]],10,'#3c3b41',5);el(0,-120,104,20,null,22,0,OL);el(0,-120,104,20,null,11,0,'#5d5c64')})}
function noi(x,y,s,vung=1,hoi=0){at(x,y,s,()=>{shp(()=>{c.moveTo(-88,-96);c.bezierCurveTo(-124,-56,-98,4,-52,8);c.lineTo(52,8);c.bezierCurveTo(98,4,124,-56,88,-96);c.closePath()},'#4d4a52');shp(()=>{c.moveTo(-84,-60);c.quadraticCurveTo(-86,-28,-66,-12)},null,8,'#75727c');rr(-98,-108,196,18,8,'#5f5c66');if(vung){shp(()=>{c.moveTo(-86,-108);c.quadraticCurveTo(0,-160,86,-108);c.closePath()},'#6d6a75');el(0,-140,14,10,'#4d4a52')}
 if(hoi)for(let i=0;i<4;i++){const u=(NOW*.5+i/4)%1;c.globalAlpha=.7*sin(u*PI);el(-40+i*26+sin(u*7+i)*12,-150-u*150,16+u*18,14+u*14,'#fff',0);c.globalAlpha=1}})}
function gao2(x,y,s,q){at(x,y,s,()=>{shp(()=>{c.moveTo(-42,-20);c.quadraticCurveTo(-40,34,0,34);c.quadraticCurveTo(40,34,42,-20);c.closePath()},'#a8683c',7);el(0,-20,42,11,q?'#9fdcf7':'#6b3b20',6);limb([[40,-14],[108,-34]],9,'#8a5a30',5)})}
function bunrom(s=1,q=0,lx=0){at(0,0,s,()=>{for(let i=-5;i<6;i++)line([[i*4,38],[i*9+sin(i*3)*4,-52-R(i+9)*16]],9,OL);for(let i=-5;i<6;i++)line([[i*4,38],[i*9+sin(i*3)*4,-52-R(i+9)*16]],4.5,i%2?'#f0cf6a':'#d6ab45');line([[-22,8],[22,8]],9,'#a5783a');if(q!=null)than(0,-50,.66,q);if(lx)lua(0,-46,.8,lx)})}
function meo(x,y,s,f=1,nho=0){at(x,y,[s*f,s],()=>{const w=sin(NOW*3)*.3;c.globalAlpha=.2;el(0,2,60,9,'#2a1208',0);c.globalAlpha=1;shp(()=>{c.moveTo(-38,-14);c.quadraticCurveTo(-96,-20,-88+w*20,-86)},null,24,OL);shp(()=>{c.moveTo(-38,-14);c.quadraticCurveTo(-96,-20,-88+w*20,-86)},null,12,'#e8973e');shp(()=>{c.moveTo(-46,0);c.bezierCurveTo(-58,-70,-14,-98,10,-92);c.bezierCurveTo(46,-80,44,-20,40,0);c.closePath()},'#e8973e',7);for(let i=0;i<3;i++)line([[-40+i*5,-30-i*18],[-20+i*5,-34-i*16]],6,'#b9692a');el(22,-2,16,9,'#f4c68a',5);
 for(const q of[-1,1])poly([[14+q*36,-128],[14+q*34,-168],[14+q*8,-146]],'#e8973e',6);el(14,-114,44,37,'#e8973e',7);el(18,-100,20,14,'#f4c68a',0);const bl=(NOW%2.7)<.12;for(const q of[-1,1])bl?line([[14+q*17-7,-120],[14+q*17+7,-120]],5,OL):el(14+q*17,-120,6,9,'#2a1712',0);poly([[12,-107],[22,-107],[17,-101]],'#d8655a',3);for(const q of[-1,1])line([[17+q*18,-100],[17+q*44,-104]],3,OL);if(nho){c.globalAlpha=.6;el(-8,-100,11,7,'#3a302c',0);el(38,-128,10,7,'#3a302c',0);c.globalAlpha=1}})}
const nho=(o)=>{o.nho=1;return o};
{const f0=face;face=function(k,C,o){f0(k,C,o);if(o.nho){c.globalAlpha=.62;el(-30,20,15,9,'#3a302c',0,.4);el(44,-20,13,8,'#3a302c',0,-.5);el(12,14,9,7,'#3a302c',0);el(36,40,12,6,'#3a302c',0,.3);c.globalAlpha=1}
 if(o.phong){el(56,24,17,15,C.skin,6);el(-22,26,16,14,C.skin,6)}}}
// GIAN BẾP. tối: night 1; bếp ở (900,1240)
const BX=900,BY=1245;
function bep(o,act){const n=o.toi==null?1:o.toi,m=(a,b='#2b1c30')=>mix(a,b,n*.42);
 c.fillStyle=m('#d6a366');c.fillRect(-1500,-1500,5000,2560);for(let i=0;i<120;i++){const x=-900+R(i)*3400,y=-300+R(i*3)*1300;line([[x,y],[x+34+R(i)*30,y+3]],5,m(i%2?'#c08c50':'#e2b67c'))}
 // khung tre vách
 for(const y of[420,760])limb([[-1500,y],[3500,y]],16,m('#a8743a'),6);
 // cửa sổ
 rr(430,440,270,270,8,m('#7a4a28'));c.save();c.beginPath();c.rect(452,462,226,226);c.clip();const g=c.createLinearGradient(0,460,0,690);g.addColorStop(0,mix('#8fd3f4','#141c46',n));g.addColorStop(1,mix('#ffe6a8','#2f3c78',n));c.fillStyle=g;c.fillRect(440,450,250,250);if(n>.5){el(620,515,30,30,'#fff3c0',5);el(608,508,24,24,mix('#8fd3f4','#1a2350',n),0);for(let i=0;i<9;i++)el(465+R(i)*200,475+R(i*3)*120,2.6+sin(NOW*3+i)*1,2.6,'#fff',0)}else el(600,530,36,36,'#ffd84a',5);shp(()=>{c.moveTo(440,660);c.quadraticCurveTo(540,600,700,650);c.lineTo(700,710);c.lineTo(440,710);c.closePath()},m('#6fae4a'),5);c.restore();for(let i=1;i<4;i++)limb([[452+i*56,462],[452+i*56,688]],8,m('#a5683a'),4);
 // giá bát, tỏi, ngô
 rr(1080,560,380,18,5,m('#8a5a30'));for(let i=0;i<4;i++)at(1130+i*88,558,1,()=>{shp(()=>{c.moveTo(-34,-40);c.quadraticCurveTo(-28,0,0,0);c.quadraticCurveTo(28,0,34,-40);c.closePath()},m(i%2?'#e9e4d8':'#9cc4d6'),6);el(0,-40,34,8,m('#cfc8b8'),5)});
 rr(1080,740,380,18,5,m('#8a5a30'));for(let i=0;i<3;i++)at(1140+i*125,740,.52,()=>{shp(()=>{c.moveTo(-42,-150);c.bezierCurveTo(-110,-110,-90,-20,-50,0);c.lineTo(50,0);c.bezierCurveTo(90,-20,110,-110,42,-150);c.closePath()},m(['#a4502f','#5a7f8a','#b07a3a'][i]),12);el(0,-150,48,13,m('#5a2a1a'),10)});
 for(let i=0;i<5;i++)at(800+i*44,424,1,()=>{const w=sin(NOW*1.4+i)*.05;c.rotate(w);line([[0,0],[0,42]],6,OL);el(0,72,14,34,m('#f4b32f'),6);for(let j=0;j<4;j++)line([[-9,52+j*12],[9,52+j*12]],3,m('#c98a22'))});for(let i=0;i<5;i++)el(330+(i%2)*18,470+i*32,16,18,m('#fbf1e2'),5);
 non(150,640,1);
 // nền đất
 c.fillStyle=m('#a9713f');c.fillRect(-1500,1060,5000,1800);line([[-1500,1060],[3500,1060]],8,OL);for(let i=0;i<110;i++)el(-700+R(i)*3000,1090+R(i*3)*900,10+R(i)*26,5+R(i)*5,m(i%2?'#95602f':'#bb8450'),0);
 // củi, chum, nia
 for(const p of[[1330,1100],[1420,1100],[1376,1056],[1510,1100],[1466,1056],[1420,1012]]){el(p[0],p[1]-20,44,44,m('#a5683a'));el(p[0],p[1]-20,27,27,m('#d9a468'),5);el(p[0],p[1]-20,11,11,m('#c08c50'),4)}
 at(230,1105,.95,()=>chum(0,0,1));
 quang(o.bx||BX,BY-20,o.sang==null?620:o.sang*620,(n>.4?.8:.25)*(o.do==null?1:o.do));
 // đồ dưới đất phía trước
 at(1240,1560,1.1,()=>{for(const k of[[-50,-62],[0,-74],[48,-60],[-22,-50],[24,-48]])el(k[0],k[1],34,20,m('#b8506a'),6,k[0]*.01);shp(()=>{c.moveTo(-104,-48);c.lineTo(104,-48);c.quadraticCurveTo(80,18,0,18);c.quadraticCurveTo(-80,18,-104,-48);c.closePath()},m('#c98f45'));for(let i=-3;i<4;i++)line([[i*28,-44],[i*20,12]],4,m('#8f5d26'));line([[-96,-20],[96,-20]],4,m('#8f5d26'))});
 at(420,1590,1,()=>{c.rotate(.12);limb([[-150,0],[150,0]],22,m('#b9a04a'),7);for(const k of[-60,50])line([[k,-11],[k,11]],6,m('#7f6a28'));el(150,0,7,12,OL,0)});at(720,1720,1,()=>{c.rotate(-.5);shp(()=>{c.moveTo(0,40);c.quadraticCurveTo(-110,-10,-70,-104);c.quadraticCurveTo(0,-140,70,-104);c.quadraticCurveTo(110,-10,0,40)},m('#e6c27a'),8);for(let i=-2;i<3;i++)line([[0,36],[i*28,-112+abs(i)*8]],4,m('#a5783a'));limb([[0,34],[0,110]],13,m('#a5683a'),6)});
 for(const k of[[980,1640,.3],[1040,1610,-.2]])at(k[0],k[1],1,()=>{c.rotate(k[2]);limb([[-90,0],[90,0]],26,m('#8a5a30'),7);el(90,0,9,13,m('#d9a468'),5)});
 // hố bếp
 el(BX,BY+16,215,48,m('#6b4128'));el(BX,BY+14,180,36,m('#8d847c'),5);if(o.tim){for(const q of[-1,1])at(BX+q*170,BY+18,1,()=>limb([[0,0],[-q*96,-14]],20,m('#8a5a30'),6))}
 const L=[...act];if(o.than!==0)L.push([BY+2,()=>dongThan(BX,BY,1,o.do==null?1:o.do)]);if(o.lua)L.push([BY+1,()=>lua(BX,BY+6,1.25,o.lua)]);if(o.tro)L.push([BY+3,()=>utro(BX,BY+14,1.02,o.tro)]);
 if(o.noi)L.push([BY+1.5,()=>noi(BX,BY-112,1,1,o.hoi)]);if(o.kieng!==0)L.push([BY-1,()=>kieng(BX,BY+6,1)]);
 if(o.meo!==0)L.push([o.my||1150,()=>meo(o.mx||560,o.my||1150,1,1,0)]);
 L.sort((a,b)=>a[0]-b[0]).forEach(q=>q[1]());
 if(o.do==null||o.do>.4)for(let i=0;i<14;i++){const u=(NOW*(.25+R(i)*.2)+R(i*3))%1;c.globalAlpha=(1-u)*(o.do==null?1:o.do)*(o.tro>.7?.15:.9);el(BX-90+R(i*5)*180+sin(u*9+i)*26,BY-30-u*480,4,4,'#ffc14a',0);c.globalAlpha=1}}
// XÓM XƯA. toi 0..1; sang: số cửa sổ sáng
const NHX=[[180,985,1.1],[900,960,.95],[1560,985,1.15],[2260,965,1]];
function nhala(x,y,s,m,den=0){at(x,y,s,()=>{rr(-170,-170,340,170,4,m('#dfb878'));rr(-40,-130,82,130,4,m('#5a3420'));rr(70,-128,62,58,4,den?mix('#5a3420','#ffd24a',den):m('#5a3420'));shp(()=>{c.moveTo(-230,-150);c.lineTo(-120,-330);c.lineTo(120,-330);c.lineTo(230,-150);c.quadraticCurveTo(0,-128,-230,-150);c.closePath()},m('#c69a4c'));for(let i=0;i<16;i++){const q=-200+i*27;line([[q,-158],[q*.62,-310]],4,m('#a07a34'))}if(den)quang(101,-98,170,.55*den)})}
function xom(o,act){const n=o.toi||0,m=(a,b='#1c2450')=>mix(a,b,n*.6),g=c.createLinearGradient(0,-300,0,960);g.addColorStop(0,mix(o.t1||'#7cc7ea','#0e1538',n));g.addColorStop(1,mix(o.t2||'#ffe9bd','#33418a',n));c.fillStyle=g;c.fillRect(-1500,-1600,5500,2700);
 if(n>.5){el(o.sx||1000,o.sy||230,62,62,'#fff3c0',7);for(let i=0;i<50;i++)el(-300+R(i)*2900,-300+R(i*3)*900,3+sin(NOW*3+i)*1.4,3,'#fff',0)}else{el(o.sx||1000,o.sy||230,72,72,'#ffcf4a',7);for(let i=0;i<5;i++)may(((i*620+NOW*9)%3300)-500,120+R(i+4)*260,.8,'#fff')}
 shp(()=>{c.moveTo(-1500,900);for(let x=-1500;x<4000;x+=360)c.quadraticCurveTo(x+180,650+R(x+3)*80,x+360,880);c.lineTo(4000,1100);c.lineTo(-1500,1100);c.closePath()},m('#8cc490'),6);tre(-500,140,980,470,.1,n*.9);tre(1120,1420,975,430,.1,n*.9);tre(1850,2130,980,460,.1,n*.9);caucay(620,985,.85,.05);
 c.fillStyle=m('#8cc452');c.fillRect(-1500,960,5500,1700);line([[-1500,960],[4000,960]],7,OL);
 NHX.forEach((q,i)=>{nhala(q[0],q[1]+20,q[2],m,o.den?cl(o.den*4-i):0);if(!o.den&&o.khoi!==0)for(let k=0;k<5;k++){const u=(NOW*.18+k/5+i*.3)%1;c.globalAlpha=.55*(1-u);el(q[0]+60+u*70+sin(u*8+i)*14,q[1]-330*q[2]-u*230,18+u*34,15+u*26,'#fff',0);c.globalAlpha=1}});
 for(let i=0;i<60;i++){const x=-400+R(i)*3000,y=990+R(i*3)*90;line([[x,y],[x+5,y-16]],5,m('#5f9a30'))}
 shp(()=>{c.moveTo(-1500,1120);for(let x=-1500;x<4000;x+=250)c.quadraticCurveTo(x+125,1106+R(x)*20,x+250,1120);c.lineTo(4000,1390);for(let x=4000;x>-1500;x-=250)c.quadraticCurveTo(x-125,1376+R(x)*24,x-250,1390);c.closePath()},m('#d3a670'));for(let i=0;i<60;i++)el(-500+R(i)*3200,1150+R(i*3)*210,16,6,m('#b98a54'),0);
 act.sort((a,b)=>a[0]-b[0]).forEach(q=>q[1]());for(let i=0;i<90;i++){const x=-500+i*34,h=60+R(i)*70;shp(()=>{c.moveTo(x-9,1660);c.quadraticCurveTo(x,1560,x+14+sin(NOW*2+i)*6,1640-h*2);c.quadraticCurveTo(x+14,1560,x+13,1660)},m(i%2?'#6fae3a':'#8ccb4c'),5)}c.fillStyle=m('#6fae3a');c.fillRect(-1500,1630,5500,900);for(let i=0;i<30;i++){const x=-300+R(i*7)*2600,y=1690+R(i*3)*330;for(let k=0;k<5;k++)el(x+cos(k*1.257)*11,y+sin(k*1.257)*11,8,8,m(i%2?'#fff':'#ffb3c4'),4);el(x,y,6,6,m('#ffd23c'),3)}}
// cục than có mặt: q đỏ, vui
function thanMat(x,y,s,q,o={}){at(x,y,s,()=>{const g=q*(.9+.1*sin(NOW*6)),col=mix('#57504d','#f0452a',g);if(!o.nq)quang(0,0,330,.55*q);poly([[-150,40],[-128,-72],[-34,-132],[84,-108],[154,-10],[112,88],[-54,112]],col,12);poly([[-96,-40],[-30,-96],[66,-78],[20,-52]],mix('#6d6562','#ff8a3a',g),0);line([[-120,40],[-78,60],[-50,38]],8,mix('#6d6562','#ffd070',g));line([[70,68],[104,40],[126,46]],8,mix('#6d6562','#ffd070',g));
 const e=o.eye||'open';for(const d of[-1,1]){const ex=d*42;if(e=='open'){el(ex,-8,19,23,'#fff',6);el(ex+(o.lx||0)*7,-6+(o.ly||0)*7,9,11,'#2a1712',0)}else if(e=='ngu')shp(()=>c.arc(ex,-8,18,PI*.1,PI*.9),null,8);else if(e=='vui')shp(()=>c.arc(ex,2,18,PI*1.1,PI*1.9),null,8)}
 const mo=o.mouth||'smile';if(mo=='smile')shp(()=>c.arc(0,30,20,PI*.15,PI*.85),null,8);else if(mo=='big')shp(()=>{c.moveTo(-26,30);c.quadraticCurveTo(0,36,26,30);c.quadraticCurveTo(20,66,0,66);c.quadraticCurveTo(-20,66,-26,30);c.closePath()},'#7a1f1a',8);else if(mo=='sad')shp(()=>c.arc(0,60,20,PI*1.17,PI*1.83),null,8);else el(0,44,11,13,'#7a1f1a',7)})}
function gio(x,y,w,s=1,col='#d9f3ff',al=.9){c.globalAlpha=al;shp(()=>{c.moveTo(x,y);c.bezierCurveTo(x+w*.35,y-34*s,x+w*.6,y+34*s,x+w,y);c.moveTo(x+w-30*s,y-24*s);c.lineTo(x+w,y);c.lineTo(x+w-30*s,y+24*s)},null,13*s,col);c.globalAlpha=1}
function dongho(x,y,s,a){at(x,y,s,()=>{el(0,0,90,90,'#fff',11);for(let i=0;i<12;i++)line([[cos(i*PI/6)*68,sin(i*PI/6)*68],[cos(i*PI/6)*76,sin(i*PI/6)*76]],6,OL);line([[0,0],[cos(a)*38,sin(a)*38]],10,OL);line([[0,0],[cos(a*12)*60,sin(a*12)*60]],7,'#e2503c');el(0,0,8,8,OL,0)})}
