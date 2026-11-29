#!/usr/bin/env python3
"""Erzeugt die HTML-Seiten der CUNUMA-Website (einmalig bzw. nach Textänderungen hier).
Daten wie Firma, Preise, Versand stehen NICHT hier, sondern in assets/js/config.js.
Aufruf: python3 tools/build_pages.py"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HEAD = """<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta name="theme-color" content="#ffffff"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<link rel="stylesheet" href="assets/css/site.css">
<script src="assets/js/config.js"></script><script src="assets/js/site.js"></script>
</head><body><main id="main">
"""
FOOT = "\n</main>{script}</body></html>\n"

def page(name, title, desc, body, script=""):
    s = HEAD.format(title=title, desc=desc) + body + FOOT.format(script=("<script>\n" + script + "\n</script>\n") if script else "")
    open(os.path.join(ROOT, name), "w", encoding="utf-8").write(s)

# ---------------- Startseite ----------------
WHEEL = r'''<svg class="wheel" viewBox="0 0 520 520" role="img" aria-label="Zeichnung eines Laufrads mit 24 Speichen und Messpunkten">
<circle class="rim" cx="260" cy="260" r="230"/><circle class="rimin" cx="260" cy="260" r="216"/>
<line class="spoke" style="animation-delay:0.00s" x1="278.8" y1="271.5" x2="472.0" y2="260.0"/><line class="spoke" style="animation-delay:0.03s" x1="280.6" y1="281.8" x2="464.8" y2="314.9"/><line class="spoke" style="animation-delay:0.06s" x1="282.0" y1="259.4" x2="443.6" y2="366.0"/><line class="spoke" style="animation-delay:0.09s" x1="289.2" y1="267.0" x2="409.9" y2="409.9"/><line class="spoke" style="animation-delay:0.12s" x1="259.4" y1="282.0" x2="366.0" y2="443.6"/><line class="spoke" style="animation-delay:0.15s" x1="251.5" y1="288.8" x2="314.9" y2="464.8"/><line class="spoke" style="animation-delay:0.18s" x1="271.5" y1="278.8" x2="260.0" y2="472.0"/><line class="spoke" style="animation-delay:0.21s" x1="268.5" y1="288.8" x2="205.1" y2="464.8"/><line class="spoke" style="animation-delay:0.24s" x1="240.7" y1="270.5" x2="154.0" y2="443.6"/><line class="spoke" style="animation-delay:0.27s" x1="230.8" y1="267.0" x2="110.1" y2="409.9"/><line class="spoke" style="animation-delay:0.30s" x1="249.5" y1="279.3" x2="76.4" y2="366.0"/><line class="spoke" style="animation-delay:0.33s" x1="239.4" y1="281.8" x2="55.2" y2="314.9"/><line class="spoke" style="animation-delay:0.36s" x1="241.2" y1="248.5" x2="48.0" y2="260.0"/><line class="spoke" style="animation-delay:0.39s" x1="239.4" y1="238.2" x2="55.2" y2="205.1"/><line class="spoke" style="animation-delay:0.42s" x1="238.0" y1="260.6" x2="76.4" y2="154.0"/><line class="spoke" style="animation-delay:0.45s" x1="230.8" y1="253.0" x2="110.1" y2="110.1"/><line class="spoke" style="animation-delay:0.48s" x1="260.6" y1="238.0" x2="154.0" y2="76.4"/><line class="spoke" style="animation-delay:0.51s" x1="268.5" y1="231.2" x2="205.1" y2="55.2"/><line class="spoke" style="animation-delay:0.54s" x1="248.5" y1="241.2" x2="260.0" y2="48.0"/><line class="spoke" style="animation-delay:0.57s" x1="251.5" y1="231.2" x2="314.9" y2="55.2"/><line class="spoke" style="animation-delay:0.60s" x1="279.3" y1="249.5" x2="366.0" y2="76.4"/><line class="spoke" style="animation-delay:0.63s" x1="289.2" y1="253.0" x2="409.9" y2="110.1"/><line class="spoke" style="animation-delay:0.66s" x1="270.5" y1="240.7" x2="443.6" y2="154.0"/><line class="spoke" style="animation-delay:0.69s" x1="280.6" y1="238.2" x2="464.8" y2="205.1"/><circle class="hub" cx="260" cy="260" r="34"/><circle cx="260" cy="260" r="9" fill="#1F2428"/><circle cx="409.0" cy="346.0" r="4" fill="#2B59C3"/><text class="lbl" x="417.0" y="338.0">121 kgf</text><circle cx="174.0" cy="409.0" r="4" fill="#2B59C3"/><text class="lbl" x="182.0" y="401.0">118 kgf</text><circle cx="111.0" cy="174.0" r="4" fill="#2B59C3"/><text class="lbl" x="119.0" y="166.0">124 kgf</text></svg>'''
page("index.html", "CUNUMA — Carbon-Laufräder mit Prüfprotokoll", "CUNUMA G50: Carbon-Laufradsatz für Gravel, von Hand eingespeicht, jedes Laufrad mit Prüfprotokoll und Seriennummer. 790 € inkl. MwSt.", """
<section class="hero"><div class="wrap split">
  <div><p class="kicker">Carbon-Laufräder aus Uttenreuth bei Erlangen</p>
  <h1>Jedes Laufrad mit Protokoll.</h1>
  <p class="lead">Von Hand eingespeicht, Speiche für Speiche vermessen. Was wir messen, steht schwarz auf weiß im Prüfprotokoll, das jedem Satz beiliegt.</p>
  <div class="btns"><a class="btn" href="product.html?id=cunuma-g50">G50 ansehen</a><a class="btn ghost" href="technik.html">So bauen wir</a></div></div>
  <div class="wheelbox">""" + WHEEL + """
   <div class="protokoll" aria-label="Beispiel eines Prüfprotokolls"><h4>Prüfprotokoll G50 <span>Hinterrad</span></h4>
    <table><tr><td>Seriennummer</td><td>CU-G50-0001</td></tr><tr><td>Speichenspannung Antriebsseite</td><td class="mess">Ø 124 kgf</td></tr>
    <tr><td>Abweichung der Speichen</td><td class="mess">± 4 %</td></tr><tr><td>Rundlauf</td><td class="mess">0,15 mm</td></tr><tr><td>Seitenschlag</td><td class="mess">0,10 mm</td></tr></table>
    <p class="bsp">Beispielwerte zur Veranschaulichung. Die echten Werte stehen im Protokoll deines Satzes.</p></div>
  </div>
</div></section>

