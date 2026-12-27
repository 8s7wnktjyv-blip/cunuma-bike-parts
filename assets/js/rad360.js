/* CUNUMA – 360°-Ansicht. Eigenes WebGL-Modell nach den Maßen des CG50 (50 mm hoch, 36 mm außen, 30 mm innen,
   24 Speichen), Schriftzug aus dem echten Produktfoto. Keine Fremdbibliothek, keine externen Server.
   Einsatz: <div data-rad360></div> oder beim Produkt in config.js "ansicht360: true". */
(function(){
const BASE=new URL('../wheel/',document.currentScript.src).href;
const REDUCED=matchMedia('(prefers-reduced-motion: reduce)').matches;
const PI=Math.PI, TAU=PI*2, rad=d=>d*PI/180, clamp=(v,a,b)=>Math.min(b,Math.max(a,v));
const FARBEN=[['Chrom-Silber (Serie)','#dfe1e2',1],['Weiß','#f4f4f0',0],['Rot','#c1121c',0],['Orange','#f0600f',0],['Blau','#0a5bb8',0],['Grün','#2f8f3a',0]];

/* ---------- Geometrie: position(3) normal(3) material(1) ---------- */
function builder(){ const v=[], ix=[];
  const push=(p,n,m)=>{ v.push(p[0],p[1],p[2],n[0],n[1],n[2],m); return v.length/7-1; };
  /* Profil [r,z] um die Achse drehen; lobe(θ) verändert den Radius (Nabenflansch) */
  function lathe(P,mat,N,smooth,lobe){ const seg=[];
    for(let i=0;i<P.length-1;i++){ const a=P[i],b=P[i+1],dx=b[0]-a[0],dz=b[1]-a[1],l=Math.hypot(dx,dz)||1; seg.push([dz/l,-dx/l]); }
    const nrm=(i,j)=>{ if(!smooth) return seg[j]; const a=seg[Math.max(0,i-1)], b=seg[Math.min(seg.length-1,i)]; const x=a[0]+b[0],y=a[1]+b[1],l=Math.hypot(x,y)||1; return [x/l,y/l]; };
    for(let j=0;j<P.length-1;j++){ const s=[];
      for(const i of [j,j+1]) for(let k=0;k<=N;k++){ const t=k/N*TAU,c=Math.cos(t),q=Math.sin(t),f=lobe?lobe(t):1,n=nrm(i,j),r=P[i][0]*f;
        s.push(push([r*q,r*c,P[i][1]],[n[0]*q,n[0]*c,n[1]],mat)); }
      for(let k=0;k<N;k++){ const a=s[k],b=s[k+1],c=s[k+N+1],d=s[k+N+2]; ix.push(a,c,b,b,c,d); } } }
  function rod(a,b,r,mat){ const d=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],l=Math.hypot(...d); d.forEach((x,i)=>d[i]=x/l);
    let u=Math.abs(d[2])<.9?[-d[1],d[0],0]:[1,0,0]; const ul=Math.hypot(...u); u=u.map(x=>x/ul); const w=[d[1]*u[2]-d[2]*u[1],d[2]*u[0]-d[0]*u[2],d[0]*u[1]-d[1]*u[0]];
    const N=7,s=[]; for(const e of [a,b]) for(let k=0;k<=N;k++){ const t=k/N*TAU,c=Math.cos(t),q=Math.sin(t),n=u.map((x,i)=>x*c+w[i]*q); s.push(push(e.map((x,i)=>x+n[i]*r),n,mat)); }
    for(let k=0;k<N;k++){ const A=s[k],B=s[k+1],C=s[k+N+1],D=s[k+N+2]; ix.push(A,C,B,B,C,D); } }
  return {v,ix,lathe,rod}; }
/* Material: 0 Carbon glänzend + Schriftzug, 1 Silber, 2 Gold, 3 Schwarz, 4 Speiche, 5 Nippel, 6 Felgenbett */
function wheel(rear){ const g=builder();
  const half=[[267,0],[267.6,3.2],[269.6,6.4],[273.5,9.4],[279,11.9],[286,14.2],[294,16.2],[302,17.5],[309,18],[315,17.8]];
  const K=[]; const pts=[...half.slice(1).reverse().map(p=>[p[0],-p[1]]),...half];
  for(let i=0;i<pts.length-1;i++){ const a=pts[Math.max(0,i-1)],b=pts[i],c=pts[i+1],d=pts[Math.min(pts.length-1,i+2)];
    for(let k=0;k<4;k++){ const t=k/4,t2=t*t,t3=t2*t; K.push([0,1].map(j=>.5*((2*b[j])+(-a[j]+c[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t2+(-a[j]+3*b[j]-3*c[j]+d[j])*t3))); } }
  K.push(pts[pts.length-1]); g.lathe(K.map(p=>[p[0],-p[1]]),0,220,true);
  g.lathe([[315,17.8],[317,17],[317,15.8],[315.6,15],[311,15],[308.5,13.4],[307.5,6],[304,4],[304,-4],[307.5,-6],[308.5,-13.4],[311,-15],[315.6,-15],[317,-15.8],[317,-17],[315,-17.8]].map(p=>[p[0],p[1]]),6,160,false);
  const zl=rear?-33:-24, zr=rear?20:32, lobe=t=>1+.10*Math.cos(6*t), F=26;
  const fl=z=>g.lathe([[13,z-4],[F-1.4,z-4],[F,z-2.8],[F,z+2.8],[F-1.4,z+4],[13,z+4]].map(p=>[p[0],-p[1]]).map(p=>[p[0],-p[1]]).reverse(),1,96,false,lobe);
  fl(zl); fl(zr);
  g.lathe([[15,zr],[12.5,zr-9],[11.6,(zl+zr)/2],[12.5,zl+9],[15,zl]],1,60,true);
  // Center-Lock-Aufnahme (links)
  g.lathe([[0,zl-13],[17,zl-13],[17,zl-4]].reverse(),1,80,false,t=>1+.03*Math.sign(Math.cos(20*t)));
  g.lathe([[6,zl-(rear?22:20)],[9.6,zl-(rear?22:20)],[10.5,zl-13]].reverse(),3,48,false);
  if(rear){ g.lathe([[21,zr+4],[21,zr+8],[17.4,zr+9],[17.4,zr+38],[16,zr+39],[9,zr+39]],2,108,false,t=>1+.035*Math.sign(Math.cos(9*t)));
    g.lathe([[11.5,zr+39],[10,zr+48],[6,zr+48]],3,48,false); }
  else g.lathe([[16,zr+4],[15,zr+7],[10.5,zr+8],[9.6,zr+17],[6,zr+17]],3,48,false);
  for(const e of [zl-(rear?22:20)+2,rear?zr+46:zr+15]) g.lathe([[6.2,e+.2],[0,e+.2]],3,24,false), g.lathe([[0,e-.2],[6.2,e-.2]],3,24,false);
  for(let k=0;k<24;k++){ const a=rad(7.5+15*k), s=k%4<2?1:-1, z=k%2?zr:zl, f=a+s*rad(52), r=F-1;
    const A=[Math.sin(f)*r,Math.cos(f)*r,z], B=[Math.sin(a)*268,Math.cos(a)*268,(k%2?1:-1)*1.2]; const L=B.map((x,i)=>x-A[i]), M=B.map((x,i)=>x-L[i]*.045);
    g.rod(A,B,1.05,4); g.rod(M,B,1.9,5); g.rod(A,A.map((x,i)=>x+L[i]*.02),2,4); }
  return {v:new Float32Array(g.v),i:new Uint16Array(g.ix),big:g.v.length/7>65535}; }

const VS=`attribute vec3 p;attribute vec3 n;attribute float m;uniform mat4 vp;uniform mat3 R;uniform float sp;varying vec3 P,N,O;varying float M;
void main(){float c=cos(sp),s=sin(sp);mat3 S=mat3(c,-s,0.,s,c,0.,0.,0.,1.);vec3 q=S*p;O=p;P=R*q;N=R*(S*n);M=m;gl_Position=vp*vec4(P,1.);}`;
const FS=`precision highp float;varying vec3 P,N,O;varying float M;uniform vec3 eye;uniform sampler2D logo;uniform vec3 dec;uniform float chrome;uniform float rdy;
float box(vec3 d,vec3 c,vec3 u,vec3 v,vec2 h,float s){vec3 w=cross(u,v);float k=dot(c,w);float t=k/dot(d,w);if(t<0.)return 0.;vec3 q=d*t-c;vec2 a=abs(vec2(dot(q,u),dot(q,v)))-h;return smoothstep(s,-s,a.x)*smoothstep(s,-s,a.y);}
vec3 env(vec3 d){vec3 c=mix(vec3(.20,.20,.205),vec3(.46,.46,.47),smoothstep(-.3,.9,d.y));c*=mix(.45,1.,smoothstep(-.9,.1,d.y));
 c+=2.6*box(d,vec3(0.,2.4,.6),vec3(1.,0.,0.),vec3(0.,0.,1.),vec2(1.7,.55),.14);
 c+=1.9*box(d,vec3(-2.3,.5,1.1),normalize(vec3(.43,0.,.9)),vec3(0.,1.,0.),vec2(.34,1.5),.1);
 c+=1.3*box(d,vec3(2.4,.3,.9),normalize(vec3(.35,0.,-.94)),vec3(0.,1.,0.),vec2(.22,1.3),.1);
 c+=.8*box(d,vec3(0.,.6,-2.4),vec3(1.,0.,0.),vec3(0.,1.,0.),vec2(1.4,.5),.3);return c;}
vec3 tone(vec3 c){c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);return pow(clamp(c,0.,1.),vec3(1./2.2));}
void main(){vec3 n=normalize(N),v=normalize(eye-P);if(dot(n,v)<0.)n=-n;vec3 r=reflect(-v,n);float nv=max(dot(n,v),0.),f=pow(1.-nv,5.);vec3 e=env(r),c;
 float dif=.55+.45*n.y;
 if(M<.5){c=vec3(.010)*dif+e*(.055+.75*f);
  float ra=length(O.xy),px=357.+(ra-267.)*1.58;float sd=O.z>0.?1.:-1.;vec2 d=vec2(O.x*sd,-O.y)/ra*px;if(d.y>0.)d=-d;
  vec2 uv=(d+vec2(512.8,513.8)-vec2(325.,88.))/vec2(365.,98.);
  if(rdy>.5&&uv.x>0.&&uv.x<1.&&uv.y>0.&&uv.y<1.){float a=smoothstep(.12,.5,texture2D(logo,uv).a);vec3 l=mix(dec*(.62*dif+.12)+e*(.05+.5*f),dec*e*.95+.05,chrome);c=mix(c,l,a);}}
 else if(M<1.5)c=vec3(.93,.93,.94)*e*(.72+.28*f)+.03;
 else if(M<2.5)c=vec3(.86,.60,.24)*e*.8+vec3(.03,.02,.0);
 else if(M<3.5)c=vec3(.012)+e*(.05+.6*f);
 else if(M<4.5)c=vec3(.02)+e*(.07+.5*f);
 else if(M<5.5)c=vec3(.75)*e*.8;
 else c=vec3(.014)+e*(.03+.35*f);
 gl_FragColor=vec4(tone(c),1.);}`;
const VS2=`attribute vec3 p;uniform mat4 vp;uniform mat3 R;varying vec2 q;void main(){q=p.xy;gl_Position=vp*vec4(vec3(p.x*R[0][0]*330.+p.y*R[2][0]*70.,-318.,p.x*R[0][2]*330.+p.y*R[2][2]*70.),1.);}`;
const FS2=`precision mediump float;varying vec2 q;void main(){float d=length(q);float a=smoothstep(1.,0.,d);gl_FragColor=vec4(0.,0.,0.,a*a*.55);}`;
const mul=(a,b)=>{ const o=new Float32Array(16); for(let i=0;i<4;i++) for(let j=0;j<4;j++){ let s=0; for(let k=0;k<4;k++) s+=a[k*4+j]*b[i*4+k]; o[i*4+j]=s; } return o; };

function viewer(el){
  if(el.dataset.bereit) return; el.dataset.bereit='1'; el.classList.add('r360');
  const cv=document.createElement('canvas'); cv.setAttribute('role','img'); cv.setAttribute('aria-label','Drehbares 3D-Modell des CUNUMA CG50 Laufrads'); cv.tabIndex=0;
  const gl=cv.getContext('webgl',{antialias:true,alpha:true,premultipliedAlpha:false,powerPreference:'high-performance'});
  if(!gl) return false;
  el.prepend(cv);
  const S=window.SITE, dp=S&&S.prod('cunuma-decals-ral');
  el.insertAdjacentHTML('beforeend',`<div class="r360-top"><span class="r360-badge">360°</span><div class="r360-rad" role="group" aria-label="Laufrad wählen"><button type="button" aria-pressed="true" data-r="1">Hinterrad</button><button type="button" aria-pressed="false" data-r="0">Vorderrad</button></div></div>
   <div class="r360-hint" aria-hidden="true"><svg viewBox="0 0 48 16"><path d="M1 8h46M8 1 1 8l7 7M40 1l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2"/></svg>Ziehen zum Drehen</div>
   <div class="r360-bot"><div class="r360-farben" role="group" aria-label="Farbe des Schriftzugs">${FARBEN.map((f,i)=>`<button type="button" data-f="${i}" aria-pressed="${!i}" aria-label="Schriftzug ${f[0]}" title="${f[0]}" style="--c:${f[1]}"></button>`).join('')}</div>
   <p class="r360-txt" aria-live="polite"></p></div>`);
  const sh=(t,s)=>{ const o=gl.createShader(t); gl.shaderSource(o,s); gl.compileShader(o); if(!gl.getShaderParameter(o,gl.COMPILE_STATUS)&&!gl.isContextLost()) console.error(gl.getShaderInfoLog(o)); return o; };
  const prog=(a,b)=>{ const o=gl.createProgram(); gl.attachShader(o,sh(gl.VERTEX_SHADER,a)); gl.attachShader(o,sh(gl.FRAGMENT_SHADER,b)); gl.linkProgram(o); return o; };
  let pr,pr2,U,U2,mesh,quad,tex,ready=0,limg=null;
  function setup(){ pr=prog(VS,FS); pr2=prog(VS2,FS2); const u=(p,l)=>Object.fromEntries(l.map(n=>[n,gl.getUniformLocation(p,n)]));
    U=u(pr,['vp','R','sp','eye','logo','dec','chrome','rdy']); U2=u(pr2,['vp','R']); mesh={};
    quad=gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER,quad); gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,0,1,-1,0,-1,1,0,1,1,0]),gl.STATIC_DRAW);
    tex=gl.createTexture(); if(limg) texture(); }
  function texture(){ gl.bindTexture(gl.TEXTURE_2D,tex); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false); const c=document.createElement('canvas'); c.width=1024; c.height=256; const x=c.getContext('2d'); x.drawImage(limg,0,0,1024,256);
    gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,c); gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE); ready=1; dirty=true; }
  function getMesh(r){ if(mesh[r]) return mesh[r]; const w=wheel(r), a=gl.createBuffer(), b=gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER,a); gl.bufferData(gl.ARRAY_BUFFER,w.v,gl.STATIC_DRAW); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,b); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,w.i,gl.STATIC_DRAW); return mesh[r]={a,b,n:w.i.length}; }
  let rear=1, yaw=.62, pitch=.10, vy=0, spin=0, zoom=1, zoomT=1, farbe=0, drag=null, idle=0, raf=0, last=0, vis=false, dirty=true, t0=0;
  setup(); const li=new Image(); li.onload=()=>{ limg=li; texture(); wake(); }; li.src=BASE+'logo.webp';
  function draw(){ dirty=false; const k=Math.min(devicePixelRatio||1,2), w=Math.round(cv.clientWidth*k), h=Math.round(cv.clientHeight*k); if(!w||!h) return;
    if(cv.width!==w||cv.height!==h){ cv.width=w; cv.height=h; }
    gl.viewport(0,0,w,h); gl.clearColor(0,0,0,0); gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT); gl.enable(gl.DEPTH_TEST);
    const asp=w/h, fov=rad(24), dist=Math.max(2060,745/(.425*asp))/zoom, f=1/Math.tan(fov/2), N=80, Fz=6000;
    const proj=new Float32Array([f/asp,0,0,0,0,f,0,0,0,0,(Fz+N)/(N-Fz),-1,0,0,2*Fz*N/(N-Fz),0]); proj[9]=-.075/Math.max(1,zoom);
    const cp=Math.cos(pitch), sp=Math.sin(pitch), eye=[0,sp*dist,cp*dist];
    const view=new Float32Array([1,0,0,0, 0,cp,sp,0, 0,-sp,cp,0, 0,0,-dist,1]), vp=mul(proj,view);
    const c=Math.cos(yaw), s=Math.sin(yaw), R=new Float32Array([c,0,-s, 0,1,0, s,0,c]);
    gl.useProgram(pr2); gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA); gl.depthMask(false); gl.uniformMatrix4fv(U2.vp,false,vp); gl.uniformMatrix3fv(U2.R,false,R);
    const q=gl.getAttribLocation(pr2,'p'); for(let i=0;i<3;i++) gl.disableVertexAttribArray(i); gl.bindBuffer(gl.ARRAY_BUFFER,quad); gl.enableVertexAttribArray(q); gl.vertexAttribPointer(q,3,gl.FLOAT,false,0,0); gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
    gl.disable(gl.BLEND); gl.depthMask(true); gl.disableVertexAttribArray(q);
    gl.useProgram(pr); const m=getMesh(rear); gl.bindBuffer(gl.ARRAY_BUFFER,m.a); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,m.b);
    [['p',3,0],['n',3,12],['m',1,24]].forEach(([n,z,o])=>{ const l=gl.getAttribLocation(pr,n); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l,z,gl.FLOAT,false,28,o); });
    gl.uniformMatrix4fv(U.vp,false,vp); gl.uniformMatrix3fv(U.R,false,R); gl.uniform1f(U.sp,spin); gl.uniform3fv(U.eye,eye); gl.uniform1i(U.logo,0); gl.bindTexture(gl.TEXTURE_2D,tex); gl.uniform1f(U.rdy,ready);
    const hx=FARBEN[farbe][1]; gl.uniform3fv(U.dec,[1,3,5].map(i=>Math.pow(parseInt(hx.substr(i,2),16)/255,2.2))); gl.uniform1f(U.chrome,FARBEN[farbe][2]);
    gl.drawElements(gl.TRIANGLES,m.n,gl.UNSIGNED_SHORT,0); }
  function tick(t){ raf=0; const dt=Math.min(.05,(t-last)/1000||.016); last=t; if(!t0) t0=t;
    if(!drag){ idle+=dt; const auto=REDUCED?0:(idle>1.6?.42:0); vy+=(auto-vy)*(1-Math.exp(-dt*1.8)); if(Math.abs(vy)>.001){ yaw+=vy*dt; dirty=true; } if(!REDUCED){ spin-=dt*.12; dirty=true; } pitch+=(.10-pitch)*(idle>3?dt*.8:0); }
    if(Math.abs(zoomT-zoom)>.002){ zoom+=(zoomT-zoom)*(1-Math.exp(-dt*7)); dirty=true; }
    if(dirty) draw(); if(vis&&!document.hidden) raf=requestAnimationFrame(tick); }
  function wake(){ if(!raf&&vis&&!document.hidden){ last=performance.now(); raf=requestAnimationFrame(tick); } }
  cv.addEventListener('pointerdown',e=>{ if(e.button) return; drag={x:e.clientX,y:e.clientY,t:performance.now(),m:0}; vy=0; idle=0; try{ cv.setPointerCapture(e.pointerId); }catch(_){} });
  cv.addEventListener('pointermove',e=>{ if(!drag) return; const n=performance.now(), dx=e.clientX-drag.x, dy=e.clientY-drag.y; yaw+=dx*.0105; if(e.pointerType==='mouse') pitch=clamp(pitch+dy*.005,-.35,.75);
    vy=vy*.6+dx*.0105/Math.max(.008,(n-drag.t)/1000)*.4; drag={x:e.clientX,y:e.clientY,t:n,m:drag.m+Math.abs(dx)+Math.abs(dy)}; dirty=true; if(drag.m>14) el.classList.add('benutzt'); });
  let tap=0; const up=()=>{ if(!drag) return; const n=performance.now(); vy=clamp(vy,-9,9); if(drag.m<8){ vy=0; if(n-tap<340){ zoomT=zoomT>1.1?1:1.9; tap=0; } else tap=n; } drag=null; idle=0; };
  cv.addEventListener('pointerup',up); cv.addEventListener('pointercancel',()=>{ drag=null; idle=0; });
  cv.addEventListener('keydown',e=>{ const d={ArrowLeft:-.2,ArrowRight:.2}[e.key]; if(d){ yaw+=d; idle=0; vy=0; dirty=true; e.preventDefault(); } });
  const txt=el.querySelector('.r360-txt'); function info(){ const f=FARBEN[farbe]; txt.innerHTML=farbe?`Schriftzug in ${f[0]} – <a href="product.html?id=cunuma-decals-ral">Wunschfarbe${dp&&dp.preis!=null?' für '+S.eur(dp.preis):''}</a>`:'3D-Modell nach den Maßen des CG50'; }
  el.querySelectorAll('[data-f]').forEach(b=>b.onclick=()=>{ farbe=+b.dataset.f; el.querySelectorAll('[data-f]').forEach(x=>x.setAttribute('aria-pressed',String(x===b))); info(); dirty=true; wake(); });
  el.querySelectorAll('[data-r]').forEach(b=>b.onclick=()=>{ rear=+b.dataset.r; el.querySelectorAll('[data-r]').forEach(x=>x.setAttribute('aria-pressed',String(x===b))); vy=REDUCED?0:5; dirty=true; wake(); });
  info();
  cv.addEventListener('webglcontextlost',e=>{ e.preventDefault(); if(raf) cancelAnimationFrame(raf); raf=0; });
  cv.addEventListener('webglcontextrestored',()=>{ setup(); dirty=true; wake(); });
  new ResizeObserver(()=>{ dirty=true; if(vis) draw(); }).observe(cv);
  new IntersectionObserver(es=>{ vis=es[es.length-1].isIntersecting; wake(); },{rootMargin:'100px'}).observe(el);
  document.addEventListener('visibilitychange',wake);
  return true; }

