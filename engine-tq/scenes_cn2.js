// ---------- CẢNH TRUNG HOA 2: sông thuyền, chiến trường, trướng ----------
Object.assign(COS,{
 cn_guanyu:{body:'robe',main:'#2a6a3a',trim:'#d8b040',sash:'#1a3a22',skin:'#b44a38',head:'cap',hat:'#2a5a3a',hair:'#12100e',hairS:'short',beard:'curled',beardCol:'#12100e',w:1.15},
 cn_caocao:{body:'robe',main:'#7a1a22',trim:'#d8b040',sash:'#d8b040',skin:'#d3a672',head:'cnguan',hat:'#5a1a1e',hat2:'#d8b040',hair:'#14100c',hairS:'short',beard:'short',w:1.08},
 cn_huaxiong:{body:'armor',main:'#2a2a30',trim:'#b0262a',sash:'#b0262a',skin:'#c99266',head:'cnhelm',hat:'#3a3a40',hat2:'#b0262a',hair:'#14100c',hairS:'short',beard:'full',legs:'#2a2a30',w:1.3},
 cn_sunjian:{body:'armor',main:'#8a2a2a',trim:'#d8b040',sash:'#2a2a30',skin:'#d3a672',head:'cnhelm',hat:'#8a8e98',hat2:'#c9302a',hair:'#14100c',hairS:'short',beard:'short',legs:'#3a2a2a',w:1.15},
 cn_yanliang:{body:'armor',main:'#8a6a2a',trim:'#d8c060',sash:'#4a3a1a',skin:'#c99266',head:'cnhelm',hat:'#9a8a58',hat2:'#d8b040',hair:'#14100c',hairS:'short',beard:'full',legs:'#3a2a1a',w:1.2},
 cn_sunquan:{body:'robe',main:'#2a4a6a',trim:'#d8b040',sash:'#d8b040',skin:'#d9b088',head:'cnguan',hat:'#1a1a2a',hat2:'#d8b040',hair:'#14100c',hairS:'short',beard:'short',w:1.06},
 cn_lusu:{body:'robe',main:'#5a6a7a',trim:'#8a9aaa',sash:'#3a4a5a',skin:'#dcb88e',head:'cnguan',hat:'#2a2a34',hat2:'#8a9aaa',hair:'#1a1612',hairS:'short',beard:'thin',w:1.05},
 cn_lord:{body:'robe',main:'#4a3a6a',trim:'#c9a13a',sash:'#c9a13a',skin:'#d6aa7a',head:'cnguan',hat:'#2a2230',hat2:'#c9a13a',hair:'#14100c',hairS:'short',beard:'thin',w:1.05}
});
function cnArrow(x,y,ang,len,s,col='#3a2a18'){g.strokeStyle=col;g.lineWidth=1.8*s;g.lineCap='round';g.beginPath();g.moveTo(x,y);g.lineTo(x+Math.cos(ang)*len*s,y+Math.sin(ang)*len*s);g.stroke();g.strokeStyle='#e8e0c8';g.lineWidth=1.2*s;g.beginPath();g.moveTo(x+Math.cos(ang)*(len-6)*s,y+Math.sin(ang)*(len-6)*s);g.lineTo(x+Math.cos(ang)*len*s,y+Math.sin(ang)*len*s);g.stroke()}
function cnWater(y,k,t){g.fillStyle=grad(y,H,[[0,k==='night'?'#1a2a3e':'#6a8a9a'],[1,k==='night'?'#0a1018':'#2a4050']]);g.fillRect(0,y,W,H-y);g.strokeStyle='rgba(255,255,255,.12)';g.lineWidth=2;for(let i=0;i<26;i++){const yy=y+14+i*((H-y)/26),xx=((i*97+t*14*(1+i%3))%W);g.beginPath();g.moveTo(xx-30,yy);g.lineTo(xx+30,yy);g.stroke()}}
function cnShip(x,y,s,tilt,face,arrowsR,arrowsL,t){g.save();g.translate(x,y);g.rotate(tilt);g.scale(face*s,s);
 g.fillStyle='#4a3220';g.beginPath();g.moveTo(-170,0);g.quadraticCurveTo(-120,60,0,64);g.quadraticCurveTo(120,60,180,-10);g.lineTo(150,-34);g.lineTo(-150,-34);g.closePath();g.fill();
 g.fillStyle='#6a4a2a';g.fillRect(-150,-46,300,14);g.fillStyle='#3a2616';for(let i=0;i<8;i++)g.fillRect(-140+i*38,-34,4,30);
 g.fillStyle='#2a1a10';g.fillRect(-4,-300,8,260);g.fillStyle='#d8c898';g.beginPath();g.moveTo(8,-290);g.quadraticCurveTo(100,-250+Math.sin(t*2)*6,90,-90);g.lineTo(8,-80);g.closePath();g.fill();g.strokeStyle='rgba(90,60,30,.5)';g.lineWidth=2;for(let i=1;i<5;i++){g.beginPath();g.moveTo(8,-290+i*42);g.quadraticCurveTo(50,-270+i*40,90-i*2,-90+i*2);g.stroke()}
 g.fillStyle='#2a4a6a';g.beginPath();g.moveTo(-4,-300);g.lineTo(-54,-288+Math.sin(t*4)*4);g.lineTo(-4,-270);g.fill();
 for(let i=0;i<arrowsR;i++)cnArrow(60+((i*53)%110),-40-((i*37)%22),-2.4,52,1.2);for(let i=0;i<arrowsL;i++)cnArrow(-60-((i*53)%110),-40-((i*37)%22),-.7,52,1.2);
 g.restore()}