<section class="sec dunkel"><div class="wrap">
  <div class="split" style="align-items:end"><div><h2>Der G50.</h2><p class="lead">Unser erster Laufradsatz – für Gravel, lange Tage und Wege, die sich ändern.</p></div>
  <div id="g50buy" style="justify-self:end;text-align:right"></div></div>
  <div class="big-specs"><div><b>50 mm</b><span>Felgenhöhe</span></div><div><b>30 mm</b><span>Maulweite innen</span></div><div><b>1.410 g</b><span>Gewicht Satz (Herstellerangabe)</span></div><div><b>36T</b><span>Ratchet-Freilauf</span></div></div>
  <div class="split" style="margin-top:46px"><div class="photo" id="g50img" style="aspect-ratio:4/3"></div>
  <div><table class="spec"><tr><td>Laufradgröße</td><td>28 Zoll (700C)</td></tr><tr><td>Außenbreite</td><td>36 mm</td></tr><tr><td>Speichen</td><td>24 je Laufrad</td></tr><tr><td>Freilaufkörper</td><td>SRAM XDR, Shimano Micro Spline oder HG</td></tr><tr><td>Bremse</td><td>Scheibenbremse</td></tr></table>
  <div class="btns"><a class="btn" href="product.html?id=cunuma-g50">Zum G50</a></div></div></div>
</div></section>

<section class="sec"><div class="wrap">
  <h2>So entsteht ein Satz.</h2><p class="lead">Vier Schritte, jeder dokumentiert. Nichts davon ist Marketing – es ist der Ablauf in der Werkstatt.</p>
  <ol class="steps">
   <li><h3>Teile auswählen</h3><p>Felgen und Naben mit Prüfbericht des Herstellers. Jede Felge und jede Nabe wird vor dem Aufbau sichtgeprüft.</p></li>
   <li><h3>Einspeichen</h3><p>Von Hand, von einem gelernten Fahrradmonteur. Speichenlänge und Kreuzung passend zu Felge und Nabe.</p></li>
   <li><h3>Spannen und zentrieren</h3><p>Speichenspannung mit dem Tensiometer, Rund- und Seitenschlag auf Zehntelmillimeter.</p></li>
   <li><h3>Protokollieren</h3><p>Messwerte und Seriennummer ins Prüfprotokoll. Es liegt jedem Satz bei, zusammen mit einer deutschen Anleitung.</p></li>
  </ol>
</div></section>

<section class="sec hell"><div class="wrap split">
  <div><div class="photo" style="aspect-ratio:16/10"><img src="assets/img/rider.jpg" alt="Rennradfahrer auf einer Küstenstraße" loading="lazy"></div><p class="caption">Symbolbild</p></div>
  <div><h2>Road ist in Arbeit.</h2><p class="lead">Der erste Rennrad-Laufradsatz entsteht nach demselben Ablauf. Daten und Preis veröffentlichen wir, sobald sie feststehen.</p><div class="btns"><a class="btn ghost" href="road.html">Vormerken</a></div>
  <h3 style="margin-top:40px">Kleinteile aus dem eigenen 3D-Druck</h3><p class="muted">Lenkerendstopfen und Flaschenhalter – leicht und dezent. Bald im Shop.</p><a href="teile.html">Zu den Teilen</a></div>
</div></section>
""", """
const S=SITE, p=S.prod('cunuma-g50'); const u=S.img(p,1)||S.img(p,0);
if(u) document.getElementById('g50img').innerHTML=`<img src="${S.esc(u)}" alt="CUNUMA G50 Felge" loading="lazy" onerror="this.remove()">`;
document.getElementById('g50buy').innerHTML=`<span class="price" style="font-size:34px;font-weight:300">${S.eur(p.preis)}</span><div class="note">${S.mwstHinweis()}, versandkostenfrei</div>`;
""")

# ---------------- Listen: Shop, Gravel, Road, Teile ----------------
def listpage(name, title, eyebrow, h1, lead, filt, extra=""):
    page(name, title + " — CUNUMA", lead, f"""
