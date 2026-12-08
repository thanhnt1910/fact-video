// ---------- Short 66 đến 70 (Trương Phi mất Hạ Bì, Tam cố, chém án, Điển Vi, Hạ Hầu Đôn) ----------
Object.assign(COS,{
 cn_dianwei:{body:'armor',main:'#4a3a2a',trim:'#c9a13a',sash:'#2a2018',skin:'#c89870',head:'cnhelm',hat:'#6a6e78',hat2:'#4a3a2a',hair:'#14100c',hairS:'short',beard:'thin',legs:'#2a2018',w:1.5},
 cn_zhoutai:{body:'armor',main:'#8a2a2a',trim:'#d8b040',sash:'#3a1818',skin:'#c0906a',head:'cnhelm',hat:'#6a6e78',hat2:'#8a2a2a',hair:'#14100c',hairS:'short',beard:'thin',legs:'#3a1818',w:1.3},
 cn_simazhao:{body:'robe',main:'#4a2a5a',trim:'#c9a13a',sash:'#2a1838',skin:'#d8b48c',head:'cnguan',hat:'#22222a',hat2:'#c9a13a',hair:'#14100c',hairS:'short',beard:'thin',w:1.2},
 cn_zhangxiu:{body:'armor',main:'#3a5a4a',trim:'#c9a13a',sash:'#1a2a20',skin:'#d0a67e',head:'cnhelm',hat:'#6a6e78',hat2:'#3a5a4a',hair:'#14100c',hairS:'short',legs:'#1a2a20',w:1.2}
});
Object.assign(COS.cn_xiahoudun||(COS.cn_xiahoudun={}),{patch:true});
function cnVerd17(cos,bg,u,t,cos2){bg(u,t);fig(cos2?210:360,1190,3.7,{cos:cos,emo:'smile',tt:t,face:1,arm:.5});if(cos2)fig(520,1190,3.5,{cos:cos2,emo:'neutral',tt:t,face:-1,arm:.4});cnTick11(150,430,1.5,true,Math.min(1,u*4));cnTick11(570,430,1.5,false,Math.min(1,Math.max(0,u*4-1)));vignette(.4)}
function cnAskB17(cos,bg,u,t,cos2){bg(u,t);fig(cos2?190:360,1190,3.6,{cos:cos,emo:'doubt',tt:t,face:1,arm:.5});if(cos2)fig(540,1190,3.5,{cos:cos2,emo:'doubt',tt:t,face:-1,arm:.5});cnQ5(360,260,1,.6+.3*Math.sin(t*2));vignette(.45)}
const cnBgDay17=(u,t)=>{cnSky('day',t);cnGround(1060,'day')};
const cnBgDusk17=(u,t)=>{cnSky('dusk',t);cnGround(1060,'dusk')};
const cnBgRoom17=(u,t)=>{cnRoom(t);cnLantern(360,380,1.2,t)};
const cnBgNight17=(u,t)=>{cnNight11(t,40);cnGround(1100,'night')};
function cnJug17(x,y,s){g.fillStyle='#7a5a30';g.beginPath();g.ellipse(x,y,30*s,38*s,0,0,7);g.fill();g.fillStyle='#4a3018';g.fillRect(x-14*s,y-48*s,28*s,12*s)}

