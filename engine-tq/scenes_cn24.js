// Biến thể bố cục cho 4 cảnh chung (hỏi, sách, kết luận, hỏi cuối) của tập 76-100
const STDV24=[[76,'cn_hejin','cn_dongzhuo','room',null],[77,'cn_dongzhuo','cn_lubu','roomC',null],[78,'cn_gsz','cn_yuanshao','dusk',null],[79,'cn_guo','cn_caocao','roomC',null],[80,'cn_lubu','cn_caocao','dusk',null],[81,'cn_xiandi','cn_dongcheng','roomC',null],[84,'cn_caopi','cn_xiandi','room',null],[86,'cn_pangde','cn_guanyu','dusk',null],[87,'cn_caocao','cn_sunquan','roomC',null],[88,'cn_liubei','cn_liufeng','roomC',null],[89,'cn_weiyan','cn_zhuge','roomC',null],[90,'cn_zhanghe','cn_simayi','dayM',null],[91,'cn_lusu','cn_sunquan','roomC',null],[92,'cn_caocao','cn_simayi','roomC',null],[93,'cn_liubei','cn_xiahoudun','dayM',null],[94,'cn_caomao','cn_simazhao','roomL',null],[95,'cn_jiangwei','cn_zhonghui','night',null],[96,'cn_zhouyu','cn_jiangan','room',null],[97,'cn_wangjun','cn_sunhao','dayM',null],[98,'cn_sunhao','cn_wangjun','duskM',null],[100,'cn_simayi','cn_caocao','day',null]];
function ask24(v,A,B,bg,u,t){const q=cnQ5;bg(u,t);
 const emo='doubt';
 if(v==0){fig(220,1170,3.3,{cos:A,emo,tt:t,face:1,arm:.5});fig(540,1190,3,{cos:B,emo:'think',tt:t,face:-1});q(360,260,1.1,.6+.3*Math.sin(t*2))}
 else if(v==1){fig(190,1180,4.1,{cos:A,emo,tt:t,face:1,arm:.6});fig(580,1160,2.6,{cos:B,emo:'think',tt:t,face:-1});q(560,330,1.2,.6+.3*Math.sin(t*2))}
 else if(v==2){fig(300,1190,3.5,{cos:B,emo:'think',tt:t,face:1});fig(470,1190,3.5,{cos:A,emo,tt:t,face:-1,arm:.5});q(150,300,1,.6+.3*Math.sin(t*2));q(600,420,.6,.5+.3*Math.sin(t*2+1))}
 else if(v==3){fig(150,1120,2.7,{cos:B,emo:'think',tt:t,face:1});fig(500,1210,4.3,{cos:A,emo,tt:t,face:-1,arm:.55});q(250,380,1.3,.6+.3*Math.sin(t*2))}
 else{fig(120,1190,3.4,{cos:A,emo,tt:t,face:-1,arm:.4});fig(600,1190,3.4,{cos:B,emo:'think',tt:t,face:1});q(360,520,1.5,.6+.3*Math.sin(t*2))}
 vignette(.5)}
function book24(v,A,B,bg,col,u,t){bg(u,t);col=col||'#e9dcb4';
 if(v==0){cnDesk11(100,1000,520);cnBook6(360,990,360,60,col,true);cnLines(200,930,320,50,5,u,'rgba(60,40,20,.6)');fig(360,1180,3.4,{cos:A,sit:true,emo:'think',tt:t,face:1,arm:.6});glow(360,860,180,'255,220,140',.18)}
 else if(v==1){glow(360,640,230,'255,225,150',.28);cnBook6(360,640,420,70,col,true);cnLines(180,560,360,60,5,u,'rgba(60,40,20,.55)');fig(360,1200,3.8,{cos:A,emo:'think',tt:t,face:1,arm:.7})}
 else if(v==2){cnDesk11(260,1010,420);cnBook6(480,1000,300,50,col,true);cnLines(350,950,260,40,4,u,'rgba(60,40,20,.6)');fig(150,1190,3.5,{cos:A,emo:'think',tt:t,face:1,arm:.6});fig(620,1190,2.6,{cos:B,emo:'neutral',tt:t,face:-1,arm:.3})}
 else if(v==3){glow(360,420,260,'255,215,140',.3);cnBook6(360,430,300,50,col,true);cnLines(230,360,260,40,4,u,'rgba(60,40,20,.6)');fig(220,1190,3.4,{cos:A,emo:'think',tt:t,face:1,arm:.6});fig(500,1190,3.4,{cos:B,emo:'think',tt:t,face:-1,arm:.4})}
 else{cnDesk11(60,1040,600);cnBook6(250,1030,300,50,col,true);cnLines(120,975,260,40,4,u,'rgba(60,40,20,.6)');fig(560,1190,3.8,{cos:A,emo:'think',tt:t,face:-1,arm:.6})}
 vignette(.55)}
