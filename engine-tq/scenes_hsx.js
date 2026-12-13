// ===== HÁN SỞ tập 2–11: bộ dựng cảnh theo khai báo =====
const HC={hv:'cn_lubu',lb:'cn_liubei',pt:'cn_xuyou',tl:'cn_zhuge',ht:'cn_xiahoudun',hb:'cn_simayi',pk:'cn_zhangfei',th:'cn_lusu',hx:'cn_zhouyu',ha:'cn_xuchu',tc:'cn_kongrong',so:'cn_wei',han:'cn_shu',kid:'cn_boy',guest:'cn_guest',lady:'cn_lady',maid:'cn_maid',doc:'cn_doctor',gen:'cn_zhangliao',sage:'cn_pangtong',chief:'cn_huanggai'};
const HBG={
 night:(t)=>{cnNight11(t,60);cnGround(1070,'night')},
 dusk:(t)=>{cnSky('dusk',t);cnGround(1060,'dusk')},
 day:(t)=>{cnSky('day',t);cnGround(1060,'day');cnMtn6(720,'#7a8a7a',90,3,t)},
 room:(t)=>{cnRoom(t);cnPillars()},
 hall:(t)=>{cnRoom(t);cnLantern(360,300,1.2,t);cnPillars()},
 river:(t)=>{cnSky('dusk',t);cnWater(880,'night')},
 riverday:(t)=>{cnSky('day',t);cnWater(900,'day')},
 wall:(t)=>{cnSky('day',t);cnWall6(1000,t)},
 dark:(t)=>{g.fillStyle='#14100c';g.fillRect(0,0,720,1280);glow(360,700,380,'120,90,50',.25)},
 paper:(t)=>{g.fillStyle='#d8c58a';g.fillRect(0,0,720,1280);g.fillStyle='rgba(120,90,40,.12)';for(let i=0;i<30;i++)g.fillRect((i*97)%720,(i*211)%1280,160,3)},
 stage:(t)=>{hsStageBG(t,1,0);hsFloorLight()},
 camp:(t)=>{cnNight11(t,60);cnGround(1070,'night');cnTent6(120,1000,2,'#4a4a5a');cnTent6(600,1010,2.2,'#5a4a4a');cnTorch6(330,1050,t,1.2)},
 campday:(t)=>{cnSky('day',t);cnGround(1060,'day');cnTent6(130,1000,2,'#7a6a5a');cnTent6(590,1010,2.2,'#8a6a5a')},
 field:(t)=>{cnSky('dusk',t);cnGround(1060,'dusk');cnMtn6(700,'#5a4a4a',80,3,t)},
};
const HOP={
 tent:(a)=>cnTent6(a[0],a[1],a[2]||2,a[3]||'#4a4a5a'),
 torch:(a,t)=>cnTorch6(a[0],a[1],t,a[2]||1),
 fire:(a,t)=>cnFire6(a[0],a[1],a[2]||1,t),
 banner:(a,t)=>cnBanner(a[0],a[1],a[2]||1,a[3]||'#b02a2a',t),
 gate:(a,t,u)=>cnGate13(a[0],a[1],a[2]||1,a[3]!=null?a[3]:u>.5),
 boat:(a,t)=>cnBoat7(a[0],a[1],a[2]||1,t,0),
 cup:(a)=>cnCup9(a[0],a[1],a[2]||2),
 jar:(a)=>cnJar9(a[0],a[1],a[2]||2),
 sword:(a,t)=>cnSword15(a[0],a[1],a[2]+Math.sin(t*4)*(a[4]||0),a[3]||60,a[5]||2),
 hsword:(a,t)=>hsSword(a[0],a[1],a[2]+Math.sin(t*5)*(a[4]||0),a[3]||150),
 halberd:(a)=>cnHalberd9(a[0],a[1],a[2]||1,a[3]),
 bow:(a)=>cnBow(a[0],a[1],a[2]||2,a[3]||1),
 volley:(a,t)=>cnVolley(t,a[0],a[1],a[2],a[3],a[4]||14),
 drum:(a,t)=>cnDrum13(a[0],a[1],a[2]||1,t,1),
 cart:(a,t)=>cnCart9(a[0],a[1],a[2]||1,t),
 chest:(a,t,u)=>cnChest12(a[0],a[1],a[2]||1,u>.4),
 pot:(a,t)=>cnPot10(a[0],a[1],a[2]||1,t),
 mound:(a)=>cnMound18(a[0],a[1],a[2]||2),
 bridge:(a)=>cnBridge12(a[0],a[1],a[2]||2),
 bamboo:(a,t)=>cnBamboo6(a[0],a[1],a[2]||1,t),
 pine:(a)=>cnPine6(a[0],a[1],a[2]||1.5),
 hut:(a)=>cnHut5(a[0],a[1],a[2]||1,0),
 smoke:(a,t)=>cnSmoke6(a[0],a[1],t,a[2]||10,a[3]),
 snow:(a,t)=>cnSnow5(t,a[0]||60),
 dust:(a,t)=>cnDust(a[0],a[1],t,a[2]||8,a[3]||1.5),
 lamp:(a,t)=>cnLamp9(a[0],a[1],a[2]||2,t,1),
 candle:(a,t)=>cnCandle(a[0],a[1],t),
 desk:(a)=>cnDesk11(a[0],a[1],a[2]||300),
 fence:(a)=>cnFence8(a[0],a[1],a[2]),
 army:(a,t,u)=>cnArmy(a[0],a[1],u,t,a[2]||1,a[3]||2,a[4]||5,a[5]||1.4,a[6]||'cn_wei',a[7]||[]),
 notes:(a,t,u)=>hsNotes(t,u),
 glow:(a)=>glow(a[0],a[1],a[2],a[3]||'255,200,120',a[4]||.3),
 moon:(a)=>{glow(a[0],a[1],a[2]*3,'255,230,170',.3);g.fillStyle='#f2e6c2';g.beginPath();g.arc(a[0],a[1],a[2],0,7);g.fill()},
 sun:(a)=>{glow(a[0],a[1],a[2]*3,'255,200,110',.4);g.fillStyle='#f6d58a';g.beginPath();g.arc(a[0],a[1],a[2],0,7);g.fill()},
 tint:(a)=>{g.fillStyle=a[0];g.fillRect(0,0,720,1280)},
 rect:(a)=>{g.fillStyle=a[4];g.fillRect(a[0],a[1],a[2],a[3])},
 text:(a,t,u)=>{const p=hk(0,.25,u);g.save();g.textAlign='center';g.globalAlpha=Math.min(1,p*3);g.fillStyle=a[4]||'#fff';g.strokeStyle='rgba(30,16,8,.92)';g.lineWidth=Math.max(5,a[3]/7);g.font='bold '+a[3]+'px '+(a[5]||'serif');const sc=1+.1*Math.sin(Math.min(1,p)*Math.PI);g.translate(a[1],a[2]);g.scale(sc,sc);g.strokeText(a[0],0,0);g.fillText(a[0],0,0);g.restore()},
 slip:(a,t,u)=>{const x0=a[0],y0=a[1],w=a[2],h=a[3];g.fillStyle='#ead9a6';g.fillRect(x0,y0,w,h);g.fillStyle='#6a4524';g.fillRect(x0-12,y0-10,w+24,20);g.fillRect(x0-12,y0+h-10,w+24,20);hsColumns(x0,y0,w,h,a[4]||3,'rgba(40,24,10,.82)',Math.floor(w/32))},
 redslip:(a,t,u)=>{const k=hk(.1,.8,u);g.save();g.beginPath();g.rect(a[0],a[1],a[2]*k,a[3]);g.clip();hsColumns(a[0]+6,a[1]+4,a[2]*.7,a[3]-8,a[4]||9,'rgba(176,38,42,.85)',Math.floor(a[2]*.7/30));g.restore()},
 tomb:(a)=>{const x=a[0],y=a[1];g.fillStyle='#4a3a28';g.beginPath();g.ellipse(x,y,180,64,0,Math.PI,0);g.fill();g.fillStyle='#8a8a90';g.fillRect(x-30,y-250,60,200);g.fillRect(x-44,y-262,88,20)},
 rubble:(a,t,u)=>{g.fillStyle='#5a4a3a';for(let i=0;i<14;i++){g.beginPath();g.ellipse(a[0]+((i*83)%a[2]),a[1]+((i*37)%50),30+(i%4)*10,14+(i%3)*5,0,0,7);g.fill()}},
 ruin:(a,t,u)=>{const x=a[0],y=a[1];g.fillStyle='#6a5a48';g.fillRect(x-170,y-60,340,60);for(let i=0;i<5;i++)g.fillRect(x-150+i*70,y-60-((i*53)%140)-40,26,((i*53)%140)+40);g.fillStyle='#8a7a62';g.fillRect(x-190,y-4,380,10)},
 pit:(a,t,u)=>{const x=a[0],y=a[1],w=a[2];g.fillStyle='#1a1008';g.beginPath();g.ellipse(x,y,w,w*.22,0,0,7);g.fill();g.fillStyle='#4a3a28';g.beginPath();g.ellipse(x,y-4,w,w*.2,0,Math.PI,0);g.fill()},
 flag:(a,t)=>cnBanner(a[0],a[1],a[2]||1,a[3]||'#b02a2a',t),
 crowd:(a,t)=>{for(let i=0;i<a[3];i++){const x=a[0]+i*a[2],y=a[1]+(i%2)*18;fig(x,y,a[4]||1.8,{cos:a[5]||'cn_guest',emo:'neutral',tt:t+i,face:a[6]||1,talk:i%3===0?1:0})}},
 jade:(a,t)=>{glow(a[0],a[1],a[2]*3,'120,230,160',.35);g.strokeStyle='#7fd6a0';g.lineWidth=a[2]*.45;g.beginPath();g.arc(a[0],a[1],a[2],0,7);g.stroke()},
 shield:(a,t)=>{g.fillStyle='#5a3a22';g.beginPath();g.ellipse(a[0],a[1],a[2]*.8,a[2],0,0,7);g.fill();g.strokeStyle='#c9a24a';g.lineWidth=6;g.stroke();g.fillStyle='#c9a24a';g.beginPath();g.arc(a[0],a[1],a[2]*.18,0,7);g.fill()},
 horse:(a,t,u)=>{const x=a[0],y=a[1],s=a[2]||1,f=a[3]||1;g.save();g.translate(x,y+Math.abs(Math.sin(t*8))*-8*s);g.scale(f*s,s);g.fillStyle='#4a3020';g.beginPath();g.ellipse(0,-90,90,42,0,0,7);g.fill();g.beginPath();g.ellipse(86,-130,34,22,-.6,0,7);g.fill();g.fillRect(52,-120,26,50);g.fillStyle='#2a1a10';for(const dx of [-60,-30,40,70]){g.fillRect(dx,-60,12,60+Math.sin(t*8+dx)*10)}g.restore()},
 road:(a,t)=>{g.fillStyle='rgba(120,95,60,.55)';g.beginPath();g.moveTo(300,700);g.lineTo(420,700);g.lineTo(720,1280);g.lineTo(0,1280);g.fill()},

};
function hsRun(sp,u,t){
 (HBG[sp.bg]||HBG.night)(t,u);
 for(const o of (sp.pre||[]))HOP[o[0]]&&HOP[o[0]](o.slice(1),t,u);
 for(const f of (sp.f||[])){const [c,x,y,s,emo,op]=f;const o=Object.assign({cos:HC[c]||c,emo:emo||'neutral',tt:t,face:1},op||{});
  let X=x;if(o.mx!=null)X=lerp(x,o.mx,ease(u));delete o.mx;
  if(o.fall){g.save();g.translate(X,y);g.rotate(-1.4*ease(hk(.2,.8,u)));g.translate(-X,-y);fig(X,y,s,o);g.restore()}
  else if(o.bob){fig(X,y+Math.abs(Math.sin(t*6))*-8,s,o)}
  else fig(X,y,s,o)}
 for(const o of (sp.post||[]))HOP[o[0]]&&HOP[o[0]](o.slice(1),t,u);
 vignette(sp.vg!=null?sp.vg:.45)}
function hsRunU(sp,u,t){if(sp.pt)return ptRun(sp,u,t);if(sp.use)return SCENES[sp.use](u,t);return hsRun(sp,u,t)}
window.HSX_SET=function(list){list.forEach((sp,i)=>{SCENES[sp.id||('hsx'+i)]=(u,t)=>hsRunU(sp,u,t)})};
