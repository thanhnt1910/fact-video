// ---------- Short 4 (Điêu Thuyền) và short 5 (Chu Du): cảnh riêng ----------
Object.assign(COS,{
 cn_wangyun:{body:'robe',main:'#4a3a6a',trim:'#c9a13a',sash:'#c9a13a',skin:'#d6aa7a',head:'cnguan',hat:'#2a2230',hat2:'#c9a13a',hair:'#bbb',hairS:'short',beard:'thin',w:1.04},
 cn_dongzhuo:{body:'robe',main:'#5a1a1e',trim:'#d8b040',sash:'#d8b040',skin:'#c99266',head:'cnguan',hat:'#2a1a1a',hat2:'#d8b040',hair:'#14100c',hairS:'short',beard:'full',w:1.5},
 cn_lubu:{body:'armor',main:'#2a3a5a',trim:'#d8b040',sash:'#b0262a',skin:'#d9b088',head:'cnhelm',hat:'#8a8e98',hat2:'#b0262a',hair:'#14100c',hairS:'short',legs:'#2a2a38',w:1.2},
 cn_maid:{body:'robe',main:'#c4586a',trim:'#f0d8a0',sash:'#f0d8a0',skin:'#e6c4a0',head:'none',hair:'#14100c',hairS:'long',w:.95},
 cn_zhouyu:{body:'robe',main:'#2a6a6a',trim:'#d8b040',sash:'#d8b040',skin:'#e0b88e',head:'lunjin',hat:'#1a2a2a',hair:'#14100c',hairS:'short',beard:'thin',w:1.08}
});
function cnLantern(x,y,s,t){g.strokeStyle='#4a3420';g.lineWidth=2;g.beginPath();g.moveTo(x,y-60*s);g.lineTo(x,y-30*s);g.stroke();g.fillStyle='#c9302a';g.beginPath();g.ellipse(x,y,22*s,28*s,0,0,7);g.fill();g.fillStyle='#d8b040';g.fillRect(x-14*s,y-30*s,28*s,6*s);g.fillRect(x-14*s,y+26*s,28*s,6*s);glow(x,y,120*s,'255,170,80',.4+.05*Math.sin(t*9+x))}
function cnPillars(){for(const x of[40,680]){g.fillStyle='#7a1a1e';g.fillRect(x-26,260,52,820);g.fillStyle='#d8b040';g.fillRect(x-30,250,60,18);g.fillRect(x-30,1070,60,16)}}
function cnSleeve(x,y,t,k,col){g.strokeStyle=col;g.lineWidth=14;g.lineCap='round';for(let i=0;i<2;i++){const s=i?1:-1,a=t*3+i*2;g.beginPath();g.moveTo(x,y);g.bezierCurveTo(x+s*80*k,y-60*k*Math.sin(a),x+s*140*k,y+40*k*Math.cos(a),x+s*190*k*Math.cos(a*.5),y-30*k*Math.sin(a*.7));g.stroke()}}
SCENES.cnYardD=(u,t,P={})=>{cnSky('night',t);g.fillStyle='#2a2018';g.fillRect(0,1000,W,280);g.fillStyle='#4a2a1e';g.beginPath();g.moveTo(0,420);g.lineTo(360,260);g.lineTo(720,420);g.lineTo(720,450);g.lineTo(0,450);g.closePath();g.fill();
 for(let i=0;i<5;i++)cnLantern(70+i*145,480+(i%2)*14,1,t);
 fig(110,1090,2.2,{cos:'cn_wangyun',emo:'smirk',tt:t,face:1,talk:0});
 fig(560,1090,2.4,{cos:'cn_dongzhuo',sit:true,emo:'smile',tt:t,face:-1});fig(650,1050,2,{cos:'cn_lubu',emo:'neutral',tt:t+1,face:-1});
 cnSleeve(340,1010,t,1,'rgba(240,200,210,.8)');fig(340,1100+Math.sin(t*3)*6,2.4,{cos:'cn_maid',emo:'smile',tt:t,face:1,arm:.5});
 for(let i=0;i<18;i++){const a=((t*.15+i/18)%1);g.fillStyle=`rgba(240,170,190,${.7*(1-a)})`;g.beginPath();g.ellipse((i*83+t*20)%W,300+a*800,5,3,t+i,0,7);g.fill()}vignette(.5)};
