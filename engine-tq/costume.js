// ---------- TRANG PHỤC (tập 8, 9): người dựng theo văn hóa ----------
const COS={
 plain:{body:'robe',main:'#6a5a4a',skin:'#d9a066',head:'none',hair:'#222',hairS:'short'},
 // Mông Cổ
 mg_old:{body:'deel',main:'#7a3a2a',trim:'#d9a830',sash:'#2a5a8a',skin:'#c99a66',head:'mhat',hat:'#3a2418',hat2:'#7a2a22',hair:'#e8e8e8',hairS:'short',beard:'thin',boots:1,w:1.05},
 mg_man:{body:'deel',main:'#2c4a6a',trim:'#d9a830',sash:'#a8302a',skin:'#d0996a',head:'mhat',hat:'#3a2a1a',hat2:'#2a4a6a',hair:'#1a1a1a',hairS:'short',boots:1,w:1.1},
 mg_wife:{body:'deel',main:'#3a6a4a',trim:'#e0c060',sash:'#d9a830',skin:'#d4a070',head:'mcap',hat:'#a8302a',hat2:'#d9a830',hair:'#1a1a1a',hairS:'long',boots:1},
 mg_kid:{body:'deel',main:'#c77a2a',trim:'#e0c060',sash:'#3a6a8a',skin:'#dcaa78',head:'mhat',hat:'#4a2a1a',hat2:'#c77a2a',hair:'#1a1a1a',hairS:'short',boots:1,w:.95},
 mg_rider:{body:'deel',main:'#4a6a4a',trim:'#d9a830',sash:'#a8302a',skin:'#cc9468',head:'mhat',hat:'#3a2418',hat2:'#4a6a4a',hair:'#1a1a1a',hairS:'short',boots:1,item:'quiver',w:1.08},
 mg_warrior:{body:'armor',main:'#6a6e78',trim:'#b0262a',sash:'#2a2a30',skin:'#c99266',head:'lam',hat:'#5a5e68',hat2:'#b0262a',hair:'#1a1a1a',hairS:'short',legs:'#3a2a1a',boots:1,item:'quiver',w:1.15},
 shaman:{body:'deel',main:'#6a3a7a',trim:'#e6c860',sash:'#2a8a8a',skin:'#c9966a',head:'shaman',hat:'#2a8a8a',hat2:'#e6c860',hair:'#1a1a1a',hairS:'long',boots:1},
 mg_scribe:{body:'deel',main:'#2a4a4a',trim:'#c9a13a',sash:'#8a2a22',skin:'#d0a070',head:'mhat',hat:'#2a2a2a',hat2:'#8a2a22',hair:'#1a1a1a',hairS:'short',beard:'thin',boots:1,item:'scroll'},
 traveler:{body:'cloak',main:'#8a6a3a',trim:'#5a3a22',skin:'#d9a066',head:'petasos',hat:'#b99a5a',hair:'#3a2a1a',hairS:'short',beard:'short',item:'staff',w:1.05},
 // Ba Tư
 pe_king:{body:'tunic',main:'#6a2a7a',trim:'#e6c860',sash:'#e6c860',skin:'#d0996a',legs:'#e8e0c8',head:'tiara',hat:'#d8c8e8',hat2:'#e6c860',hair:'#1a1a1a',hairS:'short',beard:'curled',boots:1,pat:'band',w:1.12},
 pe_soldier:{body:'tunic',main:'#3a5a9a',trim:'#e8e0c8',sash:'#7a2a22',skin:'#cf9a6a',legs:'#7a3a2a',head:'soft',hat:'#c9a86a',hat2:'#3a5a9a',hair:'#1a1a1a',hairS:'short',beard:'curled',boots:1,pat:'dots',item:'shield',w:1.1},
 pe_officer:{body:'tunic',main:'#8a2a22',trim:'#e6c860',sash:'#e6c860',skin:'#cf9a6a',legs:'#e8e0c8',head:'soft',hat:'#e6c860',hat2:'#8a2a22',hair:'#1a1a1a',hairS:'short',beard:'curled',boots:1,pat:'band'},
 // Ai Cập, Siwa
 sw_old:{body:'robe',main:'#e8e0c8',trim:'#7a5a3a',sash:'#8a6a3a',skin:'#b98a5a',head:'shawl',hat:'#f0e8d4',hair:'#e8e8e8',hairS:'short',beard:'full',item:'staff',w:1.05},
 sw_man:{body:'robe',main:'#cdbf9a',trim:'#7a5a3a',sash:'#a8302a',skin:'#b98a5a',head:'headcloth',hat:'#efe6d0',hair:'#1a1a1a',hairS:'short',beard:'short'},
 sw_woman:{body:'robe',main:'#2a2a4a',trim:'#c9a13a',sash:'#c9a13a',skin:'#b98a5a',head:'shawl',hat:'#3a2a5a',hair:'#1a1a1a',hairS:'long'},
 sw_kid:{body:'robe',main:'#b9a67c',trim:'#7a5a3a',sash:'#a8302a',skin:'#b98a5a',head:'none',hair:'#1a1a1a',hairS:'short',w:.95},
 eg_priest:{body:'robe',main:'#f0ead8',trim:'#c9a13a',sash:'#c9a13a',skin:'#b98a5a',head:'bald',hair:'#1a1a1a',hairS:'bald',pat:'leopard'},
 eg_rebel:{body:'kilt',main:'#f0ead8',trim:'#c9a13a',sash:'#2a5a8a',skin:'#b98a5a',head:'nemes',hat:'#2a4a8a',hat2:'#c9a13a',hair:'#1a1a1a',hairS:'bob',item:'spear'},
 eg_scribe:{body:'kilt',main:'#f0ead8',trim:'#c9a13a',sash:'#8a6a3a',skin:'#b98a5a',head:'wig',hat:'#1a1a1a',hair:'#1a1a1a',hairS:'bob',item:'scroll'},
 eg_worker:{body:'robe',main:'#7a6a4a',trim:'#5a4a3a',sash:'#5a4a3a',skin:'#b0805a',head:'headcloth',hat:'#efe6d0',hair:'#1a1a1a',hairS:'short',beard:'stubble'},
 // Hy Lạp
 gr_herod:{body:'chiton',main:'#e8e0c8',trim:'#7a2a3a',sash:'#8a6a3a',skin:'#d0a070',head:'fillet',hat:'#7a2a3a',hair:'#8a8a8a',hairS:'short',beard:'full',w:1.05},
 // hiện đại
 mod_sci:{body:'modern',main:'#6a7a5a',trim:'#efe6d0',legs:'#4a4a3a',skin:'#d9a878',head:'none',hair:'#7a7a7a',hairS:'short',beard:'short'},
 mod_exp:{body:'modern',main:'#b9a67c',trim:'#efe6d0',legs:'#5a4a3a',skin:'#d9a878',head:'pith',hat:'#d9ceb0',hair:'#5a4a3a',hairS:'short',boots:1},
 mod_cap:{body:'modern',main:'#3a5a3a',trim:'#e8e0c8',legs:'#3a3a4a',skin:'#d9a878',head:'cap',hat:'#2a2a2a',hair:'#2a2a2a',hairS:'short',boots:1},
 mod_fed:{body:'modern',main:'#8a6a3a',trim:'#efe6d0',legs:'#4a4a3a',skin:'#d9a878',head:'fedora',hat:'#7a6a4a',hair:'#3a3a3a',hairS:'short'},
 mod_suit:{body:'modern',main:'#2a2a3a',trim:'#efe6d0',legs:'#2a2a3a',skin:'#dcb088',head:'fedora',hat:'#3a3a3a',hair:'#9a9a9a',hairS:'short',beard:'stubble'},
 mod_jp:{body:'modern',main:'#4a5a7a',trim:'#efe6d0',legs:'#3a3a3a',skin:'#dcb088',head:'cap',hat:'#e8e8e8',hair:'#1a1a1a',hairS:'short',boots:1},
 mod_ru:{body:'modern',main:'#6a3a3a',trim:'#efe6d0',legs:'#3a3a3a',skin:'#e0b88a',head:'none',hair:'#6a4a2a',hairS:'short'},
 // Marco Polo, Rashid
 venice:{body:'tunic',main:'#8a2a2a',trim:'#e6c860',sash:'#3a2a1a',skin:'#e0b088',legs:'#2a4a6a',head:'coif',hat:'#8a2a2a',hair:'#6a4a2a',hairS:'short',beard:'short',boots:1,pat:'none'},
 rashid:{body:'robe',main:'#2a6a6a',trim:'#e6c860',sash:'#e6c860',skin:'#cf9a6a',head:'turban',hat:'#efe6d0',hair:'#8a8a8a',hairS:'short',beard:'full',w:1.05}
};
function _gear(k,c,hy,s){const r=11*s;g.save();const hat=c.hat||'#8a6a3a',h2=c.hat2||hat;
 if(k==='mhat'){g.fillStyle=h2;g.beginPath();g.moveTo(-9*s,hy-7*s);g.lineTo(-5*s,hy-23*s);g.lineTo(5*s,hy-23*s);g.lineTo(9*s,hy-7*s);g.fill();g.fillStyle='#b02a20';g.beginPath();g.arc(0,hy-25*s,2.4*s,0,7);g.fill();g.fillStyle=hat;g.beginPath();g.ellipse(0,hy-6*s,13*s,4.5*s,0,0,7);g.fill();g.fillRect(-13*s,hy-6*s,4*s,11*s);g.fillRect(9*s,hy-6*s,4*s,11*s)}
 else if(k==='mcap'){g.fillStyle=h2;g.fillRect(-7*s,hy-30*s,14*s,24*s);g.fillStyle=hat;g.beginPath();g.moveTo(-7*s,hy-30*s);g.lineTo(-12*s,hy-38*s);g.lineTo(12*s,hy-38*s);g.lineTo(7*s,hy-30*s);g.fill();g.fillRect(-11*s,hy-9*s,22*s,4*s)}
 else if(k==='tiara'){g.fillStyle=hat;g.fillRect(-8*s,hy-34*s,16*s,28*s);g.fillStyle=h2;g.fillRect(-8*s,hy-14*s,16*s,4*s);for(let i=0;i<4;i++)g.fillRect(-8*s+i*4.5*s,hy-38*s,3*s,5*s);g.fillRect(-9*s,hy-8*s,18*s,3*s)}
 else if(k==='soft'){g.fillStyle=hat;g.beginPath();g.moveTo(-11*s,hy-1*s);g.quadraticCurveTo(-12*s,hy-16*s,0,hy-17*s);g.quadraticCurveTo(10*s,hy-20*s,16*s,hy-8*s);g.quadraticCurveTo(8*s,hy-8*s,11*s,hy-1*s);g.closePath();g.fill();g.fillStyle=h2;g.fillRect(-11*s,hy-3*s,22*s,3*s);g.fillStyle=hat;g.beginPath();g.moveTo(-11*s,hy);g.lineTo(-11*s,hy+9*s);g.lineTo(-4*s,hy+10*s);g.lineTo(-4*s,hy);g.fill()}
 else if(k==='nemes'||k==='wig'){g.fillStyle=hat;g.beginPath();g.moveTo(-12*s,hy+16*s);g.lineTo(-13*s,hy-6*s);g.quadraticCurveTo(0,hy-18*s,13*s,hy-6*s);g.lineTo(13*s,hy+16*s);g.lineTo(8*s,hy+16*s);g.lineTo(8*s,hy-2*s);g.lineTo(-8*s,hy-2*s);g.lineTo(-8*s,hy+16*s);g.closePath();g.fill();if(k==='nemes'){g.fillStyle=h2;g.fillRect(-12*s,hy-8*s,24*s,3*s);g.strokeStyle=h2;g.lineWidth=1.6*s;for(let i=0;i<4;i++){g.beginPath();g.moveTo(-12*s,hy+i*4*s);g.lineTo(-8*s,hy+i*4*s);g.moveTo(12*s,hy+i*4*s);g.lineTo(8*s,hy+i*4*s);g.stroke()}}}
 else if(k==='turban'){g.fillStyle=hat;g.beginPath();g.ellipse(0,hy-8*s,14*s,9*s,0,0,7);g.fill();g.strokeStyle='rgba(60,50,40,.35)';g.lineWidth=1.4*s;for(let i=0;i<3;i++){g.beginPath();g.ellipse(0,hy-8*s+i*2.5*s,13*s-i*1.5*s,8*s,0,.2,2.9);g.stroke()}}
 else if(k==='petasos'){g.fillStyle=hat;g.beginPath();g.ellipse(0,hy-6*s,21*s,4.5*s,0,0,7);g.fill();g.beginPath();g.ellipse(0,hy-9*s,10*s,8*s,0,Math.PI,0);g.fill();g.fillStyle='#5a3a22';g.fillRect(-10*s,hy-10*s,20*s,2.4*s)}
 else if(k==='pith'){g.fillStyle=hat;g.beginPath();g.ellipse(0,hy-4*s,17*s,4.4*s,0,0,7);g.fill();g.beginPath();g.ellipse(0,hy-6*s,12*s,12*s,0,Math.PI,0);g.fill();g.fillStyle='rgba(0,0,0,.18)';g.fillRect(-12*s,hy-7*s,24*s,2.4*s)}
 else if(k==='cap'){g.fillStyle=hat;g.beginPath();g.ellipse(0,hy-6*s,11.5*s,8.5*s,0,Math.PI,0);g.fill();g.fillRect(2*s,hy-7*s,16*s,3*s)}
 else if(k==='fedora'){g.fillStyle=hat;g.beginPath();g.ellipse(0,hy-6*s,17*s,3.8*s,0,0,7);g.fill();g.fillRect(-9*s,hy-18*s,18*s,12*s);g.fillStyle='#2a1a10';g.fillRect(-9*s,hy-10*s,18*s,3*s)}
 else if(k==='shaman'){g.fillStyle=h2;g.fillRect(-12*s,hy-9*s,24*s,5*s);g.strokeStyle=h2;g.lineWidth=2*s;for(let i=0;i<7;i++){g.beginPath();g.moveTo(-10*s+i*3.4*s,hy-9*s);g.lineTo(-14*s+i*4.6*s,hy-28*s);g.stroke()}const cols=['#b02a20','#2a8a8a','#e6c860','#3a6ab0'];for(let i=0;i<6;i++){g.strokeStyle=cols[i%4];g.lineWidth=2*s;g.beginPath();g.moveTo(-11*s,hy-4*s);g.lineTo(-13*s-i%2*2*s,hy+14*s+i*1.2*s);g.moveTo(11*s,hy-4*s);g.lineTo(13*s+i%2*2*s,hy+14*s+i*1.2*s);g.stroke()}}
 else if(k==='lam'){g.fillStyle=hat;g.beginPath();g.ellipse(0,hy-5*s,12*s,12*s,0,Math.PI,0);g.fill();g.fillRect(-12*s,hy-6*s,24*s,3*s);g.fillStyle='#4a4e58';g.fillRect(-12*s,hy-3*s,5*s,14*s);g.fillRect(7*s,hy-3*s,5*s,14*s);g.fillStyle=h2;g.beginPath();g.moveTo(0,hy-17*s);g.lineTo(-3*s,hy-30*s);g.lineTo(3*s,hy-30*s);g.fill()}
 else if(k==='shawl'){g.fillStyle=hat;g.beginPath();g.moveTo(-14*s,hy+22*s);g.lineTo(-14*s,hy-4*s);g.quadraticCurveTo(0,hy-22*s,14*s,hy-4*s);g.lineTo(14*s,hy+22*s);g.lineTo(9*s,hy+22*s);g.lineTo(9*s,hy+1*s);g.lineTo(-9*s,hy+1*s);g.lineTo(-9*s,hy+22*s);g.closePath();g.fill()}
 else if(k==='headcloth'){g.fillStyle=hat;g.beginPath();g.ellipse(0,hy-5*s,13*s,9*s,0,Math.PI,0);g.fill();g.fillRect(-13*s,hy-5*s,26*s,4*s);g.fillStyle='#3a2a1a';g.fillRect(-13*s,hy-6*s,26*s,2.4*s);g.fillStyle=hat;g.beginPath();g.moveTo(-13*s,hy-2*s);g.lineTo(-17*s,hy+14*s);g.lineTo(-10*s,hy+10*s);g.fill()}
 else if(k==='coif'){g.fillStyle=hat;g.beginPath();g.ellipse(0,hy-3*s,12.5*s,11*s,0,Math.PI,0);g.fill();g.fillRect(-12.5*s,hy-3*s,25*s,5*s);g.fillRect(-12.5*s,hy-3*s,4*s,12*s);g.fillRect(8.5*s,hy-3*s,4*s,12*s)}
 else if(k==='fillet'){g.fillStyle=hat;g.fillRect(-11.5*s,hy-6*s,23*s,2.6*s)}
 g.restore()}
