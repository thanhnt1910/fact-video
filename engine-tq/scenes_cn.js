// ---------- CẢNH TRUNG HOA: thành, quân, Nhai Đình, thư phòng, doanh trại ----------
function cnSky(k,t){const C={day:[[0,'#8fb0c8'],[.5,'#ecd8b4'],[1,'#8a7a52']],dusk:[[0,'#3a2a48'],[.45,'#c9784a'],[1,'#2a1a14']],dawn:[[0,'#5a6a8a'],[.45,'#e8b890'],[1,'#3a3028']],night:[[0,'#0c1020'],[.5,'#2a2a44'],[1,'#120c0a']]}[k]||[[0,'#8fb0c8'],[1,'#8a7a52']];
 g.fillStyle=grad(0,H,C);g.fillRect(0,0,W,H);if(k==='night'){for(let i=0;i<70;i++){g.fillStyle=`rgba(255,255,235,${rnd(i)*.6})`;g.fillRect(rnd(i+1)*W,rnd(i+2)*H*.4,2,2)};g.fillStyle='rgba(235,228,200,.9)';g.beginPath();g.arc(560,200,46,0,7);g.fill();glow(560,200,240,'220,220,190',.2)}
 else sun(k==='dusk'?520:560,k==='day'?260:520,56,k==='day'?'255,235,190':'210,80,44',k==='day'?.6:.8)}
function cnGround(y,k){const c={day:'#8a7a52',dusk:'#4a3626',dawn:'#5a4a38',night:'#1a1612'}[k]||'#6a5a3a';g.fillStyle=grad(y,H,[[0,c],[1,'#14100c']]);g.fillRect(0,y,W,H-y)}
function cnBanner(x,y,s,col,t,low){g.fillStyle='#3a2a1a';g.fillRect(x-2*s,y-120*s,4*s,120*s);if(!low){g.fillStyle=col;g.beginPath();g.moveTo(x+2*s,y-118*s);g.bezierCurveTo(x+24*s,y-126*s+Math.sin(t*4+x)*5*s,x+40*s,y-108*s,x+64*s,y-116*s+Math.sin(t*4+x)*6*s);g.lineTo(x+64*s,y-82*s);g.bezierCurveTo(x+40*s,y-76*s,x+24*s,y-92*s,x+2*s,y-84*s);g.closePath();g.fill();g.fillStyle='rgba(255,255,255,.35)';g.fillRect(x+2*s,y-102*s,60*s,3*s)}else{g.fillStyle=col;g.fillRect(x+2*s,y-118*s,14*s,52*s)}}
function cnTower(x,y,s){g.fillStyle='#8a7a62';g.fillRect(x-170*s,y-150*s,340*s,150*s);g.strokeStyle='rgba(0,0,0,.18)';g.lineWidth=1.2*s;for(let i=1;i<6;i++){g.beginPath();g.moveTo(x-170*s,y-i*25*s);g.lineTo(x+170*s,y-i*25*s);g.stroke()}
 g.fillStyle='#8a7a62';for(let i=0;i<12;i++)g.fillRect(x-170*s+i*30*s,y-172*s,20*s,22*s);
 g.fillStyle='#100a06';g.beginPath();g.moveTo(x-46*s,y);g.lineTo(x-46*s,y-80*s);g.arc(x,y-80*s,46*s,Math.PI,0);g.lineTo(x+46*s,y);g.closePath();g.fill();
 g.fillStyle='#2a1c14';g.fillRect(x-120*s,y-262*s,240*s,92*s);g.fillStyle='rgba(255,190,100,.18)';g.fillRect(x-120*s,y-262*s,240*s,92*s);
 g.fillStyle='#7a2018';for(const px of[-118,-60,0,60,118])g.fillRect(x+px*s-6*s,y-264*s,12*s,96*s);g.fillStyle='#5a1a14';g.fillRect(x-128*s,y-176*s,256*s,8*s);
 g.fillStyle='#3a3a44';g.beginPath();g.moveTo(x-176*s,y-246*s);g.quadraticCurveTo(x-110*s,y-268*s,x,y-340*s);g.quadraticCurveTo(x+110*s,y-268*s,x+176*s,y-246*s);g.quadraticCurveTo(x+110*s,y-256*s,x,y-310*s);g.quadraticCurveTo(x-110*s,y-256*s,x-176*s,y-246*s);g.fill();
 g.fillStyle='#4a4a56';g.beginPath();g.moveTo(x-176*s,y-246*s);g.quadraticCurveTo(x-110*s,y-256*s,x,y-310*s);g.lineTo(x,y-300*s);g.quadraticCurveTo(x-110*s,y-246*s,x-176*s,y-240*s);g.fill()}