// ===== Tập 66: Trương Phi mất Hạ Bì =====
SCENES.cnDrunk66=(u,t,P={})=>{cnRoom(t);cnLantern(360,380,1.2,t);cnJug17(130,1230,1.5);cnJug17(600,1240,1.2);fig(330,1190,4.1,{cos:'cn_zhangfei',emo:'laugh',tt:t,face:1,arm:.8+.2*Math.sin(t*5)});for(let i=0;i<3;i++){const a=(t*.6+i/3)%1;g.fillStyle=`rgba(255,200,120,${.7*(1-a)})`;g.font='bold 40px sans-serif';g.fillText('~',420+i*40,800-a*100)}cnBang11(330,720,1,.6);vignette(.45)};
SCENES.cnAsk66=qScene11('cn_zhangfei','room','cn_lubu','smirk');
SCENES.cnBook66=bookScene11('cn_zhangfei','#e9dcb4');
SCENES.cnGuard66=(u,t,P={})=>{cnSky('day',t);cnWall6(560,t);cnGround(1100,'day');cnBanner(120,880,1.5,'#3a7a3a',t);const x=lerp(250,720,ease(u));ruHorseRider(x,1160,1.5,t*7,1,'cn_liubei','#8a5a2a');fig(150,1210,3.7,{cos:'cn_zhangfei',emo:'smirk',tt:t,face:1,arm:.7});vignette(.4)};
SCENES.cnQuarrel66=(u,t,P={})=>{cnSky('dusk',t);cnGround(1060,'dusk');fig(190,1190,4,{cos:'cn_zhangfei',emo:'anger',tt:t,face:1,talk:1,arm:1});fig(540,1190,3.6,{cos:'cn_leibo',emo:'fear',tt:t,face:-1,arm:.8});cnBang11(190,740,1.5,.9);cnSweat11(540,860,t,1.3);vignette(.45)};
SCENES.cnInvite66=(u,t,P={})=>{cnSky('night',t);cnWall6(700,t);cnGround(1100,'night');const x=lerp(120,560,ease(u));fig(x,1220,3,{cos:'cn_wei',emo:'neutral',tt:t,face:1,walk:1,phase:t*6});g.fillStyle='#e9dcb4';g.fillRect(x+20,1020,40,28);fig(620,1200,3.5,{cos:'cn_lubu',emo:'smirk',tt:t,face:-1,arm:.4});glow(620,900,200,'255,200,120',.15);vignette(.55)};
SCENES.cnGate66=(u,t,P={})=>{cnSky('dawn',t);cnGround(1100,'dawn');cnGate13(360,1100,2.2,u>.3);fig(130,1230,2.6,{cos:'cn_wei',emo:'smirk',tt:t,face:1,arm:.9});ruHorseRider(lerp(100,500,ease(u)),1200,1.6,t*8,1,'cn_lubu','#7a1a1a');cnFire6(600,1000,1.4,t);vignette(.45)};
SCENES.cnCapture66=(u,t,P={})=>{cnSky('dusk',t);cnGround(1100,'dusk');cnFire6(120,1000,2,t);cnFire6(600,1010,1.6,t);cnSmoke6(360,600,t);for(let i=0;i<3;i++)fig(240+i*80,1250,2,{cos:i==0?'cn_lady':'cn_boy',emo:'fear',tt:t+i,face:-1,arm:1});fig(560,1190,3.6,{cos:'cn_lubu',emo:'smirk',tt:t,face:-1,arm:.6});const x=lerp(100,-80,ease(u));fig(x+200,1200,3.4,{cos:'cn_zhangfei',emo:'sad',tt:t,face:-1,walk:1,phase:t*7});vignette(.5)};
SCENES.cnNovel66=(u,t,P={})=>{cnRoom(t);cnLantern(360,380,1.2,t);cnJug17(560,1240,1.8);fig(250,1190,4,{cos:'cn_zhangfei',emo:'laugh',tt:t,face:1,arm:.8});cnTick11(360,520,1.3,false,Math.min(1,u*3));vignette(.45)};
SCENES.cnVerdict66=(u,t,P={})=>cnVerd17('cn_zhangfei',cnBgDusk17,u,t,'cn_leibo');
SCENES.cnAsk66b=(u,t,P={})=>cnAskB17('cn_zhangfei',cnBgRoom17,u,t,'cn_lubu');

