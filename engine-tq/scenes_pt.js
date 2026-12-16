// ===== Series Phong tục Việt: cảnh trong khung ngang 720x405 =====
const PW=720,PH=405;
const PBG={
 room:(t,c)=>{let gr=g.createLinearGradient(0,0,0,PH);gr.addColorStop(0,c&&c[0]||'#f6e8c8');gr.addColorStop(1,c&&c[1]||'#ead2a0');g.fillStyle=gr;g.fillRect(0,0,PW,PH);g.fillStyle='#b27c4a';g.fillRect(0,300,PW,105);g.fillStyle='#8a5a32';g.fillRect(0,296,PW,8);g.fillStyle='rgba(60,30,10,.12)';for(let i=0;i<9;i++)g.fillRect(i*84,304,3,101)},
 night:(t)=>{let gr=g.createLinearGradient(0,0,0,PH);gr.addColorStop(0,'#10183a');gr.addColorStop(1,'#2a2a52');g.fillStyle=gr;g.fillRect(0,0,PW,PH);g.fillStyle='#fff';for(let i=0;i<40;i++){g.globalAlpha=.4+.4*Math.sin(t*2+i);g.fillRect((i*137)%PW,(i*53)%220,2,2)}g.globalAlpha=1;g.fillStyle='#1c1c34';g.fillRect(0,330,PW,75)},
 lake:(t)=>{PBG.night(t);let gr=g.createLinearGradient(0,250,0,PH);gr.addColorStop(0,'#27406a');gr.addColorStop(1,'#16264a');g.fillStyle=gr;g.fillRect(0,250,PW,155);g.strokeStyle='rgba(200,220,255,.35)';g.lineWidth=2;for(let r=0;r<5;r++){g.beginPath();for(let x=0;x<=PW;x+=12){const y=275+r*26+Math.sin(x*.03+t*2+r)*4;x?g.lineTo(x,y):g.moveTo(x,y)}g.stroke()}},
 heaven:(t)=>{let gr=g.createLinearGradient(0,0,0,PH);gr.addColorStop(0,'#bfe0f8');gr.addColorStop(1,'#fdf0c8');g.fillStyle=gr;g.fillRect(0,0,PW,PH);for(let i=0;i<5;i++)PO.cloud([((i*210+t*14)%900)-120,320-(i%3)*80,1+.3*(i%2)])},
 day:(t)=>{let gr=g.createLinearGradient(0,0,0,PH);gr.addColorStop(0,'#cfe8f2');gr.addColorStop(1,'#f4ecd0');g.fillStyle=gr;g.fillRect(0,0,PW,PH);g.fillStyle='#9fb878';g.fillRect(0,320,PW,85)},
 paper:()=>{g.fillStyle='#e8d6a0';g.fillRect(0,0,PW,PH);g.fillStyle='rgba(120,90,40,.1)';for(let i=0;i<14;i++)g.fillRect(0,i*30,PW,2)},
 red:()=>{g.fillStyle='#8a2420';g.fillRect(0,0,PW,PH);g.fillStyle='rgba(255,210,120,.08)';for(let i=0;i<8;i++){g.beginPath();g.arc(90+i*90,70+(i%2)*200,60,0,7);g.fill()}},
 teal:()=>{g.fillStyle='#2f7f78';g.fillRect(0,0,PW,PH);g.fillStyle='rgba(255,255,255,.08)';for(let x=0;x<PW;x+=40)g.fillRect(x,0,2,PH);for(let y=0;y<PH;y+=40)g.fillRect(0,y,PW,2)},
};
const PO={
 cloud:(a)=>{const [x,y,s]=a;g.fillStyle='rgba(255,255,255,.9)';for(const [dx,dy,r] of [[0,0,26],[30,-10,32],[62,0,26],[30,10,30]]){g.beginPath();g.arc(x+dx*s,y+dy*s,r*s,0,7);g.fill()}},
 broom:(a,t)=>{const [x,y,s,ang,sw]=a;g.save();g.translate(x,y);g.rotate((ang||0)+Math.sin(t*6)*(sw||0));g.scale(s||1,s||1);g.fillStyle='#8a5a2a';g.fillRect(-4,-150,8,150);g.fillStyle='#d8a848';g.beginPath();g.moveTo(-16,0);g.lineTo(16,0);g.lineTo(30,48);g.lineTo(-30,48);g.closePath();g.fill();g.strokeStyle='#8a6428';g.lineWidth=2;for(let i=-24;i<=24;i+=8){g.beginPath();g.moveTo(i*.5,2);g.lineTo(i,46);g.stroke()}g.fillStyle='#a8341c';g.fillRect(-18,-6,36,8);g.restore()},
 dust:(a,t)=>{const [x,y,n]=a;g.fillStyle='rgba(120,90,60,.5)';for(let i=0;i<(n||10);i++){const k=(t*.8+i*.13)%1;g.beginPath();g.arc(x+Math.sin(i*2+t*3)*30+k*60,y-k*50,3+(i%3)*2,0,7);g.fill()}},
 pile:(a)=>{const [x,y,s]=a;g.fillStyle='#7a6a52';for(const [dx,dy,r] of [[-30,0,26],[0,-8,32],[32,0,24],[10,-26,20]]){g.beginPath();g.ellipse(x+dx*(s||1),y+dy*(s||1),r*(s||1),r*(s||1)*.7,0,0,7);g.fill()}g.fillStyle='#a89878';g.fillRect(x-14,y-30,16,5)},
 coin:(a,t)=>{const [x,y,r]=a;g.fillStyle='#f0c040';g.strokeStyle='#a87818';g.lineWidth=3;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.stroke();g.fillStyle='#a87818';g.fillRect(x-r*.28,y-r*.28,r*.56,r*.56);g.fillStyle='#f0c040';g.fillRect(x-r*.16,y-r*.16,r*.32,r*.32)},
 coins:(a,t,u)=>{const [x0,y0,x1,y1,n,r]=a;for(let i=0;i<(n||6);i++){const k=Math.min(1,Math.max(0,(u*1.4-i*.1)));const x=lerp(x0,x1,k)+Math.sin(i*3)*20,y=lerp(y0,y1,k)-Math.sin(k*Math.PI)*40;g.globalAlpha=1-k*.3;PO.coin([x,y,r||14],t);g.globalAlpha=1}},
 ingot:(a)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#f0c040';g.strokeStyle='#a87818';g.lineWidth=3;g.beginPath();g.moveTo(-46,-6);g.quadraticCurveTo(-54,-34,-24,-30);g.lineTo(24,-30);g.quadraticCurveTo(54,-34,46,-6);g.lineTo(34,24);g.lineTo(-34,24);g.closePath();g.fill();g.stroke();g.fillStyle='#fbe48a';g.beginPath();g.ellipse(0,-14,26,9,0,0,7);g.fill();g.restore()},
 door:(a,t,u)=>{const [x,y,s,op]=a;const o=op!=null?op:u;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#6a3a1c';g.fillRect(-54,-190,108,190);g.fillStyle='#fbe9c0';g.fillRect(-44,-180,88,180);g.fillStyle='#8a4a22';g.beginPath();g.moveTo(-44,-180);g.lineTo(-44+44*Math.min(1,o)*.9,-170);g.lineTo(-44+44*Math.min(1,o)*.9,-10);g.lineTo(-44,0);g.closePath();g.fill();g.restore()},
 house:(a)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#d8503a';g.beginPath();g.moveTo(-150,-120);g.lineTo(0,-210);g.lineTo(150,-120);g.closePath();g.fill();g.fillStyle='#fbe9c0';g.fillRect(-130,-120,260,120);g.strokeStyle='#6a3a1c';g.lineWidth=5;g.strokeRect(-130,-120,260,120);g.fillStyle='#6a3a1c';g.fillRect(-20,-70,40,70);g.fillStyle='#8ab8d8';g.fillRect(-105,-95,55,45);g.fillRect(50,-95,55,45);g.restore()},
 book:(a,t,u)=>{const [x,y,s,tt]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#4a6a8a';g.fillRect(-70,-95,140,190);g.fillStyle='#3a5470';g.fillRect(-70,-95,14,190);g.fillStyle='#f0e0b0';g.fillRect(-44,-70,100,70);g.fillStyle='#2a1a10';g.font='bold 17px "Noto Serif",serif';g.textAlign='center';const ls=(tt||'SƯU THẦN KÝ').split('|');ls.forEach((l,i)=>g.fillText(l,6,-38+i*22+(ls.length>1?0:14)));g.fillStyle='#f0e0b0';g.fillRect(-40,20,92,6);g.fillRect(-40,38,92,6);g.restore()},
 calendar:(a,t,u)=>{const [x,y,s,lab]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#fff6dc';g.fillRect(-150,-80,300,160);g.fillStyle='#c0382a';g.fillRect(-150,-80,300,36);g.fillStyle='#fff';g.font='bold 22px sans-serif';g.textAlign='center';g.fillText(lab||'TẾT',0,-54);const days=['Mùng 1','Mùng 2','Mùng 3'];for(let i=0;i<3;i++){const on=u*3>i;g.fillStyle=on?'#f0c040':'#e8dab0';g.fillRect(-140+i*95,-34,90,100);g.fillStyle='#3a2410';g.font='bold 22px sans-serif';g.fillText(days[i],-95+i*95,24)}g.restore()},
 shrine:(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#6a2a1c';g.fillRect(-60,-70,120,70);g.fillStyle='#8a3a22';g.beginPath();g.moveTo(-70,-70);g.lineTo(0,-110);g.lineTo(70,-70);g.fill();g.fillStyle='#2a1208';g.fillRect(-46,-62,92,54);g.fillStyle='#f0d0a0';g.beginPath();g.arc(0,-40,10,0,7);g.fill();g.fillStyle='#d8503a';g.fillRect(-12,-30,24,22);g.fillStyle='#3a2410';g.fillRect(-14,-54,28,6);g.fillStyle='rgba(255,200,120,.35)';g.beginPath();g.arc(0,-34,34+Math.sin(t*3)*3,0,7);g.fill();g.fillStyle='#e8e0d0';g.fillRect(-4,0,8,10);g.restore()},
 deity:(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#e8b830';g.beginPath();g.moveTo(-70,0);g.lineTo(-44,-110);g.lineTo(44,-110);g.lineTo(70,0);g.fill();g.fillStyle='#f0d0a0';g.beginPath();g.arc(0,-134,26,0,7);g.fill();g.fillStyle='#2a1a10';g.fillRect(-36,-176,72,14);g.fillRect(-30,-164,60,4);g.fillStyle='#c0382a';for(const dx of [-26,-13,0,13,26]){g.fillRect(dx-2,-162,4,22)}g.fillStyle='#3a2410';g.fillRect(-10,-130,5,3);g.fillRect(5,-130,5,3);g.restore()},
 chain:(a,t)=>{const [x,y,n]=a;g.strokeStyle='#5a5a60';g.lineWidth=5;for(let i=0;i<(n||6);i++){g.beginPath();g.ellipse(x+i*26,y+(i%2)*4,14,8,0,0,7);g.stroke()}},
 zzz:(a,t)=>{const [x,y]=a;g.fillStyle='#fff';g.font='bold 30px sans-serif';g.textAlign='center';for(let i=0;i<3;i++){g.globalAlpha=.4+.6*((t*1.5+i*.33)%1);g.fillText('z',x+i*22,y-i*26-((t*30)%10))}g.globalAlpha=1},
 lantern:(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y+Math.sin(t*2)*3);g.scale(s||1,s||1);g.strokeStyle='#6a1818';g.lineWidth=3;g.beginPath();g.moveTo(0,-60);g.lineTo(0,-36);g.stroke();g.fillStyle='#d8302a';g.beginPath();g.ellipse(0,-6,32,36,0,0,7);g.fill();g.fillStyle='#f0c040';g.fillRect(-14,-44,28,8);g.fillRect(-14,28,28,8);g.restore()},
 arrow:(a,t,u)=>{const [x1,y1,x2,y2,c]=a;const k=Math.min(1,u*2);g.strokeStyle=c||'#d8302a';g.fillStyle=c||'#d8302a';g.lineWidth=8;g.lineCap='round';const x=lerp(x1,x2,k),y=lerp(y1,y2,k);g.beginPath();g.moveTo(x1,y1);g.lineTo(x,y);g.stroke();const an=Math.atan2(y2-y1,x2-x1);g.beginPath();g.moveTo(x,y);g.lineTo(x-22*Math.cos(an-.5),y-22*Math.sin(an-.5));g.lineTo(x-22*Math.cos(an+.5),y-22*Math.sin(an+.5));g.closePath();g.fill()},
 q:(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y+Math.sin(t*3)*4);g.font='bold '+(s||140)+'px serif';g.textAlign='center';g.lineWidth=12;g.strokeStyle='#3a1208';g.strokeText('?',0,0);g.fillStyle='#d8302a';g.fillText('?',0,0);g.restore()},
 bubble:(a,t,u)=>{const [x,y,w,h,str,sz]=a;g.fillStyle='#fff';g.strokeStyle='#3a2410';g.lineWidth=4;g.beginPath();g.roundRect?g.roundRect(x-w/2,y-h/2,w,h,16):g.rect(x-w/2,y-h/2,w,h);g.fill();g.stroke();g.fillStyle='#3a2410';g.font='bold '+(sz||28)+'px "Noto Sans",sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(str,x,y);g.textBaseline='alphabetic'},
 txt:(a,t,u)=>{const p=hk(0,.25,u);g.save();g.textAlign='center';g.globalAlpha=Math.min(1,p*3);g.fillStyle=a[4]||'#fff';g.strokeStyle='rgba(30,16,8,.9)';g.lineWidth=Math.max(5,a[3]/7);g.font='bold '+a[3]+'px "Noto Sans",sans-serif';g.lineJoin='round';g.strokeText(a[0],a[1],a[2]);g.fillText(a[0],a[1],a[2]);g.restore()},
 glow:(a)=>glow(a[0],a[1],a[2],a[3]||'255,200,120',a[4]||.3),
 rect:(a)=>{g.fillStyle=a[4];g.fillRect(a[0],a[1],a[2],a[3])},
 tint:(a)=>{g.fillStyle=a[0];g.fillRect(0,0,PW,PH)},
 grid:(a)=>{const [x,y,w,h,cols]=a;g.strokeStyle='rgba(60,30,10,.35)';g.lineWidth=2;for(let i=0;i<=cols;i++){g.beginPath();g.moveTo(x+i*w/cols,y);g.lineTo(x+i*w/cols,y+h);g.stroke()}},
 tick:(a)=>{const [x,y,s,c]=a;g.strokeStyle=c||'#2a9a4a';g.lineWidth=14*(s||1);g.lineCap='round';g.beginPath();g.moveTo(x-30*(s||1),y);g.lineTo(x-8*(s||1),y+24*(s||1));g.lineTo(x+34*(s||1),y-28*(s||1));g.stroke()},
 cross:(a)=>{const [x,y,s,c]=a;g.strokeStyle=c||'#d8302a';g.lineWidth=14*(s||1);g.lineCap='round';g.beginPath();g.moveTo(x-28*(s||1),y-28*(s||1));g.lineTo(x+28*(s||1),y+28*(s||1));g.moveTo(x+28*(s||1),y-28*(s||1));g.lineTo(x-28*(s||1),y+28*(s||1));g.stroke()},
};
function ptRun(sp,u,t){
 if(sp.cam){const z=1+(sp.cam[0]-1)*ease(u);g.save();g.translate(sp.cam[1],sp.cam[2]);g.scale(z,z);g.translate(-sp.cam[1]-(sp.cam[3]||0)*ease(u),-sp.cam[2])}
 ptRun0(sp,u,t);if(sp.cam)g.restore()}
function fullExtend(){const m=g.getTransform();const y0=Math.round(m.f),y1=Math.round(m.f+m.d*PH);g.save();g.setTransform(1,0,0,1,0,0);
 if(y0>2)g.drawImage(cv,0,y0+1,720,4,0,0,720,y0+1);
 if(y1<1278)g.drawImage(cv,0,y1-26,720,4,0,y1-2,720,1282-y1);
 g.restore()}
function ptRun0(sp,u,t){
 (PBG[sp.bg]||PBG.room)(t,sp.c);
 let _fx=0;
 for(const o of (sp.o||[])){PO[o[0]]&&PO[o[0]](o.slice(1),t,u);if(window.FULL&&!_fx){_fx=1;fullExtend()}}
 for(const f of (sp.f||[])){const [c,x,y,s,emo,op]=f;const o=Object.assign({cos:HC[c]||c,emo:emo||'neutral',tt:t,face:1},op||{});let X=x;if(o.mx!=null)X=lerp(x,o.mx,ease(u));delete o.mx;(typeof o.cos==='string'&&o.cos.startsWith('vn_'))?cfig(X,y,s,o):fig(X,y,s,o)}
 for(const o of (sp.post||[]))PO[o[0]]&&PO[o[0]](o.slice(1),t,u)}

// ===== bổ sung: nền và đồ vật Việt chi tiết hơn =====
function ptTiles(y0,tone){for(let y=y0,r=0;y<PH;y+=26,r++){for(let x=-((r%2)*26);x<PW;x+=52){g.fillStyle=((x/52+r)&1)?(tone&&tone[0]||'#c5573b'):(tone&&tone[1]||'#ead8b4');g.fillRect(x,y,26,26);g.fillStyle='rgba(255,255,255,.18)';g.fillRect(x+8,y+8,10,10)}}g.fillStyle='rgba(0,0,0,.18)';g.fillRect(0,y0,PW,4)}
function ptCouplet(x,y,h,w){g.fillStyle='#b82a1e';g.fillRect(x-(w||26)/2,y,(w||26),h);g.strokeStyle='#e8c050';g.lineWidth=2;g.strokeRect(x-(w||26)/2+3,y+3,(w||26)-6,h-6);g.fillStyle='#e8c050';for(let i=0;i<Math.floor((h-20)/26);i++){g.fillRect(x-6,y+12+i*26,12,3);g.fillRect(x-1.5,y+10+i*26,3,16)}}
PBG.nhaviet=(t,c)=>{let gr=g.createLinearGradient(0,0,0,300);gr.addColorStop(0,c&&c[0]||'#f4e6c4');gr.addColorStop(1,c&&c[1]||'#e8d2a0');g.fillStyle=gr;g.fillRect(0,0,PW,PH);
 g.fillStyle='#5a3220';g.fillRect(0,0,PW,24);g.fillStyle='#8a5230';for(let i=0;i<PW;i+=36)g.fillRect(i+6,6,18,10);
 g.fillStyle='rgba(90,50,30,.35)';g.fillRect(0,230,PW,70);
 // cửa sổ chấn song
 g.fillStyle='#9ac8e0';g.fillRect(250,70,110,120);g.fillStyle='#6a3a22';g.fillRect(244,64,122,8);g.fillRect(244,190,122,8);g.fillRect(244,64,8,134);g.fillRect(358,64,8,134);for(let i=1;i<5;i++)g.fillRect(250+i*22,70,4,120);
 // cột + câu đối
 g.fillStyle='#5a3220';g.fillRect(24,24,34,276);g.fillRect(662,24,34,276);ptCouplet(41,60,170,24);ptCouplet(679,60,170,24);
 g.fillStyle='#3a2014';g.fillRect(22,280,38,20);g.fillRect(660,280,38,20);
 ptTiles(300,c&&c[2])};
PBG.sanvuon=(t,c)=>{let gr=g.createLinearGradient(0,0,0,PH);gr.addColorStop(0,'#bfe0f0');gr.addColorStop(1,'#f6efd2');g.fillStyle=gr;g.fillRect(0,0,PW,PH);
 // nhà mái ngói phía sau
 g.fillStyle='#4a3a38';g.beginPath();g.moveTo(40,150);g.lineTo(130,70);g.lineTo(590,70);g.lineTo(680,150);g.closePath();g.fill();g.strokeStyle='rgba(255,255,255,.12)';g.lineWidth=2;for(let i=0;i<5;i++){g.beginPath();g.moveTo(60+i*8,146-i*16);g.lineTo(660-i*8,146-i*16);g.stroke()}
 g.fillStyle='#f0e0b8';g.fillRect(70,150,580,150);g.fillStyle='#8a3a22';g.fillRect(70,146,580,8);
 for(const [x0,w] of [[105,110],[305,110],[505,110]]){g.fillStyle='#6a3a22';g.fillRect(x0,170,w,130);g.fillStyle='#8a4a2a';g.fillRect(x0+5,175,w/2-7,125);g.fillRect(x0+w/2+2,175,w/2-7,125)}
 g.fillStyle='#8a8070';g.fillRect(0,300,PW,105);for(let i=0;i<16;i++){g.fillStyle='rgba(255,255,255,.12)';g.fillRect(i*48,310+(i%2)*40,40,18)}};
PBG.dem=(t)=>{let gr=g.createLinearGradient(0,0,0,PH);gr.addColorStop(0,'#0e1434');gr.addColorStop(1,'#2a2a52');g.fillStyle=gr;g.fillRect(0,0,PW,PH);g.fillStyle='#fff';for(let i=0;i<50;i++){g.globalAlpha=.3+.5*Math.abs(Math.sin(t*2+i));g.fillRect((i*131)%PW,(i*47)%180,2,2)}g.globalAlpha=1;
 g.fillStyle='#2a2030';g.beginPath();g.moveTo(70,170);g.lineTo(150,100);g.lineTo(570,100);g.lineTo(650,170);g.closePath();g.fill();g.fillStyle='#d8b878';g.fillRect(90,170,540,130);for(const x0 of [130,330,530]){g.fillStyle='#4a2a1c';g.fillRect(x0,190,80,110);g.fillStyle='rgba(255,210,120,.5)';g.fillRect(x0+6,196,68,98)}
 g.fillStyle='#1c1c34';g.fillRect(0,300,PW,105)};
PO.mai=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle='#4a2c1a';g.lineWidth=7;g.lineCap='round';g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-10,-60,6,-110);g.stroke();for(const [x1,y1,x2,y2] of [[0,-50,-40,-90],[4,-80,44,-120],[6,-110,-20,-150],[-6,-70,30,-60]]){g.lineWidth=4;g.beginPath();g.moveTo(x1,y1);g.lineTo(x2,y2);g.stroke()}g.fillStyle=(a[3]||'#f4c430');for(let i=0;i<26;i++){const px=Math.sin(i*5.1)*50,py=-60-((i*37)%100);g.beginPath();g.arc(px,py,5+(i%3),0,7);g.fill()}g.fillStyle='#c8341c';g.fillRect(-26,0,52,30);g.fillStyle='#e8b84a';g.fillRect(-26,0,52,5);g.restore()};
PO.altar=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#5a2418';g.fillRect(-110,-20,220,20);g.fillStyle='#8a2a1c';g.fillRect(-104,-100,208,82);g.fillStyle='#e8b84a';g.fillRect(-104,-100,208,6);g.fillRect(-104,-24,208,6);
 g.fillStyle='#fff';g.fillRect(-18,-190,36,46);g.strokeStyle='#e8b84a';g.lineWidth=4;g.strokeRect(-20,-192,40,50);
 for(const dx of [-70,70]){g.fillStyle='#e8e0d0';g.fillRect(dx-5,-128,10,28);g.fillStyle='rgba(255,200,100,.9)';g.beginPath();g.ellipse(dx,-136+Math.sin(t*9+dx)*1.5,5,9,0,0,7);g.fill()}
 g.fillStyle='#c8a050';g.beginPath();g.ellipse(0,-108,22,8,0,0,7);g.fill();g.fillStyle='#e8a020';g.beginPath();g.arc(-9,-124,8,0,7);g.arc(7,-126,8,0,7);g.fill();g.fillStyle='#4a9a3a';g.beginPath();g.arc(-1,-132,7,0,7);g.fill();g.fillStyle='#d84a3a';g.beginPath();g.arc(16,-118,6,0,7);g.fill();
 g.strokeStyle='rgba(220,220,220,.5)';g.lineWidth=2;for(let i=0;i<3;i++){g.beginPath();g.moveTo(-8,-150);g.bezierCurveTo(-18+Math.sin(t*2+i)*6,-180,4,-200,-6+i*6,-230);g.stroke()}g.restore()};
PO.banhchung=(a)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#3a7a3a';g.fillRect(-34,-34,68,68);g.strokeStyle='#d8e8a0';g.lineWidth=3;g.beginPath();g.moveTo(-34,-12);g.lineTo(34,-12);g.moveTo(-34,12);g.lineTo(34,12);g.moveTo(-12,-34);g.lineTo(-12,34);g.moveTo(12,-34);g.lineTo(12,34);g.stroke();g.restore()};
PO.xacphao=(a,t)=>{const [x,y,w,n]=a;for(let i=0;i<(n||30);i++){g.fillStyle=i%3?'#c8281c':'#e8b030';g.save();g.translate(x+((i*79)%w),y+((i*23)%40));g.rotate(i);g.fillRect(-5,-2,10,4);g.restore()}};
PO.rubglow=(a,t)=>{const [x,y,s]=a;PO.pile([x,y,s]);g.fillStyle='rgba(255,210,90,.55)';const r=30*(s||1)+Math.sin(t*4)*4;g.beginPath();g.arc(x,y-24*(s||1),r,0,7);g.fill();PO.coin([x,y-26*(s||1),12*(s||1)],t)};
PO.pot=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#3a3a40';g.beginPath();g.ellipse(0,-36,52,16,0,0,7);g.fill();g.fillStyle='#4a4a52';g.fillRect(-52,-36,104,36);g.beginPath();g.ellipse(0,0,52,12,0,0,Math.PI);g.fill();g.fillStyle='rgba(255,255,255,.5)';for(let i=0;i<4;i++){const k=(t*.7+i*.25)%1;g.globalAlpha=1-k;g.beginPath();g.arc(-20+i*14+Math.sin(t*3+i)*5,-40-k*60,8+k*10,0,7);g.fill()}g.globalAlpha=1;g.restore()};
PO.horse=(a,t)=>{const [x,y,s,f]=a;g.save();g.translate(x,y);g.scale((f||1)*(s||1),s||1);g.fillStyle='#6a4a30';g.beginPath();g.ellipse(0,-70,70,32,0,0,7);g.fill();g.beginPath();g.ellipse(64,-100,28,18,-.5,0,7);g.fill();g.fillRect(44,-98,24,44);g.fillStyle='#3a2818';for(const dx of [-44,-20,26,50]){g.fillRect(dx,-50,10,50)}g.fillRect(-72,-78,14,8);g.restore()};
PO.table=(a)=>{const [x,y,w]=a;g.fillStyle='#8a5a30';g.fillRect(x-w/2,y-60,w,14);g.fillRect(x-w/2+10,y-46,10,46);g.fillRect(x+w/2-20,y-46,10,46);for(let i=0;i<3;i++){g.fillStyle='#f0e0c0';g.beginPath();g.ellipse(x-w/3+i*w/3,y-66,22,7,0,0,7);g.fill();g.fillStyle=['#d84a3a','#e8a020','#6aa040'][i];g.beginPath();g.ellipse(x-w/3+i*w/3,y-70,14,6,0,0,7);g.fill()}};
PO.hand=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y+Math.sin(t*3)*5);g.scale(s||1,s||1);g.fillStyle='#f4c844';g.beginPath();g.arc(0,0,26,0,7);g.fill();g.fillStyle='#3a2410';g.fillRect(-12,-8,5,5);g.fillRect(7,-8,5,5);g.beginPath();g.arc(0,4,10,0,Math.PI);g.stroke();g.restore()};
PO.sparkle=(a,t)=>{const [x,y,n]=a;g.fillStyle='#ffe890';for(let i=0;i<(n||8);i++){const k=(t*.9+i*.12)%1;g.globalAlpha=1-k;const px=x+Math.sin(i*4.3)*60,py=y-k*50+Math.cos(i*3)*20;g.beginPath();g.moveTo(px,py-7);g.lineTo(px+2,py-2);g.lineTo(px+7,py);g.lineTo(px+2,py+2);g.lineTo(px,py+7);g.lineTo(px-2,py+2);g.lineTo(px-7,py);g.lineTo(px-2,py-2);g.closePath();g.fill()}g.globalAlpha=1};

PO.shout=(a,t,u)=>{const [x,y,r,str]=a;const k=Math.min(1,u*6);g.save();g.translate(x,y);g.scale(.6+.4*k,.6+.4*k);g.rotate(Math.sin(t*30)*.03);g.fillStyle='#fff';g.strokeStyle='#d8201a';g.lineWidth=8;g.beginPath();for(let i=0;i<20;i++){const rr=i%2?r*.72:r;const an=i*Math.PI/10;g.lineTo(Math.cos(an)*rr*2.1,Math.sin(an)*rr*.95)}g.closePath();g.fill();g.stroke();g.fillStyle='#d8201a';g.font='900 '+Math.round(r*.4)+'px "Noto Sans",sans-serif';g.textAlign='center';g.fillText(str,0,r*.16);g.restore()};
PO.rays=(a,t,u)=>{const [x,y,r,c]=a;g.save();g.translate(x,y);g.strokeStyle=c||'rgba(255,230,120,.8)';g.lineWidth=7;g.lineCap='round';for(let i=0;i<14;i++){const an=i*Math.PI/7+Math.sin(t*20)*.02;g.globalAlpha=Math.min(1,u*5);g.beginPath();g.moveTo(Math.cos(an)*r*.8,Math.sin(an)*r*.8);g.lineTo(Math.cos(an)*r*1.25,Math.sin(an)*r*1.25);g.stroke()}g.restore()};
PO.flash=(a,t,u)=>{g.save();g.globalAlpha=Math.max(0,.55*(1-u*4));g.fillStyle=a[0]||'#ff3a2a';g.fillRect(0,0,PW,PH);g.restore()};
PO.excl=(a,t,u)=>{const [x,y,s]=a;const k=Math.min(1,u*8);g.save();g.translate(x,y);g.scale(s*k,s*k);g.fillStyle='#e02a1a';g.strokeStyle='#fff';g.lineWidth=6;g.font='900 110px "Noto Sans",sans-serif';g.textAlign='center';g.strokeText('!',0,0);g.fillText('!',0,0);g.restore()};

// ===== thêm nền và đồ vật mới (mỗi cảnh một bối cảnh riêng) =====
PBG.bep=(t)=>{let gr=g.createLinearGradient(0,0,0,300);gr.addColorStop(0,'#e8d4a8');gr.addColorStop(1,'#d8bc88');g.fillStyle=gr;g.fillRect(0,0,PW,PH);
 g.fillStyle='#8a5a30';g.fillRect(0,0,PW,22);g.fillStyle='#5a3a1c';for(let x=30;x<PW;x+=60){g.fillRect(x,22,6,70)}
 g.fillStyle='#6a4a2a';g.fillRect(430,60,230,16);g.fillRect(450,76,10,130);g.fillRect(630,76,10,130);for(let i=0;i<4;i++){g.fillStyle=['#d8d0c0','#c8584a','#8aa860','#d8b040'][i];g.beginPath();g.ellipse(470+i*52,56,20,8,0,0,7);g.fill()}
 g.fillStyle='#7a5a3a';g.fillRect(40,150,230,150);g.fillStyle='#2a1a10';g.fillRect(60,170,190,110);
 g.fillStyle='rgba(255,140,40,.9)';for(let i=0;i<3;i++){g.beginPath();g.ellipse(100+i*55,262,18,30+Math.sin(t*9+i)*5,0,0,7);g.fill()}
 g.fillStyle='#4a4a52';g.beginPath();g.ellipse(155,168,70,16,0,0,7);g.fill();
 g.strokeStyle='rgba(240,240,240,.6)';g.lineWidth=7;for(let i=0;i<3;i++){const k=(t*.6+i*.33)%1;g.globalAlpha=1-k;g.beginPath();g.moveTo(120+i*30,150);g.bezierCurveTo(100+i*30+Math.sin(t*3+i)*12,110-k*40,150,80-k*40,140+i*20,40-k*30);g.stroke()}g.globalAlpha=1;
 g.fillStyle='#8a7a68';g.fillRect(0,300,PW,105);for(let i=0;i<12;i++){g.fillStyle='rgba(0,0,0,.08)';g.fillRect(i*62,310+(i%2)*30,50,14)}};
PBG.cong=(t)=>{let gr=g.createLinearGradient(0,0,0,PH);gr.addColorStop(0,'#c8e4f4');gr.addColorStop(1,'#f4ecd0');g.fillStyle=gr;g.fillRect(0,0,PW,PH);
 g.fillStyle='#e8d8b0';g.beginPath();g.arc(560,70,34,0,7);g.fill();
 g.fillStyle='#a8c878';g.beginPath();g.ellipse(120,300,260,70,0,Math.PI,0);g.fill();g.beginPath();g.ellipse(560,310,300,90,0,Math.PI,0);g.fill();
 g.fillStyle='#8a4a2a';g.fillRect(250,120,34,190);g.fillRect(436,120,34,190);g.fillStyle='#6a3a22';g.fillRect(236,100,248,24);g.fillStyle='#4a3a38';g.beginPath();g.moveTo(222,100);g.lineTo(360,52);g.lineTo(498,100);g.closePath();g.fill();
 g.fillStyle='#c8341c';g.fillRect(290,120,140,16);g.fillStyle='#e8c050';g.font='bold 14px serif';g.textAlign='center';g.fillText('XUÂN',360,132);
 g.fillStyle='#b89868';g.fillRect(0,300,PW,105);g.fillStyle='rgba(255,255,255,.18)';g.beginPath();g.ellipse(360,345,150,22,0,0,7);g.fill()};
