#!/usr/bin/env python3
"""Erzeugt die HTML-Seiten der CUNUMA-Website (einmalig bzw. nach Textänderungen hier).
Daten wie Firma, Preise, Versand stehen NICHT hier, sondern in assets/js/config.js.
Aufruf: python3 tools/build_pages.py"""
import os, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HEAD = """<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta name="theme-color" content="#ffffff"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<link rel="stylesheet" href="assets/css/site.css?v={VER}">
<script src="assets/js/config.js?v={VER}"></script><script src="assets/js/site.js?v={VER}"></script>
</head><body><main id="main">
"""
FOOT = "\n</main>{script}</body></html>\n"

_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VER = hashlib.sha1(b"".join(open(os.path.join(_R, f), "rb").read() for f in ["assets/js/config.js", "assets/js/site.js", "assets/css/site.css"])).hexdigest()[:8]

def page(name, title, desc, body, script=""):
    s = HEAD.format(title=title, desc=desc, VER=VER) + body + FOOT.format(script=("<script>\n" + script + "\n</script>\n") if script else "")
    open(os.path.join(ROOT, name), "w", encoding="utf-8").write(s)

# ---------------- Startseite (Aufbau wie die FreeMilk-Seite) ----------------
page("index.html", "CUNUMA — Carbon-Laufräder für Road & Gravel | Engineered for the Ride", "Der CUNUMA CG50: Carbon-Laufradsatz für Gravel, 28 Zoll, 50 mm Felgenhöhe, 30 mm Maulweite innen, 24 Loch, 36T-Ratchet-Freilauf, 1.410 g.", """
<section class="sec"><div class="wrap grid2">
  <div><h1>ENGINEERED<br>FOR THE RIDE.</h1>
  <p class="lead">Performance beginnt bei jedem Detail.</p>
  <p class="note" style="font-size:15px">CUNUMA CG50 · 28 Zoll · 50 mm Felgenhöhe<br>30 mm Maulweite · 24 Loch · <span id="heroprice"></span></p>
  <div class="btns"><a class="btn" href="shop.html">Laufräder entdecken</a><a class="btn ghost" href="technik.html">So bauen wir</a></div></div>
  <div class="photo"><img src="assets/img/g50.jpg" alt="CUNUMA CG50 Laufradsatz, Vorder- und Hinterrad auf weißem Grund"></div>
</div></section>

<section class="sec"><div class="wrap">
  <h2>Zwei Disziplinen.<br>Eine Konstruktionssprache.</h2><a class="more" href="shop.html">Alle Laufräder <span aria-hidden="true">→</span></a>
  <div class="worlds">
    <a href="road.html"><img src="assets/img/road-rider.jpg" alt="Rennradfahrer mit CUNUMA-Laufrädern auf der Landstraße" loading="lazy"><div><b>ROAD</b><p>In Entwicklung: Das erste Road-Laufrad folgt. Die Konstruktionslogik des CG50 ist die Grundlage.</p><span>Laufräder ansehen →</span></div></a>
    <a href="gravel.html"><img src="https://cunuma-vbjv.freemilk.app/assets/img/gravel-rider.jpg" onerror="this.onerror=null;this.src='assets/img/gravel.jpg'" alt="Gravelfahrer in den Bergen" loading="lazy"><div><b>GRAVEL</b><p>Der CG50: 28 Zoll, 50 mm Felgenhöhe, 30 mm Maulweite, 24 Loch. Das erste Laufrad von CUNUMA.</p><span>Laufräder ansehen →</span></div></a>
  </div>
</div></section>

<section class="sec dark"><div class="wrap">
  <h2>Was ein Laufrad ausmacht.</h2><p class="lead">Felge und Nabe: die zwei Teile, an denen bei CUNUMA jede Entscheidung hängt.</p>
  <div class="studio">
    <figure><img src="assets/img/g50-felge.jpg" alt="CUNUMA Carbonfelge" loading="lazy"><figcaption><b>Felge</b> · Carbon, 50 mm</figcaption></figure>
    <figure><img src="assets/img/g50-naben.jpg" alt="CUNUMA Naben vorne und hinten" loading="lazy"><figcaption><b>Nabe</b> · 36T Ratchet</figcaption></figure>
  </div>
</div></section>

<section class="sec"><div class="wrap" style="max-width:860px">
  <h2>DESIGNED WITH PURPOSE.</h2>
  <p class="lead">Jedes Detail erfüllt einen Zweck. Funktion, Material und Design sollen eine Einheit sein – und was wir behaupten, steht im Prüfprotokoll.</p>
  <div class="btns"><a class="btn ghost" href="technik.html">So bauen wir</a></div>
</div></section>

<section class="sec soft"><div class="wrap">
  <h2>Von der Auswahl zum Protokoll.</h2><p class="lead">Drei Schritte, die bei CUNUMA nicht verhandelbar sind.</p>
  <div class="grid3" style="margin-top:30px">
    <div><p class="eyebrow">01 / Auswahl</p><h3>Geprüfte Teile.</h3><p class="note">Felgen und Naben kommen mit Prüfbericht des Herstellers. Jede Felge und jede Nabe wird vor dem Einspeichen sichtgeprüft.</p></div>
    <div><p class="eyebrow">02 / Aufbau</p><h3>Von Hand eingespeicht.</h3><p class="note">Ein gelernter Fahrradmonteur bringt jede Speiche mit dem Tensiometer auf Spannung und richtet Rund- und Seitenschlag aus.</p></div>
    <div><p class="eyebrow">03 / Protokoll</p><h3>Was nicht gemessen ist, gilt nicht.</h3><p class="note">Speichenspannung, Rund- und Seitenschlag und die Seriennummer stehen im Prüfprotokoll, das jedem Satz beiliegt.</p></div>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2>Ein Laufrad. Der CG50.</h2>
  <div class="grid2" style="margin-top:24px;align-items:start">
    <div class="photo"><img src="assets/img/g50.jpg" alt="CUNUMA CG50 Laufradsatz, Paaransicht" loading="lazy"></div>
    <div><p class="eyebrow">CUNUMA CG50</p><h3 style="font-size:26px">28 Zoll. 50 Millimeter. 36 Zähne.</h3>
    <p class="note" style="font-size:15px">Carbonfelge mit 50 Millimetern Höhe und 30 Millimetern Maulweite, 24 Speichenlöcher und ein 36T-Ratchet-Freilauf. Erhältlich mit XDR-, Micro-Spline- oder HG-Freilaufkörper.</p>
    <table class="spec" style="margin-top:10px">
      <tr><td>Laufradgröße</td><td>28 Zoll</td></tr><tr><td>Felgenhöhe</td><td>50 mm</td></tr><tr><td>Maulweite innen</td><td>30 mm</td></tr>
      <tr><td>Außenbreite</td><td>36 mm</td></tr><tr><td>Speichenlöcher</td><td>24</td></tr><tr><td>Gewicht (Satz)</td><td>1.410 g</td></tr>
      <tr><td>Freilauf</td><td>36T Ratchet</td></tr><tr><td>Freilaufkörper</td><td>XDR / Micro Spline / HG</td></tr></table>
    <div id="g50price" style="margin:20px 0 0"></div><p class="note">Technische Angaben nach Herstellerangabe.</p>
    <div class="btns"><a class="btn" href="product.html?id=cunuma-g50">Zum CG50</a><a class="btn ghost" href="shop.html">Alle Produkte</a></div></div>
  </div>
</div></section>

<section class="band tall"><img src="assets/img/rider.jpg" alt="Rennradfahrer auf einer Küstenstraße" loading="lazy"><div class="wrap">
  <h2 style="font-size:clamp(30px,5vw,56px)">Ein gutes Laufrad fällt nicht auf.<br>Es arbeitet.</h2>
  <p class="lead">CUNUMA – Engineered for the Ride.</p>
  <div class="btns"><a class="btn" style="background:#fff;color:#111;border-color:#fff" href="shop.html">Laufräder entdecken</a><a class="btn ghost" href="about.html">Über CUNUMA</a></div>
</div></section>
""", """
const S=SITE, p=S.prod('cunuma-g50');
document.getElementById('heroprice').textContent=S.eur(p.preis).replace(',00','');
document.getElementById('g50price').innerHTML=S.priceLine(p);
""")