function _beard(k,c,hy,s,o){if(!k||k==='none')return;o=o||{};const col=c.beardCol||c.hair||'#222';g.fillStyle=col;g.save();g.translate(4.6*s,((o.talk||o.emo==='shout')&&k!=='stubble'&&k!=='thin'?(.4+.9*Math.abs(Math.sin((o.tt||0)*9)))*.9*s:0));_beard0(k,c,hy,s);g.restore()}
function _beard0(k,c,hy,s){const col=c.beardCol||c.hair||'#222';g.fillStyle=col;if(k==='stubble'){g.globalAlpha=.35;g.beginPath();g.ellipse(2*s,hy+6*s,8*s,5*s,0,0,Math.PI);g.fill();g.globalAlpha=1;return}
 if(k==='thin'){g.beginPath();g.moveTo(-3*s,hy+9*s);g.lineTo(3*s,hy+9*s);g.lineTo(0,hy+21*s);g.fill();g.fillRect(-4*s,hy+5*s,9*s,1.6*s);return}
 const L=k==='short'?9:k==='curled'?16:14;g.beginPath();g.moveTo(-10*s,hy+3*s);g.quadraticCurveTo(-11*s,hy+L*s,0,hy+(L+4)*s);g.quadraticCurveTo(11*s,hy+L*s,10*s,hy+3*s);g.quadraticCurveTo(0,hy+8*s,-10*s,hy+3*s);g.fill();if(k==='curled'){g.strokeStyle='rgba(0,0,0,.45)';g.lineWidth=1.2*s;for(let i=0;i<3;i++){g.beginPath();g.arc(-4*s+i*4*s,hy+(10+i%2*2)*s,2*s,0,3.2);g.stroke()}}}