PBG.pho=(t)=>{let gr=g.createLinearGradient(0,0,0,PH);gr.addColorStop(0,'#ffe4c0');gr.addColorStop(1,'#f4c898');g.fillStyle=gr;g.fillRect(0,0,PW,PH);
 for(let i=0;i<8;i++){const x=40+i*92;g.strokeStyle='#8a2a1c';g.lineWidth=3;g.beginPath();g.moveTo(0,40);g.quadraticCurveTo(x,70,PW,40);g.stroke();g.fillStyle='#d8301f';g.beginPath();g.ellipse(x,66+Math.sin(i)*6,13,17,0,0,7);g.fill();g.fillStyle='#f2b84a';g.fillRect(x-6,46+Math.sin(i)*6,12,4)}
 const cols=['#c8586a','#d8a030','#6a9ac8'];for(let i=0;i<3;i++){const x=70+i*240;g.fillStyle='#7a4a2a';g.fillRect(x,170,180,12);g.fillStyle=cols[i];g.fillRect(x+6,120,168,50);g.fillStyle='#fff';g.fillRect(x+20,134,30,22);g.fillRect(x+70,134,30,22);g.fillRect(x+120,134,30,22);g.fillStyle='#5a3220';g.fillRect(x+4,182,8,118);g.fillRect(x+168,182,8,118)}
 g.fillStyle='#b8a888';g.fillRect(0,300,PW,105);g.fillStyle='rgba(255,255,255,.2)';for(let i=0;i<8;i++)g.fillRect(i*95,340,60,6)};
PBG.triều=(t)=>{let gr=g.createLinearGradient(0,0,0,PH);gr.addColorStop(0,'#ffe9a8');gr.addColorStop(1,'#fff6dc');g.fillStyle=gr;g.fillRect(0,0,PW,PH);
 for(let i=0;i<4;i++)PO.cloud([((i*230+t*10)%900)-120,330-(i%2)*50,1.1]);
 g.fillStyle='#c8341c';for(const x of[60,150,570,660]){g.fillRect(x-16,60,32,240);g.fillStyle='#e8b830';g.fillRect(x-22,56,44,12);g.fillRect(x-22,292,44,12);g.fillStyle='#c8341c'}
 g.fillStyle='#e8b830';g.beginPath();g.moveTo(230,130);g.lineTo(360,60);g.lineTo(490,130);g.closePath();g.fill();g.fillStyle='#d8a020';g.fillRect(250,130,220,16);
 g.fillStyle='#c8341c';g.fillRect(250,146,220,154);g.fillStyle='#e8b830';for(let i=0;i<5;i++)g.fillRect(262+i*44,160,32,110);
 g.fillStyle='#f0d890';g.fillRect(0,300,PW,105);g.fillStyle='rgba(255,255,255,.4)';for(let i=0;i<6;i++){g.beginPath();g.ellipse(60+i*120,345+(i%2)*14,60,12,0,0,7);g.fill()}};
PBG.khach=(t)=>{let gr=g.createLinearGradient(0,0,0,300);gr.addColorStop(0,'#f6e2bc');gr.addColorStop(1,'#ecd0a0');g.fillStyle=gr;g.fillRect(0,0,PW,PH);
 g.fillStyle='#6a2a1c';g.fillRect(0,0,PW,20);
 g.fillStyle='#fff';g.fillRect(70,70,150,100);g.strokeStyle='#8a5a30';g.lineWidth=8;g.strokeRect(70,70,150,100);g.fillStyle='#9ac898';g.fillRect(80,100,130,60);g.fillStyle='#e8c050';g.beginPath();g.arc(180,92,12,0,7);g.fill();
 g.fillStyle='#5a3a24';g.fillRect(460,90,200,16);g.fillRect(470,106,180,200);g.fillStyle='#7a5030';g.fillRect(480,116,80,180);g.fillRect(570,116,70,180);g.fillStyle='#e8c050';g.fillRect(545,200,8,24);g.fillRect(578,200,8,24);
 g.fillStyle='#b8523a';g.fillRect(260,200,200,70);g.fillRect(250,230,24,50);g.fillRect(446,230,24,50);g.fillStyle='#c86a4a';g.fillRect(270,190,180,30);
 g.fillStyle='#a8825a';g.fillRect(0,300,PW,105);for(let i=0;i<9;i++){g.fillStyle='rgba(0,0,0,.08)';g.fillRect(i*80,300,4,105)}};
PBG.sang=(t)=>{let gr=g.createLinearGradient(0,0,0,PH);gr.addColorStop(0,'#ffcf8a');gr.addColorStop(.6,'#ffe9b8');gr.addColorStop(1,'#cfe8b0');g.fillStyle=gr;g.fillRect(0,0,PW,PH);
 g.fillStyle='#ffd25a';g.beginPath();g.arc(360,250,70+Math.sin(t*2)*3,0,7);g.fill();g.fillStyle='rgba(255,210,90,.3)';g.beginPath();g.arc(360,250,120,0,7);g.fill();
 g.fillStyle='#9ac868';g.beginPath();g.ellipse(100,330,300,80,0,Math.PI,0);g.fill();g.beginPath();g.ellipse(620,340,320,90,0,Math.PI,0);g.fill();
 g.fillStyle='#b89868';g.fillRect(0,330,PW,75)};
PO.sofa=(a)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#8a3a2a';g.fillRect(-110,-80,220,50);g.fillStyle='#a8483a';g.fillRect(-124,-60,34,60);g.fillRect(90,-60,34,60);g.fillRect(-110,-36,220,36);g.restore()};
PO.teatable=(a)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#6a4228';g.fillRect(-60,-44,120,10);g.fillRect(-50,-34,8,34);g.fillRect(42,-34,8,34);g.fillStyle='#f4efe4';g.beginPath();g.ellipse(-20,-52,14,6,0,0,7);g.ellipse(20,-52,14,6,0,0,7);g.fill();g.restore()};
PO.lixi=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y+Math.sin(t*3)*4);g.rotate(Math.sin(t*2)*.1);g.scale(s||1,s||1);g.fillStyle='#d8301f';g.fillRect(-18,-28,36,56);g.fillStyle='#f2b84a';g.fillRect(-18,-28,36,10);g.beginPath();g.arc(0,2,9,0,7);g.fill();g.restore()};
PO.rooster=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#d8582a';g.beginPath();g.ellipse(0,-30,24,18,0,0,7);g.fill();g.beginPath();g.ellipse(18,-52,10,12,0,0,7);g.fill();g.fillStyle='#e8c030';g.beginPath();g.moveTo(26,-52);g.lineTo(38,-48);g.lineTo(26,-46);g.fill();g.fillStyle='#c8201a';g.fillRect(14,-66,8,8);g.fillStyle='#3a2a1a';g.fillRect(-4,-14,3,14);g.fillRect(6,-14,3,14);g.fillStyle='#2a6a8a';g.beginPath();g.moveTo(-22,-36);g.lineTo(-44,-62-Math.sin(t*5)*4);g.lineTo(-18,-24);g.fill();g.restore()};
PO.rain=(a,t)=>{g.strokeStyle='rgba(120,160,200,.6)';g.lineWidth=2;for(let i=0;i<40;i++){const x=(i*37)%PW,y=((i*53+t*240)%PH);g.beginPath();g.moveTo(x,y);g.lineTo(x-4,y+14);g.stroke()}};
PO.fall=(a,t,u)=>{const [x,y0,y1,ang]=a;const y=y0+(y1-y0)*Math.min(1,u*1.2);PO.broom([x,y,1.1,(ang||0)+u*3,0],t)};
PO.litter=(a,t)=>{const [x,y,w,n]=a;const cols=['#e8453a','#f2b84a','#4aa8d8','#7ac860','#d86ab8','#ffffff'];for(let i=0;i<n;i++){const r=((i*7919)%1000)/1000,q=((i*104729)%1000)/1000;const px=x+(r-.5)*w,py=y+q*26;g.save();g.translate(px,py);g.rotate(r*6);g.fillStyle=cols[i%6];if(i%3==0){g.beginPath();g.moveTo(-7,-5);g.lineTo(7,-3);g.lineTo(-2,6);g.fill()}else g.fillRect(-6,-4,12,8);g.restore()}};

// ===== Tập 13: gương trong nhà =====
function _floor(c1,c2,y=300){g.fillStyle=c1;g.fillRect(0,y,PW,PH-y);g.fillStyle=c2;for(let i=0;i<10;i++)g.fillRect(i*80,y,3,PH-y)}
PBG.ngu=(t)=>{let gr=g.createLinearGradient(0,0,0,300);gr.addColorStop(0,'#f2e2c8');gr.addColorStop(1,'#e6cfa8');g.fillStyle=gr;g.fillRect(0,0,PW,PH);
 g.fillStyle='#fff';g.fillRect(500,50,150,110);g.strokeStyle='#8a5a30';g.lineWidth=7;g.strokeRect(500,50,150,110);g.fillStyle='#bfe0f0';g.fillRect(506,56,138,98);g.fillStyle='#e8b8a8';g.fillRect(500,40,40,130);g.fillRect(610,40,40,130);_floor('#b08a60','rgba(0,0,0,.08)')};
PBG.ngudem=(t)=>{let gr=g.createLinearGradient(0,0,0,PH);gr.addColorStop(0,'#141a38');gr.addColorStop(1,'#242c52');g.fillStyle=gr;g.fillRect(0,0,PW,PH);
 g.fillStyle='#0c1228';g.fillRect(500,50,150,110);g.fillStyle='#e8e8ff';g.beginPath();g.arc(590,90,18,0,7);g.fill();g.fillStyle='#141a38';g.beginPath();g.arc(598,86,16,0,7);g.fill();
 g.strokeStyle='#3a4478';g.lineWidth=7;g.strokeRect(500,50,150,110);g.fillStyle='rgba(180,190,255,.07)';g.beginPath();g.moveTo(500,160);g.lineTo(650,160);g.lineTo(520,405);g.lineTo(340,405);g.fill();_floor('#1c2240','rgba(255,255,255,.04)')};
PBG.tho=(t)=>{let gr=g.createLinearGradient(0,0,0,300);gr.addColorStop(0,'#7a2418');gr.addColorStop(1,'#5a1a12');g.fillStyle=gr;g.fillRect(0,0,PW,PH);
 g.fillStyle='#e8b84a';g.fillRect(0,0,PW,14);for(let i=0;i<3;i++){g.fillStyle='#c8341c';g.beginPath();g.ellipse(70+i*40,60,13,17,0,0,7);g.fill();g.fillStyle='#e8b84a';g.fillRect(64+i*40,40,12,4)}_floor('#3a2418','rgba(255,255,255,.05)')};
PBG.cauthang=(t)=>{PBG.khach(t);g.fillStyle='#6a4228';for(let i=0;i<7;i++){g.fillRect(40+i*34,300-i*36,34,i*36+10);}g.fillStyle='#8a5a34';for(let i=0;i<7;i++)g.fillRect(40+i*34,300-i*36,34,8);g.strokeStyle='#4a2a18';g.lineWidth=6;g.beginPath();g.moveTo(40,250);g.lineTo(280,10);g.stroke()};
// gương: kind = me (bóng người), flame (hai ngọn lửa), door, altar, stairs, plant, empty, mirror
PO.mirror=(a,t)=>{const [x,y,w,h,kind,opt]=a;const o=opt||{};g.save();g.translate(x,y);
 g.fillStyle='#8a5a2a';g.fillRect(-w/2-8,-h-8,w+16,h+16);let gr=g.createLinearGradient(-w/2,-h,w/2,0);gr.addColorStop(0,'#e4f2fb');gr.addColorStop(1,'#a8c8dc');g.fillStyle=o.dark?'#2a3560':gr;g.fillRect(-w/2,-h,w,h);
 g.save();g.beginPath();g.rect(-w/2,-h,w,h);g.clip();
 const cx=0,by=-8;
 if(kind=='me'){g.fillStyle=o.dark?'#0a0f26':'#6a7a90';g.beginPath();g.ellipse(cx,-h*.62,w*.17,h*.13,0,0,7);g.fill();g.fillRect(cx-w*.2,-h*.5,w*.4,h*.5);
  const bl=(Math.sin(t*3)>.9)?0:1;g.fillStyle=o.dark?'#fff':'#e8f2ff';if(bl){g.beginPath();g.arc(cx-w*.06,-h*.63,w*.025,0,7);g.arc(cx+w*.06,-h*.63,w*.025,0,7);g.fill()}}
 else if(kind=='flame'){for(const dx of[-w*.22,w*.22]){g.fillStyle='rgba(255,140,40,.95)';g.beginPath();g.ellipse(dx,-h*.3,w*.1,h*.2+Math.sin(t*9+dx)*4,0,0,7);g.fill();g.fillStyle='#ffe070';g.beginPath();g.ellipse(dx,-h*.26,w*.05,h*.1,0,0,7);g.fill()}}
 else if(kind=='door'){g.fillStyle='#7a4a28';g.fillRect(-w*.22,-h*.85,w*.44,h*.85);g.fillStyle='#e8c050';g.fillRect(w*.1,-h*.4,6,10)}
 else if(kind=='altar'){g.fillStyle='#8a2a1c';g.fillRect(-w*.3,-h*.4,w*.6,h*.3);g.fillStyle='#e8b84a';g.fillRect(-w*.3,-h*.4,w*.6,5);g.fillStyle='rgba(255,200,100,.9)';g.beginPath();g.ellipse(-w*.18,-h*.5,4,8,0,0,7);g.ellipse(w*.18,-h*.5,4,8,0,0,7);g.fill()}
 else if(kind=='stairs'){g.fillStyle='#7a5030';for(let i=0;i<5;i++)g.fillRect(-w*.35+i*w*.14,-h*.15-i*h*.14,w*.14,h*.15+i*h*.14)}
 else if(kind=='plant'){g.fillStyle='#4a9a3a';for(let i=0;i<5;i++){g.beginPath();g.ellipse(-w*.2+i*w*.1,-h*.5-(i%2)*h*.1,w*.07,h*.18,i-2,0,7);g.fill()}g.fillStyle='#b8683a';g.fillRect(-w*.12,-h*.3,w*.24,h*.22)}
 else if(kind=='mirror'){g.strokeStyle='#8a5a2a';g.lineWidth=4;for(let i=0;i<4;i++){const s=1-i*.22;g.strokeRect(-w*s/2,-h*(.5+s/2),w*s,h*s)}}
 g.fillStyle='rgba(255,255,255,.35)';g.beginPath();g.moveTo(-w/2,-h);g.lineTo(-w/2+w*.25,-h);g.lineTo(-w/2,-h+h*.4);g.fill();
 g.restore();if(o.crack){g.strokeStyle='rgba(60,60,80,.8)';g.lineWidth=2;g.beginPath();g.moveTo(0,-h);g.lineTo(-10,-h*.6);g.lineTo(14,-h*.4);g.lineTo(-6,0);g.stroke()}
 if(o.leg!==false){g.fillStyle='#6a4220';g.fillRect(-w*.35,0,10,18);g.fillRect(w*.35-10,0,10,18)}g.restore()};
PO.bed=(a,t)=>{const [x,y,s,o]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);const d=o&&o.dark;g.fillStyle=d?'#3a2a40':'#8a5a30';g.fillRect(-120,-70,12,70);g.fillRect(108,-50,12,50);g.fillStyle=d?'#4a4a80':'#d8c098';g.fillRect(-110,-36,220,36);g.fillStyle=d?'#5a60a0':'#e86a5a';g.fillRect(-100,-52,200,26);g.fillStyle=d?'#c8d0f0':'#fff';g.beginPath();g.ellipse(-80,-58,26,10,0,0,7);g.fill();g.restore()};
PO.stairs=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#6a4228';for(let i=0;i<6;i++)g.fillRect(i*30,-i*28-8,30,i*28+8);g.fillStyle='#8a5a34';for(let i=0;i<6;i++)g.fillRect(i*30,-i*28-8,30,6);g.restore()};
PO.incense=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#d8a050';g.fillRect(-14,-14,28,14);g.fillStyle='#8a4a20';for(const dx of[-6,0,6])g.fillRect(dx-1,-50,2,36);g.fillStyle='#ff6a30';for(const dx of[-6,0,6]){g.beginPath();g.arc(dx,-50,2,0,7);g.fill()}g.strokeStyle='rgba(240,240,240,.55)';g.lineWidth=3;for(const dx of[-6,0,6]){g.beginPath();g.moveTo(dx,-52);g.bezierCurveTo(dx+10*Math.sin(t*2),-70,dx-10,-85,dx+8*Math.sin(t*2+1),-105);g.stroke()}g.restore()};
PO.dressing=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#8a5a30';g.fillRect(-60,-46,120,10);g.fillRect(-52,-36,8,36);g.fillRect(44,-36,8,36);g.fillStyle='#c8e4f4';g.beginPath();g.ellipse(0,-84,26,32,0,0,7);g.fill();g.strokeStyle='#8a5a30';g.lineWidth=5;g.stroke();g.restore()};
PO.wardrobe=(a,t,u)=>{const [x,y,s,open]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#7a5030';g.fillRect(-60,-190,120,190);g.fillStyle=open?'#2a1a10':'#c8e4f4';g.fillRect(-52,-182,48,174);g.fillRect(4,-182,48,174);if(!open){g.fillStyle='rgba(255,255,255,.4)';g.fillRect(-48,-178,10,100);g.fillRect(8,-178,10,100)}g.restore()};
PO.plantpot=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#b8683a';g.fillRect(-18,-30,36,30);g.fillStyle='#4a9a3a';for(let i=0;i<6;i++){g.beginPath();g.ellipse(-20+i*8,-52-(i%3)*8,8,22,(i-3)*.25,0,7);g.fill()}g.restore()};
PO.painting=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#8a5a2a';g.fillRect(-46,-62,92,62);g.fillStyle='#bfe0f0';g.fillRect(-40,-56,80,50);g.fillStyle='#7ac060';g.beginPath();g.moveTo(-40,-6);g.lineTo(-10,-34);g.lineTo(20,-14);g.lineTo(40,-30);g.lineTo(40,-6);g.fill();g.fillStyle='#ffd25a';g.beginPath();g.arc(20,-42,7,0,7);g.fill();g.restore()};
PO.lightsw=(a,t)=>{const [x,y,on]=a;g.save();if(on){g.fillStyle='rgba(255,240,170,.28)';g.fillRect(0,0,PW,PH)}g.restore()};

// ===== làm đẹp (14/12/2026, tập 13) =====
PBG.khach=(t)=>{let gr=g.createLinearGradient(0,0,0,300);gr.addColorStop(0,'#f8e6c4');gr.addColorStop(1,'#ecd0a0');g.fillStyle=gr;g.fillRect(0,0,PW,PH);
 g.fillStyle='#d8b886';g.fillRect(0,205,PW,100);g.fillStyle='#b8905e';g.fillRect(0,203,PW,5);
 g.fillStyle='#6a2a1c';g.fillRect(0,0,PW,20);g.fillStyle='#8a3a28';g.fillRect(0,20,PW,5);
 g.fillStyle='#fff';g.fillRect(70,70,150,100);g.strokeStyle='#8a5a30';g.lineWidth=8;g.strokeRect(70,70,150,100);g.fillStyle='#9ac898';g.fillRect(80,100,130,60);g.fillStyle='#bfe0e8';g.fillRect(80,80,130,30);g.fillStyle='#e8c050';g.beginPath();g.arc(180,100,10,0,7);g.fill();
 g.fillStyle='#4a2c1a';g.fillRect(440,100,220,14);g.fillStyle='#5a3a24';g.fillRect(450,114,200,190);g.fillStyle='#7a5030';g.fillRect(460,124,86,170);g.fillRect(554,124,86,170);g.fillStyle='#8a6038';g.fillRect(466,130,74,70);g.fillRect(560,130,74,70);g.fillStyle='#e8c050';g.fillRect(540,200,8,26);g.fillRect(552,200,8,26);
 g.fillStyle='#fff6dc';g.beginPath();g.moveTo(360,20);g.lineTo(380,20);g.lineTo(386,56);g.lineTo(354,56);g.fill();g.fillStyle='rgba(255,240,180,.25)';g.beginPath();g.ellipse(367,60,70,34,0,0,7);g.fill();
 g.fillStyle='#a8825a';g.fillRect(0,300,PW,105);for(let i=0;i<9;i++){g.fillStyle='rgba(0,0,0,.07)';g.fillRect(i*80,300,3,105)}
 g.fillStyle='rgba(120,40,30,.35)';g.beginPath();g.ellipse(300,352,190,26,0,0,7);g.fill();g.fillStyle='rgba(255,230,170,.35)';g.beginPath();g.ellipse(300,350,170,20,0,0,7);g.fill()};
PBG.khach2=(t)=>{let gr=g.createLinearGradient(0,0,0,300);gr.addColorStop(0,'#fbeccd');gr.addColorStop(1,'#efd6a8');g.fillStyle=gr;g.fillRect(0,0,PW,PH);
 g.fillStyle='#d6b888';g.fillRect(0,215,PW,90);g.fillStyle='#b8905e';g.fillRect(0,213,PW,5);g.fillStyle='#6a2a1c';g.fillRect(0,0,PW,20);
 g.fillStyle='#bfe4f4';g.fillRect(250,60,200,130);g.fillStyle='#e8f6d0';g.fillRect(250,150,200,40);g.fillStyle='#7ab860';g.beginPath();g.ellipse(300,190,60,26,0,Math.PI,0);g.ellipse(400,190,70,34,0,Math.PI,0);g.fill();
 g.strokeStyle='#7a5030';g.lineWidth=8;g.strokeRect(250,60,200,130);g.beginPath();g.moveTo(350,60);g.lineTo(350,190);g.stroke();
 g.fillStyle='#d8607a';g.beginPath();g.moveTo(232,52);g.lineTo(270,52);g.lineTo(262,200);g.lineTo(232,200);g.fill();g.beginPath();g.moveTo(468,52);g.lineTo(430,52);g.lineTo(438,200);g.lineTo(468,200);g.fill();
 g.fillStyle='#4a2c1a';g.fillRect(236,44,246,10);
 g.fillStyle='#5a3a24';g.fillRect(540,150,150,10);g.fillRect(552,160,6,140);g.fillRect(672,160,6,140);g.fillStyle='#7a5030';g.fillRect(540,236,150,8);
 for(const [vx,vc] of [[570,'#c8586a'],[610,'#6a9ac8'],[650,'#e8b040']]){g.fillStyle=vc;g.fillRect(vx-10,118,20,32);g.beginPath();g.ellipse(vx,118,10,5,0,0,7);g.fill()}
 g.fillStyle='#fff';g.fillRect(90,86,100,76);g.strokeStyle='#8a5a30';g.lineWidth=6;g.strokeRect(90,86,100,76);g.fillStyle='#d8b878';g.fillRect(98,94,84,60);g.fillStyle='#8a5a3a';g.beginPath();g.arc(140,118,12,0,7);g.fill();g.fillRect(126,128,28,24);
 g.fillStyle='#a8825a';g.fillRect(0,300,PW,105);for(let i=0;i<9;i++){g.fillStyle='rgba(0,0,0,.07)';g.fillRect(i*80,300,3,105)}
 g.fillStyle='rgba(255,246,200,.28)';g.beginPath();g.moveTo(250,300);g.lineTo(450,300);g.lineTo(520,405);g.lineTo(160,405);g.fill()};
PBG.cauthang=(t)=>{PBG.khach(t);g.fillStyle='#6a4228';for(let i=0;i<7;i++){g.fillRect(40+i*34,300-i*36,34,i*36+10);}g.fillStyle='#8a5a34';for(let i=0;i<7;i++)g.fillRect(40+i*34,300-i*36,34,8);
 g.strokeStyle='#a8703c';g.lineWidth=7;g.beginPath();g.moveTo(40,232);g.lineTo(278,16);g.stroke();g.lineWidth=4;g.strokeStyle='#8a5a34';for(let i=0;i<7;i++){g.beginPath();g.moveTo(52+i*34,300-i*36);g.lineTo(52+i*34,230-i*36+0);g.stroke()}};
PO.sofa=(a)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);
 g.fillStyle='rgba(60,30,10,.18)';g.beginPath();g.ellipse(0,0,130,9,0,0,7);g.fill();
 g.fillStyle='#8a3a2a';g.beginPath();g.roundRect(-118,-100,236,70,14);g.fill();
 g.fillStyle='#a8483a';g.beginPath();g.roundRect(-136,-70,40,70,12);g.fill();g.beginPath();g.roundRect(96,-70,40,70,12);g.fill();
 g.fillStyle='#c25a48';g.beginPath();g.roundRect(-96,-52,96,40,10);g.fill();g.beginPath();g.roundRect(0,-52,96,40,10);g.fill();
 g.fillStyle='#e8b84a';g.beginPath();g.roundRect(-84,-86,36,34,8);g.fill();
 g.fillStyle='#5a3a24';g.fillRect(-120,-4,12,8);g.fillRect(108,-4,12,8);g.restore()};
PO.dtable=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);
 g.fillStyle='rgba(60,30,10,.2)';g.beginPath();g.ellipse(0,0,96,8,0,0,7);g.fill();
 g.fillStyle='#6a4228';g.fillRect(-84,-58,168,10);g.fillStyle='#8a5a34';g.fillRect(-84,-58,168,4);g.fillRect(-74,-48,10,48);g.fillRect(64,-48,10,48);
 g.fillStyle='#f4e8d0';g.fillRect(-72,-52,144,8);
 const bowl=(bx,c)=>{g.fillStyle='#fafafa';g.beginPath();g.moveTo(bx-16,-66);g.lineTo(bx+16,-66);g.quadraticCurveTo(bx+14,-52,bx,-52);g.quadraticCurveTo(bx-14,-52,bx-16,-66);g.fill();g.fillStyle=c;g.beginPath();g.ellipse(bx,-66,15,4,0,0,7);g.fill();g.strokeStyle='#c8605a';g.lineWidth=2;g.beginPath();g.moveTo(bx-16,-62);g.lineTo(bx+16,-62);g.stroke()};
 bowl(-44,'#f8f2e2');bowl(0,'#d8884a');bowl(44,'#8ac060');
 g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=3;for(const bx of[-44,0,44]){g.beginPath();g.moveTo(bx-3,-72);g.quadraticCurveTo(bx-9,-84+Math.sin((t||0)*3+bx)*2,bx-2,-96);g.stroke()}
 g.fillStyle='#6a3a1c';g.fillRect(58,-62,3,18);g.fillRect(64,-62,3,18);g.restore()};
PO.door=(a,t,u)=>{const [x,y,s,op]=a;const o=op!=null?op:(u||0);g.save();g.translate(x,y);g.scale(s||1,s||1);
 g.fillStyle='#5a3418';g.fillRect(-58,-196,116,196);
 let gr=g.createLinearGradient(0,-190,0,0);gr.addColorStop(0,'#bfe4f4');gr.addColorStop(.62,'#f6f0cc');gr.addColorStop(.63,'#8ac060');gr.addColorStop(1,'#6aa04a');g.fillStyle=gr;g.fillRect(-46,-186,92,186);
 g.fillStyle='#f4c860';g.beginPath();g.arc(20,-140,12,0,7);g.fill();
 const k=Math.min(1,o);g.fillStyle='#8a4a22';g.beginPath();g.moveTo(-46,-186);g.lineTo(-46+46*k*.85,-172);g.lineTo(-46+46*k*.85,-14);g.lineTo(-46,0);g.closePath();g.fill();
 g.strokeStyle='#6a3416';g.lineWidth=2;g.strokeRect(-46+3,-172,Math.max(8,46*k*.85-6),70);g.strokeRect(-46+3,-90,Math.max(8,46*k*.85-6),70);
 g.fillStyle='#e8c050';g.beginPath();g.arc(-46+46*k*.85-8,-92,3.5,0,7);g.fill();
 g.fillStyle='#4a2a14';g.fillRect(-60,0,120,6);g.restore()};
PO.mirror=(a,t)=>{const [x,y,w,h,kind,opt]=a;const o=opt||{};g.save();g.translate(x,y);
 g.fillStyle='rgba(60,30,10,.16)';g.beginPath();g.ellipse(0,2,w*.6,7,0,0,7);g.fill();
 g.fillStyle='#6a4220';g.beginPath();g.roundRect(-w/2-10,-h-10,w+20,h+20,10);g.fill();
 g.strokeStyle='#e0b050';g.lineWidth=2.5;g.beginPath();g.roundRect(-w/2-5,-h-5,w+10,h+10,7);g.stroke();
 let gr=g.createLinearGradient(-w/2,-h,w/2,0);gr.addColorStop(0,o.dark?'#34406e':'#eef8ff');gr.addColorStop(1,o.dark?'#1c2548':'#a8c8dc');g.fillStyle=gr;g.fillRect(-w/2,-h,w,h);
 g.save();g.beginPath();g.rect(-w/2,-h,w,h);g.clip();g.globalAlpha=.92;
 if(kind=='me'){g.fillStyle=o.dark?'#0a0f26':'#6a7a90';g.beginPath();g.ellipse(0,-h*.62,w*.17,h*.13,0,0,7);g.fill();g.beginPath();g.moveTo(-w*.24,0);g.quadraticCurveTo(-w*.2,-h*.5,0,-h*.5);g.quadraticCurveTo(w*.2,-h*.5,w*.24,0);g.fill();
  const bl=(Math.sin(t*3)>.9)?0:1;g.fillStyle=o.dark?'#fff':'#e8f2ff';if(bl){g.beginPath();g.arc(-w*.06,-h*.63,w*.025,0,7);g.arc(w*.06,-h*.63,w*.025,0,7);g.fill()}}
 else if(kind=='flame'){for(const dx of[-w*.22,w*.22]){g.fillStyle='rgba(255,140,40,.95)';g.beginPath();g.ellipse(dx,-h*.3,w*.1,h*.2+Math.sin(t*9+dx)*4,0,0,7);g.fill();g.fillStyle='#ffe070';g.beginPath();g.ellipse(dx,-h*.26,w*.05,h*.1,0,0,7);g.fill()}}
 else if(kind=='door'){g.fillStyle='#d8c8a0';g.fillRect(-w*.3,-h*.9,w*.6,h*.9);g.fillStyle='#8a5a30';g.fillRect(-w*.24,-h*.84,w*.48,h*.84);g.fillStyle='#6a4220';g.strokeStyle='#6a4220';g.strokeRect(-w*.18,-h*.78,w*.36,h*.32);g.strokeRect(-w*.18,-h*.4,w*.36,h*.32);g.fillStyle='#e8c050';g.fillRect(w*.12,-h*.42,5,9)}
 else if(kind=='altar'){g.fillStyle='#8a2a1c';g.fillRect(-w*.3,-h*.4,w*.6,h*.3);g.fillStyle='#e8b84a';g.fillRect(-w*.3,-h*.4,w*.6,5);g.fillStyle='rgba(255,200,100,.9)';g.beginPath();g.ellipse(-w*.18,-h*.5,4,8,0,0,7);g.ellipse(w*.18,-h*.5,4,8,0,0,7);g.fill()}
 else if(kind=='stairs'){g.fillStyle='#7a5030';for(let i=0;i<5;i++)g.fillRect(-w*.35+i*w*.14,-h*.15-i*h*.14,w*.14,h*.15+i*h*.14)}
 else if(kind=='plant'){g.fillStyle='#4a9a3a';for(let i=0;i<5;i++){g.beginPath();g.ellipse(-w*.2+i*w*.1,-h*.5-(i%2)*h*.1,w*.07,h*.18,i-2,0,7);g.fill()}g.fillStyle='#b8683a';g.fillRect(-w*.12,-h*.3,w*.24,h*.22)}
 else{g.fillStyle='rgba(255,236,170,.55)';g.fillRect(w*.12,-h*.7,w*.3,h*.38);g.fillStyle='rgba(140,200,120,.5)';g.fillRect(-w*.4,-h*.22,w*.8,h*.2)}
 g.globalAlpha=1;
 const sh=((t||0)*.12)%1;g.fillStyle='rgba(255,255,255,.22)';for(const [o1,wd] of [[.0,.16],[.26,.07]]){const bx=-w/2+(o1+sh*.15)*w*1.2;g.beginPath();g.moveTo(bx,-h);g.lineTo(bx+wd*w,-h);g.lineTo(bx+wd*w-w*.35,0);g.lineTo(bx-w*.35,0);g.fill()}
 g.restore();if(o.crack){g.strokeStyle='rgba(60,60,80,.8)';g.lineWidth=2;g.beginPath();g.moveTo(0,-h);g.lineTo(-10,-h*.6);g.lineTo(14,-h*.4);g.lineTo(-6,0);g.stroke()}
 if(o.leg!==false){g.fillStyle='#5a3818';g.fillRect(-w*.35,8,10,14);g.fillRect(w*.35-10,8,10,14)}g.restore()};
// gương nhìn nghiêng (đối nhau): dir 1 = mặt kính quay sang phải
PO.mside=(a,t)=>{const [x,y,h,dir]=a;g.save();g.translate(x,y);
 g.fillStyle='rgba(60,30,10,.18)';g.beginPath();g.ellipse(dir*10,3,34,7,0,0,7);g.fill();
 g.fillStyle='#6a4220';g.beginPath();g.roundRect(-9,-h-8,18,h+16,5);g.fill();
 g.strokeStyle='#e0b050';g.lineWidth=2;g.beginPath();g.moveTo(dir*9,-h-4);g.lineTo(dir*9,4);g.stroke();
 let gr=g.createLinearGradient(0,-h,0,0);gr.addColorStop(0,'#f2fbff');gr.addColorStop(1,'#a8c8dc');g.fillStyle=gr;g.fillRect(dir>0?9:-14,-h,5,h);
 g.fillStyle='#5a3818';g.fillRect(-12,8,24,10);g.restore()};