<section class="sec"><div class="wrap"><p class="kicker">{eyebrow}</p><h1>{h1}</h1><p class="lead">{lead}</p>
<div class="grid3" id="list" style="margin-top:34px"></div>{extra}</div></section>""",
    f"const S=SITE; const L=S.C.produkte.filter({filt}); document.getElementById('list').innerHTML=L.length?L.map(S.cardHtml).join(''):'<p class=\"note\">Noch keine Produkte.</p>';")

listpage("shop.html", "Shop", "Shop", "Alle Produkte.", "Laufräder und Teile von CUNUMA. Preise inkl. MwSt.", "p=>true")
listpage("gravel.html", "Gravel", "Gravel", "Für Wege, die sich ändern.", "Der G50: 28 Zoll, 50 mm Felgenhöhe, 30 mm Maulweite innen, 24 Speichen.", "p=>p.bereich==='gravel'")
listpage("road.html", "Road", "Road", "In Entwicklung.", "Das erste Rennrad-Laufrad folgt nach dem G50 – gleicher Aufbau, gleiche Prüfung. Daten und Preis veröffentlichen wir, sobald sie feststehen.", "p=>p.bereich==='road'",
 """<div class="box" style="margin-top:30px;max-width:560px"><h3>Benachrichtigen lassen</h3><p class="note">Schreib uns eine kurze E-Mail – wir melden uns, sobald der Rennrad-Laufradsatz verfügbar ist. Wir speichern deine Adresse nur dafür.</p><a class="btn ghost" href="kontakt.html?betreff=Rennrad-Laufradsatz">Per E-Mail vormerken</a></div>""")
listpage("teile.html", "Teile", "Aus dem eigenen 3D-Druck", "Leicht. Dezent. Passend.", "Lenkerendstopfen und Flaschenhalter aus technischem Kunststoff, im eigenen 3D-Druck gefertigt und vor dem Verkauf geprüft.", "p=>p.bereich==='teile'")

# ---------------- Produktseite ----------------
page("product.html", "Produkt — CUNUMA", "Produktdetails, technische Daten, Sicherheitsangaben und Bestellung.", """
<section class="sec" style="padding-top:40px"><div class="wrap" id="pd"><p class="note">Produkt wird geladen …</p></div></section>""", r"""
const S=SITE, id=new URLSearchParams(location.search).get('id')||'cunuma-g50', p=S.prod(id), el=document.getElementById('pd');
if(!p){ el.innerHTML='<h1 style="font-size:44px">Produkt nicht gefunden.</h1><div class="btns"><a class="btn" href="shop.html">Zum Shop</a></div>'; }
else{
  document.title=p.name+' — CUNUMA';
  const pics=(p.bilder||[]).map((b,i)=>S.img(p,i)).filter(Boolean);
  const sh=p.sicherheit, canBuy=p.preis!=null&&p.status==='lieferbar';
  const bereich={gravel:'Gravel',road:'Road',teile:'Teile'}[p.bereich]||'';
  el.innerHTML=`<p class="note" style="margin-bottom:18px"><a href="shop.html">Shop</a> / <a href="${p.bereich}.html">${bereich}</a></p>
  <div class="pd">
   <div class="gal">${pics.length?`<div class="scroller" id="sc">${pics.map((u,i)=>`<img src="${S.esc(u)}" alt="${S.esc(p.name)}, Bild ${i+1} von ${pics.length}" ${i?'loading="lazy"':''} onerror="this.remove()">`).join('')}</div>
     ${pics.length>1?`<div class="thumbs">${pics.map((u,i)=>`<button data-i="${i}" ${i?'':'aria-current="true"'} aria-label="Bild ${i+1} zeigen"><img src="${S.esc(u)}" alt="" loading="lazy" onerror="this.parentNode.remove()"></button>`).join('')}</div>`:''}`
     :'<div class="empty">Foto folgt</div>'}</div>
   <div class="buy">${S.statusTag(p)}<h1>${S.esc(p.name)}</h1><p class="lead" style="font-size:19px">${S.esc(p.kurz)}</p>
    <div style="margin:22px 0 6px">${S.priceLine(p)}</div>
    <p style="margin-top:18px">${S.esc(p.text)}</p>
    ${p.optionen?`<label id="optl">${S.esc(p.optionen.titel)}</label><div class="opt" role="radiogroup" aria-labelledby="optl">${p.optionen.werte.map((w,i)=>`<label><input type="radio" name="opt" value="${S.esc(w)}" ${i?'':'checked'}>${S.esc(w)}</label>`).join('')}</div>
    <details style="margin-top:12px;border-top:1px solid var(--nabe)"><summary style="font-size:16px">Welcher Freilaufkörper passt zu meiner Schaltung?</summary><div>
      <label for="fh">Deine Schaltung</label><select id="fh"><option value="">Bitte wählen</option>
      <option value="SRAM XDR">SRAM 12- oder 13-fach mit 10er-Ritzel (AXS, XPLR, Eagle)</option>
      <option value="Shimano HG">Shimano Rennrad 11- und 12-fach, GRX 2-fach</option>
      <option value="Shimano Micro Spline">Shimano MTB 12-fach (Deore bis XTR), GRX 1×12</option>
      <option value="Shimano HG">8- bis 11-fach mit 11er-Ritzel (Shimano oder SRAM)</option>
      <option value="-">Campagnolo</option></select>
      <p id="fhr" style="margin-top:8px"></p><p class="note">Richtwert. Im Zweifel schick uns Modell und Kassette – wir prüfen es.</p></div></details>`:''}
    ${canBuy&&p.bestand!=null&&p.bestand<=3?`<p style="margin-top:18px"><b>Nur noch ${p.bestand} verfügbar.</b></p>`:''}
    ${canBuy?`<p class="note" style="margin-top:8px">Lieferzeit: ${S.val(S.C.versand.lieferzeit)}</p><div class="btns" style="margin-top:16px"><button class="btn full" id="add">In den Warenkorb</button></div>`
      :`<div class="btns"><a class="btn ghost" href="kontakt.html?betreff=${encodeURIComponent(p.name+' vormerken')}">Vormerken lassen</a></div>`}
    <ul class="trust">${p.bereich==='teile'?'<li>Eigener 3D-Druck</li><li>Vor dem Verkauf geprüft</li>':'<li>Von Hand eingespeicht</li><li>Prüfprotokoll mit Seriennummer</li><li>Versandkostenfrei</li>'}<li>14 Tage Widerrufsrecht</li><li>2 Jahre Gewährleistung</li></ul>
   </div></div>
   ${p.daten&&p.daten.length?`<div class="split" style="margin-top:70px;align-items:start"><div><h2 style="font-size:34px">Technische Daten</h2><table class="spec">${p.daten.map(([k,v])=>`<tr><td>${S.esc(k)}</td><td>${S.val(v)}</td></tr>`).join('')}</table><p class="note" style="margin-top:10px">Angaben nach Herstellerangabe der Teile.</p>
    ${p.lieferumfang?`<h2 style="font-size:34px;margin-top:40px">Lieferumfang</h2><table class="spec">${p.lieferumfang.map(x=>`<tr><td colspan="2" style="color:inherit;width:auto">${S.esc(x)}</td></tr>`).join('')}</table>`:''}</div>
   <div>${sh?`<h2 style="font-size:34px">Sicherheit und Grenzwerte</h2><table class="spec">
     <tr><td>Max. Systemgewicht (Fahrer, Rad, Gepäck)</td><td>${S.val(sh.systemgewicht)}</td></tr>
     <tr><td>Max. Reifendruck</td><td>${S.val(sh.reifendruck)}</td></tr><tr><td>Empfohlene Reifenbreite</td><td>${S.val(sh.reifenbreite)}</td></tr>
     <tr><td>Tubeless-ready</td><td>${S.val(sh.tubeless)}</td></tr></table><p class="note" style="margin-top:10px">${S.esc(sh.hinweis)}</p>
     <h3 style="margin-top:30px">Hersteller</h3><p class="muted">${S.esc(S.F.marke)}, ${S.esc(S.F.inhaber)}<br>${S.val(S.F.strasse)}, ${S.esc(S.F.plzOrt)}<br>${S.val(S.F.email)}</p>`:''}</div></div>`:''}
  ${canBuy?`<div class="stickybuy" id="sb"><div><b>${S.eur(p.preis)}</b><div class="note" style="font-size:12px">${S.mwstHinweis()}</div></div><button class="btn" id="add2">In den Warenkorb</button></div>`:''}`;
  /* Galerie: Wischen und Vorschaubilder */
  const sc=document.getElementById('sc'), th=[...document.querySelectorAll('.thumbs button')];
  th.forEach(b=>b.onclick=()=>{ sc.scrollTo({left:sc.clientWidth*(+b.dataset.i),behavior:'smooth'}); });
  if(sc) sc.addEventListener('scroll',()=>{ const i=Math.round(sc.scrollLeft/Math.max(1,sc.clientWidth)); th.forEach((b,k)=>b.toggleAttribute('aria-current',k===i)); },{passive:true});
  /* In den Warenkorb */
  const add=()=>{ const o=(document.querySelector('input[name=opt]:checked')||{}).value||'';
    const have=S.cart.get().filter(x=>x.id===p.id).reduce((n,x)=>n+x.qty,0);
    if(p.bestand!=null&&have>=p.bestand){ S.toast('Mehr als '+p.bestand+' Stück sind gerade nicht verfügbar.'); return; }
    S.cart.add(p.id,o,1); S.toast(`${S.esc(p.name)}${o?' ('+S.esc(o)+')':''} liegt im Warenkorb. <a href="warenkorb.html">Zur Kasse</a>`); };
  ['add','add2'].forEach(i=>{ const b=document.getElementById(i); if(b) b.onclick=add; });
  /* Kaufleiste am Handy, sobald der Hauptknopf aus dem Bild ist */
  const sb=document.getElementById('sb'), mainBtn=document.getElementById('add');
  if(sb&&mainBtn&&'IntersectionObserver' in window){ document.body.classList.add('has-sticky'); new IntersectionObserver(e=>sb.classList.toggle('show',!e[0].isIntersecting&&e[0].boundingClientRect.top<0)).observe(mainBtn); }
  /* Freilauf-Helfer */
  const fh=document.getElementById('fh'); if(fh) fh.onchange=()=>{ const v=fh.value, r=document.getElementById('fhr');
    if(!v){ r.textContent=''; return; } if(v==='-'){ r.textContent='Für Campagnolo bieten wir derzeit keinen Freilaufkörper an.'; return; }
    r.innerHTML='Passend: <b>'+S.esc(v)+'</b> – ist oben ausgewählt.'; const i=[...document.querySelectorAll('input[name=opt]')].find(x=>x.value===v); if(i) i.checked=true; };
  /* Suchmaschinen: Produktdaten */
  if(p.preis!=null){ const ld=document.createElement('script'); ld.type='application/ld+json';
    ld.textContent=JSON.stringify({'@context':'https://schema.org','@type':'Product',name:p.name,description:p.text,brand:{'@type':'Brand',name:'CUNUMA'},image:pics,sku:p.id,
      offers:{'@type':'Offer',price:p.preis.toFixed(2),priceCurrency:'EUR',availability:p.status==='lieferbar'?'https://schema.org/InStock':'https://schema.org/PreOrder',url:location.href}});
    document.head.append(ld); }
}""")

# ---------------- Warenkorb + Kasse ----------------
page("warenkorb.html", "Warenkorb — CUNUMA", "Warenkorb und Bestellung bei CUNUMA.", """
<section class="sec" style="padding-top:44px"><div class="wrap"><h1 style="font-size:clamp(38px,5vw,60px);margin-bottom:26px">Warenkorb</h1><div id="cart"></div></div></section>""", r"""
const S=SITE, C=S.C, F=S.F, el=document.getElementById('cart');
const FIELDS=[['n','Vor- und Nachname','name','text',true],['e','E-Mail','email','email',true],['s','Straße und Hausnummer','street-address','text',true],['z','PLZ','postal-code','text',true],['o','Ort','address-level2','text',true],['t','Telefon (freiwillig, für Rückfragen zur Lieferung)','tel','tel',false]];
const saved=(()=>{ try{ return JSON.parse(sessionStorage.getItem('cunuma:form')||'{}'); }catch(e){ return {}; } })();
function check(id){ const i=document.getElementById(id); if(!i) return true; const v=i.value.trim(); let m='';
  if(id==='e'&&!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) m='Bitte eine gültige E-Mail-Adresse eingeben.';
  else if(id==='z'&&!/^\d{5}$/.test(v)) m='Bitte eine fünfstellige Postleitzahl eingeben (Lieferung nur in Deutschland).';
  else if(['n','s','o'].includes(id)&&v.length<2) m='Bitte ausfüllen.';
  i.setAttribute('aria-invalid',m?'true':'false'); const e=document.getElementById('err-'+id); if(e) e.textContent=m; return !m; }
