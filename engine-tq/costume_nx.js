// ===== NẾP XƯA: nhân vật hoạt hình phẳng, đầu to, mặt biểu cảm (không dùng bộ vẽ Tam Quốc) =====
const NXC={
 vn_mom:{kind:'long',main:'#e0584a',trim:'#f6d27a',skin:'#f3c9a0',hair:'#2a1a14',hat:'bun'},
 vn_momLong:{kind:'long',main:'#f0b848',trim:'#d8602a',skin:'#f3c9a0',hair:'#2a1a14',hat:'long'},
 vn_grandma:{kind:'long',main:'#8a6a58',trim:'#e8c87a',skin:'#e8bd94',hair:'#e6e6e6',hat:'khanvan'},
 vn_grandpa:{kind:'long',main:'#3c5a8a',trim:'#e8c87a',skin:'#e8bd94',hair:'#e6e6e6',hat:'khandong',beard:'#eee'},
 vn_dad:{kind:'short',main:'#f4eee0',trim:'#c9b890',pants:'#4a4a5e',skin:'#efc298',hair:'#2a1a14',hat:'short'},
 vn_dadAo:{kind:'long',main:'#2a6aa8',trim:'#f0c860',skin:'#efc298',hair:'#2a1a14',hat:'khandong'},
 vn_kid:{kind:'short',main:'#e24a3a',trim:'#ffd86a',pants:'#5a3a2a',skin:'#f6cfa6',hair:'#2a1a14',hat:'chom',small:1},
 vn_girl:{kind:'short',main:'#ee8aa8',trim:'#fff0c0',pants:'#8a4a6a',skin:'#f6cfa6',hair:'#2a1a14',hat:'braid',small:1},
 vn_farmer:{kind:'short',main:'#7a5e48',trim:'#a88a68',pants:'#2a2420',skin:'#d9a070',hair:'#2a1a14',hat:'nonla'},
 vn_nam:{kind:'short',main:'#f0e8d0',trim:'#c9b890',pants:'#2a2420',skin:'#d9a070',hair:'#2a1a14',hat:'khanrang'},
 vn_cook:{kind:'long',main:'#eef0f8',trim:'#a8b4d8',skin:'#f3c9a0',hair:'#2a1a14',hat:'khanvan'},
 vn_jade:{kind:'long',main:'#f0c030',trim:'#d83a2a',skin:'#f6d6b0',hair:'#2a1a14',hat:'crown',beard:'#f2f2f2'},
 vn_trader:{kind:'long',main:'#9a7a3a',trim:'#f0c860',skin:'#e8bd94',hair:'#2a1a14',hat:'khandong'},
 vn_nhuyet:{kind:'long',main:'#86a8e0',trim:'#fff2d0',skin:'#f6d6b8',hair:'#2a1a14',hat:'long'},
 vn_scholar:{kind:'short',main:'#6a8aaa',trim:'#efe6d0',pants:'#3a3a4e',skin:'#e8bd94',hair:'#8a8a8a',hat:'short'}
};
function cfig(x,y,s,o){const c=NXC[o.cos]||NXC.vn_mom,t=o.tt||0,f=o.face||1,e=o.emo||'neutral';
 const k=(c.small?.8:1)*s*.6,talk=!!o.talk||e==='shout';
 const bob=Math.sin(t*2.4)*1.6*k+(talk?Math.abs(Math.sin(t*9))*1.2*k:0)-(o.walk?Math.abs(Math.sin(t*7))*5*k:0);
 let dy=0;if(o.jump)dy=-34*Math.max(0,Math.sin(Math.min(t*3,1)*Math.PI));
 const shake=(e==='fear')?Math.sin(t*45)*.9:0;
 g.save();g.translate(x+shake,y+dy);g.scale(f,1);if(o.lean)g.rotate(o.lean);
 g.fillStyle='rgba(60,30,10,.18)';g.beginPath();g.ellipse(0,0,34*k,6*k,0,0,7);g.fill();
 g.translate(0,bob);g.scale(k,k);
 const L=c.kind==='long';
 // chân + giày
 if(L){g.fillStyle='#f4efe4';g.fillRect(-9,-12,8,12);g.fillRect(2,-12,8,12);g.fillStyle='#3a2a20';g.fillRect(-10,-4,10,4);g.fillRect(2,-4,10,4)}
 else{g.fillStyle=c.pants||'#444';g.beginPath();g.roundRect?g.roundRect(-14,-48,12,46,4):g.rect(-14,-48,12,46);g.fill();g.beginPath();g.roundRect?g.roundRect(2,-48,12,46,4):g.rect(2,-48,12,46);g.fill();g.fillStyle='#2a2018';g.fillRect(-16,-5,15,5);g.fillRect(1,-5,15,5)}
 // thân
 g.fillStyle=c.main;g.beginPath();
 if(L){g.moveTo(-20,-102);g.quadraticCurveTo(-30,-50,-27,-8);g.lineTo(27,-8);g.quadraticCurveTo(30,-50,20,-102)}
 else{g.moveTo(-21,-102);g.lineTo(-23,-46);g.lineTo(23,-46);g.lineTo(21,-102)}
 g.closePath();g.fill();
 g.fillStyle=c.trim;if(L){g.fillRect(-1.5,-100,3,92);g.fillRect(-26,-12,52,5)}else{g.fillRect(-22,-62,44,6)}
 // cổ áo
 g.fillStyle=c.trim;g.beginPath();g.moveTo(-9,-103);g.lineTo(9,-103);g.lineTo(0,-92);g.closePath();g.fill();
 // tay (hai tay, tay phải biểu cảm)
 const ang=(e==='shock'||e==='fear')?1.2:(e==='shout'||e==='anger')?(.9+.3*Math.sin(t*14)):talk?(.55+.4*Math.sin(t*5)):(o.arm||.12);
 g.lineCap='round';g.strokeStyle=c.main;g.lineWidth=11;
 g.beginPath();g.moveTo(-19,-96);g.lineTo(-27,-60+(ang>1?-26:0));g.stroke();
 const ex=19+30*Math.sin(ang),ey=-96+34*Math.cos(ang)-(ang>.8?24:0);
 g.beginPath();g.moveTo(19,-96);g.lineTo(ex,ey);g.stroke();
 g.fillStyle=c.skin;g.beginPath();g.arc(-27,-58+(ang>1?-26:0),6,0,7);g.fill();g.beginPath();g.arc(ex,ey,6,0,7);g.fill();
 // đầu
 const hy=-128;
 g.fillStyle=c.skin;g.fillRect(-5,-106,10,10);
 // tóc sau
 g.fillStyle=c.hair;
 if(c.hat==='long'||c.hat==='braid'){g.beginPath();g.ellipse(0,hy+4,31,33,0,0,7);g.fill();g.fillRect(-31,hy,10,52);g.fillRect(21,hy,10,52)}
 g.fillStyle=c.skin;g.beginPath();g.ellipse(0,hy,27,29,0,0,7);g.fill();
 // tóc trước + mũ
 g.fillStyle=c.hair;
 const hat=c.hat;
 if(hat==='short'||hat==='chom'||hat==='nonla'||hat==='khanrang'){g.beginPath();g.ellipse(0,hy-8,28,22,0,Math.PI,0);g.fill()}
 if(hat==='bun'){g.beginPath();g.ellipse(0,hy-8,28,22,0,Math.PI,0);g.fill();g.beginPath();g.arc(-4,hy-34,12,0,7);g.fill()}
 if(hat==='long'||hat==='braid'){g.beginPath();g.ellipse(0,hy-10,28,20,0,Math.PI,0);g.fill()}
 if(hat==='chom'){g.beginPath();g.arc(0,hy-34,7,0,7);g.fill()}
 if(hat==='braid'){g.beginPath();g.arc(-30,hy+26,8,0,7);g.arc(30,hy+26,8,0,7);g.fill();g.fillStyle='#e0405a';g.fillRect(-36,hy+20,12,5);g.fillRect(24,hy+20,12,5)}
 if(hat==='khandong'){g.fillStyle='#1c1c24';g.beginPath();g.ellipse(0,hy-20,28,17,0,Math.PI,0);g.fill();g.fillRect(-28,hy-21,56,10);g.fillStyle='rgba(255,255,255,.16)';g.fillRect(-28,hy-17,56,2.5)}
 if(hat==='khanvan'){g.fillStyle=c.main==='#eef0f8'?'#c8c8d8':'#2a1c14';g.beginPath();g.ellipse(0,hy-16,29,16,0,Math.PI,0);g.fill();g.fillRect(-29,hy-17,58,9);g.beginPath();g.arc(-26,hy-8,9,0,7);g.fill()}
 if(hat==='nonla'){g.fillStyle='#ecd596';g.beginPath();g.moveTo(-50,hy-12);g.lineTo(50,hy-12);g.lineTo(0,hy-56);g.closePath();g.fill();g.strokeStyle='rgba(140,100,40,.5)';g.lineWidth=1.5;for(let i=-2;i<=2;i++){g.beginPath();g.moveTo(i*20,hy-12);g.lineTo(0,hy-56);g.stroke()}g.strokeStyle='#c8402a';g.lineWidth=3;g.beginPath();g.moveTo(-24,hy-12);g.lineTo(-22,hy+22);g.moveTo(24,hy-12);g.lineTo(22,hy+22);g.stroke()}
 if(hat==='khanrang'){g.fillStyle='#2a5aaa';g.beginPath();g.ellipse(0,hy-18,28,13,0,Math.PI,0);g.fill();g.fillRect(-28,hy-19,56,8)}
 if(hat==='crown'){g.fillStyle='#2a1a10';g.fillRect(-34,hy-36,68,9);g.fillRect(-26,hy-46,52,11);g.fillStyle='#d83a2a';for(const dx of[-20,-7,7,20]){g.fillRect(dx-2,hy-28,4,18)}}
 // râu
 if(c.beard){g.fillStyle=c.beard;g.beginPath();g.moveTo(-18,hy+10);g.quadraticCurveTo(0,hy+62,18,hy+10);g.quadraticCurveTo(0,hy+22,-18,hy+10);g.fill()}
 // mặt
 const blink=(t%3.2)>3.05;
 g.fillStyle='rgba(240,120,110,.45)';g.beginPath();g.ellipse(-17,hy+10,6,4,0,0,7);g.ellipse(17,hy+10,6,4,0,0,7);g.fill();
 const big=(e==='shock'||e==='fear'||e==='shout');const er=big?8.5:6.5;
 for(const sx of[-1,1]){const cx=sx*10,cy=hy-1;
  if(blink||e==='smile'&&false){g.strokeStyle='#2a1a14';g.lineWidth=2.5;g.beginPath();g.moveTo(cx-6,cy);g.lineTo(cx+6,cy);g.stroke()}
  else if(e==='smile'){g.strokeStyle='#2a1a14';g.lineWidth=3;g.beginPath();g.arc(cx,cy+2,6,Math.PI*1.1,Math.PI*1.9);g.stroke()}
  else{g.fillStyle='#fff';g.beginPath();g.ellipse(cx,cy,er,er*1.12,0,0,7);g.fill();g.strokeStyle='#2a1a14';g.lineWidth=1.5;g.stroke();
   g.fillStyle='#2a1a14';const px=e==='think'?3:(e==='doubt'?sx*0+2:0);const py=e==='sad'?2.5:(e==='think'?-3:0);g.beginPath();g.arc(cx+px,cy+py,big?3:3.8,0,7);g.fill()}
  // lông mày
  g.strokeStyle='#2a1a14';g.lineWidth=3;g.lineCap='round';g.beginPath();
  const by=cy-er-5;
  if(e==='anger'||e==='shout'){g.moveTo(cx-sx*-7,by+1*(sx));g.moveTo(cx+sx*7,by-4);g.lineTo(cx-sx*7,by+3)}
  else if(e==='sad'||e==='fear'){g.moveTo(cx+sx*7,by+3);g.lineTo(cx-sx*7,by-3)}
  else if(e==='doubt'){if(sx>0){g.moveTo(cx-6,by-5);g.lineTo(cx+6,by-8)}else{g.moveTo(cx-6,by);g.lineTo(cx+6,by)}}
  else if(e==='shock'){g.moveTo(cx-6,by-5);g.quadraticCurveTo(cx,by-10,cx+6,by-5)}
  else{g.moveTo(cx-6,by);g.quadraticCurveTo(cx,by-3,cx+6,by)}
  g.stroke()}
 // miệng
 const my=hy+14;g.strokeStyle='#8a2a1a';g.lineWidth=2.6;g.fillStyle='#7a1a14';
 const mo=talk?(.5+.5*Math.abs(Math.sin(t*10))):0;
 if(e==='shout'){g.beginPath();g.ellipse(0,my+2,9,7+6*Math.abs(Math.sin(t*10)),0,0,7);g.fill();g.fillStyle='#e8606a';g.beginPath();g.ellipse(0,my+7,5,3,0,0,7);g.fill()}
 else if(e==='shock'){g.beginPath();g.ellipse(0,my+3,6,8,0,0,7);g.fill()}
 else if(e==='fear'){g.beginPath();g.moveTo(-8,my+3);for(let i=1;i<=4;i++)g.lineTo(-8+i*4,my+(i%2?0:5));g.stroke()}
 else if(e==='sad'){g.beginPath();g.arc(0,my+8,8,Math.PI*1.15,Math.PI*1.85);g.stroke()}
 else if(e==='anger'){g.beginPath();g.moveTo(-7,my+5);g.lineTo(7,my+5);g.stroke()}
 else if(e==='doubt'){g.beginPath();g.moveTo(-6,my+5);g.lineTo(3,my+3);g.lineTo(8,my+6);g.stroke()}
 else if(e==='think'){g.beginPath();g.arc(5,my+3,3,0,7);g.stroke()}
 else if(talk){g.beginPath();g.ellipse(0,my+3,6,2+5*mo,0,0,7);g.fill()}
 else{g.beginPath();g.arc(0,my-1,8,Math.PI*.15,Math.PI*.85);g.stroke()}
 g.restore()}