PO.bounce=(a,t)=>{const [x1,x2,yt,yb]=a;const n=7;const pts=[];for(let i=0;i<=n;i++)pts.push([i%2?x2:x1,yt+(yb-yt)*i/n]);
 g.save();g.lineJoin='round';g.strokeStyle='rgba(255,224,120,.28)';g.lineWidth=12;g.beginPath();pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.stroke();
 g.strokeStyle='#ffe58a';g.lineWidth=3.5;g.beginPath();pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.stroke();
 const u=((t||0)*.5)%1*n,i=Math.min(n-1,Math.floor(u)),f=u-i;const px=pts[i][0]+(pts[i+1][0]-pts[i][0])*f,py=pts[i][1]+(pts[i+1][1]-pts[i][1])*f;
 g.fillStyle='#fff';g.beginPath();g.arc(px,py,7,0,7);g.fill();g.fillStyle='rgba(255,240,180,.5)';g.beginPath();g.arc(px,py,14,0,7);g.fill();
 for(const p of pts.slice(1,-1)){g.fillStyle='rgba(255,255,255,.9)';g.beginPath();g.arc(p[0],p[1],5,0,7);g.fill()}g.restore()};
PO.quyt=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);
 g.strokeStyle='#8a5a30';g.lineWidth=3;g.beginPath();g.moveTo(-14,-34);g.quadraticCurveTo(-4,-62,0,-34);g.moveTo(14,-34);g.quadraticCurveTo(4,-62,0,-34);g.stroke();
 g.fillStyle='#e8c070';g.beginPath();g.moveTo(-22,-34);g.lineTo(22,-34);g.lineTo(18,0);g.lineTo(-18,0);g.closePath();g.fill();
 for(const [qx,qy] of [[-10,-20],[10,-20],[0,-8],[-12,-6],[12,-6]]){g.fillStyle='#f08a1c';g.beginPath();g.arc(qx,qy,9,0,7);g.fill();g.fillStyle='#4a9a3a';g.fillRect(qx-1,qy-11,3,4)}g.restore()};

// ===== Tập 19: con giáp =====
const CHI=['TÝ','SỬU','DẦN','MÃO','THÌN','TỴ','NGỌ','MÙI','THÂN','DẬU','TUẤT','HỢI'];
PO.animal=(a,t)=>{const [kind,x,y,s,f,o]=a;const op=o||{};g.save();g.translate(x,y+(op.hop?-Math.abs(Math.sin(t*8))*10:0));g.scale((f||1)*(s||1),s||1);
 const eye=(ex,ey,r)=>{g.fillStyle='#fff';g.beginPath();g.arc(ex,ey,r*1.5,0,7);g.fill();g.fillStyle='#2a1a10';g.beginPath();g.arc(ex+r*.3,ey,r,0,7);g.fill()};
 const leg=(lx,ly,w,h,c)=>{g.fillStyle=c;g.fillRect(lx,ly,w,h)};
 if(kind=='meo'){const c=op.c||'#e8a030';leg(-22,-14,7,14,c);leg(-8,-14,7,14,c);leg(10,-14,7,14,c);leg(22,-14,7,14,c);
  g.strokeStyle=c;g.lineWidth=9;g.lineCap='round';g.beginPath();g.moveTo(-28,-34);g.quadraticCurveTo(-56,-40,-46,-78+Math.sin(t*3)*4);g.stroke();
  g.fillStyle=c;g.beginPath();g.ellipse(0,-32,32,19,0,0,7);g.fill();g.beginPath();g.arc(32,-52,17,0,7);g.fill();
  g.beginPath();g.moveTo(20,-64);g.lineTo(22,-86);g.lineTo(34,-68);g.fill();g.beginPath();g.moveTo(36,-68);g.lineTo(46,-86);g.lineTo(48,-62);g.fill();
  g.fillStyle='#b86a18';for(const sx of[-14,-2,10]){g.fillRect(sx,-50,4,14)}
  eye(28,-54,2.6);eye(40,-54,2.6);g.fillStyle='#e8607a';g.beginPath();g.arc(48,-47,2.5,0,7);g.fill();
  g.strokeStyle='#3a2410';g.lineWidth=1.5;g.beginPath();g.moveTo(44,-46);g.lineTo(62,-50);g.moveTo(44,-44);g.lineTo(62,-42);g.stroke()}
 else if(kind=='chuot'){const c='#9a9aa4';g.strokeStyle='#d8a0a0';g.lineWidth=3;g.lineCap='round';g.beginPath();g.moveTo(-22,-12);g.quadraticCurveTo(-46,-4,-52,-24+Math.sin(t*4)*3);g.stroke();
  leg(-12,-6,5,6,c);leg(8,-6,5,6,c);g.fillStyle=c;g.beginPath();g.ellipse(0,-15,23,13,0,0,7);g.fill();g.beginPath();g.ellipse(24,-18,13,10,0,0,7);g.fill();
  g.beginPath();g.moveTo(34,-26);g.lineTo(46,-17);g.lineTo(34,-10);g.fill();g.fillStyle='#d8a0a0';g.beginPath();g.arc(18,-30,8,0,7);g.fill();g.fillStyle=c;g.beginPath();g.arc(18,-29,5,0,7);g.fill();
  g.fillStyle='#2a1a10';g.beginPath();g.arc(30,-21,2.2,0,7);g.fill();g.beginPath();g.arc(46,-17,2.4,0,7);g.fill()}
 else if(kind=='tho'){const c='#f6f2ee';leg(-16,-12,8,12,c);leg(8,-12,8,12,c);
  g.fillStyle=c;g.strokeStyle='#cfc6bc';g.lineWidth=2;g.beginPath();g.ellipse(0,-26,26,18,0,0,7);g.fill();g.stroke();g.beginPath();g.arc(-26,-28,8,0,7);g.fill();g.stroke();g.beginPath();g.arc(26,-42,13,0,7);g.fill();g.stroke();
  for(const [ex,er] of[[18,-.2],[28,.15]]){g.save();g.translate(ex,-52);g.rotate(er);g.fillStyle=c;g.beginPath();g.ellipse(0,-17,5,18,0,0,7);g.fill();g.stroke();g.fillStyle='#f0a8b4';g.beginPath();g.ellipse(0,-17,2.5,12,0,0,7);g.fill();g.restore()}
  eye(30,-44,2.4);g.fillStyle='#e8607a';g.beginPath();g.arc(38,-39,2.2,0,7);g.fill()}
 else if(kind=='trau'||kind=='bo'){const tr=kind=='trau',c=tr?'#4c4c56':'#b07a42';leg(-36,-30,12,30,c);leg(-14,-30,12,30,c);leg(14,-30,12,30,c);leg(34,-30,12,30,c);
  g.strokeStyle=c;g.lineWidth=6;g.lineCap='round';g.beginPath();g.moveTo(-48,-56);g.quadraticCurveTo(-64,-44,-58,-22+Math.sin(t*3)*3);g.stroke();
  g.fillStyle=c;g.beginPath();g.ellipse(0,-48,52,28,0,0,7);g.fill();g.beginPath();g.ellipse(56,-52,19,15,.3,0,7);g.fill();
  if(!tr){g.fillStyle='#f4e8d4';g.beginPath();g.ellipse(14,-50,14,10,0,0,7);g.fill()}
  g.strokeStyle=tr?'#d8d4c4':'#f4ecd8';g.lineWidth=6;g.beginPath();if(tr){g.moveTo(52,-64);g.quadraticCurveTo(30,-84,22,-66)}else{g.moveTo(52,-64);g.quadraticCurveTo(48,-84,56,-86)}g.stroke();
  g.fillStyle=c;g.beginPath();g.ellipse(44,-60,8,4,-.4,0,7);g.fill();eye(60,-58,2.6);g.fillStyle=tr?'#2a2a30':'#7a4a22';g.beginPath();g.ellipse(70,-47,6,5,0,0,7);g.fill()}
 g.restore()};
PO.phone=(a,t,u)=>{const [x,y,s,kind,lab,col]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#22252c';g.beginPath();g.roundRect?g.roundRect(-60,-110,120,220,16):g.rect(-60,-110,120,220);g.fill();
 g.fillStyle='#eaf4ff';g.fillRect(-52,-96,104,188);g.fillStyle='#3a6ea8';g.fillRect(-52,-96,104,24);g.fillStyle='#fff';g.font='bold 15px "Noto Sans",sans-serif';g.textAlign='center';g.fillText(lab||'NĂM MÃO',0,-79);
 if(kind){PO.animal([kind,0,34,1.25,1,{}],t)}g.fillStyle='#22252c';g.beginPath();g.arc(0,100,4,0,7);g.fill();g.restore()};
PO.wheel=(a,t,u)=>{const [x,y,r,hi,o]=a;const op=o||{};g.save();g.translate(x,y);g.rotate((op.spin||0)*Math.PI*2*(u||0));
 const n=op.n==-1?Math.max(1,Math.ceil((u||0)*1.6*12)):(op.n==null?12:op.n);
 for(let i=0;i<12;i++){const a0=(i-.5)*Math.PI/6-Math.PI/2,a1=(i+.5)*Math.PI/6-Math.PI/2;const on=i<n;
  g.fillStyle=i==hi?'#f4c430':(on?(i%2?'#d8683c':'#e89a4a'):'rgba(255,255,255,.25)');g.strokeStyle='#4a2410';g.lineWidth=i==hi?7:3;g.beginPath();g.moveTo(0,0);g.arc(0,0,r,a0,a1);g.closePath();g.fill();g.stroke();
  if(on){const am=(i)*Math.PI/6-Math.PI/2;g.save();g.translate(Math.cos(am)*r*.74,Math.sin(am)*r*.74);g.rotate(-(op.spin||0)*Math.PI*2*(u||0));g.fillStyle='#3a1208';g.font='900 '+Math.round(r*.115)+'px "Noto Sans",sans-serif';g.textAlign='center';g.fillText(CHI[i],0,r*.04);g.restore()}}
 g.fillStyle='#fff6dc';g.strokeStyle='#4a2410';g.lineWidth=4;g.beginPath();g.arc(0,0,r*.22,0,7);g.fill();g.stroke();
 if(op.arc){g.strokeStyle='#d8201a';g.fillStyle='#d8201a';g.lineWidth=9;g.lineCap='round';const k=Math.min(1,(u||0)*2);g.beginPath();g.arc(0,0,r*1.12,-Math.PI/2-Math.PI/6*1.0-.15,-Math.PI/2-Math.PI/6*1.0-.15-Math.PI*1.7*k,true);g.stroke()}
 g.restore()};
PO.clock=(a,t,u)=>{const [x,y,r,hi,hour]=a;g.save();g.translate(x,y);
 for(let i=0;i<12;i++){const a0=(2*i-1)/24*Math.PI*2-Math.PI/2,a1=(2*i+1)/24*Math.PI*2-Math.PI/2;g.fillStyle=i==hi?'#f4c430':(i%2?'#f4e4c0':'#ead2a0');g.strokeStyle='#4a2410';g.lineWidth=i==hi?7:3;g.beginPath();g.moveTo(0,0);g.arc(0,0,r,a0,a1);g.closePath();g.fill();g.stroke();
  const am=2*i/24*Math.PI*2-Math.PI/2;g.fillStyle='#3a1208';g.font='900 '+Math.round(r*.15)+'px "Noto Sans",sans-serif';g.textAlign='center';g.fillText(CHI[i],Math.cos(am)*r*.72,Math.sin(am)*r*.72+r*.05)}
 g.strokeStyle='#4a2410';g.lineWidth=6;g.beginPath();g.arc(0,0,r,0,7);g.stroke();
 if(hour!=null){const ah=hour/24*Math.PI*2-Math.PI/2;g.strokeStyle='#c8201a';g.lineWidth=8;g.lineCap='round';g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(ah)*r*.9,Math.sin(ah)*r*.9);g.stroke()}
 g.fillStyle='#4a2410';g.beginPath();g.arc(0,0,8,0,7);g.fill();g.restore()};
PO.gate=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#e8b830';g.strokeStyle='#8a5a10';g.lineWidth=4;
 g.fillRect(-120,-190,30,190);g.strokeRect(-120,-190,30,190);g.fillRect(90,-190,30,190);g.strokeRect(90,-190,30,190);
 g.beginPath();g.moveTo(-150,-190);g.lineTo(0,-250);g.lineTo(150,-190);g.lineTo(130,-170);g.lineTo(-130,-170);g.closePath();g.fill();g.stroke();
 g.fillStyle='rgba(255,246,200,.55)';g.fillRect(-90,-170,180,170);g.fillStyle='#c8201a';g.font='900 22px "Noto Sans",sans-serif';g.textAlign='center';g.fillText('CỬA TRỜI',0,-195);
 for(let i=0;i<3;i++)PO.cloud([-100+i*70,-20,.6]);g.restore()};
PO.lua=(a,t)=>{const [x0,x1,y,rows]=a;for(let r=0;r<(rows||3);r++){const yy=y+r*34;g.strokeStyle=r%2?'#6ab04a':'#7cc055';g.lineWidth=4;g.lineCap='round';for(let x=x0+(r%2)*9;x<x1;x+=18){const sw=Math.sin(t*2+x*.05+r)*3;g.beginPath();g.moveTo(x,yy);g.quadraticCurveTo(x+sw,yy-22,x+sw*2+6,yy-40);g.stroke();g.fillStyle='#e8c030';g.beginPath();g.ellipse(x+sw*2+7,yy-42,3,7,.4,0,7);g.fill()}}};
PO.bolua=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#b8884a';g.beginPath();g.moveTo(-50,0);g.lineTo(-40,-70);g.lineTo(40,-70);g.lineTo(50,0);g.closePath();g.fill();g.strokeStyle='#7a5226';g.lineWidth=3;for(let i=-2;i<=2;i++){g.beginPath();g.moveTo(i*18,0);g.lineTo(i*16,-70);g.stroke()}for(let j=1;j<4;j++){g.beginPath();g.moveTo(-48+j*2,-j*17);g.lineTo(48-j*2,-j*17);g.stroke()}
 g.fillStyle='#e8c030';g.beginPath();g.ellipse(0,-72,42,14,0,0,7);g.fill();g.restore()};
PO.plow=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);PO.animal(['trau',0,0,1,1,{}],t);g.strokeStyle='#6a4228';g.lineWidth=5;g.beginPath();g.moveTo(-50,-46);g.lineTo(-130,-30);g.stroke();g.fillStyle='#6a4228';g.beginPath();g.moveTo(-130,-30);g.lineTo(-170,-70);g.lineTo(-160,-74);g.lineTo(-118,-36);g.fill();g.fillStyle='#8a8a92';g.beginPath();g.moveTo(-130,-30);g.lineTo(-150,-2);g.lineTo(-112,-12);g.fill();g.restore()};
PO.relic=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#d8c49c';g.strokeStyle='#7a6038';g.lineWidth=4;g.beginPath();g.moveTo(-80,-70);g.lineTo(60,-86);g.lineTo(88,-20);g.lineTo(34,30);g.lineTo(-66,22);g.closePath();g.fill();g.stroke();
 g.strokeStyle='#5a4220';g.lineWidth=4;g.lineCap='round';for(const [x1,y1,x2,y2] of[[-50,-50,-20,-52],[-35,-60,-32,-20],[0,-60,30,-62],[14,-64,14,-30],[-50,-10,10,-8],[-30,-14,-28,12],[30,-30,60,-28],[44,-32,46,0]]){g.beginPath();g.moveTo(x1,y1);g.lineTo(x2,y2);g.stroke()}g.restore()};
PO.timeline=(a,t,u)=>{const [x,y,w,marks]=a;g.strokeStyle='#4a2410';g.lineWidth=6;g.lineCap='round';g.beginPath();g.moveTo(x-w/2,y);g.lineTo(x+w/2,y);g.stroke();g.beginPath();g.moveTo(x+w/2-16,y-14);g.lineTo(x+w/2,y);g.lineTo(x+w/2-16,y+14);g.stroke();
 marks.forEach(([p,lab,c],i)=>{const px=x-w/2+p*w;g.fillStyle=c||'#d8302a';g.beginPath();g.arc(px,y,13,0,7);g.fill();g.fillStyle='#3a1208';g.font='900 28px "Noto Sans",sans-serif';g.textAlign='center';g.fillText(lab,px,y+(i%2?58:-30))})};
PO.baby=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#f4b6c4';g.beginPath();g.ellipse(0,-30,40,30,0,0,7);g.fill();g.fillStyle='#fff';g.fillRect(-30,-34,60,10);g.fillStyle='#fbe0c4';g.beginPath();g.arc(-26,-48,20,0,7);g.fill();g.fillStyle='#2a1a10';g.beginPath();g.arc(-32,-50,2.4,0,7);g.arc(-20,-50,2.4,0,7);g.fill();g.beginPath();g.arc(-26,-42,5,0,Math.PI);g.stroke();g.restore()};
PO.scroll=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#f0e0b4';g.strokeStyle='#7a5a28';g.lineWidth=4;g.fillRect(-120,-80,240,160);g.strokeRect(-120,-80,240,160);g.fillStyle='#8a5a28';g.fillRect(-132,-90,264,16);g.fillRect(-132,74,264,16);g.strokeStyle='rgba(90,60,20,.45)';g.lineWidth=3;for(const i of[0,4]){g.beginPath();g.moveTo(-90,-48+i*26);g.lineTo(90-(i%2)*30,-48+i*26);g.stroke()}g.restore()};
PO.zwall=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#7a4a22';g.fillRect(-100,-130,200,130);g.fillStyle='#fff2d0';g.fillRect(-92,-122,184,114);const cols=['#e8a030','#9a9aa4','#4c4c56','#f6f2ee','#d8683c','#b07a42'];for(let i=0;i<12;i++){const cx=-66+(i%4)*44,cy=-98+Math.floor(i/4)*36;g.fillStyle=cols[i%6];g.beginPath();g.arc(cx,cy,13,0,7);g.fill();if(i%3==0){g.beginPath();g.moveTo(cx-12,cy-6);g.lineTo(cx-8,cy-20);g.lineTo(cx-1,cy-10);g.fill();g.beginPath();g.moveTo(cx+12,cy-6);g.lineTo(cx+8,cy-20);g.lineTo(cx+1,cy-10);g.fill()}else if(i%3==1){g.beginPath();g.arc(cx-11,cy-11,6,0,7);g.arc(cx+11,cy-11,6,0,7);g.fill()}else{g.beginPath();g.ellipse(cx-6,cy-20,3,10,-.2,0,7);g.ellipse(cx+6,cy-20,3,10,.2,0,7);g.fill()}g.fillStyle='#2a1a10';g.beginPath();g.arc(cx-4,cy-1,1.8,0,7);g.arc(cx+4,cy-1,1.8,0,7);g.fill()}g.restore()};
PO.sheet=(a,t,u)=>{const [x,y,s,kind,lab,col]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#fffaf0';g.strokeStyle='#8a6a38';g.lineWidth=3;g.fillRect(-60,-80,120,160);g.strokeRect(-60,-80,120,160);g.fillStyle='#c8201a';g.font='900 26px "Noto Sans",sans-serif';g.textAlign='center';g.fillText(lab||'MÃO',0,-50);
 if(kind=='chi'){g.strokeStyle='#3a2410';g.lineWidth=3;for(let r=0;r<5;r++)for(let c=0;c<3;c++){g.beginPath();g.moveTo(-40+c*30,-30+r*22);g.lineTo(-28+c*30,-22+r*22);g.moveTo(-28+c*30,-30+r*22);g.lineTo(-40+c*30,-18+r*22);g.stroke()}}
 else if(kind)PO.animal([kind,0,60,.95,1,{c:'#f0b830'}],t);g.restore()};
PO.pen=(a,t)=>{const [x,y,s,ang]=a;g.save();g.translate(x,y);g.rotate(ang||-.6);g.scale(s||1,s||1);g.fillStyle='#d8302a';g.fillRect(-4,-60,8,56);g.fillStyle='#f4d8a0';g.beginPath();g.moveTo(-4,-4);g.lineTo(4,-4);g.lineTo(0,10);g.fill();g.restore()};
PO.lich=(a,t)=>{const [x,y,s,lab,sub]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#fff6dc';g.strokeStyle='#8a5a28';g.lineWidth=4;g.fillRect(-110,-100,220,200);g.strokeRect(-110,-100,220,200);g.fillStyle='#c0382a';g.fillRect(-110,-100,220,40);g.fillStyle='#fff';g.font='bold 24px "Noto Sans",sans-serif';g.textAlign='center';g.fillText(sub||'LỊCH',0,-71);g.fillStyle='#3a1208';g.font='900 40px "Noto Sans",sans-serif';g.fillText(lab||'NĂM',0,10);g.fillStyle='rgba(90,60,20,.4)';for(let i=0;i<3;i++)g.fillRect(-70,34+i*18,140,5);g.restore()};
// ===== Tập 19 bản 2: đầu con giáp + thêm vài con toàn thân =====
PO.head=(a,t)=>{const [kind,x,y,s,lab]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);
 const C=(cx,cy,r,col,st)=>{g.fillStyle=col;g.beginPath();g.arc(cx,cy,r,0,7);g.fill();if(st){g.strokeStyle=st;g.lineWidth=3;g.stroke()}};
 const eyes=(dx,dy)=>{C(-dx,dy,5,'#fff');C(dx,dy,5,'#fff');C(-dx,dy,2.6,'#2a1a10');C(dx,dy,2.6,'#2a1a10')};
 const tri=(x1,y1,x2,y2,x3,y3,col)=>{g.fillStyle=col;g.beginPath();g.moveTo(x1,y1);g.lineTo(x2,y2);g.lineTo(x3,y3);g.fill()};
 const K={chuot:'#9a9aa4',trau:'#4c4c56',ho:'#e8903a',meo:'#e8a030',tho:'#f6f2ee',rong:'#5aa86a',ran:'#7aa84a',ngua:'#9a6a3a',de:'#efe8dc',khi:'#a8743a',ga:'#fffaf0',cho:'#c89a5a',lon:'#f4b0bc',voi:'#8a8f9a',ca:'#4a8ad0',bo:'#b07a42'}[kind]||'#ccc';
 if(kind=='chuot'){C(-26,-26,14,K);C(26,-26,14,K);C(-26,-26,8,'#e8a0a8');C(26,-26,8,'#e8a0a8');C(0,0,34,K);eyes(12,-6);C(0,12,5,'#d07080')}
 else if(kind=='trau'||kind=='bo'){g.strokeStyle='#e8e0cc';g.lineWidth=8;g.lineCap='round';g.beginPath();g.moveTo(-26,-24);g.quadraticCurveTo(-52,-30,-44,-54);g.moveTo(26,-24);g.quadraticCurveTo(52,-30,44,-54);g.stroke();C(0,0,34,K);g.fillStyle=kind=='trau'?'#2a2a30':'#7a4a22';g.beginPath();g.ellipse(0,16,20,13,0,0,7);g.fill();eyes(14,-8)}
 else if(kind=='ho'){C(-24,-26,11,K);C(24,-26,11,K);C(0,0,34,K);g.fillStyle='#4a2410';for(const sx of[-16,-4,8,20])g.fillRect(sx,-30,4,14);eyes(12,-4);C(0,10,5,'#e8607a')}
 else if(kind=='meo'){tri(-32,-12,-26,-48,-8,-28,K);tri(32,-12,26,-48,8,-28,K);C(0,0,34,K);g.fillStyle='#b86a18';for(const sx of[-10,0,10])g.fillRect(sx-2,-34,4,13);eyes(12,-4);C(0,10,4,'#e8607a')}
 else if(kind=='tho'){g.fillStyle=K;g.strokeStyle='#cfc6bc';g.lineWidth=3;for(const sx of[-14,14]){g.beginPath();g.ellipse(sx,-46,8,26,0,0,7);g.fill();g.stroke();g.fillStyle='#f0a8b4';g.beginPath();g.ellipse(sx,-46,4,18,0,0,7);g.fill();g.fillStyle=K}C(0,0,34,K,'#cfc6bc');eyes(12,-4);C(0,10,4,'#e8607a')}
 else if(kind=='rong'){tri(-24,-22,-30,-56,-10,-30,'#f0d060');tri(24,-22,30,-56,10,-30,'#f0d060');C(0,0,34,K);g.strokeStyle='#f0d060';g.lineWidth=3;g.beginPath();g.moveTo(-30,14);g.quadraticCurveTo(-56,16,-50,34);g.moveTo(30,14);g.quadraticCurveTo(56,16,50,34);g.stroke();g.fillStyle='#3a8a4a';g.beginPath();g.ellipse(0,15,22,13,0,0,7);g.fill();C(-8,15,2.4,'#1a3a20');C(8,15,2.4,'#1a3a20');eyes(13,-8)}
 else if(kind=='ran'){C(0,0,32,K);g.fillStyle='#4a6a20';for(const [dx,dy] of[[-14,-14],[0,-20],[14,-14]])C(dx,dy,4,'#4a6a20');eyes(11,-4);g.strokeStyle='#d8302a';g.lineWidth=3;g.beginPath();g.moveTo(0,16);g.lineTo(0,34);g.lineTo(-6,42);g.moveTo(0,34);g.lineTo(6,42);g.stroke()}
 else if(kind=='ngua'){g.fillStyle='#4a2a10';g.beginPath();g.ellipse(0,-30,18,22,0,0,7);g.fill();tri(-24,-24,-28,-50,-8,-30,K);tri(24,-24,28,-50,8,-30,K);g.fillStyle=K;g.beginPath();g.ellipse(0,4,28,38,0,0,7);g.fill();g.fillStyle='#7a4a22';g.beginPath();g.ellipse(0,26,20,13,0,0,7);g.fill();eyes(14,-8)}
 else if(kind=='de'){g.strokeStyle='#b0a088';g.lineWidth=6;g.lineCap='round';g.beginPath();g.moveTo(-18,-28);g.quadraticCurveTo(-34,-52,-18,-60);g.moveTo(18,-28);g.quadraticCurveTo(34,-52,18,-60);g.stroke();C(0,0,32,K,'#cfc6b4');g.fillStyle='#efe8dc';g.beginPath();g.moveTo(-8,28);g.lineTo(0,50);g.lineTo(8,28);g.fill();eyes(12,-6);C(0,12,3,'#c87080')}
 else if(kind=='khi'){C(-34,0,12,K);C(34,0,12,K);C(0,0,32,K);g.fillStyle='#f0d0a0';g.beginPath();g.ellipse(0,8,22,20,0,0,7);g.fill();eyes(10,-6);C(0,16,4,'#6a3a18')}
 else if(kind=='ga'){g.fillStyle='#e03a2a';for(const sx of[-12,0,12])C(sx,-34,9,'#e03a2a');C(0,0,32,K,'#d8d0c0');g.fillStyle='#f0a020';g.beginPath();g.moveTo(-8,6);g.lineTo(18,12);g.lineTo(-8,18);g.fill();g.fillStyle='#e03a2a';g.beginPath();g.ellipse(-2,24,6,9,0,0,7);g.fill();C(-14,-6,2.8,'#2a1a10');C(6,-6,2.8,'#2a1a10')}
 else if(kind=='cho'){g.fillStyle='#7a4a22';g.beginPath();g.ellipse(-34,-6,13,26,.2,0,7);g.ellipse(34,-6,13,26,-.2,0,7);g.fill();C(0,0,32,K);g.fillStyle='#f0d8b0';g.beginPath();g.ellipse(0,14,18,13,0,0,7);g.fill();C(0,10,5,'#2a1a10');eyes(12,-8)}
 else if(kind=='lon'){tri(-30,-14,-24,-42,-8,-26,K);tri(30,-14,24,-42,8,-26,K);C(0,0,34,K);g.fillStyle='#e8909c';g.beginPath();g.ellipse(0,10,16,11,0,0,7);g.fill();C(-5,10,2.6,'#8a3a48');C(5,10,2.6,'#8a3a48');eyes(14,-8)}
 else if(kind=='voi'){g.fillStyle='#9a9fa8';g.beginPath();g.ellipse(-40,0,22,30,0,0,7);g.ellipse(40,0,22,30,0,0,7);g.fill();C(0,0,32,K);g.fillStyle=K;g.beginPath();g.moveTo(-10,14);g.quadraticCurveTo(-14,54,8,52);g.lineTo(14,46);g.quadraticCurveTo(0,44,2,14);g.fill();eyes(13,-8)}
 else if(kind=='ca'){g.fillStyle=K;g.beginPath();g.ellipse(-4,0,38,24,0,0,7);g.fill();g.beginPath();g.moveTo(32,0);g.lineTo(54,-20);g.lineTo(54,20);g.fill();C(-20,-4,5,'#fff');C(-21,-4,2.4,'#102040');g.strokeStyle='#2a5a98';g.lineWidth=3;g.beginPath();g.arc(-30,8,8,0,1.6);g.stroke()}
 else C(0,0,34,K);
 if(lab){g.fillStyle='#3a1208';g.font='900 22px "Noto Sans",sans-serif';g.textAlign='center';g.fillText(lab,0,66)}
 g.restore()};
PO.animal2=(a,t)=>{const [kind,x,y,s,f]=a;g.save();g.translate(x,y);g.scale((f||1)*(s||1),s||1);
 const eye=(ex,ey,r)=>{g.fillStyle='#fff';g.beginPath();g.arc(ex,ey,r*1.5,0,7);g.fill();g.fillStyle='#2a1a10';g.beginPath();g.arc(ex+r*.3,ey,r,0,7);g.fill()};
 if(kind=='cho'){const c='#c89a5a';g.fillStyle=c;for(const lx of[-34,-14,12,32])g.fillRect(lx,-26,10,26);g.strokeStyle=c;g.lineWidth=9;g.lineCap='round';g.beginPath();g.moveTo(-44,-46);g.quadraticCurveTo(-64,-60,-58,-84+Math.sin(t*8)*6);g.stroke();g.beginPath();g.ellipse(0,-42,46,24,0,0,7);g.fill();g.beginPath();g.ellipse(52,-58,20,17,0,0,7);g.fill();g.fillStyle='#7a4a22';g.beginPath();g.ellipse(44,-68,8,16,.4,0,7);g.fill();g.fillStyle='#f0d8b0';g.beginPath();g.ellipse(68,-52,12,9,0,0,7);g.fill();g.fillStyle='#2a1a10';g.beginPath();g.arc(76,-54,4,0,7);g.fill();eye(56,-64,2.8)}
 else if(kind=='lon'){const c='#f4b0bc';g.fillStyle=c;for(const lx of[-30,-12,12,30])g.fillRect(lx,-22,10,22);g.beginPath();g.ellipse(0,-40,48,28,0,0,7);g.fill();g.beginPath();g.arc(52,-44,22,0,7);g.fill();g.beginPath();g.moveTo(44,-62);g.lineTo(50,-80);g.lineTo(60,-62);g.fill();g.fillStyle='#e8909c';g.beginPath();g.ellipse(72,-40,10,8,0,0,7);g.fill();eye(54,-50,2.8);g.strokeStyle=c;g.lineWidth=5;g.beginPath();g.arc(-52,-46,8,0,5);g.stroke()}
 else if(kind=='voi'){const c='#8a8f9a';g.fillStyle=c;for(const lx of[-50,-22,14,42])g.fillRect(lx,-44,22,44);g.beginPath();g.ellipse(0,-84,76,48,0,0,7);g.fill();g.beginPath();g.arc(82,-96,34,0,7);g.fill();g.fillStyle='#9a9fa8';g.beginPath();g.ellipse(64,-90,20,34,0,0,7);g.fill();g.fillStyle=c;g.beginPath();g.moveTo(100,-84);g.quadraticCurveTo(122,-40,100,-20);g.lineTo(88,-26);g.quadraticCurveTo(102,-44,90,-80);g.fill();g.strokeStyle='#f4ecd8';g.lineWidth=7;g.beginPath();g.moveTo(96,-74);g.quadraticCurveTo(126,-70,128,-90);g.stroke();eye(88,-104,3.2)}
 else if(kind=='ca'){const w=Math.sin(t*6)*4;g.fillStyle='#4a8ad0';g.beginPath();g.ellipse(0,-50,54,32,0,0,7);g.fill();g.beginPath();g.moveTo(48,-50);g.lineTo(80,-78+w);g.lineTo(80,-22-w);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(-28,-58,8,0,7);g.fill();g.fillStyle='#102040';g.beginPath();g.arc(-30,-58,4,0,7);g.fill();g.strokeStyle='#2a5a98';g.lineWidth=4;g.beginPath();g.arc(-40,-44,10,0,1.5);g.stroke()}
 else if(kind=='rong'){g.strokeStyle='#5aa86a';g.lineWidth=26;g.lineCap='round';g.beginPath();g.moveTo(-120,-40);g.bezierCurveTo(-80,-120,-40,40,0,-40);g.bezierCurveTo(40,-120,80,-20,110,-70);g.stroke();g.strokeStyle='#f0d060';g.lineWidth=5;g.beginPath();g.moveTo(-120,-60);g.bezierCurveTo(-80,-140,-40,20,0,-60);g.stroke();g.fillStyle='#5aa86a';g.beginPath();g.arc(124,-78,26,0,7);g.fill();g.fillStyle='#f0d060';g.beginPath();g.moveTo(112,-98);g.lineTo(104,-130);g.lineTo(126,-102);g.moveTo(132,-100);g.lineTo(138,-130);g.lineTo(146,-96);g.fill();eye(130,-84,3);g.strokeStyle='#f0d060';g.lineWidth=3;g.beginPath();g.moveTo(144,-70);g.quadraticCurveTo(170,-64,164,-46);g.stroke()}
 else if(kind=='ho'){const c='#e8903a';g.fillStyle=c;for(const lx of[-34,-14,12,32])g.fillRect(lx,-26,10,26);g.strokeStyle=c;g.lineWidth=9;g.lineCap='round';g.beginPath();g.moveTo(-46,-46);g.quadraticCurveTo(-70,-50,-62,-80);g.stroke();g.beginPath();g.ellipse(0,-42,48,26,0,0,7);g.fill();g.beginPath();g.arc(54,-54,22,0,7);g.fill();g.fillStyle='#4a2410';for(const sx of[-30,-14,2,18])g.fillRect(sx,-66,6,26);eye(60,-60,3);g.fillStyle='#e8607a';g.beginPath();g.arc(74,-48,4,0,7);g.fill()}
 g.restore()};