SCENES.cnLibD=(u,t,P={})=>{cnRoom(t);cnCandle(600,900,t);
 for(const x of[0,540]){g.fillStyle='#3a2616';g.fillRect(x,200,180,860);for(let r=0;r<6;r++){g.fillStyle='#2a1a0e';g.fillRect(x,260+r*130,180,10);for(let c=0;c<5;c++){g.fillStyle=['#8a6a3a','#6a4a2a','#a07a40'][(r+c)%3];g.fillRect(x+10+c*32,200+r*130+10,26,110)}}}
 const sh=ease(cl(0,.6,u));g.fillStyle='#e9dcb4';g.fillRect(210,200,300,300+sh*560);g.fillStyle='#8a6a3a';g.fillRect(200,190,320,16);cnLines(222,230,276,520*sh+100,6,cl(0,.8,u));
 const gl=.5+.5*Math.sin(t*3);g.fillStyle=`rgba(255,215,120,${.18+.1*gl})`;g.fillRect(222,560,276,170);g.strokeStyle='rgba(176,38,42,.8)';g.lineWidth=5;g.setLineDash([14,10]);g.strokeRect(222,560,276,170);g.setLineDash([]);vignette(.55)};
SCENES.cnGateD=(u,t,P={})=>{cnSky('night',t);g.fillStyle='#2a2018';g.fillRect(0,1000,W,280);g.fillStyle='#6a1a1e';g.fillRect(110,420,500,620);g.fillStyle='#4a1014';g.fillRect(354,420,12,620);for(let r=0;r<5;r++)for(let c=0;c<8;c++){g.fillStyle='#d8b040';g.beginPath();g.arc(140+c*58,470+r*110,7,0,7);g.fill()}
 g.fillStyle='#3a1a14';g.beginPath();g.moveTo(60,420);g.lineTo(360,270);g.lineTo(660,420);g.closePath();g.fill();cnLantern(90,640,1.1,t);cnLantern(630,640,1.1,t);
 fig(150,1090,2.5,{cos:'cn_lubu',emo:u>.5?'doubt':'neutral',tt:t,face:1,item:'spear'});
 const mx=lerp(700,300,ease(u));fig(mx,1130,2.1,{cos:'cn_maid',walk:true,phase:t*5,face:-1,emo:'fear',tt:t});cnLantern(mx-60,1010,.9,t);vignette(.55)};
SCENES.cnCorrD=(u,t,P={})=>{g.fillStyle=grad(0,H,[[0,'#241610'],[1,'#120a06']]);g.fillRect(0,0,W,H);cnPillars();
 g.fillStyle='rgba(235,220,180,.85)';g.fillRect(330,300,330,640);g.fillStyle='rgba(255,200,120,.45)';g.fillRect(330,300,330,640);glow(500,600,360,'255,180,90',.5);
 g.fillStyle='rgba(18,10,6,.92)';g.beginPath();g.ellipse(500,820+Math.sin(t*1.5)*6,150,170,0,0,7);g.fill();g.beginPath();g.ellipse(500,620,70,80,0,0,7);g.fill();g.fillRect(460,650,80,80);
 g.strokeStyle='rgba(60,30,14,.8)';g.lineWidth=4;for(let i=1;i<4;i++){g.beginPath();g.moveTo(330+i*82,300);g.lineTo(330+i*82,940);g.stroke()}
 const sh=Math.sin(t*22)*3*ease(cl(.3,1,u));fig(150+sh,1120,2.6,{cos:'cn_lubu',emo:'fear',tt:t,face:1,talk:0});g.fillStyle='#3a2616';g.fillRect(0,1130,W,150);vignette(.6)};
SCENES.cnMaidD=(u,t,P={})=>{g.fillStyle=grad(0,H,[[0,'#2a1a20'],[1,'#120a0c']]);g.fillRect(0,0,W,H);glow(360,640,480,'255,170,140',.35);
 fig(360,1180,3.8,{cos:'cn_maid',emo:'neutral',tt:t,face:1});g.fillStyle='rgba(30,16,20,.78)';g.fillRect(0,0,W,H);
 g.fillStyle='rgba(235,210,200,.14)';g.beginPath();g.ellipse(360,760,170,380,0,0,7);g.fill();
 const k=ease(cl(.2,.7,u));g.strokeStyle=`rgba(240,200,120,${k})`;g.lineWidth=30;g.lineCap='round';g.beginPath();g.arc(360,430,90,Math.PI*1.1,Math.PI*2.55);g.quadraticCurveTo(360,560,360,590);g.stroke();g.fillStyle=`rgba(240,200,120,${k})`;g.beginPath();g.arc(360,668,22,0,7);g.fill();vignette(.55)};
