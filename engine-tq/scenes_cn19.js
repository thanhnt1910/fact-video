// ---------- Short 76 đến 100 ----------
Object.assign(COS,{
 cn_hejin:{body:'armor',main:'#7a4a2a',trim:'#d8b040',sash:'#3a2218',skin:'#d0a076',head:'cnhelm',hat:'#6a6e78',hat2:'#7a4a2a',hair:'#14100c',hairS:'short',beard:'thin',legs:'#3a2218',w:1.25},
 cn_eunuch:{body:'robe',main:'#5a6a5a',trim:'#c9c9a0',sash:'#2a3a2a',skin:'#e4c8a4',head:'cap',hat:'#1a1a1a',hair:'#14100c',hairS:'short',w:.95},
 cn_yuanshao:{body:'armor',main:'#a8842a',trim:'#e8d080',sash:'#4a3a18',skin:'#dcb88e',head:'cnhelm',hat:'#8a8e98',hat2:'#a8842a',hair:'#14100c',hairS:'short',beard:'full',legs:'#4a3a18',w:1.2},
 cn_gsz:{body:'armor',main:'#d8d8dc',trim:'#9a9aa6',sash:'#5a5a6a',skin:'#d9b690',head:'cnhelm',hat:'#c8c8d0',hat2:'#e8e8ee',hair:'#14100c',hairS:'short',beard:'thin',legs:'#5a5a6a',w:1.2},
 cn_xiandi:{body:'robe',main:'#2a2a4a',trim:'#d8b040',sash:'#d8b040',skin:'#e8cba6',head:'cnguan',hat:'#1a1a1a',hat2:'#d8b040',hair:'#14100c',hairS:'short',w:.9},
 cn_liufeng:{body:'armor',main:'#3a6a4a',trim:'#c9c9a0',sash:'#1e3a28',skin:'#dcb88e',head:'cnhelm',hat:'#6a6e78',hat2:'#3a6a4a',hair:'#14100c',hairS:'short',legs:'#1e3a28',w:1.1},
 cn_jiangan:{body:'robe',main:'#5a6a9a',trim:'#d8d8e8',sash:'#2a3a5a',skin:'#e0bc94',head:'cap',hat:'#2a2c34',hair:'#14100c',hairS:'short',beard:'thin',w:1},
 cn_wangjun:{body:'armor',main:'#2a3a5a',trim:'#c9b050',sash:'#141c2e',skin:'#c8986e',head:'cnhelm',hat:'#6a6e78',hat2:'#2a3a5a',hair:'#14100c',hairS:'short',beard:'full',legs:'#141c2e',w:1.25},
 cn_sunhao:{body:'robe',main:'#6a1a22',trim:'#d8b040',sash:'#1a1a1a',skin:'#dcb88e',head:'cnguan',hat:'#1a1a1a',hat2:'#d8b040',hair:'#14100c',hairS:'short',beard:'thin',w:1.2},
 cn_jiachong:{body:'robe',main:'#5a3a6a',trim:'#c9b0d8',sash:'#2a1a3a',skin:'#dcb88e',head:'cnguan',hat:'#1a1a1a',hat2:'#9a7ab0',hair:'#14100c',hairS:'short',beard:'thin',w:1.05},
 cn_caomao:{body:'robe',main:'#8a9ab8',trim:'#e8e8f0',sash:'#3a4a68',skin:'#e8cba6',head:'cnguan',hat:'#1a1a1a',hat2:'#d8b040',hair:'#14100c',hairS:'short',w:.95},
 cn_zhonghui:{body:'armor',main:'#2a6a6a',trim:'#c9d8d8',sash:'#143838',skin:'#dcb88e',head:'cnhelm',hat:'#6a6e78',hat2:'#2a6a6a',hair:'#14100c',hairS:'short',beard:'thin',legs:'#143838',w:1.1},
 cn_wen:{body:'armor',main:'#5a1a1a',trim:'#c9b050',sash:'#1e0e0e',skin:'#c8986e',head:'cnhelm',hat:'#6a6e78',hat2:'#5a1a1a',hair:'#14100c',hairS:'short',beard:'full',legs:'#1e0e0e',w:1.25},
 cn_lisu:{body:'armor',main:'#6a4a2a',trim:'#c9b050',sash:'#2a1a10',skin:'#d3a672',head:'cnhelm',hat:'#6a6e78',hat2:'#6a4a2a',hair:'#14100c',hairS:'short',legs:'#2a1a10',w:1.1},
 cn_huangfu:{body:'armor',main:'#2a3a5a',trim:'#d8d8e0',sash:'#141c2e',skin:'#d3a672',head:'cnhelm',hat:'#8a8e98',hat2:'#2a3a5a',hair:'#ececec',hairS:'short',beard:'long',legs:'#141c2e',w:1.2},
 cn_lidian:{body:'armor',main:'#5a5a62',trim:'#b8b8c0',sash:'#2a2a32',skin:'#d3a672',head:'cnhelm',hat:'#7a7e88',hat2:'#5a5a62',hair:'#14100c',hairS:'short',beard:'thin',legs:'#2a2a32',w:1.1}
});
const BGF={room:(u,t)=>{cnRoom(t);cnPillars()},roomC:(u,t)=>{cnRoom(t);cnCandle(110,860,t);cnCandle(610,860,t)},roomL:(u,t)=>{cnRoom(t);cnLantern(360,380,1.2,t)},day:(u,t)=>{cnSky('day',t);cnGround(1060,'day')},dayM:(u,t)=>{cnSky('day',t);cnMtn6(720,'#7a8a7a',90,3,t);cnGround(1070,'day')},dusk:(u,t)=>{cnSky('dusk',t);cnGround(1060,'dusk')},duskM:(u,t)=>{cnSky('dusk',t);cnMtn6(700,'#5a5a6a',100,5,t);cnGround(1060,'dusk')},night:(u,t)=>{cnNight11(t,60)}};
function capt19(s,y=520,sz=32){g.fillStyle='rgba(255,255,255,.88)';g.font='bold '+sz+'px sans-serif';g.textAlign='center';g.fillText(s,360,y);g.textAlign='left'}
function D19(name,bg,figs,ex,cap,post){SCENES[name]=(u,t,P={})=>{BGF[bg](u,t);if(ex)ex(u,t,u);for(const f of figs){const [cos,x,s,emo,face,o]=f;fig(x,(o&&o.y)||1190,s,Object.assign({cos,emo,tt:t,face},o||{}))}if(post)post(u,t);if(cap)capt19(cap);vignette(.45)}}
function STD19(ep,A,B,bg,col){SCENES['cnAsk'+ep]=qScene11(A,'room',B,'doubt');SCENES['cnBook'+ep]=bookScene11(A,col||'#e9dcb4');SCENES['cnVerdict'+ep]=(u,t)=>cnVerd18(A,BGF[bg],u,t,B,ep);SCENES['cnAsk'+ep+'b']=(u,t)=>cnAskB18(A,BGF[bg],u,t,B)}
const T19=(x,y,s,ok,u)=>cnTick11(x,y,s,ok,Math.min(1,u*3));
const Bang19=(x,y,s,u)=>cnBang11(x,y,s,Math.min(1,u*3));