function verd24(v,A,B,bg,u,t,ep){bg(u,t);
 if(v==0){fig(210,1190,3.7,{cos:A,emo:'smile',tt:t,face:1,arm:.5});fig(520,1190,3.5,{cos:B,emo:'neutral',tt:t,face:-1,arm:.4})}
 else if(v==1){fig(210,1190,3.5,{cos:B,emo:'neutral',tt:t,face:1,arm:.4});fig(520,1190,3.7,{cos:A,emo:'smile',tt:t,face:-1,arm:.5})}
 else if(v==2){fig(360,1220,4.4,{cos:A,emo:'smile',tt:t,face:1,arm:.5});fig(630,1150,2.2,{cos:B,emo:'neutral',tt:t,face:-1,arm:.3})}
 else if(v==3){fig(90,1190,3.2,{cos:A,emo:'smile',tt:t,face:1,arm:.5});fig(640,1190,3.2,{cos:B,emo:'neutral',tt:t,face:-1,arm:.4})}
 else{fig(300,1200,3.9,{cos:B,emo:'neutral',tt:t,face:-1,arm:.3});fig(500,1200,3.9,{cos:A,emo:'smile',tt:t,face:-1,arm:.5})}
 vignette(.4)}
STDV24.forEach(([ep,A,B,bg0,col],i)=>{
 const v=i%5;
 SCENES['cnAsk'+ep]=(u,t)=>ask24(v,A,B,[BGF.room,BGF.dusk,BGF.night,BGF.roomL,BGF.dayM][i%5],u,t);
 SCENES['cnBook'+ep]=(u,t)=>book24((v+2)%5,A,B,[BGF.roomC,BGF.dayM,BGF.room,BGF.duskM,BGF.roomL][(i+2)%5],col,u,t);
 SCENES['cnVerdict'+ep]=(u,t)=>verd24((v+1)%5,A,B,[BGF.day,BGF.roomC,BGF.dusk,BGF.room,BGF.night][(i+3)%5],u,t,ep);
 SCENES['cnAsk'+ep+'b']=(u,t)=>ask24((v+3)%5,A,B,[BGF.night,BGF.roomL,BGF.dayM,BGF.dusk,BGF.room][(i+1)%5],u,t)});

// ===== Tập cuối: khung chữ mở đầu và bản đồ ba nước =====
function chinaMap24(wei,shu,wu,t,u,lab){
 g.save();g.translate(104,510);g.scale(.8,.8);
 g.fillStyle='rgba(0,0,0,.25)';g.fillRect(8,10,640,600);
 g.fillStyle='#e8d9ab';g.fillRect(0,0,640,600);
 const land=[[0,0],[520,0],[545,70],[520,160],[560,260],[530,330],[575,420],[555,500],[600,600],[0,600]];
 const P=(pts,f,s,lw)=>{g.beginPath();pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.closePath();if(f){g.fillStyle=f;g.fill()}if(s){g.strokeStyle=s;g.lineWidth=lw||3;g.stroke()}};
 P([[640,0],[520,0],[545,70],[520,160],[560,260],[530,330],[575,420],[555,500],[600,600],[640,600]],'rgba(110,150,175,.5)');
 P(land,'#d8c590');
 for(let i=0;i<5;i++){g.strokeStyle='rgba(255,255,255,.35)';g.lineWidth=3;g.beginPath();g.moveTo(585+i*8,40+i*110);g.quadraticCurveTo(600+i*8,70+i*110,590+i*8,110+i*110);g.stroke()}
 const R={wei:[[10,10],[515,10],[540,70],[515,160],[555,255],[525,330],[430,335],[300,335],[260,300],[170,250],[90,240],[10,200]],shu:[[10,200],[90,240],[170,250],[260,300],[300,335],[325,400],[300,480],[230,560],[100,590],[10,570]],wu:[[300,335],[430,335],[525,335],[570,415],[550,500],[595,590],[300,590],[230,560],[300,480],[325,400]]};
 const dr=(k,col)=>{if(col)P(R[k],col,'rgba(60,40,20,.75)',4)};
 dr('wei',wei);dr('shu',shu);dr('wu',wu);
 g.strokeStyle='#3a6a8a';g.lineWidth=6;g.lineCap='round';
 g.beginPath();g.moveTo(20,90);g.bezierCurveTo(130,40,200,150,300,80);g.bezierCurveTo(380,40,440,130,500,100);g.stroke();
 g.beginPath();g.moveTo(20,335);g.bezierCurveTo(110,290,180,370,300,325);g.bezierCurveTo(400,290,470,370,545,332);g.stroke();
 g.fillStyle='rgba(90,70,40,.7)';for(const [x,y] of [[150,262],[190,272],[230,288],[120,520],[160,500],[200,525],[430,200]]){g.beginPath();g.moveTo(x-22,y+16);g.lineTo(x,y-16);g.lineTo(x+22,y+16);g.fill()}
 g.strokeStyle='rgba(80,60,30,.85)';g.lineWidth=6;g.strokeRect(0,0,640,600);
 g.fillStyle='#fff';g.strokeStyle='rgba(40,25,10,.85)';g.lineJoin='round';g.textAlign='center';
 for(const [s,x,y,f] of lab){g.font=`bold ${f||50}px sans-serif`;g.lineWidth=7;g.strokeText(s,x,y);g.fillText(s,x,y)}
 g.fillStyle='#3a1a10';for(const [x,y] of [[330,205],[120,415],[480,390]]){g.beginPath();g.arc(x,y,7,0,7);g.fill()}
 g.textAlign='left';g.restore()}
