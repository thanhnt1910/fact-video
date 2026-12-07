// ---------- Cảnh riêng cho short 2 (A) và short 3 (B): không dùng chung giữa các video ----------
function cnLines(x,y,w,h,n,u,col='rgba(40,28,14,.75)'){g.fillStyle=col;for(let i=0;i<n;i++){const cx=x+w-(i+.5)*(w/n);const len=h*(.55+.4*rnd(i+3))*Math.min(1,Math.max(0,u*n-i));for(let j=0;j<len/16;j++)g.fillRect(cx-5,y+j*16,10,10*(.5+rnd(i*9+j))+3)}}
function cnRoom(t){g.fillStyle=grad(0,H,[[0,'#1c140e'],[1,'#0e0905']]);g.fillRect(0,0,W,H);glow(360,640,520,'255,170,80',.35+.04*Math.sin(t*12));g.fillStyle='#3a2616';g.fillRect(0,1020,W,260)}
function cnCandle(x,y,t){g.fillStyle='#e8d8b0';g.fillRect(x-8,y,16,60);g.fillStyle='#ffcf70';g.beginPath();g.ellipse(x,y-12+Math.sin(t*14)*2,7,15,0,0,7);g.fill();glow(x,y-12,160,'255,190,90',.5)}
SCENES.cnStudyA=(u,t,P={})=>{const v=P.v||'scroll';cnRoom(t);cnCandle(110,930,t);
 g.fillStyle='#4a3420';g.fillRect(40,990,640,26);
 if(v==='scroll'){const z=1+.05*u;g.save();g.translate(360,640);g.scale(z,z);g.translate(-360,-640);
  g.fillStyle='#e9dcb4';g.fillRect(90,330,540,640);g.fillStyle='#8a6a3a';g.fillRect(70,310,20,680);g.fillRect(630,310,20,680);
  cnLines(110,360,500,260,10,cl(0,.4,u));
  // vết mực thuyền cỏ mờ dần rồi bị gạch
  g.save();g.globalAlpha=Math.max(0,1-ease(cl(.2,.7,u)));g.strokeStyle='#3a2a18';g.lineWidth=5;g.beginPath();g.moveTo(240,720);g.quadraticCurveTo(360,780,480,720);g.lineTo(450,690);g.lineTo(270,690);g.closePath();g.stroke();for(let i=0;i<4;i++){g.strokeRect(284+i*40,640,26,50)}g.restore();
  cnLines(110,800,500,140,10,cl(.5,1,u));
  const k=ease(cl(.55,.9,u));g.strokeStyle='#b0262a';g.lineWidth=10;g.lineCap='round';g.beginPath();g.moveTo(180,640);g.lineTo(180+k*360,640+k*180);g.stroke();g.beginPath();g.moveTo(540,640);g.lineTo(540-k*360,640+k*180);g.stroke();
  g.restore()}
 if(v==='brush'){const z=1+.05*u;g.save();g.translate(360,700);g.scale(z,z);g.translate(-360,-700);
  g.fillStyle='#e9dcb4';g.fillRect(150,680,420,300);cnLines(170,700,380,240,8,u);
  const bx=420-ease(u)*200,by=720+Math.sin(t*6)*18+ease(u)*60;g.strokeStyle='#2a1a10';g.lineWidth=6;g.beginPath();g.moveTo(bx,by);g.lineTo(bx+50,by-130);g.stroke();g.fillStyle='#1a1008';g.beginPath();g.ellipse(bx-2,by+6,8,14,0,0,7);g.fill();
  fig(330,980,2.4,{cos:'cn_pei',sit:true,emo:'think',tt:t,face:1,talk:0});g.restore()}
 vignette(.55)};
SCENES.cnDeckA=(u,t,P={})=>{const v=P.v||'toast';cnSky(v==='credit'?'dusk':'night',t);cnWater(820,'night',t);
 const sw=Math.sin(t*1.4)*.025;g.save();g.translate(360,1000);g.rotate(sw);g.translate(-360,-1000);
 g.fillStyle='#4a3220';g.beginPath();g.moveTo(-40,1040);g.quadraticCurveTo(360,1180,760,1040);g.lineTo(700,1000);g.lineTo(20,1000);g.closePath();g.fill();g.fillStyle='#6a4a2a';g.fillRect(10,990,700,16);
 if(v==='toast'){fig(250,1000,2.7,{cos:'cn_zhuge',emo:'laugh',tt:t,face:1,talk:1,arm:.6});fig(480,1000,2.7,{cos:'cn_lusu',emo:'fear',tt:t+1,face:-1});
  g.fillStyle='#c9a13a';g.fillRect(358,900,18,26);for(let i=0;i<14;i++){const a=((t*1.2+i/14)%1);cnArrow(40+i*50,500+a*420,1.25,40,1.3)}}
 if(v==='credit'){fig(360,1000,3.2,{cos:'cn_zhuge',emo:'sad',tt:t,face:1,talk:0});
  const a=ease(u);g.save();g.translate(360+a*240,600-a*60);g.fillStyle='#e9dcb4';g.fillRect(-60,-70,120,140);cnLines(-50,-60,100,120,5,1);g.restore();
  g.strokeStyle='rgba(255,215,90,.8)';g.lineWidth=3;g.setLineDash([10,10]);g.beginPath();g.moveTo(420,720);g.lineTo(360+a*240,600-a*60+60);g.stroke();g.setLineDash([])}
 if(v==='doubt'){fig(360,1000,3.2,{cos:'cn_zhuge',emo:'doubt',tt:t,face:-1,talk:0,arm:.3});
  for(let i=0;i<5;i++)cnArrow(100+i*130,420+((t*160+i*80)%500),1.4,40,1.2)}
 g.restore();g.fillStyle=grad(560,H,[[0,'rgba(220,226,230,0)'],[.5,'rgba(220,226,230,.3)'],[1,'rgba(220,226,230,.1)']]);g.fillRect(0,560,W,H-560);vignette(.5)};
