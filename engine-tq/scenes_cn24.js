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
