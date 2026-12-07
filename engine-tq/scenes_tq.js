
// ---------- CẢNH THỬ TAM QUỐC: biểu cảm cận mặt ----------
const TQSHOTS=[
 {who:'zhuge',a:0,b:8.5,seq:[['neutral',0],['smile',1.6],['think',3.4],['doubt',5],['smile',6.6,0]],bg:0},
 {who:'simayi',a:8.5,b:17,seq:[['doubt',0],['think',1.8],['fear',3.6],['shock',5.2],['anger',6.8]],bg:1},
 {who:'caocao',a:17,b:27,seq:[['smirk',0],['laugh',1.8,1],['anger',4.2,1],['sad',6.6],['think',8.4]],bg:2}];
SCENES.tqTest=(u,t,P={})=>{let sh=TQSHOTS[0];for(const s of TQSHOTS)if(t>=s.a)sh=s;const lt=t-sh.a,dur=sh.b-sh.a,uu=lt/dur;
 const ch=FXC[sh.who];
 g.fillStyle=grad(0,H,[[0,ch.bg],[.6,'#0c0f18'],[1,'#07080c']]);g.fillRect(0,0,W,H);
 for(let i=0;i<70;i++){g.fillStyle=`rgba(255,255,235,${rnd(i+sh.bg*9)*.5})`;g.fillRect(rnd(i+1)*W,rnd(i+2)*H*.45,2,2)}
 g.fillStyle='rgba(235,228,200,.9)';g.beginPath();g.arc(560,230,52,0,7);g.fill();glow(560,230,260,'220,220,190',.25);
 glow(150,520,420,'255,170,80',.35+.05*Math.sin(t*13+sh.bg));
 g.fillStyle='#2a1c14';g.fillRect(70,250,160,12);g.fillRect(146,262,8,120);
 g.fillStyle='#b8402a';g.beginPath();g.ellipse(150,430,54,70,0,0,7);g.fill();g.fillStyle='rgba(0,0,0,.25)';g.fillRect(96,416,108,6);
 const z=1+.10*uu,fx=fxAt(sh.seq,lt);
 g.save();g.translate(360,800);g.scale(z,z);g.translate(-360,-800);
 drawFace(360,640,1.18,ch,fx,t);
 if(sh.who==='zhuge'){g.save();g.translate(560,1000);g.rotate(-.35+.18*Math.sin(t*1.3));g.fillStyle='#4a3420';g.fillRect(-6,-10,12,150);
  for(let i=-5;i<=5;i++){g.fillStyle=i%2?'#f4f0e4':'#e4dfd0';g.beginPath();g.ellipse(i*14,-110,18,100,i*.07,0,7);g.fill()}g.fillStyle=ch.skin;g.beginPath();g.ellipse(0,120,26,34,0,0,7);g.fill();g.restore()}
 g.restore();
 vignette(.55)};

SCENES.tqFace=(u,t,P={})=>{const ch=FXC[P.who];const sk=P.sky||'night';
 const top={night:ch.bg,dawn:'#4a5a78',dusk:'#4a2a30'}[sk];
 g.fillStyle=grad(0,H,[[0,top],[.6,'#0c0f18'],[1,'#07080c']]);g.fillRect(0,0,W,H);
 for(let i=0;i<70;i++){g.fillStyle=`rgba(255,255,235,${rnd(i+(P.v||0)*9)*.5})`;g.fillRect(rnd(i+1)*W,rnd(i+2)*H*.45,2,2)}
 g.fillStyle='rgba(235,228,200,.9)';g.beginPath();g.arc(P.mx||560,230,52,0,7);g.fill();glow(P.mx||560,230,260,'220,220,190',.25);
 glow(P.lx||150,520,420,'255,170,80',.35+.05*Math.sin(t*13+(P.v||0)));
 const z=(P.z||1)+(P.zoom??.09)*u,fx=fxAt(P.seq,t-(P.t0||0));
 g.save();g.translate(360,800);g.scale(z,z);g.translate(-360,-800);
 drawFace(360+(P.dx||0),640+(P.dy||0),P.s||1.18,ch,fx,t);
 if(P.qin){g.save();g.translate(0,0);g.fillStyle='#2a1a10';g.beginPath();g.moveTo(40,1080);g.lineTo(680,1050);g.lineTo(690,1130);g.lineTo(30,1150);g.closePath();g.fill();g.strokeStyle='rgba(235,225,190,.75)';g.lineWidth=2;for(let i=0;i<7;i++){g.beginPath();g.moveTo(70,1086+i*7);g.lineTo(650,1062+i*7);g.stroke()}
  const hx=300+Math.sin(t*2.2)*90,hy=1095-Math.abs(Math.sin(t*6.6))*10;g.fillStyle=ch.skin;g.beginPath();g.ellipse(hx,hy,34,22,-.15,0,7);g.fill();for(let k=0;k<4;k++){g.beginPath();g.ellipse(hx+30+k*9,hy-3+k*2,12,5,0,0,7);g.fill()}g.restore()}
 if(P.fan){g.save();g.translate(560,1000);g.rotate(-.35+.18*Math.sin(t*1.3));g.fillStyle='#4a3420';g.fillRect(-6,-10,12,150);for(let i=-5;i<=5;i++){g.fillStyle=i%2?'#f4f0e4':'#e4dfd0';g.beginPath();g.ellipse(i*14,-110,18,100,i*.07,0,7);g.fill()}g.restore()}
 g.restore();vignette(.55)};

FXC.sunquan={skin:'#d9b088',hair:'#14100c',hat:'guan',hatC:'#1a1a2a',robe:'#2a4a6a',trim:'#d8b040',beard:'short',must:1,brow:1,eye:'#2a1c10',age:.3,bg:'#1a2a3a'};
FXC.guanyu.beard='long';
