// The 3D thread for /v3/: one twisted cord drawn with WebGL, its shape set by where you are in the page.
// Each chapter has a shape; between chapters the cord morphs from one shape to the next.
(function(){
var cv=document.getElementById('rope');if(!cv)return;
var gl=cv.getContext('webgl',{antialias:true,alpha:true,premultipliedAlpha:true});if(!gl)return;
var N=260,M=16,R0=6.5;                       // points along the cord, sides around it, radius in css px
var VS='attribute vec3 p;attribute vec3 n;attribute vec2 u;uniform mat4 P;varying vec3 vn;varying vec2 vu;varying vec3 vp;'+
 'void main(){vn=n;vu=u;vp=p;gl_Position=P*vec4(p.x,p.y,p.z-4.0,1.0);}';
var FS='precision mediump float;varying vec3 vn;varying vec2 vu;varying vec3 vp;uniform vec3 C;uniform float A,T;'+
 'void main(){vec3 n=normalize(vn);vec3 L=normalize(vec3(-.45,.75,.65));float d=max(dot(n,L),0.);'+
 'vec3 V=vec3(0.,0.,1.);float sp=pow(max(dot(reflect(-L,n),V),0.),14.)*.75;float rim=pow(1.-max(dot(n,V),0.),3.)*.18;'+
 'float s=fract(vu.x*T+vu.y*3.);float g=smoothstep(0.,.18,s)*smoothstep(1.,.62,s);'+
 'vec3 c=C*(.25+.75*d)*(.5+.5*g)+vec3(sp*(.4+.6*g))+rim;'+
 'float a=A*smoothstep(-16.,-4.,vp.z);gl_FragColor=vec4(c*a,a);}';
function sh(t,src){var o=gl.createShader(t);gl.shaderSource(o,src);gl.compileShader(o);return o}
var pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);gl.useProgram(pr);
var pos=new Float32Array(N*M*3),nor=new Float32Array(N*M*3),uv=new Float32Array(N*M*2),idx=new Uint16Array((N-1)*M*6),k=0;
for(var i=0;i<N;i++)for(var j=0;j<M;j++){uv[(i*M+j)*2]=i/(N-1);uv[(i*M+j)*2+1]=j/M;}
for(i=0;i<N-1;i++)for(j=0;j<M;j++){var a=i*M+j,b=i*M+(j+1)%M,c=a+M,d=b+M;idx[k++]=a;idx[k++]=c;idx[k++]=b;idx[k++]=b;idx[k++]=c;idx[k++]=d;}
function buf(arr,loc,size){var o=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,o);gl.bufferData(gl.ARRAY_BUFFER,arr,gl.DYNAMIC_DRAW);var l=gl.getAttribLocation(pr,loc);gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,size,gl.FLOAT,false,0,0);return o}
var bp=buf(pos,'p',3),bn=buf(nor,'n',3);buf(uv,'u',2);
var ib=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,idx,gl.STATIC_DRAW);
var uP=gl.getUniformLocation(pr,'P'),uC=gl.getUniformLocation(pr,'C'),uA=gl.getUniformLocation(pr,'A'),uT=gl.getUniformLocation(pr,'T');
gl.enable(gl.DEPTH_TEST);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.clearColor(0,0,0,0);

var W,H,hH=Math.tan(20*Math.PI/180)*4,hW,px;  // world half height at z=0 for a 40 degree lens 4 units away
function size(){var r=Math.min(2,devicePixelRatio||1);W=innerWidth;H=innerHeight;cv.width=W*r;cv.height=H*r;gl.viewport(0,0,cv.width,cv.height);
  hW=hH*W/H;px=2*hH/H;var f=1/Math.tan(20*Math.PI/180),as=W/H,ne=.1,fa=60;
  gl.uniformMatrix4fv(uP,false,[f/as,0,0,0,0,f,0,0,0,0,(fa+ne)/(ne-fa),-1,0,0,2*fa*ne/(ne-fa),0]);}
size();addEventListener('resize',size);
function X(x){return (x/W*2-1)*hW}function Y(y){return (1-y/H*2)*hH}
function ss(a,b,t){t=Math.min(1,Math.max(0,(t-a)/(b-a)));return t*t*(3-2*t)}
function resample(pl){ // polyline [x,y,z,...] to N points evenly by length
  var L=[0],n=pl.length/3,i,o=new Float32Array(N*3);for(i=1;i<n;i++){var dx=pl[i*3]-pl[i*3-3],dy=pl[i*3+1]-pl[i*3-2],dz=pl[i*3+2]-pl[i*3-1];L.push(L[i-1]+Math.sqrt(dx*dx+dy*dy+dz*dz))}
  var tot=L[n-1]||1,s=1;for(i=0;i<N;i++){var t=tot*i/(N-1);while(s<n-1&&L[s]<t)s++;var f=(t-L[s-1])/((L[s]-L[s-1])||1);for(var c=0;c<3;c++)o[i*3+c]=pl[s*3-3+c]+(pl[s*3+c]-pl[s*3-3+c])*f}
  return o}