function _eyes(hy,s,o){const e=o.emo||window.EMO||'',t=o.tt||window.TM||0,ex=[3*s,7.4*s],ey=hy-1*s;
 const blink=(t%3.3)<.13&&e!=='shock'&&e!=='fear';
 if(e==='smile'||blink){g.strokeStyle='rgba(20,12,8,.85)';g.lineWidth=1.1*s;g.lineCap='round';for(const x of ex){g.beginPath();if(e==='smile')g.arc(x,ey+.8*s,1.5*s,Math.PI*1.1,Math.PI*1.9);else{g.moveTo(x-1.5*s,ey);g.lineTo(x+1.5*s,ey)}g.stroke()}}
 else{const big=e==='shock'||e==='fear',R=(big?2.5:1.8)*s;for(const x of ex){g.fillStyle='#f4efe4';g.beginPath();g.ellipse(x,ey,R,R*(e==='sad'||e==='think'?.8:1),0,0,7);g.fill();g.fillStyle='rgba(20,12,8,.92)';g.beginPath();g.arc(x+(e==='think'?-.5:.7)*s,ey+(e==='think'?-.6:0)*s,(big?.8:1.1)*s,0,7);g.fill()}}
 g.strokeStyle='rgba(25,15,10,.88)';g.lineWidth=1.3*s;g.lineCap='round';const by=hy-4.6*s;
 const K={anger:[1.6,0,0],sad:[-1.5,.6,0],fear:[-1.4,-1.2,0],shock:[0,-2,0],doubt:[0,0,1],think:[.4,0,0],shout:[1.2,-.3,0],smile:[-.3,-.4,0]}[e]||[0,0,0];
 for(let i=0;i<2;i++){const x=ex[i],inn=i===0?1:-1;let yi=by+K[0]*s+K[1]*s,yo=by-K[0]*s+K[1]*s;if(K[2]&&i===1){yi-=2.4*s;yo-=2.4*s}else if(K[2]){yi+=.8*s;yo+=.8*s}
  g.beginPath();g.moveTo(x+inn*-2*s,yo);g.lineTo(x+inn*2*s,yi);g.stroke()}
 if(e==='fear'||e==='doubt'){g.fillStyle='rgba(170,210,235,.9)';const sy=hy-7*s+((t*2)%1)*5*s;g.beginPath();g.moveTo(11.5*s,sy-2*s);g.quadraticCurveTo(14*s,sy+1.5*s,11.5*s,sy+3*s);g.quadraticCurveTo(9*s,sy+1.5*s,11.5*s,sy-2*s);g.fill()}
 if(e==='anger'||e==='shout'){g.fillStyle='rgba(190,60,40,.28)';g.beginPath();g.ellipse(6*s,hy+3*s,5*s,3.4*s,0,0,7);g.fill()}
 g.fillStyle='rgba(0,0,0,.14)';g.beginPath();g.moveTo(10.5*s,hy);g.lineTo(13.6*s,hy+3*s);g.lineTo(10*s,hy+4*s);g.fill()}