D19('cnThree100','dayM',[],(u,t)=>{const a=k=>Math.max(0,Math.min(1,(u-k)*5))*.72;
 chinaMap24(`rgba(70,110,200,${a(.05)})`,`rgba(70,160,90,${a(.3)})`,`rgba(205,80,70,${a(.55)})`,t,u,[['NGỤY',320,150,58],['THỤC',150,480,52],['NGÔ',450,480,52]])},'Ngụy, Thục, Ngô');
D19('cnUnify100','dayM',[],(u,t)=>{const k=Math.max(0,Math.min(1,u*2.2)),m=(c,d)=>Math.round(c+(d-c)*k),col=(r,gg,b)=>`rgba(${m(r,225)},${m(gg,185)},${m(b,70)},.8)`;
 chinaMap24(col(70,110,200),col(70,160,90),col(205,80,70),t,u,[['TẤN',320,330,92]])},'Nhà Tấn thống nhất');
D19('cnHook100','duskM',[],(u,t)=>{
 const k=Math.max(0,Math.min(1,u*5)),e=1-Math.pow(1-k,3),x0=110,w=500,y0=505,h=Math.round(520*e);
 glow(360,820,380,'255,215,140',.18);
 g.fillStyle='rgba(0,0,0,.28)';g.fillRect(x0+10,y0+12,w,h);
 g.fillStyle='#ead9a6';g.fillRect(x0,y0,w,h);
 g.strokeStyle='#6a4524';g.lineWidth=10;g.strokeRect(x0,y0,w,h);g.strokeStyle='#c9a24a';g.lineWidth=3;g.strokeRect(x0+16,y0+16,w-32,Math.max(0,h-32));
 g.fillStyle='#5a3418';g.fillRect(x0-18,y0-16,w+36,22);g.fillRect(x0-18,y0+h-6,w+36,22);
 g.fillStyle='#c9302a';for(const sx of [x0+30,x0+w-30]){g.fillRect(sx-2,y0+h+16,4,30);g.beginPath();g.arc(sx,y0+h+52,9,0,7);g.fill()}
 g.fillStyle='#c9a24a';for(const [cx,cy] of [[x0+16,y0+16],[x0+w-16,y0+16],[x0+16,y0+h-16],[x0+w-16,y0+h-16]]){if(h>60){g.fillRect(cx-7,cy-7,14,14)}}
 if(k>.85){const a1=Math.max(0,Math.min(1,(u-.2)*5)),a2=Math.max(0,Math.min(1,(u-.38)*5));g.textAlign='center';
  g.font='bold 52px serif';g.fillStyle=`rgba(58,30,14,${a1})`;g.fillText('HỢP LÂU',360,y0+150);g.fillText('ẮT PHÂN',360,y0+212);
  g.fillStyle=`rgba(201,162,74,${Math.min(a1,a2)})`;g.save();g.translate(360,y0+258);g.rotate(Math.PI/4);g.fillRect(-9,-9,18,18);g.restore();
  g.fillStyle=`rgba(58,30,14,${a2})`;g.fillText('PHÂN LÂU',360,y0+325);g.fillText('ẮT HỢP',360,y0+387);
  g.fillStyle=`rgba(176,38,42,${a2})`;g.fillRect(x0+w-95,y0+h-80,44,44);g.fillStyle=`rgba(255,235,210,${a2})`;g.font='bold 26px sans-serif';g.fillText('SỬ',x0+w-73,y0+h-50);g.textAlign='left'}
 vignette(.4)},'Mở đầu và kết của Tam quốc diễn nghĩa');