function cnQin(x,y,s){g.fillStyle='#2a1a10';g.beginPath();g.moveTo(x-30*s,y);g.lineTo(x+34*s,y-6*s);g.lineTo(x+36*s,y+4*s);g.lineTo(x-28*s,y+9*s);g.closePath();g.fill();g.strokeStyle='rgba(235,225,190,.7)';g.lineWidth=.8*s;for(let i=0;i<5;i++){g.beginPath();g.moveTo(x-26*s,y+1*s+i*1.5*s);g.lineTo(x+32*s,y-4*s+i*1.5*s);g.stroke()}}
function cnDust(x,y,t,n=6,s=1){for(let i=0;i<n;i++){const a=(t*.6+i/n)%1;g.fillStyle=`rgba(190,170,130,${.22*(1-a)})`;g.beginPath();g.arc(x+(rnd(i)-.5)*60*s-a*20,y-a*50*s,(14+a*26)*s,0,7);g.fill()}}
function cnArmy(x0,y,u,t,face,rows,cols,s,cs,flag){for(let r=0;r<rows;r++)for(let c=0;c<cols;c++){const x=x0+c*34*s*face*-1+(r%2)*10,yy=y+r*22*s;fig(x,yy,s*1.0,{cos:cs,walk:u>0,phase:t*7+c+r,face:face,emo:'neutral',tt:t})}
 for(const[c,col]of flag)cnBanner(x0+c*34*s*face*-1,y-10,s*1.1,col,t)}
SCENES.cnWall=(u,t,P={})=>{const k=P.sky||'dusk',v=P.v||'qin';cnSky(k,t);mountains(0,.1,760,120,150,31,k==='night'?'rgba(30,34,52,A)':'rgba(90,86,100,A)',.7,3);mist(780,50,.35);cnGround(840,k);
 const z=1+.08*u;g.save();g.translate(360,700);g.scale(z,z);g.translate(-360,-700);
 const tx=v==='qin'?360:170,ty=v==='qin'?1000:880,ts=v==='qin'?1.25:.62;
 cnTower(tx,ty,ts);
 cnBanner(tx-150*ts,ty-170*ts,ts,'#b0262a',t);cnBanner(tx+150*ts,ty-170*ts,ts,'#b0262a',t);
 const sy=ty-170*ts;fig(tx,sy,ts*1.45,{cos:'cn_zhuge',sit:true,emo:v==='qin'?'smile':(v==='retreat'?'smile':'smile'),talk:0,tt:t,arm:.35+.3*Math.sin(t*3)});cnQin(tx,sy-24*ts,ts*1.4);
 if(v==='qin'){fig(tx-96*ts,ty,ts*1.4,{cos:'cn_sweep',walk:true,phase:t*4,face:1,emo:'neutral',tt:t});g.strokeStyle='#5a4020';g.lineWidth=3;g.beginPath();g.moveTo(tx-80*ts+Math.sin(t*4)*10,ty-58*ts);g.lineTo(tx-60*ts+Math.sin(t*4)*20,ty);g.stroke();fig(tx+100*ts,ty,ts*1.4,{cos:'cn_sweep',walk:true,phase:t*4+2,face:-1,emo:'neutral',tt:t})}
 if(v==='army'||v==='retreat'){const ret=v==='retreat',halt=ret?1:ease(cl(.15,.6,u)),face=ret?1:-1;
  const bx=ret?lerp(460,700,ease(cl(.1,1,u))):lerp(760,470,halt);
  cnDust(bx+60,980,t,6,1);cnArmy(bx+90,940,u,t,face,3,6,.72,'cn_wei',[[0,'#2a3a6a'],[3,'#2a3a6a']]);
  ruHorseRider(bx,1000,1.15,t*5*(ret?1:(1-halt)),face,'cn_simayi','#3a2a22')}
 g.restore();vignette(.45)};