// ===== Tập 67: Tam cố thảo lư =====
SCENES.cnHut67=(u,t,P={})=>{cnSky('day',t);cnMtn6(700,'#7a8a7a',100,4,t);cnGround(1060,'day');g.fillStyle='#8a6a3a';g.fillRect(430,880,220,170);g.fillStyle='#b8985a';g.beginPath();g.moveTo(410,880);g.lineTo(540,790);g.lineTo(670,880);g.fill();fig(200,1190,3.9,{cos:'cn_liubei',emo:'smile',tt:t,face:1,arm:.5});fig(80,1250,2.3,{cos:'cn_guanyu',emo:'doubt',tt:t,face:1});vignette(.4)};
SCENES.cnAsk67=qScene11('cn_liubei','day','cn_zhuge','smile');
SCENES.cnBook67=bookScene11('cn_zhuge','#e9dcb4');
SCENES.cnXu67=(u,t,P={})=>{cnRoom(t);cnPillars();fig(190,1190,3.7,{cos:'cn_xushu',emo:'smile',tt:t,face:1,talk:1,arm:.9});fig(540,1190,3.7,{cos:'cn_liubei',emo:'think',tt:t,face:-1,arm:.5});g.fillStyle='rgba(255,255,255,.8)';g.font='bold 34px sans-serif';g.textAlign='center';g.fillText('Khuất giá đến thăm',360,520);g.textAlign='left';vignette(.45)};
SCENES.cnThree67=(u,t,P={})=>{cnSky('day',t);cnMtn6(660,'#7a8a7a',110,3,t);cnGround(1060,'day');for(let i=0;i<3;i++){const a=cl(i*.28,i*.28+.3,u);g.save();g.globalAlpha=Math.max(.15,a);ruHorseRider(120+i*220,1150,1.1,t*6+i,1,'cn_liubei','#8a5a2a');g.restore();g.fillStyle='rgba(255,255,255,.9)';g.font='bold 80px sans-serif';g.textAlign='center';g.fillText(['1','2','3'][i],120+i*220,620);g.textAlign='left'}vignette(.4)};
SCENES.cnTalk67=(u,t,P={})=>{cnRoom(t);cnPillars();cnCandle(110,860,t);fig(190,1190,3.7,{cos:'cn_liubei',emo:'smile',tt:t,face:1,arm:.6});fig(540,1190,3.8,{cos:'cn_zhuge',emo:'think',tt:t,face:-1,talk:1,arm:.8});glow(360,900,260,'255,220,140',.18);vignette(.45)};
SCENES.cnMap67=(u,t,P={})=>{cnRoom(t);cnLantern(360,380,1.2,t);g.fillStyle='#d8c898';g.fillRect(110,520,500,420);g.fillStyle='rgba(60,40,20,.5)';g.font='bold 36px sans-serif';g.textAlign='center';g.fillText('Kinh Châu',260,700);g.fillText('Ích Châu',200,860);g.fillText('Đông Ngô',500,760);g.fillText('Tào',380,580);g.textAlign='left';g.strokeStyle='#b03030';g.lineWidth=7;g.setLineDash([16,10]);g.beginPath();g.moveTo(380,600);g.lineTo(260,690);g.lineTo(200,850);g.stroke();g.setLineDash([]);fig(120,1240,2.4,{cos:'cn_zhuge',emo:'smile',tt:t,face:1,talk:1,arm:.9});vignette(.45)};
SCENES.cnFish67=(u,t,P={})=>{cnSky('day',t);cnWater(920,'day',t);cnGround(1130,'day');g.fillStyle='#e87a30';g.beginPath();g.ellipse(360+Math.sin(t*2)*40,1000+Math.sin(t*3)*12,50,24,0,0,7);g.fill();g.beginPath();g.moveTo(310+Math.sin(t*2)*40,1000);g.lineTo(270+Math.sin(t*2)*40,975);g.lineTo(270+Math.sin(t*2)*40,1025);g.fill();fig(130,1230,2.6,{cos:'cn_guanyu',emo:'doubt',tt:t,face:1});fig(590,1230,2.7,{cos:'cn_zhangfei',emo:'anger',tt:t,face:-1,arm:.7});vignette(.4)};
SCENES.cnMemorial67=(u,t,P={})=>{cnRoom(t);cnCandle(110,860,t);cnCandle(610,860,t);cnDesk11(100,1000,520);g.fillStyle='#e9dcb4';g.fillRect(250,950,220,50);cnLines(270,960,180,30,3,u,'rgba(60,40,20,.5)');fig(360,1190,3.8,{cos:'cn_zhuge',sit:true,emo:'sad',tt:t,face:1,arm:.6});vignette(.5)};
SCENES.cnWei67=(u,t,P={})=>{cnSky('day',t);cnMtn6(700,'#7a8a7a',100,3,t);cnGround(1060,'day');const x=lerp(80,420,ease(u));fig(x,1190,3.6,{cos:'cn_zhuge',emo:'smile',tt:t,face:1,walk:1,phase:t*6});fig(560,1190,3.5,{cos:'cn_liubei',emo:'doubt',tt:t,face:-1,arm:.4});cnQ5(560,780,.7,.6+.3*Math.sin(t*2));vignette(.4)};
SCENES.cnNovel67=(u,t,P={})=>{cnSky('dusk',t);cnGround(1060,'dusk');for(let i=0;i<80;i++){const x=(i*61+t*30)%W,y=(i*83+t*120)%H;g.fillStyle='rgba(255,255,255,.8)';g.beginPath();g.arc(x,y,3,0,7);g.fill()}fig(190,1190,3.8,{cos:'cn_zhangfei',emo:'anger',tt:t,face:1,arm:1});cnTorch6(300,1100,t);fig(540,1190,3.5,{cos:'cn_liubei',emo:'fear',tt:t,face:-1,arm:.8});cnTick11(360,520,1.3,false,Math.min(1,u*3));vignette(.45)};
SCENES.cnVerdict67=(u,t,P={})=>cnVerd17('cn_liubei',cnBgDay17,u,t,'cn_zhuge');
SCENES.cnAsk67b=(u,t,P={})=>cnAskB17('cn_liubei',cnBgDay17,u,t,'cn_zhuge');

