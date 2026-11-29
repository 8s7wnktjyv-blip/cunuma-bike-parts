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