SCENES.cnThrowD=(u,t,P={})=>{g.fillStyle=grad(0,H,[[0,'#2a1c14'],[1,'#120c08']]);g.fillRect(0,0,W,H);cnPillars();glow(360,640,520,'255,170,80',.3);g.fillStyle='#3a2616';g.fillRect(0,1100,W,180);
 const th=ease(cl(.15,.6,u)),dodge=ease(cl(.3,.6,u));fig(560,1100,2.8,{cos:'cn_dongzhuo',emo:'anger',tt:t,face:-1,arm:.9,talk:1});
 fig(170-dodge*70,1100,2.5,{cos:'cn_lubu',emo:u<.3?'neutral':'fear',tt:t,face:1});
 if(u>.15){const x=lerp(520,60,th),y=720+Math.sin(th*Math.PI)*-60+th*140;g.save();g.translate(x,y);g.rotate(th*9);g.strokeStyle='#4a3420';g.lineWidth=7;g.beginPath();g.moveTo(-70,0);g.lineTo(70,0);g.stroke();g.fillStyle='#b8bcc8';g.beginPath();g.moveTo(70,0);g.lineTo(40,-24);g.lineTo(40,24);g.fill();g.restore()}vignette(.5)};
SCENES.cnAmbushD=(u,t,P={})=>{cnSky('dawn',t);g.fillStyle='#4a2a1e';g.fillRect(0,950,W,330);g.fillStyle='#6a1a1e';g.fillRect(40,420,640,540);g.fillStyle='#3a1a14';g.beginPath();g.moveTo(0,430);g.lineTo(360,270);g.lineTo(720,430);g.closePath();g.fill();
 fig(80,1130,2.2,{cos:'cn_wangyun',emo:'smirk',tt:t,face:1,item:'scroll'});for(let i=0;i<5;i++)fig(190+i*50,1150,1.5,{cos:'cn_wei',face:1,emo:'anger',tt:t+i,item:'spear'});
 const adv=ease(cl(0,.5,u)),fall=ease(cl(.55,.9,u));fig(260+adv*120,1090,2.6,{cos:'cn_lubu',emo:'anger',tt:t,face:1,walk:u<.5,phase:t*8,item:'spear'});
 g.save();g.translate(560,1090);g.rotate(fall*1.35);g.translate(-560,-1090);fig(560,1090,2.6,{cos:'cn_dongzhuo',emo:fall>.1?'shock':'neutral',tt:t,face:-1});g.restore();cnDust(560,1110,t,5,1.2);vignette(.45)};
SCENES.cnStageD=(u,t,P={})=>{g.fillStyle=grad(0,H,[[0,'#3a1218'],[1,'#1a0a0c']]);g.fillRect(0,0,W,H);g.fillStyle='#8a1e26';g.fillRect(0,0,150,H);g.fillRect(570,0,150,H);for(let i=0;i<7;i++){g.fillStyle='rgba(60,10,16,.5)';g.fillRect(i*22,0,10,H);g.fillRect(570+i*22,0,10,H)}
 g.fillStyle='#8a5a30';g.fillRect(0,1060,W,220);g.fillStyle='rgba(255,230,170,.18)';g.beginPath();g.moveTo(300,0);g.lineTo(420,0);g.lineTo(640,1080);g.lineTo(80,1080);g.fill();
 cnLantern(250,260,1.2,t);cnLantern(470,260,1.2,t);cnSleeve(360,1010,t*1.3,1.3,'rgba(255,220,200,.85)');fig(360,1090+Math.sin(t*3)*5,3,{cos:'cn_maid',emo:'smile',tt:t,face:1,arm:.7});
 g.fillStyle='#e9dcb4';g.save();g.translate(120,1180);g.rotate(-.15);g.fillRect(0,-70,140,100);g.fillStyle='#6a1a1e';g.fillRect(0,-70,10,100);g.restore();vignette(.5)};