function curve(fn){var o=[];for(var i=0;i<N;i++){var v=fn(i/(N-1));o.push(v[0],v[1],v[2])}return resample(o)}
var q=function(s){return document.querySelector(s)},T0=performance.now();

// the shapes, one per chapter stage
var S={
 hang:function(t){var d=q('.c0 .dot').getBoundingClientRect(),ax=X(d.left+d.width*.42),ay=Y(d.bottom-d.height*.16);
   return curve(function(u){var sw=Math.sin(t*.0007+u*2.6)*.10*u;return [ax+sw+u*u*.12,ay-u*(ay+hH*1.25),Math.sin(t*.0005+u*4)*.18*u]})},
 tangle:function(t,p){var cx=X(W*.74),cy=Y(H*.52),k=Math.min(1,hW/1.9)*1.05,r=t*.00018+p*2.2;
   return curve(function(u){u*=Math.PI*2;var x=.62*Math.sin(2*u+.3)+.24*Math.sin(7*u),y=.52*Math.sin(3*u+1.1)+.2*Math.cos(11*u),z=.42*Math.sin(5*u)+.16*Math.cos(13*u);
     return [cx+(x*Math.cos(r)-z*Math.sin(r))*k,cy+y*k,(x*Math.sin(r)+z*Math.cos(r))*k]})},
 rows:function(t){var li=[].slice.call(document.querySelectorAll('.tangle li')),pl=[];
   li.forEach(function(e,j){var b=e.getBoundingClientRect(),y=Y(b.bottom-2),x0=X(b.left-8),x1=X(Math.min(W-8,b.left+b.width+8)),ra=(li[j+1]?(Y(b.bottom-2)-Y(li[j+1].getBoundingClientRect().bottom-2))/2:0);
     var a=j%2?x1:x0,c=j%2?x0:x1;pl.push(a,y,0,c,y,0);
     if(ra>0)for(var s=1;s<12;s++){var an=Math.PI*s/12;pl.push(c+(j%2?-1:1)*Math.sin(an)*ra,y-ra+Math.cos(an)*ra,Math.sin(an)*.15)}});
   if(!pl.length)return S.tangle(t,0);return resample(pl)},
 wave:function(t,p){var y0=Y(H*.9);return curve(function(u){var x=(u*2-1)*hW*1.3;return [x,y0+.06*Math.sin(x*2.2+p*16),.25*Math.sin(x*1.3+p*9)]})},
 helix:function(t,p){var Rx=hW*.95,Ry=hH*.86;return curve(function(u){var an=u*Math.PI*2*6+p*9+t*.0002;return [Math.cos(an)*Rx,Math.sin(an)*Ry,3.1-u*18]})},
 line:function(t,p){var k=q('.knots li'),y0=k?Y(k.getBoundingClientRect().top):0;return curve(function(u){var x=(u*2-1)*hW*1.25;return [x,y0+.02*Math.sin(x*3+p*6),.08*Math.sin(x*2+p*4)]})},
 edge:function(t,p){var pl=q('.pr'),x0=X(pl?Math.max(5,pl.getBoundingClientRect().left*.5):20);return curve(function(u){var y=(1-u*2)*hH*1.25;return [x0+.05*Math.sin(y*3+p*8),y,-.4+.2*Math.cos(y*2+p*5)]})},
 knot:function(t,p,loose){var cx=X(W*.5),cy=Y(H*.3),sc=Math.min(W*.8,H)*.055*px*(1+(loose||0)*.9),ry=p*2.4+t*.00012,rx=.45;
   return curve(function(u){u*=Math.PI*2;var x=Math.sin(u)+2*Math.sin(2*u),y=Math.cos(u)-2*Math.cos(2*u),z=-Math.sin(3*u)*(1+(loose||0)*2);
     var x1=x*Math.cos(ry)+z*Math.sin(ry),z1=-x*Math.sin(ry)+z*Math.cos(ry),y1=y*Math.cos(rx)-z1*Math.sin(rx),z2=y*Math.sin(rx)+z1*Math.cos(rx);return [cx+x1*sc,cy+y1*sc,z2*sc]})}
};
// chapter stages: [from p, shape, colour]; the last stage of a chapter morphs into the first of the next
var INK=[.2,.2,.19],PAPER=[.93,.92,.89];
var CH=[
 {el:'.c0',st:[[0,'hang']]},
 {el:'.c1',st:[[0,'tangle'],[.32,'rows',.78]]},
 {el:'.c2',st:[[0,'wave']]},
 {el:'.c3',st:[[0,'helix']]},
 {el:'.c4',st:[[0,'line']]},
 {el:'.c5',st:[[0,'edge']],col:PAPER},
 {el:'.c6',st:[[0,'knotL'],[.05,'knot',.55]]}
];
S.knotL=function(t,p){return S.knot(t,p,1)};
CH.forEach(function(c){c.node=q(c.el)});
function shapeIn(c,p,t){var st=c.st,i;for(i=st.length-1;i>0&&p<st[i][0];i--);
  var cur=S[st[i][1]](t,p);if(st[i][2]!==undefined&&i>0){var prev=S[st[i-1][1]](t,p),m=ss(st[i][0],st[i][2],p);return mix(prev,cur,m)}return cur}
