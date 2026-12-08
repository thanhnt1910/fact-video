// ---------- Short 96 đến 100 ----------
const Lamp23=(x,y,s,t,k)=>{g.fillStyle='#8a6a3a';g.fillRect(x-8*s,y,16*s,16*s);g.fillStyle=`rgba(255,${200+30*Math.sin(t*5+k)},110,.95)`;g.beginPath();g.ellipse(x,y-8*s,5*s,10*s,0,0,7);g.fill();glow(x,y-8*s,40*s,'255,210,110',.45)};
const Map23=(cols,t)=>{g.fillStyle='rgba(235,220,170,.9)';g.fillRect(60,560,600,420);g.strokeStyle='rgba(80,60,30,.7)';g.lineWidth=4;g.strokeRect(60,560,600,420);for(const [x,y,w,h,c] of cols){g.fillStyle=c;g.fillRect(x,y,w,h)}};
// 96
STD19(96,'cn_zhouyu','cn_jiangan','room');
D19('cnHook96','roomL',[['cn_jiangan',200,3.6,'smirk',1,{y:1200,arm:.9}],['cn_zhouyu',560,3.7,'smile',-1,{sit:true,arm:.4}]],(u,t)=>{cnBook6(360,1000,200,60,'#e9dcb4',true);cnQ5(200,780,.8,.6)},'Trộm thư giả?');
D19('cnVisit96','day',[['cn_jiangan',200,3.7,'smile',1,{arm:.6}],['cn_zhouyu',540,3.9,'smile',-1,{talk:1,arm:.8}]],(u,t)=>{cnBoat7(110,1090,.6,t,0)},'Thăm bạn học cũ');
D19('cnTour96','dayM',[['cn_zhouyu',200,3.8,'smile',1,{talk:1,arm:.9}],['cn_jiangan',540,3.6,'fear',-1,{arm:.5}]],(u,t)=>{cnTent6(110,1040,.9);cnTent6(350,1050,.8);for(let i=0;i<4;i++)cnJar9&&cnJar9(430+i*55,1080,.8)},'Cho xem quân doanh, kho lương');
D19('cnFeast96','roomC',[['cn_zhouyu',200,3.9,'shout',1,{talk:1,arm:1}],['cn_jiangan',540,3.6,'fear',-1,{arm:.7}]],(u,t)=>{cnDesk11(100,1060,520);cnBowl11(300,1040,.7);cnBowl11(430,1040,.7);cnSweat11(540,870,t,1.3)},'Tô Tần sống lại cũng khó lay chuyển');
D19('cnReturn96','dusk',[['cn_jiangan',200,3.6,'sad',1,{talk:1,arm:.6}],['cn_caocao',540,3.8,'doubt',-1,{arm:.4}]],null,'Khí độ cao nhã, khó lung lạc');
D19('cnNovel96','roomL',[['cn_caocao',200,3.9,'anger',1,{talk:1,arm:1}],['cn_wei',470,3,'fear',-1,{y:1230}],['cn_wei',610,3,'fear',-1,{y:1230}]],null,'Tiểu thuyết kể thư giả',(u,t)=>Bang19(200,690,1.5,u));
// 97
STD19(97,'cn_wangjun','cn_sunhao','dayM');
D19('cnHook97','dayM',[['cn_wangjun',200,3.8,'smirk',1,{talk:1,arm:.8}]],(u,t)=>{g.fillStyle='rgba(70,130,190,.8)';g.fillRect(0,1000,W,240);cnChain7(300,1000,720,1000,10,t);cnFire6(560,980,1.2,t)},'Xích sắt chặn sông');
D19('cnShip97','day',[['cn_wangjun',360,2.2,'smile',1,{y:1060,arm:.6}]],(u,t)=>{g.fillStyle='rgba(70,130,190,.8)';g.fillRect(0,1060,W,220);g.fillStyle='#6a4a2a';g.fillRect(60,980,600,90);g.fillStyle='#8a6a3a';g.fillRect(120,880,480,100);g.fillRect(220,800,280,80);for(let i=0;i<6;i++)fig(130+i*80,880,1.2,{cos:'cn_wei',emo:'neutral',tt:t+i,face:1,y:880})},'Thuyền lầu chở hai nghìn người');
D19('cnChain97','dayM',[],(u,t)=>{g.fillStyle='rgba(70,130,190,.85)';g.fillRect(0,960,W,320);cnChain7(0,980,720,980,12,t);for(let i=0;i<6;i++){g.fillStyle='#2a2a2e';g.fillRect(60+i*110,1000,14,200)}},'Xích sắt và cọc ngầm');
D19('cnRaft97','day',[],(u,t)=>{g.fillStyle='rgba(70,130,190,.85)';g.fillRect(0,980,W,300);for(let i=0;i<3;i++){const x=lerp(40,200,u)+i*220;g.fillStyle='#8a6a3a';g.fillRect(x-70,1050,140,30);fig(x,1050,2,{cos:'cn_wei',emo:'neutral',tt:t+i,face:1,y:1050})}},'Bè người rơm trôi trước');
D19('cnTorch97','dusk',[['cn_wangjun',200,3.6,'shout',1,{arm:1,talk:1}]],(u,t)=>{g.fillStyle='rgba(70,130,190,.85)';g.fillRect(0,1060,W,220);g.save();g.translate(520,1000);g.rotate(-.5);g.fillStyle='#6a4a2a';g.fillRect(-12,-300,24,300);g.restore();cnFire6(430,760,1.9,t);cnSmoke6(430,640,t,10)},'Đuốc dài mười trượng tẩm dầu');
D19('cnMelt97','night',[],(u,t)=>{g.fillStyle='rgba(30,50,90,.9)';g.fillRect(0,960,W,320);for(let i=0;i<10;i++){g.fillStyle=`rgba(255,${120+i*8},40,${.9-.05*i})`;g.fillRect(i*74,968+Math.sin(t*3+i)*3,60,14)}cnFire6(360,960,1.2,t);cnSparkle18(360,940,t)},'Xích chảy đứt');
D19('cnSail97','dusk',[['cn_wangjun',360,3.6,'smile',1,{arm:.7}]],(u,t)=>{for(let i=0;i<3;i++)cnBoat7(lerp(40,520,u)+i*60,1230,.5,t+i,1);cnBanner(580,880,1.4,'#2a3a5a',t)},'Xuôi dòng xuống Kiến Nghiệp');
// 98
STD19(98,'cn_sunhao','cn_wangjun','duskM');
D19('cnHook98','dayM',[['cn_sunhao',220,3.8,'sad',1,{arm:.3}]],(u,t)=>{Coffin21&&Coffin21(520,1190,1.7)},'Tự trói, khiêng quan tài');
D19('cnArmy98','dayM',[],(u,t)=>{for(let i=0;i<4;i++)cnBoat7(80+i*170,1080,.7,t+i,1);cnBanner(600,860,1.5,'#2a3a5a',t)},'Quân Tấn đến Kiến Nghiệp');
D19('cnYield98','day',[['cn_sunhao',300,3.9,'sad',1,{walk:1,phase:0,arm:.3}],['cn_wangjun',590,3.8,'neutral',-1,{arm:.5}]],(u,t)=>{},'Tôn Hạo hàng');
D19('cnBurn98','day',[['cn_wangjun',200,3.9,'smile',1,{arm:.8}],['cn_sunhao',540,3.7,'fear',-1,{arm:.5}]],(u,t)=>{cnFire6(380,1100,1.3,t);cnSmoke6(380,940,t,10)},'Cởi trói, đốt quan tài');
D19('cnThrone98','roomL',[['cn_simazhao',200,3.9,'smile',1,{talk:1,arm:.8}],['cn_sunhao',540,3.7,'smirk',-1,{talk:1,arm:.7}]],(u,t)=>{g.fillStyle='#5a3a22';g.fillRect(330,1080,70,90);g.fillRect(380,1030,20,60)},'Ghế đặt chờ ngươi lâu rồi');
D19('cnQuiz98','room',[['cn_jiachong',200,3.9,'smirk',1,{talk:1,arm:.8}],['cn_sunhao',540,3.8,'anger',-1,{talk:1,arm:.8}]],(u,t)=>cnQ5(360,420,1.1,.7),'Hình phạt gì vậy?');
D19('cnSilent98','roomC',[['cn_jiachong',360,4,'fear',1,{arm:.9}]],(u,t)=>{cnSweat11(360,860,t,1.5);for(let i=0;i<3;i++){g.fillStyle='rgba(255,255,255,.8)';g.font='bold 40px sans-serif';g.fillText('...',150+i*10,560-i*50)}},'Nghẹn lời');
// 99
STD19(99,'cn_zhuge','cn_weiyan','night');
D19('cnHook99','night',[['cn_zhuge',200,3.9,'sad',1,{arm:.6}],['cn_weiyan',570,3.6,'shout',-1,{arm:1}]],(u,t)=>{const p=[[300,860],[360,800],[430,780],[500,820],[480,900],[420,930],[360,960]];p.forEach(([x,y],i)=>Lamp23(x,y,1.2,t,i))},'Bảy ngọn đèn kéo dài mạng');
D19('cnCamp99','dusk',[['cn_zhuge',200,3.7,'think',1,{arm:.5}]],(u,t)=>{cnTent6(430,1040,1.2);cnTent6(580,1050,1);cnBanner(620,860,1.3,'#2a8a4a',t)},'Ngũ Trượng Nguyên');
D19('cnIll99','roomC',[['cn_zhuge',360,3.8,'sad',1,{sit:true,arm:.4}]],(u,t)=>{g.fillStyle='#5a3a2a';g.fillRect(60,1060,420,50);cnSweat11(360,880,t,1)},'Bệnh nặng');
D19('cnWill99','roomL',[['cn_zhuge',200,3.7,'sad',1,{talk:1,arm:.7}],['cn_yangyi',540,3.6,'sad',-1,{arm:.5}]],(u,t)=>{cnBook6(360,1000,200,60,'#e9dcb4',true)},'Dặn rút quân, chôn giản dị');
D19('cnRetreat99','dusk',[],(u,t)=>{for(let i=0;i<5;i++)fig(lerp(-60,320,u)+i*80,1200+(i%2)*40,2.2,{cos:'cn_shu',emo:'sad',tt:t+i,face:1,walk:1,phase:t*4+i});cnBanner(560,880,1.3,'#2a8a4a',t)},'Quân Thục lặng lẽ lui');
D19('cnYan99','dayM',[['cn_weiyan',250,3.9,'anger',1,{talk:1,arm:1}],['cn_wei',590,3,'neutral',-1,{y:1230,item:'spear'}]],null,'Ngụy Diên không theo');
D19('cnLamps99','night',[['cn_zhuge',200,3.8,'think',1,{arm:.4}]],(u,t)=>{const p=[[300,860],[360,800],[430,780],[500,820],[480,900],[420,930],[360,960]];p.forEach(([x,y],i)=>Lamp23(x,y,1.2,t,i));g.fillStyle='rgba(255,255,255,.9)';g.font='bold 34px sans-serif';g.textAlign='center';g.fillText('thêm mười hai năm?',360,560);g.textAlign='left'});
// 100
STD19(100,'cn_simayi','cn_caocao','day');
D19('cnHook100','roomL',[],(u,t)=>{g.fillStyle='#e9dcb4';g.fillRect(100,700,520,420);g.strokeStyle='#5a3a22';g.lineWidth=8;g.strokeRect(100,700,520,420);g.fillStyle='#3a2a18';g.textAlign='center';g.font='bold 54px sans-serif';g.fillText('HỢP LÂU ẮT PHÂN',360,860);g.fillText('PHÂN LÂU ẮT HỢP',360,960);g.textAlign='left';glow(360,900,320,'255,220,140',.2)},'Mở đầu và kết của Tam quốc diễn nghĩa');
D19('cnHan100','duskM',[['cn_xiandi',360,3.8,'sad',1,{arm:.4}]],(u,t)=>{cnBanner(110,880,1.5,'#d8b040',t);cnBanner(610,880,1.5,'#d8b040',t+1)},'Nhà Hán mất');
D19('cnThree100','day',[],(u,t)=>{Map23([[80,600,200,160,'rgba(60,100,200,.75)'],[360,600,240,160,'rgba(70,170,90,.75)'],[360,800,260,140,'rgba(200,70,70,.75)'],[80,800,240,140,'rgba(60,100,200,.75)']],t);g.fillStyle='#fff';g.font='bold 40px sans-serif';g.textAlign='center';g.fillText('NGỤY',180,700);g.fillText('THỤC',480,700);g.fillText('NGÔ',490,880);g.textAlign='left'});
D19('cnShu100','dusk',[['cn_liushan',360,3.6,'sad',1,{arm:.4}]],(u,t)=>{cnBanner(110,880,1.5,'#2a8a4a',t,true);cnBanner(610,880,1.5,'#6a1a1a',t+1)},'Ngụy diệt Thục');
D19('cnJin100','roomL',[['cn_simazhao',360,4.1,'smirk',1,{arm:.6}]],(u,t)=>{cnBanner(110,880,1.5,'#6a1a1a',t);cnBanner(610,880,1.5,'#2a3a5a',t+1)},'Nhà Tấn');
D19('cnUnify100','day',[],(u,t)=>{Map23([[80,600,540,340,'rgba(220,180,70,.8)']],t);g.fillStyle='#fff';g.font='bold 60px sans-serif';g.textAlign='center';g.fillText('TẤN',360,800);g.textAlign='left'});
D19('cnSima100','room',[['cn_simayi',200,3.9,'smirk',1,{arm:.5}],['cn_simazhao',540,3.8,'smirk',-1,{arm:.4}]],null,'Họ Tư Mã, bề tôi của Ngụy');
D19('cnFall100','night',[],(u,t)=>{cnFire6(150,1060,1.7,t);cnFire6(360,1040,1.5,t+1);cnFire6(580,1060,1.7,t+2);cnSmoke6(360,860,t,12);cnBanner(360,860,1.4,'#2a3a5a',t,true)},'Loạn Bát vương, Tây Tấn mất');
D19('cnThanks100','roomL',[['cn_liubei',90,2.5,'smile',1,{y:1250,arm:.9}],['cn_guanyu',190,2.5,'smile',1,{y:1255,arm:.9}],['cn_zhangfei',290,2.5,'laugh',1,{y:1250,arm:.9}],['cn_zhuge',390,2.5,'smile',1,{y:1255,arm:.9}],['cn_caocao',490,2.5,'smirk',-1,{y:1250,arm:.9}],['cn_sunquan',590,2.5,'smile',-1,{y:1255,arm:.9}],['cn_zhaoyun',150,2.4,'smile',1,{y:1330,arm:.9}],['cn_zhouyu',560,2.4,'smile',-1,{y:1330,arm:.9}]],(u,t)=>{for(let i=0;i<10;i++)cnSparkle18(80+i*62,820-((i*37)%60),t+i*.2);g.fillStyle='#fff';g.textAlign='center';g.font='bold 66px sans-serif';g.fillText('CẢM ƠN',360,560);g.font='bold 44px sans-serif';g.fillText('một trăm tập Tam Quốc',360,630);g.textAlign='left'});

window._tick0=cnTick11;cnTick11=function(...a){if(window.VE!==undefined)return;return window._tick0(...a)};
window.MK=function(sc,tm){const p=sc.p;if(!p)return;const lt=tm-sc.a;if(p.mkw){const l2=tm-p.mkw[0];if(l2>=0&&l2<2.8)cnMark19(!!p.mkw[1],l2,Math.min(1,(2.8-l2)*3))}if(p.vm!==undefined)cnMark19(!!p.vm,lt)};
