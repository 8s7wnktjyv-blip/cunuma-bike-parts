# CUNUMA – Website

Statische Website (HTML, CSS, JavaScript) – läuft kostenlos auf GitHub Pages, ohne Build-Schritt.

## Das Wichtigste: eine Datei für alle Daten
`assets/js/config.js` – Firmendaten, Bankverbindung, Versand, Lieferzeit, Produkte, Preise, Sicherheitsangaben.
- Alles, was mit `EINTRAGEN` beginnt, ist noch offen. Besucher sehen dort „auf Anfrage“.
- Seite mit `?check=1` am Ende öffnen: Der **Startklar-Check** im Fuß listet gelb, was vor dem Verkauf noch fehlt (`?check=0` beendet den Prüfmodus).
- `shopOpen: true` erst setzen, wenn das Gewerbe angemeldet ist und der Check leer ist. Bis dahin ist der Bestellknopf gesperrt.
- Punkte ohne eigenes Feld (Endstopfen-Fotos/Lizenz, Rechtstexte, Widerruf-Server, Gewerbe) in `config.js` unter `startklar` auf `true` setzen, sobald erledigt – nur so kann der Check leer werden.
- Bearbeiten am iPhone: GitHub → `assets/js/config.js` → Stift-Symbol → ändern → „Commit changes“.

## Bestellung
Warenkorb im Browser; „Zahlungspflichtig bestellen“ öffnet das E-Mail-Programm mit der fertigen Bestellung an die Shop-Adresse.
Zahlung per Vorkasse/Überweisung. Kein Zahlungsdienst, keine Datenbank, keine Cookies.

## Bilder
Alle Bilder liegen lokal in `assets/img/` (kein externer Bildserver): Produktfotos als JPG, die
Startseiten-Bilder als SVG-Dateien mit eingebettetem Bild. Neue Produktfotos dorthin hochladen
und in `config.js` beim Produkt unter `bilder` eintragen, dazu passende `bildAlt`-Texte.
Bilder mit „Symbolbild“ sind Visualisierungen, nicht das Produkt. Beim CR50 zeigen die Produktbilder
vorerst den CG50 und sind als „Abbildung zeigt CG50“ gekennzeichnet, bis eigene CR50-Fotos da sind.
Hinweis: `robots.txt` liegt unter dem Projektpfad und wird von Crawlern dort nicht gelesen
(GitHub-Pages-Grenze); Warenkorb/Danke/404 sind per `noindex`-Meta ausgeschlossen, die Sitemap
ggf. manuell in der Search Console einreichen.

## Animationen und 360°-Ansicht
- `assets/js/motion.js`: drehende Laufräder in den Produktfotos, Scroll-Bühne auf der Startseite, Licht über Felge/Nabe.
- `assets/js/rad360.js`: drehbares 3D-Modell nach CG50-Maßen. Beim Produkt in `config.js` mit `ansicht360: true` einschalten.
  Das Modell gilt nur für den CG50 (36 mm breit), nicht für den CR50.
- `assets/wheel/`: Bildebenen aus den echten Fotos. Wird ein Foto in `assets/img/` ersetzt (z. B. `g50.jpg`), dem neuen Bild
  einen neuen Dateinamen geben – sonst zeigt die Animation weiter das alte Rad.
- Bei „Bewegung reduzieren“ am Gerät bleiben die normalen Fotos stehen.

## Rechtstexte
Widerrufsbelehrung nach gesetzlichem Muster. AGB und Datenschutz sind vorläufig und werden vor dem Verkauf
durch einen geprüften Rechtstexte-Dienst ersetzt.

## Seiten neu erzeugen
Texte der Seiten stehen in `tools/build_pages.py` → `python3 tools/build_pages.py`.
Die erzeugten HTML-Dateien danach mit hochladen. Produktdaten, Preise und Firmendaten stehen nur in `assets/js/config.js`.

## Vor dem Verkaufsstart noch eintragen
Shop-E-Mail, Straße, IBAN/Bank, Lieferzeit sowie beim CG50: max. Systemgewicht, max. Reifendruck,
Speichen/Nippel und Felgenband (Reifenbreite 40–65 mm, Achsen 12×100/12×142 mm und Center Lock
stehen schon in `config.js`). Beim CR50 fehlen noch Maulweite innen, Reifenbreite, Achsen,
Bremsscheibenaufnahme, Grenzwerte, Freilauf-Varianten und eigene Fotos; bei den Decals ein
Produktfoto. Der Startklar-Check (`?check=1`) listet alles Offene automatisch.

## Ältere Version
Die frühere TanStack-Version liegt im Branch `tanstack-version`.

## Zahlungsarten einrichten

Im Warenkorb erscheint eine Zahlungsart erst, wenn sie in `assets/js/config.js` unter `zahlung.methoden` eingerichtet ist.
Im Prüfmodus (`?check=1`) siehst du auch die noch nicht verbundenen Zahlungsarten ausgegraut.
In `config.js` kommen nur **öffentliche** Werte, nie Passwörter oder geheime Schlüssel („Secret“).

| Zahlungsart | Was du brauchst | Was du einträgst |
|---|---|---|
| Vorkasse | Geschäftskonto | `iban`, `bank` |
| PayPal (auch Karte, Lastschrift, Später bezahlen) | PayPal-Geschäftskonto | `methoden.paypal.clientId` (Live-Client-ID aus developer.paypal.com → Apps & Credentials) |
| Stripe (Karte, Apple Pay, Google Pay, Klarna, SEPA) | Stripe-Konto | `methoden.stripe.aktiv: true` und beim Produkt unter `stripe` je Freilaufkörper einen Payment Link |

Stripe Payment Link anlegen: Stripe-Dashboard → Payment Links → Neu → Produkt „CUNUMA CG50 (SRAM XDR)“, 790 €,
„Lieferadresse erfassen“ an (nur Deutschland), Bestätigungsseite: Weiterleitung auf
`https://8s7wnktjyv-blip.github.io/cunuma-bike-parts/danke.html?bezahlt=stripe`. Für jeden Freilaufkörper einen eigenen Link.
Stripe geht pro Bestellung für genau einen Artikel; mehrere Artikel laufen über PayPal oder Vorkasse.

Wichtig vor dem Versand: Den Betrag immer im PayPal- bzw. Stripe-Konto prüfen. Die Seite hat keinen eigenen Server,
deshalb ist der Zahlungseingang beim Anbieter maßgeblich.

Hinweis Zwischenspeicher: Nach `python3 tools/build_pages.py` bekommen CSS/JS eine neue Versionsnummer, damit Browser sofort die neue Fassung laden.
Änderst du nur `config.js` direkt auf GitHub, kann es bis zu 10 Minuten dauern, bis Besucher die Änderung sehen.