# ---------------- Listen: Shop, Gravel, Road, Teile ----------------
def listpage(name, title, eyebrow, h1, lead, filt, extra=""):
    page(name, title + " — CUNUMA", lead, f"""
<section class="sec"><div class="wrap"><p class="eyebrow">{eyebrow}</p><h1 style="font-size:clamp(36px,6vw,72px)">{h1}</h1><p class="lead">{lead}</p>
<div class="grid3" id="list" style="margin-top:34px"></div>{extra}</div></section>""",
    f"const S=SITE; const L=S.C.produkte.filter({filt}); document.getElementById('list').innerHTML=L.length?L.map(S.cardHtml).join(''):'<p class=\"note\">Noch keine Produkte.</p>'; const so=document.getElementById('soon'); if(so) so.innerHTML=S.C.produkte.filter(p=>p.status==='bald').map(p=>`<a href=\"product.html?id=${{encodeURIComponent(p.id)}}\"><b>${{S.esc(p.name)}}</b><div class=\"note\">${{S.esc(p.kurz)}}</div></a>`).join('');")

page("shop.html", "Shop — CUNUMA", "Alle Produkte von CUNUMA: Carbon-Laufräder sowie Teile und Zubehör. Preise inkl. MwSt.", """
<section class="sec"><div class="wrap"><p class="eyebrow">Shop</p><h1 style="font-size:clamp(36px,6vw,72px)">Alle Produkte.</h1><p class="lead">Laufräder, Teile und Zubehör von CUNUMA. Preise inkl. MwSt.</p>
<nav class="jump"><a href="#laufraeder">Laufräder</a><a href="#teile">Teile &amp; Zubehör</a><a href="#bald">Demnächst</a></nav>
<h2 id="laufraeder" class="shoph">Laufräder</h2><p class="note">Von Hand eingespeicht, vermessen und mit Prüfprotokoll.</p><div class="grid3" id="l1" style="margin-top:20px"></div>
<h2 id="teile" class="shoph">Teile &amp; Zubehör</h2><p class="note">Lenkerendstopfen aus eigenem 3D-Druck und Felgen-Decals in deiner Wunschfarbe.</p><div class="grid3" id="l2" style="margin-top:20px"></div>
<h2 id="bald" class="shoph">Demnächst</h2><div class="soon" id="soon"></div>
</div></section>""", r"""
const S=SITE, P=S.C.produkte, on=p=>p.status!=='bald', wheel=p=>p.bereich==='gravel'||p.bereich==='road';
const fill=(id,L)=>{ const e=document.getElementById(id); e.innerHTML=L.length?L.map(S.cardHtml).join(''):'<p class="note">Gerade nichts verfügbar.</p>'; };
fill('l1',P.filter(p=>on(p)&&wheel(p))); fill('l2',P.filter(p=>on(p)&&!wheel(p)));
const B=P.filter(p=>!on(p)); document.getElementById('soon').innerHTML=B.map(p=>`<a href="product.html?id=${encodeURIComponent(p.id)}"><b>${S.esc(p.name)}</b><div class="note">${S.esc(p.kurz)}</div></a>`).join('');
if(!B.length){ document.getElementById('bald').remove(); document.querySelector('.jump a[href="#bald"]').remove(); }""")
listpage("gravel.html", "Gravel", "Gravel", "Für Wege, die sich ändern.", "Der CG50: 28 Zoll, 50 mm Felgenhöhe, 30 mm Maulweite innen, 24 Speichen.", "p=>p.bereich==='gravel'")
listpage("road.html", "Road", "Road", "In Entwicklung.", "Das erste Rennrad-Laufrad folgt nach dem CG50 – gleicher Aufbau, gleiche Prüfung. Daten und Preis veröffentlichen wir, sobald sie feststehen.", "p=>p.bereich==='road'",
 """<div class="box" style="margin-top:30px;max-width:560px"><h3>Benachrichtigen lassen</h3><p class="note">Schreib uns eine kurze E-Mail – wir melden uns, sobald der Rennrad-Laufradsatz verfügbar ist. Wir speichern deine Adresse nur dafür.</p><a class="btn ghost" href="kontakt.html?betreff=Rennrad-Laufradsatz">Per E-Mail vormerken</a></div>""")