// ===== tập 4 (nâng chất): đồ vật chính vẽ kỹ hơn =====
PO.carp=(a,t)=>{const [x,y,s,f,ph]=a;const w=Math.sin(t*5+(ph||0))*10;g.save();g.translate(x,y+Math.sin(t*2+(ph||0))*4);g.scale((f||1)*(s||1),s||1);
 g.lineJoin='round';g.strokeStyle='#8a2a08';g.lineWidth=3;
 // đuôi
 g.fillStyle='#ff8a30';g.beginPath();g.moveTo(60,0);g.bezierCurveTo(90,-10+w*.3,112+w,-52,132+w,-46);g.bezierCurveTo(118+w,-14,118+w,14,132+w,46);g.bezierCurveTo(112+w,52,90,10-w*.3,60,0);g.fill();g.stroke();
 // vây lưng
 g.fillStyle='#ff9a3a';g.beginPath();g.moveTo(-34,-46);g.quadraticCurveTo(0,-92+w*.4,56,-22);g.lineTo(-10,-30);g.closePath();g.fill();g.stroke();
 // thân
 const gr=g.createLinearGradient(0,-56,0,50);gr.addColorStop(0,'#ff6a24');gr.addColorStop(.6,'#ff9a3c');gr.addColorStop(1,'#ffd27a');
 g.fillStyle=gr;g.beginPath();g.moveTo(-104,4);g.bezierCurveTo(-92,-48,-10,-62,66,-12);g.lineTo(66,12);g.bezierCurveTo(-10,58,-90,48,-104,4);g.closePath();g.fill();g.stroke();
 g.save();g.clip();
 g.fillStyle='rgba(255,255,255,.8)';g.beginPath();g.ellipse(-26,-26,34,16,-.2,0,7);g.fill();g.beginPath();g.ellipse(26,-8,22,12,.1,0,7);g.fill();
 g.strokeStyle='rgba(150,40,8,.38)';g.lineWidth=2;for(let r=0;r<4;r++)for(let c=0;c<9;c++){g.beginPath();g.arc(-70+c*16+(r%2)*8,-10+r*14,8,.3,2.9);g.stroke()}
 g.restore();
 // vây ngực
 g.fillStyle='#ffb050';g.strokeStyle='#8a2a08';g.lineWidth=3;g.beginPath();g.moveTo(-40,16);g.quadraticCurveTo(-64,48+Math.sin(t*4)*6,-22,44);g.quadraticCurveTo(-18,30,-40,16);g.fill();g.stroke();
 // mắt, râu, miệng
 g.fillStyle='#fff';g.beginPath();g.arc(-82,-10,8,0,7);g.fill();g.stroke();g.fillStyle='#10203a';g.beginPath();g.arc(-84,-10,4,0,7);g.fill();
 g.strokeStyle='#8a2a08';g.lineWidth=3;g.beginPath();g.moveTo(-100,8);g.quadraticCurveTo(-92,14,-82,10);g.stroke();
 g.strokeStyle='#f0c060';g.lineWidth=3;g.lineCap='round';g.beginPath();g.moveTo(-100,2);g.quadraticCurveTo(-124,-4,-128,10);g.moveTo(-100,6);g.quadraticCurveTo(-120,18,-122,32);g.stroke();
 g.restore();
 g.fillStyle='rgba(255,255,255,.55)';for(let i=0;i<3;i++){const k=(t*.7+i*.33)%1;g.beginPath();g.arc(x-(f||1)*(104*(s||1)+k*10),y-k*40*(s||1)-8,3+i,0,7);g.fill()}};
PO.paperhorse=(a,t)=>{const [x,y,s,f]=a;g.save();g.translate(x,y);g.scale((f||1)*(s||1),s||1);g.lineJoin='round';g.strokeStyle='#7a1410';g.lineWidth=3;
 const R='#d8302a',G='#f0c040';
 // chân + bệ
 g.fillStyle='#e8d6a0';g.fillRect(-90,-6,180,10);g.strokeRect(-90,-6,180,10);
 for(const lx of [-56,-30,34,60]){g.fillStyle=R;g.fillRect(lx-8,-66,16,60);g.strokeRect(lx-8,-66,16,60);g.fillStyle=G;g.fillRect(lx-8,-14,16,8)}
 // đuôi
 g.fillStyle=G;for(let i=0;i<5;i++){g.beginPath();g.moveTo(-70,-92);g.lineTo(-108-i*4+Math.sin(t*4+i)*3,-70+i*12);g.lineTo(-92,-84+i*5);g.closePath();g.fill();g.stroke()}
 // thân
 g.fillStyle=R;g.beginPath();g.ellipse(0,-88,74,34,0,0,7);g.fill();g.stroke();
 // yên
 g.fillStyle=G;g.beginPath();g.moveTo(-26,-116);g.lineTo(26,-116);g.lineTo(34,-76);g.lineTo(-34,-76);g.closePath();g.fill();g.stroke();
 g.fillStyle='#b82a1e';g.beginPath();g.arc(0,-96,9,0,7);g.fill();
 g.strokeStyle='#e8d6a0';g.lineWidth=3;for(let i=-2;i<=2;i++){g.beginPath();g.moveTo(i*10,-76);g.lineTo(i*10,-58+Math.sin(t*3+i)*3);g.stroke()}
 g.strokeStyle='#7a1410';
 // cổ, đầu
 g.fillStyle=R;g.beginPath();g.moveTo(40,-108);g.lineTo(70,-150);g.lineTo(98,-140);g.lineTo(78,-92);g.closePath();g.fill();g.stroke();
 g.beginPath();g.moveTo(70,-150);g.lineTo(102,-156);g.lineTo(122,-132);g.lineTo(114,-120);g.lineTo(96,-134);g.lineTo(86,-132);g.closePath();g.fill();g.stroke();
 g.fillStyle=G;g.beginPath();g.moveTo(74,-152);g.lineTo(80,-176);g.lineTo(90,-154);g.closePath();g.fill();g.stroke();
 for(let i=0;i<5;i++){g.beginPath();g.moveTo(52+i*6,-118-i*8);g.lineTo(38+i*6,-124-i*8);g.lineTo(54+i*6,-128-i*8);g.closePath();g.fill();g.stroke()}
 g.fillStyle='#fff';g.beginPath();g.arc(98,-142,5,0,7);g.fill();g.fillStyle='#2a1a10';g.beginPath();g.arc(99,-142,2.4,0,7);g.fill();
 // viền vàng thân
 g.strokeStyle=G;g.lineWidth=4;g.setLineDash([8,6]);g.beginPath();g.ellipse(0,-88,62,24,0,0,7);g.stroke();g.setLineDash([]);
 g.restore()};
PO._hat=(x,y,s)=>{g.save();g.translate(x,y);g.scale(s,s);g.lineJoin='round';g.strokeStyle='#1a1a1a';g.lineWidth=3;
 g.fillStyle='#2a2a2e';g.beginPath();g.moveTo(-30,0);g.lineTo(-30,-30);g.quadraticCurveTo(0,-62,30,-30);g.lineTo(30,0);g.closePath();g.fill();g.stroke();
 g.fillStyle='#f0c040';g.fillRect(-30,-12,60,10);g.strokeRect(-30,-12,60,10);
 for(const d of [-1,1]){g.fillStyle='#2a2a2e';g.beginPath();g.moveTo(d*28,-20);g.lineTo(d*86,-26);g.lineTo(d*86,-14);g.lineTo(d*28,-8);g.closePath();g.fill();g.stroke();g.fillStyle='#f0c040';g.fillRect(d>0?70:-82,-26,12,12)}
 g.restore()};
PO._robe=(x,y,s)=>{g.save();g.translate(x,y);g.scale(s,s);g.lineJoin='round';g.strokeStyle='#5a1008';g.lineWidth=3;
 g.fillStyle='#c8281c';g.beginPath();g.moveTo(-30,-70);g.lineTo(30,-70);g.lineTo(46,0);g.lineTo(-46,0);g.closePath();g.fill();g.stroke();
 g.fillStyle='#d8382c';g.beginPath();g.moveTo(-30,-70);g.lineTo(-84,-40);g.lineTo(-74,-22);g.lineTo(-34,-44);g.closePath();g.fill();g.stroke();g.beginPath();g.moveTo(30,-70);g.lineTo(84,-40);g.lineTo(74,-22);g.lineTo(34,-44);g.closePath();g.fill();g.stroke();
 g.fillStyle='#f0c040';g.beginPath();g.arc(0,-34,15,0,7);g.fill();g.stroke();g.fillRect(-4,-72,8,72);g.fillStyle='#f0c040';g.fillRect(-46,-6,92,8);
 g.restore()};
PO._boot=(x,y,s,f)=>{g.save();g.translate(x,y);g.scale((f||1)*s,s);g.lineJoin='round';g.strokeStyle='#111';g.lineWidth=3;
 g.fillStyle='#24242a';g.beginPath();g.moveTo(-20,-70);g.lineTo(18,-70);g.lineTo(20,-22);g.quadraticCurveTo(50,-22,58,-8);g.quadraticCurveTo(50,-6,60,-18);g.lineTo(58,0);g.lineTo(-22,0);g.closePath();g.fill();g.stroke();
 g.fillStyle='#f4efe0';g.fillRect(-22,-6,82,8);g.strokeRect(-22,-6,82,8);g.fillStyle='#f0c040';g.fillRect(-20,-62,38,8);
 g.restore()};
PO.suit=(a,t)=>{const [x,y,s,w]=a;const S=s||1;
 if(w==1)PO._hat(x,y,S*1.6);else if(w==2)PO._robe(x,y,S*1.6);else if(w==3){PO._boot(x-34*S,y,S*1.6,1);PO._boot(x+60*S,y,S*1.6,1)}
 else{PO._robe(x,y,S);PO._hat(x-120*S,y-4*S,S*.8);PO._boot(x+90*S,y,S*.9,1);PO._boot(x+140*S,y,S*.9,1)}};
PO.fire=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);
 for(const [dx,h,c] of [[-26,56,'#f0702a'],[0,74,'#f49a30'],[26,52,'#f0702a'],[-10,40,'#ffd060'],[12,34,'#ffe890']]){const k=Math.sin(t*9+dx)*5;g.fillStyle=c;g.beginPath();g.moveTo(dx-14,0);g.quadraticCurveTo(dx-18+k,-h*.6,dx+k,-h);g.quadraticCurveTo(dx+18+k,-h*.6,dx+14,0);g.closePath();g.fill()}
 g.restore()};
PO.stove3=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.lineJoin='round';
 const lump=(lx,ly,sc,col)=>{g.fillStyle=col;g.strokeStyle='#4a2a14';g.lineWidth=3;g.beginPath();g.moveTo(lx-30*sc,ly);g.quadraticCurveTo(lx-28*sc,ly-52*sc,lx-14*sc,ly-76*sc);g.lineTo(lx+14*sc,ly-76*sc);g.quadraticCurveTo(lx+28*sc,ly-52*sc,lx+30*sc,ly);g.closePath();g.fill();g.stroke();g.fillStyle='rgba(60,30,10,.25)';g.fillRect(lx-18*sc,ly-40*sc,36*sc,4*sc)};
 g.fillStyle='rgba(0,0,0,.18)';g.beginPath();g.ellipse(0,4,130,14,0,0,7);g.fill();
 lump(0,-8,.9,'#8a5a34');
 PO.fire([0,-6,1.1],t);
 lump(-74,0,1,'#a8703e');lump(74,0,1,'#a8703e');
 // nồi
 g.fillStyle='#34343c';g.strokeStyle='#14141a';g.lineWidth=3;g.beginPath();g.moveTo(-84,-82);g.quadraticCurveTo(-96,-150,0,-152);g.quadraticCurveTo(96,-150,84,-82);g.closePath();g.fill();g.stroke();
 g.fillStyle='#4a4a54';g.beginPath();g.ellipse(0,-152,60,10,0,0,7);g.fill();g.stroke();
 g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=5;g.lineCap='round';for(let i=0;i<3;i++){g.beginPath();g.moveTo(-18+i*18,-160);g.bezierCurveTo(-30+i*18+Math.sin(t*2+i)*8,-190,-4+i*18,-210,-14+i*18+Math.sin(t*2+i)*6,-240);g.stroke()}
 g.restore()};
PO.badge=(a,t)=>{const [x,y,s,kind,lab,col]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);
 g.fillStyle='#f0c040';g.strokeStyle='#8a5a10';g.lineWidth=5;g.beginPath();g.arc(0,0,56,0,7);g.fill();g.stroke();g.fillStyle='#fbefc8';g.beginPath();g.arc(0,0,46,0,7);g.fill();
 if(kind=='bà'){g.fillStyle='#c8504a';g.beginPath();g.ellipse(0,-6,30,26,0,0,7);g.fill();g.fillStyle='#e8c8a0';g.beginPath();g.ellipse(0,0,18,20,0,0,7);g.fill();g.fillStyle='#c8504a';g.beginPath();g.moveTo(-30,-6);g.quadraticCurveTo(0,-40,30,-6);g.lineTo(18,-6);g.quadraticCurveTo(0,-20,-18,-6);g.closePath();g.fill()}
 else{PO._hat(0,6,.62)}
 g.fillStyle=col||'#4a1810';g.font='900 22px "Noto Sans",sans-serif';g.textAlign='center';if(col){g.lineWidth=5;g.strokeStyle='rgba(20,6,4,.8)';g.strokeText(lab||'',0,84)}g.fillText(lab||'',0,84);
 g.restore()};
PO.rays2=(a,t)=>{const [x,y,r]=a;g.save();g.translate(x,y);g.rotate(t*.15);for(let i=0;i<12;i++){g.rotate(Math.PI/6);g.fillStyle='rgba(255,236,150,.28)';g.beginPath();g.moveTo(0,0);g.lineTo(-18,-r);g.lineTo(18,-r);g.closePath();g.fill()}g.restore()};
PO.splash=(a,t)=>{const [x,y]=a;g.fillStyle='rgba(220,240,255,.8)';for(let i=0;i<8;i++){const k=(t*1.1+i*.125)%1;g.beginPath();g.arc(x+Math.sin(i*2.1)*34*k,y-Math.sin(k*Math.PI)*46,4,0,7);g.fill()}};

// ===== tập 20: ngũ hành =====
const HCOL={kim:['#f2e6b8','#a08a3a','KIM'],moc:['#4aa24e','#1e5a26','MỘC'],thuy:['#3a82d0','#173f78','THỦY'],hoa:['#e0482c','#7a1a10','HỎA'],tho:['#c8943c','#6a4414','THỔ']};
PO.tree=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.lineJoin='round';
 g.fillStyle='rgba(0,0,0,.16)';g.beginPath();g.ellipse(0,2,64,9,0,0,7);g.fill();
 g.fillStyle='#7a4a24';g.strokeStyle='#3a200c';g.lineWidth=3;g.beginPath();g.moveTo(-12,0);g.lineTo(-8,-70);g.lineTo(8,-70);g.lineTo(12,0);g.closePath();g.fill();g.stroke();
 const sw=Math.sin(t*1.6)*4;
 for(const [dx,dy,r,c] of [[-34,-92,34,'#3c9444'],[34,-92,34,'#3c9444'],[0,-122,42,'#4aa24e'],[-8,-96,38,'#58b45a']]){g.fillStyle=c;g.strokeStyle='#1e5a26';g.lineWidth=3;g.beginPath();g.arc(dx+sw*(1+dy/-120),dy,r,0,7);g.fill();g.stroke()}
 g.fillStyle='#e8503a';for(const [dx,dy] of [[-30,-86],[24,-110],[40,-84]]){g.beginPath();g.arc(dx+sw,dy,5,0,7);g.fill()}
 g.restore()};
PO.water=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);
 g.fillStyle='#2a6cb8';g.strokeStyle='#143a70';g.lineWidth=3;g.beginPath();g.ellipse(0,-14,92,26,0,0,7);g.fill();g.stroke();
 g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=3;for(let i=0;i<3;i++){const k=(t*.7+i*.33)%1;g.globalAlpha=1-k;g.beginPath();g.ellipse(0,-14,14+k*74,4+k*20,0,0,7);g.stroke()}g.globalAlpha=1;
 const dy=((t*1.2)%1);g.fillStyle='#5aa8f0';g.strokeStyle='#143a70';g.lineWidth=3;g.beginPath();const py=-100+dy*70;g.moveTo(0,py-26);g.quadraticCurveTo(22,py+4,0,py+14);g.quadraticCurveTo(-22,py+4,0,py-26);g.fill();g.stroke();
 g.restore()};
PO.earth=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.lineJoin='round';
 g.fillStyle='#b8803a';g.strokeStyle='#5a3410';g.lineWidth=3;g.beginPath();g.moveTo(-96,0);g.quadraticCurveTo(-70,-70,0,-72);g.quadraticCurveTo(70,-70,96,0);g.closePath();g.fill();g.stroke();
 g.fillStyle='#98642a';for(const [dx,dy] of [[-40,-20],[10,-34],[44,-14],[-8,-12]]){g.beginPath();g.ellipse(dx,dy,10,5,0,0,7);g.fill()}
 g.strokeStyle='#2e7a30';g.lineWidth=4;g.lineCap='round';for(const dx of [-22,20]){const sw=Math.sin(t*2+dx)*3;g.beginPath();g.moveTo(dx,-68);g.quadraticCurveTo(dx+sw,-86,dx+sw*1.5,-98);g.stroke();g.fillStyle='#4aa24e';g.beginPath();g.ellipse(dx-8+sw*1.5,-98,10,5,-.5,0,7);g.fill();g.beginPath();g.ellipse(dx+10+sw*1.5,-102,10,5,.5,0,7);g.fill()}
 g.restore()};
PO.metal=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.lineJoin='round';
 g.fillStyle='rgba(0,0,0,.16)';g.beginPath();g.ellipse(0,2,84,9,0,0,7);g.fill();
 const bar=(bx,by,w,h)=>{g.fillStyle='#e8d070';g.strokeStyle='#8a6a14';g.lineWidth=3;g.beginPath();g.moveTo(bx-w/2,by);g.lineTo(bx-w/2+10,by-h);g.lineTo(bx+w/2-10,by-h);g.lineTo(bx+w/2,by);g.closePath();g.fill();g.stroke();g.fillStyle='rgba(255,255,255,.5)';g.fillRect(bx-w/2+16,by-h+6,w*.4,5)};
 bar(-44,0,86,34);bar(44,0,86,34);bar(0,-34,86,34);
 const k=(t*.8)%1;g.fillStyle='rgba(255,255,255,'+(1-Math.abs(k-.5)*2)+')';g.beginPath();g.arc(-20+k*50,-60+k*10,5,0,7);g.fill();
 g.restore()};
PO.elem=(a,t)=>{const [x,y,s,kind,lab]=a;const c=HCOL[kind]||HCOL.kim;g.save();g.translate(x,y+Math.sin(t*2+x)*2);g.scale(s||1,s||1);
 g.fillStyle=c[0];g.strokeStyle=c[1];g.lineWidth=6;g.beginPath();g.arc(0,0,48,0,7);g.fill();g.stroke();g.lineWidth=2;g.beginPath();g.arc(0,0,39,0,7);g.stroke();
 g.fillStyle=(kind=='kim')?'#5a4608':'#fff';g.font='900 26px "Noto Sans",sans-serif';g.textAlign='center';g.textBaseline='middle';
 if(kind!='kim'){g.lineWidth=5;g.strokeStyle='rgba(20,10,6,.55)';g.strokeText(lab||c[2],0,2)}g.fillText(lab||c[2],0,2);
 g.restore()};
PO.ring5=(a,t,u)=>{const [x,y,r,mode]=a;const ord=['moc','hoa','tho','kim','thuy'];g.save();g.translate(x,y);
 const P=i=>[Math.sin(i*Math.PI*2/5)*r,-Math.cos(i*Math.PI*2/5)*r];
 g.lineWidth=6;g.lineCap='round';
 for(let i=0;i<5;i++){const j=(mode==1)?(i+2)%5:(i+1)%5;const [x1,y1]=P(i),[x2,y2]=P(j);const dx=x2-x1,dy=y2-y1,L=Math.hypot(dx,dy),ux=dx/L,uy=dy/L;
  const k=Math.min(1,Math.max(0,u*5-i*.6));g.strokeStyle=mode==1?'#d8302a':'#e8c050';g.fillStyle=g.strokeStyle;
  const sx=x1+ux*58,sy=y1+uy*58,ex=x1+ux*(58+(L-116)*k),ey=y1+uy*(58+(L-116)*k);g.beginPath();g.moveTo(sx,sy);g.lineTo(ex,ey);g.stroke();
  if(k>.98){g.beginPath();g.moveTo(ex+ux*12,ey+uy*12);g.lineTo(ex-uy*10-ux*6,ey+ux*10-uy*6);g.lineTo(ex+uy*10-ux*6,ey-ux*10-uy*6);g.closePath();g.fill()}}
 for(let i=0;i<5;i++){const [px,py]=P(i);PO.elem([px,py,.7,ord[i]],t)}
 g.restore()};
PO.tile=(a,t)=>{const [x,y,s,top,bot,col,sub,w0,fs]=a;const w=w0||104;g.save();g.translate(x,y);g.scale(s||1,s||1);
 g.fillStyle='rgba(0,0,0,.2)';g.fillRect(-w/2+4,-52,w,132);
 g.fillStyle='#fff6dc';g.strokeStyle='#7a3a14';g.lineWidth=5;g.beginPath();g.roundRect?g.roundRect(-w/2,-62,w,132,12):g.rect(-w/2,-62,w,132);g.fill();g.stroke();
 g.fillStyle='#c0382a';g.fillRect(-w/2,-62,w,34);g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff';
 const fw=u=>(String(u)==String(u).toUpperCase()?.8:.62);const tf=Math.min(24,(w-14)/(String(top).length*fw(top)));g.font='900 '+tf+'px "Noto Sans",sans-serif';g.fillText(top,0,-44);
 g.fillStyle=col||'#7a1a10';const num=/^[0-9?]+$/.test(String(bot));const bf=fs||Math.min(num?78:42,(w-14)/(String(bot).length*fw(bot)));g.font='900 '+bf+'px "Noto Sans",sans-serif';g.fillText(bot,0,sub?14:22);
 if(sub){g.fillStyle='#7a3a14';g.font='800 18px "Noto Sans",sans-serif';g.fillText(sub,0,54)}
 g.restore()};
PO.wheel60=(a,t,u)=>{const [x,y,r]=a;g.save();g.translate(x,y);
 const cur=Math.floor((t*3)%30);
 for(let i=0;i<60;i++){const ang=i*Math.PI*2/60-Math.PI/2;const on=(Math.floor(i/2)==cur);const rr=on?9:5.5;g.fillStyle=on?'#ffd25a':'#e8dcc0';g.strokeStyle='#5a3410';g.lineWidth=2;g.beginPath();g.arc(Math.cos(ang)*r,Math.sin(ang)*r,rr,0,7);g.fill();g.stroke()}
 g.fillStyle='#fff6dc';g.strokeStyle='#7a3a14';g.lineWidth=5;g.beginPath();g.arc(0,0,r*.62,0,7);g.fill();g.stroke();
 g.fillStyle='#b82a1e';g.textAlign='center';g.textBaseline='middle';g.font='900 '+Math.round(r*.5)+'px "Noto Sans",sans-serif';g.fillText('60',0,-r*.06);g.font='800 '+Math.round(r*.2)+'px "Noto Sans",sans-serif';g.fillText('NĂM',0,r*.28);
 g.restore()};
PO.tagc=(a,t)=>{const [x,y,s,txt,col]=a;g.save();g.translate(x,y);g.rotate(Math.sin(t*1.8)*.05);g.scale(s||1,s||1);
 g.strokeStyle='#5a3410';g.lineWidth=3;g.beginPath();g.moveTo(0,-70);g.lineTo(0,-38);g.stroke();
 g.fillStyle=col||'#f0c040';g.strokeStyle='#8a5a10';g.lineWidth=5;g.beginPath();g.moveTo(-70,-34);g.lineTo(70,-34);g.lineTo(70,34);g.lineTo(-70,34);g.closePath();g.fill();g.stroke();
 g.fillStyle='#fff6dc';g.beginPath();g.arc(0,-34,7,0,7);g.fill();g.stroke();
 g.fillStyle='#4a1810';g.font='900 '+Math.min(26,120/(String(txt).length*.72))+'px "Noto Sans",sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(txt,0,4);
 g.restore()};
PO.ruler=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.rotate(-.12);g.scale(s||1,s||1);
 g.fillStyle='#e8c878';g.strokeStyle='#7a5a1a';g.lineWidth=4;g.fillRect(-140,-22,280,44);g.strokeRect(-140,-22,280,44);
 g.strokeStyle='#5a3a10';g.lineWidth=3;for(let i=-6;i<=6;i++){g.beginPath();g.moveTo(i*21,-22);g.lineTo(i*21,i%2?-6:6);g.stroke()}
 g.restore()};

// ===== chuyển động có nghĩa: tw = đưa một đồ vật đi theo đường (khóa theo u của cảnh) =====
PO.tw=(a,t,u)=>{const [nm,kf,rest,fr]=a;if(!PO[nm])return;
 const e=ease(Math.max(0,Math.min(1,u)));let i=0;while(i<kf.length-2&&e>kf[i+1][0])i++;
 const A=kf[i],B=kf[i+1]||kf[i];const k=B[0]>A[0]?Math.max(0,Math.min(1,(e-A[0])/(B[0]-A[0]))):1;
 const L=(p,q)=>p+(q-p)*k;const x=L(A[1],B[1]),y0=L(A[2],B[2]),s=L(A[3],B[3]),rot=L(A[4]||0,B[4]||0);
 const bob=(fr&&fr[0])?Math.sin(t*(fr[1]||5))*fr[0]:0;
 g.save();g.translate(x,y0+bob);g.rotate(rot);PO[nm]([0,0,s].concat(rest||[]),t,u);g.restore()};
// mây trôi ngang (thị sai) cho cảm giác bay: [y, tốc độ, số mây, độ cao mây, độ đục]
PO.clouds=(a,t,u)=>{const [y,sp,n,sz,al]=a;g.save();g.fillStyle='rgba(255,255,255,'+(al||.8)+')';
 for(let i=0;i<(n||5);i++){const w=PW+240;let x=((i*(w/(n||5))+(t*sp+u*sp*.8))%w+w)%w-120;const yy=y+Math.sin(i*2.3)*28,r=(sz||34)*(0.8+(i%3)*.3);
  g.beginPath();g.arc(x,yy,r,0,7);g.arc(x+r*.9,yy+r*.15,r*.8,0,7);g.arc(x-r*.9,yy+r*.2,r*.7,0,7);g.fill()}g.restore()};
// vạch tốc độ để nhấn chuyển động: [y0,y1,hướng,số vạch]
PO.streak=(a,t,u)=>{const [y0,y1,d,n]=a;g.save();g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=3;g.lineCap='round';
 for(let i=0;i<(n||8);i++){const yy=y0+(y1-y0)*((i*37%11)/11),L=50+((i*53)%60),x=(((t*900*(d||1)+i*131)%(PW+200))+PW+200)%(PW+200)-100;
  g.beginPath();g.moveTo(x,yy);g.lineTo(x-L*(d||1),yy);g.stroke()}g.restore()};

// ===== ông Táo (mũ cánh chuồn, áo đỏ, râu bạc) ngồi tại điểm (x,y)=hông =====
PO.taoong=(a,t)=>{const [x,y,s,f]=a;g.save();g.translate(x,y);g.scale((f||1)*(s||1),s||1);
 g.fillStyle='#c8281c';g.beginPath();g.moveTo(-26,0);g.lineTo(-18,-52);g.lineTo(18,-52);g.lineTo(26,0);g.closePath();g.fill();
 g.fillStyle='#f0c040';g.fillRect(-18,-30,36,6);g.fillStyle='#8a1a12';g.fillRect(-6,-52,12,24);
 g.fillStyle='#c8281c';g.beginPath();g.moveTo(14,-46);g.lineTo(44,-30+Math.sin(t*6)*5);g.lineTo(40,-22+Math.sin(t*6)*5);g.lineTo(12,-34);g.fill();
 g.fillStyle='#f0d0a0';g.beginPath();g.arc(0,-66,15,0,7);g.fill();
 g.fillStyle='#f4f0e8';g.beginPath();g.moveTo(-11,-62);g.quadraticCurveTo(0,-26,11,-62);g.quadraticCurveTo(0,-54,-11,-62);g.fill();
 g.fillStyle='#2a1a10';g.fillRect(-18,-86,36,12);g.fillRect(-12,-92,24,8);
 g.fillRect(-42,-84+Math.sin(t*7)*2,26,4);g.fillRect(16,-84+Math.sin(t*7+1)*2,26,4);
 g.fillStyle='#2a1a10';g.fillRect(-7,-68,4,3);g.fillRect(3,-68,4,3);g.restore()};
// ngọn lửa bập bùng: [x,y,s]
PO.flame=(a,t,u)=>{const [x,y,s,w]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);const n=w||5;
 for(let i=0;i<n;i++){const px=(i-(n-1)/2)*26,h=46+Math.sin(t*9+i*2)*14+(i%2)*14;
  for(const [c,k] of [['#e8401c',1],['#f89c24',.7],['#ffe070',.4]]){g.fillStyle=c;g.beginPath();g.moveTo(px-14*k,0);g.quadraticCurveTo(px-18*k,-h*k*.6,px+Math.sin(t*8+i)*5,-h*k);g.quadraticCurveTo(px+18*k,-h*k*.6,px+14*k,0);g.closePath();g.fill()}}
 g.restore()};
// đưa vật đi theo đường, có: cưỡi (ride), vệt tàn lửa (trail), mờ/sáng (alpha, filter, glow), lắc (bob)
PO.tw2=(a,t,u)=>{const [nm,kf,rest,op0]=a;if(!PO[nm])return;const op=op0||{};
 const pos=(e)=>{e=Math.max(0,Math.min(1,e));let i=0;while(i<kf.length-2&&e>kf[i+1][0])i++;const A=kf[i],B=kf[i+1]||kf[i];
  const k=B[0]>A[0]?Math.max(0,Math.min(1,(e-A[0])/(B[0]-A[0]))):1;const L=(p,q)=>p+(q-p)*k;
  return [L(A[1],B[1]),L(A[2],B[2]),L(A[3],B[3]),L(A[4]||0,B[4]||0)]};
 const e=ease(Math.max(0,Math.min(1,u)));const [x,y,s,rot]=pos(e);
 const bob=op.bob?Math.sin(t*(op.bob[1]||5))*op.bob[0]:0;
 if(op.trail){for(let i=1;i<=op.trail;i++){const q=pos(e-i*.018);const al=(1-i/op.trail)*.8;g.save();g.globalAlpha=al;g.fillStyle=i%2?'#ffb030':'#ff6a20';
  g.beginPath();g.arc(q[0]+Math.sin(i*7+t*9)*9,q[1]+Math.cos(i*5+t*7)*9+8,(5+(op.trail-i)*.25)*(s>.5?1:.7),0,7);g.fill();g.restore()}}
 g.save();g.translate(x,y+bob);g.rotate(rot);
 if(op.alpha){g.globalAlpha=op.alpha[0]+(op.alpha[1]-op.alpha[0])*e}
 if(op.filter)g.filter=op.filter;if(op.glow){g.shadowColor='rgba(255,190,50,.95)';g.shadowBlur=op.glow}
 PO[nm]([0,0,s].concat(rest||[]),t,u);
 g.shadowBlur=0;g.filter='none';g.globalAlpha=1;
 for(const r of (op.ride||[])){const [n2,dx,dy,sc]=r;PO[n2]([dx*s,dy*s,sc*s].concat(r.slice(4)),t,u)}
 g.restore()};

// ===== BỘ KHỚP (rig) kiểu hoạt hình phẳng: người, cá, ngựa có khớp thật =====
function nxEnv(t){const E=window.ENV;if(E&&E.length){const i=t*24,a=Math.floor(i),f=i-a;return ((E[a]||0)*(1-f)+(E[a+1]||0)*f)}return Math.abs(Math.sin(t*11))*.7}
function nxLimb(x,y,a,l1,b,l2,w,col){const x1=x+Math.sin(a)*l1,y1=y+Math.cos(a)*l1,x2=x1+Math.sin(a+b)*l2,y2=y1+Math.cos(a+b)*l2;
 g.lineCap='round';g.lineJoin='round';if(window.OUT){g.strokeStyle='#1c1c1c';g.lineWidth=w+4.5;g.beginPath();g.moveTo(x,y);g.lineTo(x1,y1);g.lineTo(x2,y2);g.stroke()}g.strokeStyle=col;g.lineWidth=w;g.beginPath();g.moveTo(x,y);g.lineTo(x1,y1);g.lineTo(x2,y2);g.stroke();return [x2,y2]}