// ===== 76 Hà Tiến =====
STD19(76,'cn_hejin','cn_dongzhuo','room');
D19('cnHook76','room',[['cn_hejin',190,3.8,'smile',1,{talk:1,arm:.7}],['cn_dongzhuo',540,3.9,'smirk',-1,{arm:.4}]],null,'Mời quân Tây Lương vào kinh');
D19('cnPlot76','roomC',[['cn_hejin',190,3.7,'anger',1,{talk:1,arm:.8}],['cn_yuanshao',540,3.7,'think',-1,{arm:.5}],['cn_eunuch',360,2.2,'fear',1,{y:1260}]],null,'Muốn diệt hoạn quan');
D19('cnCall76','day',[['cn_hejin',230,3.6,'neutral',1,{talk:1,arm:.8}]],(u,t)=>{for(let i=0;i<4;i++)cnBanner(430+i*70,880+i*20,.9,'#6a3a22',t+i);cnDust(560,1200,t,6,1.2)},'Gọi Đổng Trác dẫn quân');
D19('cnKill76','roomL',[['cn_hejin',190,3.8,'fear',1,{arm:.9}],['cn_eunuch',470,3.4,'anger',-1,{talk:1,arm:.9}],['cn_eunuch',610,3.2,'smirk',-1,{arm:.6}]],(u,t,uu)=>cnSweat11(190,880,t,1.3),null,(u,t)=>Bang19(190,700,1.4,u));
D19('cnBurn76','night',[['cn_yuanshao',200,3.6,'shout',1,{talk:1,arm:1}],['cn_eunuch',520,2.8,'fear',-1,{y:1230,arm:.8}]],(u,t)=>{cnFire6(120,1060,1.7,t);cnFire6(300,1030,1.3,t+1);cnFire6(600,1050,1.5,t+2);cnSmoke6(120,900,t,10);cnSmoke6(600,900,t,10)});
D19('cnFlee76','night',[['cn_eunuch',200,3.4,'fear',1,{walk:1,phase:0,y:1210}],['cn_xiandi',340,2.6,'fear',1,{walk:1,phase:1.5,y:1230}],['cn_dongzhuo',560,3.9,'smirk',-1,{arm:.4}]],(u,t)=>cnSmoke6(300,980,t,8));
D19('cnLaugh76','dusk',[['cn_caocao',360,4,'laugh',1,{talk:1,arm:.6}]],null,'Chỉ cần giết kẻ cầm đầu');
D19('cnTen76','room',[['cn_eunuch',100,2.5,'smirk',1,{y:1230}],['cn_eunuch',190,2.5,'neutral',1,{y:1230}],['cn_eunuch',280,2.5,'smirk',1,{y:1230}],['cn_eunuch',370,2.5,'doubt',1,{y:1230}],['cn_eunuch',460,2.5,'smirk',1,{y:1230}],['cn_eunuch',550,2.5,'neutral',1,{y:1230}],['cn_eunuch',640,2.5,'smirk',1,{y:1230}]],(u,t)=>{cnQ5(360,420,1.2,.7)},'Mười hay mười hai?');

