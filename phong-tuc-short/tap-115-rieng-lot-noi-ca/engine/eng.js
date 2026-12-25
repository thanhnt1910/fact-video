// ===== Bộ dựng Nếp Xưa: một thế giới, một bộ nhân vật, máy quay di chuyển =====
const W=1080,H=1920,OL='#3b2117';
let c,NOW=0;                       // ngữ cảnh vẽ, giờ tuyệt đối
const PI=Math.PI,sin=Math.sin,cos=Math.cos,abs=Math.abs,max=Math.max,min=Math.min;
const cl=(x,a=0,b=1)=>max(a,min(b,x)),lerp=(a,b,p)=>a+(b-a)*p,ss=p=>{p=cl(p);return p*p*(3-2*p)};
const E=(t,a,b)=>ss((t-a)/(b-a)),back=p=>{p=cl(p);const s=2.2;return 1+(s+1)*Math.pow(p-1,3)+s*Math.pow(p-1,2)};
const R=i=>{const x=sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const hx=h=>(h.length==4&&(h='#'+h[1]+h[1]+h[2]+h[2]+h[3]+h[3]),[1,3,5].map(i=>parseInt(h.substr(i,2),16)));
const mix=(a,b,p)=>{a=hx(a);b=hx(b);p=cl(p);return '#'+a.map((v,i)=>Math.round(lerp(v,b[i],p)).toString(16).padStart(2,'0')).join('')};
let LW=8;
function shp(f,fill,lw=LW,st=OL){c.beginPath();f();if(fill){c.fillStyle=fill;c.fill()}if(lw){c.lineWidth=lw;c.strokeStyle=st;c.stroke()}}
const el=(x,y,rx,ry,fill,lw=LW,rot=0,st=OL)=>shp(()=>c.ellipse(x,y,abs(rx),abs(ry),rot,0,7),fill,lw,st);
const rr=(x,y,w,h,r,fill,lw=LW,st=OL)=>shp(()=>c.roundRect(x,y,w,h,r),fill,lw,st);
const poly=(p,fill,lw=LW,st=OL)=>shp(()=>{p.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.closePath()},fill,lw,st);
function line(p,w,col){c.beginPath();p.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.lineWidth=w;c.strokeStyle=col;c.stroke()}
const limb=(p,w,col,lw=LW)=>{line(p,w+2*lw,OL);line(p,w,col)};
const at=(x,y,s,f,rot=0)=>{c.save();c.translate(x,y);if(rot)c.rotate(rot);Array.isArray(s)?c.scale(s[0],s[1]):c.scale(s,s);f();c.restore()};
function ik(ax,ay,bx,by,l1,l2,bend){let dx=bx-ax,dy=by-ay,d=Math.hypot(dx,dy)||.01;const m=(l1+l2)*.995;if(d>m){bx=ax+dx/d*m;by=ay+dy/d*m;d=m}
 const a=Math.acos(cl((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1)),b=Math.atan2(by-ay,bx-ax)+a*bend;return [[ax,ay],[ax+cos(b)*l1,ay+sin(b)*l1],[bx,by]]}

// ---------- NHÂN VẬT: một khuôn duy nhất cho mọi cảnh ----------
const CH={
 bin:{hip:-90,tor:92,neck:74,r:66,sw:28,bw:33,al:[50,48],ll:[39,37],aw:22,lw:27,skin:'#f6c99c',shirt:'#2f8fd6',sl:.55,pants:'#a5673a',pl:.55,shoe:'#e0503c',hair:'#33201a'},
 ba:{hip:-136,tor:134,neck:76,r:66,sw:34,bw:42,al:[70,64],ll:[63,61],aw:26,lw:30,skin:'#f0bf94',shirt:'#96507e',sl:1,pants:'#3a3548',pl:1,shoe:'#5b3a28',hair:'#d9d6d2'},
 ong:{hip:-150,tor:140,neck:76,r:66,sw:37,bw:42,al:[74,68],ll:[69,68],aw:27,lw:31,skin:'#e9b487',shirt:'#5c8a55',sl:1,pants:'#c9b48c',pl:.8,shoe:'#5b3a28',hair:'#f4f2ec'},
 nong:{hip:-150,tor:140,neck:74,r:64,sw:37,bw:42,al:[74,68],ll:[69,68],aw:27,lw:31,skin:'#d9a273',shirt:'#8a5a3a',sl:1,pants:'#5a4636',pl:.6,shoe:null,hair:'#2c1c16'},
 bebe:{hip:-90,tor:92,neck:74,r:66,sw:28,bw:33,al:[50,48],ll:[39,37],aw:22,lw:27,skin:'#f0bf94',shirt:'#96507e',sl:1,pants:'#3a3548',pl:1,shoe:null,hair:'#2c1c16'},
 cu:{hip:-136,tor:134,neck:76,r:66,sw:34,bw:42,al:[70,64],ll:[63,61],aw:26,lw:30,skin:'#e3ae80',shirt:'#7a5138',sl:1,pants:'#2c2830',pl:1,shoe:null,hair:'#c9c4bd'}};
function hair(k,C,front){const r=C.r,h=C.hair;
 if(!front){ if(k=='ba'||k=='cu')el(-r*.72,-r*.78,27,25,h); if(k=='bebe'){el(-r*.95,-8,19,26,h,LW,.4);el(r*.86,-r*.62,15,19,h,LW,-.5)} return}
 if(k=='bin')shp(()=>{c.moveTo(-r-3,4);c.bezierCurveTo(-r-14,-r*1.45,r*1.0,-r*1.75,r+2,-r*.18);c.quadraticCurveTo(r*.75,-r*.5,r*.62,-r*.62);c.quadraticCurveTo(r*.4,-r*.32,r*.16,-r*.56);c.quadraticCurveTo(-r*.1,-r*.26,-r*.34,-r*.56);c.quadraticCurveTo(-r*.6,-r*.2,-r*.72,4);c.closePath()},h),line([[-4,-r*1.2],[-14,-r*1.52],[8,-r*1.42]],9,OL);
 else if(k=='nong')shp(()=>{c.moveTo(-r-2,6);c.bezierCurveTo(-r-10,-r*1.3,r*1.05,-r*1.5,r+1,-r*.2);c.quadraticCurveTo(0,-r*.75,-r*.7,0);c.closePath()},h);
 else if(k=='ong')shp(()=>{c.moveTo(-r-4,14);c.bezierCurveTo(-r-16,-r*1.25,-r*.1,-r*1.5,r*.35,-r*1.05);c.quadraticCurveTo(-r*.1,-r*.82,-r*.42,-r*.55);c.quadraticCurveTo(-r*.7,-r*.2,-r*.68,16);c.closePath()},h);
 else shp(()=>{c.moveTo(-r-3,16);c.bezierCurveTo(-r-14,-r*1.4,r*1.0,-r*1.65,r+2,-r*.05);c.quadraticCurveTo(r*.7,-r*.62,r*.22,-r*.8);c.quadraticCurveTo(-r*.55,-r*.6,-r*.72,16);c.closePath()},h)}
function face(k,C,o){const r=C.r,lx=(o.look||[0,0])[0],ly=(o.look||[0,0])[1],ex=12,ey=2;let e=o.eye||'open';
 if(e=='open'&&((NOW+C.hip*.017)%3.1)<.12)e='shut';
 const br=(k=='ong')?'#f4f2ec':(k=='ba'||k=='cu')?'#a9a29b':OL,by=e=='wide'?-34:e=='sad'?-24:-27,bs=o.brow||0;
 for(const s of[-1,1]){const x=ex+s*23,y=ey;
  if(e=='wide'){el(x,y-2,17,20,'#fff',5);el(x+lx*7,y-2+ly*8,8,9,'#2a1712',0);el(x+lx*7+3,y-6+ly*8,2.6,2.6,'#fff',0)}
  else if(e=='happy')shp(()=>c.arc(x,y+6,12,PI*1.1,PI*1.9),null,7);
  else if(e=='shut')shp(()=>c.arc(x,y-4,12,PI*.12,PI*.88),null,6);
  else{el(x+lx*6,y+ly*6,8.5,12,'#2a1712',0);el(x+lx*6+3,y+ly*6-4,3,3.4,'#fff',0)}
  const sl=(e=='sad'?-1:0)+bs;c.save();c.translate(x,by);c.rotate(-s*sl*.35);if(k=='ong')line([[-13,3],[0,-3],[13,3]],15,OL);line([[-12,3],[0,-3],[12,3]],k=='ong'?8:6,br);c.restore()}
 c.globalAlpha=.55;el(ex-39,24,12,8,'#ee7f6c',0);el(ex+40,24,10,8,'#ee7f6c',0);c.globalAlpha=1;
 if(k=='ba'||k=='cu'||k=='ong'){c.globalAlpha=.45;line([[ex-44,8],[ex-51,4]],4,OL);line([[ex-43,14],[ex-51,14]],4,OL);c.globalAlpha=1}
 if(k=='ong'){shp(()=>{c.moveTo(-26,34);c.quadraticCurveTo(-20,r+42,16,r+44);c.quadraticCurveTo(54,r+36,52,30);c.quadraticCurveTo(38,20,14,24);c.quadraticCurveTo(-10,20,-26,34);c.closePath()},C.hair)}
 let m=o.mouth||'smile',mx=ex+2,my=k=='ong'?38:30;
 if(m=='talk'){const v=TALK();if(v<.16)m='smile';else{shp(()=>c.ellipse(mx,my+3,13+v*4,4+v*15,0,0,7),'#8c2a2a',6);return}}
 if(m=='smile')shp(()=>c.arc(mx,my-8,15,PI*.15,PI*.85),null,6);
 else if(m=='big')shp(()=>{c.moveTo(mx-20,my-6);c.quadraticCurveTo(mx,my-1,mx+20,my-6);c.quadraticCurveTo(mx+16,my+24,mx,my+24);c.quadraticCurveTo(mx-16,my+24,mx-20,my-6);c.closePath()},'#8c2a2a',6),el(mx,my+16,8,5,'#ee7f6c',0);
 else if(m=='shout'){const v=.75+.25*sin(NOW*22);el(mx,my+8,19,22*v,'#8c2a2a',6);el(mx,my+8+12*v,10,6,'#ee7f6c',0)}
 else if(m=='o')el(mx,my+3,9,11,'#8c2a2a',6);
 else if(m=='sad')shp(()=>c.arc(mx,my+14,15,PI*1.17,PI*1.83),null,6);
 else if(m=='flat')line([[mx-12,my+2],[mx+12,my-1]],6,OL);
 if(o.sweat){const q=(NOW*1.1)%1;at(-r*.55,-r*.35+q*34,1-q*.5,()=>shp(()=>{c.moveTo(0,-14);c.quadraticCurveTo(12,5,0,10);c.quadraticCurveTo(-12,5,0,-14)},'#9fdcf7',4))}}
// o: x,y,s,f(hướng 1/-1), lean, crouch, hb/hf (tay sau/trước, toạ độ từ bàn chân, +x là phía trước), lb/lf (chân), tilt, eye, mouth, look, hold/holdB (vẽ đồ tại tay), over
function man(k,o){const C=CH[k],s=o.s||1,f=o.f||1;c.save();c.translate(o.x,o.y);
 if(!o.nosh){c.globalAlpha=.2;el(6*f,2,(C.bw+34)*s,13*s,'#2a1208',0);c.globalAlpha=1}
 c.translate(0,-(o.up||0));c.scale(s*f,s);if(o.rot)c.rotate(o.rot);
 const br=sin(NOW*2.4+C.hip)*1.6,hp=C.hip*(1-(o.crouch||0))+(o.bob||0),le=o.lean||0,hX=o.hx||0,sx=hX+sin(le)*C.tor,sy=hp-cos(le)*C.tor+br;
 const lb=o.lb||[-19,0],lf=o.lf||[19,0],hb=o.hb||[-C.sw-16+sin(NOW*1.7)*2,hp+4],hf=o.hf||[C.sw+16+sin(NOW*1.7+1)*2,hp+4];
 const leg=(a,ox)=>{const p=ik(hX+ox,hp-4,a[0],a[1]-13,C.ll[0],C.ll[1],-1);limb(p,C.lw,C.pl<1?C.skin:C.pants);if(C.pl<1){const q=[p[0],p[1]];if(C.pl>.6)q.push([lerp(p[1][0],p[2][0],.5),lerp(p[1][1],p[2][1],.5)]);limb(q,C.lw+4,C.pants);}
  el(a[0]+9,a[1]-9,24,12,C.shoe||C.skin)};
 const arm=(h,ox,fn,bend)=>{if(h[1]<sy+16&&!o.tay)bend=ox>0?1:-1;const p=ik(sx+ox,sy+20,h[0],h[1],C.al[0],C.al[1],bend);limb(p,C.aw-3,C.skin);
  if(C.sl>=1)limb([p[0],p[1],[lerp(p[1][0],p[2][0],.72),lerp(p[1][1],p[2][1],.72)]],C.aw,C.shirt);else limb([p[0],[lerp(p[0][0],p[1][0],.8),lerp(p[0][1],p[1][1],.8)]],C.aw+3,C.shirt);
  const hh=p[2];if(fn)at(hh[0],hh[1],1,()=>fn(Math.atan2(p[2][1]-p[1][1],p[2][0]-p[1][0])));el(hh[0],hh[1],14,14,C.skin)};
 if(!o.armsFront)arm(hb,-C.sw+6,o.holdB,o.bb||1);
 leg(lb,-13);leg(lf,13);
 // thân
 c.save();c.translate(hX,hp);c.rotate(le);const T=C.tor+0-br;
 shp(()=>{c.moveTo(-C.bw,12);c.quadraticCurveTo(-C.bw-2,-T*.5,-C.sw,-T);c.quadraticCurveTo(0,-T-16,C.sw,-T);c.quadraticCurveTo(C.bw+2,-T*.5,C.bw,12);c.quadraticCurveTo(0,22,-C.bw,12);c.closePath()},C.shirt);
 if(k=='bin'){c.save();c.clip();c.fillStyle='#fff';c.fillRect(-60,-T*.62,120,13);c.fillRect(-60,-T*.36,120,13);c.restore()}
 else{line([[8,-T+2],[8,12]],4,OL);for(let i=0;i<4;i++)el(14,-T*.8+i*T*.22,3.6,3.6,'#f7dfae',2);if(k=='ong')rr(18,-T*.66,20,20,3,null,4);
  if(k=='ba'){shp(()=>{c.moveTo(-C.sw-2,-T-4);c.quadraticCurveTo(0,-T+22,C.sw+2,-T-4);c.lineTo(C.sw+4,-T+14);c.quadraticCurveTo(4,-T+44,-C.sw-4,-T+14);c.closePath()},'#fbf6ea',6);c.save();c.clip();for(let i=-5;i<6;i++){line([[i*13,-T-12],[i*13,-T+46]],4,'#4a4650')}line([[-50,-T+8],[0,-T+22],[50,-T+8]],4,'#4a4650');c.restore()}}
 c.restore();
 // đầu
 const nx=sx+sin(le*.6)*C.neck,ny=sy-cos(le*.6)*C.neck;line([[sx,sy+4],[sx+(nx-sx)*.5,sy+(ny-sy)*.5]],36,OL);line([[sx,sy+6],[sx+(nx-sx)*.5,sy+(ny-sy)*.5]],22,C.skin);
 c.save();c.translate(nx,ny);c.rotate((o.tilt||0)+le*.35);hair(k,C,0);el(-C.r+6,8,13,15,C.skin);el(0,0,C.r,C.r*.97,C.skin);el(-C.r*.62,10,11,14,C.skin,5);face(k,C,o);hair(k,C,1);if(o.hat)non(0,-C.r*.62,1.25);c.restore();
 if(o.mid)o.mid();if(o.armsFront)arm(hb,-C.sw+6,o.holdB,o.bb||1);
 arm(hf,C.sw-6,o.hold,o.bf||1);if(o.over)o.over(hb,hf);c.restore()}
// bước chân không trượt: thân đi v px/giây, bàn chân trụ đứng yên trên đất
function gait(o,v,fr=2.1){const A=abs(v)/(4*fr)/(o.s||1),st=u=>{u=((u%1)+1)%1;return u<.5?[A*(1-4*u),0]:[A*(-1+4*(u-.5)),-26*sin((u-.5)*2*PI)]},u=NOW*fr;
 const a=st(u),b=st(u+.5);o.lb=[a[0]-6,a[1]];o.lf=[b[0]+6,b[1]];o.bob=-abs(sin(u*2*PI))*6;const C=CH[o.k||'ba'];
 if(!o.hb)o.hb=[-C.sw-4-a[0]*.9,C.hip+2];if(!o.hf)o.hf=[C.sw+4-b[0]*.9,C.hip+2];return o}
// đi từ x0 đến x1 trong [t0,t1]
function go(k,o,t,t0,t1,x0,x1){const p=cl((t-t0)/(t1-t0));o.k=k;o.x=lerp(x0,x1,p);if(p>0&&p<1){o.f=o.f||(x1>x0?1:-1);gait(o,(x1-x0)/(t1-t0),min(3.4,max(1.7,abs(x1-x0)/(t1-t0)/150)))}return o}

// ---------- ĐỒ VẬT ----------
function non(x,y,s){at(x,y,s,()=>{shp(()=>{c.moveTo(-86,12);c.quadraticCurveTo(-20,-34,0,-66);c.quadraticCurveTo(20,-34,86,12);c.quadraticCurveTo(0,30,-86,12);c.closePath()},'#f0d796',6);for(const q of[.3,.55,.8])shp(()=>{c.moveTo(-86*q,-66+78*q);c.quadraticCurveTo(0,-60+92*q,86*q,-66+78*q)},null,3,'#b98f45')})}
function thung(x,y,s=1,full=1){at(x,y,s,()=>{poly([[-78,-62],[78,-62],[58,0],[-58,0]],'#c98f45');for(let i=0;i<3;i++)line([[-72+i*6,-44+i*15],[72-i*6,-44+i*15]],4,'#8f5d26');for(let i=-3;i<4;i++)line([[i*21,-58],[i*16,-4]],3,'#8f5d26');
 if(full>0)shp(()=>{c.moveTo(-72,-62);c.quadraticCurveTo(0,-62-90*full,72,-62);c.closePath()},'#f3bf3a'),grain(-46,-64-34*full,92,30*full,14);el(0,-62,80,13,full>0?'rgba(0,0,0,0)':'#7a4a1e',7)})}
function grain(x,y,w,h,n){for(let i=0;i<n;i++)el(x+R(i*3.1+n)*w,y+R(i*7.7+n)*h,5,2.4,i%2?'#d2942a':'#ffe08a',0,R(i)*3)}
function cao(len=250,a=0){c.save();c.rotate(a);limb([[0,-90],[0,len]],8,'#b77c42',5);rr(-52,len-6,104,20,5,'#a5682f',6);for(let i=0;i<6;i++)limb([[-43+i*17,len+16],[-43+i*17,len+30]],3,'#a5682f',4);c.restore()}
function bao(x,y,s=1,rot=0,full=1){at(x,y,s,()=>{shp(()=>{c.moveTo(-50,0);c.bezierCurveTo(-78,-50,-60,-116,-24,-134);c.lineTo(24,-134);c.bezierCurveTo(60,-116,78,-50,50,0);c.closePath()},'#e2c797');line([[-24,-134],[-40,-160],[0,-150],[38,-162],[24,-134]],9,OL);line([[-28,-128],[28,-128]],9,'#a4402e');at(0,-60,1,()=>{el(0,0,24,28,'#f3bf3a',4);grain(-14,-14,28,28,6)})},rot)}
function ga(x,y,s,f,t,peck=0){at(x,y,[s*f,s],()=>{const b=sin(t*9)*2,h=peck?E(sin(t*5),0,.8)*34:0;c.globalAlpha=.18;el(0,2,46,8,'#2a1208',0);c.globalAlpha=1;for(const q of[-10,12])limb([[q,-26],[q+sin(t*10+q)*6,-2]],4,'#e8a33a',3);
 shp(()=>{c.moveTo(-58,-88);c.quadraticCurveTo(-34,-62,-10,-70);c.lineTo(20,-84+h*.3);c.quadraticCurveTo(48,-40,8,-22);c.quadraticCurveTo(-42,-16,-58,-88);c.closePath()},'#b8532c',7);el(-8,-48+b*.4,22,14,'#8f3a1e',4,.2);
 el(30,-90+h+b*.3,18,17,'#c8653a',6);el(24,-109+h,7,8,'#e23a2e',4);el(34,-110+h,6,7,'#e23a2e',4);poly([[46,-94+h],[62,-87+h],[46,-82+h]],'#f2b233',5);el(35,-93+h,3.4,3.8,'#2a1712',0)})}
function gacon(x,y,s,f,t){at(x,y-abs(sin(t*9+x))*7,[s*f,s],()=>{limb([[-4,-6],[-4,0]],3,'#e8a33a',2);limb([[6,-6],[6,0]],3,'#e8a33a',2);el(0,-18,18,15,'#ffd84a',5);el(14,-31,11,11,'#ffd84a',5);poly([[23,-32],[32,-28],[23,-25]],'#f2902f',3);el(17,-33,2.4,2.6,'#2a1712',0)})}
// kiến: đầu quay theo +x
function kien(x,y,s,rot,t,egg=1,o={}){at(x,y,s,()=>{const g=t*16;for(let i=0;i<3;i++)for(const d of[-1,1]){const q=sin(g+i*2.1+(d>0?PI:0))*6,bx=-4+i*9;line([[bx,d*5],[bx+(i-1)*8+q*.4,d*19],[bx+(i-1)*15+q,d*30]],4.2,'#1d120f')}
 el(-27,0,20,14,'#33221d',4,0,'#120a08');el(-30,-4,9,4,'#6b4b40',0);el(0,0,11,9,'#33221d',4,0,'#120a08');el(20,0,14,13,'#33221d',4,0,'#120a08');
 const an=sin(t*(o.an||7))*.22;for(const d of[-1,1])line([[28,d*7],[38,d*(17+an*22)],[52,d*(14+an*42)]],3.4,'#1d120f');
 for(const d of[-1,1]){el(24,d*6,5,5,'#fff',0);el(25.5,d*6,2.5,2.8,'#120a08',0)}
 if(egg)trung(46,0,1)},rot)}
const trung=(x,y,s)=>{el(x,y,15*s,10*s,'#fffaf0',3.5*s,0,'#8d7b67');el(x-4*s,y-3*s,5*s,2.6*s,'#ffffff',0)};
const gao=(x,y,s,r=0)=>{at(x,y,s,()=>{shp(()=>{c.moveTo(-17,3);c.quadraticCurveTo(-8,-9,14,-7);c.quadraticCurveTo(22,-2,14,6);c.quadraticCurveTo(-4,11,-17,3)},'#fdf3dc',3.5,'#8d7b67')},r)};
// đường kiến: đa đoạn
function along(P,d){for(let i=1;i<P.length;i++){const L=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]);if(d<=L){const q=d/L;return[lerp(P[i-1][0],P[i][0],q),lerp(P[i-1][1],P[i][1],q),Math.atan2(P[i][1]-P[i-1][1],P[i][0]-P[i-1][0])]}d-=L}return null}
const plen=P=>P.slice(1).reduce((s,q,i)=>s+Math.hypot(q[0]-P[i][0],q[1]-P[i][1]),0);
function dan(P,gap,sp,s,t,egg=1){const L=plen(P);for(let d=(t*sp)%gap;d<L;d+=gap){const q=along(P,d);if(q)kien(q[0],q[1]+sin(d*.5)*1.5,s,q[2],t+d*.13,egg)}}

