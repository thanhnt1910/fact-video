// ===== HÁN SỞ tập 1: Ngu Cơ — bố cục "bóc lớp màn" =====
const hk=(a,b,x)=>Math.max(0,Math.min(1,(x-a)/(b-a)));
function hsChips(act){return;const L=[['TUỒNG',0],['CHÚ GIẢI',1],['SỬ KÝ',2]];g.save();g.textAlign='left';
 for(let i=0;i<3;i++){const y=70+i*62,on=i===act;g.fillStyle=on?'rgba(201,162,74,.95)':'rgba(30,20,14,.55)';g.fillRect(24,y,172,48);
  g.strokeStyle=on?'#fff2c0':'rgba(201,162,74,.45)';g.lineWidth=on?4:2;g.strokeRect(24,y,172,48);
  g.fillStyle=on?'#2a1408':'rgba(240,225,190,.55)';g.font='bold 26px sans-serif';g.fillText(L[i][0],40,y+34)}
 g.font='20px sans-serif';g.fillStyle='rgba(240,225,190,.8)';g.fillText('LỚP '+(3-act),24,272);g.restore()}
function hsCurtain(open,t){ // rèm hai bên, mở theo open 0..1 (1 = mở hết)
 const w=lerp(360,120,ease(open));
 for(const s of [0,1]){const x0=s?720-w:0;const gr=g.createLinearGradient(x0,0,x0+w,0);gr.addColorStop(0,'#5a1010');gr.addColorStop(.5,'#9a1c1c');gr.addColorStop(1,'#5a1010');g.fillStyle=gr;g.fillRect(x0,0,w,1280);
  g.strokeStyle='rgba(40,0,0,.45)';g.lineWidth=4;for(let i=1;i<6;i++){const xx=x0+w*i/6;g.beginPath();g.moveTo(xx,0);g.bezierCurveTo(xx+10,400,xx-10,800,xx,1280);g.stroke()}
  g.fillStyle='#c9a24a';g.fillRect(s?x0:x0+w-10,0,10,1280)}
 g.fillStyle='#7a1414';g.fillRect(0,0,720,64);g.fillStyle='#c9a24a';g.fillRect(0,60,720,8);
 for(let i=0;i<9;i++){g.fillStyle='#8a1818';g.beginPath();g.arc(40+i*80,64,40,0,Math.PI);g.fill();g.strokeStyle='#c9a24a';g.lineWidth=3;g.stroke()}}
function hsLantern(x,y,t,k){g.strokeStyle='#3a1a10';g.lineWidth=3;g.beginPath();g.moveTo(x,64);g.lineTo(x,y-36);g.stroke();glow(x,y,90,'255,190,90',.45+.1*Math.sin(t*3+k));
 g.fillStyle='#c9302a';g.beginPath();g.ellipse(x,y,32,42,0,0,7);g.fill();g.fillStyle='#c9a24a';g.fillRect(x-14,y-46,28,10);g.fillRect(x-14,y+38,28,10);g.fillStyle='rgba(255,230,160,.5)';g.beginPath();g.ellipse(x,y,16,38,0,0,7);g.fill()}
function hsStageBG(t,open,sky){ // phông sân khấu: trăng, cờ, ván sàn
 const gr=g.createLinearGradient(0,0,0,1280);gr.addColorStop(0,'#1c1426');gr.addColorStop(.55,'#3a1c1c');gr.addColorStop(1,'#1a0c0a');g.fillStyle=gr;g.fillRect(0,0,720,1280);
 glow(360,420,260,'255,225,170',.35);g.fillStyle='#f2e6c2';g.beginPath();g.arc(360,420,86,0,7);g.fill();g.fillStyle='rgba(60,40,70,.18)';g.beginPath();g.arc(340,400,26,0,7);g.fill();
 for(let i=0;i<4;i++){const x=120+i*160;g.fillStyle='#3a2a2a';g.fillRect(x-3,560,6,260);g.fillStyle='#8a1818';g.beginPath();g.moveTo(x+3,566);g.lineTo(x+70,590+Math.sin(t*3+i)*6);g.lineTo(x+3,640);g.fill()}
 g.fillStyle='#4a2a16';g.fillRect(0,1000,720,280);for(let i=0;i<9;i++){g.strokeStyle='rgba(20,8,0,.5)';g.lineWidth=3;g.beginPath();g.moveTo(0,1000+i*34);g.lineTo(720,1000+i*34);g.stroke()}
 g.fillStyle='#c9a24a';g.fillRect(0,996,720,8);
 hsLantern(250,150,t,0);hsLantern(470,150,t,2);
 hsCurtain(open,t)}