// ===== Tập 68: Tôn Quyền chém án =====
SCENES.cnChop68=(u,t,P={})=>{cnRoom(t);cnPillars();g.fillStyle='#5a3a2a';g.fillRect(250,1080,220,30);g.fillRect(260,1110,14,100);g.fillRect(446,1110,14,100);const k=Math.sin(Math.min(1,u*3)*Math.PI);cnSword15(180,1000,-1+k*1.4,160,1.7);fig(180,1190,3.9,{cos:'cn_sunquan',emo:'anger',tt:t,face:1,arm:.9});for(let i=0;i<4;i++)fig(450+i*70,1260,1.8,{cos:i%2?'cn_chen':'cn_wei',emo:'fear',tt:t+i,face:-1,arm:.8});cnBang11(300,880,1.3,Math.min(1,u*3));vignette(.45)};
SCENES.cnAsk68=qScene11('cn_sunquan','room','cn_zhouyu','doubt');
SCENES.cnBook68=bookScene11('cn_sunquan','#e9dcb4');
SCENES.cnNote68=(u,t,P={})=>{cnRoom(t);cnLantern(360,380,1.2,t);cnBook6(360,980,240,160,'#e9dcb4',true);cnLines(260,930,200,90,5,u,'rgba(60,40,20,.5)');g.fillStyle='rgba(255,255,255,.85)';g.font='bold 36px sans-serif';g.textAlign='center';g.fillText('chú thích',360,620);g.textAlign='left';fig(130,1230,2.6,{cos:'cn_pei',emo:'think',tt:t,face:1});vignette(.45)};
SCENES.cnMain68=(u,t,P={})=>{cnRoom(t);cnPillars();fig(190,1190,3.8,{cos:'cn_sunquan',emo:'anger',tt:t,face:1,talk:1,arm:.9});fig(540,1190,3.6,{cos:'cn_zhouyu',emo:'smile',tt:t,face:-1,arm:.5});g.fillStyle='rgba(255,255,255,.8)';g.font='bold 34px sans-serif';g.textAlign='center';g.fillText('Lão giặc muốn phế Hán',360,520);g.textAlign='left';vignette(.45)};
SCENES.cnLusu68=(u,t,P={})=>{cnSky('dusk',t);cnGround(1060,'dusk');cnPillars();const x=lerp(540,330,ease(u));fig(180,1190,3.8,{cos:'cn_sunquan',emo:'sad',tt:t,face:1,arm:.4});fig(x,1190,3.7,{cos:'cn_lusu',emo:'think',tt:t,face:-1,walk:1,phase:t*6,talk:1});vignette(.4)};
SCENES.cnSigh68=(u,t,P={})=>{cnRoom(t);cnPillars();fig(360,1190,4.2,{cos:'cn_sunquan',emo:'smile',tt:t,face:1,arm:.5});for(let i=0;i<3;i++){const a=(t*.5+i/3)%1;g.fillStyle=`rgba(220,220,230,${.5*(1-a)})`;g.beginPath();g.arc(450+a*50,760-a*100,18+a*26,0,7);g.fill()}cnHeart12(360,520,.6,'rgba(220,70,90,.85)');vignette(.45)};
SCENES.cnNovel68=(u,t,P={})=>{cnRoom(t);cnPillars();fig(160,1190,3.7,{cos:'cn_sunquan',emo:'anger',tt:t,face:1,arm:.95});cnSword15(250,1000,-.6,150,1.6);fig(540,1190,3.6,{cos:'cn_zhouyu',emo:'smirk',tt:t,face:-1,talk:1,arm:.7});cnTick11(360,520,1.2,false,Math.min(1,u*3));vignette(.45)};
SCENES.cnVerdict68=(u,t,P={})=>cnVerd17('cn_sunquan',cnBgRoom17,u,t,'cn_lusu');
SCENES.cnAsk68b=(u,t,P={})=>cnAskB17('cn_sunquan',cnBgRoom17,u,t,'cn_zhouyu');

