// Máy quay nhẹ: cắt góc thưa, đẩy vào chậm đều, điểm nhìn cố định mỗi góc (không bám theo rung của nhân vật)
window.CAMW=function(sc,u,f){const c=sc.cam;const uu=sc.u0!==undefined?sc.u0+(sc.u1-sc.u0)*u:u;if(!c)return f(uu);
 if(!sc._focus){let focus=[360,800];
  if(c.k!=='wide'){const F=[],o=window.fig;window.fig=function(x,y,s,op){if(s>=2)F.push([x,y,s]);return o.apply(this,arguments)};
   g.save();g.translate(1e5,1e5);try{f(sc.u0!==undefined?sc.u0:0)}catch(e){}g.restore();window.fig=o;
   if(F.length){F.sort((a,b)=>a[0]-b[0]);let q=c.k==='L'?F[0]:c.k==='R'?F[F.length-1]:F[(F.length-1)>>1];focus=[q[0],q[1]-70*q[2]]}}
  sc._focus=focus}
 const e=u*u*(3-2*u),z=c.z0+(c.z1-c.z0)*e;
 let cx=c.k==='wide'?360:sc._focus[0],cy=c.k==='wide'?660:sc._focus[1]+190;
 cx=Math.max(W/(2*z),Math.min(W-W/(2*z),cx));cy=Math.max(H/(2*z),Math.min(H-H/(2*z),cy));
 g.save();g.translate(W/2,H/2);g.scale(z,z);g.translate(-cx,-cy);f(uu);g.restore()};