function hsSword(x,y,ang,len,col){g.save();g.translate(x,y);g.rotate(ang);g.strokeStyle=col||'#e8ecf0';g.lineWidth=7;g.lineCap='round';g.beginPath();g.moveTo(0,0);g.lineTo(0,-len);g.stroke();g.strokeStyle='#c9a24a';g.lineWidth=9;g.beginPath();g.moveTo(-16,-6);g.lineTo(16,-6);g.stroke();g.restore()}
function hsNgu(x,y,s,t,mode,u){ // mode 'dance' | 'fall' | 'lie'
 if(mode==='dance'){const a=Math.sin(t*5)*.9;fig(x,y,s,{cos:'cn_lady',emo:'neutral',tt:t,face:1,arm:.8});hsSword(x+46,y-s*58,a,150);
  g.strokeStyle='rgba(255,255,255,.35)';g.lineWidth=5;g.beginPath();g.arc(x+46,y-s*58,150,-Math.PI/2+a-.7,-Math.PI/2+a,false);g.stroke()}
 else if(mode==='fall'){const k=ease(u);x=lerp(x,330,k);g.save();g.translate(x,y);g.rotate(-k*1.45);g.translate(-x,-y);fig(x,y,s,{cos:'cn_lady',emo:'sad',tt:t,face:1,arm:.2});g.restore();
  if(u>.2)hsSword(x+60+k*40,y-20+k*10,1.3,120)}
 else{x=330;g.save();g.translate(x,y);g.rotate(-1.45);g.translate(-x,-y);fig(x,y,s,{cos:'cn_lady',emo:'sad',tt:t,face:1,arm:.2});g.restore();hsSword(x+110,y-10,1.3,120)}}
function hsFloorLight(){glow(360,1010,420,'255,200,110',.2)}
// --- 1. Mở: cảnh tuồng ---
SCENES.hsOpera=(u,t)=>{hsStageBG(t,hk(0,.25,u),0);hsFloorLight();
 fig(520,1190,3.7,{cos:'cn_lubu',emo:'sad',tt:t,face:-1,arm:.3});
 hsNgu(210,1190,3.6,t,u<.6?'dance':'fall',hk(.6,.95,u));
 hsChips(0);vignette(.45)};
// --- 2. Câu hỏi ngay trên màn ---
SCENES.hsAsk=(u,t)=>{hsStageBG(t,1,0);hsFloorLight();fig(520,1190,3.7,{cos:'cn_lubu',emo:'sad',tt:t,face:-1,arm:.3});hsNgu(210,1190,3.6,t,'lie',1);
 g.fillStyle='rgba(20,6,6,.7)';g.fillRect(130,420,460,250);g.strokeStyle='#c9a24a';g.lineWidth=6;g.strokeRect(130,420,460,250);g.strokeStyle='#c9a24a';g.lineWidth=2;g.strokeRect(144,434,432,222);
 const p=hk(0,.3,u),pop=1+.12*Math.sin(Math.min(1,p)*Math.PI);g.save();g.translate(360,545);g.scale(pop,pop);g.textAlign='center';g.globalAlpha=Math.min(1,p*3);g.fillStyle='#f4dc8a';g.font='bold 92px serif';g.fillText('CÓ THẬT',0,-10);g.fillText('KHÔNG?',0,90);g.restore();
 hsChips(0);vignette(.45)};
// --- 3. Lớp chính văn: doanh trại Cai Hạ ---
function hsNotes(t,u){g.fillStyle='rgba(255,235,170,.85)';g.font='bold 44px serif';g.textAlign='center';
 for(let i=0;i<12;i++){const side=i%4,ph=((t*.5+i*.17)%1),k=1-ph;let x,y;
  if(side===0){x=lerp(-20,330,ph);y=500+i*18}else if(side===1){x=lerp(740,390,ph);y=520+i*16}else if(side===2){x=360+Math.sin(i)*140;y=lerp(120,420,ph)}else{x=360+Math.cos(i)*160;y=lerp(1100,640,ph)}
  g.globalAlpha=Math.min(1,ph*4)*Math.min(1,(1-ph)*4)*.9;g.fillText(i%2?'♪':'♫',x,y)}g.globalAlpha=1;g.textAlign='left'}