SCENES.cnHill=(u,t,P={})=>{const k=P.sky||'dawn';cnSky(k,t);mountains(0,.1,720,110,150,41,'rgba(110,104,120,A)',.6,3);cnGround(860,k);
 g.fillStyle='#6a5a44';g.beginPath();g.moveTo(40,1000);g.lineTo(300,430);g.quadraticCurveTo(360,380,420,430);g.lineTo(690,1000);g.closePath();g.fill();g.fillStyle='rgba(0,0,0,.2)';g.beginPath();g.moveTo(360,390);g.lineTo(420,430);g.lineTo(690,1000);g.lineTo(450,1000);g.closePath();g.fill();
 for(let i=0;i<3;i++){g.fillStyle=['#c9b88a','#bda878','#d2c294'][i];g.beginPath();g.moveTo(290+i*46,452);g.lineTo(314+i*46,418);g.lineTo(338+i*46,452);g.closePath();g.fill()}
 cnBanner(330,440,.5,'#3a7a3a',t);cnBanner(390,436,.5,'#3a7a3a',t);
 for(let i=0;i<4;i++){const a=((t*.5+i*.25)%1);g.fillStyle=`rgba(40,36,34,${.4*(1-a)})`;g.beginPath();g.arc(350+(i-1.5)*14,400-a*120,10+a*26,0,7);g.fill()}
 const adv=ease(cl(0,.9,u));
 for(let r=0;r<4;r++)for(let c=0;c<10;c++){const ang=(c/9-.5)*2.4,rad=300+r*24,x=360+Math.sin(ang)*rad*1.0-(r%2)*8,yb=980+ -Math.cos(ang)*40+r*10-adv*180*(1-r*.15);fig(x,yb,.62,{cos:'cn_wei',walk:true,phase:t*6+c,face:x<360?1:-1,emo:'anger',tt:t})}
 cnBanner(120,940-adv*60,.8,'#2a3a6a',t);cnBanner(600,940-adv*60,.8,'#2a3a6a',t);
 ruHorseRider(360,1130,1.5,t*6,1,'cn_zhanghe','#2a2a30');g.strokeStyle='#2a1a10';g.lineWidth=5;g.beginPath();g.moveTo(402,1050);g.lineTo(436,930);g.stroke();g.fillStyle='#b8b8c0';g.beginPath();g.moveTo(436,930);g.lineTo(430,905);g.lineTo(446,925);g.fill();
 vignette(.4)};
SCENES.cnFar=(u,t,P={})=>{const k=P.sky||'day';cnSky(k,t);mountains(0,.1,640,100,150,51,'rgba(100,104,120,A)',.6,3);cnGround(760,k);
 g.strokeStyle='rgba(200,180,130,.5)';g.lineWidth=8;g.beginPath();g.moveTo(120,820);g.bezierCurveTo(260,800,420,860,600,800);g.stroke();g.setLineDash([14,18]);g.strokeStyle='rgba(60,40,20,.5)';g.lineWidth=3;g.beginPath();g.moveTo(120,820);g.bezierCurveTo(260,800,420,860,600,800);g.stroke();g.setLineDash([]);
 g.fillStyle='#8a7a62';g.fillRect(560,690,110,90);g.fillStyle='#3a3a44';g.beginPath();g.moveTo(550,692);g.lineTo(615,650);g.lineTo(680,692);g.closePath();g.fill();
 for(let i=0;i<10;i++){fig(540+(i%5)*26-(i>4?10:0),812+(i>4?18:0),.42,{cos:'cn_wei',face:-1,emo:'neutral',tt:t})}cnBanner(545,790,.4,'#2a3a6a',t);
 for(let i=0;i<3;i++){const a=((t*.4+i*.33)%1);g.fillStyle=`rgba(50,44,40,${.5*(1-a)})`;g.beginPath();g.arc(610+(i-1)*20,690-a*90,8+a*20,0,7);g.fill()}
 g.fillStyle='#6a5a44';g.beginPath();g.moveTo(40,800);g.lineTo(150,700);g.lineTo(260,800);g.closePath();g.fill();cnBanner(150,712,.4,'#3a7a3a',t);
 const mx=lerp(160,520,ease(u));ruHorseRider(mx,840,.55,t*8,1,'cn_shu','#4a3a2a');
 fig(250,1260,2.6,{cos:'cn_simayi',emo:P.emo||'think',tt:t,face:-1,talk:0});
 vignette(.35)};
