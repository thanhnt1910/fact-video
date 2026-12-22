CH.me={hip:-136,tor:134,neck:76,r:66,sw:34,bw:42,al:[70,64],ll:[63,61],aw:26,lw:30,skin:'#e8b487',shirt:'#7a5138',sl:1,pants:'#2c2830',pl:1,shoe:null,hair:'#2c1c16'};
{const h0=hair;hair=function(k,C,f){if(k=='me'){if(!f){el(-C.r*.72,-C.r*.7,29,26,C.hair)}else h0('ba',C,1);return}h0(k,C,f)}}
// lửa: gốc (0,0), cao h
function lua(x,y,s,q=1,xanh=0){if(q<=.02)return;at(x,y,[s*(.7+.3*q),s*q],()=>{const f=(w,h,col,k)=>{const a=sin(NOW*9+k)*w*.16,b=sin(NOW*13+k*2)*h*.07;shp(()=>{c.moveTo(-w,0);c.bezierCurveTo(-w*1.25,-h*.45,-w*.35+a,-h*.5,-w*.12+a,-h-b);c.bezierCurveTo(w*.25+a,-h*.72,w*.5,-h*.6,w*.52+a*.4,-h*.82+b);c.bezierCurveTo(w*1.3,-h*.4,w*1.1,-h*.1,w,0);c.quadraticCurveTo(0,h*.12,-w,0);c.closePath()},col,k?0:7)};
 if(xanh){f(60,90,'#3f8ff0',0);f(34,54,'#a8dcff',3)}else{f(62,150,'#f0562a',0);f(42,104,'#ff9b2e',3);f(22,60,'#ffe169',5)}})}
// quầng sáng ấm
function quang(x,y,r,a=.5,col='255,150,50'){const v=a*(.9+.1*sin(NOW*7)+.05*sin(NOW*17));const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(${col},${v})`);g.addColorStop(1,`rgba(${col},0)`);c.save();c.globalCompositeOperation='screen';c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.restore()}
// cục than: q độ đỏ 0..1
function than(x,y,s,q=1,r=0){at(x,y,s,()=>{const g=q*(.86+.14*sin(NOW*5+x)),col=mix('#4a4442','#f2482a',g);poly([[-30,8],[-24,-16],[-4,-25],[20,-19],[32,2],[20,18],[-12,20]],col,6);poly([[-15,2],[-10,-12],[4,-15],[14,-4],[4,8]],mix('#5e5654','#ff9a3a',g),0);if(q>.4){line([[-22,-2],[-9,5],[2,-3],[16,9]],4,mix('#5e5654','#ffe08a',g))}else{el(6,-12,9,4,'#a19a96',0)}},r)}
function dongThan(x,y,s,q=1){[[-62,6,.9],[60,8,.9],[-22,14,1.05],[24,16,1],[-38,-18,.85],[34,-16,.9],[0,-32,1]].forEach((p,i)=>than(x+p[0]*s,y+p[1]*s,p[2]*s,q,i*.7))}
function kieng(x,y,s){at(x,y,s,()=>{for(const q of[-1,1])limb([[q*92,-118],[q*112,14]],12,'#4b4a50',6);limb([[0,-112],[0,-86]],10,'#3c3b41',5);el(0,-120,104,20,null,22,0,OL);el(0,-120,104,20,null,11,0,'#5d5c64')})}