function hsCampBG(t){cnNight11(t,60);cnGround(1070,'night');cnTent6(520,1020,3.2,'#5a5a6a');cnTent6(150,1000,2.4,'#4a4a5a');cnTorch6(330,1040,t,1.4);cnTorch6(640,1060,t,1.2)}
SCENES.hsCamp=(u,t)=>{hsCampBG(t);glow(360,900,300,'255,190,110',.18);hsNotes(t,u);
 fig(250,1200,3.8,{cos:'cn_lubu',emo:'think',tt:t,face:1,arm:.5});fig(520,1200,3.5,{cos:'cn_lady',emo:'neutral',tt:t,face:-1,arm:.3});hsChips(2);vignette(.5)};
SCENES.hsPair=(u,t)=>{hsCampBG(t);glow(360,900,320,'255,190,110',.2);hsNotes(t,u*.4);
 fig(290,1200,4.2,{cos:'cn_lubu',emo:'sad',tt:t,face:1,talk:1,arm:.6});fig(520,1200,3.8,{cos:'cn_lady',emo:'sad',tt:t,face:-1,talk:1,arm:.4});
 if(u>.3){for(let j=0;j<2;j++){const ph=((u-.3)*2.2+j*.5)%1,ex=322,ey=832;g.fillStyle='rgba(150,205,255,.95)';g.beginPath();g.ellipse(ex+ph*4,ey+ph*95,5,8+ph*3,0,0,7);g.fill();g.strokeStyle='rgba(150,205,255,.5)';g.lineWidth=3;g.beginPath();g.moveTo(ex,ey);g.lineTo(ex+ph*4,ey+ph*80);g.stroke()}}
 hsChips(2);vignette(.5)};
// --- 4. Lớp chú giải: sách cuộn, người chú, mộ ---
function hsColumns(x0,y0,w,h,seed,col,n){g.fillStyle=col;for(let c=0;c<n;c++){const x=x0+w-24-c*28;let y=y0+16;const L=6+((seed*7+c*5)%9);for(let r=0;r<L&&y<y0+h-18;r++){const hh=8+((c*3+r*7+seed)%11);g.fillRect(x,y,14,hh);y+=hh+9}}}
SCENES.hsGloss=(u,t)=>{cnRoom(t);cnLantern(360,300,1.2,t);cnPillars();
 const x0=100,y0=360,w=520,h=300;g.fillStyle='rgba(0,0,0,.3)';g.fillRect(x0+10,y0+12,w,h);g.fillStyle='#ead9a6';g.fillRect(x0,y0,w,h);g.fillStyle='#6a4524';g.fillRect(x0-16,y0-14,w+32,24);g.fillRect(x0-16,y0+h-10,w+32,24);
 hsColumns(x0,y0,w,h,3,'rgba(40,24,10,.82)',16);
 // chú thêm bằng mực đỏ, hiện dần
 const k=hk(.2,.8,u);g.save();g.beginPath();g.rect(x0,y0,w*k,h);g.clip();hsColumns(x0+8,y0+4,w*.55,h-8,9,'rgba(176,38,42,.8)',7);g.restore();
 g.fillStyle='#fff';g.strokeStyle='rgba(40,25,10,.85)';g.lineWidth=6;g.font='bold 38px sans-serif';g.textAlign='center';g.strokeText('CHÚ THÊM ĐỜI ĐƯỜNG',360,y0-48);g.fillText('CHÚ THÊM ĐỜI ĐƯỜNG',360,y0-48);g.textAlign='left';
 // mộ nhỏ bên phải
 const m=hk(.5,.9,u);g.globalAlpha=m;g.fillStyle='#6a5a3a';g.beginPath();g.ellipse(560,740,90,36,0,Math.PI,0);g.fill();g.fillStyle='#8a8a90';g.fillRect(546,690,30,56);g.fillRect(540,684,42,10);g.globalAlpha=1;
 fig(210,1200,3.6,{cos:'cn_xuyou',emo:'think',tt:t,face:1,talk:1,arm:.7});hsChips(1);vignette(.45)};
