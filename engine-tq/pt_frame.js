(function(){
const WY=438;
window.ptChunks=function(tx){const MAX=38;
 const BRK=new Set(['là','thì','nên','bị','khỏi','ra','và','cho','để','còn','nhưng','vì','với','khi','rồi','chứ','mà','sang','từ','trong','ở']);
 const sp=(pt)=>{if(pt.length<=MAX)return[pt];const ws=pt.split(' ');let best=-1,bs=1e9;let acc=0;
  for(let k=1;k<ws.length;k++){const L=ws.slice(0,k).join(' ').length,R=pt.length-L-1;if(k<2||ws.length-k<2)continue;
   let sc=Math.abs(L-R);if(BRK.has(ws[k]))sc-=9;if(BRK.has(ws[k-1]))sc+=12;if(sc<bs){bs=sc;best=k}}
  if(best<0)best=Math.ceil(ws.length/2);return[...sp(ws.slice(0,best).join(' ')),...sp(ws.slice(best).join(' '))]};
 const parts=tx.split(/(?<=[,.!?])\s+/).filter(Boolean);const out=[];for(const p of parts)out.push(...sp(p));
 const m=[];for(const c of out){if(m.length&&(c.split(' ').length<3||m[m.length-1].split(' ').length<3)&&(m[m.length-1]+' '+c).length<=MAX+10)m[m.length-1]+=' '+c;else m.push(c)}return m};
function ptDeco(TL,t){
 g.fillStyle='#4a1814';g.fillRect(0,0,W,H);
 let gr=g.createLinearGradient(0,0,0,WY);gr.addColorStop(0,'#6a2018');gr.addColorStop(1,'#4a1814');g.fillStyle=gr;g.fillRect(0,0,W,WY);
 gr=g.createLinearGradient(0,WY+405,0,H);gr.addColorStop(0,'#4a1814');gr.addColorStop(1,'#33100d');g.fillStyle=gr;g.fillRect(0,WY+405,W,H-WY-405);
 g.fillStyle='#e8b84a';g.fillRect(0,WY-5,W,5);g.fillRect(0,WY+405,W,5);
 g.fillStyle='rgba(232,184,74,.18)';for(let i=0;i<9;i++){g.beginPath();g.arc(40+i*80,24+(i%2)*14,16,0,7);g.fill()}
 g.textAlign='center';g.fillStyle='#e8b84a';g.font='bold 30px "Noto Serif",serif';g.fillText('NẾP XƯA · PHONG TỤC VIỆT',W/2,78);
 g.fillStyle='rgba(232,184,74,.6)';g.fillRect(W/2-90,94,180,3);
 g.font='bold 34px "Noto Serif",serif';const L=wrap((TL.title||'').toUpperCase(),W-40);g.textBaseline='middle';g.lineJoin='round';
 L.forEach((l,i)=>{g.lineWidth=7;g.strokeStyle='rgba(30,8,6,.9)';g.strokeText(l,W/2,138+i*44);g.fillStyle='#fff3d6';g.fillText(l,W/2,138+i*44)});
 g.textBaseline='alphabetic';
}
function fullFrame(t){
 const TL=window.TL,S=1.6;const TRD={cut:0,fade:.3,giay:.5,lich:.5,cuon:.5,may:.6};
 const sc=TL.scenes.find(s=>t>=s.a&&t<s.b)||TL.scenes[TL.scenes.length-1];const ix=TL.scenes.indexOf(sc);
 const TR=sc.tr||'fade';let pv=null;if(ix>0&&t-sc.a<(TRD[TR]||0))pv=TL.scenes[ix-1];
 const drawF=(Sc,tt)=>{const U=Math.min(1,Math.max(0,(tt-Sc.a)/(Sc.b-Sc.a)));g.save();g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,720,1280);g.translate(360,640);g.scale(S,S);g.translate(-360,-202.5);const z=1+.03*U;g.translate(360,202);g.scale(z,z);g.translate(-360,-202);window.TM=tt;window.FULL=1;SCENES[Sc.scene](U,tt,Sc.p||{});window.FULL=0;g.restore()};
 const cp=(c)=>{c.width=720;c.height=1280;c.getContext('2d').drawImage(cv,0,0)};
 g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;
 if(pv){drawF(pv,t);window.XFO=window.XFO||document.createElement('canvas');cp(window.XFO)}
 drawF(sc,t);
 if(pv){window.XFN=window.XFN||document.createElement('canvas');cp(window.XFN);const k=Math.min(1,(t-sc.a)/TRD[TR]),e=1-Math.pow(1-k,3),HH=1280;
  g.save();g.setTransform(1,0,0,1,0,0);g.beginPath();g.rect(0,0,720,HH);g.clip();
  const zz=(y,ex)=>ex+Math.sin(y*.9)*12+((y/15)%2?6:-6);
  if(TR=='fade'){g.drawImage(window.XFO,0,0);g.globalAlpha=k;g.drawImage(window.XFN,0,0)}
  else if(TR=='giay'){g.drawImage(window.XFO,0,0);const ex=e*780-30;g.save();g.beginPath();g.moveTo(0,0);for(let y=0;y<=HH;y+=15)g.lineTo(zz(y,ex),y);g.lineTo(0,HH);g.closePath();g.clip();g.drawImage(window.XFN,0,0);g.restore();g.strokeStyle='#f1e2bd';g.lineWidth=9;g.beginPath();for(let y=0;y<=HH;y+=15){const x=zz(y,ex);y?g.lineTo(x,y):g.moveTo(x,y)}g.stroke()}
  else if(TR=='lich'){g.drawImage(window.XFN,0,0);const sx=1-e;if(sx>.01){g.save();g.scale(sx,1);g.drawImage(window.XFO,0,0);g.restore();g.fillStyle='rgba(42,24,16,'+(.4*e)+')';g.fillRect(0,0,720*sx,HH);g.fillStyle='rgba(42,24,16,'+(.3*(1-e))+')';g.fillRect(720*sx,0,26,HH)}}
  else if(TR=='cuon'){g.drawImage(window.XFO,0,0);const ey=e*HH;g.save();g.beginPath();g.rect(0,0,720,ey);g.clip();g.drawImage(window.XFN,0,0);g.restore();g.fillStyle='#8a5a32';g.fillRect(0,ey-10,720,20);g.strokeStyle='#2a1810';g.lineWidth=3;g.strokeRect(0,ey-10,720,20);g.fillStyle='#e8c86a';g.fillRect(0,ey-10,22,20);g.fillRect(698,ey-10,22,20)}
  else if(TR=='may'){const B=[[90,260,130],[260,620,150],[430,300,140],[600,720,130],[360,640,190],[650,200,120],[60,960,130],[520,1000,130],[200,1150,120],[620,1180,120],[360,120,130]];g.drawImage(k<.5?window.XFO:window.XFN,0,0);const a=k<.5?k*2:(1-k)*2;const R=(b)=>b[2]*(.4+.9*Math.min(1,a*1.2));B.forEach((b,i)=>{g.fillStyle='rgba(250,244,230,'+Math.min(1,a*1.4)+')';g.strokeStyle='rgba(42,24,16,'+Math.min(.8,a)+')';g.lineWidth=3;g.beginPath();g.arc(b[0],b[1]+Math.sin(i+k*3)*8,R(b),0,7);g.fill();g.stroke()});B.forEach((b,i)=>{g.fillStyle='rgba(250,244,230,'+Math.min(1,a*1.4)+')';g.beginPath();g.arc(b[0],b[1]+Math.sin(i+k*3)*8,R(b)-2,0,7);g.fill()})}
  g.restore()}
 g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;
 for(let i=0;i<TL.sent.length;i++){const[a,b0,tx]=TL.sent[i];const nx=TL.sent[i+1];const b=nx?nx[0]:b0+.6;if(t<a||t>=b)continue;const ch=window.ptChunks(tx);
  const tot=ch.reduce((x,c)=>x+c.length,0);let c0=a,txt=ch[ch.length-1];for(const c of ch){const e=c0+(b0-a)*c.length/tot;if(t<e){txt=c;break}c0=e}
  g.save();g.font='bold 50px "Noto Sans",sans-serif';g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';const L=wrap(txt,W-80);const y0=1090-(L.length-1)*34;
  let mw=0;L.forEach(l=>{mw=Math.max(mw,g.measureText(l).width)});g.fillStyle='rgba(20,6,4,.5)';const ph=L.length*68+10,pw=mw+56,py=y0-39;g.beginPath();g.roundRect?g.roundRect(W/2-pw/2,py,pw,ph,26):g.rect(W/2-pw/2,py,pw,ph);g.fill();
  L.forEach((l,k)=>{g.lineWidth=11;g.strokeStyle='rgba(20,6,4,.9)';g.strokeText(l,W/2,y0+k*68);g.fillStyle='#fff8e6';g.fillText(l,W/2,y0+k*68)});g.restore()}
 const f=Math.max(1-t/.25,1-(TL.total-t)/.7,0);if(f>0){g.fillStyle=`rgba(0,0,0,${f})`;g.fillRect(0,0,W,H)}
 return cv.toDataURL('image/jpeg',.9)}
window.frame=function(t){
 if(window.TL&&window.TL.full)return fullFrame(t);
 const TL=window.TL;ptDeco(TL,t);
 // nhãn đoạn
 let pi=-1;for(let i=0;i<TL.paras.length;i++){if(t>=TL.paras[i].s-.3&&t<TL.paras[i].e+.3){pi=i;break}}
 if(pi>=0&&TL.labs&&TL.labs[pi]){const lb=TL.labs[pi];g.font='bold 30px "Noto Sans",sans-serif';const w=g.measureText(lb).width+60;g.fillStyle='#e8b84a';g.beginPath();g.roundRect?g.roundRect(W/2-w/2,WY+405+36,w,52,26):g.rect(W/2-w/2,WY+405+36,w,52);g.fill();g.fillStyle='#4a1814';g.textAlign='center';g.textBaseline='middle';g.fillText(lb,W/2,WY+405+63);g.textBaseline='alphabetic'}
 // khung ngang giữa
 let sc=TL.scenes.find(s=>t>=s.a&&t<s.b)||TL.scenes[TL.scenes.length-1];
 const ix=TL.scenes.indexOf(sc);const TRD={cut:0,fade:.3,giay:.5,lich:.5,cuon:.5,may:.6,truot:.35};const TR0=sc.tr||((TL.fx&&ix%2==1)?'truot':'fade');let pv=null;if(ix>0&&t-sc.a<(TRD[TR0]||0))pv=TL.scenes[ix-1];
 window.XFO=window.XFO||document.createElement('canvas');window.XFO.width=720;window.XFO.height=405;
 const drawS=(S,tt)=>{const U=Math.min(1,Math.max(0,(tt-S.a)/(S.b-S.a)));g.save();g.translate(0,WY);g.beginPath();g.rect(0,0,720,405);g.clip();const z=1+.035*U;g.translate(360,202);g.scale(z,z);g.translate(-360,-202);window.TM=tt;SCENES[S.scene](U,tt,S.p||{});{const vg=g.createRadialGradient(360,202,170,360,202,470);vg.addColorStop(0,'rgba(60,20,10,0)');vg.addColorStop(1,'rgba(60,20,10,.28)');g.fillStyle=vg;g.fillRect(-40,-40,800,485)}g.restore()};
 if(pv){drawS(pv,t);window.XFO.getContext('2d').drawImage(cv,0,WY,720,405,0,0,720,405)}
 drawS(sc,t);
 if(pv&&TR0=='truot'){window.XFN=window.XFN||document.createElement('canvas');window.XFN.width=720;window.XFN.height=405;window.XFN.getContext('2d').drawImage(cv,0,WY,720,405,0,0,720,405);const k=Math.min(1,(t-sc.a)/.35),e=1-Math.pow(1-k,3);g.save();g.beginPath();g.rect(0,WY,720,405);g.clip();g.fillStyle='#2a0c08';g.fillRect(0,WY,720,405);g.drawImage(window.XFO,-e*720,WY);g.drawImage(window.XFN,720-e*720,WY);g.fillStyle='rgba(232,184,74,.9)';g.fillRect(720-e*720-4,WY,4,405);g.restore()}
 else if(pv&&TR0=='fade'){const a=1-(t-sc.a)/.3;g.save();g.globalAlpha=Math.max(0,a);g.drawImage(window.XFO,0,WY);g.restore()}
 else if(pv){const TR=TR0,k=Math.min(1,(t-sc.a)/TRD[TR]),e=1-Math.pow(1-k,3);window.XFN=window.XFN||document.createElement('canvas');window.XFN.width=720;window.XFN.height=405;window.XFN.getContext('2d').drawImage(cv,0,WY,720,405,0,0,720,405);
  g.save();g.beginPath();g.rect(0,WY,720,405);g.clip();g.translate(0,WY);
  const zz=(y,ex)=>ex+Math.sin(y*.9)*12+((y/15)%2?6:-6);
  if(TR=='giay'){g.drawImage(window.XFO,0,0);const ex=e*780-30;g.save();g.beginPath();g.moveTo(0,0);for(let y=0;y<=405;y+=15)g.lineTo(zz(y,ex),y);g.lineTo(0,405);g.closePath();g.clip();g.drawImage(window.XFN,0,0);g.restore();g.strokeStyle='#f1e2bd';g.lineWidth=9;g.beginPath();for(let y=0;y<=405;y+=15){const x=zz(y,ex);y?g.lineTo(x,y):g.moveTo(x,y)}g.stroke()}
  else if(TR=='lich'){g.drawImage(window.XFN,0,0);const sx=1-e;if(sx>.01){g.save();g.scale(sx,1);g.drawImage(window.XFO,0,0);g.restore();g.fillStyle='rgba(42,24,16,'+(.4*e)+')';g.fillRect(0,0,720*sx,405);g.fillStyle='rgba(42,24,16,'+(.3*(1-e))+')';g.fillRect(720*sx,0,26,405)}}
  else if(TR=='cuon'){g.drawImage(window.XFO,0,0);const ey=e*405;g.save();g.beginPath();g.rect(0,0,720,ey);g.clip();g.drawImage(window.XFN,0,0);g.restore();g.fillStyle='#8a5a32';g.fillRect(0,ey-8,720,16);g.strokeStyle='#2a1810';g.lineWidth=3;g.strokeRect(0,ey-8,720,16);g.fillStyle='#e8c86a';g.fillRect(0,ey-8,18,16);g.fillRect(702,ey-8,18,16)}
  else if(TR=='may'){const B=[[90,110,110],[260,300,120],[430,120,120],[600,290,110],[360,200,160],[650,90,100],[60,320,100],[520,210,90]];g.drawImage(k<.5?window.XFO:window.XFN,0,0);const a=k<.5?k*2:(1-k)*2;const R=(i,b)=>b[2]*(.4+.9*Math.min(1,a*1.2));B.forEach((b,i)=>{g.fillStyle='rgba(250,244,230,'+Math.min(1,a*1.4)+')';g.strokeStyle='rgba(42,24,16,'+Math.min(.8,a)+')';g.lineWidth=3;g.beginPath();g.arc(b[0],b[1]+Math.sin(i+k*3)*8,R(i,b),0,7);g.fill();g.stroke()});B.forEach((b,i)=>{g.fillStyle='rgba(250,244,230,'+Math.min(1,a*1.4)+')';g.beginPath();g.arc(b[0],b[1]+Math.sin(i+k*3)*8,R(i,b)-2,0,7);g.fill()})}
  g.restore()}

 // thẻ điểm nhấn (phân tích) ở khung trên
 {let hl=null,hs=sc;for(let q=ix;q>=0;q--){if(window.PT_HL&&window.PT_HL[TL.scenes[q].scene]){hl=window.PT_HL[TL.scenes[q].scene];hs=TL.scenes[q];break}}if(hl){const k=Math.min(1,(t-hs.a)/.3);const ease=1-Math.pow(1-k,3);g.save();g.translate(W/2,310);g.scale(.85+.15*ease,.85+.15*ease);g.globalAlpha=ease;
  g.font='900 46px "Noto Serif",serif';const L2=wrap(hl,W-110);const hh=Math.max(2,L2.length)*58+44;
  g.fillStyle='#b82a1e';g.strokeStyle='#e8b84a';g.lineWidth=6;g.beginPath();g.roundRect?g.roundRect(-W/2+30,-hh/2,W-60,hh,22):g.rect(-W/2+30,-hh/2,W-60,hh);g.fill();g.stroke();
  g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff3d6';L2.forEach((l,i)=>g.fillText(l,0,-(L2.length-1)*29+i*58));g.restore()}}
 // phụ đề
 for(let i=0;i<TL.sent.length;i++){const[a,b0,tx]=TL.sent[i];const nx=TL.sent[i+1];const b=nx?nx[0]:b0+.6;if(t<a||t>=b)continue;const ch=window.ptChunks(tx);
  const tot=ch.reduce((x,c)=>x+c.length,0);let c0=a,txt=ch[ch.length-1];for(const c of ch){const e=c0+(b0-a)*c.length/tot;if(t<e){txt=c;break}c0=e}
  g.save();g.font='bold 50px "Noto Sans",sans-serif';g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';const L=wrap(txt,W-80);const y0=WY+405+222-(L.length-1)*34;
  if(TL.fx){let mw=0;L.forEach(l=>{mw=Math.max(mw,g.measureText(l).width)});g.fillStyle='rgba(20,6,4,.55)';const ph=L.length*68+10,pw=mw+56,py=y0-39;g.beginPath();g.roundRect?g.roundRect(W/2-pw/2,py,pw,ph,26):g.rect(W/2-pw/2,py,pw,ph);g.fill()}
  L.forEach((l,k)=>{g.lineWidth=11;g.strokeStyle='rgba(20,6,4,.9)';g.strokeText(l,W/2,y0+k*68);g.fillStyle='#fff8e6';g.fillText(l,W/2,y0+k*68)});g.restore()}
 // nguồn
 if(false&&TL.src){g.fillStyle='rgba(255,240,210,.75)';g.font='22px "Noto Sans",sans-serif';g.textAlign='center';const L=wrap(TL.src,W-60);L.forEach((l,k)=>g.fillText(l,W/2,H-70+k*28))}
 // thanh tiến độ
 {const bw=W-160,bx=80,by=H-74;g.fillStyle='rgba(232,184,74,.22)';g.fillRect(bx,by,bw,8);g.fillStyle='#e8b84a';g.fillRect(bx,by,bw*Math.min(1,t/TL.total),8);g.fillStyle='rgba(232,184,74,.75)';g.font='bold 22px "Noto Serif",serif';g.textAlign='center';g.fillText('NẾP XƯA',W/2,by+38)}
 // kết
 {const pe=TL.paras[TL.paras.length-1].e;if(t>pe+.3){const a=Math.min(1,(t-pe-.3)/.8);g.fillStyle=`rgba(40,10,8,${.85*a})`;g.fillRect(0,0,W,H);g.globalAlpha=a;g.textAlign='center';g.fillStyle='#e8b84a';g.font='bold 54px "Noto Serif",serif';g.fillText('NẾP XƯA',W/2,H/2-30);g.font='36px "Noto Serif",serif';g.fillStyle='#f4e8d0';g.fillText('Phong tục Việt · '+(TL.title||''),W/2,H/2+40);g.globalAlpha=1}}
 const f=Math.max(1-t/.25,1-(TL.total-t)/.7,0);if(f>0){g.fillStyle=`rgba(0,0,0,${f})`;g.fillRect(0,0,W,H)}
 return cv.toDataURL('image/jpeg',.9)};
})();
