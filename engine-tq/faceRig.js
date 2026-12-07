// ---------- FACE RIG: mặt chi tiết, tham số biểu cảm, nội suy mượt ----------
const FXP={neutral:{eo:.82,sL:.05,sR:.05},
 smile:{eo:.6,sL:.8,sR:.8,ch:.7,bL:.1,bR:.1},
 smirk:{eo:.7,sL:.1,sR:.9,bL:-.2,bR:.7,ch:.3,gx:.4,tilt:.04},
 anger:{eo:.95,inL:-1,inR:-1,bL:-.4,bR:-.4,mw:-.2,sL:-.5,sR:-.5,mo:.18,nf:.9,fr:1,ch:.3,jaw:.05},
 sad:{eo:.55,inL:1,inR:1,bL:.2,bR:.2,sL:-.8,sR:-.8,gy:.7,tilt:-.07,fr:.2},
 fear:{eo:1.25,inL:.8,inR:.8,bL:.9,bR:.9,mo:.38,mw:.5,sL:-.3,sR:-.3,fr:.3,nf:.3,gx:-.3},
 shock:{eo:1.3,bL:1,bR:1,mo:.8,mw:-.3,jaw:.5},
 doubt:{eo:.62,inL:-.5,bL:-.4,bR:.8,sL:-.3,sR:.1,gx:.7,tilt:.05,fr:.3},
 think:{eo:.7,gx:-.6,gy:-.5,bL:.3,bR:-.1,sL:-.1,sR:.3,tilt:-.04},
 laugh:{eo:.15,sL:1,sR:1,mo:.9,mw:.6,ch:1,bL:.4,bR:.4,tilt:-.05}};
const FXK=['eo','gx','gy','bL','bR','inL','inR','mo','mw','sL','sR','ch','nf','fr','tilt','jaw'];
function fxAt(seq,t){const T=.45;let i=0;for(;i<seq.length-1&&t>=seq[i+1][1];i++);
 const A=FXP[seq[i][0]],N=seq[i+1],out={};let k=0;if(N&&t>N[1]-T)k=Math.min(1,(t-(N[1]-T))/T);const kk=k*k*(3-2*k),B=N?FXP[N[0]]:A;
 for(const key of FXK)out[key]=(A[key]||0)+((B[key]||0)-(A[key]||0))*kk;out.talk=!!seq[i][2];return out}
const FXC={
 zhuge:{skin:'#e9cba3',hair:'#17130f',hat:'lunjin',hatC:'#e9e4d2',robe:'#e9e4d2',trim:'#2c4656',beard:'goatee',must:1,brow:.8,eye:'#2e2014',age:.3,bg:'#1c2a3a'},
 simayi:{skin:'#d8b088',hair:'#12100e',hat:'guan',hatC:'#16161e',robe:'#262a40',trim:'#8a2a2a',beard:'short',must:1,brow:1.25,eye:'#241a10',age:.5,bg:'#241c26',narrow:.9},
 caocao:{skin:'#d3a672',hair:'#14100c',hat:'guan',hatC:'#5a1a1e',robe:'#7a1a22',trim:'#d8b040',beard:'full',must:1,brow:1.15,eye:'#2a1a0e',age:.6,bg:'#2a1a18'},
 guochong:{skin:'#dcb88e',hair:'#1a1612',hat:'cap',hatC:'#3a3a46',robe:'#6a5a3a',trim:'#a88a4a',beard:'short',must:1,brow:.9,eye:'#2a1c10',age:.4,bg:'#2a2418'},
 peisongzhi:{skin:'#e0bf98',hair:'#d8d4cc',hat:'guan',hatC:'#22222a',robe:'#34465a',trim:'#8a8a94',beard:'long',must:1,brow:.8,eye:'#2a1c10',age:.95,bg:'#1a2230'},
 zhaoyun:{skin:'#d9b088',hair:'#14100c',hat:'helm',hatC:'#8a8e98',robe:'#5a6a7c',trim:'#c8c8d0',beard:'none',must:0,brow:1.05,eye:'#241a10',age:.1,bg:'#1c2430'},
 zhanghe:{skin:'#d3a672',hair:'#14100c',hat:'helm',hatC:'#7a7e88',robe:'#2a3a5a',trim:'#b8b8c0',beard:'short',must:1,brow:1.15,eye:'#241a10',age:.45,bg:'#1a1a2a'},
 guanyu:{skin:'#b44a38',hair:'#12100e',hat:'cap',hatC:'#2a5a3a',robe:'#2a5a3a',trim:'#d8b040',beard:'long',must:1,brow:1.3,eye:'#1e120a',age:.5,bg:'#1a2a20',narrow:.85}};