// ---------- THẾ GIỚI: sân nhà bà ----------
const ANT=[[716,1548],[700,1400],[668,1215],[632,1150],[598,1092],[566,1060],[560,360]];
const CAU=[[1890,975,1],[2130,985,.86]];
function may(x,y,s,col='#fff',lw=6){at(x,y,s,()=>shp(()=>{c.moveTo(-92,20);c.bezierCurveTo(-128,20,-122,-28,-84,-24);c.bezierCurveTo(-78,-66,-20,-72,-6,-42);c.bezierCurveTo(18,-72,74,-56,70,-20);c.bezierCurveTo(112,-26,116,20,82,20);c.closePath()},col,lw))}
function caucay(x,y,s,w){at(x,y,s,()=>{const n=14,q=[];for(let i=0;i<=n;i++){const u=i/n;q.push([w*120*u*u+sin(NOW*1.6+x)*6*u*u,-u*720])}limb(q,26,'#a99672',7);for(let i=1;i<n;i++)line([[q[i][0]-13,q[i][1]],[q[i][0]+13,q[i][1]-3]],4,'#76634a');
 const[tx,ty]=q[n];for(let i=0;i<7;i++){const b=-PI*.02-PI*.96*i/6,fl=sin(NOW*3+i)*.05*(1+3*w),a=b+w*.55*(i<3?.7:1)+fl;c.save();c.translate(tx,ty);c.rotate(a);shp(()=>{c.moveTo(0,-8);c.quadraticCurveTo(130,-64,250,30);c.quadraticCurveTo(120,8,0,12);c.closePath()},i%2?'#4f9a3e':'#62b14a',6);for(let j=1;j<6;j++)line([[j*38,-26+j*5],[j*38+16,2+j*5]],3,'#2f6a2a');c.restore()}
 for(let i=0;i<5;i++)el(tx-26+i*13,ty+20+(i%2)*13,10,13,'#f0932f',5)})}