function render(){
  const T=S.cart.totals();
  if(!T.items.length){ el.innerHTML='<div class="empty"><p class="lead">Dein Warenkorb ist leer.</p><div class="btns"><a class="btn" href="product.html?id=cunuma-g50">G50 ansehen</a><a class="btn ghost" href="shop.html">Zum Shop</a></div></div>'; return; }
  el.innerHTML=`<div class="checkout">
  <div>${T.items.map((x,i)=>{ const p=S.prod(x.id), u=S.img(p,0); return `<div class="line"><div class="img">${u?`<img src="${S.esc(u)}" alt="" onerror="this.remove()">`:''}</div>
    <div><b style="font-weight:500">${S.esc(p.name)}</b>${x.opt?`<div class="note">${S.esc(x.opt)}</div>`:''}<div style="margin-top:8px;display:flex;align-items:center;flex-wrap:wrap;gap:6px"><div class="qty"><button data-m="${i}" aria-label="Menge verringern">−</button><span aria-live="polite">${x.qty}</span><button data-p="${i}" aria-label="Menge erhöhen">+</button></div><button class="linkbtn" data-d="${i}">Entfernen</button></div></div>
    <b style="font-weight:500">${S.eur(p.preis*x.qty)}</b></div>`; }).join('')}
   <h2 style="font-size:30px;margin-top:44px">Lieferadresse</h2><p class="note">Lieferung nur innerhalb ${S.esc(C.versand.land)}s. Die Adresse gilt auch als Rechnungsadresse.</p>
   <form id="f" novalidate>${FIELDS.map(([id,lab,ac,ty,req])=>`<div><label for="${id}">${lab}${req?'':''}</label><input id="${id}" type="${ty}" autocomplete="${ac}" ${req?'required':''} ${id==='z'?'inputmode="numeric" maxlength="5"':''} value="${S.esc(saved[id]||'')}"><p class="err" id="err-${id}" aria-live="polite"></p></div>`).join('')}
    <label for="a">Anmerkung (freiwillig)</label><textarea id="a">${S.esc(saved.a||'')}</textarea></form></div>
  <div class="box"><h2 style="font-size:26px">Übersicht</h2>
   <table class="sum">${T.items.map(x=>{ const p=S.prod(x.id); return `<tr><td>${x.qty} × ${S.esc(p.name)}${x.opt?`<div class="note">${S.esc(x.opt)}</div>`:''}</td><td>${S.eur(p.preis*x.qty)}</td></tr>`; }).join('')}
   <tr><td>Zwischensumme</td><td>${S.eur(T.sub)}</td></tr><tr><td>Versand (${S.esc(C.versand.dienst)})</td><td>${T.ship?S.eur(T.ship):'kostenlos'}</td></tr>
   <tr class="total"><td>Gesamtpreis</td><td>${S.eur(T.total)}</td></tr>
   <tr><td class="note">${F.kleinunternehmer?S.mwstHinweis():'darin enthalten 19 % MwSt.'}</td><td class="note">${F.kleinunternehmer?'':S.eur(T.mwst)}</td></tr></table>
   <p class="note" style="margin-top:12px">Zahlung: ${S.esc(C.zahlung.art)}, fällig innerhalb von ${C.zahlung.frist} Tagen.<br>Lieferzeit: ${S.val(C.versand.lieferzeit)}.</p>
   <label class="check" style="margin-top:18px"><input type="checkbox" id="agb"><span>Ich habe die <a href="agb.html" target="_blank">AGB</a> gelesen und akzeptiere sie.</span></label><p class="err" id="err-agb"></p>
   <p class="note">Hinweise zum <a href="widerruf.html" target="_blank">Widerrufsrecht</a> und zum <a href="datenschutz.html" target="_blank">Datenschutz</a>.</p>
   <button class="btn full" id="buy" ${C.shopOpen?'':'disabled'}>Zahlungspflichtig bestellen</button>
   <p class="note" id="msg" aria-live="polite" style="margin-top:10px">${C.shopOpen?'Nach dem Tippen öffnet sich dein E-Mail-Programm mit der fertigen Bestellung. Mit dem Absenden ist sie bei uns, du bekommst eine Bestätigung mit Bankverbindung.':'Der Shop öffnet in Kürze – Bestellen ist noch nicht möglich.'}</p>
  </div></div>`;
  el.querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>{ S.cart.qty(+b.dataset.m,-1); keep(); render(); });
  el.querySelectorAll('[data-p]').forEach(b=>b.onclick=()=>{ const x=S.cart.get()[+b.dataset.p], p=S.prod(x.id); const have=S.cart.get().filter(y=>y.id===x.id).reduce((n,y)=>n+y.qty,0);
    if(p.bestand!=null&&have>=p.bestand){ S.toast('Mehr als '+p.bestand+' Stück sind gerade nicht verfügbar.'); return; } S.cart.qty(+b.dataset.p,1); keep(); render(); });
  el.querySelectorAll('[data-d]').forEach(b=>b.onclick=()=>{ S.cart.del(+b.dataset.d); keep(); render(); });
  FIELDS.forEach(([id])=>{ const i=document.getElementById(id); i.addEventListener('blur',()=>{ if(i.value) check(id); }); i.addEventListener('input',keep); });
  document.getElementById('a').addEventListener('input',keep);
  document.getElementById('buy').onclick=buy;
}
function keep(){ const o={}; [...FIELDS.map(f=>f[0]),'a'].forEach(id=>{ const i=document.getElementById(id); if(i) o[id]=i.value; }); try{ sessionStorage.setItem('cunuma:form',JSON.stringify(o)); }catch(e){} }
function buy(){
  const msg=document.getElementById('msg'), v=id=>document.getElementById(id).value.trim();
  if(!C.shopOpen){ msg.textContent='Der Shop ist noch nicht geöffnet.'; return; }
  const ok=FIELDS.filter(f=>f[4]).map(f=>check(f[0])).every(Boolean);
  const agb=document.getElementById('agb').checked; document.getElementById('err-agb').textContent=agb?'':'Bitte die AGB bestätigen.';
  if(!ok||!agb){ msg.textContent='Bitte die markierten Felder prüfen.'; const f=document.querySelector('[aria-invalid=true]'); if(f) f.focus(); return; }
  const T=S.cart.totals(), d=new Date(), nr='CU-'+d.toISOString().slice(0,10).replace(/-/g,'')+'-'+Math.random().toString(36).slice(2,6).toUpperCase();
  const lines=T.items.map(x=>{ const p=S.prod(x.id); return `${x.qty} x ${p.name}${x.opt?' ('+x.opt+')':''}: ${S.eur(p.preis*x.qty)}`; });
  const body=[`Bestellung ${nr}`,'',...lines,'',`Zwischensumme: ${S.eur(T.sub)}`,`Versand: ${S.eur(T.ship)}`,`Gesamtpreis: ${S.eur(T.total)} (${F.kleinunternehmer?'ohne USt.':'inkl. '+S.eur(T.mwst)+' MwSt.'})`,`Zahlung: ${C.zahlung.art}`,'',`Name: ${v('n')}`,`E-Mail: ${v('e')}`,`Adresse: ${v('s')}, ${v('z')} ${v('o')}`,v('t')?`Telefon: ${v('t')}`:'',v('a')?`Anmerkung: ${v('a')}`:'','',`AGB akzeptiert am ${d.toLocaleString('de-DE')}`].filter(Boolean).join('\n');
  try{ sessionStorage.setItem('cunuma:last',JSON.stringify({nr,total:T.total,body,items:T.items})); }catch(e){}
  location.href=`mailto:${encodeURIComponent(F.email)}?subject=${encodeURIComponent('Bestellung '+nr)}&body=${encodeURIComponent(body)}`;
  setTimeout(()=>{ S.cart.clear(); try{ sessionStorage.removeItem('cunuma:form'); }catch(e){} location.href='danke.html'; },1200);
}
render();""")

page("danke.html", "Danke — CUNUMA", "Bestellung bei CUNUMA.", """
<section class="sec"><div class="wrap" style="max-width:720px" id="d"></div></section>""", r"""
const S=SITE, Z=S.C.zahlung; let o=null; try{ o=JSON.parse(sessionStorage.getItem('cunuma:last')||'null'); }catch(e){}
document.getElementById('d').innerHTML=o?`<h1 style="font-size:44px">Fast geschafft.</h1>
<p class="lead">Bitte sende die vorbereitete E-Mail mit deiner Bestellung <b>${S.esc(o.nr)}</b> ab. Erst dann ist sie bei uns. Wir bestätigen sie dir per E-Mail.</p>
<div class="box"><h3>Zahlung per Überweisung</h3><table class="spec"><tr><td>Betrag</td><td><b>${S.eur(o.total)}</b></td></tr><tr><td>Kontoinhaber</td><td>${S.esc(Z.kontoinhaber)}</td></tr><tr><td>IBAN</td><td>${S.val(Z.iban)}</td></tr>${Z.bic?`<tr><td>BIC</td><td>${S.esc(Z.bic)}</td></tr>`:''}<tr><td>Bank</td><td>${S.val(Z.bank)}</td></tr><tr><td>Verwendungszweck</td><td>${S.esc(o.nr)}</td></tr></table>
<p class="note">Bitte erst nach unserer Bestätigung überweisen. Versand nach Zahlungseingang.</p></div>
<p class="note">Hat sich kein E-Mail-Programm geöffnet? Dann schick die Bestellung an ${S.val(S.F.email)}:</p><pre style="white-space:pre-wrap;background:#f4f4f2;padding:14px;border-radius:6px;font-size:13px">${S.esc(o.body)}</pre>`
:'<h1 style="font-size:44px">Danke.</h1><p class="lead">Keine offene Bestellung gefunden.</p><a class="btn" href="shop.html">Zum Shop</a>';""")

# ---------------- Technik (ehrlich) ----------------
page("technik.html", "So bauen wir — CUNUMA", "Wie CUNUMA Laufräder aufbaut und prüft: geprüfte Teile, Handarbeit, Protokoll.", """
<section class="sec"><div class="wrap"><p class="kicker">So bauen wir</p><h1>Gemessen, nicht geschätzt.</h1>
<p class="lead" style="margin-top:20px">Wir entwickeln keine Felgen im Labor. Wir wählen geprüfte Teile aus, bauen sie von Hand zu Laufrädern auf und prüfen jedes einzelne – nachvollziehbar und dokumentiert.</p>
<ol class="steps">
 <li><h3>Teile auswählen</h3><p>Carbonfelgen und Naben von Herstellern, die Prüfberichte für ihre Teile vorlegen. Vor dem Aufbau prüfen wir jede Felge und jede Nabe auf Schäden und Maßhaltigkeit.</p></li>
 <li><h3>Einspeichen</h3><p>Ein gelernter Fahrradmonteur speicht jedes Laufrad von Hand ein – Speichenlänge und Kreuzung passend zu Felge und Nabe.</p></li>
 <li><h3>Spannen und zentrieren</h3><p>Gleichmäßige Speichenspannung mit dem Tensiometer, Rund- und Seitenschlag auf Zehntelmillimeter ausgerichtet.</p></li>
 <li><h3>Protokollieren</h3><p>Spannung, Rund- und Seitenschlag und die Seriennummer kommen ins Prüfprotokoll, das jedem Satz beiliegt.</p></li>