// --- 5. Lớp tuồng 1922 ---
SCENES.hsStage1=(u,t)=>{hsStageBG(t,hk(0,.3,u),0);hsFloorLight();
 g.fillStyle='#7a1414';g.fillRect(150,250,420,150);g.strokeStyle='#c9a24a';g.lineWidth=6;g.strokeRect(150,250,420,150);g.textAlign='center';g.fillStyle='#f4dc8a';g.font='bold 56px serif';g.fillText('BÁ VƯƠNG',360,322);g.fillText('BIỆT CƠ',360,382);
 g.fillStyle='rgba(20,6,6,.8)';g.fillRect(250,420,220,64);g.fillStyle='#fff';g.font='bold 44px sans-serif';g.fillText('1922',360,468);g.textAlign='left';
 fig(220,1190,3.7,{cos:'cn_lady',emo:'smile',tt:t,face:1,talk:1,arm:.6});fig(510,1190,3.8,{cos:'cn_lubu',emo:'neutral',tt:t,face:-1,talk:1,arm:.5});hsChips(0);vignette(.45)};
SCENES.hsDeath=(u,t)=>{hsStageBG(t,1,0);hsFloorLight();
 const x=lerp(520,700,hk(.7,1,u));fig(x,1190,3.8,{cos:'cn_lubu',emo:'shout',tt:t,face:-1,arm:.9,walk:u>.7?1:0,phase:t*8});
 hsNgu(210,1190,3.6,t,u<.55?'dance':'fall',hk(.55,.8,u));hsChips(0);vignette(.45)};
// --- 6. Kết ---
SCENES.hsClose=(u,t)=>{hsStageBG(t,1-hk(0,.55,u),0);
 const k=hk(.45,1,u);g.globalAlpha=k;const gr=g.createLinearGradient(0,540,0,860);gr.addColorStop(0,'rgba(255,225,140,0)');gr.addColorStop(.5,'rgba(255,225,140,.95)');gr.addColorStop(1,'rgba(255,225,140,0)');g.fillStyle=gr;g.fillRect(150,500,420,360);
 g.fillStyle='#e8d29a';g.fillRect(330,420,60,520);g.strokeStyle='#6a4524';g.lineWidth=5;g.strokeRect(330,420,60,520);g.fillStyle='rgba(40,24,10,.8)';for(let i=0;i<7;i++)g.fillRect(352,450+i*64,16,38);g.globalAlpha=1;
 vignette(.45)};
SCENES.hsScale=(u,t)=>{hsStageBG(t,0,0);
 const tilt=Math.sin(t*1.6)*.1+(u>.5?.07:0);g.save();g.translate(360,520);g.fillStyle='#c9a24a';g.fillRect(-6,0,12,360);g.fillRect(-90,350,180,20);g.rotate(tilt);g.fillStyle='#c9a24a';g.fillRect(-250,-8,500,16);
 for(const s of [-1,1]){const x=s*250;g.save();g.translate(x,0);g.rotate(-tilt);g.strokeStyle='#c9a24a';g.lineWidth=3;g.beginPath();g.moveTo(0,0);g.lineTo(-70,150);g.moveTo(0,0);g.lineTo(70,150);g.stroke();g.fillStyle='#6a4524';g.beginPath();g.ellipse(0,150,90,18,0,0,Math.PI);g.fill();
  g.textAlign='center';g.fillStyle='#fff';g.strokeStyle='rgba(40,25,10,.9)';g.lineWidth=6;g.font='bold 40px sans-serif';const L=s<0?['HAY','HƠN']:['XA SỰ','THẬT'];g.strokeText(L[0],0,60);g.fillText(L[0],0,60);g.strokeText(L[1],0,106);g.fillText(L[1],0,106);g.restore()}
 g.restore();vignette(.45)};
// ===== cảnh riêng cho từng câu (mỗi cảnh một lần, ≤3 giây) =====
function hsBig(cos,x,y,s,emo,t,o){fig(x,y,s,Object.assign({cos,emo,tt:t,face:1},o||{}))}
SCENES.hsSiege=(u,t)=>{cnNight11(t,60);cnGround(1070,'night');
 for(let i=0;i<7;i++){cnTent6(60+i*100,880+(i%2)*40,1.1,'#4a4a5a')}
 for(let i=0;i<14;i++){const a=i/14*Math.PI*2,r=lerp(520,300,ease(u)),x=360+Math.cos(a)*r*.75,y=900+Math.sin(a)*r*.35;cnTorch6(x,y,t+i,.7)}
 cnTent6(360,1060,2.6,'#6a5a5a');hsBig('cn_lubu',360,1210,3.4,'shock',t);vignette(.5)};