// đầu có tóc/mũ, mắt nhìn quanh, chớp, lông mày, miệng theo lời
function nxHead(c,t,o,hx,hy){const talk=o.talk,em=o.emo||'neutral';g.save();g.translate(hx,hy);g.rotate((o.tilt||0)+Math.sin(t*1.4)*.03+(talk?Math.sin(t*5)*.03:0));
 const hat=c.hat;
 if(hat==='long'||hat==='braid'){g.fillStyle=c.hair;g.beginPath();g.ellipse(0,4,31,33,0,0,7);g.fill();g.fillRect(-31,0,10,50);g.fillRect(21,0,10,50)}
 if(hat==='bun'){g.fillStyle=c.hair;g.beginPath();g.arc(-4,-36,12,0,7);g.fill()}
 g.fillStyle=c.skin;g.beginPath();g.ellipse(0,0,27,29,0,0,7);g.fill();
 g.fillStyle=c.hair;
 if(hat==='khandong'||hat==='khanrang'||hat==='khanvan'){g.fillStyle=(hat==='khandong'?'#2a3a6a':'#2a1a14');g.beginPath();g.ellipse(0,-14,29,19,0,Math.PI,0);g.fill();g.fillRect(-29,-17,58,9);g.fillStyle=c.trim;g.fillRect(-29,-10,58,3)}
 else if(hat==='canhchuon'){g.fillStyle='#1a1410';g.beginPath();g.ellipse(0,-12,27,20,0,Math.PI,0);g.fill();g.fillRect(-27,-14,54,8);g.fillRect(-62,-24+Math.sin(t*5)*2,40,5);g.fillRect(22,-24+Math.sin(t*5+1)*2,40,5)}
 else if(hat==='nonla'){g.fillStyle='#d8b868';g.beginPath();g.moveTo(-42,-8);g.lineTo(0,-46);g.lineTo(42,-8);g.closePath();g.fill()}
 else{g.beginPath();g.ellipse(0,-9,28,21,0,Math.PI,0);g.fill()}
 if(c.beard){g.fillStyle=c.beard;g.beginPath();g.moveTo(-17,10);g.quadraticCurveTo(Math.sin(t*3)*3,52,17,10);g.quadraticCurveTo(0,22,-17,10);g.fill()}
 const bl=((t%3.3)<.13)?.12:1,lx=(o.look?o.look[0]:Math.sin(t*.7)*.6),ly=(o.look?o.look[1]:0);
 for(const sx of [-1,1]){const ex=sx*10.5;g.fillStyle='#fff';g.strokeStyle='#2a1a14';g.lineWidth=1.6;g.beginPath();g.ellipse(ex,2,6.2,7.2*bl,0,0,7);g.fill();g.stroke();
  g.fillStyle='#1a1410';g.beginPath();g.arc(ex+lx*2.4,2+ly*2,2.8*(bl>.5?1:.2),0,7);g.fill();
  g.strokeStyle='#2a1a14';g.lineWidth=2.2;const up=(em==='shock'||em==='fear')?-5:0,an=(em==='anger')?(sx*3):0;g.beginPath();g.moveTo(ex-6,-9+up+an*-.5);g.lineTo(ex+6,-9+up+an*.5);g.stroke()}
 if(talk){const op=Math.max(0,Math.min(1,nxEnv(window.TM||t)*1.3));g.fillStyle='#7a2a30';g.beginPath();g.ellipse(0,15,4+op*2,1.5+op*7,0,0,7);g.fill()}
 else{g.strokeStyle='#7a2a30';g.lineWidth=2.2;g.beginPath();g.arc(0,11,6,.2,Math.PI-.2);g.stroke()}
 g.restore()}
// người đầy đủ khớp: o={cos,face,walk(bước/giây),pose:'wave'|'point'|'hold'|'bow',talk,look,emo,item:[tên,dx,dy,sc]}
PO.nxp=(a,t,u)=>{const [x,y,s,o0]=a,o=o0||{};const c=NXC[o.cos]||NXC.vn_mom;const f=o.face||1,wk=o.walk||0;
 const ph=t*wk*Math.PI*2,sw=Math.sin(ph),bob=wk?-Math.abs(Math.cos(ph))*4:Math.sin(t*2.2)*1.2;
 g.save();g.translate(x,y);g.scale(f*s*.6,s*.6);
 g.fillStyle='rgba(60,30,10,.18)';g.beginPath();g.ellipse(0,0,36,6,0,0,7);g.fill();
 const L=c.kind==='long',lc=L?'#f4efe4':(c.pants||'#444');
 for(const sd of [-1,1]){const p=ph+(sd>0?Math.PI:0),hipA=wk?Math.sin(p)*.55:0,kn=wk?-Math.max(0,Math.cos(p))*.7:0;
  const e=nxLimb(sd*7,-50+bob,hipA,24,kn,24,11,lc);g.fillStyle='#2a2018';g.beginPath();g.ellipse(e[0]+3,e[1]+1,10,5,0,0,7);g.fill()}
 // thân
 g.fillStyle=c.main;g.beginPath();
 if(L){g.moveTo(-19,-100+bob);g.quadraticCurveTo(-30,-50,-27+Math.sin(t*3)*1.5,-12);g.lineTo(27+Math.sin(t*3)*1.5,-12);g.quadraticCurveTo(30,-50,19,-100+bob)}
 else{g.moveTo(-20,-100+bob);g.lineTo(-22,-48+bob);g.lineTo(22,-48+bob);g.lineTo(20,-100+bob)}
 g.closePath();g.fill();g.fillStyle=c.trim;if(L){g.fillRect(-1.5,-98+bob,3,86)}else{g.fillRect(-21,-64+bob,42,5)}
 g.beginPath();g.moveTo(-9,-101+bob);g.lineTo(9,-101+bob);g.lineTo(0,-90+bob);g.closePath();g.fill();
 // tay: khớp vai-khuỷu
 const pose=o.pose||'idle';let hands=[];
 for(const sd of [-1,1]){let A,B;const front=(sd>0);
  if(pose==='wave'&&front){A=2.55;B=Math.sin(t*10)*.7+.2}
  else if(pose==='point'&&front){A=1.5;B=.1}
  else if(pose==='hold'){A=.95;B=1.1}
  else if(pose==='bow'){A=.5;B=.7}
  else{A=(wk?-Math.sin(ph+(sd>0?0:Math.PI))*.6:.12+Math.sin(t*1.6+sd)*.04);B=.22+(wk?.15:0)}
  if(o.talk&&!front&&pose==='idle'){A=.45+Math.sin(t*4)*.18;B=.9}
  const e=nxLimb(sd*18,-95+bob,A,22,B,22,10,c.main);
  g.fillStyle=c.skin;g.beginPath();g.arc(e[0],e[1],6,0,7);g.fill();hands.push(e)}
 if(o.item){const h=hands[1];PO[o.item[0]]&&PO[o.item[0]]([h[0]+(o.item[1]||0),h[1]+(o.item[2]||0),o.item[3]||1].concat(o.item.slice(4)),t,u)}
 g.fillStyle=c.skin;g.fillRect(-5,-106+bob,10,10);
 nxHead(c,t,o,0,-128+bob+(pose==='bow'?10:0));
 g.restore()};

// cá chép nhiều đốt: thân uốn lượn theo sóng, đuôi vẫy, vây ngực phẩy. Đầu quay về +x khi f=1
PO.carpR=(a,t,u)=>{const [x,y,s,f,o0]=a,o=o0||{};g.save();g.translate(x,y);g.scale((f||1)*(s||1),s||1);
 const N=9,pts=[];const amp=o.amp==null?9:o.amp,sp=o.sp||6;
 for(let i=0;i<N;i++){const k=i/(N-1);pts.push([110-k*215,Math.sin(t*sp-k*4.2)*amp*(.15+k*1.1)])}
 const th=[0,30,36,34,28,21,15,10,7];
 // đuôi
 const e=pts[N-1],e2=pts[N-2],ang=Math.atan2(e[1]-e2[1],e[0]-e2[0]);g.save();g.translate(e[0],e[1]);g.rotate(ang+Math.sin(t*sp-4.2)*.25);
 g.fillStyle='#ff9a3a';g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-30,-36,-52,-42);g.quadraticCurveTo(-40,0,-52,42);g.quadraticCurveTo(-30,36,0,0);g.fill();g.restore();
 // thân
 g.fillStyle='#ff8a2a';g.beginPath();
 g.moveTo(pts[0][0]+14,pts[0][1]);for(let i=0;i<N;i++)g.lineTo(pts[i][0],pts[i][1]-th[i]);
 for(let i=N-1;i>=0;i--)g.lineTo(pts[i][0],pts[i][1]+th[i]*.85);g.closePath();g.fill();
 g.fillStyle='#ffd8a0';g.beginPath();g.moveTo(pts[1][0],pts[1][1]+6);for(let i=1;i<N-1;i++)g.lineTo(pts[i][0],pts[i][1]+th[i]*.8);for(let i=N-2;i>=1;i--)g.lineTo(pts[i][0],pts[i][1]+th[i]*.4);g.closePath();g.fill();
 g.strokeStyle='rgba(200,80,20,.55)';g.lineWidth=2;for(let i=2;i<N-2;i++)for(const dy of [-.4,.1]){g.beginPath();g.arc(pts[i][0]+6,pts[i][1]+th[i]*dy,10,.3,2.4);g.stroke()}
 // vây lưng
 g.fillStyle='#ff6a1a';g.beginPath();g.moveTo(pts[2][0],pts[2][1]-th[2]);g.quadraticCurveTo(pts[3][0],pts[3][1]-th[3]-34,pts[5][0],pts[5][1]-th[5]);g.closePath();g.fill();
 // vây ngực phẩy
 g.save();g.translate(pts[1][0]-8,pts[1][1]+14);g.rotate(.5+Math.sin(t*sp*1.3)*.5);g.fillStyle='#ff7a22';g.beginPath();g.ellipse(-16,0,24,8,0,0,7);g.fill();g.restore();
 // mắt, miệng, râu
 g.fillStyle='#fff';g.beginPath();g.arc(pts[0][0]-12,pts[0][1]-10,8,0,7);g.fill();g.fillStyle='#1a1410';g.beginPath();g.arc(pts[0][0]-10,pts[0][1]-10,4,0,7);g.fill();
 const mo=Math.max(0,Math.sin(t*3))*5;g.strokeStyle='#a83a10';g.lineWidth=3;g.beginPath();g.moveTo(pts[0][0]+14,pts[0][1]+2);g.lineTo(pts[0][0]+4,pts[0][1]+6+mo);g.stroke();
 g.strokeStyle='#ffb050';g.lineWidth=2;for(const sg of [-1,1]){g.beginPath();g.moveTo(pts[0][0]+10,pts[0][1]+6);g.quadraticCurveTo(pts[0][0]+28,pts[0][1]+14+sg*8+Math.sin(t*5+sg)*5,pts[0][0]+36,pts[0][1]+6+sg*14+Math.sin(t*5)*6);g.stroke()}
 g.restore()};
// vị trí lưng cá để ông Táo ngồi (theo cùng sóng): trả về [x,y] cục bộ
function carpBack(t,o,k){const amp=(o&&o.amp!=null)?o.amp:9,sp=(o&&o.sp)||6;return [110-k*215,Math.sin(t*sp-k*4.2)*amp*(.15+k*1.1)-34]}
// ông Táo ngồi cưỡi: hai tay nắm râu cá, chân đung đưa, râu và mũ bay
PO.taoR=(a,t,u)=>{const [x,y,s,o0]=a,o=o0||{};const c={kind:'long',main:'#c8281c',trim:'#f0c040',skin:'#f0d0a0',hair:'#2a1a14',hat:'canhchuon',beard:'#f4f0e8'};
 g.save();g.translate(x,y);g.scale(s*.6,s*.6);
 const bob=Math.sin(t*6)*2;
 // chân đung đưa
 for(const sd of [0,1]){const e=nxLimb(sd*10-4,-4,1.35+Math.sin(t*5+sd*1.7)*.15,22,-1.35,22,11,'#f4efe4');g.fillStyle='#1a1410';g.beginPath();g.ellipse(e[0]+2,e[1]+2,10,5,0,0,7);g.fill()}
 g.fillStyle=c.main;g.beginPath();g.moveTo(-22,-4);g.lineTo(-19,-62+bob);g.lineTo(19,-62+bob);g.lineTo(23,-4);g.closePath();g.fill();
 g.fillStyle=c.trim;g.fillRect(-20,-34+bob,40,6);g.fillRect(-2,-62+bob,4,58);
 // tay nắm phía trước
 for(const sd of [0,1]){const e=nxLimb(sd*8,-58+bob,1.1+Math.sin(t*6+sd)*.1,22,.7,20,10,c.main);g.fillStyle=c.skin;g.beginPath();g.arc(e[0],e[1],6,0,7);g.fill()}
 g.fillStyle=c.skin;g.fillRect(-5,-70+bob,10,10);
 nxHead(c,t,Object.assign({talk:0,look:[1,-.2]},o),0,-92+bob);
 g.restore()};
// ngựa nhiều khớp: 4 chân phi, cổ gật, bờm và đuôi tung. Mặt quay +x khi f=1; o.gold = ngựa vàng bốc lửa
PO.horseR=(a,t,u)=>{const [x,y,s,f,o0]=a,o=o0||{};const sp=o.sp||9,ph=t*sp;g.save();g.translate(x,y);g.scale((f||1)*(s||1),s||1);
 const C=o.gold?['#f6c23a','#e89a20','#fff0a0']:['#d8403a','#a82a24','#f6d27a'];
 if(o.gold){g.shadowColor='rgba(255,170,40,.9)';g.shadowBlur=24}
 const bob=Math.sin(ph*2)*5;g.translate(0,bob-60);
 const leg=(hx,hy,p,col)=>{const a1=Math.sin(p)*.9,b=-Math.max(0,Math.cos(p))*1.1-.15;nxLimb(hx,hy,a1,34,b,34,12,col)};
 leg(-44,26,ph+Math.PI,C[1]);leg(46,26,ph+Math.PI*.5,C[1]);
 // đuôi
 g.strokeStyle=C[1];g.lineWidth=9;g.lineCap='round';g.beginPath();g.moveTo(-60,-6);g.bezierCurveTo(-90,-14+Math.sin(ph)*8,-100,14,-96+Math.sin(ph+1)*8,40);g.stroke();
 // thân
 g.fillStyle=C[0];g.beginPath();g.ellipse(0,0,66,36,0,0,7);g.fill();
 g.fillStyle=C[2];g.fillRect(-30,-36,60,8);g.beginPath();g.arc(0,0,9,0,7);g.fill();
 // cổ + đầu
 g.save();g.translate(52,-18);g.rotate(-.5+Math.sin(ph*2+1)*.12);g.fillStyle=C[0];g.beginPath();g.moveTo(-18,10);g.lineTo(-6,-52);g.lineTo(22,-50);g.lineTo(26,16);g.closePath();g.fill();
 g.translate(14,-56);g.rotate(.7);g.beginPath();g.ellipse(16,0,40,21,0,0,7);g.fill();g.fillStyle='#1a1410';g.beginPath();g.arc(8,-4,3.5,0,7);g.fill();g.fillStyle=C[1];g.beginPath();g.moveTo(-8,-10);g.lineTo(-2,-32);g.lineTo(6,-10);g.fill();g.restore();
 // bờm
 g.strokeStyle=C[2];g.lineWidth=7;for(let i=0;i<5;i++){g.beginPath();g.moveTo(54+i*-2,-36-i*9);g.quadraticCurveTo(30,-50-i*8+Math.sin(ph+i)*7,14,-34-i*6+Math.sin(ph+i*.6)*6);g.stroke()}
 leg(-30,26,ph+Math.PI*1.5,C[0]);leg(32,26,ph,C[0]);
 g.restore()};
PO.carpTao=(a,t,u)=>{const [x,y,s,f]=a;PO.carpR([x,y,s,f],t,u);const b=carpBack(t,{},.36);g.save();g.translate(x,y);g.scale((f||1)*(s||1),s||1);PO.taoR([b[0],b[1]+14,1.7,{}],t,u);g.restore()};

// ===== KIỂU "VIDEO MẪU": đầu tròn trắng viền đen, tóc đa giác đen, tay trắng, nền phẳng viền đen =====
const RF={mom:{body:'#a98399',hair:'bun',hem:1},dad:{body:'#7f9488',hair:'short',badge:1},kid:{body:'#d8745a',hair:'short',small:.78,badge:0},
 grandpa:{body:'#6a7a98',hair:'khan',beard:1},tao:{body:'#c8504a',hair:'canh',beard:1,hem:1},grandma:{body:'#8a6a98',hair:'bun',hem:1,white:1},jade:{body:'#e0b830',hair:'canh',beard:1,hem:1}};
function rfOut(w,col,fn){g.lineCap='round';g.lineJoin='round';g.strokeStyle='#1c1c1c';g.lineWidth=w+4.5;fn();g.strokeStyle=col;g.lineWidth=w;fn()}
function rfHead(c,t,o,hx,hy,talk){g.save();g.translate(hx,hy);g.rotate((o.tilt||0)+Math.sin(t*1.3)*.025);
 const R=34;
 if(c.hair==='bun'){g.fillStyle='#1c1c1c';g.beginPath();g.arc(R-4,-2,14,0,7);g.fill()}
 g.fillStyle='#f8f8f8';g.strokeStyle='#1c1c1c';g.lineWidth=3;g.beginPath();g.arc(0,0,R,0,7);g.fill();g.stroke();
 g.fillStyle='#1c1c1c';
 if(c.hair==='khan'){g.beginPath();g.ellipse(0,-20,R+2,18,0,Math.PI,0);g.fill();g.fillRect(-R-2,-22,2*R+4,10)}
 else if(c.hair==='canh'){g.beginPath();g.ellipse(0,-20,R-2,17,0,Math.PI,0);g.fill();g.fillRect(-R,-22,2*R,9);g.fillRect(-R-30,-24+Math.sin(t*5)*2,34,6);g.fillRect(R-4,-24+Math.sin(t*5+1)*2,34,6)}
 else{g.beginPath();g.moveTo(-R-2,-12);g.lineTo(-R+6,-R-2);g.lineTo(2,-R-10);g.lineTo(R-4,-R-2);g.lineTo(R+4,-12);g.lineTo(R-8,-20);g.lineTo(-R+10,-18);g.closePath();g.fill()}
 if(c.beard){g.fillStyle='#f0f0f0';g.strokeStyle='#1c1c1c';g.lineWidth=2.5;g.beginPath();g.moveTo(-22,22);g.quadraticCurveTo(Math.sin(t*3)*4,72,22,22);g.quadraticCurveTo(0,34,-22,22);g.fill();g.stroke()}
 const bl=((t%3.4)<.13)?.1:1,lx=o.look?o.look[0]:Math.sin(t*.8)*.7;
 for(const sx of [-1,1]){const ex=sx*13;g.fillStyle='#fff';g.strokeStyle='#1c1c1c';g.lineWidth=2.4;g.beginPath();g.ellipse(ex,-2,11,6.5*bl,0,0,7);g.fill();g.stroke();
  g.fillStyle='#1c1c1c';g.beginPath();g.arc(ex+lx*4,-2,3.4*(bl>.5?1:.3),0,7);g.fill();
  g.strokeStyle='#1c1c1c';g.lineWidth=2;g.beginPath();g.moveTo(ex-9,-14+(o.emo==='shock'?-4:0));g.lineTo(ex+9,-15+(o.emo==='shock'?-4:0)+(sx*1.5));g.stroke()}
 if(talk){const op=Math.max(0,Math.min(1,nxEnv(window.TM||t)*1.3));g.fillStyle='#7a3a3a';g.strokeStyle='#1c1c1c';g.lineWidth=2;g.beginPath();g.ellipse(0,18,5+op*3,2+op*8,0,0,7);g.fill();g.stroke()}
 else{g.strokeStyle='#1c1c1c';g.lineWidth=2.4;g.beginPath();g.arc(0,14,8,.25,Math.PI-.25);g.stroke()}
 g.restore()}
PO.rfp=(a,t,u)=>{const [x,y,s,o0]=a,o=o0||{};const c=RF[o.cos]||RF.mom;const f=o.face||1,wk=o.walk||0,k=s*(c.small||1);
 const ph=t*wk*Math.PI*2,bob=wk?-Math.abs(Math.cos(ph))*5:Math.sin(t*2)*1.2;
 g.save();g.translate(x,y+(o.sit?44*k:0));g.scale(f*k,k);
 if(!o.sit){g.fillStyle='rgba(0,0,0,.12)';g.beginPath();g.ellipse(0,0,40,7,0,0,7);g.fill()}
 for(const sd of [-1,1]){const p=ph+(sd>0?Math.PI:0),A=o.sit?(1.45+Math.sin(t*5+sd*1.6)*.12):(wk?Math.sin(p)*.5:0),B=o.sit?-1.35:(wk?-Math.max(0,Math.cos(p))*.6:0);
  const e=nxLimb(sd*14,-44+bob,A,22,B,20,16,'#3a3f3c');g.fillStyle='#2a2a2a';g.strokeStyle='#1c1c1c';g.lineWidth=2;g.beginPath();g.ellipse(e[0]+4,e[1]+1,14,6,0,0,7);g.fill();g.stroke()}
 g.fillStyle=c.body;g.strokeStyle='#1c1c1c';g.lineWidth=2.5;g.beginPath();
 if(c.hem){g.moveTo(-30,-98+bob);g.lineTo(30,-98+bob);g.lineTo(40+Math.sin(t*3)*2,-18);g.lineTo(-40+Math.sin(t*3)*2,-18)}else{g.moveTo(-30,-98+bob);g.lineTo(30,-98+bob);g.lineTo(33,-44+bob);g.lineTo(-33,-44+bob)}
 g.closePath();g.fill();g.stroke();
 if(c.badge){g.fillStyle='#c4d0cc';g.fillRect(6,-82+bob,20,12);g.strokeRect(6,-82+bob,20,12)}
 if(c.hem&&!c.white){g.fillStyle='rgba(255,255,255,.25)';g.fillRect(-2,-98+bob,4,80)}
 const pose=o.pose||'idle';const HH=[];
 for(const sd of [-1,1]){const front=sd>0;let A,B;
  if(pose==='wave'&&front){A=2.5;B=Math.sin(t*9)*.7+.3}else if(pose==='point'&&front){A=1.55;B=.05}else if(pose==='bow'){A=.6;B=.6}
  else{A=wk?-Math.sin(ph+(front?0:Math.PI))*.55:.08;B=.18}
  if(o.talk&&pose==='idle'&&!front){A=.5+Math.sin(t*4)*.15;B=.7}
  const sx=sd*31,sy=-94+bob;const x1=sx+Math.sin(A)*30,y1=sy+Math.cos(A)*30,x2=x1+Math.sin(A+B)*28,y2=y1+Math.cos(A+B)*28;
  rfOut(11,'#fafafa',()=>{g.beginPath();g.moveTo(sx,sy);g.lineTo(x1,y1);g.lineTo(x2,y2);g.stroke()});
  g.fillStyle='#fafafa';g.strokeStyle='#1c1c1c';g.lineWidth=2.5;g.beginPath();g.arc(x2,y2,7,0,7);g.fill();g.stroke();HH.push([x2,y2])}
 if(o.item){const h=HH[HH.length-1];g.save();PO[o.item[0]]&&PO[o.item[0]]([h[0]+(o.item[1]||0),h[1]+(o.item[2]||0),o.item[3]||1].concat(o.item.slice(4)),t,u);g.restore()}
 g.fillStyle='#f8f8f8';g.fillRect(-4,-102+bob,8,8);
 rfHead(c,t,o,0,-132+bob,o.talk);
 g.restore()};
// nền kiểu video mẫu: tường be, sàn xám, viền đen mảnh; đồ vật phẳng
PBG.rfnha=(t)=>{g.fillStyle='#cbc6b9';g.fillRect(0,0,PW,PH);g.fillStyle='#a5a798';g.fillRect(0,300,PW,105);g.fillStyle='#1c1c1c';g.fillRect(0,299,PW,2);
 g.fillStyle='#9fb0a8';g.strokeStyle='#1c1c1c';g.lineWidth=2.5;g.fillRect(470,60,130,150);g.strokeRect(470,60,130,150);g.beginPath();g.moveTo(535,60);g.lineTo(535,210);g.stroke();
 g.fillStyle='#8a7a68';g.fillRect(40,70,80,230);g.strokeRect(40,70,80,230);g.fillStyle='#c2d0cc';g.fillRect(50,82,60,100);g.strokeRect(50,82,60,100)};
PO.rfaltar=(a)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#b8503a';g.strokeStyle='#1c1c1c';g.lineWidth=2.5;g.fillRect(-70,-80,140,80);g.strokeRect(-70,-80,140,80);g.fillStyle='#d8b050';g.fillRect(-70,-86,140,8);g.strokeRect(-70,-86,140,8);
 g.fillStyle='#e8d078';g.fillRect(-48,-120,10,34);g.strokeRect(-48,-120,10,34);g.fillRect(38,-120,10,34);g.strokeRect(38,-120,10,34);g.fillStyle='#e06a2a';g.beginPath();g.arc(0,-98,14,0,7);g.fill();g.stroke();g.restore()};

// ===== viền đen tự động cho vật vẽ bằng fill (cá, ngựa, đồ vật) =====
(function(){const f0=g.fill.bind(g);g.fill=function(...a){f0(...a);if(window.OUT){g.save();g.strokeStyle='#1c1c1c';g.lineWidth=2.5;g.lineJoin='round';g.stroke();g.restore()}}})();
const OUTW=(nm)=>(a,t,u)=>{window.OUT=1;try{PO[nm](a,t,u)}finally{window.OUT=0}};
PO.carpO=OUTW('carpR');PO.horseO=OUTW('horseR');PO.cloudsO=OUTW('clouds');
PO.carpTaoO=(a,t,u)=>{const [x,y,s,f]=a;window.OUT=1;PO.carpR([x,y,s,f],t,u);window.OUT=0;const b=carpBack(t,{},.36);g.save();g.translate(x,y);g.scale((f||1)*(s||1),s||1);PO.rfp([b[0],b[1]+4,.85,{cos:'tao',sit:1,talk:0,look:[1,0]}],t,u);g.restore()};
PBG.rfao=(t)=>{g.fillStyle='#cfdcd8';g.fillRect(0,0,PW,PH);g.fillStyle='#b4c49a';g.fillRect(0,250,PW,155);g.fillStyle='#1c1c1c';g.fillRect(0,249,PW,2);
 g.fillStyle='#8fb0c0';g.strokeStyle='#1c1c1c';g.lineWidth=2.5;g.beginPath();g.ellipse(360,330,300,62,0,0,7);g.fill();g.stroke();
 g.strokeStyle='rgba(255,255,255,.6)';g.lineWidth=2;for(let i=0;i<4;i++){g.beginPath();for(let x=110;x<=610;x+=10){const yy=316+i*12+Math.sin(x*.05+t*2+i)*2;x>110?g.lineTo(x,yy):g.moveTo(x,yy)}g.stroke()}};
PBG.rfsky=(t)=>{g.fillStyle='#bcd6e4';g.fillRect(0,0,PW,PH);g.fillStyle='#dbe8ee';g.fillRect(0,300,PW,105)};
PBG.rfpaper=(t)=>{g.fillStyle='#cbc6b9';g.fillRect(0,0,PW,PH)};
PO.rfstove=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#9a6a52';g.strokeStyle='#1c1c1c';g.lineWidth=2.5;g.fillRect(-70,-80,140,80);g.strokeRect(-70,-80,140,80);
 g.fillStyle='#2a2420';g.fillRect(-26,-50,52,40);g.strokeRect(-26,-50,52,40);
 g.fillStyle='#e8601c';g.beginPath();g.moveTo(-16,-10);g.quadraticCurveTo(-14,-34-Math.sin(t*9)*5,0,-44);g.quadraticCurveTo(14,-34+Math.sin(t*8)*5,16,-10);g.closePath();g.fill();g.stroke();
 g.fillStyle='#3a3a3a';g.fillRect(-40,-100,80,22);g.strokeRect(-40,-100,80,22);g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=3;for(let i=0;i<2;i++){g.beginPath();g.moveTo(-12+i*24,-104);g.bezierCurveTo(-20+i*24+Math.sin(t*3+i)*8,-124,-4+i*24,-136,-12+i*24,-156);g.stroke()}g.restore()};
PO.rflumps=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#8a5a3a';g.strokeStyle='#1c1c1c';g.lineWidth=2.5;
 for(const dx of [-60,0,60]){g.beginPath();g.moveTo(dx-26,0);g.quadraticCurveTo(dx-22,-62,dx,-66);g.quadraticCurveTo(dx+22,-62,dx+26,0);g.closePath();g.fill();g.stroke()}
 g.fillStyle='#3a3a3a';g.fillRect(-70,-92,140,28);g.strokeRect(-70,-92,140,28);g.restore()};
PO.rfcal=(a)=>{const [x,y,s,num,lab]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#fafafa';g.strokeStyle='#1c1c1c';g.lineWidth=3;g.fillRect(-60,-80,120,150);g.strokeRect(-60,-80,120,150);g.fillStyle='#c8404a';g.fillRect(-60,-80,120,34);g.strokeRect(-60,-80,120,34);
 g.fillStyle='#fff';g.font='bold 20px sans-serif';g.textAlign='center';g.fillText(lab||'THÁNG CHẠP',0,-56);g.fillStyle='#1c1c1c';g.font='bold 64px sans-serif';g.fillText(String(num||23),0,30);g.restore()};
PO.rfscroll=(a)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#f4ecd0';g.strokeStyle='#1c1c1c';g.lineWidth=2.5;g.fillRect(-34,-22,68,44);g.strokeRect(-34,-22,68,44);g.fillStyle='#c8404a';g.fillRect(-40,-26,8,52);g.fillRect(32,-26,8,52);g.fillStyle='#1c1c1c';for(let i=0;i<3;i++)g.fillRect(-22,-12+i*11,44,3);g.restore()};
PO.rfhatset=(a)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle='#1c1c1c';g.lineWidth=2.5;
 g.fillStyle='#c8504a';g.beginPath();g.moveTo(-26,-50);g.lineTo(26,-50);g.lineTo(34,0);g.lineTo(-34,0);g.closePath();g.fill();g.stroke();
 g.fillStyle='#1c1c1c';g.fillRect(-26,-70,52,16);g.fillRect(-60,-66,34,5);g.fillRect(26,-66,34,5);
 g.fillStyle='#2a2a2a';g.fillRect(48,-28,22,28);g.strokeRect(48,-28,22,28);g.fillRect(76,-28,22,28);g.strokeRect(76,-28,22,28);g.restore()};
PO.rfmop=(a,t)=>{const [x,y,s,sw]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.rotate(Math.sin(t*(sw||6))*.25);g.fillStyle='#8a6a48';g.strokeStyle='#1c1c1c';g.lineWidth=2.5;g.fillRect(-4,-110,8,110);g.strokeRect(-4,-110,8,110);g.fillStyle='#d8c070';g.beginPath();g.moveTo(-22,0);g.lineTo(22,0);g.lineTo(30,34);g.lineTo(-30,34);g.closePath();g.fill();g.stroke();g.restore()};
PO.rfq=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y+Math.sin(t*3)*4);g.scale(s||1,s||1);g.fillStyle='#c8404a';g.strokeStyle='#1c1c1c';g.lineWidth=4;g.font='900 90px sans-serif';g.textAlign='center';g.strokeText('?',0,0);g.fillText('?',0,0);g.restore()};
PO.rftag=(a)=>{const [x,y,s,txt]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.font='bold 24px sans-serif';const w=g.measureText(txt).width+28;g.fillStyle='#fafafa';g.strokeStyle='#1c1c1c';g.lineWidth=2.5;g.beginPath();g.roundRect?g.roundRect(-w/2,-20,w,40,8):g.rect(-w/2,-20,w,40);g.fill();g.stroke();g.fillStyle='#1c1c1c';g.textAlign='center';g.fillText(txt,0,8);g.restore()};
PO.rfpond=(a,t)=>{};

// ===== PROP MỚI cho tập 4 v2: chia khung, lật lịch, khói, thác, ngai, sổ, chậu, nhà, đường =====
PO.panel=(a,t,u)=>{const [x,y,w,h,col,objs]=a;g.save();g.beginPath();g.rect(x,y,w,h);g.clip();g.fillStyle=col||'#cbc6b9';g.fillRect(x,y,w,h);g.fillStyle='rgba(0,0,0,.09)';g.fillRect(x,y+h*.72,w,h*.28);g.translate(x,y);for(const o of objs)PO[o[0]]&&PO[o[0]](o.slice(1),t,u);g.restore();g.strokeStyle='#1c1c1c';g.lineWidth=3;g.strokeRect(x,y,w,h)};
PO.rfcalflip=(a,t,u)=>{const [x,y,s,n0,n1,lab]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);const k=Math.min(1,u*1.7);const num=typeof n1==='string'?(k<1?Math.round(n0+(23-n0)*k):n1):Math.round(n0+(n1-n0)*k);
 g.fillStyle='#fafafa';g.strokeStyle='#1c1c1c';g.lineWidth=3;g.fillRect(-60,-80,120,150);g.strokeRect(-60,-80,120,150);g.fillStyle='#c8404a';g.fillRect(-60,-80,120,34);g.strokeRect(-60,-80,120,34);
 g.fillStyle='#fff';g.font='bold 18px sans-serif';g.textAlign='center';g.fillText(lab||'THÁNG CHẠP',0,-57);g.fillStyle='#1c1c1c';g.font='bold '+(String(num).length>3?30:64)+'px sans-serif';g.fillText(String(num),0,String(num).length>3?22:30);
 if(k<1&&String(n0)!==String(n1)){const sc=Math.abs(Math.cos(t*11));g.save();g.translate(0,-44);g.scale(1,sc);g.fillStyle='#fafafa';g.fillRect(-60,0,120,60);g.strokeRect(-60,0,120,60);g.restore()}
 g.restore()};