</ol></div></section>
<section class="sec hell"><div class="wrap split"><div><div class="photo" style="aspect-ratio:4/3"><img src="assets/img/weave.jpg" alt="Carbon-Gewebe in Nahaufnahme" loading="lazy"></div><p class="caption">Symbolbild</p></div>
<div><h2>Ehrlich statt laut.</h2><p class="lead">Gewicht und Maße stammen vom Hersteller der Teile, und so kennzeichnen wir sie auch. Zertifikate oder Prüfsiegel behaupten wir nicht. Was wir selbst tun, steht im Protokoll.</p><div class="btns"><a class="btn" href="product.html?id=cunuma-g50">Zum G50</a></div></div></div></section>
""")

# ---------------- Über uns ----------------
page("about.html", "Über CUNUMA", "CUNUMA: Carbon-Laufräder von einem gelernten Fahrradmonteur aus Uttenreuth bei Erlangen.", """
<section class="sec"><div class="wrap"><p class="kicker">Über CUNUMA</p><h1 style="font-size:clamp(36px,6vw,72px)">Präzision ist<br>eine Entscheidung.</h1>
<p class="lead">CUNUMA baut Laufräder für Menschen, die ihr Material kennen. Nicht lauter, nicht billiger – sondern sorgfältig im Detail.</p></div></section>
<section class="sec soft"><div class="wrap grid2"><div><h2>Wer dahintersteht.</h2><p>CUNUMA ist die Laufradmarke von Dominik Böhm, gelernter Fahrradmonteur aus Uttenreuth bei Erlangen. Er hat ein eigenes Fahrradgeschäft mit eigener Fahrradmarke geführt und baut die CUNUMA-Laufräder selbst auf.</p>
<p>Ein guter Tag auf dem Rad lässt sich nicht kaufen. Man kann aber dafür sorgen, dass die Laufräder nicht der Grund für einen schlechten sind.</p></div>
<div><h3>Woran wir uns messen lassen</h3><table class="spec"><tr><td>Präzision</td><td>Spannung und Rundlauf gemessen, nicht geschätzt.</td></tr><tr><td>Qualität</td><td>Jedes Laufrad mit Protokoll – nicht nur ein gutes Einzelstück.</td></tr><tr><td>Funktion</td><td>Was keine Aufgabe hat, kommt weg.</td></tr><tr><td>Ehrlichkeit</td><td>Herstellerangaben als solche gekennzeichnet.</td></tr></table></div></div></section>
""")

# ---------------- FAQ ----------------
page("faq.html", "FAQ — CUNUMA", "Fragen zu CUNUMA Laufrädern, Bestellung, Versand, Widerruf und Pflege.", """
<section class="sec"><div class="wrap" style="max-width:820px"><p class="kicker">FAQ</p><h1 style="font-size:clamp(36px,6vw,64px)">Fragen und Antworten.</h1>
<h3 style="margin-top:30px">Produkt</h3>
<details><summary>Welche Daten hat der G50?</summary><p>28 Zoll, 50 mm Felgenhöhe, 30 mm Maulweite innen, 36 mm Außenbreite, 24 Speichen, 1.410 g je Satz, 36T-Ratchet-Freilauf. Die Angaben stammen vom Hersteller der Teile. <a href="product.html?id=cunuma-g50">Zur Produktseite</a></p></details>
<details><summary>Welche Freilaufkörper gibt es?</summary><p>SRAM XDR, Shimano Micro Spline oder Shimano HG. Du wählst ihn bei der Bestellung, er ist später wechselbar.</p></details>
<details><summary>Wer baut die Laufräder?</summary><p>Ein gelernter Fahrradmonteur baut jeden Satz von Hand auf und prüft ihn. Jeder Satz kommt mit Prüfprotokoll und Seriennummer.</p></details>
<details><summary>Kommt ein Rennrad-Laufrad?</summary><p>Ja, es ist in Entwicklung. <a href="road.html">Mehr zu Road</a></p></details>
<h3 style="margin-top:30px">Bestellung &amp; Versand</h3>
<details><summary>Wie bestelle ich?</summary><p>Produkt in den Warenkorb legen, Angaben ausfüllen und „Zahlungspflichtig bestellen“ tippen. Dein E-Mail-Programm öffnet sich mit der fertigen Bestellung – mit dem Absenden ist sie bei uns. Du bekommst eine Bestätigung mit Bankverbindung.</p></details>
<details><summary>Wie bezahle ich?</summary><p id="fz"></p></details>
<details><summary>Was kostet der Versand?</summary><p id="fv"></p></details>
<details><summary>Kann ich zurückgeben?</summary><p>Als Verbraucher hast du ein 14-tägiges Widerrufsrecht. Details in der <a href="widerruf.html">Widerrufsbelehrung</a>.</p></details>
<h3 style="margin-top:30px">Pflege</h3>
<details><summary>Wie pflege ich Carbon-Laufräder?</summary><p>Mit Wasser und einem weichen Tuch reinigen, keine Lösungsmittel, keinen Hochdruckreiniger in Lagernähe. Speichenspannung und Lager regelmäßig prüfen lassen, Drehmomente nur nach Herstellerangabe.</p></details>
</div></section>""", """
const S=SITE, C=S.C; document.getElementById('fz').textContent=C.zahlung.art+' – die Bankverbindung steht in der Bestellbestätigung.';
document.getElementById('fv').innerHTML='Laufradsätze versandkostenfrei innerhalb '+S.esc(C.versand.land)+'s. Kleinteile '+S.eur(C.versand.kleinteilePreis)+', ab '+S.eur(C.versand.frei_ab)+' frei. Lieferzeit: '+S.val(C.versand.lieferzeit)+'. <a href=\\"versand.html\\">Versand &amp; Zahlung</a>';""")

# ---------------- Kontakt ----------------
page("kontakt.html", "Kontakt — CUNUMA", "Kontakt zu CUNUMA.", """
<section class="sec"><div class="wrap grid2" style="align-items:start"><div><p class="kicker">Kontakt</p><h1 style="font-size:clamp(36px,6vw,64px)">Schreib uns.</h1><p class="lead">Fragen zu Laufrädern, Kompatibilität oder einer Bestellung – wir antworten per E-Mail.</p><p id="adr"></p></div>
<form class="box" id="kf"><label for="kn">Name</label><input id="kn" autocomplete="name"><label for="kb">Betreff</label><input id="kb"><label for="km">Nachricht</label><textarea id="km" required></textarea>
<button class="btn" style="margin-top:14px">E-Mail öffnen</button><p class="note">Dein E-Mail-Programm öffnet sich mit der Nachricht. Wir speichern nichts auf dieser Website.</p></form></div></section>""", r"""
const S=SITE, F=S.F; document.getElementById('adr').innerHTML=`${S.esc(F.inhaber)}<br>${S.val(F.strasse)}<br>${S.esc(F.plzOrt)}<br>${S.val(F.email)}${F.telefon?'<br>'+S.esc(F.telefon):''}`;
const q=new URLSearchParams(location.search).get('betreff'); if(q) document.getElementById('kb').value=q;
document.getElementById('kf').onsubmit=e=>{ e.preventDefault(); const v=id=>document.getElementById(id).value;
 location.href=`mailto:${encodeURIComponent(F.email)}?subject=${encodeURIComponent(v('kb')||'Anfrage CUNUMA')}&body=${encodeURIComponent((v('km')||'')+'\n\n'+(v('kn')||''))}`; };""")

# ---------------- Versand & Zahlung ----------------
page("versand.html", "Versand & Zahlung — CUNUMA", "Versandkosten, Lieferzeit und Zahlungsarten bei CUNUMA.", """
<section class="sec"><div class="wrap legal"><h1 style="font-size:44px">Versand &amp; Zahlung</h1><div id="v"></div></div></section>""", r"""
const S=SITE, C=S.C, V=C.versand;
document.getElementById('v').innerHTML=`<h2>Lieferung</h2><p>Wir liefern nur innerhalb ${S.esc(V.land)}s mit ${S.esc(V.dienst)}.</p>
<table class="spec"><tr><td>Laufradsätze</td><td>${V.laufradFrei?'versandkostenfrei':S.eur(V.kleinteilePreis)}</td></tr><tr><td>Kleinteile</td><td>${S.eur(V.kleinteilePreis)}, ab ${S.eur(V.frei_ab)} Warenwert versandkostenfrei</td></tr><tr><td>Lieferzeit</td><td>${S.val(V.lieferzeit)}</td></tr></table>
<h2>Zahlung</h2><p>${S.esc(C.zahlung.art)}. Nach deiner Bestellung bekommst du eine Bestätigung mit Bankverbindung und Betrag. Bitte zahle innerhalb von ${C.zahlung.frist} Tagen; wir versenden nach Zahlungseingang.</p>
<h2>Preise</h2><p>Alle Preise in Euro, ${S.mwstHinweis()}.</p>
<h2>Gewährleistung</h2><p>Es gilt das gesetzliche Mängelhaftungsrecht (zwei Jahre ab Lieferung). Bei einem Mangel melde dich bitte per E-Mail mit Bestellnummer und Fotos.</p>
<h2>Widerruf</h2><p>Als Verbraucher hast du ein 14-tägiges Widerrufsrecht. Details in der <a href="widerruf.html">Widerrufsbelehrung</a>.</p>`;""")

# ---------------- Impressum ----------------
page("impressum.html", "Impressum — CUNUMA", "Impressum von CUNUMA.", """
<section class="sec"><div class="wrap legal"><h1 style="font-size:44px">Impressum</h1><div id="i"></div></div></section>""", r"""
const S=SITE, F=S.F;
document.getElementById('i').innerHTML=`<h2>Angaben gemäß § 5 DDG</h2><p>${S.esc(F.inhaber)}<br>${S.esc(F.marke)}<br>${S.val(F.strasse)}<br>${S.esc(F.plzOrt)}<br>${S.esc(F.land)}</p>
<h2>Kontakt</h2><p>E-Mail: ${S.val(F.email)}${F.telefon?'<br>Telefon: '+S.esc(F.telefon):''}</p>
${F.ustId?`<h2>Umsatzsteuer-ID</h2><p>Umsatzsteuer-Identifikationsnummer gemäß § 27a UStG: ${S.esc(F.ustId)}</p>`:''}
<h2>Verbraucherstreitbeilegung</h2><p>Wir sind nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
<h2>Bildnachweis</h2><p>Mit „Symbolbild“ gekennzeichnete Bilder sind Visualisierungen und zeigen nicht das verkaufte Produkt.</p>`;""")

# ---------------- Datenschutz (Grundgerüst) ----------------
page("datenschutz.html", "Datenschutz — CUNUMA", "Datenschutzerklärung von CUNUMA.", """
<section class="sec"><div class="wrap legal"><h1 style="font-size:44px">Datenschutz</h1>
<p class="missing" style="display:inline-block;padding:6px 10px">Vorläufige Fassung – wird vor Shop-Eröffnung durch einen geprüften Rechtstexte-Dienst ersetzt.</p><div id="ds"></div></div></section>""", r"""
const S=SITE, F=S.F, C=S.C;
document.getElementById('ds').innerHTML=`<h2>Verantwortlicher</h2><p>${S.esc(F.inhaber)}, ${S.val(F.strasse)}, ${S.esc(F.plzOrt)}, E-Mail: ${S.val(F.email)}</p>
<h2>Hosting</h2><p>Diese Website wird über GitHub Pages (GitHub Inc., USA) bereitgestellt. Beim Aufruf verarbeitet der Anbieter technisch notwendige Daten wie IP-Adresse und Zeitpunkt (Art. 6 Abs. 1 lit. f DSGVO).</p>
${C.produktBildQuelle?`<p>Produktbilder werden derzeit von einem weiteren Server geladen (${S.esc(new URL(C.produktBildQuelle).host)}); dabei wird deine IP-Adresse an diesen Anbieter übertragen.</p>`:''}
<h2>Keine Cookies, kein Tracking</h2><p>Wir setzen keine Cookies und keine Analyse- oder Werbedienste ein. Der Warenkorb wird nur in deinem Browser gespeichert (localStorage) und nicht an uns übertragen.</p>
<h2>Bestellung und Kontakt per E-Mail</h2><p>Bestellungen und Anfragen erreichen uns per E-Mail. Wir verarbeiten deine Angaben (Name, Adresse, E-Mail, ggf. Telefon) zur Abwicklung des Vertrags bzw. deiner Anfrage (Art. 6 Abs. 1 lit. b DSGVO) und bewahren Rechnungsdaten nach den gesetzlichen Fristen auf (Art. 6 Abs. 1 lit. c DSGVO). Zur Lieferung geben wir Name und Adresse an den Versanddienstleister weiter.</p>
<h2>Deine Rechte</h2><p>Du hast das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung, Datenübertragbarkeit und Widerspruch sowie auf Beschwerde bei einer Aufsichtsbehörde, z. B. dem Bayerischen Landesamt für Datenschutzaufsicht.</p>`;""")

# ---------------- AGB (Platzhalter) ----------------
page("agb.html", "AGB — CUNUMA", "Allgemeine Geschäftsbedingungen von CUNUMA.", """
<section class="sec"><div class="wrap legal"><h1 style="font-size:44px">Allgemeine Geschäftsbedingungen</h1>
<p class="missing" style="display:inline-block;padding:6px 10px">Der AGB-Text wird vor der Shop-Eröffnung aus einem geprüften Rechtstexte-Dienst eingesetzt. Solange ist Bestellen nicht möglich.</p></div></section>""")

# ---------------- Widerruf (gesetzliches Muster) ----------------
page("widerruf.html", "Widerrufsbelehrung — CUNUMA", "Widerrufsbelehrung und Muster-Widerrufsformular von CUNUMA.", """
<section class="sec"><div class="wrap legal"><h1 style="font-size:44px">Widerrufsbelehrung</h1><div id="w"></div></div></section>""", r"""
const S=SITE, F=S.F, adr=`${S.esc(F.inhaber)}, ${S.esc(F.marke)}, ${S.val(F.strasse)}, ${S.esc(F.plzOrt)}, E-Mail: ${S.val(F.email)}${F.telefon?', Telefon: '+S.esc(F.telefon):''}`;
document.getElementById('w').innerHTML=`<h2>Widerrufsrecht</h2>
<p>Sie haben das Recht, binnen vierzehn Tagen ohne Angabe von Gründen diesen Vertrag zu widerrufen.</p>
<p>Die Widerrufsfrist beträgt vierzehn Tage ab dem Tag, an dem Sie oder ein von Ihnen benannter Dritter, der nicht der Beförderer ist, die Waren in Besitz genommen haben bzw. hat.</p>
<p>Um Ihr Widerrufsrecht auszuüben, müssen Sie uns (${adr}) mittels einer eindeutigen Erklärung (z. B. ein mit der Post versandter Brief oder E-Mail) über Ihren Entschluss, diesen Vertrag zu widerrufen, informieren. Sie können dafür das beigefügte Muster-Widerrufsformular verwenden, das jedoch nicht vorgeschrieben ist.</p>
<p>Zur Wahrung der Widerrufsfrist reicht es aus, dass Sie die Mitteilung über die Ausübung des Widerrufsrechts vor Ablauf der Widerrufsfrist absenden.</p>
<h2>Folgen des Widerrufs</h2>
<p>Wenn Sie diesen Vertrag widerrufen, haben wir Ihnen alle Zahlungen, die wir von Ihnen erhalten haben, einschließlich der Lieferkosten (mit Ausnahme der zusätzlichen Kosten, die sich daraus ergeben, dass Sie eine andere Art der Lieferung als die von uns angebotene, günstigste Standardlieferung gewählt haben), unverzüglich und spätestens binnen vierzehn Tagen ab dem Tag zurückzuzahlen, an dem die Mitteilung über Ihren Widerruf dieses Vertrags bei uns eingegangen ist. Für diese Rückzahlung verwenden wir dasselbe Zahlungsmittel, das Sie bei der ursprünglichen Transaktion eingesetzt haben, es sei denn, mit Ihnen wurde ausdrücklich etwas anderes vereinbart; in keinem Fall werden Ihnen wegen dieser Rückzahlung Entgelte berechnet.</p>
<p>Wir können die Rückzahlung verweigern, bis wir die Waren wieder zurückerhalten haben oder bis Sie den Nachweis erbracht haben, dass Sie die Waren zurückgesandt haben, je nachdem, welches der frühere Zeitpunkt ist.</p>
<p>Sie haben die Waren unverzüglich und in jedem Fall spätestens binnen vierzehn Tagen ab dem Tag, an dem Sie uns über den Widerruf dieses Vertrags unterrichten, an uns zurückzusenden oder zu übergeben. Die Frist ist gewahrt, wenn Sie die Waren vor Ablauf der Frist von vierzehn Tagen absenden.</p>
<p>Sie tragen die unmittelbaren Kosten der Rücksendung der Waren.</p>
<p>Sie müssen für einen etwaigen Wertverlust der Waren nur aufkommen, wenn dieser Wertverlust auf einen zur Prüfung der Beschaffenheit, Eigenschaften und Funktionsweise der Waren nicht notwendigen Umgang mit ihnen zurückzuführen ist.</p>
<h2>Muster-Widerrufsformular</h2>
<p>(Wenn Sie den Vertrag widerrufen wollen, dann füllen Sie bitte dieses Formular aus und senden Sie es zurück.)</p>
<p>– An ${adr}:<br>– Hiermit widerrufe(n) ich/wir (*) den von mir/uns (*) abgeschlossenen Vertrag über den Kauf der folgenden Waren (*)/die Erbringung der folgenden Dienstleistung (*)<br>– Bestellt am (*)/erhalten am (*)<br>– Name des/der Verbraucher(s)<br>– Anschrift des/der Verbraucher(s)<br>– Unterschrift des/der Verbraucher(s) (nur bei Mitteilung auf Papier)<br>– Datum</p><p>(*) Unzutreffendes streichen.</p>`;""")

page("404.html", "Seite nicht gefunden — CUNUMA", "Seite nicht gefunden.", """
<section class="sec"><div class="wrap"><h1 style="font-size:48px">Seite nicht gefunden.</h1><p class="lead">Diese Seite gibt es nicht (mehr).</p><div class="btns"><a class="btn" href="index.html">Zur Startseite</a><a class="btn ghost" href="shop.html">Zum Shop</a></div></div></section>""")
BASE = "https://8s7wnktjyv-blip.github.io/cunuma-bike-parts/"
pages = ["", "shop.html", "gravel.html", "road.html", "teile.html", "product.html?id=cunuma-g50", "technik.html", "about.html", "faq.html", "kontakt.html", "versand.html", "widerruf.html", "impressum.html", "datenschutz.html", "agb.html"]
open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{BASE}{p.replace('&','&amp;')}</loc></url>\n" for p in pages) + "</urlset>\n")
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nDisallow: /warenkorb.html\nDisallow: /danke.html\nSitemap: {BASE}sitemap.xml\n")
open(os.path.join(ROOT, ".nojekyll"), "w").write("")
print("ok")
