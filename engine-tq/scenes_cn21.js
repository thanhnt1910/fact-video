// ---------- Short 86 đến 90 ----------
const Coffin21=(x,y,s)=>{g.fillStyle='#4a2a18';g.beginPath();g.moveTo(x-80*s,y);g.lineTo(x-60*s,y-60*s);g.lineTo(x+60*s,y-60*s);g.lineTo(x+80*s,y);g.closePath();g.fill();g.fillStyle='#d8b040';g.fillRect(x-50*s,y-40*s,100*s,6*s)};
// 86
STD19(86,'cn_pangde','cn_guanyu','dusk');
D19('cnHook86','dusk',[['cn_pangde',230,4,'shout',1,{arm:1,talk:1}]],(u,t)=>{Coffin21(520,1190,1.7);for(let i=0;i<3;i++)fig(80+i*40,1270,1.5,{cos:'cn_wei',emo:'neutral',tt:t+i,face:1})},'Mang cả quan tài ra trận');
D19('cnDoubt86','roomC',[['cn_caocao',200,3.8,'doubt',1,{arm:.5}],['cn_pangde',540,3.7,'sad',-1,{arm:.8}]],(u,t)=>{cnQ5(360,420,1.1,.7)},'Anh ở Thục, bị nghi');
D19('cnOath86','dusk',[['cn_pangde',250,4.2,'shout',1,{arm:1,talk:1}]],(u,t)=>{cnDao11(360,950,-.5,170,1.6);cnBanner(580,860,1.4,'#6a1a1a',t)},'Không giết được Vũ thì Vũ giết ta');
D19('cnShot86','day',[['cn_pangde',160,3.4,'anger',1,{arm:1}],['cn_guanyu',580,3.6,'shout',-1,{arm:.8}]],(u,t)=>{const a=ease((t*.6)%1);cnArrow(lerp(240,520,a),920-80*Math.sin(a*3.14),0,90,1.8,'#ddd')},null,(u,t)=>Bang19(580,720,1.3,u));
D19('cnFlood86','day',[['cn_pangde',260,3.2,'fear',1,{arm:.9,y:1090}],['cn_wei',130,2.4,'fear',1,{y:1120}]],(u,t)=>{cnFlood16(t,1060)},'Nước sông Hán dâng');
D19('cnCaptive86','dusk',[['cn_pangde',230,4.2,'anger',1,{talk:1,arm:.4}],['cn_guanyu',540,3.8,'neutral',-1,{arm:.4}]],null,'Đứng thẳng không chịu quỳ');
D19('cnCao86','roomL',[['cn_caocao',360,4.1,'sad',1,{talk:1,arm:.7}]],(u,t)=>{cnSweat11(360,860,t,1)},'Không bằng Bàng Đức');
// 87
STD19(87,'cn_caocao','cn_sunquan','roomC');
D19('cnHook87','roomL',[['cn_caocao',230,4,'fear',1,{arm:.9}]],(u,t)=>{cnBox14(520,1080,1.3,true);glow(520,1010,170,'255,230,160',.3+.15*Math.sin(t*5));cnSweat11(230,860,t,1.5)},'Hộp đựng đầu Quan Vũ',(u,t)=>Bang19(230,690,1.5,u));
D19('cnSend87','dayM',[['cn_sunquan',200,3.6,'smirk',1,{arm:.7}]],(u,t)=>{cnBox14(360,1090,1,false);ruHorseRider(lerp(440,640,u),1150,1.5,t*9,1,'cn_wei','#3a2a22')},'Gửi sang phía bắc');
D19('cnFuneral87','day',[['cn_caocao',230,3.9,'sad',1,{arm:.4}]],(u,t)=>{cnMound18(520,1180,1.5);for(let i=0;i<3;i++)cnBanner(430+i*70,820+i*10,1,'#f2f2ee',t+i)},'Nghi lễ chư hầu');
D19('cnDeath87','roomC',[['cn_caocao',300,3.3,'sad',1,{sit:true,arm:.4}],['cn_caopi',590,3.4,'sad',-1,{arm:.4}]],(u,t)=>{g.fillStyle='#5a3a2a';g.fillRect(60,1060,420,50);g.fillStyle='#d8c8a0';g.fillRect(80,1020,380,44)});
D19('cnGhost87','night',[['cn_caocao',200,3.8,'fear',1,{arm:.9}]],(u,t)=>{g.save();g.globalAlpha=.28+.12*Math.sin(t*2);fig(520,1190,5,{cos:'cn_guanyu',emo:'anger',tt:t,face:-1});g.restore();cnSweat11(200,880,t,1.4)},'Tiểu thuyết kể hiển linh');
// 88
STD19(88,'cn_liubei','cn_liufeng','roomC');
D19('cnHook88','roomC',[['cn_liubei',200,3.9,'sad',1,{talk:1,arm:.6}],['cn_liufeng',540,3.6,'sad',-1,{arm:.5}]],(u,t)=>{cnSword15(360,1050,-.8,150,1.3)},'Cha nuôi ban chết');
D19('cnAdopt88','roomL',[['cn_liubei',200,3.9,'smile',1,{arm:.7}],['cn_liufeng',540,3.2,'smile',-1,{arm:.5}]],(u,t)=>cnHeart12(360,700,.8,'rgba(220,70,90,.85)'),'Con nuôi của Lưu Bị');
D19('cnBeg88','dayM',[['cn_liufeng',560,3,'neutral',-1,{y:1230}]],(u,t)=>{ruHorseRider(lerp(80,420,u),1140,1.6,t*9,1,'cn_wei','#3a2a22');cnDust(lerp(40,380,u),1180,t,7,1.3)},'Quan Vũ xin viện binh');
D19('cnRefuse88','roomL',[['cn_liufeng',200,3.7,'doubt',1,{talk:1,arm:.6}],['cn_menghuo',540,3.2,'doubt',-1,{arm:.5}]],(u,t)=>{cnTick11(360,520,1.3,false,Math.min(1,u*3))},'Quận núi mới yên');
D19('cnDrum88','day',[['cn_liufeng',200,3.8,'smirk',1,{arm:.8}],['cn_menghuo',560,3.4,'anger',-1,{arm:.9}]],(u,t)=>{cnDrum13(360,1100,1,t,Math.sin(t*6)>0)},'Cướp trống nhạc');
D19('cnFlee88','dusk',[],(u,t)=>{ruHorseRider(lerp(560,160,ease(u)),1140,1.8,t*9,-1,'cn_liufeng','#3a2a22');cnDust(lerp(580,220,ease(u)),1180,t,8,1.4)},'Chạy về Thành Đô');
D19('cnZhuge88','roomC',[['cn_zhuge',200,3.7,'think',1,{talk:1,arm:.8}],['cn_liubei',540,3.8,'sad',-1,{arm:.4}]],null,'Khó kiềm chế về sau');
D19('cnSorrow88','roomL',[['cn_liufeng',200,3.8,'sad',1,{arm:.4}],['cn_liubei',540,3.8,'sad',-1,{arm:.6}]],(u,t)=>{for(let i=0;i<4;i++){const a=(t*.8+i/4)%1;g.fillStyle=`rgba(150,200,255,${.8*(1-a)})`;g.beginPath();g.ellipse(520+i*8,830+a*160,6,10,0,0,7);g.fill()}},'Phong hối hận');
D19('cnNovel88','day',[['cn_liufeng',200,3.6,'doubt',1,{arm:.6}],['cn_menghuo',540,3.6,'smirk',-1,{talk:1,arm:.8}]],(u,t)=>cnQ5(360,420,1,.6),'Lỗi đẩy sang Mạnh Đạt');
// 89
STD19(89,'cn_weiyan','cn_zhuge','roomC');
D19('cnHook89','dayM',[['cn_weiyan',200,4,'shout',1,{talk:1,arm:1}],['cn_zhuge',540,3.6,'neutral',-1,{arm:.3}]],(u,t)=>{g.strokeStyle='rgba(255,230,120,.9)';g.lineWidth=6;g.setLineDash([16,12]);g.beginPath();g.moveTo(60,620);g.quadraticCurveTo(360,520,660,640);g.stroke();g.setLineDash([])},'Đi tắt Tử Ngọ cốc');
D19('cnValley89','dayM',[],(u,t)=>{g.fillStyle='#4a5a4a';g.beginPath();g.moveTo(0,1060);g.lineTo(0,560);g.lineTo(250,900);g.lineTo(250,1060);g.fill();g.beginPath();g.moveTo(720,1060);g.lineTo(720,560);g.lineTo(470,900);g.lineTo(470,1060);g.fill();for(let i=0;i<6;i++)fig(lerp(300,420,i/6)+(i%2)*10,1250-i*30,1.5-i*.1,{cos:'cn_shu',emo:'neutral',tt:t+i,face:1,walk:1,phase:t*4+i})},'Năm nghìn quân tinh nhuệ');
D19('cnMao89','room',[['cn_wei',200,3.8,'fear',1,{arm:.9}],['cn_weiyan',540,3.5,'smirk',-1,{arm:.6}]],(u,t)=>cnSweat11(200,860,t,1.5),'Hạ Hầu Mậu nhút nhát');
D19('cnNo89','roomC',[['cn_zhuge',200,3.9,'neutral',1,{arm:.4}],['cn_weiyan',540,3.8,'sad',-1,{arm:.5}]],(u,t)=>cnTick11(360,520,1.5,false,Math.min(1,u*3)),'Quá nguy hiểm');
D19('cnGrumble89','dusk',[['cn_weiyan',360,4.2,'anger',1,{talk:1,arm:.6}]],(u,t)=>cnQ5(560,460,.9,.6),'Cho Lượng hèn nhát');
D19('cnBone89','night',[['cn_zhuge',200,3.7,'think',1,{arm:.4}],['cn_weiyan',540,3.8,'doubt',-1,{arm:.4}]],(u,t)=>{g.strokeStyle='rgba(255,230,120,.8)';g.lineWidth=3;g.beginPath();g.arc(560,880,34,0,7);g.stroke()},'Cổ có xương phản?');
// 90
STD19(90,'cn_zhanghe','cn_simayi','dayM');
D19('cnHook90','dayM',[],(u,t)=>{ruHorseRider(lerp(80,420,ease(u)),1140,1.8,t*9,1,'cn_zhanghe','#3a2a22');for(let i=0;i<3;i++)cnArrow(lerp(640,520,((t*1.3+i/3)%1)),880+i*20,3.4,90,1.4,'#ddd');cnDust(lerp(40,380,ease(u)),1180,t,8,1.4)},'Đuổi theo Khổng Minh');
D19('cnOrder90','roomC',[['cn_simayi',200,3.9,'smirk',1,{talk:1,arm:.8}],['cn_zhanghe',540,3.8,'doubt',-1,{arm:.4}]],null,'Tư Mã Ý sai đuổi theo');
D19('cnArrow90','dayM',[['cn_zhanghe',300,3.7,'fear',1,{arm:.9}]],(u,t)=>{for(let i=0;i<5;i++)cnArrow(560-i*20,780+i*30,3.5,100,1.5,'#ddd')},'Trúng tên ở Mộc Môn',(u,t)=>Bang19(300,720,1.5,u));
D19('cnAdvice90','roomL',[['cn_zhanghe',200,3.9,'doubt',1,{talk:1,arm:.9}],['cn_simayi',540,3.8,'neutral',-1,{arm:.3}]],(u,t)=>cnTick11(360,520,1.3,false,Math.min(1,u*3)),'Quân rút thì đừng ép');
D19('cnMarch90','dusk',[],(u,t)=>{for(let i=0;i<4;i++)ruHorseRider(lerp(40,380,u)+i*100,1120+(i%2)*40,1.4,t*9+i,1,'cn_wei','#3a2a22');cnDust(lerp(40,380,u),1180,t,8,1.4)},'Bất đắc dĩ phải tiến');
D19('cnTrap90','dayM',[['cn_zhuge',360,3.2,'smile',1,{y:1220}]],(u,t)=>{g.fillStyle='#4a5a4a';g.fillRect(0,800,W,60);for(let i=0;i<7;i++)fig(60+i*100,810,1.5,{cos:'cn_shu',emo:'neutral',tt:t+i,face:1,y:810})},'Tiểu thuyết kể cung nỏ trên vách');