// ===== Tập 69: Điển Vi chặn cửa =====
SCENES.cnGuard69=(u,t,P={})=>{cnSky('night',t);cnTent6(150,1000,1.3);cnGround(1100,'night');cnFire6(600,1030,1.4,t);fig(380,1190,4.3,{cos:'cn_dianwei',emo:'anger',tt:t,face:1,arm:.9,item:'spear'});glow(380,800,260,'255,180,100',.22);vignette(.55)};
SCENES.cnAsk69=qScene11('cn_dianwei','night','cn_caocao','fear');
SCENES.cnBook69=bookScene11('cn_dianwei','#e9dcb4');
SCENES.cnBetray69=(u,t,P={})=>{cnSky('night',t);cnGround(1100,'night');cnTent6(200,1000,1.4);cnFire6(120,1040,2,t);cnFire6(560,1030,2.2,t);cnSmoke6(360,560,t);for(let i=0;i<5;i++)fig(640-i*70,1230+(i%2)*20,2.3,{cos:i==0?'cn_zhangxiu':'cn_wei',emo:'anger',tt:t+i,face:-1,arm:.9,item:'spear'});cnBang11(560,720,1.4,.9);glow(360,900,400,'255,130,50',.3);vignette(.55)};
SCENES.cnDoor69=(u,t,P={})=>{cnSky('night',t);cnGround(1100,'night');cnTent6(150,1000,1.2);ruHorseRider(lerp(300,-80,ease(u)),1160,1.5,t*9,-1,'cn_caocao','#3a2a22');fig(480,1190,4.3,{cos:'cn_dianwei',emo:'anger',tt:t,face:-1,arm:1,item:'spear'});for(let i=0;i<3;i++)fig(680+i*40,1250,2,{cos:'cn_zhangxiu',emo:'anger',tt:t+i,face:-1,arm:.9});cnDust(260,1190,t,6,1.2);vignette(.55)};
SCENES.cnFight69=(u,t,P={})=>{cnSky('night',t);cnGround(1100,'night');cnFire6(100,1040,1.8,t);fig(300,1190,4.3,{cos:'cn_dianwei',emo:'shout',tt:t,face:1,arm:.95,talk:1});for(let i=0;i<4;i++){const a=(t*3+i)%1;fig(560+i*50+Math.sin(t*5+i)*8,1230+(i%2)*20,2,{cos:'cn_zhangxiu',emo:'anger',tt:t+i,face:-1,arm:.9,item:'spear'});cnArrow(470+i*40,1000-i*10,3.1,70,1.2,'#ccc')}cnBang11(380,800,1.5,.9);vignette(.55)};
SCENES.cnGlare69=(u,t,P={})=>{cnSky('night',t);cnGround(1100,'night');const k=ease(Math.min(1,u*1.6));fig(360,1190+k*60,4.4,{cos:'cn_dianwei',emo:'anger',tt:t,face:1,talk:1,arm:1-k*.4});for(let i=0;i<5;i++)cnArrow(300+i*30,980,-.4+i*.1,90,1.4,'#ddd');cnBang11(360,760,1.5,.9);vignette(.6)};
SCENES.cnCry69=(u,t,P={})=>{cnSky('dusk',t);cnGround(1060,'dusk');g.fillStyle='#6a5a4a';g.fillRect(480,980,160,180);g.fillStyle='#8a7a6a';g.fillRect(470,960,180,26);fig(250,1190,4,{cos:'cn_caocao',emo:'sad',tt:t,face:1,arm:.6});for(let i=0;i<4;i++){const a=(t*.8+i/4)%1;g.fillStyle=`rgba(150,200,255,${.8*(1-a)})`;g.beginPath();g.ellipse(240+i*12,780+a*140,6,10,0,0,7);g.fill()}vignette(.5)};
SCENES.cnNovel69=(u,t,P={})=>{cnRoom(t);cnLantern(360,380,1.2,t);fig(360,1190,4,{cos:'cn_caocao',emo:'sad',tt:t,face:1,talk:1,arm:.8});g.fillStyle='rgba(255,255,255,.85)';g.font='bold 30px sans-serif';g.textAlign='center';g.fillText('Mất con, mất cháu không đau',360,470);g.fillText('bằng mất Điển Vi',360,510);g.textAlign='left';cnTick11(360,700,1.1,false,Math.min(1,u*3));vignette(.5)};
SCENES.cnVerdict69=(u,t,P={})=>cnVerd17('cn_dianwei',cnBgNight17,u,t,'cn_caocao');
SCENES.cnAsk69b=(u,t,P={})=>cnAskB17('cn_dianwei',cnBgNight17,u,t,'cn_caocao');

