// The thread on the home page: one cord that runs the length of the page. It starts at the headline's full stop,
// runs in the margins and the gaps between the work and its drawings, ties a loose tangle beside Connections,
// becomes the rules of the process list, and ends in a knot beside the closing line. It is laid out from the
// page's own elements every frame, so it scrolls with the content; only the part on screen is drawn.
(function(){
var cv=document.getElementById('rope3');if(!cv||!window.LooseRope)return;
var INK=[.2,.2,.19],PAPER=[.9,.89,.85],Q=function(s,r){return (r||document).querySelector(s)},QA=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
var U,sy,W,H,pl,sway=8;
function R(e){if(!e)return null;var r=e.getBoundingClientRect();return {l:r.left,r:r.right,t:r.top+sy,b:r.bottom+sy,w:r.width,h:r.height}}
function bez(a,b,c,d,t){var u=1-t;return u*u*u*a+3*u*u*t*b+3*u*t*t*c+t*t*t*d}
function P(x,y,z){pl.push(x,y,z||0)}
function last(){return [pl[pl.length-3],pl[pl.length-2]]}
// a smooth turn from where the thread is to (x,y): leaves straight down, arrives along the given direction
function go(x,y,dx,dy,n){var a=last(),x0=a[0],y0=a[1],k=Math.max(40,Math.min(160,Math.abs(y-y0)*.5+Math.abs(x-x0)*.25)),m=pl.length;n=n||24;
  var ex=0,ey=1;if(m>=6){ex=x0-pl[m-6];ey=y0-pl[m-5];var el=Math.sqrt(ex*ex+ey*ey)||1;ex/=el;ey/=el}
  var k1=Math.min(k,Math.sqrt((x-x0)*(x-x0)+(y-y0)*(y-y0))*.45);
  for(var i=1;i<=n;i++){var t=i/n;P(bez(x0,x0+ex*k1,x-(dx||0)*k1,x,t),bez(y0,y0+ey*k1,y-(dy===undefined?1:dy)*k1,y,t),Math.sin(t*Math.PI)*.18)}}
function down(x,y1,now){var a=last(),y=a[1],x0=a[0];for(y+=22;y<y1;y+=22){var m=Math.min(1,(y-a[1])/120);P(x0+(x-x0)*m+Math.sin(y*.006+now*.0007)*sway*m,y,Math.sin(y*.004)*.12)}P(x,y1)}
function across(x1,y,now){var a=last(),x=a[0],s=x1>x?1:-1;for(x+=22*s;(x1-x)*s>0;x+=22*s)P(x,y+Math.sin(x*.011+now*.001)*4,.15*Math.sin(x*.006+now*.0007));P(x1,y)}
function dot(h){var w=document.createTreeWalker(h,NodeFilter.SHOW_TEXT),n,lst=null;while(n=w.nextNode())if(n.textContent.trim())lst=n;if(!lst)return null;
  var i=lst.textContent.lastIndexOf('.');if(i<0)return null;var r=document.createRange();r.setStart(lst,i);r.setEnd(lst,i+1);var b=r.getBoundingClientRect();return {l:b.left,r:b.right,t:b.top+sy,b:b.bottom+sy}}
function trefoil(cx,cy,sc,ry,rx,u){var x=Math.sin(u)+2*Math.sin(2*u),y=Math.cos(u)-2*Math.cos(2*u),z=-Math.sin(3*u);
  var x1=x*Math.cos(ry)+z*Math.sin(ry),z1=-x*Math.sin(ry)+z*Math.cos(ry),y1=y*Math.cos(rx)-z1*Math.sin(rx),z2=y*Math.sin(rx)+z1*Math.cos(rx);return [cx+x1*sc,cy-y1*sc,z2*sc]}
function layout(now){
  pl=[];var wide=W>820,wr=R(Q('#statement .wrap'))||{l:16,r:W-16},mR=wide?W-Math.max(10,wr.l*.5):W-7,mL=wide?W-mR:mR;sway=wide?8:2;
  // 1. the loose end hangs off the headline's full stop, runs under the headline to the gap beside the copy, then down
  var hc=R(Q('#hcard')),h1=Q('#hcard h1'),d=h1&&dot(h1),sub=R(Q('#hcard .sub'));
  if(!d||!hc)return false;
  var gx=mR;if(wide){var cr=0;QA('#hcard .sub, #hcard .hbtns, #hcard .hproof, #hcard .heyebrow').forEach(function(e){var r=R(e);if(r)cr=Math.max(cr,r.r)});
      var f=R(Q('#hfeed')),t=R(Q('#htoast')),fl=Math.min(f?f.l:W,t?t.l:W);if(cr&&fl<W)gx=(cr+fl)/2}
  var y0=sub?(R(h1).b+sub.t)/2:d.b+16,cx0=(d.l+d.r)/2;
  P(cx0,d.b-6);P(cx0+3,y0-8);P(cx0+14,y0);
  across(gx-50,y0,now);go(gx,y0+70,0,1,12);down(gx,hc.b-30,now);
  // 2. out of the hero and down the left margin to the studio steps, then along the line above them
  var st=R(Q('#statement')),ss=R(Q('.ststeps'));
  go(mL,st.t+80,0,1,30);
  if(ss&&wide){down(mL,ss.t-90,now);go(mL+70,ss.t,-1,0,14);across(mR-70,ss.t,now);go(mR,ss.t+70,0,1,14)}
  // 3. Work: in the gap between each case's text and its drawing
  var cs=QA('#work .case'),g=[];
  cs.forEach(function(c){var v=R(Q('.cviz',c)),tx=null;[].forEach.call(c.children,function(ch){if(!ch.classList.contains('cviz')&&!tx)tx=R(ch)});var r=R(c);if(!v||!tx)return;
    var x=v.l>tx.r+20?(tx.r+v.l)/2:(v.r<tx.l-20?(v.r+tx.l)/2:mR);g.push([x,r.t,r.b])});
  if(g.length){down(mR,g[0][1]-130,now);go(g[0][0],g[0][1]+20,0,1,24);
    for(var i=0;i<g.length;i++){down(g[i][0],g[i][2]-40,now);if(g[i+1])go(g[i+1][0],g[i+1][1]+40,0,1,24)}}
  // 4. Services: under the three cards, across the panel
  var of=R(Q('#services .offer')),an=R(Q('#services .anynote'));
  if(of&&wide){var uy=an?(of.b+an.t)/2:of.b+24;go(mL,R(Q('#services')).t+60,0,1,30);down(mL,uy-80,now);go(mL+70,uy,-1,0,14);across(mR-70,uy,now);go(mR,uy+60,0,1,14)}
  // 5. Connections: a loose tangle beside the heading, then on down the right margin
  var ch=R(Q('#connections h2'));
  if(ch){var cx=wide?Math.max(ch.r+150,W*.72):W-34,cy=wide?ch.t+ch.h*.45:ch.t-50,k=wide?Math.min(120,W*.09):24,r=now*.00022;
    down(mR,cy-k*1.8,now);
    var tg=[];for(var j=0;j<=300;j++){var u=j/300*Math.PI*2+.6,x=.62*Math.sin(2*u+.3)+.24*Math.sin(7*u),y=.52*Math.sin(3*u+1.1)+.2*Math.cos(11*u),z=.42*Math.sin(5*u)+.16*Math.cos(13*u);
      tg.push([cx+(x*Math.cos(r)-z*Math.sin(r))*k,cy-y*k,(x*Math.sin(r)+z*Math.cos(r))*k*U.px])}
    go(tg[0][0],tg[0][1],0,1,20);tg.forEach(function(p){P(p[0],p[1],p[2])});go(mR,cy+k*2.4,0,1,20)}
  // 6. Commitments: across the top of the panel to the left margin
  var cl=R(Q('#commitments .lab')),cm=R(Q('#commitments'));
  if(cl&&cm&&wide){var ay=(cm.t+cl.t)/2;down(mR,ay-80,now);go(mR-70,ay,-1,0,14);across(mL+70,ay,now);go(mL,ay+60,0,1,14)}
  // 7. Process: the thread becomes the rules between the steps
  var li=QA('#process .how li');
  if(li.length){var hw=R(Q('#process .how')),x0=hw.l,x1=hw.r,lp=R(li[0]),s0=wide?0:1;down(wide?mL:mR,lp.t-44,now);if(wide)go(x0,lp.t,-1,0,12);else go(x1,lp.t,1,0,12);
    li.forEach(function(e,j){var b=R(e),y=b.t,nb=li[j+1]?R(li[j+1]).t:b.b,ra=(nb-y)/2,rt=(j+s0)%2===0,a=rt?x1:x0,side=rt?1:-1;
      across(a,y,now);
      if(li[j+1]){var room=side>0?(W-x1)-16:x0-16,rr=Math.min(ra,Math.max(6,room));for(var s=1;s<16;s++){var an2=Math.PI*s/16;P(a+side*Math.sin(an2)*rr,y+ra-Math.cos(an2)*ra,Math.sin(an2)*.2)}P(a,nb)}});
    var lb=R(li[li.length-1]);go((li.length+(wide?0:1))%2?mR:mL,lb.b+60,0,1,16)}
  // 8. down to the closing section, where the thread ties itself into a knot and ends
  var kh=R(Q('#contact h2')),kw=R(Q('#contact .wrap'))||R(Q('#contact'));
  if(kh){var side2=last()[0]>W/2?mR:mL,kx=wide?kw.l+kw.w*.74:W-40,ky=wide?kh.t+kh.h*.9:kh.t-60,sc=wide?Math.min(W*.06,64):18,ry=now*.00025,rx=.45;
    down(side2,ky+sc*3.4,now);var k0=trefoil(kx,ky,sc,ry,rx,Math.PI*1.5);go(k0[0],k0[1],-1,0,30);
    for(var q=0;q<=320;q++){var tp=trefoil(kx,ky,sc,ry,rx,Math.PI*1.5+q/320*Math.PI*2*1.02);P(tp[0],tp[1],tp[2]*U.px)}}
  return true}
var DARK=['#hcard','#services','#commitments','#contact','.ft'];
function shape(now,u){U=u;W=U.W;H=U.H;sy=scrollY;if(!layout(now))return null;
  var n=pl.length/3,top=sy-H*.35,bot=sy+H*1.35,i0=-1,i1=-1,i,j;
  for(i=0;i<n;i++){var y=pl[i*3+1];if(y>top&&y<bot){if(i0<0)i0=i;i1=i}}
  if(i0<0)return null;i0=Math.max(0,i0-1);i1=Math.min(n-1,i1+1);
  var off=0;for(i=1;i<=i0;i++){var dx=pl[i*3]-pl[i*3-3],dy=pl[i*3+1]-pl[i*3-2];off+=Math.sqrt(dx*dx+dy*dy)}
  var o=[];for(i=i0;i<=i1;i++)o.push(U.X(pl[i*3]),U.Y(pl[i*3+1]-sy),pl[i*3+2]);
  var Pp=U.resample(o),N=U.N,k=new Float32Array(N),dk=DARK.map(function(s){return R(Q(s))}).filter(Boolean),hW=U.hW,hH=U.hH;
  for(i=0;i<N;i++){var x=(Pp[i*3]/hW+1)/2*W,yy=(1-Pp[i*3+1]/hH)/2*H+sy;for(j=0;j<dk.length;j++){var r=dk[j];if(x>=r.l&&x<=r.r&&yy>=r.t&&yy<=r.b){k[i]=1;break}}}
  var k2=new Float32Array(N);for(i=0;i<N;i++){var s=0,c=0;for(j=-2;j<=2;j++){var m=i+j;if(m>=0&&m<N){s+=k[m];c++}}k2[i]=s/c}
  return {P:Pp,col:INK,col2:PAPER,k:k2,off:off/(4.6*3.2),alpha:1}}
LooseRope(cv,{shape:shape,radius:4.6,N:420});
})();