function cnStraw(x,y,s,t,arrows){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#4a3220';g.beginPath();g.moveTo(-70,0);g.quadraticCurveTo(0,28,70,0);g.lineTo(56,-14);g.lineTo(-56,-14);g.closePath();g.fill();
 for(let i=0;i<5;i++){const bx=-46+i*23;g.fillStyle='#c9b068';g.fillRect(bx-9,-58,18,44);g.fillStyle='#2a2a30';g.fillRect(bx-8,-60,16,22);g.fillStyle='#c9a888';g.beginPath();g.arc(bx,-66,8,0,7);g.fill();g.fillStyle='#2a2a30';g.beginPath();g.arc(bx,-69,8,Math.PI,0);g.fill()}
 for(let i=0;i<arrows;i++)cnArrow(-50+((i*31)%100),-52+((i*17)%30),-2.3,34,1.1);g.restore()}
function cnVolley(t,xs,ys,xe,ye,n,speed=1.4){for(let i=0;i<n;i++){const a=((t*speed+i/n)%1),x=lerp(xs+(rnd(i)-.5)*60,xe+(rnd(i+9)-.5)*140,a),y=lerp(ys,ye,a)-Math.sin(a*Math.PI)*260;const dx=(xe-xs)/1,ang=Math.atan2(ye-ys-Math.cos(a*Math.PI)*260*Math.PI/1*.0,xe-xs)*.2+Math.PI*.15*(a>.5?1:-.3);cnArrow(x,y,ang+ (a>.5?.9:-.6),26,1.2)}}
function cnBow(x,y,s,face){g.save();g.translate(x,y);g.scale(face*s,s);g.strokeStyle='#4a3420';g.lineWidth=3;g.beginPath();g.arc(8,-30,26,-1.2,1.2);g.stroke();g.strokeStyle='rgba(230,220,190,.8)';g.lineWidth=1;g.beginPath();g.moveTo(8+26*Math.cos(-1.2),-30+26*Math.sin(-1.2));g.lineTo(0,-30);g.lineTo(8+26*Math.cos(1.2),-30+26*Math.sin(1.2));g.stroke();g.restore()}
SCENES.cnRiver=(u,t,P={})=>{const v=P.v||'fog',k=P.sky||'night';cnSky(k==='dawn'?'dawn':'night',t);cnWater(760,'night',t);
 g.fillStyle='#14100c';g.beginPath();g.moveTo(0,760);g.lineTo(0,700);g.quadraticCurveTo(200,670,420,740);g.lineTo(420,760);g.closePath();g.fill();
 for(let i=0;i<7;i++){const fx=30+i*54;g.fillStyle='#d8c898';g.beginPath();g.moveTo(fx-16,716-(i%2)*10);g.lineTo(fx,690-(i%2)*10);g.lineTo(fx+16,716-(i%2)*10);g.fill();glow(fx+30,700,60,'255,160,70',.3)}
 const z=1+.07*u;g.save();g.translate(360,900);g.scale(z,z);g.translate(-360,-900);
 if(v==='fog'){for(let i=0;i<5;i++){const x=lerp(700+i*90,160+i*60,ease(cl(0,.9,u)));cnStraw(x,820+i*18,.7+i*.06,t,10+i*4)}
  const bx=lerp(660,420,ease(cl(0,.9,u)));cnStraw(bx,1090,1.9,t,24);fig(bx-40,1060,1.5,{cos:'cn_zhuge',sit:true,emo:'smile',tt:t,face:-1,talk:0,arm:.4});fig(bx+34,1060,1.5,{cos:'cn_lusu',sit:true,emo:'fear',tt:t,face:1,talk:0});
  g.fillStyle='#c9a13a';g.fillRect(bx-4,1030,10,12);
  g.fillStyle=grad(600,H,[[0,'rgba(220,226,230,0)'],[.4,'rgba(220,226,230,.55)'],[1,'rgba(220,226,230,.2)']]);g.fillRect(0,600,W,H-600)}
 if(v==='volley'){for(let i=0;i<4;i++){const x=lerp(700+i*40,330+i*30,ease(cl(0,.6,u)));cnStraw(x,900+i*40,1.1+i*.1,t,Math.floor(10+u*30)+i*3)}
  for(let i=0;i<7;i++){fig(60+i*40,760+(i%2)*18,.9,{cos:'cn_wei',face:1,emo:'anger',tt:t,arm:.8});cnBow(84+i*40,760+(i%2)*18,.9,1)}
  cnVolley(t,160,720,520,960,18);g.fillStyle=grad(600,H,[[0,'rgba(220,226,230,0)'],[.4,'rgba(220,226,230,.35)'],[1,'rgba(220,226,230,.1)']]);g.fillRect(0,600,W,H-600)}
 if(v==='ruxu'||v==='turn'){const tilt=v==='ruxu'?.2*ease(cl(.1,.9,u)):.2*(1-ease(cl(.1,.8,u)));const face=v==='ruxu'?1:-1;
  const sx=v==='turn'?lerp(380,520,ease(cl(.5,1,u))):380;
  cnShip(sx,1000,1.35,tilt*face,face,v==='ruxu'?Math.floor(u*26):26,v==='turn'?Math.floor(cl(.1,.9,u)*22):0,t);
  fig(sx-30*face,1000-90*1.35*Math.cos(tilt)+ (tilt*face)*60,1.7,{cos:'cn_sunquan',emo:v==='ruxu'?(u<.5?'doubt':'fear'):'smirk',tt:t,face:face,arm:v==='turn'?.8:.2});
  cnVolley(t,60,730,sx,930,16,1.1);for(let i=0;i<7;i++){fig(30+i*36,752+(i%2)*14,.95,{cos:'cn_wei',face:1,emo:'anger',tt:t});cnBow(54+i*36,752+(i%2)*14,.95,1)}}
 g.restore();vignette(.5)};
