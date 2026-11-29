# CUNUMA – Website

Statische Website (HTML, CSS, JavaScript) – läuft kostenlos auf GitHub Pages, ohne Build-Schritt.

## Das Wichtigste: eine Datei für alle Daten
`assets/js/config.js` – Firmendaten, Bankverbindung, Versand, Lieferzeit, Produkte, Preise, Sicherheitsangaben.
- Alles, was mit `EINTRAGEN` beginnt, ist noch offen. Die Seite zeigt dort gelb „wird ergänzt“.
- Unten auf jeder Seite listet der **Startklar-Check**, was vor dem Verkauf noch fehlt.
- `shopOpen: true` erst setzen, wenn das Gewerbe angemeldet ist und der Check leer ist. Bis dahin ist der Bestellknopf gesperrt.
- Bearbeiten am iPhone: GitHub → `assets/js/config.js` → Stift-Symbol → ändern → „Commit changes“.

## Bestellung
Warenkorb im Browser; „Zahlungspflichtig bestellen“ öffnet das E-Mail-Programm mit der fertigen Bestellung an die Shop-Adresse.
Zahlung per Vorkasse/Überweisung. Kein Zahlungsdienst, keine Datenbank, keine Cookies.

## Bilder
Echte Produktfotos liegen noch bei FreeMilk (`produktBildQuelle` in config.js). Fotos nach `assets/img/` hochladen
(gleiche Dateinamen: `g50.jpg`, `g50-felge.png`, `g50-naben.jpg`) und `produktBildQuelle: ''` setzen.
Bilder mit „Symbolbild“ sind Visualisierungen, nicht das Produkt.

## Rechtstexte
Widerrufsbelehrung nach gesetzlichem Muster. AGB und Datenschutz sind vorläufig und werden vor dem Verkauf
durch einen geprüften Rechtstexte-Dienst ersetzt.

## Seiten neu erzeugen
Texte der Seiten stehen in `tools/build_pages.py` → `python3 tools/build_pages.py`.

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
