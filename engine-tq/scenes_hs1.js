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