// ===== 77 Đổng Trác đèn rốn =====
STD19(77,'cn_dongzhuo','cn_lubu','roomC');
D19('cnHook77','roomL',[['cn_dongzhuo',360,4.6,'neutral',1,{w:1.6}]],(u,t)=>{glow(360,1010,150,'255,200,110',.5+.2*Math.sin(t*8));cnFire6(360,1010,.7,t)},'Đèn không cần dầu');
D19('cnAmbush77','dayM',[['cn_dongzhuo',230,3.8,'shout',1,{arm:1}],['cn_lubu',520,3.8,'anger',-1,{talk:1,arm:1}],['cn_lisu',620,3,'neutral',-1,{y:1230}]],(u,t)=>{cnGate13(360,1000,1,true)},null,(u,t)=>Bang19(230,720,1.5,u));
D19('cnCheer77','day',[['cn_man',90,2.6,'laugh',1,{y:1240}],['cn_lady',210,2.6,'laugh',1,{y:1250}],['cn_man',480,2.6,'laugh',-1,{y:1240}],['cn_merchant',600,2.6,'laugh',-1,{y:1250}]],(u,t)=>{for(let i=0;i<5;i++)cnBowl11(120+i*120,1300,.7);cnLantern(360,500,1.4,t)},'Dân ăn mừng');
D19('cnFort77','dayM',[['cn_huangfu',200,3.6,'shout',1,{talk:1,arm:1}]],(u,t)=>{g.fillStyle='#5a4a3a';g.fillRect(380,760,300,320);for(let i=0;i<6;i++)g.fillRect(380+i*54,730,34,34);cnFire6(480,1080,1.3,t);cnFire6(600,1070,1.1,t+1);cnSmoke6(520,820,t,10)},'Phá ổ Mỵ');
D19('cnMarket77','dusk',[['cn_wei',110,2.4,'neutral',1,{y:1230,item:'spear'}],['cn_wei',620,2.4,'neutral',-1,{y:1230,item:'spear'}]],(u,t)=>{g.fillStyle='#8a7a5a';g.fillRect(150,1090,420,70);glow(360,1080,200,'255,190,100',.35);cnFire6(360,1070,.8,t);cnSmoke6(360,980,t,8,'230,200,160')},'Bấc cháy ở rốn');
D19('cnNovel77','roomC',[['cn_lubu',190,3.8,'anger',1,{arm:.9}],['cn_dongzhuo',540,3.8,'doubt',-1,{arm:.4}]],(u,t)=>{cnHeart12(360,520,.9,'rgba(220,70,90,.85)')},'Tiểu thuyết đổi lý do giết');
D19('cnMaid77','roomL',[['cn_lubu',190,3.7,'fear',1,{arm:.9}],['cn_maid',520,3,'smile',-1,{arm:.6}]],(u,t)=>cnSweat11(190,870,t,1.3),'Sợ lộ chuyện thị tỳ');