function tre(x0,x1,y,h,w,dk){for(let i=0,x=x0;x<x1;i++,x+=46){const hh=h*(.8+R(i+x0)*.35),sw=w*46+sin(NOW*1.8+i*.7)*(4+w*9);line([[x,y],[x+sw*.4,y-hh*.55],[x+sw,y-hh]],15,OL);line([[x,y],[x+sw*.4,y-hh*.55],[x+sw,y-hh]],8,mix('#8fbf4a','#58793f',dk))}
 for(let l=0;l<3;l++)for(let i=0,x=x0;x<x1;i++,x+=34){const q=R(i*3.3+l*17),yy=y-h*(.22+l*.3)-q*50,sw=w*(16+l*18)+sin(NOW*2+i+l)*(3+w*8);c.save();c.translate(x+sw+R(i+l)*20,yy);c.rotate(.5+q*2.1+w*.3);shp(()=>{c.moveTo(0,-15);c.quadraticCurveTo(46,-14,78,0);c.quadraticCurveTo(46,16,0,13);c.closePath()},mix(['#3f8f3a','#55a844','#79c455'][(i+l)%3],'#2f5a3a',dk*.8),4,mix('#2c5e26','#1f3a26',dk));c.restore()}}
function troi(o){const k=o.storm||0;const g=c.createLinearGradient(0,-300,0,980);g.addColorStop(0,mix('#4fb4ea','#46505f',k));g.addColorStop(1,mix('#d5f1fb','#93a0a6',k));c.fillStyle=g;c.fillRect(-1500,-1600,5500,2700);
 if(k<.9){const sx=o.sx||1330,sy=o.sy||130;c.globalAlpha=1-k;for(let i=0;i<12;i++){c.save();c.translate(sx,sy);c.rotate(i*PI/6+NOW*.25);poly([[92,-14],[132+sin(NOW*5+i)*10,0],[92,14]],'#ffc93c',5);c.restore()}el(sx,sy,76,76,'#ffdc52',7);c.globalAlpha=1}
 const sp=6+(o.wind||0)*50;for(let i=0;i<6;i++)may(((i*560+NOW*sp+90)%3300)-500,60+R(i+4)*330,.75+R(i)*.6,mix('#ffffff','#7a8590',k))}