function _hash(n){const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)}
function drawFace(cx,cy,S,ch,P,t,opt={}){
 const g_=g,sk=ch.skin;g_.save();g_.translate(cx,cy);g_.scale(S,S);
 const br=1+.012*Math.sin(t*1.7);const sway=Math.sin(t*.6)*6,bob=Math.sin(t*1.7)*3;
 g_.translate(sway,bob);g_.rotate((P.tilt||0)+Math.sin(t*.45)*.012);
 // ---- thân + cổ
 g_.save();g_.scale(1,br);
 g_.fillStyle=ch.robe;g_.beginPath();g_.moveTo(-390,1100);g_.lineTo(-340,420);g_.quadraticCurveTo(-230,320,-70,298);g_.lineTo(70,298);g_.quadraticCurveTo(230,320,340,420);g_.lineTo(390,1100);g_.closePath();g_.fill();
 g_.fillStyle='rgba(0,0,0,.18)';g_.beginPath();g_.moveTo(60,298);g_.quadraticCurveTo(230,320,340,420);g_.lineTo(390,1100);g_.lineTo(150,1100);g_.closePath();g_.fill();
 g_.fillStyle=sk;g_.fillRect(-52,150,104,170);g_.fillStyle='rgba(0,0,0,.2)';g_.beginPath();g_.ellipse(0,215,70,42,0,0,7);g_.fill();
 g_.fillStyle=sk;g_.beginPath();g_.moveTo(-64,296);g_.lineTo(0,420);g_.lineTo(64,296);g_.closePath();g_.fill();g_.fillStyle='rgba(0,0,0,.12)';g_.beginPath();g_.moveTo(-64,296);g_.lineTo(0,420);g_.lineTo(64,296);g_.closePath();g_.fill();
 g_.strokeStyle=ch.trim;g_.lineWidth=18;g_.lineCap='round';g_.beginPath();g_.moveTo(-74,296);g_.lineTo(60,560);g_.moveTo(74,296);g_.lineTo(-46,540);g_.stroke();
 g_.strokeStyle='rgba(255,255,255,.55)';g_.lineWidth=7;g_.beginPath();g_.moveTo(-58,292);g_.lineTo(34,470);g_.stroke();
 g_.restore();
 // ---- đầu
 const jaw=(P.jaw||0)*46;
 const head=()=>{g_.beginPath();g_.moveTo(0,-236);g_.bezierCurveTo(150,-236,194,-120,188,-6);g_.bezierCurveTo(182,96,118,214+jaw,0,238+jaw);g_.bezierCurveTo(-118,214+jaw,-182,96,-188,-6);g_.bezierCurveTo(-194,-120,-150,-236,0,-236);g_.closePath()};
 g_.fillStyle=sk;for(const sg of[-1,1]){g_.beginPath();g_.ellipse(sg*190,16,26,46,0,0,7);g_.fill();g_.strokeStyle='rgba(0,0,0,.28)';g_.lineWidth=4;g_.beginPath();g_.arc(sg*190,16,14,-1.2,1.2);g_.stroke()}
 head();g_.fill();
 g_.save();head();g_.clip();
 let gr=g_.createLinearGradient(-190,0,190,0);gr.addColorStop(0,'rgba(0,0,0,.20)');gr.addColorStop(.3,'rgba(0,0,0,0)');gr.addColorStop(.75,'rgba(255,230,200,.07)');gr.addColorStop(1,'rgba(0,0,0,.26)');g_.fillStyle=gr;g_.fillRect(-200,-240,400,500);
 gr=g_.createLinearGradient(0,150,0,250+jaw);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(0,0,0,.22)');g_.fillStyle=gr;g_.fillRect(-200,140,400,130+jaw);
 // má hồng/đỏ khi giận, cười
 const warm=Math.max(0,(P.fr||0)*.5+(P.ch||0)*.3);g_.fillStyle=`rgba(190,70,50,${.18*warm})`;for(const sg of[-1,1]){g_.beginPath();g_.ellipse(sg*105,70,52,34,0,0,7);g_.fill()}
 g_.restore();
 // ---- mũi
 g_.fillStyle='rgba(0,0,0,.13)';g_.beginPath();g_.moveTo(10,-50);g_.quadraticCurveTo(38,20,34,86);g_.lineTo(8,92);g_.quadraticCurveTo(14,10,0,-50);g_.fill();
 g_.strokeStyle='rgba(60,30,20,.55)';g_.lineWidth=4;g_.lineCap='round';g_.beginPath();g_.moveTo(-30,92);g_.quadraticCurveTo(0,116,30,92);g_.stroke();
 const nf=P.nf||0;g_.fillStyle='rgba(30,12,8,.75)';for(const sg of[-1,1]){g_.beginPath();g_.ellipse(sg*(16+nf*5),97,7+nf*4,4.5+nf*2,0,0,7);g_.fill()}
 // ---- nếp
 const sm=(Math.max(P.sL||0,0)+Math.max(P.sR||0,0))/2,fr=P.fr||0;
 g_.strokeStyle=`rgba(50,22,14,${.18+sm*.25+fr*.2})`;g_.lineWidth=3.5;
 for(const sg of[-1,1]){const s_=sg<0?P.sL||0:P.sR||0;g_.beginPath();g_.moveTo(sg*44,98);g_.quadraticCurveTo(sg*(66+s_*8),130,sg*(70+s_*18),150-s_*18);g_.stroke()}
 const rz=Math.max(((P.bL||0)+(P.bR||0))/2,0);g_.strokeStyle=`rgba(60,30,20,${.12+rz*.45})`;g_.lineWidth=3.5;for(let i=0;i<3;i++){g_.beginPath();g_.moveTo(-110+i*6,-150+i*22);g_.quadraticCurveTo(0,-160+i*22-rz*8,110-i*6,-150+i*22);g_.stroke()}
 g_.strokeStyle=`rgba(50,22,14,${fr*.6})`;g_.lineWidth=4;for(const sg of[-1,1]){g_.beginPath();g_.moveTo(sg*10,-110);g_.lineTo(sg*12,-72);g_.stroke()}
 if(ch.age>.45){g_.strokeStyle='rgba(60,30,20,.16)';g_.lineWidth=3;for(const sg of[-1,1]){g_.beginPath();g_.arc(sg*70,2,48,.5,2.6);g_.stroke()}}
 // ---- mắt
 const blinkT=(t+ch.age*3)%3.4,bl=blinkT<.14?Math.sin(blinkT/.14*Math.PI):0;
 const sac=Math.floor(t*1.3+ch.age*5),gxN=(_hash(sac)-.5)*.35,gyN=(_hash(sac+7)-.5)*.2;
 const eoBase=Math.min(1.35,(P.eo??.8)*(ch.narrow||1))*(1-bl*.95);
 for(const sg of[-1,1]){const ex=sg*72,ey=-26,hu=30*eoBase,hl=13*(1-(P.ch||0)*.5)+4*Math.max(0,eoBase-1);
  const ox=ex+sg*(-44),oy=ey+4,ix=ex+sg*44,iy=ey-5; // ox=góc trong (gần mũi), ix=góc ngoài
  const shape=()=>{g_.beginPath();g_.moveTo(ox,oy);g_.bezierCurveTo(ox+sg*20,ey-hu*1.25,ix-sg*22,ey-hu*1.15,ix,iy);g_.bezierCurveTo(ix-sg*20,ey+hl*1.1,ox+sg*24,ey+hl*1.2,ox,oy);g_.closePath()};
  g_.save();shape();g_.clip();g_.fillStyle='#f3ece0';g_.fillRect(ex-60,ey-60,120,120);
  const gx=(P.gx||0)+gxN,gy=(P.gy||0)+gyN;const px=ex+gx*13,py=ey+gy*8+(1-eoBase)*4;
  g_.fillStyle=ch.eye;g_.beginPath();g_.arc(px,py,21,0,7);g_.fill();g_.fillStyle='#050302';g_.beginPath();g_.arc(px,py,(P.fr>.5||eoBase>1.1)?7:10,0,7);g_.fill();g_.fillStyle='rgba(255,255,255,.9)';g_.beginPath();g_.arc(px-6,py-7,4,0,7);g_.fill();
  const sh=g_.createLinearGradient(0,ey-hu,0,ey);sh.addColorStop(0,'rgba(0,0,0,.35)');sh.addColorStop(1,'rgba(0,0,0,0)');g_.fillStyle=sh;g_.fillRect(ex-60,ey-hu-4,120,hu+4);
  g_.restore();
  g_.strokeStyle='#120a06';g_.lineWidth=5;g_.lineCap='round';g_.beginPath();g_.moveTo(ox,oy);g_.bezierCurveTo(ox+sg*20,ey-hu*1.25,ix-sg*22,ey-hu*1.15,ix,iy);g_.stroke();
  g_.lineWidth=2.4;g_.strokeStyle='rgba(60,30,20,.6)';g_.beginPath();g_.moveTo(ix,iy);g_.bezierCurveTo(ix-sg*20,ey+hl*1.1,ox+sg*24,ey+hl*1.2,ox,oy);g_.stroke();
  if(eoBase>.25){g_.strokeStyle='rgba(60,30,20,.38)';g_.lineWidth=2.6;g_.beginPath();g_.moveTo(ox+sg*6,oy-8);g_.bezierCurveTo(ox+sg*22,ey-hu*1.5-6,ix-sg*24,ey-hu*1.4-6,ix+sg*4,iy-8);g_.stroke()}
  if(P.eo<.65||(P.fr||0)>.5||(ch.age>.45)){g_.strokeStyle='rgba(60,30,20,.2)';g_.lineWidth=3;g_.beginPath();g_.moveTo(ox+sg*10,ey+hl+10);g_.quadraticCurveTo(ex,ey+hl+22,ix-sg*8,ey+hl+10);g_.stroke()}}
 // ---- mày
 const bc=ch.hair;g_.fillStyle=bc;
 for(const sg of[-1,1]){const rs=sg<0?P.bL||0:P.bR||0,inn=sg<0?P.inL||0:P.inR||0;
  const by=-92-rs*30,ix2=sg*30,iy2=by-inn*24+4,oxx=sg*140,oyy=by+inn*14+12;const th=(13+4*ch.brow)*ch.brow*.9;
  g_.beginPath();g_.moveTo(ix2,iy2+th*.4);g_.bezierCurveTo(sg*70,iy2-th*1.2-6,sg*110,by-th-4+inn*6,oxx,oyy);g_.bezierCurveTo(sg*110,by+th*.2+inn*6,sg*70,iy2+th,ix2,iy2+th*.4);g_.fill()}
 // ---- miệng
 const my=152+jaw*.55,wd=56*(1+(P.mw||0)*.35),mo=(P.talk?(.15+.6*Math.abs(Math.sin(t*10)*Math.sin(t*3.7+1)))*.8:(P.mo||0));
 const cL=my-(P.sL||0)*24,cR=my-(P.sR||0)*24,up=my-8-(P.mo||0)*4,lo=my+9+mo*58;
 if(mo>.06){g_.fillStyle='#3a100c';g_.beginPath();g_.moveTo(-wd,cL);g_.quadraticCurveTo(0,up,wd,cR);g_.quadraticCurveTo(0,lo,-wd,cL);g_.fill();
  g_.save();g_.beginPath();g_.moveTo(-wd,cL);g_.quadraticCurveTo(0,up,wd,cR);g_.quadraticCurveTo(0,lo,-wd,cL);g_.clip();g_.fillStyle='#efe6d6';g_.fillRect(-wd,up-4,2*wd,18+mo*8);g_.fillStyle='#a8483c';g_.beginPath();g_.ellipse(0,lo-6,wd*.55,14+mo*10,0,0,7);g_.fill();g_.restore()}
 g_.strokeStyle='rgba(110,40,32,.95)';g_.lineWidth=5.5;g_.lineCap='round';g_.beginPath();g_.moveTo(-wd,cL);g_.quadraticCurveTo(0,up-2,wd,cR);g_.stroke();
 g_.beginPath();g_.moveTo(-wd,cL);g_.quadraticCurveTo(0,lo,wd,cR);g_.strokeStyle=mo>.06?'rgba(110,40,32,.9)':'rgba(150,70,56,.55)';g_.lineWidth=mo>.06?4:6;g_.stroke();
 // ---- râu
 g_.fillStyle=ch.hair;const bt=ch.beard;
 if(ch.must){g_.beginPath();g_.moveTo(-60,my-16);g_.quadraticCurveTo(-30,my-34,0,my-20);g_.quadraticCurveTo(30,my-34,60,my-16);g_.quadraticCurveTo(30,my-14,0,my-12);g_.quadraticCurveTo(-30,my-14,-60,my-16);g_.fill()}
 if(bt==='goatee'){g_.beginPath();g_.moveTo(-26,my+22+mo*40);g_.quadraticCurveTo(0,my+36+mo*40,26,my+22+mo*40);g_.quadraticCurveTo(10,my+190,0,my+300);g_.quadraticCurveTo(-10,my+190,-26,my+22+mo*40);g_.fill()}
 if(bt==='short'||bt==='full'||bt==='long'){const L=bt==='short'?40:bt==='full'?70:330;g_.beginPath();g_.moveTo(-170,0);g_.quadraticCurveTo(-190,my+60,-110,my+L*.7+jaw);g_.quadraticCurveTo(0,my+L+60+jaw,110,my+L*.7+jaw);g_.quadraticCurveTo(190,my+60,170,0);g_.quadraticCurveTo(150,my-5,wd+10,my+4);g_.quadraticCurveTo(0,my-24,-wd-10,my+4);g_.quadraticCurveTo(-150,my-5,-170,0);g_.closePath();
  g_.globalAlpha=.97;g_.fill();g_.globalAlpha=1;
  if(mo>.06){g_.fillStyle='#3a100c';g_.beginPath();g_.moveTo(-wd+8,cL);g_.quadraticCurveTo(0,up,wd-8,cR);g_.quadraticCurveTo(0,lo-4,-wd+8,cL);g_.fill()}}
 // ---- tóc + mũ
 g_.fillStyle=ch.hair;g_.beginPath();g_.moveTo(-196,-30);g_.bezierCurveTo(-210,-170,-120,-250,0,-252);g_.bezierCurveTo(120,-250,210,-170,196,-30);g_.quadraticCurveTo(170,-150,100,-170);g_.quadraticCurveTo(0,-190,-100,-170);g_.quadraticCurveTo(-170,-150,-196,-30);g_.fill();
 const hc=ch.hatC;
 if(ch.hat==='lunjin'){g_.fillStyle=hc;g_.beginPath();g_.moveTo(-150,-168);g_.quadraticCurveTo(-170,-330,-90,-400);g_.quadraticCurveTo(0,-430,90,-400);g_.quadraticCurveTo(170,-330,150,-168);g_.quadraticCurveTo(0,-196,-150,-168);g_.fill();g_.strokeStyle='rgba(0,0,0,.25)';g_.lineWidth=4;for(let i=-2;i<=2;i++){g_.beginPath();g_.moveTo(i*40,-190);g_.quadraticCurveTo(i*42,-300,i*30,-410);g_.stroke()}g_.strokeStyle=ch.trim;g_.lineWidth=12;g_.beginPath();g_.moveTo(-150,-170);g_.quadraticCurveTo(0,-198,150,-170);g_.stroke()}
 else if(ch.hat==='guan'){g_.fillStyle=hc;g_.beginPath();g_.ellipse(0,-262,62,70,0,0,7);g_.fill();g_.fillStyle='#d8b040';g_.fillRect(-76,-228,152,22);g_.fillRect(-90,-262,180,9);g_.strokeStyle='#d8b040';g_.lineWidth=9;g_.beginPath();g_.moveTo(-100,-262);g_.lineTo(100,-262);g_.stroke();g_.fillStyle=hc;g_.fillRect(-150,-196,300,26)}
 else if(ch.hat==='cap'){g_.fillStyle=hc;g_.beginPath();g_.moveTo(-170,-150);g_.quadraticCurveTo(-170,-300,0,-310);g_.quadraticCurveTo(170,-300,170,-150);g_.quadraticCurveTo(0,-190,-170,-150);g_.fill();g_.fillStyle=hc;g_.fillRect(-190,-160,40,150);g_.fillRect(150,-160,40,150)}
 else if(ch.hat==='helm'){g_.fillStyle=hc;g_.beginPath();g_.moveTo(-204,-50);g_.bezierCurveTo(-214,-264,-100,-304,0,-304);g_.bezierCurveTo(100,-304,214,-264,204,-50);g_.lineTo(176,-112);g_.quadraticCurveTo(0,-176,-176,-112);g_.closePath();g_.fill();g_.fillStyle='rgba(255,255,255,.18)';g_.beginPath();g_.ellipse(-60,-230,50,24,-.4,0,7);g_.fill();g_.fillStyle='#b0262a';g_.beginPath();g_.moveTo(-14,-300);g_.bezierCurveTo(-40,-360,40,-380,14,-300);g_.closePath();g_.fill();g_.fillStyle=ch.trim;g_.fillRect(-190,-150,380,16)}
 g_.restore()}