SCENES.cnShoreA=(u,t,P={})=>{const v=P.v||'a';cnSky(v==='a'?'dawn':'dusk',t);cnWater(820,'night',t);
 g.fillStyle='#2a2010';g.beginPath();g.moveTo(0,820);g.lineTo(0,1010);g.lineTo(720,1100);g.lineTo(720,860);g.quadraticCurveTo(420,800,0,820);g.fill();
 const sx=lerp(560,300,ease(u));cnShip(sx,780,.8,.12*Math.sin(t),-1,12,0,t);
 const wind=Math.sin(t*2)*.05;g.save();g.translate(240,1020);g.rotate(wind);g.translate(-240,-1020);
 fig(240,1020,3,{cos:'cn_sunquan',emo:v==='a'?'think':'smirk',tt:t,face:1,talk:v==='b'?1:0,arm:v==='b'?.5:0});g.restore();
 cnBanner(80,1000,1.3,'#2a4a6a',t);vignette(.5)};
SCENES.cnStudyB=(u,t,P={})=>{const v=P.v||'one';cnRoom(t);cnCandle(620,930,t);g.fillStyle='#4a3420';g.fillRect(40,990,640,26);
 const z=1+.05*u;g.save();g.translate(360,640);g.scale(z,z);g.translate(-360,-640);
 if(v==='one'){g.fillStyle='#e9dcb4';g.fillRect(150,300,420,660);g.fillStyle='#8a6a3a';g.fillRect(130,280,20,700);g.fillRect(570,280,20,700);cnLines(170,330,380,300,8,cl(0,.5,u));
  const k=ease(cl(.4,.8,u));g.fillStyle=`rgba(200,60,40,${.25*k})`;g.fillRect(380,650,150,200*k);cnLines(170,680,380,260,8,cl(.2,1,u))}
 if(v==='two'||v==='q'){for(let s=0;s<2;s++){const x=60+s*320;g.fillStyle='#e9dcb4';g.fillRect(x,380,300,560);g.fillStyle='#8a6a3a';g.fillRect(x-8,364,316,16);g.fillRect(x-8,936,316,16);cnLines(x+14,410,272,500,6,cl(s*.2,.6+s*.2,u))}
  const k=ease(cl(.5,.9,u));g.strokeStyle='#b0262a';g.lineWidth=7;g.lineCap='round';g.beginPath();g.moveTo(180,700);g.quadraticCurveTo(360,600-k*40,540,700);g.stroke();
  if(v==='q'){g.strokeStyle=`rgba(176,38,42,${k})`;g.lineWidth=26;g.lineCap='round';g.beginPath();g.arc(360,520,70,Math.PI*1.1,Math.PI*2.5);g.quadraticCurveTo(360,640,360,660);g.stroke();g.fillStyle=`rgba(176,38,42,${k})`;g.beginPath();g.arc(360,730,18,0,7);g.fill()}}
 g.restore();vignette(.55)};
SCENES.cnRoadB=(u,t,P={})=>{const v=P.v||'dusk';cnSky(v==='noon'?'day':v,t);mountains(0,.1,720,120,160,53,'rgba(90,86,100,A)',.6,3);cnGround(840,v==='noon'?'day':'dusk');
 g.fillStyle='rgba(60,44,28,.9)';g.beginPath();g.moveTo(120,1280);g.lineTo(300,840);g.lineTo(420,840);g.lineTo(640,1280);g.fill();
 const x=lerp(120,500,ease(u));ruHorseRider(x,1060+Math.sin(t*8)*4,2.1,t*9,1,'cn_guanyu','#a4231b');g.strokeStyle='#2a1a10';g.lineWidth=6;g.beginPath();g.moveTo(x+40,950);g.lineTo(x+130,820);g.stroke();
 cnDust(x,1100,t,8,1.6);vignette(.45)};