function mayden(x,y,s=1){for(let i=0;i<7;i++)may(x+[-330,-190,-40,120,290,-110,170][i]*s,y+[30,-40,-80,-50,30,50,60][i]*s+sin(NOW*1.3+i)*5,s*[1.5,1.8,2.1,1.9,1.5,1.9,1.8][i],i<5?'#4d5663':'#626d7a')}
function dong(o){const k=o.storm||0,m=(a,b)=>mix(a,b,k);shp(()=>{c.moveTo(-1500,880);for(let x=-1500;x<4000;x+=300)c.quadraticCurveTo(x+150,700+R(x)*70,x+300,850);c.lineTo(4000,1000);c.lineTo(-1500,1000);c.closePath()},m('#8fcf9a','#627c72'),5,m('#5e9f6c','#4a6158'));
 for(let i=0;i<4;i++){c.fillStyle=m(['#b9df6b','#a5d35c','#c9e47a','#97c953'][i],'#6d8456');c.fillRect(-1500,850+i*34,5500,36);line([[-1500,850+i*34],[4000,850+i*34]],4,m('#6fa03c','#4d6440'))}}
function nha(o){const k=o.storm||0,m=(a,b='#4a4048')=>mix(a,b,k*.38);
 c.fillStyle=m('#e9c98f');c.fillRect(-900,250,1480,760);for(let i=0;i<46;i++)line([[-860+R(i)*1380,330+R(i+50)*640],[-820+R(i)*1380,330+R(i+50)*640]],5,m('#d3ac6c'));
 for(const x of[-560,0,560-1120+20])0;
 // cửa bàn, cửa sổ
 rr(120,500,300,500,6,m('#7a4526'));c.fillStyle=m('#3c2219');c.fillRect(146,526,248,474);bao(210,1000,1.0);if((o.trong||0)>0)bao(330,1002,.95),thung(270,1004,.9,1);
 rr(-330,560,280,250,6,m('#7a4526'));c.fillStyle=m('#3c2219');c.fillRect(-306,584,232,202);for(let i=0;i<5;i++)limb([[-282+i*46,584],[-282+i*46,786]],10,m('#a5683a'),4);
 // tỏi, ngô, nón treo
 for(let i=0;i<4;i++)at(470,520+i*30,1,()=>el(i%2?9:-9,0,15,17,m('#fbf1e2'),5));line([[470,430],[470,510]],5,OL);non(40,640,.9);
 for(let i=0;i<3;i++)at(-10+i*26,440,1,()=>{el(0,20,11,30,m('#f4b32f'),5);line([[0,-24],[0,-8]],5,OL)});
 // chum nước
 // thềm
 shp(()=>{c.rect(-900,1000,1540,92)},m('#d8b48a'));c.fillStyle=m('#c79f74');for(let i=0;i<9;i++)line([[-880+i*175,1004],[-900+i*175,1088]],4,m('#b58a60'));
 shp(()=>{c.rect(-900,1092,1540,60)},m('#b5764a'));for(let i=0;i<11;i++)line([[-850+i*140,1096],[-850+i*140,1150]],4,m('#8c5532'));
 shp(()=>{c.rect(-900,1152,1590,36)},m('#c98a5c'))}