function _mouth(hy,s,o,beard,sk){const e=o.emo||window.EMO||'',t=o.tt||window.TM||0,mx=6*s,my=hy+6.4*s;
 const tk=o.talk||e==='shout';if(!tk&&!e)return;g.lineCap='round';
 if(tk||e==='shock'){if(beard){g.fillStyle=sk||'#d8b48c';g.beginPath();g.ellipse(mx,my,3.4*s,2.6*s,0,0,7);g.fill()}const h=e==='shock'?2.4*s:(.4+.9*Math.abs(Math.sin(t*9)))*(e==='shout'?2:1.2)*s;g.fillStyle=beard?'#4a1510':'#5a1f1a';g.beginPath();g.ellipse(mx,my,(e==='shock'?1.5:2.4)*s,beard?Math.max(h,.9*s):h,0,0,7);g.fill();return}
 g.strokeStyle=beard?'rgba(120,40,30,.95)':'rgba(70,25,18,.9)';g.lineWidth=1.1*s;g.beginPath();
 if(e==='smile'){g.arc(mx,my-1.2*s,2.6*s,Math.PI*.15,Math.PI*.85)}else if(e==='sad'||e==='fear'||e==='anger'){g.arc(mx,my+2.2*s,2.4*s,Math.PI*1.15,Math.PI*1.85)}else if(e==='doubt'){g.moveTo(mx-2*s,my+.6*s);g.lineTo(mx+2*s,my-.6*s)}else{g.moveTo(mx-2*s,my);g.lineTo(mx+2*s,my)}g.stroke()}