PO.smoke=(a,t)=>{const [x,y,s,h]=a;g.save();for(let i=0;i<9;i++){const k=((t*.45+i/9)%1);const r=(10+k*24)*(s||1);g.globalAlpha=(1-k)*.85;g.fillStyle='#f4f4f4';g.strokeStyle='#1c1c1c';g.lineWidth=2;g.beginPath();g.arc(x+Math.sin(t*1.5+i)*14*k,y-k*(h||160),r,0,7);g.fill();g.stroke()}g.restore()};
PO.rfthac=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#8a8478';g.strokeStyle='#1c1c1c';g.lineWidth=3;
 g.beginPath();g.moveTo(-200,0);g.lineTo(-200,-260);g.lineTo(-60,-260);g.lineTo(-60,0);g.closePath();g.fill();g.stroke();g.beginPath();g.moveTo(200,0);g.lineTo(200,-260);g.lineTo(60,-260);g.lineTo(60,0);g.closePath();g.fill();g.stroke();
 g.fillStyle='#9ec8e0';g.fillRect(-60,-260,120,260);g.strokeStyle='rgba(255,255,255,.85)';g.lineWidth=4;for(let i=0;i<6;i++){const xx=-48+i*19,k=((t*1.6+i*.31)%1);g.beginPath();g.moveTo(xx,-260+k*200);g.lineTo(xx,-220+k*200);g.stroke()}
 g.fillStyle='#d8ecf6';g.strokeStyle='#1c1c1c';g.lineWidth=3;g.beginPath();g.ellipse(0,6,120,24,0,0,7);g.fill();g.stroke();g.restore()};
PO.rfthrone=(a)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#d8a838';g.strokeStyle='#1c1c1c';g.lineWidth=3;g.fillRect(-60,-170,120,170);g.strokeRect(-60,-170,120,170);g.fillStyle='#b8402a';g.fillRect(-44,-150,88,110);g.strokeRect(-44,-150,88,110);g.fillStyle='#d8a838';g.fillRect(-80,-30,160,30);g.strokeRect(-80,-30,160,30);g.restore()};
PO.rfso=(a,t,u)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#f4ecd0';g.strokeStyle='#1c1c1c';g.lineWidth=3;g.fillRect(-120,-70,115,140);g.strokeRect(-120,-70,115,140);g.fillRect(5,-70,115,140);g.strokeRect(5,-70,115,140);
 if(u>.15){g.fillStyle='#fff';g.beginPath();g.ellipse(-62,-20,26,16,0,0,Math.PI);g.fill();g.stroke();g.strokeStyle='#e8601c';g.beginPath();g.moveTo(-70,-30);g.lineTo(-62,-44);g.lineTo(-54,-30);g.stroke()}
 if(u>.45){g.fillStyle='#fff';g.strokeStyle='#1c1c1c';g.beginPath();g.arc(62,-24,24,0,7);g.fill();g.stroke();g.fillStyle='#1c1c1c';g.fillRect(52,-30,5,5);g.fillRect(67,-30,5,5);g.beginPath();g.arc(62,-18,10,.2,Math.PI-.2);g.stroke()}
 if(u>.75){g.fillStyle='#3a3a3a';g.fillRect(-90,24,56,30);g.strokeRect(-90,24,56,30);g.strokeStyle='#888';g.lineWidth=4;g.beginPath();g.moveTo(-70,20);g.bezierCurveTo(-76,6,-60,0,-66,-12);g.stroke()}
 g.restore()};
PO.rfbasin=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#c8504a';g.strokeStyle='#1c1c1c';g.lineWidth=3;g.beginPath();g.ellipse(0,10,96,30,0,0,7);g.fill();g.stroke();g.fillStyle='#8fb8d0';g.beginPath();g.ellipse(0,6,84,22,0,0,7);g.fill();g.stroke();
 window.OUT=1;PO.carpR([Math.sin(t*1.3)*30,6,.28,Math.cos(t*1.3)>0?1:-1,{amp:6,sp:5}],t);window.OUT=0;g.restore()};
PO.rfhouse=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#e8dcc0';g.strokeStyle='#1c1c1c';g.lineWidth=3;g.fillRect(-60,-70,120,70);g.strokeRect(-60,-70,120,70);g.fillStyle='#c8504a';g.beginPath();g.moveTo(-72,-70);g.lineTo(0,-120);g.lineTo(72,-70);g.closePath();g.fill();g.stroke();g.fillStyle='#8a5a3a';g.fillRect(-14,-46,28,46);g.strokeRect(-14,-46,28,46);g.restore()};
PO.rfpath=(a,t)=>{const [x0,y0,cx,cy,x1,y1]=a;g.save();g.strokeStyle='rgba(255,255,255,.9)';g.lineWidth=7;g.setLineDash([16,14]);g.lineDashOffset=-t*30;g.beginPath();g.moveTo(x0,y0);g.quadraticCurveTo(cx,cy,x1,y1);g.stroke();g.restore()};
PO.rfmam=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#a8683a';g.strokeStyle='#1c1c1c';g.lineWidth=3;g.beginPath();g.ellipse(0,0,130,28,0,0,7);g.fill();g.stroke();g.fillRect(-14,0,28,50);for(const dx of [-80,-30,30,80]){g.fillStyle='#fafafa';g.beginPath();g.ellipse(dx,-4,20,9,0,0,7);g.fill();g.stroke();g.fillStyle='#e8a030';g.beginPath();g.ellipse(dx,-8,13,5,0,0,7);g.fill()}g.restore()};
PO.rfbundle=(a)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#b8803a';g.strokeStyle='#1c1c1c';g.lineWidth=2.5;g.beginPath();g.arc(0,0,20,0,7);g.fill();g.stroke();g.beginPath();g.moveTo(-6,-18);g.lineTo(0,-28);g.lineTo(6,-18);g.stroke();g.restore()};
PO.rflight=(a,t)=>{const [x,y,w,h]=a;g.save();g.fillStyle='rgba(255,240,150,'+(.35+Math.sin(t*3)*.08)+')';g.beginPath();g.moveTo(x-20,y);g.lineTo(x+20,y);g.lineTo(x+w,y+h);g.lineTo(x-w,y+h);g.closePath();g.fill();g.restore()};
PO.rfbanh=(a)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#4a8a3a';g.strokeStyle='#1c1c1c';g.lineWidth=2.5;g.fillRect(-28,-28,56,56);g.strokeRect(-28,-28,56,56);g.strokeStyle='#d8e8a0';g.beginPath();g.moveTo(-28,0);g.lineTo(28,0);g.moveTo(0,-28);g.lineTo(0,28);g.stroke();g.restore()};
PO.horseTaoO=(a,t,u)=>{const [x,y,s,f]=a;window.OUT=1;PO.horseR([x,y,s,f,{sp:9}],t,u);window.OUT=0;const bob=Math.sin(t*9*2)*5;g.save();g.translate(x,y+bob*s);g.scale((f||1)*(s||1),s||1);PO.rfp([-6,-84,.8,{cos:'tao',sit:1,look:[1,0]}],t,u);g.restore()};

// ===== PROP MỚI cho tập 4 v3 (storyboard đạo diễn) =====
PBG.rfsang=(t)=>{const gr=g.createLinearGradient(0,0,0,300);gr.addColorStop(0,'#b9cfd8');gr.addColorStop(1,'#e8e2d2');g.fillStyle=gr;g.fillRect(0,0,PW,PH);
 g.fillStyle='#d2c6a2';g.fillRect(0,300,PW,105);g.fillStyle='#1c1c1c';g.fillRect(0,299,PW,2);
 g.fillStyle='rgba(255,255,255,.55)';for(let i=0;i<5;i++){g.beginPath();g.ellipse(90+i*150+Math.sin(t*.4+i)*14,262+(i%2)*14,110,22,0,0,7);g.fill()}};
PBG.rfdong=(t)=>{const gr=g.createLinearGradient(0,0,0,230);gr.addColorStop(0,'#f6c88a');gr.addColorStop(1,'#fbe6b8');g.fillStyle=gr;g.fillRect(0,0,PW,PH);
 g.fillStyle='#f0a050';g.beginPath();g.arc(560,200,42,0,7);g.fill();g.fillStyle='#8fb870';g.fillRect(0,215,PW,190);g.fillStyle='#1c1c1c';g.fillRect(0,214,PW,2);
 g.strokeStyle='#6f9a54';g.lineWidth=3;for(let i=0;i<9;i++){const yy=228+i*i*2.2+i*10;g.beginPath();g.moveTo(0,yy);g.lineTo(PW,yy);g.stroke()}
 g.fillStyle='#8fb0c0';g.strokeStyle='#1c1c1c';g.lineWidth=2;g.fillRect(0,340,PW,22);g.strokeRect(0,340,PW,22);
 g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=2;for(let x=0;x<PW;x+=14){const yy=350+Math.sin(x*.08+t*2)*2;x?g.lineTo(x,yy):(g.beginPath(),g.moveTo(x,yy))}g.stroke()};
PBG.rfdem=(t)=>{g.fillStyle='#232a4a';g.fillRect(0,0,PW,PH);g.fillStyle='#fff6c8';for(let i=0;i<36;i++){const x=(i*97)%PW,y=(i*53)%260,r=1.2+((i*7)%3)*.6+Math.sin(t*3+i)*.4;g.beginPath();g.arc(x,y,Math.max(.6,r),0,7);g.fill()}
 g.fillStyle='#f6ecc0';g.beginPath();g.arc(90,70,26,0,7);g.fill();g.fillStyle='#232a4a';g.beginPath();g.arc(100,64,24,0,7);g.fill();g.fillStyle='#161a30';g.fillRect(0,340,PW,65)};
PBG.rfthien=(t)=>{const gr=g.createLinearGradient(0,0,0,405);gr.addColorStop(0,'#f2d6c4');gr.addColorStop(1,'#bcd6e4');g.fillStyle=gr;g.fillRect(0,0,PW,PH)};
// rồng nhiều đốt (đầu +x khi f=1); o.m = mức hóa rồng 0..1 (cá cam → rồng vàng)
PO.dragonR=(a,t,u)=>{const [x,y,s,f,o0]=a,o=o0||{};g.save();g.translate(x,y);g.scale((f||1)*(s||1),s||1);
 const N=13,pts=[],amp=o.amp==null?16:o.amp,sp=o.sp||5;
 for(let i=0;i<N;i++){const k=i/(N-1);pts.push([150-k*300,Math.sin(t*sp-k*5)*amp*(.2+k)])}
 const th=[0,24,28,27,25,23,20,17,14,11,8,6,4];
 g.fillStyle='#e8a82a';g.beginPath();g.moveTo(pts[0][0]+16,pts[0][1]);for(let i=0;i<N;i++)g.lineTo(pts[i][0],pts[i][1]-th[i]);for(let i=N-1;i>=0;i--)g.lineTo(pts[i][0],pts[i][1]+th[i]);g.closePath();g.fill();
 g.fillStyle='#fff0b0';g.beginPath();g.moveTo(pts[1][0],pts[1][1]+4);for(let i=1;i<N-2;i++)g.lineTo(pts[i][0],pts[i][1]+th[i]);for(let i=N-3;i>=1;i--)g.lineTo(pts[i][0],pts[i][1]+th[i]*.45);g.closePath();g.fill();
 g.fillStyle='#d8503a';for(let i=2;i<N-1;i++){g.beginPath();g.moveTo(pts[i][0]+8,pts[i][1]-th[i]);g.lineTo(pts[i][0],pts[i][1]-th[i]-12);g.lineTo(pts[i][0]-8,pts[i][1]-th[i]);g.closePath();g.fill()}
 const e=pts[N-1];g.fillStyle='#d8503a';g.beginPath();g.moveTo(e[0],e[1]);g.quadraticCurveTo(e[0]-30,e[1]-30,e[0]-52,e[1]-12);g.quadraticCurveTo(e[0]-34,e[1],e[0]-52,e[1]+16);g.quadraticCurveTo(e[0]-30,e[1]+26,e[0],e[1]);g.fill();
 // chân
 g.fillStyle='#e8a82a';for(const i of [3,8]){g.beginPath();g.ellipse(pts[i][0],pts[i][1]+th[i]+8,6,14,0,0,7);g.fill()}
 const h=pts[0];g.fillStyle='#e8a82a';g.beginPath();g.ellipse(h[0]+8,h[1],26,18,0,0,7);g.fill();g.beginPath();g.ellipse(h[0]+34,h[1]+6,16,10,0,0,7);g.fill();
 g.fillStyle='#d8503a';g.beginPath();g.moveTo(h[0]-6,h[1]-14);g.quadraticCurveTo(h[0]-20,h[1]-40,h[0]-34,h[1]-32);g.lineTo(h[0]-10,h[1]-6);g.fill();g.beginPath();g.moveTo(h[0]+8,h[1]-14);g.quadraticCurveTo(h[0]+4,h[1]-42,h[0]-8,h[1]-36);g.lineTo(h[0],h[1]-8);g.fill();
 g.fillStyle='#fff';g.beginPath();g.arc(h[0]+10,h[1]-6,6,0,7);g.fill();g.fillStyle='#1a1410';g.beginPath();g.arc(h[0]+12,h[1]-6,3,0,7);g.fill();
 g.strokeStyle='#fff0b0';g.lineWidth=2.5;for(const sg of [-1,1]){g.beginPath();g.moveTo(h[0]+40,h[1]+8);g.quadraticCurveTo(h[0]+62,h[1]+16+sg*10+Math.sin(t*5)*5,h[0]+74,h[1]+6+sg*18+Math.sin(t*4)*6);g.stroke()}
 g.restore()};
PO.dragonO=(a,t,u)=>{window.OUT=1;try{PO.dragonR(a,t,u)}finally{window.OUT=0}};
// cá hóa rồng: cá mờ dần, rồng hiện dần
PO.carpToDragon=(a,t,u)=>{const [x,y,s,f]=a;const m=Math.max(0,Math.min(1,(u-.35)/.3));g.save();g.globalAlpha=1-m;PO.carpO([x,y,s,f],t,u);g.globalAlpha=m;PO.dragonO([x,y,s*.9,f],t,u);g.restore();
 if(m>0&&m<1){g.save();g.globalAlpha=Math.sin(m*3.14)*.4;g.fillStyle='#fff8c0';g.beginPath();g.arc(x,y,42*s,0,7);g.fill();g.restore()}};
PO.rftrau=(a,t)=>{const [x,y,s,f]=a;g.save();g.translate(x,y);g.scale((f||1)*(s||1),s||1);g.strokeStyle='#1c1c1c';g.lineWidth=2.5;g.fillStyle='#5a5a62';
 for(const dx of [-44,-22,26,48]){g.fillRect(dx-6,-34,12,34);g.strokeRect(dx-6,-34,12,34)}
 g.beginPath();g.ellipse(0,-56,64,36,0,0,7);g.fill();g.stroke();g.beginPath();g.ellipse(70,-70+Math.sin(t*1.5)*2,26,20,0,0,7);g.fill();g.stroke();
 g.fillStyle='#d8d0b8';g.beginPath();g.moveTo(70,-88);g.quadraticCurveTo(40,-110,28,-86);g.quadraticCurveTo(48,-96,66,-80);g.fill();g.stroke();
 g.fillStyle='#fff';g.beginPath();g.arc(78,-74,4,0,7);g.fill();g.restore()};
PO.rfhac=(a,t)=>{const [x,y,s,f]=a;g.save();g.translate(x,y);g.scale((f||1)*(s||1),s||1);g.strokeStyle='#1c1c1c';g.lineWidth=2.5;g.fillStyle='#fafafa';
 g.beginPath();g.moveTo(-6,-60);g.lineTo(-6,0);g.moveTo(8,-60);g.lineTo(10,0);g.stroke();g.beginPath();g.ellipse(0,-70,40,20,-.15,0,7);g.fill();g.stroke();
 g.beginPath();g.moveTo(26,-76);g.quadraticCurveTo(48,-96,40,-124);g.lineWidth=6;g.stroke();g.lineWidth=2.5;g.beginPath();g.arc(40,-128,9,0,7);g.fill();g.stroke();g.fillStyle='#e8501c';g.beginPath();g.moveTo(47,-130);g.lineTo(72,-126);g.lineTo(47,-122);g.fill();g.stroke();
 g.fillStyle='#1c1c1c';g.beginPath();g.moveTo(-40,-72);g.lineTo(-58,-62);g.lineTo(-38,-62);g.fill();g.restore()};
PO.rfga=(a,t)=>{const [x,y,s,f]=a;g.save();g.translate(x,y);g.scale((f||1)*(s||1),s||1);g.strokeStyle='#1c1c1c';g.lineWidth=2.5;g.fillStyle='#d8503a';
 g.beginPath();g.moveTo(-26,-46);g.quadraticCurveTo(-60,-70,-46,-96);g.quadraticCurveTo(-30,-70,-18,-60);g.fill();g.stroke();g.fillStyle='#e8903a';g.beginPath();g.ellipse(0,-40,30,22,0,0,7);g.fill();g.stroke();
 g.beginPath();g.arc(26,-70+Math.sin(t*5)*2,13,0,7);g.fill();g.stroke();g.fillStyle='#d8302a';g.fillRect(20,-90,10,10);g.strokeRect(20,-90,10,10);g.fillStyle='#f0c040';g.beginPath();g.moveTo(38,-72);g.lineTo(52,-68);g.lineTo(38,-64);g.fill();g.stroke();
 g.fillStyle='#1c1c1c';g.beginPath();g.arc(30,-74,2.5,0,7);g.fill();g.beginPath();g.moveTo(-6,-18);g.lineTo(-6,0);g.moveTo(8,-18);g.lineTo(8,0);g.stroke();g.restore()};
// quầy soát vé trên mây: tem đóng xuống ở u≈.45, vé đổi biểu tượng cá→rồng sau đó
PO.rfquay=(a,t,u)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle='#1c1c1c';g.lineWidth=3;
 g.fillStyle='#fafafa';g.beginPath();g.ellipse(-120,6,70,26,0,0,7);g.fill();g.stroke();g.beginPath();g.ellipse(120,6,80,28,0,0,7);g.fill();g.stroke();
 g.fillStyle='#e8d6a8';g.fillRect(-150,-50,300,50);g.strokeRect(-150,-50,300,50);g.fillStyle='#c8504a';g.fillRect(-150,-62,300,14);g.strokeRect(-150,-62,300,14);
 g.fillStyle='#f6f0dc';g.fillRect(-52,-110,104,60);g.strokeRect(-52,-110,104,60);
 const st=u>.45;g.fillStyle=st?'#e8a82a':'#ff8a2a';g.beginPath();g.ellipse(0,-80,24,11,0,0,7);g.fill();g.stroke();g.beginPath();g.moveTo(22,-80);g.lineTo(38,-92);g.lineTo(38,-68);g.closePath();g.fill();g.stroke();
 if(st){g.fillStyle='#d8503a';g.beginPath();g.moveTo(-18,-92);g.lineTo(-10,-106);g.lineTo(-2,-92);g.fill();g.beginPath();g.moveTo(2,-92);g.lineTo(10,-106);g.lineTo(18,-92);g.fill()}
 const dy=u<.35?-40:(u<.5?-40+(u-.35)/.15*34:-6-Math.sin((u-.5)*10)*2);g.fillStyle='#c8404a';g.fillRect(-18,-150+dy+40,36,22);g.strokeRect(-18,-150+dy+40,36,22);g.fillRect(-6,-170+dy+40,12,22);g.strokeRect(-6,-170+dy+40,12,22);
 if(u>.5&&u<.8){g.fillStyle='rgba(255,255,255,.8)';for(let i=0;i<6;i++){g.beginPath();g.arc(-40+i*16,-40,4+Math.sin(i+t*10)*2,0,7);g.fill()}}
 g.restore()};
// khay lễ miền Nam: cò và ngựa cắt giấy phẳng
PO.rfto=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle='#1c1c1c';g.lineWidth=2.5;g.fillStyle='#a8683a';g.beginPath();g.ellipse(0,0,150,32,0,0,7);g.fill();g.stroke();
 g.save();g.translate(-70,-4);g.rotate(Math.sin(t*4)*.05);PO.rfhac([0,0,.62,1],t);g.restore();
 g.fillStyle='#fafafa';g.save();g.translate(60,-6);g.beginPath();g.moveTo(-40,-38);g.lineTo(26,-38);g.lineTo(34,-60);g.lineTo(52,-70);g.lineTo(48,-48);g.lineTo(34,-34);g.lineTo(34,0);g.lineTo(24,0);g.lineTo(22,-26);g.lineTo(-18,-26);g.lineTo(-24,0);g.lineTo(-36,0);g.lineTo(-38,-22);g.closePath();g.fill();g.stroke();g.restore();
 g.restore()};
// cánh cửa có vật treo (không chữ); o = 0..1 độ mở
PO.rfdoor=(a,t,u)=>{const [x,y,s,open,kind]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle='#1c1c1c';g.lineWidth=3;
 g.fillStyle='#e8d6a8';g.fillRect(-70,-160,140,160);g.strokeRect(-70,-160,140,160);g.fillStyle='#fff2c0';g.fillRect(-52,-142,104,142);
 const w=52*(1-(open||0));g.fillStyle='#8a5a3a';g.fillRect(-52,-142,w,142);g.strokeRect(-52,-142,w,142);g.fillRect(52-w,-142,w,142);g.strokeRect(52-w,-142,w,142);
 g.fillStyle='#c8404a';g.fillRect(-60,-176,120,16);g.strokeRect(-60,-176,120,16);g.restore()};
PO.rflotus=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle='#1c1c1c';g.lineWidth=2.5;g.fillStyle='#7ab060';g.beginPath();g.ellipse(0,0,34,10,0,0,7);g.fill();g.stroke();
 g.fillStyle='#f4a8c0';for(const r of [-.5,0,.5]){g.save();g.translate(0,-4);g.rotate(r);g.beginPath();g.ellipse(0,-14,8,16,0,0,7);g.fill();g.stroke();g.restore()}g.restore()};
// cổng trời phát sáng
PO.rfgate=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='rgba(255,240,170,'+(.45+Math.sin(t*3)*.1)+')';g.beginPath();g.ellipse(0,-90,120,150,0,0,7);g.fill();
 g.strokeStyle='#1c1c1c';g.lineWidth=3;g.fillStyle='#d8503a';g.fillRect(-84,-190,22,190);g.strokeRect(-84,-190,22,190);g.fillRect(62,-190,22,190);g.strokeRect(62,-190,22,190);
 g.fillStyle='#e8a82a';g.beginPath();g.moveTo(-110,-190);g.lineTo(0,-232);g.lineTo(110,-190);g.lineTo(90,-176);g.lineTo(-90,-176);g.closePath();g.fill();g.stroke();g.restore()};
// ba bậc đá rêu
PO.rfsteps=(a,t)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle='#1c1c1c';g.lineWidth=3;
 for(let i=0;i<3;i++){g.fillStyle='#8a8478';g.fillRect(-150+i*80,-50*(i+1),160,50*(i+1));g.strokeRect(-150+i*80,-50*(i+1),160,50*(i+1));g.fillStyle='#6f9a54';g.fillRect(-150+i*80,-50*(i+1),160,10)}g.restore()};
// tranh cuộn mở dần, trong tranh có thác
PO.rfroll=(a,t,u)=>{const [x,y,s]=a;const k=Math.min(1,u*2.2);g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle='#1c1c1c';g.lineWidth=3;const h=170*k+14;
 g.fillStyle='#f4ecd0';g.fillRect(-120,-h/2,240,h);g.strokeRect(-120,-h/2,240,h);g.fillStyle='#8a5a3a';g.fillRect(-130,-h/2-8,260,12);g.strokeRect(-130,-h/2-8,260,12);g.fillRect(-130,h/2-4,260,12);g.strokeRect(-130,h/2-4,260,12);
 if(k>.5){g.save();g.beginPath();g.rect(-110,-h/2+8,220,h-16);g.clip();g.fillStyle='#8a8478';g.fillRect(-110,-80,70,160);g.fillRect(40,-80,70,160);g.fillStyle='#9ec8e0';g.fillRect(-40,-80,80,160);
  g.strokeStyle='rgba(255,255,255,.9)';g.lineWidth=3;for(let i=0;i<5;i++){const xx=-30+i*15,q=((t*1.4+i*.3)%1);g.beginPath();g.moveTo(xx,-80+q*120);g.lineTo(xx,-52+q*120);g.stroke()}g.restore()}
 g.restore()};

// ===== THỬ: tranh dân gian có chiều sâu (dg*) =====
const DGO='#2a1810';
function dgRnd(i){const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)}
function dgPoly(pts,fill,lw){g.beginPath();pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.closePath();g.fillStyle=fill;g.fill();g.strokeStyle=DGO;g.lineWidth=lw||3;g.lineJoin='round';g.stroke()}
function dgCloud(x,y,s,col){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle=col||'#fff7e6';g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();
 g.moveTo(-60,0);g.bezierCurveTo(-70,-26,-40,-34,-28,-22);g.bezierCurveTo(-22,-46,16,-46,20,-22);g.bezierCurveTo(36,-34,66,-22,58,0);g.closePath();g.fill();g.stroke();
 g.beginPath();g.arc(-8,-14,6,0,5);g.stroke();g.beginPath();g.arc(30,-10,5,0,5);g.stroke();g.restore()}
function dgHouse(x,y,s,col){g.save();g.translate(x,y);g.scale(s,s);dgPoly([[-56,0],[-56,-52],[56,-52],[56,0]],'#e8c27a');dgPoly([[-74,-48],[-40,-96],[40,-96],[74,-48]],col||'#8a5a32',3.5);
 g.strokeStyle='rgba(42,24,16,.45)';g.lineWidth=2;for(let i=-3;i<=3;i++){g.beginPath();g.moveTo(i*14,-50);g.lineTo(i*10,-94);g.stroke()}
 dgPoly([[-14,0],[-14,-38],[14,-38],[14,0]],'#9a4a2a',3);g.restore()}
function dgBamboo(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);for(let i=0;i<4;i++){const sw=Math.sin(t*1.2+i)*3;g.strokeStyle='#4a7a3a';g.lineWidth=7;g.beginPath();g.moveTo(i*12-18,0);g.lineTo(i*12-18+sw,-120-i*8);g.stroke();g.strokeStyle=DGO;g.lineWidth=2;g.beginPath();g.moveTo(i*12-22,-40);g.lineTo(i*12-14,-40);g.moveTo(i*12-21+sw*.4,-80);g.lineTo(i*12-13+sw*.4,-80);g.stroke();
  g.fillStyle='#5a9a48';for(const k of [-1,1]){g.beginPath();g.ellipse(i*12-18+sw+k*14,-122-i*8+4,15,5,k*.5,0,7);g.fill();g.stroke()}}g.restore()}
// làng sớm có chiều sâu: 4 lớp lệch theo u
PO.dgvillage=(a,t,u)=>{g.save();const sh=u*70;
 let gr=g.createLinearGradient(0,0,0,300);gr.addColorStop(0,'#f2c98a');gr.addColorStop(1,'#f8e6b8');g.fillStyle=gr;g.fillRect(0,0,PW,PH);
 g.fillStyle='#e0603a';g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();g.arc(560-sh*.05,120,44,0,7);g.fill();g.stroke();
 dgCloud(150-sh*.15,70,1.1);dgCloud(470-sh*.15,50,.9);
 g.fillStyle='#8aa27a';g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();g.moveTo(-20,260);for(let x=-20;x<=760;x+=40)g.lineTo(x,230-Math.sin((x+sh*.3)*.02)*26);g.lineTo(760,260);g.closePath();g.fill();g.stroke();
 g.fillStyle='#b8a46a';g.fillRect(0,262,PW,143);g.strokeStyle=DGO;g.beginPath();g.moveTo(0,262);g.lineTo(PW,262);g.stroke();
 dgHouse(130-sh*.5,300,1.0,'#8a5a32');dgHouse(400-sh*.5,296,.9,'#9a6a3a');dgHouse(650-sh*.5,300,1.0,'#8a5a32');
 for(const hx of [130,650]){g.save();g.globalAlpha=.8;for(let i=0;i<5;i++){const k=((t*.35+i/5)%1);g.fillStyle='#fffaf0';g.strokeStyle=DGO;g.lineWidth=2;g.beginPath();g.arc(hx-sh*.5-12+Math.sin(t+i)*8*k,200-k*80,6+k*12,0,7);g.fill();g.stroke()}g.restore()}
 g.fillStyle='#c9a46a';g.beginPath();g.moveTo(0,352);g.lineTo(PW,330);g.lineTo(PW,405);g.lineTo(0,405);g.closePath();g.fill();g.strokeStyle=DGO;g.stroke();
 dgBamboo(40-sh*1.1,340,1.0,t);dgBamboo(700-sh*1.1,345,.9,t);
 g.fillStyle='rgba(255,255,255,.35)';for(let i=0;i<4;i++){g.beginPath();g.ellipse(120+i*190-sh*.4,278+(i%2)*10,130,16,0,0,7);g.fill()}
 g.restore()};
// người kiểu tranh dân gian: kind mom/kid/tao/dad; o.walk, o.item (chậu cá), o.look
PO.dgp=(a,t,u)=>{const [x,y,s,kind,o0]=a,o=o0||{};g.save();g.translate(x,y);g.scale((o.f||1)*s,s);
 const w=o.walk?Math.sin(t*o.walk*6):0,bob=o.walk?Math.abs(Math.sin(t*o.walk*6))*-4:0;
 const col={mom:'#9a4a6a',kid:'#d85a3a',tao:'#c8281c',dad:'#5a7a8a'}[kind],sk='#f2cba0';
 g.strokeStyle=DGO;g.lineWidth=3;g.lineCap='round';
 for(const sd of [-1,1]){g.beginPath();g.moveTo(sd*9,-46+bob);g.lineTo(sd*9+w*sd*14,-2);g.stroke();g.fillStyle=DGO;g.beginPath();g.ellipse(sd*9+w*sd*14+4,-1,9,4,0,0,7);g.fill()}
 dgPoly([[-24,-48+bob],[-18,-112+bob],[18,-112+bob],[24,-48+bob]],col,3);
 if(kind==='tao'){g.fillStyle='#f0c040';g.fillRect(-20,-80+bob,40,5);g.fillRect(-2,-112+bob,4,64)}
 // tay
 const hx=o.item?20:22,hy=o.item?-120:-60+w*6;g.strokeStyle=DGO;g.lineWidth=5;g.beginPath();g.moveTo(16,-104+bob);g.lineTo(hx,hy+bob);g.stroke();g.beginPath();g.moveTo(-16,-104+bob);g.lineTo(-22,-62-w*6+bob);g.stroke();
 g.fillStyle=sk;g.beginPath();g.arc(hx,hy+bob,5,0,7);g.fill();
 g.fillStyle=sk;g.fillRect(-5,-122+bob,10,12);
 g.beginPath();g.arc(0,-136+bob,20,0,7);g.fill();g.lineWidth=3;g.stroke();
 g.fillStyle='rgba(230,90,80,.45)';g.beginPath();g.arc(-11,-130+bob,5,0,7);g.arc(11,-130+bob,5,0,7);g.fill();
 const lk=o.look||0;g.fillStyle=DGO;g.beginPath();g.arc(-7+lk*3,-139+bob,2.4,0,7);g.arc(7+lk*3,-139+bob,2.4,0,7);g.fill();
 g.lineWidth=2;g.beginPath();const mo=o.talk?Math.abs(Math.sin(t*9))*4:0;g.arc(0,-129+bob,5,.2,Math.PI-.2);g.stroke();
 if(kind==='mom'){g.fillStyle='#1a1410';g.beginPath();g.ellipse(0,-148+bob,24,13,0,Math.PI,0);g.fill();g.beginPath();g.moveTo(18,-146+bob);g.lineTo(38,-134+bob);g.lineTo(20,-142+bob);g.fill()}
 else if(kind==='kid'){g.fillStyle='#1a1410';g.beginPath();g.ellipse(0,-148+bob,19,10,0,Math.PI,0);g.fill();g.beginPath();g.arc(0,-162+bob,6,0,7);g.fill()}
 else if(kind==='dad'){g.fillStyle='#1a1410';g.beginPath();g.ellipse(0,-148+bob,20,11,0,Math.PI,0);g.fill()}
 else if(kind==='tao'){g.fillStyle='#f6f2ea';g.beginPath();g.moveTo(-17,-134+bob);g.quadraticCurveTo(-22,-112+bob,-9,-86+bob+Math.sin(t*3)*2);g.quadraticCurveTo(0,-70+bob,9,-86+bob+Math.sin(t*3)*2);g.quadraticCurveTo(22,-112+bob,17,-134+bob);g.quadraticCurveTo(0,-124+bob,-17,-134+bob);g.fill();g.stroke();g.lineWidth=1.5;for(const dx of [-8,0,8]){g.beginPath();g.moveTo(dx,-126+bob);g.quadraticCurveTo(dx*.8,-106+bob,dx*.5,-90+bob);g.stroke()}g.lineWidth=3;g.fillStyle='#f6f2ea';g.beginPath();g.ellipse(-8,-147+bob,7,2.5,-.2,0,7);g.ellipse(8,-147+bob,7,2.5,.2,0,7);g.fill();g.beginPath();g.ellipse(0,-130+bob,12,4,0,0,7);g.fill();g.stroke();
  g.fillStyle='#1a1410';g.fillRect(-18,-176+bob,36,22);g.strokeRect(-18,-176+bob,36,22);g.fillRect(-46,-166+bob,30,6);g.fillRect(16,-166+bob,30,6);g.fillStyle='#fff';g.beginPath();g.arc(-7,-140+bob,4,0,7);g.arc(7,-140+bob,4,0,7);g.fill();g.fillStyle=DGO;g.beginPath();g.arc(-7+lk*2,-140+bob,2.2,0,7);g.arc(7+lk*2,-140+bob,2.2,0,7);g.fill()}
 if(o.item){g.save();g.translate(0,-130+bob);PO.dgbasin([0,0,.7,t]);g.restore()}
 g.restore()};