SCENES.cnSplitD=(u,t,P={})=>{g.save();g.beginPath();g.rect(0,0,360,H);g.clip();g.fillStyle=grad(0,H,[[0,'#3a1218'],[1,'#1a0a0c']]);g.fillRect(0,0,360,H);cnLantern(90,300,1.1,t);cnLantern(270,300,1.1,t);cnSleeve(180,1010,t,.9,'rgba(255,220,200,.85)');fig(180,1090,2.6,{cos:'cn_maid',emo:'smile',tt:t,face:1,arm:.6});g.restore();
 g.save();g.beginPath();g.rect(360,0,360,H);g.clip();g.fillStyle=grad(0,H,[[0,'#241610'],[1,'#120a06']]);g.fillRect(360,0,360,H);g.fillStyle='rgba(235,220,180,.5)';g.fillRect(450,300,240,620);glow(570,600,280,'255,180,90',.4);g.fillStyle='rgba(18,10,6,.9)';g.beginPath();g.ellipse(590,800,100,150,0,0,7);g.fill();fig(480,1120,2.3,{cos:'cn_lubu',emo:'fear',tt:t,face:1});g.restore();
 g.fillStyle='#e9dcb4';g.fillRect(356,0,8,H);vignette(.45)};
// ---- Short 5: Chu Du ----
SCENES.cnRageZ=(u,t,P={})=>{cnSky('dusk',t);cnWater(840,'night',t);
 g.fillStyle='#4a3220';g.beginPath();g.moveTo(-20,1030);g.quadraticCurveTo(250,1150,520,1030);g.lineTo(480,990);g.lineTo(10,990);g.closePath();g.fill();
 const k=ease(u);fig(240,1000,3.3,{cos:'cn_zhouyu',emo:u<.5?'anger':'shock',tt:t,face:1,arm:.9,talk:u<.5?1:0});
 cnShip(560,880,.5,.04*Math.sin(t),-1,0,0,t);fig(570,870,1,{cos:'cn_zhuge',emo:'laugh',tt:t,face:-1,talk:1,arm:.5});
 g.strokeStyle='rgba(255,230,200,.6)';g.lineWidth=3;for(let i=0;i<3;i++){const a=t*2+i;g.beginPath();g.arc(350,560,40+((t*60+i*40)%120),-.8,.8);g.stroke()}vignette(.5)};
SCENES.cnSickZ=(u,t,P={})=>{cnRoom(t);cnCandle(110,930,t);g.fillStyle='#5a3a24';g.fillRect(150,960,420,40);g.fillStyle='#d8d0b8';g.fillRect(170,900,380,60);
 fig(330,980,2.6,{cos:'cn_zhouyu',sit:true,emo:'sad',tt:t,face:1,talk:0});fig(640,1060,2.2,{cos:'cn_lusu',emo:'fear',tt:t,face:-1});
 g.fillStyle='#3a2616';g.fillRect(560,1000,110,40);g.fillStyle='#6a3a1a';g.beginPath();g.ellipse(615,998,44,12,0,0,7);g.fill();for(let i=0;i<4;i++){const a=((t*.5+i*.25)%1);g.fillStyle=`rgba(230,230,225,${.35*(1-a)})`;g.beginPath();g.arc(615+Math.sin(t*2+i)*10,980-a*120,10+a*16,0,7);g.fill()}vignette(.55)};
SCENES.cnSiegeZ=(u,t,P={})=>{cnSky('day',t);mountains(0,.1,700,100,140,29,'rgba(110,104,116,A)',.6,3);cnGround(860,'day');
 g.fillStyle='#8a7a68';g.fillRect(0,560,W,300);for(let i=0;i<9;i++){g.fillRect(i*84,520,50,40)}g.fillStyle='rgba(60,50,40,.6)';for(let r=0;r<4;r++)for(let c=0;c<12;c++)g.fillRect(c*60+((r%2)*30),580+r*70,56,3);
 for(let i=0;i<7;i++){fig(60+i*100,540,.9,{cos:'cn_wei',face:1,emo:'anger',tt:t+i});}
 const hit=cl(.45,.55,u);cnVolley(t,360,540,300,1060,12,1.2);
 ruHorseRider(300,1090,1.9,t*6,-1,'cn_zhouyu','#6a3a22');
 if(u>.5){const a=ease(cl(.5,.6,u));cnArrow(340,990,-2.4,70,1.6*a);g.fillStyle=`rgba(255,255,255,${.4*(1-ease(cl(.5,.7,u)))})`;g.fillRect(0,0,W,H)}vignette(.4)};
SCENES.cnRallyZ=(u,t,P={})=>{cnSky('dawn',t);mountains(0,.1,720,110,150,17,'rgba(100,90,100,A)',.6,3);cnGround(840,'dawn');
 for(let r=0;r<2;r++)for(let c=0;c<7;c++)fig(60+c*100+r*30,980+r*80,1.3,{cos:'cn_wei',face:1,emo:'laugh',tt:t+c,arm:.9,item:'spear'});
 const x=lerp(80,600,ease(u));ruHorseRider(x,1160,2.2,t*8,1,'cn_zhouyu','#a4231b');cnBanner(100,860,1.5,'#2a6a6a',t);cnBanner(620,860,1.5,'#2a6a6a',t);cnDust(x,1180,t,8,1.8);vignette(.4)};