listpage("teile.html", "Teile & Zubehör", "Teile & Zubehör", "Die Details.", "Lenkerendstopfen aus eigenem 3D-Druck und Felgen-Decals in deiner Wunschfarbe.", "p=>p.bereich==='teile'")

# ---------------- Produktseite ----------------
page("product.html", "Produkt — CUNUMA", "Produktdetails, technische Daten, Sicherheitsangaben und Bestellung.", """
<section class="sec"><div class="wrap" id="pd"><p class="note">Produkt wird geladen …</p></div></section>""", r"""
const S=SITE, id=new URLSearchParams(location.search).get('id')||'cunuma-g50', p=S.prod(id), el=document.getElementById('pd');
if(!p){ el.innerHTML='<h1 style="font-size:40px">Produkt nicht gefunden</h1><a class="btn" href="shop.html">Zum Shop</a>'; }
else{
  document.title=p.name+' — CUNUMA';
  const pics=(p.bilder||[]).map((b,i)=>S.img(p,i)).filter(Boolean);
  const sh=p.sicherheit;
  const canBuy=p.preis!=null&&p.status==='lieferbar';
  el.innerHTML=`<div class="grid2" style="align-items:start">
   <div class="gal">${pics.length?pics.map((u,i)=>`<div class="shot"><img src="${S.esc(u)}" alt="${S.esc(p.name)} – Bild ${i+1}" ${i?'loading="lazy"':''} onerror="this.parentNode.remove()"></div>`).join(''):'<div class="shot" style="display:grid;place-items:center;color:#888">Foto folgt</div>'}</div>
   <div><p class="eyebrow">${S.esc(p.bereich==='teile'?'Teile':p.bereich.toUpperCase())}</p><h1 style="font-size:clamp(32px,5vw,52px)">${S.esc(p.name)}</h1><p class="lead" style="font-size:18px">${S.esc(p.kurz)}</p>
    <div style="margin:18px 0">${S.priceLine(p)}</div>${S.statusTag(p)}
    <p>${S.esc(p.text)}</p>
    ${p.optionen?`<label>${S.esc(p.optionen.titel)}</label><div class="opt">${p.optionen.werte.map((w,i)=>`<label><input type="radio" name="opt" value="${S.esc(w)}" ${i?'':'checked'}><span>${S.esc(w)}</span></label>`).join('')}</div>`:''}
    ${p.eingabe?`<label for="eg">${S.esc(p.eingabe.titel)} *</label><input id="eg" placeholder="${S.esc(p.eingabe.platzhalter||'')}" autocomplete="off" maxlength="40"><p class="note">Farbübersicht: <a href="https://www.ral-farben.de/alle-ral-farben" target="_blank" rel="noopener">RAL-Farben</a>. Bildschirmfarben weichen leicht vom Original ab.</p>`:''}
    ${p.massanfertigung?`<p class="note"><b>Anfertigung nach deinem Wunsch:</b> Dieser Artikel ist vom Widerrufsrecht ausgeschlossen (§ 312g Abs. 2 Nr. 1 BGB). Die gesetzliche Gewährleistung gilt.</p>`:''}
    ${p.optionen&&p.bereich!=='teile'?`<details style="margin-top:10px"><summary>Welcher Freilaufkörper passt zu meiner Schaltung?</summary>
      <label for="fh">Deine Schaltung</label><select id="fh"><option value="">Bitte wählen</option>
      <option value="SRAM XDR">SRAM 12-fach / 13-fach (AXS, XPLR, Eagle) mit 10er-Ritzel</option>
      <option value="Shimano HG">Shimano Rennrad 11- und 12-fach (105, Ultegra, Dura-Ace, GRX 2-fach)</option>
      <option value="Shimano Micro Spline">Shimano MTB 12-fach (Deore, SLX, XT, XTR) und GRX 1×12</option>
      <option value="Shimano HG">Shimano oder SRAM 8- bis 11-fach mit 11er-Ritzel</option>
      <option value="-">Campagnolo</option></select>
      <p class="note" id="fhr"></p><p class="note">Richtwert – im Zweifel schreib uns Modell und Kassette, wir prüfen es.</p></details>`:''}
    ${canBuy&&p.bestand!=null&&p.bestand<=3?`<p class="note" style="margin-top:12px"><b>Nur noch ${p.bestand} verfügbar.</b></p>`:''}
    ${canBuy?`<p class="note" style="margin-top:16px">Lieferzeit: ${S.val(S.C.versand.lieferzeit)}</p><div class="btns"><button class="btn" id="add">In den Warenkorb</button><a class="btn ghost" href="warenkorb.html">Zum Warenkorb</a></div><p class="note" id="added" hidden>Im Warenkorb.</p>${S.C.shopOpen?'':'<p class="note">Die Online-Bestellung startet in Kürze. Fragen oder Vormerkung gern per <a href="kontakt.html?betreff=CG50">Kontakt</a>.</p>'}`:`<div class="btns"><a class="btn ghost" href="kontakt.html?betreff=${encodeURIComponent(p.name)}">Bei Verfügbarkeit benachrichtigen</a></div>`}
    <ul class="trust">${p.massanfertigung?'<li>Nach deinem Wunsch gefertigt</li>':(p.bereich==='teile'?'<li>Eigener 3D-Druck</li><li>Vor Verkauf geprüft</li>':'<li>Von Hand eingespeicht</li><li>Prüfprotokoll mit Seriennummer</li><li>Versandkostenfrei</li>')}${p.massanfertigung?'':'<li>14 Tage Widerrufsrecht</li>'}<li>Gesetzliche Gewährleistung</li></ul>
   </div></div>
   ${p.daten&&p.daten.length?`<div class="grid2" style="margin-top:50px;align-items:start"><div><h2 style="font-size:26px">Technische Daten</h2><table class="spec">${p.daten.map(([k,v])=>`<tr><td>${S.esc(k)}</td><td>${S.val(v)}</td></tr>`).join('')}</table><p class="note">Alle Angaben nach Herstellerangabe.</p></div>
   <div>${p.lieferumfang?`<h2 style="font-size:26px">Lieferumfang</h2><ul>${p.lieferumfang.map(x=>`<li>${S.esc(x)}</li>`).join('')}</ul>`:''}
   ${sh?`<h2 style="font-size:26px;margin-top:26px">Sicherheit &amp; Grenzwerte</h2><table class="spec">
     <tr><td>Max. Systemgewicht (Fahrer, Rad, Gepäck)</td><td>${S.val(sh.systemgewicht)}</td></tr>
     <tr><td>Max. Reifendruck</td><td>${S.val(sh.reifendruck)}</td></tr><tr><td>Empfohlene Reifenbreite</td><td>${S.val(sh.reifenbreite)}</td></tr>
     <tr><td>Tubeless-ready</td><td>${S.val(sh.tubeless)}</td></tr></table><p class="note">${S.esc(sh.hinweis)}</p>
     <p class="note"><b>Hersteller:</b> ${S.esc(S.F.marke)}, ${S.esc(S.F.inhaber)}, ${S.val(S.F.strasse)}, ${S.esc(S.F.plzOrt)}, ${S.val(S.F.email)}</p>`:''}</div></div>`:''}`;
  const b=document.getElementById('add'); if(b) b.onclick=()=>{ let o=(document.querySelector('input[name=opt]:checked')||{}).value||'';
    const have=S.cart.get().filter(x=>x.id===p.id).reduce((n,x)=>n+x.qty,0); const ad=document.getElementById('added');
    if(p.eingabe){ const f=document.getElementById('eg'), v=f.value.trim().replace(/^ral/i,'RAL').replace(/\s+/g,' ');
      if(!new RegExp(p.eingabe.muster||'.','i').test(v)){ ad.textContent=p.eingabe.fehler||'Bitte ausfüllen.'; ad.hidden=false; f.focus(); return; }
      o=(o?o+', ':'')+v.replace(/^RAL(\d)/,'RAL $1'); }
    if(p.bestand!=null&&have>=p.bestand){ ad.textContent='Mehr als '+p.bestand+' Stück sind gerade nicht verfügbar.'; ad.hidden=false; return; }
    S.cart.add(p.id,o,1); ad.innerHTML='Im Warenkorb. <a href="warenkorb.html">Zur Kasse</a>'; ad.hidden=false; };
  const fh=document.getElementById('fh'); if(fh) fh.onchange=()=>{ const v=fh.value, r=document.getElementById('fhr');
    if(!v){ r.textContent=''; return; } if(v==='-'){ r.textContent='Für Campagnolo bieten wir derzeit keinen Freilaufkörper an.'; return; }
    r.innerHTML='Passend: <b>'+S.esc(v)+'</b>'; const i=[...document.querySelectorAll('input[name=opt]')].find(x=>x.value===v); if(i) i.checked=true; };
  /* Suchmaschinen: Produktdaten */
  if(p.preis!=null){ const ld=document.createElement('script'); ld.type='application/ld+json';
    ld.textContent=JSON.stringify({'@context':'https://schema.org','@type':'Product',name:p.name,description:p.text,brand:{'@type':'Brand',name:'CUNUMA'},image:pics,sku:p.id,
      offers:{'@type':'Offer',price:p.preis.toFixed(2),priceCurrency:'EUR',availability:p.status==='lieferbar'?'https://schema.org/InStock':'https://schema.org/PreOrder',url:location.href}});
    document.head.append(ld); }
}""")

