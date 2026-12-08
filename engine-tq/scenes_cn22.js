// ---------- Short 91 đến 95 ----------
const Horse22=(x,y,s)=>{g.fillStyle='#6a4a2a';g.beginPath();g.ellipse(x,y,36*s,22*s,0,0,7);g.fill();g.fillRect(x+22*s,y-44*s,16*s,38*s);g.beginPath();g.ellipse(x+38*s,y-46*s,18*s,11*s,.4,0,7);g.fill();g.fillStyle='#2a1a0e';g.fillRect(x-24*s,y+10*s,6*s,24*s);g.fillRect(x+12*s,y+10*s,6*s,24*s)};
// 91
STD19(91,'cn_lusu','cn_sunquan','roomC');
D19('cnHook91','roomL',[['cn_caocao',360,4.1,'fear',1,{arm:.9}]],(u,t)=>{cnDesk11(100,1060,520);cnBrush6(lerp(300,380,u),lerp(1000,1200,u*u),.3+u);cnSweat11(360,860,t,1.4)},'Rơi cả bút',(u,t)=>Bang19(360,690,1.5,u));
D19('cnAdvise91','roomC',[['cn_lusu',200,3.8,'think',1,{talk:1,arm:.8}],['cn_sunquan',540,3.7,'doubt',-1,{arm:.4}]],(u,t)=>{g.fillStyle='rgba(180,70,70,.6)';g.fillRect(300,900,120,90);g.fillStyle='#fff';g.font='bold 22px sans-serif';g.textAlign='center';g.fillText('Kinh Châu',360,952);g.textAlign='left'},'Cho Lưu Bị mượn Kinh Châu');
D19('cnZhouyu91','room',[['cn_zhouyu',200,3.9,'anger',1,{talk:1,arm:1}],['cn_sunquan',540,3.7,'doubt',-1,{arm:.4}]],null,'Giữ Lưu Bị lại Ngô');
D19('cnDrop91','roomL',[['cn_caocao',360,4,'fear',1,{arm:.8}]],(u,t)=>{cnBook6(360,1040,260,80,'#e9dcb4',true);cnBrush6(300,lerp(980,1240,ease(u)),.8)},'Nghe tin liền đánh rơi bút',(u,t)=>Bang19(360,690,1.5,u));
D19('cnPaper91','roomC',[['cn_zhuge',200,3.7,'smile',1,{arm:.6}],['cn_lusu',540,3.6,'doubt',-1,{arm:.7}]],(u,t)=>{cnBook6(360,980,220,150,'#e9dcb4',true);cnLines(270,930,180,90,5,u,'rgba(60,40,20,.5)');cnTick11(360,780,1,true,1)},'Tờ văn tự mượn đất');
D19('cnArgue91','day',[['cn_lusu',200,3.8,'anger',1,{talk:1,arm:1}],['cn_zhuge',540,3.7,'doubt',-1,{talk:1,arm:.6}]],(u,t)=>cnQ5(360,420,1.1,.7),'Mượn hay không mượn?');
// 92
STD19(92,'cn_caocao','cn_simayi','roomC');
D19('cnHook92','night',[['cn_caocao',200,3.4,'doubt',1,{sit:true,arm:.4,y:1230}]],(u,t)=>{g.fillStyle='rgba(255,255,255,.12)';g.beginPath();g.ellipse(500,780,190,140,0,0,7);g.fill();g.fillStyle='#5a3a22';g.fillRect(370,810,260,24);for(let i=0;i<3;i++)Horse22(400+i*80,760,.9)},'Ba con ngựa chung một máng');
D19('cnWolf92','room',[['cn_simayi',300,4,'neutral',1,{arm:.4}]],(u,t)=>{cnQ5(540,520,1,.6)},'Tướng lang cố');
D19('cnTurn92','roomL',[['cn_simayi',250,4,'doubt',-1,{arm:.4}],['cn_caocao',560,3.7,'smirk',-1,{talk:1,arm:.7}]],null,'Mặt quay ra sau, thân không xoay');
D19('cnDream92','night',[['cn_caocao',360,3.6,'fear',1,{sit:true,arm:.4,y:1230}]],(u,t)=>{g.fillStyle='rgba(255,255,255,.14)';g.beginPath();g.ellipse(360,700,260,160,0,0,7);g.fill();g.fillStyle='#5a3a22';g.fillRect(180,740,360,24);for(let i=0;i<3;i++)Horse22(220+i*110,700,1.1)});
D19('cnPun92','room',[],(u,t)=>{g.fillStyle='#fff';g.textAlign='center';g.font='bold 96px sans-serif';g.fillText('MÁNG',200,760);g.fillText('TÀO',520,760);g.font='bold 60px sans-serif';g.fillText('≈',360,740);g.textAlign='left';fig(360,1200,3.3,{cos:'cn_caocao',emo:'think',tt:t,face:1,arm:.7})},'Máng đọc gần như họ Tào');
D19('cnWarn92','roomC',[['cn_caocao',200,3.8,'think',1,{talk:1,arm:.7}],['cn_caopi',540,3.7,'doubt',-1,{arm:.4}]],null,'Dặn Tào Phi');
D19('cnDefend92','roomL',[['cn_caopi',200,3.8,'smile',1,{talk:1,arm:.8}],['cn_simayi',540,3.7,'smirk',-1,{arm:.4}]],(u,t)=>cnHeart12(360,700,.6,'rgba(220,70,90,.85)'),'Phi bênh vực Ý');
// 93
STD19(93,'cn_liubei','cn_xiahoudun','dayM');
D19('cnHook93','dayM',[['cn_zhuge',360,4,'smile',1,{talk:1,arm:.9}]],(u,t)=>{cnFire6(120,1060,1.7,t);cnFire6(600,1060,1.7,t+1);cnSmoke6(120,900,t,10);cnSmoke6(600,900,t,10)},'Chiến công đầu của Khổng Minh?');
D19('cnFront93','dayM',[['cn_liubei',200,3.6,'neutral',1,{arm:.5}],['cn_xiahoudun',540,3.8,'neutral',-1,{arm:.5}]],(u,t)=>{cnTent6(110,1040,1);cnTent6(620,1040,1)},'Giằng co ở Bác Vọng');
D19('cnBurn93','night',[['cn_liubei',560,3,'smirk',-1,{y:1230}]],(u,t)=>{cnTent6(150,1040,1.2);cnTent6(320,1040,1.1);cnFire6(150,1060,1.8,t);cnFire6(320,1060,1.6,t+1);cnSmoke6(150,880,t,12);ruHorseRider(lerp(420,640,u),1150,1.4,t*9,-1,'cn_liubei','#8a4a22')},'Tự đốt doanh giả thua');
D19('cnChase93','night',[],(u,t)=>{for(let i=0;i<3;i++)ruHorseRider(lerp(-60,320,u)+i*90,1140+(i%2)*40,1.4,t*9+i,1,i?'cn_wei':'cn_xiahoudun','#3a2a22');cnDust(lerp(-40,300,u),1180,t,8,1.4)},'Đôn đuổi theo');
D19('cnAdvice93','dayM',[['cn_lidian',200,3.8,'fear',1,{talk:1,arm:1}],['cn_xiahoudun',540,3.8,'anger',-1,{arm:.7}]],(u,t)=>cnQ5(360,420,1,.6),'Địch lui vô cớ, ắt có phục');
D19('cnAmbush93','dayM',[['cn_xiahoudun',210,3.6,'fear',1,{arm:.9}]],(u,t)=>{for(let i=0;i<5;i++)fig(400+i*60,1180+(i%2)*40,2.3,{cos:'cn_shu',emo:'shout',tt:t+i,face:-1,arm:1,item:'spear'})},'Rơi vào ổ phục kích',(u,t)=>Bang19(210,700,1.4,u));
D19('cnRescue93','dusk',[],(u,t)=>{ruHorseRider(lerp(60,420,ease(u)),1140,1.8,t*9,1,'cn_lidian','#3a2a22');cnDust(lerp(40,380,ease(u)),1180,t,8,1.4);cnBanner(600,880,1.3,'#6a3a22',t)},'Lý Điển đến cứu');
D19('cnHut93','dayM',[['cn_zhuge',200,3.6,'think',1,{sit:true,arm:.4}]],(u,t)=>{cnHut5(540,1050,1.4,true)},'Lượng còn ở Long Trung');
D19('cnNovel93','day',[['cn_zhuge',360,4.2,'smile',1,{talk:1,arm:.9}]],(u,t)=>{cnBanner(110,900,1.4,'#2a8a4a',t);cnBanner(610,900,1.4,'#2a8a4a',t+1)},'Tiểu thuyết dời trận về sau');
// 94
STD19(94,'cn_caomao','cn_simazhao','roomL');
D19('cnHook94','day',[['cn_caomao',360,4.1,'shout',1,{talk:1,arm:1}],['cn_man',90,2.4,'doubt',1,{y:1260}],['cn_lady',620,2.4,'doubt',-1,{y:1265}]],null,'Ai đi đường cũng biết',(u,t)=>Bang19(360,690,1.5,u));
D19('cnSay94','roomL',[['cn_caomao',200,3.9,'anger',1,{talk:1,arm:1}],['cn_simazhao',540,3.8,'smirk',-1,{arm:.4}]],null,'Ta không thể ngồi chờ bị phế');
D19('cnMarch94','dusk',[['cn_caomao',300,3.9,'shout',1,{arm:1,talk:1}]],(u,t)=>{for(let i=0;i<4;i++)fig(lerp(80,200,u)+i*30,1260+(i%2)*20,1.8,{cos:i%2?'cn_maid':'cn_wei',emo:'fear',tt:t+i,face:1,walk:1,phase:t*4+i})},'Dẫn gia đồng, cung nhân');
D19('cnBlock94','day',[['cn_jiachong',560,3.8,'smirk',-1,{arm:.7}],['cn_wei',430,2.6,'neutral',-1,{y:1240,item:'spear'}],['cn_caomao',180,3.8,'shout',1,{arm:.9}]],(u,t)=>cnGate13(360,990,.8,false),'Giả Sung chặn lại');
D19('cnStab94','day',[['cn_caomao',210,3.8,'fear',1,{arm:.9}],['cn_wei',520,3.8,'smirk',-1,{arm:1,talk:1}]],(u,t)=>{cnSword15(380,980,-.2,170,1.5)},null,(u,t)=>Bang19(210,700,1.6,u));
D19('cnCry94','roomL',[['cn_simazhao',200,3.9,'sad',1,{arm:.6}],['cn_wei',540,3.2,'fear',-1,{arm:.8}]],(u,t)=>{for(let i=0;i<4;i++){const a=(t*.8+i/4)%1;g.fillStyle=`rgba(150,200,255,${.8*(1-a)})`;g.beginPath();g.ellipse(180+i*8,870+a*160,6,10,0,0,7);g.fill()}},'Chiêu giả khóc, giết Thành Tế');
// 95
STD19(95,'cn_jiangwei','cn_zhonghui','night');
D19('cnHook95','roomC',[['cn_jiangwei',200,3.9,'smirk',1,{talk:1,arm:.8}],['cn_zhonghui',540,3.8,'smile',-1,{arm:.5}]],(u,t)=>{0},'Giả hàng để lật ván');
D19('cnYield95','day',[['cn_jiangwei',220,3.6,'sad',1,{arm:.5}],['cn_zhonghui',540,3.9,'smirk',-1,{arm:.6}]],(u,t)=>{cnBanner(100,880,1.3,'#f2f2ee',t)},'Duy hàng Chung Hội');
D19('cnPlot95','night',[['cn_jiangwei',200,3.8,'think',1,{talk:1,arm:.8}],['cn_zhonghui',540,3.8,'doubt',-1,{arm:.5}]],(u,t)=>{cnQ5(360,420,1,.6)},'Xúi Hội phản Tư Mã Chiêu');
D19('cnLetter95','roomC',[['cn_jiangwei',360,3.8,'sad',1,{sit:true,arm:.7}]],(u,t)=>{cnDesk11(100,1010,520);cnBook6(360,990,220,60,'#e9dcb4',true);cnLines(270,935,180,45,4,u,'rgba(60,40,20,.5)')},'Xin bệ hạ nhẫn nhục vài ngày');
D19('cnRiot95','night',[['cn_zhonghui',210,3.6,'fear',1,{arm:.9}]],(u,t)=>{for(let i=0;i<5;i++)fig(400+i*55,1190+(i%2)*40,2.3,{cos:'cn_wei',emo:'anger',tt:t+i,face:-1,arm:1,item:'spear'});cnTorch6(380,985,t,1.2);cnTorch6(600,985,t+1,1.2)},'Quân Ngụy nổi loạn',(u,t)=>Bang19(210,690,1.4,u));
D19('cnGall95','room',[['cn_jiangwei',200,3.7,'neutral',1,{arm:.4}]],(u,t)=>{cnDou14(520,1090,1.6,'#c9a050');cnQ5(520,780,.8,.6)},'Mật to như cái đấu?');
D19('cnNovel95','night',[['cn_jiangwei',360,4.3,'sad',1,{arm:.4}]],(u,t)=>{cnStars6(t,40);glow(360,900,200,'255,230,160',.2)},'Tiểu thuyết kể cảnh ngửa mặt than trời');