// ===== 78 Công Tôn Toản =====
STD19(78,'cn_gsz','cn_yuanshao','dusk');
D19('cnHook78','day',[['cn_gsz',360,4.2,'shout',1,{talk:1,arm:1}]],(u,t)=>{for(let i=0;i<5;i++)ruHorseRider(110+i*110+(u*40),1090+(i%2)*40,1.2,t*9+i,1,'cn_gsz','#f0f0f0');cnDust(300,1150,t,8,1.4)},'Bạch mã nghĩa tòng');
D19('cnElite78','dayM',[['cn_gsz',200,3.4,'smile',1,{arm:.6}]],(u,t)=>{for(let i=0;i<4;i++)ruHorseRider(320+i*100,1110+(i%2)*30,1.3,t*9+i,1,'cn_gsz','#f4f4f4')},'Chọn người cưỡi giỏi');
D19('cnJie78','day',[['cn_gsz',160,3,'shout',1,{y:1200,arm:1}],['cn_wei',560,2.6,'anger',-1,{y:1230,item:'spear'}]],(u,t)=>{for(let i=0;i<5;i++)cnArrow(380+i*40,860+i*10,2.2,90,1.2,'#ddd');cnBanner(60,820,1,'#f0f0f0',t)},'Giới Kiều');
D19('cnShield78','day',[['cn_wei',90,2.8,'neutral',1,{y:1250}],['cn_wei',200,2.8,'neutral',1,{y:1260}],['cn_wei',310,2.8,'neutral',1,{y:1250}]],(u,t)=>{for(let i=0;i<8;i++)cnArrow(420+i*30,820+(i%3)*20,2.3,80,1.2,'#caa')},null,(u,t)=>Bang19(540,700,1.3,u));
D19('cnYijing78','dusk',[['cn_gsz',240,3.6,'sad',1,{arm:.5}]],(u,t)=>{g.fillStyle='#4a3a2a';g.fillRect(380,640,300,420);for(let i=0;i<5;i++)g.fillRect(380+i*60,610,40,34);cnFire6(520,1070,1.4,t);cnFire6(630,1060,1.1,t+1);cnSmoke6(560,700,t,10)},'Dịch Kinh');
D19('cnNovel78','dayM',[['cn_gsz',200,3.6,'shout',1,{arm:1}],['cn_wen',540,3.6,'anger',-1,{arm:1}]],(u,t)=>cnBridge12&&cnBridge12(360,1070,1),'Văn Sú ở Bàn Hà');