SCENES.cnField=(u,t,P={})=>{const v=P.v||'yangren',k=P.sky||'day';cnSky(k,t);mountains(0,.1,700,110,150,71,'rgba(100,96,110,A)',.6,3);cnGround(800,k);
 const z=1+.06*u;g.save();g.translate(360,900);g.scale(z,z);g.translate(-360,-900);
 if(v==='yangren'){const adv=ease(cl(0,.8,u)),flee=ease(cl(.45,1,u));
  for(let r=0;r<3;r++)for(let c=0;c<7;c++){const x=lerp(40,260,adv)+c*34-flee*0,yy=900+r*30+c*2;fig(x+r*8,yy,.82,{cos:'cn_sunjian',walk:true,phase:t*7+c+r,face:1,emo:'anger',tt:t,item:'spear'})}
  for(let r=0;r<3;r++)for(let c=0;c<7;c++){const x=lerp(640,560,adv)+(flee>0?flee*160:0)+c*30,yy=900+r*30;fig(x,yy,.82,{cos:'cn_huaxiong',walk:true,phase:t*(flee>0?10:6)+c,face:flee>0?-1:-1,emo:flee>0?'fear':'anger',tt:t,item:'spear'})}
  cnBanner(120+adv*140,880,1.3,'#b0262a',t);cnBanner(620+flee*160,880,1.3,'#1a1a1e',t,flee>.6);
  ruHorseRider(lerp(200,360,adv),1040,1.6,t*7,1,'cn_sunjian','#6a3a22');g.strokeStyle='#2a1a10';g.lineWidth=5;g.beginPath();g.moveTo(lerp(200,360,adv)+30,960);g.lineTo(lerp(200,360,adv)+96,840);g.stroke();
  cnDust(lerp(200,360,adv),1060,t,8,1.4);cnDust(600,1000,t,6,1.1)}
 if(v==='baima'){const ch=ease(cl(.05,.7,u)),fall=ease(cl(.5,.85,u)),ret=ease(cl(.75,1,u));
  for(let r=0;r<3;r++)for(let c=0;c<6;c++){const x=420+c*44+(r%2)*10+fall*(c*14),yy=880+r*34;fig(x,yy,.82,{cos:'cn_yanliang',walk:fall>.2,phase:t*8+c,face:fall>.2?1:-1,emo:fall>.2?'fear':'anger',tt:t,item:'spear'})}
  const px=500,py=800+fall*70;g.save();g.translate(px,py);g.rotate(fall*.8);g.fillStyle='#d8b040';g.beginPath();g.ellipse(0,0,70,26,0,Math.PI,0);g.fill();g.fillStyle='#a07a20';for(let i=-3;i<=3;i++){g.fillRect(i*20-1,0,2,16)}g.fillStyle='#4a3420';g.fillRect(-3,0,6,100);g.restore();
  fig(500,940,1.2,{cos:'cn_yanliang',emo:fall>.3?'shock':'anger',tt:t,face:-1});
  const gx=lerp(40,470,ch)+ret*-300;ruHorseRider(gx,1080,1.7,t*9,ret>.05?-1:1,'cn_guanyu','#a4231b');g.strokeStyle='#2a1a10';g.lineWidth=5;g.beginPath();g.moveTo(gx+34,990);g.lineTo(gx+110,900);g.stroke();
  cnBanner(60,900,1.2,'#2a3a6a',t);cnDust(gx,1100,t,8,1.5)}
 g.restore();vignette(.4)};