SCENES.hsDance=(u,t)=>{hsStageBG(t,.6,0);hsFloorLight();fig(610,1150,2.5,{cos:'cn_lubu',emo:'sad',tt:t,face:-1,arm:.3});
 const a=Math.sin(t*5)*1.0;fig(330,1210,4.6,{cos:'cn_lady',emo:'neutral',tt:t,face:1,arm:.8});hsSword(330+58,1210-4.6*58,a,190);
 g.strokeStyle='rgba(255,255,255,.4)';g.lineWidth=6;g.beginPath();g.arc(330+58,1210-4.6*58,190,-Math.PI/2+a-.8,-Math.PI/2+a,false);g.stroke();vignette(.45)};
SCENES.hsFall=(u,t)=>{hsStageBG(t,.4,0);hsFloorLight();fig(540,1190,3.9,{cos:'cn_lubu',emo:'shock',tt:t,face:-1,arm:.9});hsNgu(230,1190,3.6,t,'fall',hk(.1,.8,u));
 g.fillStyle='rgba(255,120,120,'+(.25*hk(.6,1,u))+')';g.fillRect(0,0,720,1280);vignette(.5)};
SCENES.hsFilm=(u,t)=>{g.fillStyle='#0c0a10';g.fillRect(0,0,720,1280);const gr=g.createLinearGradient(360,1100,360,400);gr.addColorStop(0,'rgba(255,240,200,.0)');gr.addColorStop(1,'rgba(255,240,200,.18)');g.fillStyle=gr;g.beginPath();g.moveTo(330,1280);g.lineTo(390,1280);g.lineTo(640,320);g.lineTo(80,320);g.fill();
 g.fillStyle='#e8dfc2';g.fillRect(80,160,560,360);g.strokeStyle='#c9a24a';g.lineWidth=8;g.strokeRect(80,160,560,360);
 g.fillStyle='#3a2a3a';g.beginPath();g.arc(360,300,34,0,7);g.fill();g.fillRect(332,330,56,120);hsSword(430,350,.6+Math.sin(t*5)*.4,110,'#555');
 for(let r=0;r<3;r++)for(let i=0;i<8;i++){const x=40+i*90+(r%2)*40,y=900+r*150;g.fillStyle=`rgba(${20+r*8},14,20,1)`;g.beginPath();g.arc(x,y,40+r*6,0,7);g.fill();g.fillRect(x-48-r*5,y+20,96+r*10,200)}
 vignette(.45)};
SCENES.hsScroll1=(u,t)=>{cnNight11(t,40);g.fillStyle='rgba(8,6,14,.55)';g.fillRect(0,0,720,1280);const n=Math.round(20*ease(hk(0,.8,u))),w=18,x0=360-n*(w+4)/2;
 for(let i=0;i<n;i++){const x=x0+i*(w+4);g.fillStyle='#d8c58a';g.fillRect(x,300,w,600);g.fillStyle='rgba(40,24,10,.75)';for(let r=0;r<9;r++)g.fillRect(x+4,330+r*60+((i*7+r*3)%11),10,28)}
 g.fillStyle='#6a4524';g.fillRect(x0-6,290,n*(w+4)+8,14);g.fillRect(x0-6,896,n*(w+4)+8,14);g.fillStyle='#f4dc8a';g.font='bold 60px serif';g.textAlign='center';g.fillText('SỬ KÝ',360,230);g.textAlign='left';vignette(.5)};
SCENES.hsSongs=(u,t)=>{cnNight11(t,60);cnGround(1070,'night');cnTent6(360,1040,3,'#5a5a6a');
 for(const [x,y] of [[70,1010],[650,1010],[150,800],[580,800]])fig(x,y,1.8,{cos:'cn_wei',emo:'neutral',tt:t,face:x<360?1:-1,talk:1});
 hsNotes(t,u);hsBig('cn_lubu',360,1230,3.6,'shock',t);vignette(.5)};
SCENES.hsDrink=(u,t)=>{cnRoom(t);cnCandle(110,860,t);cnCandle(610,860,t);g.fillStyle='#5a3418';g.fillRect(150,1010,420,26);g.fillRect(190,1036,22,170);g.fillRect(508,1036,22,170);
 g.fillStyle='#8a4a22';g.beginPath();g.ellipse(360,980,40,48,0,0,7);g.fill();g.fillStyle='#e8dfc2';g.beginPath();g.ellipse(450,1000,22,12,0,0,Math.PI);g.fill();
 hsBig('cn_lubu',230,1200,3.7,'think',t,{arm:.5});fig(520,1200,3.4,{cos:'cn_lady',emo:'neutral',tt:t,face:-1,arm:.3});
 const k=Math.sin(u*6)*.3;g.save();g.translate(450,900);g.rotate(-.5+k);g.fillStyle='#8a4a22';g.fillRect(-12,-24,24,40);g.restore();g.strokeStyle='rgba(255,230,160,.8)';g.lineWidth=4;g.beginPath();g.moveTo(436,926);g.lineTo(440,990);g.stroke();vignette(.45)};
