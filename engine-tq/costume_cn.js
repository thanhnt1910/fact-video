// ---------- TRANG PHỤC TRUNG HOA (Tam Quốc) ----------
Object.assign(COS,{
 cn_zhuge:{body:'robe',main:'#e9e4d2',trim:'#2c4656',sash:'#2c4656',skin:'#e9cba3',head:'lunjin',hat:'#e9e4d2',hat2:'#2c4656',hair:'#17130f',hairS:'short',beard:'thin',w:1.05},
 cn_simayi:{body:'armor',main:'#2a2e44',trim:'#8a2a2a',sash:'#8a2a2a',skin:'#d8b088',head:'cnguan',hat:'#16161e',hat2:'#d8b040',hair:'#12100e',hairS:'short',beard:'short',legs:'#2a2e44',w:1.1},
 cn_zhanghe:{body:'armor',main:'#3a4a6a',trim:'#b8b8c0',sash:'#2a2a30',skin:'#d3a672',head:'cnhelm',hat:'#7a7e88',hat2:'#b0262a',hair:'#14100c',hairS:'short',beard:'short',legs:'#2a2a30',w:1.15},
 cn_wei:{body:'armor',main:'#2a3a6a',trim:'#b8b8c0',skin:'#d3a672',head:'cnhelm',hat:'#6a6e78',hat2:'#2a3a6a',hair:'#14100c',hairS:'short',legs:'#2a2a30',item:'spear',w:1.1},
 cn_shu:{body:'armor',main:'#5a7a3a',trim:'#c8b060',skin:'#d9b088',head:'cnhelm',hat:'#7a7e88',hat2:'#3a7a3a',hair:'#14100c',hairS:'short',legs:'#3a2a1a',item:'spear',w:1.1},
 cn_zhaoyun:{body:'armor',main:'#7a8a9a',trim:'#d8d8e0',sash:'#2a5a3a',skin:'#d9b088',head:'cnhelm',hat:'#9a9ea8',hat2:'#b0262a',hair:'#14100c',hairS:'short',legs:'#2a3a3a',item:'spear',w:1.12},
 cn_guo:{body:'robe',main:'#6a5a3a',trim:'#a88a4a',sash:'#3a2a1a',skin:'#dcb88e',head:'cnguan',hat:'#2a2a34',hat2:'#a88a4a',hair:'#1a1612',hairS:'short',beard:'short',w:1},
 cn_pei:{body:'robe',main:'#34465a',trim:'#8a8a94',sash:'#22222a',skin:'#e0bf98',head:'cnguan',hat:'#22222a',hat2:'#8a8a94',hair:'#d8d4cc',hairS:'short',beard:'long',w:1.02},
 cn_luo:{body:'robe',main:'#5a3a3a',trim:'#c9a13a',sash:'#3a2a1a',skin:'#dcb88e',head:'cnguan',hat:'#2a1a1a',hat2:'#c9a13a',hair:'#1a1612',hairS:'short',beard:'thin',w:1.02},
 cn_sweep:{body:'tunic',main:'#6a5a4a',skin:'#d3a672',head:'cap',hat:'#5a4a3a',hair:'#14100c',hairS:'short',legs:'#3a2a1a'}
});
const _gear1=_gear;
_gear=function(k,c,hy,s){const hat=c.hat||'#333',h2=c.hat2||hat;
 if(k==='cnguan'){g.save();g.fillStyle=hat;g.beginPath();g.ellipse(0,hy-17*s,5.8*s,6.4*s,0,0,7);g.fill();g.fillStyle=h2;g.fillRect(-7.5*s,hy-14*s,15*s,2.2*s);g.fillRect(-9*s,hy-17.6*s,18*s,.9*s);g.fillStyle=hat;g.fillRect(-11*s,hy-9.5*s,22*s,2.6*s);g.restore();return}
 if(k==='lunjin'){g.save();g.fillStyle=hat;g.beginPath();g.moveTo(-10.5*s,hy-8*s);g.quadraticCurveTo(-11.5*s,hy-27*s,-6*s,hy-33*s);g.quadraticCurveTo(0,hy-36*s,6*s,hy-33*s);g.quadraticCurveTo(11.5*s,hy-27*s,10.5*s,hy-8*s);g.quadraticCurveTo(0,hy-11*s,-10.5*s,hy-8*s);g.fill();g.strokeStyle='rgba(0,0,0,.22)';g.lineWidth=.5*s;for(let i=-2;i<=2;i++){g.beginPath();g.moveTo(i*3.4*s,hy-10*s);g.lineTo(i*2.8*s,hy-33*s);g.stroke()}g.fillStyle=h2;g.fillRect(-10.8*s,hy-9.6*s,21.6*s,1.6*s);g.restore();return}
 if(k==='cnhelm'){g.save();g.fillStyle=hat;g.beginPath();g.ellipse(0,hy-6*s,11.8*s,12*s,0,Math.PI,0);g.fill();g.fillRect(-11.8*s,hy-6.5*s,23.6*s,3*s);g.fillStyle='rgba(255,255,255,.2)';g.beginPath();g.ellipse(-3*s,hy-12*s,4*s,2*s,-.4,0,7);g.fill();g.fillStyle=h2;g.beginPath();g.moveTo(-1.2*s,hy-17.5*s);g.quadraticCurveTo(-4*s,hy-26*s,1*s,hy-23*s);g.quadraticCurveTo(4*s,hy-26*s,1.2*s,hy-17.5*s);g.fill();g.restore();return}
 _gear1(k,c,hy,s)};