SCENES.cnTent=(u,t,P={})=>{const v=P.v||'wine';g.fillStyle=grad(0,H,[[0,'#2a1c14'],[1,'#17100a']]);g.fillRect(0,0,W,H);
 g.fillStyle='#7a2a22';g.beginPath();g.moveTo(0,330);g.lineTo(360,150);g.lineTo(720,330);g.lineTo(720,360);g.lineTo(0,360);g.closePath();g.fill();for(let i=0;i<8;i++){g.fillStyle=i%2?'#c9a13a':'#7a2a22';g.fillRect(i*90,340,90,22)}
 glow(360,700,560,'255,170,80',.4+.05*Math.sin(t*13));
 g.fillStyle='#4a3420';g.fillRect(70,960,580,30);g.fillRect(100,990,24,200);g.fillRect(596,990,24,200);
 if(v==='wine'){fig(480,980,2.6,{cos:'cn_caocao',sit:true,emo:'think',tt:t,face:-1,talk:0});g.fillStyle='#8a2a22';g.beginPath();g.ellipse(310,945,34,12,0,0,Math.PI);g.fill();g.fillStyle='#c9a13a';g.fillRect(274,938,72,6);for(let i=0;i<4;i++){const a=((t*.8+i*.25)%1);g.fillStyle=`rgba(240,240,235,${.4*(1-a)})`;g.beginPath();g.arc(310+Math.sin(t*2+i)*8,925-a*70,6+a*10,0,7);g.fill()}
  const gx=lerp(120,60,ease(u));fig(gx,1240,2.9,{cos:'cn_guanyu',emo:'neutral',tt:t,face:1,walk:u<.4,phase:t*5})}
 if(v==='council'){for(let i=0;i<5;i++){const cs=['cn_caocao','cn_lord','cn_sunjian','cn_lord','cn_wei'][i];fig(100+i*130,1000,1.8,{cos:cs,sit:true,emo:['think','doubt','neutral','doubt','think'][i],tt:t+i,face:i<2?1:(i>2?-1:1)})}}
 vignette(.55)};
