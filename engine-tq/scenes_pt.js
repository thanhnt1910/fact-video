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
function ptRun0(sp,u,t){
 (PBG[sp.bg]||PBG.room)(t,sp.c);
 for(const o of (sp.o||[]))PO[o[0]]&&PO[o[0]](o.slice(1),t,u);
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