PO.dgbasin=(a,t)=>{const [x,y,s,tt]=a;g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#9a5a32';g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();g.ellipse(0,6,84,22,0,0,7);g.fill();g.stroke();
 g.fillStyle='#7ab0c8';g.beginPath();g.ellipse(0,0,76,16,0,0,7);g.fill();g.stroke();
 if(a[4]){g.restore();return}const k=Math.sin((tt||t)*3)*26;g.fillStyle='#ff8a2a';g.beginPath();g.ellipse(k,0,24,8,0,0,7);g.fill();g.stroke();g.beginPath();g.moveTo(k-24,0);g.lineTo(k-38,-8+Math.sin((tt||t)*8)*3);g.lineTo(k-38,8+Math.sin((tt||t)*8)*3);g.closePath();g.fill();g.stroke();
 g.restore()};
// bếp ấm: tường nâu, bếp gạch, lửa lập lòe, ông Táo ngồi trong lửa
PO.dgkitchen=(a,t,u)=>{g.save();let gr=g.createLinearGradient(0,0,0,PH);gr.addColorStop(0,'#6a3a24');gr.addColorStop(1,'#4a2618');g.fillStyle=gr;g.fillRect(0,0,PW,PH);
 g.fillStyle='#8a5a38';g.fillRect(0,310,PW,95);g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();g.moveTo(0,310);g.lineTo(PW,310);g.stroke();
 g.fillStyle='#e8c27a';g.strokeStyle=DGO;g.fillRect(70,70,120,110);g.strokeRect(70,70,120,110);g.beginPath();g.moveTo(130,70);g.lineTo(130,180);g.moveTo(70,125);g.lineTo(190,125);g.stroke();
 const bx=a[0]||500,by=a[1]||320;
 const fl=.85+Math.sin(t*9)*.08+Math.sin(t*13)*.05;const rg=g.createRadialGradient(bx,by-70,10,bx,by-70,260*fl);rg.addColorStop(0,'rgba(255,170,60,.65)');rg.addColorStop(1,'rgba(255,170,60,0)');g.fillStyle=rg;g.fillRect(0,0,PW,PH);
 dgPoly([[bx-100,by],[bx-100,by-120],[bx+100,by-120],[bx+100,by]],'#a85a3a',3.5);
 g.fillStyle='#1a0f0a';g.beginPath();g.moveTo(bx-46,by);g.lineTo(bx-46,by-72);g.quadraticCurveTo(bx,by-100,bx+46,by-72);g.lineTo(bx+46,by);g.closePath();g.fill();g.stroke();
 for(const [dx,h,c] of [[-26,50,'#e8501c'],[0,64,'#f4a030'],[26,46,'#e8501c']]){g.fillStyle=c;g.beginPath();g.moveTo(bx+dx-16,by);g.quadraticCurveTo(bx+dx-14,by-h*fl,bx+dx,by-h-8*fl);g.quadraticCurveTo(bx+dx+14,by-h*fl,bx+dx+16,by);g.closePath();g.fill()}
 if(a[2]){g.save();g.beginPath();g.rect(bx-46,by-100,92,100);g.clip();PO.dgp([bx,by+8,.62,'tao',{look:-1,talk:a[3]}],t,u);g.restore()}
 g.restore()};
PO.dgsky=(a,t,u)=>{g.save();const sh=u*120;let gr=g.createLinearGradient(0,0,0,PH);gr.addColorStop(0,'#f2a878');gr.addColorStop(.6,'#f8dca8');gr.addColorStop(1,'#cfe0d8');g.fillStyle=gr;g.fillRect(0,0,PW,PH);
 g.fillStyle='#e0603a';g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();g.arc(560,170,50,0,7);g.fill();g.stroke();
 for(let i=0;i<4;i++)dgCloud(((i*230-sh*.4)%920+920)%920-100,80+(i%2)*40,1.1,'#fff2dc');
 for(let i=0;i<4;i++)dgCloud(((i*260+90-sh*1.2)%1040+1040)%1040-160,300+(i%2)*30,1.7,'#fffaf0');
 g.restore()};
// lớp phủ giấy dó, hạt, vầng tối, ấm
PO.dgfx=(a,t,u)=>{if(window.FULL){g.save();g.setTransform(1,0,0,1,0,0);g.fillStyle='rgba(120,70,20,.07)';g.fillRect(0,0,720,1280);const rg=g.createRadialGradient(360,640,420,360,640,900);rg.addColorStop(0,'rgba(0,0,0,0)');rg.addColorStop(1,'rgba(60,20,0,.38)');g.fillStyle=rg;g.fillRect(0,0,720,1280);g.restore();return}g.save();g.fillStyle='rgba(120,70,20,.07)';g.fillRect(0,0,PW,PH);
 for(let i=0;i<260;i++){g.fillStyle=dgRnd(i)>.5?'rgba(90,50,20,.10)':'rgba(255,245,220,.12)';g.fillRect(dgRnd(i+9)*PW,dgRnd(i+3)*PH,1+dgRnd(i+5)*2,1+dgRnd(i+7)*2)}
 const rg=g.createRadialGradient(PW/2,PH/2,PH*.35,PW/2,PH/2,PW*.65);rg.addColorStop(0,'rgba(0,0,0,0)');rg.addColorStop(1,'rgba(60,20,0,.35)');g.fillStyle=rg;g.fillRect(0,0,PW,PH);g.restore()};

// ===== DG v2: người có tư thế, miệng nhép, ngồi cưỡi; nền theo cảnh; đổi màu viền =====
(function(){const d=Object.getOwnPropertyDescriptor(CanvasRenderingContext2D.prototype,'strokeStyle');const d2=Object.getOwnPropertyDescriptor(CanvasRenderingContext2D.prototype,'fillStyle');
 const mp=(v)=>(window.DG&&v==='#1c1c1c')?'#2a1810':v;
 Object.defineProperty(g,'strokeStyle',{get(){return d.get.call(g)},set(v){d.set.call(g,mp(v))},configurable:true});
 Object.defineProperty(g,'fillStyle',{get(){return d2.get.call(g)},set(v){d2.set.call(g,mp(v))},configurable:true})})();
window.DG=1;
PO.dgp=(a,t,u)=>{const [x,y,s,kind,o0]=a,o=o0||{};g.save();g.translate(x,y);g.scale((o.f||1)*s,s);
 const sit=!!o.sit;const w=o.walk?Math.sin(t*o.walk*6):0;const bob=(o.walk?Math.abs(Math.sin(t*o.walk*6))*-4:0)+(o.pose==='bow'?4:0);
 const col={mom:'#9a4a6a',kid:'#d85a3a',tao:'#c8281c',dad:'#5a7a8a',grandpa:'#7a6a4a',jade:'#e8b830',quan:'#2a5a8a'}[kind]||'#888',sk='#f2cba0';
 g.strokeStyle=DGO;g.lineWidth=3;g.lineCap='round';
 const lean=o.pose==='bow'?.18:0;
 if(sit){for(const sd of [-1,1]){g.beginPath();g.moveTo(sd*8,-34);g.lineTo(sd*8+18,-26);g.lineTo(sd*8+22+Math.sin(t*5+sd)*3,-4);g.stroke();g.fillStyle=DGO;g.beginPath();g.ellipse(sd*8+26,-2,8,4,0,0,7);g.fill()}}
 else for(const sd of [-1,1]){g.beginPath();g.moveTo(sd*9,-46+bob);g.lineTo(sd*9+w*sd*14,-2);g.stroke();g.fillStyle=DGO;g.beginPath();g.ellipse(sd*9+w*sd*14+4,-1,9,4,0,0,7);g.fill()}
 g.save();g.translate(0,sit?10:0);g.rotate(lean);
 dgPoly([[-24,-48+bob],[-18,-112+bob],[18,-112+bob],[24,-48+bob]],col,3);
 if(kind==='tao'){g.fillStyle='#f0c040';g.fillRect(-20,-80+bob,40,5);g.fillRect(-2,-112+bob,4,64)}
 const talk=o.talk?(typeof nxEnv==='function'?Math.min(1,nxEnv(t)*3):Math.abs(Math.sin(t*9))):0;
 const lk=o.look||0;
 // hai tay theo tư thế: [vai x,y] -> tay
 const arm=(sd,ex,ey)=>{g.strokeStyle=DGO;g.lineWidth=5;g.beginPath();g.moveTo(sd*16,-104+bob);g.lineTo(ex,ey+bob);g.stroke();g.fillStyle=sk;g.beginPath();g.arc(ex,ey+bob,5,0,7);g.fill();g.lineWidth=2;g.stroke()};
 const ph=Math.sin(t*5);
 let L=[-22,-62-w*6],Rr=[22,-62+w*6];
 if(o.pose==='wave'){Rr=[30+ph*6,-150+Math.abs(ph)*-8]}
 else if(o.pose==='point'){Rr=[48,-108];L=[-22,-62]}
 else if(o.pose==='hold'){L=[-14,-84];Rr=[14,-84]}
 else if(o.pose==='bow'){L=[-14,-66];Rr=[14,-66]}
 else if(o.talk&&!o.walk){Rr=[26,-88-talk*14]}
 if(o.item){Rr=[20,-122]}
 if(sit&&!o.pose){L=[-20,-70];Rr=[24,-72]}
 arm(-1,L[0],L[1]);arm(1,Rr[0],Rr[1]);
 g.fillStyle=sk;g.fillRect(-5,-122+bob,10,12);
 g.beginPath();g.arc(0,-136+bob,20,0,7);g.fill();g.lineWidth=3;g.strokeStyle=DGO;g.stroke();
 g.fillStyle='rgba(230,90,80,.45)';g.beginPath();g.arc(-11,-130+bob,5,0,7);g.arc(11,-130+bob,5,0,7);g.fill();
 const bl=(Math.sin(t*1.7)>.97)?.2:1;g.fillStyle='#fff';g.beginPath();g.ellipse(-7,-139+bob,4,4*bl,0,0,7);g.ellipse(7,-139+bob,4,4*bl,0,0,7);g.fill();g.fillStyle=DGO;g.beginPath();g.arc(-7+lk*2,-139+bob,2.2,0,7);g.arc(7+lk*2,-139+bob,2.2,0,7);g.fill();
 g.lineWidth=2;g.strokeStyle=DGO;g.fillStyle='#8a2a20';g.beginPath();if(o.talk){g.ellipse(0,-128+bob,4,1.5+talk*5,0,0,7);g.fill();g.stroke()}else{g.arc(0,-131+bob,5,.2,Math.PI-.2);g.stroke()}
 if(kind==='mom'){g.fillStyle='#1a1410';g.beginPath();g.ellipse(0,-148+bob,24,13,0,Math.PI,0);g.fill();g.beginPath();g.moveTo(18,-146+bob);g.lineTo(38,-134+bob);g.lineTo(20,-142+bob);g.fill()}
 else if(kind==='kid'){g.fillStyle='#1a1410';g.beginPath();g.ellipse(0,-148+bob,19,10,0,Math.PI,0);g.fill();g.beginPath();g.arc(0,-162+bob,6,0,7);g.fill()}
 else if(kind==='dad'||kind==='grandpa'){g.fillStyle='#1a1410';g.beginPath();g.ellipse(0,-148+bob,20,11,0,Math.PI,0);g.fill();if(kind==='grandpa'){g.fillStyle='#f6f2ea';g.beginPath();g.moveTo(-8,-124+bob);g.quadraticCurveTo(0,-100+bob,8,-124+bob);g.fill();g.stroke()}}
 else if(kind==='quan'){g.fillStyle='#1a1410';g.fillRect(-18,-176+bob,36,22);g.fillRect(-46,-166+bob,30,6);g.fillRect(16,-166+bob,30,6);g.fillStyle='#e8c86a';g.fillRect(-18,-158+bob,36,3);g.strokeStyle='#1a1410';g.lineWidth=2;g.beginPath();g.moveTo(-10,-122+bob);g.lineTo(-2,-120+bob);g.moveTo(10,-122+bob);g.lineTo(2,-120+bob);g.stroke()}
 else if(kind==='jade'){g.fillStyle='#1a1410';g.fillRect(-20,-176+bob,40,20);g.fillStyle='#f0c040';g.fillRect(-20,-160+bob,40,4)}
 else if(kind==='tao'){g.fillStyle='#f6f2ea';g.beginPath();g.moveTo(-17,-134+bob);g.quadraticCurveTo(-22,-112+bob,-9,-86+bob+Math.sin(t*3)*2);g.quadraticCurveTo(0,-70+bob,9,-86+bob+Math.sin(t*3)*2);g.quadraticCurveTo(22,-112+bob,17,-134+bob);g.quadraticCurveTo(0,-124+bob,-17,-134+bob);g.fill();g.stroke();g.lineWidth=1.5;for(const dx of [-8,0,8]){g.beginPath();g.moveTo(dx,-126+bob);g.quadraticCurveTo(dx*.8,-106+bob,dx*.5,-90+bob);g.stroke()}g.lineWidth=3;
  g.beginPath();g.ellipse(0,-130+bob,12,4,0,0,7);g.fill();g.stroke();
  g.fillStyle='#1a1410';g.fillRect(-18,-176+bob,36,22);g.strokeRect(-18,-176+bob,36,22);g.fillRect(-46,-166+bob,30,6);g.fillRect(16,-166+bob,30,6);
  g.fillStyle='#fff';g.beginPath();g.arc(-7,-140+bob,4,0,7);g.arc(7,-140+bob,4,0,7);g.fill();g.fillStyle=DGO;g.beginPath();g.arc(-7+lk*2,-140+bob,2.2,0,7);g.arc(7+lk*2,-140+bob,2.2,0,7);g.fill();
  g.fillStyle='#f6f2ea';g.beginPath();g.ellipse(-8,-147+bob,7,2.5,-.2,0,7);g.ellipse(8,-147+bob,7,2.5,.2,0,7);g.fill()}
 if(o.item){g.save();g.translate(0,-130+bob);PO.dgbasin([0,0,.7,t]);g.restore()}
 g.restore();g.restore()};
// nền theo cảnh (nhiều lớp, lệch theo u)
function dgSkyBase(c0,c1,sun){const gr=g.createLinearGradient(0,0,0,300);gr.addColorStop(0,c0);gr.addColorStop(1,c1);g.fillStyle=gr;g.fillRect(0,0,PW,PH);if(sun){g.fillStyle='#e0603a';g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();g.arc(sun[0],sun[1],sun[2],0,7);g.fill();g.stroke()}}
function dgHills(sh,col,base,amp){g.fillStyle=col;g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();g.moveTo(-20,base+30);for(let x=-20;x<=760;x+=40)g.lineTo(x,base-Math.sin((x+sh)*.02)*amp);g.lineTo(760,base+30);g.closePath();g.fill();g.stroke()}
PO.dgao=(a,t,u)=>{g.save();const sh=u*50;dgSkyBase('#f2c98a','#f8e6b8',[580,120,42]);dgCloud(150-sh*.2,70,1.1);dgCloud(430-sh*.2,55,.9);dgHills(sh*.3,'#8aa27a',250,24);
 g.fillStyle='#a8b878';g.fillRect(0,252,PW,153);g.strokeStyle=DGO;g.beginPath();g.moveTo(0,252);g.lineTo(PW,252);g.stroke();
 g.fillStyle='#7ab0c8';g.beginPath();g.ellipse(430,338,230,50,0,0,7);g.fill();g.stroke();
 g.strokeStyle='rgba(255,255,255,.65)';g.lineWidth=2;for(let i=0;i<3;i++){g.beginPath();for(let x=250;x<=610;x+=10){const yy=326+i*10+Math.sin(x*.05+t*2+i)*2;x>250?g.lineTo(x,yy):g.moveTo(x,yy)}g.stroke()}
 dgBamboo(30-sh*1.0,330,.9,t);dgBamboo(710-sh*1.0,335,.8,t);g.restore()};
PO.dgdong=(a,t,u)=>{g.save();const sh=u*60;dgSkyBase('#f6b878','#fbe6b8',[560,185,46]);dgCloud(120-sh*.2,70,1.1);dgHills(sh*.3,'#a2b27a',215,16);
 g.fillStyle='#8fb870';g.fillRect(0,215,PW,190);g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();g.moveTo(0,215);g.lineTo(PW,215);g.stroke();
 g.strokeStyle='#5f8a44';g.lineWidth=3;for(let i=0;i<9;i++){const yy=228+i*i*2.2+i*10;g.beginPath();g.moveTo(0,yy);g.lineTo(PW,yy);g.stroke();for(let x=((i*37-sh*(.4+i*.1))%30+30)%30;x<PW;x+=30){g.beginPath();g.moveTo(x,yy);g.lineTo(x+3,yy-8-i);g.stroke()}}
 g.fillStyle='#7ab0c8';g.fillRect(0,350,PW,26);g.strokeRect(0,350,PW,26);dgBamboo(700-sh*1.0,372,.8,t);g.restore()};
PO.dgdem=(a,t,u)=>{g.save();const sh=u*40;g.fillStyle='#22284a';g.fillRect(0,0,PW,PH);
 for(let i=0;i<40;i++){g.fillStyle='#fff3c0';g.beginPath();g.arc((i*97)%PW,(i*53)%240,1.1+((i*7)%3)*.5+Math.sin(t*3+i)*.4,0,7);g.fill()}
 g.fillStyle='#f6ecc0';g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();g.arc(100,80,32,0,7);g.fill();g.stroke();dgCloud(300-sh*.3,90,1.0,'#5a5a8a');dgCloud(560-sh*.3,60,.9,'#5a5a8a');
 dgHills(sh*.3,'#2c3a5a',290,22);g.fillStyle='#1a2038';g.fillRect(0,320,PW,85);g.restore()};
PO.dgthien=(a,t,u)=>{g.save();const sh=u*120;dgSkyBase('#f2a878','#f8dca8',[560,150,46]);
 for(let i=0;i<4;i++)dgCloud(((i*230-sh*.4)%920+920)%920-100,80+(i%2)*40,1.1,'#fff2dc');
 g.fillStyle='#fffaf0';g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();g.moveTo(-20,405);g.lineTo(-20,340);for(let x=-20;x<=760;x+=70){g.quadraticCurveTo(x+18,310,x+35,334);g.quadraticCurveTo(x+52,350,x+70,336)}g.lineTo(760,405);g.closePath();g.fill();g.stroke();
 g.restore()};
PO.dgpaper=(a,t,u)=>{g.save();const gr=g.createLinearGradient(0,0,0,PH);gr.addColorStop(0,'#f4e4bc');gr.addColorStop(1,'#e6cf98');g.fillStyle=gr;g.fillRect(0,0,PW,PH);g.restore()};
// ngồi cưỡi dùng người dân gian
PO.horseTaoO=(a,t,u)=>{const [x,y,s,f]=a;window.OUT=1;PO.horseR([x,y,s,f,{sp:9}],t,u);window.OUT=0;const bob=Math.sin(t*9*2)*5;g.save();g.translate(x,y+bob*s);g.scale((f||1)*(s||1),s||1);PO.dgp([-6,-56,.85,'tao',{sit:1,look:1,talk:0}],t,u);g.restore()};
PO.carpTaoO=(a,t,u)=>{const [x,y,s,f]=a;window.OUT=1;PO.carpR([x,y,s,f],t,u);window.OUT=0;const b=carpBack(t,{},.36);g.save();g.translate(x,y);g.scale((f||1)*(s||1),s||1);PO.dgp([b[0],b[1]+28,.8,'tao',{sit:1,look:1}],t,u);g.restore()};

// ===== Ngựa kiểu tranh dân gian (thay horseR): thân dài, cổ cong, bờm và đuôi bay, yên có viền =====
PO.horseR=(a,t,u)=>{const [x,y,s,f,o0]=a,o=o0||{};const sp=o.sp||9,ph=t*sp;g.save();g.translate(x,y);g.scale((f||1)*(s||1),s||1);
 const paper=!!o.paper;const C=o.gold?['#f6c23a','#e89a20','#fff0a0']:(paper?['#fbf3df','#e0d2b0','#d8403a']:['#c8503a','#8a3022','#f2c860']);
 if(o.gold){g.shadowColor='rgba(255,170,40,.9)';g.shadowBlur=24}
 const bob=paper?0:Math.sin(ph*2)*5;g.translate(0,bob-60);
 const leg=(hx,hy,p,col)=>{const a1=Math.sin(p)*.9,b=-Math.max(0,Math.cos(p))*1.1-.15;nxLimb(hx,hy,a1,34,b,34,12,col)};
 leg(-44,26,ph+Math.PI,C[1]);leg(46,26,ph+Math.PI*.5,C[1]);
 g.lineJoin='round';g.lineCap='round';
 // đuôi bay
 const tw=Math.sin(ph)*10;g.fillStyle=paper?C[2]:C[1];g.strokeStyle='#2a1810';g.lineWidth=3;g.beginPath();g.moveTo(-70,-12);g.bezierCurveTo(-110,-34+tw,-130,-4+tw,-122,30+tw);g.bezierCurveTo(-112,10,-96,12,-100,-2);g.bezierCurveTo(-94,12,-80,14,-70,4);g.closePath();g.fill();g.stroke();
 // thân
 g.fillStyle=C[0];g.beginPath();g.moveTo(-72,-8);g.bezierCurveTo(-76,-40,-30,-50,5,-46);g.bezierCurveTo(40,-48,66,-44,72,-22);g.bezierCurveTo(78,6,56,34,20,36);g.bezierCurveTo(-10,40,-50,36,-68,22);g.bezierCurveTo(-80,12,-78,0,-72,-8);g.closePath();g.fill();g.stroke();
 // cổ và đầu
 g.beginPath();g.moveTo(44,-40);g.bezierCurveTo(60,-48,78,-60,86,-98);g.lineTo(108,-104);g.bezierCurveTo(100,-66,100,-30,76,-10);g.closePath();g.fill();g.stroke();
 g.beginPath();g.moveTo(84,-104);g.bezierCurveTo(100,-112,124,-104,152,-82);g.bezierCurveTo(158,-76,154,-66,144,-66);g.bezierCurveTo(128,-64,110,-68,98,-80);g.closePath();g.fill();g.stroke();
 g.beginPath();g.moveTo(88,-106);g.lineTo(92,-126);g.lineTo(102,-108);g.closePath();g.fill();g.stroke();
 g.fillStyle='#fff';g.beginPath();g.arc(114,-92,4.5,0,7);g.fill();g.stroke();g.fillStyle='#2a1810';g.beginPath();g.arc(115.5,-92,2.2,0,7);g.fill();
 g.beginPath();g.arc(148,-74,2,0,7);g.fill();
 // bờm
 g.fillStyle=paper?C[2]:C[2];for(let i=0;i<6;i++){const k=i/5,bx=88-k*40,by=-104+k*62,fl=Math.sin(ph+i*.8)*7;g.beginPath();g.moveTo(bx,by);g.quadraticCurveTo(bx-26,by-18+fl,bx-34,by+4+fl);g.quadraticCurveTo(bx-18,by+2,bx-2,by+14);g.closePath();g.fill();g.stroke()}
 // yên: nệm đỏ viền vàng
 g.fillStyle=paper?C[2]:'#b02a2a';g.beginPath();g.moveTo(-26,-46);g.lineTo(26,-46);g.lineTo(30,-16);g.lineTo(-30,-16);g.closePath();g.fill();g.stroke();g.fillStyle=C[2]===C[0]?'#f2c860':(paper?'#f2c860':C[2]);g.fillRect(-30,-22,60,6);g.beginPath();g.arc(0,-34,7,0,7);g.fill();g.stroke();
 if(paper){g.fillStyle='#d8403a';for(const [px,py] of [[-50,-8],[-30,12],[10,18],[40,6],[56,-20]]){g.beginPath();g.arc(px,py,5,0,7);g.fill()}}
 leg(-30,26,ph+Math.PI*1.5,C[0]);leg(32,26,ph,C[0]);
 g.restore()};

// ===== DG cho tập ngũ hành =====
PBG.dgroomdummy=null;
PO.dgroom=(a,t,u)=>{g.save();let gr=g.createLinearGradient(0,0,0,PH);gr.addColorStop(0,'#d8b078');gr.addColorStop(1,'#b88a54');g.fillStyle=gr;g.fillRect(0,0,PW,PH);
 g.fillStyle='#8a5a38';g.fillRect(0,318,PW,87);g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();g.moveTo(0,318);g.lineTo(PW,318);g.stroke();
 g.fillStyle='#f4dfa0';g.fillRect(60,60,130,120);g.strokeRect(60,60,130,120);g.beginPath();g.moveTo(125,60);g.lineTo(125,180);g.moveTo(60,120);g.lineTo(190,120);g.stroke();
 g.fillStyle='rgba(255,230,160,.35)';g.beginPath();g.moveTo(60,180);g.lineTo(190,180);g.lineTo(300,330);g.lineTo(120,330);g.closePath();g.fill();
 g.fillStyle='#b02a2a';g.fillRect(560,70,60,150);g.strokeRect(560,70,60,150);g.fillStyle='#f0c040';g.fillRect(560,86,60,6);g.fillRect(560,200,60,6);
 g.restore()};
PO.dgtable=(a,t)=>{const [y]=a;g.save();g.fillStyle='#9a5a30';g.strokeStyle=DGO;g.lineWidth=3;g.fillRect(-10,y||330,PW+20,90);g.strokeRect(-10,y||330,PW+20,90);g.fillStyle='#b8743c';g.fillRect(-10,y||330,PW+20,14);g.strokeRect(-10,y||330,PW+20,14);g.restore()};
PO.dgingot=(a,t)=>{const [x,y,s,gl]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);if(gl){g.fillStyle='rgba(255,230,120,'+(.35+Math.sin(t*5)*.12)+')';g.beginPath();g.arc(0,-8,34,0,7);g.fill()}
 g.fillStyle='#f4c030';g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();g.moveTo(-26,-4);g.lineTo(-18,-22);g.lineTo(18,-22);g.lineTo(26,-4);g.quadraticCurveTo(0,10,-26,-4);g.closePath();g.fill();g.stroke();g.fillStyle='#fff2a0';g.beginPath();g.ellipse(0,-14,12,4,0,0,7);g.fill();g.restore()};
// biểu tượng năm hành cố định: kim, moc, thuy, hoa, tho
PO.dgicon=(a,t)=>{const [kd,x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle=DGO;g.lineWidth=3;
 if(kd==='kim'){g.restore();PO.dgingot([x,y+6,(s||1)*1.1,0]);return}
 if(kd==='moc'){g.fillStyle='#8a5a32';g.fillRect(-4,-4,8,22);g.strokeRect(-4,-4,8,22);g.fillStyle='#5aa046';g.beginPath();g.arc(0,-14,17,0,7);g.fill();g.stroke();g.beginPath();g.arc(-13,-4,10,0,7);g.arc(13,-4,10,0,7);g.fill();g.stroke()}
 if(kd==='thuy'){g.fillStyle='#4a9ad0';g.beginPath();g.moveTo(0,-26);g.bezierCurveTo(22,-2,18,18,0,18);g.bezierCurveTo(-18,18,-22,-2,0,-26);g.fill();g.stroke();g.fillStyle='rgba(255,255,255,.7)';g.beginPath();g.ellipse(-6,0,3,6,0,0,7);g.fill()}
 if(kd==='hoa'){g.fillStyle='#e8501c';g.beginPath();g.moveTo(0,-30);g.bezierCurveTo(22,-8,22,16,0,18);g.bezierCurveTo(-22,16,-22,-8,0,-30);g.fill();g.stroke();g.fillStyle='#f4c030';g.beginPath();g.moveTo(0,-12);g.bezierCurveTo(10,0,10,12,0,14);g.bezierCurveTo(-10,12,-10,0,0,-12);g.fill()}
 if(kd==='tho'){g.fillStyle='#9a6a3a';g.beginPath();g.moveTo(-28,16);g.quadraticCurveTo(-18,-20,0,-22);g.quadraticCurveTo(18,-20,28,16);g.closePath();g.fill();g.stroke();g.fillStyle='#b8843e';g.beginPath();g.ellipse(-4,-4,8,4,0,0,7);g.fill()}
 g.restore()};
// tờ lịch: năm (số), biểu tượng ở dưới, lật khi f=1 (u)
PO.dgcal=(a,t,u)=>{const [x,y,s,yr,ic,o]=a;const op=o||{};g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle=DGO;g.lineWidth=3;
 g.fillStyle='#fffbe8';g.fillRect(-58,-80,116,160);g.strokeRect(-58,-80,116,160);g.fillStyle='#c8281c';g.fillRect(-58,-80,116,26);g.strokeRect(-58,-80,116,26);
 g.fillStyle='#fffbe8';g.font='bold 26px Georgia,serif';g.textAlign='center';g.fillText(String(yr),0,-60);
 g.fillStyle=DGO;g.font='bold 20px Georgia,serif';g.fillText(op.can||'',0,-20);
 if(ic)PO.dgicon([ic,0,32,1.15],t);g.restore()};
PO.dggear=(a,t,u)=>{const [x,y,r,n,sp,col]=a;g.save();g.translate(x,y);g.rotate(t*sp);g.fillStyle=col||'#b8743c';g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();
 for(let i=0;i<n;i++){const a0=i/n*6.2832,a1=(i+.5)/n*6.2832;g.lineTo(Math.cos(a0)*(r+14),Math.sin(a0)*(r+14));g.lineTo(Math.cos(a0+.12)*(r+14),Math.sin(a0+.12)*(r+14));g.lineTo(Math.cos(a1-.1)*r,Math.sin(a1-.1)*r);g.lineTo(Math.cos(a1+.1)*r,Math.sin(a1+.1)*r)}
 g.closePath();g.fill();g.stroke();g.fillStyle='#8a5a38';g.beginPath();g.arc(0,0,r*.28,0,7);g.fill();g.stroke();g.fillStyle='#c8281c';g.beginPath();g.arc(r*.62,0,6,0,7);g.fill();g.stroke();g.restore()};
PO.dgsticks=(a,t)=>{const [x,y,s,n,spread]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle=DGO;for(let i=0;i<n;i++){const xx=(i-(n-1)/2)*(spread||16);g.fillStyle='#e8c88a';g.lineWidth=2.5;g.fillRect(xx-3,-52,6,56);g.strokeRect(xx-3,-52,6,56)}g.restore()};
PO.dgboard=(a,t,u)=>{const [x,y,s,cols]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle=DGO;g.lineWidth=3;const w=cols.length*84+16;g.fillStyle='#c8924e';g.fillRect(-w/2,-70,w,140);g.strokeRect(-w/2,-70,w,140);
 cols.forEach((c,i)=>{const cx=-w/2+8+i*84+42;const on=(Math.floor(t*1.2)%cols.length)===i;g.fillStyle=on?'#fff2b0':'#f4dfa0';g.fillRect(cx-38,-62,76,124);g.strokeRect(cx-38,-62,76,124);g.fillStyle=DGO;g.font='bold 16px Georgia,serif';g.textAlign='center';(c.names||[]).forEach((nm,j)=>g.fillText(nm,cx,-42+j*18));g.font='bold 34px Georgia,serif';g.fillText(String(c.num),cx,52)});g.restore()};
PO.dgsea=(a,t,u)=>{g.save();dgSkyBase('#f2a878','#f8dca8',[560,170,46]);g.fillStyle='#5a9ac0';g.fillRect(0,230,PW,175);g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();g.moveTo(0,230);g.lineTo(PW,230);g.stroke();
 g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=2.5;for(let r=0;r<6;r++){g.beginPath();for(let x=0;x<=PW;x+=12){const yy=250+r*26+Math.sin(x*.04+t*2+r)*5;x?g.lineTo(x,yy):g.moveTo(x,yy)}g.stroke()}g.restore()};
PO.dgbowl=(a,t,u)=>{const [x,y,s,tilt,water]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.rotate(tilt||0);g.fillStyle='#e8d8b0';g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();g.moveTo(-34,-18);g.lineTo(34,-18);g.quadraticCurveTo(30,22,0,24);g.quadraticCurveTo(-30,22,-34,-18);g.fill();g.stroke();
 if(water!==0){g.fillStyle='#4a9ad0';g.beginPath();g.ellipse(0,-18,32,7,0,0,7);g.fill();g.stroke()}g.restore()};
PO.dglamp=(a,t)=>{const [x,y,s,fl]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#c8924e';g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();g.ellipse(0,0,26,10,0,0,7);g.fill();g.stroke();g.fillRect(-4,-22,8,22);g.strokeRect(-4,-22,8,22);
 if(fl!==0){const h=1+Math.sin(t*10)*.12;g.fillStyle='#e8501c';g.beginPath();g.moveTo(0,-62*h);g.bezierCurveTo(14,-40,14,-22,0,-20);g.bezierCurveTo(-14,-22,-14,-40,0,-62*h);g.fill();g.stroke();g.fillStyle='#f4c030';g.beginPath();g.moveTo(0,-48*h);g.bezierCurveTo(7,-36,7,-26,0,-24);g.bezierCurveTo(-7,-26,-7,-36,0,-48*h);g.fill()}g.restore()};
PO.dgplough=(a,t)=>{const [x,y,s,glow]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle=glow?'#e8602a':'#8a8a92';g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();g.moveTo(-34,0);g.lineTo(26,-18);g.lineTo(40,6);g.lineTo(-10,16);g.closePath();g.fill();g.stroke();g.fillStyle='#8a5a32';g.fillRect(-60,-10,30,10);g.strokeRect(-60,-10,30,10);g.restore()};
PO.dgsprout=(a,t,u)=>{const [x,y,s,k]=a;const h=Math.min(1,k==null?1:k);g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle=DGO;g.lineWidth=3;g.fillStyle='#9a6a3a';g.beginPath();g.moveTo(-34,0);g.quadraticCurveTo(-18,-20,0,-22);g.quadraticCurveTo(18,-20,34,0);g.closePath();g.fill();g.stroke();
 g.strokeStyle='#4a8a38';g.lineWidth=5;g.beginPath();g.moveTo(0,-22);g.lineTo(0,-22-58*h);g.stroke();g.fillStyle='#5aa046';g.strokeStyle=DGO;g.lineWidth=3;for(const sd of [-1,1]){g.beginPath();g.ellipse(sd*16,-22-50*h,16*h,8*h,sd*.5,0,7);g.fill();g.stroke()}g.restore()};
PO.dgtag=(a,t)=>{const [x,y,s,col,txt]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle=col||'#f0e0b0';g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();g.moveTo(-26,-34);g.lineTo(26,-34);g.lineTo(26,22);g.lineTo(0,34);g.lineTo(-26,22);g.closePath();g.fill();g.stroke();g.fillStyle=DGO;g.font='bold 18px Georgia,serif';g.textAlign='center';if(txt)g.fillText(txt,0,0);g.restore()};
PO.dgat=(a,t,u)=>{const [at,nm,...r]=a;if(u>=at){g.save();g.globalAlpha=Math.min(1,(u-at)*8);PO[nm](r,t,u);g.restore()}};
PO.dgbranch=(a,t,u)=>{const [x,y,s,bend]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle='#6a4a2a';g.lineWidth=7;g.lineCap='round';g.beginPath();g.moveTo(-60,0);g.quadraticCurveTo(0,-bend*70,60,0);g.stroke();g.fillStyle='#5aa046';g.strokeStyle=DGO;g.lineWidth=3;for(const [lx,ly] of [[-30,-bend*34],[0,-bend*40-4],[30,-bend*34]]){g.beginPath();g.ellipse(lx,ly-8,12,6,-.5,0,7);g.fill();g.stroke()}g.restore()};
PO.dgcircle=(a,t,u)=>{const [x,y,r,hi]=a;g.save();g.translate(x,y);const ks=['kim','thuy','moc','hoa','tho'];g.strokeStyle='rgba(42,24,16,.5)';g.lineWidth=3;g.beginPath();g.arc(0,0,r,0,7);g.stroke();
 ks.forEach((k,i)=>{const an=-1.5708+i*1.2566;const px=Math.cos(an)*r,py=Math.sin(an)*r;const on=Math.floor(t*1.5)%5===i;g.fillStyle=on?'rgba(255,240,160,.9)':'rgba(255,250,230,.8)';g.beginPath();g.arc(px,py,34,0,7);g.fill();g.stroke();PO.dgicon([k,px,py,.9],t)});
 g.fillStyle=DGO;for(let i=0;i<5;i++){const a1=-1.5708+i*1.2566+.28,a2=-1.5708+(i+1)*1.2566-.28;const mx=Math.cos(a2)*r,my=Math.sin(a2)*r;g.save();g.translate(mx,my);g.rotate(a2+1.5708+.2);g.beginPath();g.moveTo(0,-9);g.lineTo(8,6);g.lineTo(-8,6);g.fill();g.restore()}g.restore()};
PO.dgrows=(a,t,u)=>{const [x,y,s,hi]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);const can=['Giáp','Ất','Bính','Đinh','Mậu','Kỷ','Canh','Tân','Nhâm','Quý'],chi=['Tý','Sửu','Dần','Mão','Thìn','Tỵ','Ngọ','Mùi','Thân','Dậu','Tuất','Hợi'];
 const row=(arr,yy,w,h)=>arr.forEach((n,i)=>{const px=(i-(arr.length-1)/2)*w;const on=hi&&hi.includes(n);g.fillStyle=on?'#fff2a0':'#f0dba0';g.strokeStyle=DGO;g.lineWidth=2.5;g.fillRect(px-w/2+3,yy,w-6,h);g.strokeRect(px-w/2+3,yy,w-6,h);g.fillStyle=DGO;g.font='bold 15px Georgia,serif';g.textAlign='center';g.fillText(n,px,yy+22);if(on)PO.dgingot([px,yy+h+22,.7,1],t)});
 row(can,-60,64,36);row(chi,10,54,36);g.restore()};