function cot(o){const m=a=>mix(a,'#4a4048',(o.storm||0)*.38);rr(532,1056,56,32,6,m('#9a9a94'));shp(()=>c.rect(538,240,44,820),m('#a0643a'));for(let i=0;i<9;i++)line([[548+R(i)*22,300+i*84],[548+R(i)*22,350+i*84]],4,m('#7a4526'))}
function mai(o){const m=a=>mix(a,'#4a4048',(o.storm||0)*.4);shp(()=>{c.moveTo(-900,-420);c.lineTo(420,-420);c.lineTo(730,300);c.lineTo(-900,300);c.closePath()},m('#c8603a'));
 c.save();c.clip();for(let r=0;r<10;r++)for(let i=0;i<30;i++)shp(()=>c.arc(-880+i*62+(r%2)*31,-420+r*76,33,0,PI),m(r%2?'#d06a40':'#bd5733'),4,m('#7c3320'));c.restore();rr(-900,290,1640,30,6,m('#7a4526'))}
function san(o){const k=o.storm||0,m=(a,b='#6b5f66')=>mix(a,b,k*.45);c.fillStyle=m('#dd9a6c');c.fillRect(-1500,985,5500,575);
 let y=985,h=26,r=0;while(y<1560){line([[-1500,y],[4000,y]],4,m('#c27e52'));const w=70+(y-985)*.16;for(let x=-1500+(r%2)*w/2;x<4000;x+=w)line([[x,y],[x-3,y+h]],3.5,m('#c98659'));y+=h;h*=1.12;r++}
 c.save();c.globalAlpha=.9;line([[640,988],[4000,988]],8,OL);c.restore();
 if(o.puddle)for(const q of[[960,1300,150],[1400,1190,120],[1240,1450,190],[820,1460,110],[1720,1360,170]]){c.globalAlpha=o.puddle;el(q[0],q[1],q[2],q[2]*.17,mix('#a5dcf2','#8b9fb0',k),5,0,'#5d8296');c.globalAlpha=.7*o.puddle;el(q[0]-q[2]*.3,q[1]-5,q[2]*.3,4,'#fff',0);c.globalAlpha=1}}