// ===== 79 Quách Gia =====
STD19(79,'cn_guo','cn_caocao','roomC');
D19('cnHook79','roomL',[['cn_caocao',360,4,'sad',1,{talk:1,arm:.7}]],(u,t)=>{cnSweat11(360,870,t,1.1)},'Nếu Phụng Hiếu còn');
D19('cnWuhuan79','dayM',[['cn_guo',210,3.5,'think',1,{talk:1,arm:.8}]],(u,t)=>{for(let i=0;i<4;i++)ruHorseRider(380+i*80,1120+(i%2)*30,1.3,t*9+i,-1,'cn_wei','#3a3a3a');cnDust(480,1170,t,8,1.3)},'Đánh Ô Hoàn');
D19('cnIll79','roomC',[['cn_guo',360,3.8,'sad',1,{sit:true,arm:.4}]],(u,t)=>{cnDesk11(100,1000,520);cnCup9&&cnCup9(220,980,1);cnSweat11(360,880,t,1)},'Bệnh rồi mất');
D19('cnLetter79','roomC',[['cn_caocao',190,3.7,'sad',1,{arm:.6}],['cn_xunyu',540,3.6,'sad',-1,{arm:.4}]],(u,t)=>{cnBook6(360,1000,200,60,'#e9dcb4',true)},'Thư gửi Tuân Úc');
D19('cnRedcliff79','night',[['cn_caocao',200,3.7,'sad',1,{arm:.7}]],(u,t)=>{cnFire6(480,1060,1.8,t);cnFire6(600,1040,1.5,t+1);cnSmoke6(520,820,t,12);cnBoat7(560,1000,.7,t,0)},'Thua trận');
D19('cnBag79','roomL',[['cn_caocao',200,3.6,'doubt',1,{arm:.5}]],(u,t)=>{cnBox14(520,1060,1.1,u>.5);glow(520,1000,120,'255,230,140',.3+.2*Math.sin(t*4))},'Túi gấm?');

// ===== 80 Lã Bố Bạch Môn Lâu =====
STD19(80,'cn_lubu','cn_caocao','dusk');
D19('cnHook80','dusk',[['cn_lubu',210,4,'anger',1,{talk:1,arm:1}],['cn_caocao',540,3.7,'smirk',-1,{arm:.5}]],(u,t)=>{cnChain7&&cnChain7(130,1010,290,1040,8,t)},'Trói chặt quá');
D19('cnSiege80','night',[['cn_lubu',200,3.6,'fear',1,{arm:.8}]],(u,t)=>{g.fillStyle='#3a2a22';g.fillRect(300,640,360,440);for(let i=0;i<6;i++)g.fillRect(300+i*60,610,40,34);for(let i=0;i<3;i++)cnTorch6(120+i*40,1000,t+i,1);cnFire6(580,1080,1.3,t)},'Hạ Bì');
D19('cnYield80','dusk',[['cn_lubu',200,3.8,'sad',1,{arm:.6}],['cn_wei',520,3,'smirk',-1,{item:'spear',y:1220}],['cn_wei',640,2.8,'neutral',-1,{item:'spear',y:1230}]],(u,t)=>cnTick11(360,500,1.2,false,1),'Xuống hàng');
D19('cnTie80','dusk',[['cn_lubu',200,4,'anger',1,{talk:1,arm:.4}],['cn_caocao',540,3.7,'smirk',-1,{talk:1,arm:.7}]],(u,t)=>{g.strokeStyle='#caa064';g.lineWidth=7;for(let i=0;i<5;i++){g.beginPath();g.moveTo(110,980+i*28);g.lineTo(290,990+i*28);g.stroke()}},'Trói hổ không thể không chặt');
D19('cnPlead80','roomC',[['cn_lubu',190,3.8,'think',1,{talk:1,arm:.8}],['cn_caocao',380,3.6,'doubt',-1,{arm:.4}],['cn_liubei',590,3.4,'smirk',-1,{talk:1,arm:.7}]],null,'Bố làm kỵ binh, minh công làm bộ binh');
D19('cnGlare80','roomL',[['cn_lubu',190,4,'shout',1,{talk:1,arm:1}],['cn_liubei',540,3.5,'neutral',-1,{arm:.4}]],null,null,(u,t)=>Bang19(190,700,1.5,u));
D19('cnEnd80','dusk',[['cn_chen',200,3.7,'sad',1,{arm:.4}],['cn_caocao',540,3.8,'sad',-1,{arm:.5}]],(u,t)=>{cnHeart12(540,700,.7,'rgba(220,70,90,.85)')},'Trần Cung không ngoảnh lại');
D19('cnNovel80','roomC',[['cn_zhangliao',190,3.6,'shout',1,{talk:1,arm:.9}],['cn_guanyu',540,3.7,'neutral',-1,{arm:.4}]],null,'Tiểu thuyết kể dài hơn');