# ---------------- Warenkorb + Kasse ----------------
page("warenkorb.html", "Warenkorb — CUNUMA", "Warenkorb und Bestellung bei CUNUMA.", """
<section class="sec"><div class="wrap"><h1 style="font-size:clamp(34px,5vw,56px)">Warenkorb</h1><div id="cart"></div></div></section>""", r"""
const S=SITE, C=S.C, F=S.F, el=document.getElementById('cart');
function render(){
  const T=S.cart.totals();
  if(!T.items.length){ el.innerHTML='<p class="lead">Dein Warenkorb ist leer.</p><div class="btns"><a class="btn" href="shop.html">Zum Shop</a></div>'; return; }
  el.innerHTML=`<div class="grid2" style="align-items:start;gap:46px">
  <div>${T.items.map((x,i)=>{ const p=S.prod(x.id), u=S.img(p,0); return `<div class="line">${u?`<img src="${S.esc(u)}" alt="" onerror="this.remove()">`:'<div class="ph"></div>'}
    <div><b>${S.esc(p.name)}</b>${x.opt?`<div class="note">${S.esc(x.opt)}</div>`:''}<div class="qty" style="margin-top:8px"><button data-m="${i}" aria-label="weniger">−</button><span>${x.qty}</span><button data-p="${i}" aria-label="mehr">+</button></div>
    <button class="note" data-d="${i}" style="background:none;border:0;text-decoration:underline;cursor:pointer;margin-left:10px">entfernen</button></div><b>${S.eur(p.preis*x.qty)}</b></div>`; }).join('')}
   <h2 style="font-size:24px;margin-top:36px">Deine Angaben</h2>
   <form id="f" novalidate>
    <label for="n">Vor- und Nachname *</label><input id="n" autocomplete="name" required>
    <label for="e">E-Mail *</label><input id="e" type="email" autocomplete="email" required>
    <label for="s">Straße und Hausnummer *</label><input id="s" autocomplete="street-address" required>
    <label for="o">PLZ und Ort *</label><input id="o" autocomplete="postal-code" required placeholder="z. B. 91054 Erlangen">
    <label for="t">Telefon (freiwillig, für Rückfragen zur Lieferung)</label><input id="t" type="tel" autocomplete="tel">
    <label for="a">Anmerkung (freiwillig)</label><textarea id="a"></textarea>
    <p class="note">Lieferung nur innerhalb ${S.esc(C.versand.land)}s.</p>
   </form></div>
  <div class="box" style="position:sticky;top:80px"><h2 style="font-size:22px">Bestellübersicht</h2>
   <table class="sum" style="width:100%">${T.items.map(x=>{ const p=S.prod(x.id); return `<tr><td>${x.qty} × ${S.esc(p.name)}${x.opt?` (${S.esc(x.opt)})`:''}</td><td>${S.eur(p.preis*x.qty)}</td></tr>`; }).join('')}
   <tr><td>Zwischensumme</td><td>${S.eur(T.sub)}</td></tr><tr><td>Versand (${S.esc(T.dienst)}, ${S.esc(C.versand.land)})</td><td>${S.eur(T.ship)}</td></tr>
   <tr class="total"><td>Gesamtpreis</td><td>${S.eur(T.total)}</td></tr>
   <tr><td class="note">${F.kleinunternehmer?S.mwstHinweis():'darin enthalten 19 % MwSt.'}</td><td class="note">${F.kleinunternehmer?'':S.eur(T.mwst)}</td></tr></table>
   <h3 style="font-size:17px;margin:22px 0 8px">Zahlungsart</h3>
   <div class="pay">${S.payMethods().map((m,i)=>`<label class="${m.ok?'':'off'}"><input type="radio" name="pay" value="${m.id}" ${m.ok?'':'disabled'} ${m.id===payPick()?'checked':''}><span><b>${S.esc(m.name)}</b><small>${m.ok?S.esc(m.info):'Noch nicht verbunden (nur im Prüfmodus sichtbar)'}</small></span></label>`).join('')}</div>
   <p class="note">Lieferzeit: ${S.val(C.versand.lieferzeit)}.</p>
   ${T.items.some(x=>S.prod(x.id).massanfertigung)?'<p class="note"><b>Hinweis:</b> Artikel nach deinem Wunsch (z. B. Decals in RAL-Farbe) sind vom Widerrufsrecht ausgeschlossen (§ 312g Abs. 2 Nr. 1 BGB).</p>':''}
   <label class="check"><input type="checkbox" id="agb"> <span>Ich habe die <a href="agb.html" target="_blank">AGB</a> gelesen und akzeptiere sie. *</span></label>
   <p class="note">Informationen zum <a href="widerruf.html" target="_blank">Widerrufsrecht</a> und zum <a href="datenschutz.html" target="_blank">Datenschutz</a>.</p>
   <button class="btn" id="buy" style="width:100%;margin-top:8px" ${C.shopOpen?'':'disabled'}>Zahlungspflichtig bestellen</button>
   <div id="ppbox" hidden><p class="note">Mit Klick auf einen der Zahlungsbuttons bestellst du zahlungspflichtig.</p><div id="pp"></div></div>
   <p class="note" id="msg">${C.shopOpen?'':'Der Shop öffnet in Kürze – Bestellen ist noch nicht möglich.'}</p>
   <p class="note" id="payhint"></p>
  </div></div>`;
  el.querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>{ S.cart.qty(+b.dataset.m,-1); render(); });
  el.querySelectorAll('[data-p]').forEach(b=>b.onclick=()=>{ const x=S.cart.get()[+b.dataset.p], p=S.prod(x.id); const have=S.cart.get().filter(y=>y.id===x.id).reduce((n,y)=>n+y.qty,0);
    if(p.bestand!=null&&have>=p.bestand){ alertBox('Mehr als '+p.bestand+' Stück sind gerade nicht verfügbar.'); return; } S.cart.qty(+b.dataset.p,1); render(); });
  el.querySelectorAll('[data-d]').forEach(b=>b.onclick=()=>{ S.cart.del(+b.dataset.d); render(); });
  document.getElementById('buy').onclick=buy;
  el.querySelectorAll('input[name=pay]').forEach(r=>r.onchange=()=>{ try{sessionStorage.setItem('cunuma:pay',r.value);}catch(e){} payUi(); });
  payUi();
}
function payPick(){ const ok=S.payMethods().filter(m=>m.ok).map(m=>m.id); let v=null; try{v=sessionStorage.getItem('cunuma:pay');}catch(e){} return ok.includes(v)?v:ok[0]; }
function payNow(){ const r=document.querySelector('input[name=pay]:checked'); return r?r.value:payPick(); }
const HINT={vorkasse:'Nach dem Klick öffnet sich dein E-Mail-Programm mit der fertigen Bestellung. Erst mit dem Absenden der E-Mail ist die Bestellung bei uns. Du bekommst eine Bestätigung mit Bankverbindung.',
  paypal:'Nach dem Ausfüllen erscheinen die PayPal-Buttons. Die Bestellung ist mit der Zahlung abgeschlossen.',
  stripe:'Nach dem Klick geht es zur sicheren Zahlungsseite von Stripe. Die Bestellung ist mit der Zahlung abgeschlossen.'};
function payUi(){ const m=payNow(), b=document.getElementById('buy'); document.getElementById('payhint').textContent=HINT[m]||'';
  b.textContent=m==='paypal'?'Weiter zur Zahlung':(m==='stripe'?'Zahlungspflichtig bestellen und bezahlen':'Zahlungspflichtig bestellen');
  if(m!=='paypal') document.getElementById('ppbox').hidden=true; }
function formOk(){ const msg=document.getElementById('msg'), v=id=>document.getElementById(id).value.trim();
  if(!C.shopOpen){ msg.textContent='Der Shop ist noch nicht geöffnet.'; return false; }
  const bad=!v('n')?'n':!/^\S+@\S+\.\S+$/.test(v('e'))?'e':!v('s')?'s':!/^\d{5}\s+\S/.test(v('o'))?'o':null;
  if(bad){ msg.textContent='Bitte Name, gültige E-Mail und Lieferadresse (PLZ und Ort) ausfüllen.'; const f=document.getElementById(bad); f.focus(); f.scrollIntoView({block:'center'}); return false; }
  if(!document.getElementById('agb').checked){ msg.textContent='Bitte die AGB bestätigen.'; return false; }
  msg.textContent=''; return true; }
function orderNr(){ const d=new Date(); return 'CU-'+d.toISOString().slice(0,10).replace(/-/g,'')+'-'+Math.random().toString(36).slice(2,6).toUpperCase(); }
function loadPayPal(){ return new Promise((res,rej)=>{ if(window.paypal) return res(); const sc=document.createElement('script');
  sc.src='https://www.paypal.com/sdk/js?client-id='+encodeURIComponent(C.zahlung.methoden.paypal.clientId)+'&currency=EUR&locale=de_DE&intent=capture&enable-funding=card,sepa,paylater';
  sc.onload=res; sc.onerror=()=>rej(new Error('PayPal konnte nicht geladen werden.')); document.head.append(sc); }); }
async function payPayPal(){ const v=id=>document.getElementById(id).value.trim(), msg=document.getElementById('msg');
  const T=S.cart.totals(), nr=orderNr(), o=v('o').match(/^(\d{5})\s+(.+)$/);
  try{ await loadPayPal(); if(!window.paypal||!paypal.Buttons) throw new Error('PayPal konnte nicht geladen werden.'); }catch(e){ msg.textContent=e.message+' Bitte andere Zahlungsart wählen.'; return; }
  const box=document.getElementById('ppbox'); box.hidden=false; document.getElementById('pp').innerHTML='';
  const items=T.items.map(x=>{ const p=S.prod(x.id); return {name:(p.name+(x.opt?' ('+x.opt+')':'')).slice(0,127),quantity:String(x.qty),unit_amount:{currency_code:'EUR',value:p.preis.toFixed(2)},category:'PHYSICAL_GOODS'}; });
  paypal.Buttons({ style:{layout:'vertical',shape:'pill',label:'pay'},
    createOrder:(d,a)=>a.order.create({ purchase_units:[{ invoice_id:nr, description:'CUNUMA Bestellung '+nr,
      amount:{currency_code:'EUR',value:T.total.toFixed(2),breakdown:{item_total:{currency_code:'EUR',value:T.sub.toFixed(2)},shipping:{currency_code:'EUR',value:T.ship.toFixed(2)}}}, items,
      shipping:{name:{full_name:v('n')},address:{address_line_1:v('s'),postal_code:o[1],admin_area_2:o[2],country_code:'DE'}} }],
      payer:{email_address:v('e')}, application_context:{shipping_preference:'SET_PROVIDED_ADDRESS',brand_name:'CUNUMA',locale:'de-DE'} }),
    onApprove:(d,a)=>a.order.capture().then(r=>{ try{ sessionStorage.setItem('cunuma:last',JSON.stringify({nr,total:T.total,paid:'paypal',id:r.id})); }catch(e){} S.cart.clear(); location.href='danke.html?bezahlt=paypal'; }),
    onCancel:()=>{ msg.textContent='Zahlung abgebrochen – deine Bestellung wurde nicht abgeschickt.'; },
    onError:()=>{ msg.textContent='Bei der Zahlung ist ein Fehler aufgetreten. Es wurde nichts abgebucht. Bitte erneut versuchen oder andere Zahlungsart wählen.'; }
  }).render('#pp'); box.scrollIntoView({block:'center',behavior:'smooth'}); }
function payStripe(){ const v=id=>document.getElementById(id).value.trim(), msg=document.getElementById('msg'), T=S.cart.totals();
  if(T.items.length!==1||T.items[0].qty!==1){ msg.textContent='Stripe geht pro Bestellung für einen Artikel. Für mehrere Artikel bitte PayPal oder Vorkasse wählen.'; return; }
  const x=T.items[0], p=S.prod(x.id), link=(p.stripe||{})[x.opt||'']||(p.stripe||{})['*'];
  if(!link){ msg.textContent='Für diesen Artikel ist die Kartenzahlung noch nicht eingerichtet. Bitte andere Zahlungsart wählen.'; return; }
  const nr=orderNr(); try{ sessionStorage.setItem('cunuma:last',JSON.stringify({nr,total:T.total,paid:'stripe'})); }catch(e){}
  location.href=link+(link.includes('?')?'&':'?')+'prefilled_email='+encodeURIComponent(v('e'))+'&client_reference_id='+encodeURIComponent(nr); }
function alertBox(t){ const m=document.getElementById('msg'); if(m) m.textContent=t; }
function buy(){
  const msg=document.getElementById('msg'), v=id=>document.getElementById(id).value.trim();
  if(!formOk()) return;
  const m=payNow(); if(m==='paypal') return payPayPal(); if(m==='stripe') return payStripe();
  const T=S.cart.totals(), d=new Date(), nr=orderNr();
  const lines=T.items.map(x=>{ const p=S.prod(x.id); return `${x.qty} x ${p.name}${x.opt?' ('+x.opt+')':''} – ${S.eur(p.preis*x.qty)}`; });
  const body=[`Bestellung ${nr}`,'',...lines,'',`Zwischensumme: ${S.eur(T.sub)}`,`Versand: ${S.eur(T.ship)}`,`Gesamtpreis: ${S.eur(T.total)} (${F.kleinunternehmer?'ohne USt.':'inkl. '+S.eur(T.mwst)+' MwSt.'})`,'Zahlung: Vorkasse per Überweisung','',`Name: ${v('n')}`,`E-Mail: ${v('e')}`,`Adresse: ${v('s')}, ${v('o')}`,v('t')?`Telefon: ${v('t')}`:'',v('a')?`Anmerkung: ${v('a')}`:'','',`AGB akzeptiert: ja (${d.toLocaleString('de-DE')})`].filter(x=>x!==null).join('\n');
  try{ sessionStorage.setItem('cunuma:last',JSON.stringify({nr,total:T.total,body})); }catch(e){}
  location.href=`mailto:${encodeURIComponent(F.email)}?subject=${encodeURIComponent('Bestellung '+nr)}&body=${encodeURIComponent(body)}`;
  setTimeout(()=>{ S.cart.clear(); location.href='danke.html'; },1200);
}
render();""")