// thóc phơi: q lượng còn lại, cx tâm dồn
function thoc(o){const q=o.thoc==null?1:o.thoc;if(q<=.02)return;const cx=1310,cy=1300,w=lerp(120,470,q),h=lerp(46,175,q),up=(1-q)*70*(q>.08?1:0),wet=o.wet||0,col=mix('#f3bf3a','#a8842f',wet);
 shp(()=>{c.moveTo(cx-w,cy+6);c.bezierCurveTo(cx-w*.95,cy-h-up,cx-w*.3,cy-h-up*1.3,cx,cy-h-up*1.5);c.bezierCurveTo(cx+w*.4,cy-h-up*1.3,cx+w*.95,cy-h-up,cx+w,cy);c.bezierCurveTo(cx+w*.9,cy+h,cx+w*.4,cy+h,cx,cy+h);c.bezierCurveTo(cx-w*.6,cy+h,cx-w*.95,cy+h*.8,cx-w,cy+6);c.closePath()},col);
 c.save();c.clip();for(let i=-6;i<7;i++)shp(()=>{for(let x=-w;x<=w;x+=40)c.lineTo(cx+x,cy+i*30+sin(x*.03+i)*6)},null,4,mix('#dba02c','#86661f',wet));
 for(let i=0;i<260*q+40;i++){const a=R(i*1.7)*2-1,b=R(i*2.9)*2-1;el(cx+a*w*.95,cy+b*(h+up*.4)-up*.4,7,3.2,mix(i%3?'#ffe38f':'#c98a22',i%3?'#c5a95a':'#6e531a',wet),0,R(i)*3)}c.restore();
 if(o.mam)for(let i=0;i<46;i++){const a=R(i*5.1)*1.8-.9,b=R(i*3.7)*1.6-.8,g=E(o.mam,R(i)*.5,R(i)*.5+.5);if(g>0)at(cx+a*w*.9,cy+b*h*.85,g*1.25,()=>{line([[0,0],[2,-34]],11,OL);line([[0,0],[2,-34]],5,'#7ed957');for(const d of[-1,1])shp(()=>{c.moveTo(2,-32);c.quadraticCurveTo(d*20,-58,d*30,-38);c.quadraticCurveTo(d*16,-28,2,-32)},'#7ed957',4)})}}
