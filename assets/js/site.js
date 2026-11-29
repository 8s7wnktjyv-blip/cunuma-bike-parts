/* CUNUMA – gemeinsamer Kopf, Fuß, Warenkorb und Hilfsfunktionen. Daten stehen in config.js. */
(function(){
const C=window.CUNUMA, F=C.firma;
const LOGO='<svg viewBox="0 0 880 175" role="img" aria-label="CUNUMA"><g fill="currentColor"><path d="M88,12L205,12L176,45L111,45L31,142L10,116Z"/><path d="M69,122L184,122L152,158L40,158Z"/><path d="M204,56L212,56L212,115C212,141 230,153 257.5,153C285,153 303,141 303,115L303,56L311,56L311,115C311,146 289,161 257.5,161C226,161 204,146 204,115Z"/><path d="M333,56L342.5,56L431,147.5L431,56L439,56L439,158L429.5,158L341,66.5L341,158L333,158Z"/><path d="M460,56L468,56L468,115C468,141 486,153 513.5,153C541,153 559,141 559,115L559,56L567,56L567,115C567,146 545,161 513.5,161C482,161 460,146 460,115Z"/><path d="M589,56L599,56L653.5,120.5L708,56L718,56L718,158L710,158L710,66.5L653.5,133L597,66.5L597,158L589,158Z"/><path d="M793.5,56L803.5,56L866,158L856.5,158L839.5,130L757.5,130L740.5,158L731,158Z M798.5,65.5L762,122.5L835,122.5Z"/></g></svg>';

const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const open=v=>typeof v!=='string'||/^EINTRAGEN/.test(v)||!v.trim();
/* Wert anzeigen; offene Platzhalter erscheinen gelb als „wird ergänzt“ */
const val=v=>open(v)?'<span class="missing">wird ergänzt</span>':esc(v);
const eur=n=>n==null?'':n.toLocaleString('de-DE',{style:'currency',currency:'EUR'});
const prod=id=>C.produkte.find(p=>p.id===id);
const img=(p,i)=>{ const b=(p.bilder||[])[i||0]; if(!b) return ''; return /^https?:/.test(b)?b:(C.produktBildQuelle||'assets/img/')+b; };
const mwstHinweis=()=>F.kleinunternehmer?'Kein Ausweis der Umsatzsteuer (Kleinunternehmer, § 19 UStG)':'inkl. 19 % MwSt.';

/* ---------- Warenkorb (bleibt im Browser) ---------- */
const KEY='cunuma:cart';
const cart={
  get(){ try{ const a=JSON.parse(localStorage.getItem(KEY)||'[]'); return Array.isArray(a)?a.filter(x=>prod(x.id)&&prod(x.id).preis!=null):[]; }catch(e){ return []; } },
  set(a){ try{ localStorage.setItem(KEY,JSON.stringify(a)); }catch(e){} badge(); },
  add(id,opt,qty){ const a=cart.get(); const k=a.find(x=>x.id===id&&x.opt===opt); if(k) k.qty+=qty; else a.push({id,opt:opt||'',qty}); cart.set(a); },
  qty(i,d){ const a=cart.get(); if(!a[i]) return; a[i].qty=Math.max(1,a[i].qty+d); cart.set(a); },
  del(i){ const a=cart.get(); a.splice(i,1); cart.set(a); },
  clear(){ cart.set([]); },
  totals(){ const a=cart.get(); let sub=0, wheel=false;
    a.forEach(x=>{ const p=prod(x.id); sub+=p.preis*x.qty; if(p.bereich==='gravel'||p.bereich==='road') wheel=true; });
    const v=C.versand; const ship=!a.length?0:((wheel&&v.laufradFrei)||sub>=v.frei_ab)?0:v.kleinteilePreis;
    const total=sub+ship; const mwst=F.kleinunternehmer?0:Math.round(total/119*19*100)/100;
    return {items:a,sub,ship,total,mwst}; }
};
function badge(){ const n=cart.get().reduce((s,x)=>s+x.qty,0); document.querySelectorAll('[data-cartn]').forEach(e=>{ e.textContent=n; e.hidden=!n; }); }

/* ---------- Startklar-Check: was fehlt noch vor dem Verkauf? ---------- */
function missingList(){ const m=[];
  [['Straße',F.strasse],['E-Mail',F.email]].forEach(([k,v])=>{ if(open(v)) m.push('Firmendaten: '+k); });
  [['IBAN',C.zahlung.iban],['Bank',C.zahlung.bank]].forEach(([k,v])=>{ if(open(v)) m.push('Zahlung: '+k); });
  if(open(C.versand.lieferzeit)) m.push('Versand: Lieferzeit');
  C.produkte.filter(p=>p.status==='lieferbar').forEach(p=>{ const LB={systemgewicht:'max. Systemgewicht',reifendruck:'max. Reifendruck',reifenbreite:'Reifenbreite',tubeless:'Tubeless ja/nein'}; Object.entries(p.sicherheit||{}).forEach(([k,v])=>{ if(open(v)) m.push(p.name+': '+(LB[k]||k)); }); });
  if(C.produktBildQuelle) m.push('Produktbilder liegen noch bei FreeMilk – in assets/img hochladen');
  m.push('AGB-Text und Datenschutzerklärung aus dem Rechtstexte-Dienst einsetzen');
  return m; }

/* ---------- Kopf und Fuß ---------- */
function chrome(){
  const here=(location.pathname.split('/').pop()||'index.html');
  const nav=[['shop.html','Shop'],['gravel.html','Gravel'],['road.html','Road'],['teile.html','Teile'],['technik.html','So bauen wir'],['about.html','Über uns'],['faq.html','Fragen'],['kontakt.html','Kontakt']];
  const ICART='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M3 4h2l2.4 11.2a1.5 1.5 0 0 0 1.5 1.2h8.6a1.5 1.5 0 0 0 1.5-1.1L21 8H6.2"/><circle cx="9.5" cy="20" r="1.2"/><circle cx="17.5" cy="20" r="1.2"/></svg>';
  const IMENU='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 7h18M3 12h18M3 17h18"/></svg>';
  const hd=document.createElement('div');
  hd.innerHTML=`<a class="skip" href="#main">Zum Inhalt springen</a>
  ${C.shopOpen?'':`<div class="demo"><div class="wrap">Der Shop öffnet in Kürze. Bestellen ist noch nicht möglich – <a href="kontakt.html">schreib uns</a>, wenn du vormerken möchtest.</div></div>`}
  <header class="hd"><div class="wrap">
    <a class="logo" href="index.html" aria-label="CUNUMA Startseite">${LOGO}</a>
    <nav class="nav" id="nav">${nav.map(([h,t])=>`<a href="${h}"${h===here?' aria-current="page"':''}>${t}</a>`).join('')}</nav>
    <a class="cartlink" href="warenkorb.html" aria-label="Warenkorb">${ICART}<span class="cl-t">Warenkorb</span><b data-cartn hidden>0</b></a>
    <button class="burger" aria-label="Menü öffnen" aria-controls="nav" aria-expanded="false">${IMENU}</button>
  </div></header>`;
  document.body.prepend(hd);
  const bg=hd.querySelector('.burger'), nv=hd.querySelector('#nav');
  bg.onclick=()=>{ const o=nv.classList.toggle('open'); bg.setAttribute('aria-expanded',o); };
  const m=missingList();
  const ft=document.createElement('footer'); ft.className='ft';
  ft.innerHTML=`<div class="wrap"><div class="cols">
    <div><a class="logo" href="index.html">${LOGO}</a><p style="margin-top:16px">Carbon-Laufräder, von Hand eingespeicht in ${esc(F.plzOrt.replace(/^\d+\s*/,''))}.</p>
      <p>${esc(F.inhaber)}<br>${val(F.strasse)}<br>${esc(F.plzOrt)}<br>${open(F.email)?val(F.email):`<a href="mailto:${esc(F.email)}" style="display:inline">${esc(F.email)}</a>`}${F.telefon?`<br>${esc(F.telefon)}`:''}</p></div>
    <div><h4>Produkte</h4><a href="gravel.html">Gravel</a><a href="road.html">Road</a><a href="teile.html">Teile</a><a href="shop.html">Alle Produkte</a></div>
    <div><h4>Marke</h4><a href="technik.html">So bauen wir</a><a href="about.html">Über CUNUMA</a><a href="faq.html">Fragen &amp; Antworten</a><a href="kontakt.html">Kontakt</a></div>
    <div><h4>Service</h4><a href="versand.html">Versand &amp; Zahlung</a><a href="agb.html">AGB</a><a href="widerruf.html">Widerrufsbelehrung</a><a href="datenschutz.html">Datenschutz</a><a href="impressum.html">Impressum</a></div>
  </div>
  ${!C.shopOpen&&m.length?`<div class="check-list"><b>Startklar-Check</b> (verschwindet, wenn der Shop geöffnet ist) – vor dem Verkauf noch offen:<ul>${m.map(x=>`<li>${esc(x)}</li>`).join('')}</ul></div>`:''}
  <div class="base"><span>© ${new Date().getFullYear()} CUNUMA · ${esc(F.inhaber)}</span><span>Technische Angaben nach Herstellerangabe. Preise ${mwstHinweis()}.</span></div></div>`;
  document.body.append(ft); badge();
}

/* ---------- Bausteine für Seiten ---------- */
function priceLine(p){ if(p.preis==null) return '<span class="status">In Entwicklung</span>';
  const ship=(p.bereich==='gravel'||p.bereich==='road')&&C.versand.laufradFrei?'versandkostenfrei in Deutschland':`zzgl. ${eur(C.versand.kleinteilePreis)} Versand (frei ab ${eur(C.versand.frei_ab)})`;
  return `<span class="price" style="font-size:28px">${eur(p.preis)}</span><div class="note">${mwstHinweis()}, ${ship}. <a href="versand.html">Versand und Zahlung</a></div>`; }
function statusTag(p){ return p.status==='lieferbar'?'<span class="status ok">Sofort lieferbar</span>':p.status==='ausverkauft'?'<span class="status">Ausverkauft</span>':'<span class="status">Bald verfügbar</span>'; }
function cardHtml(p){ const im=img(p,0);
  return `<a class="card" href="product.html?id=${encodeURIComponent(p.id)}"><div class="ph">${im?`<img src="${esc(im)}" alt="${esc(p.name)}" loading="lazy" onerror="this.remove()">`:'Foto folgt'}</div>
  <div class="bd"><h3>${esc(p.name)}</h3><p class="note" style="margin:0">${esc(p.kurz)}</p><div class="row">${p.preis!=null?`<span class="price">${eur(p.preis)}</span>`:'<span></span>'}${statusTag(p)}</div></div></a>`; }
function toast(html){ let t=document.querySelector('.toast'); if(!t){ t=document.createElement('div'); t.className='toast'; t.setAttribute('role','status'); document.body.append(t); }
  t.innerHTML=html; requestAnimationFrame(()=>t.classList.add('show')); clearTimeout(t._h); t._h=setTimeout(()=>t.classList.remove('show'),4500); }

window.SITE={C,F,esc,open,val,eur,prod,img,cart,priceLine,statusTag,cardHtml,mwstHinweis,missingList,toast};
document.addEventListener('DOMContentLoaded',chrome);
})();
