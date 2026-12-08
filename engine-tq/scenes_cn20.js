// ---------- Short 81 đến 85 ----------
const Belt20=(x,y,s,t)=>{g.fillStyle='#d8b040';g.fillRect(x-90*s,y-14*s,180*s,28*s);g.fillStyle='#8a2a2a';g.fillRect(x-90*s,y-6*s,180*s,12*s);g.fillStyle='#fff3c0';g.beginPath();g.arc(x,y,12*s,0,7);g.fill()};
// 81
STD19(81,'cn_xiandi','cn_dongcheng','roomC');
D19('cnHook81','roomC',[['cn_xiandi',190,3.8,'smile',1,{talk:1,arm:.8}],['cn_dongcheng',540,3.7,'smile',-1,{arm:.5}]],(u,t)=>{Belt20(360,1000,1.3,t);for(let i=0;i<3;i++){g.fillStyle='rgba(200,30,40,.9)';g.beginPath();g.ellipse(210,880+((t*60+i*30)%110),5,9,0,0,7);g.fill()}},'Huyết thư trong đai ngọc');
D19('cnEdict81','roomL',[['cn_xiandi',190,3.7,'neutral',1,{talk:1,arm:.7}],['cn_dongcheng',540,3.7,'think',-1,{arm:.5}]],(u,t)=>{Belt20(360,1010,1.5,t);glow(360,1010,150,'255,220,140',.3)},'Chiếu mật trong đai áo');
D19('cnLeave81','day',[['cn_wei',560,2.6,'neutral',-1,{y:1240}]],(u,t)=>{ruHorseRider(lerp(560,100,u),1150,1.7,t*9,-1,'cn_liubei','#8a4a22');cnDust(lerp(600,200,u),1180,t,8,1.4)},'Lưu Bị rời Hứa');
D19('cnExposed81','roomL',[['cn_caocao',200,3.9,'anger',1,{talk:1,arm:1}],['cn_dongcheng',540,3.7,'fear',-1,{arm:.9}]],(u,t)=>cnSweat11(540,860,t,1.4),null,(u,t)=>Bang19(200,690,1.5,u));
D19('cnQueen81','roomC',[['cn_lady',200,3.7,'fear',1,{arm:.8}],['cn_xiandi',540,3.5,'sad',-1,{arm:.6}]],(u,t)=>cnHeart12(200,700,.7,'rgba(220,70,90,.85)'),'Đổng quý nhân mang thai');
D19('cnNovel81','roomC',[['cn_xiandi',360,4,'sad',1,{arm:.9}]],(u,t)=>{cnDesk11(100,1060,520);g.fillStyle='#e9dcb4';g.fillRect(220,1010,280,44);g.strokeStyle='rgba(200,30,40,.9)';g.lineWidth=4;g.beginPath();g.moveTo(250,1030);for(let i=0;i<8;i++)g.lineTo(270+i*28,1022+(i%2)*16);g.stroke()},'Tiểu thuyết kể viết bằng máu');
// 82
STD19(82,'cn_sunce','cn_yuji','dusk');
D19('cnHook82','roomL',[['cn_sunce',230,4,'fear',1,{arm:.9}]],(u,t)=>{cnMirror13(500,950,1.6,true,t)},'Thấy ma trong gương');
D19('cnYuji82','day',[['cn_yuji',360,3.6,'neutral',1,{arm:.7}],['cn_man',110,2.4,'neutral',1,{y:1260,sit:true}],['cn_lady',230,2.4,'neutral',1,{y:1265,sit:true}],['cn_man',500,2.4,'neutral',-1,{y:1260,sit:true}],['cn_merchant',620,2.4,'neutral',-1,{y:1265,sit:true}]],(u,t)=>{g.fillStyle='#4a2a22';g.fillRect(0,640,W,24);g.fillStyle='#6a3a2a';g.fillRect(60,664,60,200);g.fillRect(600,664,60,200)},'Dân bái lạy Vu Cát');
D19('cnOrder82','day',[['cn_sunce',200,3.8,'anger',1,{talk:1,arm:1}],['cn_yuji',540,3.5,'fear',-1,{arm:.8}]],null,'Sách ra lệnh chém',(u,t)=>Bang19(200,700,1.4,u));
D19('cnHunt82','dayM',[['cn_guest',620,2.6,'smirk',-1,{y:1240}]],(u,t)=>{ruHorseRider(lerp(80,380,ease(u)),1130,1.7,t*9,1,'cn_sunce','#c8a040');for(let i=0;i<3;i++)cnArrow(lerp(560,420,((t*1.2+i/3)%1)),980-i*20,3.5,90,1.3,'#ddd');cnDust(220,1180,t,8,1.4)},'Bị khách Hứa Cống phục kích');
D19('cnBed82','roomC',[['cn_sunce',200,3.4,'sad',1,{sit:true,arm:.4}],['cn_sunquan',540,3.8,'sad',-1,{talk:0,arm:.5}],['cn_zhouyu',640,2.6,'sad',-1,{y:1250}]],(u,t)=>{cnHeart12(200,760,.6,'rgba(220,70,90,.85)')},'Dặn Tôn Quyền giữ Giang Đông');
D19('cnGhost82','night',[['cn_sunce',230,3.8,'fear',1,{arm:.9}]],(u,t)=>{g.save();g.globalAlpha=.35+.15*Math.sin(t*3);fig(520,1190,3.8,{cos:'cn_yuji',emo:'neutral',tt:t,face:-1});g.restore();cnSweat11(230,870,t,1.4)},'Thấp thoáng bóng Vu Cát');
D19('cnMirror82','roomL',[['cn_sunce',200,4.1,'shout',1,{arm:1,talk:1}]],(u,t)=>{cnMirror13(520,950,1.7,true,t)},null,(u,t)=>Bang19(200,700,1.5,u));
D19('cnNovel82','night',[['cn_sunce',200,3.7,'anger',1,{arm:.8}],['cn_yuji',540,3.5,'smirk',-1,{arm:.5}]],(u,t)=>{cnStars6(t,40)},'Ma báo thù');
// 83
STD19(83,'cn_lusu','cn_guanyu','day');
D19('cnHook83','dusk',[['cn_guanyu',200,4.1,'neutral',1,{arm:.4}],['cn_lusu',540,3.6,'doubt',-1,{talk:1,arm:.7}]],(u,t)=>{cnDao11(250,1000,-.4,170,1.6)},'Một mình cầm đao đi họp');
D19('cnLand83','dayM',[['cn_sunquan',200,3.6,'smirk',1,{talk:1,arm:.8}]],(u,t)=>{const c=['rgba(180,70,70,.7)','rgba(70,130,180,.7)','rgba(90,170,90,.7)'],n=['Trường Sa','Linh Lăng','Quế Dương'];for(let i=0;i<3;i++){g.fillStyle=c[i];g.fillRect(360+i*110-45,760,100,100);g.fillStyle='#fff';g.font='bold 20px sans-serif';g.textAlign='center';g.fillText(n[i],360+i*110+5,818);g.textAlign='left'}},'Đòi ba quận');
D19('cnMeet83','day',[['cn_guanyu',110,3.3,'neutral',1,{arm:.4,y:1210}],['cn_wei',230,2.4,'neutral',1,{y:1250}],['cn_lusu',620,3.3,'neutral',-1,{arm:.4,y:1210}],['cn_wei',490,2.4,'neutral',-1,{y:1250}]],(u,t)=>{cnDao11(150,1060,-.3,110,1.2);cnDao11(570,1060,-.3,110,1.2)},'Cách nhau trăm bước');
D19('cnBlame83','day',[['cn_lusu',200,3.9,'anger',1,{talk:1,arm:1}],['cn_guanyu',540,3.9,'neutral',-1,{arm:.4}]],null,null,(u,t)=>Bang19(200,690,1.4,u));
D19('cnStand83','dusk',[['cn_guanyu',250,4.3,'shout',1,{talk:1,arm:1}],['cn_wei',590,2.8,'fear',-1,{y:1240}]],(u,t)=>{cnDao11(340,950,-.5,180,1.6)},'Đây là việc nhà nước',(u,t)=>Bang19(250,680,1.5,u));
D19('cnNovel83','dusk',[['cn_guanyu',200,3.8,'smirk',1,{arm:1}],['cn_lusu',390,3.6,'fear',1,{arm:.7}]],(u,t)=>{cnBoat7(580,1100,1,t,0)},'Kéo tay Lỗ Túc ra bờ sông');
D19('cnSplit83','dayM',[],(u,t)=>{g.fillStyle='rgba(80,140,200,.8)';g.fillRect(320,880,80,400);cnBanner(150,880,1.4,'#2a8a4a',t);cnBanner(570,880,1.4,'#8a2a2a',t+1)},'Chia theo sông Tương');
// 84
STD19(84,'cn_caopi','cn_xiandi','room');
D19('cnHook84','room',[['cn_caopi',190,3.9,'smirk',1,{talk:1,arm:.8}],['cn_xiandi',540,3.6,'sad',-1,{arm:.5}]],(u,t)=>{cnTick11(130,450,1.2,false,1);cnTick11(360,450,1.2,false,1);cnTick11(590,450,1.2,false,1)},'Từ chối ba lần');
D19('cnSucceed84','roomC',[['cn_caopi',360,4,'sad',1,{arm:.5}]],(u,t)=>{cnBanner(110,880,1.3,'#f2f2ee',t);cnBanner(610,880,1.3,'#f2f2ee',t+1)},'Tào Tháo mất, Phi kế vương');
D19('cnDecree84','roomL',[['cn_xiandi',200,3.7,'sad',1,{talk:1,arm:.8}],['cn_wei',540,3,'neutral',-1,{y:1230}]],(u,t)=>{cnBook6(360,980,240,150,'#e9dcb4',true);cnLines(260,930,200,90,5,u,'rgba(60,40,20,.5)')},'Chiếu nhường ngôi');
D19('cnAltar84','day',[['cn_caopi',360,3.6,'smile',1,{y:1100,arm:.7}]],(u,t)=>{g.fillStyle='#8a7a5a';for(let i=0;i<4;i++)g.fillRect(120+i*30,1120-i*50,480-i*60,50);for(let i=0;i<4;i++)cnBanner(80+i*180,780,1.1,'#6a1a1a',t+i)},'Đàn Phồn Dương');
D19('cnRefuse84','room',[['cn_caopi',200,3.9,'neutral',1,{talk:1,arm:1}],['cn_wei',540,3,'think',-1,{y:1230}]],(u,t)=>{cnQ5(360,420,1,.6)},'Làm bộ khiêm tốn');
D19('cnFate84','dayM',[['cn_xiandi',300,3.3,'neutral',1,{walk:1,phase:0,y:1210}]],(u,t)=>{cnHut5(560,1060,1.2,true)},'Sơn Dương công');
D19('cnNovel84','room',[['cn_wei',200,3.8,'anger',1,{talk:1,arm:1}],['cn_xiandi',540,3.7,'fear',-1,{arm:.9}]],(u,t)=>{cnSword15(300,900,-.5,150,1.4)},'Tiểu thuyết kể bức vua');
// 85
STD19(85,'cn_lumeng','cn_guanyu','night');
D19('cnHook85','night',[],(u,t)=>{for(let i=0;i<3;i++){cnBoat7(150+i*230,1080,.8,t+i,0);fig(150+i*230,1000,1.6,{cos:'cn_merchant',emo:'smirk',tt:t,face:1})}},'Áo trắng giả thương nhân');
D19('cnFan85','dayM',[['cn_guanyu',220,4,'shout',1,{arm:1,talk:1}]],(u,t)=>{g.fillStyle='#4a3a2a';g.fillRect(400,780,300,300);for(let i=0;i<6;i++)g.fillRect(400+i*54,750,34,34);for(let i=0;i<4;i++)cnArrow(440+i*50,860-i*10,1.6,80,1.2,'#ddd')},'Vây Phàn Thành');
D19('cnLetter85','roomC',[['cn_lumeng',200,3.6,'sad',1,{sit:true,arm:.4}],['cn_luxun',540,3.6,'smirk',-1,{sit:true,arm:.8}]],(u,t)=>{cnDesk11(100,1010,520);cnBook6(360,990,200,60,'#e9dcb4',true);cnSweat11(200,880,t,1)},'Giả bệnh, viết thư nịnh');
D19('cnRetreat85','dayM',[['cn_guanyu',200,3.6,'smile',1,{arm:.5}]],(u,t)=>{for(let i=0;i<4;i++)fig(lerp(460,640,u)+i*30,1230+(i%2)*20,2,{cos:'cn_shu',emo:'neutral',tt:t+i,face:1,walk:1,phase:t*4+i})},'Rút bớt quân giữ sông');
D19('cnBoats85','night',[],(u,t)=>{for(let i=0;i<4;i++){cnBoat7(lerp(-80,200,u)+i*170,1060+(i%2)*30,.85,t+i,1)}},'Lính nấp trong khoang');
D19('cnSeize85','night',[['cn_shu',200,3.2,'fear',1,{arm:.9}],['cn_wei',500,3.2,'smirk',-1,{arm:.8}],['cn_wei',620,3,'smirk',-1,{arm:.6}]],(u,t)=>{cnTorch6(80,985,t,1.2)},'Bắt hết lính canh');
D19('cnEnter85','dusk',[['cn_lumeng',250,3.8,'smile',1,{arm:.6}],['cn_mifang',540,3.5,'fear',-1,{arm:.7}]],(u,t)=>{cnGate13(380,980,.9,true)},'Mi Phương, Sĩ Nhân hàng');
D19('cnHat85','day',[['cn_lumeng',250,3.8,'sad',1,{arm:.5}],['cn_wei',540,3.2,'fear',-1,{arm:.5,y:1230}]],(u,t)=>{g.fillStyle='#c8a860';g.beginPath();g.ellipse(520,1280,34,12,0,Math.PI,0);g.fill();cnDao11(300,950,-.6,150,1.4)},'Nón của dân');
D19('cnFlee85','duskM',[['cn_wei',560,2.6,'smirk',-1,{y:1240,item:'spear'}]],(u,t)=>{ruHorseRider(lerp(520,120,ease(u)),1150,1.7,t*9,-1,'cn_guanyu','#3a2a22');cnDust(lerp(540,180,ease(u)),1180,t,8,1.4)},'Chạy về Mạch Thành');
D19('cnNovel85','night',[['cn_guanyu',360,4.3,'neutral',1,{arm:.4}]],(u,t)=>{glow(360,900,260,'160,220,255',.3+.1*Math.sin(t*2));cnStars6(t,60)},'Tiểu thuyết kể hiển thánh');