const NEST=[[640,1745,120,56],[880,1860,130,60],[575,1985,135,62],[850,2120,140,64],[650,2270,150,66]];
const TUN=[[[716,1562],[700,1650],[640,1745]],[[640,1745],[780,1790],[880,1860]],[[640,1745],[570,1860],[575,1985]],[[880,1860],[900,1990],[850,2120]],[[575,1985],[590,2140],[650,2270]]];
function dat(o){const k=o.storm||0;c.fillStyle='#a4603c';c.fillRect(-1500,1560,5500,1700);c.fillStyle='#8f4f31';shp(()=>{c.moveTo(-1500,1790);for(let x=-1500;x<4000;x+=200)c.quadraticCurveTo(x+100,1760+R(x)*70,x+200,1795);c.lineTo(4000,3300);c.lineTo(-1500,3300);c.closePath()},'#8f4f31',0);c.fillStyle='#77402a';shp(()=>{c.moveTo(-1500,2150);for(let x=-1500;x<4000;x+=240)c.quadraticCurveTo(x+120,2110+R(x+9)*80,x+240,2150);c.lineTo(4000,3300);c.lineTo(-1500,3300);c.closePath()},'#77402a',0);
 for(let i=0;i<90;i++){const x=-1300+R(i*2.3)*5000,y=1620+R(i*4.1)*1100;if(x>420&&x<1060&&y<2400)continue;el(x,y,10+R(i)*17,8+R(i+3)*10,['#c9b8a0','#a99a88','#c98a5c'][i%3],5,R(i))}
 if(o.am){c.globalAlpha=.35*o.am;c.fillStyle='#2c4a66';c.fillRect(-1500,1560,5500,1900);c.globalAlpha=1}
 const TC='#64402c';if(o.hang){for(const p of TUN)line(p,58,OL);for(const n of NEST)el(n[0],n[1],n[2],n[3],TC,12);for(const p of TUN)line(p,42,TC);}
 if(o.ngap){const lv=lerp(2350,o.ngapY||1760,o.ngap);c.save();c.beginPath();for(const n of NEST){c.moveTo(n[0]+n[2]-4,n[1]);c.ellipse(n[0],n[1],n[2]-4,n[3]-4,0,0,2*PI);c.closePath()}c.clip();c.fillStyle='#5cb8e6';c.globalAlpha=.88;c.beginPath();c.moveTo(300,2500);for(let x=300;x<1150;x+=30)c.lineTo(x,lv+sin(x*.05+NOW*5)*7);c.lineTo(1150,2500);c.fill();c.restore();
  c.globalAlpha=.88;c.setLineDash([26,20]);c.lineDashOffset=-NOW*160;for(const p of TUN)line(p,18,'#8fd6f5');c.setLineDash([]);c.globalAlpha=1}
 NEST.forEach((n,j)=>{const cnt=o.trungdat==null?5:o.trungdat;const wet=o.ngap&&lerp(2350,o.ngapY||1760,o.ngap)<n[1];for(let i=0;i<cnt;i++)trung(n[0]-46+(i%3)*40+(i>2?20:0),n[1]+n[3]*.45-(i>2?22:0)+(wet?sin(NOW*4+i)*6-20:0),1.25)});
 if(o.hang)el(716,1556,44,14,'#2a140d',7);
 for(let x=-1500,i=0;x<4000;x+=34,i++){if(o.hang&&abs(x-705)<50)continue;const h=16+R(i)*22;poly([[x,1572],[x+8+sin(NOW*2+i)*2*(1+(o.wind||0)*4),1560-h],[x+20,1572]],mix('#6cc04a','#4a7a44',k*.6),5)}o.hang||line([[660,1572],[780,1572]],8,OL);line([[-1500,1572],[672,1572]],8,OL);line([[760,1572],[4000,1572]],8,OL)}