SCENES.hsSing=(u,t)=>{cnNight11(t,60);glow(360,600,300,'255,225,170',.3);hsNotes(t,u);hsBig('cn_lubu',360,1340,6.2,'shout',t,{talk:1,arm:.4});vignette(.5)};
SCENES.hsEcho=(u,t)=>{cnSky('dusk',t);cnGround(1060,'dusk');glow(360,700,320,'255,170,190',.35);
 g.fillStyle='rgba(255,190,205,.85)';for(let i=0;i<18;i++){const x=(i*83+t*30)%720,y=(i*131+t*70)%1100;g.beginPath();g.ellipse(x,y,10,5,i,0,7);g.fill()}
 hsBig('cn_lady',360,1340,6.2,'sad',t,{talk:1,arm:.3});vignette(.45)};
SCENES.hsTear=(u,t)=>{cnNight11(t,40);glow(360,700,300,'200,220,255',.25);const s=6.2,x=360,y=1340;hsBig('cn_lubu',x,y,s,'sad',t,{arm:.2});
 for(let j=0;j<3;j++){const ph=((u*2.4)+j*.33)%1,ex=x+7.6*s,ey=y-87.6*s;g.fillStyle='rgba(150,205,255,.95)';g.beginPath();g.ellipse(ex+ph*5,ey+ph*130,6,10+ph*4,0,0,7);g.fill()}vignette(.5)};
SCENES.hsBlank=(u,t)=>{g.fillStyle='#1a1410';g.fillRect(0,0,720,1280);const w=22,x0=60;
 for(let i=0;i<26;i++){const x=x0+i*(w+3),gap=i>=10&&i<=15;g.fillStyle=gap?'rgba(216,197,138,.12)':'#d8c58a';g.fillRect(x,260,w,700);if(!gap){g.fillStyle='rgba(40,24,10,.75)';for(let r=0;r<10;r++)g.fillRect(x+5,290+r*66+((i*7+r*3)%13),12,30)}}
 const f=1-hk(.3,1,u);g.globalAlpha=.55*f;g.fillStyle='#fff';hsSword(360,720,Math.sin(t*5)*.8,230,'#fff');g.beginPath();g.arc(360,430,34,0,7);g.fill();g.globalAlpha=1;
 g.fillStyle='#c9302a';g.font='bold 120px serif';g.textAlign='center';g.globalAlpha=hk(.4,.8,u);g.fillText('?',360,1100);g.globalAlpha=1;g.textAlign='left';vignette(.5)};
SCENES.hsTang=(u,t)=>{cnRoom(t);cnLantern(360,260,1.2,t);g.fillStyle='#5a3418';g.fillRect(90,960,540,24);g.fillRect(130,984,22,200);g.fillRect(568,984,22,200);g.fillStyle='#ead9a6';g.fillRect(200,930,330,34);
 g.strokeStyle='#2a1408';g.lineWidth=5;g.beginPath();g.moveTo(420,1020);g.lineTo(420+Math.sin(t*6)*30,930);g.stroke();hsBig('cn_xuyou',330,1210,3.9,'think',t,{arm:.7});
 g.fillStyle='#fff';g.strokeStyle='rgba(40,25,10,.85)';g.lineWidth=6;g.font='bold 40px sans-serif';g.textAlign='center';g.strokeText('ĐỜI ĐƯỜNG',360,420);g.fillText('ĐỜI ĐƯỜNG',360,420);g.textAlign='left';vignette(.45)};
SCENES.hsTomb=(u,t)=>{cnSky('dusk',t);cnGround(1060,'dusk');g.fillStyle='#4a3a28';g.beginPath();g.ellipse(360,1030,260,90,0,Math.PI,0);g.fill();g.fillStyle='#8a8a90';g.fillRect(330,760,60,190);g.fillRect(316,748,88,20);
 g.strokeStyle='rgba(60,40,20,.6)';g.lineWidth=3;for(let i=0;i<9;i++){g.beginPath();g.moveTo(343+i*5,792+i*0);g.lineTo(343+i*5,930)}g.stroke();
 g.strokeStyle='#3a2a18';g.lineWidth=14;g.beginPath();g.moveTo(600,1100);g.bezierCurveTo(590,800,620,600,540,420);g.stroke();g.strokeStyle='rgba(70,110,60,.8)';g.lineWidth=5;for(let i=0;i<10;i++){g.beginPath();g.moveTo(540-i*10,420+i*12);g.bezierCurveTo(500-i*12,520+Math.sin(t*2+i)*14,490-i*10,700,500-i*10,760+i*14);g.stroke()}
 g.fillStyle='#d8c58a';for(let i=0;i<5;i++){const k=((u*1.4+i*.2)%1);g.globalAlpha=1-k;g.fillRect(150+i*80+Math.sin(i+t*2)*14,900-k*420,16,60);}g.globalAlpha=1;vignette(.45)};