// ===== Dấu đúng/sai (từ tập 76): hiện ngay sau câu "Nhưng có thật không?" và ở cảnh kết luận =====
const VM19={76:1,77:1,78:1,79:1,80:1,81:0,82:1,83:0,84:1,85:1,86:0,87:0,88:1,89:1,90:1,91:1,92:1,93:0,94:1,95:1,96:0,97:1,98:1,99:0,100:0};
function cnMark19(ok,t0,fade){const t=t0-(window.SA||0);const p=Math.min(1,t/.3),pop=p<1?.3+1.1*Math.sin(p*Math.PI/2)+.25*Math.sin(p*Math.PI):1;
 g.save();if(fade!==undefined)g.globalAlpha=fade;
 if(ok){glow(360,470,270,'90,200,110',.24+.08*Math.sin(t*4));g.save();g.translate(360,470);g.scale(pop,pop);g.strokeStyle='rgba(60,160,80,.92)';g.lineWidth=16;g.beginPath();g.arc(0,0,150,0,7);g.stroke();g.restore();cnTick11(360,470,3.4*pop,true,Math.min(1,p*2));
  for(let i=0;i<10;i++){const a=i*.628+t*.6,r=190+30*Math.sin(t*3+i);g.fillStyle=`rgba(255,235,150,${.55*Math.min(1,p)})`;g.beginPath();g.arc(360+Math.cos(a)*r,470+Math.sin(a)*r,5+2*Math.sin(t*5+i),0,7);g.fill()}}
 else{const tt=Math.max(0,t-.25),dec=Math.exp(-tt*.55),sx=t>.25?Math.sin(tt*48)*34*dec+Math.sin(tt*31)*12*dec:0,sy=t>.25?Math.sin(tt*57)*9*dec:0,rot=t>.25?Math.sin(tt*44)*.12*dec:0;
  glow(360,470,270,'220,60,60',.28);g.save();g.translate(360+sx,470+sy);g.rotate(rot);g.scale(pop,pop);cnTick11(0,0,3.8,false,Math.min(1,p*2));g.restore();
  g.fillStyle=`rgba(200,30,30,${.2*Math.exp(-t*1.2)})`;g.fillRect(0,0,W,H)}
 g.restore()}
function cnVerd18(cos,bg,u,t,cos2,ep){bg(u,t);fig(cos2?210:360,1190,3.7,{cos:cos,emo:'smile',tt:t,face:1,arm:.5});if(cos2)fig(520,1190,3.5,{cos:cos2,emo:'neutral',tt:t,face:-1,arm:.4});
 const m=ep!==undefined?VM19[ep]:undefined;
 if(m===undefined){cnTick11(150,430,1.5,true,Math.min(1,u*4));cnTick11(570,430,1.5,false,Math.min(1,Math.max(0,u*4-1)))}
 else cnMark19(!!m,t);
 vignette(.4)}