function mua(o){const q=o.rain||0;if(!q)return;c.save();if(!o.phang){c.beginPath();c.rect(-1500,-1600,5500,3160);c.rect(-900,318,1545,790);c.clip('evenodd')}c.setTransform(1,0,0,1,0,0);const[a,b,w,h]=VP;c.lineWidth=6;c.strokeStyle='rgba(214,238,250,.85)';c.lineCap='round';c.beginPath();for(let i=0;i<130*q;i++){const sp=2300+R(i)*900,x=((R(i*3.3)*1500-(NOW*sp*.18))%1500+1500)%1500-200,y=(R(i*7.1)*2100+NOW*sp)%2100-100;if(x<a||x>a+w||y<b-90||y>b+h)continue;c.moveTo(x,y);c.lineTo(x-15,y+80)}c.stroke();c.restore();
 for(let i=0;i<46*q;i++){const u=(NOW*2.6+R(i))%1,j=Math.floor(NOW*2.6+R(i)),x=660+R(i*5+j)*1500,y=1010+R(i*9+j*3)*530;c.globalAlpha=1-u;el(x,y,6+u*26,(6+u*26)*.3,null,4,0,'#e8f6fd');c.globalAlpha=1}}
let VP=[0,0,W,H];
// cảnh sân: act = [[y sâu, hàm vẽ]...]
function sanNha(o,act){troi(o);if(o.mayden)mayden(...o.mayden);dong(o);const w=o.wind||0,k=o.storm||0;tre(1180,3300,985,430,w,k);CAU.forEach(q=>caucay(q[0],q[1],q[2],w));san(o);dat(o);nha(o);
 const L=[...act];L.push([1086,()=>cot(o)]);L.push([1125,()=>thoc(o)]);if(o.kien)L.push([1087.5,()=>dan(ANT,o.gap||46,o.ksp||70,.36,NOW,1)]);
 if(o.ga!==0){const gx=o.gax||1850;if(o.rain>.3){L.push([1060,()=>ga(-60,1075,.95,1,NOW*.2)]);for(let i=0;i<3;i++)L.push([1061,()=>gacon(20+i*46,1080,.95,1,i)])}else{L.push([1500,()=>ga(gx+sin(NOW*.5)*30,1500,1,cos(NOW*.5)>0?1:-1,NOW,1)]);for(let i=0;i<3;i++)L.push([1505+i,()=>gacon(gx-150+i*58+sin(NOW*.5-.4)*30,1512+i*9,1,cos(NOW*.5-.4)>0?1:-1,NOW+i)])}}
 L.push([1010,()=>chum(705,1030,.8)]);
 L.sort((a,b)=>a[0]-b[0]).forEach(q=>q[1]());mai(o);if(w>.3)for(let i=0;i<18*w;i++){const u=(NOW*(.35+R(i)*.3)+R(i*4))%1;at(-200+u*2600,300+R(i*6)*1100+sin(u*14+i)*60,.7,()=>shp(()=>{c.moveTo(-20,0);c.quadraticCurveTo(0,-16,22,0);c.quadraticCurveTo(0,16,-20,0)},i%2?'#8fc34e':'#d9a93a',4),NOW*5+i)}mua(o)}
function chum(x,y,s){at(x,y,s,()=>{shp(()=>{c.moveTo(-42,-150);c.bezierCurveTo(-110,-110,-90,-20,-50,0);c.lineTo(50,0);c.bezierCurveTo(90,-20,110,-110,42,-150);c.closePath()},'#a4502f');el(0,-150,48,13,'#5a2a1a',7);line([[-68,-88],[0,-76],[68,-88]],5,'#7c3820');at(0,-156,1,()=>el(0,0,54,14,'#caa06a',7))})}
// ---------- máy quay ----------
function view(rect,cam,fn){const[x,y,w,h]=rect,[cx,cy,z,r]=cam;c.save();c.beginPath();c.rect(x,y,w,h);c.clip();const old=VP;VP=rect;c.translate(x+w/2,y+h/2);if(r)c.rotate(r);c.scale(z,z);c.translate(-cx,-cy);fn();c.restore();VP=old}
const FULL=[0,0,W,H],cam=(a,b,p)=>a.map((v,i)=>i==2?v*Math.pow(b[2]/v,ss(p)):lerp(v,b[i]||0,ss(p)));
// chữ nhấn
function pop(tx,t,t0,x,y,sz=120,col='#ffd23c',rot=-.04,t1=99){const p=(t-t0)/.32;if(p<=0||t>t1)return;c.save();c.translate(x,y);c.rotate(rot+sin(NOW*3)*.012);const s=back(p)*(1+.02*sin(NOW*6));c.scale(s,s);c.font=`800 ${sz}px Baloo`;c.textAlign='center';c.textBaseline='middle';const L=tx.split('\n');let mw=max(...L.map(l=>c.measureText(l).width));if(mw>880){const q=880/mw;c.scale(q,q)}
 L.forEach((l,i)=>{const yy=(i-(L.length-1)/2)*sz*.98;c.lineJoin='round';c.lineWidth=sz*.26;c.strokeStyle=OL;c.strokeText(l,0,yy+7);c.lineWidth=sz*.2;c.strokeText(l,0,yy);c.fillStyle=col;c.fillText(l,0,yy)});c.restore()}
const tich=(x,y,s,t,t0,ok=1)=>{const p=(t-t0)/.3;if(p<=0)return;at(x,y,s*back(p),()=>{el(0,0,50,50,ok?'#5cc04a':'#e2503c',9);ok?line([[-22,2],[-5,20],[25,-18]],14,'#fff'):(line([[-18,-18],[18,18]],14,'#fff'),line([[18,-18],[-18,18]],14,'#fff'))})};
let TALK=()=>0;