PO.dgpair=(a,t,u)=>{const [x,y,s,res]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle=DGO;g.lineWidth=3;g.fillStyle='#f6e8b8';g.fillRect(-90,-60,180,120);g.strokeRect(-90,-60,180,120);PO.dgingot([-45,-14,1.1,0],t);PO.dgingot([45,-14,1.1,0],t);g.fillStyle=DGO;g.font='bold 30px Georgia,serif';g.textAlign='center';g.fillText('+',0,-8);g.beginPath();g.moveTo(0,10);g.lineTo(-10,24);g.lineTo(10,24);g.fill();PO.dgicon([res||'moc',0,46,.8],t);g.restore()};
PO.dgresult=(a,t,u)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);['kim','thuy','hoa','tho','moc'].forEach((k,i)=>{const px=(i-2)*100;const on=Math.floor(t*1.3)%5===i;g.fillStyle=on?'rgba(255,240,160,.95)':'rgba(255,250,230,.8)';g.strokeStyle=DGO;g.lineWidth=3;g.beginPath();g.arc(px,0,40,0,7);g.fill();g.stroke();PO.dgicon([k,px,0,1],t);g.fillStyle=DGO;g.font='bold 30px Georgia,serif';g.textAlign='center';g.fillText(String(i+1),px,66)});g.restore()};
PO.dgsteam=(a,t,u)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);for(let i=0;i<5;i++){const k=((t*.7+i/5)%1);g.fillStyle='rgba(255,255,255,'+(.8-k*.8)+')';g.strokeStyle='rgba(42,24,16,'+(.6-k*.6)+')';g.lineWidth=2;g.beginPath();g.arc(Math.sin(i*2+t)*8,-k*70,10+k*14,0,7);g.fill();g.stroke()}g.restore()};

// ===== tập 28 vàng mã =====
PO.dgsheet=(a,t)=>{const [x,y,s,rot,col]=a;g.save();g.translate(x,y);g.rotate(rot||0);g.scale(s||1,s||1);g.fillStyle=col||'#f4d060';g.strokeStyle=DGO;g.lineWidth=3;g.fillRect(-32,-22,64,44);g.strokeRect(-32,-22,64,44);g.fillStyle='#c8281c';g.fillRect(-9,-11,18,22);g.fillStyle='#f4d060';g.fillRect(-4,-6,8,12);g.strokeStyle='rgba(42,24,16,.5)';g.lineWidth=1.5;for(let i=0;i<3;i++){g.beginPath();g.moveTo(-26,-14+i*14);g.lineTo(-14,-14+i*14);g.moveTo(14,-14+i*14);g.lineTo(26,-14+i*14);g.stroke()}g.restore()};
PO.dgmoney=(a,t)=>{const [x,y,s,n]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);for(let i=0;i<(n||4);i++){g.save();g.translate((i%2?3:-2),-i*7);PO.dgsheet([0,0,1,0,i%2?'#f0c850':'#f4d060'],t);g.restore()}g.restore()};
PO.dgburn=(a,t,u)=>{const [x,y,s,on]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#8a5a32';g.strokeStyle=DGO;g.lineWidth=3.5;g.beginPath();g.moveTo(-46,-34);g.lineTo(46,-34);g.lineTo(34,0);g.lineTo(-34,0);g.closePath();g.fill();g.stroke();g.fillStyle='#2a1810';g.beginPath();g.ellipse(0,-34,46,9,0,0,7);g.fill();g.stroke();
 if(on!==0){PO.flame([0,-36,1.1,5],t,u);for(let i=0;i<7;i++){const k=((t*.7+i/7)%1);g.globalAlpha=1-k;g.fillStyle=i%2?'#ffb040':'#5a4a3a';g.beginPath();g.arc(Math.sin(i*2.3+t*2)*22*k,-50-k*150,3+((i*7)%3),0,7);g.fill()}g.globalAlpha=1}g.restore()};
PO.dgitem=(a,t)=>{const [kd,x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle=DGO;g.lineWidth=3;
 if(kd==='coin'){g.fillStyle='#d8a040';g.beginPath();g.arc(0,-24,24,0,7);g.fill();g.stroke();g.fillStyle='#f6e8b8';g.fillRect(-7,-31,14,14);g.strokeRect(-7,-31,14,14)}
 else if(kd==='pot'){g.fillStyle='#b06a40';g.beginPath();g.moveTo(-16,-52);g.quadraticCurveTo(-34,-30,-18,-4);g.lineTo(18,-4);g.quadraticCurveTo(34,-30,16,-52);g.closePath();g.fill();g.stroke();g.fillRect(-18,-58,36,8);g.strokeRect(-18,-58,36,8)}
 else if(kd==='wood'){g.fillStyle='#a06a3a';g.beginPath();g.arc(0,-62,13,0,7);g.fill();g.stroke();g.fillRect(-14,-48,28,44);g.strokeRect(-14,-48,28,44);g.beginPath();g.moveTo(-14,-40);g.lineTo(-26,-18);g.moveTo(14,-40);g.lineTo(26,-18);g.stroke()}
 else if(kd==='man'){g.fillStyle='#f4d060';g.beginPath();g.arc(0,-62,13,0,7);g.fill();g.stroke();g.fillStyle='#e8503a';g.fillRect(-15,-48,30,44);g.strokeRect(-15,-48,30,44);g.fillStyle='#1a1410';g.fillRect(-3,-66,2.5,2.5);g.fillRect(3,-66,2.5,2.5)}
 else if(kd==='chan'){g.fillStyle='#e8503a';g.fillRect(-34,-30,68,30);g.strokeRect(-34,-30,68,30);g.fillStyle='#f4d060';for(let i=0;i<4;i++)g.fillRect(-26+i*16,-22,8,8)}
 else if(kd==='ao'){g.fillStyle='#4a8ac0';g.beginPath();g.moveTo(-14,-52);g.lineTo(-38,-36);g.lineTo(-28,-24);g.lineTo(-20,-30);g.lineTo(-20,0);g.lineTo(20,0);g.lineTo(20,-30);g.lineTo(28,-24);g.lineTo(38,-36);g.lineTo(14,-52);g.quadraticCurveTo(0,-42,-14,-52);g.closePath();g.fill();g.stroke()}
 else if(kd==='hom'){g.fillStyle='#a06a3a';g.fillRect(-34,-40,68,40);g.strokeRect(-34,-40,68,40);g.fillStyle='#f4d060';g.fillRect(-6,-26,12,10);g.strokeRect(-6,-26,12,10);g.fillStyle='#8a5a30';g.fillRect(-34,-46,68,8);g.strokeRect(-34,-46,68,8)}
 else if(kd==='mam'){g.fillStyle='#e8503a';g.beginPath();g.ellipse(0,-10,40,12,0,0,7);g.fill();g.stroke();g.fillStyle='#f6e8b8';g.beginPath();g.ellipse(0,-14,32,8,0,0,7);g.fill();g.stroke();g.fillStyle='#fff';g.beginPath();g.arc(-10,-22,6,0,7);g.arc(10,-22,6,0,7);g.fill();g.stroke()}
 else if(kd==='cho'||kd==='meo'){const c=kd==='cho'?'#f6e8b8':'#f0a050';g.fillStyle=c;g.beginPath();g.ellipse(0,-22,34,18,0,0,7);g.fill();g.stroke();g.beginPath();g.arc(32,-38,15,0,7);g.fill();g.stroke();g.beginPath();if(kd==='cho'){g.moveTo(22,-48);g.lineTo(16,-30);g.lineTo(28,-38)}else{g.moveTo(24,-50);g.lineTo(26,-62);g.lineTo(34,-52);g.moveTo(34,-52);g.lineTo(42,-62);g.lineTo(42,-48)}g.fill();g.stroke();g.fillStyle='#c8281c';for(let i=0;i<3;i++){g.beginPath();g.arc(-16+i*12,-22,3,0,7);g.fill()}g.fillStyle=DGO;g.beginPath();g.arc(36,-40,2,0,7);g.fill();g.fillRect(-26,-6,7,8);g.fillRect(14,-6,7,8);g.beginPath();g.moveTo(-34,-26);g.quadraticCurveTo(-52,-44,-46,-52);g.stroke()}
 else if(kd==='nha'){g.fillStyle='#f4d060';g.fillRect(-44,-56,88,56);g.strokeRect(-44,-56,88,56);g.fillStyle='#c8281c';g.beginPath();g.moveTo(-58,-56);g.lineTo(0,-96);g.lineTo(58,-56);g.closePath();g.fill();g.stroke();g.fillStyle='#e8503a';g.fillRect(-10,-36,20,36);g.strokeRect(-10,-36,20,36);g.fillStyle='#fff';g.fillRect(-36,-44,16,14);g.fillRect(20,-44,16,14);g.strokeRect(-36,-44,16,14);g.strokeRect(20,-44,16,14)}
 else if(kd==='xe'){g.fillStyle='#e8503a';g.beginPath();g.moveTo(-54,-18);g.lineTo(-44,-42);g.lineTo(-16,-52);g.lineTo(18,-52);g.lineTo(42,-34);g.lineTo(56,-30);g.lineTo(56,-10);g.lineTo(-54,-10);g.closePath();g.fill();g.stroke();g.fillStyle='#bfe4f4';g.beginPath();g.moveTo(-34,-40);g.lineTo(-14,-46);g.lineTo(0,-46);g.lineTo(0,-30);g.lineTo(-40,-30);g.closePath();g.fill();g.stroke();g.fillStyle='#2a1810';g.beginPath();g.arc(-30,-8,12,0,7);g.arc(30,-8,12,0,7);g.fill();g.fillStyle='#f6e8b8';g.beginPath();g.arc(-30,-8,5,0,7);g.arc(30,-8,5,0,7);g.fill()}
 g.restore()};
PO.dgbox=(a,t)=>{const [x,y,s,gap]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#a06a3a';g.strokeStyle=DGO;g.lineWidth=3.5;g.fillRect(-120,-50,240,50);g.strokeRect(-120,-50,240,50);g.strokeStyle='rgba(42,24,16,.45)';g.lineWidth=2;for(let i=0;i<4;i++){g.beginPath();g.moveTo(-110,-40+i*10);g.lineTo(110,-40+i*10);g.stroke()}
 g.strokeStyle=DGO;g.lineWidth=3.5;g.fillStyle='#8a5a30';g.save();g.translate(70,-50);g.rotate((gap||0)*.5);g.fillRect(-190,-14,190,14);g.strokeRect(-190,-14,190,14);g.restore();g.restore()};
PO.dgscroll2=(a,t)=>{const [x,y,s,w,red]=a;const ww=w||200;g.save();g.translate(x,y);g.scale(s||1,s||1);g.fillStyle='#f4ecd0';g.strokeStyle=DGO;g.lineWidth=3;g.fillRect(-ww/2,-60,ww,120);g.strokeRect(-ww/2,-60,ww,120);g.fillStyle='#8a5a32';g.fillRect(-ww/2-8,-68,ww+16,12);g.fillRect(-ww/2-8,56,ww+16,12);g.strokeRect(-ww/2-8,-68,ww+16,12);g.strokeRect(-ww/2-8,56,ww+16,12);
 g.strokeStyle='rgba(42,24,16,.7)';g.lineWidth=3;g.lineCap='round';for(let r=0;r<5;r++){g.beginPath();g.moveTo(-ww/2+16,-36+r*20);for(let i=1;i<=7;i++)g.lineTo(-ww/2+16+i*(ww-32)/7,-36+r*20+(i%2?-4:4));g.stroke()}
 if(red){g.fillStyle='rgba(200,40,28,.85)';g.fillRect(ww/2-44,28,28,28)}g.restore()};
PO.dgbrush=(a,t)=>{const [x,y,s,rot]=a;g.save();g.translate(x,y);g.rotate(rot||0);g.scale(s||1,s||1);g.fillStyle='#a06a3a';g.strokeStyle=DGO;g.lineWidth=3;g.fillRect(-4,-70,8,60);g.strokeRect(-4,-70,8,60);g.fillStyle='#1a1410';g.beginPath();g.moveTo(-5,-10);g.quadraticCurveTo(0,14,5,-10);g.closePath();g.fill();g.restore()};
PO.dgchain=(a,t,u)=>{const [x,y,s,kinds]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);const n=kinds.length;kinds.forEach((k,i)=>{const px=(i-(n-1)/2)*130;PO.dgitem([k,px,30,1.5],t);if(i<n-1){g.fillStyle=DGO;g.beginPath();g.moveTo(px+54,-10);g.lineTo(px+78,0);g.lineTo(px+54,10);g.closePath();g.fill()}});g.restore()};
PO.dgwind=(a,t,u)=>{const [x,y,s]=a;g.save();for(let i=0;i<6;i++){const k=((t*.4+i/6)%1);PO.dgsheet([x+k*320-60,y-k*260+Math.sin(i*2+t*3)*30,.7*(s||1),k*5+i,'#f4d060'],t)}g.restore()};

PO.dglabel=(a,t)=>{const [x,y,s,col,txt]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.font='bold 28px Georgia,serif';const w=g.measureText(txt).width+40;g.fillStyle=col||'#f0e0b0';g.strokeStyle=DGO;g.lineWidth=3.5;g.beginPath();g.roundRect?g.roundRect(-w/2,-24,w,48,14):g.rect(-w/2,-24,w,48);g.fill();g.stroke();g.fillStyle=DGO;g.textAlign='center';g.textBaseline='middle';g.fillText(txt,0,2);g.restore()};

// ---- tập 25: bàn thờ, thuyền mộ, thửa ruộng
PO.dgaltar=(a,t)=>{const [x,y,s,smoke]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle=DGO;g.lineWidth=3.5;
 g.fillStyle='#f4ecd0';g.fillRect(-26,-170,52,64);g.strokeRect(-26,-170,52,64);g.fillStyle='#d9b27a';g.beginPath();g.arc(0,-150,10,0,7);g.fill();g.fillStyle='#6a4a32';g.fillRect(-16,-136,32,28);
 g.fillStyle='#e8d0a0';g.fillRect(-14,-120,0,0);
 g.fillStyle='#b8503a';g.fillRect(-80,-60,160,60);g.strokeRect(-80,-60,160,60);g.fillStyle='#d8b050';g.fillRect(-86,-68,172,10);g.strokeRect(-86,-68,172,10);
 for(const cx of [-58,58]){g.fillStyle='#f4ecd0';g.fillRect(cx-6,-108,12,40);g.strokeRect(cx-6,-108,12,40);g.fillStyle='#ffb030';g.beginPath();g.ellipse(cx,-116,6,10+2*Math.sin((t||0)*9+cx),0,0,7);g.fill()}
 g.fillStyle='#8a6a3a';g.beginPath();g.moveTo(-22,-68);g.lineTo(22,-68);g.lineTo(16,-92);g.lineTo(-16,-92);g.closePath();g.fill();g.stroke();
 g.strokeStyle='#8a3a20';g.lineWidth=3;for(const ix of [-8,0,8]){g.beginPath();g.moveTo(ix,-92);g.lineTo(ix,-126);g.stroke()}
 if(smoke!==0){g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=4;for(const ix of [-8,0,8]){g.beginPath();for(let k=0;k<=8;k++){const yy=-126-k*14,xx=ix+Math.sin((t||0)*3+k*.9+ix)*6*(k/4);k?g.lineTo(xx,yy):g.moveTo(xx,yy)}g.stroke()}}
 g.restore()};
PO.dgboat=(a,t)=>{const [x,y,s,items]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle=DGO;g.lineWidth=4;
 g.fillStyle='#7a5232';g.beginPath();g.moveTo(-130,-50);g.quadraticCurveTo(-110,10,-60,16);g.lineTo(60,16);g.quadraticCurveTo(110,10,130,-50);g.lineTo(100,-40);g.lineTo(-100,-40);g.closePath();g.fill();g.stroke();
 g.fillStyle='#a87a4a';g.fillRect(-100,-52,200,14);g.strokeRect(-100,-52,200,14);
 if(items){const cs=['#c88a30','#c88a30','#9a6a28','#c88a30','#9a6a28'];for(let i=0;i<5;i++){g.fillStyle=cs[i];g.beginPath();g.arc(-72+i*36,-68,12,0,7);g.fill();g.stroke()}}
 g.restore()};
PO.dgfield=(a,t)=>{const [x,y,s,sign]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle=DGO;g.lineWidth=3;
 const rows=5;for(let r=0;r<rows;r++){g.fillStyle=r%2?'#b8c860':'#a8b850';const w=300-r*18;g.beginPath();g.moveTo(-w/2,-r*22);g.lineTo(w/2,-r*22);g.lineTo(w/2-9,-r*22-22);g.lineTo(-w/2+9,-r*22-22);g.closePath();g.fill();g.stroke();
  g.strokeStyle='#6a8a30';g.lineWidth=2;for(let i=0;i<9;i++){const px=-w/2+20+i*(w-40)/8;g.beginPath();g.moveTo(px,-r*22-3);g.lineTo(px+Math.sin((t||0)*2+i+r)*3,-r*22-15);g.stroke()}g.strokeStyle=DGO;g.lineWidth=3}
 if(sign){g.fillStyle='#8a5a32';g.fillRect(-4,-20,8,70);g.strokeRect(-4,-20,8,70);g.fillStyle='#f4ecd0';g.fillRect(-46,-64,92,48);g.strokeRect(-46,-64,92,48);g.fillStyle=DGO;g.font='bold 20px Georgia,serif';g.textAlign='center';g.fillText('hương',0,-42);g.fillText('hỏa',0,-22)}
 g.restore()};

// ---- tập 25 (v2, hoạt cảnh sự việc)
const _sm=(x,y,h,t,k0)=>{g.save();g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=5;g.lineCap='round';g.beginPath();for(let k=0;k<=h/10;k++){const yy=y-k*10,xx=x+Math.sin(t*2.6+k*.7+k0)*(3+k*.9);k?g.lineTo(xx,yy):g.moveTo(xx,yy)}g.stroke();g.restore()};
PO.dgbat=(a,t,u)=>{const [x,y,s,n,burn]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle=DGO;g.lineWidth=4;
 const len=burn==null?90:90*(1-.75*Math.min(1,u));const N=(n==null?1:n);
 g.fillStyle='#c8a05a';g.beginPath();g.moveTo(-60,-28);g.lineTo(60,-28);g.quadraticCurveTo(66,0,40,22);g.lineTo(-40,22);g.quadraticCurveTo(-66,0,-60,-28);g.closePath();g.fill();g.stroke();
 g.fillStyle='#e8d8b0';g.fillRect(-66,-34,132,10);g.strokeRect(-66,-34,132,10);
 for(let i=0;i<N;i++){const dx=(i-(N-1)/2)*16;g.strokeStyle='#8a3a20';g.lineWidth=4;g.beginPath();g.moveTo(dx,-30);g.lineTo(dx,-30-len);g.stroke();g.fillStyle='#ff5a20';g.beginPath();g.arc(dx,-30-len,4,0,7);g.fill();_sm(dx,-34-len,110,t,i*1.7)}
 g.restore()};
PO.dghand=(a,t,u)=>{const [x,y,s,rot,stick]=a;g.save();g.translate(x,y);g.rotate(rot||0);g.scale(s||1,s||1);g.strokeStyle=DGO;g.lineWidth=4;
 if(stick){g.strokeStyle='#8a3a20';g.lineWidth=5;g.beginPath();g.moveTo(0,-4);g.lineTo(-10,-110);g.stroke();g.fillStyle='#ff5a20';g.beginPath();g.arc(-10,-110,Math.min(6,u*20),0,7);g.fill();g.strokeStyle=DGO;g.lineWidth=4}
 g.fillStyle='#f2cba0';g.fillRect(-16,0,32,120);g.strokeRect(-16,0,32,120);g.beginPath();g.ellipse(0,0,22,20,0,0,7);g.fill();g.stroke();g.restore()};
PO.dglamp=(a,t,u)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle=DGO;g.lineWidth=4;g.fillStyle='#e8c070';g.beginPath();g.ellipse(0,0,36,12,0,0,7);g.fill();g.stroke();g.fillStyle='#f4ecd0';g.fillRect(-14,-40,28,40);g.strokeRect(-14,-40,28,40);g.fillStyle='#ffb030';g.beginPath();g.ellipse(0,-52,8,14+2*Math.sin(t*10),0,0,7);g.fill();g.restore()};
PO.dgghost=(a,t,u)=>{const [x,y,s,kind,o]=a;g.save();g.globalAlpha=Math.min(.42,.1+u*.9)*(o&&o.al||1);g.filter='grayscale(.5) brightness(1.5)';PO.dgp([x,y,s,kind,o||{}],t,u);g.restore();g.filter='none'};
PO.dgdig=(a,t,u)=>{const [x,y,s,total,boat]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle=DGO;g.lineWidth=4;
 const L=['#8a6a44','#7a5a38','#6a4a2e','#5a3e28'];for(let i=0;i<4;i++){g.fillStyle=L[i];g.fillRect(-190,-120+i*70,380,70);g.strokeRect(-190,-120+i*70,380,70)}
 g.fillStyle='#7ab050';g.fillRect(-190,-136,380,18);g.strokeRect(-190,-136,380,18);
 const v=boat===2?1:Math.min(1,u*1.25);
 if(boat){const by=130-v*40;g.fillStyle='#a07048';g.beginPath();g.moveTo(-130,by-30);g.quadraticCurveTo(-100,by+30,-50,by+34);g.lineTo(50,by+34);g.quadraticCurveTo(100,by+30,130,by-30);g.closePath();g.fill();g.stroke()}
 const N=Math.min(40,total||0);for(let i=0;i<N;i++){if(i/N>v)break;const px=-160+dgRnd(i+11)*320,py=-80+dgRnd(i+23)*190;g.fillStyle=i%3?'#d8a040':'#b87a30';g.beginPath();g.arc(px,py,9,0,7);g.fill();g.stroke()}
 if(total){g.fillStyle='#fff6dc';g.strokeStyle=DGO;g.lineWidth=4;g.beginPath();g.roundRect?g.roundRect(-80,-232,160,70,16):g.rect(-80,-232,160,70);g.fill();g.stroke();g.fillStyle=DGO;g.font='bold 48px Georgia,serif';g.textAlign='center';g.textBaseline='middle';g.fillText(String(Math.round(total*v)),0,-196)}
 g.restore()};
PO.dgriver=(a,t,u)=>{const [y0]=a;g.save();g.setTransform(g.getTransform());g.fillStyle='#6aa8c8';g.fillRect(0,y0,PW,PH-y0+400);g.strokeStyle='#fff';g.lineWidth=3;for(let r=0;r<4;r++)for(let i=0;i<9;i++){const px=(i*90+r*45+t*30)%PW;g.beginPath();g.moveTo(px,y0+20+r*26);g.quadraticCurveTo(px+14,y0+10+r*26,px+28,y0+20+r*26);g.stroke()}g.restore()};
PO.dgarrow=(a,t,u)=>{const [x1,y1,x2,y2,col,w]=a;const k=Math.min(1,u*2.2),ex=x1+(x2-x1)*k,ey=y1+(y2-y1)*k;g.save();g.strokeStyle=col||'#c8281c';g.fillStyle=col||'#c8281c';g.lineWidth=w||12;g.lineCap='round';g.beginPath();g.moveTo(x1,y1);g.lineTo(ex,ey);g.stroke();const an=Math.atan2(y2-y1,x2-x1);g.beginPath();g.moveTo(ex+Math.cos(an)*22,ey+Math.sin(an)*22);g.lineTo(ex+Math.cos(an+2.5)*28,ey+Math.sin(an+2.5)*28);g.lineTo(ex+Math.cos(an-2.5)*28,ey+Math.sin(an-2.5)*28);g.fill();g.restore()};
PO.dgstone=(a,t,u)=>{const [x,y,s,txt]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle=DGO;g.lineWidth=4;g.fillStyle='#b0a088';g.beginPath();g.moveTo(-90,0);g.lineTo(-80,-70);g.lineTo(80,-70);g.lineTo(90,0);g.closePath();g.fill();g.stroke();g.fillStyle='#8a2a1a';g.font='bold 46px Georgia,serif';g.textAlign='center';g.textBaseline='middle';g.fillText(txt||'',0,-34);g.restore()};
PO.dgseal=(a,t,u)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle=DGO;g.lineWidth=4;g.fillStyle='#8a2a1a';g.fillRect(-22,-50,44,26);g.strokeRect(-22,-50,44,26);g.fillStyle='#c8281c';g.fillRect(-30,-26,60,24);g.strokeRect(-30,-26,60,24);g.restore()};
PO.dgcrop=(a,t,u)=>{const [x,y,s,sign]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle=DGO;g.lineWidth=3;const v=Math.min(1,u*1.3);
 for(let r=0;r<4;r++){g.fillStyle=r%2?'#a8885a':'#9a7a50';const w=300-r*18;g.beginPath();g.moveTo(-w/2,-r*22);g.lineTo(w/2,-r*22);g.lineTo(w/2-9,-r*22-22);g.lineTo(-w/2+9,-r*22-22);g.closePath();g.fill();g.stroke();
  g.strokeStyle='#5a8a28';g.lineWidth=3;for(let i=0;i<10;i++){const px=-w/2+18+i*(w-36)/9;const h=3+v*18;g.beginPath();g.moveTo(px,-r*22-3);g.lineTo(px+Math.sin(t*2+i+r)*3,-r*22-3-h);g.stroke()}g.strokeStyle=DGO;g.lineWidth=3}
 if(sign){g.fillStyle='#8a5a32';g.fillRect(-4,-20,8,70);g.strokeRect(-4,-20,8,70);g.fillStyle='#f4ecd0';g.fillRect(-46,-64,92,48);g.strokeRect(-46,-64,92,48);g.fillStyle=DGO;g.font='bold 20px Georgia,serif';g.textAlign='center';g.fillText('hương',0,-42);g.fillText('hỏa',0,-22)}
 g.restore()};
PO.dgbowl=(a,t,u)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle=DGO;g.lineWidth=4;g.fillStyle='#f4ecd0';g.beginPath();g.arc(0,-8,34,Math.PI,0);g.fill();g.stroke();g.fillStyle='#fff';g.beginPath();g.moveTo(-34,-8);g.lineTo(34,-8);g.lineTo(24,22);g.lineTo(-24,22);g.closePath();g.fillStyle='#c8381c';g.fill();g.stroke();g.restore()};
PO.dghouse=(a,t,u)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle=DGO;g.lineWidth=4;g.fillStyle='#f0dcb0';g.fillRect(-180,-150,360,150);g.strokeRect(-180,-150,360,150);g.fillStyle='#b8382a';g.beginPath();g.moveTo(-210,-150);g.lineTo(0,-250);g.lineTo(210,-150);g.closePath();g.fill();g.stroke();g.beginPath();g.moveTo(-60,-150);g.lineTo(-60,0);g.moveTo(60,-150);g.lineTo(60,0);g.stroke();
 const ph=Math.floor(u*3.4)%3;for(let i=0;i<3;i++){const cx=-120+i*120;g.fillStyle=i===ph?'#ffd860':'#c8a070';g.fillRect(cx-24,-60,48,30);g.strokeRect(cx-24,-60,48,30);if(i===ph){g.fillStyle='rgba(255,220,100,.35)';g.fillRect(cx-55,-148,110,146)}}
 g.restore()};
PO.dgbed=(a,t,u)=>{const [x,y,s]=a;g.save();g.translate(x,y);g.scale(s||1,s||1);g.strokeStyle=DGO;g.lineWidth=4;g.fillStyle='#e8d8b0';g.fillRect(-60,-50,120,44);g.strokeRect(-60,-50,120,44);g.beginPath();g.arc(-40,-62,14,0,7);g.fillStyle='#f2cba0';g.fill();g.stroke();g.restore()};

// bàn tay cầm nhang (vẽ lại 16/12)
PO.dghand=(a,t,u)=>{const [x,y,s,rot,stick]=a;const N=stick===true?3:(stick||0);g.save();g.translate(x,y);g.rotate(rot||0);g.scale(s||1,s||1);g.lineJoin='round';
 const L=130,lit=Math.max(0,Math.min(1,(u-.3)*3));
 // ống tay áo
 g.fillStyle='#7a6a4a';g.strokeStyle=DGO;g.lineWidth=4;g.beginPath();g.moveTo(-30,70);g.lineTo(30,70);g.lineTo(38,330);g.lineTo(-38,330);g.closePath();g.fill();g.stroke();
 g.fillStyle='#e8d8b0';g.fillRect(-32,62,64,16);g.strokeRect(-32,62,64,16);
 // nhang
 for(let i=0;i<N;i++){const dx=(i-(N-1)/2)*7,tx=dx*2.2;g.strokeStyle='#8a3a20';g.lineWidth=5;g.lineCap='round';g.beginPath();g.moveTo(dx,20);g.lineTo(tx,-L);g.stroke();
  if(lit>0){g.save();g.shadowColor='rgba(255,120,30,.9)';g.shadowBlur=14*lit;g.fillStyle='#ff5a20';g.beginPath();g.arc(tx,-L,3+4*lit,0,7);g.fill();g.restore();_sm(tx,-L-6,70*lit,t,i)}}
 // nắm tay: lòng bàn tay, bốn ngón quấn, ngón cái
 g.fillStyle='#f2cba0';g.strokeStyle=DGO;g.lineWidth=4;
 g.beginPath();g.roundRect?g.roundRect(-26,6,52,60,14):g.rect(-26,6,52,60);g.fill();g.stroke();
 for(let i=0;i<4;i++){g.beginPath();g.roundRect?g.roundRect(-30,8+i*13,40,12,6):g.rect(-30,8+i*13,40,12);g.fill();g.stroke()}
 g.beginPath();g.ellipse(18,16,10,18,.35,0,7);g.fill();g.stroke();
 g.restore()};