page("danke.html", "Danke — CUNUMA", "Bestellung bei CUNUMA.", """
<section class="sec"><div class="wrap" style="max-width:720px" id="d"></div></section>""", r"""
const S=SITE, Z=S.C.zahlung; let o=null; try{ o=JSON.parse(sessionStorage.getItem('cunuma:last')||'null'); }catch(e){}
const paid=new URLSearchParams(location.search).get('bezahlt');
if(paid){ S.cart.clear(); document.getElementById('d').innerHTML=`<h1 style="font-size:44px">Danke für deine Bestellung.</h1>
<p class="lead">Deine Zahlung ${paid==='paypal'?'über PayPal':'über Stripe'} ist eingegangen${o&&o.nr?` – Bestellnummer <b>${S.esc(o.nr)}</b>`:''}. Du bekommst eine Zahlungsbestätigung per E-Mail.</p>
<p>Wir bauen und prüfen deinen Satz und melden uns mit der Versandbestätigung. Fragen? <a href="kontakt.html">Kontakt</a>.</p><div class="btns"><a class="btn" href="index.html">Zur Startseite</a></div>`; }
else document.getElementById('d').innerHTML=o?`<h1 style="font-size:44px">Fast geschafft.</h1>
<p class="lead">Bitte sende die vorbereitete E-Mail mit deiner Bestellung <b>${S.esc(o.nr)}</b> ab. Erst dann ist sie bei uns. Wir bestätigen sie dir per E-Mail.</p>
<div class="box"><h3>Zahlung per Überweisung</h3><table class="spec"><tr><td>Betrag</td><td><b>${S.eur(o.total)}</b></td></tr><tr><td>Kontoinhaber</td><td>${S.esc(Z.kontoinhaber)}</td></tr><tr><td>IBAN</td><td>${S.val(Z.iban)}</td></tr>${Z.bic?`<tr><td>BIC</td><td>${S.esc(Z.bic)}</td></tr>`:''}<tr><td>Bank</td><td>${S.val(Z.bank)}</td></tr><tr><td>Verwendungszweck</td><td>${S.esc(o.nr)}</td></tr></table>
<p class="note">Bitte erst nach unserer Bestätigung überweisen. Versand nach Zahlungseingang.</p></div>
<p class="note">Hat sich kein E-Mail-Programm geöffnet? Dann schick die Bestellung an ${S.val(S.F.email)}:</p><pre style="white-space:pre-wrap;background:#f4f4f2;padding:14px;border-radius:6px;font-size:13px">${S.esc(o.body)}</pre>`
:'<h1 style="font-size:44px">Danke.</h1><p class="lead">Keine offene Bestellung gefunden.</p><a class="btn" href="shop.html">Zum Shop</a>';""")

