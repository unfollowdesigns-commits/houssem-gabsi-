// The 3D thread (used by /v3/ and the home page): one twisted cord drawn with WebGL, its shape set by where you are in the page.
// Each chapter has a shape; between chapters the cord morphs from one shape to the next.
window.LooseRope=function(cv,page){
if(!cv)return;
var gl=cv.getContext('webgl',{antialias:true,alpha:true,premultipliedAlpha:true});if(!gl)return;
var N=page.N||260,M=16,R0=6.5;                       // points along the cord, sides around it, radius in css px
var VS='attribute vec3 p;attribute vec3 n;attribute vec2 u;attribute float k;uniform mat4 P;varying vec3 vn;varying vec2 vu;varying vec3 vp;varying float vk;'+
 'void main(){vn=n;vu=u;vp=p;vk=k;gl_Position=P*vec4(p.x,p.y,p.z-4.0,1.0);}';
var FS='precision mediump float;varying vec3 vn;varying vec2 vu;varying vec3 vp;varying float vk;uniform vec3 C,C2;uniform float A,T,O;'+
 'void main(){vec3 n=normalize(vn);vec3 L=normalize(vec3(-.45,.75,.65));float d=max(dot(n,L),0.);'+
 'vec3 V=vec3(0.,0.,1.);float sp=pow(max(dot(reflect(-L,n),V),0.),14.)*.75;float rim=pow(1.-max(dot(n,V),0.),3.)*.18;'+
 'float s=fract(vu.x*T+O+vu.y*3.);float g=smoothstep(0.,.18,s)*smoothstep(1.,.62,s);'+
 'vec3 c=mix(C,C2,vk)*(.25+.75*d)*(.5+.5*g)+vec3(sp*(.4+.6*g))+rim;'+
 'float a=A*smoothstep(-16.,-4.,vp.z);gl_FragColor=vec4(c*a,a);}';
function sh(t,src){var o=gl.createShader(t);gl.shaderSource(o,src);gl.compileShader(o);return o}
var pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);gl.useProgram(pr);
var pos=new Float32Array(N*M*3),nor=new Float32Array(N*M*3),uv=new Float32Array(N*M*2),idx=new Uint16Array((N-1)*M*6),k=0;
for(var i=0;i<N;i++)for(var j=0;j<M;j++){uv[(i*M+j)*2]=i/(N-1);uv[(i*M+j)*2+1]=j/M;}
for(i=0;i<N-1;i++)for(j=0;j<M;j++){var a=i*M+j,b=i*M+(j+1)%M,c=a+M,d=b+M;idx[k++]=a;idx[k++]=c;idx[k++]=b;idx[k++]=b;idx[k++]=c;idx[k++]=d;}
function buf(arr,loc,size){var o=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,o);gl.bufferData(gl.ARRAY_BUFFER,arr,gl.DYNAMIC_DRAW);var l=gl.getAttribLocation(pr,loc);gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,size,gl.FLOAT,false,0,0);return o}
var kk=new Float32Array(N*M),bp=buf(pos,'p',3),bn=buf(nor,'n',3),bk=buf(kk,'k',1);buf(uv,'u',2);
var ib=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,idx,gl.STATIC_DRAW);
var uP=gl.getUniformLocation(pr,'P'),uC=gl.getUniformLocation(pr,'C'),uA=gl.getUniformLocation(pr,'A'),uT=gl.getUniformLocation(pr,'T'),uC2=gl.getUniformLocation(pr,'C2'),uO=gl.getUniformLocation(pr,'O');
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
var U={X:X,Y:Y,ss:ss,curve:curve,resample:resample,N:N,get W(){return W},get H(){return H},get hW(){return hW},get hH(){return hH},get px(){return px},
  mix:function(a,b,m){var o=new Float32Array(a.length);for(var i=0;i<a.length;i++)o[i]=a[i]+(b[i]-a[i])*m;return o},
  cmix:function(a,b,m){return [a[0]+(b[0]-a[0])*m,a[1]+(b[1]-a[1])*m,a[2]+(b[2]-a[2])*m]}};
var R=page.radius||R0;
function frame(now){var f=page.shape(now,U);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
  if(f&&f.P&&f.alpha>.01){build(f.P);gl.uniform3fv(uC,f.col);gl.uniform3fv(uC2,f.col2||f.col);gl.uniform1f(uO,f.off||0);
    if(f.k){for(var q=0;q<N;q++)for(var w=0;w<M;w++)kk[q*M+w]=f.k[q];gl.bindBuffer(gl.ARRAY_BUFFER,bk);gl.bufferSubData(gl.ARRAY_BUFFER,0,kk)}gl.uniform1f(uA,f.alpha);var P=f.P,L=0;
    for(var i=1;i<N;i++){var dx=P[i*3]-P[i*3-3],dy=P[i*3+1]-P[i*3-2],dz=P[i*3+2]-P[i*3-1];L+=Math.sqrt(dx*dx+dy*dy+dz*dz)}
    gl.uniform1f(uT,L/(R*px*3.2));gl.drawElements(gl.TRIANGLES,idx.length,gl.UNSIGNED_SHORT,0)}
  requestAnimationFrame(frame)}
function build(P){var r=R*px*Math.min(1,.5+W/2200),nx=0,ny=0,nz=1,i,j;
  for(i=0;i<N;i++){var a=Math.max(0,i-1),b=Math.min(N-1,i+1),tx=P[b*3]-P[a*3],ty=P[b*3+1]-P[a*3+1],tz=P[b*3+2]-P[a*3+2],tl=Math.sqrt(tx*tx+ty*ty+tz*tz)||1;tx/=tl;ty/=tl;tz/=tl;
    if(i===0){nx=-ty;ny=tx;nz=0;if(Math.abs(nx)+Math.abs(ny)<1e-3){nx=1;ny=0;nz=0}}
    var dp=nx*tx+ny*ty+nz*tz;nx-=tx*dp;ny-=ty*dp;nz-=tz*dp;var nl=Math.sqrt(nx*nx+ny*ny+nz*nz)||1;nx/=nl;ny/=nl;nz/=nl;
    var bx=ty*nz-tz*ny,by=tz*nx-tx*nz,bz=tx*ny-ty*nx,taper=Math.min(1,Math.min(page.open0?99:i,page.open1?99:N-1-i)/6+.35);
    for(j=0;j<M;j++){var an=j/M*Math.PI*2,c=Math.cos(an),s=Math.sin(an),ox=c*nx+s*bx,oy=c*ny+s*by,oz=c*nz+s*bz,o=(i*M+j)*3;
      nor[o]=ox;nor[o+1]=oy;nor[o+2]=oz;pos[o]=P[i*3]+ox*r*taper;pos[o+1]=P[i*3+1]+oy*r*taper;pos[o+2]=P[i*3+2]+oz*r*taper}}
  gl.bindBuffer(gl.ARRAY_BUFFER,bp);gl.bufferSubData(gl.ARRAY_BUFFER,0,pos);gl.bindBuffer(gl.ARRAY_BUFFER,bn);gl.bufferSubData(gl.ARRAY_BUFFER,0,nor)}
requestAnimationFrame(frame);
};