// ===== Tập 70: Hạ Hầu Đôn =====
SCENES.cnEye70=(u,t,P={})=>{cnSky('dusk',t);cnGround(1060,'dusk');fig(360,1190,4.3,{cos:'cn_xiahoudun',emo:'anger',tt:t,face:1,talk:1,arm:.9});cnArrow(560,830,2.9,90,1.5,'#ccc');cnSweat11(360,860,t,1.4);cnBang11(360,740,1.2,.8);g.fillStyle='rgba(255,255,255,.9)';g.font='bold 40px sans-serif';g.textAlign='center';g.fillText('Ợ ... món mắt?',360,500);g.textAlign='left';vignette(.45)};
SCENES.cnAsk70=qScene11('cn_xiahoudun','dusk','cn_lubu','fear');
SCENES.cnBlind70=(u,t,P={})=>{cnRoom(t);cnLantern(360,380,1.2,t);fig(360,1190,4.5,{cos:'cn_xiahoudun',emo:'sad',tt:t,face:1,arm:.4});cnTick11(150,430,1.2,true,Math.min(1,u*3));vignette(.45)};
SCENES.cnLvbu70=(u,t,P={})=>{cnSky('day',t);cnGround(1060,'day');cnDust(360,1180,t,8,1.4);fig(180,1190,3.8,{cos:'cn_xiahoudun',emo:'anger',tt:t,face:1,arm:1,item:'spear'});ruHorseRider(560,1150,1.6,t*8,-1,'cn_lubu','#7a1a1a');cnArrow(lerp(700,260,ease(u)),900,3.1,80,1.4,'#ccc');vignette(.4)};
SCENES.cnNick70=(u,t,P={})=>{cnSky('day',t);cnGround(1060,'day');for(let i=0;i<4;i++)fig(60+i*100,1250,2,{cos:'cn_wei',emo:'laugh',tt:t+i,face:1,arm:.6});fig(560,1200,3.5,{cos:'cn_xiahoudun',emo:'sad',tt:t,face:-1,arm:.3});g.fillStyle='rgba(255,255,255,.9)';g.font='bold 44px sans-serif';g.textAlign='center';g.fillText('Hạ Hầu mù!',300,520);g.textAlign='left';vignette(.4)};
SCENES.cnMirror70=(u,t,P={})=>{cnRoom(t);cnLantern(360,380,1.2,t);const k=cl(.3,1,u);cnMirror13(200,980,2,false,t);fig(420,1190,4,{cos:'cn_xiahoudun',emo:'anger',tt:t,face:-1,arm:.9});g.fillStyle='rgba(200,230,255,.8)';for(let i=0;i<6;i++){const a=k*(1+i*.3);g.fillRect(150+i*22*a,1100+i*14*a,8,8)}vignette(.45)};
SCENES.cnNovel70=(u,t,P={})=>{cnRoom(t);cnPillars();fig(360,1190,4,{cos:'cn_xiahoudun',emo:'shout',tt:t,face:1,talk:1,arm:.95});cnBowl11(560,1000,1);g.fillStyle='rgba(255,255,255,.85)';g.font='bold 32px sans-serif';g.textAlign='center';g.fillText('Tinh cha huyết mẹ',360,480);g.textAlign='left';cnTick11(360,700,1.1,false,Math.min(1,u*3));vignette(.5)};
SCENES.cnHostage70=(u,t,P={})=>{cnSky('dusk',t);cnGround(1060,'dusk');fig(160,1230,2.8,{cos:'cn_xiahoudun',emo:'fear',tt:t,face:1,arm:.7});fig(300,1190,3.3,{cos:'cn_lubu',emo:'smirk',tt:t,face:1,arm:.6});fig(560,1190,3.8,{cos:'cn_zhangliao',emo:'anger',tt:t,face:-1,arm:.95});cnBang11(560,740,1.3,.9);vignette(.45)};
SCENES.cnVerdict70=(u,t,P={})=>cnVerd17('cn_xiahoudun',cnBgDusk17,u,t);
SCENES.cnAsk70b=(u,t,P={})=>cnAskB17('cn_xiahoudun',cnBgRoom17,u,t);