# ---------------- Technik (ehrlich) ----------------
page("technik.html", "Technik & Qualität — CUNUMA", "Wie CUNUMA Laufräder aufbaut und prüft: geprüfte Teile, Handarbeit, Protokoll.", """
<section class="sec"><div class="wrap"><p class="eyebrow">Technik &amp; Qualität</p><h1 style="font-size:clamp(36px,6vw,72px)">DESIGNED<br>WITH PURPOSE.</h1>
<p class="lead">Wir entwickeln keine Felgen im Labor. Wir wählen geprüfte Teile aus, bauen sie von Hand zu Laufrädern auf und prüfen jedes einzelne – nachvollziehbar und dokumentiert.</p></div></section>
<section class="sec soft"><div class="wrap"><div class="grid3">
 <div><p class="eyebrow">01 / Auswahl</p><h3>Geprüfte Teile.</h3><p class="note">Carbonfelgen und Naben kaufen wir bei Herstellern ein, die für ihre Teile Prüfberichte vorlegen. Jede Felge und jede Nabe wird vor dem Aufbau auf Schäden und Maßhaltigkeit sichtgeprüft.</p></div>
 <div><p class="eyebrow">02 / Aufbau</p><h3>Von Hand eingespeicht.</h3><p class="note">Ein gelernter Fahrradmonteur speicht jedes Laufrad ein, bringt die Speichen mit dem Tensiometer auf gleichmäßige Spannung und richtet Rund- und Seitenschlag aus.</p></div>
 <div><p class="eyebrow">03 / Protokoll</p><h3>Was nicht gemessen ist, gilt nicht.</h3><p class="note">Speichenspannung, Rund- und Seitenschlag und die Seriennummer stehen im Prüfprotokoll, das jedem Satz beiliegt – zusammen mit einer deutschen Anleitung mit den Grenzwerten des Felgenherstellers.</p></div>
</div></div></section>
<section class="sec"><div class="wrap"><div style="max-width:720px"><h2>Ehrlich statt laut.</h2><p class="lead" style="font-size:17px">Technische Angaben wie Gewicht und Maße stammen vom Hersteller der Teile. Zertifikate oder Prüfsiegel behaupten wir nicht. Was wir selbst tun, steht im Protokoll.</p><div class="btns"><a class="btn" href="product.html?id=cunuma-g50">Zum CG50</a></div></div></div></section>
""")

