/* CUNUMA – Produktanimationen (Canvas, ohne Fremdbibliothek).
   Die echten Produktfotos sind in Ebenen zerlegt (assets/wheel/): Felge mit festem Studiolicht,
   Schriftzug und Nabe. Die Speichen werden räumlich gezeichnet. So dreht sich das Rad, das Licht bleibt stehen.
   Jedes <img>, dessen Datei unten in "scenes" steht, wird automatisch animiert. Ohne JavaScript oder bei
   "Bewegung reduzieren" bleibt das normale Foto stehen. */
(function(){
const D={"front":[[355.03,-0.3,512.83],[0.1,359.8,513.79]],"logo":[325,88,365,98],"scenes":{"g50.jpg":{"w":1264,"h":848,"plate":"g50.webp","ws":[{"M":[[217.73,3.26,395.58],[-5.57,278.1,425.0]],"L":[[208,1.68,391],[-7.07,281.0,422.1]],"far":[371,427],"near":[417,428],"cap":[[405,404],[440,400],[462,404],[471,414],[471,438],[458,448],[436,452],[408,450]]},{"M":[[206.85,1.75,893.17],[-2.98,277.83,426.46]],"L":[[202,-0.18,893],[-2.86,280.07,424.22]],"far":[868,428],"near":[921,428],"cap":[[915,412],[928,405],[942,412],[947,428],[941,444],[927,450],[915,442]]}],"spoke":"34,34,34,.95","nip":"150,150,150,.9","lw":2.6,"sp":0.0},"cg50-hero.svg":{"w":740,"h":620,"plate":"hero.webp","ws":[{"M":[[123.47,2.76,273.12],[-3.55,169.74,318.67]],"L":[[118.9,1.31,270.5],[-5.09,171.52,317.18]],"far":[258.12,318.75],"near":[288.75,318.75],"cap":[[284.38,303.75],[300.0,303.12],[313.75,306.25],[318.12,313.75],[317.5,326.88],[310.0,333.12],[298.75,336.88],[284.38,337.5]]},{"M":[[118.2,1.34,550.86],[-2.26,170.32,320.16]],"L":[[115.6,-0.1,550.7],[-1.42,171.59,319.01]],"far":[538.75,320.0],"near":[568.75,320.0],"cap":[[566.25,310.0],[575.0,308.12],[581.25,315.0],[581.25,327.5],[573.75,334.38],[565.62,331.25]]}],"spoke":"92,90,86,.75","nip":"150,146,138,.8","lw":1.15},"cg50-studio.svg":{"w":1170,"h":658,"plate":"studio.webp","ws":[{"M":[[123.47,2.74,703.11],[-3.54,169.75,338.65]],"L":[[118.9,1.29,700.5],[-5.08,171.53,337.16]],"far":[688.11,338.73],"near":[718.73,338.73],"cap":[[714.36,323.73],[729.99,323.11],[743.74,326.23],[748.11,333.73],[747.48,346.86],[739.98,353.11],[728.73,356.86],[714.36,357.48]]},{"M":[[118.2,1.32,980.86],[-2.25,170.32,340.17]],"L":[[115.6,-0.12,980.7],[-1.4,171.59,339.02]],"far":[968.75,340.01],"near":[998.75,340.01],"cap":[[996.25,330.01],[1005.0,328.14],[1011.25,335.01],[1011.25,347.51],[1003.75,354.39],[995.62,351.26]]}],"spoke":"92,90,86,.75","nip":"150,146,138,.8","lw":0.95},"cg50-single.svg":{"w":1170,"h":658,"plate":"single.webp","ws":[{"M":[[244.69,-89.75,596.93],[-2.72,236.97,311.28]],"L":[[255,-83.95,607],[-10.97,240.09,315.39]],"far":[615.0,320.0],"near":[573.75,288.75],"cap":[[540.0,265.0],[552.5,255.0],[571.88,253.12],[586.25,257.5],[598.12,275.0],[593.75,293.75],[578.12,309.38],[556.25,312.5],[540.0,305.0],[537.5,284.38]]}],"spoke":"176,176,172,.8","nip":"235,235,230,.95","lw":1.3}}};
const BASE=new URL('../wheel/',document.currentScript.src).href;
const REDUCED=matchMedia('(prefers-reduced-motion: reduce)').matches;
const TAU=Math.PI*2, rad=d=>d*Math.PI/180, clamp=(v,a,b)=>Math.min(b,Math.max(a,v));
const ease=t=>{ t=clamp(t,0,1); return t*t*(3-2*t); };
const cache={};
const load=n=>cache[n]||(cache[n]=new Promise((ok,no)=>{ const i=new Image(); i.decoding='async'; i.onload=()=>ok(i); i.onerror=no; i.src=BASE+n; }));
/* 24 Speichen: Winkel, Seite der Nabe, Zugrichtung (++−−) wie am echten Rad */
const SPOKES=Array.from({length:24},(_,k)=>({a:rad(7.5+15*k),near:k%2===1,s:k%4<2?1:-1}));
const RF=.122, SHIFT=rad(52);

function drawLogo(ctx,logo,M,th){ // M: Einheitskreis (Nippelradius 1) -> Bild
  const F=D.front, [lx,ly,lw,lh]=D.logo;
  for(const h of [0,Math.PI]){ ctx.save();
    ctx.transform(M[0][0],M[1][0],M[0][1],M[1][1],M[0][2],M[1][2]); ctx.rotate(th+h);
    ctx.scale(1/F[0][0],1/F[1][1]); ctx.drawImage(logo,lx-F[0][2],ly-F[1][2],lw,lh); ctx.restore(); } }
function spokes(ctx,sc,W,th,near,alpha){
  const M=W.M, c=near?W.near:W.far; ctx.globalAlpha=alpha; ctx.lineCap='butt';
  ctx.beginPath(); const nip=[];
  for(const s of SPOKES){ if(s.near!==near) continue;
    const a=s.a+th, f=a+s.s*SHIFT, u=Math.sin(a), v=-Math.cos(a), p=Math.sin(f)*RF, q=-Math.cos(f)*RF;
    const x=M[0][0]*u+M[0][1]*v+M[0][2], y=M[1][0]*u+M[1][1]*v+M[1][2];
    const x2=M[0][0]*p+M[0][1]*q+c[0], y2=M[1][0]*p+M[1][1]*q+c[1];
    ctx.moveTo(x2,y2); ctx.lineTo(x,y); nip.push([x,y,x+(x2-x)*.035,y+(y2-y)*.035]); }
  ctx.strokeStyle='rgba('+sc.spoke+')'; ctx.lineWidth=sc.lw; ctx.stroke();
  ctx.beginPath(); nip.forEach(n=>{ ctx.moveTo(n[0],n[1]); ctx.lineTo(n[2],n[3]); });
  ctx.strokeStyle='rgba('+sc.nip+')'; ctx.lineWidth=sc.lw*1.5; ctx.stroke(); ctx.globalAlpha=1; }
function clipPoly(ctx,P){ ctx.beginPath(); P.forEach((p,i)=>i?ctx.lineTo(p[0],p[1]):ctx.moveTo(p[0],p[1])); ctx.closePath(); ctx.clip(); }
/* Bewegungsunschärfe: mehrere Teilbilder über den Drehwinkel des letzten Bildes */
function ghosts(dth,fn){ const n=clamp(Math.ceil(Math.abs(dth)/.012),1,7); const a=n===1?1:1.5/n;
  for(let i=0;i<n;i++) fn(-dth*i/n,Math.min(1,a)); }
function drawScene(ctx,sc,A,th,dth){
  ctx.drawImage(A.plate,0,0,sc.w,sc.h);
  sc.ws.forEach((W,i)=>{ const t=i%2?th*.93:th;
    ghosts(dth,(o,a)=>{ spokes(ctx,sc,W,t+o,false,a); spokes(ctx,sc,W,t+o,true,a); });
    if(W.cap.length){ ctx.save(); clipPoly(ctx,W.cap); ctx.drawImage(A.plate,0,0,sc.w,sc.h); ctx.restore(); }
    ghosts(dth,(o,a)=>{ ctx.globalAlpha=a*(sc.dim||1); drawLogo(ctx,A.logo,W.L,t+o); ctx.globalAlpha=1; }); }); }

/* ---------- gemeinsame Uhr, läuft nur wenn etwas sichtbar ist ---------- */
const live=new Set(); let raf=0, last=0, sv=0, ly=scrollY;
function tick(t){ raf=0; const dt=Math.min(.05,(t-last)/1000||.016); last=t;
  const y=scrollY; sv+=((y-ly)/dt-sv)*.18; ly=y;
  live.forEach(f=>f(dt,t)); if(live.size&&!document.hidden) raf=requestAnimationFrame(tick); }
function wake(){ if(!raf&&live.size&&!document.hidden){ last=performance.now(); ly=scrollY; raf=requestAnimationFrame(tick); } }
document.addEventListener('visibilitychange',wake);

/* ---------- Foto -> drehendes Rad ---------- */
const keyOf=img=>{ const s=(img.currentSrc||img.src||'').split(/[?#]/)[0].split('/').pop(); return D.scenes[s]?s:null; };
function spin(img){
  if(img.dataset.spin||!img.closest('.hero2,.card,.gal .main,.photo,.claimwheel')) return; img.dataset.spin='1';
  const cv=document.createElement('canvas'); cv.className='spin-cv'; cv.setAttribute('aria-hidden','true');
  const ctx=cv.getContext('2d'); let key=null, sc, A=null, th=0, om=4.2, vis=false, dirty=true;
  const host=img.closest('[data-anschubsen]');
  function place(){ if(!cv.isConnected||!sc) return; const cs=getComputedStyle(img);
    cv.style.left=img.offsetLeft+'px'; cv.style.top=img.offsetTop+'px';
    cv.style.width=img.offsetWidth+'px'; cv.style.height=img.offsetHeight+'px';
    cv.style.objectFit=cs.objectFit; cv.style.objectPosition=cs.objectPosition;
    cv.style.filter=cs.filter;
    const fit=cs.objectFit==='cover'?Math.max:Math.min;
    const k=clamp(fit(img.offsetWidth/sc.w,img.offsetHeight/sc.h)*Math.min(devicePixelRatio||1,2),.35,1.7);
    const w=Math.round(sc.w*k), h=Math.round(sc.h*k); if(cv.width!==w||cv.height!==h){ cv.width=w; cv.height=h; } dirty=true; }
  function pick(){ const k=keyOf(img); if(k===key) return; key=k; A=null; cv.classList.remove('on'); if(!k) return; sc=D.scenes[k];
    Promise.all([load(sc.plate),load('logo.webp')]).then(([plate,logo])=>{ if(key!==k) return; A={plate,logo};
      if(!cv.isConnected) img.after(cv); th=0; om=host||img.closest('.hero2')?4.2:2.6; place(); render(0); cv.classList.add('on'); }).catch(()=>{}); }
  function render(d){ ctx.setTransform(cv.width/sc.w,0,0,cv.height/sc.h,0,0); drawScene(ctx,sc,A,th,d); dirty=false; }
  function step(dt){ if(!A||drag&&!dirty&&!moved) return;
    if(!drag){ const goal=.22+clamp(sv/520,-7,7); om+=(goal-om)*(1-Math.exp(-dt*(Math.abs(sv)>60?5:1.1))); }
    const d=drag?moved:om*dt; moved=0; th=(th+d)%(TAU*100); render(d); }
  let drag=null, moved=0, vx=0;
  if(host){ host.addEventListener('pointerdown',e=>{ drag={x:e.clientX,t:performance.now()}; vx=0; });
    addEventListener('pointermove',e=>{ if(!drag) return; const dx=e.clientX-drag.x, n=performance.now();
      moved+=dx*.011; vx=vx*.6+(dx*.011/Math.max(.008,(n-drag.t)/1000))*.4; drag={x:e.clientX,t:n}; host.classList.add('touched'); },{passive:true});
    const up=()=>{ if(drag){ drag=null; om=clamp(vx,-22,22); } };
    addEventListener('pointerup',up); addEventListener('pointercancel',up); }
  img.addEventListener('load',()=>{ pick(); place(); });
  new ResizeObserver(place).observe(img);
  new IntersectionObserver(es=>{ vis=es[es.length-1].isIntersecting; if(vis){ pick(); live.add(step); wake(); } else live.delete(step); },{rootMargin:'120px'}).observe(img);
}
const scan=()=>document.querySelectorAll('img').forEach(i=>{ if(keyOf(i)||i.id==='galImg') spin(i); });

/* ---------- Scroll-Bühne: das Rad rollt herein und erklärt sich ---------- */
function stage(el){
  const cv=el.querySelector('canvas'), ctx=cv.getContext('2d'), pin=el.querySelector('.stage-pin');
  const panels=[...el.querySelectorAll('.stage-step')], dots=[...el.querySelectorAll('.stage-dots i')], cnt=el.querySelector('[data-speichen]');
  let A=null, W=0, H=0, p=-1, th=0, prev=0, act=-1, need=true;
  const C=[512,512.3], RO=436;                  // Radmitte und Außenradius im Foto
  const X0=-65, X1=0;
  function size(){ const r=pin.getBoundingClientRect(), k=Math.min(devicePixelRatio||1,2); W=r.width; H=r.height;
    cv.width=Math.round(W*k); cv.height=Math.round(H*k); need=true; }
  const seg=(a,b)=>ease((p-a)/(b-a));
  const goal=()=>{ const r=el.getBoundingClientRect(); return clamp(-r.top/Math.max(1,r.height-innerHeight),0,1); };
  function frame(dt){ const g=goal(); if(p<0) p=g; const np=p+(g-p)*(1-Math.exp(-dt*11)); const moving=Math.abs(np-p)>.00004; p=moving?np:g;
    if(A&&(moving||need)){ need=false; paint(); } }
  function paint(){
    const k=cv.width/W, wide=W>820;
    const top=wide?72:64, R=wide?Math.min(H-top-90,W*.5)*.5:Math.min(W*.43,(H-top)*.27);
    const ax=wide?W*.70:W*.5, ay=wide?top+(H-top)*.5-6:top+R+26;
    const zi=seg(.25,.36)-seg(.46,.55), zh=seg(.72,.84);          // Zoom Felge, Zoom Nabe
    const roll=1-Math.pow(1-clamp(p/.2,0,1),2.2);
    const z=1+zi*(wide?1.15:1.25)+zh*(wide?1.7:2.3), s=R/RO*z;
    const fa=rad(-52), fx=Math.sin(fa)*RO*.93*zi, fy=-Math.cos(fa)*RO*.93*zi;
    const off=(1-roll)*(W-ax+R*1.25);
    const cx=ax+off-fx*s+(wide?0:zi*W*.02), cy=ay-fy*s;
    // Drehung: rollen (Weg / Radius), kurz ausdrehen, dann 10°-Rasten am Freilauf
    const q=clamp((p-.80)/.17,0,1)*9, st=Math.floor(q), snap=(st+ease((q-st)/.42))*rad(10);
    th=off/R+(p>.46?seg(.46,.74)*rad(60):0)+snap;
    const d=clamp(th-prev,-.12,.12); prev=th;
    ctx.setTransform(k,0,0,k,0,0); ctx.clearRect(0,0,W,H);
    // Bodenschatten
    const sh=1-Math.max(zi,zh); if(sh>.01){ ctx.save(); ctx.translate(cx,cy+R*1.0+2); ctx.scale(1,.075); const g=ctx.createRadialGradient(0,0,0,0,0,R*.85);
      g.addColorStop(0,'rgba(0,0,0,'+.42*sh+')'); g.addColorStop(1,'rgba(0,0,0,0)'); ctx.fillStyle=g; ctx.fillRect(-R,-R,2*R,2*R); ctx.restore(); }
    ctx.translate(cx,cy); ctx.scale(s,s);
    const lit=clamp((p-.53)/.15,0,1)*24, fade=1-seg(.72,.78);
    const line=(o,a)=>SPOKES.forEach((sp,i)=>{ const an=sp.a+th+o, f=an+sp.s*SHIFT, r1=357, r2=37;
      const x=Math.sin(an)*r1, y=-Math.cos(an)*r1, x2=Math.sin(f)*r2, y2=-Math.cos(f)*r2, on=clamp(lit-i,0,1)*fade;
      ctx.globalAlpha=a; ctx.strokeStyle='#1d1d1c'; ctx.lineWidth=2.7; ctx.beginPath(); ctx.moveTo(x2,y2); ctx.lineTo(x,y); ctx.stroke();
      if(on>0){ ctx.globalAlpha=a*Math.min(1,on*1.4); ctx.strokeStyle='#c4742c'; ctx.lineWidth=4.6; ctx.beginPath(); ctx.moveTo(x2,y2); ctx.lineTo(x2+(x-x2)*on,y2+(y-y2)*on); ctx.stroke(); }
      ctx.globalAlpha=a; ctx.strokeStyle='#8d8d89'; ctx.lineWidth=4.6; ctx.beginPath(); ctx.moveTo(x,y); ctx.lineTo(x+(x2-x)*.034,y+(y2-y)*.034); ctx.stroke(); });
    ghosts(d,line); ctx.globalAlpha=1;
    ctx.drawImage(A.felge,75-C[0],70-C[1],874,884);
    ghosts(d,(o,a)=>{ ctx.globalAlpha=a; drawLogo(ctx,A.logo,[[355,0,0],[0,358,0]],th+o); }); ctx.globalAlpha=1;
    ctx.save(); ctx.rotate(th); ctx.drawImage(A.nabe,-60,-60,120,120); ctx.restore();
    // Maßlinie 50 mm
    const m=seg(.32,.40)-seg(.45,.49);
    if(m>.01){ ctx.save(); ctx.rotate(fa); const a=-RO, b=-RO+(RO-357)*1, L=(b-a)*m, u=1/s; ctx.strokeStyle=ctx.fillStyle='#e8954a'; ctx.lineWidth=2.4*u; ctx.globalAlpha=m;
      ctx.beginPath(); ctx.moveTo(0,b); ctx.lineTo(0,b-L); ctx.moveTo(-13*u,b); ctx.lineTo(13*u,b); ctx.moveTo(-13*u,b-L); ctx.lineTo(13*u,b-L); ctx.stroke();
      ctx.translate(-6*u,b-L-16*u); ctx.rotate(-fa); ctx.textAlign='right'; ctx.font='800 '+(wide?26:20)*u+'px Archivo,system-ui,sans-serif'; ctx.fillStyle='#8a4f1c'; ctx.textBaseline='middle'; ctx.fillText('50 mm',0,0); ctx.restore(); }
    // 36 Zähne, Schritt 10°
    const t=seg(.77,.86);
    if(t>.01){ const u=1/s, r0=74, r1=88; ctx.save(); ctx.globalAlpha=t;
      ctx.fillStyle='rgba(196,116,44,.24)'; ctx.beginPath(); ctx.moveTo(0,0); ctx.arc(0,0,r1+26,-Math.PI/2,-Math.PI/2+rad(10)); ctx.closePath(); ctx.fill();
      ctx.save(); ctx.rotate(snap); ctx.beginPath(); const n=Math.round(36*t);
      for(let i=0;i<n;i++){ const a=rad(i*10)-Math.PI/2, b=a+rad(10); if(!i) ctx.moveTo(Math.cos(a)*r0,Math.sin(a)*r0);
        ctx.lineTo(Math.cos(a+rad(8.6))*r1,Math.sin(a+rad(8.6))*r1); ctx.lineTo(Math.cos(b)*r0,Math.sin(b)*r0); }
      ctx.strokeStyle='#b06a2c'; ctx.lineWidth=2.6*u; ctx.lineJoin='round'; ctx.stroke(); ctx.restore();
      ctx.fillStyle='#8a4f1c'; ctx.font='800 '+(wide?24:18)*u+'px Archivo,system-ui,sans-serif'; ctx.textAlign='center'; ctx.fillText('10°',Math.sin(rad(5))*(r1+38),-(r1+34)); ctx.restore(); }
    // Text freistellen, wenn das Rad groß im Bild ist
    const fr=Math.max(zi,zh); if(fr>.01){ ctx.setTransform(k,0,0,k,0,0); const g=wide?ctx.createLinearGradient(W*.24,0,W*.5,0):ctx.createLinearGradient(0,H*.66,0,H*.48);
      g.addColorStop(0,'rgba(222,222,218,'+.97*fr+')'); g.addColorStop(1,'rgba(222,222,218,0)'); ctx.fillStyle=g; ctx.fillRect(0,0,W,H); }
    if(cnt) cnt.textContent=p<.5?'24':Math.max(1,Math.min(24,Math.round(lit)));
    const i=p<.25?0:p<.5?1:p<.74?2:3;
    if(i!==act){ act=i; panels.forEach((x,j)=>{ x.classList.toggle('on',j===i); x.classList.toggle('past',j<i); }); dots.forEach((x,j)=>x.classList.toggle('on',j<=i)); }
  }
  el.classList.add('live'); size(); addEventListener('resize',size);
  new IntersectionObserver(es=>{ if(!es[es.length-1].isIntersecting){ live.delete(frame); return; }
    Promise.all(['felge.webp','logo.webp','nabe.webp'].map(load)).then(([felge,logo,nabe])=>{ A={felge,logo,nabe}; need=true; }).catch(()=>el.classList.remove('live'));
    size(); live.add(frame); wake(); },{rootMargin:'400px'}).observe(el);
  if(document.fonts) document.fonts.ready.then(()=>{ need=true; });
}

/* ---------- Licht wandert über Felge und Nabe ---------- */
function light(fig){ let x=-20, y=30, over=false;
  const f=()=>{ const r=fig.getBoundingClientRect(); if(!over){ const q=clamp((innerHeight-r.top)/(innerHeight+r.height),0,1); x=-10+q*120; y=20+q*45; }
    fig.style.setProperty('--lx',x.toFixed(1)+'%'); fig.style.setProperty('--ly',y.toFixed(1)+'%'); };
  fig.addEventListener('pointermove',e=>{ if(e.pointerType!=='mouse') return; const r=fig.getBoundingClientRect(); over=true; x=(e.clientX-r.left)/r.width*100; y=(e.clientY-r.top)/r.height*100; });
  fig.addEventListener('pointerleave',()=>{ over=false; });
  new IntersectionObserver(es=>{ if(es[es.length-1].isIntersecting){ fig.classList.add('lit'); live.add(f); wake(); } else live.delete(f); }).observe(fig); }

/* Produktbild fliegt von der Karte auf die Produktseite (View Transitions) */
document.addEventListener('click',e=>{ const c=e.target.closest&&e.target.closest('a.card'); if(!c) return;
  document.querySelectorAll('.card .ph').forEach(x=>x.style.viewTransitionName=''); const ph=c.querySelector('.ph'); if(ph) ph.style.viewTransitionName='produktbild'; });
addEventListener('pageshow',e=>{ if(e.persisted) setTimeout(()=>document.querySelectorAll('.card .ph').forEach(x=>x.style.viewTransitionName=''),600); });

document.addEventListener('DOMContentLoaded',()=>{ if(REDUCED||!('IntersectionObserver' in window)||!('ResizeObserver' in window)) return;
  document.documentElement.classList.add('motion');
  scan(); document.querySelectorAll('.stage').forEach(stage); document.querySelectorAll('.studio figure').forEach(light); });
})();