SCENES.cnHallB=(u,t,P={})=>{const v=P.v||'empty';g.fillStyle=grad(0,H,[[0,'#2a1c14'],[1,'#120c08']]);g.fillRect(0,0,W,H);
 g.fillStyle='#7a2a22';g.fillRect(0,200,W,40);for(let i=0;i<8;i++){g.fillStyle='#c9a13a';g.fillRect(i*90+20,210,50,20)}glow(360,640,520,'255,170,80',.35);
 g.fillStyle='#3a2616';g.fillRect(0,1080,W,200);
 if(v==='empty'){const cs=['cn_lord','cn_sunjian','cn_wei','cn_lord'];for(let i=0;i<4;i++)fig(90+i*180,1040,2.3,{cos:cs[i],sit:true,emo:['think','anger','doubt','think'][i],tt:t+i,face:i<2?1:-1})}
 if(v==='cao'){fig(360,1040,3.4,{cos:'cn_caocao',sit:true,emo:'think',tt:t,face:1,talk:0});cnBanner(90,1000,1.5,'#7a1a22',t);cnBanner(630,1000,1.5,'#7a1a22',t)}
 vignette(.55)};
SCENES.cnRout=(u,t,P={})=>{cnSky('dusk',t);mountains(0,.1,720,110,150,37,'rgba(90,80,90,A)',.6,3);cnGround(820,'dusk');
 const fl=ease(cl(0,.7,u));for(let r=0;r<4;r++)for(let c=0;c<5;c++){const x=lerp(380+c*50,700+c*60,fl)+r*6,yy=900+r*34;fig(x,yy,.85,{cos:'cn_yanliang',walk:true,phase:t*10+c+r,face:1,emo:'fear',tt:t,item:'spear'})}
 g.save();g.translate(250,980);g.rotate(1.3);g.fillStyle='#d8b040';g.beginPath();g.ellipse(0,0,70,26,0,Math.PI,0);g.fill();g.fillStyle='#4a3420';g.fillRect(-3,0,6,100);g.restore();
 cnBanner(80,880,1.3,'#8a6a2a',t,true);
 const gx=lerp(40,260,ease(u));ruHorseRider(gx,1150,2.4,t*9,1,'cn_guanyu','#a4231b');g.strokeStyle='#2a1a10';g.lineWidth=7;g.beginPath();g.moveTo(gx+50,1020);g.lineTo(gx+160,860);g.stroke();cnDust(gx,1170,t,8,2);vignette(.5)};
SCENES.cnCup=(u,t,P={})=>{cnRoom(t);g.fillStyle='#4a3420';g.fillRect(0,900,W,60);
 g.fillStyle='#8a2a22';g.beginPath();g.ellipse(360,860,150,50,0,0,Math.PI);g.fill();g.fillStyle='#c9a13a';g.fillRect(205,846,310,16);
 g.fillStyle='#5a1a14';g.beginPath();g.ellipse(360,848,140,24,0,0,7);g.fill();
 for(let i=0;i<5;i++){const a=((t*.6+i*.2)%1);g.fillStyle=`rgba(240,240,235,${.35*(1-a)*(1-ease(u))})`;g.beginPath();g.arc(360+Math.sin(t*2+i)*18,820-a*220,16+a*26,0,7);g.fill()}
 g.save();g.globalAlpha=.55*ease(cl(.2,.8,u));fig(560,1180,3.8,{cos:'cn_guanyu',emo:'neutral',tt:t,face:-1});g.restore();vignette(.6)};
SCENES.cnCaoSeat=(u,t,P={})=>{g.fillStyle=grad(0,H,[[0,'#2a1c14'],[1,'#120c08']]);g.fillRect(0,0,W,H);glow(360,640,520,'255,170,80',.35);g.fillStyle='#3a2616';g.fillRect(0,1080,W,200);
 fig(360,1040,3.4,{cos:'cn_caocao',sit:true,emo:'think',tt:t,face:1,talk:0});cnBanner(90,1000,1.5,'#7a1a22',t);cnBanner(630,1000,1.5,'#7a1a22',t);vignette(.55)};
SCENES.cnSplit=(u,t,P={})=>{g.save();g.beginPath();g.rect(0,0,360,H);g.clip();g.fillStyle=grad(0,H,[[0,'#2a1c14'],[1,'#120c08']]);g.fillRect(0,0,360,H);glow(180,700,380,'255,170,80',.4);
 g.fillStyle='#8a2a22';g.beginPath();g.ellipse(180,860,110,38,0,0,Math.PI);g.fill();g.fillStyle='#c9a13a';g.fillRect(70,850,220,12);for(let i=0;i<4;i++){const a=((t*.7+i*.25)%1);g.fillStyle=`rgba(240,240,235,${.4*(1-a)})`;g.beginPath();g.arc(180+Math.sin(t*2+i)*12,830-a*160,12+a*18,0,7);g.fill()}g.restore();
 g.save();g.beginPath();g.rect(360,0,360,H);g.clip();cnSky('dusk',t);cnGround(900,'dusk');const x=lerp(380,640,ease(u));ruHorseRider(x,1120,1.9,t*9,1,'cn_guanyu','#a4231b');cnDust(x,1140,t,7,1.4);g.restore();
 g.fillStyle='#e9dcb4';g.fillRect(356,0,8,H);vignette(.4)};