/* Erst laden, wenn die Ansicht in die Nähe kommt */
function lazy(el){ if(!('IntersectionObserver' in window)) return; const io=new IntersectionObserver(es=>{ if(es.some(e=>e.isIntersecting)){ io.disconnect(); const f=el.querySelector('img'); if(viewer(el)&&f) f.remove(); } },{rootMargin:'500px'}); io.observe(el); }
document.addEventListener('DOMContentLoaded',()=>{ document.querySelectorAll('[data-rad360]').forEach(lazy);
  const main=document.querySelector('.gal .main'), S=window.SITE; if(!main||!S||!window.WebGLRenderingContext) return;
  const p=S.prod(new URLSearchParams(location.search).get('id')||'cunuma-g50'); if(!p||!p.ansicht360) return;
  const box=document.createElement('div'); box.hidden=true; main.append(box);
  const bt=document.createElement('button'); bt.type='button'; bt.className='r360-open'; bt.innerHTML='<b>360°</b> Ansicht'; main.append(bt);
  const th=document.querySelector('.gal .thumbs'); let tb=null; if(th){ tb=document.createElement('button'); tb.type='button'; tb.className='r360-thumb'; tb.setAttribute('aria-pressed','false'); tb.setAttribute('aria-label','360-Grad-Ansicht öffnen'); tb.innerHTML='<b>360°</b>'; th.append(tb); }
  const show=o=>{ if(o){ box.hidden=false; if(viewer(box)===false){ box.hidden=true; bt.remove(); if(tb) tb.remove(); return; } } box.hidden=!o; main.classList.toggle('ist360',o); if(tb) tb.setAttribute('aria-pressed',String(o)); if(o&&th) th.querySelectorAll('[data-pic]').forEach(x=>x.setAttribute('aria-pressed','false')); };
  bt.onclick=()=>show(true); if(tb) tb.onclick=()=>show(true);
  if(th) th.querySelectorAll('[data-pic]').forEach(x=>x.addEventListener('click',()=>show(false)));
  if(location.hash==='#360') show(true); });
})();