# ---------------- Über uns ----------------
page("about.html", "Über CUNUMA", "CUNUMA: Carbon-Laufräder von einem gelernten Fahrradmonteur aus Uttenreuth bei Erlangen.", """
<section class="sec"><div class="wrap"><p class="eyebrow">Über CUNUMA</p><h1 style="font-size:clamp(36px,6vw,72px)">Präzision ist<br>eine Entscheidung.</h1>
<p class="lead">CUNUMA baut Laufräder für Menschen, die ihr Material kennen. Nicht lauter, nicht billiger – sondern sorgfältig im Detail.</p></div></section>
<section class="sec soft"><div class="wrap grid2"><div><h2>Wer dahintersteht.</h2><p>CUNUMA ist die Laufradmarke von Dominik Böhm, gelernter Fahrradmonteur aus Uttenreuth bei Erlangen. Er hat ein eigenes Fahrradgeschäft mit eigener Fahrradmarke geführt und baut die CUNUMA-Laufräder selbst auf.</p>
<p>Ein guter Tag auf dem Rad lässt sich nicht kaufen. Man kann aber dafür sorgen, dass die Laufräder nicht der Grund für einen schlechten sind.</p></div>
<div><h3>Woran wir uns messen lassen</h3><table class="spec"><tr><td>Präzision</td><td>Spannung und Rundlauf gemessen, nicht geschätzt.</td></tr><tr><td>Qualität</td><td>Jedes Laufrad mit Protokoll – nicht nur ein gutes Einzelstück.</td></tr><tr><td>Funktion</td><td>Was keine Aufgabe hat, kommt weg.</td></tr><tr><td>Ehrlichkeit</td><td>Herstellerangaben als solche gekennzeichnet.</td></tr></table></div></div></section>
""")