SCENES.hsNote=(u,t)=>{g.fillStyle='#3a2a1a';g.fillRect(0,0,720,1280);const x0=90,y0=260,w=540,h=560;g.fillStyle='#ead9a6';g.fillRect(x0,y0,w,h);g.fillStyle='#6a4524';g.fillRect(x0-14,y0-12,w+28,22);g.fillRect(x0-14,y0+h-10,w+28,22);
 hsColumns(x0,y0,w*.62,h,5,'rgba(40,24,10,.82)',12);const k=hk(.1,.9,u);g.save();g.beginPath();g.rect(x0+w*.6,y0,w*.4*k+4,h);g.clip();hsColumns(x0+w*.6,y0+6,w*.4,h-12,11,'rgba(176,38,42,.85)',6);g.restore();
 g.fillStyle='#b0262a';g.font='bold 70px serif';g.textAlign='center';g.fillText('CHÚ THÊM',360,y0+h+130);g.textAlign='left';vignette(.45)};
SCENES.hsSima=(u,t)=>{cnRoom(t);cnPillars();g.fillStyle='#ead9a6';g.fillRect(150,330,420,280);g.fillStyle='#6a4524';g.fillRect(140,320,440,16);g.fillRect(140,604,440,16);hsColumns(150,330,420,280,2,'rgba(40,24,10,.82)',12);
 g.fillStyle='#f4dc8a';g.strokeStyle='rgba(40,25,10,.9)';g.lineWidth=6;g.font='bold 60px serif';g.textAlign='center';g.strokeText('SỬ KÝ',360,280);g.fillText('SỬ KÝ',360,280);g.textAlign='left';
 hsBig('cn_kongrong',300,1210,4,'think',t,{arm:.6,talk:1});g.fillStyle='#fff';g.strokeStyle='rgba(40,25,10,.85)';g.lineWidth=6;g.font='bold 40px sans-serif';g.textAlign='center';g.strokeText('TƯ MÃ THIÊN',360,700);g.fillText('TƯ MÃ THIÊN',360,700);g.textAlign='left';vignette(.45)};
SCENES.hsTheater=(u,t)=>{g.fillStyle='#1c1426';g.fillRect(0,0,720,1280);g.fillStyle='#7a1414';g.fillRect(60,300,600,620);g.fillStyle='#c9a24a';g.fillRect(40,280,640,30);g.fillRect(40,900,640,24);g.fillStyle='#2a0e0e';g.fillRect(250,520,220,400);
 const o=ease(hk(0,.8,u));g.fillStyle='#9a1c1c';g.fillRect(250,520,110*(1-o),400);g.fillRect(470-110*(1-o),520,110*(1-o),400);glow(360,700,200,'255,200,120',.4*o);
 for(let i=0;i<5;i++){hsLantern(110+i*125,200+(i%2)*30,t,i);}
 for(let i=0;i<10;i++){g.fillStyle='#0a0810';g.beginPath();g.arc(40+i*70,1060+(i%3)*40,34,0,7);g.fill();g.fillRect(6+i*70,1080+(i%3)*40,68,200)}
 g.fillStyle='#f4dc8a';g.font='bold 56px serif';g.textAlign='center';g.fillText('SÂN KHẤU',360,380);g.textAlign='left';vignette(.45)};
