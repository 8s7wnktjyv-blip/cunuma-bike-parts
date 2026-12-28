/* CUNUMA – gemeinsamer Kopf, Fuß, Warenkorb und Hilfsfunktionen. Daten stehen in config.js. */
(function(){
const C=window.CUNUMA, F=C.firma;
const LOGO='<svg viewBox="0 0 880 175" role="img" aria-label="CUNUMA"><g fill="currentColor"><path d="M88,12L205,12L176,45L111,45L31,142L10,116Z"/><path d="M69,122L184,122L152,158L40,158Z"/><path d="M204,56L212,56L212,115C212,141 230,153 257.5,153C285,153 303,141 303,115L303,56L311,56L311,115C311,146 289,161 257.5,161C226,161 204,146 204,115Z"/><path d="M333,56L342.5,56L431,147.5L431,56L439,56L439,158L429.5,158L341,66.5L341,158L333,158Z"/><path d="M460,56L468,56L468,115C468,141 486,153 513.5,153C541,153 559,141 559,115L559,56L567,56L567,115C567,146 545,161 513.5,161C482,161 460,146 460,115Z"/><path d="M589,56L599,56L653.5,120.5L708,56L718,56L718,158L710,158L710,66.5L653.5,133L597,66.5L597,158L589,158Z"/><path d="M793.5,56L803.5,56L866,158L856.5,158L839.5,130L757.5,130L740.5,158L731,158Z M798.5,65.5L762,122.5L835,122.5Z"/></g></svg>';

const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const open=v=>typeof v!=='string'||/^EINTRAGEN/.test(v)||!v.trim();
/* Wert anzeigen; offene Platzhalter erscheinen gelb als „wird ergänzt“ */
/* Prüfmodus: Seite mit ?check=1 öffnen, dann sind offene Punkte gelb sichtbar (bleibt für die Sitzung). */
let CHECK=false; try{ const q=new URLSearchParams(location.search).get('check'); if(q==='1') sessionStorage.setItem('cunuma:check','1'); if(q==='0') sessionStorage.removeItem('cunuma:check'); CHECK=sessionStorage.getItem('cunuma:check')==='1'; }catch(e){}
const val=v=>open(v)?(CHECK?'<span class="missing">wird ergänzt</span>':'<span class="tbd">'+(open(F.email)?'folgt vor Verkaufsstart':'auf Anfrage')+'</span>'):esc(v);
const eur=n=>n==null?'':n.toLocaleString('de-DE',{style:'currency',currency:'EUR'});
const prod=id=>C.produkte.find(p=>p.id===id);
const ROOTP=location.pathname.includes('/cunuma-bike-parts/')?'/cunuma-bike-parts/':'';
const img=(p,i)=>{ const b=(p.bilder||[])[i||0]; if(!b) return ''; return /^https?:/.test(b)?b:(C.produktBildQuelle||ROOTP+'assets/img/')+b; };
const mwstHinweis=()=>F.kleinunternehmer?'Kein Ausweis der Umsatzsteuer (Kleinunternehmer, § 19 UStG)':'inkl. 19 % MwSt.';

/* ---------- Warenkorb (bleibt im Browser) ---------- */
const KEY='cunuma:cart';
const cart={
  get(){ try{ const a=JSON.parse(localStorage.getItem(KEY)||'[]'); if(!Array.isArray(a)) return [];
    return a.filter(x=>x&&prod(x.id)&&prod(x.id).preis!=null&&!(prod(x.id).optionen&&prod(x.id).optionen.bestaetigt===false)).map(x=>{ const p=prod(x.id);
      const max=p.bestand!=null?p.bestand:99;
      return {id:x.id,opt:String(x.opt||'').slice(0,80),qty:Math.min(max,Math.max(1,parseInt(x.qty,10)||1))}; }); }catch(e){ return []; } },
  set(a){ try{ localStorage.setItem(KEY,JSON.stringify(a)); }catch(e){} badge(); },
  add(id,opt,qty){ const a=cart.get(); const k=a.find(x=>x.id===id&&x.opt===opt); if(k) k.qty+=qty; else a.push({id,opt:opt||'',qty}); cart.set(a); },
  qty(i,d){ const a=cart.get(); if(!a[i]) return; a[i].qty=Math.max(1,a[i].qty+d); cart.set(a); },
  del(i){ const a=cart.get(); a.splice(i,1); cart.set(a); },
  clear(){ cart.set([]); },
  totals(){ const a=cart.get(); let sub=0, wheel=false;
    a.forEach(x=>{ const p=prod(x.id); sub+=p.preis*x.qty; if(p.bereich==='gravel'||p.bereich==='road') wheel=true; });
    const v=C.versand; const ship=!a.length?0:((wheel&&v.laufradFrei)||sub>=v.frei_ab)?0:v.kleinteilePreis; const dienst=wheel?v.dienst:(v.kleinteileDienst||v.dienst);
    const total=sub+ship; const mwst=F.kleinunternehmer?0:Math.round(total/119*19*100)/100;
    return {items:a,sub,ship,total,mwst,dienst}; }
};
function badge(){ const n=cart.get().reduce((s,x)=>s+x.qty,0); document.querySelectorAll('[data-cartn]').forEach(e=>{ e.textContent=n; e.hidden=!n; }); }

/* ---------- Startklar-Check: was fehlt noch vor dem Verkauf? ---------- */
function missingList(){ const m=[];
  if(!C.shopOpen) m.push('Shop ist noch geschlossen (shopOpen: false in config.js)');
  [['Straße',F.strasse],['E-Mail',F.email]].forEach(([k,v])=>{ if(open(v)) m.push('Firmendaten: '+k); });
  if(!F.kleinunternehmer&&!F.ustId) m.push('Firmendaten: USt-IdNr. fehlt (oder Kleinunternehmer-Status prüfen)');
  const Z=C.zahlung.methoden||{};
  if(Z.vorkasse!==false) [['IBAN',C.zahlung.iban],['Bank',C.zahlung.bank]].forEach(([k,v])=>{ if(open(v)) m.push('Zahlung Vorkasse: '+k); });
  if(Z.paypal&&Z.paypal.clientId&&!/^[A-Za-z0-9_-]{20,}$/.test(Z.paypal.clientId)) m.push('Zahlung: PayPal-Client-ID sieht nicht gültig aus');
  if(open(C.versand.lieferzeit)) m.push('Versand: Lieferzeit');
  C.produkte.filter(p=>p.status==='lieferbar').forEach(p=>{
    if(!(p.bilder||[]).length) m.push(p.name+': Produktfoto fehlt');
    (p.daten||[]).forEach(([k,v])=>{ if(open(v)) m.push(p.name+': '+k); });
    const LB={systemgewicht:'max. Systemgewicht',reifendruck:'max. Reifendruck',reifenbreite:'Reifenbreite',tubeless:'Tubeless ja/nein'};
    Object.entries(p.sicherheit||{}).forEach(([k,v])=>{ if(k!=='hinweis'&&open(v)) m.push(p.name+': '+(LB[k]||k)); });
    if(Z.stripe&&Z.stripe.aktiv){ const links=p.stripe||{};
      const keys=p.optionen?p.optionen.werte:['*'];
      keys.forEach(k=>{ if(!links[k]) m.push(p.name+': Stripe-Payment-Link fehlt ('+k+')'); }); }
  });
  if(C.produktBildQuelle) m.push('Produktbilder liegen extern ('+C.produktBildQuelle+') – besser in assets/img hochladen');
  const SK=C.startklar||{};
  if(!SK.endstopfenFotos) m.push('Lenkerendstopfen: vorläufige Bilder durch eigene Fotos ersetzen, Lizenz der Druckmodelle prüfen (startklar.endstopfenFotos in config.js)');
  if(!SK.rechtstexte) m.push('AGB-Text und Datenschutzerklärung aus dem Rechtstexte-Dienst einsetzen (startklar.rechtstexte in config.js)');
  if(!SK.widerrufServer) m.push('Pflicht: Seite "Vertrag widerrufen" aktiv schalten, braucht Server für automatische Eingangsbestätigung (startklar.widerrufServer in config.js)');
  C.produkte.filter(p=>p.optionen&&p.optionen.bestaetigt===false).forEach(p=>m.push(p.name+': Freilauf-Varianten bestätigen (optionen.bestaetigt in config.js)'));
  C.produkte.filter(p=>p.bildHinweis).forEach(p=>m.push(p.name+': eigene Produktfotos einsetzen (aktuell: '+p.bildHinweis+')'));
  if(!SK.gewerbe) m.push('Gewerbe angemeldet? Erst dann shopOpen auf true setzen (startklar.gewerbe in config.js)');
  return m; }

/* ---------- Kopf und Fuß ---------- */
function chrome(){
  const here=(location.pathname.split('/').pop()||'index.html');
  const nav=[['shop.html','Shop'],['road.html','Road'],['gravel.html','Gravel'],['teile.html','Teile'],['technik.html','So bauen wir'],['about.html','Über uns'],['faq.html','FAQ'],['kontakt.html','Kontakt']].map(([h,t])=>[ROOTP+h,t]);
  const hd=document.createElement('div'); hd.className='chrome';
  hd.innerHTML=`<a class="skip" href="#main">Zum Inhalt springen</a>
  <div class="usp"><div class="wrap">${C.shopOpen?'<span>Laufräder versandkostenfrei</span><span>Prüfprotokoll mit Seriennummer</span><span>14 Tage Widerruf</span>':'<span>Shop öffnet in Kürze</span><span>Alle Produkte bald bestellbar</span><span>Prüfprotokoll mit Seriennummer</span>'}</div></div>
  <header class="hd"><div class="wrap">
    <a class="logo" href="${ROOTP}index.html" aria-label="CUNUMA Startseite">${LOGO}</a>
    <nav class="nav" id="nav"><button type="button" class="nav-close" aria-label="Menü schließen">×</button>${nav.map(([h,t])=>`<a href="${h}"${h===here?' aria-current="page"':''}>${t}</a>`).join('')}</nav>
    <a class="cartlink" href="${ROOTP}warenkorb.html" aria-label="Warenkorb"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 8h14l-1.2 12H6.2L5 8Z"/><path d="M8.5 10V6.5a3.5 3.5 0 0 1 7 0V10"/></svg><span>Warenkorb</span><b data-cartn hidden>0</b></a>
    <button class="burger" aria-label="Menü" aria-controls="nav" aria-expanded="false"><span></span><span></span><span></span></button>
  </div></header>`;
  document.body.prepend(hd); if(CHECK) document.body.classList.add('check');
  const bg=hd.querySelector('.burger'), nv=hd.querySelector('#nav');
  const setNav=o=>{ nv.classList.toggle('open',o); bg.setAttribute('aria-expanded',String(o)); };
  bg.onclick=e=>{ e.stopPropagation(); setNav(!nv.classList.contains('open')); };
  nv.querySelector('.nav-close').onclick=()=>setNav(false);
  document.addEventListener('keydown',e=>{ if(e.key==='Escape') setNav(false); });
  document.addEventListener('click',e=>{ if(nv.classList.contains('open')&&!nv.contains(e.target)) setNav(false); });
  const m=missingList();
  const ft=document.createElement('footer'); ft.className='ft';
  ft.innerHTML=`<div class="wrap"><div class="cols">
    <div><a class="logo" href="${ROOTP}index.html" style="color:var(--ink)">${LOGO}</a><p style="margin-top:12px">Carbon-Laufräder, von Hand eingespeicht in ${esc(F.plzOrt.replace(/^\d+\s*/,''))}.</p>
      <p>${esc(F.inhaber)}<br>${open(F.strasse)&&!CHECK?'':val(F.strasse)+'<br>'}${esc(F.plzOrt)}${open(F.email)?(CHECK?'<br>'+val(F.email):''):`<br><a href="mailto:${esc(F.email)}" style="display:inline">${esc(F.email)}</a>`}${F.telefon?`<br>${esc(F.telefon)}`:''}</p></div>
    <div><h4>Produkte</h4><a href="${ROOTP}gravel.html">Gravel</a><a href="${ROOTP}road.html">Road</a><a href="${ROOTP}teile.html">Teile &amp; Zubehör</a><a href="${ROOTP}shop.html">Alle Produkte</a></div>
    <div><h4>Marke</h4><a href="${ROOTP}technik.html">Technik &amp; Qualität</a><a href="${ROOTP}about.html">Über CUNUMA</a><a href="${ROOTP}faq.html">FAQ</a><a href="${ROOTP}kontakt.html">Kontakt</a></div>
    <div><h4>Service</h4><a class="ft-widerruf" href="${ROOTP}vertrag-widerrufen.html">Vertrag widerrufen</a><a href="${ROOTP}versand.html">Versand &amp; Zahlung</a><a href="${ROOTP}agb.html">AGB</a><a href="${ROOTP}widerruf.html">Widerrufsbelehrung</a><a href="${ROOTP}datenschutz.html">Datenschutz</a><a href="${ROOTP}impressum.html">Impressum</a></div>
  </div>
  ${CHECK&&m.length?`<div class="check-list"><b>Startklar-Check</b> (nur für dich sichtbar, Prüfmodus beenden: ?check=0) – vor dem Verkauf noch offen:<ul>${m.map(x=>`<li>${esc(x)}</li>`).join('')}</ul></div>`:''}
  <div class="base"><span>© ${new Date().getFullYear()} CUNUMA · ${esc(F.inhaber)}</span><span>Technische Angaben nach Herstellerangabe. Preise ${mwstHinweis()}</span></div></div>`;
  document.body.append(ft); badge();
}

/* ---------- Bausteine für Seiten ---------- */
function priceLine(p){ if(p.preis==null) return '<span class="tag">bald bestellbar</span>';
  const ship=(p.bereich==='gravel'||p.bereich==='road')&&C.versand.laufradFrei?'versandkostenfrei in Deutschland':`zzgl. ${eur(C.versand.kleinteilePreis)} Versand (frei ab ${eur(C.versand.frei_ab)})`;
  return `<span class="price">${eur(p.preis)}</span><div class="note">${mwstHinweis()}, ${ship}. <a href="${ROOTP}versand.html">Versand &amp; Zahlung</a></div>`; }
function statusTag(p){ if(p.status==='ausverkauft') return '<span class="tag">ausverkauft</span>';
  if(p.status!=='lieferbar') return '<span class="tag">bald verfügbar</span>';
  return C.shopOpen?'<span class="tag ok">lieferbar</span>':'<span class="tag ok">bald bestellbar</span>'; }
function cardHtml(p){ const im=img(p,0);
  return `<a class="card" href="${ROOTP}product.html?id=${encodeURIComponent(p.id)}"><div class="ph ph-${esc(p.bereich)}">${im?`<img src="${esc(im)}" alt="${esc((p.bildAlt||[])[0]||p.name)}" loading="lazy" decoding="async" onerror="this.remove()">`:`<span class="foto-folgt">${LOGO}<span>Foto folgt</span></span>`}${p.bildHinweis?`<span class="bildhinweis">${esc(p.bildHinweis)}</span>`:''}</div>
  <div class="bd">${statusTag(p)}<h3 style="margin-top:12px">${esc(p.name)}</h3><p class="note" style="margin:0">${esc(p.kurz)}</p><div class="pricerow">${p.preis!=null?`<span class="price">${eur(p.preis)}</span>`:'<span></span>'}<span class="arrow" aria-hidden="true">→</span></div></div></a>`; }

/* ---------- Zahlungsarten ---------- */
function payMethods(){ const Z=C.zahlung.methoden||{vorkasse:true}, L=[];
  if(Z.vorkasse!==false) L.push({id:'vorkasse',name:'Vorkasse per Überweisung',info:'Du bekommst Betrag und Bankverbindung nach der Bestellung.',ok:true});
  L.push({id:'paypal',name:'PayPal, Kreditkarte, Lastschrift oder Später bezahlen',info:'Sichere Zahlung über PayPal – ein PayPal-Konto ist für Karte und Lastschrift nicht nötig.',ok:!!(Z.paypal&&Z.paypal.clientId)});
  L.push({id:'stripe',name:'Kreditkarte, Apple Pay, Google Pay, Klarna oder SEPA-Lastschrift',info:'Sichere Zahlung über Stripe.',ok:!!(Z.stripe&&Z.stripe.aktiv)});
  return L.filter(x=>x.ok||CHECK); }
function payNames(){ return payMethods().filter(x=>x.ok).map(x=>x.name); }
/* Sanftes Einblenden beim Scrollen */
function reveal(){ try{
  if(matchMedia('(prefers-reduced-motion: reduce)').matches||!('IntersectionObserver' in window)) return;
  const els=document.querySelectorAll('.sec,.card,.worlds a,.studio figure,.soon a');
  const io=new IntersectionObserver(es=>es.forEach(e=>{ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } }),{threshold:.06});
  els.forEach(el=>{ if(el.getBoundingClientRect().top>innerHeight*.92){ el.classList.add('reveal'); io.observe(el); } });
  setTimeout(()=>els.forEach(el=>el.classList.add('in')),1600);
}catch(e){} }
document.addEventListener('DOMContentLoaded',reveal);
/* Header schrumpft beim Scrollen, Kennzahlen zählen hoch */
addEventListener('scroll',()=>{ const h=document.querySelector('.hd');
  if(h) h.classList.toggle('scrolled',scrollY>40); },{passive:true});
function countUp(){ try{
  if(matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  document.querySelectorAll('.specbar b').forEach(el=>{
    const node=el.firstChild; if(!node) return;
    const target=parseInt(node.textContent.replace(/\D/g,''),10); if(!target) return;
    const t0=performance.now(), dur=1100; node.textContent='0';
    const step=t=>{ const k=Math.max(0,Math.min(1,(t-t0)/dur)), e=1-Math.pow(1-k,3);
      node.textContent=Math.round(target*e).toLocaleString('de-DE');
      if(k<1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  });
}catch(e){} }
document.addEventListener('DOMContentLoaded',countUp);
/* Scroll-Fortschritt, Parallax, Karten-Tilt */
(function(){ const bar=document.createElement('div'); bar.id='progress';
  document.addEventListener('DOMContentLoaded',()=>document.body.appendChild(bar));
  const claim=document.querySelector('.claim img'), hero=document.querySelector('.hero2 .bg');
  let ticking=false;
  addEventListener('scroll',()=>{ if(ticking) return; ticking=true;
    requestAnimationFrame(()=>{ ticking=false;
      const max=document.documentElement.scrollHeight-innerHeight;
      bar.style.width=(max>0?scrollY/max*100:0)+'%';
      if(matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      if(hero&&scrollY<innerHeight) hero.style.transform='translateY('+(scrollY*.22)+'px)';
      if(claim){ const r=claim.getBoundingClientRect();
        if(r.top<innerHeight&&r.bottom>0)
          claim.style.transform='translateY('+((r.top-innerHeight/2)*-.045)+'px) scale(1.04)'; }
    }); },{passive:true});
  if(matchMedia('(pointer:fine)').matches) document.addEventListener('DOMContentLoaded',()=>{
    document.querySelectorAll('.card').forEach(card=>{
      card.addEventListener('mousemove',e=>{ const r=card.getBoundingClientRect();
        const x=(e.clientX-r.left)/r.width-.5, y=(e.clientY-r.top)/r.height-.5;
        card.style.transform='perspective(900px) rotateY('+(x*7)+'deg) rotateX('+(-y*7)+'deg) translate(-3px,-3px)'; });
      card.addEventListener('mouseleave',()=>{ card.style.transform=''; });
    }); });
})();
/* Wort-Stagger, Clip-Reveal, Magnet-Buttons */
document.addEventListener('DOMContentLoaded',()=>{
  const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const h1=document.querySelector('.hero2 h1');
  if(h1&&!reduced){ let i=0;
    [...h1.childNodes].forEach(node=>{
      if(node.nodeName==='BR') return;
      if(node.nodeType===3){ const frag=document.createDocumentFragment();
        node.textContent.split(/(\s+)/).forEach(part=>{
          if(!part.trim()){ frag.append(part); return; }
          const w=document.createElement('span'); w.className='w';
          const inner=document.createElement('span'); inner.textContent=part;
          inner.style.animationDelay=(0.12+i*0.11)+'s'; i++;
          w.append(inner); frag.append(w); });
        node.replaceWith(frag);
      } else if(node.nodeType===1){ const w=document.createElement('span'); w.className='w';
        const inner=document.createElement('span');
        inner.style.animationDelay=(0.12+i*0.11)+'s'; i++;
        node.replaceWith(w); inner.append(node); w.append(inner); }
    }); }
  if(!reduced&&'IntersectionObserver' in window){
    const io=new IntersectionObserver(es=>es.forEach(e=>{
      if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } }),
      {threshold:.18});
    document.querySelectorAll('.worlds a,.studio figure,.photo').forEach(el=>{
      if(el.getBoundingClientRect().top>innerHeight*.9){ el.classList.add('clipreveal'); io.observe(el); } });
    setTimeout(()=>document.querySelectorAll('.clipreveal').forEach(el=>el.classList.add('in')),2500);
  }
  if(!reduced&&matchMedia('(pointer:fine)').matches)
    document.querySelectorAll('.btn').forEach(btn=>{
      btn.addEventListener('mousemove',e=>{ const r=btn.getBoundingClientRect();
        btn.style.transform='translate('+((e.clientX-r.left-r.width/2)*.16)+'px,'+
          ((e.clientY-r.top-r.height/2)*.28)+'px)'; });
      btn.addEventListener('mouseleave',()=>{ btn.style.transform=''; });
    });
});
window.addEventListener('pageshow',badge);
window.addEventListener('storage',e=>{ if(e.key===KEY) badge(); });
window.SITE={CHECK,payMethods,payNames,C,F,esc,open,val,eur,prod,img,cart,priceLine,statusTag,cardHtml,mwstHinweis,missingList};
document.addEventListener('DOMContentLoaded',chrome);
})();

/* ===== Lightbox: Wischen, Pinch-Zoom, Doppeltipp (kein 3D-Drehen) ===== */
(function(){
  function makeViewer(img){
    if(!img || img.dataset.viewer) return; img.dataset.viewer='1';
    let zoom=1, tx=0, ty=0, pointers=new Map(), pinchDist=0, lastTap=0;
    let startX=0, startY=0, lastX=0, lastY=0, moved=0;
    function apply(){
      /* Pan begrenzen: Bild darf beim Zoomen nicht aus dem Dialog laufen */
      const mx=Math.max(0,(zoom-1)*img.offsetWidth/2), my=Math.max(0,(zoom-1)*img.offsetHeight/2);
      tx=Math.min(mx,Math.max(-mx,tx)); ty=Math.min(my,Math.max(-my,ty));
      img.style.transform='translate('+tx+'px,'+ty+'px) scale('+zoom+')';
    }
    function reset(){ zoom=1; tx=0; ty=0; apply(); }
    img.addEventListener('pointerdown', e=>{
      pointers.set(e.pointerId,{x:e.clientX,y:e.clientY});
      startX=lastX=e.clientX; startY=lastY=e.clientY; moved=0;
      try{ img.setPointerCapture(e.pointerId); }catch(_){}
      const now=Date.now();
      if(now-lastTap<320){ if(zoom>1.05) reset(); else { zoom=2.2; apply(); } }
      lastTap=now;
    });
    img.addEventListener('pointermove', e=>{
      if(!pointers.has(e.pointerId)) return;
      pointers.set(e.pointerId,{x:e.clientX,y:e.clientY});
      if(pointers.size===2){
        const pts=[...pointers.values()];
        const d=Math.hypot(pts[0].x-pts[1].x, pts[0].y-pts[1].y);
        if(pinchDist) zoom=Math.min(4,Math.max(1,zoom*d/pinchDist));
        if(zoom===1){ tx=0; ty=0; }
        pinchDist=d; apply(); return;
      }
      const dx=e.clientX-lastX, dy=e.clientY-lastY;
      moved+=Math.abs(dx)+Math.abs(dy); lastX=e.clientX; lastY=e.clientY;
      if(zoom>1.05){ tx+=dx; ty+=dy; apply(); }
    });
    function end(e){
      const wasSingle = pointers.size===1;
      pointers.delete(e.pointerId); pinchDist=0;
      if(wasSingle && zoom<=1.05){
        const dx=e.clientX-startX, dy=e.clientY-startY;
        if(Math.abs(dx)>48 && Math.abs(dx)>Math.abs(dy)*1.4){
          img.dispatchEvent(new CustomEvent('lb-swipe',{detail:{dir:dx<0?1:-1},bubbles:true}));
        }
      }
    }
    img.addEventListener('pointerup', end);
    img.addEventListener('pointercancel', end);
    img.addEventListener('wheel', e=>{
      e.preventDefault();
      zoom=Math.min(4,Math.max(1,zoom*(e.deltaY<0?1.12:.89)));
      if(zoom===1){ tx=0; ty=0; }
      apply();
    }, {passive:false});
    img.addEventListener('click', e=>{ if(moved>6){ e.preventDefault(); e.stopPropagation(); } }, true);
    img.addEventListener('lb-reset', reset);
    apply();
  }
  document.addEventListener('DOMContentLoaded', ()=>{
    const lbImg=document.getElementById('lbImg');
    if(lbImg){
      lbImg.draggable=false;
      lbImg.addEventListener('dragstart',e=>e.preventDefault());
      makeViewer(lbImg);
      const bar=document.querySelector('.lbbar');
      if(bar && !bar.querySelector('.lb-hint')){
        const h=document.createElement('span'); h.className='lb-hint';
        h.textContent='Wischen: Bild wechseln · Pinch: zoomen · Doppeltipp: Zoom';
        bar.insertBefore(h, bar.children[1]||null);
      }
    }
  });
})();