SCENES.cnDesk=(u,t,P={})=>{const v=P.v||'guo';g.fillStyle=grad(0,H,[[0,'#1c1410'],[1,'#2a1c12']]);g.fillRect(0,0,W,H);glow(520,560,520,'255,170,80',.42+.05*Math.sin(t*13));
 g.fillStyle='#3a2a1a';g.fillRect(0,300,W,14);for(let i=0;i<9;i++){g.fillStyle=['#7a2a22','#2a4a5a','#5a4a2a'][i%3];g.fillRect(30+i*74,330,60,150)}
 g.fillStyle='#4a3420';g.fillRect(60,1010,600,34);g.fillRect(100,1044,22,170);g.fillRect(600,1044,22,170);
 g.fillStyle='#efe3c4';g.fillRect(300,975,330,40);for(let i=0;i<4;i++){g.fillStyle='rgba(30,20,10,.7)';g.fillRect(320,984+i*7,250-rnd(i)*60,2.6)}
 g.fillStyle='#c9a13a';g.beginPath();g.arc(640,990,10,0,7);g.fill();g.fillStyle='#fff3c0';g.beginPath();g.ellipse(640,970,5,12+Math.sin(t*12)*2,0,0,7);g.fill();
 const cs=v==='pei'?'cn_pei':v==='luo'?'cn_luo':'cn_guo',emo=P.emo||(v==='pei'?'doubt':v==='luo'?'smile':'smirk');
 fig(210,1010,3.1,{cos:cs,sit:true,emo:emo,talk:0,tt:t,arm:.5+.5*Math.abs(Math.sin(t*4)),face:1});
 const bx=330+Math.sin(t*3)*40,by=985;g.strokeStyle='#2a1a10';g.lineWidth=5;g.beginPath();g.moveTo(bx-6,by-60);g.lineTo(bx,by);g.stroke();
 if(v==='pei'){const pr=ease(cl(.25,.7,u));g.strokeStyle='rgba(190,30,24,.9)';g.lineWidth=7;g.beginPath();g.moveTo(320,990);g.lineTo(320+pr*250,986);g.stroke();g.beginPath();g.moveTo(320,1002);g.lineTo(320+pr*250,1006);g.stroke()}
 if(v==='luo'){const gl=.5+.5*Math.sin(t*2);glow(420,420,360,'255,200,120',.25+.1*gl);g.save();g.translate(440,430);g.scale(1.2,1.2);g.fillStyle='rgba(255,240,210,.12)';g.beginPath();g.ellipse(0,0,170,130,0,0,7);g.fill();cnTower(0,50,.34);fig(0,-28,.9,{cos:'cn_zhuge',sit:true,emo:'smile',tt:t});g.restore()}
 vignette(.5)};
SCENES.cnCamp=(u,t,P={})=>{const k=P.sky||'dawn',v=P.v||'zhaoyun';cnSky(k,t);mountains(0,.1,700,110,150,61,'rgba(100,96,110,A)',.6,3);cnGround(840,k);
 g.fillStyle='#5a3e22';for(let i=0;i<9;i++){g.fillRect(i*88+8,780,22,200);g.beginPath();g.moveTo(i*88+8,780);g.lineTo(i*88+19,752);g.lineTo(i*88+30,780);g.fill()}
 g.fillStyle='#0e0a06';g.fillRect(264,770,190,230);g.fillStyle='#4a2e18';g.fillRect(250,740,24,260);g.fillRect(444,740,24,260);g.fillRect(244,730,230,24);
 const low=true;cnBanner(60,780,1,'#3a7a3a',t,low);cnBanner(660,780,1,'#3a7a3a',t,low);
 if(v==='zhaoyun'){fig(360,1000,2.1,{cos:'cn_zhaoyun',emo:u<.5?'neutral':'smirk',tt:t,face:1});}
 const ap=ease(cl(0,.4,u)),fl=ease(cl(.55,1,u));
 for(let r=0;r<3;r++)for(let c=0;c<7;c++){const base=360+(c-3)*44+(r%2)*14,x=lerp(base,base+(c-3)*60+(c<3?-1:1)*120,fl)-0,yb=lerp(1220+r*10-ap*0,1090,0)+(-ap*160)+fl*60;fig(x,1250+r*28-ap*90*(1-fl),.78,{cos:'cn_wei',face:fl>.01?-1:1,walk:true,phase:t*(fl>.01?10:5)+c,emo:fl>.01?'fear':(ap>.9?'doubt':'neutral'),tt:t})}
 if(fl>0&&fl<1){for(let i=0;i<14;i++){const a=((t*1.8+i*.13)%1);g.strokeStyle='rgba(40,28,16,.8)';g.lineWidth=2;const ax=330+i*10-40+a*(i%2?260:-260),ay=900+a*200+Math.sin(i)*20;g.beginPath();g.moveTo(ax,ay);g.lineTo(ax+(i%2?14:-14),ay+8);g.stroke()}}
 cnDust(360,1200,t,8,1.2);vignette(.4)};
