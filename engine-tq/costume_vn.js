// ---------- TRANG PHỤC VIỆT (series Phong tục Việt) ----------
Object.assign(COS,{
 vn_grandma:{body:'robe',main:'#6a4632',trim:'#e0b858',sash:'#b83a2a',skin:'#e0b48a',head:'khanvan',hat:'#2a1c14',hair:'#d8d8d8',hairS:'short',w:1.02},
 vn_grandpa:{body:'robe',main:'#2f3a5a',trim:'#d8b050',sash:'#7a2a22',skin:'#deb088',head:'khandong',hat:'#1a1a1e',hair:'#d8d8d8',hairS:'short',beard:'thin',beardCol:'#e0e0e0',w:1.05},
 vn_mom:{body:'robe',main:'#c23a2c',trim:'#f0d070',sash:'#f0d070',skin:'#e4b88e',head:'khanvan',hat:'#1a1410',hair:'#14100c',hairS:'short',w:.97},
 vn_momLong:{body:'robe',main:'#d8a030',trim:'#a8301f',sash:'#a8301f',skin:'#e4b88e',head:'none',hair:'#14100c',hairS:'long',w:.95},
 vn_dad:{body:'modern',main:'#f0e8d8',trim:'#c9b890',legs:'#3a3a4a',skin:'#dcae82',head:'none',hair:'#14100c',hairS:'short'},
 vn_dadAo:{body:'robe',main:'#1f4e79',trim:'#d8b050',sash:'#8a2a22',skin:'#dcae82',head:'khandong',hat:'#1a1a1e',hair:'#14100c',hairS:'short',w:1.05},
 vn_kid:{body:'tunic',main:'#d8402a',trim:'#f0d070',skin:'#e4b88e',legs:'#3a2a1a',head:'chom',hair:'#14100c',hairS:'short',w:.8},
 vn_girl:{body:'tunic',main:'#e07a9a',trim:'#f0d8a0',skin:'#e6bc92',legs:'#7a3a5a',head:'none',hair:'#14100c',hairS:'long',w:.8},
 vn_farmer:{body:'tunic',main:'#5a4232',trim:'#8a6a4a',skin:'#cf9a6a',legs:'#1c1814',head:'nonla',hat:'#e6d09a',hair:'#14100c',hairS:'short',w:1.0},
 vn_trader:{body:'robe',main:'#7a5a2a',trim:'#d8b050',sash:'#3a2a1a',skin:'#dcb088',head:'cnguan',hat:'#2a2a34',hat2:'#d8b050',hair:'#14100c',hairS:'short',beard:'short',w:1.05},
 vn_nhuyet:{body:'robe',main:'#7a9ac8',trim:'#f0e8d0',sash:'#f0e8d0',skin:'#e8c8a8',head:'none',hair:'#14100c',hairS:'long',w:.95},
 vn_cook:{body:'robe',main:'#e8e8f0',trim:'#b0b8d0',sash:'#8aa0c8',skin:'#e6c4a0',head:'khanvan',hat:'#c8c8d8',hair:'#14100c',hairS:'short',w:1.0},
 vn_groom:{body:'tunic',main:'#6a5a4a',trim:'#8a7a5a',skin:'#cf9a6a',legs:'#3a3028',head:'nonla',hat:'#d8c488',hair:'#14100c',hairS:'short',w:1.05},
 vn_scholar:{body:'modern',main:'#5a7a9a',trim:'#efe6d0',legs:'#3a3a4a',skin:'#dcb088',head:'none',hair:'#6a6a6a',hairS:'short',beard:'stubble'},
 vn_jade:{body:'robe',main:'#e8b830',trim:'#c0382a',sash:'#c0382a',skin:'#f0d0a0',head:'cnguan',hat:'#2a1a10',hat2:'#c0382a',hair:'#14100c',hairS:'short',beard:'long',beardCol:'#e8e8e8',w:1.1},
 vn_nam:{body:'tunic',main:'#efe6d0',trim:'#c9b890',skin:'#d49c6a',legs:'#1c1814',head:'khanrang',hat:'#2a4a8a',hair:'#14100c',hairS:'short',w:1.0},
});
const _gear_vn=_gear;
_gear=function(k,c,hy,s){const hat=c.hat||'#222';
 if(k==='khandong'){g.save();g.fillStyle=hat;g.beginPath();g.ellipse(0,hy-9*s,12.4*s,9*s,0,0,7);g.fill();g.fillRect(-12.4*s,hy-9*s,24.8*s,4.4*s);g.strokeStyle='rgba(255,255,255,.18)';g.lineWidth=1.2*s;for(let i=0;i<3;i++){g.beginPath();g.ellipse(0,hy-9*s,12*s-i*2.4*s,8.4*s-i*2*s,0,Math.PI*1.1,Math.PI*1.9);g.stroke()}g.fillStyle='rgba(0,0,0,.3)';g.fillRect(-12.4*s,hy-5*s,24.8*s,1.4*s);g.restore();return}
 if(k==='nonla'){g.save();g.fillStyle=hat;g.beginPath();g.moveTo(-23*s,hy-5*s);g.lineTo(23*s,hy-5*s);g.lineTo(0,hy-27*s);g.closePath();g.fill();g.strokeStyle='rgba(120,90,40,.45)';g.lineWidth=1*s;for(let i=1;i<5;i++){g.beginPath();g.moveTo(-23*s+i*4.6*s,hy-5*s);g.lineTo(0,hy-27*s);g.stroke()}g.strokeStyle='#b83a2a';g.lineWidth=1.8*s;g.beginPath();g.moveTo(-8*s,hy-3*s);g.lineTo(-8*s,hy+10*s);g.moveTo(8*s,hy-3*s);g.lineTo(8*s,hy+10*s);g.stroke();g.restore();return}
 if(k==='khanvan'){g.save();g.fillStyle=hat;g.beginPath();g.ellipse(-.5*s,hy-6.5*s,12.8*s,7.4*s,0,Math.PI,0);g.fill();g.fillRect(-12.8*s,hy-7*s,25.6*s,4.2*s);g.beginPath();g.arc(-12*s,hy-3*s,5.4*s,0,7);g.fill();g.fillStyle='rgba(255,255,255,.12)';g.fillRect(-12.8*s,hy-5.2*s,25.6*s,1.2*s);g.restore();return}
 if(k==='chom'){g.save();g.fillStyle=c.hair||'#14100c';g.beginPath();g.arc(0,hy-13*s,3.6*s,0,7);g.fill();g.fillRect(-1*s,hy-12*s,2*s,4*s);g.restore();return}
 if(k==='khanrang'){g.save();g.fillStyle=hat;g.beginPath();g.ellipse(0,hy-5*s,12*s,6*s,0,Math.PI,0);g.fill();g.fillRect(-12*s,hy-5.4*s,24*s,3.4*s);g.restore();return}
 _gear_vn(k,c,hy,s)};