# ---------------- FAQ ----------------
page("faq.html", "FAQ — CUNUMA", "Fragen zu CUNUMA Laufrädern, Bestellung, Versand, Widerruf und Pflege.", """
<section class="sec"><div class="wrap" style="max-width:820px"><p class="eyebrow">FAQ</p><h1 style="font-size:clamp(36px,6vw,64px)">Fragen und Antworten.</h1>
<h3 style="margin-top:30px">Produkt</h3>
<details><summary>Welche Daten hat der CG50?</summary><p>28 Zoll, 50 mm Felgenhöhe, 30 mm Maulweite innen, 36 mm Außenbreite, 24 Speichen, 1.410 g je Satz, 36T-Ratchet-Freilauf. Die Angaben stammen vom Hersteller der Teile. <a href="product.html?id=cunuma-g50">Zur Produktseite</a></p></details>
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
<section class="sec"><div class="wrap grid2" style="align-items:start"><div><p class="eyebrow">Kontakt</p><h1 style="font-size:clamp(36px,6vw,64px)">Schreib uns.</h1><p class="lead">Fragen zu Laufrädern, Kompatibilität oder einer Bestellung – wir antworten per E-Mail.</p><p id="adr"></p></div>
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
document.getElementById('v').innerHTML=`<h2>Lieferung</h2><p>Wir liefern nur innerhalb ${S.esc(V.land)}s. Laufradsätze verschicken wir mit ${S.esc(V.dienst)}, Kleinteile wie Lenkerendstopfen mit ${S.esc(V.kleinteileDienst||V.dienst)}.</p>
<table class="spec"><tr><td>Laufradsätze</td><td>${V.laufradFrei?'versandkostenfrei':S.eur(V.kleinteilePreis)}</td></tr><tr><td>Kleinteile</td><td>${S.eur(V.kleinteilePreis)} per ${S.esc(V.kleinteileDienst||V.dienst)}, ab ${S.eur(V.frei_ab)} Warenwert versandkostenfrei; zusammen mit einem Laufradsatz ohne Aufpreis</td></tr><tr><td>Lieferzeit</td><td>${S.val(V.lieferzeit)}</td></tr></table>
<h2>Zahlung</h2><p>Du kannst so bezahlen:</p><ul>${S.payNames().map(n=>`<li>${S.esc(n)}</li>`).join('')}</ul>
<p>Bei Vorkasse bekommst du nach der Bestellung eine Bestätigung mit Bankverbindung und Betrag. Bitte zahle innerhalb von ${C.zahlung.frist} Tagen; wir versenden nach Zahlungseingang. Bei PayPal und Stripe ist die Zahlung sofort abgeschlossen; für die Zahlung gelten zusätzlich die Bedingungen des jeweiligen Anbieters.</p>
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
<p>Ein Bild der Startseite wird von cunuma-vbjv.freemilk.app geladen; dabei wird deine IP-Adresse an diesen Anbieter übertragen.</p>
${(C.zahlung.methoden||{}).paypal&&C.zahlung.methoden.paypal.clientId?`<h2>Zahlung mit PayPal</h2><p>Wählst du PayPal (auch Karte, Lastschrift oder Später bezahlen über PayPal), werden die Zahlungsdaten sowie Name, Adresse, E-Mail und Bestellinhalt an PayPal (Europe) S.à r.l. et Cie, S.C.A., 22–24 Boulevard Royal, L-2449 Luxemburg übermittelt. Erst bei Auswahl dieser Zahlungsart wird das PayPal-Skript geladen. Rechtsgrundlage: Art. 6 Abs. 1 lit. b DSGVO. Datenschutzhinweise von PayPal: paypal.com/de/legalhub/privacy-full.</p>`:''}
${(C.zahlung.methoden||{}).stripe&&C.zahlung.methoden.stripe.aktiv?`<h2>Zahlung mit Stripe</h2><p>Wählst du Kreditkarte, Apple Pay, Google Pay, Klarna oder SEPA-Lastschrift, wirst du zur Zahlungsseite von Stripe Payments Europe, Ltd., 1 Grand Canal Street Lower, Dublin 2, Irland weitergeleitet. Stripe verarbeitet dort deine Zahlungs- und Lieferdaten. Rechtsgrundlage: Art. 6 Abs. 1 lit. b DSGVO. Datenschutzhinweise: stripe.com/de/privacy.</p>`:''}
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
