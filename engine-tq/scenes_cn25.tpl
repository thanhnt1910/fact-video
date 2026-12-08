// Cảnh "nguồn sử" riêng cho từng tập: mỗi tập một tổ hợp (đạo cụ x phông nền x bố cục) không trùng nhau
const BOOKV25=[@@TAB@@];
const PROP25=['slips','scroll','tablet','rack','letter','brush','ledger'];
const BG25=['room','roomL','dusk','night','dayM','duskM','day','roomC'];
function prop25(k,x,y,s,t,u,col){
 g.save();g.translate(x,y);g.scale(s,s);
 if(k=='slips'){for(let i=0;i<11;i++){g.fillStyle=i%2?'#c9ae6e':'#d8c080';g.fillRect(-110+i*20,-230,17,230);g.strokeStyle='rgba(60,40,20,.4)';g.lineWidth=1;g.strokeRect(-110+i*20,-230,17,230)}g.strokeStyle='#5a3a22';g.lineWidth=5;for(const yy of [-190,-60]){g.beginPath();g.moveTo(-112,yy);g.lineTo(112,yy);g.stroke()}g.fillStyle='rgba(60,40,20,.55)';for(let i=0;i<11;i++)for(let j=0;j<6;j++)g.fillRect(-106+i*20,-215+j*28+((i*7+j*3)%5),9,5)}
 else if(k=='scroll'){g.fillStyle='#5a3418';g.fillRect(-120,-260,240,16);g.fillRect(-120,-30,240,16);g.fillStyle=col||'#ead9a6';g.fillRect(-108,-244,216,214);g.strokeStyle='#c9a24a';g.lineWidth=3;g.strokeRect(-100,-236,200,198);g.fillStyle='rgba(60,40,20,.6)';for(let j=0;j<7;j++){const w=120+((j*37)%50);g.fillRect(-w/2,-214+j*26,w,7)}g.fillStyle='#b0262a';g.fillRect(50,-80,28,28)}
 else if(k=='tablet'){g.fillStyle='#8a8a84';g.beginPath();g.moveTo(-90,0);g.lineTo(-90,-210);g.quadraticCurveTo(0,-290,90,-210);g.lineTo(90,0);g.closePath();g.fill();g.strokeStyle='#5a5a56';g.lineWidth=6;g.stroke();g.fillStyle='rgba(40,40,38,.55)';for(let j=0;j<8;j++){const w=100+((j*29)%40);g.fillRect(-w/2,-195+j*24,w,6)}g.fillStyle='rgba(80,120,70,.5)';g.fillRect(-90,-14,180,14);g.fillStyle='#6a6a66';g.fillRect(-110,0,220,22)}
 else if(k=='rack'){g.fillStyle='#4a2c16';g.fillRect(-130,-270,260,290);g.fillStyle='#2a1a0c';for(let r=0;r<3;r++){g.fillRect(-122,-262+r*94,244,86)}for(let r=0;r<3;r++)for(let c=0;c<6;c++){g.fillStyle=['#e3cf98','#d8bd80','#c9a96a'][(r+c)%3];g.fillRect(-114+c*40,-252+r*94+((c*5)%12),30,70-((c*5)%12));g.fillStyle='#b0262a';g.fillRect(-114+c*40,-236+r*94+((c*5)%12),30,6)}}
 else if(k=='letter'){g.fillStyle='#5a3a22';g.fillRect(-150,-60,300,22);g.fillRect(-130,-38,16,100);g.fillRect(114,-38,16,100);g.fillStyle='#efe2b8';g.beginPath();g.moveTo(-120,-60);g.lineTo(-96,-140);g.lineTo(120,-140);g.lineTo(100,-60);g.closePath();g.fill();g.fillStyle='rgba(60,40,20,.55)';for(let j=0;j<4;j++)g.fillRect(-80+j*6,-128+j*16,150-j*14,5);g.fillStyle='#b0262a';g.beginPath();g.arc(60,-84,16,0,7);g.fill();g.fillStyle='#2a1a0c';g.fillRect(-140,-76,34,16)}
 else if(k=='brush'){g.fillStyle='#5a3a22';g.fillRect(-150,-50,300,18);g.fillRect(-130,-32,14,80);g.fillRect(116,-32,14,80);g.fillStyle='#efe2b8';g.fillRect(-90,-58,170,10);g.fillStyle='#2a2a2a';g.beginPath();g.ellipse(-120,-62,26,10,0,0,7);g.fill();g.strokeStyle='#6a4a2a';g.lineWidth=6;g.beginPath();g.moveTo(40,-62);g.lineTo(100,-150);g.stroke();g.fillStyle='#1a1a1a';g.beginPath();g.moveTo(34,-60);g.lineTo(42,-72);g.lineTo(46,-60);g.fill();g.strokeStyle='rgba(30,20,10,.7)';g.lineWidth=3;g.beginPath();g.moveTo(-70,-70);g.bezierCurveTo(-40,-90,-10,-50,30,-78);g.stroke()}
 else{for(let i=0;i<4;i++){g.fillStyle=['#8a5a32','#6a3a22','#9a7242','#5a4a2e'][i];g.fillRect(-130+i*4,-34-i*32,220-i*8,30);g.fillStyle='#e3cf98';g.fillRect(-124+i*4,-30-i*32,206-i*8,22)}g.fillStyle='#efe2b8';g.beginPath();g.moveTo(-110,-168);g.lineTo(-10,-184);g.lineTo(90,-168);g.lineTo(80,-136);g.lineTo(-10,-150);g.lineTo(-100,-136);g.closePath();g.fill();g.fillStyle='rgba(60,40,20,.5)';for(let j=0;j<3;j++){g.fillRect(-90,-166+j*9,70,4);g.fillRect(10,-166+j*9,70,4)}}
 g.restore()}
function src25(i,A,B,u,t){
 const kp=PROP25[i%7],bg=BGF[BG25[(i*3+Math.floor(i/7))%8]],cmp=(i+Math.floor(i/7))%5;
 bg(u,t);
 glow(360,800,320,'255,220,150',.16);
 if(cmp==0){prop25(kp,520,1010,1.25,t,u);fig(180,1190,3.6,{cos:A,emo:'think',tt:t,face:1,arm:.6})}
 else if(cmp==1){prop25(kp,200,1010,1.25,t,u);fig(540,1190,3.6,{cos:A,emo:'think',tt:t,face:-1,arm:.6});if(B)fig(380,1210,2.4,{cos:B,emo:'neutral',tt:t,face:-1,arm:.3})}
 else if(cmp==2){prop25(kp,360,880,1.6,t,u);fig(110,1200,3.2,{cos:A,emo:'think',tt:t,face:1,arm:.5});if(B)fig(620,1200,3.2,{cos:B,emo:'think',tt:t,face:-1,arm:.5})}
 else if(cmp==3){prop25(kp,360,760,1.35,t,u);fig(360,1210,4.2,{cos:A,emo:'think',tt:t,face:1,arm:.7})}
 else{prop25(kp,150,1050,1.1,t,u);prop25(PROP25[(i+3)%7],600,1050,.9,t,u);fig(380,1200,3.8,{cos:A,emo:'think',tt:t,face:-1,arm:.6})}
 vignette(.5)}
BOOKV25.forEach(([ep,nm,A,B],i)=>{SCENES[nm]=(u,t)=>src25(i,A,B,u,t)});