SCENES.cnGardenZ=(u,t,P={})=>{cnSky('dusk',t);cnWater(760,'night',t);g.fillStyle='#2a2010';g.fillRect(0,900,W,380);
 g.fillStyle='#3a1a14';g.beginPath();g.moveTo(40,560);g.lineTo(240,440);g.lineTo(440,560);g.closePath();g.fill();g.fillRect(60,560,360,24);g.fillRect(80,584,16,330);g.fillRect(384,584,16,330);
 fig(250,1000,2.9,{cos:'cn_zhouyu',sit:true,emo:'smile',tt:t,face:1,talk:0});g.fillStyle='#3a2616';g.save();g.translate(250,1020);g.rotate(-.08);g.fillRect(-90,-18,180,26);g.restore();
 for(let i=0;i<16;i++){const a=((t*.12+i/16)%1);g.fillStyle=`rgba(245,190,200,${.7*(1-a)})`;g.beginPath();g.ellipse((i*61+a*80)%W,200+a*900,5,3,t+i,0,7);g.fill()}vignette(.45)};
SCENES.cnHandZ=(u,t,P={})=>{cnRoom(t);cnCandle(630,930,t);g.fillStyle='#d8c898';g.fillRect(70,300,260,220);g.strokeStyle='#6a4a2a';g.lineWidth=3;for(let i=0;i<5;i++){g.beginPath();g.moveTo(90,340+i*40);g.lineTo(300-i*10,330+i*42);g.stroke()}
 g.fillStyle='#4a3420';g.fillRect(40,990,640,26);fig(230,1000,2.6,{cos:'cn_zhouyu',sit:true,emo:'neutral',tt:t,face:1,talk:1,arm:.5});
 const b=ease(cl(.3,.8,u));g.save();g.translate(520,1090);g.rotate(.12*b);g.translate(-520,-1090);fig(520,1090,2.7,{cos:'cn_lusu',emo:'sad',tt:t,face:-1});g.restore();
 g.fillStyle='#e9dcb4';g.fillRect(340+b*60,930-b*20,70,16);vignette(.55)};
SCENES.cnPulseZ=(u,t,P={})=>{cnRoom(t);g.fillStyle='#4a3420';g.fillRect(40,1000,640,26);
 for(let i=0;i<4;i++){g.fillStyle='#6a3a1a';g.beginPath();g.ellipse(120+i*150,990,50,14,0,0,7);g.fill();for(let j=0;j<3;j++){const a=((t*.5+i*.2+j*.33)%1);g.fillStyle=`rgba(230,230,225,${.3*(1-a)})`;g.beginPath();g.arc(120+i*150+Math.sin(t*2+j)*10,970-a*140,10+a*14,0,7);g.fill()}}
 g.fillStyle='#e9dcb4';g.fillRect(110,260,500,300);g.strokeStyle='#b0262a';g.lineWidth=5;g.beginPath();const p=ease(u)*480;for(let x=0;x<=p;x+=4){const y=410+(x%120<20?-Math.sin((x%120)/20*Math.PI)*90:0)+(x%120>=20&&x%120<40?Math.sin((x%120-20)/20*Math.PI)*40:0);g.lineTo(130+x,y)}g.stroke();
 fig(360,1100,2.9,{cos:'cn_lord',sit:true,emo:'think',tt:t,face:1});vignette(.55)};
SCENES.cnSplitZ=(u,t,P={})=>{g.save();g.beginPath();g.rect(0,0,360,H);g.clip();g.fillStyle=grad(0,H,[[0,'#3a1218'],[1,'#1a0a0c']]);g.fillRect(0,0,360,H);glow(180,700,380,'255,100,80',.3);fig(180,1100,3,{cos:'cn_zhouyu',emo:'anger',tt:t,face:1,arm:.9,talk:1});g.restore();
 g.save();g.beginPath();g.rect(360,0,360,H);g.clip();cnSky('day',t);cnGround(900,'day');const x=lerp(400,640,ease(u));ruHorseRider(x,1120,1.9,t*7,1,'cn_zhouyu','#6a3a22');cnDust(x,1140,t,6,1.3);g.restore();
 g.fillStyle='#e9dcb4';g.fillRect(356,0,8,H);vignette(.4)};