SCENES.hsYear=(u,t)=>{g.fillStyle='#6a5a52';g.fillRect(0,0,720,1280);g.strokeStyle='rgba(30,20,16,.35)';g.lineWidth=3;for(let r=0;r<20;r++)for(let c=0;c<6;c++){g.strokeRect(c*130+(r%2)*65-65,r*66,130,66)}
 const p=ease(hk(0,.5,u));g.save();g.translate(360,640);g.rotate(-.03);g.scale(.6+.4*p,.6+.4*p);g.fillStyle='rgba(0,0,0,.35)';g.fillRect(-250,-330,520,700);g.fillStyle='#e9d9a8';g.fillRect(-260,-340,520,700);g.strokeStyle='#8a1818';g.lineWidth=10;g.strokeRect(-240,-320,480,660);
 g.fillStyle='#8a1818';g.textAlign='center';g.font='bold 76px serif';g.fillText('BÁ VƯƠNG',0,-130);g.fillText('BIỆT CƠ',0,-40);g.font='bold 130px serif';g.fillText('1922',0,170);g.font='bold 36px sans-serif';g.fillText('— TUỒNG —',0,260);g.restore();g.textAlign='left';vignette(.45)};
SCENES.hsActors=(u,t)=>{hsStageBG(t,1,0);hsFloorLight();const b=Math.sin(t*3)*.25;fig(230,1190,3.8,{cos:'cn_lady',emo:'smile',tt:t,face:1,bow:.5+b});fig(500,1190,4,{cos:'cn_lubu',emo:'smile',tt:t,face:-1,bow:.5+b});
 g.fillStyle='#fff';g.strokeStyle='rgba(40,25,10,.9)';g.lineWidth=6;g.font='bold 30px sans-serif';g.textAlign='center';for(const [s,x,y] of [['MAI LAN PHƯƠNG',215,520],['DƯƠNG TIỂU LÂU',520,520]]){g.strokeText(s,x,y);g.fillText(s,x,y)}g.textAlign='left';
 g.fillStyle='rgba(255,120,150,.9)';for(let i=0;i<14;i++){const x=(i*61+20)%720,y=(t*160+i*97)%1000;g.beginPath();g.arc(x,y,7,0,7);g.fill()}vignette(.45)};
SCENES.hsDance2=(u,t)=>{g.fillStyle='#0c0810';g.fillRect(0,0,720,1280);g.fillStyle='rgba(255,225,160,.22)';g.beginPath();g.moveTo(280,0);g.lineTo(440,0);g.lineTo(640,1180);g.lineTo(80,1180);g.fill();g.fillStyle='#4a2a16';g.fillRect(0,1150,720,130);
 const a=Math.sin(t*5.5)*1.1;fig(360,1260,5,{cos:'cn_lady',emo:'neutral',tt:t,face:1,arm:.9});hsSword(360+64,1260-5*58,a,230);g.strokeStyle='rgba(255,255,255,.45)';g.lineWidth=7;g.beginPath();g.arc(360+64,1260-5*58,230,-Math.PI/2+a-1,-Math.PI/2+a,false);g.stroke();vignette(.5)};
SCENES.hsFork=(u,t)=>{cnSky('day',t);cnGround(1060,'day');cnMtn6(720,'#7a8a7a',90,3,t);g.fillStyle='#6a4524';g.fillRect(340,520,40,560);
 const sw=hk(0,.5,u);for(const [s,txt,y] of [[-1,'HAY HƠN',600],[1,'XA SỰ THẬT',760]]){g.save();g.translate(360,y);g.rotate(s*.05*sw);g.fillStyle='#c9a24a';const w=300;g.beginPath();if(s<0){g.moveTo(-w,-40);g.lineTo(60,-40);g.lineTo(60,40);g.lineTo(-w,40);g.lineTo(-w-40,0)}else{g.moveTo(-60,-40);g.lineTo(w,-40);g.lineTo(w+40,0);g.lineTo(w,40);g.lineTo(-60,40)}g.fill();g.fillStyle='#2a1408';g.font='bold 36px sans-serif';g.textAlign='center';g.fillText(txt,s*110-(s<0?10:-10),12);g.restore()}g.textAlign='left';vignette(.4)};
SCENES.hsComment=(u,t)=>{hsStageBG(t,0,0);for(let i=0;i<6;i++){const k=((u*.9+i*.17)%1),x=140+(i*97)%460,y=1000-k*620;g.globalAlpha=Math.min(1,k*4)*Math.min(1,(1-k)*4);g.fillStyle='#f4efe0';g.beginPath();g.roundRect(x-70,y-44,140,88,22);g.fill();g.beginPath();g.moveTo(x-20,y+40);g.lineTo(x-34,y+66);g.lineTo(x+8,y+42);g.fill();g.fillStyle='#8a1818';g.font='bold 56px serif';g.textAlign='center';g.fillText(i%2?'?':'...',x,y+18);g.textAlign='left'}g.globalAlpha=1;vignette(.4)};
