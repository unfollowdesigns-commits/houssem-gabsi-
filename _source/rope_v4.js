(function(){var X,Y,ss,curve,resample,px,W,H,hW,hH,N;
var q=function(s){return document.querySelector(s)},T0=performance.now();

// the shapes, one per chapter stage
var S={
 hang:function(t){var d=q('.c0 .dot').getBoundingClientRect(),ax=X(d.left+d.width*.42),ay=Y(d.bottom-d.height*.16);
   var xe=W<820?X(W-9):ax;return curve(function(u){var sw=Math.sin(t*.0007+u*2.6)*.10*u*(W<820?.15:1),m=ss(0,.22,u);return [ax+(xe-ax)*m+sw+u*u*(W<820?0:.12),ay-u*(ay+hH*1.25),Math.sin(t*.0005+u*4)*.18*u]})},
 tangle:function(t,p){var cx=X(W*.74),cy=Y(H*.52),k=Math.min(1,hW/1.9)*1.05,r=t*.00018+p*2.2;
   return curve(function(u){u*=Math.PI*2;var x=.62*Math.sin(2*u+.3)+.24*Math.sin(7*u),y=.52*Math.sin(3*u+1.1)+.2*Math.cos(11*u),z=.42*Math.sin(5*u)+.16*Math.cos(13*u);
     return [cx+(x*Math.cos(r)-z*Math.sin(r))*k,cy+y*k,(x*Math.sin(r)+z*Math.cos(r))*k]})},
 rows:function(t){var li=[].slice.call(document.querySelectorAll('.tangle li')),pl=[];
   li.forEach(function(e,j){var b=e.getBoundingClientRect(),y=Y(b.bottom-2),x0=X(b.left-8),x1=X(Math.min(W-8,b.left+b.width+8)),ra=(li[j+1]?(Y(b.bottom-2)-Y(li[j+1].getBoundingClientRect().bottom-2))/2:0);
     var a=j%2?x1:x0,c=j%2?x0:x1;pl.push(a,y,0,c,y,0);
     if(ra>0)for(var s=1;s<12;s++){var an=Math.PI*s/12;pl.push(c+(j%2?-1:1)*Math.sin(an)*ra,y-ra+Math.cos(an)*ra,Math.sin(an)*.15)}});
   if(!pl.length)return S.tangle(t,0);return resample(pl)},
 wave:function(t,p){var y0=Y(H*.9);return curve(function(u){var x=(u*2-1)*hW*1.3;return [x,y0+.06*Math.sin(x*2.2+p*16),.25*Math.sin(x*1.3+p*9)]})},
 gap:function(t,p){var v=q('.pj.on .pv'),b=v?v.getBoundingClientRect():null,x0=X(b&&W>820?b.left-Math.min(45,b.left*.08)-20:W-10);return curve(function(u){var y=(1-u*2)*hH*1.25;return [x0+.04*Math.sin(y*3+p*20),y,-.2+.15*Math.cos(y*2+p*9)]})},
 helix:function(t,p){var Rx=hW*.95,Ry=hH*.86;return curve(function(u){var an=u*Math.PI*2*6+p*9+t*.0002;return [Math.cos(an)*Rx,Math.sin(an)*Ry,3.1-u*18]})},
 line:function(t,p){var k=q('.knots li'),y0=k?Y(k.getBoundingClientRect().top):0;return curve(function(u){var x=(u*2-1)*hW*1.25;return [x,y0+.02*Math.sin(x*3+p*6),.08*Math.sin(x*2+p*4)]})},
 edge:function(t,p){var pl=q('.pr'),x0=X(pl?Math.max(5,pl.getBoundingClientRect().left*.42):20);return curve(function(u){var y=(1-u*2)*hH*1.25;return [x0+.03*Math.sin(y*3+p*8),y,.08*Math.cos(y*2+p*5)]})},
 knot:function(t,p,loose){var cx=X(W*.5),cy=Y(H*.3),sc=Math.min(W*.8,H)*.055*px*(1+(loose||0)*.9),ry=p*2.4+t*.00012,rx=.45;
   return curve(function(u){u*=Math.PI*2;var x=Math.sin(u)+2*Math.sin(2*u),y=Math.cos(u)-2*Math.cos(2*u),z=-Math.sin(3*u)*(1+(loose||0)*2);
     var x1=x*Math.cos(ry)+z*Math.sin(ry),z1=-x*Math.sin(ry)+z*Math.cos(ry),y1=y*Math.cos(rx)-z1*Math.sin(rx),z2=y*Math.sin(rx)+z1*Math.cos(rx);return [cx+x1*sc,cy+y1*sc,z2*sc]})}
};
// chapter stages: [from p, shape, colour]; the last stage of a chapter morphs into the first of the next
var INK=[.2,.2,.19],PAPER=[.93,.92,.89];
var CH=[
 {el:'.c0',st:[[0,'hang']],col:PAPER},
 {el:'.c1',st:[[0,'tangle'],[.32,'rows',.78]],col:PAPER},
 {el:'.c2',st:[[0,'wave']]},
 {el:'.c3',st:[[0,'gap']]},
 {el:'.c4',st:[[0,'line']]},
 {el:'.c5',st:[[0,'edge']],col:PAPER},
 {el:'.c6',st:[[0,'knotL'],[.05,'knot',.55]],col:PAPER}
];
S.knotL=function(t,p){return S.knot(t,p,1)};
CH.forEach(function(c){c.node=q(c.el)});
function shapeIn(c,p,t){var st=c.st,i;for(i=st.length-1;i>0&&p<st[i][0];i--);
  var cur=S[st[i][1]](t,p);if(st[i][2]!==undefined&&i>0){var prev=S[st[i-1][1]](t,p),m=ss(st[i][0],st[i][2],p);return mix(prev,cur,m)}return cur}
function firstOf(c,t){return S[c.st[0][1]](t,0)}
function lastOf(c,t){var s=c.st[c.st.length-1];return S[s[1]](t,1)}
function mix(a,b,m){var o=new Float32Array(a.length);for(var i=0;i<a.length;i++)o[i]=a[i]+(b[i]-a[i])*m;return o}
function cmix(a,b,m){return [a[0]+(b[0]-a[0])*m,a[1]+(b[1]-a[1])*m,a[2]+(b[2]-a[2])*m]}

function shape(now){
  var y=scrollY,P=null,col=INK,alpha=1;
  for(var i=0;i<CH.length;i++){var c=CH[i],r=c.node.getBoundingClientRect(),len=r.height-H;
    if(r.top<=0&&-r.top<=len){P=shapeIn(c,-r.top/len,now);col=c.col||INK;break}
    if(r.top>0){ // between the previous chapter's end and this one's start
      var m=ss(0,1,1-r.top/H);if(i===0){P=firstOf(c,now);break}
      var pc=CH[i-1];P=mix(lastOf(pc,now),firstOf(c,now),m);col=cmix(pc.col||INK,c.col||INK,m);break}}
  if(!P){var lc=CH[CH.length-1],rr=lc.node.getBoundingClientRect();P=lastOf(lc,now);alpha=1-ss(0,.6,-rr.bottom/H+1)}
  return {P:P,col:col,alpha:alpha}}
LooseRope(document.getElementById('rope'),{shape:function(now,U){X=U.X;Y=U.Y;ss=U.ss;curve=U.curve;resample=U.resample;px=U.px;W=U.W;H=U.H;hW=U.hW;hH=U.hH;N=U.N;return shape(now)}});
})();