function firstOf(c,t){return S[c.st[0][1]](t,0)}
function lastOf(c,t){var s=c.st[c.st.length-1];return S[s[1]](t,1)}
function mix(a,b,m){var o=new Float32Array(a.length);for(var i=0;i<a.length;i++)o[i]=a[i]+(b[i]-a[i])*m;return o}
function cmix(a,b,m){return [a[0]+(b[0]-a[0])*m,a[1]+(b[1]-a[1])*m,a[2]+(b[2]-a[2])*m]}

function frame(now){
  var y=scrollY,P=null,col=INK,alpha=1;
  for(var i=0;i<CH.length;i++){var c=CH[i],r=c.node.getBoundingClientRect(),len=r.height-H;
    if(r.top<=0&&-r.top<=len){P=shapeIn(c,-r.top/len,now);col=c.col||INK;break}
    if(r.top>0){ // between the previous chapter's end and this one's start
      var m=ss(0,1,1-r.top/H);if(i===0){P=firstOf(c,now);break}
      var pc=CH[i-1];P=mix(lastOf(pc,now),firstOf(c,now),m);col=cmix(pc.col||INK,c.col||INK,m);break}}
  if(!P){var lc=CH[CH.length-1],rr=lc.node.getBoundingClientRect();P=lastOf(lc,now);alpha=1-ss(0,.6,-rr.bottom/H+1)}
  build(P);
  gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
  if(alpha>.01){gl.uniform3fv(uC,col);gl.uniform1f(uA,alpha);
    var L=0;for(i=1;i<N;i++){var dx=P[i*3]-P[i*3-3],dy=P[i*3+1]-P[i*3-2],dz=P[i*3+2]-P[i*3-1];L+=Math.sqrt(dx*dx+dy*dy+dz*dz)}
    gl.uniform1f(uT,L/(R0*px*3.2));gl.drawElements(gl.TRIANGLES,idx.length,gl.UNSIGNED_SHORT,0)}
  requestAnimationFrame(frame)}
function build(P){var r=R0*px*Math.min(1,.5+W/2200),nx=0,ny=0,nz=1,i,j;
  for(i=0;i<N;i++){var a=Math.max(0,i-1),b=Math.min(N-1,i+1),tx=P[b*3]-P[a*3],ty=P[b*3+1]-P[a*3+1],tz=P[b*3+2]-P[a*3+2],tl=Math.sqrt(tx*tx+ty*ty+tz*tz)||1;tx/=tl;ty/=tl;tz/=tl;
    if(i===0){nx=-ty;ny=tx;nz=0;if(Math.abs(nx)+Math.abs(ny)<1e-3){nx=1;ny=0;nz=0}}
    var dp=nx*tx+ny*ty+nz*tz;nx-=tx*dp;ny-=ty*dp;nz-=tz*dp;var nl=Math.sqrt(nx*nx+ny*ny+nz*nz)||1;nx/=nl;ny/=nl;nz/=nl;
    var bx=ty*nz-tz*ny,by=tz*nx-tx*nz,bz=tx*ny-ty*nx,taper=Math.min(1,Math.min(i,N-1-i)/6+.35);
    for(j=0;j<M;j++){var an=j/M*Math.PI*2,c=Math.cos(an),s=Math.sin(an),ox=c*nx+s*bx,oy=c*ny+s*by,oz=c*nz+s*bz,o=(i*M+j)*3;
      nor[o]=ox;nor[o+1]=oy;nor[o+2]=oz;pos[o]=P[i*3]+ox*r*taper;pos[o+1]=P[i*3+1]+oy*r*taper;pos[o+2]=P[i*3+2]+oz*r*taper}}
  gl.bindBuffer(gl.ARRAY_BUFFER,bp);gl.bufferSubData(gl.ARRAY_BUFFER,0,pos);gl.bindBuffer(gl.ARRAY_BUFFER,bn);gl.bufferSubData(gl.ARRAY_BUFFER,0,nor)}
requestAnimationFrame(frame);
})();