function person(x,y,s,o={}){const c=Object.assign({},COS.plain,COS[o.cos]||{},o.over||{});const main=o.robe||c.main,sk=o.skin||c.skin,w=c.w||1,face=o.face||1,sit=!!o.sit,bh=sit?32*s:58*s;
 g.save();g.translate(x,y);g.scale(face,1);
 if(o.lie){g.fillStyle=main;g.fillRect(-60*s,-16*s,100*s,16*s);g.fillStyle=c.trim||main;g.fillRect(-60*s,-16*s,100*s,3*s);g.fillStyle=sk;g.beginPath();g.arc(50*s,-11*s,11*s,0,7);g.fill();if(c.hairS!=='bald'){g.fillStyle=c.hair;g.beginPath();g.arc(50*s,-14*s,11*s,Math.PI*.9,Math.PI*1.9);g.fill()}if(c.beard&&c.beard!=='none'){g.fillStyle=c.hair;g.beginPath();g.ellipse(58*s,-6*s,7*s,5*s,0,0,7);g.fill()}g.restore();return}
 const bob=o.walk?Math.abs(Math.sin(o.phase||0))*3*s:0;g.translate(0,-bob);g.rotate((o.bow||0)*.5+(((o.emo||window.EMO)==='sad')?.09:0));{const _e=o.emo||window.EMO;if(_e==='fear')g.translate(Math.sin((o.tt||window.TM||0)*45)*.7*s,0);if(_e==='shout')g.translate(0,-Math.abs(Math.sin((o.tt||window.TM||0)*9))*2*s)}
 const tp=-bh-10*s,sw=13*w*s,hem=(sit?24:20)*w*s,B=c.body,legsC=c.legs||'#3a2a1a';
 if(c.item==='quiver'){g.fillStyle='#5a3a22';g.save();g.rotate(-.25);g.fillRect(-18*s,tp+2*s,8*s,34*s);g.restore();g.strokeStyle='#e8e0c8';g.lineWidth=1.4*s;for(let i=0;i<3;i++){g.beginPath();g.moveTo(-17*s+i*2.6*s,tp-2*s);g.lineTo(-19*s+i*2.6*s,tp+6*s);g.stroke()}}
 if(c.item==='staff'||o.item==='staff'){g.strokeStyle='#4a3420';g.lineWidth=3.4*s;g.beginPath();g.moveTo(24*s,-bh+10*s);g.lineTo(26*s,0);g.stroke()}
 if(c.item==='spear'||o.item==='spear'){g.strokeStyle='#4a3420';g.lineWidth=3*s;g.beginPath();g.moveTo(22*s,-bh+14*s);g.lineTo(24*s,-bh-90*s);g.stroke();g.fillStyle='#8a8a90';g.beginPath();g.moveTo(24*s,-bh-90*s);g.lineTo(21*s,-bh-78*s);g.lineTo(27*s,-bh-78*s);g.fill()}
 const wide=(B==='robe'||B==='deel'||B==='cloak'||B==='chiton');
 // thân
 if(B==='tunic'||B==='modern'||B==='armor'||B==='kilt'){
  const hy=sit?-12*s:-30*s;
  if(!sit){g.strokeStyle=legsC;g.lineWidth=7*s;g.lineCap='round';const sg=o.walk?Math.sin(o.phase||0)*6*s:0;g.beginPath();g.moveTo(-5*s,hy);g.lineTo(-5*s-sg,-4*s);g.moveTo(5*s,hy);g.lineTo(5*s+sg,-4*s);g.stroke();if(B==='kilt'){g.strokeStyle=sk;g.beginPath();g.moveTo(-5*s,hy);g.lineTo(-5*s-sg,-4*s);g.moveTo(5*s,hy);g.lineTo(5*s+sg,-4*s);g.stroke()}g.fillStyle=c.boots?'#2a1a10':(B==='kilt'?sk:'#3a2a1a');g.beginPath();g.ellipse(-5*s-sg,-1*s,6*s,2.6*s,0,0,7);g.ellipse(5*s+sg,-1*s,6*s,2.6*s,0,0,7);g.fill()}else{g.fillStyle=B==='kilt'?main:legsC;g.beginPath();g.ellipse(0,-6*s,26*w*s,8*s,0,0,7);g.fill()}
  if(B==='kilt'){g.fillStyle=sk;g.beginPath();g.moveTo(-11*w*s,tp);g.lineTo(11*w*s,tp);g.lineTo(9*w*s,hy);g.lineTo(-9*w*s,hy);g.fill();g.fillStyle=main;g.beginPath();g.moveTo(-10*s,hy-3*s);g.lineTo(10*s,hy-3*s);g.lineTo(sit?18*s:14*s,sit?-8*s:-8*s);g.lineTo(sit?-18*s:-14*s,-8*s);g.fill();g.fillStyle=c.trim;g.fillRect(-10*s,hy-4*s,20*s,3.4*s);g.strokeStyle=c.trim;g.lineWidth=3*s;g.beginPath();g.arc(0,tp+2*s,9*s,.2,Math.PI-.2);g.stroke()}
  else{g.fillStyle=main;g.beginPath();g.moveTo(-sw+s,tp);g.lineTo(sw-s,tp);g.lineTo(B==='armor'?14*w*s:13*w*s,hy+(B==='tunic'?2*s:0));g.lineTo(B==='armor'?-14*w*s:-13*w*s,hy+(B==='tunic'?2*s:0));g.closePath();g.fill();
   if(B==='tunic'){g.fillStyle=main;g.beginPath();g.moveTo(-13*s,hy);g.lineTo(13*s,hy);g.lineTo(16*s,hy+(sit?4:10)*s);g.lineTo(-16*s,hy+(sit?4:10)*s);g.fill();if(c.pat==='dots'){g.fillStyle=c.trim;for(let i=0;i<14;i++){g.fillRect(-9*s+(i%5)*5*s,tp+4*s+Math.floor(i/5)*9*s,2*s,2*s)}}if(c.pat==='band'){g.fillStyle=c.trim;g.fillRect(-13*s,hy+(sit?2:8)*s,26*s,2.4*s);g.fillRect(-1.5*s,tp,3*s,hy-tp)}}
   if(B==='armor'){g.strokeStyle='rgba(20,20,24,.55)';g.lineWidth=1.2*s;for(let i=0;i<7;i++){g.beginPath();g.moveTo(-12*s,tp+4*s+i*4.4*s);g.lineTo(12*s,tp+4*s+i*4.4*s);g.stroke()}g.fillStyle=c.trim;g.fillRect(-14*s,hy-4*s,28*s,4*s);g.fillStyle=main;g.beginPath();g.ellipse(-sw,tp+3*s,7*s,5*s,0,0,7);g.ellipse(sw,tp+3*s,7*s,5*s,0,0,7);g.fill()}
   if(B==='modern'){g.fillStyle=c.trim;g.beginPath();g.moveTo(-4*s,tp);g.lineTo(4*s,tp);g.lineTo(0,tp+12*s);g.fill();g.strokeStyle='rgba(0,0,0,.35)';g.lineWidth=1.4*s;g.beginPath();g.moveTo(0,tp+10*s);g.lineTo(0,hy);g.stroke()}
   if(c.sash&&B!=='modern'&&B!=='armor'){g.fillStyle=c.sash;g.fillRect(-13*s,tp+22*s,26*s,4.4*s)}}}
 else{ // áo dài
  g.fillStyle=main;g.beginPath();g.moveTo(-sw+s,tp);g.lineTo(sw-s,tp);g.lineTo(hem,0);g.lineTo(-hem,0);g.closePath();g.fill();g.fillStyle='rgba(0,0,0,.14)';g.beginPath();g.moveTo(0,tp+12*s);g.lineTo(hem*.35,0);g.lineTo(-hem*.2,0);g.closePath();g.fill();
  if(B==='deel'){g.strokeStyle=c.trim;g.lineWidth=3*s;g.beginPath();g.moveTo(-4*s,tp);g.lineTo(sw*.9,tp+22*s);g.lineTo(hem*.8,0);g.stroke();g.fillStyle=c.trim;g.fillRect(-5*s,tp-2*s,10*s,4*s);g.fillRect(-hem,-5*s,hem*2,4*s)}
  if(B==='chiton'){g.fillStyle=c.trim;g.beginPath();g.moveTo(-sw,tp);g.lineTo(-sw+9*s,tp);g.lineTo(hem,-bh*.35);g.lineTo(hem-4*s,0);g.lineTo(-hem*.4,0);g.closePath();g.fill()}
  if(B==='cloak'){g.fillStyle=c.trim;g.beginPath();g.moveTo(-sw-3*s,tp);g.lineTo(sw+3*s,tp);g.lineTo(hem+8*s,0);g.lineTo(-hem-8*s,0);g.closePath();g.globalAlpha=.55;g.fill();g.globalAlpha=1}
  if(c.pat==='leopard'){g.fillStyle='#c9a13a';g.beginPath();g.moveTo(-sw,tp);g.lineTo(-sw+8*s,tp);g.lineTo(hem*.8,-bh*.3);g.lineTo(hem*.55,-bh*.3);g.closePath();g.fill();g.fillStyle='#2a1a10';for(let i=0;i<5;i++)g.fillRect(-sw+2*s+i*3*s,tp+4*s+i*8*s,2*s,2*s)}
  if(c.sash&&B!=='cloak'){g.fillStyle=c.sash;g.fillRect(-sw+s,tp+(B==='deel'?24:20)*s,(sw-s)*2,4.6*s);if(B==='deel'){g.fillRect(2*s,tp+26*s,4*s,16*s)}}
  if(c.boots){g.fillStyle='#2a1a10';g.beginPath();g.ellipse(-7*s,0,7*s,3*s,0,0,7);g.ellipse(8*s,0,7*s,3*s,0,0,7);g.fill();if(B==='deel'){g.beginPath();g.moveTo(11*s,0);g.lineTo(16*s,-4*s);g.lineTo(15*s,1*s);g.fill()}}}
 // tay
 const _E=o.emo||window.EMO||'';const ga=(_E==='anger'||_E==='shout')?(.85+.15*Math.sin((o.tt||window.TM||0)*14)):(_E==='shock'||_E==='fear')?.8:o.talk?(.5+.5*Math.sin((o.tt||0)*5)):(o.arm||0),gb=o.talk?(.5+.5*Math.sin((o.tt||0)*4+1.5)):0;const slv=(B==='modern'||B==='tunic'||B==='armor')?main:(B==='kilt'?sk:main);
 g.strokeStyle=slv;g.lineWidth=(wide?7.4:6)*s;g.lineCap='round';g.beginPath();g.moveTo(10*s,-bh);g.lineTo(20*s,-bh+(18-ga*34)*s);g.stroke();g.beginPath();g.moveTo(-10*s,-bh);g.lineTo(-20*s,-bh+(18-gb*26)*s);g.stroke();g.fillStyle=sk;g.beginPath();g.arc(20*s,-bh+(18-ga*34)*s,3.6*s,0,7);g.fill();g.beginPath();g.arc(-20*s,-bh+(18-gb*26)*s,3.4*s,0,7);g.fill();
 if(c.item==='shield'){g.fillStyle='#b99a5a';g.beginPath();g.ellipse(18*s,-bh+22*s,13*s,17*s,0,0,7);g.fill();g.strokeStyle='#6a4a22';g.lineWidth=1.3*s;for(let i=-2;i<=2;i++){g.beginPath();g.moveTo(8*s,-bh+22*s+i*6*s);g.lineTo(28*s,-bh+22*s+i*6*s);g.stroke();g.beginPath();g.moveTo(18*s+i*5*s,-bh+6*s);g.lineTo(18*s+i*5*s,-bh+38*s);g.stroke()}}
 if(c.item==='scroll'){g.fillStyle='#efe3c4';g.save();g.translate(20*s,-bh+10*s);g.rotate(.5);g.fillRect(-3*s,-9*s,6*s,18*s);g.restore()}
 // cổ + đầu
 const hy=-bh-22*s;g.fillStyle=sk;g.fillRect(-3.4*s,-bh-12*s,6.8*s,6*s);
 const gear=c.head;if(gear==='shawl'||gear==='nemes'||gear==='wig'||gear==='headcloth'){/* vẽ sau tóc */}
 if(c.head==='hood'){}
 g.fillStyle=sk;g.beginPath();g.arc(0,hy,11*s,0,7);g.fill();
 if(c.hairS!=='bald'&&c.head!=='bald'){g.fillStyle=c.hair;if(c.hairS==='long'){g.beginPath();g.arc(0,hy-2*s,11.6*s,Math.PI,0);g.fill();g.fillRect(-11.6*s,hy-2*s,4*s,22*s);g.fillRect(7.6*s,hy-2*s,4*s,22*s)}else if(c.hairS==='bob'){g.beginPath();g.arc(0,hy-2*s,11.6*s,Math.PI,0);g.fill();g.fillRect(-11.6*s,hy-2*s,4.5*s,13*s)}else{g.beginPath();g.arc(0,hy-3*s,11.2*s,Math.PI*1.02,Math.PI*1.98);g.fill()}}
 _eyes(hy,s,o);if(c.patch){g.fillStyle='#111';g.beginPath();g.ellipse(7.4*s,hy-1*s,2.7*s,2.5*s,0,0,7);g.fill();g.strokeStyle='#111';g.lineWidth=.9*s;g.beginPath();g.moveTo(4.8*s,hy-1.6*s);g.lineTo(-8*s,hy-3.4*s);g.stroke()}g.fillStyle='rgba(0,0,0,.14)';g.beginPath();g.moveTo(10.5*s,hy);g.lineTo(13.6*s,hy+3*s);g.lineTo(10*s,hy+4*s);g.fill();
 _beard(c.beard,c,hy,s,o);_mouth(hy,s,o,!!c.beard,sk);_gear(c.head,c,hy,s);
 g.restore()}
const _fig0=fig;fig=function(x,y,s,o={}){return o.cos?person(x,y,s,o):_fig0(x,y,s,o)};

const EPC8={well:['sw_old','sw_woman','sw_man','sw_kid','sw_man','sw_woman'],trav:'traveler',writer:'gr_herod',young:'sw_man',elder:'sw_old',king:'pe_king',soldier:'pe_soldier',chain:['sw_man','sw_woman','sw_old','gr_herod'],priest:'eg_priest',sci:'mod_sci',worker:'eg_worker',rebel:'eg_rebel'};
const EPC9={well:['mg_old','mg_wife','mg_man','mg_kid','mg_man','mg_wife'],trav:'traveler',writer:'mg_scribe',young:'mg_man',elder:'mg_old',king:'mg_man',soldier:'mg_warrior',chain:['mg_man','mg_wife','mg_old','mg_scribe'],priest:'mg_old',sci:'mod_sci',worker:'mod_cap',rebel:'mg_rider'};
var EPC=EPC8;
